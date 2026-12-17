"""Fighter tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Race scores are from the race records in builder-ref; favored class bonuses and class features are from
Reference files/classes/fighter-class.md.
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A fighter is the class with the most feats in the game: a combat feat at 1st and every even level on top of the normal ones, so 21 '
        'feats by 20th level for a human. Weapon training adds to attack, damage and CMB with your chosen weapons, and armor training lets you '
        'move at full speed in heavy armor with a Dexterity bonus that keeps up. This tome is meant to be the one book you need to build any '
        'fighter: every class feature, weapon groups and all 35 advanced weapon and armor training options, all 67 archetypes, feats by fighting '
        'style with fighter-only feats marked, feat plans to 20th, and twelve Build Paths, from the two-handed bruiser and the archer to a '
        'mounted lancer, an Int lore warden and a mutagen-fuelled brute.',
        'is the earliest fighter level at which a single-classed fighter can take the option. A fighter gets a feat at every level (bonus feats '
        'at 1st and even levels, normal feats at odd levels), so Lvl is set by the prerequisites, not by when a slot opens.')


def glance(g):
    c = g.chapter('The Fighter at a Glance', 'Who should play one, how a fighter wins fights, and which style to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d10', 'Full', 'Fort', '2 + Int', 'None', 'Str or Dex']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Damage and defense. The fighter hits harder and more reliably than anyone at low levels, and with the right feats '
                     'controls the space around him: trips, reach and attacks of opportunity.'],
        ['**Chassis**', 'd10 Hit Die, full BAB, good Fortitude, 2 + Int skills. Proficient with all simple and martial weapons, all armor and '
                        'all shields, tower shields included.'],
        ['**Key abilities**', 'Strength for most styles, Dexterity for archers and finesse fighters. Constitution always. Intelligence 13 '
                              'opens Combat Expertise and the trip and disarm feats; Wisdom shores up your weak Will save.'],
        ['**Strengths**', 'Twice the feats of other martials, so a full style and its support feats by 6th. Weapon training adds to attack, '
                          'damage and CMB. Armor training gives full speed in heavy armor. Fighter-only feats ([[Weapon Specialization]], '
                          '[[Advanced Weapon Training]]) and very flexible archetypes.'],
        ['**Weaknesses**', 'Poor Will and Reflex saves, few skills and few out-of-combat tools. Bravery only helps against fear. No mobility or '
                           'flight without gear, so magic items matter more for you than for anyone else.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a fighter does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Two-handed damage | [[Power Attack]] and [[Furious Focus]] with a greatsword, glaive or earth breaker, and weapon training on top. The simplest strong fighter, and the first plan in [[ch:feats]]. | ref=no
5 | Archer | [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]] and [[Manyshot]] with a composite longbow. Full attacks from range every round; the fighter's extra feats cover the whole chain early. | ref=no
4 | Reach control | A polearm, [[Combat Reflexes]] and trip feats: foes provoke as they close and fall prone. Lore Warden and Polearm Master do it best. | ref=no
4 | Combat maneuvers | Trip, disarm, bull rush or dirty trick with the improved and greater feats. Weapon training adds to your CMB with that weapon group. | ref=no
4 | Mounted lancer | A lance doubles damage on a mounted charge, tripled with [[Spirited Charge]]. Huge damage where a horse can go; useless where it can't. | ref=no
3 | Defender | Sword and board, [[Shield Focus]], a tower shield or [[Bodyguard]]: hard to hit and protects allies. Deals less damage. | ref=no
3 | Two-weapon fighter | More attacks, but a feat chain that needs Dex 15 to 19 and a full attack to work. A fighter pays the feat cost better than anyone. | ref=no
3 | Dex duelist | Dex to damage needs [[Fencing Grace]] or [[Slashing Grace]]; the fighter's own [[Trained Grace]] and Fighter's Finesse options help. | ref=no
1 | Skill monkey or face | 2 + Int skills. A lore warden or tactician gets 4 + Int; otherwise leave skills to the party. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Before the fight', 'Ready the right weapon: a bow for an open field, a reach weapon for a corridor, a backup cold iron or silver '
                             'weapon for DR. You have the feats to be good with two or three weapon groups.'],
        ['Round 1', 'Archers full attack. Melee fighters close in; a reach fighter steps to where foes must come to him and lets them provoke.'],
        ['Round 2+', 'Full attack every round you can: your damage is in the iterative attacks. Trip or disarm the foe your allies need down.'],
        ['After the fight', 'Your Will save is your weak spot: keep a [[Cloak of Resistance]] and Iron Will in mind before a caster fight.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength or Dexterity first; Constitution next; Int 13 for maneuvers', key='abilities')
    c.bottom('Pick Strength (melee) or Dexterity (archer or finesse) and start it at 17 or 18 after race. Constitution 14 or more. Int 13 is worth '
             'it for a trip or disarm fighter, and Wis 10 to 12 helps your weak Will save. Charisma can be 7 unless you intimidate.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength**', 'Melee attack and damage (1-1/2 times with two hands), bow damage with a composite bow, and carrying capacity '
                              'for heavy armor.'],
        ['4', '**Constitution**', 'Hit points and Fortitude. A front-liner wants 14 or more.'],
        ['4', '**Dexterity**', 'The archer\'s main score and a finesse fighter\'s. For a heavy-armor melee fighter only up to the armor\'s max Dex '
                               '(13 to 14 is plenty), and Dex 13 or 15 for Dodge and Two-Weapon Fighting.'],
        ['2', '**Wisdom**', 'Will, your weak save, and Perception. Most fighters take 10 to 12.'],
        ['2', '**Intelligence**', '2 + Int skills. Int 13 is a prerequisite for Combat Expertise and the trip and disarm feats; a lore warden '
                                  'wants more.'],
        ['1', '**Charisma**', 'Only for an Intimidate build (but see [[Intimidating Prowess]], which adds Str).'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Two-handed (20-point buy)', '17', '13', '14', '10', '13', '7', 'Str 19 after a human\'s or half-orc\'s +2.'],
        ['Two-handed (25-point buy)', '18', '13', '14', '10', '12', '8', 'Str 20 after race.'],
        ['Two-handed (15-point buy)', '17', '13', '13', '10', '10', '7', 'Raise Str at every increase.'],
        ['Archer (20-point buy)', '14', '17', '14', '10', '11', '7', 'Dex 19 after +2: Manyshot at 6th needs Dex 17.'],
        ['Maneuver (20-point buy)', '17', '13', '14', '13', '10', '7', 'Int 13 for Combat Expertise; Str 19 after race.'],
        ['Lore warden (25-point buy)', '17', '14', '14', '14', '11', '7', 'Two-handed trip with Int for skills and Combat Expertise.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the fighter entries in the reference files. A race with no fighter entry takes +1 hit point or '
        '+1 skill rank a level.', 'small')
    c.rated('race', f'''
5 | Human | A bonus feat at 1st, so two style feats from the start; [[Martial Versatility]] and [[Martial Mastery]] are human-only. Favored class: +1 CMD against two maneuvers you choose. | abilities=+2 any
5 | Half-Orc | A flexible +2, darkvision, orc ferocity and proficiency with falchion and greataxe. Favored class: +2 on rolls to stabilize, or 1/2 DR/— against nonlethal damage. | abilities=+2 any
4 | Half-Elf | A flexible +2, Skill Focus at 1st, low-light vision. Favored class: +1 CMD against disarm and overrun. | abilities=+2 any
4 | Dwarf | Con and Wis, darkvision, stability, and speed never reduced by armor or load. Slow (20 ft.). Favored class: +1 CMD against bull rush and trip. | abilities=+2 Con, +2 Wis, –2 Cha
4 | Hobgoblin | Dex and Con with no penalty, darkvision, +4 Stealth. Favored class: +1/2 on critical confirmations with one weapon (max +4; doesn't stack with Critical Focus). | abilities=+2 Dex, +2 Con
4 | Orc | +4 Str, the most of any common race; light sensitivity. Favored class: +2 Con for the negative hit points you can survive. | abilities=+4 Str, –2 Int, –2 Wis, –2 Cha
4 | Oread | Str and Wis, darkvision, acid resistance. Slow (20 ft.). Favored class: +1 CMD against bull rush and drag. | abilities=+2 Str, +2 Wis, –2 Cha
4 | Aasimar | Wis and Cha, darkvision, energy resistances. A Will-save fighter. No fighter favored class entry. | abilities=+2 Wis, +2 Cha
3 | Kasatha | Dex and Wis with no penalty, four arms. An archer or a two-weapon fighter. | abilities=+2 Dex, +2 Wis
3 | Nagaji | Str and Cha, natural armor, +2 against mind effects and poison. Favored class: +1 CMD against grapple and trip. | abilities=+2 Str, +2 Cha, –2 Int
3 | Suli | Str and Cha, low-light vision, energy resistances. | abilities=+2 Str, +2 Cha, –2 Int
3 | Aphorite | Str and Int: a natural lore warden. Favored class: +1 CMD against disarm and trip. | abilities=+2 Str, +2 Int, –2 Dex
3 | Elf | Dex and Int: an archer with longbow proficiency. Con penalty. Favored class: +1 CMD against disarm and sunder. | abilities=+2 Dex, +2 Int, –2 Con
3 | Duergar | Con and Wis, darkvision; Cha –4 and light sensitivity. Favored class: +1 CMD against bull rush and trip. | abilities=+2 Con, +2 Wis, –4 Cha
3 | Kuru | Dex and Con. | abilities=+2 Dex, +2 Con, –2 Int
2 | Orang-Pendak | Str and Wis, but Small: smaller weapons and damage dice. | abilities=+2 Str, +2 Wis, –2 Int
3 | Fetchling | Dex and Cha, darkvision. Favored class: +1/2 on critical confirmations with one slashing weapon (max +4). | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Kobold | Small Dex archer or flanker. Favored class: +1/2 damage against foes you flank or that are denied Dex, the best damage bonus. | abilities=+2 Dex, –4 Str, –2 Con
2 | Tengu | Dex and Wis, swordtrained (proficient with sword-like weapons). Favored class: +1 CMD against grapple and trip. | abilities=+2 Dex, +2 Wis, –2 Con
2 | Halfling | Small Dex fighter with a Str penalty. Favored class: +1 CMD against trip and grapple. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Gnome | Con and Cha; Str penalty. Favored class: +1 CMD against dirty trick and steal. | abilities=+2 Con, +2 Cha, –2 Str
2 | Kitsune | Dex and Cha; Str penalty. Favored class: +1/3 damage against foes you flank or that are denied Dex. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Drow | Dex and Cha, spell resistance. Favored class: +1/3 CMB on disarm or reposition (max +4). | abilities=+2 Dex, +2 Cha, –2 Con
1 | Trox | +6 Str and Large size (reach, bigger weapons), far above other races in power. Many tables ban it. | abilities=+6 Str, –2 Int, –2 Wis, –2 Cha; ask={ask["races"]}
''', extra='abilities')
    c.p(f'Races printed only in Adventure Paths, regional books or bestiaries (kuru, orang-pendak, trox and others) are Ask Your GM #{ask["races"]}.',
        'small')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. |
4 | Indomitable Faith | +1 Will, your weak save. |
3 | Armor Expert | –1 armor check penalty. One more step of the same relief armor training gives. |
3 | Anatomist | +1 to confirm critical hits. Good with a high-crit weapon. |
3 | Killer | Extra damage equal to your weapon's critical multiplier on a confirmed critical hit. Best with a x3 or x4 weapon. |
3 | Heirloom Weapon | A family weapon: proficiency with it, or +1 on attacks of opportunity with it, among other listed choices. A reach or AoO fighter's pick. |
3 | Deft Dodger | +1 Reflex. |
2 | Dirty Fighter | +1 damage when you flank. |
2 | Bully | +1 Intimidate and it is a class skill (it already is for a fighter, so take it only for the bonus). |
2 | Courageous | +2 on saves against fear; stacks with bravery. |
2 | Resilient | +1 Fortitude, your good save. |
2 | Militia Veteran | +1 and a class skill: Profession (soldier), Ride or Survival. A mounted fighter\'s pick for Ride. |
2 | Fate's Favored | Luck bonuses are 1 higher. Good with a luck item or a party bard. |
''')
    c.p('Two traits at 1st level, from different categories.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd10 · full BAB · good Fort · 2 + Int skills · a bonus feat at 1st and every even level',
                  key='class-features')
    c.bottom('The bonus feats are the class: eleven extra combat feats by 20th. Weapon training (5th) adds +1 to attack, damage and CMB with '
             'one weapon group and rises every 4 levels; armor training (3rd) lets you move at full speed in armor and use more of your Dex. '
             'Bravery only works against fear, so most archetypes trade it away.')
    c.rated('feature', '''
5 | Bonus feats | A combat feat at 1st and every even level, on top of your normal feats. Fighter-only feats such as [[Weapon Specialization]] and [[Advanced Weapon Training]] need fighter levels. From 4th, and every 4 levels, retrain one fighter bonus feat. | lvl=1; db=Fighter
5 | Weapon training | 5th: +1 attack and damage with one weapon group, and to CMB with those weapons and CMD against disarm and sunder. A new group at 9th, 13th and 17th; each time, every earlier group's bonus rises by +1. See [[ch:training]]. | lvl=5; db=Fighter
4 | Armor training | 3rd: armor check penalty –1 and max Dex +1, again at 7th, 11th and 15th. Normal speed in medium armor, and in heavy armor from 7th. | lvl=3; db=Fighter
4 | Weapon mastery | 20th: with one weapon, critical threats auto-confirm, the critical multiplier rises by 1, and you can't be disarmed. | lvl=20; db=Fighter
3 | Armor mastery | 19th: DR 5/— in armor or with a shield. | lvl=19; db=Fighter
2 | Bravery | 2nd: +1 on Will saves against fear, +1 more every 4 levels. Most archetypes trade it away, and you won't miss it. | lvl=2; db=Fighter
''')
    c.callout('tip', 'Retraining your bonus feats',
              'At 4th, 8th, 12th, 16th and 20th you can swap one fighter bonus feat for another combat feat. Official FAQ: this works only on '
              'fighter bonus feats (not on armor proficiencies, and not on your normal feats), and the new feat may be one you didn\'t qualify '
              'for back then, as long as nothing depends on the old one. Mark your bonus feats on your sheet. Use it to drop early crutches '
              '(Cleave, Dodge) for late feats.')
    c.h('Level table (fighter 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Fighter', casting=False))
    c.p('Source: the fighter class table in the reference files.', 'small')
    c.h('Capstones')
    c.p('Chronicle of Legends lets a 20th-level character take an alternate capstone in place of weapon mastery. A character who traded the '
        'capstone away through an archetype can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +4 Str and +4 Con is more to hit, damage and hit points on every attack. | lvl=20; src=Chronicle of Legends; db=Fighter
4 | Weapon mastery (default) | Auto-confirmed criticals with a higher multiplier. Strong with a x3 weapon and a high-threat build. | lvl=20; db=Fighter
4 | Old Dog, New Tricks | Four more combat feats. For a fighter, that is more of what the class already does well. | lvl=20; src=Chronicle of Legends; db=Fighter
4 | Veteran of Endless War | +2 to weapon training and armor training bonuses. | lvl=20; src=Chronicle of Legends; db=Fighter
4 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; src=Chronicle of Legends; db=Fighter
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; src=Chronicle of Legends; db=Fighter
2 | The Boss | Leadership with ten times the followers, as head of an organization. | lvl=20; src=Chronicle of Legends; db=Fighter; ask={ask["leadership"]}
''')
