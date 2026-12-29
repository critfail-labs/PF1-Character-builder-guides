/* ---------- prestige levels that count for one feature of another class ----------
   LEVELS_COUNT rows: by (prestige class), at (from its level), cls and feature (what they raise, as featKey writes it), add (prestige
   level => levels). Asked by featureLevel() for uses per day (82-resources.js) and for what the feature does (38-class-fx.js).
   Not here: spellcasting (12-classes.js), companions (BOND_PRESTIGE, 75-companion-master.js), familiars (FAM_STACKS) and wild
   shape (wildLink, 37-wild-shape.js). */
/** Renewed bonds: the class whose challenge, smite evil or blessings half the sacred sentinel levels add to, the player's pick or the one with most levels. */
const RENEWED = ['Cavalier', 'Paladin', 'Warpriest'], renewable = () => RENEWED.filter(c => levelsIn(c) > 0).sort((a, b) => levelsIn(b) - levelsIn(a));
const renewed = cls => { const held = renewable(), own = pickedFor('Sacred Sentinel', 'renewed')[0]; return (held.includes(own) ? own : held[0]) === cls; };
const halfDownLevel = n => Math.floor(n / 2);
const LEVELS_COUNT = [
  ...[['Cavalier', 'challenge'], ['Paladin', 'smite evil'], ['Warpriest', 'blessing']].map(([cls, feature]) => ({ by: 'Sacred Sentinel', at: 2, cls, feature, add: halfDownLevel, when: () => renewed(cls) })),
  { by: 'Sacred Sentinel', at: 2, cls: 'Paladin', feature: 'divine bond', add: n => n }, // "a class feature with bond in the name"
];
/** The class level a feature (featKey) counts with. */
const featureLevel = (cls, feature, upTo = C.level) => LEVELS_COUNT.reduce((t, r) => { const n = r.cls === cls && r.feature === feature ? levelsIn(r.by, upTo) : 0; return n >= r.at && (!r.when || r.when()) ? t + r.add(n) : t; }, levelsIn(cls, upTo));
