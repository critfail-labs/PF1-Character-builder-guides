/* ---------- numbers an archetype changes ----------
   ARCH_FRAME: Hit Die, skill ranks per level, base attack bonus and base saves of a class with an archetype.
   ARCH_BONUS: bonuses that are always on. ARCH_ABIL: an ability modifier added to a skill, save or initiative.
   ARCH_SWAP: another ability in place of the usual one. Bonuses that need a terrain, a rage, a panache point, a certain foe
   or a choice made in play are left out: the archetype's text says when they count, and misc bonuses take them. */

/* skp: skill ranks per level (a text such as '+2' adds). hd: Hit Die. bab, fort, ref, will: class level => base value. */
const HALF_LV = n => Math.floor(n / 2), GOOD_SAVE = n => 2 + Math.floor(n / 2), POOR_SAVE = n => Math.floor(n / 3);
const ARCH_FRAME = [
  { cls: 'Cleric', arch: 'Cardinal', skp: 6, bab: HALF_LV }, { cls: 'Druid', arch: 'Feyspeaker', skp: 6, bab: HALF_LV },
  ...['Armiger', 'Lore Warden', 'Lore Warden (PFS Field Guide)', 'Opportunist'].map(arch => ({ cls: 'Fighter', arch, skp: '+2' })),
  ...['Child of the Hidden Moon Goddess and the Hidden Wizard God', 'Seasoned Commander', 'Skirmisher', 'Tactician'].map(arch => ({ cls: 'Fighter', arch, skp: 4 })),
  { cls: 'Magus', arch: 'Puppetmaster', skp: 4 }, ...['Faithful Wanderer', 'Knight of Coins', 'Tortured Crusader'].map(arch => ({ cls: 'Paladin', arch, skp: 4 })),
  { cls: 'Rogue', arch: 'Eldritch Scoundrel', skp: 4 }, ...['Avenging Beast', 'Cabalist', 'Magical Child', 'Warlock', 'Zealot'].map(arch => ({ cls: 'Vigilante', arch, skp: 4 })),
  ...['Cloistered Cleric', 'Herald Caller', 'Roaming Exorcist'].map(arch => ({ cls: 'Cleric', arch, skp: 4 })), { cls: 'Fighter', arch: 'Pack Mule', skp: 4 }, { cls: 'Warpriest', arch: 'Cult Leader', skp: 4 },
  ...['Eldritch Raider', 'Skulking Slayer'].map(arch => ({ cls: 'Rogue', arch, skp: 6 })), { cls: 'Vigilante', arch: 'Mutated Defender', bab: n => n }, { cls: 'Rogue', arch: 'Street Magician', skp: '-2' },
  { cls: 'Summoner', arch: 'First Worlder', hd: 6 },
  { cls: 'Kineticist', arch: 'Dark Elementalist', fort: POOR_SAVE, ref: POOR_SAVE, will: GOOD_SAVE },
  { cls: 'Vigilante', arch: 'Brute', fort: GOOD_SAVE, ref: POOR_SAVE, will: POOR_SAVE },
];
const frameOf = (cls, k) => ARCH_FRAME.find(r => r[k] != null && archKey(r.cls) === archKey(cls) && hasArch(r.arch));
/** Hit Die and skill ranks per level (before Intelligence) of a class with the character's archetypes. */
const classHd = cls => (frameOf(cls, 'hd') || CLS(cls)).hd;
const classSkp = cls => { const r = frameOf(cls, 'skp'), base = CLS(cls).skp; return !r ? base : typeof r.skp === 'string' ? base + +r.skp : r.skp; };
/** Base attack bonus or a base save of n levels in a class. k: 'bab' | 'fort' | 'ref' | 'will'; usual: the class table's value. */
const classBase = (cls, n, k, usual) => { const r = frameOf(cls, k); return r ? r[k](n) : usual; };

/* [archetype, feature, class level it starts, value, what it adds to, bonus type]. Value: 'half' = half the class level (at least 1),
   a number, or class level => number; last, more fields of the effect. "Adds to" names skills, or: init, will, ref, fort, saves, ac, cmd, cmb. */
