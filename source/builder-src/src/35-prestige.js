/* ---------- what prestige classes add to the numbers ----------
   PRESTIGE_EFFECTS  plain bonuses by class level, as CLASS_EFFECTS rows (32-class-bonuses.js). Bonuses that need a choice:
                     35-prestige-choices.js. Those with a target or a daily use stay in the class's text.
   ABILITY_BOOSTS    ability scores that rise "as if through level advancement".
   ALIGNED           classes whose levels count as levels of an earlier class for its features ("aligned class"). */
const steps = table => n => Object.entries(table).reduce((v, [l, x]) => n >= +l ? x : v, 0); // { class level: total bonus }
const PRESTIGE_EFFECTS = [
  { cls: 'Dragon Disciple', n: 'natural armor increase', t: 'ac', type: 'natural', own: true, at: 1, v: steps({ 1: 1, 4: 2, 7: 3 }) },
  { cls: 'Duelist', n: 'improved reaction', t: 'init', at: 2, v: steps({ 2: 2, 8: 4 }) },
  { cls: 'Duelist', n: 'grace', t: 'ref', type: 'competence', at: 4, v: () => ARMOR_RANK[armorWorn() || 'none'] <= ARMOR_RANK.light && !shieldGear() ? 2 : 0 },
  { cls: 'Evangelist', n: 'protective grace', t: 'ac', type: 'dodge', at: 2, v: steps({ 2: 1, 7: 2 }) },
  { cls: 'Bloatmage', n: 'corpulence', t: 'ac', type: 'natural', at: 3, v: steps({ 3: 1, 7: 2 }) },
  { cls: 'Bloatmage', n: 'corpulence', t: 'speed', at: 7, v: () => -10 },
  { cls: 'Exalted', n: 'vitality', t: 'fort', type: 'sacred', at: 2, v: () => 2 },
  { cls: 'Halfling Opportunist', n: 'exceptionally lucky', t: 'saves', type: 'racial', at: 2, v: steps({ 2: 2, 4: 3 }) },
  { cls: 'Hidden Lion Spy', n: 'silent soul', t: 'skill:Stealth', type: 'circumstance', at: 10, v: () => 10 },
  { cls: 'Low Templar', n: 'flag of convenience', t: ['skill:Bluff', 'skill:Disguise'], at: 1, v: () => 2 },
  { cls: 'Low Templar', n: 'dirty fighting', t: 'cmb', at: 2, v: () => 2 },
  { cls: 'Proctor', n: 'soultended', t: 'will', at: 1, v: () => 2 },
  { cls: 'Sentinel', n: 'divine quickness', t: 'init', type: 'sacred', at: 4, v: steps({ 4: 2, 8: 4 }) },
  { cls: 'Asavir', n: "janni's blessing", t: 'saves', type: 'luck', at: 10, v: () => 1 },
  { cls: 'MathFinder Delver', n: 'master explorer', t: ['skill:Disable Device', 'skill:Perception'], at: 1, v: halfLevel },
  { cls: 'MathFinder Delver', n: 'vigilant combatant', t: 'init', at: 4, v: halfLevel },
  { cls: 'Loremaster', n: 'lore', t: 'skill:Knowledge', at: 2, v: halfLevel },
  { cls: 'Champion of the Hidden Perfection God', n: 'pursuit of knowledge', t: 'skill:Knowledge', at: 2, v: halfLevel },
  { cls: 'MathFinder Savant', n: 'master scholar', t: ['skill:Knowledge (arcana)', 'skill:Spellcraft', 'skill:Use Magic Device'], at: 1, v: halfLevel },
  { cls: 'Enchanting Courtesan', n: 'seductive intuition', t: ['skill:Bluff', 'skill:Diplomacy', 'skill:Sense Motive', 'skill:Sleight of Hand'], type: 'competence', at: 2, v: halfLevel },
  { cls: 'Hidden Revolution Executioner', n: 'stern gaze', t: ['skill:Intimidate', 'skill:Sense Motive'], type: 'morale', at: 2, v: n => Math.floor((n + (replacedBy('stern gaze') ? 0 : levelsIn('Inquisitor'))) / 2) },
  { cls: 'Noble Scion', n: 'aristocratic erudition', t: ['skill:Diplomacy', 'skill:Knowledge (local)', 'skill:Knowledge (nobility)'], at: 3, v: halfLevel },
  { cls: 'Master Spy', n: 'art of deception', t: ['skill:Bluff', 'skill:Disguise', 'skill:Sense Motive'], at: 1, v: n => n },
  { cls: 'MathFinder Chronicler', n: 'master scribe', t: ['skill:Linguistics', 'skill:Profession (scribe)'], at: 1, v: n => n },
  { cls: 'Hidden Republic Agent', n: 'sailor and survivalist', t: 'skill:Profession (sailor)', at: 1, v: n => n },
  { cls: 'Hidden Republic Agent', n: "Hidden Unicorn Lord's blessing", t: 'skill:Perception', at: 5, v: () => 4 },
  { cls: 'Storm Kindler', n: 'oceanic spirit', t: ['skill:Fly', 'skill:Swim'], at: 1, v: n => n },
  { cls: 'Shieldmarshal', n: 'danger sense', t: 'init', at: 2, v: halfLevel },
  { cls: 'Stalwart Defender', n: 'damage reduction', t: 'dr', vs: '—', at: 5, v: steps({ 5: 1, 7: 3, 10: 5 }) },
  { cls: 'Living Monolith', n: 'fortified flesh', t: 'dr', vs: '—', at: 3, v: steps({ 3: 1, 5: 2, 8: 3 }) },
  { cls: 'Pain Taster', n: 'damage reduction', t: 'dr', vs: '—', at: 2, v: n => Math.floor(n / 2) },
  { cls: 'Hidden Order Knight Signifer', n: 'infernal resilience', t: 'dr', vs: 'chaotic', at: 9, v: () => 5 },
  { cls: 'Crimson Templar', n: 'shield of wings', t: 'resist:fire', at: 1, v: n => n >= 6 ? 30 : n >= 3 ? 10 : 5 },
  { cls: 'Balanced Scale of the Hidden Coin God', n: 'appraising eye', t: 'skill:Appraise', type: 'sacred', at: 2, v: () => 2 },
  { cls: 'Umbral Court Agent', n: 'umbral courtier', t: ['skill:Bluff', 'skill:Diplomacy', 'skill:Knowledge (nobility)'], type: 'competence', at: 1, v: n => n },
];
const ABILITY_BOOSTS = { 'Dragon Disciple': [[2, 'Str', 2], [4, 'Str', 2], [6, 'Con', 2], [8, 'Int', 2]] };
/** What class levels up to character level lvl add to an ability score. */
function abilityBoost(a, lvl) {
  let v = 0; for (const [cls, list] of Object.entries(ABILITY_BOOSTS)) { const n = levelsTaken(cls, lvl); if (n) for (const [l, ab, x] of list) if (n >= l && ab === a) v += x; }
  if (levelsTaken('Student of Perfection', lvl) >= 10 && pickedFor('Student of Perfection', 'perfect')[0] === a) v += 2;
  return v;
}

