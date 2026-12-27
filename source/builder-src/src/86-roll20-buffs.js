/* ---------- Roll20: what is on at the table, on the linked sheet ----------
   A linked sheet (89-roll20-link.js) holds the character's own numbers. While buffs, conditions or attack options are on, a layer
   lies over them, so the sheet's own buttons and everybody who looks at it get the numbers at the table. r20BuffLayer(values) works
   that layer out; the link writes it, remembers what was under it and puts that back when it changes or ends. Nothing of the
   layer counts as a change to the character.

   What the "Roll20 official sheet" sheet does with buffs decides how the layer is made:
   - Its Buffs section adds up the ticked rows ("+4 to strength; +2 to saves") and OVERWRITES the _bonus field of every number
     a row names. Belts and rings stand in the same fields, so an ordinary row "Worn items" keeps their share; other
     people's rows count as they are. The rows say exactly what the _bonus fields hold, so a recalculation changes nothing.
   - A row that is unticked sets its numbers to 0, so the rows of an ended buff have to be deleted, not unticked.
   - Conditions are the sheet's own check boxes. It adds them to attacks, saves, skills and initiative when they are rolled, and
     to abilities, AC, CMD, hit points and speed in the totals: here too, never both.
   - Attack rows roll from a ready-made text that is only made new when the sheet is worked on: its numbers are changed in place.
   Totals change by the difference, so what only the sheet has (an item the builder doesn't know) stays in them. */
/** What the sheet takes for each condition: [field, amount] (its calc_conditions). x: energy drained counts per level. */
const R20_COND = {
  blinded: { ac: -2, cmd: -2, noDex: 1 }, cowering: { ac: -2, cmd: -2, noDex: 1 }, dazzled: { attack: -1 }, deafened: { initiative: -4 }, energy_drained: { ability_check: -1, initiative: -1, cmd: -1, skill: -1, attack: -1, saves: -1, hp: -5, x: 1 },
  entangled: { dexterity: -4, attack: -2, half: 1, noRun: 1 }, exhausted: { strength: -6, dexterity: -6, half: 1, noRun: 1 }, fatigued: { strength: -2, dexterity: -2 }, frightened: { ability_check: -2, skill: -2, attack: -2, initiative: -2, saves: -2 },
  grappled: { dexterity: -4, attack: -2, noMove: 1 }, panicked: { ability_check: -2, skill: -2, initiative: -2, saves: -2 }, pinned: { ac: -4, cmd: -4, noDex: 1, noDexCheck: 1, noMove: 1 }, shaken: { ability_check: -2, skill: -2, attack: -2, initiative: -2, saves: -2 },
  sickened: { ability_check: -2, skill: -2, attack: -2, initiative: -2, saves: -2 }, stunned: { ac: -2, cmd: -2, noDex: 1 } };
const R20_COND_NOTES = { attack_condition_note: { prone: '-4 on melee attacks', invisible: '+2 against foes who can\'t see you' }, ac_condition_note: { prone: '+4 against ranged, -4 against melee' }, cmb_condition_note: { grappled: 'no penalty to grapple or escape' }, damage_condition_note: { sickened: '-2 on weapon damage' },
  skill_condition_note: { blinded: '-4 on most Strength and Dexterity skills', fascinated: '-4 on checks made as reactions' }, perception_condition_note: { blinded: '-4 on opposed Perception', dazzled: '-1 on sight-based Perception', deafened: '-4 on opposed Perception' }, spell_condition_note: { deafened: '20% failure for verbal spells' } };
