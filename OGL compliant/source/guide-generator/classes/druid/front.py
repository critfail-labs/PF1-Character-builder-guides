"""Druid tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Race scores and favored class bonuses are from the race records and the druid class text in the reference files.
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A druid is a full nine-level prepared caster with the best battlefield control on the divine side, a free animal companion that fights '
        'like a second character, the power to turn any prepared spell into a summon, and wild shape: hours of animal, elemental and plant forms '
        'for scouting, flight and melee. This tome is meant to be the one book you need to build any druid: every class feature, the three nature '
        'bonds, the best companions and every domain, wild shape forms by level, rated spells from 0 to 9th, all 75 archetypes, feats by role and '
        'twelve Build Paths, from the storm-calling controller to a dinosaur-riding brawler and a plant-shaped guardian.',
        'is the earliest druid level at which a single-classed druid can take or cast the option; for spells, the level at which a druid can cast '
        'that spell level.')


def glance(g):
    c = g.chapter('The Druid at a Glance', 'Who should play one, how a druid wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d8', '3/4', 'Fort, Will', '4 + Int', 'Prepared divine, 0 to 9th', 'Wisdom']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Controller and summoner first; a wild shape brawler, scout, healer or companion master by build. Few classes cover as many '
                     'party roles at once.'],
        ['**Chassis**', 'd8 Hit Die, 3/4 BAB, good Fortitude and Will, 4 + Int skills. Simple druid weapons (club, dagger, scimitar, '
                        'quarterstaff, sickle, spear, sling and a few more); light and medium armor and wooden shields, but no metal.'],
        ['**Key abilities**', 'Wisdom runs everything: DCs, bonus spells, Will and Perception. Constitution next. Strength only for a wild shape '
                              'brawler, since big forms add to your own Strength.'],
        ['**Strengths**', 'The best entangle-type control spells, spontaneous summon nature\'s ally from any slot, a companion that advances at '
                          'full level, wild shape for hours a day, and Natural Spell to cast in animal form.'],
        ['**Weaknesses**', 'No metal armor (24 hours without spells or class powers after wearing it). Few strong direct damage spells. Wild shape '
                           'forms give only the abilities their spell lists, and melded armor stops working unless it is Wild.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a druid does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Controller caster | [[Entangle]], [[Sleet Storm]], [[Spike Growth]], [[Wall of Stone]] and [[Baleful Polymorph]] decide fights before damage is rolled. The default druid and the first sample build. | ref=no
5 | Summoner | Spontaneous [[Summon Nature's Ally I|summon nature's ally]] from any prepared slot, with [[Augment Summoning]] and [[Superior Summoning]]: more bodies on the field every round. | ref=no
4 | Companion master | A pouncing big cat or dinosaur with [[Barkskin]], [[Greater Magic Fang|greater magic fang]] and [[Strong Jaw]] hits like a fighter and costs you no actions. | ref=no
4 | Wild shape brawler | Pounce and grab from 6th, Huge animals from 8th, elementals and plants from 10th. Needs Str, [[Natural Spell]] and melee feats. The second sample build. | ref=no
4 | Scout | Bird, bat and small-animal forms for hours, plus [[Speak with Animals]] and woodland stride. No class scouts the wilderness better. | ref=no
3 | Healer | No spontaneous cures (except the [[Restorer]] archetype), but cure spells, [[Restoration, Lesser|lesser restoration]] and [[Heal]] at 13th make you a capable second healer. | ref=no
2 | Blaster | [[Call Lightning]], [[Ice Storm]] and [[Fire Storm]] are fine, but druid damage spells trail the arcane blasters, and summons do more damage. | ref=no
1 | Weapon user | Simple druid weapons, 3/4 BAB and no combat bonus feats. A sling or scimitar is a backup, not a plan. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Prepare control and buff spells. You never need to prepare summon nature\'s ally: any prepared spell converts to one. '
                    '[[Greater Magic Fang|Greater magic fang]] and [[Barkskin]] on the companion last hours or minutes per level.'],
        ['Round 1', 'Control first: [[Entangle]] at 1st, [[Sleet Storm]] at 5th, walls later. The companion (or your pouncing wild shape) closes in.'],
        ['Round 2+', 'Turn a spell you don\'t need into a summon, buff, or fight in wild shape with [[Natural Spell]] so you can still cast.'],
        ['After the fight', 'Wild shape lasts hours: scout in a bird form, and heal with a wand rather than spell slots.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Wisdom first; Constitution next; Strength only for brawlers', key='abilities')
    c.bottom('Wisdom runs the class: DCs, bonus spells, concentration, Will and Perception. Start at 17 or 18 after race and raise it at every '
             'increase. Constitution 14 for a d8 caster near the front. A wild shape brawler wants Str 16 or more too, because big forms add size '
             'bonuses to your own Strength. Int and Cha can be 8 to 10.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Wisdom**', 'Spell DCs, bonus spells, concentration, Will and Perception. Every druid build starts here.'],
        ['4', '**Constitution**', 'Hit points and Fortitude. A d8 caster standing beside the companion needs it.'],
        ['3', '**Dexterity**', 'AC in light or medium armor, initiative and Reflex, your weak save. Small and Tiny forms add to it.'],
        ['2', '**Strength**', 'Only for a wild shape brawler: Large and Huge forms add size bonuses to your own Str, so start at 14 to 16 for that build.'],
        ['1', '**Intelligence**', 'Skill ranks. 4 + Int covers Perception, Knowledge (nature), Spellcraft, Handle Animal and Fly.'],
        ['1', '**Charisma**', 'Wild empathy, and channel uses for the few domains that grant channeling. Most druids dump it.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Controller (20-point buy)', '11', '14', '14', '8', '17', '8', 'Build A: Wis 19 after a human\'s +2.'],
        ['Controller (25-point buy)', '10', '14', '14', '10', '18', '8', 'Wis 20 after race.'],
        ['Controller (15-point buy)', '9', '14', '14', '8', '16', '8', 'Raise Wis at every increase.'],
        ['Brawler (20-point buy)', '16', '12', '14', '10', '15', '7', 'Build B: Wis 17 after a half-orc\'s +2.'],
        ['Brawler (25-point buy)', '16', '12', '14', '10', '16', '8', 'Str and Wis both 18 after an oread\'s +2s.'],
        ['Companion master (25-point buy)', '10', '14', '14', '12', '18', '7', 'Int 12 for Handle Animal and Spellcraft ranks.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the druid entries in the reference files. A race with no druid entry takes +1 hit point or +1 skill '
        'rank a level.', 'small')
    c.rated('race', f'''
4 | Human | A bonus feat at 1st: [[Spell Focus]] (conjuration) and [[Augment Summoning]] both at 1st. Favored class: +1/2 on Diplomacy and Intimidate to change a creature's attitude. | abilities=+2 any
4 | Half-Orc | A flexible +2, darkvision, orc ferocity. Favored class: +1/3 to your natural armor bonus in wild shape, the best brawler bonus. | abilities=+2 any
4 | Dwarf | Con and Wis, darkvision, stability; speed is never reduced by armor or load. Favored class: +1/2 use a day of one domain power. | abilities=+2 Con, +2 Wis, –2 Cha
4 | Aasimar | Wis and Cha, darkvision, energy resistances. No druid favored class entry. | abilities=+2 Wis, +2 Cha
4 | Oread | Str and Wis: the natural wild shape brawler race. Slow (20 ft.). Favored class: +1/2 on Knowledge (nature) about plants and burrowing animals. | abilities=+2 Str, +2 Wis, –2 Cha
3 | Half-Elf | A flexible +2, Skill Focus at 1st. Favored class: +1/2 use a day of one domain power, or +1 skill rank for your companion. | abilities=+2 any
3 | Tengu | Dex and Wis, a bite, +2 Perception and Stealth. Frail. | abilities=+2 Dex, +2 Wis, –2 Con
3 | Undine | Dex and Wis, darkvision, cold resistance. Favored class: +1 wild empathy with aquatic creatures. | abilities=+2 Dex, +2 Wis, –2 Str
3 | Vanara | Dex and Wis, climb speed, prehensile tail. Favored class: +1/2 on wild empathy and Handle Animal. | abilities=+2 Dex, +2 Wis, –2 Cha
3 | Grippli | Dex and Wis, Small, climb speed, darkvision. Favored class: +1/2 on concentration (doubled in forest or swamp). | abilities=+2 Dex, +2 Wis, –2 Str
3 | Vine Leshy | Con and Wis, Small, plant traits; can take the [[Treesinger]] archetype. Favored class: +1/2 on wild or plant empathy. | abilities=+2 Con, +2 Wis, –2 Int
3 | Kasatha | Dex and Wis with no penalty, four arms. | abilities=+2 Dex, +2 Wis
3 | Locathah | Dex and Wis, amphibious; slow on land (10 ft.). Favored class: +1 skill rank for your companion. | abilities=+2 Dex, +2 Wis, –2 Int
3 | Samsaran | Int and Wis; the Con penalty hurts a d8 caster. | abilities=+2 Int, +2 Wis, –2 Con
3 | Wyvaran | Dex and Wis, darkvision, a tail. | abilities=+2 Dex, +2 Wis, –2 Int
2 | Cecaelia | Dex and Wis, aquatic. | abilities=+2 Dex, +2 Wis, –2 Int
2 | Duergar | Con and Wis, but Cha –4 and light sensitivity. | abilities=+2 Con, +2 Wis, –4 Cha
2 | Svirfneblin | Dex and Wis, spell resistance; Str –2 and Cha –4, Small. | abilities=+2 Dex, +2 Wis, –2 Str, –4 Cha
2 | Triaxian | Con and Wis; Str –2. | abilities=+2 Con, +2 Wis, –2 Str
2 | Changeling | Wis and Cha, natural claws; Con –2. | abilities=+2 Wis, +2 Cha, –2 Con
2 | Syrinx | Wis +2, flight; Dex –2. | abilities=+2 Wis, –2 Dex
2 | Elf | No Wisdom, Con penalty. Favored class: +1/3 natural armor in wild shape (like the half-orc). | abilities=+2 Dex, +2 Int, –2 Con
2 | Gnome | No Wisdom. Favored class: resistance 1 to one energy per level taken, or cold iron DR for your companion. | abilities=+2 Con, +2 Cha, –2 Str
2 | Catfolk | Wis penalty. Favored class: +1 hit point for your companion. | abilities=+2 Dex, +2 Cha, –2 Wis
1 | Halfling | No Wisdom and a Str penalty. Favored class: +1/4 luck on your companion's saves. | abilities=+2 Dex, +2 Cha, –2 Str
1 | Orc | Wis penalty. Favored class: +1/2 damage on your companion's natural attacks. | abilities=+4 Str, –2 Int, –2 Wis, –2 Cha
''', extra='abilities')
    c.p(f'Races printed only in Adventure Paths or regional books (tengu, wyvaran, syrinx and others) are Ask Your GM #{ask["ap"]}.', 'small')
    c.h('Traits')
    c.rated('trait', f'''
4 | Reactionary | +2 initiative. Acting before enemies matters most for a controller. |
3 | Arcane Temper | +1 initiative and +1 concentration. |
3 | Focused Mind | +2 on concentration checks. Casting in melee beside your companion. |
3 | Indomitable Faith | +1 Will. |
3 | Magical Lineage | One spell counts as 1 level lower when you add metamagic (not below its own level, by official FAQ). A quickened favorite becomes cheaper. |
3 | Wisdom in the Flesh | Use Wis for one Str-, Dex- or Con-based skill, and it is a class skill. A religion trait for followers of Hidden Perfection God. |
3 | Beast of the Society | Small and Medium wild shapes last 2 hours per druid level. MathFinder Society members only. | ask={ask["pfs"]}
2 | Inspired | Once a day, roll a skill or ability check twice. |
2 | Fate's Favored | Luck bonuses are 1 higher. Good with a luck item or a party bard. |
2 | Dedicated Defender | +1 on attacks and spell resistance checks while adjacent to a dying or disabled ally or companion. |
2 | Resilient | +1 Fortitude. |
1 | Animal Friend | Gnomes only: +1 Will while an animal is within 30 ft.; Handle Animal is already a druid class skill. |
''')
    c.p('Two traits at 1st level, from different categories.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Fort and Will · 4 + Int skills · 9 levels of spells', key='class-features')
    c.bottom('Spells and spontaneous summons are the class. Nature bond (a companion for most druids) and wild shape from 4th are the other two '
             'pillars; everything else is ribbon. Never wear metal armor: you lose your spells and class powers for 24 hours.')
    c.rated('feature', '''
5 | Spells | Full prepared divine casting to 9th from the druid list, Wisdom-based. Prepare any spell on the list each day. | lvl=1; db=Druid
5 | Spontaneous casting | Lose any prepared spell to cast a summon nature's ally of the same level or lower. You never prepare summons. | lvl=1; db=Druid
5 | Nature bond | An animal companion, a cleric domain (Air, Animal, Earth, Fire, Plant, Water or Weather, at druid level) or druidic herbalism. See [[ch:nature-bond]]. | lvl=1; db=Druid
5 | Wild shape | From 4th: animal forms as beast shape, then elementals at 6th and plants at 8th, for 1 hour per druid level, a standard action to change. See [[ch:wild-shape]]. | lvl=4; db=Druid
4 | Wild shape at will | 20th: no limit on daily uses. | lvl=20; db=Druid
3 | Venom immunity | 9th: immune to all poisons. | lvl=9; db=Druid
3 | A thousand faces | 13th: alter self at will, in your normal form only. Disguise and small bonuses. | lvl=13; db=Druid
3 | Resist nature's lure | 4th: +4 on saves against fey abilities and against spells that use or target plants. | lvl=4; db=Druid
2 | Nature sense | +2 on Knowledge (nature) and Survival. | lvl=1; db=Druid
2 | Wild empathy | Diplomacy for animals: d20 + druid level + Cha. Magical beasts with Int 1 or 2 at –4. | lvl=1; db=Druid
2 | Woodland stride | 2nd: move through natural undergrowth at full speed without harm. Magical undergrowth still affects you. | lvl=2; db=Druid
1 | Trackless step | 3rd: leave no trail in natural surroundings. | lvl=3; db=Druid
1 | Timeless body | 15th: no ability penalties from aging. | lvl=15; db=Druid
''')
    c.callout('warn', 'No metal armor',
              'Druids may wear only padded, leather or hide armor (or wood treated with [[Ironwood]]) and wooden shields. A druid in prohibited armor '
              'can\'t cast druid spells or use supernatural or spell-like class abilities while wearing it and for 24 hours after. [[Darkleaf Cloth]] '
              'armor is a safe upgrade.')
    c.h('Level table (druid 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Druid', casting=True))
    c.p('Source: the druid class table in the reference files. A domain druid also gets one domain spell slot of each level she can cast.', 'small')
    c.h('Capstones')
    c.p('Chronicle of Legends lets a 20th-level character take an alternate capstone in place of wild shape at will. A character who traded the '
        'capstone away through an archetype can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +8 Wis is +4 on every DC and more bonus spells. | lvl=20; db=Druid; src=Chronicle of Legends
4 | Wild shape at will (default) | Unlimited wild shape; strong for a brawler who changes form several times a fight. | lvl=20; db=Druid
4 | Great Beast | Your companion gains +4 Str, Dex, Con and Wis. For a companion master. | lvl=20; db=Druid; src=Chronicle of Legends
4 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Druid; src=Chronicle of Legends
3 | Home Ground | Constant commune with nature over one region you choose, and +4 caster level while there. Campaign-dependent. | lvl=20; db=Druid; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Druid; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers, as head of an organization. | lvl=20; db=Druid; src=Chronicle of Legends; ask={ask["leadership"]}
''')
