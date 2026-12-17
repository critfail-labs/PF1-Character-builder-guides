"""Summoner tome: how to use, at a glance (with Core or Unchained), abilities/races/traits, class features and capstones.

Class rules are from the Summoner and Summoner (Unchained) class texts in builder-ref (bq.py class NAME --text). Race scores are from the
race records; favored class bonuses are the summoner entries in the Core class text (the Unchained entry lists only the kitsune one).
Every array below was checked with tools/tools_pointbuy.py (25 points).
"""
from guidegen import chapters

US = 'db=Summoner (Unchained)'
CS = 'db=Summoner'


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A summoner is two characters in one: a d8 arcane caster with 3/4 BAB and spontaneous spells from 1st to 6th level cast from Charisma, and '
        'his eidolon, an outsider whose Hit Dice, attacks, senses and powers you build yourself and rebuild every level. The eidolon does most of '
        'the fighting; you buff it, control the battlefield, and summon monsters for minutes at a time when it is away. This tome covers both '
        'versions in one book. The Gambit uses MathFinder Unchained (R0004), so the Unchained summoner and its subtype-based eidolon are the '
        'default, and the Core summoner from the Advanced Player\'s Guide is shown beside it wherever the two differ. Inside: every class feature '
        'and capstone, the eidolon\'s base statistics, every base form and subtype, every evolution on both lists, every archetype, the summoner '
        'spells by level, feats for you and for the eidolon with plans to 20th, and fourteen Build Paths, from the pouncing demon and the azata '
        'blade to the master summoner, the synthesist and the soulbound champion.',
        'is the earliest summoner level at which a single-classed summoner (or his eidolon) can take or use the option. A summoner casts 1st-level '
        'spells from 1st, 2nd from 4th, 3rd from 7th, 4th from 10th, 5th from 13th and 6th from 16th. Your BAB is +1 at 2nd, +6 at 8th, +9 at '
        '12th and +15 at 20th; the eidolon\'s BAB equals its Hit Dice. An evolution\'s Lvl comes from its own text ("summoner must be at least '
        '9th level"), not from the stored minimum, which is wrong for several.')