const R20_COND_SUMS = ['strength', 'dexterity', 'ability_check', 'ac', 'cmd', 'skill', 'attack', 'initiative', 'saves', 'hp'];
const r20CondKey = n => lc(n).replace(/ /g, '_'); // "Energy drained" -> energy_drained, "Flat-footed" -> flat-footed
/** The _bonus fields a row of the Buffs section can name and the words for them, the plain one first. Skills go by their names. */
const R20_BUFF_WORDS = { ...Object.fromEntries(Object.entries(ABIL_FULL).map(([k, a]) => [k + '_bonus', [k, lc(a)]])),
  ac_bonus: ['ac', 'armor class'], ...Object.fromEntries(['armor', 'shield', 'natural', 'deflection', 'dodge'].map(p => [`ac_${p}_bonus`, [p, 'ac_' + p, p + ' ac']])), attack_bonus: ['attack', 'attacks'], damage_bonus: ['damage', 'damages'],
  fortitude_bonus: ['fortitude', 'fort', 'saves', 'saving throws'], reflex_bonus: ['reflex', 'ref', 'saves', 'saving throws'], will_bonus: ['will', 'saves', 'saving throws'], initiative_bonus: ['initiative', 'init'], cmb_bonus: ['cmb'], cmd_bonus: ['cmd'],
  speed_bonus: ['speed'], hp_bonus: ['hp', 'hit points'], sr_bonus: ['sr', 'spell resistance', 'spell_resistance'], caster1_concentration_bonus: ['concentration'], caster2_concentration_bonus: ['concentration'] };
const r20BuffWords = f => R20_BUFF_WORDS[f] || [f.replace(/_bonus$/, '').replace(/_/g, ' '), 'skills', 'skill']; // a repeating skill row answers to "skills" only
const R20_SAVES = { fortitude: 'fort', reflex: 'ref', will: 'will' }, R20_AC_PARTS = ['armor', 'shield', 'natural', 'deflection', 'dodge'];
const R20_AC_ITEMS = { ac_armor_bonus: 'ac_armor', ac_shield_bonus: 'ac_shield', ac_natural_bonus: 'ac_natural_items', ac_deflection_bonus: 'ac_deflection_items' }; // the larger of the two counts

/** The sheet's own sums for the numbers a layer can touch, from its input fields: get(name) -> number, txt(name) -> text. Used before and
    after, so only the difference counts. */
