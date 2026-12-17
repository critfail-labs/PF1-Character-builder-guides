"""Barbarian tome: how to use, at a glance (with Core or Unchained), abilities/races/traits, class features and capstones.

Class rules are from the Barbarian and Barbarian (Unchained) class texts in builder-ref (bq.py class NAME --text). Race scores and traits are
from the race records; favored class bonuses are the barbarian entries in the Core class text (the Unchained entry lists only the kitsune one).
Every array below was checked with tools/tools_pointbuy.py (25 points).
"""
from guidegen import chapters

UB = 'db=Barbarian (Unchained)'
CB = 'db=Barbarian'


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A barbarian is the simplest strong martial in MathFinder: a d12 Hit Die, full BAB, fast movement, and a rage that adds attack, damage, '
        'hit points and Will every fight. Rage powers every even level turn that rage into claws and pounce, fear, maneuvers, spell resistance or '
        'speed. This tome covers both versions in one book. The Gambit uses MathFinder Unchained (R0004), so the Unchained barbarian is the '
        'default and the Core barbarian is shown beside it wherever the two differ. Inside: every class feature and capstone, every rage power '
        'rated and tagged with the list that prints it, every archetype, feats by role with plans to 20th, multiclassing and prestige classes, '
        'gear, and fifteen Build Paths, from the two-handed raider and the pouncing beast to the terror, the spell-breaker, the mounted '
        'fury and the mammoth rider.',
        'is the earliest barbarian level at which a single-classed barbarian can take or use the option. Rage powers open at 2nd and every even '
        'level; a Lvl above 2 comes from the power\'s own text ("must be at least 8th level").')