const step = everyFrom;
const ARCH_BONUS = {
  'Alchemist': [['Aerochemist', 'aerodynamic prowess', 2, n => n >= 8 ? 6 : n >= 5 ? 4 : 2, 'Fly'], ['Alchemical Sapper', 'master engineer', 2, 'half', 'Knowledge (engineering), Craft (stonemasonry), Craft (traps)'], ['Horticulturist', 'plant voice', 2, 2, 'Knowledge (nature), Survival']],
  'Barbarian': [['Fearsome Defender', 'silent threat', 3, step(3, 3), 'Intimidate'], ['Untamed Rager', 'feral appearance', 3, step(3, 3), 'Intimidate']],
  'Bard': [['Archaeologist', 'clever explorer', 2, 'half', 'Disable Device, Perception'], ['Brazen Deceiver', 'shameless scoundrel', 1, 'half', 'Bluff, Disguise, Stealth'], ['Court Bard', 'heraldic expertise', 1, 'half', 'Diplomacy, Knowledge (history), Knowledge (local), Knowledge (nobility)'],
    ['Court Fool', 'buffoonery', 1, 'half', 'Acrobatics, Bluff, Climb, Disguise'], ['Daredevil', 'agile', 1, 'half', 'Acrobatics, Bluff, Climb, Escape Artist'], ['Dervish Dancer', 'versatile dance', 2, 'half', 'Perform (dance)'], ['Detective', 'eye for detail', 1, 'half', 'Knowledge (local), Perception, Sense Motive'],
    ['Dragon Herald', 'dragon voice', 1, 'half', 'Intimidate, Diplomacy'], ['Fey Prankster', 'mischievous talent', 1, 'half', 'Bluff, Disguise, Sleight of Hand, Stealth'], ['Geisha', 'geisha knowledge', 1, 'half', 'Craft (calligraphy), Diplomacy, Knowledge (nobility)'], ['Hoaxer', 'counterfeiter', 1, 'half', 'Appraise, Bluff, Sleight of Hand'],
    ['Magician', 'magical talent', 1, 'half', 'Knowledge (arcana), Spellcraft, Use Magic Device'], ['Negotiator', 'hard bargainer', 1, 'half', 'Bluff, Diplomacy, Intimidate, Knowledge (local), Sense Motive'], ['Sandman', 'master of deception', 1, 'half', 'Bluff, Sleight of Hand, Stealth'],
    ['Sea Singer', 'world traveler', 1, 'half', 'Knowledge (geography), Knowledge (local), Knowledge (nature), Linguistics'], ['Solacer', 'learned physician', 5, 'half', 'Heal'], ['Thundercaller', 'bound to the land', 1, 'half', 'Handle Animal, Knowledge (nature), Survival'],
    ['Voice of the Hidden Clockwork Goddess', "Hidden Clockwork Goddess's knowledge", 1, 'half', 'Knowledge (arcana), Knowledge (dungeoneering), Knowledge (engineering), Knowledge (religion)'], ['Voice of the Wild', 'wild knowledge', 1, 'half', 'Knowledge (nature)'], ['Wasteland Chronicler', 'wasteland knowledge', 1, 'half', 'Knowledge (geography), Knowledge (local), Knowledge (nature), Knowledge (planes), Survival'],
    ['Wit', 'way with words', 1, n => Math.min(6, 1 + Math.floor(n / 4)), 'Bluff, Diplomacy, Intimidate, Linguistics, Sense Motive'], ['Wit', 'quick witted', 2, 'half', 'init']],
  'Bloodrager': [['Hag-Riven', 'scarred hide', 7, step(7, 3, 5), 'ac', 'natural']],
  'Cavalier': [['Constable', 'apprehend', 2, n => 1 + (n >= 7 ? 1 + Math.floor((n - 7) / 5) : 0), 'Perception'], ['Courtly Knight', 'social presence', 1, n => Math.min(6, 1 + Math.floor(n / 4)), 'Bluff, Diplomacy, Intimidate, Sense Motive']],
  'Cleric': [['Hidden Hell Prince Advocate', 'devil in the details', 1, 'half', 'Profession (barrister)', 'insight'], ['Cloistered Cleric', 'breadth of knowledge', 1, 'half', 'Knowledge'], ['Divine Strategist', 'master tactician', 1, 'half', 'init'], ['Elder Mythos Cultist', 'forbidden knowledge', 1, 2, 'Knowledge (arcana), Knowledge (dungeoneering), Knowledge (history), Knowledge (planes), Knowledge (religion)', 'profane']],
  'Druid': [['Ancient Guardian', 'patience of nature', 2, 'half', 'Diplomacy, Perform (oratory), Sense Motive', 'insight'], ['Cave Druid', 'cavesense', 1, 2, 'Knowledge (dungeoneering), Survival'], ['Draconic Druid', 'dragon sense', 1, 2, 'Knowledge (arcana), Knowledge (history)'], ['Green Faith Initiate', "mediator's ear", 3, 'half', 'Diplomacy, Sense Motive'],
    ['Green Scourge', 'aberration sense', 1, 2, 'Knowledge (dungeoneering)'], ['Halcyon Druid', 'peacekeeper', 1, 'half', 'Diplomacy, Knowledge (local)'], ['Nature Priest', 'studious piety', 1, 1, 'Knowledge (religion)'], ['Restorer', 'healing touch', 1, 2, 'Heal'], ['River Druid', 'ferrier', 1, 2, 'Diplomacy, Knowledge (nature)'], ['Swarm Monger', 'shadowy opportunist', 1, 2, 'Knowledge (local), Stealth']],
  'Fighter': [['Aerial Assaulter', 'aerial expertise', 2, n => 2 * step(2, 4, 5)(n), 'Fly'], ['Archer', 'hawkeye', 2, step(2, 4), 'Perception'], ['Dragonheir Scion', 'draconic defense', 3, n => n >= 13 ? 3 : n >= 7 ? 2 : 1, 'ac', 'natural'],
    ['Lore Warden (PFS Field Guide)', 'maneuver mastery', 3, n => 2 * step(3, 4, 4)(n), 'cmb, cmd'], ['Swarm Fighter', 'athletic prowess', 1, 'half', 'Acrobatics, Climb'], ['Tactician', 'tactical awareness', 2, step(2, 4, 5), 'init']],
  'Gunslinger': [['Mysterious Stranger', 'lucky', 2, step(2, 4, 5), 'will', 'luck'], ['Siege Gunner', 'engineer training', 2, 'half', 'Knowledge (engineering)'], ['Thronewarden', 'hair-trigger reflexes', 2, step(2, 4), 'init']],
  'Hunter': [['Patient Ambusher', 'trapfinding', 1, 'half', 'Disable Device']],
  'Inquisitor': [['Cloaked Wolf', 'lure prey', 1, 'half', 'Disguise, Sleight of Hand', 'morale'], ['Royal Accuser', 'meticulous inspection', 1, 'half', 'Perception', 'morale'], ['Sworn of the Eldest', 'feytongue', 1, 'half', 'Bluff, Diplomacy', 'morale'], ['Tactical Leader', "leader's words", 1, 'half', 'Diplomacy', 'morale'], ['Umbral Stalker', 'swift and silent', 1, 'half', 'Acrobatics, Stealth', 'morale']],
  'Investigator': [['Cult Hunter', 'sense madness', 1, 'half', 'Sense Motive'], ['Jinyiwei', 'suspicious mind', 1, 'half', 'Sense Motive'], ['Questioner', 'know-it-all', 2, step(2, 3, 6), 'Knowledge'], ['Scavenger', 'gadgetry', 1, n => n, 'Craft (clockwork)', 'competence'],
    ['Conspirator', 'underhanded', 1, 'half', 'Disguise'], ['Engineer', 'mechanical understanding', 3, step(3, 3), 'Knowledge (engineering)'], ['Forensic Physician', 'medical expertise', 1, 'half', 'Heal'], ['Guardian of Immortality', "guardian's gaze", 2, 'half', 'Sense Motive'], ['Guardian of Immortality', "orchid's drop", 11, 1, 'saves', 'alchemical'],
    ['Hidden University City Inspector', 'keen mind', 3, step(3, 6, 3), 'Perception, will'], ['Profiler', 'expert profiler', 2, 'half', 'Sense Motive'], ['Ruthless Agent', 'enhanced intimidation', 1, 'half', 'Intimidate'], ['Star Watcher', 'starfinding', 1, 'half', 'Knowledge (geography)'], ['Hidden Law Monitor Arbiter', 'Hidden Law Monitor', 1, 'half', 'Linguistics']],
  'Medium': [['Storyteller', 'knowledge of tales', 1, n => 1 + Math.floor(n / 4), 'Knowledge']],
  'Mesmerist': [['Cult Master', 'insidious personality', 1, 'half', 'Diplomacy'], ['Enigma', 'veiled steps', 1, n => Math.max(1, Math.floor(n / 4)), 'Stealth'], ['Gaslighter', 'consummate cruelty', 1, 'half', 'Intimidate'], ['Mindwyrm Mesmer', 'innate coercion', 1, 'half', 'Intimidate'], ['Toxitician', 'deft fingers', 1, 'half', 'Sleight of Hand'],
    ['Vexing Trickster', 'consummate trickster', 1, n => Math.min(6, 1 + Math.floor((n - 1) / 3)), 'Bluff, Disguise, Sleight of Hand, Stealth']],
  'Monk': [['Ironskin Monk', 'iron skin', 1, n => 1 + Math.floor(n / 4), 'ac', 'natural', { own: true }], ['Ki Mystic', 'mystic prescience', 13, n => n >= 20 ? 4 : 2, 'ac', 'insight'], ['Monk of the Sacred Mountain', 'iron monk', 2, 1, 'ac', 'natural'], ['Nimble Guardian', 'nimble reflexes', 3, 2, 'ref'], ['Nornkith', 'forewarned', 1, 'half', 'init'], ['Perfect Scholar', 'lore', 3, 'half', 'Knowledge'], ['Sohei', 'devoted guardian', 1, 'half', 'init'], ['Terra-Cotta Monk', 'stone grip', 5, n => n, 'Climb']],
  'Ninja': [['Mask of the Living God', 'stern gaze', 3, 'half', 'Intimidate, Sense Motive', 'morale']],
  'Occultist': [['Planar Harmonizer', 'planar scholar', 2, 'half', 'Knowledge (planes)']],
  'Paladin': [['Stonelord', 'heartstone', 2, step(2, 4, 5), 'ac', 'natural'], ['Stonelord', 'heartstone', 2, HALF_LV, 'dr', undefined, { vs: 'adamantine' }]],
  'Ranger': [['Fortune-Finder', 'hinterlander', 1, 'half', 'Climb, Swim'], ['Freebooter', 'fast swimmer', 7, 2, 'Swim'], ['Groom', 'scout the area', 3, 4, 'Knowledge (local)'], ['Wild Stalker', 'strong senses', 1, n => step(1, 4)(n) + (sheetSenses().some(x => /low-light/i.test(x)) ? 1 : 0), 'Perception'], ['Wilderness Medic', 'herbalist training', 1, 'half', 'Heal, Profession (herbalism)']],
  'Rogue': [['Discretion Specialist', 'fast talker', 1, 'half', 'Bluff, Diplomacy, Intimidate'], ['Escapologist', 'elusive', 1, 'half', 'Disable Device, Escape Artist'], ['Filcher', 'rummage', 3, step(3, 3), 'Appraise'], ['Hidden Rebel City Rebel', 'sophisticated stealth', 3, step(3, 3), 'Knowledge (nobility)'], ['Needler', 'adroit poisoner', 2, n => n >= 8 ? 4 : 2, 'Sleight of Hand'],
    ['Rake', "rake's smile", 3, step(3, 3), 'Bluff, Diplomacy', 'morale'], ['River Rat', 'swamper', 1, 'half', 'Swim'], ['Sanctified Rogue', 'divine purpose', 4, 1, 'fort, will', 'sacred'], ['Hidden Wanderer Gangs Swindler', 'poker face', 3, step(3, 3), 'Bluff, Profession (gambler), Sense Motive'], ['Hidden Wanderer Gangs Swindler', 'no fool', 4, step(4, 4, 5), 'will'],
    ['Sharper', 'scam artist', 1, 'half', 'Bluff, Sleight of Hand'], ['Sharper', 'lucky save', 3, step(3, 6, 3), 'saves', 'luck'], ['Smuggler', 'conceal item', 1, 'half', 'Sleight of Hand'], ['Tidal Trickster', 'wisdom of the waves', 3, 'half', 'Bluff'], ['Underground Chemist', 'chemical weapons', 2, 'half', 'Craft (alchemy)']],
  'Skald': [['Battle Scion', 'courtly presence', 1, () => halfLevel(C.level), 'Intimidate'], ['Hidden Orc Hold War Drummer', 'fearsome mien', 1, 'half', 'Intimidate, Bluff'], ['Fated Champion', 'watcher of the weave', 2, 'half', 'init', 'insight'], ['Twilight Speaker', 'twilight envoy', 1, 'half', 'Bluff, Diplomacy, Sense Motive']],
  'Slayer': [['Vanguard', 'lookout', 1, 'half', 'init'], ['Velvet Blade', 'courtly graces', 1, 'half', 'Knowledge (nobility)']],
  'Swashbuckler': [['Daring Infiltrator', 'quick-tongued', 2, step(2, 4), 'Bluff'], ['Shackles Corsair', 'swagger', 3, step(3, 4), 'Intimidate']],
  'Vigilante': [['Experimenter', 'forbidden science', 1, 'half', 'Knowledge (engineering)']],
  'Warpriest': [['Cult Leader', 'well-hidden', 1, 2, 'Disguise, Stealth']],
  'Witch': [['Scarred Witch Doctor', 'scarshield', 1, 'half', 'ac', 'natural', { enh: true }]],
  'Wizard': [['Hidden Devil Empire: Hidden Devil Capital Academy Infernal Binder', 'planar knowledge', 1, 3, 'Knowledge (planes)'], ['Worldseeker', 'walk the planes', 1, 2, 'Knowledge (planes)']],
};
const NOT_SKILLS = new Set(['init', 'will', 'ref', 'fort', 'saves', 'ac', 'cmd', 'cmb', 'dr']);
const bonusTargets = t => t.split(/, (?![^(]*\))/).map(x => NOT_SKILLS.has(x) ? x : 'skill:' + x);
/** ARCH_BONUS as effects for this character. A row's last field: vs (what damage reduction doesn't stop), own (adds to others of its type), enh (an enhancement to natural armor). */
const archetypeBonuses = () => Object.entries(ARCH_BONUS).flatMap(([cls, rows]) => { const n = levelsOf(cls); if (!n) return [];
  return rows.filter(([arch, , at]) => n >= at && hasArch(arch)).flatMap(([arch, name, , v, to, type, more]) => bonusTargets(to).map(t => Object.assign({ t, type: type || 'untyped', v: v === 'half' ? t === 'init' && cls === 'Cleric' ? half(n) : halfLevel(n) : typeof v === 'function' ? v(n) : v, src: `${arch}: ${name}` }, more))); });

