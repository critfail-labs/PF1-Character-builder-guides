/* ---------- character model ---------- */
function blank() {
  return {
    schema: 'pf1-builder/1', rev: REV, cls: CLASSES[0], guide: 0, name: 'New character', player: 'Critical Fail Labs', level: 12, alignment: '',
    standard: 'Vessa level-12', gambit: false, eitr: false, thirdParty: false, opt: {}, hide35: true, tech: {}, hpView: 'both',
    pointBuy: { Str: 10, Dex: 10, Con: 10, Int: 10, Wis: 10, Cha: 10 }, pbBudget: 25, pbMin: 8, pbMax: 18,
    increases: { 4: 'Cha', 8: 'Cha', 12: 'Cha', 16: 'Cha', 20: 'Cha' }, inherent: {}, bond: 'companion', domain: '', comp: { kind: '', name: '', incs: {}, feats: [], skills: '', tricks: '', arch: [] }, prepared: {},
    race: { mode: 'custom', name: 'Custom race', power: 'monstrous', rpLimit: 25, type: 'Humanoid', subtype: '', size: 'Medium', speed: 'Normal Speed', abilQ: 'Standard', abilMods: { Str: 0, Dex: 0, Con: 0, Int: 0, Wis: 0, Cha: 0 }, lang: 'Standard', special: '', traits: [], std: 'Human', stdChoice: 'Cha', alts: [], points: null },
    archetypes: [], vmc: '', abp: {}, boons: {}, looks: { gender: '', age: '', height: '', weight: '', step: '' }, fcb: {}, fcbOther: '', hpRolls: {}, vp: {},
    feats: {}, bonusFeats: [], featDesc: {}, featPrices: '', traits: [], skills: {}, skillAbil: {}, bgRanks: {} /* older saves only: foldBgRanks */, skillList: [],
    spells: {}, extraKnown: {}, gear: [], attacks: [], bonuses: [], rulings: [],
    wealth: 108000, play: { hp: null, temp: 0, nonlethal: 0, cond: [], opts: [], neg: 1 }, evo: {}, petFeats: {}, wildForm: '', skin: { abil: {}, size: '', base: { dark: true, low: true, scent: true, swim: true }, pick: {} } /* 37-skinshaper.js */, fam: { kind: '', name: '', where: '', effects: '', arch: [], archPick: {} }, mythic: { on: false, tier: 1, path: '', path2: '', abilities: {}, feats: {}, abil: {} }, summary: '', tactics: '', notes: '', expected: null, used: {},
    classLevels: [], favored: '', favored2: '', talents: {}, finesse: {}, edge: {}, school: '', opp: [], headband: [], languages: [] /* 19-languages.js */, homebrew: {},
    // class choices (src/63-64): fighter, brawler, ranger, cleric, warpriest, sorcerer
    wt: {}, adv: [], mt: {}, unarmedEnh: 0, style: '', fe: {}, feInc: {}, ftr: {}, ftrInc: {}, hbond: 'companion', domains: [], channel: 'positive', deity: '', blessings: [], focusWeapon: '', bloodline: '', wildblooded: '', blSkill: '',
    // gestalt (12-classes.js): second side's main class and levels, and its spells (second caster)
    gestalt: false, cls2: '', classLevels2: [], spells2: {}, prepared2: {}, extraKnown2: {}, spells3: {}, prepared3: {}, extraKnown3: {},
    // build focus (25-ratings.js): null = the build path quick-started from; { off: true } = none; { guide, path }
    focus: null,
    // class choices of classes without a module (66-class-choices.js): { class: { choice id: { class level: name } } }
    choices: {},
    // Story tab (74-story.js): backstory text, picture (data URL) and its size, token crop { x, y, zoom, ring, color }
    backstory: '', art: '', artW: 0, artH: 0, token: null,
    r20: null, // the Roll20 sheet this character is linked to: { id, name, rev, at } (89-roll20-link.js)
    profile: null, // the character of the Gambit table it is: { id, got } (58-character-profiles.js)
    powers: [], // extra powers from rituals, the GM or the story (57-custom-powers.js)
    daySpell: '', // Occult Focus: the spell of the day (69-occult-focus.js)
    souls: SOULS_BLANK(), // ritual paths and soul jars (57-soul-rituals.js)
    hero: HERO_BLANK(), // hero points held, what waits for the next roll, what is running (57-hero-points.js)
    // Leadership (77-cohort.js): lead = the leader's cohort settings; cohort = on a cohort, its link to the leader
    lead: { manual: false, mLevel: '', mCha: '', rep: {}, align: false, killed: 0, misc: 0 }, cohort: null
  };
}
let C = null;
/* A character from a save file, localStorage or undo, made from a blank one so fields added in later versions get
   their defaults. Records listed in FILLED (objects with fixed fields) are filled field by field too, so a new
   field inside one (race.special in v0.13) isn't left undefined when an older save has the record. */
