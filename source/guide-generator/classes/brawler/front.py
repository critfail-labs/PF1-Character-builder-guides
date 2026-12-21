"""Brawler tome: how to use, at a glance, abilities/races/traits, class features and capstones."""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A brawler is a full-BAB unarmed fighter who can borrow almost any combat feat for a minute at a time. This tome is meant to be the one book '
        'you need to build any brawler: every class feature and capstone, every combat maneuver and all 19 archetypes are rated, the feats a brawler '
        'cares about are rated by role, and the Build Paths chapter shows how to put the pieces together for twelve different kinds of brawler, '
        'from the Jabbing and Pummeling striker to a pinning caster-killer, a shield thrower and a mutagen-fuelled mauler.',
        'is the earliest brawler level at which a single-classed brawler can take the option. For feats it counts the brawler\'s martial training '
        '(brawler levels count as fighter and monk levels) and full BAB.')


def glance(g):
    c = g.chapter('The Brawler at a Glance', 'Who should play one, and how a brawler wins fights', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Unarmed damage', 'Key ability'],
            [['d10', 'Full', 'Fort, Ref', '4 + Int', '1d6 to 2d10 (Medium)', 'Strength']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Melee striker and maneuver specialist. A brawler full-attacks with a flurry of unarmed strikes, and changes its feats '
                     'mid-fight with martial flexibility: a grappler against a caster, a tripper against a brute, a defender against archers.'],
        ['**Chassis**', 'd10 Hit Die, full BAB, good Fortitude and Reflex, 4 + Int skills. Simple weapons, handaxe, short sword and the close weapon '
                        'group; light armor and shields (not tower shields). Bonus combat feats at 2nd and every 3 levels.'],
        ['**Key ability**', 'Strength: attack, full Strength on every unarmed hit and every flurry attack, and CMB. Constitution next for hit points; '
                            'Dexterity 13 opens Dodge, Improved Grapple and Deflect Arrows. Brawler\'s cunning covers Int 13 for combat feats.'],
        ['**Strengths**', 'Five or more attacks a round from 12th with no weapon to lose; martial flexibility solves problems no other martial can; '
                          'knockout ends a fight against a weak Fortitude save; good Fort and Ref.'],
        ['**Weaknesses**', 'Weak Will save. Needs full attacks: a brawler who has to move every round loses most of its damage until '
                           '[[Pummeling Charge]]. Damage reduction hurts many small hits, until [[Pummeling Style]] or brawler\'s strike.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a brawler does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Flurry striker (Jabbing and Pummeling) | [[Jabbing Master]] for damage on full attacks, [[Pummeling Charge]] to full attack after a charge. The sample build. | ref=no
4 | Grappler and caster-killer | [[Improved Grapple]], [[Greater Grapple]], [[Kraken Style]] and [[Chokehold]]; brawling armor adds +2. Shuts down casters and single brutes. | ref=no
4 | Tripper and battlefield controller | [[Improved Trip]], [[Greater Trip]], [[Combat Reflexes]] and [[Vicious Stomp]]. Large size and reach make it brutal. | ref=no
4 | Mutagen mauler | The Mutagenic Mauler trades martial flexibility for an alchemist mutagen: +4 Strength and natural armor every fight. Simple and strong. | ref=no
3 | Flanking sneak-attacker | The Snakebite Striker adds sneak attack to every flurry hit. Needs a flanking partner; loses flexibility. | ref=no
3 | Party leader | The Exemplar trades the big unarmed dice for inspire courage and teamwork feats handed to the party. | ref=no
3 | Shield thrower | The Shield Champion throws its shield as a flurry weapon and gets it back. A ranged option for the class. | ref=no
2 | Dexterity brawler | Brawler\'s flurry adds full Strength to damage, so Dexterity adds nothing to it. Only for a race that can\'t raise Strength. | ref=no
''')
    c.h('A typical combat round')
    c.table(['When', 'What to do'], [
        ['Before the fight', 'Pick a style with martial flexibility (it lasts 1 minute). Drink a mutagen if you are a Mutagenic Mauler.'],
        ['Round 1', 'Close the distance. From 12th BAB, charge with [[Pummeling Charge]] for a full flurry at the end. Before that, move and attack, or let the foe come to you.'],
        ['Round 2+', 'Full flurry. Replace attacks with trips or disarms when that helps the party more than damage. Use knockout on the first attack against a weak Fortitude save.'],
        ['When the fight changes', 'Martial flexibility as a swift action (6th), a free action (10th) or an immediate action (12th): [[Improved Grapple]] for a caster, [[Deflect Arrows]] for archers, [[Blind-Fight]] in darkness.'],
        ['Defence', 'Stay in light armor or none so the AC bonus applies. Flex [[Crane Style]] and [[Crane Wing]] against one big melee hitter.'],
        ['After the fight', 'Count your martial flexibility uses: 3 + half your level a day. Barroom Brawler and Extra Martial Flexibility add more.'],
    ], [0.18, 0.82], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength first; then Constitution and Dexterity 13', key='abilities')
    c.bottom('Strength sets attack, damage on every flurry hit and your CMB. Constitution keeps you alive in melee all day. Dexterity 13 is the gate for '
             'Dodge, Improved Grapple and Deflect Arrows; more only helps AC. Wisdom feeds Will, Stunning Fist and the Kraken and Snake styles. '
             'Brawler\'s cunning treats Int as 13 for combat feats, so Int and Cha are dump stats.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength**', 'Attack, full Strength on every unarmed hit and flurry attack, CMB for every maneuver. Start at 18 after race if you can.'],
        ['4', '**Constitution**', 'Hit points and Fortitude. You are in melee all day.'],
        ['3', '**Dexterity**', '13 opens Dodge, Improved Grapple, Deflect Arrows and the Jabbing chain. More only helps AC, Reflex and initiative.'],
        ['3', '**Wisdom**', 'Will (your weak save), Perception, Sense Motive, the [[Stunning Fist]] DC. [[Kraken Style]] and [[Snake Style]] use it.'],
        ['1', '**Intelligence**', 'Brawler\'s cunning counts it as 13 for combat feats. Only 4 + Int skills; 8 to 10 is fine.'],
        ['1', '**Charisma**', 'Intimidate only. Dump it, unless you are an Exemplar (inspiring prowess rounds) or a Battle Dancer.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Striker (25-point buy)', '18', '14', '14', '8', '12', '8', 'The sample build\'s array (before its custom race).'],
        ['Striker (20-point buy)', '17', '13', '14', '8', '13', '8', 'Str 17 + 2 racial = 19; first level-up makes it 20.'],
        ['Striker (15-point buy)', '16', '13', '14', '8', '11', '8', 'Take [[Iron Will]] early.'],
        ['Grappler (25-point buy)', '17', '14', '14', '9', '14', '8', 'Wis for Kraken Style damage and Will.'],
        ['Tripper (25-point buy)', '18', '13', '14', '10', '12', '8', 'Brawler\'s cunning covers Combat Expertise.'],
        ['Exemplar (25-point buy)', '17', '13', '14', '9', '10', '14', 'Cha for inspiring prowess rounds.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the brawler entries in the reference files. Races with no brawler entry there take +1 hit point or +1 skill rank per level.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat at 1st, so a style chain starts a level early. +2 to Strength. Favored class: +1 CMD against two combat maneuvers of your choice. | abilities=+2 any
4 | Half-Orc | +2 to any score, darkvision. Sacred Tattoo (replaces orc ferocity) gives +1 luck on all saves. Favored class: +1/4 level for unarmed strike damage. | abilities=+2 any
4 | Orc | The biggest Strength bonus. The Wisdom penalty hurts Will and Snake Style, and light sensitivity hurts in daylight. No brawler favored class entry. | abilities=+4 Str, –2 Int, –2 Wis, –2 Cha
3 | Half-Elf | +2 to any score and elven immunities. Favored class: +1 CMD against trip and overrun. | abilities=+2 any
3 | Oread | Strength and Wisdom together: good for Stunning Fist and Kraken Style. Speed 20 ft. hurts. No brawler favored class entry. | abilities=+2 Str, +2 Wis, –2 Cha
3 | Dwarf | Tough and wise, with stability against bull rush and trip. No Strength. Favored class: unarmed strikes lower the hardness of stone and metal objects. | abilities=+2 Con, +2 Wis, –2 Cha
3 | Hobgoblin | Dex and Con: sturdy, and Dex 13 comes free. No brawler favored class entry. | abilities=+2 Dex, +2 Con
3 | Strix | Wings, and the same unarmed damage favored class bonus as the half-orc. | abilities=+2 Dex, –2 Cha
3 | Vanara | Dex and Wis, a climb speed and a prehensile tail. Favored class: 1/5 of a Fleet feat. | abilities=+2 Dex, +2 Wis, –2 Cha
2 | Gnome | Small and –2 Str. Favored class: +1/4 martial flexibility use a day. | abilities=+2 Con, +2 Cha, –2 Str
2 | Kitsune | The kitsune bite can\'t join a brawler\'s flurry. Favored class: +1/4 martial flexibility use, or 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Elf | –2 Con. Favored class: +1 ft. of speed (counts only every 5). | abilities=+2 Dex, +2 Int, –2 Con
1 | Halfling | Small and –2 Str. Favored class: +1 CMD against grapple and overrun. | abilities=+2 Dex, +2 Cha, –2 Str
1 | Tengu | –2 Con; its beak can\'t join the flurry. Favored class: insight bonus on beak attacks. | abilities=+2 Dex, +2 Wis, –2 Con
''', extra='abilities')
    c.callout('tip', 'Custom races (25 RP)',
              'The sample builds use a Large 25 RP custom race with Reach at the monstrous power level, as the level-12 standard allows. Large size '
              'raises the unarmed dice (3d6 at 12th instead of 2d6) and gives +1 CMB and 10-ft. reach. Confirm custom races at any other table '
              '(Ask your GM #1 lists the points to agree).')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. Acting first lets you reach the caster before it casts. |
4 | Indomitable Faith | +1 Will, your weak save. |
3 | Dirty Fighter | +1 damage on each hit against a foe you flank: up to +5 a flurry. |
2 | Deft Dodger | +1 Reflex. |
2 | Fate's Favored | +1 to any luck bonus. Better with a half-orc\'s Sacred Tattoo. |
2 | Surprise Weapon | +2 on attack rolls with improvised weapons. For the Hinyasi only. |
''')
    c.p('Two traits at 1st level, from different categories: Reactionary, Dirty Fighter and Deft Dodger are all combat traits, so pair one with Indomitable Faith (faith).', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd10 · full BAB · good Fort and Ref · 4 + Int skills', key='class-features')
    c.bottom('Unarmed strike, brawler\'s flurry, martial flexibility and the bonus combat feats are the class. Knockout is the best of the rest. '
             'Archetypes mostly trade martial flexibility or maneuver training; check the cost in [[ch:archetypes]].')
    c.rated('feature', '''
5 | Unarmed strike | Improved Unarmed Strike free at 1st; strike with hands full; full Str on every unarmed hit. Damage 1d6 rising to 2d10 (Large 1d8 to 4d8). Counts as both a manufactured and a natural weapon for spells and effects. | lvl=1; db=Brawler
5 | Brawler's flurry | A full attack with Two-Weapon Fighting (Improved at 8th, Greater at 15th) using unarmed strikes, close weapons or monk weapons, one weapon or several. Full Str on every attack. Trip, disarm or sunder can replace attacks. No natural weapons. | lvl=2; db=Brawler
5 | Martial flexibility | A move action gives you a combat feat you lack for 1 minute, 3 + 1/2 level times a day. Two feats at 6th, three at 10th; faster actions at 6th, 10th and 12th; any number at 20th. See [[ch:flexibility]]. | lvl=1; db=Brawler
5 | Bonus combat feats | At 2nd and every 3 levels: feats that improve your defences or melee attacks. From 5th you can swap one old bonus feat for a new one each time you gain one. Where the style chains go. | lvl=2; db=Brawler
4 | Martial training | Brawler levels count as fighter and monk levels for feats, and you count as a fighter and a monk for feats and items that care (Stunning Fist, monk\'s robe). Opens Weapon Specialization and the monk-level style feats. | lvl=1; db=Brawler
4 | Knockout | Declare before the roll; on a damaging hit, Fort DC 10 + 1/2 level + Str or Dex modifier or unconscious for 1d6 rounds. 1/day, 2/day at 10th, 3/day at 16th. Immune: creatures immune to crits or nonlethal damage. | lvl=4; db=Brawler
3 | Brawler's cunning | Int counts as 13 for combat feat prerequisites: Combat Expertise and the trip, disarm and dirty trick chains with Int 8. | lvl=1; db=Brawler
3 | Maneuver training | +1 CMB and CMD with one maneuver at 3rd; a new one at 7th, 11th, 15th and 19th, and older ones rise by 1. | lvl=3; db=Brawler
3 | AC bonus | +1 dodge AC and CMD in light or no armor, rising at 9th, 13th and 18th. Works against touch attacks. Lost in medium armor or with a medium load. | lvl=4; db=Brawler
3 | Brawler's strike | Unarmed strikes count as magic (5th), cold iron and silver (9th), one alignment (12th) and adamantine (17th) for DR. | lvl=5; db=Brawler
2 | Close weapon mastery | Close weapons use the unarmed damage of a brawler 4 levels lower. Any close weapon (punching dagger, cestus, spiked gauntlet, a shield); it matters only if you fight with one instead of your fists. | lvl=5; db=Brawler
3 | Awesome blow | Standard action: damage, knock the foe 10 ft. and prone; your size or smaller. At 20th it becomes an attack and works on any size. | lvl=16; db=Brawler
''')
    c.h('Level table (brawler 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Brawler', casting=False))
    c.p('Medium unarmed damage: 1d6 (1st), 1d8 (4th), 1d10 (8th), 2d6 (12th), 2d8 (16th), 2d10 (20th). Large: 1d8, 2d6, 2d8, 3d6, 3d8, 4d8. '
        'Source: the Brawler class table in the reference files.', 'small')
    c.h('Capstones')
    c.p('Chronicle of Legends lets a 20th-level character take an alternate capstone in place of the class capstone. Perfect Warrior names what it replaces: the 20th-level martial flexibility step. Agree with your GM what the others replace.', 'small')
    c.rated('capstone', '''
4 | Old Dog, New Tricks | Four combat feats. A brawler already flexes into most feats, so pick ones you use every fight. | lvl=20; db=Brawler; src=Chronicle of Legends
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. Strength and Constitution. | lvl=20; db=Brawler; src=Chronicle of Legends
3 | Perfect Warrior | Maneuver training +2 and AC bonus +2, in place of the 20th-level martial flexibility step. | lvl=20; db=Brawler; src=Chronicle of Legends
3 | Improved awesome blow (default) | Awesome blow as an attack instead of a standard action, on any size, and it can crit. Comes with martial flexibility for any number of feats as a swift action. | lvl=20; db=Brawler
2 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Brawler; src=Chronicle of Legends
''')
