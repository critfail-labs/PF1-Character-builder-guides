/* ---------- magic items that make a class feature stronger ----------
   GEAR_LEVELS: what the item raises: [item, levels it counts as more, only if]. gearLevels(what) is the best one worn.
   GEAR_USES: [item, the pool (82-resources.js), uses more a day, a note]. All of them add up. */
const evilWearer = () => /E$/.test(C.alignment || '');
const GEAR_LEVELS = {
  monk: [["Monk's Robe", 5], ['Hamatulatsu Robe', 5, evilWearer]], // the monk's AC bonus and unarmed damage; without monk levels those of a 5th-level monk
  bravery: [['Sash of the War Champion', 4], ['Band of the Stalwart Warrior', 4]], 'armor training': [['Sash of the War Champion', 4]],
  smite: [['Silver Smite Bracelet', 4], ['Bracers of the Avenging Knight', 4]], challenge: [['Vambraces of the Tactician', 2]],
  bloodline: [['Robe of Arcane Heritage', 4]],
};
const gearLevels = what => Math.max(0, ...(GEAR_LEVELS[what] || []).filter(([n, , only]) => wearing(n) && (!only || only())).map(([, v]) => v));
const GEAR_USES = [
  ["Druid's Vestment", /^wild shape$/, 1], ['Vestments of War', /^channel energy$/, 1], ['Vestments of War', /^lay on hand$/, 2], ['Bracelet of Mercy', /^lay on hand$/, 1], ['Armor of the Pious', /^lay on hand$/, 1],
  ['Bracers of the Merciful Knight', /^lay on hand$/, 2, 'heals 2d6 more (Bracers of the Merciful Knight)'], ["Monk's Robe", /^stunning fist$/, 1], ['Bane Baldric', /^bane$/, 5], ['Necklace of Ki Serenity', /^ki pool$/, 2],
  ['Resplendent Uniform Coat', /^tactician$/, 1], ...[1, 2, 3, 4, 5].map(n => [`Belt of Superior Maneuvers +${n}`, /^martial flexibility$/, 1]),
];
/** Extra dice of channeled energy from a phylactery of the character's kind. */
const channelDice = neg => wearing(`Phylactery of ${neg ? 'Negative' : 'Positive'} Channeling`) ? 2 : 0;
/** Manuals and tomes count as read: the best one of an ability on the Gear tab (inherentBonus, 30-calc.js). */
const TOMES = { Str: 'Manual of Gainful Exercise', Dex: 'Manual of Quickness of Action', Con: 'Manual of Bodily Health', Int: 'Tome of Clear Thought', Wis: 'Tome of Understanding', Cha: 'Tome of Leadership and Influence' };
const tomeRead = a => Math.max(0, ...C.gear.filter(g => !g.off && !g.forComp && (g.item || '').startsWith(TOMES[a])).map(g => +(/\+([1-5])\b/.exec(g.item) || [])[1] || 0));