const FILLED = ['race', 'comp', 'pointBuy', 'play', 'mythic', 'lead', 'fam', 'hero', 'skin'];
/* A save can come from anyone: where a number belongs, anything else gives way to the default, and the picture has to be one. */
function tidySaved(c) {
  const odd = v => typeof v === 'string' ? v.trim() !== '' && isNaN(+v) : v != null && typeof v === 'object', b = blank();
  const tidy = (o, like) => { for (const [k, v] of Object.entries(like)) if (typeof v === 'number' && odd(o[k])) o[k] = v; };
  tidy(c, b); for (const k of FILLED) if (c[k] && typeof c[k] === 'object') tidy(c[k], b[k]);
  if (c.play && odd(c.play.hp)) c.play.hp = null; if (c.hero && odd(c.hero.pts)) c.hero.pts = null;
  if (!c.used || typeof c.used !== 'object') c.used = {}; for (const [k, v] of Object.entries(c.used)) if (odd(v)) delete c.used[k];
  for (const o of [c.skills, c.bgRanks]) for (const [k, v] of Object.entries(o || {})) if (v !== '' && v !== wholeRanks(v)) o[k] = wholeRanks(v); // a rank is a whole number, 0 or more
  if (c.art && !/^data:image\/[\w.+-]+;base64,[\w+\/=\s]*$/.test(c.art)) c.art = '';
  c.powers = cleanPowers(c.powers); c.souls = cleanSouls(c.souls); c.profile = cleanProfile(c.profile); if (typeof c.daySpell !== 'string') c.daySpell = '';
  if (c.race) c.race.points = cleanRacePoints(c.race.points); // 19-race-points.js
}
function fromSaved(j) {
  const b = blank(); const c = Object.assign(b, j);
  for (const k of FILLED) if (j && j[k] && typeof j[k] === 'object' && !Array.isArray(j[k])) c[k] = Object.assign(blank()[k], j[k]);
  const from = +(j && j.rev) || 0; if (from < 43) renameOptions(c); // v0.43: options that named a god have new names (19-renamed.js); first, so that the steps below know them
  for (const m of MIGRATIONS) if (from < m.rev) m.run(c);
  tidySaved(c); c.rev = REV; return c;
}
/* Changes a save from an older version needs, in order. rev is the version (0.13 -> 13) that first needs it.
   Saves before v0.13 carry no rev. Not every version needs a step: v0.23, v0.24, v0.30, v0.31, v0.32, v0.33, v0.37, v0.38, v0.44, v0.49, v0.50, v0.51, v0.53, v0.54, v0.55, v0.56, v0.56.1, v0.57 to v0.62 had none, but raise rev so that other
   tools (the virtual table) can tell which rules a save's numbers already include. */
