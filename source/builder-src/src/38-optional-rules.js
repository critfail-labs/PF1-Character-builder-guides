/* ---------- optional official rules for the whole table ----------
   Switched on in the campaign settings (Start tab). C.opt holds them: { key: true }. They belong to the table, so new
   characters, preset builds and a cohort keep them (keepHouseRules, 50-templates.js; COHORT_KEEP, 77-cohort.js).
     bg       background skills (rankUse in 30-calc.js, the Skills tab)
     hero     hero points (57-hero-points.js, 74-soul-view.js)
     frac     fractional base bonuses (fracBase, read by baseOf in 12-classes.js)
     vmc      variant multiclassing (66-variant-multiclass.js)
     abp      automatic bonus progression (abpEffects, abpWeapon)
     stamina  stamina and combat tricks for every character (staminaPool; the Combat Stamina feat gives it without this)
     wounds   wound thresholds        vigor  wounds and vigor
   Age, height and weight are not a switch: every character has them (ageMods, lookCard). */
const OPTIONAL_RULES = [
  ['bg', 'Background skills', 'MathFinder Unchained pg. 46', '2 more skill ranks per level, for background skills only.'],
  ['hero', 'Hero points', 'Advanced Player\'s Guide pg. 322', 'Adds a hero point tracker to the character sheet and the Play screen, with everything a point can do.'],
  ['vmc', 'Variant multiclassing', 'MathFinder Unchained pg. 88', 'Pick a second class on the Class tab: its features take the place of the feats at levels 3, 7, 11, 15 and 19.'],
  ['frac', 'Fractional base bonuses', 'MathFinder Unchained pg. 40', 'Base attack and saves of a multiclass character add up as fractions; the +2 of a good save counts once.'],
  ['abp', 'Automatic bonus progression', 'MathFinder Unchained pg. 156', 'The usual magic item bonuses come with levels, and wealth is halved. Choose the abilities on the Abilities tab.'],
  ['stamina', 'Stamina for everyone', 'MathFinder Unchained pg. 112', 'Every character has a stamina pool for combat tricks. Without this, only the Combat Stamina feat gives one.'],
  ['wounds', 'Wound thresholds', 'MathFinder Unchained pg. 136', 'Shows the hit points where you are grazed (−1), wounded (−2) and critical (−3).'],
  ['vigor', 'Wounds and vigor', 'Ultimate Combat pg. 206', 'Shows wound points and vigor points, which take the place of hit points.'],
];
const optOn = k => !!((C && C.opt) || {})[k];
const bgOn = (c = C) => !!(c.gambit || (c.opt || {}).bg);
/* Background skills: C.skills holds every rank of a skill, and who pays is worked out (rankUse, 30-calc.js): ranks in a
   background skill come from the background ranks first. Up to v0.47 the player split them by hand and the background part
   sat in C.bgRanks; it joins C.skills as soon as the rule is on (while it is off those ranks don't count, and stay put). */
function foldBgRanks(c) {
  if (!bgOn(c) || !Object.keys(c.bgRanks || {}).length) return;
  for (const [n, v] of Object.entries(c.bgRanks)) c.skills[n] = (+c.skills[n] || 0) + (+v || 0);
  c.bgRanks = {};
}
/** One of the drop-downs of the campaign settings card (70-views.js): gestalt, mythic and the rules above. Its line names what is on. */
function optionalRulesCard() {
  const on = [...(C.gestalt ? ['Gestalt'] : []), ...(C.mythic && C.mythic.on ? ['Mythic'] : []), ...optionalNames()];
  return settingFold({ id: 'optRules', on: on.length, name: 'Variant and optional rules', pill: '<span class="pill p-ask">ASK YOUR GM</span>', now: esc(on.join(', ')) || 'None on',
    body: gestaltRow() + mythicRow() + OPTIONAL_RULES.map(([k, name, src, hint]) => settingRow({ id: 'opt-' + k, on: optOn(k), box: inp('opt.' + k, 'checkbox', TICK), name: esc(name), short: `${esc(hint)} <span class="nowrap">(${esc(src)})</span>` })).join('') });
}

