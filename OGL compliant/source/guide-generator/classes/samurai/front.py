"""Samurai tome: how to use, at a glance, abilities/races/traits, class features, the mount and capstones.

Class facts are from the samurai class text and table (text/classes.json index 165, Ultimate Combat). The only favored class option in
the samurai's reference text is the kitsune's (Magical Tail), so races are rated on ability scores. Every array below was checked against
the 25-point buy.
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A samurai is a sworn warrior: the cavalier\'s alternate class, a full-BAB d10 fighter in heavy armor with a challenge that adds the '
        'samurai\'s level to damage against one foe, an order, and resolve, which removes conditions, rerolls saves and keeps the samurai '
        'standing below 0 hit points. Weapon expertise makes the katana, longbow, naginata or wakizashi a fighter\'s weapon for Weapon '
        'Specialization and its line. The samurai trades the cavalier\'s tactician and charge features for staying power. This tome is '
        'meant to be the one book you need to build any samurai: every class feature and capstone, the samurai orders and the cavalier '
        'orders worth taking, all 7 archetypes, feats by role with plans to 20th, and thirteen Build Paths, from the katana master and the '
        'ronin to the sword saint, the yojimbo, the daisho duelist and the mounted lancer.',
        'is the earliest samurai level at which a single-classed samurai can take or use the option. Feats come at odd levels, with a bonus '
        'combat feat at 6th, 12th and 18th.')


def glance(g):
    c = g.chapter('The Samurai at a Glance', 'Who should play one, how a samurai wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d10', 'Full', 'Fort', '4 + Int', 'None', 'Str (or Dex), Con, then Cha']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'A hard-to-kill melee striker. Challenge adds your level to damage against one foe, and resolve keeps you fighting '
                     'through conditions, failed saves and wounds that would drop anyone else.'],
        ['**Chassis**', 'd10, full BAB, good Fortitude only. Simple and martial weapons plus the katana, naginata and wakizashi; all armor '
                        'and shields (not tower shields). 4 + Int skills: Ride, Intimidate, Diplomacy, Sense Motive and Bluff are class skills.'],
        ['**Key abilities**', 'Strength for melee (Dexterity for the warrior poet or an archer). Constitution for hit points. Charisma for '
                              'Intimidate and a few order and archetype abilities: 12 to 14 is enough for most.'],
        ['**Strengths**', 'Challenge (+level damage against one foe), resolve (rerolls on Fort and Will, condition removal, staying up below '
                          '0 hit points), weapon expertise (the fighter\'s weapon feats for one weapon), three bonus combat feats, honorable '
                          'stand at 11th and last stand at 20th.'],
        ['**Weaknesses**', 'Weak Reflex and Will (resolve helps Will). Few challenges a day early on. Challenge damage is melee only, so an '
                           'archer samurai loses it. No spells and no self-healing.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a samurai does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Melee striker | A katana or naginata with Weapon Specialization from 4th, challenge damage and the critical line. | ref=no
4 | Tank | Resolve, the warrior order\'s DR against your target and honorable stand keep you up; the [[Yojimbo]] protects an ally. | ref=no
4 | Duelist | The [[Sword Saint]]\'s iaijutsu strike and the [[Warrior Poet]]\'s Spring Attack line. | ref=no
3 | Mounted warrior | A horse at full level and mounted archer at 4th, but no cavalier\'s charge or mighty charge. | ref=no
3 | Archer | Weapon expertise works with the longbow, but challenge damage doesn\'t apply to ranged attacks. | ref=no
3 | Face | Diplomacy, Intimidate, Sense Motive and Bluff are class skills. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Before the fight', 'Sheathe your blade if you are a sword saint; otherwise draw it free with weapon expertise.'],
        ['Round 1', 'Challenge the biggest threat (a swift action) and attack it. From 11th, declare an honorable stand (a swift action) '
                    'against a foe you mean to beat.'],
        ['Round 2+', 'Full attack the challenged foe. Spend resolve to reroll a Fort or Will save, or to shake off shaken, sickened or worse.'],
        ['After the fight', 'Defeating your challenge target gives back a use of resolve. You can\'t heal yourself: potions or the party\'s healer.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength first; then Constitution and a little Charisma', key='abilities')
    c.bottom('Strength (or Dexterity for a warrior poet or an archer), then Constitution. Charisma 12 to 14 for Intimidate and the '
             'archetype abilities that scale with it. Intelligence 10 keeps four skills a level; 13 opens Combat Expertise for a trip build.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength**', 'Attack and damage, and Power Attack.'],
        ['4', '**Constitution**', 'Hit points and Fortitude; resolve keeps you up longer when you have more.'],
        ['3', '**Charisma**', 'Intimidate and Diplomacy; the sword saint\'s terrifying iaijutsu and the warrior poet\'s AC scale with it.'],
        ['2', '**Dexterity**', 'AC in light armor, Reflex and Ride. Key for the warrior poet and an archer.'],
        ['2', '**Intelligence**', 'Four skills a level is good; 13 for Combat Expertise.'],
        ['1', '**Wisdom**', 'Weak Will save, though resolve rerolls it. Sense Motive.'],
    ], [0.08, 0.30, 0.62], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Two-handed blade', '17', '12', '14', '10', '10', '14', 'Str 19 after a +2 race. Raise Str at every increase.'],
        ['Archer', '14', '17', '14', '12', '10', '10', 'Dex 19 after a +2 race, for Improved Precise Shot; Int 12 for skills.'],
        ['Warrior poet', '10', '17', '13', '11', '8', '16', 'Dex 19 after a +2 race; Cha for dancer\'s grace AC.'],
        ['Trip (Int 13)', '17', '13', '14', '13', '8', '13', 'Combat Expertise and Improved Trip.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p(f'The samurai\'s reference text lists only one favored class option (the kitsune\'s), so ratings weigh ability scores. At the Gambit you '
        f'may take any race\'s favored class bonus (R0002); hit points are the usual pick. Races printed only in bestiaries, regional books or '
        f'campaign guides are Ask Your GM #{ask["races"]}.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat and a flexible +2. |abilities=+2 any
4 | Half-Orc | A flexible +2. | abilities=+2 any
4 | Half-Elf | A flexible +2. | abilities=+2 any
4 | Dwarf | Con and Wis: hit points and the weak Will save. Slow, but steady. | abilities=+2 Con, +2 Wis, –2 Cha
4 | Orc | +4 Str for the biggest blade. Weak Will and Cha. | abilities=+4 Str, –2 Int, –2 Wis, –2 Cha
3 | Hobgoblin | Dex and Con with no penalty: a tough archer. | abilities=+2 Dex, +2 Con
3 | Nagaji | Str and Cha. | abilities=+2 Str, +2 Cha, –2 Int
3 | Kitsune | Dex and Cha: a warrior poet. Favored class: 1/6 of a Magical Tail feat. Weak Str. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Tengu | Dex and Wis; a swordtrained race. | abilities=+2 Dex, +2 Wis, –2 Con
3 | Aasimar | Wis and Cha. | abilities=+2 Wis, +2 Cha
2 | Elf | Dex and Int, for a warrior poet or archer. Weak Con. | abilities=+2 Dex, +2 Int, –2 Con
2 | Halfling | Dex and Cha, Small: a pony or wolf mount. Weak Str. | abilities=+2 Dex, +2 Cha, –2 Str
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. Challenge before the foe acts. |
3 | Armor Expert | –1 armor check penalty. |
3 | Deft Dodger | +1 Reflex, a weak save. |
3 | Indomitable Faith | +1 Will, a weak save. |
3 | Anatomist | +1 to confirm critical hits, on top of weapon expertise\'s +2. |
2 | Killer | Extra damage equal to your weapon\'s critical multiplier on a confirmed critical hit. |
2 | Bully | +1 Intimidate. |
2 | Heirloom Weapon | Your family blade: a small bonus with it. |
''')
    c.p('Two traits at 1st level, from different categories: Reactionary, Armor Expert, Deft Dodger, Anatomist and Killer are Combat; '
        'Indomitable Faith is Faith; Bully is Social.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd10 · full BAB · good Fort · 4 + Int skills · no spells', key='class-features')
    c.bottom('Three things make a samurai: challenge (your level to damage against one foe), resolve (rerolls, condition removal and staying '
             'up) and weapon expertise (Weapon Specialization and its line with one weapon). Defeating your challenge target refills resolve, '
             'so challenge the foe you can beat.')
    c.rated('feature', f'''
5 | Challenge | A swift action: your melee attacks deal extra damage equal to your level against one foe, plus your order\'s challenge effect; –2 AC against everyone else. Once a day, +1 at 4th and every 3 levels (7 at 19th). Melee only. | lvl=1; db=Samurai
5 | Resolve | Once a day, +1 per two levels after 1st; defeating your challenge target gives one back. Spend it to remove fatigued, shaken or sickened (worse conditions from 8th), to roll a Fort or Will save twice (an immediate action), or to stay conscious and stable below 0 hit points. | lvl=1; db=Samurai; ask={ask["defeat"]}
5 | Weapon expertise | At 3rd, pick the katana, longbow, naginata or wakizashi: draw it as a free action, +2 to confirm criticals, and samurai levels count as fighter levels for feats that select it (Weapon Specialization at 4th). | lvl=3; db=Samurai
5 | Order | Your cause: a challenge bonus, two class skills and abilities at 2nd, 8th and 15th. See [[ch:orders]]. | lvl=1; db=Samurai; ask={ask["edicts"]}
4 | Honorable stand | At 11th (twice a day from 16th), a swift action: immune to fear, you don\'t fall unconscious below 0 hit points, and resolve rerolls any save. Retreat from the foe and you lose challenge for 24 hours. | lvl=11; db=Samurai
4 | Bonus feat | A combat feat at 6th, 12th and 18th. | lvl=6; db=Samurai
4 | Greater resolve | At 9th, spend resolve to turn a confirmed critical hit on you into a normal hit. | lvl=9; db=Samurai
4 | Demanding challenge | At 12th, your challenge target takes –2 AC against everyone else while it is in your reach. | lvl=12; db=Samurai
4 | True resolve | At 17th, spend all your remaining resolve (two or more) to survive a killing blow, stable at –1 hit points. | lvl=17; db=Samurai
4 | Mount | A horse or camel (pony or wolf for a Small samurai; boar or dog from 4th) that works as a druid\'s animal companion at your full level: combat trained, no armor check penalty on Ride. No share spells. | lvl=1; db=Samurai; ask={ask["indoors"]}
3 | Banner | At 5th, allies within 60 ft. who can see your banner get +2 morale on saves against fear and +1 morale on charge attacks; +1 at 10th and every 5 levels. | lvl=5; db=Samurai
3 | Greater banner | At 14th, +2 morale on saves against charm and compulsion; once a day per ally, a standard action gives allies within 60 ft. a new save against one effect. | lvl=14; db=Samurai
3 | Mounted archer | At 4th, only –2 on ranged attacks while your mount double moves (–4 running). | lvl=4; db=Samurai
3 | Weapon and armor proficiency | Simple and martial weapons, the katana, naginata and wakizashi; all armor and shields except tower shields. The katana is exotic for most classes. | lvl=1; db=Samurai
''')
    c.callout('tip', 'The samurai is not a cavalier',
              'A samurai has no tactician, no teamwork feats, no cavalier\'s charge, mighty charge or supreme charge, and no expert trainer. '
              'In their place come resolve, weapon expertise, honorable stand and last stand. The mount is the same, but nothing in the class '
              'rewards charging from it, so most samurai paths here fight on foot.')
    c.h('Level table (samurai 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Samurai', casting=False))
    c.p('Source: the samurai class table in the reference files.', 'small')
    c.h('The mount')
    c.p('The samurai\'s mount list is short. Mounts are animal companions, so the companion archetypes in the Cavalier tome apply.', 'small')
    c.rated('mount', '''
5 | Horse | Large, 50 ft., +4 natural armor, bite and two hooves; combat trained. The Medium samurai\'s mount. |
4 | Camel | Large, 50 ft., Str 18 and a sickening spit. Desert campaigns. |
4 | Wolf | Medium, 50 ft., a bite that trips; Large at 7th-level advancement. The best Small mount. |
3 | Pony | Medium, 40 ft. The plain Small mount. |
3 | Boar | Small, Medium at 4th-level advancement, +6 natural armor and ferocity. A Small mount from 4th. |
3 | Dog | Small, Medium at 4th-level advancement, 40 ft. A Small mount from 4th. |
''', title='Mounts on the samurai list')
    c.h('Capstones')
    c.p('A samurai\'s capstone is last stand: once a day with a challenge, weapons deal minimum damage to you (except on a critical hit), you '
        'stay conscious and unstaggered below 0 hit points, and only your challenge target\'s weapons can kill you. It ends if you attack '
        'anyone else. Chronicle of Legends lets you take one of the capstones below in its place. A character who traded the capstone away '
        'through an archetype can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Last stand | The samurai\'s own capstone: near-immortal against weapons while you fight your challenge target. Spells and other damage still hurt. | lvl=20; ref=no
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. | lvl=20; db=Samurai; src=Chronicle of Legends
4 | Indomitable Spirit | Your banner reaches 90 ft. farther, its bonuses rise by 2, and waving it is a move action. For a banner-carrying samurai. | lvl=20; db=Samurai; src=Chronicle of Legends
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Samurai; src=Chronicle of Legends
3 | With This Sword | Your blade becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Samurai; src=Chronicle of Legends
3 | Great Beast | +4 Str, Dex, Con and Wis for your mount. | lvl=20; db=Samurai; src=Chronicle of Legends
3 | The Boss | Leadership with ten times the followers. | lvl=20; db=Samurai; src=Chronicle of Legends; ask={ask["leadership"]}
''')
