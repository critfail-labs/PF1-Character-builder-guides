/* ---------- Forge / Foundry VTT export (MathFinder 1e system) ----------
   The Forge (forge-vtt.com) hosts Foundry VTT games, so a Forge character is a Foundry actor of the "pf1" game system
   (gitlab.com/foundryvtt_pathfinder1e/foundryvtt-pathfinder1). Foundry reads a character from a JSON file: in the Actors
   sidebar, right-click a character and choose "Import Data", then pick the file (it replaces that actor's sheet, keeping
   its owners). foundryActorDoc(R) writes that file; foundryExport() saves it and shows the steps.

   Format: the actor document as Foundry exports it ({ name, type: 'character', system, items, prototypeToken, _stats }),
   in the shape of MF1 system 11.x (11.11 checked, December 2026; Foundry 12-13). MF1 12.0 (16 Dec 2026) moved skills
   and spellbooks into items of their own; it still reads this file, and the sheet then shows a "Migrate" button that
   converts it in one click.

   How the sheet is filled. Foundry works out its own totals from the items, so the file carries inputs, not totals:
   - Abilities: the score before racial and other bonuses (point buy, level increases, inherent) on the actor; racial
     modifiers as "racial" changes on the race item.
   - One class item per class, with Foundry's own BAB and save progressions where they match the class table (so
     Foundry's level-up works), else the table's number. Gestalt: Foundry adds every class, so on the side that loses a
     number (BAB, each save) the classes carry 0 for it, which leaves the better side's total. Hit points are written
     per class (manual hit points, Foundry's default): the hit die part only, as Foundry adds Con x Hit Dice itself.
   - Mythic: a mythic path class item (subtype mythic, its tier as level, bonus hit points per tier), the path
     abilities and mythic feats as items, and a "Mythic Power" item whose uses per day follow the tier.
   - Every bonus the builder applies (R.E) becomes a change on the item it comes from (feat, trait, gear, race,
     homebrew) with its bonus type, so Foundry's stacking and buffs work in play. Size bonuses to AC, attacks, CMB/CMD
     and Stealth are left to Foundry (it applies them from the size).
   - Armor and shields: their AC as the item's armor bonus, with the check penalty and max Dex as the builder works
     them out (armor training and mithral included). Weapons go to the inventory; each row of the Attacks table becomes
     an attack item (Combat tab) whose extra bonus is what Foundry doesn't add itself (Weapon Focus, masterwork,
     two-weapon penalties), so the to-hit and damage match.
   - Spells: the casters (up to three) as the primary, secondary and tertiary spellbooks (class, ability, prepared or spontaneous,
     caster level and spell level offsets for prestige classes), each spell as a spell item.
   - Homebrew: picked items as gear, soul kinds, boons and other abilities as features, with their effects as changes.
   - Last, fvTotals() works out what Foundry will show (its rules for abilities, BAB, saves, AC, CMB/CMD, initiative,
     hit points and skills) and any difference from the builder's number goes on one "Builder adjustments" feature as
     an untyped change named after the number, so the sheet opens with the builder's numbers. The test
     (tests/foundry.js) lists those adjustments; most characters need none.
   Left to Foundry: encumbrance from carried weight, slowing in medium and heavy armor (changeFlags say who isn't slowed), size modifiers (Stealth, Fly, AC,
   CMB/CMD: the builder's "Size:" effects are skipped), spells per day (Foundry's tables), domain slots. Pictures aren't carried (Foundry needs an uploaded
   file, not a picture inside the character file). */
const FV_VERSION = { system: '11.11', core: '13.351' };
const FV_ID_CHARS = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
const fvId = (n = 16) => { let s = ''; for (let i = 0; i < n; i++) s += FV_ID_CHARS[Math.floor(Math.random() * FV_ID_CHARS.length)]; return s; };
const FV_ABIL = { Str: 'str', Dex: 'dex', Con: 'con', Int: 'int', Wis: 'wis', Cha: 'cha' };
const FV_SIZE = { Fine: 'fine', Diminutive: 'dim', Tiny: 'tiny', Small: 'sm', Medium: 'med', Large: 'lg', Huge: 'huge', Gargantuan: 'grg', Colossal: 'col' };
const FV_SIZE_ORDER = ['fine', 'dim', 'tiny', 'sm', 'med', 'lg', 'huge', 'grg', 'col'];
// Foundry's size tables (pf1.config.sizeMods, sizeSpecialMods, sizeStealthMods), by FV_SIZE_ORDER
const FV_SIZE_MOD = [8, 4, 2, 1, 0, -1, -2, -4, -8], FV_SIZE_SPECIAL = [-8, -4, -2, -1, 0, 1, 2, 4, 8], FV_SIZE_STEALTH = [16, 12, 8, 4, 0, -4, -8, -12, -16], FV_SIZE_FLY = [8, 6, 4, 2, 0, -2, -4, -6, -8];
const FV_ALIGN = { LG: 'lg', NG: 'ng', CG: 'cg', LN: 'ln', N: 'tn', CN: 'cn', LE: 'le', NE: 'ne', CE: 'ce' };
const FV_SKILL = { Acrobatics: 'acr', Appraise: 'apr', Artistry: 'art', Bluff: 'blf', Climb: 'clm', Craft: 'crf', Diplomacy: 'dip', 'Disable Device': 'dev', Disguise: 'dis',
  'Escape Artist': 'esc', Fly: 'fly', 'Handle Animal': 'han', Heal: 'hea', Intimidate: 'int', 'Knowledge (arcana)': 'kar', 'Knowledge (dungeoneering)': 'kdu',
  'Knowledge (engineering)': 'ken', 'Knowledge (geography)': 'kge', 'Knowledge (history)': 'khi', 'Knowledge (local)': 'klo', 'Knowledge (nature)': 'kna',
  'Knowledge (nobility)': 'kno', 'Knowledge (planes)': 'kpl', 'Knowledge (religion)': 'kre', Linguistics: 'lin', Lore: 'lor', Perception: 'per', Perform: 'prf',
  Profession: 'pro', Ride: 'rid', 'Sense Motive': 'sen', 'Sleight of Hand': 'slt', Spellcraft: 'spl', Stealth: 'ste', Survival: 'sur', Swim: 'swm', 'Use Magic Device': 'umd' };
const FV_KNOW = ['kar', 'kdu', 'ken', 'kge', 'khi', 'klo', 'kna', 'kno', 'kpl', 'kre'];
// Foundry's default skill list: [ability, trained only, armor check penalty] (template.json, MF1 11.x)
const FV_SKILL_DEF = { acr: ['dex', 0, 1], apr: ['int', 0, 0], art: ['int', 0, 0], blf: ['cha', 0, 0], clm: ['str', 0, 1], crf: ['int', 0, 0], dip: ['cha', 0, 0], dev: ['dex', 1, 1],
  dis: ['cha', 0, 0], esc: ['dex', 0, 1], fly: ['dex', 0, 1], han: ['cha', 1, 0], hea: ['wis', 0, 0], int: ['cha', 0, 0], kar: ['int', 1, 0], kdu: ['int', 1, 0], ken: ['int', 1, 0],
  kge: ['int', 1, 0], khi: ['int', 1, 0], klo: ['int', 1, 0], kna: ['int', 1, 0], kno: ['int', 1, 0], kpl: ['int', 1, 0], kre: ['int', 1, 0], lin: ['int', 1, 0], lor: ['int', 1, 0],
  per: ['wis', 0, 0], prf: ['cha', 0, 0], pro: ['wis', 1, 0], rid: ['dex', 0, 1], sen: ['wis', 0, 0], slt: ['dex', 1, 1], spl: ['int', 1, 0], ste: ['dex', 0, 1], sur: ['wis', 0, 0],
  swm: ['str', 0, 1], umd: ['cha', 1, 0] };
// builder bonus types -> Foundry's (pf1.config.bonusTypes); armor, shield and natural go to their own AC targets
const FV_TYPES = { enhancement: 'enh', resistance: 'resist', deflection: 'deflection', dodge: 'dodge', morale: 'morale', luck: 'luck', sacred: 'sacred', insight: 'insight',
  profane: 'profane', trait: 'trait', racial: 'racial', size: 'size', competence: 'competence', circumstance: 'circumstance', alchemical: 'alchemical', inherent: 'inherent', haste: 'haste', untyped: 'untyped' };