/* ---- fractional base bonuses ---- */
// a class's rate per level, read from the last row of its table: base attack 1, 3/4 or 1/2; saves good or poor
const lastRow = c => { const p = CLS(c).prog; return [p[p.length - 1], p.length]; };
const fracBab = c => { const [r, len] = lastRow(c), x = r[1] / len; return x > 0.95 ? 1 : x > 0.59 ? 0.75 : 0.5; };
const goodSave = (c, i) => { const [r, len] = lastRow(c); return r[i] / len > 0.45; };
/** Base attack and saves of the classes in held ([[class, levels]]): { bab, fort, ref, will } and the fractions behind them (frac). An archetype's own progression (classBase) keeps its difference. */
function fracBase(held) {
  const sum = { bab: 0, fort: 0, ref: 0, will: 0 }, good = {}, rows = [];
  for (const [c, n] of held) {
    const r = progRow(c, n); if (!r) continue; const row = { c, n };
    const full = BAB_FULL[c] && BAB_FULL[c](), b = full ? n : fracBab(c) * n;
    row.bab = b + classBase(c, n, 'bab', r[1]) - r[1];
    ['fort', 'ref', 'will'].forEach((k, i) => { const g = goodSave(c, i + 2); if (g) good[k] = true; row[k] = n / (g ? 2 : 3) + classBase(c, n, k, r[i + 2]) - r[i + 2]; });
    for (const k of Object.keys(sum)) sum[k] += row[k]; rows.push(row);
  }
  const out = { frac: rows, good }; for (const k of Object.keys(sum)) out[k] = Math.floor(sum[k] + 1e-9) + (good[k] ? 2 : 0);
  return out;
}
/** 3.75 -> "3 3/4" */
const fracText = v => { const w = Math.floor(v + 1e-9), f = v - w, m = [[0.25, '1/4'], [1 / 3, '1/3'], [0.5, '1/2'], [2 / 3, '2/3'], [0.75, '3/4']].find(([x]) => Math.abs(f - x) < 0.01); return m ? (w ? w + ' ' : '') + m[1] : String(w); };

