/* ---------- features that stand in for a feat's requirement ----------
   "If the brawler's Intelligence score is less than 13, it counts as 13", "qualifies for feats as though she had Combat Expertise",
   "druid level is equal to her shifter level". checkFeat and classReq (30-calc.js) ask here; a new exception is a row in a table.
   Rows start with who has it: { cls, arch, from: class level (1), lost: a feature that takes it away when replaced, talent: [choice, name] }. */
const COMBAT_ONLY = f => (f.ft || []).includes('Combat');
const buildsOn = (f, feat) => ((f.req || {}).feats || []).some(x => lc(x) === lc(feat));
const styleRelated = f => (f.ft || []).includes('Style') || ((f.req || {}).feats || []).some(x => ((findFeat(x) || {}).ft || []).includes('Style'));
/** Abilities: `use` another score for the one asked, or count as at least `least`. */
const PREREQ_ABILITY = [
  { cls: 'Brawler', lost: "brawler's cunning", abil: ['Int'], least: 13, fits: COMBAT_ONLY }, { cls: 'Mesmerist', arch: 'Vexing Trickster', abil: ['Int'], least: 13, fits: COMBAT_ONLY },
  { cls: 'Swashbuckler', lost: 'swashbuckler finesse', abil: ['Int'], use: 'Cha', fits: COMBAT_ONLY }, { cls: 'Swashbuckler', arch: 'Hidden Name 153 Corsair', abil: ['Int', 'Wis'], use: 'Cha', fits: COMBAT_ONLY },
  { cls: 'Brawler', arch: 'Battle Dancer', abil: ['Int'], use: 'Cha', fits: COMBAT_ONLY }, { cls: 'Cavalier', arch: 'Daring Champion', abil: ['Int'], use: 'Cha', fits: COMBAT_ONLY },
  { cls: 'Paladin', arch: 'Virtuous Bravo', abil: ['Int'], use: 'Cha', fits: COMBAT_ONLY }, { cls: 'Ranger', arch: 'Sword-Devil', from: 3, abil: ['Int'], use: 'Cha', fits: COMBAT_ONLY },
  { cls: 'Kineticist', arch: 'Kinetic Knight', abil: ['Int'], use: 'Con', fits: COMBAT_ONLY },
  { cls: 'Samurai', arch: 'Brawling Blademaster', from: 3, abil: ['Dex'], least: 99, slot: /bonus feat/i, fits: f => buildsOn(f, 'Two-Weapon Fighting') }, // only in the class's bonus feat slots
];
/** Feats the character counts as having, for the feats that `fits` (left out: for all). */
const PREREQ_FEATS = [
  { cls: 'Fighter', arch: 'Lore Warden', from: 2, feat: 'Combat Expertise' }, { cls: 'Kineticist', arch: 'Kinetic Knight', feat: 'Combat Expertise' },
  { cls: 'Bard', arch: 'Fey Prankster', from: 2, feat: 'Combat Expertise', fits: f => buildsOn(f, 'Improved Dirty Trick') },
  { cls: 'Swashbuckler', arch: 'Picaroon', feat: 'Two-Weapon Fighting' }, { cls: 'Swashbuckler', arch: 'Picaroon', feat: 'Weapon Finesse' }, { cls: 'Swashbuckler', arch: 'Whirling Dervish', feat: 'Dervish Dance' },
  { cls: 'Cavalier', arch: 'Charger', feat: 'Mounted Combat' }, { cls: 'Cavalier', arch: 'Hidden Desert Satrapy Horselord', from: 9, feat: 'Spring Attack' },
  { cls: 'Cleric', arch: 'Herald Caller', from: 4, feat: 'Spell Focus (conjuration)', fits: f => /\baugment(ed)? summoning\b/i.test(f.pre || '') }, { cls: 'Shifter', arch: 'Style Shifter', feat: 'Improved Unarmed Strike' },
];
/** Bonus feats a bloodrager's bloodline marks with an asterisk: bloodrager levels count as fighter levels for them. */
const markedByBloodline = f => pickedFor('Bloodrager', 'bloodline').some(n => { const list = (/Bonus Feats: ([^\n(]+)/.exec((optionNamed('bloodrager-bloodlines', n) || {}).text || '') || ['', ''])[1]; return list.split(/, /).some(x => /\*/.test(x) && lc(x.replace(/\*.*/, '')) === lc(f.n)); });
/** Class levels that count as another class's for a feat; build_data.py reads most of these (counts_as), these it doesn't. */
const PREREQ_LEVELS = [
  { cls: 'Shifter', as: 'druid', lost: 'wild shape' }, { cls: 'Monk', arch: 'Martial Artist', from: 4, as: 'fighter' }, { cls: 'Monk (Unchained)', arch: 'Martial Artist', from: 4, as: 'fighter' },
  { cls: 'Swashbuckler', arch: 'Hidden Name 153 Corsair', from: 4, as: 'monk', fits: COMBAT_ONLY },
  { cls: 'Cavalier', arch: 'Charger', as: 'fighter', fits: (f, picked) => /lance/i.test(picked) }, { cls: 'Cavalier', arch: 'Musketeer', as: 'fighter', fits: (f, picked) => /musket/i.test(picked) },
  { cls: 'Magus', arch: 'Skirnir', as: 'fighter', fits: f => /shield/i.test(f.n + ' ' + f.pre) }, { cls: 'Medium', from: 17, as: 'fighter', fits: COMBAT_ONLY }, // legendary champion, while the champion is channeled
  { cls: 'Bloodrager', from: 4, as: 'fighter', fits: markedByBloodline },
  { cls: 'Fighter', arch: 'Weapon Master', from: 4, as: 'fighter', least: 5, fits: f => f.n === 'Advanced Weapon Training' },
];
/** Class levels in place of the base attack bonus. */
const PREREQ_BAB = [
  { cls: 'Magus', arch: 'Kensai', from: 9 }, { cls: 'Vigilante', arch: 'Ferocious Hunter', from: 8 },
].map(x => Object.assign(x, { fits: f => f.n === 'Critical Focus' || buildsOn(f, 'Critical Focus') })).concat({ cls: 'Medium', from: 17, fits: COMBAT_ONLY });
/** Feats whose requirements a class option waives: [class, choice, option, feat, from class level]. */
const PREREQ_WAIVED = ['Rogue', 'Rogue (Unchained)', 'Investigator', 'Slayer'].map(cls => [cls, 'talent', 'Unbalancing Trick', 'Greater Trip', 6]);

const standInFor = (rows, f, at, picked = '') => rows.filter(x => levelsIn(x.cls, at) >= (x.from || 1) && (!x.arch || hasArch(x.arch)) && !(x.lost && replacedBy(x.lost)) && (!x.fits || x.fits(f, picked)));
/** The score that counts for a feat asking for ability a. */
function prereqAbility(f, a, at, slot) {
  const rows = standInFor(PREREQ_ABILITY, f, at).filter(x => x.abil.includes(a) && (!x.slot || (slot && x.slot.test(slot.why || '') && lc(slot.why).includes(lc(x.cls)))));
  return Math.max(abilAtLevel(a, at), ...rows.map(x => x.use ? abilAtLevel(x.use, at) : x.least));
}
const prereqFeatHeld = (f, n, at) => standInFor(PREREQ_FEATS, f, at).some(x => lc(x.feat) === lc(n));
const prereqLevels = (f, cls, at, picked) => Math.max(0, ...standInFor(PREREQ_LEVELS, f, at, picked).filter(x => x.as === lc(cls)).map(x => x.least || levelsIn(x.cls, at)));
const prereqBab = (f, at) => Math.max(0, ...standInFor(PREREQ_BAB, f, at).map(x => levelsIn(x.cls, at)));
/** The option that waives every requirement of this feat, or ''. */
const prereqWaivedBy = (f, at) => (PREREQ_WAIVED.find(([cls, id, name, feat, from]) => feat === f.n && levelsIn(cls, at) >= from && pickedFor(cls, id, levelsIn(cls, at)).some(v => tkey(v) === tkey(name))) || [])[2] || '';
