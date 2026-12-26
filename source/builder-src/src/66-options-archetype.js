/* ---------- options only an archetype has ----------
   Many archetypes add options to a pick of their class ("a brute can select from any of the following vigilante talents").
   ARCH_OPTIONS lists them: { cls, arch, id (the class pick they join, CLASS_CHOICES), n: 'Name; Name', rows }. The rules
   text is read from the archetype, and so is the level it asks for. sections: options that are whole sections of the text (archTextSections). add: records given in full (a feat in place of a talent). rows: what an option changes besides its text (fields as in
   66-option-effects.js). borrow: [list, names, level]: options of another class the archetype may take. only: the archetype's
   options replace the class's own. Picks that only the archetype has stand in ARCH_PICKS. */
const ARCH_OPTIONS = [
  { cls: 'Alchemist', arch: 'Construct Rider', id: 'disc', n: 'Internal Reservoir; Vaporizing Reservoir; Widened Vaporizer' },
  { cls: 'Alchemist', arch: 'Crimson Chymist', id: 'disc', n: 'Arms of the Hidden Mantis God; Blood Sight; Improved Arms of the Hidden Mantis God; Ingest Venom' },
  { cls: 'Alchemist', arch: 'Ectoplasm Master', id: 'disc', n: 'Ectoplasmic Mutagen; Ectoplasmic Servant; Siphon Bomb' },
  { cls: 'Alchemist', arch: 'Eldritch Poisoner', id: 'disc', n: 'Antidote; Apothecary; Combine Toxins; Contact Toxin; Envenom; Lethal Toxin; Mind-Altering Toxin; Paralytic Toxin; Sickening Toxin; Tailored Toxin; Toxic Fumes' },
  { cls: 'Alchemist', arch: 'Gun Chemist', id: 'disc', n: 'Chemical Stability; Exploding Bullet; Fast Ordnance' },
  { cls: 'Alchemist', arch: 'Saboteur', id: 'disc', n: 'Bore Bomb; Complex Bomb; Grand Chameleon Mutagen; Greater Chameleon Mutagen; True Chameleon Mutagen', rows: { 'True Chameleon Mutagen': { min: 20 } } },
  { cls: 'Alchemist', arch: 'Winged Marauder', id: 'disc', n: 'Sipping Pet' },
  { cls: 'Alchemist', arch: 'Vaultbreaker', id: 'disc', borrow: ['rogue', 'expert leaper, fast stealth, ledge walker, nimble climber, wall scramble'] },
  { cls: 'Alchemist', arch: 'Crypt Breaker', id: 'disc', borrow: ['rogue', 'quick disable, trap spotter'] },
  { cls: 'Arcanist', arch: 'Blade Adept', id: 'exploit', n: 'Eldritch Blade; Magus Arcana; Spell Strike; Student of the Blade; Weapon Specialization', rows: { 'Student of the Blade': { feat: { names: ['Arcane Strike', 'Weapon Finesse', 'Weapon Focus'], txt: 'Arcane Strike, Weapon Finesse or Weapon Focus' } }, 'Weapon Specialization': { feat: 'Weapon Specialization' } } },
  { cls: 'Arcanist', arch: 'White Mage', id: 'exploit', n: 'Fast Healing', rows: { 'Fast Healing': { min: 11 } } },
  { cls: 'Investigator', arch: 'Star Watcher', id: 'talent', n: 'Precognition; Returning Star; Shooting Star' },
  { cls: 'Investigator', arch: 'Steel Hound', id: 'talent', add: [{ n: 'Extra Grit', text: 'The feat, in place of an investigator talent.', feat: 'Extra Grit' }, { n: 'Rapid Reload', text: 'The feat, in place of an investigator talent.', feat: 'Rapid Reload' }] },
  { cls: 'Investigator', arch: 'Dread Investigator', id: 'talent', borrow: ['alchemist-discoveries', 'alchemical zombie, mummification, preserve organs'] },
  { cls: 'Magus', arch: 'Elemental Knight', id: 'arcana', n: 'Assault Synergy; Energy Reflection; Energy Resistance Boost' },
  { cls: 'Magus', arch: 'Fiend Flayer', id: 'arcana', n: 'Fiendblade; Bypassing Strike' }, { cls: 'Magus', arch: 'Greensting Slayer', id: 'arcana', n: 'Dark Shifter' },
  { cls: 'Magus', arch: 'Hexbreaker', id: 'arcana', n: 'Improved Remove Curse; Wracking Dispel' },
  { cls: 'Magus', arch: 'Hexcrafter', id: 'arcana', n: 'Accursed Strike', borrow: ['witch-hexes', '', (r, k) => k >= ((r.min || 1) >= 18 ? 18 : (r.min || 1) >= 10 ? 12 : 1)] },
  { cls: 'Magus', arch: 'Hidden Ancient Imperium Artificer', id: 'arcana', n: 'Break Spell; Flurrying Arm; Sharpened Arm; Shielding Arm' },
  { cls: 'Magus', arch: 'Hidden Name 103 Dancer', id: 'arcana', n: 'Elasticity; Hidden Name 103 Curse; Spirit Fingers; Spirit Step' }, { cls: 'Magus', arch: 'Spellblade', id: 'arcana', n: 'Pool-Sourced Athame; Spellblade Parry; Throw Athame' },
  { cls: 'Mesmerist', arch: 'Cult Master', id: 'trick', n: 'Double; Extol; Avenge Me; Die for Me', rows: { 'Avenge Me': { min: 12 }, 'Die for Me': { min: 12 } } },
  { cls: 'Mesmerist', arch: 'Mindwyrm Mesmer', id: 'trick', n: 'Threatening Mien; Frightful Countenance', rows: { 'Frightful Countenance': { min: 12 } } },
  { cls: 'Oracle', arch: 'Black-Blooded Oracle', id: 'rev', n: 'Black Blood Spray; Dark Resilience; Darkvision', rows: { Darkvision: { fx: n => `sense:darkvision =${n >= 15 ? 90 : 60}` } } },
  { cls: 'Oracle', arch: 'Cyclopean Seer', id: 'rev', n: 'Doomsaying; Flash of Insight; Prescience' }, { cls: 'Oracle', arch: 'Dual-Cursed Oracle', id: 'rev', n: 'Misfortune; Fortune' },
  { cls: 'Oracle', arch: 'Community Guardian', id: 'rev', n: 'Spirit of Community; Renewing Radiance' }, { cls: 'Oracle', arch: 'Divine Numerologist', id: 'rev', n: 'Calculate the Odds; Program the Divine Algorithm' },
  { cls: 'Oracle', arch: 'Elementalist Oracle', id: 'rev', n: 'Elemental Linguist; Elemental Form' }, { cls: 'Oracle', arch: 'Enlightened Philosopher', id: 'rev', n: 'Mental Acuity', rows: { 'Mental Acuity': { min: 7 } } },
  { cls: 'Oracle', arch: 'Hermit', id: 'rev', n: "Recluse's Stride; Fade from Memory", rows: { "Recluse's Stride": { fx: 'speed +10' } } }, { cls: 'Oracle', arch: 'Inerrant Voice', id: 'rev', n: 'Vigilant Protector', rows: { 'Vigilant Protector': { min: 3 } } },
  { cls: 'Oracle', arch: 'Hidden Sultanate Prophet', id: 'rev', n: 'Divining Dance' }, { cls: 'Oracle', arch: 'Planar Oracle', id: 'rev', n: 'Planar Resistance' }, { cls: 'Oracle', arch: 'Possessed Oracle', id: 'rev', n: 'Two Minds' },
  { cls: 'Oracle', arch: 'Purifier', id: 'rev', n: 'See Sin; Celestial Armor; Sin Eater' }, { cls: 'Oracle', arch: 'Reincarnated Oracle', id: 'rev', n: 'Location Memories; Spirit Memories' }, { cls: 'Oracle', arch: 'River Soul', id: 'rev', n: 'River Flow' },
  { cls: 'Oracle', arch: 'Seer', id: 'rev', n: 'Natural Divination; Gift of Prophecy' }, { cls: 'Oracle', arch: 'Stargazer', id: 'rev', n: 'Guiding Star; Star Chart' }, { cls: 'Oracle', arch: 'Tree Soul', id: 'rev', n: 'Transform Wood; Living Steel Dolls' },
  { cls: 'Oracle', arch: 'Psychic Searcher', id: 'rev', borrow: ['investigator-talents', 'amazing inspiration, eidetic recollection, empathy, inspired alertness, item lore, perceptive tracking, tenacious inspiration'] },
  { cls: 'Psychic', arch: 'Mutation Mind', id: 'amp', n: 'Adhesive; Bite Attack; Bulging Eyes; Claws; Elongated Fingers; Elongated Legs; Energy Resistance; Enlarged Torso; Rubbery; Slimy; Aquatic Form; Enlarged Body; Multiple Eyes; Recuperation; Toppling Fists; Wings',
    rows: Object.fromEntries(['Aquatic Form', 'Enlarged Body', 'Multiple Eyes', 'Recuperation', 'Toppling Fists', 'Wings'].map(n => [n, { min: 11 }])) },
  { cls: 'Shaman', arch: 'Benefactor', id: 'hex', n: 'Boon Reservoir; Expanded Boon; Suppress Curse' }, { cls: 'Shaman', arch: 'Deep Shaman', id: 'hex', n: 'Buoyancy Control; Deep Heart' }, { cls: 'Shaman', arch: 'Serendipity Shaman', id: 'hex', n: 'Channel Luck; Fortune; Misfortune' },
  { cls: 'Shifter', arch: 'Elementalist Shifter', id: 'aspect', only: true, sections: ['Air', 'Earth', 'Fire', 'Water'] },
  { cls: 'Slayer', arch: 'Spiritslayer', id: 'talent', n: 'Disrupt Possession; Greater Spirit Sense; Improved Spirit Sense', rows: { 'Improved Spirit Sense': { feat: 'Improved Blind-Fight' }, 'Greater Spirit Sense': { feat: 'Greater Blind-Fight', min: 10 } } },
  { cls: 'Slayer', arch: 'Butterfly Blade', id: 'talent', add: [{ n: 'Bonus feat (butterfly blade)', text: 'A feat in place of a slayer talent. You do not need to meet its prerequisites.', free: true, feat: { names: ['Cutting Humiliation', 'Enforcer', 'Intimidating Prowess', 'Nerve-Racking Negotiator', 'Threatening Negotiator'], txt: 'butterfly blade feat' } }] },
  { cls: 'Slayer', arch: 'Witch Killer', id: 'talent', borrow: ['barbarian-rage-powers', 'clear mind, disruptive, eater of magic, spell sunder, spellbreaker, sunder enchantment, superstition, witch hunter'] },
  { cls: 'Vigilante', arch: 'Brute', id: 'vig', n: 'Awesome Blow; Heavy Punches; Scale Surroundings; Sizing Equipment; Total Destruction', rows: { 'Awesome Blow': { feat: 'Awesome Blow' }, 'Total Destruction': { feat: 'Throw Anything' } } },
  { cls: 'Vigilante', arch: 'Cabalist', id: 'vig', n: 'Bond of Blood; Familiar; Living Shadow; Necromantic Focus; Shadow Jump; Tattoo Chamber', rows: { 'Necromantic Focus': { feat: 'Spell Focus (necromancy)' } } },
  { cls: 'Vigilante', arch: 'Gunmaster', id: 'vig', n: "Deadeye; Death's Shot; Gunmaster Initiative; Lightning Reload; Quick Clear", rows: { 'Gunmaster Initiative': { fx: 'init +2' } } },
  { cls: 'Vigilante', arch: 'Half-Elf Double Scion', id: 'vig', n: 'Elven Weapon Command; Arrogant Strike; Slick Step', rows: { 'Elven Weapon Command': { feat: WEAPON_FEAT('Weapon Focus') } } },
  { cls: 'Vigilante', arch: 'Mounted Fury', id: 'vig', add: [{ n: 'Teamwork feat (mounted fury)', text: 'A teamwork feat you qualify for, in place of a vigilante talent. From 10th level each such pick gives one more teamwork feat.', feat: [[1, 'teamwork'], [10, 'teamwork']] }] },
  { cls: 'Vigilante', arch: 'Mutated Defender', id: 'vig', n: 'Mutant Blast; Mutant Evolution; Mutated Lobe' }, { cls: 'Vigilante', arch: 'Teisatsu', id: 'vig', n: 'Ki Power; Shadow Tricks' },
  { cls: 'Vigilante', arch: 'Warlock', id: 'vig', n: 'Arcane Striker; Elemental Armor; Familiar; Social Simulacrum; Tattoo Chamber', rows: { 'Arcane Striker': { feat: 'Arcane Strike' }, 'Elemental Armor': { on: [{ when: 'vigilante identity', fx: n => (e => n >= 16 ? `immune:${e} =1` : `resist:${e} =${n >= 8 ? 10 : 5}`)(pickedFor('Vigilante', 'elArmor')[0] || 'cold, electricity or fire') }] } } },
  { cls: 'Vigilante', arch: 'Zealot', id: 'vig', n: 'Channel Energy; Discern Lies; Empower Symbol; Stalwart; Stern Gaze; Zealot Smite', rows: { 'Stern Gaze': { fx: n => `skill:Intimidate morale +${Math.max(1, halfLevel(n))}; skill:Sense Motive morale +${Math.max(1, halfLevel(n))}` } } },
  { cls: 'Witch', arch: 'Veneficus Witch', id: 'hex', borrow: ['alchemist-discoveries', 'concentrate poison, poison conversion, sticky poison, malignant poison, nauseating flesh, poison touch', (r, k) => k >= ({ 'malignant poison': 10, 'nauseating flesh': 10, 'poison touch': 18 }[coptKey(r.n)] || 1)] },
  { cls: 'Witch', arch: 'Winter Witch', id: 'hex', n: 'Frostfoot; Frozen Caress' },
];

