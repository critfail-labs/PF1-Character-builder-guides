"""Investigator tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Favored class bonuses are the investigator entries in the class text (text/classes.json, core class index 24; dump in /tmp/inv/class.txt).
Race ability modifiers are from the race records in builder-ref; racial traits are not described (only ability scores and favored class
bonuses). Every array below was checked against the 25-point buy (the build checks do it again).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'An investigator is a detective with an alchemist\'s kit and a rogue\'s tricks: a 3/4-BAB skill expert with 6 + Int skills, a free d6 '
        'on every trained Knowledge, Linguistics and Spellcraft check, extracts to 6th level from the alchemist list, and studied combat, which '
        'adds half your level to melee attack and damage rolls against one foe and ends in a studied strike of up to 9d6. Intelligence runs it '
        'all: the inspiration pool, the extracts, the length of each study and most of your skills. This tome is meant to be the one book you '
        'need to build any investigator: every class feature and capstone, every talent and the discoveries and rogue talents they open, all 37 '
        'archetypes, feats with plans to 20th, rated extracts from 1st to 6th, and fourteen Build Paths, from the studied duelist and the '
        'empiricist to the questioner, the psychic detective, the steel hound and a master spy.',
        'is the earliest investigator level at which a single-classed investigator can take or use the option. An investigator mixes 1st-level '
        'extracts from 1st, 2nd from 4th, 3rd from 7th, 4th from 10th, 5th from 13th and 6th from 16th. BAB is +1 at 2nd, +3 at 4th, +6 at '
        '8th, +9 at 12th and +11 at 15th.')


def glance(g):
    c = g.chapter('The Investigator at a Glance', 'Who should play one, how an investigator wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Extracts', 'Key ability'],
            [['d8', '3/4', 'Ref, Will', '6 + Int', 'Prepared, 1st to 6th', 'Int, then Dex']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'The party\'s skill expert and problem-solver: Knowledge, Perception, Sense Motive, Disable Device and Use Magic Device '
                     'all at once. In a fight, a melee striker against one studied foe at a time, and a self-buffer with extracts.'],
        ['**Chassis**', 'd8, 3/4 BAB, good Reflex and Will. Simple weapons plus the hand crossbow, rapier, sap, shortbow, short sword and sword '
                        'cane; light armor, no shields. 6 + Int skills from a long list.'],
        ['**Key abilities**', 'Intelligence first: the inspiration pool, extracts, skill ranks and how long each study lasts. Dexterity next, '
                              'for a finesse weapon, AC and Reflex. Constitution for hit points.'],
        ['**Strengths**', 'Inspiration makes you the best at almost any skill, free on Knowledge, Linguistics and Spellcraft. Studied combat adds '
                          'half your level to hit and damage, and studied strike up to 9d6. Extracts give you haste, heroism, invisibility '
                          'and polymorphs on yourself.'],
        ['**Weaknesses**', 'Studied combat is melee only, and a studied strike ends the study. 3/4 BAB, light armor and a d8. Extracts are for '
                           'you alone unless you take infusion. You can\'t use wands or staves through your class (official FAQ): only with Use '
                           'Magic Device.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What an investigator does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Skill expert | Inspiration, keen recollection and 6 + Int skills make you the party\'s answer to every check. The [[Empiricist]] adds Int to Perception, Sense Motive and Use Magic Device. | ref=no
4 | Melee striker | Studied combat and a rapier: half your level to hit and damage, then a studied strike. Quick study lets you study and full attack in one turn. | ref=no
4 | Self-buffer | Extracts of haste, heroism, displacement, greater invisibility and polymorphs make you a better fighter than your chassis. | ref=no
4 | Face and leader | The [[Mastermind]] uses inspiration on Diplomacy and Intimidate and lends allies its ranks. Traits let Int replace Cha. | ref=no
4 | Spontaneous caster | The [[Questioner]] (bard spells), [[Psychic Detective]] (psychic spells) and [[Jinyiwei]] (inquisitor spells) trade alchemy for a caster\'s list. | ref=no
3 | Party support | Infusion lets allies drink your extracts; effortless aid and didactic strike help their attacks. | ref=no
3 | Trapfinder and scout | Trapfinding to Perception and Disable Device, trap sense, and rogue talents. | ref=no
2 | Ranged attacker | Studied combat doesn\'t work at range. The [[Steel Hound]] uses a firearm instead. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Mix extracts (1 minute each) from your formula book. Save a slot or two of your highest level for the fight buffs, and keep '
                    'the rest for the day\'s problems.'],
        ['Round 1', 'Drink a buff extract ([[Shield]] at low level, [[Haste]] or [[Heroism]] later), or study the most dangerous foe in reach and '
                    'close. With [[Quick Study]] the study is a swift action.'],
        ['Round 2+', 'Full attack the studied foe with half your level to hit and damage on every swing. Save the studied strike for the last hit '
                     'that turn, or for when the foe is about to fall: it ends the study.'],
        ['Out of combat', 'Every trained Knowledge, Linguistics and Spellcraft check gets a free d6. Spend the rest of the pool on the checks that '
                          'matter, and on attack rolls or saves (two uses each) when a fight turns.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Intelligence first; Dexterity for a finesse fighter; then Constitution', key='abilities')
    c.bottom('Intelligence 16 to 18 before race: it is your pool, your extracts (you need Int 16 for 6th-level formulae), your study\'s length '
             'and your skills. Dexterity 14 to 16 for a rapier with Weapon Finesse. Constitution 12 to 14. Strength, Wisdom and Charisma can '
             'stay at 10 or below unless an archetype uses them.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Intelligence**', 'Inspiration pool (half level + Int), extract DCs and bonus extracts, studied combat rounds, skill ranks, and the '
                                  'Knowledge skills you use inspiration on for free.'],
        ['4', '**Dexterity**', 'Attacks with a finesse weapon, AC in light armor, Reflex (a good save).'],
        ['3', '**Constitution**', 'Hit points on a d8 melee character, and Fortitude (your bad save).'],
        ['2', '**Wisdom**', 'Perception and Sense Motive. The [[Jinyiwei]] casts with Wisdom and uses it for the pool.'],
        ['2', '**Charisma**', 'Bluff, Diplomacy and Use Magic Device. The [[Sleuth]]\'s luck. Traits can swap in Intelligence.'],
        ['1', '**Strength**', 'Only for a non-finesse weapon or a heavy load.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Duelist', '10', '16', '14', '16', '10', '10', 'Int or Dex 18 after a +2 race.'],
        ['Skill expert', '10', '14', '14', '17', '12', '10', 'Int 19 after a +2 race.'],
        ['Face', '8', '14', '14', '16', '12', '14', 'For the mastermind or sleuth.'],
        ['Wisdom caster', '10', '16', '14', '12', '16', '8', 'For the jinyiwei.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p(f'Favored class bonuses below are the investigator entries in the investigator class text. A race with no entry takes +1 hit point or +1 '
        f'skill rank a level. At the Gambit you may take any race\'s favored class bonus (R0002). Races printed only in bestiaries, regional books '
        f'or campaign guides are Ask Your GM #{ask["races"]}.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat and a flexible +2. Favored class: one more formula in your book, at least one level below your highest. | abilities=+2 any
4 | Half-Elf | A flexible +2. Favored class: +1/4 on every inspiration roll. | abilities=+2 any
4 | Elf | Dex and Int. Favored class: +1/3 use in your inspiration pool. | abilities=+2 Dex, +2 Int, –2 Con
4 | Ratfolk | Small, Dex and Int. Favored class: +1 to the inspiration bonus on one skill (max +2), a different skill each level. | abilities=+2 Dex, +2 Int, –2 Str
4 | Half-Orc | A flexible +2. Favored class: +1/3 on critical confirmation rolls while using studied combat (max +5). | abilities=+2 any
3 | Tiefling | Dex and Int. No investigator bonus. | abilities=+2 Dex, +2 Int, –2 Cha
3 | Samsaran | Int and Wis. No investigator bonus. | abilities=+2 Int, +2 Wis, –2 Con
3 | Aphorite | Str and Int. Favored class: +1/4 damage on critical hits while using studied combat. | abilities=+2 Str, +2 Int, –2 Dex
3 | Catfolk | Dex and Cha. Favored class: +1 to the inspiration bonus on one skill (max +2), as the ratfolk. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Gnome | Small, Con and Cha. Favored class: one more formula, as the human. | abilities=+2 Con, +2 Cha, –2 Str
3 | Halfling | Small, Dex and Cha. Favored class: one more formula, as the human. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Duskwalker | Dex and Wis. Favored class: +1/3 on inspiration rolls for Heal, Knowledge and Linguistics. | abilities=+2 Dex, +2 Wis, –2 Con
2 | Gathlain | Small, Dex and Cha. Favored class: +1/3 on inspiration rolls for Bluff and Knowledge. | abilities=+2 Dex, +2 Cha, –2 Con
2 | Shabti | Con and Cha. Favored class: +1/6 round of studied combat. | abilities=+2 Con, +2 Cha
2 | Gillman | Con and Cha. Favored class: +1/3 use in your inspiration pool. | abilities=+2 Con, +2 Cha, –2 Wis
2 | Kitsune | Dex and Cha. Favored class: 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Dwarf | Con and Wis. Favored class: Perception underground and trap sense against stone traps. Take hit points. | abilities=+2 Con, +2 Wis, –2 Cha
1 | Ganzi | Con and Cha, but –2 Int. Favored class: +1/3 inspiration use. | abilities=+2 Con, +2 Cha, –2 Int
1 | Locathah | Dex and Wis, but –2 Int. Favored class: feint and gather information. | abilities=+2 Dex, +2 Wis, –2 Int
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', '''
5 | Pragmatic Activator | Use Intelligence for Use Magic Device. Your class can\'t use wands, so UMD is how you do: this trait makes it your best skill. |
4 | Student of Philosophy | Use Intelligence for Diplomacy to persuade and Bluff to lie. |
4 | Clever Wordplay | Use Intelligence for one Charisma skill of your choice. |
4 | Reactionary | +2 initiative. |
3 | Bruising Intellect | Intimidate is a class skill and uses Intelligence. |
3 | Suspicious | +1 Sense Motive, and it is always a class skill. |
3 | Deft Dodger | +1 Reflex. |
3 | Heirloom Weapon | A small bonus with one weapon (a rapier or sword cane). |
''')
    c.p('Two traits at 1st level, from different categories: Pragmatic Activator is Magic; Student of Philosophy, Clever Wordplay, Bruising '
        'Intellect and Suspicious are Social, so take only one of them; Reactionary and Deft Dodger are Combat; Heirloom Weapon is Equipment.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Ref and Will · 6 + Int skills · extracts 1st to 6th', key='class-features')
    c.bottom('Inspiration is the class: train the Knowledge skills (free inspiration), and spend the pool on the checks that matter and, two '
             'uses at a time, on attacks and saves. In fights, study one foe and full attack it; take [[Quick Study]] so the study costs only a '
             'swift action. Your extracts are buffs for yourself: [[Shield]], then [[Haste]] and [[Heroism]], then polymorphs.')
    c.rated('feature', '''
5 | Inspiration | A pool of half your level + Int (minimum 1) a day. A free action adds 1d6 to a skill or ability check after the roll; free on any trained Knowledge, Linguistics or Spellcraft check. Two uses add it to an attack roll or a save (an immediate action for a save). Once per check. | lvl=1; db=Investigator
5 | Studied combat | A move action studies one foe you can see: half your level as an insight bonus on melee attacks and as damage against it, for rounds equal to your Int modifier or until you make a studied strike. The same foe again within 24 hours costs one inspiration. Melee only. | lvl=4; db=Investigator
5 | Studied strike | When you hit the studied foe in melee, a free action adds 1d6 precision damage (9d6 at 20th) and ends the study. Not against concealment or creatures immune to sneak attack. Nonlethal with a sap. | lvl=4; db=Investigator
5 | Investigator talent | A talent at 3rd and every odd level after. Rated in [[ch:talents]]. | lvl=3; db=Investigator
4 | Alchemy | Prepared extracts to 6th level from the alchemist formula list, Int-based, for yourself only (infusion changes that). Formula book: two 1st-level formulae + Int modifier at 1st, one more each level, and copy more like a wizard. Craft (alchemy) at +class level. | lvl=1; db=Investigator
4 | Keen recollection | Every Knowledge skill untrained. With inspiration, you know a little about everything. | lvl=3; db=Investigator
3 | Trapfinding | +1/2 level on Perception to find traps and on Disable Device; disarm magic traps. | lvl=1; db=Investigator
3 | Poison resistance | +2 on saves against poison at 2nd, +4 at 5th, +6 at 8th; immune at 11th. | lvl=2; db=Investigator
3 | Swift alchemy | Alchemical items in half the time; apply poison as a move action. | lvl=4; db=Investigator
2 | Poison lore | You never poison yourself applying poison, and you can identify and neutralize poisons in a minute. | lvl=2; db=Investigator
2 | Trap sense | +1 Reflex and dodge AC against traps, rising every three levels to +6. | lvl=3; db=Investigator
2 | Weapon and armor proficiency | Simple weapons, hand crossbow, rapier, sap, shortbow, short sword, sword cane; light armor, no shields. | lvl=1; db=Investigator
''')
    c.callout('tip', 'When to make the studied strike',
              'Studied combat\'s bonus applies to every melee attack while it lasts, but the studied strike ends it. In a full attack, take the '
              'studied strike on the last hit of the turn, or on any hit that will drop the foe. With [[Quick Study]] you can study again as a '
              'swift action next turn, but the same foe costs one inspiration to study again within 24 hours.')
    c.h('Level table (investigator 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Investigator', casting=True))
    c.p('Source: the investigator class table in the reference files. Extracts per day; your Intelligence adds bonus extracts. To learn or use '
        'an extract you need Int 10 + its level.', 'small')
    c.h('Capstones')
    c.p('An investigator\'s own capstone is true inspiration. Chronicle of Legends lets you take one of the capstones below in its place. An '
        'archetype that replaces true inspiration (the empiricist\'s master intellect, for one) gives its own 20th-level ability instead, and can\'t '
        'take one.', 'small')
    c.rated('capstone', f'''
5 | True inspiration | The investigator\'s own: inspiration on every skill and ability check without spending it, and 2d6 (2d8 with amazing inspiration) on every inspiration roll. | lvl=20; ref=no
4 | Deadly Study | +4 on the studied combat bonus and +3d6 studied strike damage. The fighter\'s pick. | lvl=20; db=Investigator; src=Chronicle of Legends
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. | lvl=20; db=Investigator; src=Chronicle of Legends
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Investigator; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Investigator; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Investigator; src=Chronicle of Legends; ask={ask["leadership"]}
''')
