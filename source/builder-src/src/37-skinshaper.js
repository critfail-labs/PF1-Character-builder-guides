/* ---------- skinshaper druid: skinshaping ----------
   Ultimate Intrigue pg. 26: alter self into Small and Medium humanoids instead of wild shape. A shape is one of wild shape's "fixed"
   forms (37-wild-shape.js), so its numbers, the sheet and the exports work as for every other form. The card's own part is in
   75-skinshaper-view.js; the player's choices are C.skin (blank(), 10-model.js): abil { druid level: ability } and, for the
   Gambit only, size, base { 4th-level ability: on } and pick { druid level: option id }.
   By the book the shapes come from the humanoid races' own traits (skinRace) and the table MORE_SHAPES, so a new race is a shape by itself.

   Gambit house rule (2026-12-26), only with C.gambit on: there is no race to turn into, she improves her own body
   (skinSelf). The bonuses to ability scores are untyped instead of enhancement (still +2 a step and at most +4 on one score), alter
   self's abilities are tick boxes, and of what the 8th, the 12th and the 16th level each list she has any one at a time (HOUSE_STEPS). */
const SKIN_ARCH = 'Skinshaper', SKIN_ABIL_AT = [6, 10, 14, 18], SKIN_CAP = 4;
const skinHouse = () => !!C.gambit;
/** What alter self gives from the start: feet for darkvision and swimming; low-light vision and scent as the shape has them. */
const SKIN_BASE = { dark: 60, swim: 30 };
/** Humanoids that are no player race (Bestiary 1), skill bonuses already at most +4: the same fields as skinRace() gives. */
const MORE_SHAPES = [
  { n: 'Boggard', size: 'Medium', land: 20, dark: 60, low: true, mv: { swim: 30 }, breath: true, skills: [['Perception', 4]], sometimes: ['+4 Acrobatics when jumping', '+4 Stealth in swamps'] },
  { n: 'Bugbear', size: 'Medium', land: 30, dark: 60, scent: true, skills: [['Intimidate', 4], ['Stealth', 4]] },
  { n: 'Gnoll', size: 'Medium', land: 30, dark: 60 },
  { n: 'Lizardfolk', size: 'Medium', land: 30, mv: { swim: 15 }, breath: true, skills: [['Acrobatics', 4]], atk: [[1, 'bite', '1d4'], [2, 'claws', '1d4']] },
].map(s => Object.assign({ mv: {}, traits: {}, skills: [], sometimes: [], atk: [] }, s));
/** Races that are no humanoids although their traits don't say so in words. */
const NOT_HUMANOID = new Set(['Being of Ib', 'Drow Noble', 'Gathlain', 'Ghoran', 'Naiad', 'Trox', 'Wyrwood', 'Wyvaran', 'Yaddithian']);
const OTHER_TYPE = /\b(outsiders?|monstrous humanoids?|aberrations?|are (?:plants|fey|undead|constructs|dragons))\b/i;
const SKIN_MEMORY = ['Defensive Training', 'Hatred', 'Poison Use', 'Stability', 'Weapon Familiarity']; // 12th level, by the trait's name; no race here has sneak attack
/** What a race offers a skinshaper, read from its standard traits; null when it is no Small or Medium humanoid. */
function skinRace(r) {
  const all = raceTraitsOf(r.n).filter(t => t.kind === 'standard');
  if (!all.length || r.gambit /* 22-gambit-races.js: a type of its own, and only at that table */ || !/^(Small|Medium)$/.test(r.size) || NOT_HUMANOID.has(r.n) || !all.some(t => /(?<!monstrous )humanoids? with/i.test(t.text || '')) && all.some(t => !/sense|resist|ward|constructed/i.test(t.n) && OTHER_TYPE.test(t.text || ''))) return null;
  const s = { n: r.n, size: r.size, land: r.speed || 30, dark: 0, low: false, scent: false, mv: {}, man: '', breath: false, aquatic: false, ferocity: '', traits: {}, skills: [], sometimes: [], atk: [], lang: '' };
  for (const t of all) {
    const x = t.text || '', bite = /bite attack(?: and (two) claw attacks)? that deals? (\d+d\d+)/i.exec(x);
    if (/^(superior )?darkvision$|senses/i.test(t.n)) { const ft = /(\d+)[- ]f(?:ee|oo)t/.exec(x); if (/darkvision|in the dark/i.test(x)) s.dark = Math.max(s.dark, ft ? +ft[1] : 60); }
    if (/^low-light vision/i.test(t.n) || (/senses/i.test(t.n) && /low-?light/i.test(x))) s.low = true;
    if (/\bscent\b/i.test(t.n) || /\bscent special ability/i.test(x)) s.scent = true;
    if (/holds? (?:its|their|her|his) breath/i.test(x)) s.breath = true;
    if (/aquatic subtype/i.test(x)) s.aquatic = true;
    if (/^(orc )?ferocity$/i.test(t.n)) s.ferocity = lc(t.n);
    if (SKIN_MEMORY.includes(t.n)) s.traits[t.n] = { text: x, fx: t.fx || '' };
    if (t.n === 'Languages') s.lang = (/speaking ([^.]+)\./.exec(x) || [])[1] || '';
    if (bite) s.atk.push([1, 'bite', bite[2]], ...(bite[1] ? [[2, 'claws', bite[2]]] : []));
    for (const [k, v] of Object.entries(t.mv || {})) if (/^(climb|fly|swim)$/.test(k)) { s.mv[k] = v; if (k === 'fly') s.man = t.mv.man || 'average'; }
    for (const e of parseEffects(t.fx || '')) if (e.t.startsWith('skill:') && e.v > 0 && !/^Has a/.test(e.src || '')) s.skills.push([e.t.slice(6), e.v]);
    const some = !t.fx && /\+(\d+) racial bonus on ((?:Acrobatics|Climb|Stealth|Perception|Handle Animal|Appraise|Survival)[^.]*)/.exec(x); if (some) s.sometimes.push(`+${Math.min(SKIN_CAP, +some[1])} ${some[2]}`);
  }
  return s;
}
let SKIN_SHAPES = null, SKIN_FOR = null;
/** Every shape, once per set of races: the ordinary ones first, then by name. */
function skinShapes() {
  if (SKIN_SHAPES && SKIN_FOR === D.races.length) return SKIN_SHAPES;
  const races = D.races.map(skinRace).filter(Boolean); SKIN_FOR = D.races.length;
  return SKIN_SHAPES = [...races, ...MORE_SHAPES.filter(m => !races.some(r => r.n === m.n))].sort((a, b) => a.n.localeCompare(b.n));
}
/* The options of one step for a shape: { id, n (what you read), and what it changes: mv, man, fx, or gives (words only) }. She has all of them. */
const SKIN_STEPS = [
  { at: 8, n: 'Humanoid ability', of: s => [
    ...[['fly', 'fly'], ['climb', 'climb'], ['swim', 'swim']].filter(([k]) => s.mv[k] && !(k === 'swim' && s.mv.swim <= SKIN_BASE.swim)).map(([k]) => ({ id: k, n: `${k} ${Math.min(60, s.mv[k])} ft.${k === 'fly' ? ` (${worseMan(s.man, 'good')})` : ''}`, mv: { [k]: Math.min(60, s.mv[k]) }, man: k === 'fly' ? worseMan(s.man, 'good') : '' })),
    s.dark > SKIN_BASE.dark && { id: 'dark', n: 'darkvision 90 ft.', dark: 90 },
    s.ferocity && { id: 'ferocity', n: s.ferocity }, s.breath && { id: 'breath', n: 'hold breath' }, s.aquatic && { id: 'aquatic', n: 'aquatic subtype and amphibious' }].filter(Boolean) },
  { at: 12, n: 'Racial memory', of: s => [...SKIN_MEMORY.filter(k => s.traits[k]).map(k => ({ id: lc(k), n: lc(k), fx: s.traits[k].fx, tip: s.traits[k].text })), ...(s.lang ? [{ id: 'languages', n: `languages: ${s.lang}` }] : [])] },
  { at: 16, n: 'Racial skill bonus', of: s => [...s.skills.map(([k, v]) => ({ id: k, n: `+${Math.min(SKIN_CAP, v)} ${k}`, fx: `skill:${k} racial +${Math.min(SKIN_CAP, v)}` })), ...s.sometimes.map(t => ({ id: t, n: t }))] },
];
/** The steps reached at druid level n for a shape: [{ at, n, options }]. */
const skinSteps = (s, n) => SKIN_STEPS.filter(x => n >= x.at).map(x => ({ at: x.at, n: x.n, options: x.of(s) }));
/* ----- the Gambit version: her own body, improved ----- */
/** Alter self's abilities, each a tick box: [key in C.skin.base, what you read, speed]. */
const HOUSE_BASE = [['dark', 'darkvision 60 ft.'], ['low', 'low-light vision'], ['scent', 'scent'], ['swim', 'swim 30 ft.', { swim: 30 }]];
/** One option of each list at a time; the first one is taken until the player picks. Options as in SKIN_STEPS. */
const HOUSE_STEPS = [
  { at: 8, n: 'Humanoid ability', of: () => [{ id: 'fly', n: 'fly 60 ft. (good)', mv: { fly: 60 }, man: 'good' }, { id: 'climb', n: 'climb 60 ft.', mv: { climb: 60 } }, { id: 'swim', n: 'swim 60 ft.', mv: { swim: 60 } }, { id: 'dark', n: 'darkvision 90 ft.' },
    ...['low-light vision', 'scent', 'ferocity', 'orc ferocity', 'hold breath'].map(n => ({ id: n, n })), { id: 'aquatic', n: 'aquatic subtype and amphibious' }] },
  { at: 12, n: 'Racial memory', of: () => ['sneak attack +2d6', 'defensive training', 'hatred', 'poison use', 'stability', 'weapon familiarity', 'racial languages'].map(n => ({ id: n, n })) },
  { at: 16, n: 'Racial skill bonus', of: () => ['Perception', ...allSkillNames().filter(k => k !== 'Perception')].map(k => ({ id: k, n: `+${SKIN_CAP} ${k}`, fx: `skill:${k} racial +${SKIN_CAP}` })) },
];
const houseSteps = n => HOUSE_STEPS.filter(x => n >= x.at).map(x => { const options = x.of(); return { at: x.at, n: x.n, options, used: options.find(o => o.id === C.skin.pick[x.at]) || options[0] }; });
/** The sizes to choose from, with alter self's bonus: Small, Medium and always her own size (first), so a Tiny character can stay Tiny.
    A size alter self doesn't name has no bonus of its own; what her race's size gives stays. */