/* Aligned class: prestige level => how many levels of the aligned class's features it gives (hit dice, base attack, saves
   and skill ranks stay the prestige class's own). levelsIn() counts them, so features, choices, spells and class numbers
   follow. The player picks the class (CLASS_CHOICES); until then the class with the most levels before it counts. */
const ALIGNED = { 'Evangelist': n => Math.max(0, n - 1), 'Hidden Name 195 Warden': n => Math.floor(n / 2), 'Mortal Usher': n => Math.floor(n / 2) };
const alignedOptions = prestige => { const first = charLevelTaken(prestige); return first ? heldClasses(first - 1).map(([c, n]) => ({ n: c, levels: n })).sort((a, b) => b.levels - a.levels) : []; };
function alignedClass(prestige) {
  const opts = alignedOptions(prestige), pick = (((C.choices || {})[prestige] || {}).aligned || {})['2'];
  return (opts.find(o => lc(o.n) === lc(pick)) || opts[0] || {}).n || '';
}
/** Levels of class cls that prestige classes stand in for, up to character level upTo. */
function alignedLevels(cls, upTo) {
  let v = 0; for (const [p, n] of heldClasses(upTo)) { if (p !== cls && ALIGNED[p] && n > 1 && alignedClass(p) === cls) v += ALIGNED[p](n); }
  return v;
}
