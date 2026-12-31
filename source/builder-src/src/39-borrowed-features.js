/* ---------- features an archetype borrows whole from another class ----------
   "A viking gains the rage ability as per the barbarian class feature": the archetype's text gives no numbers of its own,
   so the other class's numbers stand here at the level the text names. Rows as in 39-archetype-fx.js; the picks that go
   with them (rage powers, slayer talents, terrains) are in 66-options-archetype2.js, daily rounds in 82-resources.js. */
const rageAs = level => n => (v => v ? `Str morale +${v}; Con morale +${v}; will morale +${v / 2}; ac rage -2` : '')(level(n) > 0 ? RAGE_UP(level(n)) : 0);
const studyAs = level => n => (v => `attack +${v}; damage +${v}; ${skillsTo(STUDY_SKILLS, v)}`)(studied(level(n)));
const same = n => n;
for (const [cls, rows] of Object.entries({
  'Alchemist': [['Eldritch Poisoner', 'sneak attack', 1, n => `sneak +${1 + Math.floor(n / 4)}`]],
  'Bard': [['Archaeologist', 'trap sense', 3, trapSense]],
  'Brawler': [['Snakebite Striker', 'sneak attack', 1, n => `sneak +${[1, 6, 10, 12, 20].filter(l => l <= n).length}`]],
  'Druid': [['Nature Fang', 'studied target', 1, studyAs(same), 'Studied target'], ['Nature Fang', 'sneak attack', 4, 'sneak +1']],
  'Fighter': [['Viking', 'berserker', 5, rageAs(same), 'Rage']],
  'Mesmerist': [['Enigma', 'sneak attack', 5, n => `sneak +${UP(5, 4)(n)}`]],
  'Inquisitor': [['Sanctified Slayer', 'studied target', 1, studyAs(same), 'Studied target'], ['Sanctified Slayer', 'sneak attack', 4, n => `sneak +${UP(4, 3)(n)}`]],
  'Ranger': [['Wild Stalker', 'rage of the wild', 4, rageAs(n => n - 3), 'Rage'], ['Poison Darter', 'precise dart', 4, n => `sneak +${UP(4, 2)(n)}`, 'With a blowgun']],
  'Vigilante': [['Serial Killer', 'studied target', 4, studyAs(n => n - 3), 'Studied target']],
})) CLASS_FX_MORE[cls] = [...(CLASS_FX_MORE[cls] || []), ...rows];
/* The barbarian's archetypes count for the unchained one too. Its rage works differently, so of the archetypes that change
   rage only the one whose text names other abilities for it takes the unchained rage's place. */
CLASS_FX_MORE['Barbarian (Unchained)'] = [...(CLASS_FX_MORE['Barbarian (Unchained)'] || []), ...CLASS_FX_MORE['Barbarian'].filter(([arch, n]) => n !== 'rage' || arch === 'Savage Technologist')];

/** Sneak attack dice an archetype gives at a character level, those of a switch left out: for feat requirements (35-prereq-checks.js). */
const archetypeSneak = at => heldClasses(at).flatMap(([cls, n]) => { // the best row of a class, those that stack with the other side's apart
  const rows = (CLASS_FX_MORE[cls] || []).filter(([a, , from, , state]) => a && !state && n >= from && hasArch(a)).map(([a, , , fx]) => ({ adds: SNEAK_ADDS.has(a), v: +(/^sneak \+(\d+)/.exec(typeof fx === 'function' ? fx(n, NO_MODS, { armor: '', E: [] }) : fx) || [0, 0])[1] }));
  return [false, true].map(adds => ({ cls: adds ? '' : cls, v: Math.max(0, ...rows.filter(r => r.adds === adds).map(r => r.v)) })).filter(p => p.v); });
/** Sneak attack dice of classes and archetypes at a level, without effects. */
const sneakAt = at => fasterSide([...sneakDice(at, null).all, ...archetypeSneak(at)], at).reduce((t, p) => t + p.v, 0);

/* Armor training, given to another class: +1 maximum Dexterity bonus and 1 less armor check penalty at each of these class
   levels. The first lets the wearer move at full speed in medium armor, the second in heavy armor. */
const ARMOR_TRAINING_AS = {
  'Magus|Armored Battlemage': [3, 8, 13, 18], 'Magus|Myrmidarch': [8, 14], 'Vigilante|Masked Maiden': [3, 7, 11, 15], 'Gunslinger|Gun Tank': [4, 8, 12, 16], 'Samurai|Yojimbo': [3, 7, 11, 15],
};
const NO_ARMOR_SPEED = ['Gunslinger|Gun Tank']; // its text gives the penalty and the bonus only
for (const [key, at] of Object.entries(ARMOR_TRAINING_AS)) { const [cls, arch] = key.split('|'); if (!NO_ARMOR_SPEED.includes(key)) ['medium', 'heavy'].forEach((armor, i) => FULL_SPEED.push({ cls, arch, armor, at: at[i] })); }
/** Applies borrowed armor training to the armor's limits (calc, 30-calc.js). */
function borrowedArmorTraining(R) {
  if (!R.armor) return;
  for (const [key, levels] of Object.entries(ARMOR_TRAINING_AS)) { const [cls, arch] = key.split('|'), n = levelsIn(cls, C.level); if (!n || !hasArch(arch)) continue;
    const at = levels.filter(l => l <= n).length; if (R.maxdex != null) R.maxdex += at; if (R.acp) R.acp = Math.min(0, R.acp + at); }
}
WEAPON_BONUS.push({ cls: 'Cavalier', arch: 'Disciple of the Pike', n: 'weapon training', at: 5, fits: (w, base) => groupsOf(base).includes(pickedFor('Cavalier', 'pike')[0] || 'Spears'), up: everyFrom(5, 4, 4) });
