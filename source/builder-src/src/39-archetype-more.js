/* ---------- what archetypes do to the numbers: fighter to monk ----------
   More rows of CLASS_FX_MORE (39-archetype-fx.js says how a row reads). Bonuses with a kind of weapon are in WEAPON_BONUS (33-class-attacks.js). */
const up4 = first => UP(first, 4); // "increases by +1 for every four levels beyond ..."
const braveryLike = (arch, name, what, at = 2) => [arch, name, at, saveVs(up4(at), what)];
const maneuverUp = (v, what) => n => (x => `cmb +${x} when ${what[0]}; cmd +${x} vs ${what[1]}`)(typeof v === 'function' ? v(n) : v);
const lightOrNone = fx => armoredIn(['', 'light', null, undefined], fx);
const hitAndHurt = v => n => (x => `attack +${x}; damage +${x}`)(v(n));
const withShield = fx => (n, M, R) => shieldInUse(R.E) ? typeof fx === 'function' ? fx(n, M, R) : fx : '';
/** Quarterstaff defense: the staff's enhancement bonus as a shield bonus, 3 more from 13th level. In hand when it leads the Attacks table. */
function staffDefense(n) {
  const rows = C.attacks.map(a => ({ a, x: weaponOf(a.base || a.weapon || a.name) })), i = rows.findIndex(({ x }) => sameWeapon('quarterstaff', x.base)); if (i < 0) return '';
  const { a, x } = rows[i], own = a.enh !== '' && a.enh != null ? +a.enh : x.enh || 0, enh = tableState('Arcane pool: weapon') ? Math.max(own, Math.min(5, own + UP(1, 4, 5)(n))) : own, v = enh + (n >= 13 ? 3 : 0);
  return v > 0 ? `ac shield +${v}${i ? ' when wielding your quarterstaff' : ''}` : '';
}
Object.assign(CLASS_FX_MORE, {
  'Fighter': [
    ['Airborne Ambusher', 'plummeting charge', 13, n => `attack:melee racial +${n >= 17 ? 4 : 2}`, 'Flying charge'],
    ['Hidden Dueling School Defender', 'defensive parry', 3, n => `ac shield +${UP(3, 4, 4)(n)} vs melee attacks`, 'Full attack with a dueling sword'],
    ['Aquanaut', 'tidal celerity', 2, n => (v => `ref +${v}; fort +${v} vs paralysis and being held; will +${v} vs paralysis and being held`)(up4(2)(n))], ['Aquanaut', 'underwater training', 5, n => (v => `attack:melee +${v}; damage:melee +${v}`)(UP(5, 4, 4)(n)), 'Underwater, with a trained weapon type'],
    ['Archer', 'evasive archer', 13, n => `ac dodge +${n >= 17 ? 4 : 2} vs ranged attacks`], ['Archer', 'ranged defense', 19, 'dr =5 vs — (ranged attacks)'], ['Armiger', 'ardent', 2, n => `will +${up4(2)(n)} vs charm`],
    ['Armor Master', 'armored defense', 5, (n, M, R) => R.armor ? `dr =${ARMOR_STEP[R.armor] * (n >= 19 ? 4 : 1)} vs —` : ''], ['Armor Master', 'indestructible', 20, (n, M, R) => R.armor ? immunes('critical hits, sneak attacks') : ''],
    ['Brawler', 'close control', 2, maneuverUp(up4(2), ['bull rushing, dragging or repositioning', 'bull rush, drag and reposition'])],
    ['Cad', 'payback', 5, n => (v => `attack +${v} vs a creature that attacked you since your last turn; damage +${v} vs a creature that attacked you since your last turn`)(UP(5, 4, 4)(n))],
    ['Hidden Revenge Goddess Hunter', 'tenacious tracker', 2, n => `skill:Diplomacy +${up4(2)(n)} when gathering information; skill:Survival +${up4(2)(n)} when following tracks`],
    ['Cavern Sniper', 'silent shooter', 2, skillWhen('Stealth', n => 2 * up4(2)(n), 'when loading, poisoning ammunition or sniping')], ['Child of the Hidden Moon Goddess and the Hidden Wizard God', 'lore of the Hidden Moon Goddess and hidden wizard god', 2, skillWhen('Knowledge', 2, 'about Hidden Sunken Empire, aboleths, demons, serpentfolk and undead')],
    ['Crossbowman', 'deadshot', 3, (n, M) => `damage:ranged +${n >= 11 ? Math.max(1, M.Dex) : Math.max(1, Math.floor(M.Dex / 2))}`, 'Readied crossbow shot'], ['Crossbowman', 'quick sniper', 9, skillWhen('Stealth', halfLevel, 'when sniping')],
    ['Cyber-Soldier', 'cybernetic combat', 5, n => `attack +1 when using an implant or a cybernetic arm; damage +${up4(5)(n)} when using an implant or a cybernetic arm`],
    ['Dirty Fighter', 'sidestep', 2, n => `ac dodge +${up4(2)(n)} vs attacks of opportunity for your combat maneuvers`],
    ['Dragonheir Scion', 'fearful might', 1, skillWhen('Intimidate', n => n < 6 ? 1 : Math.min(5, 2 + Math.floor((n - 6) / 4)), 'when demoralizing')],
    ['Dragonheir Scion', 'might of wyrms', 20, () => `${immunes('paralysis, sleep')}; sense:blindsense =60`],
    ['Hidden Merchant Land Hidden Rebel Hero', 'well-paid loyalty', 2, n => `will +${up4(2)(n)} vs compulsion`], ['Eldritch Guardian', 'steel will', 2, n => `will +${up4(2)(n)} vs fear and mind-affecting effects`],
    ['Foehammer', 'sledgehammer', 3, 'cmb circumstance +2 when bull rushing, overrunning, sundering or tripping with a hammer'],
    ['Free Hand Fighter', 'deceptive strike', 2, n => (v => `cmb +${v} when disarming; cmd +${v} vs disarm; skill:Bluff +${v} when feinting or creating a diversion`)(up4(2)(n))], ['Free Hand Fighter', 'singleton', 5, n => (v => `attack:melee +${v}; damage:melee +${v}`)(UP(5, 6)(n)), 'One weapon, other hand free'],
    ['Gloomblade', 'shadow weapon training', 5, n => (v => `attack +${v} when using a shadow weapon; damage +${v} when using a shadow weapon`)(UP(5, 4, 4)(n))],
    ['High Guardian', 'unassailable allegiance', 2, n => `will +${up4(2)(n)} vs compulsion`], braveryLike('Mobile Fighter', 'agility', 'being paralyzed, slowed or entangled'),
    ['Mobile Fighter', 'leaping attack', 5, hitAndHurt(up4(5)), 'Moved 5 feet before attacking'],
    ['Hidden Imperial Province Defender', 'armored defense', 3, (n, M, R) => ['medium', 'heavy'].includes(R.armor) ? `cmd +${(R.armor === 'heavy' ? 2 : 0) + UP(3, 4, 4)(n)} vs every maneuver but disarm, steal and sunder` : ''],
    ['Pack Mule', 'efficient packer', 2, skillWhen('Sleight of Hand', halfLevel, 'when hiding objects on your body')], ['Phalanx Soldier', 'stand firm', 2, n => `cmd +${up4(2)(n)} vs bull rush, drag, overrun and trip; saves +${up4(2)(n)} vs trample`],
    ['Polearm Master', 'steadfast pike', 3, n => `attack:melee +${up4(3)(n)}`, 'Readied or opportunity attack with a polearm'], ['Roughrider', 'indomitable steed', 19, 'dr =5 vs —', 'Mounted'],
    braveryLike('Savage Warrior', 'spark of life', 'energy drain and death effects'), ['Savage Warrior', 'natural savagery', 5, n => (v => `cmb +${v} when grappling; cmd +${v} vs grapple`)(up4(5)(n))],
    ['Savage Warrior', 'savage charge', 9, n => `attack:melee +${halfLevel(n)}; ac -${n >= 17 ? Math.floor(n / 4) : halfLevel(n)}`, 'Savage charge (natural weapon)'],
    braveryLike('Sensate', 'guarded senses', 'sonic, gaze and scent attacks, figments, glamers and patterns'), ['Sensate', 'centered senses', 5, n => (v => `attack insight +${v}; damage insight +${v}; will insight +${v}`)(up4(5)(n)), 'Centered senses'],
    ['Shielded Fighter', 'active defense', 3, withShield(n => `ac dodge +${up4(3)(n)} when fighting defensively`)], ['Shielded Fighter', 'shield mastery', 19, withShield('dr =5 vs —')], ['Shielded Fighter', 'shield ward', 20, (n, M, R) => (v => v > 0 ? `ref +${v}` : '')(shieldBonusNow(R))],
    ['Skirmisher', 'reconnaissance training', 2, n => `ref +${UP(2, 4)(n)} vs traps, natural hazards and environmental effects`], ['Skirmisher', 'mobility training', 3, lightOrNone(n => `ac dodge +${UP(3, 4, 4)(n)}`)],
    ['Spear Fighter', 'balanced stride', 2, skillWhen('Acrobatics', up4(2), 'when avoiding attacks of opportunity')], ['Swarm Fighter', 'share space', 5, 'ac shield +2; ref circumstance +1', "Sharing a creature's space"],
    ['Titan Fighter', 'unstoppable momentum', 5, n => (v => `cmb +${v} when wielding an oversized weapon; cmd +${v} when wielding an oversized weapon`)(up4(5)(n))],
    ['Tower Shield Specialist', 'burst barrier', 2, n => `ref +${up4(2)(n)} vs bursts, with a tower shield`],
    ['Two-Handed Fighter', 'shattering strike', 2, n => (v => `cmb +${v} when sundering; cmd +${v} vs sunder; damage +${v} when hitting an object`)(up4(2)(n))],
    ['Two-Handed Fighter', 'overhand chop', 3, (n, M) => M.Str > 0 ? `damage:melee +${2 * M.Str - Math.floor(1.5 * M.Str)}` : '', 'Single attack with a two-handed weapon'],
    ['Two-Weapon Warrior', 'defensive flurry', 3, n => `ac dodge +${up4(3)(n)} vs melee attacks`, 'Full attack with two weapons'], ['Two-Weapon Warrior', 'twin blades', 5, n => (v => `attack:melee +${v}; damage:melee +${v}`)(up4(5)(n)), 'Full attack with two weapons'],
    ['Two-Weapon Warrior', 'improved balance', 11, 'attack:melee +1', 'Full attack with two weapons'],
    braveryLike('Unarmed Fighter', 'harsh training', 'exhaustion, fatigue, staggering and temporary ability penalties'), ['Unarmed Fighter', 'tough guy', 3, n => `dr =${halfLevel(n)} vs — (nonlethal damage, or while grappled)`], ['Unarmed Fighter', 'sheer toughness', 19, immunes('nonlethal damage, exhausted, fatigued, staggered')],
    ['Unbreakable', 'unflinching', 2, n => `will +${up4(2)(n)} vs mind-affecting effects`], ['Unbreakable', 'unbreakable mind', 20, 'immune:mind-affecting effects =1'], ['Hidden Gothic Kingdom Duelist', 'duelist stance', 1, lightOrNone(n => `ac dodge +${1 + Math.floor(n / 5)}${n >= 5 ? '; damage:melee +2' : ''}`), 'Duelist stance'],
    ['Venomblade', 'sneak attack', 6, n => `sneak +${up4(6)(n)}`], ['Viking', 'shield defense', 3, (n, M, R) => R.armor !== 'heavy' && shieldInUse(R.E) ? `ac shield +${up4(3)(n)} stacks` : ''], ['Warlord', 'barsoomian', 19, (n, M, R) => !R.armor && !shieldInUse(R.E) ? 'dr =5 vs —' : ''],
    ['Weapon Master', 'weapon guard', 2, n => (v => `cmd +${v} vs disarm and sunder of your chosen weapon`)(up4(2)(n))], ['Weapon Master', 'mirror move', 9, n => `ac insight +${up4(3)(n)} vs attacks with your chosen weapon`],
  ],
  'Gunslinger': [
    ['Blatherskite', "blatherskite's initiative", 3, 'init +2'], ['Buccaneer', "pirate's jargon", 3, skillsTo('Bluff, Intimidate', 2)], ['Buccaneer', 'rope swing', 7, n => skillsTo('Acrobatics, Climb', n, 'when climbing or swinging on a rope')],
    ['Commando', 'track', 4, skillWhen('Survival', halfLevel, 'when following tracks')], ['Gun Tank', "gun tank's resilience", 15, saveVs(2, 'fear and mind-affecting effects')],
  ],
  'Inquisitor': [
    ['Abolisher', 'revealing gaze', 1, skillWhen('Perception', n => `morale +${halfLevel(n)}`, 'when seeing through Disguise and Stealth')], ['Exarch', 'inflexible will', 1, saveVs(2, 'confusion, insanity and chaotic effects')], ['Exorcist', 'closed mind', 17, immunes('compulsion, possession')],
    ['Expulsionist', 'expulsionist lore', 1, skillWhen('Perception, Knowledge (religion), Sense Motive', halfLevel, 'about haunts, incorporeal creatures and possession')], ['Hexenhammer', 'cunning mind', 2, saveVs(2, 'hexes, curses, necromancy and evil spells')], ['Iconoclast', 'shake effects', 1, saveVs(2, 'effects of magic items')],
    ['Keeper of Construct', 'construct influence', 1, skillWhen('Intimidate', halfLevel, 'when demoralizing constructs')], ['Keeper of the Current', 'underwater hunter', 1, n => `skill:Survival +${n} when following creatures underwater`],
    ['Ravener Hunter', 'demon hunter', 3, 'skill:Knowledge (religion) +2 when recognizing demon worshipers; attack morale +2 vs demon worshipers you recognized'], ['Umbral Stalker', 'stalking', 1, n => `attack sacred +${2 + 2 * Math.floor(n / 5)} vs creatures unaware of you`],
    ['Vampire Hunter', 'silversmith', 2, n => skillsTo('Craft, Spellcraft', n, 'when making silver items')],
  ],
  'Magus': [
    ['Greensting Slayer', 'arcane pool', 1, '', 'Arcane pool: weapon'], ['Greensting Slayer', 'arcane pool', 1, n => `sneak +${1 + Math.min(4, Math.floor((n - 1) / 4))}`, 'Arcane pool: sneak attack'], // sneak attack dice instead of a better weapon
    ['Eldritch Scion', 'eldritch pool', 4, n => `attack:melee +${everyFrom(1, 4, 5)(n)}; damage:melee +${everyFrom(1, 4, 5)(n)}`, 'Eldritch pool: weapon'],
    ['Armored Battlemage', 'medium armor', 1, armoredIn(['medium', 'heavy'], 'concentration +4 when casting defensively')], ['Armored Battlemage', 'arcane pool', 1, n => `ac armor +${UP(1, 4, 5)(n)} stacks`, 'Arcane pool: armor'],
    ['Staff Magus', 'quarterstaff defense', 7, staffDefense], ['Esoteric', 'ac bonus', 7, (n, M, R) => shieldInUse(R.E) || !['', 'light'].includes(R.armor || '') ? '' : `ac dodge +${n >= 13 ? 2 : 1}`], ['Magic Warrior', 'nameless mask', 1, saveVs(2, 'scrying')],
    ['Myrmidarch', 'armor mastery', 20, (n, M, R) => R.armor ? 'dr =5 vs —' : ''], ['Spell Dancer', 'spell dance', 1, n => (v => `speed enhancement +${10 * v}; ac dodge +${2 * v} vs attacks of opportunity for moving`)(up4(1)(n)), 'Spell dance'],
    ['Spell Dancer', 'dance of avoidance', 7, lightOrNone(n => `ac insight +${n >= 13 ? 4 : 2}`)],
  ],
  'Monk': [
    ['Brazen Disciple', 'genie apotheosis', 20, 'immune:fire =1'], ['Disciple of Wholeness', 'hone body', 5, 'immune:disease (while undamaged) =1'], ['Disciple of Wholeness', 'greater hone body', 11, 'immune:poison (while undamaged) =1'],
    ['Drunken Master', 'drunken courage', 11, 'immune:fear =1', 'Drunken ki'], ['Drunken Master', 'drunken resilience', 13, n => `dr =${UP(13, 3, 3)(n)} vs —`, 'Drunken ki'],
    ['Hamatulatsu Master', 'infernal resilience', 5, 'immune:pain effects =1; saves +2 vs being sickened, nauseated, staggered or stunned'], ['Ironskin Monk', 'tough as nails', 6, n => `dr =${1 + UP(9, 3)(n)} vs —`], ['Ironskin Monk', 'unbreakable', 20, immunes('death effects, stunning, ability damage, ability drain')],
    ['Karmic Monk', 'balanced mind', 3, saveVs(2, 'chaotic, evil, good and lawful effects')], ['Hidden Tarot Warden', 'big sky stance', 11, immunes('curses, polymorph')], ['Ki Mystic', 'ki mystic', 3, 'skill:Knowledge +2'],
    ['Martial Artist', 'extreme endurance', 5, n => immunes(['fatigue', n >= 10 && 'exhaustion', n >= 15 && 'stunning', n >= 20 && 'death effects', n >= 20 && 'energy drain'].filter(Boolean).join(', '))],
    ['Monk of the Mantis', 'pressuring strikes', 2, n => `sneak +${up4(2)(n)}`], ['Monk of the Sacred Mountain', 'iron limb defense', 5, 'ac shield +2; cmd +2', 'Held your ground last turn'], ['Monk of the Sacred Mountain', 'adamantine monk', 9, n => `dr =${UP(9, 3)(n)} vs —`],
    ['Nornkith', "resist death's lure", 5, n => n >= 10 ? `saves morale +4 vs death effects; ${immunes('energy drain, negative energy')}` : 'saves morale +4 vs death effects, energy drain and negative energy'], ['Nornkith', 'norn transformation', 20, 'dr =10 vs cold iron'],
    ['Scaled Fist', 'draconic mettle', 3, saveVs(2, 'fear, paralysis and sleep')], ['Sin Monk', 'spawn of sin', 20, 'immune:mind-affecting effects =1'],
    ['Soul Shepherd', 'otherworldly resilience', 2, n => (v => `dr =${v / 5 * (v === 5 ? 2 : 2.5)} vs adamantine; resist:cold =${v}; resist:electricity =${v}`)(n >= 9 ? 10 : 5)],
    ['Spirit Master', 'resilient soul', 3, saveVs(2, 'necromancy')], ['Spirit Master', 'spirit mastery', 20, `dr =10 vs evil; ${immunes('ability drain, ability damage')}`], ['Student of Stone', 'stone self', 20, 'dr =5 vs chaotic; sense:tremorsense =20; speed:burrow =20'],
    ['Terra-Cotta Monk', 'trap intuition', 2, 'skill:Perception +2 when finding traps'], ['Terra-Cotta Monk', 'trap dodge', 10, (n, M) => M.Wis > 0 ? `saves +${M.Wis} vs mechanical traps` : ''],
    ['Wanderer', 'long walk', 3, saveVs(2, 'exhaustion and fatigue')], ['Weapon Adept', 'pure power', 20, 'Str +2; Dex +2; Wis +2'], ['Serpent-Fire Adept', 'chakra expertise', 2, n => `fort +${halfLevel(n)} when keeping chakras open; will +${halfLevel(n)} when keeping chakras open`],
  ],
});
