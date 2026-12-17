"""Hunter tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Favored class bonuses are the hunter entries in the class text (text/classes.json index 22, dump in /tmp/hun/class.txt). Race ability
modifiers are from the race records in builder-ref. Every array below was checked against the 25-point buy (the build checks do it again).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A hunter is a team of two: a 3/4-BAB warrior with medium armor and martial weapons, and an animal companion at full druid level. '
        'Animal focus gives both of you an animal\'s aspect, the companion\'s for as long as you like; hunter tactics hands the companion every '
        'teamwork feat you take, and you get a bonus teamwork feat every three levels, so the two of you flank, trip and strike as one. On top '
        'sit spontaneous Wisdom spells to 6th level from the druid and ranger lists, with every summon nature\'s ally known free. This tome is '
        'meant to be the one book you need to build any hunter: every class feature and capstone, all 12 animal foci, companions and companion '
        'archetypes, all 21 archetypes, teamwork feats and feat plans to 20th, rated spells from 0 to 6th, and twelve Build Paths, from the pack '
        'flanker and the bonded archer to the feral hunter who becomes the beast, the forester who fights without a companion, the trap '
        'warden and the urban captor.',
        'is the earliest hunter level at which a single-classed hunter can take or use the option. A hunter casts 1st-level spells from 1st, '
        '2nd from 4th, 3rd from 7th, 4th from 10th, 5th from 13th and 6th from 16th. BAB is +1 at 2nd, +4 at 6th, +6 at 8th and +11 at 15th.')


def glance(g):
    c = g.chapter('The Hunter at a Glance', 'Who should play one, how a hunter wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d8', '3/4', 'Fort, Ref', '6 + Int', 'Spontaneous divine, 0 to 6th', 'Str or Dex, then Wis']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'A striker in two bodies: you and your companion flank, pin and wear foes down. Also a scout (Perception, Stealth, Survival, '
                     'track, an animal\'s senses) and a backup healer with the druid\'s cure spells.'],
        ['**Chassis**', 'd8, 3/4 BAB, good Fortitude and Reflex. Simple and martial weapons, light and medium armor, shields (not tower shields). '
                        '6 + Int skills with Perception, Stealth and Survival as class skills.'],
        ['**Key abilities**', 'Strength (melee) or Dexterity (archery) for your attacks. Wisdom 14 to 16 for spells and DCs: you never need '
                              'more than 16 for 6th-level spells. Constitution for hit points.'],
        ['**Strengths**', 'A companion at full druid level from 1st, buffed all day by its animal focus. Free teamwork feats that both of you '
                          'always have. Spells that buff two creatures ([[Barkskin]], [[Strong Jaw]], [[Magic Fang, Greater|greater magic fang]]). '
                          'Every summon nature\'s ally known free.'],
        ['**Weaknesses**', '3/4 BAB and few feats of your own, so you hit less often than a ranger. Few spells known (two 1st-level spells at '
                           '1st) and a spell list built for a prepared caster. If the companion dies, you lose half your power until you raise '
                           'it.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a hunter does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Melee pack fighter | You and a pouncing cat or deinonychus flank every foe with Outflank and Pack Flanking: +4 to hit each, and an attack of opportunity on every critical. The class\'s best build. | ref=no
5 | Archer with a companion | Precise companion gives Precise Shot at 2nd; the companion holds the line while Coordinated Shot and Enfilading Fire add to your hits. | ref=no
4 | Shapechanger | The [[Feral Hunter]] trades the companion for an endless animal focus on themself, wild shape at 4th and bigger summons. | ref=no
4 | Party tactician | The [[Forester]] grants teamwork feats to the whole party and gets bonus combat feats; a companion-free archer or two-hander. | ref=no
4 | Mounted hunter | A Small hunter on a wolf or big cat, or a Medium one on a horse or arsinoitherium, charges with a lance while the mount fights too. | ref=no
3 | Summoner | Every summon nature\'s ally is known free; with Augment Summoning you field three bodies. Summons last 1 minute a level while the companion is dead. | ref=no
3 | Skill monkey and scout | 6 + Int skills, falcon and owl foci for +4 to +8 on Perception and Stealth, and a companion that sees for you from 4th. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Nothing to prepare. Set the companion\'s focus for the day (bull or tiger for most companions); it lasts until you change it. '
                    'Cast [[Longstrider]] or another hour-long buff if you have one.'],
        ['Round 1', 'Swift action: animal focus on yourself (bull, tiger or bear for a fight). Then [[Lead Blades]] or [[Gravity Bow]] at low level, '
                    '[[Barkskin]] or [[Strong Jaw]] on the companion later, or just attack while the companion charges.'],
        ['Round 2+', 'Full attacks while the companion flanks. Use teamwork feats: move so both of you flank, and let Paired Opportunists or '
                     'Outflank turn the foe\'s mistakes into extra attacks.'],
        ['After the fight', 'Heal with a wand of [[Cure Light Wounds]] (on your list, so no Use Magic Device check). Your focus minutes are '
                            'counted in 1-minute blocks: switch off between fights.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength or Dexterity first; Wisdom 14 to 16; then Constitution', key='abilities')
    c.bottom('Strength 16 to 18 for a melee hunter, Dexterity 16 to 18 for an archer. Wisdom 14 at 1st, rising to 16 by 16th for 6th-level spells; '
             'you never need more. Constitution 14. Intelligence 13 only for Pack Flanking (it needs Combat Expertise). Charisma is your wild '
             'empathy and nothing else.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength**', 'Melee attacks and damage, and composite bow damage for an archer.'],
        ['5', '**Dexterity**', 'An archer\'s attacks; AC and Reflex (a good save) for everyone.'],
        ['4', '**Wisdom**', 'Spells known up to 6th need Wisdom 16; bonus spells, DCs, Perception, Survival, Will (a bad save), and how often you '
                            'can swap your newest teamwork feat.'],
        ['4', '**Constitution**', 'Hit points on a d8 front-liner, and Fortitude.'],
        ['2', '**Intelligence**', 'Skill ranks (6 + Int is plenty). Int 13 for Combat Expertise and Pack Flanking.'],
        ['1', '**Charisma**', 'Wild empathy only.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Melee', '16', '14', '14', '10', '14', '10', 'Str 18 after a +2 race.'],
        ['Pack flanker', '16', '13', '14', '13', '14', '9', 'Int 13 for Combat Expertise and Pack Flanking.'],
        ['Archer', '14', '16', '14', '10', '15', '8', 'Dex 18 after a +2 race; Str 14 for a composite bow.'],
        ['Caster or feral', '14', '14', '14', '10', '16', '10', 'Wis 18 after a +2 race; for the feral hunter and summoners.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p(f'Favored class bonuses below are the hunter entries in the hunter class text. A race with no entry takes +1 hit point or +1 skill rank '
        f'a level. At the Gambit you may take any race\'s favored class bonus (R0002). Races printed only in bestiaries, regional books or '
        f'campaign guides are Ask Your GM #{ask["races"]}.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat and a flexible +2. Favored class: +1 skill rank for the companion; or take the hit point. | abilities=+2 any
5 | Half-Orc | A flexible +2, darkvision and orc ferocity. Favored class: +1 hit point for the companion, the most useful bonus on the list. | abilities=+2 any
4 | Half-Elf | A flexible +2, low-light vision and a free Skill Focus. Favored class: +1 ft. of companion speed (it counts in steps of 5). | abilities=+2 any
4 | Gnome | Small, Con. Favored class: DR 1/magic for the companion, +1/2 per level after (max DR 10/magic). Strong on a front-line companion. | abilities=+2 Con, +2 Cha, –2 Str
4 | Catfolk | Dex. Favored class: 1/6 of a bonus teamwork feat, so three more by 18th, and your companion gets them too. | abilities=+2 Dex, +2 Cha, –2 Wis
4 | Tengu | Dex and Wis: an archer. Favored class: +1 skill rank for the companion. | abilities=+2 Dex, +2 Wis, –2 Con
4 | Vanara | Dex and Wis, a climb speed. Favored class: +1 minute of animal focus on yourself a day. | abilities=+2 Dex, +2 Wis, –2 Cha
3 | Halfling | Small, Dex. Favored class: +1/4 luck on the companion\'s saves. A Small rider for a wolf or big cat. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Fetchling | Dex. Favored class: DR 1/magic for the companion, +1/2 for each later pick (max 10). | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Gathlain | Small, Dex, flies. Favored class: DR 1/cold iron for the companion, +1/3 per level (max 5). | abilities=+2 Dex, +2 Cha, –2 Con
3 | Grippli | Small, Dex and Wis. No hunter bonus: take hit points or skill ranks. | abilities=+2 Dex, +2 Wis, –2 Str
3 | Aasimar | Wis. No hunter bonus. | abilities=+2 Wis, +2 Cha
3 | Elf | Dex. Favored class: +1/2 on critical confirmation with one elven weapon or bow (max +4). | abilities=+2 Dex, +2 Int, –2 Con
3 | Dwarf | Con and Wis. Favored class: wild empathy with underground animals only: take hit points. | abilities=+2 Con, +2 Wis, –2 Cha
2 | Kitsune | Dex. Favored class: 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Strix | Dex and flight. Favored class: +1 hit point for the companion. | abilities=+2 Dex, –2 Cha
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. |
4 | Indomitable Faith | +1 Will, your bad save. |
3 | Deft Dodger | +1 Reflex. |
3 | Focused Mind | +2 on concentration checks. |
3 | Heirloom Weapon | A small bonus with one weapon. |
3 | Fate\'s Favored | +1 to every luck bonus. Few hunter buffs give luck bonuses. |
3 | Magical Lineage | Metamagic on one chosen spell costs one level less. Few hunters take metamagic. |
3 | Armor Expert | –1 armor check penalty in medium armor. |
''')
    c.p('Two traits at 1st level, from different categories: Reactionary, Deft Dodger and Armor Expert are Combat; Magical Lineage and Focused '
        'Mind are Magic; Fate\'s Favored and Indomitable Faith are Faith; Heirloom Weapon is Equipment.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Fort and Ref · 6 + Int skills · spells 0 to 6th', key='class-features')
    c.bottom('The companion is half your power, so pick it with care ([[ch:companions]]), keep it alive and buff it. Set its animal focus '
             'once a day; use your own minutes only in fights. Spend the teamwork feats on the ones that work every round (Outflank, Pack '
             'Flanking, Paired Opportunists) and your spells known on buffs that cover both of you.')
    c.rated('feature', '''
5 | Animal companion | A companion at your full hunter level, as a druid\'s. If it dies, summon nature\'s ally lasts 1 minute a level until you get a new one (a 24-hour ceremony). Rated in [[ch:companions]]. | lvl=1; db=Hunter
5 | Animal focus | A swift action gives you an animal aspect for minutes a day equal to your level; the companion gets one that never runs out. Rated in [[ch:animal-focus]]. | lvl=1; db=Hunter
5 | Hunter tactics | Your teamwork feats are the companion\'s too, and it needn\'t meet their prerequisites. The core of the class. | lvl=3; db=Hunter
5 | Teamwork feat | A bonus teamwork feat at 3rd and every three levels. You must meet its prerequisites. A standard action swaps your newest one, Wis modifier times a day. | lvl=3; db=Hunter
4 | Spells | Spontaneous divine spells, 0 to 6th, from the druid list (6th and below) and the ranger list, Wisdom-based. Every summon nature\'s ally is known free. Swap a spell at 5th and every three levels. | lvl=1; db=Hunter
4 | Precise companion | Precise Shot or Outflank as a bonus feat without its prerequisites. Outflank goes to the companion too. Take Outflank unless you are an archer. | lvl=2; db=Hunter
4 | Second animal focus | Two aspects on yourself and two on the companion. | lvl=8; db=Hunter
3 | Improved empathic link | An empathic link, and a swift action lets you see through the companion\'s eyes (you are blinded while you do). Scouting. | lvl=4; db=Hunter
3 | Raise animal companion | Raise animal companion as a spell-like ability (any animal, not only yours), for a negative level for 24 hours; resurrection from 16th. | lvl=10; db=Hunter
3 | Nature training | Hunter levels count as druid and ranger levels for feats and options that improve a companion (Boon Companion is wasted on you). | lvl=1; db=Hunter
3 | Woodland stride | Move through natural undergrowth at full speed without harm. | lvl=5; db=Hunter
3 | Track and swift tracker | +1/2 level on Survival to follow tracks; at 8th, track at full speed (–5) or double speed (–10). | lvl=2; db=Hunter
3 | Speak with master | You and the companion talk in a language only you share. | lvl=11; db=Hunter
3 | Bonus tricks | One more trick at 7th, 13th and 19th. | lvl=7; db=Hunter
3 | Wild empathy | Improve an animal\'s attitude, as Diplomacy (1d20 + hunter level + Cha); magical beasts with Int 1 or 2 at –4. | lvl=1; db=Hunter
3 | Greater empathic link | The link reaches 10 miles; telepathy within 1 mile. | lvl=14; db=Hunter
2 | One with the wild | Animals that match your current foci won\'t attack you or the companion unless you attack them first, and you and the companion can demoralize them as a swift action. | lvl=17; db=Hunter
3 | Master hunter | Track at full speed with no penalty, and one more animal focus on yourself all day. | lvl=20; db=Hunter
2 | Weapon and armor proficiency | Simple and martial weapons, light and medium armor, shields (not tower shields). | lvl=1; db=Hunter
''')
    c.h('Level table (hunter 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Hunter', casting=True))
    c.p('Source: the hunter class table in the reference files. Spells per day; your Wisdom adds bonus spells. Spells known are fixed by the '
        'class table and do not grow with Wisdom.', 'small')
    c.table(['Hunter level', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '12', '14', '16', '18', '20'], [
        ['0-level known', '4', '5', '6', '6', '6', '6', '6', '6', '6', '6', '6', '6', '6', '6', '6'],
        ['Highest spell level known', '1st', '1st', '1st', '2nd', '2nd', '2nd', '3rd', '3rd', '3rd', '4th', '4th', '5th', '6th', '6th', '6th'],
        ['Spells known, 1st and up', '2', '3', '4', '6', '7', '8', '11', '12', '13', '16', '19', '24', '28', '31', '34'],
    ], [0.22] + [0.052] * 15, title='Spells known (before the free summon nature\'s ally spells)')
    c.h('Capstones')
    c.p('A hunter\'s own capstone is master hunter. Chronicle of Legends lets you take one of the capstones below in its place. An archetype '
        'that replaces master hunter (colluding scoundrel, packmaster, plant master, primal companion hunter, roof runner) gives its own 20th-level '
        'ability instead, and can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Great Beast | +4 to the companion\'s Strength, Dexterity, Constitution and Wisdom. | lvl=20; db=Hunter; src=Chronicle of Legends
5 | Huntmaster | A second companion at your level –4, and a different focus on each. | lvl=20; db=Hunter; src=Chronicle of Legends
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. | lvl=20; db=Hunter; src=Chronicle of Legends
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Hunter; src=Chronicle of Legends
3 | Deep Magics | One more spell known at each spell level. | lvl=20; db=Hunter; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Hunter; src=Chronicle of Legends
2 | Master hunter | The hunter\'s own capstone: tracking and one extra focus on yourself. The weakest choice. | lvl=20; ref=no
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Hunter; src=Chronicle of Legends; ask={ask["leadership"]}
''')