const ALTER_SIZES = { Small: { Dex: 2 }, Medium: { Str: 2 } }, houseSizes = () => { const own = raceSizeName(); return { [own]: ALTER_SIZES[own] || {}, ...ALTER_SIZES }; };
const houseSize = () => houseSizes()[C.skin.size] ? C.skin.size : raceSizeName();
/** Her own body while skinshaping at druid level n: race, speed and natural armor stay (own). */
function skinSelf(n) {
  const base = HOUSE_BASE.filter(([k]) => C.skin.base[k]), used = houseSteps(n).map(x => x.used), size = houseSize();
  const words = [...base.filter(([k, , mv]) => !mv && !(k === 'dark' && used.some(o => o.id === 'dark'))).map(x => x[1]), 'Improved Unarmed Strike', ...used.filter(o => !o.mv && !o.fx).map(o => o.n)];
  return { at: 4, n: 'Skinshaping', kind: 'humanoid', size, spell: 'Alter Self', abil: houseSizes()[size], nat: 0, mv: Object.assign({}, ...base.map(x => x[2] || {}), ...used.map(o => o.mv || {})), man: (used.find(o => o.man) || {}).man || '',
    giant: true, own: true, monk: n - 3, atk: [], gives: [...new Set(words)], fx: [...skinAbilityFx(n), ...used.map(o => o.fx).filter(Boolean), ...words.map(skinSense).filter(Boolean)] };
}
/** "darkvision 60 ft." as an effect, so it stands among the senses; '' for what is no sense. */
const skinSense = t => { const m = /^(darkvision|low-light vision|scent)(?: (\d+) ft\.)?$/.exec(t); return m ? `sense:${m[1]} =${m[2] || 0}` : ''; };
/** The ability each +2 goes to: [{ at, a, can }]. Without a pick, or with one past +4, it is the spellcasting ability, then Constitution. */
function skinAbilities(n) {
  const got = {}, out = [];
  for (const at of SKIN_ABIL_AT.filter(l => n >= l)) { const can = ABIL.filter(a => (got[a] || 0) < SKIN_CAP), want = C.skin.abil[at], a = can.includes(want) ? want : ['Wis', 'Con', 'Dex'].find(x => can.includes(x)); got[a] = (got[a] || 0) + 2; out.push({ at, a, can }); }
  return out;
}
/** Those bonuses as effects: untyped under the house rule. */
function skinAbilityFx(n) { const got = {}; for (const { a } of skinAbilities(n)) got[a] = (got[a] || 0) + 2; return Object.entries(got).map(([a, v]) => `${a} ${skinHouse() ? 'untyped' : 'enhancement'} +${v}`); }
const skinOwnShape = s => C.race.mode === 'standard' && lc(C.race.std) === lc(s.n); // no ability bonus in a shape of her own race
/** One shape at druid level n, as a form with its own numbers. */
function skinForm(s, n) {
  const used = skinSteps(s, n).flatMap(x => x.options);
  const dark = Math.max(Math.min(SKIN_BASE.dark, s.dark), ...used.map(o => o.dark || 0)), mv = Object.assign(s.mv.swim ? { swim: Math.min(SKIN_BASE.swim, s.mv.swim) } : {}, ...used.map(o => o.mv || {}));
  return { at: 4, n: s.n, kind: 'humanoid', size: s.size, spell: 'Alter Self', abil: s.size === 'Small' ? { Dex: 2 } : { Str: 2 }, nat: 0, land: s.land, mv, man: (used.find(o => o.man) || {}).man || '', giant: true, monk: n - 3, atk: s.atk, skin: s,
    gives: [dark && `darkvision ${dark} ft.`, s.low && 'low-light vision', s.scent && 'scent', 'Improved Unarmed Strike', ...used.filter(o => !o.mv && !o.dark && !/^skill:/.test(o.fx || '')).map(o => o.n)].filter(Boolean),
    fx: [...(skinOwnShape(s) ? [] : skinAbilityFx(n)), ...used.map(o => o.fx).filter(Boolean)] };
}
/** Skinshaping for wildSource(): null without the archetype, `none` before 4th level. */
function skinSource() {
  const n = levelsIn('Druid', C.level); if (!n || !hasArch(SKIN_ARCH)) return null;
  if (n < 4) return { cls: 'Druid', none: 'Skinshaping starts at 4th level.', title: 'Skinshaping' };
  return { cls: 'Druid', n, kind: 'druid', uses: druidShapes(n, {}, wildLink()), base: n + wildLink(), says: [], rule: { title: 'Skinshaping', skin: true, kinds: [], fixed: skinHouse() ? [skinSelf(n)] : skinShapes().map(s => skinForm(s, n)) } };
}
/** The monk level a shape's unarmed strike counts as; 0 outside one. */
const skinMonk = () => (formNow() || {}).monk || 0;
/* ----- always on -----
   Under the house rule the form counts all the time (2027-01-02): formNow() (37-wild-shape.js) asks skinAlways(), so the sheet, Play, Roll20 and
   every export have its numbers. SKIN_OUT is a switch on the Play screen for the moment the form ends; only the numbers at the table follow it. */
const SKIN_OUT = 'Out of skinshaping';
/** Her druid level when the form is always on, otherwise 0. */
const skinHeld = () => { const n = skinHouse() && hasArch(SKIN_ARCH) ? levelsIn('Druid', C.level) : 0; return n >= 4 ? n : 0; };
const skinAlways = () => { const n = TABLE && TABLE.opts.includes(SKIN_OUT) ? 0 : skinHeld(); return n ? framed('skin form ' + n, () => fixedForm(skinSelf(n))) : null; };
