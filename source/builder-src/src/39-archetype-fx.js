/* ---------- what archetypes do to the numbers, one row per feature ----------
   CLASS_FX_MORE: class -> rows as in CLASS_FX (38-class-fx.js, which reads them): [archetype, feature, class level it starts, effects, state].
   Bonuses that are always on for a skill, save or AC may also stand in ARCH_BONUS (33-archetype-bonuses.js); bonuses against something
   or somewhere ("+2 vs fear"), immunities, damage reduction, senses, speeds and everything tied to a state belong here.
   Every number is checked against the printed text, at each level it grows. */
const UP = everyFrom; // UP(first, each, max)(n): +1 at the first level and one more every so many levels
const saveVs = (v, what) => n => `saves +${typeof v === 'function' ? v(n) : v} vs ${what}`;
const skillWhen = (names, v, when) => n => skillsTo(names, typeof v === 'function' ? v(n) : v, when);
/** Ranger-style bonuses of a home terrain, for a state: initiative and the skills named. */
const inTerrain = (v, skills = 'Knowledge (geography), Perception, Stealth, Survival') => n => (b => `init +${b}; ${skillsTo(skills, b)}`)(typeof v === 'function' ? v(n) : v);
const terrainState = t => `In your terrain: ${t}`;
const rageStep = n => n >= 20 ? 3 : n >= 11 ? 2 : 1; // "increases when she gains greater rage and mighty rage"
const poisonUp = n => n >= 8 ? 6 : n >= 5 ? 4 : 2; // the alchemist's poison resistance, taken over by other resistances
const unarmored = fx => (n, M, R) => R.armor ? '' : typeof fx === 'function' ? fx(n, M, R) : fx;
const armoredIn = (kinds, fx) => (n, M, R) => kinds.includes(R.armor) ? typeof fx === 'function' ? fx(n, M, R) : fx : '';
const nativeDruid = (arch, name, terrain, more = '') => [arch, name, 2, inTerrain(halfLevel, 'Knowledge (geography), Perception, Stealth, Survival' + (more && ', ' + more)), terrainState(terrain)];
const natureLure = (arch, name, what, v = 4) => [arch, name, 4, saveVs(v, what)];
const CLASS_FX_MORE = {
  'Alchemist': [
    ['Aerochemist', 'bombs away', 2, n => `attack:ranged +${n >= 6 ? 2 + Math.floor((n - 6) / 4) : 1}`, 'Thrown weapon, target 10 ft. below'],
    ['Bogborn Alchemist', 'amphibious mutagen', 1, 'speed:swim =15', 'Amphibious mutagen'],
    ['Crypt Breaker', "crypt breaker's draught", 1, 'skill:Perception +4', "Crypt breaker's draught"], ['Crypt Breaker', 'trapfinding', 1, n => `${trapFinding(n)}; skill:Disable Device +${halfLevel(n)}`],
    ['Dragonblood Chymist', 'dragonblood mutagen', 1, n => (v => `ac natural +${v} stacks; Str alchemical +${v}; skill:Intimidate competence +2`)(n >= 16 ? 6 : n >= 12 ? 4 : 2), 'Dragonblood mutagen'],
    ['Dragonblood Chymist', 'draconic resistances', 2, n => n >= 10 ? immunes('paralysis, sleep') : 'saves +2 vs paralysis and sleep'],
    ['Ectochymist', 'cool-headed', 2, saveVs(poisonUp, 'death, fear and negative energy')], ['Eldritch Poisoner', 'apothecary', 1, skillWhen('Heal', halfLevel, 'when identifying or treating poison')],
    ['Energist', 'energist resistance', 2, n => `resist:negative energy =${n}`], ['Ice Chemist', 'cold sweat', 2, n => `resist:cold =${n}`], ['Hidden Name 181 Researcher', 'acid resistance', 3, 'resist:acid =5'],
    ['Energy Scientist', 'attuned resistance', 2, saveVs(2, 'your attuned element or its energy')], ['Fermenter', 'substance tolerance', 2, saveVs(n => n >= 10 ? 4 : n >= 8 ? 3 : 2, 'addiction')],
    ['Herbalist', 'herbalism', 1, skillWhen('Profession (herbalist)', halfLevel, 'when making alchemical items or gathering herbs')],
    ['Internal Alchemist', 'disease resistance', 3, n => n >= 10 ? 'immune:disease =1' : `saves +${poisonUp(n)} vs disease`], ['Mindchemist', 'perfect recall', 2, (n, M) => M.Int > 0 ? `skill:Knowledge +${M.Int}` : ''],
    ['Oozemaster', 'ooze resistance', 2, saveVs(n => n < 5 ? 2 : 3 + Math.floor((n - 5) / 3), 'the abilities of oozes')],
    ['Plague Bringer', 'disease resistance', 2, n => n >= 10 ? 'immune:disease =1' : `saves +${poisonUp(n)} vs disease`],
    ['Saboteur', 'chameleon mutagen', 1, n => `skill:Stealth circumstance +${halfLevel(n)}; speed:climb =${5 * Math.floor(landNow() / 10)}; Str mutagen -2`, 'Chameleon mutagen'],
    ['Trap Breaker', 'trapfinding', 2, n => `${trapFinding(n)}; skill:Disable Device +${halfLevel(n)}`],
    ['Vivisectionist', 'sneak attack', 1, n => `sneak +${UP(1, 2)(n)}`],
  ],
  'Antipaladin': [
    ['Insinuator', 'smite impudence', 1, (n, M) => `${M.Cha > 0 ? `attack +${n >= 20 ? 2 * M.Cha : M.Cha}; ` : ''}damage +${n >= 20 ? n : halfLevel(n)}`, 'Smite impudence'], ['Insinuator', 'aura of indomitability', 17, 'dr =10 vs the alignment opposite your outsider'],
    ['Knight of the Sepulcher', 'touch of the crypt', 5, n => n >= 11 ? 'saves +4 vs mind-affecting effects and death effects' : 'saves +2 vs mind-affecting effects, death effects and poison'],
    ['Knight of the Sepulcher', 'fortitude of the crypt', 8, () => `immune:poison =1${seesDark() ? '' : '; sense:darkvision =60'}`], ['Knight of the Sepulcher', 'cloak of the crypt', 10, immunes('energy drain, negative energy')],
    ['Knight of the Sepulcher', 'crypt lord', 15, immunes('death effects, paralysis, sleep, stunning, fatigue')], ['Knight of the Sepulcher', 'soul of the crypt', 17, 'dr =5 vs bludgeoning and good'],
  ],
  'Barbarian': [
    ['Armored Hulk', 'indomitable stance', 1, 'cmb +1 when overrunning; cmd +1 vs overrun; ref +1 vs trample; ac +1 vs charge attacks; attack +1 vs charging creatures; damage +1 vs charging creatures'],
    ['Armored Hulk', 'resilience of steel', 3, armoredIn('heavy', n => `ac +${UP(3, 3, 6)(n)} vs rolls to confirm a critical hit`)],
    ['Beastkin Berserker', 'savage rapport', 1, skillWhen('Handle Animal, Intimidate, Sense Motive', halfLevel, 'with your kind of animal')],
    ['Breaker', 'destructive', 1, n => `damage +${halfLevel(n)} when sundering or hitting an unattended object`], ['Breaker', 'battle scavenger', 6, n => `damage +${UP(6, 3)(n)} when using an improvised or broken weapon`],
    ['Brutal Pugilist', 'pit fighter', 3, (n, M, R) => (v => `cmb insight +${v} when using a maneuver you picked; cmd insight +${v} vs a maneuver you picked`)(R.armor ? 1 : 2)],
    ['Brutish Swamper', 'home', 2, inTerrain(n => n < 5 ? 2 : 3 + Math.floor((n - 5) / 3)), terrainState('swamp')], ['Brutish Swamper', "wrastlin'", 6, 'cmd +2 vs grapple', 'Rage'],
    ['Cave Dweller', 'tunnel vision', 3, n => `${seesDark() ? '' : 'sense:darkvision =60; '}skill:Perception +${UP(3, 3)(n)} when in darkness`], ['Cave Dweller', 'sun walker', 7, n => (v => `ac dodge +${v}; saves +${v} vs bright light`)(UP(7, 3)(n))],
    ['Dreadnought', 'rage', 1, n => (v => `Str morale +${v}; Con morale +${v}; will morale +${Math.floor(v / 2)}`)(RAGE_UP(n) / 2), 'Rage'], ['Dreadnought', 'stead gait', 1, n => `saves +${rageStep(n)} vs being slowed or held; cmd +${rageStep(n)} vs being slowed or held`], ['Dreadnought', 'fearless killer', 14, 'immune:fear =1', 'Rage'],
    ['Drunken Rager', 'tolerance', 3, saveVs(UP(3, 3), 'nausea, poison, sickness and drink')], ['Fearsome Defender', 'intractable', 1, saveVs(n => 2 * rageStep(n), 'pain')],
    ['Feral Gnasher', 'wicked improvisation', 12, n => `damage competence +${UP(12, 2)(n)} with natural attacks and improvised weapons`.replace('with', 'when using'), 'Rage'],
    ['Flesheater', 'hunger', 1, 'Int rage -2', 'Rage'], ['Flesheater', 'unbound rage', 11, () => `Str size +4; Dex size -2; Int unbound -2; ${growFx(1)}`, 'Unbound rage'],
    ['Geminate Invoker', 'rage', 1, n => `Con morale +${RAGE_UP(n)}; will morale +${RAGE_UP(n) / 2}; ref morale +${RAGE_UP(n) / 2}`, 'Rage'],
    ['Giant Stalker', 'harangue giant', 1, 'skill:Intimidate +2 when speaking Giant', 'Rage'],
    ['Jungle Rager', 'jungle endurance', 3, n => `fort +${UP(3, 3)(n)} vs hot weather and disease`], ['Jungle Rager', 'damage reduction', 8, n => `dr =${UP(8, 3, 5)(n)} vs —`], ['Mad Dog', 'rage', 4, n => (v => `Str morale +${v}; Con morale +${v}; will morale +${v / 2}; ac rage -2`)(RAGE_UP(n - 3)), 'Rage'], ['Mad Dog', 'damage reduction', 10, n => `dr =${UP(10, 3, 4)(n)} vs —`],
    ['Pack Hunter', 'in and out', 3, n => `ac dodge +${UP(3, 3, 6)(n)} vs attacks of opportunity`], ['Primal Hunter', 'rage', 1, n => `Str morale +${RAGE_UP(n)}; Con morale +${RAGE_UP(n)}; ac rage -2; attack:ranged +${1 + rageStep(n)}`, 'Rage'],
    ['Savage Barbarian', 'naked courage', 3, unarmored(n => (v => `ac dodge +${v}; saves morale +${v} vs fear`)(UP(3, 6)(n)))], ['Savage Barbarian', 'natural toughness', 7, unarmored(n => `ac natural +${UP(7, 3)(n)}`)],
    ['Savage Technologist', 'rage', 1, n => `Str morale +${RAGE_UP(n)}; Dex morale +${RAGE_UP(n)}; will morale +${RAGE_UP(n) / 2}`, 'Rage'],
    ['Scarred Rager', 'terrifying visage', 1, skillWhen('Intimidate', halfLevel, 'against humanoids who are no barbarians')], ['Sea Reaver', 'savage sailor', 3, skillWhen('Acrobatics, Climb, Profession (sailor), Survival, Swim', UP(3, 3), 'on or near water')],
    ['Sharptooth', 'swim like a fish', 1, n => `speed:swim =${10 + 5 * Math.floor(n / 5)}`],
    ['Superstitious', 'sixth sense', 3, n => (v => `init +${v} when you act in a surprise round; ac insight +${v} when in a surprise round`)(UP(3, 3)(n))],
    ['Superstitious', 'keen senses', 7, n => ['sense:low-light vision =0', n >= 10 && (seesDark() ? 'sense:darkvision +60' : 'sense:darkvision =60'), n >= 13 && 'sense:scent =0', n >= 16 && 'sense:blindsense =30', n >= 19 && 'sense:blindsight =30'].filter(Boolean).join('; ')],
    ['Titan Mauler', 'big game hunter', 1, 'attack:melee +1; ac dodge +1', 'Fighting a larger creature'], ['Titan Mauler', 'titanic rage', 14, () => `Str size +2; Dex size -2; ${growFx(1)}`, 'Titanic rage'],
    ['True Primitive', 'trophy fetish', 3, 'damage morale +1 when using a trophy weapon'],
    ['Urban Barbarian', 'crowd control', 1, skillWhen('Intimidate', halfLevel, 'when influencing crowds')], ...['Str', 'Dex', 'Con'].map(a => ['Urban Barbarian', 'rage', 1, n => `${a} morale +${RAGE_UP(n)}`, `Controlled rage: ${a}`]),
    ['Wildborn', 'live off the land', 3, n => `skill:Survival +${halfLevel(n)} when hunting or foraging; fort +${UP(3, 3)(n)} vs extreme temperatures`],
  ],
  'Bard': [
    ['Animal Speaker', 'animal friend', 1, skillWhen('Handle Animal', 4, 'with your chosen kinds of animal')], ['Archivist', 'magic lore', 2, n => `skill:Spellcraft +${halfLevel(n)} when identifying items or deciphering scrolls; saves +4 vs magical traps, language-dependent effects, symbols and glyphs`],
    ['Chronicler of Worlds', 'amoral scholar', 2, saveVs(4, 'effects that depend on your alignment')],
    ['Cultivator', "resist nature's lure", 2, saveVs(n => n >= 4 ? 4 : 2, 'the magic of fey, and effects on or of plants')], ['Daredevil', 'dauntless', 2, n => `saves morale +${UP(2, 4)(n)} vs mind-affecting effects`],
    ['Hidden Sun Goddess Dervish', 'spinning spellcaster', 5, 'concentration +4 when casting defensively'], ['Detective', 'arcane insight', 2, saveVs(4, 'illusions, and to see through disguises')],
    ['Dervish Dancer', 'rain of blows', 6, n => (v => `attack +${v}; ac dodge +${v}; ref +${v}`)(UP(6, 3, 5)(n)), 'Rain of blows'], ['Dirge Bard', 'haunted eyes', 2, saveVs(4, 'fear, energy drain, death effects and necromancy')], ['Dirge Bard', 'secrets of the grave', 2, skillWhen('Knowledge (religion)', halfLevel, 'when identifying undead')],
    ['Dragon Herald', 'coat of arms', 1, n => `resist:the energy of your dragon =${n}`], ['Hoaxer', 'versed in curses', 2, saveVs(4, 'curses, hexes and language-dependent effects')], ['Hoaxer', 'misery', 2, n => (v => `attack morale +${v} vs a cursed or hexed foe; damage morale +${v} vs a cursed or hexed foe; will morale +${v} vs spells of a cursed or hexed foe`)(n < 5 ? 1 : 1 + UP(5, 6)(n))],
    ['Impervious Messenger', 'unbroken stride', 8, n => `${skillsTo('Acrobatics, Climb, Fly, Ride', `insight +${halfLevel(n)}`)}; speed enhancement +${n >= 12 ? 30 : 10}`, 'Unbroken stride'], ['Impervious Messenger', 'cryptic whisper', 2, n => `skill:Linguistics +${halfLevel(n)}; skill:Bluff +${halfLevel(n)} when passing secret messages; saves +4 vs glyphs, symbols and language-dependent effects`],
    ['Luring Piper', 'fey secrets', 1, skillWhen('Bluff, Knowledge (nature), Perception, Sense Motive, Survival', halfLevel, 'when dealing with fey')], ['Luring Piper', "piper's attention", 2, 'saves +4 vs language-dependent, mind-affecting and sonic effects', 'Playing the pipes'],
    ['Masked Performer', 'seamless guise', 1, skillsTo('Disguise, Perform (act)', 10), 'Seamless guise'], ['Mute Musician', 'dulled horror', 2, saveVs(4, 'confusion, fear, insanity and the abilities of aberrations')], ['Phrenologist', 'phrenological knowledge', 1, skillWhen('Knowledge (arcana)', halfLevel, 'when reading skulls')],
    ['Provocateur', 'provocateur', 1, n => `${skillsTo('Bluff, Diplomacy, Intimidate', halfLevel(n), "when reducing someone's influence or attitude")}`], ['Ringleader (UI)', 'hidden plans', 2, saveVs(4, 'mind reading and being made to tell the truth')],
    ['Sandman', 'trap sense', 3, trapSense], ['Sandman', 'sneak attack', 5, n => `sneak +${UP(5, 5)(n)}`], ['Sea Singer', 'sea legs', 2, 'saves +4 vs air and water effects and being knocked prone; cmd +2 vs grapple, overrun and trip'],
    ['Silver Balladeer', 'pure heart', 2, saveVs(4, 'curses, hexes and charm')], ['Sorrowsoul', 'darkness denied', 2, saveVs(4, 'negative energy and death effects')], ['Sorrowsoul', 'spurn harm', 5, n => ['saves insight +2', n >= 11 && `sr =${11 + n}`, n >= 17 && 'dr =10 vs —'].filter(Boolean).join('; '), 'Spurn harm'],
    ['Street Performer', 'streetwise', 1, n => `${skillsTo('Bluff, Disguise, Knowledge (local), Sleight of Hand', halfLevel(n))}; ${skillsTo('Diplomacy, Intimidate', halfLevel(n), 'when influencing crowds or gathering information')}`],
    ['Wasteland Chronicler', 'wasteland specialist', 3, skillWhen('Diplomacy', halfLevel, 'with wasteland dwellers')],
  ],
  'Cavalier': [
    ['Castellan', 'castle defender', 1, n => (v => `ac +${v}; attack +${v}`)(n >= 11 ? 2 : 1), 'On higher ground'], ['Castellan', 'castle defender', 1, n => (v => `ac +${v}; ref +${v}`)(n >= 11 ? 2 : 1), 'In cover'], ['Castellan', 'castle lore', 3, inTerrain(n => n < 8 ? 2 : 4 + 2 * Math.floor((n - 8) / 5), 'Knowledge (engineering), Knowledge (local), Knowledge (nobility), Perception, Stealth'), terrainState('urban')], ['Circuit Judge', 'circuit', 1, skillWhen('Intimidate, Knowledge (local), Sense Motive', halfLevel, 'when in your circuit')],
    ['Daring Champion', 'nimble', 3, (n, M, R) => ['', 'light'].includes(R.armor || '') ? `ac dodge +${UP(3, 4, 5)(n)}` : ''],
    ['Disciple of the Pike', 'bigger they are', 1, 'ac dodge +1 vs larger creatures'], ['Disciple of the Pike', 'pike charge', 3, 'attack:melee +4', 'Charge with a polearm or spear'], ['Disciple of the Pike', 'monster hunter', 4, skillWhen('Knowledge', halfLevel, 'when identifying monsters')],
    ['Fell Rider', 'dread rider', 4, skillWhen('Intimidate', halfLevel, 'when mounted')], ['Fell Rider', 'rampage', 3, 'cmb +2 when overrunning mounted'], ['Ghost Rider', 'fearless', 3, 'immune:fear =1'],
    ['Green Knight', 'oaken vitality', 11, immunes('disease, infestations, poison')], ['Green Knight', 'indestructible', 20, 'Con +6; immune:death effects =1'],
    ['Hooded Knight', 'hero of the roads', 1, inTerrain(n => n >= 17 ? 6 : n >= 9 ? 4 : 2), terrainState('road')],
    ['Knight of Hidden Name 147', 'deflective shield', 4, (n, M, R) => (v => v > 0 ? `cmd +${v}` : '')(Math.min(Math.floor(n / 2), shieldBonusNow(R)))], ['Knight of Hidden Name 147', 'soul shield', 9, (n, M, R) => (v => v > 0 ? `saves +${v} vs ${n >= 17 ? 'curses and death effects' : 'curses'}` : '')(Math.min(Math.floor(n / 2), shieldBonusNow(R)))],
    ['Hidden Desert Satrapy Horselord', 'desert mastery', 3, inTerrain(n => n < 8 ? 2 : 4 + 2 * Math.floor((n - 8) / 5)), terrainState('desert')], ['Saurian Champion', 'nimble rider', 2, n => `ac dodge +${UP(2, 6, 4)(n)}`, 'Mounted'], ['Sister-in-Arms', 'challenge', 1, n => `damage:melee +${halfLevel(n)}`, 'Challenge'],
    ['Hidden Scarred Desert Drifter', 'spell severed', 12, () => `sr =${10 + C.level}`],
  ],
  'Cleric': [
    ['Blossoming Light', 'luminous font', 1, skillWhen('Diplomacy', halfLevel, 'with good creatures, or against an evil nature')], ['Cloistered Cleric', 'well-read', 2, 'saves +2 vs glyphs, runes, scrolls and symbols'], ['Divine Strategist', 'tactical expertise', 8, (n, M) => M.Int > 0 ? `attack:melee +${M.Int}` : 'attack:melee +0', 'Flanking or attack of opportunity'],
    ['Elder Mythos Cultist', 'unhinged mind', 1, 'will -2 vs mind-affecting effects'], ['Hidden Priest', 'false arcanist', 1, n => `skill:Bluff +${halfLevel(n)} when passing religious messages; ${skillsTo('Perception, Sense Motive', halfLevel(n), 'against agents of the law')}`],
    ['Hidden Crusader Land Priest', 'demonic knowledge', 1, skillWhen('Knowledge (planes)', halfLevel, 'about demons')], ['Roaming Exorcist', 'unseen revealed', 1, n => `skill:Perception +${halfLevel(n)} when finding haunts and incorporeal creatures; skill:Sense Motive +${halfLevel(n)} when finding possession and enchantment`],
    ['Sacred Attendant', 'nimble', 1, unarmored(n => `ac dodge +${1 + UP(2, 4)(n)}`)], ['Stoic Caregiver', 'midwife training', 1, skillWhen('Heal', 2, 'with expectant mothers and children')],
  ],
  'Druid': [
    ['Aerie Protector', 'sky and stone', 2, n => skillsTo('Knowledge (geography), Survival', halfLevel(n)), terrainState('mountain')], ['Aerie Protector', 'wind at her back', 4, 'saves +4 vs altitude and strong wind; cmd +4 vs strong wind'], natureLure('Ancient Guardian', 'unimpeachable', 'enchantment'),
    nativeDruid('Aquatic Druid', 'aquatic adaptation', 'water', 'Swim'), natureLure('Aquatic Druid', "resist ocean's fury", 'water spells and the abilities of aquatic creatures'), ['Aquatic Druid', 'deep diver', 13, n => `dr =${Math.floor(n / 2)} vs slashing or piercing`],
    nativeDruid('Arctic Druid', 'arctic native', 'cold'), ['Arctic Druid', 'arctic endurance', 4, 'immune:dazzled =1'], ['Blight Druid', 'blightblooded', 9, immunes('disease, sickened, nauseated')],
    natureLure('Cave Druid', 'resist subterranean corruption', 'the abilities of oozes and aberrations', 2), natureLure('Death Druid', "resist death's call", 'death effects, negative energy and energy drain'), ['Death Druid', 'negative immunity', 9, immunes('negative energy, energy drain')],
    ['Defender of the True World', 'fey empathy', 1, skillsTo('Bluff, Diplomacy, Intimidate', 'competence +2', 'with fey')], ['Defender of the True World', 'beguiling immunity', 9, 'immune:mind-affecting effects of fey =1'],
    nativeDruid('Desert Druid', 'desert native', 'desert'), ['Desert Druid', 'shaded vision', 9, `${immunes('blinded, dazzled')}; saves +2 vs gaze attacks, figments and patterns`], natureLure('Draconic Druid', "resist dragon's might", 'the magic of dragons'),
    ['Feral Child', 'native cunning', 3, trapSense], ['Feral Child', 'native fortitude', 4, saveVs(1, 'disease, exhaustion, fatigue, fear and poison')], natureLure('Goliath Druid', "face nature's might", 'the magic of giants'),
    natureLure('Green Scourge', 'resist unnatural influence', 'the magic and poison of aberrations'), natureLure('Halcyon Druid', 'resist fiendish influence', 'the magic of evil outsiders and evil spells'),
    nativeDruid('Jungle Druid', 'jungle guardian', 'jungle', 'Climb'), natureLure('Jungle Druid', 'torrid endurance', 'disease and the extraordinary abilities of animals and magical beasts'), natureLure('Kraken Caller', "resist the waves' lure", 'the magic of aquatic creatures'),
    ['Mooncaller', 'night sight', 2, () => seesDark() ? 'sense:darkvision +30' : seesLow() ? 'sense:darkvision =30' : 'sense:low-light vision =0'], natureLure('Mooncaller', 'resist call of the wild', 'confusion, daze, insanity and the abilities of shapechangers'), ['Mooncaller', 'purity of body', 9, 'immune:disease =1'], ['Mooncaller', 'wolfsbane', 13, n => `dr =${2 + UP(13, 3)(n)} vs silver`],
    nativeDruid('Mountain Druid', 'mountaineer', 'mountain', 'Climb'), ['Mountain Druid', 'mountain stance', 9, 'immune:petrification =1; saves +4 vs being moved; cmd +4 vs being moved'],
    natureLure('Naga Aspirant', "aspirant's enlightenment", 'the magic and poison of nagas'), natureLure('Hidden Mirror Lady Adept', 'resist fey influence', 'the magic of fey'), nativeDruid('Plains Druid', 'plains traveler', 'plains'),
    natureLure('Planar Extremist', 'resist the opposite', 'the magic of creatures of the opposite alignment', 2), natureLure('Reincarnated Druid', "resist death's touch", 'death effects, energy drain and necromancy'),
    nativeDruid('River Druid', 'read the currents', 'flowing water', 'Acrobatics, Swim'), ['Road Keeper', 'trodden path', 4, 'skill:Survival +4 when following tracks; saves +4 vs severe weather'], natureLure('Rot Warden', 'enduring druid', 'vermin and vermin swarms'),
    natureLure('Sky Druid', 'resist storm', 'air, electricity and weather effects'), ['Storm Druid', 'storm lord', 13, 'immune:deafened =1; saves +2 vs sonic'], ['Sunrider', 'desert born', 4, inTerrain(2), terrainState('desert')],
    nativeDruid('Swamp Druid', 'marshwight', 'swamp', 'Swim'), natureLure('Swamp Druid', 'pond scum', 'disease and the abilities of monstrous humanoids'), natureLure('Swarm Monger', 'child of pollution', 'disease and poison'),
    ['Tempest Druid', 'sodden shore sense', 1, skillWhen('Knowledge (nature), Survival', 4, 'in coastal or marshy lands')], ['Tempest Druid', 'electrical resistance', 3, 'resist:electricity =5'], natureLure('Tempest Tamer', 'whirlpool walker', 'air and water spells and creatures'),
    natureLure('Undine Adept', "resist water's call", 'the magic of water creatures, and water spells'), natureLure('Urban Druid', 'resist temptation', 'divinations and enchantments', 2), ['Urban Druid', 'mental strength', 9, immunes('charm, compulsion')], ['Urushiol', 'venom immunity', 4, 'immune:poison =1'],
  ],
};
/** The shield bonus to AC the character has now (Knight of Hidden Name 147). */
const shieldBonusNow = R => Math.max(0, ...R.E.filter(e => e.t === 'ac' && e.type === 'shield' && e.v > 0).map(e => e.v));