const REV = 63;
const MIGRATIONS = [
  // v0.13: race traits whose numbers the builder now fills in (Fast, Climb, Swim, Flight...) were saved with a blank effect
  { rev: 13, run: c => { const seen = {}; for (const t of (c.race && c.race.traits) || []) { seen[t.n] = (seen[t.n] || 0) + 1; const d = RB.traits.get(lc(t.n));
    if (d && !String(t.effect || '').trim()) t.effect = rbPickEffect(d, seen[t.n]); if (repeatRule(t.n).spell && t.lvl == null) t.lvl = ''; } } },
  // v0.22: "Holy symbol, wooden" was saved with wooden armor's numbers; they go when the item no longer gives any
  { rev: 22, run: c => { for (const g of c.gear || []) if (/, (wooden|hide|leather)$/i.test(g.item || '') && /^AC armor \+\d+; maxdex/.test(g.effects || '') && !gearEffectGuess(g.item)) g.effects = '';
    // "+1 heavy steel shield" was saved without its AC (only the table's own name, "Heavy steel", was known)
    else if (/shield$/i.test(g.item || '') && !String(g.effects || '').trim()) g.effects = armorEffect(g.item); } },
  // v0.25: occultists cast from spells known; their spells were saved as prepared ones
  { rev: 25, run: c => { const lv = [...(c.classLevels || [])].slice(0, c.level || 20), casters = [...new Set(lv)].filter(n => (D.classes[n] || {}).cast);
    casters.slice(0, 2).forEach((n, i) => { const s = i ? '2' : ''; if (n !== 'Occultist' || !c['prepared' + s] || Object.values(c['spells' + s] || {}).flat().length) return;
      c['spells' + s] = Object.fromEntries(Object.entries(c['prepared' + s]).map(([l, x]) => [l, [...new Set(x)]])); c['prepared' + s] = {}; }); } },
  // v0.26: alternate racial traits and gear whose bonuses the builder now knows were saved with a blank effect, and mithral
  // and darkwood armor with a check penalty 1 too low
  { rev: 26, run: c => { const blank = x => !String(x || '').trim();
    for (const a of (c.race && c.race.alts) || []) if (blank(a.effect)) a.effect = altEffect(altRec(c.race.std, a.n));
    for (const g of c.gear || []) { const now = gearEffectGuess(g.item || ''); if (!now) continue; if (blank(g.effects)) { g.effects = now; continue; }
      if (/mithral|darkwood/i.test(g.item) && g.effects === now.replace(/; acp =-(\d+)/, (_, n) => n > 1 ? `; acp =-${n - 1}` : '')) g.effects = now; }
    // archetypes that cast without preparing (Eldritch Scion...), or prepare where the class does not: the spells move over
    const lv = (c.classLevels || []).slice(0, c.level || 20), casters = [...new Set(lv)].filter(n => (D.classes[n] || {}).cast);
    casters.slice(0, 2).forEach((n, i) => { const r = castingRows(n, c).find(x => x.like); if (!r || !!D.classes[r.like].spont === !!D.classes[n].spont) return;
      const [from, to] = (D.classes[r.like].spont ? ['prepared', 'spells'] : ['spells', 'prepared']).map(k => k + (i ? '2' : '')); if (!Object.values(c[from] || {}).flat().length || Object.values(c[to] || {}).flat().length) return;
      c[to] = Object.fromEntries(Object.entries(c[from]).map(([l, x]) => [l, [...new Set(x)]])); c[from] = {}; }); } },
  // v0.28: more alternate racial traits have a bonus; "Variant Aasimar/Tiefling Abilities" got every bonus of its table, though only one row applies
  { rev: 28, run: c => { for (const a of (c.race && c.race.alts) || []) { if (/^Variant /.test(a.n) && String(a.effect || '').split(';').length > 3) a.effect = ''; else if (!String(a.effect || '').trim()) a.effect = altEffect(altRec(c.race.std, a.n)); } } },
  // v0.35: the sample bard the builder opens with stored "Bard" as its favored class, and it stayed when the main class was changed.
  // Only that leftover goes; any other favored class without levels may be a plan, so the Class tab points it out instead
  { rev: 35, run: c => { const held = [...(c.classLevels || []), ...(c.gestalt ? c.classLevels2 || [] : [])]; if (c.favored === c.cls || (c.favored === 'Bard' && !held.includes('Bard'))) c.favored = ''; } },
  // v0.40: nothing to change; the legendary samurai is a new class (v0.41 adds its guide)
  // v0.39: the guide's text for a sample build or build path was stored as the player's own summary and tactics (79-tactics.js)
  { rev: 39, run: c => { for (const k of ['summary', 'tactics']) if (isGuideText(c[k])) c[k] = ''; } },
  // v0.42: traits and alternate racial traits are read better (21-read-bonuses.js). An effect that is still what the old
  // reading wrote follows the new one; anything the player changed stays. A trait with several benefits asks which one
  // a deity the builder knows is stored as its description instead of its name (66-deities.js)
  { rev: 42, run: c => { const god = deityRec(c.deity || ''); if (god) c.deity = god.n;
    for (const t of c.traits || []) { const tr = TRAIT.get(lc(t.n)); if (!tr) continue; if (traitOptions(tr) && t.opt == null) t.opt = '';
      if (String(t.effect || '') === deriveEffect(traitBody(tr.text), true)) t.effect = traitFx(tr, t.opt || ''); }
    for (const a of (c.race && c.race.mode === 'standard' && c.race.alts) || []) { const r = altRec(c.race.std, a.n); if (r && String(a.effect || '') === (r.fx ?? deriveEffect(r.text, true))) a.effect = altEffect(r); }
    const seen = {}; for (const t of (c.race && c.race.mode === 'custom' && c.race.traits) || []) { seen[t.n] = (seen[t.n] || 0) + 1; const d = RB.traits.get(lc(t.n)); // race builder traits: resistances, Dual-Minded... gave nothing
      if (d && seen[t.n] === 1 && String(t.effect || '') === deriveEffect(d.text, true)) t.effect = rbPickEffect(d, 1); }
    // gear: more items have their bonuses (36-gear-rows.js, 36-armor-abilities.js). An item with a choice asks for it
    for (const g of c.gear || []) if (String(g.effects || '') === gearBefore42(g.item || '')) g.effects = gearEffectGuess(g.item || '', '', null); } },
  // v0.43. Gear: artifacts, cursed items, implants... have their bonuses (36-gear-special.js)
  { rev: 43, run: c => { for (const g of c.gear || []) if (g.item && String(g.effects || '') === gearEffectGuess(g.item, '', null, true)) g.effects = gearEffectGuess(g.item, '', null);
    // traits and racial traits: what the reader missed (21-trait-rows.js); one that turns out to have a choice asks for it
    for (const t of c.traits || []) { const tr = TRAIT.get(lc(t.n)); if (!tr) continue; const was = String(t.effect || '') === traitFx(tr, t.opt || '', true); if (traitOptions(tr) && t.opt == null) t.opt = ''; if (was) t.effect = traitFx(tr, t.opt || ''); }
    for (const a of (c.race && c.race.mode === 'standard' && c.race.alts) || []) { const r = altRec(c.race.std, a.n); if (r && String(a.effect || '') === altEffect(r, true)) a.effect = altEffect(r); }
    for (const t of (c.race && c.race.mode === 'custom' && c.race.traits) || []) { const d = RB.traits.get(lc(t.n)); if (d && String(t.effect || '') === raceTraitFx(d, true)) t.effect = raceTraitFx(d); } } },
  // v0.45: "Summon Monster 5 (Summon Monster V)" is just "Summon Monster V" (00-core.js)
  { rev: 45, run: c => { for (const k of ['spells', 'prepared', 'spells2', 'prepared2']) for (const [s, l] of Object.entries(c[k] || {})) if (Array.isArray(l)) c[k][s] = l.map(n => n && spellNamed(n) ? normSpellName(n) : n); } },
  // v0.46: a dual-cursed oracle's two more revelations had two rows
  { rev: 46, run: c => { const o = (c.choices || {}).Oracle || {}; for (const [k, n] of Object.entries(o.revDual || {})) { const rev = o.rev = o.rev || {}; if (!rev[k]) rev[k] = n; } delete o.revDual; } },
  // v0.46: a shaman's Witch Hex pick had the wandering hex's place
  { rev: 46, run: c => { const o = (c.choices || {}).Shaman; for (const [k, n] of Object.entries((o || {}).whex || {})) if (Object.entries(o.hex || {}).some(([h, x]) => h.split('_')[0] === k.split('_')[0] && x === 'Witch Hex') && (COPT.get('witch-hexes') || []).some(r => coptKey(r.n) === coptKey(n))) { (o.witch = o.witch || {})[k] = n; delete o.whex[k]; } } },
  // v0.47: hero points were boxes to tick off (3 less what was used); now the points held are kept (57-hero-points.js)
  { rev: 47, run: c => { const u = +((c.used || {}).hero || 0); if (u) c.hero.pts = Math.max(0, 3 - u); if (c.used) delete c.used.hero; } },
  // v0.48: third-party material is a campaign setting now (17-third-party.js); on for a character that already uses some
  { rev: 48, run: c => { if (usesThirdParty(c)) c.thirdParty = true; for (const r of c.rulings || []) if (r.item === 'ls:3pp') r.item = '3pp:Legendary Samurai'; } },
];
/** The character this browser kept: its text, and the character made of it (throws when it can't be read). Opened by 86-safe-start.js. */
const savedText = () => { try { return localStorage.getItem(STORE) || localStorage.getItem(OLD_STORE) || ''; } catch (e) { return ''; } };
function readSaved(text) { const c = fromSaved(JSON.parse(text)); ensureLevels(c); return c; }
function blankFor(cls) { const c = blank(); c.cls = cls; const a = keyAbil(cls); for (const l of [4, 8, 12, 16, 20]) c.increases[l] = a; c.name = 'New ' + lc(cls); c.classLevels = Array(20).fill(cls); for (let l = 1; l <= c.level; l++) c.fcb[l] = 'hp'; return c; }
let SAVING = true; // off while the saved character can't be opened, so that nothing writes over it (86-safe-start.js)
let KEPT_TEXT = null; // the open character as this tab last read or wrote it in the browser
/** Keeps the character in this browser, unless another tab kept its own there since (86-two-tabs.js); returns its text. */
function save() { const text = JSON.stringify(C); if (SAVING && !otherTabSaved(text)) try { putLocal(STORE, text); KEPT_TEXT = text; } catch (e) { } return text; }
// Fields that hold class choices (talents, schools, domains...). Class modules read them only while the class is held.
const CLASS_PICKS = ['choices', 'evo', 'petFeats', 'pet', 'fam', 'arcaneBond', 'wildForm', 'skin', 'bond', 'domain', 'comp', 'prepared', 'ownSlots', 'vp', 'talents', 'finesse', 'edge', 'school', 'opp', 'wt', 'adv', 'mt', 'unarmedEnh', 'style', 'fe', 'feInc', 'ftr', 'ftrInc', 'hbond', 'domains', 'channel', 'deity', 'blessings', 'focusWeapon', 'bloodline', 'wildblooded', 'blSkill', 'spells', 'extraKnown'];
const GESTALT_KEYS = ['gestalt', 'cls2', 'classLevels2', 'spells2', 'prepared2', 'extraKnown2'];
const keyAbil = cls => (CLASS_RULES[cls] || {}).key || (D.classes[cls] && D.classes[cls].cast) || 'Str';
