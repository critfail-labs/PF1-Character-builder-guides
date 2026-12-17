"""Monk tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Unchained monk (paths 1 to 10): full BAB (BAB = level). Core monk (paths 11 to 14): 3/4 BAB (+1 at 2nd, +3 at 4th, +6 at 8th, +8 at 11th,
+9 at 12th, +11 at 15th, +13 at 18th, +14 at 19th); Core paths give sequence=[['Monk', 20]] so the checks use the Core table.
Normal feats at odd levels (a human adds one at 1st); monk bonus feats at 1st, 2nd, 6th, 10th, 14th and 18th, marked "(bonus)" because
they ignore prerequisites (guidegen/checks.py skips them). Ki powers at 4th and every even level (Unchained); style strikes at 5th, 9th,
13th, 17th. Style feats with a "monk level N" option are placed at that monk level or later. Every array costs 25 points
(tools/tools_pointbuy.py). Archetype facts are from each archetype's text in builder-ref.
"""

U = [['Monk (Unchained)', 20]]
C = [['Monk', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fourteen ways to play a monk: ten Unchained, four Core', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, feats, ki powers and style strikes, then a level table. Paths 1 to 10 use the '
        'Unchained monk (the default, and the Gambit\'s choice); paths 11 to 14 use the Core monk, whose 3/4 BAB delays feats that need BAB. '
        '"(bonus)" marks a monk bonus feat, which ignores prerequisites; "(free)" marks a feat an archetype grants. Paths assume 25-point buy '
        'and official rules. The teal EitR line says what changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Dragon Fist', rating=5, tags=['melee', 'striker', 'default'],
           pitch='The default monk: Unchained flurry at full BAB, Power Attack on every hit, Dragon Style for a big first blow and the Jabbing '
                 'chain for the rest. Sudden speed and Flying Kick get you to the foe; Medusa\'s Wrath at 10th adds two more attacks against a '
                 'stunned or flat-footed target.',
           online='1st (two attacks, Power Attack); strong at 5th (Dragon Ferocity, Flying Kick) and 9th (Jabbing Master).',
           round='Before the fight: enter Dragon Style (a swift action). Round 1: sudden speed or Flying Kick to reach the foe, then flurry. '
                 'Round 2+: flurry, spend 1 ki for one more attack, and make one attack a style strike. Use Stunning Fist on the first hit '
                 'against a weak Fortitude foe, then let Medusa\'s Wrath add two attacks.',
           build=[('Race', '[[Human]] (a bonus feat and the +1/4 ki favored class bonus), or a [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 14, Con 14, Int 9, Wis 15, Cha 7. Increases to Str, then Wis.'),
                  ('Archetype', 'None. [[Windstep Master (Unchained)]] trades Stunning Fist for free Hurricane Punch bull rushes.'),
                  ('Feats', 'The striker column of the feat plans: [[Power Attack]], [[Jabbing Style]], [[Dragon Style]], [[Dragon Ferocity]], '
                            '[[Jabbing Dancer]], [[Jabbing Master]], [[Pummeling Style]], [[Pummeling Charge]].'),
                  ('Ki powers', '[[Sudden Speed]], [[Elemental Fury]], [[Abundant Step]], [[Ki Hurricane]], [[One Touch]], [[Furious Defense]], '
                                '[[Quivering Palm]].'),
                  ('Style strikes', '[[Flying Kick]], [[Shattering Punch]], [[Spin Kick]], [[Leg Sweep]].'),
                  ('Skills', 'Acrobatics every level (Dragon Style needs 3 ranks, Dragon Ferocity 5).')],
           levels=[(1, 'Power Attack, Jabbing Style (human), Dodge (bonus)'), (2, 'Combat Reflexes (bonus)'), (3, 'Dragon Style'),
                   (4, 'Ki power: Sudden Speed; Str +1'), (5, 'Dragon Ferocity; style strike: Flying Kick'),
                   (6, 'Mobility (bonus); ki power: Elemental Fury'), (7, 'Jabbing Dancer'), (8, 'Ki power: Abundant Step'),
                   (9, 'Jabbing Master; style strike: Shattering Punch'), (10, "Medusa's Wrath (bonus); ki power: Ki Hurricane"),
                   (11, 'Pummeling Style; second flurry attack'), (12, 'Ki power: One Touch'), (13, 'Weapon Focus (unarmed strike); style strike: Spin Kick'),
                   (14, 'Improved Critical (unarmed strike) (bonus); ki power: Furious Defense'), (15, 'Iron Will; two style strikes a round'),
                   (16, 'Ki power: Quivering Palm'), (17, 'Pummeling Charge; style strike: Leg Sweep'), (18, 'Spring Attack (bonus); ki power: Elemental Burst'),
                   (19, 'Improved Initiative'), (20, 'Capstone: Old Master')],
           items=[('[[Amulet of Mighty Fists]]', 'your weapon'), ('[[Belt of Giant Strength]]', 'every hit'), ('[[Monk\'s Robe]]', 'AC and damage as 5 levels higher'),
                  ('[[Headband of Inspired Wisdom]]', 'AC, ki and Stunning Fist DC'), ('[[Boots of Speed]]', 'one more flurry attack'), ('[[Cloak of Resistance]]', 'Will')],
           weak=['Will is your poor save: a dominated monk hurts the party. Iron Will and a cloak help.', 'Four scores to feed; Con 14 leaves you '
                 'fragile until the d10 adds up.', 'Without a full attack you lose most of your damage; sudden speed and Flying Kick fix most of it.'],
           eitr='Unarmed strike gives Unarmed Combatant. Power Attack is free (Risky Strike); Jabbing Master still names it (ask). Dodge includes '
                'Mobility, so Jabbing Dancer comes earlier.',
           ask=[ask['eitr']], classes=U)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Crane Defender', rating=4, tags=['defender', 'melee'],
           pitch='The hardest monk to hit: Crane Wing turns one melee attack a round into a miss and a counterattack, Snake Style uses Sense Motive '
                 'as your AC, Panther Style punishes foes who swing at you as you move, and Ki Guardian rolls your good saves for your friends.',
           online='5th (Crane Wing); strong at 11th (Snake Fang) and 15th (Panther Claw).',
           round='Before the fight: barkskin from your qinggong power. Round 1: step next to the biggest melee foe and fight defensively. '
                 'Round 2+: flurry while fighting defensively (–1 with Crane Riposte); Crane Wing and Snake Fang turn its misses into your attacks. '
                 'Furious Defense when the boss rolls high.',
           build=[('Race', '[[Human]], or an [[Aasimar]] or [[Tengu]] for Wis.'),
                  ('Scores', 'Str 14, Dex 15, Con 14, Int 9, Wis 19 (17 + 2), Cha 7. Increases to Wis.'),
                  ('Archetype', 'None.'),
                  ('Feats', 'The defender column: [[Crane Style]], [[Crane Wing]], [[Crane Riposte]], [[Snake Style]], [[Snake Sidewind]], '
                            '[[Snake Fang]], [[Panther Style]], [[Panther Claw]], [[Panther Parry]].'),
                  ('Ki powers', '[[Qinggong Power]] ([[Barkskin]]), [[Ki Guardian]], [[Insightful Wisdom]], [[Furious Defense]], [[Diamond Soul]], '
                                '[[Diamond Resilience]], [[Quivering Palm]], [[Ki Volley]].'),
                  ('Style strikes', '[[Defensive Spin]], [[Foot Stomp]], [[Shattering Punch]], [[Spin Kick]].'),
                  ('Skills', 'Sense Motive every level (Snake Fang needs 9 ranks), Acrobatics.')],
           levels=[(1, 'Dodge (bonus), Crane Style, Iron Will (human)'), (2, 'Combat Reflexes (bonus)'), (3, 'Snake Style'),
                   (4, 'Ki power: Qinggong Power (barkskin); Wis +1'), (5, 'Crane Wing; style strike: Defensive Spin'),
                   (6, 'Mobility (bonus); ki power: Ki Guardian'), (7, 'Crane Riposte'), (8, 'Ki power: Insightful Wisdom'),
                   (9, 'Snake Sidewind; style strike: Foot Stomp'), (10, 'Deflect Arrows (bonus); ki power: Furious Defense'), (11, 'Snake Fang'),
                   (12, 'Ki power: Diamond Soul'), (13, 'Panther Style; style strike: Shattering Punch'),
                   (14, 'Snatch Arrows (bonus); ki power: Diamond Resilience'), (15, 'Panther Claw'), (16, 'Ki power: Quivering Palm'),
                   (17, 'Improved Iron Will; style strike: Spin Kick'), (18, 'Spring Attack (bonus); ki power: Ki Volley'), (19, 'Panther Parry'),
                   (20, 'Capstone: Perfect Body, Flawless Mind (+4 Wis, +4 Str)')],
           items=[('[[Headband of Inspired Wisdom]]', 'AC and Sense Motive'), ('[[Bracers of Armor]]', 'AC'), ('[[Ring of Protection]]', 'AC'),
                  ('[[Jingasa of the Fortunate Soldier]]', 'stop a critical hit'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Low damage: Str 14 and fighting defensively. You hold the line while others kill.', 'Crane Wing works against one melee attack a '
                 'round, and nothing helps much against spells except saves and Diamond Soul.', 'Many feats: you have no room for Power Attack.'],
           eitr='Unarmed strike gives Unarmed Combatant. Dodge includes Mobility, which frees the 6th-level bonus feat (take Deft Maneuvers). The '
                'Crane, Snake and Panther chains are unchanged.',
           classes=U)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Stunning Master', rating=4, tags=['controller', 'melee'],
           pitch='Stun first, then hit everything: Mantis Style adds Stunning Fist uses and +2 to the DC, Spin Kick targets flat-footed AC, and '
                 'Medusa\'s Wrath gives two more attacks against any stunned, staggered or flat-footed foe. From 4th you can choose fatigue, '
                 'sickened or staggered instead of a stun.',
           online='3rd (Mantis Style); strong at 10th (Medusa\'s Wrath) and 12th (staggered for 1d6+1 rounds).',
           round='Round 1: Stunning Fist on the first flurry attack (declare it before you roll). Round 2+: if it worked, Medusa\'s Wrath adds two '
                 'attacks to your flurry. Pick staggered or sickened for foes that resist stuns poorly but last longer.',
           build=[('Race', '[[Human]], or a [[Half-Orc]] (+1/2 Stunning Fist use a day as the favored class bonus).'),
                  ('Scores', 'Str 16, Dex 14, Con 14, Int 9, Wis 18 (16 + 2), Cha 7. Increases to Wis.'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Scorpion Style]], [[Mantis Style]], [[Mantis Wisdom]], [[Mantis Torment]], [[Gorgon\'s Fist]], [[Medusa\'s Wrath]], '
                            '[[Dragon Style]], [[Dragon Roar]].'),
                  ('Ki powers', '[[Sudden Speed]], [[Action Before Thought]], [[Abundant Step]], [[Ki Hurricane]], [[One Touch]], '
                                '[[Furious Defense]], [[Quivering Palm]].'),
                  ('Style strikes', '[[Spin Kick]], [[Head-Butt]], [[Shattering Punch]], [[Flying Kick]].'),
                  ('Skills', 'Heal every level (Mantis Torment needs 9 ranks), Acrobatics (Dragon Roar needs 8).')],
           levels=[(1, 'Power Attack, Improved Initiative (human), Scorpion Style (bonus)'), (2, 'Combat Reflexes (bonus)'), (3, 'Mantis Style'),
                   (4, 'Ki power: Sudden Speed; stuns can now fatigue'), (5, 'Dragon Style; style strike: Spin Kick'),
                   (6, "Gorgon's Fist (bonus); ki power: Action Before Thought"), (7, 'Mantis Wisdom'), (8, 'Ki power: Abundant Step; stuns can now sicken'),
                   (9, 'Mantis Torment; style strike: Head-Butt'), (10, "Medusa's Wrath (bonus); ki power: Ki Hurricane"), (11, 'Dragon Ferocity'),
                   (12, 'Ki power: One Touch; stuns can now stagger'), (13, 'Iron Will; style strike: Shattering Punch'),
                   (14, 'Improved Critical (unarmed strike) (bonus); ki power: Furious Defense'), (15, 'Weapon Focus (unarmed strike)'),
                   (16, 'Ki power: Quivering Palm; stuns can now blind or deafen'), (17, 'Improved Iron Will; style strike: Flying Kick'),
                   (18, 'Spring Attack (bonus); ki power: Insightful Wisdom'), (19, 'Dragon Roar'), (20, 'Capstone: Old Master; stuns can now paralyze')],
           items=[('[[Headband of Inspired Wisdom]]', 'the Stunning Fist DC'), ('[[Monk\'s Robe]]', 'one more Stunning Fist a day'),
                  ('[[Amulet of Mighty Fists]]', 'hit to deliver it'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Constructs, oozes, plants, undead and anything immune to critical hits can\'t be stunned.', 'A failed save wastes the use; one try a round.',
                 'Str 16 means modest damage until Medusa\'s Wrath.'],
           eitr='Scorpion Style becomes Scorpion Stance; Gorgon\'s Fist then makes an entangled or tripped foe flat-footed. Power Attack is free. '
                'Medusa\'s Wrath stays on the list at 10th.',
           ask=[ask['eitr']], classes=U)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Leg Sweeper', rating=4, tags=['controller', 'melee'],
           pitch='Put foes on the floor and punish them for it: Leg Sweep trips for free in every flurry, Greater Trip and Vicious Stomp make each '
                 'trip provoke twice, and Tripping Strike trips on every critical. Ki Throw drops the foe where you want it.',
           online='5th (Leg Sweep, Vicious Stomp); strong at 7th (Greater Trip).',
           round='Round 1: reach the foe and flurry; make one kick a Leg Sweep. Round 2+: each trip provokes from you (Greater Trip and Vicious '
                 'Stomp) and the foe fights prone at –4. Ki Throw it next to your allies.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 13, Wis 14, Cha 7. Int 13 for Combat Expertise; increases to Str and Wis.'),
                  ('Archetype', 'None.'),
                  ('Feats', 'The tripper column: [[Combat Expertise]], [[Improved Trip]], [[Vicious Stomp]], [[Greater Trip]], [[Tripping Strike]], '
                            '[[Ki Throw]], [[Improved Ki Throw]].'),
                  ('Ki powers', '[[Sudden Speed]], [[Ki Guardian]], [[Abundant Step]], [[Furious Defense]], [[One Touch]], [[Ki Hurricane]], '
                                '[[Quivering Palm]].'),
                  ('Style strikes', '[[Leg Sweep]], [[Knockback Kick]], [[Foot Stomp]], [[Shattering Punch]].')],
           levels=[(1, 'Combat Expertise, Power Attack (human), Combat Reflexes (bonus)'), (2, 'Dodge (bonus)'), (3, 'Improved Trip'),
                   (4, 'Ki power: Sudden Speed; Str +1'), (5, 'Vicious Stomp; style strike: Leg Sweep'),
                   (6, 'Improved Bull Rush (bonus); ki power: Ki Guardian'), (7, 'Greater Trip'), (8, 'Ki power: Abundant Step'),
                   (9, 'Tripping Strike; style strike: Knockback Kick'), (10, 'Improved Critical (unarmed strike) (bonus); ki power: Furious Defense'),
                   (11, 'Ki Throw'), (12, 'Ki power: One Touch'), (13, 'Improved Ki Throw; style strike: Foot Stomp'),
                   (14, "Medusa's Wrath (bonus); ki power: Ki Hurricane"), (15, 'Weapon Focus (unarmed strike)'), (16, 'Ki power: Quivering Palm'),
                   (17, 'Iron Will; style strike: Shattering Punch'), (18, 'Spring Attack (bonus); ki power: Freedom of Movement'),
                   (19, 'Improved Iron Will'), (20, 'Capstone: Old Master')],
           items=[('[[Amulet of Mighty Fists]]', 'hit and damage'), ('[[Belt of Giant Strength]]', 'CMB and damage'), ('[[Headband of Inspired Wisdom]]', 'AC'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Creatures without legs, flying foes and very big foes can\'t be tripped.', 'Int 13 costs AC and Will.', 'Tripping Strike needs a '
                 'confirmed critical; Improved Critical makes it happen more often.'],
           eitr='Deft Maneuvers replaces Combat Expertise and Improved Trip (one feat). Greater Trip and Tripping Strike still name the old feats: agree '
                'they are met. Powerful Maneuvers replaces Improved Bull Rush.',
           ask=[ask['eitr']], classes=U)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Wind Walker', rating=4, tags=['skirmisher', 'melee'],
           pitch='Never stand still: sudden speed, Ki Hurricane and Flying Kick let you move and still attack, and the Dimensional feats turn '
                 'abundant step into a teleporting flurry. Wind Jump lets you run through the air.',
           online='8th (Abundant Step); strong at 10th (Ki Hurricane) and 13th (Dimensional Dervish).',
           round='Round 1: Ki Hurricane or Flying Kick to reach the back line and flurry the caster. Round 2+: Dimensional Dervish (from 13th) to '
                 'flurry several foes across the field. Jabbing Dancer steps you around a foe as you hit.',
           build=[('Race', '[[Human]], or an [[Elf]] for the +1 ft. base speed favored class bonus.'),
                  ('Scores', 'Str 19 (17 + 2), Dex 14, Con 14, Int 9, Wis 15, Cha 7.'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Dragon Style]] (ignore difficult terrain on a charge), [[Jabbing Style]], [[Jabbing Dancer]], [[Dimensional Agility]], '
                            '[[Dimensional Assault]], [[Dimensional Dervish]], [[Jabbing Master]].'),
                  ('Ki powers', '[[Sudden Speed]], [[High Jump]], [[Abundant Step]], [[Ki Hurricane]], [[Wind Jump]], [[Furious Defense]], '
                                '[[Quivering Palm]], [[Freedom of Movement]].'),
                  ('Style strikes', '[[Flying Kick]], [[Shattering Punch]], [[Spin Kick]], [[Knockback Kick]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human), Dodge (bonus)'), (2, 'Combat Reflexes (bonus)'), (3, 'Dragon Style'),
                   (4, 'Ki power: Sudden Speed'), (5, 'Jabbing Style; style strike: Flying Kick'), (6, 'Mobility (bonus); ki power: High Jump'),
                   (7, 'Jabbing Dancer'), (8, 'Ki power: Abundant Step'), (9, 'Dimensional Agility; style strike: Shattering Punch'),
                   (10, 'Spring Attack (bonus); ki power: Ki Hurricane'), (11, 'Dimensional Assault'), (12, 'Ki power: Wind Jump'),
                   (13, 'Dimensional Dervish; style strike: Spin Kick'), (14, "Medusa's Wrath (bonus); ki power: Furious Defense"),
                   (15, 'Jabbing Master'), (16, 'Ki power: Quivering Palm'), (17, 'Iron Will; style strike: Knockback Kick'),
                   (18, 'Improved Critical (unarmed strike) (bonus); ki power: Freedom of Movement'), (19, 'Improved Iron Will'),
                   (20, 'Capstone: Old Master')],
           items=[('[[Boots of Speed]]', 'more speed and an attack'), ('[[Amulet of Mighty Fists]]', 'your weapon'), ('[[Ring of Freedom of Movement]]', 'never stuck'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Ki-hungry: abundant step costs 2 ki, Ki Hurricane 1 per attack. Wis 15 gives a small pool.', 'Teleporting into the back line '
                 'leaves you alone among foes.', 'Little before 8th beyond a fast striker.'],
           eitr='Dodge includes Mobility; Power Attack is free. The Dimensional feats are unchanged.',
           classes=U)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Lifting Hand Grappler', rating=3, tags=['controller', 'grappler'],
           pitch='Grab the caster and slam it: the Unchained lifting hand trades Stunning Fist for Savage Slam and throws, Kraken Style adds Wis to '
                 'every grapple check, and Greater Grapple and Rapid Grappler let you act twice a round in the hold.',
           online='3rd (Kraken Style); strong at 7th (Greater Grapple) and 10th (joint lock).',
           round='Round 1: grapple the caster (no attack of opportunity). Round 2+: Savage Slam it down, or maintain as a move action (Greater '
                 'Grapple) and grapple again with Rapid Grappler; each success deals Kraken damage. From 10th, joint lock sickens it.',
           build=[('Race', '[[Human]], or a [[Half-Orc]] or [[Undine]] (+1 CMD against grapples as the favored class bonus).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 14, Con 14, Int 9, Wis 15, Cha 7.'),
                  ('Archetype', '[[Lifting Hand (Unchained)]]: Savage Slam free (throws from 4th), Whirling Hold and the slam feats on the bonus list, '
                                'joint lock at 10th, counter-throw in place of the 12th-level ki power.'),
                  ('Feats', '[[Improved Grapple]], [[Kraken Style]], [[Grabbing Style]], [[Greater Grapple]], [[Rapid Grappler]], '
                            '[[Kraken Wrack]], Overhead Flip and Savage Leap.'),
                  ('Ki powers', '[[Sudden Speed]], [[Ki Guardian]], [[Freedom of Movement]], [[Abundant Step]], [[Furious Defense]], [[Quivering Palm]].'),
                  ('Style strikes', '[[Head-Butt]], [[Foot Stomp]], [[Shattering Punch]], [[Leg Sweep]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human), Improved Grapple (bonus), Savage Slam (free)'), (2, 'Whirling Hold (bonus)'),
                   (3, 'Kraken Style'), (4, 'Ki power: Sudden Speed; Savage Slam throws'), (5, 'Grabbing Style; style strike: Head-Butt'),
                   (6, 'Overhead Flip (bonus); ki power: Ki Guardian'), (7, 'Greater Grapple'), (8, 'Ki power: Freedom of Movement'),
                   (9, 'Rapid Grappler; style strike: Foot Stomp'), (10, 'Joint lock; ki power: Abundant Step'), (11, 'Kraken Wrack'),
                   (12, 'Counter-throw'), (13, 'Weapon Focus (unarmed strike); style strike: Shattering Punch'),
                   (14, 'Savage Leap (bonus); ki power: Furious Defense'), (15, 'Iron Will'), (16, 'Ki power: Quivering Palm'),
                   (17, 'Improved Iron Will; style strike: Leg Sweep'), (18, 'Improved Critical (unarmed strike) (bonus); ki power: Diamond Soul'),
                   (19, 'Combat Reflexes'), (20, 'Capstone: Perfect Body, Flawless Mind')],
           items=[('[[Belt of Giant Strength]]', 'CMB'), ('[[Headband of Inspired Wisdom]]', 'Kraken damage and AC'), ('[[Amulet of Mighty Fists]]', 'damage'),
                  ('[[Ring of Freedom of Movement]]', 'never pinned yourself')],
           weak=['One foe at a time, and grappling takes you out of the flurry.', 'Freedom of movement and huge foes stop you.', 'No Stunning Fist.'],
           eitr='Unarmed strike gives Unarmed Combatant, which includes Improved Grapple: the 1st-level bonus feat is free for something else. '
                'Power Attack is free.',
           lost=['Stunning Fist'], granted=['Savage Slam'], classes=U)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Scaled Fist', rating=4, tags=['melee', 'striker', 'face'],
           pitch='A Charisma monk: the Unchained scaled fist uses Cha for its AC, ki and DCs, so Wis can drop to 10 and Cha also makes you the party '
                 'face. Dragon Style is a bonus feat at 1st, Dazzling Display and Shatter Defenses make foes flat-footed for Medusa\'s Wrath, '
                 'and elemental fury comes at 3rd.',
           online='1st (Dragon Style free); strong at 7th (Shatter Defenses) and 14th (Medusa\'s Wrath on shaken foes).',
           round='Round 1: Dazzling Display (a full-round action) shakes every foe within 30 ft. Round 2+: flurry; shaken foes are flat-footed '
                 '(Shatter Defenses), which turns on Medusa\'s Wrath from 14th. Elemental fury adds 1d6 to every hit.',
           build=[('Race', '[[Human]] (+2 Cha), or a [[Nagaji]] (Str and Cha).'),
                  ('Scores', 'Str 15, Dex 14, Con 12, Int 8, Wis 10, Cha 19 (17 + 2). Increases to Cha and Str.'),
                  ('Archetype', '[[Scaled Fist (Unchained)]]: Cha for class features, Dragon Style and the Dazzling Display line on the bonus list, '
                                'elemental fury at 3rd (in place of the 4th-level ki power), a breath weapon at 12th (in place of that ki power).'),
                  ('Feats', '[[Dragon Style]], [[Jabbing Style]], [[Dragon Ferocity]], [[Dazzling Display]], [[Shatter Defenses]], [[Dragon Roar]], '
                            '[[Pummeling Style]], [[Medusa\'s Wrath]].'),
                  ('Ki powers', '[[Sudden Speed]], [[Abundant Step]], [[Ki Hurricane]], [[Furious Defense]], [[Quivering Palm]], [[Elemental Burst]].'),
                  ('Style strikes', '[[Flying Kick]], [[Shattering Punch]], [[Spin Kick]], [[Leg Sweep]].'),
                  ('Skills', 'Intimidate, Acrobatics, and the social skills your Cha supports.')],
           levels=[(1, 'Power Attack, Weapon Focus (unarmed strike) (human), Dragon Style (bonus)'), (2, 'Dodge (bonus)'), (3, 'Jabbing Style; elemental fury'),
                   (4, 'Cha +1'), (5, 'Dragon Ferocity; style strike: Flying Kick'), (6, 'Dazzling Display (bonus); ki power: Sudden Speed'),
                   (7, 'Shatter Defenses'), (8, 'Ki power: Abundant Step'), (9, 'Iron Will; style strike: Shattering Punch'),
                   (10, 'Dragon Roar (bonus); ki power: Ki Hurricane'), (11, 'Improved Initiative'), (12, 'Draconic breath'),
                   (13, 'Pummeling Style; style strike: Spin Kick'), (14, "Medusa's Wrath (bonus); ki power: Furious Defense"),
                   (15, 'Improved Iron Will'), (16, 'Ki power: Quivering Palm'), (17, 'Pummeling Charge; style strike: Leg Sweep'),
                   (18, 'Improved Critical (unarmed strike) (bonus); ki power: Elemental Burst'), (19, 'Toughness'), (20, 'Capstone: Old Master')],
           items=[('Cloak or headband of Charisma', 'AC, ki and DCs'), ('[[Amulet of Mighty Fists]]', 'your weapon'), ('[[Belt of Giant Strength]]', 'Str 15 is low'),
                  ('[[Cloak of Resistance]]', 'Will (Wis 10 does not help)')],
           weak=['Will saves still use Wis, which you dumped: Iron Will and a cloak.', 'Str 15 is low for damage until belts and increases.',
                 'Dazzling Display costs a full round.'],
           eitr='Power Attack is free. Dazzling Display and Shatter Defenses are unchanged. Weapon Focus covers the close group.',
           classes=U)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Temple Sword', rating=3, tags=['melee', 'weapon'],
           pitch='A monk with a blade: the Unchained monk is proficient with every monk weapon, so a temple sword (trip, 19-20 critical) needs no '
                 'feat. Ascetic Style lets unarmed feats such as Dragon Style work with it, Ascetic Form lets it make style strikes, and Ascetic '
                 'Strike gives it your unarmed damage.',
           online='1st (Ascetic Style); strong at 7th (Ascetic Strike: unarmed damage on the sword).',
           round='Before the fight: enter Ascetic Style. Round 1-2+: flurry with the temple sword, with style strikes from 5th (Ascetic Form). '
                 'Improved Critical on a 17-20 threat range makes Rabbit Punch-style crits common.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 14, Con 14, Int 9, Wis 15, Cha 7.'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Weapon Focus]] (temple sword), [[Ascetic Style]], [[Ascetic Form]], [[Ascetic Strike]], [[Dragon Style]], '
                            '[[Dragon Ferocity]], [[Improved Critical]] (temple sword).'),
                  ('Ki powers', '[[Sudden Speed]], [[Elemental Fury]] (Ask Your GM), [[Abundant Step]], [[Ki Hurricane]], [[Furious Defense]], [[Quivering Palm]].'),
                  ('Style strikes', '[[Flying Kick]], [[Shattering Punch]], [[Spin Kick]], [[Leg Sweep]] (each needs Ascetic Form to work with the sword; '
                                    'each strike still names a kick or a fist).')],
           levels=[(1, 'Weapon Focus (temple sword), Ascetic Style (human), Dodge (bonus)'), (2, 'Combat Reflexes (bonus)'), (3, 'Power Attack'),
                   (4, 'Ki power: Sudden Speed'), (5, 'Ascetic Form; style strike: Flying Kick'), (6, 'Mobility (bonus); ki power: Elemental Fury'),
                   (7, 'Ascetic Strike'), (8, 'Ki power: Abundant Step'), (9, 'Dragon Style; style strike: Shattering Punch'),
                   (10, 'Improved Critical (temple sword) (bonus); ki power: Ki Hurricane'), (11, 'Dragon Ferocity'), (12, 'Ki power: One Touch'),
                   (13, 'Iron Will; style strike: Spin Kick'), (14, "Medusa's Wrath (bonus); ki power: Furious Defense"), (15, 'Improved Initiative'),
                   (16, 'Ki power: Quivering Palm'), (17, 'Improved Iron Will; style strike: Leg Sweep'), (18, 'Spring Attack (bonus); ki power: Diamond Soul'),
                   (19, 'Lightning Reflexes'), (20, 'Capstone: Old Master')],
           items=[('+1 [[Ki Focus]] temple sword', 'ki strike and Stunning Fist through the blade'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Headband of Inspired Wisdom]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Feats spent making the sword work like a fist.', 'Ki strike needs the ki focus property to work through the weapon.',
                 'Style strikes name kicks or fists: agree with the GM how Ascetic Form reads.'],
           eitr='Weapon Focus covers the whole monk weapon group. Power Attack is free. Ascetic Style still needs Weapon Focus.',
           ask=[ask['eitr']], classes=U)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Mantis Assassin', rating=3, tags=['striker', 'melee'],
           pitch='Sneak attack in every flurry: the Unchained monk of the mantis trades bonus feats after 1st for +1d6 sneak attack at 2nd, rising '
                 'to +5d6 at 18th, and its stuns also entangle and exhaust. Flank with the party rogue or fighter.',
           online='2nd (sneak attack); strong at 6th (debilitating blows) and 10th (+3d6).',
           round='Round 1: Flying Kick or sudden speed into a flank. Round 2+: flurry from the flank; every hit adds sneak attack. Stunning Fist '
                 'on the first hit: a stunned foe is also entangled afterwards, and denied its Dex to AC.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 14, Con 14, Int 9, Wis 15, Cha 7.'),
                  ('Archetype', '[[Monk of the Mantis (Unchained)]]: sneak attack in flurries in place of the bonus feats at 2nd, 6th, 10th, 14th '
                                'and 18th; debilitating blows in place of the 6th-, 10th- and 12th-level ki powers.'),
                  ('Feats', '[[Power Attack]], [[Jabbing Style]], [[Dragon Style]], [[Mantis Style]], [[Mantis Wisdom]], [[Mantis Torment]], '
                            '[[Improved Critical]] (unarmed strike).'),
                  ('Ki powers', '[[Sudden Speed]], [[Abundant Step]], [[Furious Defense]], [[Quivering Palm]], [[Ki Hurricane]], [[Diamond Soul]].'),
                  ('Style strikes', '[[Flying Kick]], [[Shattering Punch]], [[Leg Sweep]], [[Spin Kick]].')],
           levels=[(1, 'Power Attack, Jabbing Style (human), Dodge (bonus)'), (2, 'Sneak attack +1d6'), (3, 'Dragon Style'),
                   (4, 'Ki power: Sudden Speed'), (5, 'Mantis Style; style strike: Flying Kick'), (6, 'Sneak attack +2d6; debilitating blows'),
                   (7, 'Combat Reflexes'), (8, 'Ki power: Abundant Step'), (9, 'Mantis Wisdom; style strike: Shattering Punch'),
                   (10, 'Sneak attack +3d6'), (11, 'Mantis Torment'), (13, 'Weapon Focus (unarmed strike); style strike: Leg Sweep'),
                   (14, 'Sneak attack +4d6; ki power: Furious Defense'), (15, 'Iron Will'), (16, 'Ki power: Quivering Palm'),
                   (17, 'Improved Critical (unarmed strike); style strike: Spin Kick'), (18, 'Sneak attack +5d6; ki power: Ki Hurricane'),
                   (19, 'Improved Iron Will'), (20, 'Capstone: Old Master')],
           items=[('[[Amulet of Mighty Fists]]', 'hit'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Monk\'s Robe]]', 'one more Stunning Fist'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Sneak attack needs a flank or a foe denied its Dex; creatures immune to precision damage ignore it.', 'Five bonus feats and three ki '
                 'powers is a big price.', 'Works only in a flurry.'],
           eitr='Power Attack is free. Sneak attack is unchanged.',
           classes=U)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Qinggong Mystic', rating=3, tags=['caster', 'support'],
           pitch='A Wisdom monk who spends its ki powers on qinggong spell-like abilities: barkskin, scorching ray, shadow step and ki shout, plus '
                 'Extra Ki to fuel them and the Crane chain to stay alive.',
           online='4th (the first qinggong power); strong at 10th (shadow step) and 14th (ki shout).',
           round='Before the fight: barkskin (hours). Round 1: scorching ray from range, or close in and flurry. Round 2+: flurry while fighting '
                 'defensively (Crane Wing), and spend ki on a qinggong power when a foe is out of reach.',
           build=[('Race', '[[Human]], or an [[Aasimar]] or [[Samsaran]] for Wis.'),
                  ('Scores', 'Str 14, Dex 13, Con 14, Int 9, Wis 20 (18 + 2), Cha 7. Increases to Wis.'),
                  ('Archetype', 'None (an Unchained monk takes qinggong powers through [[Qinggong Power]]).'),
                  ('Feats', '[[Extra Ki]] (several times), [[Crane Style]], [[Crane Wing]], [[Snake Style]], [[Crane Riposte]].'),
                  ('Ki powers', '[[Qinggong Power]] four times ([[Barkskin]], [[Scorching Ray]], [[Shadow Step]], [[Ki Shout]]), '
                                '[[Abundant Step]], [[Diamond Soul]], [[Quivering Palm]], [[Insightful Wisdom]].'),
                  ('Style strikes', '[[Defensive Spin]], [[Shattering Punch]], [[Flying Kick]], [[Spin Kick]].')],
           levels=[(1, 'Improved Initiative, Toughness (human), Dodge (bonus)'), (2, 'Combat Reflexes (bonus)'), (3, 'Extra Ki'),
                   (4, 'Ki power: Qinggong Power (barkskin)'), (5, 'Crane Style; style strike: Defensive Spin'),
                   (6, 'Mobility (bonus); ki power: Qinggong Power (scorching ray)'), (7, 'Crane Wing'), (8, 'Ki power: Abundant Step'),
                   (9, 'Extra Ki; style strike: Shattering Punch'), (10, "Medusa's Wrath (bonus); ki power: Qinggong Power (shadow step)"),
                   (11, 'Iron Will'), (12, 'Ki power: Diamond Soul'), (13, 'Snake Style; style strike: Flying Kick'),
                   (14, 'Snatch Arrows (bonus); ki power: Qinggong Power (ki shout)'), (15, 'Improved Iron Will'), (16, 'Ki power: Quivering Palm'),
                   (17, 'Extra Ki; style strike: Spin Kick'), (18, 'Spring Attack (bonus); ki power: Insightful Wisdom'), (19, 'Crane Riposte'),
                   (20, 'Capstone: Ki Sage (two more ki powers, +4 ki)')],
           items=[('[[Headband of Inspired Wisdom]]', 'ki, AC and DCs'), ('[[Ki Mat]]', 'regain ki'), ('[[Bracers of Armor]]', 'AC'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Str 14: weak flurries.', 'The qinggong list and which powers your GM allows are Ask Your GM.', 'Every power competes for the same ki pool.'],
           eitr='No change to ki powers. Dodge includes Mobility.',
           ask=[ask['qinggong']], classes=U)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Zen Archer', rating=5, tags=['ranged', 'striker', 'core'],
           pitch='The best Core monk: flurry with a bow, Wisdom to hit from 3rd, Weapon Focus, Weapon Specialization and Point-Blank Master free, '
                 'and archery feats as bonus feats. Ki arrows give your arrows unarmed strike dice; trick shot ignores cover from 11th.',
           online='3rd (Wis to hit, Point-Blank Master); strong at 6th (Weapon Specialization, Improved Precise Shot) and 11th (trick shot).',
           round='Round 1-2+: flurry with your bow (Rapid Shot and Manyshot don\'t work in a flurry). Spend 1 ki for one more arrow, 1 ki for ki '
                 'arrows, and from 11th 1 to 3 ki to ignore concealment or cover. Reflexive shots from 9th let you make attacks of opportunity.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 14, Dex 13, Con 14, Int 9, Wis 20 (18 + 2), Cha 7. Str 14 for a composite bow\'s strength rating; increases to Wis.'),
                  ('Archetype', '[[Zen Archer]] (Core monk). It can be combined with [[Qinggong Monk]] for the abilities zen archer keeps (Ask Your GM '
                                'for the Unchained monk).'),
                  ('Feats', 'The zen archer column: [[Point-Blank Shot]], [[Precise Shot]], [[Deadly Aim]], [[Improved Precise Shot]], [[Clustered Shots]], '
                            '[[Pinpoint Targeting]], [[Improved Critical]] (composite longbow).'),
                  ('BAB', 'Core 3/4 BAB: +1 at 2nd, +6 at 8th, +8 at 11th. Deadly Aim waits for 3rd, Clustered Shots for 9th, Improved Critical for 11th. '
                          'Flurry uses monk level as BAB.')],
           levels=[(1, 'Improved Initiative, Toughness (human), Point-Blank Shot (bonus), Perfect Strike (free)'),
                   (2, 'Precise Shot (bonus), Weapon Focus (composite longbow) (free)'), (3, 'Deadly Aim, Point-Blank Master (free); zen archery'),
                   (4, 'Ki pool; Wis +1'), (5, 'Iron Will; ki arrows'), (6, 'Improved Precise Shot (bonus), Weapon Specialization (composite longbow) (free)'),
                   (7, 'Combat Reflexes'), (8, 'Third flurry attack'), (9, 'Clustered Shots; reflexive shot'), (10, 'Pinpoint Targeting (bonus)'),
                   (11, 'Improved Critical (composite longbow); trick shot'), (13, 'Improved Iron Will'), (14, 'Shot on the Run (bonus)'),
                   (15, 'Lightning Reflexes'), (17, 'Critical Focus; ki focus bow'), (18, 'Snatch Arrows (bonus)'), (19, 'Staggering Critical'),
                   (20, 'Capstone: Perfect Body, Flawless Mind')],
           items=[('+1 [[Adaptive]] composite longbow', 'Str to damage'), ('[[Headband of Inspired Wisdom]]', 'attack and AC'),
                  ('[[Efficient Quiver]]', 'special arrows'), ('[[Bracers of Falcon\'s Aim]]', 'criticals'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Core 3/4 BAB for feats; flurry fixes only full attacks.', 'Rapid Shot and Manyshot don\'t work in a flurry.', 'Loses Stunning Fist, '
                 'evasion and improved evasion.'],
           eitr='No Core monk errata. Deadly Aim is removed (Risky Strike works with bows); Precise Shot comes before Point-Blank Shot. The zen '
                'archer list is printed as is; agree replacements for removed feats.',
           ask=[ask['unchained'], ask['eitr']], classes=C, sequence=C, lost=['Stunning Fist'],
           granted=['Perfect Strike', 'Weapon Focus', 'Weapon Specialization', 'Point-Blank Master'])

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Maneuver Master', rating=4, tags=['controller', 'core'],
           pitch='A Core monk who flurries maneuvers: one extra combat maneuver in every full attack at monk level as BAB, two from 8th, three from '
                 '15th, and every Improved, Greater and Strike maneuver feat as a bonus feat. Trip, dirty trick and bull rush in one round.',
           online='1st (flurry of maneuvers, Improved Trip); strong at 6th (Greater Trip) and 11th (two maneuvers as a standard action).',
           round='Round 1-2+: full attack with one (later two or three) extra maneuvers: trip, then dirty trick (blind), then attack the prone, '
                 'blind foe. Reliable maneuver (1 ki) rolls a key maneuver twice.',
           build=[('Race', '[[Human]], or a [[Hobgoblin]] (+1/4 on grapple and trip checks as the favored class bonus).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 13, Wis 14, Cha 7.'),
                  ('Archetype', '[[Maneuver Master]] (Core monk). Loses flurry of blows, still mind, slow fall, purity of body, diamond body and quivering palm.'),
                  ('Feats', '[[Combat Expertise]], [[Improved Trip]], [[Improved Dirty Trick]], [[Greater Trip]], [[Vicious Stomp]], [[Tripping Strike]], '
                            '[[Greater Dirty Trick]], [[Ki Throw]].'),
                  ('BAB', 'Core 3/4 BAB for feats: Power Attack at 7th here, Greater Dirty Trick at 11th (BAB +6 by 8th). Maneuver training (3rd) '
                          'uses monk level for CMB.')],
           levels=[(1, 'Combat Expertise, Improved Initiative (human), Improved Trip (bonus)'), (2, 'Improved Dirty Trick (bonus)'),
                   (3, 'Combat Reflexes; maneuver training'), (4, 'Reliable maneuver; Str +1'), (5, 'Vicious Stomp; meditative maneuver'),
                   (6, 'Greater Trip (bonus)'), (7, 'Power Attack'), (8, 'Second extra maneuver'), (9, 'Ki Throw'), (10, 'Tripping Strike (bonus)'),
                   (11, 'Greater Dirty Trick; sweeping maneuver'), (13, 'Improved Bull Rush'), (14, 'Greater Bull Rush (bonus)'), (15, 'Improved Ki Throw; third extra maneuver'),
                   (17, 'Iron Will'), (18, 'Improved Disarm (bonus)'), (19, 'Improved Iron Will'), (20, 'Capstone: Perfect self or Old Dog, New Tricks')],
           items=[('[[Belt of Giant Strength]]', 'CMB'), ('[[Headband of Inspired Wisdom]]', 'AC and meditative maneuver'), ('[[Amulet of Mighty Fists]]', 'damage'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Fewer damaging attacks than a flurry monk.', 'Big, flying or legless foes resist maneuvers.', 'Int 13 costs AC.'],
           eitr='No Core monk errata. Deft Maneuvers replaces Improved Trip, Dirty Trick and Combat Expertise; Powerful Maneuvers replaces Improved Bull '
                'Rush. Many bonus picks collapse into two feats: agree how the archetype\'s "any Improved maneuver feat" reads.',
           ask=[ask['eitr']], classes=C, sequence=C)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Tetori Wrestler', rating=3, tags=['grappler', 'core'],
           pitch='A Core wrestler: monk level as BAB for grapple CMB and CMD, free grapple feats at every bonus feat level, grab on unarmed strikes '
                 'at 8th and constrict at 15th. Pin the caster and keep it pinned.',
           online='1st (Improved Grapple, monk level for grapple CMB); strong at 8th (grab) and 15th (constrict).',
           round='Round 1: hit with an unarmed strike; from 8th, grab starts a grapple for 1 or 2 ki. Round 2+: pin, then Stunning Pin; from 15th '
                 'every successful grapple check deals unarmed damage.',
           build=[('Race', '[[Human]], or a [[Half-Orc]] (+1 CMD against grapples as the favored class bonus).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 14, Con 14, Int 9, Wis 15, Cha 7.'),
                  ('Archetype', '[[Tetori]] (Core monk): Improved Grapple, Stunning Pin, Greater Grapple, Pinning Knockout, Chokehold and Neckbreaker '
                                'as bonus feats (whether the text waives their prerequisites is Ask Your GM). Loses flurry of blows.'),
                  ('Feats', '[[Kraken Style]], [[Power Attack]], [[Rapid Grappler]], [[Grabbing Style]], [[Kraken Wrack]].'),
                  ('BAB', 'Core 3/4 BAB: Power Attack at 5th here, Grabbing Style needs BAB +6 without flurry (8th), so it comes at 11th.')],
           levels=[(1, 'Improved Initiative, Toughness (human), Improved Grapple (bonus)'), (2, 'Stunning Pin (bonus)'), (3, 'Kraken Style'),
                   (4, 'Counter-grapple; Str +1'), (5, 'Power Attack; break free'), (6, 'Greater Grapple (bonus)'), (7, 'Iron Will'),
                   (8, 'Grab'), (9, 'Rapid Grappler; inescapable grasp'), (10, 'Pinning Knockout (bonus)'), (11, 'Grabbing Style'),
                   (13, 'Kraken Wrack; form lock'), (14, 'Chokehold (bonus)'), (15, 'Improved Iron Will; constrict'), (17, 'Weapon Focus (unarmed strike)'),
                   (18, 'Neckbreaker (bonus)'), (19, 'Improved Critical (unarmed strike); iron body'), (20, 'Capstone: perfect self')],
           items=[('[[Belt of Giant Strength]]', 'CMB'), ('[[Headband of Inspired Wisdom]]', 'Kraken damage and AC'), ('[[Monk\'s Robe]]', 'AC and damage'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['No flurry: one attack and a grapple a round.', 'One foe at a time; freedom of movement stops you (inescapable grasp suppresses it from 9th).',
                 'Neckbreaker\'s prerequisites (Heal 12, Bonebreaker, Jawbreaker) may not be waived.'],
           eitr='No Core monk errata. Unarmed Combatant includes Improved Grapple; agree a replacement for the 1st-level bonus feat.',
           ask=[ask['eitr']], classes=C, sequence=C)

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Sohei Guardian', rating=4, tags=['melee', 'weapon', 'core'],
           pitch='A Core monk soldier: all simple and martial weapons and light armor (you can flurry in it, without the AC bonus), always acting '
                 'in the surprise round with +1/2 level initiative, a ki weapon bonus up to +5, and fighter weapon training from 6th.',
           online='1st (initiative, proficiencies); strong at 6th (weapon training) and 7th (Ascetic Style feats on a temple sword).',
           round='Round 1: you act first and in the surprise round: flurry with the temple sword. Round 2+: flurry with ki weapon (+1 to +5 for 1 ki) '
                 'and weapon training bonuses.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 14, Con 14, Int 9, Wis 15, Cha 7.'),
                  ('Archetype', '[[Sohei]] (Core monk). Weapon training in monk weapons covers the temple sword; flurry and ki strike work with any weapon '
                                'you have weapon training in. Loses Stunning Fist and unarmed damage growth.'),
                  ('Feats', '[[Weapon Focus]] (temple sword), [[Power Attack]], [[Ascetic Style]], [[Ascetic Form]], [[Ascetic Strike]], '
                            '[[Dragon Style]], [[Critical Focus]], [[Staggering Critical]]. Mounted feats are also on your bonus list.'),
                  ('BAB', 'Core 3/4 BAB: Weapon Focus and Power Attack wait for 3rd and 5th here, Critical Focus for 17th (BAB +9 at 12th), Staggering '
                          'Critical for 19th (BAB +13 at 18th).')],
           levels=[(1, 'Improved Initiative, Toughness (human), Dodge (bonus); devoted guardian'), (2, 'Combat Reflexes (bonus)'),
                   (3, 'Weapon Focus (temple sword)'), (4, 'Ki weapon +1; Str +1'), (5, 'Power Attack'), (6, 'Mobility (bonus); weapon training (monk weapons)'),
                   (7, 'Ascetic Style'), (9, 'Ascetic Form'), (10, 'Improved Critical (temple sword) (bonus)'), (11, 'Ascetic Strike'),
                   (13, 'Dragon Style'), (14, "Medusa's Wrath (bonus)"), (15, 'Iron Will'), (17, 'Critical Focus'), (18, 'Spring Attack (bonus)'),
                   (19, 'Staggering Critical'), (20, 'Capstone: initiative roll is a natural 20; Old Master')],
           items=[('+1 temple sword, later [[Ki Focus]]', 'ki strike through it'), ('[[Mithral]] chain shirt', 'light armor (no AC bonus in it)'),
                  ('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No Stunning Fist, so no Dragon Ferocity or Medusa\'s Wrath setup from stuns.', 'Armor ends your AC bonus; choose armor or Wis AC.',
                 'Core 3/4 BAB for feats.'],
           eitr='No Core monk errata. Weapon Focus covers the monk weapon group; Power Attack is free.',
           ask=[ask['eitr']], classes=C, sequence=C, lost=['Stunning Fist'])