function r20SheetSums(get, txt, skills) {
  const o = {}, mod = a => o[a + '_mod'], max = (a, b) => Math.max(get(a), get(b));
  for (const a of ABIL) { const k = r20Abil(a); o[k] = Math.max(0, get(k + '_base') + get(k + '_race') + get(k + '_bonus') + (/^(str|dex)/.test(k) ? get(k + '_condition') : 0));
    o[k + '_mod'] = Math.floor((o[k] - 10) / 2); o[k + '_half_mod'] = Math.floor(o[k + '_mod'] / 2); o[k + '_oneandahalf_mod'] = Math.floor(1.5 * o[k + '_mod']); }
  for (const s of Object.keys(R20_SAVES)) { o[s + '_ability_mod'] = mod(txt(s + '_ability')) || 0; o[s] = o[s + '_ability_mod'] + get(s + '_bonus'); }
  o.initiative = mod('dexterity') + get('initiative_bonus');
  o.bab = get('class1_bab'); o.bab_max = o.bab;
  for (const [k, a] of [['cmb', 'strength'], ['melee', 'strength'], ['ranged', 'dexterity']]) { o[k + '_ability_mod'] = mod(txt(k + '_ability') || a) || 0; o[k + '_mod'] = o.bab + o[k + '_ability_mod'] + get(k + '_bonus'); }
  const cap = parseInt(txt('ac_ability_maximum')), most = Number.isFinite(cap) ? cap : R.maxdex == null ? 99 : R.maxdex, dex = Math.min(mod(txt('ac_ability_primary') || 'dexterity') || 0, most);
  o.ac_ability_mod = get('ac_condition_nobonus') ? Math.min(0, dex) : dex;
  const part = { armor: max('ac_armor', 'ac_armor_bonus'), shield: max('ac_shield', 'ac_shield_bonus'), natural: max('ac_natural_items', 'ac_natural_bonus'), deflection: max('ac_deflection_items', 'ac_deflection_bonus'), dodge: get('ac_dodge_items') + get('ac_dodge_bonus') }, all = get('ac_bonus') + get('ac_condition');
  o.ac_natural = part.natural; o.ac_deflection = part.deflection; o.ac_dodge = part.dodge;
  o.ac = all + o.ac_ability_mod + part.armor + part.shield + part.natural + part.deflection + part.dodge; o.ac_touch = all + o.ac_ability_mod + part.deflection + part.dodge + get('ac_touch_items');
  o.ac_flatfooted = all + Math.min(0, o.ac_ability_mod) + part.armor + part.shield + part.natural + part.deflection + get('ac_flatfooted_items');
  o.cmd_mod = o.bab + mod('strength') + o.ac_ability_mod + part.dodge + part.deflection + get('cmd_condition') + get('cmd_bonus');
  for (const s of skills) { const row = /^repeating_/.test(s); o[s + '_ability_mod'] = mod(txt(s + '_ability')) || 0; o[row ? s + '_skill' : s] = o[s + '_ability_mod'] + get(s + '_misc') + get(s + '_bonus'); }
  for (const i of [1, 2]) if (txt(`caster${i}_ability`)) { const p = `caster${i}_`; o[p + 'ability_mod'] = mod(txt(p + 'ability')) || 0; o[p + 'concentration'] = o[p + 'ability_mod'] + get(p + 'concentration_misc') + get(p + 'concentration_bonus');
    for (let l = 0; l <= 9; l++) o[`${p}dc_level_${l}`] = o[p + 'ability_mod'] + get(p + 'dc_misc'); }
  const five = x => Math.max(5, 5 * Math.floor(x / 5)); o.speed = get('speed_condition_nospeed') ? 0 : five(((get('speed_base') || 30) + get('speed_bonus')) * (parseFloat(txt('speed_condition_multiplier')) || 1));
  o.hp_mod = get('hp_condition') + get('hp_bonus'); o.sr = get('sr_bonus'); o.speed_run = o.speed * (get('speed_condition_norun') ? 0 : get('speed_run_factor') || 4);
  return o;
}
/** The builder's numbers at one moment, in the sheet's fields. */
const r20BuffShot = () => inFrame(() => {
  const A = r20OfficialAttrs(R), steps = a => r20SameSteps(a.its, R.bab) ? '' : 'Attack bonuses: ' + a.its.map(sgnS).join('/');
  return { A, R, mod: Object.fromEntries(ABIL.map(a => [r20Abil(a), R.mod[a]])), atk: r20Attacks(R).map(a => ({ n: a.name, first: a.its[0], plus: a.plus, dice: a.dice, abil: r20Abil(a.abil), dmgattr: r20AttackFields(a, R).dmgattr, notes: [steps(a), ...a.note.split('; ')].filter(Boolean) })) };
});
/** The number most of them share, the smaller one when two are as common. */
function r20Usual(l) { const n = new Map(); for (const x of l) n.set(x, (n.get(x) || 0) + 1); return ([...n].sort((a, b) => b[1] - a[1] || Math.abs(a[0]) - Math.abs(b[0]))[0] || [0])[0]; }
/** An ability's modifier as damage counts it: "strength_oneandahalf" of { strength: 5 } is 7. */
const r20ModOf = (mod, k) => { const [, a, part] = /^(\w+?)(_half|_oneandahalf)?$/.exec(k || '') || [], m = mod[a] || 0; return Math.floor(m * (part === '_half' ? 0.5 : part ? 1.5 : 1)); };
/** What other rows of the Buffs section already give a field (its calc_buffs): the best of each type; dodge, circumstance and untyped add up. */
function r20RowsGive(rows, field) {
  const words = [field, ...r20BuffWords(field)], best = {};
  for (const mods of rows) for (const part of lc(mods).split(/[\n|;]/)) {
    const m = /^\s*([+-]?\s*\d+)\s*([a-z\s]*?)\s*to\s+(.+?)\s*$/.exec(part); if (!m) continue; let type = m[2] || 'untyped', to = m[3];
    if (words.includes(to) ? to === 'ac' && R20_AC_PARTS.includes(type) : !(['ac', 'armor class'].includes(to) && field === `ac_${type}_bonus`)) continue; // "+2 dodge to ac" goes to dodge
    if (field === `ac_${type}_bonus`) type = 'untyped'; const v = parseInt(m[1].replace(/\s/g, '')); best[type] = STACKING.has(type) ? (best[type] || 0) + v : Math.max(best[type] ?? 0, v);
  }
  return Object.values(best).reduce((a, b) => a + b, 0);
}

/** values: the sheet as it is without a layer, { name: [current, max] }. Returns { set: { name: [current, max] }, rows: [{ key, n, f }] }: the
    fields that are different while something is on, and the rows to add to the Buffs section. Both are empty when nothing is on. */