/* ---- age, height and weight (Core Rulebook pg. 168) ---- */
// [middle age, old, venerable] in years, starting age [adulthood, dice by class group], [base height in inches, base weight, dice, weight multiplier] for male and female
const AGE_TABLE = {
  Human: { steps: [35, 53, 70], start: [15, '1d4', '1d6', '2d6'], male: [58, 120, '2d10', 5], female: [53, 85, '2d10', 5] },
  Dwarf: { steps: [125, 188, 250], start: [40, '3d6', '5d6', '7d6'], male: [45, 150, '2d4', 7], female: [43, 120, '2d4', 7] },
  Elf: { steps: [175, 263, 350], start: [110, '4d6', '6d6', '10d6'], male: [64, 100, '2d8', 3], female: [64, 90, '2d6', 3] },
  Gnome: { steps: [100, 150, 200], start: [40, '4d6', '6d6', '9d6'], male: [36, 35, '2d4', 1], female: [34, 30, '2d4', 1] },
  'Half-Elf': { steps: [62, 93, 125], start: [20, '1d6', '2d6', '3d6'], male: [62, 110, '2d8', 5], female: [60, 90, '2d8', 5] },
  'Half-Orc': { steps: [30, 45, 60], start: [14, '1d4', '1d6', '2d6'], male: [58, 150, '2d12', 7], female: [53, 110, '2d12', 7] },
  Halfling: { steps: [50, 75, 100], start: [20, '2d4', '3d6', '4d6'], male: [32, 30, '2d4', 1], female: [30, 25, '2d4', 1] },
};
const START_AGE_GROUP = { Barbarian: 1, Rogue: 1, Sorcerer: 1, Bard: 2, Fighter: 2, Paladin: 2, Ranger: 2, Cleric: 3, Druid: 3, Monk: 3, Wizard: 3 };
const AGE_STEPS = [['adult', 'Adult'], ['middle', 'Middle age'], ['old', 'Old'], ['venerable', 'Venerable']];
const AGE_PENALTY = { middle: -1, old: -3, venerable: -6 }, AGE_BONUS = { middle: 1, old: 2, venerable: 3 }; // each step adds to the one before
const looks = () => (C && C.looks) || {};
const ageRow = () => C.race.mode === 'custom' ? null : AGE_TABLE[Object.keys(AGE_TABLE).find(r => lc(r) === lc(C.race.std))] || null;
/** The age step: the one picked, else the one the age in years gives for a race in the Core Rulebook's table. */
function ageStep() {
  const l = looks(); if (l.step) return l.step;
  const row = ageRow(), y = parseFloat(l.age); if (!row || !(y > 0)) return 'adult';
  return AGE_STEPS[row.steps.filter(s => y >= s).length][0];
}
/** What age does to an ability score. No score drops below 1 this way (left to the score's own floor: point buy starts at 7). */
const ageMod = a => { const s = ageStep(); return s === 'adult' ? 0 : ['Str', 'Dex', 'Con'].includes(a) ? AGE_PENALTY[s] : AGE_BONUS[s]; };
const ageName = () => (AGE_STEPS.find(x => x[0] === ageStep()) || AGE_STEPS[0])[1];
const rollDice = s => { const [n, d] = s.split('d').map(Number); let t = 0; for (let i = 0; i < n; i++) t += 1 + Math.floor(Math.random() * d); return t; };
const inFeet = i => `${Math.floor(i / 12)} ft. ${i % 12} in.`;
/** Fills in age, height and weight at random from the Core Rulebook's tables (its seven races). */
function rollLooks() {
  const row = ageRow(); if (!row) return; const l = C.looks = Object.assign({}, looks()), body = row[/^f/i.test(l.gender || '') ? 'female' : 'male'], m = rollDice(body[2]);
  l.age = String(row.start[0] + rollDice(row.start[START_AGE_GROUP[C.cls.replace(/ \(Unchained\)$/, '')] || 2])); l.height = inFeet(body[0] + m); l.weight = `${body[1] + m * body[3]} lbs.`; l.step = '';
}
function lookCard() {
  const row = ageRow(), s = ageStep(), v = ageMod('Str');
  return `<div class="card" id="looks"><h2>Age, height and weight</h2><div class="row"><label>Gender ${inp('looks.gender', 'text', 'style="width:90px"')}</label><label>Age ${inp('looks.age', 'text', 'style="width:60px"')}</label><label>Height ${inp('looks.height', 'text', 'style="width:90px"')}</label><label>Weight ${inp('looks.weight', 'text', 'style="width:80px"')}</label>
   <label>Age category ${sel('looks.step', [['', row ? 'By age in years' : 'Adult'], ...AGE_STEPS])}</label>${row ? '<button class="btn" data-act="rollLooks" title="Rolls on the Core Rulebook tables for your race. Female uses its own row; anything else uses the male row.">Roll them</button>' : ''}</div>
   <p class="small"><b>${esc(ageName())}</b>${v ? `: ${v} to Str, Dex and Con, +${ageMod('Int')} to Int, Wis and Cha (included in the scores).` : ': no changes to ability scores.'}${row ? ` For your race: middle age ${row.steps[0]}, old ${row.steps[1]}, venerable ${row.steps[2]} years.` : ''}${s !== 'adult' ? ' <span class="pill p-ask">ASK YOUR GM</span> before starting older than adult.' : ''}</p></div>`;
}
document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-act="rollLooks"]'); if (b) { rollLooks(); render(); } });