/* [class, archetype, feature, class level, ability, what its modifier is added to] */
const ARCH_ABIL = [
  ['Medium', 'Uda Hidden Name 93', "hidden name 93's secrets", 2, 'Cha', 'Knowledge'],
  ['Paladin', 'Oath of Chastity', 'pure of mind', 2, 'Cha', 'will'],
  ['Inquisitor', 'Green Faith Marshal', 'wild lore', 1, 'Wis', 'Knowledge (nature)'], ['Inquisitor', 'Heretic', 'lore of escape', 1, 'Wis', 'Bluff, Stealth'], ['Inquisitor', 'Infiltrator', 'guileful lore', 1, 'Wis', 'Bluff, Diplomacy'], ['Inquisitor', 'Reaper of Secrets', 'deceitful lore', 1, 'Wis', 'Bluff, Disguise'],
  ['Inquisitor', 'Sworn of the Eldest', 'disarming discernment', 1, 'Cha', 'Sense Motive'], ['Inquisitor', 'Urban Infiltrator', 'gifted detective', 1, 'Wis', 'Bluff, Disguise'], ['Magus', 'Kensai', 'iaijutsu', 7, 'Int', 'init'], ['Rogue', 'Kitsune Trickster', "kitsune's guile", 1, 'Int', 'Bluff, Diplomacy, Disguise, Sense Motive'],
];
/* [class, archetype, feature, class level, ability used, what for, usual ability (saves and initiative)] */
const ARCH_SWAP = [
  ['Investigator', 'Empiricist', 'ceaseless observation', 2, 'Int', 'Disable Device, Perception, Sense Motive, Use Magic Device'], ['Monk', 'Brazen Disciple', "efreeti's guile", 3, 'Wis', 'Bluff, Disguise'], ['Magus', 'Deep Marshal', 'deep lore', 1, 'Int', 'Profession (miner)'],
  ['Investigator', 'Lamplighter', 'ready for the revelation', 3, 'Int', 'init', 'Dex'], ['Psychic', 'Psychic Marauder', 'skewed mentality', 2, 'Cha', 'will', 'Wis'],
];
const archRowOn = ([cls, arch, , at]) => hasArch(arch) && levelsOf(cls) >= at;
/** Ability modifiers archetypes add, and the difference a swapped ability makes to a save or initiative. */
const archetypeAbilities = M => [
  ...ARCH_ABIL.filter(archRowOn).flatMap(([, arch, name, , a, to]) => M[a] > 0 ? bonusTargets(to).map(t => ({ t, type: 'untyped', v: M[a], src: `${arch}: ${name} (${a})` })) : []),
  ...ARCH_SWAP.filter(r => r[6] && archRowOn(r) && M[r[4]] !== M[r[6]] && (r[5] !== 'init' || M[r[4]] > M[r[6]])).map(([, arch, name, , a, to, was]) => ({ t: to, type: 'untyped', v: M[a] - M[was], src: `${arch}: ${name} (${a} instead of ${was})` })),
];
/** The ability an archetype uses for a skill: { a, src } or null. */
/** Ranks a possessed shaman's spirits lend her in the two skills she chose; they use her Wisdom. */
const sharedRanks = n => hasArch('Possessed Shaman') && pickedFor('Shaman', 'sharedskill').includes(n) ? levelsIn('Shaman') : 0;
/** A cavalier's or samurai's mount, or a divine commander's: no armor check penalty on Ride checks. */
const ridesUnhindered = () => hasArch('Divine Commander') || (['Cavalier', 'Samurai'].some(c => levelsIn(c)) && !replacedBy('mount'));
const archAbilSwap = n => { const r = ARCH_SWAP.find(x => !x[6] && archRowOn(x) && x[5].split(', ').includes(n)); return r ? { a: r[4], src: `${r[1]}: ${r[2]}` } : sharedRanks(n) ? { a: 'Wis', src: 'Possessed Shaman: shared skill' } : null; };

