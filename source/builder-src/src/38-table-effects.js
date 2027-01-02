/* ---------- conditions and attack options at the table ----------
   What changes from round to round (shaken, Power Attack, haste...) never touches the character's own numbers, its save or
   its exports. The Play screen works the whole character out a second time with TABLE set (tableCalc), the way a wild shape
   form is (inForm, 37-wild-shape.js), and shows those numbers; so does the character sheet (atTable). Buffs from the list in
   38-buffs-data.js count the same way (38-buffs.js).

   CONDITIONS       [name, what it does, effects, { noDex, half }]: effects as in 20-effects.js; noDex = denied the Dexterity
                    (and dodge) bonus to AC; half = half speed. Text and numbers from the Core Rulebook's Conditions.
   ATTACK_OPTIONS   { n, has(): on offer, fx(R): effects for the whole character, row(x): change to one attack row
                    { atk, first, dmg, extra, plus, times, note }, t: hint }. first: the change to the first attack when it differs;
                    extra: more attacks at the full bonus; plus: extra damage dice; times: the finished damage that many times; note: a line for the row. show: also listed on the sheet and the Gear tab ("With Power Attack").
   Fear conditions don't add up (shaken, frightened, panicked), nor do fatigued and exhausted: their penalties share a type. */
let TABLE = null; // { cond, opts, neg, buffs } while the numbers at the table are worked out
const CONDITIONS = [
  ['Blinded', '-2 AC, lose Dex to AC, half speed, -4 on most Str/Dex skills and opposed Perception; everything has total concealment from you (50% miss chance).', 'AC blinded -2; skill:Perception -4; strdex -4', { noDex: true, half: true }],
  ['Confused', 'Roll each round for what you do.'],
  ['Cowering', 'Frozen in fear: no actions, -2 AC, lose Dex to AC.', 'AC cowering -2', { noDex: true }],
  ['Dazed', 'No actions; no penalty to AC.'],
  ['Dazzled', '-1 on attack rolls and sight-based Perception.', 'attack -1; skill:Perception -1'],
  ['Deafened', '-4 initiative and opposed Perception (counted); automatically fails Perception based on sound; 20% spell failure on verbal spells.', 'init -4; skill:Perception -4'],
  ['Energy drained', 'Each negative level: -1 on attacks, saves, skills, ability checks, CMB and CMD, -5 hit points, -1 effective level.'],
  ['Entangled', '-2 attack, -4 Dex; half speed, no running or charging; concentration check to cast (DC 15 + spell level).', 'attack -2; Dex entangled -4', { half: true }],
  ['Exhausted', '-6 Str and Dex; half speed; no running or charging. 1 hour of rest makes you fatigued.', 'Str fatigue -6; Dex fatigue -6', { half: true }],
  ['Fascinated', 'No actions but watching; -4 on skill checks made as reactions, such as Perception (counted).', 'skill:Perception -4'],
  ['Fatigued', '-2 Str and Dex; no running or charging.', 'Str fatigue -2; Dex fatigue -2'],
  ['Flat-footed', 'Lose Dex and dodge bonuses to AC; no attacks of opportunity.', '', { noDex: true }],
  ['Frightened', '-2 attacks, saves, skills, ability checks; flee.', 'attack fear -2; saves fear -2; skills fear -2'],
  ['Grappled', '-4 Dex, -2 attacks and CMB except to grapple or escape; no movement; concentration check to cast (DC 10 + grappler\'s CMB + spell level).', 'Dex grappled -4; attack -2'],
  ['Helpless', 'Dex counts as 0 (-5 to AC), melee attackers get +4 more; can be sneak attacked and given a coup de grace.', '', { noDex: true, dex0: true }],
  ['Invisible', '+2 attack against foes who can\'t see you; they lose Dex to AC.', 'attack +2'],
  ['Nauseated', 'Only a single move action; no attacks or spells.'],
  ['Panicked', '-2 saves, skills, ability checks; drop items and flee.', 'saves fear -2; skills fear -2'],
  ['Paralyzed', 'Helpless: Str and Dex count as 0; only purely mental actions.', '', { noDex: true, dex0: true }],
  ['Pinned', 'Tightly bound: lose Dex to AC and take another -4 AC; only verbal and mental actions, or escape.', 'AC pinned -4', { noDex: true }],
  ['Prone', '-4 on melee attacks (counted); no ranged attacks except crossbows and firearms; +4 AC against ranged, -4 AC against melee.', '', { melee: -4 }],
  ['Shaken', '-2 attacks, saves, skills, ability checks.', 'attack fear -2; saves fear -2; skills fear -2'],
  ['Sickened', '-2 attacks, weapon damage, saves, skills, ability checks.', 'attack sickened -2; damage sickened -2; saves sickened -2; skills sickened -2'],
  ['Staggered', 'Only a move or a standard action each round.'],
  ['Stunned', 'Drop what you hold, no actions, -2 AC, lose Dex to AC.', 'AC stunned -2', { noDex: true }],
  ['Unconscious', 'Knocked out and helpless.', '', { noDex: true, dex0: true }],
];
const condRec = n => CONDITIONS.find(c => c[0] === n) || [n, ''];
const tableConds = () => TABLE ? TABLE.cond.map(condRec) : [];
const tableFlag = k => tableConds().some(c => (c[3] || {})[k]) || buffFlag(k);
/** "-1 / +2, one step more at base attack bonus +4 and every 4 after" (Power Attack, Deadly Aim, Combat Expertise...). */
const babSteps = R => 1 + Math.floor(R.bab / 4);
const isUnarmed = x => /unarmed/i.test(`${x.a.weapon || ''} ${x.a.base || ''}`); // a flurry's row is named after the flurry
const isFlurry = x => /^flurry/i.test(x.a.weapon || ''); // not with Rapid Shot or Manyshot
const rowMelee = x => !isRangedWeapon(x.w) && (!!x.w || !!x.nat || isUnarmed(x));
const rowRanged = x => isRangedWeapon(x.w) || !!x.a.thrown; // thrown: a bomb, a weapon for Rapid Shot and Point-Blank Shot
const gripFactor = x => x.a.hand === 'off' || x.nat === 'secondary' ? 0.5 : x.a.hand === 'two' || (x.nat === 'primary' && x.mult === 1.5) ? 1.5 : 1;
const defending = extra => { const skilled = Math.min(C.level, ranksIn('Acrobatics')) >= 3; return extra + (skilled ? (extra >= 4 ? 2 : 1) : 0) + (hasFeat('Crane Style') ? 1 : 0) + (hasFeat('Cautious Fighter') ? 2 : 0); };
const ATTACK_OPTIONS = [
  { n: SKIN_OUT, has: () => !!skinHeld(), t: 'skinshaping has ended for now: your numbers without the form' }, // 37-skinshaper.js
  { n: 'Power Attack', show: true, has: () => hasFeat('Power Attack'), t: 'melee: less to hit, more damage', fx: R => `cmb -${babSteps(R)}`,
    row: (x, R) => rowMelee(x) && { atk: -babSteps(R), first: x.a.hand === 'two' && hasFeat('Furious Focus') ? 0 : null, dmg: Math.floor((hasMythicFeat('Mythic Power Attack') ? 3 : 2) * babSteps(R) * gripFactor(x)) } },
  { n: 'Piranha Strike', show: true, not: 'Power Attack', has: () => hasFeat('Piranha Strike'), t: 'light weapons: less to hit, more damage', fx: R => `cmb -${babSteps(R)}`,
    row: (x, R) => rowMelee(x) && (!x.w || x.w.cat === 'Light') && { atk: -babSteps(R), dmg: Math.floor(2 * babSteps(R) * Math.min(1, gripFactor(x))) } },
  { n: 'Deadly Aim', show: true, has: () => hasFeat('Deadly Aim'), t: 'ranged: less to hit, more damage', row: (x, R) => rowRanged(x) && !x.a.thrown && { atk: -babSteps(R), dmg: (hasMythicFeat('Mythic Deadly Aim') ? 3 : 2) * babSteps(R) } },
  { n: 'Double hackbut when on its carriage', show: true, has: () => C.attacks.some(a => weaponOf(a.weapon).base === 'Double hackbut'), t: 'no -4 for the recoil, and it does not knock you down', row: x => x.w && x.w.n === 'Double hackbut' && { atk: 4 } },
  { n: 'Rapid Shot', show: true, has: () => hasFeat('Rapid Shot'), t: 'ranged full attack: one more attack', row: x => rowRanged(x) && x.its.length && !x.a.single && !isFlurry(x) && { atk: -2, extra: x.a.hand === 'off' ? 0 : 1 } },
  { n: 'Manyshot', show: true, has: () => hasFeat('Manyshot'), t: 'bow, full attack: the first shot is two arrows', row: x => x.w && W_IS.bow(x.w) && !W_IS.crossbow(x.w) && x.its.length && !x.a.single && !isFlurry(x)
    && { note: `Manyshot: the first shot of a full attack is two arrows, each with this damage (sneak attack and critical damage only once)` } },
  { n: 'Dragon Style', show: true, has: () => hasFeat('Dragon Style'), t: 'unarmed: more of your Strength in every hit', row: (x, R) => {
    const half = Math.floor(R.mod.Str / 2); if (!isUnarmed(x) || half <= 0 || x.dmgAbil !== 'Str') return null;
    return { dmg: hasFeat('Dragon Ferocity') ? half : 0, note: `Dragon Style: the first hit each round deals ${half} more` }; } },
  { n: 'Point-Blank Shot', has: () => hasFeat('Point-Blank Shot'), t: 'ranged, within 30 ft.', row: x => { const v = hasMythicFeat('Mythic Point-Blank Shot') ? 2 : 1; return rowRanged(x) && { atk: v, dmg: v }; } },
  { n: 'Arcane Strike', has: () => hasFeat('Arcane Strike'), t: 'swift action', row: (x, R) => x.w || x.nat ? { dmg: Math.min(5, 1 + Math.floor(Math.max(0, ...(R.casters || []).filter(c => c.kind === 'arcane').map(c => c.cl)) / 5)) } : null },
  { n: 'Combat Expertise', has: () => hasFeat('Combat Expertise'), t: 'melee: less to hit, more AC', fx: R => `AC dodge +${babSteps(R) * (hasMythicFeat('Mythic Combat Expertise') ? 2 : 1)}; cmb -${babSteps(R)}`, row: (x, R) => rowMelee(x) && { atk: -babSteps(R) } },
  { n: 'Fighting defensively', not: 'Total defense', has: () => true, t: 'less to hit, more AC until your next turn', fx: () => `attack -${hasFeat('Crane Style') ? 2 : 4}; AC dodge +${defending(2)}` },
  { n: 'Total defense', not: 'Fighting defensively', has: () => true, t: 'standard action, no attacks: more AC', fx: () => `AC dodge +${defending(4)}` },
  { n: 'Charge', has: () => true, t: '+2 to hit, -2 AC', fx: () => 'attack +2; AC charge -2' },
  { n: 'Flanking', has: () => true, t: 'melee: +2 to hit', row: x => rowMelee(x) && { atk: hasFeat('Outflank') ? 4 : 2 } },
  { n: 'Haste', has: () => true, t: 'the spell: +1 to hit, AC and Reflex, +30 ft., one more attack', fx: () => 'attack +1; AC dodge +1; ref dodge +1; speed enhancement +30', row: x => !x.a.single && x.its.length && !x.nat && x.a.hand !== 'off' && { extra: 1 } },
];
/** Every switch on offer: these, and class abilities (rage, smite, bane...; classStates() in 38-class-fx.js, entries with cls: true). */
const tableOptions = () => [...classStates(), ...ATTACK_OPTIONS];
const optionRec = n => tableOptions().find(o => o.n === n);
const optionsHeld = () => tableOptions().filter(o => o.has());
/** Effects of the ticked conditions and options (collectEffects). R: { bab }. */
function tableEffects(R) {
  if (!TABLE) return [];
  const out = tableConds().flatMap(([n, , fx]) => parseEffects(String(fx || '').replace(/strdex (-\d+)/, (_, v) => allSkillNames().filter(s => ['Str', 'Dex'].includes(skillAbil(s))).map(s => `skill:${s} ${v}`).join('; ')), 'Condition: ' + n));
  if (TABLE.neg) out.push(...parseEffects(`attack -${TABLE.neg}; saves -${TABLE.neg}; skills -${TABLE.neg}; cmd -${TABLE.neg}; hp -${5 * TABLE.neg}`, `Negative levels (${TABLE.neg})`));
  for (const o of TABLE.opts.map(optionRec)) if (o && o.fx && o.has()) out.push(...parseEffects(o.fx(R), o.n));
  return out.concat(buffEffects()); // 38-buffs.js
}
/** One attack row with a change on it: { atk, first, dmg, extra, up } from an option or a buff. up: damage dice that many sizes larger. */
function rowWith(x, n, m) {
  if (!m) return x;
  const y = Object.assign({}, x, { its: x.its.map((v, i) => v + (i === 0 && m.first != null ? m.first : m.atk || 0)) });
  if (m.atk) y.parts = [...x.parts, { src: n + (m.first != null ? ' (not on the first attack: Furious Focus)' : ''), v: m.first != null ? m.first : m.atk }];
  if (m.extra) y.its = [...Array(m.extra).fill(y.its[0] + (m.first != null ? m.atk : 0)), ...y.its];
  if (m.up) y.dice = String(x.dice || '?').replace(/^\d*d\d+/, d => diceUp(d, x.w ? rowWeaponSize(x.a) : grownSize(), m.up));
  if (m.plus) y.dice = `${x.dice || '?'} + ${m.plus}`;
  if (m.dmg) y.dmgParts = [...x.dmgParts, { src: n, v: m.dmg }];
  if (m.dmg || m.plus || m.up) { const s = y.dmgParts.reduce((t, p) => t + p.v, 0); y.dmg = (y.dice || '?') + (s ? ' ' + sgn(s) : ''); }
  if (m.note) y.extras = [...(x.extras || []), m.note];
  return y;
}
/** All of a row's damage n times over (twice against a wall, for a Fire Soul). */
function rowTimes(x, n, times) {
  const sum = x.dmgParts.reduce((t, p) => t + p.v, 0), dmgParts = [...x.dmgParts, { src: n, v: sum * (times - 1) }], s = sum * times;
  const dice = String(x.dice || '?').replace(/\b(\d*)d(\d+)/g, (_, k, d) => `${(+k || 1) * times}d${d}`);
  return Object.assign({}, x, { dice, dmgParts, dmg: dice + (s ? ' ' + sgn(s) : '') });
}
/** The rows as they are: with the ticked options at the table; otherwise each with the options worth knowing (x.options: [{ n, its, dmg, note }]). */
function finishRows(rows, R) {
  if (TABLE) return rows.map(x => { if (x.its[0] === 'auto') return x; let y = buffRow(x, R); const melee = tableConds().reduce((t, c) => t + ((c[3] || {}).melee || 0), 0);
    if (melee && rowMelee(x)) y = rowWith(y, 'Condition: Prone', { atk: melee });
    for (const o of TABLE.opts.map(optionRec)) if (o && o.row && o.has()) y = rowWith(y, o.n, o.row(y, R));
    for (const o of TABLE.opts.map(optionRec)) if (o && o.row && o.has()) { const m = o.row(y, R); if (m && m.times) y = rowTimes(y, o.n, m.times); } return y; }); // last, so everything is in it
  const show = ATTACK_OPTIONS.filter(o => o.show && o.has()); if (!show.length) return rows;
  return rows.map(x => { if (x.its[0] === 'auto') return x; const o = show.map(o => { const m = o.row(x, R), y = rowWith(x, o.n, m); return y === x ? null : { n: o.n, its: y.its, dmg: y.dmg, note: m.note }; }).filter(Boolean); return o.length ? Object.assign(x, { options: o }) : x; });
}
/** "With Power Attack: +9/+4, 1d8 +12" and "Flaming: +1d6 fire damage" lines for the Gear tab, the sheet and the exports. */
const optionLines = x => [...(x.options || []).flatMap(o => { const same = o.dmg === x.dmg; return [same && o.note && o.its.join() === x.its.join() ? '' : `With ${o.n}: ${o.its.map(sgn).join('/')}${same ? '' : ', ' + o.dmg}`, o.note].filter(Boolean); }), ...(x.extras || [])];
/** The character's numbers with what is on at the table: conditions, options and buffs; R itself when nothing is. The answer is
    kept until the character is worked out again or something else is switched. */
let TABLE_KEPT = { R: null, key: '', T: null };
function tableCalc(R) {
  const P = playState(), opts = P.opts.filter(n => { const o = optionRec(n); return o && o.has(); }), neg = P.cond.includes('Energy drained') ? Math.max(1, +P.neg || 1) : 0;
  if (!P.cond.length && !opts.length && !P.buffs.length) return R;
  const key = JSON.stringify([P.cond, opts, neg, P.buffs]); if (R && TABLE_KEPT.R === R && TABLE_KEPT.key === key) return TABLE_KEPT.T;
  const buffs = buffsOn(); TABLE = { cond: P.cond, opts, neg, buffs: buffs.filter(x => !buffIdle(x, buffs)) };
  try { const T = Object.assign(calc(), { atTable: true, sizeName: grownSize() }); if (R) TABLE_KEPT = { R, key, T }; return T; } finally { TABLE = null; }
}
/** Runs f with the numbers at the table in R, for the sheet and everything read off it; afterwards R is the character's own again. */
function atTable(f) { const own = R; R = tableCalc(own); try { return inFrame(() => f(R)); } finally { R = own; } }