/* ---- automatic bonus progression ---- */
const byLevel = rows => L => { let v = null; for (const [l, x] of rows) if (L >= l) v = x; return v; }; // the last row reached
const ABP = {
  resist: byLevel([[3, 1], [8, 2], [10, 3], [13, 4], [14, 5]]), deflect: byLevel([[5, 1], [10, 2], [16, 3], [17, 4], [18, 5]]), tough: byLevel([[8, 1], [13, 2], [16, 3], [17, 4], [18, 5]]),
  one: byLevel([[4, 1], [9, 2], [14, 3], [15, 4], [17, 5]]), two: byLevel([[8, [1, 1]], [14, [2, 2]], [15, [3, 3]], [17, [4, 3]]]), // attunement to one item, or split between two
  mental: { focus: byLevel([[6, [2]], [11, [4]], [13, [4, 2]], [15, [6, 2]], [17, [6, 2, 2]], [18, [6, 4, 2]]]), spread: byLevel([[6, [2]], [11, [4]], [13, [4, 2]], [15, [4, 4]], [17, [4, 4, 2]], [18, [4, 4, 4]]]) },
  physical: { focus: byLevel([[7, [2]], [12, [4]], [13, [4, 2]], [16, [6, 2]], [17, [6, 2, 2]], [18, [6, 4, 2]]]), spread: byLevel([[7, [2]], [12, [4]], [13, [4, 2]], [16, [4, 4]], [17, [4, 4, 2]], [18, [4, 4, 4]]]) },
};
const ABP_KINDS = { mental: ['Int', 'Wis', 'Cha'], physical: ['Str', 'Dex', 'Con'] };
const abpPick = () => (C && C.abp) || {};
/** The abilities of a prowess in order: those picked, then the rest from the highest score down. */
function abpOrder(kind) {
  const got = [0, 1, 2].map(i => abpPick()[kind + i]), rest = ABP_KINDS[kind].filter(a => !got.includes(a)).sort((a, b) => abilAtLevel(b, C.level) - abilAtLevel(a, C.level)), seen = new Set();
  return got.map(a => { const x = a && !seen.has(a) ? a : rest.shift(); seen.add(x); return x; });
}
const abpAmounts = kind => ABP[kind][abpPick()[kind] === 'spread' ? 'spread' : 'focus'](C.level) || [];
/** Attunement: [first item, second item], 0 for none. use: 'one' | 'two'. */
const abpAttuned = use => { const L = C.level, t = use === 'two' && ABP.two(L); return t || [ABP.one(L) || 0, 0]; };
function abpEffects() {
  if (!optOn('abp')) return [];
  const L = C.level, src = 'Automatic bonus: ', out = [], add = (t, type, v, what, more) => { if (v) out.push(Object.assign({ t, type, v, src: src + what }, more)); };
  for (const kind of ['mental', 'physical']) { const order = abpOrder(kind); abpAmounts(kind).forEach((v, i) => add(order[i], 'enhancement', v, kind + ' prowess')); }
  add('saves', 'resistance', ABP.resist(L), 'resistance'); add('ac', 'deflection', ABP.deflect(L), 'deflection'); add('ac', 'natural', ABP.tough(L), 'toughening', { own: true }); // own: it raises the natural armor you have
  const how = abpPick().armor || 'armor', [a, b] = abpAttuned(how === 'both' ? 'two' : 'one');
  if (how !== 'shield') add('ac', 'armor', a, 'armor attunement', { own: true });
  if (how !== 'armor' && shieldGear()) add('ac', 'shield', how === 'both' ? b : a, 'shield attunement', { own: true });
  return out;
}
/** Weapon attunement for an attack row (the first weapon on the list, or the first two), as [{ src, atk, dmg }]. */
function abpWeapon(a) {
  if (!optOn('abp') || a.natural || /^nat/.test(a.hand || '')) return [];
  const v = abpAttuned(abpPick().weapon === 'two' ? 'two' : 'one')[C.attacks.filter(x => !x.natural && !/^nat/.test(x.hand || '')).indexOf(a)];
  return v ? [{ src: 'Automatic bonus: weapon attunement', atk: v, dmg: v }] : [];
}
function abpCard() {
  if (!optOn('abp')) return ''; const L = C.level;
  const prow = kind => { const am = abpAmounts(kind), order = abpOrder(kind); return `<div class="row"><b>${cap(kind)} prowess</b> ${am.length ? am.map((v, i) => `<label>+${v} ${sel(`abp.${kind}${i}`, [['', `${order[i]} (highest)`], ...ABP_KINDS[kind]])}</label>`).join('') : `<span class="mut">from level ${kind === 'mental' ? 6 : 7}</span>`}
    ${L >= (kind === 'mental' ? 15 : 16) ? `<label>${sel('abp.' + kind, [['focus', 'Raise the first to +6'], ['spread', 'Keep two at +4']])}</label>` : ''}</div>`; };
  return `<div class="card" id="abp"><h2>Automatic bonus progression <span class="pill p-ask">ASK YOUR GM</span></h2>${prow('mental')}${prow('physical')}
   <div class="row"><label>Armor attunement ${sel('abp.armor', [['armor', 'Armor or clothing'], ['shield', 'Shield'], ...(L >= 8 ? [['both', 'Armor and shield']] : [])])}</label><label>Weapon attunement ${sel('abp.weapon', [['one', 'First weapon on the Attacks table'], ...(L >= 8 ? [['two', 'First two weapons']] : [])])}</label></div>
   <p class="small">At level ${L}: resistance +${ABP.resist(L) || 0}, deflection +${ABP.deflect(L) || 0}, natural armor +${ABP.tough(L) || 0}, attunement +${ABP.one(L) || 0}. All are included in your numbers.${L >= 19 ? ` You also have ${L >= 20 ? 8 : 3} legendary gifts: add them as bonuses on the Gear tab.` : ''}</p>
   <p class="hint">In this variant, magic weapons and armor have no enhancement bonus of their own, and items that only add to AC, saves or ability scores don't exist. A weapon or armor special ability uses up part of the attunement bonus: lower the attack or armor by its cost.</p></div>`;
}

