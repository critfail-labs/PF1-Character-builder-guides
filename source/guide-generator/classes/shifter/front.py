"""Shifter tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Favored class bonuses are the shifter entries in the class text (text/classes.json index 167, dump in /tmp/shf/class.txt). Race ability
modifiers are from the race records in builder-ref. Racial traits are not described: rows give ability scores and the favored class bonus
only. Every array below was checked against the 25-point buy (the build checks do it again).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A shifter is a full-BAB, d10 warrior who fights with claws and shapes instead of weapons and spells. Two claws come out as a swift '
        'action from 1st level and grow from 1d4 to 1d10, then to a x3 critical, and they slip past damage reduction as they do. An aspect\'s '
        'minor form adds an animal trait (Strength from the bull, Dexterity from the tiger, evasion from the mouse) for minutes a day; from 4th, '
        'wild shape turns you into that animal\'s major form for hours a day; from 9th you wear two minor forms at once, three from 14th. Wisdom '
        'adds to AC while you go unarmored. This tome is meant to be the one book you need to build any shifter: every class feature and '
        'capstone, the claws and their alternate natural attacks, all 30 aspects, wild shape, all 14 archetypes, natural attack and wild shape '
        'feats with plans to 20th, and fifteen Build Paths, from the tiger pouncer and the finesse claw to the weretouched hybrid, the rageshaper '
        'and the oozemorph.',
        'is the earliest shifter level at which a single-classed shifter can take or use the option. BAB equals your shifter level. Aspects '
        'come at 1st, 5th, 10th, 15th and 20th; wild shape at 4th; chimeric aspect at 9th and greater chimeric aspect at 14th.')


def glance(g):
    c = g.chapter('The Shifter at a Glance', 'Who should play one, how a shifter wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d10', 'Full', 'Fort, Ref', '4 + Int', 'None', 'Str or Dex, then Wis']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'A natural-weapon striker: claws in your own body, or a tiger\'s pounce, a bear\'s grab or a wolf\'s trip in wild shape. Also '
                     'a scout (Perception, Stealth and Survival as class skills, track, trackless step, flying and swimming forms).'],
        ['**Chassis**', 'd10, full BAB, good Fortitude and Reflex. A short list of simple weapons, light and medium nonmetal armor, wooden shields. '
                        'Your claws and every form\'s natural attacks count as proficient. 4 + Int skills.'],
        ['**Key abilities**', 'Strength (or Dexterity with Weapon Finesse and Shifter\'s Edge) for your claws. Wisdom for AC (defensive '
                              'instinct) and wild shape hours. Constitution for hit points. Charisma and Intelligence matter little.'],
        ['**Strengths**', 'Two claws from 1st that ignore cold iron, magic and silver DR from 3rd. Wisdom to AC unarmored, like a monk. Wild shape '
                          'for hours a day, with pounce, grab, trip, flight or a swim speed. Two or three minor forms stacked from 9th.'],
        ['**Weaknesses**', 'Few attacks in your own body until shifter\'s fury (6th). No spells, so magic comes from items. 4 skill points. '
                           'Metal armor shuts the class off for a day. Major forms meld your gear, so only some items keep working.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a shifter does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Pouncing beast | Wild shape into a dire tiger or deinonychus and every charge is a full attack; Shifter\'s Rush shifts you as part of the charge. | ref=no
5 | Claw striker | Stay in your own body with two claws, a minor form or two and Wisdom AC; finesse claws add half your level with Shifter\'s Edge. | ref=no
4 | Grappler | Bear, crocodile and tiger forms have grab; Powerful Shape counts you a size larger for the grapple. | ref=no
4 | Controller | Wolf trips with every bite; the snake aspect turns attacks of opportunity into your main damage. | ref=no
4 | Raging giant | The rageshaper archetype grows a size and rages; slams that break doors. | ref=no
3 | Flyer and scout | Owl, bat, falcon and dragonfly forms fly; falcon and owl minor forms add +4 to +8 on Perception or Stealth. | ref=no
3 | Odd shapes | Oozemorph, feyform, dragonblood, swarm and elementalist archetypes trade the animal list for a strange theme. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Nothing to prepare. Wild shape lasts hours a day equal to your level + Wis, so a scout can fly or swim between fights.'],
        ['Round 1', 'Swift action: claws out and a minor form (bull or tiger for a fight). From 4th, a standard action for wild shape, or a free '
                    'one during a charge with Shifter\'s Rush.'],
        ['Round 2+', 'Full attack with both claws, or in your major form with all its natural attacks. From 6th, shifter\'s fury trades the '
                     'other attacks for iterative attacks with one natural weapon.'],
        ['After the fight', 'Drop the minor form (a free action on your turn) to save minutes; they are counted in 1-minute blocks. Heal with '
                            'potions or a party healer: you cast nothing.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength or Dexterity first; Wisdom second; then Constitution', key='abilities')
    c.bottom('Strength 16 to 18 for claws and wild shape, or Dexterity 16 to 18 with Weapon Finesse and Shifter\'s Edge. Wisdom 14 to 16: it '
             'is your AC while unarmored and adds wild shape hours. Constitution 14. Intelligence and Charisma can be low; Int 13 only for the '
             'trip feats.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength**', 'Claw attack and damage, and the +4 size bonus of a Large form adds to it. Shifter\'s Edge also wants Strength for '
                              'damage.'],
        ['5', '**Dexterity**', 'Finesse claws\' attack rolls, AC and Reflex. Large forms take –2.'],
        ['4', '**Wisdom**', 'Defensive instinct adds it to AC and CMD while unarmored; wild shape hours; Will, your bad save.'],
        ['4', '**Constitution**', 'Hit points on a front-liner with no armor.'],
        ['2', '**Intelligence**', 'Skill ranks (4 + Int is tight). Int 13 for Combat Expertise and the trip feats.'],
        ['1', '**Charisma**', 'Wild empathy; the peafowl and dragonblood use it for DCs.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Strength claws', '16', '14', '14', '10', '14', '10', 'Str 18 after a +2 race.'],
        ['Finesse claws', '14', '16', '14', '10', '14', '10', 'Dex 18 after a +2 race; Str 14 for Shifter\'s Edge damage.'],
        ['Tripper', '16', '13', '14', '13', '14', '9', 'Int 13 for Combat Expertise and Improved Trip.'],
        ['Wisdom tank', '16', '13', '14', '8', '16', '9', 'Wis 18 after a +2 race: big defensive instinct and long wild shape.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p(f'Favored class bonuses below are the shifter entries in the shifter class text. A race with no entry takes +1 hit point or +1 skill '
        f'rank a level. At the Gambit you may take any race\'s favored class bonus (R0002). Races printed only in bestiaries, regional books or '
        f'campaign guides are Ask Your GM #{ask["regional"]}.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat and a flexible +2. Favored class: +1/3 minute of minor form a day; or take the hit point. | abilities=+2 any
5 | Half-Orc | A flexible +2. Favored class: +1/3 on critical confirmation with shifter claws (max +5, doesn\'t stack with Critical Focus). | abilities=+2 any
4 | Orc | +4 Str. Favored class: +1/5 damage with shifter claws, on every claw. | abilities=+4 Str, –2 Int, –2 Wis, –2 Cha
4 | Catfolk | Dex. Favored class: +1/5 damage with shifter claws: a finesse claw\'s pick. | abilities=+2 Dex, +2 Cha, –2 Wis
4 | Half-Elf | A flexible +2. Favored class: +1/2 on Survival in the wild only: take hit points. | abilities=+2 any
4 | Vanara | Dex and Wis. Favored class: +1/2 on Acrobatics to jump and on wild empathy. | abilities=+2 Dex, +2 Wis, –2 Cha
4 | Ghoran | Con. Favored class: +1/5 natural armor in a major form. | abilities=+2 Con, +2 Cha, –2 Int
3 | Dwarf | Con and Wis: a Wisdom tank. Favored class: wild empathy underground only: take hit points. | abilities=+2 Con, +2 Wis, –2 Cha
3 | Vine Leshy | Con and Wis. Favored class: Knowledge (nature) about plants only. | abilities=+2 Con, +2 Wis, –2 Int
3 | Halfling | Small, Dex. Favored class: +1/4 defensive instinct AC against Large or larger foes. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Gnome | Small, Con. Favored class: energy resistance 1, +1 each pick (max 10), then another energy. | abilities=+2 Con, +2 Cha, –2 Str
3 | Elf | Dex. Favored class: +1 ft. base speed while unarmored (it counts in steps of 5). | abilities=+2 Dex, +2 Int, –2 Con
3 | Kitsune | Dex. Favored class: +1/4 minute of minor form a day, or 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Tengu | Dex and Wis. No shifter bonus: take hit points or skill ranks. | abilities=+2 Dex, +2 Wis, –2 Con
2 | Kobold | Small, Dex. Favored class: +1/4 on Stealth in a minor or major form. | abilities=+2 Dex, –4 Str, –2 Con
2 | Grippli | Small, Dex and Wis. Favored class: Survival to track in swamps only. | abilities=+2 Dex, +2 Wis, –2 Str
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. |
4 | Indomitable Faith | +1 Will, your bad save. |
3 | Anatomist | +1 to confirm critical hits: with claws that reach x3 at 17th. |
3 | Deft Dodger | +1 Reflex. |
3 | Dirty Fighter | +1 damage when you flank. Every claw that flanks gets it. |
3 | Fate\'s Favored | +1 to every luck bonus. Few shifter tools give luck bonuses. |
3 | Armor Expert | –1 armor check penalty, for a shifter in wooden armor. |
''')
    c.p('Two traits at 1st level, from different categories: Reactionary, Anatomist, Deft Dodger, Dirty Fighter and Armor Expert are Combat; '
        'Fate\'s Favored and Indomitable Faith are Faith.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd10 · full BAB · good Fort and Ref · 4 + Int skills · no spells', key='class-features')
    c.bottom('The claws are your weapon and the aspects your toolbox: pick a fighting aspect first (bull for Strength, tiger for Dexterity), a '
             'major form with pounce or grab by 4th, and utility aspects later. Go unarmored with Wisdom 14 to 16 for defensive instinct. '
             'From 9th, wear two minor forms at once; from 14th, three.')
    c.rated('feature', '''
5 | Shifter claws | A swift action extends two claws in your natural form: primary natural attacks, 1d4 (1d3 Small), 1d6 at 7th, 1d8 at 11th, 1d10 at 13th, x3 critical at 17th. They ignore DR/cold iron, magic and silver from 3rd and DR/adamantine and DR/— from 19th. In a major form, your natural attacks get the same benefits. Rated in [[ch:shifter-claws]]. | lvl=1; db=Shifter
5 | Shifter aspect | An aspect at 1st, 5th, 10th and 15th. A swift action takes one aspect\'s minor form for minutes a day equal to 3 + your level, in 1-minute blocks. Minor forms are not polymorph effects. Rated in [[ch:aspects]]. | lvl=1; db=Shifter
5 | Wild shape | Turn into one aspect\'s major form, as beast shape II but with the form\'s listed abilities, for hours a day equal to your level + Wis modifier. A standard action that doesn\'t provoke. Your effective druid level for feats is your shifter level. See [[ch:wild-shape]]. | lvl=4; db=Shifter
5 | Defensive instinct | Unarmored, no shield and unencumbered: Wisdom bonus to AC and CMD, even against touch attacks and when flat-footed. Half your Wis bonus in nonmetal armor. +1 more at 4th, +1 every 4 levels (+5 at 20th). Doesn\'t stack with the monk\'s AC bonus. | lvl=2; db=Shifter
4 | Chimeric aspect | Take the minor forms of two aspects with one swift action. | lvl=9; db=Shifter
4 | Shifter\'s fury | In a full attack, attack with one natural weapon as if it were a manufactured weapon: a second attack at –5, a third at –10 (11th), a fourth at –15 (16th). Your other natural attacks become secondary and lose the claws\' benefits. | lvl=6; db=Shifter
4 | Greater chimeric aspect | Three minor forms at once. | lvl=14; db=Shifter
3 | Track | +1/2 level on Survival to follow tracks. | lvl=2; db=Shifter
3 | Woodland stride | Move through natural undergrowth at full speed without harm. | lvl=3; db=Shifter
3 | Trackless step | You leave no trail in natural surroundings. | lvl=5; db=Shifter
3 | Wild empathy | Improve an animal\'s attitude with level + Cha. | lvl=1; db=Shifter
3 | A thousand faces | Alter self at will in your natural form. | lvl=18; db=Shifter
2 | Timeless body | No ability penalties for aging. | lvl=18; db=Shifter
2 | Weapon and armor proficiency | Club, dagger, dart, quarterstaff, scimitar, scythe, sickle, shortspear, sling and spear; your claws and every form\'s natural attacks. Light and medium armor and shields, but no metal: metal armor or a metal shield shuts off your supernatural abilities for 24 hours. | lvl=1; db=Shifter
''')
    c.h('Level table (shifter 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Shifter', casting=False))
    c.p('Source: the shifter class table in the reference files, which already carries the Ultimate Wilderness errata (shifter\'s fury at 6th, '
        'a thousand faces and timeless body at 18th).', 'small')
    c.h('Capstones')
    c.p('A shifter\'s own capstone is final aspect: a fifth aspect, all your minor forms at once, and major and minor forms at will. Chronicle '
        'of Legends lets you take one of the capstones below in its place. An archetype that replaces final aspect (adaptive, dragonblood, '
        'feyform and swarm shifters change it; the style shifter replaces it) gives its own 20th-level ability.', 'small')
    c.rated('capstone', f'''
5 | Final aspect | The shifter\'s own capstone: every minor form at once, and wild shape and minor forms at will. Hard to beat. | lvl=20; ref=no
4 | Flexible Form | +6 to physical scores, split as you like each time you wild shape. | lvl=20; db=Shifter; src=Chronicle of Legends
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. Better than final aspect only if your archetype lost it. | lvl=20; db=Shifter; src=Chronicle of Legends
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Shifter; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Shifter; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Shifter; src=Chronicle of Legends; ask={ask["leadership"]}
''')
