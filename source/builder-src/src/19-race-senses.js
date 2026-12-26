/* ---------- what a race sees ----------
   A race's senses are its standard traits named after one ("Darkvision", "Low-Light Vision") that no alternate trait
   replaces. RACE_SENSES has the rest, by "Race|Trait" ("*|Trait": every race): traits with another name or range, and
   what an alternate trait gives. Used by the sheet, the exports and the powers that extend darkvision. */
const SEES_DARK = 'Darkvision', SEES_LOW = 'Low-Light Vision';
const RACE_SENSES = {
  'Android|Exceptional Senses (Ex)': [SEES_DARK, SEES_LOW], 'Dhampir|Senses': [SEES_DARK, SEES_LOW], 'Rougarou|Senses': [SEES_LOW, 'Scent'], 'Svirfneblin|Senses': ['Darkvision 120 ft.', SEES_LOW], 'Tengu|Senses': [SEES_LOW],
  'Drow|Darkvision': ['Darkvision 120 ft.'], 'Munavri|Darkvision': ['Darkvision 120 ft.'], 'Adaro|Keen Scent (2 RP)': ['Keen scent 180 ft.'],
  'Adaro|Blindsense': ['Blindsense 30 ft.'], 'Sahuagin|Blindsense': ['Blindsense 30 ft.'],
  // alternate traits
  '*|Deep Sea Dweller': [SEES_DARK], '*|Scent': ['Scent'], 'Drow|Surface Infiltrator': [SEES_LOW], 'Duergar|Daysighted': [SEES_DARK], '*|Low-Light Vision': [SEES_LOW], '*|Darkvision': [SEES_DARK], 'Dwarf|Minesight': ['Darkvision 90 ft.'],
  'Dwarf|Dusksight': [SEES_LOW], '*|Blended View': [SEES_LOW, SEES_DARK], 'Gillman|Deep Gillman': [SEES_DARK], 'Gillman|Submerged': [SEES_LOW], 'Half-Elf|Drow-Blooded': [SEES_DARK], 'Half-Orc|Forest Walker': [SEES_LOW], 'Half-Orc|Vigilant Gaze': [SEES_LOW],
  'Half-Orc|Dragon Sight': ['Darkvision 120 ft.'], 'Half-Orc|Acute Darkvision': ['Darkvision 90 ft.'], 'Human|Draconic Heritage': ['Darkvision 10 ft.', SEES_LOW], 'Human|Heart of the Fey': [SEES_LOW], 'Human|Dimdweller': [SEES_DARK], 'Human|Fey Magic': [SEES_LOW],
  'Kobold|Day Raider': [SEES_LOW], 'Locathah|Deep Dweller': [SEES_DARK], 'Orc|Smeller': ['Scent 15 ft.'], 'Ratfolk|Surface Sprinter': [SEES_LOW], 'Tengu|Carrion Sense': ['Carrion scent'],
  'Undine|Deepsight': ['Darkvision 120 ft. (only underwater)'], 'Undine|Water Sense': ['Blindsense 30 ft. (creatures in the same water)'],
};
const isSense = n => /darkvision|low-light|scent|blindsense|blindsight|tremorsense|see in darkness/i.test(n);
/** The names of the senses the race gives, an alternate trait's in place of what it replaces. */
function raceSenses() {
  const built = [...builtTraits().map(t => t.n), ...((typeInfo(raceQ('type')) || {}).senses || [])].filter(isSense); if (customRace()) return built;
  const own = t => RACE_SENSES[`${t.race}|${noApos(t.n)}`] || (t.kind === 'standard' ? isSense(t.n) ? [t.n] : [] : RACE_SENSES['*|' + noApos(t.n)] || []);
  return [...new Set([...stdTraitsHeld(), ...altTraitsHeld()].flatMap(own)), ...built];
}