def glance(g, ask):
    c = g.chapter('The Summoner at a Glance', 'Who should play one, how a summoner wins fights, and Core or Unchained', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d8', '3/4', 'Will', '2 + Int', 'Spontaneous arcane, 1st to 6th', 'Cha, then Dex and Con']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'A pet class. Your eidolon is a front-line fighter as strong as a martial character at most levels; you buff it with '
                     '[[Haste]], [[Greater Invisibility]] and the eidolon spells, control the field with [[Glitterdust]], [[Black Tentacles]] and '
                     '[[Stinking Cloud]], and summon monsters that stay for minutes. Knowledge (all) and Spellcraft are class skills.'],
        ['**Chassis**', 'd8, 3/4 BAB, good Will, 2 + Int skills. Simple weapons and light armor, with no spell failure for summoner spells in '
                        'light armor. Spells are known, not prepared, and cast from Charisma.'],
        ['**The eidolon**', 'd10 Hit Dice equal to about 3/4 your level, BAB equal to its Hit Dice, two good saves, evasion, and an evolution '
                            'pool you spend on attacks, senses, flight, size and powers. It is banished if you fall unconscious or die, and it '
                            'doesn\'t heal naturally.'],
        ['**Strengths**', 'The eidolon gives you a second set of actions every round. Your spells reach key buffs early (haste and greater '
                          'invisibility at 3rd and 4th level on the Unchained list), summon monster lasts a minute a level, and you can rebuild '
                          'the eidolon each level.'],
        ['**Weaknesses**', 'You are the weak point: knock out the summoner and the eidolon vanishes. Your own AC, hit points and saves are low. '
                           'Only six spell levels, and few spells known. Summoning and the eidolon share one power, so you can\'t do both at once '
                           '(the master summoner excepted).'],
    ], [0.16, 0.84], small=False)
    c.h('Core or Unchained?')
    c.p(f'MathFinder Unchained reprints the summoner with the same class table but a new eidolon, a new spell list and a smaller evolution pool. '
        f'This tome rates the Unchained summoner first (the Gambit uses it, R0004); play the Core summoner only if your table does. The '
        f'differences, from the two class texts and the two eidolon texts (Ask Your GM #{ask["unchained"]}):', 'small')
    c.table(['Feature', 'Unchained (this tome\'s default)', 'Core (Advanced Player\'s Guide)'], [
        ['**Eidolon type**', 'You choose a subtype at 1st (angel, demon, elemental, protean and 22 more). The subtype fixes the alignment, the '
                             'base forms allowed and the free evolutions for each form, and grants new abilities at 1st, 4th, 8th, 12th, 16th '
                             'and 20th.', 'No subtype. Any base form, with that form\'s free evolutions.'],
        ['**Alignment**', 'Within one step of yours.', 'The same as yours.'],
        ['**Evolution pool**', '1 point at 1st, 15 at 20th. Subtype abilities make up the difference.', '3 points at 1st, 26 at 20th.'],
        ['**Evolutions**', 'Many attack evolutions need a subtype (bite, claws, gore, sting, tail and others). Pounce needs summoner level 7th. '
                           'Large gives +4 Str and +2 Con (Huge +8 and +4).', 'No subtype limits. Pounce from 1st for a quadruped. Large gives '
                                                                                  '+8 Str and +4 Con (Huge +16 and +8).'],
        ['**Max attacks**', 'Weapon attacks, including extra attacks from a high BAB, count against the maximum.', 'Only natural attacks count.'],
        ['**Spell list**', 'A rebuilt list: [[Haste]], [[Slow]] and [[Wind Wall]] move to 3rd, [[Dimension Door]] and [[Black Tentacles]] to 4th, '
                           '[[Teleport]] and [[Overland Flight]] to 5th. Gains [[Stinking Cloud]], [[Solid Fog]], [[Cloudkill]] and [[Acid Fog]]. '
                           'Loses [[Simulacrum]], [[Dominate Monster]] and [[Maze]].', 'The same spells, many one level earlier. See [[ch:spells]].'],
        ['**Life link and aspect**', 'Life link works without an action. Aspect ignores the eidolon\'s subtype requirements.', 'The same, as '
                                                                                                                              'clarified by the official FAQ.'],
        ['**Archetypes and favored class**', f'Nine Unchained archetype records; Core archetypes need a ruling (Ask Your GM #{ask["archetypes"]}). '
                                             f'Favored class bonuses: only the kitsune\'s is printed (Ask Your GM #{ask["fcb"]}).', 'Twenty-two '
                                                                                                                                     'archetype records and the full favored class list.'],
    ], [0.18, 0.44, 0.38], small=False)
    c.h('Roles, ranked')
    c.p('What a summoner does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Eidolon striker | The eidolon fights in front and you buff it. Pounce, claws and a bite, or a reach weapon on a biped, keep up with a martial character. | ref=no
4 | Buffer | [[Haste]] (3rd level on the Unchained list, 2nd on the Core list), [[Greater Invisibility]], [[Heroism]], the ability spells, [[Greater Heroism]], and share spells for spells on yourself. | ref=no
4 | Summoner of hordes | Summon monster as a spell-like ability that lasts a minute a level, plus [[Augment Summoning]] and [[Superior Summoning]]. The master summoner makes it the whole class. | ref=no
4 | Controller | [[Grease]], [[Glitterdust]], [[Stinking Cloud]], [[Black Tentacles]], [[Solid Fog]], [[Acid Fog]] and the pit spells. Few spells known, so choose with care. | ref=no
3 | Skill monkey | Every Knowledge skill, Spellcraft, Linguistics and Use Magic Device are class skills, but only 2 + Int ranks a level. The eidolon can carry social or stealth skills with the skilled evolution. | ref=no
2 | Blaster | [[Corrosive Touch]], [[Snowball]], the walls and the cloud spells. The list has few direct damage spells. | ref=no
1 | Healer | Only eidolon healing ([[Rejuvenate Eidolon]]). Carry a wand of cure light wounds and use Use Magic Device. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'The eidolon stays summoned from the day before (its hit points carry over). If it was killed, summon it again with the '
                    '1-minute ritual: it comes back at half hit points. Cast [[Mage Armor]] on yourself if you lack armor.'],
        ['Round 1', 'Buff: [[Haste]] from 7th, [[Greater Invisibility]] on the eidolon from 10th, or [[Enlarge Person]] on a humanoid ally at 1st. '
                    'Below 7th, cast a control spell ([[Grease]], [[Glitterdust]]) while the eidolon closes.'],
        ['Round 2+', 'The eidolon full-attacks. You stay inside its reach for shield ally (+2 shield AC and saves from 4th), cast control or '
                     'buffs, and heal it with [[Rejuvenate Eidolon]] if it drops low.'],
        ['After the fight', 'The eidolon doesn\'t heal naturally: use lesser rejuvenate eidolon, a wand, or channel energy. Dismiss it (a standard '
                            'action) only when you want to summon monsters instead.'],
    ], [0.2, 0.8], small=False)
    c.h('Level by level: what you get and what to do')
    c.table(['Level', 'New for you', 'Do this'], [
        ['1st', 'Eidolon, life link, summon monster I, 1st-level spells', 'Pick the subtype and base form. [[Mage Armor]] and [[Grease]] or [[Enlarge Person]].'],
        ['2nd', 'Bond senses; eidolon evasion', 'Scout through the eidolon\'s eyes.'],
        ['4th', 'Shield ally, 2nd-level spells', 'Stay in the eidolon\'s reach. [[Glitterdust]], [[Lesser Evolution Surge]].'],
        ['5th', 'Eidolon ability increase', 'Strength or Dexterity on the eidolon. [[Augment Summoning]] if you summon.'],
        ['6th', 'Maker\'s call; eidolon devotion', 'Pull the eidolon to you once a day.'],
        ['7th', '3rd-level spells', '[[Haste]], [[Stinking Cloud]]. Unchained pounce opens for a quadruped.'],
        ['8th', 'Transposition; most subtypes gain flight or more', 'Swap places with the eidolon.'],
        ['9th', 'Eidolon multiattack', 'Its secondary attacks drop to –2.'],
        ['10th', 'Aspect, 4th-level spells', '[[Greater Invisibility]], [[Black Tentacles]], [[Dimension Door]].'],
        ['12th', 'Greater shield ally', 'Allies in the eidolon\'s reach get +2 AC and saves; you get +4.'],
        ['13th', '5th-level spells', '[[Teleport]], [[Overland Flight]], [[Baleful Polymorph]].'],
        ['14th', 'Life bond', 'Damage past 0 hit points goes to the eidolon.'],
        ['16th', 'Merge forms, 6th-level spells', '[[Greater Heroism]], [[Plane Shift]], [[Acid Fog]].'],
        ['18th', 'Greater aspect', 'Up to 6 points of evolutions on yourself.'],
        ['19th', 'Gate', 'Summon monster IX or [[Gate]] once at a time.'],
        ['20th', 'Capstone', 'Twin eidolon, or a Chronicle of Legends capstone such as Grand Eidolon.'],
    ], [0.08, 0.36, 0.56], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Charisma first; then Dexterity and Constitution to survive', key='abilities')
    c.bottom('Charisma 18 to 19 after race for spells, DCs and summon monster uses, Dexterity 14 and Constitution 14 for AC and hit points, and '
             'the rest low. The eidolon has its own scores, so you don\'t need Strength. A synthesist uses the eidolon\'s Str, Dex and Con while '
             'fused: dump all three and keep Charisma.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Charisma**', 'Spell DCs, bonus spells, Use Magic Device, and 3 + Cha uses of summon monster a day. Every increase goes here.'],
        ['4', '**Dexterity**', 'AC, initiative and Reflex. You are the target once foes see the rune on your forehead.'],
        ['4', '**Constitution**', 'Hit points and Fortitude, both weak on a summoner. Life link spends your hit points to save the eidolon.'],
        ['2', '**Intelligence**', 'Skill ranks: 2 + Int is few, and every Knowledge skill is a class skill. 10 to 12.'],
        ['2', '**Wisdom**', 'Will is good already; Perception is not a class skill. 8 to 12.'],
        ['1', '**Strength**', 'Carrying capacity only. The eidolon fights. 7 to 10.'],
    ], [0.08, 0.26, 0.66], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Standard summoner', '10', '14', '14', '12', '10', '17', 'Cha 19 after a +2 race. Increases to Cha.'],
        ['Low Strength', '7', '14', '14', '12', '10', '18', 'Cha 20 with a +2 race. For a master summoner or controller.'],
        ['Caster summoner', '8', '14', '14', '12', '12', '17', 'Wis 12 for Perception and Will.'],
        ['Synthesist', '7', '12', '12', '14', '13', '18', 'The eidolon replaces Str, Dex and Con while fused.'],
        ['Front-line summoner', '14', '12', '14', '12', '8', '17', 'For a summoner who fights beside the eidolon with a reach weapon.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p(f'Favored class bonuses below are the summoner entries in the reference files (Core summoner list; Unchained use is Ask Your GM '
        f'#{ask["fcb"]}). A race with no summoner entry takes +1 hit point or +1 skill rank a level. Races beyond the Core Rulebook are Ask Your '
        f'GM #{ask["races"]}.', 'small')
    c.rated('race', '''
5 | Half-Elf | A flexible +2 (Cha) and low-light vision. Favored class: +1/4 point to the eidolon's evolution pool, the best bonus a summoner can take. | abilities=+2 any
5 | Human | A flexible +2 (Cha) and a bonus feat. Favored class: +1 hit point or +1 skill rank for the eidolon. | abilities=+2 any
4 | Aasimar | Wis and Cha. Darkvision. Favored class: DR 1/evil on the eidolon, rising by 1/2 each time (up to 10/evil). | abilities=+2 Wis, +2 Cha
4 | Gnome | Con and Cha, Small (+1 AC and attack). Favored class: +1 hit point for the eidolon. | abilities=+2 Con, +2 Cha, –2 Str
4 | Gathlain | Dex and Cha, Small. Favored class: +1/4 evolution point, spent on spell-like ability or spell protection evolutions. | abilities=+2 Dex, +2 Cha, –2 Con
3 | Halfling | Dex and Cha, Small. Favored class: +1 skill rank for the eidolon. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Fetchling | Dex and Cha. Darkvision and low-light vision. Favored class: cold or electricity resistance 1 for the eidolon, rising by 1 each time. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Drow | Dex and Cha. Favored class: +1 hit point or skill rank for the eidolon. | abilities=+2 Dex, +2 Cha, –2 Con
3 | Kitsune | Dex and Cha. Favored class: 1/6 of a Magical Tail feat (the only bonus printed for the Unchained summoner). | abilities=+2 Dex, +2 Cha, –2 Str
3 | Nagaji | Str and Cha. Favored class: +1 hit point for the eidolon. | abilities=+2 Str, +2 Cha, –2 Int
3 | Half-Orc | A flexible +2 and darkvision. Favored class: +1 hit point for the eidolon. The blood god disciple is written for half-orcs. | abilities=+2 any
3 | Vanara | Dex and Wis, –2 Cha. Favored class: +1/4 evolution point with no limit. The penalty to your casting score hurts. | abilities=+2 Dex, +2 Wis, –2 Cha
2 | Goblin | +4 Dex, –2 Cha, Small. Favored class: +1/4 evolution point for fire evolutions (resistance, energy attacks, immunity, breath weapon). | abilities=+4 Dex, –2 Str, –2 Cha
2 | Kobold | Dex, Small. Favored class: +1/4 to your shield ally bonus (max +2). | abilities=+2 Dex, –4 Str, –2 Con
2 | Tiefling | Dex and Int, –2 Cha. Favored class: +1 hit point or skill rank for the eidolon. | abilities=+2 Dex, +2 Int, –2 Cha
2 | Dwarf | Con and Wis, –2 Cha, slow. Favored class: +1/4 natural armor for the eidolon. | abilities=+2 Con, +2 Wis, –2 Cha
2 | Oread | Str and Wis, –2 Cha. Favored class: +1/4 natural armor for the eidolon. | abilities=+2 Str, +2 Wis, –2 Cha
2 | Elf | Dex and Int. Favored class: summoning the eidolon takes 1 round less (a minute is 10 rounds). | abilities=+2 Dex, +2 Int, –2 Con
2 | Ratfolk | Dex and Int, Small. Favored class: +1 on the eidolon's saves against poison. | abilities=+2 Dex, +2 Int, –2 Str
2 | Aquatic Elf | Dex and Int. Favored class: +5 ft. swim speed for an eidolon that swims. | abilities=+2 Dex, +2 Int, –2 Con
1 | Undine | Dex and Wis. Favored class: +5 ft. of life link range with an aquatic eidolon. | abilities=+2 Dex, +2 Wis, –2 Str
''', extra='abilities')
    c.h('Skills')
    c.p('2 + Int skill ranks a level. Class skills from the class text: Craft, Fly, Handle Animal, Knowledge (all), Linguistics, Profession, Ride, '
        'Spellcraft and Use Magic Device. The eidolon has its own ranks (4 a Hit Die at Int 7) and class skills.', 'small')
    c.table(['Rating', 'Skill', 'Why'], [
        ['5', '**Knowledge (planes)**', 'Outsiders and elementals: your summons, your eidolon\'s kin, and most foes from 7th on.'],
        ['4', '**Use Magic Device**', 'Charisma-based and a class skill: wands of cure light wounds, scrolls from any list.'],
        ['4', '**Spellcraft**', 'Identify spells and items.'],
        ['3', '**Knowledge (arcana)**', 'Constructs, dragons, magical beasts.'],
        ['3', '**Fly**', 'For a summoner who flies or rides a flying eidolon.'],
        ['3', '**Ride**', 'For a rider on a mount eidolon (the mount evolution or Eidolon Mount).'],
        ['3', '**Perception**', 'Not a class skill, but everyone needs it. The eidolon has it as a class skill.'],
        ['2', '**Linguistics**', 'The eidolon speaks all your languages.'],
        ['2', '**Handle Animal**', 'Only for summoned or bought animals; the eidolon obeys you without checks.'],
    ], [0.08, 0.3, 0.62], small=False)
    c.h('Traits')
    c.rated('trait', '''
4 | Greater Link | The eidolon keeps full hit points out to 110 ft. (half to 1,100 ft.). Room for a flying eidolon or a scout. |
4 | Reactionary | +2 initiative. Your round-1 buff or control spell wants to go first. |
3 | Loyalty across Lifetimes | The eidolon counts its Con as 2 higher before it is banished at negative hit points, and +1 Will against enchantments. |
3 | Arcane Temper | +1 on concentration and initiative. |
3 | Focused Mind | +2 on concentration checks. |
3 | Magical Lineage | One spell treats metamagic as 1 level lower. A spontaneous caster's metamagic also lengthens casting time. |
3 | Genie-Caller | Once a day, cast one conjuration (summoning) spell at caster level +2. A Region trait (Hidden Desert Satrapy). |
3 | Demonbane Summoner | The attacks of creatures you summon count as cold iron for damage reduction. A Region trait (the Hidden Demon Rift). |
2 | Perpetual Companion | +2 on saves against fear while the eidolon is within 30 ft. |
2 | Desperate Speed | +5 ft. to one of the eidolon's movement types that you lack, such as climb or swim. |
2 | Outsider Ties | Summoned outsiders of one subtype get temporary hit points equal to the spell's level. |
2 | Twinned Presence | +1 Intimidate and a class skill, with the eidolon's size modifier when it is larger and near you. |
2 | Destined Diplomat | +2 Diplomacy toward outsiders, and Diplomacy is a class skill. |
2 | Dedicated Defender | +1 on attacks and to beat spell resistance while next to a dying or disabled ally or eidolon. |
1 | Linked Surge | Once a day, use the eidolon's Str or Con for one check. |
''')
    c.p('Two traits at 1st level, from different categories: Greater Link, Arcane Temper, Focused Mind, Magical Lineage, Desperate Speed, Outsider '
        'Ties, Twinned Presence and Linked Surge are Magic; Reactionary and Dedicated Defender are Combat; Loyalty across Lifetimes and Perpetual '
        'Companion are Faith; Destined Diplomat is Social; Genie-Caller and Demonbane Summoner are Region.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Will · 2 + Int skills · spells 1st to 6th', key='class-features')
    c.bottom('The eidolon is the class (see [[ch:the-eidolon]]). Summon monster is your second weapon, usable only while the eidolon is away. '
             'Shield ally (4th) rewards standing inside the eidolon\'s reach, and life bond (14th) makes you hard to kill. The class table and the '
             'features are the same for both versions; the Unchained rows below note the few word changes.')
    c.rated('feature', f'''
5 | Eidolon | An outsider whose Hit Dice, saves, skills, feats and evolution pool grow with your level. A 1-minute ritual summons it; it stays until dismissed, banished (unconscious, asleep or dead summoner) or killed. It doesn't heal naturally. Unchained: choose a subtype, and the eidolon may be one alignment step from yours. | lvl=1; {US}
5 | Spells | Spontaneous arcane spells from the summoner list, 1st to 6th level, cast from Charisma. No spell failure in light armor. One spell swap at 5th and every three levels. The Unchained list differs (see [[ch:spells]]). | lvl=1; {US}
4 | Summon monster | Summon monster I as a spell-like ability, 3 + Cha times a day, a standard action, lasting 1 minute a level. One level higher at 3rd and every odd level (IX at 17th). Only when the eidolon is not summoned, and only one at a time. | lvl=1; {US}
4 | Life link | Sacrifice your hit points to keep the eidolon from being banished, without an action (official FAQ). The eidolon loses half its hit points beyond 100 ft. and is sent home beyond 10,000 ft. | lvl=1; {US}
4 | Shield ally | +2 shield AC and +2 on saves while you are within the eidolon's reach, unless it is grappled, helpless, paralyzed, stunned or unconscious. | lvl=4; {US}
4 | Greater shield ally | Allies in the eidolon's reach get +2 shield AC and +2 on saves; you get +4. | lvl=12; {US}
4 | Life bond | Damage that would take you below 0 hit points goes to the eidolon instead, 1 point at a time, until it would be banished. Official FAQ: it triggers below 0, not only at death. | lvl=14; {US}
4 | Twin eidolon | A standard action: take the eidolon's shape, evolutions and physical scores for minutes a day equal to your level, keeping your class features. | lvl=20; {US}
3 | Maker's call | A standard action: the eidolon teleports to your side, as dimension door. Once a day at 6th, plus once every four levels. | lvl=6; {US}
3 | Transposition | Maker's call can swap your place with the eidolon's instead. | lvl=8; {US}
3 | Aspect | Divert up to 2 evolution points to yourself (not ability increase). Unchained: you ignore subtype requirements if the eidolon meets them. | lvl=10; {US}
3 | Greater aspect | Up to 6 points on yourself, and the eidolon loses only 1 point for every 2 you take. | lvl=18; {US}
3 | Merge forms | A full-round action: hide inside the eidolon for rounds a day equal to your level, casting through it, immune to harm. | lvl=16; {US}
3 | Gate | At 19th, summon monster can be used as gate (you pay any material component) or summon monster IX. | lvl=19; {US}
2 | Bond senses | A standard action: share the eidolon's senses for rounds a day equal to your level, at any range on the same plane. | lvl=2; {US}
2 | Cantrips | Four to six 0-level spells known, cast at will. | lvl=1; {US}
2 | Weapon and armor proficiency | Simple weapons and light armor, with no spell failure for summoner spells in light armor. | lvl=1; {US}
''')
    c.callout('tip', 'Summon monster or the eidolon?',
              'The eidolon is stronger in almost every fight, and it keeps its hit points between summonings. Dismiss it only when you need many '
              'bodies (a swarm of foes, a trap to trigger, a flanking crowd), when it is badly hurt and you have no healing, or when a fight '
              'needs a creature with a special ability (flight, a breath weapon, a spell-like ability). Remember the eidolon\'s ritual takes a '
              'full minute to bring it back.')
    c.h('Level table (summoner 1 to 20, both versions)')
    c.blocks.append(chapters.progression_table(ref, 'Summoner (Unchained)', casting=True))
    c.p('Source: the class tables in the reference files; the Core and Unchained tables are the same. Spells per day only; Charisma adds bonus '
        'spells.', 'small')
    c.h('Capstones')
    c.p('A summoner\'s own capstone is twin eidolon (above). Chronicle of Legends lets you take one of the capstones below in its place. A character '
        'who traded the capstone away through an archetype (the god caller, shaitan binder and devil binder replace twin eidolon) can\'t take one.',
        'small')
    c.rated('capstone', f'''
5 | Grand Eidolon | 4 more evolution points, not bound by subtype requirements. On the Unchained pool (15 at 20th) that is a big jump. | lvl=20; src=Chronicle of Legends; {US}
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like: +8 Cha, or Cha and Dex. | lvl=20; src=Chronicle of Legends; {US}
4 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; src=Chronicle of Legends; {US}
3 | Deep Magics | One more spell known at each level you can cast. A summoner's spells known are few. | lvl=20; src=Chronicle of Legends; {US}
3 | Twin eidolon | The summoner's own capstone (see the features above). | lvl=20; ref=no
2 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers chosen with the GM. | lvl=20; src=Chronicle of Legends; {US}
2 | The Boss | Leadership with ten times the followers. | lvl=20; src=Chronicle of Legends; {US}; ask={ask["leadership"]}
''')
