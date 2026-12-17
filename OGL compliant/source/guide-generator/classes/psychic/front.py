"""Psychic tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Race scores are from the race records in builder-ref; favored class bonuses are the psychic entries in the class text
(text/classes.json). Every array below was checked against the 25-point costs used by guidegen/checks.py.
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A psychic is a full nine-level spontaneous caster who casts from Intelligence, with the deepest spell list in the occult classes: '
        'mind thrust and psychic crush, telekinesis and telekinetic sphere, dominate person and dominate monster, teleport and time stop, even '
        'wish. Her psychic discipline sets a second ability (Wisdom or Charisma), adds nine bonus spells and three discipline powers, and fills '
        'a phrenic pool she spends on phrenic amplifications: a higher Will DC, a telepathic peek, a free metamagic feat, a teleport while she '
        'casts. Her spells have thought and emotion components instead of verbal and somatic ones, so silence and grapples don\'t stop her, '
        'but fear does. This tome is meant to be the one book you need to build any psychic: every class feature and capstone, every discipline '
        'with its powers and spells rated, every amplification and psi-tech discovery, every archetype, the psychic spell list from 0 to 9th, '
        'a chapter on playing the class, feats by role, multiclassing and prestige classes, gear and fourteen Build Paths, from the mind-blaster '
        'and the telekinetic to the dominator, the dream-walker, the self-perfected monk-psychic and the mutation-mind brute.',
        'is the earliest psychic level at which a single-classed psychic can take or use the option; for spells, the level at which a psychic '
        'can cast that spell level (1st at 1st, then a new level every even psychic level: 2nd at 4th up to 9th at 18th). For a discipline power, '
        'it is the level its text names.')


def glance(g):
    c = g.chapter('The Psychic at a Glance', 'Who should play one, how the discipline and phrenic pool work, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d6', '1/2', 'Will', '2 + Int', 'Spontaneous psychic, 0 to 9th', 'Intelligence, then Wis or Cha']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'A full caster in the sorcerer\'s mould, but Intelligence-based and psychic. Best at control and debuffs (Will saves), '
                     'telekinesis and force, mind-reading and social control, and mobility (teleport, dimension door). Weakest at healing, '
                     'summoning and fire-and-lightning blasting.'],
        ['**Chassis**', 'd6 Hit Die, 1/2 BAB, good Will only, 2 + Int skills. Simple weapons, no armor. The weakest body in the game: you live '
                        'behind the party.'],
        ['**Key abilities**', 'Intelligence for spells known, DCs and bonus spells. Your discipline\'s ability (Wisdom or Charisma) for the '
                              'phrenic pool and most discipline powers. Then Constitution and Dexterity.'],
        ['**Strengths**', 'Nine spell levels from a deep list. Spells cast while pinned, paralyzed, gagged or silenced. A discipline that adds '
                          'nine spells known and three powers. Amplifications that raise DCs or add metamagic without a bigger slot.'],
        ['**Weaknesses**', 'Fear and emotion effects (even shaken from Intimidate) stop most of your spells. Few spells known, like a sorcerer. '
                           'Many signature spells are mind-affecting, so undead, constructs and vermin shrug them off. Two casting stats '
                           'to feed.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a psychic does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Controller | Hold Person, Id Insinuation, Confusion, Dominate Person, Feeblemind, Hold Monster, Insanity, Dominate Monster: the enchantment list of a sorcerer and more. Overpowering mind adds +1 to +3 to every Will DC. | ref=no
5 | Mobility and utility | Dimension Door, Teleport, Greater Teleport, Ethereal Jaunt, Fly and Overland Flight, plus divinations from Augury to Discern Location. The party's travel agent and scout. | ref=no
4 | Mind-blaster | Mind Thrust I to VI (1d8 a level to 20d8, undercast to fit any slot), Psychic Crush, Synapse Overload and Telekinetic Storm. Single-target damage that ignores energy resistance but not mind immunity. | ref=no
4 | Telekinetic | Telekinesis, Telekinetic Maneuver, Force Punch, Burst of Force, Telekinetic Sphere and Telekinetic Storm: force damage and battlefield control with few immunities. | ref=no
4 | Face and spy | Detect thoughts at will through slots, Charm Person to Mass Charm Monster, Suggestion, Modify Memory, Mind Probe, Seeming and Veil. Skills: Bluff, Diplomacy, Intimidate and Sense Motive are class skills. | ref=no
3 | Buffer | Haste, Heroism, Displacement, Telekinetic Strikes and the stat buffs, Battlemind Link and Moment of Prescience. Fewer party buffs than a wizard but enough. | ref=no
2 | Melee psychic | Self-Perfection (Wis to AC), the Mutation Mind (+4 to +6 Str, claws) or a Ferocity primal fury. Possible, but a d6 and 1/2 BAB fight it all the way. | ref=no
1 | Healer | No cure spells on the list. The Faith discipline converts slots to cure spells; Self-Perfection heals only itself. Buy a wand. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Rest 8 hours (or meditate) to refill spells and the phrenic pool (1/2 level + your discipline\'s ability modifier). No '
                    'spells to prepare: you know what you know.'],
        ['Before a fight', 'Long buffs ([[Mage Armor]], [[Heroism]], [[Overland Flight]]). Set up the telepathic bond at 9th so the party talks '
                           'silently.'],
        ['Round 1', 'The spell that ends the fight, with the amplification that makes it stick: [[Hold Person]] with overpowering mind, '
                    '[[Synaptic Pulse]], [[Confusion]], [[Black Tentacles]], or a big [[Mind Thrust I|mind thrust]].'],
        ['Round 2+', 'Follow up, or swap to damage on a foe that can\'t be controlled. Mental barrier and thought shield are immediate-action '
                     'defences when something targets you.'],
        ['After the fight', 'Detect thoughts on a prisoner (spend a slot), a discipline power that refills the pool, and a wand for healing.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Intelligence first, your discipline\'s ability second, then Constitution', key='abilities')
    c.bottom('Intelligence runs your spells: start at 18 before race, 20 after. Your discipline sets the second ability: Wisdom or Charisma '
             'sizes the phrenic pool (1/2 level + modifier) and the uses of most discipline powers, so 12 to 14 is enough unless a power needs '
             'more (Self-Perfection adds Wis to AC). Constitution and Dexterity keep a d6 alive. Strength is a dump stat.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Intelligence**', 'Spell DCs, bonus spells, the highest spell level you can learn (10 + level), skill ranks.'],
        ['4', '**Wisdom or Charisma**', 'Your discipline\'s ability: phrenic pool size, discipline power uses and some power DCs. The other one '
                                       'can be low (Wisdom still helps Will and Perception).'],
        ['4', '**Constitution**', 'Hit points on a d6, and Fortitude, a poor save.'],
        ['3', '**Dexterity**', 'AC with no armor, initiative, Reflex (poor) and ranged touch attacks for rays.'],
        ['1', '**Strength**', 'Carrying capacity only. Dump it unless you play the Mutation Mind.'],
    ], [0.08, 0.2, 0.72], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Wis discipline caster', '8', '14', '14', '18', '12', '8', 'Lore, Tranquility, Faith, Psychedelia, Enlightenment, Shadow.'],
        ['Cha discipline caster', '8', '14', '14', '18', '8', '12', 'Abomination, Dream, Pain, Rapport, Superiority, Warp.'],
        ['Even spread', '8', '14', '14', '18', '10', '10', 'When the discipline ability matters little.'],
        ['Self-Perfection', '8', '14', '12', '16', '16', '10', 'Wis to AC and CMD unarmored; raise Int and Wis.'],
        ['Mutation Mind', '16', '13', '14', '15', '10', '10', 'A melee psychic: +4 Str from the mutation on top.'],
    ], [0.24, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.4], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the psychic entries in the class text. The best are the human\'s extra spell known each level (twenty '
        'more spells by 20th, each at least a level below your highest), then 1/6 of a phrenic amplification (half-elf, ratfolk, drow, wyrwood) '
        'and +1/3 phrenic pool point (elf, gnome). A race with no psychic entry takes +1 hit point or +1 skill rank a level.', 'small')
    c.rated('race', f'''
5 | Human | A flexible +2 to Int and a bonus feat. Favored class: one more spell known each level from the psychic list (at least 1 level below your highest). The best psychic race by a distance. | abilities=+2 any
4 | Elf | Dex and Int. Favored class: +1/3 phrenic pool point a level (six more by 18th). Con –2 hurts a d6 caster. | abilities=+2 Dex, +2 Int, –2 Con
4 | Half-Elf | A flexible +2 and a free Skill Focus. Favored class: 1/6 of a new phrenic amplification (three more by 18th). | abilities=+2 any
4 | Ratfolk | Dex and Int, Small, darkvision. Favored class: 1/6 of a phrenic amplification. | abilities=+2 Dex, +2 Int, –2 Str; ask={ask["races"]}
4 | Wyrwood | Dex and Int, Small construct. Favored class: 1/6 of a phrenic amplification. Cha –2 hurts a Cha discipline only. | abilities=+2 Dex, +2 Int, –2 Cha; ask={ask["races"]}
4 | Samsaran | Int and Wis: both of a Wis discipline's scores. No psychic favored class entry. | abilities=+2 Int, +2 Wis, –2 Con; ask={ask["races"]}
3 | Tiefling | Dex and Int, darkvision. No psychic favored class entry. Cha –2 for a Cha discipline. | abilities=+2 Dex, +2 Int, –2 Cha
3 | Half-Orc | A flexible +2, darkvision. Favored class: +1 on concentration checks to cast while taking damage. Weak bonus. | abilities=+2 any
3 | Gnome | Con and Cha, Small. Favored class: +1/3 phrenic pool point. No Int, but a Cha discipline gets both its scores. | abilities=+2 Con, +2 Cha, –2 Str
3 | Drow | Dex and Cha, spell resistance, darkvision. Favored class: 1/6 of a phrenic or major amplification. No Int. | abilities=+2 Dex, +2 Cha, –2 Con; ask={ask["races"]}
3 | Sylph | Dex and Int, darkvision. No psychic favored class entry. | abilities=+2 Dex, +2 Int, –2 Con; ask={ask["races"]}
3 | Wayang | Dex and Int, Small, darkvision. No psychic favored class entry. | abilities=+2 Dex, +2 Int, –2 Wis; ask={ask["races"]}
2 | Halfling | Dex and Cha, Small. Favored class: treat Cha as 1/3 point higher for discipline power uses. No Int. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Dwarf | Con and Wis. Favored class: +1/2 caster level for the duration of psychic abjurations (mental barrier, thought shield). No Int. | abilities=+2 Con, +2 Wis, –2 Cha
2 | Vanara | Dex and Wis. Favored class: +1/2 caster level for the range and success chance of psychic divinations. No Int. | abilities=+2 Dex, +2 Wis, –2 Cha; ask={ask["races"]}
2 | Kitsune | Dex and Cha. Favored class: 1/6 of a Magical Tail feat. No Int. | abilities=+2 Dex, +2 Cha, –2 Str; ask={ask["races"]}
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. A full caster wins by acting first. |
4 | Magical Lineage | One spell counts as 1 level lower for metamagic. Your favorite mind thrust or hold person with Quicken Spell later. |
3 | Focused Mind | +2 on concentration checks. Thought components add 10 to concentration DCs unless you spend a move action first. |
3 | Gifted Adept | +1 caster level with one spell: mind thrust damage, dominate duration. |
3 | Clever Wordplay | One Charisma-based skill uses Int: Bluff or Diplomacy for a face psychic. |
3 | Dangerously Curious | +1 Use Magic Device and it becomes a class skill. Wands of cure spells for a class with none. |
3 | Wayang Spellhunter | One spell of 3rd level or lower costs one level less with metamagic. A regional trait. |
2 | Arcane Temper | +1 on concentration and initiative checks. |
2 | Student of Philosophy | Int instead of Cha on Diplomacy to persuade and Bluff to lie. |
2 | Bruising Intellect | Int instead of Cha on Intimidate. Also a class skill for you already. |
2 | Resilient | +1 Fortitude, a poor save. |
2 | Deft Dodger | +1 Reflex, a poor save. |
''')
    c.h('Skills')
    c.p('Only 2 + Int ranks a level, but Int 20 gives 7 a level. The class list has the Knowledges, Spellcraft, Perception, Sense Motive and all '
        'three social skills. Fly is a class skill for a flying caster. Occult skill unlocks are open to every psychic caster (see the note in '
        '[[ch:class-features]]).', 'small')
    c.table(['Skill', 'Priority', 'Why'], [
        ['Perception', 'Max', 'The most rolled skill in the game.'],
        ['Spellcraft', 'High', 'Identify spells and items; prestige classes need it.'],
        ['Knowledge (arcana, planes, religion, dungeoneering)', 'High', 'Identify monsters. A Lore or Rebirth psychic adds big bonuses.'],
        ['Diplomacy or Bluff', 'Medium', 'A face psychic. Clever Wordplay moves one to Int.'],
        ['Sense Motive', 'Medium', 'Spot lies; pairs with detect thoughts.'],
        ['Fly', 'Medium', 'Ranks matter once you fly in combat (from 5th with [[Fly]]).'],
        ['Linguistics', 'Low', 'Languages, and the automatic writing occult skill unlock (Lore discipline).'],
        ['Intimidate', 'Low', 'Demoralize with a high Cha; Pain and Abomination psychics like it.'],
        ['Use Magic Device', 'Low', 'Not a class skill: take Dangerously Curious if you want wands.'],
    ], [0.34, 0.1, 0.56], small=False)
    c.p('Two traits at 1st level, from different categories (Reactionary, Resilient and Deft Dodger are Combat; Magical Lineage, Focused Mind, '
        'Gifted Adept, Dangerously Curious and Arcane Temper are Magic, so take only one of those).', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd6 · 1/2 BAB · good Will · 2 + Int skills · 9 levels of psychic spells', key='class-features')
    c.bottom('The psychic is a sorcerer whose bloodline is a discipline and whose arcana is a pool of amplifications. Spells and the discipline '
             'are the class; amplifications make your best spells better. Detect thoughts, telepathic bond and telepathy are good utility, and '
             'remade self is a strong capstone: a constant [[Haste]] and a free 1-point amplification on every spell.')
    c.rated('feature', f'''
5 | Spells | Spontaneous psychic casting to 9th, Intelligence-based, from the psychic list. Spells known from the class table (2 first-level at 1st, 3 ninth-level at 20th) plus your discipline's spells. New spell level at 1st, 4th, 6th and every even level to 18th (one level behind a wizard, like a sorcerer). Swap one spell at 4th and every even level. | lvl=1; db=Psychic
5 | Psychic Discipline | Chosen at 1st, never changed. Sets your phrenic pool ability (Wis or Cha), gives a discipline power at 1st, 5th and 13th (some give two at 1st), and a bonus spell known at 1st, 4th and every 2 levels to 18th. Bonus spells can't be swapped. See [[ch:disciplines]]. | lvl=1; db=Psychic
4 | Phrenic Pool | 1/2 psychic level + your discipline's ability modifier, refilled after 8 hours. Most disciplines add a way to regain points. Pays for amplifications and some discipline powers. See [[ch:amplifications]]. | lvl=1; db=Psychic
4 | Phrenic Amplifications | One at 1st, 3rd, 7th, 11th, 15th and 19th (six in all). Used as part of casting a psychic spell, one per spell, paid from the pool. Can't be changed once chosen. | lvl=1; db=Psychic
4 | Major Amplifications | From 11th, any amplification pick can be a major amplification instead (dual amplification, mimic metamagic, dispelling pulse, space-rending spell and more). | lvl=11; db=Psychic
4 | Remade Self | 20th: a constant spell-like ability, chosen once (arcane sight, fly, haste, heroism, nondetection or tongues). While it lasts, each psychic spell can carry one free 1-point amplification on top of the normal one. Take haste. | lvl=20; db=Psychic
3 | Knacks | 4 at 1st, 9 by 10th: 0-level spells cast at will. [[Detect Magic]], [[Mage Hand]], [[Telekinetic Projectile]], [[Message]]. | lvl=1; db=Psychic
3 | Detect Thoughts | 2nd: [[Detect Thoughts]] once a day as a spell-like ability, and any 1st-level or higher slot can be spent to cast it (the slot's level sets the DC). If you already know it, swap it for another 1st-level spell. Free interrogation and social reads. | lvl=2; db=Psychic
3 | Telepathic Bond | 9th: [[Telepathic Bond]] once a day (caster level = psychic level, you must be in the bond), and any 4th-level or higher slot can be spent for it, with room for metamagic (an extended bond in a 5th-level slot). Silent party talk all day. | lvl=9; db=Psychic
2 | Telepathy | 17th: telepathy 100 ft. with any creature that has a language. If you know [[Telepathy]], swap it for another 5th-level spell. | lvl=17; db=Psychic
1 | Weapon and armor proficiency | Simple weapons only, no armor or shields. Psychic spells have no somatic component, so armor from another source doesn't cause arcane spell failure in most readings. | lvl=1; db=Psychic; ask={ask["armor"]}
''', sort=True)
    c.callout('note', 'Psychic magic: what the reference files say',
              'Psychic spells never have verbal or somatic components and have only expensive material components; they can be cast while pinned '
              'or paralyzed (Occult Adventures 144). A verbal component becomes a **thought** component: the DC of any concentration check for '
              'that spell rises by 10, unless you take a move action before casting to center yourself. A somatic component becomes an '
              '**emotion** component: you can\'t cast it while under any non-harmless emotion or fear effect (an official FAQ counts the shaken '
              'condition from Intimidate). Silent Spell and Still Spell don\'t remove these components; [[Intuitive Spell]] (thought) and '
              '[[Logical Spell]] (emotion) do, for +1 level. A meaningful item worth at least the cost can stand in for an expensive material component.',
              'Psychic casters aren\'t affected by effects that target only arcane or divine casters, and can\'t use arcane or divine scrolls or '
              'feats and items limited to them. Spell-like abilities need no thought or emotion components. Metamagic on a spontaneous spell '
              'lengthens its casting time (Core Rulebook pg. 113); [[Quicken Spell]] keeps its swift action.')
    c.callout('tip', 'Undercasting and occult skill unlocks',
              'Some psychic spells come in numbered versions (mind thrust I to VI, ego whip, psychic crush, mental barrier, thought shield, '
              'intellect fortress, tower of iron will, id insinuation, thought worm). Learn the highest and you can cast any lower version in its '
              'own-level slot, and when you learn a higher version you can at once swap each lower version you know for another spell of its level. '
              f'One learned version covers the whole family (Ask Your GM #{ask["undercast"]}). Every psychic caster also gets the occult skill '
              'unlocks (automatic writing, dowsing, faith healing, hypnotism, phrenology, prognostication, psychometry, read aura) for skills '
              'with at least 1 rank, each usable once a day or week.')
    c.h('Level table (psychic 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Psychic', casting=True))
    c.p('Source: the psychic class table in the reference files. Spells per day only; Intelligence adds bonus spells. Spells known (before '
        'discipline spells): 2 first-level at 1st, 1 second-level at 4th, and the first spell of each new level every even level; 9 knacks by '
        '10th. Your discipline adds one spell at 1st and at every even level from 4th to 18th.', 'small')
    c.h('Capstones')
    c.p('A psychic\'s 20th-level capstone is remade self. Chronicle of Legends lets you take one of the capstones below in its place. A character '
        'who traded remade self away through an archetype (Formless Adept, Psychic Marauder) can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +8 Int is +4 on every DC and more bonus spells, or split it with your pool ability. | lvl=20; db=Psychic; src=Chronicle of Legends
4 | Remade Self | A constant haste (or fly, heroism, tongues) and a free 1-point amplification on every spell: free overpowering mind needs 2 points, but intense focus, mindtouch, mindshield or synaptic shock at 1 point ride on every cast. | lvl=20; db=Psychic
4 | Deep Magics | One more spell known of every level you can cast. Strong for a spontaneous caster with few spells known. | lvl=20; db=Psychic; src=Chronicle of Legends
4 | Phrenic Mastery | +6 phrenic pool points and two more amplifications. Strong if your pool runs dry, but you lose remade self's free amplification on every spell. | lvl=20; db=Psychic; src=Chronicle of Legends
4 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Psychic; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Psychic; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Psychic; src=Chronicle of Legends; ask={ask["leadership"]}
''')