const FV_MOVE_SKILL = { climb: 'clm', swim: 'swm' }; // skills Foundry adds +8 racial to when the actor has that speed
const FV_STACKING = new Set(['untyped', 'untypedPerm', 'dodge', 'racial', 'circumstance']); // pf1.config.stackingBonusTypes
const FV_SCHOOL = { abjuration: 'abj', conjuration: 'con', divination: 'div', enchantment: 'enc', evocation: 'evo', illusion: 'ill', necromancy: 'nec', transmutation: 'trs', universal: 'uni' };
const FV_TRAIT_TYPES = ['combat', 'magic', 'faith', 'social', 'campaign', 'cosmic', 'equipment', 'exemplar', 'faction', 'family', 'mount', 'race', 'region', 'religion', 'drawback'];
const FV_OCCULT = new Set(['psychic', 'mesmerist', 'occultist', 'spiritualist', 'medium']);
const FV_MYTHIC_HP = { Archmage: 3, Champion: 5, Guardian: 5, Hierophant: 4, Marshal: 4, Trickster: 4 }; // bonus hit points per tier (Mythic Adventures)
const FV_DMG = { S: 'slashing', P: 'piercing', B: 'bludgeoning' };
// Foundry's class progressions (pf1.config.classBABFormulas / classSavingThrowFormulas, whole numbers)
const FV_BAB = { high: n => n, med: n => Math.floor(n * 0.75), low: n => Math.floor(n / 2) };
const FV_SAVE = { base: { high: n => 2 + Math.floor(n / 2), low: n => Math.floor(n / 3) }, prestige: { high: n => Math.floor((1 + n) / 2), low: n => Math.floor((1 + n) / 3) } };