function r20BuffLayer(values) {
  const P = playState(), txt0 = k => S((values[k] || [''])[0]), int = x => parseInt(x) || 0, get0 = k => int(txt0(k)), out = {};
  const put = (k, v) => { if (S(v) !== txt0(k)) out[k] = S(v); else delete out[k]; }, txt = k => k in out ? out[k] : txt0(k), get = k => int(txt(k)), add = (k, n) => { if (n) put(k, get(k) + n); };
  const held = Object.keys(R20_COND).filter(k => get0('condition_' + k) > 0), conds = P.cond.filter(n => !(get0('condition_' + r20CondKey(n)) > 0)); // one the sheet has already is in its numbers
  const steps = [...P.buffs.map(b => ({ key: bfKey({ kind: 'buff', ...b }), n: buffLabel(buffNow(b)), b })), ...P.opts.filter(n => { const o = optionRec(n); return o && o.has(); }).map(n => ({ key: 'opt|' + lc(n), n, o: n }))];
  if (!conds.length && !steps.length) return { set: {}, rows: [] };

  // the builder's numbers with one more on each time; conditions are left to the sheet's own rules
  const own = R, shots = [];
  try { for (let i = 0; i <= steps.length; i++) { const on = steps.slice(0, i); C.play = { ...P, cond: [], buffs: on.filter(x => x.b).map(x => x.b), opts: on.filter(x => x.o).map(x => x.o) }; R = tableCalc(own); shots.push(r20BuffShot()); } } finally { C.play = P; R = own; }
  const first = shots[0], last = shots[shots.length - 1];
  const rowsOf = sec => [...new Set(Object.keys(values).map(k => (new RegExp(`^(repeating_${sec}_[^_]+)_`).exec(k) || [])[1]).filter(Boolean))];
  const fixed = R20_SKILLS.filter(s => values[s] || values[s + '_ability']), more = ['craft', 'perform', 'profession', 'custom'].flatMap(k => rowsOf('skill' + k)), skills = [...fixed, ...more], names = allSkillNames();
  const skillName = new Map(skills.map(s => { const kind = /^repeating_skill(\w+?)_/.exec(s), n = txt0(s + '_name'), l = kind ? kind[1] === 'custom' ? n : `${kind[1]} (${n})` : /^(craft|perform|profession)$/.test(s) ? `${s} (${n})` : ''; return [s, names.find(x => l ? lc(x) === lc(l) : lc(x).replace(/[()]/g, '').trim().replace(/\s+/g, '_') === s)]; }));
  const old = r20SheetSums(get0, txt0, skills);

  /** What the step from shot a to shot b adds to each _bonus field: the change less what the sheet works out from the others. */
  const share = (a, b) => {
    const d = k => int(b.A[k]) - int(a.A[k]), m = k => (b.mod[k] || 0) - (a.mod[k] || 0), bab = d('bab'), dex = d('ac_ability_mod'), o = {};
    for (const x of ABIL) o[r20Abil(x) + '_bonus'] = d(r20Abil(x));
    for (const s of Object.keys(R20_SAVES)) o[s + '_bonus'] = d(s) - m(txt0(s + '_ability'));
    for (const p of R20_AC_PARTS) o[`ac_${p}_bonus`] = d('ac_' + p);
    const parts = R20_AC_PARTS.reduce((t, p) => t + d('ac_' + p), 0), low = x => Math.min(0, int(x.A.ac_ability_mod)), up = x => Math.max(0, int(x.A.ac_ability_mod));
    o.ac_bonus = d('ac') - parts - dex; o.touch = d('ac_touch') - o.ac_bonus - dex - d('ac_deflection') - d('ac_dodge'); o.flat = d('ac_flatfooted') - o.ac_bonus - (low(b) - low(a)) - parts + d('ac_dodge');
    Object.assign(o, { initiative_bonus: d('initiative') - m('dexterity'), cmb_bonus: d('cmb_mod') - bab - m(txt0('cmb_ability') || 'strength'), cmd_bonus: d('cmd_mod') - bab - m('strength') - dex - d('ac_dodge') - d('ac_deflection'), speed_bonus: d('speed'), hp_bonus: d('hp_max'), sr_bonus: Math.max(0, d('sr')) });
    for (const p of ['caster1_', 'caster2_']) if (txt0(p + 'ability')) { o[p + 'concentration_bonus'] = d(p + 'concentration') - m(txt0(p + 'ability')); o[p + 'dc_misc'] = d(p + 'dc_misc'); }
    const skill = new Map(skills.filter(s => skillName.get(s)).map(s => [s, b.R.skill[skillName.get(s)].total - a.R.skill[skillName.get(s)].total - m(txt0(s + '_ability'))]));
    o.all = r20Usual(skill.values()); o.skill = new Map([...skill].map(([s, v]) => [s, v - o.all]).filter(x => x[1])); // the same for all skills, and what one has besides
    const rows = a.atk.map(x => [x, b.atk.find(y => y.n === x.n)]).filter(x => x[1]);
    o.attack_bonus = r20Usual(rows.map(([x, y]) => y.first - x.first - bab - m(x.abil))); o.damage_bonus = r20Usual(rows.map(([x, y]) => y.plus - x.plus - r20ModOf(b.mod, y.dmgattr) + r20ModOf(a.mod, x.dmgattr)));
    return o;
  };
  const adds = steps.map((x, i) => share(shots[i], shots[i + 1])), sum = k => adds.reduce((t, a) => t + (a[k] || 0), 0);
  const own1 = s => fixed.includes(s) && !/^(craft|perform|profession)$/.test(s); // skills a row can name on their own; "craft" would mean every Craft row

  // the _bonus fields, and the rows of the Buffs section that say the same
  const others = rowsOf('buff').filter(r => txt0(r + '_toggle') === '1').map(r => txt0(r + '_mods')), worn = [], parts = steps.map(() => []);
  const bonus = (f, each) => { // each: what every step adds to the field through a word of its own
    const n = each.reduce((a, b) => a + b, 0), through = each.some(Boolean); if (!through) return;
    const had = Math.max(get0(f), R20_AC_ITEMS[f] ? get0(R20_AC_ITEMS[f]) : get0(f)), keep = had - r20RowsGive(others, f), word = r20BuffWords(f)[0]; put(f, had + n); return { keep, word };
  };
  const line = (v, word) => `${sgn(v)} to ${word}`;
  for (const f of Object.keys(R20_BUFF_WORDS)) { if (f === 'caster2_concentration_bonus' && txt0('caster1_ability')) continue; // one word for both casters
    const b = bonus(f, adds.map(a => a[f] || 0)); if (!b) continue; adds.forEach((a, i) => { if (a[f]) parts[i].push(line(a[f], b.word)); }); if (b.keep) worn.push(line(b.keep, b.word)); }
  if (txt0('caster1_ability') && txt0('caster2_ability')) { const both = sum('caster1_concentration_bonus'); add('caster2_concentration_bonus', both); add('caster2_concentration_misc', sum('caster2_concentration_bonus') - both); }
  const allSkills = adds.some(a => a.all);
  for (const s of skills) { const each = adds.map(a => a.all + (own1(s) ? a.skill.get(s) || 0 : 0)), b = bonus(s + '_bonus', each); if (!own1(s)) add(s + '_misc', adds.reduce((t, a) => t + (a.skill.get(s) || 0), 0));
    if (own1(s)) adds.forEach((a, i) => { if (a.skill.get(s)) parts[i].push(line(a.skill.get(s), s.replace(/_/g, ' '))); }); if (b && b.keep && own1(s)) worn.push(line(b.keep, b.word)); }
  if (allSkills) for (const s of R20_SKILLS) if (!fixed.includes(s)) bonus(s + '_bonus', adds.map(a => a.all)); // the word "skills" reaches the ones never filled in, too
  if (allSkills) adds.forEach((a, i) => { if (a.all) parts[i].push(line(a.all, 'skills')); });
  add('ac_touch_items', sum('touch')); add('ac_flatfooted_items', sum('flat')); for (const p of ['caster1_', 'caster2_']) add(p + 'dc_misc', sum(p + 'dc_misc')); add('class1_bab', int(last.A.bab) - int(first.A.bab));
  const rows = steps.map((x, i) => ({ key: x.key, n: x.n, mods: parts[i].join('; ') })); if (worn.length) rows.unshift({ key: 'worn', n: 'Worn items', mods: worn.join('; ') });
  if (rows.length) put('buffs_display', [txt0('buffs_display').trim(), ...rows.map(r => r.n)].filter(Boolean).join(' • '));

  // conditions: the sheet's check boxes and what it derives from them
  if (conds.length) {
    const mine = conds.map(r20CondKey), times = k => k === 'energy_drained' ? Math.max(1, mine.includes(k) ? +P.neg || 1 : get0('condition_' + k)) : 1, is = (l, flag) => l.some(k => (R20_COND[k] || {})[flag]) ? 1 : 0;
    for (const k of mine) put('condition_' + k, k === 'energy_drained' ? times(k) : 1);
    for (const f of R20_COND_SUMS) add(f + '_condition', mine.reduce((t, k) => t + ((R20_COND[k] || {})[f] || 0) * times(k), 0));
    const all = [...held, ...mine]; if (is(mine, 'noDex')) put('ac_condition_nobonus', 1); if (is(mine, 'noDexCheck')) put('dexterity_condition_nobonus', 1);
    if (is(mine, 'half') || is(mine, 'noMove')) { put('speed_condition', 1); if (is(all, 'half')) { put('speed_condition_multiplier', 0.5); } if (is(all, 'noRun')) put('speed_condition_norun', 1); if (is(all, 'noMove')) put('speed_condition_nospeed', 1); }
    for (const [f, l] of Object.entries(R20_COND_NOTES)) { const t = mine.map(k => l[k] && `${cap(k)}: ${l[k]}`).filter(Boolean); if (t.length) put(f, [txt0(f).trim(), ...t].filter(Boolean).join('; ')); }
    put('conditions_display', [txt0('conditions_display').trim(), ...conds.map(n => n + (n === 'Energy drained' ? ` (${times('energy_drained')})` : ''))].filter(Boolean).join(' • '));
  }

  // every total by the difference the sheet's own sums give
  const sums = r20SheetSums(get, txt, skills), diff = k => (sums[k] || 0) - (old[k] || 0);
  for (const k of Object.keys(sums)) if (diff(k) && (values[k] || !/_(half|oneandahalf)_mod$|^speed_run$/.test(k))) put(k, get0(k) + diff(k));
  if (diff('bab')) { const l = []; for (let x = get('bab'); !l.length || x > 0; x -= 5) l.push(x); put('bab_multi', l.join(',')); }
  for (const [k, by] of [['cmb_multi', 'cmb_mod'], ['melee_multi', 'melee_mod'], ['ranged_multi', 'ranged_mod']]) if (values[k] && diff(by)) put(k, txt0(k).replace(/-?\d+/g, x => +x + diff(by)));
  if (diff('hp_mod')) { const n = diff('hp_mod'), v = get('hp_mod'); put('hp_mod_flag', v > 0 ? 2 : v < 0 ? 1 : 0); out.hp = [S(get0('hp') + n), S(int((values.hp || [])[1]) + n)]; }

  // defenses, senses, other ways to move: what is new is added to the text
  const pieces = (k, by) => { const a = S(first.A[k]).split(by), b = S(last.A[k]).split(by).filter(x => x && !a.includes(x) && !txt0(k).includes(x)); if (b.length) put(k, [txt0(k).trim(), ...b].filter(Boolean).join(by)); };
  for (const k of ['dr', 'resist', 'immune', 'senses']) pieces(k, ', '); for (const k of ['fortitude_notes', 'reflex_notes', 'will_notes', 'ac_notes', 'misc_notes']) pieces(k, '; ');
  for (const m of last.R.moves || []) { if (((first.R.moves || []).find(x => x.mode === m.mode) || {}).ft === m.ft) continue;
    if (m.mode === 'fly') put('speed_fly', m.ft); else if (/^(climb|swim)$/.test(m.mode)) { const k = 'speed_' + m.mode, base = Math.max(5, 5 * Math.floor(get('speed') / 20)); put(k, m.ft); put(k + '_bonus', m.ft - base - get0(k + '_misc')); } }

  // attacks: the row's own share, and the ready-made texts it rolls from
  const free = rowsOf('attacks'), plus = (k, n) => { if (n) put(k, /^\s*[+-]?\d*\s*$/.test(txt0(k)) ? get0(k) + n : `${txt0(k)}${sgn(n)}`); };
  const pair = new Map(); for (const a of first.atk) { const b = last.atk.find(x => x.n === a.n), row = free.find(r => !pair.has(r) && txt0(r + '_atkname') === a.n); if (b && row) pair.set(row, [a, b]); }
  const m = k => (last.mod[k] || 0) - (first.mod[k] || 0), dBab = int(last.A.bab) - int(first.A.bab);
  for (const r of free) {
    const [a, b] = pair.get(r) || [], f = k => txt0(`${r}_${k}`), type = f('atktype');
    if (a) { plus(r + '_atkmod', b.first - a.first - dBab - m(a.abil) - sum('attack_bonus')); if (f('dmgattr') === a.dmgattr) put(r + '_dmgattr', b.dmgattr); // Strength 10 has no ability in the row, 14 has
      plus(r + '_dmgmod', b.plus - a.plus - r20ModOf(last.mod, txt(r + '_dmgattr')) + r20ModOf(first.mod, f('dmgattr')) - sum('damage_bonus'));
      if (b.dice !== a.dice && f('dmgbase') === a.dice) put(r + '_dmgbase', b.dice);
      const was = a.notes.filter(x => !b.notes.includes(x)), is = b.notes.filter(x => !a.notes.includes(x)); if (was.length || is.length) put(r + '_notes', [...f('notes').split('; ').filter(x => x && !was.includes(x)), ...is].join('; ')); }
    const at = (all, k) => all[k + '_mod'] || 0, abil = k => at(sums, k) - at(old, k), hit = (/^bab/.test(type) ? diff('bab') : /^(cmb|melee|ranged)$/.test(type) ? diff(type + '_mod') : 0) + abil(f('atktype2')) + sum('attack_bonus') + (get(r + '_atkmod') - get0(r + '_atkmod')), hurt = at(sums, txt(r + '_dmgattr') || 'strength') - at(old, f('dmgattr') || 'strength') + sum('damage_bonus') + (get(r + '_dmgmod') - get0(r + '_dmgmod'));
    const dice = txt(r + '_dmgbase') !== f('dmgbase') && f('dmgbase'); if (!hit && !hurt && !dice) continue;
    const swap = t => dice ? t.split(dice + '+').join(txt(r + '_dmgbase') + '+') : t;
    for (const k of ['rollbase', 'rollbase_dmg', ...['', 1, 2, 3, 4, 5, 6].map(i => 'rollbase_atk' + i)]) if (f(k)) put(`${r}_${k}`, swap(f(k)).replace(/(-?\d+)\[TEMP\](?= \+ \(@\{attack_condition\})/g, (_, v) => `${+v + hit}[TEMP]`).replace(/(-?\d+)\[TEMP\](?= \+ @\{rollmod_damage\})/g, (_, v) => `${+v + hurt}[TEMP]`));
    for (const i of ['', 1, 2, 3, 4, 5, 6]) if (/\d/.test(f('atkbonusdisplay' + i))) put(`${r}_atkbonusdisplay${i}`, f('atkbonusdisplay' + i).replace(/[+-]\d+/, v => sgn(+v + hit)));
    if (/[+-]\d+/.test(f('atkdmgdisplay'))) put(r + '_atkdmgdisplay', swap(f('atkdmgdisplay')).replace(/^([^+-]*)([+-]\d+)/, (_, d, v) => d + sgn(+v + hurt)));
  }
  // spells: the save DC stands in the row and in the text it rolls
  for (let l = 0; l <= 9; l++) { const by = [1, 2].map(i => diff(`caster${i}_dc_level_${l}`)); if (by.some(Boolean)) for (const r of rowsOf('spell-' + l)) { const n = by[txt0(r + '_spellcaster') === '2' ? 1 : 0], was = txt0(r + '_spelldc'); if (!n || !/^\d+$/.test(was)) continue;
    put(r + '_spelldc', +was + n); if (txt0(r + '_rollcontent')) put(r + '_rollcontent', txt0(r + '_rollcontent').replace(`{{savedc=[[${was}]]}}`, `{{savedc=[[${+was + n}]]}}`)); } }

  const set = {}; for (const [k, v] of Object.entries(out)) set[k] = Array.isArray(v) ? v : [v, S((values[k] || ['', ''])[1])];
  return { set, rows: rows.map(({ key, n, mods }) => ({ key, n, f: { name: n, toggle: '1', mods, showmods: mods, 'options-flag': '0' } })) };
}