def glance(g):
    c = g.chapter('The Barbarian at a Glance', 'Who should play one, how a barbarian wins fights, and Core or Unchained', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d12', 'Full', 'Fort', '4 + Int', 'None', 'Str, then Con']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Front-line striker. You run in, rage and hit hard every round. Rage powers add a second job: fear, combat maneuvers, '
                     'spell resistance, mobility or a mount. Out of combat: Climb, Swim, Survival, Perception and Intimidate.'],
        ['**Chassis**', 'd12, full BAB, good Fortitude, 4 + Int skills. Simple and martial weapons, light and medium armor, shields except tower '
                        'shields. Fast movement (+10 ft.) in medium armor. Any nonlawful alignment; a barbarian who turns lawful can\'t rage.'],
        ['**Key abilities**', 'Strength for attack and damage, Constitution for hit points (and, for the Core barbarian, rounds of rage). '
                              'Dexterity 13 to 14 for AC and Combat Reflexes. Wisdom helps your weak Will save.'],
        ['**Strengths**', 'The most hit points in the game, big damage from 1st level, fast movement, uncanny dodge, damage reduction, and rage '
                          'powers such as pounce, superstition and intimidating glare that no other class gets so early.'],
        ['**Weaknesses**', 'Rage takes away AC and most Cha-, Dex- and Int-based skills, and a limited number of rounds a day. Weak Reflex and Will '
                           'outside rage. Few skill points. Flying foes and enemies out of reach need a plan (a bow, a thrown weapon, flight).'],
    ], [0.16, 0.84], small=False)
    c.h('Core or Unchained?')
    c.p('MathFinder Unchained reprints the barbarian with a simpler rage and stronger rage powers. This tome rates the Unchained barbarian first '
        '(the Gambit uses it, R0004); play the Core barbarian only if your table does. The differences, from the two class texts:', 'small')
    c.table(['Feature', 'Unchained (this tome\'s default)', 'Core'], [
        ['**Rage bonuses**', '+2 on melee attack, melee damage and thrown weapon damage rolls, and +2 Will. +2 temporary hit points per Hit Die.',
         '+4 morale bonus to Str and Con, +2 morale on Will. The Con gives 2 hit points per Hit Die that vanish when rage ends and are not lost first.'],
        ['**Greater and mighty rage**', '+3 then +4 on the same rolls, and 3 then 4 temporary hit points per Hit Die.', '+6 then +8 to Str and Con, and +3 then +4 on Will.'],
        ['**Both**', '–2 AC. No Cha-, Dex- or Int-based skills (except Acrobatics, Fly, Intimidate and Ride) and no abilities that need patience or concentration.',
         'The same.'],
        ['**After rage**', 'Fatigued for 1 minute. Temporary hit points don\'t come back if you rage again within a minute.', 'Fatigued for twice the rounds you raged.'],
        ['**Rage powers**', 'Work for the whole rage unless they say otherwise. Many "once per rage" powers became always on or once a day. Ten '
                            'stances (a move action, one stance at a time).', 'Many powers are once per rage. No stances except the old guarded stance.'],
        ['**Danger sense / trap sense**', 'Danger sense adds the trap sense bonus on Perception to avoid surprise, and counts as trap sense.', 'Trap sense only.'],
        ['**Uncanny dodge**', 'You don\'t lose your Dex bonus to AC when immobilized.', 'You don\'t lose your Dex bonus against invisible attackers, but do when immobilized.'],
        ['**Archetypes and favored class**', 'Printed for Core; Ask Your GM for each (see [[ch:archetypes]]).', 'All of them.'],
    ], [0.2, 0.42, 0.38], small=False)
    c.table(['Level', 'Unchained rage', 'Core rage (two-handed)'], [
        ['1st to 10th', '+2 attack, +2 damage, +2 Will, 2 temporary hp per Hit Die', '+4 Str and Con: +2 attack, +3 damage, +2 Will, +2 '
                                                                                      'Fortitude, 2 hp per Hit Die (lost when rage ends)'],
        ['11th to 19th (greater rage)', '+3 attack, +3 damage, +3 Will, 3 temporary hp per Hit Die', '+6 Str and Con: +3 attack, +4 damage, '
                                                                                                    '+3 Will, '
                                                                                                    '+3 Fortitude, 3 hp per Hit Die'],
        ['20th (mighty rage)', '+4 attack, +4 damage, +4 Will, 4 temporary hp per Hit Die', '+8 Str and Con: +4 attack, +6 damage, +4 Will, '
                                                                                            '+4 Fortitude, 4 hp per Hit Die'],
    ], [0.22, 0.36, 0.42], title='Rage by the numbers', small=True)
    c.callout('tip', 'Which hits harder?',
              'Core rage adds +2 attack and +2 damage (+3 two-handed) from +4 Str, rising to +4 attack and +6 damage two-handed at mighty rage, plus a '
              'better Fortitude save and Str checks. Unchained rage adds +2 to +4 flat, but its temporary hit points can\'t kill you when the rage '
              'ends, and powerful stance, superstition and intimidating glare work all fight long. Unchained is simpler at the table and its rage '
              'powers are much better; Core two-handers hit a little harder at high level.')
    c.h('A barbarian in five minutes')
    c.table(['Choice', 'Default'], [
        ['Version', 'Unchained barbarian (the Gambit uses it, R0004).'],
        ['Race and scores', 'Half-orc or human: Str 20 (18 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 8 (25-point buy).'],
        ['Weapon and armor', 'A greatsword or greataxe, a breastplate (mithral later), javelins or a composite longbow as backup.'],
        ['1st-level feat', 'Power Attack (and Furious Focus or Improved Initiative for a human).'],
        ['Traits', 'Reactionary and Indomitable Faith.'],
        ['2nd-level rage power', 'Powerful stance, then superstition at 4th.'],
        ['Skills', 'Perception, Intimidate and Acrobatics every level.'],
        ['Then', 'Follow [[bp:The Two-Handed Raider]] to 20th.'],
    ], [0.24, 0.76], small=False)
    c.h('Roles, ranked')
    c.p('What a barbarian does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Two-handed striker | A greatsword or greataxe, Power Attack, powerful stance and rage: the biggest damage at low level and still strong at 20th. The default path. | ref=no
5 | Pouncing beast | The beast totem: claws at 2nd, natural armor at 6th and pounce at 10th, a full attack at the end of every charge. | ref=no
4 | Intimidator | Unchained intimidating glare demoralizes with Strength as a move action and the foe stays shaken all rage; terrifying howl panics crowds. | ref=no
4 | Spell-breaker and tank | Superstition, witch hunter, guarded stance and increased damage reduction (or the invulnerable rager) make you the party\'s wall against casters. | ref=no
4 | Battlefield bully | Strength stance, knockback and knockdown stance push and trip foes in place of attacks, with no attack of opportunity. | ref=no
3 | Mounted or companion fighter | The mounted fury, mad dog and burn rider bring an animal; a raging mount and a lance charge hit very hard outdoors. | ref=no
3 | Thrower or archer | The hurler, primal hunter and the throwing rage powers keep a barbarian useful when foes fly or stay out of reach. | ref=no
2 | Skill user or face | 4 + Int skills, and rage turns off most social skills. The urban barbarian and the scarred rager help a little. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Nothing to prepare. Check rounds of rage for the day (4 + Con modifier, +2 a level after 1st) and drink potions or apply oils.'],
        ['Round 1', 'Rage (a free action) and charge, or move up and take a stance (a move action) and attack. Unchained: powerful stance by default.'],
        ['Round 2+', 'Full attack. Use your rage powers\' actions: a move-action demoralize with intimidating glare, or a maneuver in place of an attack.'],
        ['After the fight', 'End the rage at once to save rounds. You are fatigued for a minute (Unchained), so walk, don\'t run, and let the healer work.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength first, then Constitution; nothing else is urgent', key='abilities')
    c.bottom('Strength 18 before race (20 with a +2 race) for a two-hander. Constitution 14 or more for hit points (and rounds of rage for a Core '
             'barbarian). Dexterity 13 to 14 for AC and feats that need it. Wisdom 10 to 12 for Will. Intelligence and Charisma are dump stats '
             'unless you intimidate (Unchained intimidating glare uses Strength anyway) or take the spirit totem.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength**', 'Attack, damage, CMB, Climb and Swim. Every increase goes here.'],
        ['4', '**Constitution**', 'Hit points and Fortitude. Core rage rounds are 4 + Con modifier, +2 a level; Unchained uses the same count.'],
        ['3', '**Dexterity**', 'AC (you lose 2 in rage), Reflex and initiative. 13 opens Dodge and the grapple feats; 14 is enough.'],
        ['2', '**Wisdom**', 'Will, your weak save, and Perception. 12 is a good spot.'],
        ['1', '**Charisma**', 'Intimidate (unless you use Unchained intimidating glare, which uses Strength) and the spirit totem\'s slam. Otherwise dump it.'],
        ['1', '**Intelligence**', 'Skill points. 4 + Int is low, but a barbarian needs few skills. Dump it if you can live with fewer ranks.'],
    ], [0.08, 0.2, 0.72], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Two-handed', '18', '13', '14', '10', '12', '8', 'Str 20 after a +2 race. The default.'],
        ['Balanced', '17', '14', '15', '10', '12', '8', 'More AC and Combat Reflexes; Str 19 after a +2 race.'],
        ['Intimidator or spirit totem', '17', '12', '14', '8', '10', '15', 'Cha for Intimidate (Core) or the spirit slam.'],
        ['Tank', '17', '13', '16', '10', '11', '8', 'More hit points and Fortitude.'],
        ['Thrower or archer', '16', '16', '14', '10', '12', '8', 'Dex for ranged attacks, Str for damage.'],
        ['Companion or mount', '17', '13', '14', '10', '12', '12', 'Cha for Handle Animal.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p(f'Favored class bonuses below are the barbarian entries in the Core class text. A race with no barbarian entry takes +1 hit point or +1 skill '
        f'rank a level. Whether an Unchained barbarian can use these entries is Ask Your GM #{ask["fcb"]}; many add to trap sense, and Unchained '
        f'danger sense counts as trap sense.', 'small')
    c.rated('race', '''
5 | Half-Orc | A flexible +2, darkvision, +2 Intimidate, orc ferocity (fight on for a round below 0 hit points once a day), greataxe and falchion proficiency. Favored class: +1 round of rage a day. Opens Ferocious Tenacity and Blood Vengeance. | abilities=+2 any
5 | Human | A flexible +2 and a bonus feat: Power Attack and another feat at 1st. Favored class: +1/2 trap sense or +1/3 to the superstition bonus. | abilities=+2 any
4 | Orc | +4 Str, but –2 Int, Wis and Cha, and light sensitivity. Ferocity keeps you conscious below 0 hit points. Favored class: +1 round of rage a day. | abilities=+4 Str, –2 Int, –2 Wis, –2 Cha
4 | Dwarf | Con and Wis with a Cha penalty you won\'t miss; +2 on saves against spells and spell-like abilities (hardy) and +4 CMD against bull rush and trip (stability). Speed 20 ft. Favored class: +1 round of rage a day. | abilities=+2 Con, +2 Wis, –2 Cha
4 | Oread | +2 Str and +2 Wis, darkvision, acid resistance. Slow speed (fast movement helps). No barbarian favored class entry. | abilities=+2 Str, +2 Wis, –2 Cha
4 | Half-Elf | A flexible +2, low-light vision and Skill Focus. Favored class: +1/4 to trap sense bonuses (weak). | abilities=+2 any
3 | Hobgoblin | Dex and Con with no penalty, darkvision. No barbarian favored class entry. | abilities=+2 Dex, +2 Con
3 | Strix | Dex and flight from birth: no flyer is out of reach. Favored class: +1 round of rage a day. | abilities=+2 Dex, –2 Cha
3 | Aasimar | Wis and Cha with no penalty, darkvision. For a spirit totem barbarian, whose slam adds Cha. No barbarian favored class entry. | abilities=+2 Wis, +2 Cha
2 | Tengu | Dex and Wis, a bite, swordtrained. Favored class: +1/3 to the superstition bonus. | abilities=+2 Dex, +2 Wis, –2 Con
2 | Gnome | Con and Cha, Small. Favored class: +1/2 trap sense. | abilities=+2 Con, +2 Cha, –2 Str
2 | Fetchling | Dex and Cha. Favored class: +1 cold or electricity resistance while raging (up to 15). | abilities=+2 Dex, +2 Cha, –2 Wis
2 | Gathlain | Small fey. Favored class: +1/4 damage reduction. | abilities=+2 Dex, +2 Cha, –2 Con
2 | Goblin | +4 Dex but Small and –2 Str. Favored class: +1/2 on critical confirmations with unarmed strikes and natural weapons. The [[Feral Gnasher]]\'s race. | abilities=+4 Dex, –2 Str, –2 Cha
2 | Halfling | Small and –2 Str. Favored class: +1/2 trap sense or +1/3 to surprise accuracy, or longer thrown range (Horror Adventures). | abilities=+2 Dex, +2 Cha, –2 Str
2 | Elf | Dex and Int, –2 Con. Favored class: +1 ft. speed (counts every 5 picks). | abilities=+2 Dex, +2 Int, –2 Con
1 | Grippli | Small, –2 Str. Favored class: +1/5 armor bonus from hide or bone armor (up to +3). | abilities=+2 Dex, +2 Wis, –2 Str
1 | Kitsune | –2 Str. Favored class: 1/6 of a Magical Tail feat (on both barbarian lists). | abilities=+2 Dex, +2 Cha, –2 Str
1 | Ratfolk | Small, –2 Str. Favored class: +1/4 to the swarming flanking bonus while raging. | abilities=+2 Dex, +2 Int, –2 Str
1 | Kobold | –4 Str. Favored class: +1/4 damage with racial natural attacks while raging. | abilities=+2 Dex, –4 Str, –2 Con
1 | Wayang | Small, slow, –2 Wis. Favored class: +1/4 weapon damage against foes in dim light or darkness. | abilities=+2 Dex, +2 Int, –2 Wis
''', extra='abilities')
    c.p(f'Races printed only in bestiaries or regional books (orc, oread, strix, aasimar, tengu, fetchling, gathlain, grippli, kitsune, ratfolk, '
        f'kobold, wayang) are Ask Your GM #{ask["races"]}.', 'small')
    c.h('Traits')
    c.rated('trait', f'''
4 | Reactionary | +2 initiative. Rage and charge before the foe acts. |
4 | Indomitable Faith | +1 Will, your weak save outside rage. | ask={ask["old"]}
4 | Berserker of the Society | +3 rounds of rage a day. Needs barbarian and membership in the MathFinder Society. | ask={ask["regional"]}
3 | Killer | Add your weapon\'s critical multiplier to damage on a critical hit. Good with a greataxe or scythe. | ask={ask["old"]}
3 | Bloodthirsty | +1 damage on a critical hit or a killing blow, multiplied on a critical. |
3 | Deft Dodger | +1 Reflex. |
3 | Courageous | +2 on saves against fear. |
3 | Anatomist | +1 to confirm critical hits. |
3 | Fate\'s Favored | +1 to every luck bonus you get (a luckstone, divine favor from a party cleric). |
3 | Tusked | A bite (1d4) at –5 in a full attack. Half-orcs and orcs only. |
2 | Bully | +1 Intimidate, and Intimidate becomes a class skill (it already is). | ask={ask["old"]}
2 | Dirty Fighter | +1 damage against a foe you flank. | ask={ask["old"]}
2 | Armor Expert | –1 armor check penalty. For an armored hulk in heavy armor. |
2 | Resilient | +1 Fortitude, your good save. |
2 | Fortified Drinker | +2 on saves against mind-affecting effects for an hour after a drink. A Religion trait tied to the deity its text names. For the drunken brute. |
2 | Unscathed | +2 to each energy resistance you have; good with the energy resistance rage power. |
2 | Heirloom Weapon | One family weapon: proficiency, +1 on attacks of opportunity, or another small benefit. |
''')
    c.h('Skills')
    c.p('Class skills (both versions): Acrobatics, Climb, Craft, Handle Animal, Intimidate, Knowledge (nature), Perception, Ride, Survival and '
        'Swim. With 4 + Int ranks a level, put ranks in the first three below every level and spend the rest on what your path needs. While '
        'raging you can still use Acrobatics, Fly, Intimidate and Ride among the Cha-, Dex- and Int-based skills.', 'small')
    c.table(['Rating', 'Skill', 'Why'], [
        ['5', '**Perception**', 'The most rolled skill in the game. Avoid ambushes and act in the surprise round.'],
        ['4', '**Intimidate**', 'Demoralize in combat (Unchained intimidating glare uses Str), and question captives. Every Terror path needs it.'],
        ['4', '**Acrobatics**', 'Move past foes, jump pits and stand up safely. Works while raging.'],
        ['3', '**Climb and Swim**', 'Str-based, so you are good at both. One rank each, or the raging climber and swimmer powers.'],
        ['3', '**Survival**', 'Track, forage and find the way. The party\'s wilderness guide if there is no ranger.'],
        ['3', '**Ride and Handle Animal**', 'Required for the mounted fury, mad dog and mammoth rider paths.'],
        ['2', '**Knowledge (nature)**', 'Identify animals and fey. One rank lets you roll on harder checks.'],
        ['1', '**Craft**', 'Background flavour, or the Gambit background skills (R0001).'],
    ], [0.08, 0.24, 0.68], small=False)
    c.p('Two traits at 1st level, from different categories: Reactionary, Killer, Bloodthirsty, Deft Dodger, Courageous, Anatomist, Resilient, '
        'Armor Expert and Berserker of the Society are Combat; Indomitable Faith and Fate\'s Favored are Faith; Tusked is Race; Unscathed is Magic; Bully is Social; Fortified Drinker is Religion.',
        'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd12 · full BAB · good Fort · 4 + Int skills · rage', key='class-features')
    c.bottom('Rage is the class, and rage powers every even level decide what kind of barbarian you are (see [[ch:rage-powers]]). Fast movement, '
             'uncanny dodge and damage reduction come free. The Unchained rows below are the default; the Core rows say what changes.')
    c.rated('feature', f'''
5 | Rage | Unchained. A free action, 4 + Con rounds a day plus 2 a level after 1st. +2 melee attack, melee and thrown damage, and Will; 2 temporary hit points per Hit Die; –2 AC; no Cha-, Dex- or Int-based skills except Acrobatics, Fly, Intimidate and Ride. Fatigued for 1 minute after. | lvl=1; {UB}
5 | Rage (Core) | Core. +4 morale to Str and Con and +2 morale on Will, –2 AC. The Con hit points vanish when rage ends and can drop you. Fatigued for twice the rounds raged. | lvl=1; {CB}
5 | Rage powers | One at 2nd and every even level, working only while you rage. Unchained stances take a move action, one at a time. See [[ch:rage-powers]]. | lvl=2; {UB}
4 | Fast movement | +10 ft. base speed in no, light or medium armor and without a heavy load. A mithral heavy armor counts as medium for this (official FAQ). | lvl=1; {UB}
4 | Damage reduction | DR 1/— at 7th, rising by 1 at 10th, 13th, 16th and 19th. Increased damage reduction adds to it. | lvl=7; {UB}
4 | Greater rage | 11th. Rage bonuses rise to +3 and temporary hit points to 3 per Hit Die (Core: +6 Str and Con, +3 Will). | lvl=11; {UB}
4 | Tireless rage | 17th. No fatigue after rage, so you can rage again at once (Unchained: no new temporary hit points within a minute). | lvl=17; {UB}
4 | Uncanny dodge | 2nd. You can\'t be caught flat-footed and (Unchained) keep your Dex bonus when immobilized. Improved uncanny dodge if you already have it. | lvl=2; {UB}
4 | Weapon and armor proficiency | Simple and martial weapons, light and medium armor, shields except tower shields. | lvl=1; {UB}
3 | Improved uncanny dodge | 5th. You can\'t be flanked, except by a sneak attacker with 4 more levels than you have barbarian levels. | lvl=5; {UB}
3 | Indomitable will | 14th. +4 on Will saves against enchantments while raging, stacking with rage\'s bonus. | lvl=14; {UB}
2 | Danger sense | Unchained, 3rd. +1 on Reflex and dodge AC against traps and on Perception to avoid surprise, +1 every 3 levels. Counts as trap sense. | lvl=3; {UB}
2 | Trap sense | Core, 3rd. +1 on Reflex and dodge AC against traps, +1 every 3 levels. | lvl=3; {CB}
''')
    c.callout('tip', 'Saving rounds of rage',
              'Rage only when the fight starts, and end it as soon as the last foe drops (a free action). Each extra level gives 2 more rounds; '
              'Extra Rage gives 6, and the half-orc, orc, dwarf and strix favored class bonus 1 a level. Tireless rage at 17th removes the '
              'fatigue between fights.')
    c.h('Level table (Unchained barbarian 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Barbarian (Unchained)', casting=False))
    c.h('Level table (Core barbarian 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Barbarian', casting=False))
    c.p('The two tables differ only in trap sense (Core) and danger sense (Unchained); the rage numbers differ as shown in [[ch:glance]]. Source: '
        'the class tables in the reference files.', 'small')
    c.h('Capstones')
    c.p('The barbarian\'s own capstone is mighty rage (+4 on the rage rolls and 4 temporary hit points per Hit Die; Core: +8 Str and Con, +4 Will). '
        'Chronicle of Legends lets a 20th-level character take one of the capstones below in its place. A character who traded the capstone away '
        'through an archetype (the flesheater and the mooncursed replace mighty rage) can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Mighty rage (default) | The class capstone. +1 attack and damage over greater rage, and more temporary hit points. Simple and always on. | lvl=20; {UB}
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like: +8 Str is +4 attack and damage all day, raging or not. | lvl=20; src=Chronicle of Legends; {UB}
4 | Unstoppable | The barbarian\'s own Chronicle capstone: +3 DR/— and acid, cold, electricity and fire resistance equal to your DR/—. | lvl=20; src=Chronicle of Legends; {UB}
3 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; src=Chronicle of Legends; {UB}
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; src=Chronicle of Legends; {UB}
2 | The Boss | Leadership with ten times the followers. | lvl=20; src=Chronicle of Legends; {UB}; ask={ask["leadership"]}
''')