const fvTag = s => S(s).replace(/[^A-Za-z0-9 ]+/g, ' ').trim().split(/\s+/).map((w, i) => i ? w.charAt(0).toUpperCase() + w.slice(1).toLowerCase() : w.toLowerCase()).join('');
const fvSlug = s => lc(S(s)).replace(/[^a-z0-9]+/g, '').slice(0, 24) || 'x';
const fvHtml = t => S(t).trim().split(/\n\s*\n/).filter(Boolean).map(p => `<p>${esc(p).replace(/\n/g, '<br>')}</p>`).join('');
const fvAbilityType = n => (/\((Ex|Su|Sp)\b/i.exec(S(n)) || [, 'na'])[1].toLowerCase();
/** A Foundry change (ItemChange): an add of `v` to `target` with a bonus type. */
const fvChange = (target, type, v, flavor) => ({ _id: fvId(8), formula: String(v), operator: 'add', target, type: type || 'untyped', priority: 0, value: 0, flavor: S(flavor) });

/** Builder skill name -> { key, sub } (sub: the subskill's name for Craft, Perform, Profession, Artistry and Lore) */
function fvSkillKey(n) {
  if (FV_SKILL[n]) return { key: FV_SKILL[n], sub: null };
  const m = /^(Craft|Perform|Profession|Artistry|Lore) \((.+)\)$/.exec(n);
  return m ? { key: FV_SKILL[m[1]], sub: m[2] } : null;
}
const fvSkillPath = (k, sub) => sub ? `${k}.${fvSlug(sub)}` : k;

/** Which Foundry change targets one builder effect goes to: [{ target, type }] or [] if Foundry has no such target. */
function fvTargets(e) {
  const t = S(e.t), ty = FV_TYPES[e.type] || 'untyped';
  if (FV_ABIL[t]) return [{ target: FV_ABIL[t], type: ty }];
  if (t === 'ac') {
    if (e.type === 'armor') return [{ target: 'aac', type: 'base' }];
    if (e.type === 'shield') return [{ target: 'sac', type: /^Feat: /.test(e.src) ? 'untyped' : 'base' }]; // Shield Focus adds to the shield
    if (e.type === 'natural') return [{ target: 'nac', type: /^Gear: /.test(e.src) ? 'enh' : 'base' }];
    if (ty === 'untyped' && e.v > 0) return [{ target: 'ac', type: ty }, { target: 'cmd', type: ty }]; // monk Wisdom: Foundry doesn't carry untyped AC to CMD
    return [{ target: 'ac', type: ty }];
  }
  const simple = { fort: 'fort', ref: 'ref', will: 'will', saves: 'allSavingThrows', init: 'init', cmb: 'cmb', cmd: 'cmd', attack: 'attack', damage: 'damage', speed: 'landSpeed',
    hp: 'mhp', skills: 'skills', concentration: 'concentration', cl: 'cl' }[t];
  if (simple) return [{ target: simple, type: ty }];
  let m = /^spelldc(?::(\w+))?$/.exec(t);
  if (m) return m[1] ? (FV_SCHOOL[lc(m[1])] ? [{ target: 'dc.school.' + FV_SCHOOL[lc(m[1])], type: ty }] : []) : [{ target: 'dc', type: ty }];
  m = /^skill:(.+)$/.exec(t);
  if (m) {
    if (m[1] === 'Knowledge') return FV_KNOW.map(k => ({ target: 'skill.' + k, type: ty }));
    const s = fvSkillKey(m[1]); if (!s) return [];
    if (s.sub) return [{ target: `skill.${s.key}.${fvSlug(s.sub)}`, type: ty }];
    return [{ target: 'skill.' + s.key, type: ty }]; // a whole skill (Craft) spreads to its subskills in Foundry, as in the builder
  }
  return [];
}

/** Class item progressions: Foundry's named one when it gives the class table's number at every level held, else 'custom'. */
function fvProgression(c, n, col, kind) {
  const rows = []; for (let l = 1; l <= n; l++) { const r = progRow(c, l); if (r) rows.push(col === 1 && BAB_FULL[c] && BAB_FULL[c]() ? l : r[col]); }
  const F = col === 1 ? FV_BAB : FV_SAVE[kind === 'prestige' ? 'prestige' : 'base'];
  for (const [k, f] of Object.entries(F)) if (rows.every((v, i) => f(i + 1) === v)) return { type: k, value: rows[n - 1] || 0 };
  return { type: 'custom', value: rows[n - 1] || 0 };
}

/* ---- the actor document ---- */
function foundryActorDoc(R) {
  const items = [], bySrc = new Map(), L = C.level, held = heldClasses();
  const item = (type, name, system, extra) => { const it = Object.assign({ _id: fvId(), name: S(name) || 'Unnamed', type, img: FV_IMG[type] || 'icons/svg/item-bag.svg', system, effects: [], flags: {}, sort: items.length * 100 }, extra || {}); items.push(it); return it; };
  const feature = (name, subType, desc, more) => item('feat', name, Object.assign({ description: { value: desc }, subType, abilityType: fvAbilityType(name), changes: [], tags: [] }, more || {}));
  const own = (src, it) => { if (src && !bySrc.has(src)) bySrc.set(src, it); return it; };
  // abilities: the score before racial and other bonuses
  const abilities = {}, raceCh = [];
  for (const a of ABIL) { const base = R.abil[a].parts.filter(p => p.type === 'base'), race = base.filter(p => p.src === 'Race').reduce((t, p) => t + p.v, 0);
    abilities[FV_ABIL[a]] = { value: base.reduce((t, p) => t + p.v, 0) - race, damage: 0, drain: 0, userPenalty: 0 };
    if (race) raceCh.push(fvChange(FV_ABIL[a], 'racial', race, 'Racial modifier')); }
  // race and racial traits
  const sizeName = sizeNameNow(), custom = C.race.mode === 'custom', rec = custom ? null : RACE.get(lc(C.race.std)) || {};
  const raceName = custom ? C.race.name || 'Custom race' : C.race.std, landBase = (R.speed.parts.find(p => p.type === 'base') || {}).v || 30;
  own('Race: ' + raceName, item('race', raceName, { description: { value: fvHtml(custom ? C.race.special : '') }, size: FV_SIZE[sizeName] || 'med',
    speeds: { land: landBase }, creatureTypes: [lc(raceQ('type') || (custom ? '' : rec.type) || 'humanoid').replace(/\s+/g, '')], creatureSubtypes: raceQ('subtype') ? [S(raceQ('subtype')).replace(/\s*subtype$/i, '')] : [],
    changes: raceCh }));
  // classes
  const sides = gestaltOn() ? [0, 1].map(s => sideClasses(s)) : null;
  const sideOf = c => sides ? (sides[0].some(([x]) => x === c) ? 0 : 1) : 0;
  const bs = baseAt(), win = {}; // gestalt: the side whose total counts for each number
  if (bs.sides) for (const k of ['bab', 'fort', 'ref', 'will']) win[k] = bs.sides[0][k] >= bs.sides[1][k] ? 0 : 1;
  const hpBy = fvClassHp(R), clsItems = {}, cskills = new Set();
  for (const [c, n] of held) { const cl = CLS(c) || {}, kind = cl.kind === 'prestige' ? 'prestige' : 'base', fav = isFavored(c) && kind === 'base';
    const prog = col => { const p = fvProgression(c, n, col, kind), k = ['', 'bab', 'fort', 'ref', 'will'][col];
      if (bs.sides && win[k] !== sideOf(c)) return { type: 'custom', value: 0, gestalt: true }; return p; };
    const bab = prog(1), sv = { fort: prog(2), ref: prog(3), will: prog(4) };
    const ck = {}; for (const s of fvClassSkills(classSkillsOf(c, n))) { ck[s] = true; cskills.add(s); }
    const gNote = bs.sides ? `<p><b>Gestalt</b> (${sideOf(c) ? 'second' : 'first'} side). Foundry adds every class, so this class carries 0 for ${['bab', 'fort', 'ref', 'will'].filter(k => win[k] !== sideOf(c)).map(k => ({ bab: 'BAB', fort: 'Fortitude', ref: 'Reflex', will: 'Will' })[k]).join(', ') || 'nothing'}: the other side's number is the better one.</p>` : '';
    const cp = classProf(c), prof = { simple: cp.simple, martial: cp.martial, armor: [...cp.armor] };
    clsItems[c] = item('class', c, { description: { value: gNote + fvHtml(r20Text(cl.text).split('\n\n').slice(0, 2).join('\n\n')) }, subType: kind, tag: fvTag(c), level: n,
      hd: classHd(c) || 8, hp: hpBy[c] || 0, bab: bab.type, babFormula: bab.type === 'custom' ? String(bab.value) : '', skillsPerLevel: classSkp(c) || 2,
      savingThrows: Object.fromEntries(Object.entries(sv).map(([s, p]) => [s, p.type === 'custom' ? { value: 'custom', custom: String(p.value) } : { value: p.type }])),
      fc: { hp: { value: fav ? fcbCount('hp', L, c) : 0 }, skill: { value: fav ? fcbCount('skill', L, c) : 0 }, alt: { value: fav ? fcbAltCount(c) : 0, notes: '' } }, classSkills: ck, changes: [],
      links: { classAssociations: [] }, armorProf: fvArmorProf(prof), weaponProf: fvWeaponProf(prof) }); }
  // mythic path (R.mythic from the Mythic tab)
  const MY = R.mythic && R.mythic.tier ? R.mythic : null;
  if (MY) {
    const path = S(MY.path || 'Mythic');
    item('class', path, { description: { value: `<p>Mythic tier ${MY.tier}. Surge ${esc(S(MY.surge))}; mythic power ${MY.power} per day.</p>` }, subType: 'mythic', tag: 'mythic' + fvTag(path).replace(/^./, x => x.toUpperCase()),
      level: MY.tier, hd: FV_MYTHIC_HP[path] || 0, hp: MY.hp || 0, bab: 'custom', babFormula: '0', skillsPerLevel: 0,
      savingThrows: { fort: { value: 'custom', custom: '0' }, ref: { value: 'custom', custom: '0' }, will: { value: 'custom', custom: '0' } }, classSkills: {}, changes: [] });
    feature('Mythic Power', 'classFeat', srcHtml(mythicSource('General mythic feature', 1, path)) + `<p>Uses per day: 3 + 2 × tier (${MY.power}). Surge: ${esc(S(MY.surge))}.</p>`, { associations: { classes: [path] },
      uses: { value: MY.power, per: 'day', maxFormula: '3 + 2 * @details.mythicTier', rechargeFormula: '' } });
    for (const f of MY.features || []) {
      const fn = S(f.n || f), g = MYTHIC_FEATURES.find(x => x[1] === fn);
      const it = feature(fn, 'classFeat', srcHtml(mythicSource(g ? 'General mythic feature' : 'Mythic path feature', g ? g[0] : fn === ((D.mythic_paths || {})[path] || {}).last ? 10 : 1, path)) + fvHtml(S(f.text || (g ? g[2] : ''))), { associations: { classes: [path] }, tags: ['mythic'] });
      if (/^amazing initiative$/i.test(S(f.n || f))) it.system.changes.push(fvChange('init', 'untyped', '@details.mythicTier', 'Amazing Initiative')); // R.init has it (30-calc.js)
    }
    for (const a of MY.abilities || []) feature(S(a.n || a), 'classFeat', srcHtml(mythicSource('Mythic path ability', a.tier, a.path || path)) + fvHtml(S(a.text || r20Text((mythAbilRec(S(a.n || a)) || {}).text))), { associations: { classes: [path] }, tags: ['mythic'] });
  }
  // uses per day: a counter on the item they belong to (85-vtt-extras.js)
  const uses = exportUses(R), counter = u => u ? { uses: { value: u.left ?? u.v, per: u.day === false ? 'charges' : 'day', maxFormula: String(u.v), rechargeFormula: '' } } : {};
  // feats (and mythic feats not already chosen)
  const featNames = new Set();
  for (const f of exportFeats()) { featNames.add(lc(f.n)); const r = findFeat(f.n) || {}, u = uses.take('feat', f.n); // with Source lines (83-sources.js)
    const it = own('Feat: ' + f.n, feature(f.n, 'feat', fvHtml(featExportText(f, u)), { tags: f.mythic ? ['mythic'] : r.hb ? ['homebrew'] : [], ...counter(u) }));
    if (lc(f.n) === 'toughness') it.system.changes.push(fvChange('mhp', 'untypedPerm', 'max(3, @attributes.hd.total)', 'Toughness')); }
  if (MY) for (const n of MY.feats || []) if (!featNames.has(lc(n))) own('Feat: ' + n, feature(n, 'feat', fvHtml(featExportText({ n, mythic: true, src: mythicSource('Mythic feat', '', MY.path) })), { tags: ['mythic'] }));
  // traits
  for (const t of C.traits) { const u = uses.take('trait', t.n), r = TRAIT.get(lc(t.n)) || {}, cat = lc((/\((\w+)\)/.exec(S(r.cat)) || [, S(r.cat)])[1]);
    own('Trait: ' + t.n, feature(t.n, 'trait', fvHtml(r20TraitText(t, u)), { ...counter(u), traitType: FV_TRAIT_TYPES.includes(cat) ? cat : /drawback/i.test(S(r.cat)) ? 'drawback' : '' })); }
  // homebrew: abilities (soul kinds, boons...) and items
  const hbNames = new Set();
  for (const r of hbAbilityRows()) { hbNames.add(lc(r20Clean(r.e.n)));
    own('Homebrew: ' + r.e.n, feature(r.e.n, 'misc', srcHtml(homebrewSource(r)) + fvHtml(homebrewText(r)), { tags: ['homebrew'], ...(r.e.type === 'power' ? counter(uses.take('power', r.e.n)) : {}) })); }
  for (const it of hbOn()) own(hbSrc(it), item('equipment', hbName(it), { description: { value: srcHtml('HOMEBREW item' + (it.pack && (it.pack.pack || it.pack.name) ? ' (pack: ' + (it.pack.pack || it.pack.name) + ')' : '')) + fvHtml(r20Text(it.text)) }, subType: 'wondrous', slot: 'slotless',
    equipped: hbInUse().includes(it), carried: true, quantity: 1, identified: true, changes: [], tags: ['homebrew'] }));
  // class features, archetypes, racial traits
  for (const f of r20Features({ uses })) { if (hbNames.has(lc(r20Clean(f.name)))) continue;
    if (f.cls) own(f.name, feature(f.name, 'classFeat', fvHtml(f.desc), { associations: { classes: [r20ClassName(f.cls)] }, ...counter(f.uses) }));
    else own('Race: ' + f.name, feature(f.name, f.kind === 'general' ? 'misc' : 'racial', fvHtml(f.desc), counter(f.uses))); }
  for (const b of creatureBlocks(R)) feature(b.title, 'misc', fvHtml(srcLine(b.src, b.text)), { tags: [lc(b.kind)] });
  const DF = exportDefenses(R);
  if (DF.other.length) feature('Bonuses that count only sometimes', 'misc', fvHtml(sometimesText(DF)));
  // gear: armor and shields, weapons, consumables, wondrous items, the rest as gear
  const armorIt = [];
  for (const g of C.gear.filter(g => !g.forComp)) { const r = findItem(g.item) || {}, grp = S(r.g), price = +g.market || 0, wt = gearWeight(g);
    const base = { description: { value: srcHtml(gearSource(g)) + fvHtml(r20Text(r.text)) + (g.note ? `<p><i>${esc(g.note)}</i></p>` : '') }, ...(isWandOrStaff(g) ? { uses: { value: chargesLeft(g), per: 'charges', maxFormula: String(chargesMax(g)), rechargeFormula: '' } } : counter(uses.items(S(g.item).trim())[0])), quantity: 1, weight: { value: wt }, price, equipped: gearWorn(g) || (!g.off && !!String(g.effects || '').trim()), /* a tool that gives a bonus counts from the pack; Foundry only counts equipped items */ carried: true, identified: true, changes: [] };
    let it;
    const acFx = R.E.filter(e => e.src === 'Gear: ' + g.item && e.t === 'ac' && ['armor', 'shield'].includes(e.type) && e.v != null);
    if ((/^armor-(light|medium|heavy|shield)$/.test(grp) && r.ac != null) || acFx.length) { // armor or shield: by its record, or by the AC it gives ("+2 Large full plate")
      const sh = grp ? grp === 'armor-shield' : acFx.some(e => e.type === 'shield'), acv = acFx.reduce((t, e) => t + e.v, 0) || (gearAcBonus(g) ?? parseInt(r.ac)) || 0;
      const weight = armorTypeOf(g) || (/^armor-(light|medium|heavy)$/.test(grp) ? grp.slice(6) : /full plate|half-plate|banded|splint|stoneplate|fortress plate/i.test(g.item) ? 'heavy' : /breastplate|chainmail|scale|hide|armored coat|kikko|mountain pattern/i.test(g.item) ? 'medium' : 'light');
      it = item('equipment', g.item, Object.assign(base, { subType: sh ? 'shield' : 'armor', equipmentSubtype: sh ? (/tower/i.test(g.item) ? 'towerShield' : /light|buckler/i.test(g.item) ? 'lightShield' : 'heavyShield') : weight + 'Armor',
        slot: sh ? 'shield' : 'armor', armor: { value: acv, dex: r.maxdex == null || r.maxdex === '' ? null : parseInt(r.maxdex), acp: Math.abs(parseInt(r.acp) || 0), enh: 0 }, spellFailure: parseInt(r.asf) || 0 }));
      armorIt.push(it); }
    else if (/^weapons-/.test(grp)) it = item('weapon', g.item, Object.assign(base, { subType: { 'weapons-simple': 'simple', 'weapons-martial': 'martial', 'weapons-exotic': 'exotic', 'weapons-firearm': 'exotic', 'weapons-heavy': 'exotic', 'weapons-ammo': 'misc' }[grp] || 'misc',
      weaponSubtype: /two-handed/i.test(S(r.cat)) ? '2h' : /light/i.test(S(r.cat)) ? 'light' : /ranged/i.test(S(r.cat)) ? 'ranged' : '1h', baseTypes: [S(r.n || g.item)], actions: [] }));
    else if (/^(potion|oil|scroll|wand|staff)\b/i.test(g.item)) it = item('consumable', g.item, Object.assign(base, { subType: lc((/^(potion|scroll|wand|staff)/i.exec(g.item) || [, 'potion'])[1]) }));
    else if (/^(wondrous|ring|rod|weapon-|armor-mod|special)/.test(grp) || r.slot) it = item('equipment', g.item, Object.assign(base, { subType: 'wondrous', slot: FV_SLOT[lc(S(r.slot))] || 'slotless' }));
    else if (S(g.effects).trim()) it = item('equipment', g.item, Object.assign(base, { subType: 'wondrous', slot: 'slotless' })); // has bonuses: Foundry applies changes of worn equipment
    else it = item('loot', g.item, Object.assign(base, { subType: 'gear' }));
    own('Gear: ' + g.item, it); }
  // armor check penalty and max Dex as the builder has them (armor training, mithral...) on the worn armor, else the shield
  const worn = armorIt.filter(i => i.system.equipped), main = worn.find(i => i.system.subType === 'armor') || worn[0];
  for (const i of worn) if (i !== main) { i.system.armor.acp = 0; i.system.armor.dex = null; }
  if (main) { main.system.armor.acp = Math.abs(R.acp || 0); main.system.armor.dex = R.maxdex == null ? null : R.maxdex; main.system.spellFailure = R.asf || 0; }
  // bonuses: each effect as a change on the item it comes from
  const other = feature('Bonuses from class features and other sources', 'misc', '<p>Bonuses the builder applies that come from class features, misc bonuses and other rules.</p>', { tags: ['builder'] });
  const racialSeen = Object.fromEntries((R.moves || []).filter(m => FV_MOVE_SKILL[m.mode]).map(m => ['skill.' + FV_MOVE_SKILL[m.mode], 8])); // Foundry's own +8 (moveSkillEffects, 19-race-body.js)
  for (const e of R.E) { if (e.v == null || e.bad) continue;
    if (e.src.startsWith('Flies with ')) continue; // Foundry counts maneuverability itself
    if (/^Size: /.test(e.src) && !FV_ABIL[e.t]) continue; // Foundry applies size to AC, attacks, CMB/CMD and Stealth itself
    if (/^Gear: /.test(e.src) && e.t === 'ac' && ['armor', 'shield'].includes(e.type) && armorIt.some(i => 'Gear: ' + i.name === e.src)) continue; // the armor item's own AC
    for (const tg of fvTargets(e)) {
      if (tg.type === 'racial') { const k = tg.target; if (racialSeen[k] != null && racialSeen[k] >= e.v) continue; racialSeen[k] = e.v; } // the builder doesn't stack racial bonuses
      const it = fvOwner(bySrc, e.src) || other; it.system.changes.push(fvChange(tg.target, tg.type, e.v, e.src)); } }
  if (!other.system.changes.length) items.splice(items.indexOf(other), 1);
  // attacks (Combat tab)
  const armorProf = [...new Set([...Object.values(clsItems).flatMap(i => i.system.armorProf), ...fvArmorProf({ armor: [...profHeld().armor] })])]; // from classes, and from feats and traits
  for (const a of fvAttacks(R, fvUntrained(items, armorProf))) item('attack', a.name, a.system);
  // spells
  const books = {};
  const BOOKS = ['primary', 'secondary', 'tertiary'];
  R.casterCalc.forEach((K, i) => { books[BOOKS[i]] = fvBook(K, R); });
  const bookOf = Object.fromEntries(R.casterCalc.map((K, i) => [K.ci.cls, BOOKS[i]]));
  for (const K of R.casterCalc) { const b = bookOf[K.ci.cls], book = bookWithBonus(K);
    for (const [lv, names] of Object.entries(book)) for (const n of (names || []).filter(Boolean)) { const s = r20SpellInfo(n, +lv, K); s.desc = srcLine(spellSource(K, n, +lv), s.desc); item('spell', s.name, fvSpell(s, b, K, n)); } }
  // the actor's system data
  const skills = fvSkills(R), senses = fvSenses(R.E);
  const moves = Object.fromEntries((R.moves || []).map(m => [m.mode, m.ft]));
  const story = S(C.backstory).trim();
  const system = {
    abilities,
    attributes: { hpAbility: 'con', cmbAbility: 'str', naturalAC: 0, ac: { normal: { ability: 'dex' }, touch: { ability: 'dex' }, flatFooted: {} }, cmd: { strAbility: 'str', dexAbility: 'dex' },
      sr: { formula: DF.sr ? String(DF.sr) : '' }, clCheck: false, saveNotes: DF.saves.map(c => c.txt).join('\n'), acNotes: DF.miss.join('\n'), cmdNotes: '', srNotes: '', attack: { meleeAbility: 'str', rangedAbility: 'dex' }, energyDrain: 0, quadruped: false,
      savingThrows: { fort: { base: 0, ability: 'con' }, ref: { base: 0, ability: 'dex' }, will: { base: 0, ability: 'wis' } },
      hp: { temp: 0, nonlethal: 0, offset: 0 }, wounds: { offset: 0 }, vigor: { temp: 0, offset: 0 }, init: { value: 0, ability: 'dex' },
      speed: { land: { base: landBase }, climb: { base: moves.climb || 0 }, swim: { base: moves.swim || 0 }, burrow: { base: moves.burrow || 0 }, fly: { base: moves.fly || 0, maneuverability: lc(S((R.moves || []).find(m => m.mode === 'fly') ? (R.moves.find(m => m.mode === 'fly').man || 'average') : 'average')) } },
      spells: { spellbooks: books } },
    details: { ...Object.fromEntries(['age', 'gender', 'height', 'weight'].map(k => [k, S(looks()[k])])), deity: S(C.deity), alignment: FV_ALIGN[C.alignment] || 'tn', xp: { value: 0 }, biography: { value: (story ? '<h3>Backstory</h3>' + fvHtml(story) : '') + [C.notes, ...tacticsExport()].filter(Boolean).map(t => fvHtml(t)).join('') },
      notes: { value: '' }, bonusFeatFormula: '', bonusSkillRankFormula: '', carryCapacity: { bonus: { user: 0 }, multiplier: { base: 1, user: 0 } } },
    skills,
    traits: { size: FV_SIZE[sizeName] || 'med', stature: isLong() ? 'long' : 'tall', senses, armorProf, weaponProf: [...new Set(Object.values(clsItems).flatMap(i => i.system.weaponProf))], languages: languagesKnown().map(fvLanguage), dr: { value: [], custom: DF.dr.join('; ') }, eres: { value: [], custom: DF.resist.join('; ') }, ...fvImmune(DF.immune) },
    currency: { pp: 0, gp: Math.max(0, Math.floor(R.wealth.left)), sp: 0, cp: 0 }, altCurrency: { pp: 0, gp: 0, sp: 0, cp: 0 },
  };
  for (const i of Object.values(clsItems)) { delete i.system.armorProf; delete i.system.weaponProf; }
  const doc = { name: C.name || 'Character', type: 'character', img: 'icons/svg/mystery-man.svg', system, items, effects: [], folder: null, flags: { pf1builder: { exported: new Date().toISOString(), level: L, gestalt: !!bs.sides } },
    prototypeToken: { name: C.name || 'Character', actorLink: true, disposition: 1 }, _stats: { systemId: 'pf1', systemVersion: FV_VERSION.system, coreVersion: FV_VERSION.core } };
  // class skills Foundry doesn't get from the class items (traits, class choices) and the differences from the builder's numbers
  const adj = feature('Builder adjustments', 'misc', '', { tags: ['builder'], classSkills: {}, changeFlags: { mediumArmorFullSpeed: R.speed.free.medium, heavyArmorFullSpeed: R.speed.free.heavy } }); // armor training, dwarves: Foundry slows for armor itself
  for (const n of allSkillNames()) { const s = R.skill[n], k = fvSkillKey(n); if (s && s.cs && k && !cskills.has(k.key)) { adj.system.classSkills[k.key] = true; cskills.add(k.key); } }
  fvReconcile(doc, fvWant(R), adj);
  if (!adj.system.changes.length && !Object.keys(adj.system.classSkills).length && !R.speed.free.medium && !R.speed.free.heavy) items.splice(items.indexOf(adj), 1);
  return doc;
}
const FV_IMG = { class: 'systems/pf1/icons/skills/yellow_37.jpg', race: 'systems/pf1/icons/races/human.jpg', feat: 'systems/pf1/icons/feats/athletic.jpg', spell: 'systems/pf1/icons/misc/magic-swirl.png',
  attack: 'systems/pf1/icons/items/weapons/longsword.png', weapon: 'systems/pf1/icons/items/weapons/longsword.png', equipment: 'systems/pf1/icons/items/inventory/backpack.jpg', loot: 'systems/pf1/icons/items/inventory/backpack.jpg', consumable: 'systems/pf1/icons/items/potions/minor-blue.jpg' };
const FV_SLOT = { head: 'head', headband: 'headband', eyes: 'eyes', shoulders: 'shoulders', neck: 'neck', chest: 'chest', body: 'body', belt: 'belt', wrists: 'wrists', hands: 'hands', ring: 'ring', feet: 'feet', none: 'slotless', slotless: 'slotless' };
/** The item an effect's source names (longest matching source first, so "Homebrew: X (style)" finds item X). */
function fvOwner(bySrc, src) {
  if (bySrc.has(src)) return bySrc.get(src);
  const m = /^Race: (.+?)(?: \(alternate trait\))?$/.exec(src); if (m && bySrc.has('Race: ' + m[1])) return bySrc.get('Race: ' + m[1]);
  let best = null, len = 0; for (const [k, it] of bySrc) if (/^(Homebrew|Race|Size): /.test(k) && src.startsWith(k) && k.length > len) { best = it; len = k.length; }
  if (!best && /^Size: /.test(src)) for (const it of bySrc.values()) if (it.type === 'race') return it;
  return best;
}
/** Class skill names -> Foundry keys ("Knowledge (all)", "Craft" and so on). */
function fvClassSkills(list) {
  const out = new Set();
  for (const n of list || []) { if (/^Knowledge( \(all\))?$/i.test(n)) FV_KNOW.forEach(k => out.add(k)); else { const k = fvSkillKey(n) || (FV_SKILL[S(n).replace(/\s*\(.*\)$/, '')] ? { key: FV_SKILL[S(n).replace(/\s*\(.*\)$/, '')] } : null); if (k) out.add(k.key); } }
  return [...out];
}
const fvArmorProf = p => !p ? [] : [...new Set((p.armor || []).map(a => /light/i.test(a) ? 'lgt' : /medium/i.test(a) ? 'med' : /heavy/i.test(a) ? 'hvy' : /tower/i.test(a) ? 'twr' : /shield|buckler/i.test(a) ? 'shl' : '').filter(Boolean))];
/** What Foundry itself takes off attack rolls and CMB for armor and shields the actor isn't proficient with (0 or less). */
const FV_ARMOR_PROF = { lightArmor: 'lgt', mediumArmor: 'med', heavyArmor: 'hvy', lightShield: 'shl', heavyShield: 'shl', towerShield: 'twr' };
const fvUntrained = (items, prof) => items.filter(i => i.type === 'equipment' && i.system.equipped !== false && ['armor', 'shield'].includes(i.system.subType) && !prof.includes(FV_ARMOR_PROF[i.system.equipmentSubtype])).reduce((t, i) => t - Math.abs(i.system.armor.acp || 0), 0);
const fvWeaponProf = p => !p ? [] : [...(p.simple ? ['sim'] : []), ...(p.martial ? ['mar'] : [])];
/** Hit points from hit dice per class (maximum at 1st level, then the way picked on the Class tab). */
function fvClassHp(R) {
  const out = {};
  for (let l = 1; l <= C.level; l++) { const d = hdAt(l), c = classesAt(l).find(x => classHd(x) === d) || classesAt(l)[0]; out[c] = (out[c] || 0) + R.hp.gain[l - 1]; }
  return out;
}
/** A language by Foundry's own key (its config.languages), a language it doesn't know as written. */
const FV_LANGUAGES = new Set(('aboleth abyssal aklo ancientosiriani hidden star tongue aquan auran hidden sunken empire boggard catfolk celestial common cyclops dark draconic druidic dwarven dziriak elderthing elven giant gnoll gnome goblin grippli grioth halfling hidden name 2 ib ignan infernal hidden ancient imperium kasatha hidden sultanate kuru lashunta migo munavri nagaji hidden sorrow prince orc hidden pharaoh land '
  + 'polyglot protean reptoid rougarou hidden name 739 samsaran sasquatch hidden name 372 shadowtongue shae skald sphinx strix sylvan syrinx hidden name 32 hidden law monitor tengu terran hidden sin empire tien treant triaxian undercommon vanaran hidden frontier vegepygmy vishkanya hidden eastern empire wayang yaddithian yithian').split(' '));
const fvLanguage = n => { const k = n === 'Dark Folk' ? 'dark' : lc(n).replace(/[^a-z]/g, ''); return FV_LANGUAGES.has(k) ? k : n; };
/** Immunities: energy types and conditions by Foundry's own keys, anything else as written. */
const FV_ENERGY = new Set(['fire', 'cold', 'electric', 'acid', 'sonic', 'force', 'negative', 'positive']), FV_COND = { poison: 'poison', disease: 'disease', bleed: 'bleed', blindness: 'blind', confusion: 'confuse', daze: 'daze', dazzled: 'dazzle', deafness: 'deaf', 'death effects': 'deathEffects', 'energy drain': 'energyDrain', exhausted: 'exhausted', exhaustion: 'exhausted', fatigue: 'fatigue', fatigued: 'fatigue', fear: 'fear', 'mind-affecting': 'mindAffecting', paralysis: 'paralyze', petrification: 'petrify', sickened: 'sicken', sleep: 'sleep', stun: 'stun' };
const fvImmune = list => { const e = t => t === 'electricity' ? 'electric' : t; return { di: list.map(e).filter(t => FV_ENERGY.has(t)), ci: list.filter(t => !FV_ENERGY.has(e(t))).map(t => FV_COND[t] || t) }; };
function fvSenses(E) {
  const s = { dv: { value: 0 }, ts: { value: 0 }, bs: { value: 0 }, bse: { value: 0 }, ll: { enabled: false, multiplier: { dim: 2, bright: 2 } }, ls: { value: 0 }, sid: false, tr: { value: 0 }, si: false, sc: { value: 0 }, custom: '' };
  const rest = [];
  for (const t of sheetSenses(E)) { const ft = +((/(\d+)\s*f/.exec(t) || [, 0])[1]);
    if (/darkvision/i.test(t)) s.dv.value = Math.max(s.dv.value, ft || 60); else if (/low-light/i.test(t)) s.ll.enabled = true;
    else if (/tremorsense/i.test(t)) s.tr.value = ft; else if (/blindsense/i.test(t)) s.bse.value = ft; else if (/blindsight/i.test(t)) s.bs.value = ft; else if (/scent/i.test(t)) s.sc.value = ft || 30; else rest.push(t); }
  s.custom = rest.join('; ');
  return s;
}
/** Skills: ranks, the ability used (when the builder's differs) and subskills for Craft, Perform, Profession, Artistry, Lore. */
function fvSkills(R) {
  const out = {};
  for (const [k, [ab, rt, acp]] of Object.entries(FV_SKILL_DEF)) out[k] = { ability: ab, rt: !!rt, acp: !!acp, rank: 0 };
  for (const n of allSkillNames()) { const s = R.skill[n], k = fvSkillKey(n); if (!s || !k) continue; const ab = FV_ABIL[s.a] || out[k.key].ability;
    if (k.sub) { (out[k.key].subSkills = out[k.key].subSkills || {})[fvSlug(k.sub)] = { name: k.sub, ability: ab, rank: s.r || 0, rt: out[k.key].rt, acp: out[k.key].acp }; }
    else Object.assign(out[k.key], { ability: ab, rank: s.r || 0 }); }
  return out;
}
/** One caster as a Foundry spellbook. */
function fvBook(K, R) {
  const SB = K.SB || {}, tag = fvTag(K.ci.cls), held = (heldClasses().find(([c]) => c === K.ci.cls) || [, 0])[1], m = R.mod[K.ca] || 0;
  const top = (SB.spd || {})[20] || (SB.spd || {})['20'] || [], levels = top.filter(x => x != null).length, has0 = top[0] != null;
  const casterType = levels >= 9 ? 'high' : levels >= 6 ? 'med' : 'low';
  const fx = t => stack(R.E.filter(e => e.t === t && e.v != null).map(e => ({ type: e.type, v: e.v }))); // these are changes on their items already
  const lvOff = (K.ci.lv || held) - held, clOff = K.cl - (held + lvOff) - fx('cl');
  const concOff = K.conc ? K.conc.total - K.cl - m - fx('concentration') : 0, dcOff = K.dcBase - 10 - m - fx('spelldc');
  // archetypes with fewer spells per day (14-casting-archetypes.js): the difference from the class's own table
  const own = CLS(K.ci.cls), changed = castingRows(K.ci.cls).some(r => r.slots), fewer = l => { const a = changed && K.spd[l], b = ((own.spd || {})[K.ci.lv] || [])[l - own.spd_from]; return a && typeof a.base === 'number' && a.base !== b ? String(a.base - b) : ''; };
  return { name: r20ClassName(K.ci.cls), inUse: true, class: tag, ability: FV_ABIL[K.ca] || 'int', casterType, spellPreparationMode: lc(K.ci.cls) === 'arcanist' ? 'hybrid' : SB.spont ? 'spontaneous' : 'prepared',
    psychic: FV_OCCULT.has(lc(SB.list)), arcaneSpellFailure: K.ci.kind === 'arcane' && !/^(bard|skald|bloodrager|magus|hunter)$/i.test(K.ci.cls), hasCantrips: has0,
    autoSpellLevelCalculation: true, autoSpellLevels: true, cl: { formula: clOff ? String(clOff) : '', autoSpellLevelCalculationFormula: lvOff ? String(lvOff) : '' },
    concentrationFormula: concOff ? String(concOff) : '', concentrationNotes: '', clNotes: '', baseDCFormula: '10 + @sl + @ablMod' + (dcOff ? (dcOff > 0 ? ' + ' : ' - ') + Math.abs(dcOff) : ''),
    spellPoints: { useSystem: false, value: 0, maxFormula: '', restoreFormula: '' }, castPerDayAllOffsetFormula: '', preparedAllOffsetFormula: '', spellSlotAbilityBonusFormula: '', domainSlotValue: 1,
    spells: Object.fromEntries([0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(l => ['spell' + l, { castPerDayOffsetFormula: fewer(l), preparedOffsetFormula: '' }])) };
}
/** One spell as a Foundry spell item. */
function fvSpell(s, book, K, raw) {
  const comp = S(s.components), times = +((/\(x(\d+)\)\s*$/.exec(S(raw)) || [, 1])[1]);
  const rng = lc(S(s.range)), units = /^personal|^you\b/.test(rng) ? 'personal' : /^touch/.test(rng) ? 'touch' : /^close/.test(rng) ? 'close' : /^medium/.test(rng) ? 'medium' : /^long/.test(rng) ? 'long' : /^unlimited/.test(rng) ? 'unlimited' : /\d+\s*(ft|feet)/.test(rng) ? 'ft' : rng ? 'spec' : '';
  const saveType = /fort/i.test(s.save) ? 'fort' : /ref/i.test(s.save) ? 'ref' : /will/i.test(s.save) ? 'will' : '';
  const action = { _id: fvId(), name: 'Cast', actionType: s.saves && saveType ? 'spellsave' : 'other', activation: { type: /standard/i.test(s.castTime) ? 'standard' : /swift/i.test(s.castTime) ? 'swift' : /immediate/i.test(s.castTime) ? 'immediate' : /full-round/i.test(s.castTime) ? 'full' : /round/i.test(s.castTime) ? 'round' : /minute/i.test(s.castTime) ? 'minute' : /hour/i.test(s.castTime) ? 'hour' : 'standard', cost: 1 },
    range: { units, value: units === 'ft' ? (/(\d+)/.exec(rng) || [, ''])[1] : units === 'spec' ? S(s.range) : '' }, duration: { value: S(s.duration), units: S(s.duration) ? 'spec' : '' },
    target: { value: S(s.target) }, area: S(s.area), effect: S(s.effect), save: { type: saveType, description: S(s.save), dc: s.dcMore ? S(s.dcMore) : '' } }; // the DC here adds to the book's: a trait that helps this spell
  return { description: { value: fvHtml(s.desc) }, level: s.lvl, clOffset: s.clMore || 0, school: FV_SCHOOL[lc(s.school)] || '', subschool: s.subschool ? [s.subschool] : [], descriptors: s.descriptor ? S(s.descriptor).split(/,\s*/) : [],
    components: { value: '', verbal: /\bV\b/.test(comp), somatic: /\bS\b/.test(comp), thought: /\bT\b/.test(comp), emotion: /\bE\b/.test(comp), material: /\bM\b/.test(comp), focus: /\bF\b/.test(comp), divineFocus: /\bDF\b/.test(comp) ? 1 : 0 },
    materials: { value: (/M(?:\/DF)? \(([^)]*)\)/.exec(comp) || [, ''])[1], focus: '', gpValue: 0 }, spellbook: book, preparation: { value: times, max: times },
    sr: !/^no/i.test(S(s.sr)), actions: [action], learnedAt: { class: { [fvTag(K.ci.cls)]: s.lvl } } };
}
/** The Attacks table as Foundry attack items: what Foundry adds itself (BAB, ability, size, enhancement, attack and
    damage changes) is left out of the item's own bonus. */
function fvAttacks(R, untrained = 0) {
  return R.attacks.filter(x => x.label && x.its[0] !== 'auto').map(x => {
    const a = x.a || {}, w = x.w || {}, abil = lc(x.abil), enh = (x.parts.find(p => p.src === 'Enhancement') || {}).v || 0;
    const auto = new Set(['BAB', 'Size', 'Enhancement', 'Effects', ARMOR_UNTRAINED, x.abil]);
    const extra = x.parts.filter(p => !auto.has(p.src)).reduce((t, p) => t + p.v, 0) + (a.its ? x.its[0] - x.parts.reduce((t, p) => t + p.v, 0) : 0) + R.acpAttack - untrained; // a flurry starts above or below the usual bonus
    const d0 = x.dmgParts[0] || { v: 0 }, dmA = /^Dex/.test(d0.src) ? 'dex' : /^none/.test(d0.src) ? '' : 'str';
    const mult = a.mult ? a.mult : x.mult || 1;
    const dmgExtra = x.dmgParts.slice(1).filter(p => !['Enhancement', 'Effects'].includes(p.src)).reduce((t, p) => t + p.v, 0);
    const dice = /^(\d+d\d+(?:\s*\+\s*\d+d\d+)?)/.exec(S(x.dmg).trim()), cr = /(?:(\d+)-20)?\s*\/?\s*x(\d+)/.exec(S(x.crit)) || [];
    const reach = attackRange(x), ranged = reach.ranged, nat = /^nat/.test(a.hand || '') || !!a.natural;
    const its = x.its.filter(v => typeof v === 'number'), std = its.every((v, i) => v === its[0] - 5 * i) && its.length === Math.max(1, Math.ceil(R.bab / 5) || 1);
    const types = S(w.type).split(/\s*(?:or|and|\/|,)\s*/).map(t => FV_DMG[t.trim().toUpperCase()]).filter(Boolean);
    const action = { _id: fvId(), name: 'Attack', actionType: ranged ? 'rwak' : 'mwak', activation: { type: 'attack', cost: 1 }, range: { units: ranged ? 'ft' : 'melee', value: ranged && reach.ft ? S(reach.ft) : '' },
      ability: { attack: abil, damage: dmA, damageMult: mult, critRange: cr[1] ? +cr[1] : 20, critMult: cr[2] ? +cr[2] : 2 }, attackBonus: extra ? String(extra) : '',
      damage: { parts: [{ formula: (dice ? dice[1].replace(/\s+/g, '') : '0') + (dmgExtra ? (dmgExtra > 0 ? ' + ' : ' - ') + Math.abs(dmgExtra) : ''), types: types.length ? types : [] }], critParts: [], nonCritParts: [] },
      extraAttacks: std ? { type: 'standard', manual: [] } : { type: 'custom', manual: its.slice(1).map((v, i) => ({ _id: fvId(), name: `Attack ${i + 2}`, formula: String(v - its[0]) })) },
      held: a.hand === 'two' ? '2h' : a.hand === 'off' ? 'oh' : '1h', naturalAttack: { primary: a.hand !== 'nat2' }, notes: { effect: [], footer: [] } };
    return { name: x.label, system: { description: { value: `<p>Builder: ${esc(x.its.map(sgnS).join('/'))} to hit, ${esc(x.dmg)} damage, ${esc(x.crit)}.${x.prof === false ? ' Not proficient.' : ''}${optionLines(x).map(t => ' ' + esc(t) + '.').join('')}${S(x.a && x.a.note) ? ' ' + esc(x.a.note) : ''}</p>` },
      subType: nat ? 'natural' : 'weapon', enh: enh || null, masterwork: false, actions: [action], baseTypes: w.n ? [w.n] : [], changes: [], showInQuickbar: true } };
  });
}

/* ---- what Foundry will show, and the adjustments that make it the builder's numbers ---- */
/** Foundry's sum of changes: stacking types add up; for the others only the best bonus and the worst penalty count. */
function fvStack(list) {
  const best = {}, worst = {}; let t = 0;
  for (const c of list) { const v = c.v, ty = c.type || 'untyped'; if (FV_STACKING.has(ty)) { t += v; continue; }
    if (v > 0) best[ty] = Math.max(best[ty] || 0, v); else if (v < 0) worst[ty] = Math.min(worst[ty] || 0, v); }
  return t + Object.values(best).reduce((a, b) => a + b, 0) + Object.values(worst).reduce((a, b) => a + b, 0);
}
/** A change's number: plain numbers, or the few formulas this file writes (@attributes.hd.total, @details.mythicTier). */
function fvEval(f, V) {
  const s = S(f).replace(/@attributes\.hd\.total/g, V.hd).replace(/@details\.mythicTier/g, V.tier).replace(/\b(max|min|floor|ceil)\(/g, 'Math.$1(');
  if (!/^[\d\s+\-*/().,Mathmaxinflorcei]*$/.test(s)) return 0;
  try { return +Function('"use strict";return (' + s + ')')() || 0; } catch (e) { return 0; }
}
/** Foundry MF1 11.x totals for this actor document: abilities and modifiers, BAB, saves, AC, CMB/CMD, initiative, max HP, skills. */
function fvTotals(doc) {
  const sys = doc.system, its = doc.items, cls = its.filter(i => i.type === 'class'), V = { hd: cls.filter(i => i.system.subType !== 'mythic').reduce((t, i) => t + i.system.level, 0), tier: cls.filter(i => i.system.subType === 'mythic').reduce((t, i) => t + i.system.level, 0) };
  const live = i => !['weapon', 'equipment'].includes(i.type) || i.system.equipped !== false; // equipment changes count only when worn
  const ch = []; for (const i of its) if (live(i)) for (const c of i.system.changes || []) ch.push({ target: c.target, type: c.type, v: fvEval(c.formula, V) });
  const of = (...targets) => ch.filter(c => targets.includes(c.target));
  const T = { abil: {}, mod: {}, skill: {} };
  for (const [a, d] of Object.entries(sys.abilities)) { T.abil[a] = d.value + fvStack(of(a)); T.mod[a] = d.value == null ? 0 : Math.floor((T.abil[a] - 10) / 2); } // null: no such ability score (a mindless vermin's Int)
  const lvlOf = i => i.system.level || 0, sub = i => i.system.subType === 'prestige' ? 'prestige' : 'base';
  T.bab = cls.reduce((t, i) => t + (i.system.bab === 'custom' ? +i.system.babFormula || 0 : FV_BAB[i.system.bab] ? FV_BAB[i.system.bab](lvlOf(i)) : 0), 0) + fvStack(of('bab'));
  for (const [s, a] of [['fort', 'con'], ['ref', 'dex'], ['will', 'wis']]) T[s] = cls.reduce((t, i) => { const d = i.system.savingThrows[s] || {}; return t + (d.value === 'custom' ? +d.custom || 0 : (FV_SAVE[sub(i)][d.value] || (() => 0))(lvlOf(i))); }, 0) + T.mod[a] + fvStack(of(s, 'allSavingThrows'));
  const eq = its.filter(i => i.type === 'equipment' && i.system.equipped !== false && ['armor', 'shield'].includes(i.system.subType));
  const slot = k => eq.filter(i => i.system.subType === k);
  const armor = fvStack([...slot('armor').map(i => ({ type: 'base', v: (i.system.armor.value || 0) + (i.system.armor.enh || 0) })), ...of('aac')]);
  const shield = fvStack([...slot('shield').map(i => ({ type: 'base', v: (i.system.armor.value || 0) + (i.system.armor.enh || 0) })), ...of('sac')]);
  const natural = fvStack(of('nac')), mdex = eq.map(i => i.system.armor.dex).filter(v => Number.isFinite(v));
  const dex = mdex.length ? Math.min(T.mod.dex, ...mdex) : T.mod.dex, si = Math.max(0, FV_SIZE_ORDER.indexOf(sys.traits.size));
  const acAll = of('ac'), FF_TYPES = new Set(['deflection', 'circumstance', 'insight', 'luck', 'morale', 'profane', 'sacred']);
  T.ac = 10 + armor + shield + natural + dex + FV_SIZE_MOD[si] + fvStack(acAll);
  T.touch = 10 + dex + FV_SIZE_MOD[si] + fvStack(acAll) + fvStack(of('tac'));
  T.ff = 10 + armor + shield + natural + Math.min(0, dex) + FV_SIZE_MOD[si] + fvStack(acAll.filter(c => c.type !== 'dodge' && c.type !== 'haste')) + fvStack(of('ffac'));
  T.cmb = T.bab + T.mod.str + FV_SIZE_SPECIAL[si] + fvStack(of('attack')) + fvStack(of('cmb')) + fvUntrained(its, sys.traits.armorProf); // prepareCMB: attack bonuses count too
  T.cmd = 10 + T.bab + T.mod.str + T.mod.dex + FV_SIZE_SPECIAL[si] + fvStack([...of('cmd'), ...acAll.filter(c => c.type === 'dodge' || c.type === 'haste' || FF_TYPES.has(c.type) || c.v < 0)]);
  T.init = T.mod.dex + fvStack(of('init'));
  const flag = f => its.some(i => (i.system.changeFlags || {})[f]), body = slot('armor').map(i => i.system.equipmentSubtype);
  T.speed = sys.attributes.speed.land.base + fvStack(of('landSpeed'));
  if ((body.includes('heavyArmor') && !flag('heavyArmorFullSpeed')) || (body.includes('mediumArmor') && !flag('mediumArmorFullSpeed'))) T.speed = armorSpeed(T.speed);
  T.hp = cls.reduce((t, i) => t + (i.system.hp || 0) + (i.system.subType === 'base' ? (i.system.fc && i.system.fc.hp ? i.system.fc.hp.value : 0) : 0), 0) + T.mod.con * V.hd + fvStack(of('mhp'));
  const cs = new Set(); for (const i of its) for (const [k, on] of Object.entries(i.system.classSkills || {})) if (on) cs.add(k);
  const acp = ['armor', 'shield'].reduce((t, k) => t + Math.max(0, ...slot(k).map(i => i.system.armor.acp || 0)), 0);
  const spd = sys.attributes.speed, moveBonus = k => Object.entries(FV_MOVE_SKILL).some(([m, s]) => s === k && spd[m].base > 0) ? 8 : k === 'fly' && spd.fly.base > 0 ? MAN_FLY[spd.fly.maneuverability] || 0 : 0;
  const skillTot = (k, d, extraTargets) => moveBonus(k) + d.rank + T.mod[d.ability] + (cs.has(k) && d.rank > 0 ? 3 : 0) - (d.acp ? acp : 0) + (k === 'ste' ? FV_SIZE_STEALTH[si] : k === 'fly' ? FV_SIZE_FLY[si] : 0) + fvStack(of('skills', 'skill.' + k, ...extraTargets));
  for (const [k, d] of Object.entries(sys.skills)) { T.skill[k] = skillTot(k, d, ['skill.~' + k]); // "~": this skill only, not its subskills
    for (const [sk, sd] of Object.entries(d.subSkills || {})) T.skill[k + '.' + sk] = skillTot(k, Object.assign({ acp: d.acp }, sd), [`skill.${k}.${sk}`]); }
  return T;
}
/** The builder's numbers in fvTotals' shape. */
function fvWant(R) {
  const W = { abil: {}, skill: {} }; for (const a of ABIL) W.abil[FV_ABIL[a]] = R.abil[a].total;
  Object.assign(W, { bab: R.bab, fort: R.save.fort.total, ref: R.save.ref.total, will: R.save.will.total, ac: R.ac.total, touch: R.touch.total, ff: R.ff.total, cmb: R.cmb.total, cmd: R.cmd.total,
    init: R.init.total, speed: R.speed.total, hp: R.hp.main });
  for (const n of allSkillNames()) { const s = R.skill[n], k = fvSkillKey(n); if (s && k) W.skill[fvSkillPath(k.key, k.sub)] = s.total; }
  return W;
}
const FV_LABEL = { bab: 'BAB', fort: 'Fortitude', ref: 'Reflex', will: 'Will', ac: 'AC', touch: 'touch AC', ff: 'flat-footed AC', cmb: 'CMB', cmd: 'CMD', init: 'initiative', hp: 'hit points' };
/** Adds untyped changes to `adj` until fvTotals gives the builder's numbers W (fvWant). Abilities first (they move everything else),
    then BAB, then the rest; AC, touch and flat-footed each get their own target so one can move without the others. */
function fvReconcile(doc, W, adj) {
  const notes = [], add = (target, v, what) => { adj.system.changes.push(fvChange(target, 'untyped', v, 'Builder: ' + what)); notes.push(`${what} ${sgnS(v)}`); };
  let T = fvTotals(doc);
  for (const a of Object.keys(W.abil)) if (T.abil[a] !== W.abil[a]) add(a, W.abil[a] - T.abil[a], a.toUpperCase());
  T = fvTotals(doc); if (T.bab !== W.bab) add('bab', W.bab - T.bab, 'BAB');
  // AC: an untyped AC change moves all three, armor (aac) moves AC and flat-footed, ffac flat-footed only; AC first, as
  // AC penalties also reach CMD
  T = fvTotals(doc); if (T.touch !== W.touch) add('ac', W.touch - T.touch, 'AC (all three)');
  T = fvTotals(doc); if (T.ac !== W.ac) add('aac', W.ac - T.ac, 'AC (not touch)');
  T = fvTotals(doc); if (T.ff !== W.ff) add('ffac', W.ff - T.ff, 'flat-footed AC');
  T = fvTotals(doc);
  for (const k of ['fort', 'ref', 'will', 'cmb', 'cmd', 'init']) if (T[k] !== W[k]) add(k, W[k] - T[k], FV_LABEL[k]);
  if (T.speed !== W.speed) { // armor slows after the change is added, so look for the change that lands on the number
    for (let v = 5; v <= 60; v += 5) { const d = W.speed > T.speed ? v : -v, c = fvChange('landSpeed', 'untyped', d, 'Builder: speed'); adj.system.changes.push(c); if (fvTotals(doc).speed === W.speed) { notes.push(`speed ${sgnS(d)}`); break; } adj.system.changes.pop(); } }
  if (T.hp !== W.hp) add('mhp', W.hp - T.hp, 'hit points');
  T = fvTotals(doc);
  for (const [k, v] of Object.entries(W.skill)) if (T.skill[k] != null && T.skill[k] !== v) { const [key, sub] = k.split('.'); add(sub ? `skill.${key}.${sub}` : `skill.~${key}`, v - T.skill[k], 'skill ' + k); }
  adj.system.description.value = '<p>Made by the character builder so this sheet opens with the builder\'s numbers.</p>'
    + (notes.length ? `<p>Differences between Foundry's own rules and the builder's, added here as untyped changes: ${esc(notes.join(', '))}.</p>` : '')
    + (Object.keys(adj.system.classSkills).length ? '<p>Also gives the class skills that come from traits and class choices.</p>' : '');
  return notes;
}

/* ---- the file and the steps ---- */
const foundryFileName = c => charFileName(c).replace(/\.json$/, '') + ' (Foundry).json';
function foundrySteps(where, pets = []) {
  const file = esc(foundryFileName(C));
  return `<h3>Forge / Foundry file ready</h3><p>${where}</p>
   <ol class="small">
   <li>Open your game on the Forge (or Foundry) and go to the <b>Actors</b> tab in the sidebar.</li>
   <li>Updating a character already in the game: right-click it and choose <b>Import Data</b>. New character: click <b>Create Actor</b>, pick <b>Character</b>, give it any name, then right-click it and choose <b>Import Data</b>.</li>
   <li>Click <b>Choose File</b>, pick <b>${file}</b>, then <b>Import</b> and confirm. The sheet is replaced; who owns the character stays.</li>
   <li>If the sheet shows a red <b>Migrate</b> button (MathFinder 1e system version 12 or newer), click it once.</li>
   <li>Picture and token: upload the art from the Story tab (and the token made there) on the sheet's picture and in <b>Prototype Token</b>.</li>${pets.length ? `<li>${pets.map(p => esc(p.name)).join(' and ')}: ${pets.length > 1 ? 'each has a file of its own' : 'has a file of its own'} (${pets.map(p => `<b>${esc(creatureFileName(p))}</b>`).join(', ')}). Create an actor of the type <b>NPC</b> and import that file into it the same way.</li>` : ''}</ol>
   <p class="small mut">Players can import onto characters they own. Making a new character needs the GM, or the "Create new characters" permission.</p>
   <p class="small mut">Filled in: uses per day, companions and familiars, abilities, classes (gestalt and mythic tiers too), hit points, saves, BAB, AC, CMB/CMD, initiative, skills with class skills, feats, traits, class features, racial traits, homebrew picks, gear with armor and weapons, attacks, spellbooks with spells, money and the backstory. Bonuses are changes on the items they come from, so Foundry stacks them with buffs in play. Where Foundry's rules give a different number, a <b>Builder adjustments</b> feature makes up the difference (listed in its description). Every feat, class feature, trait, racial trait, spell, mythic and homebrew pick and piece of gear starts with a <b>Source:</b> line (for example "Level 7 · Cavalier level 6: bonus feat"), so your GM can check each one against the books.</p>`;
}
/** The Forge / Foundry choice of the Export to VTT button: makes the file, saves it, shows the steps. */
async function foundryExport() {
  let text;
  try { text = JSON.stringify(foundryActorDoc(R), null, 1); }
  catch (e) { showRule(`<h3>Could not make the Foundry file</h3><p>${esc(e.message)}</p>`); return; }
  let where = await r20WriteOut(foundryFileName(C), text, 'application/json');
  const pets = foundryCreatureDocs(R); for (const p of pets) where += '<br>' + await r20WriteOut(creatureFileName(p), JSON.stringify(p.doc, null, 1), 'application/json'); // 98-foundry-creatures.js
  showRule(foundrySteps(where, pets));
}