/* ---- stamina, wound thresholds, wounds and vigor ---- */
const staminaPool = R => optOn('stamina') || hasFeat('Combat Stamina') ? Math.max(0, R.bab + R.mod.Con) : null;
const optHp = R => R.hp.main;
/** Numbers of the optional rules that are on: [{ n, v, note }] (sheet boxes, exports). */
function optionalNumbers(R) {
  const out = [], st = staminaPool(R), hp = optHp(R);
  if (st != null) out.push({ n: 'Stamina points', v: st, note: 'Base attack bonus + Constitution modifier' });
  if (optOn('wounds')) out.push({ n: 'Wound thresholds', v: [3, 2, 1].map(q => Math.floor(hp * q / 4)).join(' / '), note: 'Grazed −1, wounded −2, critical −3 at or below these hit points: attacks, saves, checks, AC and caster level' });
  if (optOn('vigor')) { const con = R.abil.Con.none ? R.abil.Cha.total : R.abil.Con.total, body = R.abil.Con.none ? 0 : R.mod.Con; out.push({ n: 'Vigor points', v: Math.max(0, hp - body * C.level), note: 'Hit points without the Constitution modifier' }, { n: 'Wound points', v: con * 2, note: `Twice Constitution. Wounded (staggered) at ${con} or below` }); }
  return out;
}
const optionalBoxes = R => optionalNumbers(R).map(x => statBox('', x.n, x.v, null, x.note)).join('');
const optionalResources = R => { const st = staminaPool(R); return st ? [{ key: 'stamina', n: 'Stamina', v: st, unit: 'points' }] : []; }; // 82-resources.js
/** The optional rules in play, for the sheet's rulings line and the campaign card. */
const optionalNames = () => OPTIONAL_RULES.filter(([k]) => optOn(k)).map(r => r[1]);