/* Bonus feats an archetype gives, where its text doesn't use the words archetypeFeats() (30-calc.js) reads:
   [archetype, class level, feats]. Feats that need a wielded weapon, a form or a pick, and those of a companion, are left out. */
const ARCH_GIVES = Object.fromEntries(Object.entries({
  'Chirurgeon': [5, 'Skill Focus (Heal)'], 'Wildborn': [1, 'Improved Unarmed Strike, Catch Off-Guard'], 'Arcane Duelist': [1, 'Arcane Strike'], 'Brazen Deceiver': [2, 'Spellsong'], 'Hidden Sun Goddess Dervish': [1, 'Dervish Dance'], 'Flamesinger': [1, 'Fire Music'],
  'Geisha': [1, 'Scribe Scroll'], 'Magician': [1, 'Improved Counterspell'], 'Mute Musician': [1, 'Eschew Materials'], 'Studious Librarian': [1, 'Scribe Scroll'], 'Bloody-Knuckled Rowdy': [5, 'Combat Style Master'], 'Constable': [2, 'Improved Unarmed Strike'], 'Emissary': [5, 'Mobility'],
  'Green Knight': [1, 'Endurance, Diehard'], 'Knight of Hidden Name 147': [1, 'Shield Focus'], 'Musketeer|cavalier': [1, 'Gunsmithing'], 'Hidden Scarred Desert Drifter': [1, 'Amateur Gunslinger, Gunsmithing'], 'Forgemaster': [3, 'Craft Magic Arms and Armor'], 'Herald Caller': [4, 'Augment Summoning'], 'Undead Lord': [1, 'Command Undead'],
  'Supernaturalist': [3, 'Psychic Sensitivity'], 'Cad': [3, 'Catch Off-Guard'], 'Dragonheir Scion': [5, 'Dazzling Display'], 'Dragoon': [1, 'Mounted Combat, Skill Focus (Ride)'], 'Gladiator': [1, 'Performance Weapon Mastery'], 'Tribal Fighter': [1, 'Improved Unarmed Strike'],
  'Unarmed Fighter': [1, 'Improved Unarmed Strike'], 'Unbreakable': [1, 'Endurance, Diehard'], 'Cloaked Wolf': [3, 'Quick Draw'], 'Expulsionist': [1, 'Alignment Channel, Turn Undead'], 'Bonded Investigator': [7, 'Improved Familiar'], 'Guardian of Immortality': [2, 'Endurance'], 'Malice Binder': [[1, 'Improved Steal'], [8, 'Quick Steal']],
  'Star Watcher': [1, 'Scribe Scroll'], 'Steel Hound': [2, 'Amateur Gunslinger, Gunsmithing'], 'Hidden Ash Plains Adept': [1, 'Mounted Combat'], 'Iron-Ring Striker': [1, 'Improved Unarmed Strike'], 'Hidden Ancient Imperium Artificer': [1, 'Improved Unarmed Strike'], 'Medium of the Master': [1, 'Improved Unarmed Strike'], 'Hidden Wizard Nation Channeler': [2, 'Third Eye'],
  'Cult Master': [7, 'Leadership'], 'Vexing Daredevil': [[3, 'Improved Feint'], [6, 'Greater Feint'], [10, 'Greater Mesmerizing Feint']], 'Serpent-Fire Adept': [1, 'Chakra Initiate, Psychic Sensitivity'], 'Holy Gun': [1, 'Amateur Gunslinger, Gunsmithing'], 'Pearl Seeker': [1, 'Psychic Sensitivity'], 'Hidden Name 170 Archer': [1, 'Bullseye Shot'],
  'Trophy Hunter': [2, 'Amateur Gunslinger, Exotic Weapon Proficiency (firearms)'], 'Filcher': [8, 'Greater Steal'], 'Makeshift Scrapper': [1, 'Catch Off-Guard, Throw Anything'], 'Hidden Star-Metal Land Scavenger': [1, 'Technologist'], 'Hidden Name 165 Liberator': [4, 'Catch Off-Guard'], 'Sharper': [[2, 'Improved Steal'], [6, 'Greater Steal'], [8, 'Quick Steal']],
  'Brawling Blademaster': [1, 'Improved Unarmed Strike'], 'Ward Speaker': [1, 'Catch Off-Guard, Throw Anything'], 'True Silvered Throne': [1, 'Ritual Hex'], 'Boaster': [1, 'Endurance'], 'Spell Warrior': [1, 'Improved Counterspell'], 'Warlord|skald': [[1, 'Intimidating Prowess'], [7, 'Leadership']], 'Spiritslayer': [2, 'Blind-Fight'],
  'Toxic Sniper': [2, 'Amateur Gunslinger'], 'Nine-Tailed Heir': [3, 7, 11, 15, 19].map(l => [l, 'Magical Tail']), 'Hidden False God Priest': [1, 'False Focus'], 'Hidden South Lands Bravo': [1, 'Exotic Weapon Proficiency (Hidden Dueling School dueling sword)'], 'Hidden Halfling Railroad Harvester': [2, 'Stealth Synergy'], 'Brute': [1, 'Improved Unarmed Strike'],
  'Chu Ye Enforcer': [1, 'Improved Unarmed Strike'], 'Dragonscale Loyalist': [1, 'Exotic Weapon Proficiency (Hidden Dueling School dueling sword)'], 'Shieldbearer': [1, 'Improved Shield Bash'], 'Sixth Wing Bulwark': [1, 'Shield Focus'], 'Medium|witch': [2, 'Ectoplasmic Spell'], 'First World Caller': [1, 'Augment Summoning'], 'Spellslinger': [1, 'Gunsmithing'],
  'Undead Master': [1, 'Command Undead'],
  // legendary samurai (third-party)
  "Alternate feature: Samurai's Finesse": [1, 'Weapon Finesse'], 'Ronin': [[2, 'Improved Dirty Trick'], [6, 'Greater Dirty Trick']], 'Yumi Sniper': [[1, 'Precise Shot'], [10, 'Rapid Shot']], 'Soul Blade': [1, 'Alertness'],
}).map(([k, v]) => [lc(k), (Array.isArray(v[0]) ? v : [v]).flatMap(([lvl, l]) => l.split(', ').map(n => ({ lvl, n })))]));
const archGives = a => ARCH_GIVES[lc(a.n) + '|' + lc(a.cls)] || ARCH_GIVES[lc(a.n)] || [];