const archOptionText = new Map(); // "archetype|class" -> records
/** The records of one ARCH_OPTIONS row, their text read from the archetype. */
function archOptionRecs(row) {
  const key = `${row.arch}|${row.cls}`; if (archOptionText.has(key)) return archOptionText.get(key);
  const a = D.archetypes.find(x => x.n === row.arch && archKey(x.cls) === archKey(row.cls)) || {}, text = String(a.text || '').replace(/’/g, "'"), names = (row.n || '').split('; ').filter(Boolean);
  const start = n => { const m = new RegExp(`(?:^|\\n|[.] )\\*?${n}\\\\?\\*?\\s*(\\((?:Ex|Su|Sp)[^)]*\\))?\\s*(?::|(?<=\\)))\\s+`).exec(text); return m && { at: m.index + m[0].length, kind: m[1] || '', from: m.index }; };
  const out = names.map(n => ({ n, s: start(n) })).filter(x => x.s).map(({ n, s }) => {
    const rest = text.slice(s.at), stop = /\n+(?=\*?[A-Z][^\n:]{2,50}(?:\([^)]*\))?\s*:\s|This (?:ability )?(?:alters|replaces|modifies)|These replace)/.exec(rest), more = /[.] (?=[A-Z][\w' -]+ \((?:Ex|Su|Sp)\): )/.exec(rest);
    const body = rest.slice(0, Math.min(...[stop && stop.index, more && more.index + 1, rest.length].filter(x => x != null))).trim();
    const lv = /must be (?:at least )?(\d+)\w\w[ -]level/.exec(body) || /^At (\d+)\w\w level/.exec(body) || /must take this (?:revelation )?at (\d+)/.exec(body);
    return Object.assign({ n, kind: s.kind, text: body, arch: row.arch }, lv && { min: +lv[1] }, (row.rows || {})[n]); });
  if (row.borrow) { const [list, l, may] = row.borrow, want = l ? l.split(', ') : null;
    for (const r of list === 'rogue' ? ROGUE_TALENTS() : COPT.get(list) || []) if (!want || want.includes(tkey(r.n))) out.push(may ? Object.assign({}, r, { may: k => may(r, k), min: 1 }) : r); }
  if (row.sections) out.push(...archTextSections(row.arch, row.sections, '').map(r => Object.assign({ arch: row.arch }, r)));
  out.push(...(row.add || []).map(r => Object.assign({ arch: row.arch }, r)));
  archOptionText.set(key, out); return out;
}
/** What the character's archetypes add to a class pick (choiceRecs, 66-class-choices.js): { only, recs }. */
function archOptionsFor(cls, id, k) {
  const rows = ARCH_OPTIONS.filter(r => r.id === id && r.cls === cls && hasArch(r.arch)); if (!rows.length) return null;
  return { only: rows.some(r => r.only), recs: rows.flatMap(archOptionRecs).filter(r => !r.may || k == null || r.may(k)) };
}
for (const cls of new Set(ARCH_OPTIONS.map(r => r.cls))) for (const sp of CLASS_CHOICES[cls]) if (ARCH_OPTIONS.some(r => r.cls === cls && r.id === sp.id)) sp.more = k => archOptionsFor(cls, sp.id, k);

/* Picks only an archetype has: a CLASS_CHOICES spec with arch and at. */
const ARCH_PICK_ROWS = {}; // name -> what a pick changes besides its text
const archPick = (cls, arch, id, at, n, label, more) => { const row = { cls, arch, n, rows: ARCH_PICK_ROWS }; CLASS_CHOICES[cls].push(Object.assign({ id, arch, at, from: () => archOptionRecs(row), label }, more)); };
archPick('Monk', 'Scarred Monk', 'mort', [4, 7, 10, 13, 16, 19], 'Armor of Scars; Blood Eagle; Contortionist; Doll Face; Eyes Stitched Shut; Face Collector; Pain Binding; Rings of Pain; Share Pain; Third Eye; Tongueless Master; Torturous Vision', 'Mortification');
archPick('Monk', 'Black Asp', 'forbidden', [4, 5, 7, 11, 12, 13, 15, 17, 19], 'Black Asp Venom; Empty Mind; Greater Hidden Magic; Hidden Magic; Shifting Form', 'Forbidden ki power (optional, in place of the monk ability of this level)', { optional: true });
{ const rev = CLASS_CHOICES.Oracle.find(s => s.id === 'rev'); CLASS_CHOICES.Oracle.push(Object.assign({}, rev, { re: undefined, arch: 'Dual-Cursed Oracle', at: [5, 13] })); } // two more revelations
CLASS_CHOICES.Vigilante.push({ id: 'house', arch: 'Dragonscale Loyalist', at: 5, names: Object.keys(LOYALIST), label: 'Great house of Hidden Divided Kingdom (false allegiance)', info: (R, n, v) => v ? `Gives ${esc(LOYALIST[v] || '')}.` : '' });
/* What an archetype asks its player to choose, where the class has no such pick. */
const FAVORED_TERRAINS = ['Cold', 'Desert', 'Forest', 'Jungle', 'Mountain', 'Plains', 'Planes (one plane)', 'Swamp', 'Underground', 'Urban', 'Water'];
const FAVORED_TYPES = ['Aberration', 'Animal', 'Construct', 'Dragon', 'Fey', 'Humanoid (one subtype)', 'Magical beast', 'Monstrous humanoid', 'Ooze', 'Outsider (one subtype)', 'Plant', 'Undead', 'Vermin'];
const FOCI = ['Anger', 'Dedication', 'Despair', 'Fear', 'Hatred', 'Jealousy', 'Remorse', 'Zeal'], MANEUVER_NAMES = ['Bull rush', 'Dirty trick', 'Disarm', 'Drag', 'Grapple', 'Reposition', 'Steal', 'Sunder', 'Trip'], FOUR_ELEMENTS = ['Air', 'Earth', 'Fire', 'Water'];
const asPick = (cls, arch, id, at, label, more) => (CLASS_CHOICES[cls] = CLASS_CHOICES[cls] || []).push(Object.assign({ id, arch, at, label }, more));
const fromGrp = (grp, l) => () => (COPT.get(grp) || []).filter(r => !l || l.some(n => coptKey(r.n) === lc(n) || lc(r.n).startsWith(lc(n) + ' ')));
const every = (a, by) => everyN(a, by);
const revelationsOf = names => () => (COPT.get('oracle-mysteries') || []).filter(m => names.includes(lc(m.n))).flatMap(m => optionsInText(m, 'Revelations'));
const COURSE_FX = { 'Arachnid': n => n >= 12 ? 'speed:climb =30' : '', 'Falconine': n => n >= 12 ? 'speed:fly =40' : '', 'Ursine': n => n >= 12 ? `AC natural +${n >= 20 ? 3 : n >= 16 ? 2 : 1}` : '', 'Feline': '' }; // a wildsoul's course, in the vigilante identity
asPick('Arcanist', 'Blood Arcanist', 'arcbl', 1, 'Bloodline', { from: optionList('bloodline') });
asPick('Arcanist', 'Elemental Master', 'element', 1, 'Element', { names: FOUR_ELEMENTS }); asPick('Arcanist', 'School Savant', 'school1', 1, 'Arcane school', { from: optionList('school') });
asPick('Bloodrager', 'Id Rager', 'focus', 1, 'Atavistic focus', { from: fromGrp('phantom-focus', FOCI) });
archPick('Brawler', 'Constructed Pugilist', 'limb', [1, 6, 10, 12, 20], 'Flex Limb; Grapnel Arm; Limb Extender; Shielding Limb; Tight Grip; Vicious Blades; Vicious Spikes', 'Limb modification');
Object.assign(ARCH_PICK_ROWS, { 'Shielding Limb': { fx: 'AC shield +2' }, 'Tight Grip': { fx: 'skill:Climb +1' } });
asPick('Brawler', 'Hinyasi', 'maneuver', [4, 10, 16], 'Improvised maneuver', { names: ['Bull rush', 'Drag', 'Disarm', 'Sunder', 'Reposition', 'Trip'] });
asPick('Brawler', 'Turfer', 'terrain', every(3, 4), 'Favored turf', { names: FAVORED_TERRAINS }); asPick('Brawler', 'Hidden Viking Beast-Wrestler', 'beast', every(3, 4), 'Beast training: creature type', { names: FAVORED_TYPES });
asPick('Investigator', 'Psychic Detective', 'amp', 3, 'Phrenic amplification', { grp: 'psychic-phrenic-amplifications' });
asPick('Kineticist', 'Kinetic Chirurgeon', 'mercy', every(3, 2), 'Mercy (with kinetic healer)', { grp: 'paladin-mercies' });
asPick('Magus', 'Hexcrafter', 'hex', 4, 'Hex', { from: () => (COPT.get('witch-hexes') || []).filter(r => (r.min || 1) < 10) });
asPick('Mesmerist', 'Hate-Monger', 'enemy', 5, 'Favored enemy', { names: FAVORED_TYPES });
archPick('Mesmerist', 'Toxitician', 'injection', every(3, 4), 'Ability Decrease; Excruciating; Fortitude Decrease; Natural Armor Decrease; Reflex Decrease; Slow', 'Injection improvement');
archPick('Mesmerist', 'Vexing Daredevil', 'dfeint', every(3, 4), 'Blinding Strike; Combat Maneuver; Critical Strike; Outmanuever; Piercing Strike; Sloppy Defense; Surprise Strike', 'Dazzling feint');
asPick('Occultist', 'Curator', 'collection', [1, 6, 14], 'Extensive collection: school', { grp: 'occultist-implements', num: 2 });
asPick('Shaman', 'Name-Keeper', 'mystery', 1, 'Oracle mystery (scrolls)', { grp: 'oracle-mysteries' }); asPick('Shaman', 'Name-Keeper', 'spirit2', [1, 12], 'Second spirit (its spells)', { grp: 'shaman-spirits' });
asPick('Shaman', 'Possessed Shaman', 'sharedskill', 1, 'Shared skill (both of the same ability)', { from: () => skillRecs(), num: 2 });
asPick('Shaman', 'Speaker for the Past', 'past', [4, 6, 12, 14, 20], 'Revelation of the past', { from: revelationsOf(['ancestor', 'time']) });
archPick('Shifter', 'Adaptive Shifter', 'form', [1, ...every(2, 2)], 'Adaptive Defense; Aligned Adaptation; Aquatic Form; Climbing Form; Durable Form; Evasive Form; Giant Form; Resistant Form; Restoring Form; Scouting Form; Sensory Form; Sky Hunter Form; Spiked Form; Sprinting Form; Stretching Form', 'Reactive form');
asPick('Skald', 'Red Tongue', 'rtalent', [7, 12, 17], 'Rogue talent', { from: () => ROGUE_TALENTS().filter(r => !isAdvanced(r)) }); asPick('Skald', 'Totemic Skald', 'totem', 3, 'Totem', { grp: 'hunter-animal-focus' });
asPick('Slayer', 'Bloody Jake', 'terrain', 1, 'Favored terrain', { names: FAVORED_TERRAINS });
asPick('Spiritualist', 'Ectoplasmatist', 'emotion', [12, 16], 'Emotional focus of the lashes', { from: fromGrp('phantom-focus', FOCI.filter(x => x !== 'Remorse')) });
asPick('Spiritualist', 'Exciter', 'rage', [10, 14, 18], 'Rage power', { grp: 'barbarian-rage-powers' }); asPick('Spiritualist', 'Involutionist', 'spirit', 1, 'Spirit of the phantom', { grp: 'shaman-spirits' });
asPick('Swashbuckler', 'Azatariel', 'mercy', every(4, 4), 'Mercy (affection of Elysium)', { grp: 'paladin-mercies' });
asPick('Vigilante', 'Wildsoul', 'course', 1, 'Natural course', { from: () => archTextSections('Wildsoul', Object.keys(COURSE_FX), ':').map(r => Object.assign(r, { fx: COURSE_FX[r.n] })) }); asPick('Vigilante', 'Zealot', 'inquisition', 1, 'Inquisition', { grp: 'inquisitor-inquisitions' });
asPick('Vigilante', 'Warlock', 'bolt', 1, 'Mystic bolt damage', { names: ['Acid', 'Cold', 'Electricity', 'Fire'] });
asPick('Warpriest', 'Champion of the Faith', 'align', 1, 'Chosen alignment', { names: ['Chaos', 'Evil', 'Good', 'Law'] });
/** Options that are whole sections of an archetype's text: a line starts with the name (and the mark after it), up to the next name. */
function archTextSections(arch, names, mark, cls) { // cls: where two classes share the archetype's name
  const t = String((D.archetypes.find(a => a.n === arch && (!cls || a.cls === cls)) || {}).text || '').replace(/’/g, "'"), plain = n => n.replace(/[()]/g, '\\$&'), any = names.map(plain).join('|');
  return names.map(n => { const m = new RegExp(`\\n${plain(n)}${mark || '\\s*\\n'}\\s*([\\s\\S]*?)(?=\\n(?:${any})${mark || '\\s*\\n'}|$)`).exec(t); return { n, text: m ? m[1].trim() : '' }; });
}
const MAULER = ['feral mutagen', 'infuse mutagen', 'preserve organs', 'spontaneous healing'], discoveries = l => () => (COPT.get('alchemist-discoveries') || []).filter(r => l.includes(coptKey(r.n)));
CLASS_CHOICES.Brawler = CLASS_CHOICES.Brawler || [];
CLASS_CHOICES.Brawler.push({ id: 'disc', arch: 'Mutagenic Mauler', at: 10, from: discoveries(MAULER), label: 'Alchemist discovery', lv: () => 20 });
