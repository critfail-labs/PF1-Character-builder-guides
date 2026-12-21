/* ---------- character model ---------- */
function blank() {
  return {
    schema: 'pf1-builder/1', rev: REV, cls: CLASSES[0], guide: 0, name: 'New character', player: 'Critical Fail Labs', level: 12, alignment: '',
    standard: 'Vessa level-12', gambit: false, eitr: false, hide35: true, hpView: 'both',
    pointBuy: { Str: 10, Dex: 10, Con: 10, Int: 10, Wis: 10, Cha: 10 }, pbBudget: 25, pbMin: 8, pbMax: 18,
    increases: { 4: 'Cha', 8: 'Cha', 12: 'Cha', 16: 'Cha', 20: 'Cha' }, inherent: {}, bond: 'companion', domain: '', comp: { kind: '', name: '', incs: {}, feats: [], skills: '', tricks: '', arch: [] }, prepared: {},
    race: { mode: 'custom', name: 'Custom race', power: 'monstrous', rpLimit: 25, type: 'Humanoid', subtype: '', size: 'Medium', speed: 'Normal Speed', abilQ: 'Standard', abilMods: { Str: 0, Dex: 0, Con: 0, Int: 0, Wis: 0, Cha: 0 }, lang: 'Standard', special: '', traits: [], std: 'Human', stdChoice: 'Cha', alts: [] },
    archetypes: [], fcb: {}, fcbOther: '', hpRolls: {}, vp: {},
    feats: {}, bonusFeats: [], featDesc: {}, featPrices: '', traits: [], skills: {}, skillAbil: {}, bgRanks: {}, skillList: [],
    spells: {}, extraKnown: {}, gear: [], attacks: [], bonuses: [], rulings: [],
    wealth: 108000, play: { hp: null, temp: 0, nonlethal: 0, cond: [] }, evo: {}, mythic: { on: false, tier: 1, path: '', path2: '', abilities: {}, feats: {}, abil: {} }, summary: '', tactics: '', notes: '', expected: null, used: {},
    classLevels: [], favored: '', talents: {}, finesse: {}, edge: {}, school: '', opp: [], headband: [], homebrew: {},
    // class choices (src/63-64): fighter, brawler, ranger, cleric, warpriest, sorcerer
    wt: {}, adv: [], mt: {}, unarmedEnh: 0, style: '', fe: {}, feInc: {}, ftr: {}, ftrInc: {}, hbond: 'companion', domains: [], channel: 'positive', deity: '', blessings: [], focusWeapon: '', bloodline: '', wildblooded: '', blSkill: '',
    // gestalt (12-classes.js): second side's main class and levels, and its spells (second caster)
    gestalt: false, cls2: '', classLevels2: [], spells2: {}, prepared2: {}, extraKnown2: {},
    // build focus (25-ratings.js): null = the build path quick-started from; { off: true } = none; { guide, path }
    focus: null,
    // class choices of classes without a module (66-class-choices.js): { class: { choice id: { class level: name } } }
    choices: {},
    // Story tab (74-story.js): backstory text, picture (data URL) and its size, token crop { x, y, zoom, ring, color }
    backstory: '', art: '', artW: 0, artH: 0, token: null,
    // Leadership (77-cohort.js): lead = the leader's cohort settings; cohort = on a cohort, its link to the leader
    lead: { manual: false, mLevel: '', mCha: '', rep: {}, align: false, killed: 0, misc: 0 }, cohort: null
  };
}
let C = null;
/* A character from a save file, localStorage or undo, made from a blank one so fields added in later versions get
   their defaults. Records listed in FILLED (objects with fixed fields) are filled field by field too, so a new
   field inside one (race.special in v0.13) isn't left undefined when an older save has the record. */
const FILLED = ['race', 'comp', 'pointBuy', 'play', 'mythic', 'lead'];
function fromSaved(j) {
  const b = blank(); const c = Object.assign(b, j);
  for (const k of FILLED) if (j && j[k] && typeof j[k] === 'object' && !Array.isArray(j[k])) c[k] = Object.assign(blank()[k], j[k]);
  const from = +(j && j.rev) || 0; for (const m of MIGRATIONS) if (from < m.rev) m.run(c);
  c.rev = REV; return c;
}
/* Changes a save from an older version needs, in order. rev is the version (0.13 -> 13) that first needs it.
   Saves before v0.13 carry no rev. */
const REV = 13;
const MIGRATIONS = [
  // v0.13: race traits whose numbers the builder now fills in (Fast, Climb, Swim, Flight...) were saved with a blank effect
  { rev: 13, run: c => { const seen = {}; for (const t of (c.race && c.race.traits) || []) { seen[t.n] = (seen[t.n] || 0) + 1; const d = RB.traits.get(lc(t.n));
    if (d && !String(t.effect || '').trim()) t.effect = rbPickEffect(d, seen[t.n]); if (repeatRule(t.n).spell && t.lvl == null) t.lvl = ''; } } },
];
function load() { try { const s = localStorage.getItem(STORE) || localStorage.getItem(OLD_STORE); if (!s) return null; const c = fromSaved(JSON.parse(s)); ensureLevels(c); return c; } catch (e) { return null; } }
function blankFor(cls) { const c = blank(); c.cls = cls; const a = keyAbil(cls); for (const l of [4, 8, 12, 16, 20]) c.increases[l] = a; c.name = 'New ' + lc(cls); c.classLevels = Array(20).fill(cls); for (let l = 1; l <= c.level; l++) c.fcb[l] = 'hp'; return c; }
function save() { try { localStorage.setItem(STORE, JSON.stringify(C)); } catch (e) { } }
// Fields that hold class choices (talents, schools, domains...). Class modules read them only while the class is held.
const CLASS_PICKS = ['choices', 'bond', 'domain', 'comp', 'prepared', 'vp', 'talents', 'finesse', 'edge', 'school', 'opp', 'wt', 'adv', 'mt', 'unarmedEnh', 'style', 'fe', 'feInc', 'ftr', 'ftrInc', 'hbond', 'domains', 'channel', 'deity', 'blessings', 'focusWeapon', 'bloodline', 'wildblooded', 'blSkill', 'spells', 'extraKnown'];
const GESTALT_KEYS = ['gestalt', 'cls2', 'classLevels2', 'spells2', 'prepared2', 'extraKnown2'];
const keyAbil = cls => (CLASS_RULES[cls] || {}).key || (D.classes[cls] && D.classes[cls].cast) || 'Str';
