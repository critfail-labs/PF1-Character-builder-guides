"""Barbarian tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Barbarian: full BAB (BAB +6 at 6th, +11 at 11th, +16 at 16th). Feats at odd levels (a human adds one at 1st); rage powers at 2nd and every
even level; ability increases at 4th, 8th, 12th, 16th and 20th. Every array was checked with tools/tools_pointbuy.py (25 points before racial
modifiers). Rage power levels and prerequisites are from each power's text in builder-ref; archetype facts from each archetype's text.
Rage powers in level lines are written in lower case so the feat checks don't read them as feats (disruptive and spellbreaker are also feats).
"""

U = [['Barbarian (Unchained)', 20]]
C = [['Barbarian', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fifteen ways to play a barbarian, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, rage powers, feats and items, then a level table. Use it with the rated chapters: '
        'every linked name goes to its rating. Paths assume 25-point buy, official rules and the Unchained barbarian (the Gambit default, R0004) '
        'unless they say Core; scores include racial modifiers. Rage powers in the level tables are in lower case. The teal EitR line says what '
        'changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Two-Handed Raider', rating=5, tags=['melee', 'striker', 'default'],
           pitch='The plain, brutal barbarian: a greatsword, Power Attack and [[Powerful Stance]], charging into the biggest foe every fight. '
                 'Unchained rage adds +2 to hit and damage and a cushion of temporary hit points, and [[Superstition]] makes you hard to stop '
                 'with spells.',
           online='1st (rage and Power Attack); strong at 6th (two attacks), 8th (bleeding blow) and 11th (greater rage).',
           round='Round 1: rage (free) and charge, or move up, take powerful stance (a move action) and attack. Round 2+: full attack with Power '
                 'Attack. End the rage the moment the fight ends to save rounds.',
           build=[('Race', '[[Half-Orc]] (+1 round of rage a level, orc ferocity) or [[Human]] (a bonus feat).'),
                  ('Scores', 'Str 20 (18 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 8. Every increase to Str.'),
                  ('Archetype', 'None. [[Titan Mauler]] (path 12) or [[Invulnerable Rager]] (path 5) fit without changing the plan.'),
                  ('Rage powers', '[[Powerful Stance]], [[Superstition]], [[Knockback]], [[Bleeding Blow]], [[Increased Damage Reduction]], '
                                  '[[Mighty Swing]], [[Internal Fortitude]], [[Fearless Rage]], [[Witch Hunter]].'),
                  ('Feats', 'The two-handed column of the feat plans: [[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Improved '
                            'Initiative]], [[Improved Critical]], [[Critical Focus]], [[Staggering Critical]], [[Raging Brutality]].')],
           levels=[(1, 'Power Attack; rage'), (2, 'powerful stance; uncanny dodge'), (3, 'Furious Focus'), (4, 'superstition; Str +1'),
                   (5, 'Weapon Focus (greatsword)'), (6, 'knockback'), (7, 'Improved Initiative; DR 1/—'), (8, 'bleeding blow'),
                   (9, 'Improved Critical (greatsword)'), (10, 'increased damage reduction'), (11, 'Critical Focus; greater rage'),
                   (12, 'mighty swing'), (13, 'Staggering Critical'), (14, 'internal fortitude'), (15, 'Raging Brutality'),
                   (16, 'fearless rage'), (17, 'Iron Will; tireless rage'), (18, 'witch hunter'), (19, 'Sickening Critical'),
                   (20, 'Capstone: mighty rage')],
           items=[('[[Furious]] greatsword', '+2 enhancement while raging'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Amulet of Natural Armor]]', 'AC lost to rage'), ('[[Boots of Speed]]', 'an extra attack')],
           weak=['Low AC in rage and a weak Will outside it: buy a cloak early.', 'Flyers and foes out of reach: carry javelins or a bow, and '
                 'look for [[Winged Boots]].', 'Rounds of rage run out in long days; end every rage as soon as the fight is over.'],
           eitr='Power Attack is removed (Risky Strike is free), so take Improved Initiative at 1st and move every feat up a slot. Furious Focus '
                'and Raging Brutality name Power Attack: agree they work with Risky Strike. Weapon Focus and Improved Critical cover all heavy blades.',
           ask=[ask['eitr']], classes=U)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Pouncing Beast', rating=5, tags=['melee', 'striker', 'natural weapons'],
           pitch='Claws, a bite and the beast totem: from 10th you full attack at the end of every charge. [[Beast Totem, Lesser]] gives two '
                 'claws at 2nd, [[Animal Fury]] a bite, [[Beast Totem]] natural armor at 6th and [[Beast Totem, Greater]] pounce at 10th. '
                 'No weapon to lose, and every natural attack gets rage and Power Attack.',
           online='2nd (claws); strong at 6th (natural armor) and 10th (pounce).',
           round='Round 1: rage and charge: from 10th, a full attack with both claws and the bite. Round 2+: full attack, or charge the next foe. '
                 'Use Improved Initiative to get the charge in first.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 14, Con 15, Int 10, Wis 12, Cha 8. Increases to Str.'),
                  ('Archetype', 'None, or [[Savage Barbarian]] for natural armor and dodge AC without armor.'),
                  ('Rage powers', '[[Beast Totem, Lesser]], [[Animal Fury]], [[Superstition]], [[Beast Totem]], [[Internal Fortitude]], '
                                  '[[Beast Totem, Greater]], [[Increased Damage Reduction]], [[Fearless Rage]], [[Clear Mind]].'),
                  ('Feats', 'The beast column of the feat plans: [[Power Attack]], [[Extra Rage Power]], [[Improved Natural Attack]], '
                            '[[Multiattack]], [[Rending Claws]], [[Eldritch Claws]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human)'), (2, 'beast totem, lesser (two claws)'), (3, 'Extra Rage Power: animal fury'),
                   (4, 'superstition; Str +1'), (5, 'Improved Natural Attack (claw)'), (6, 'beast totem (natural armor)'), (7, 'Iron Will'),
                   (8, 'internal fortitude'), (9, 'Multiattack'), (10, 'beast totem, greater (pounce)'), (11, 'Rending Claws; greater rage'),
                   (12, 'increased damage reduction'), (13, 'Eldritch Claws'), (14, 'fearless rage'), (15, 'Raging Brutality'),
                   (16, 'clear mind'), (17, 'Improved Iron Will'), (18, 'increased damage reduction'), (19, 'Toughness'), (20, 'Capstone: mighty rage')],
           items=[('[[Amulet of Mighty Fists]]', 'enhancement on every natural attack'), ('[[Amulet of Natural Armor]]', 'stacks with the totem'),
                  ('[[Belt of Giant Strength]]', 'damage'), ('[[Bracers of Armor]]', 'AC without armor'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Pounce needs a clear charge lane; difficult terrain and allies in the way stop it.', 'The amulet of mighty fists costs more than '
                 'a weapon, so your attacks trail at mid levels.', 'Natural attacks need cold iron, silver and adamantine answers: Eldritch Claws helps.'],
           eitr='Power Attack is removed (Risky Strike is free, and its bonus is halved on secondary natural attacks). Natural attacks always count '
                'as finesse weapons. Take Improved Natural Attack at 1st instead.',
           ask=[ask['eitr']], classes=U)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Terror', rating=4, tags=['melee', 'control', 'fear'],
           pitch='You make foes afraid and then cut them down. Unchained [[Intimidating Glare]] demoralizes an adjacent foe with Strength as a move '
                 'action and keeps it shaken all rage; [[Cornugon Smash]] demoralizes on every Power Attack hit, [[Shatter Defenses]] leaves '
                 'shaken foes flat-footed, and [[Terrifying Howl]] panics them at 8th.',
           online='2nd (glare); strong at 7th (Cornugon Smash) and 9th (Shatter Defenses).',
           round='Round 1: rage and charge. Round 2+: full attack with Power Attack; each hit demoralizes (Cornugon Smash), and shaken foes are '
                 'flat-footed against you. From 8th, howl (a standard action) when three or more foes are shaken.',
           build=[('Race', '[[Half-Orc]] (+2 Intimidate) or [[Human]].'),
                  ('Scores', 'Str 20 (18 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 8. Intimidate ranks every level.'),
                  ('Archetype', 'None, or [[Scarred Rager]] for a bigger Intimidate bonus and fear DCs.'),
                  ('Rage powers', '[[Intimidating Glare]], [[Powerful Stance]], [[Superstition]], [[Terrifying Howl]], [[Increased Damage '
                                  'Reduction]], [[Internal Fortitude]], [[Fearless Rage]], [[Witch Hunter]].'),
                  ('Feats', '[[Power Attack]], [[Weapon Focus]], [[Dazzling Display]], [[Cornugon Smash]], [[Shatter Defenses]], [[Hurtful]], '
                            '[[Improved Critical]], [[Critical Focus]].')],
           levels=[(1, 'Power Attack'), (2, 'intimidating glare'), (3, 'Weapon Focus (greataxe)'), (4, 'powerful stance; Str +1'),
                   (5, 'Dazzling Display'), (6, 'superstition'), (7, 'Cornugon Smash (Intimidate 7 ranks)'), (8, 'terrifying howl'),
                   (9, 'Shatter Defenses'), (10, 'increased damage reduction'), (11, 'Hurtful; greater rage'), (12, 'internal fortitude'),
                   (13, 'Improved Critical (greataxe)'), (14, 'fearless rage'), (15, 'Critical Focus'), (16, 'witch hunter'),
                   (17, 'Staggering Critical'), (19, 'Iron Will'), (20, 'Capstone: mighty rage')],
           items=[('[[Furious]] greataxe', 'damage'), ('[[Belt of Giant Strength]]', 'damage and Intimidate through glare'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Courageous]]', 'fear saves for you')],
           weak=['Mindless creatures and anything immune to fear ignore half your tricks.', 'Demoralize stacks only to frightened, never panicked, '
                 'except through terrifying howl.'],
           eitr='Power Attack is removed (Risky Strike is free); Cornugon Smash and Hurtful name it, so agree they work with Risky Strike. Weapon '
                'Focus covers all axes, so Dazzling Display works with any axe.',
           ask=[ask['eitr']], classes=U)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Spell-Breaker', rating=4, tags=['melee', 'defense', 'anti-caster'],
           pitch='The caster\'s nightmare. [[Superstition]] adds a growing bonus on saves against spells, [[Witch Hunter]] adds damage against '
                 'anything that casts, [[Disruptive]] makes casting near you hard, and [[Eater of Magic]] turns failed saves into healing. A '
                 'dwarf\'s hardy trait stacks on top.',
           online='2nd (superstition); strong at 8th (disruptive) and 10th (eater of magic).',
           round='Round 1: rage and charge the enemy caster. Round 2+: full attack; casters next to you must cast defensively against a high DC or '
                 'provoke. Stand between the caster and your party.',
           build=[('Race', '[[Dwarf]] (+2 on saves against spells, stability, Con and Wis).'),
                  ('Scores', 'Str 17, Dex 13, Con 18 (16 + 2), Int 10, Wis 13 (11 + 2), Cha 6 (8 – 2). Increases to Str.'),
                  ('Archetype', 'None, or [[Superstitious]] for initiative, surprise-round AC and senses in place of DR.'),
                  ('Rage powers', '[[Superstition]], [[Witch Hunter]], [[Powerful Stance]], [[Disruptive]], [[Eater of Magic]], [[Increased '
                                  'Damage Reduction]], [[Internal Fortitude]], [[Fearless Rage]], [[Clear Mind]].'),
                  ('Feats', '[[Power Attack]], [[Iron Will]], [[Improved Initiative]], [[Improved Iron Will]], [[Combat Reflexes]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Staggering Critical]].')],
           levels=[(1, 'Power Attack'), (2, 'superstition'), (3, 'Iron Will'), (4, 'witch hunter; Str +1'), (5, 'Improved Initiative'),
                   (6, 'powerful stance'), (7, 'Combat Reflexes'), (8, 'disruptive'), (9, 'Improved Iron Will'), (10, 'eater of magic'),
                   (11, 'Weapon Focus (greataxe); greater rage'), (12, 'increased damage reduction'), (13, 'Improved Critical (greataxe)'),
                   (14, 'internal fortitude'), (15, 'Critical Focus'), (16, 'fearless rage'), (17, 'Staggering Critical'), (18, 'clear mind'),
                   (19, 'Great Fortitude'), (20, 'Capstone: Unstoppable (DR and energy resistance)')],
           items=[('[[Cloak of Resistance]]', 'stacks with everything'), ('[[Headband of Inspired Wisdom]]', 'Will'),
                  ('[[Ring of Freedom of Movement]]', 'no hold person'), ('[[Belt of Giant Strength]]', 'damage')],
           weak=['Unchained superstition makes you save against your allies\' spells too, so healing and buffs can fail. Take potions.',
                 'A dwarf is slow (20 ft.); fast movement brings you to 30 ft.'],
           eitr='Power Attack is removed (Risky Strike is free). Weapon Focus covers all axes.', classes=U)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Invulnerable Wall', rating=4, tags=['melee', 'defense', 'tank'],
           pitch='A glaive, Combat Reflexes and DR that grows every two levels. The [[Invulnerable Rager]] gets DR/— equal to half its level from '
                 '2nd; [[Guarded Stance]], [[Reflexive Dodge]] and [[Protect Vitals]] stack dodge AC on top, and reach plus [[Step Up]] keeps '
                 'foes off your casters.',
           online='2nd (DR 1/— and guarded stance); strong at 6th (DR 3/—) and 10th (DR 5/—).',
           round='Round 1: rage and take guarded stance (a move action), then step into position. Round 2+: full attack; take an attack of '
                 'opportunity on anything that walks past.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Dwarf]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 16, Int 10, Wis 11, Cha 8. Increases to Str or Con.'),
                  ('Archetype', '[[Invulnerable Rager]]: loses uncanny dodge, improved uncanny dodge, damage reduction and trap sense. '
                                '[[Increased Damage Reduction]] doesn\'t add to its DR (official FAQ).'),
                  ('Rage powers', '[[Guarded Stance]], [[Superstition]], [[Reflexive Dodge]], [[Protect Vitals]], [[Internal Fortitude]], '
                                  '[[Quick Reflexes]], [[Unexpected Strike]], [[Fearless Rage]], [[Clear Mind]], [[Flesh Wound]].'),
                  ('Feats', '[[Power Attack]], [[Combat Reflexes]], [[Toughness]], [[Step Up]], [[Iron Will]], [[Improved Initiative]], '
                            '[[Weapon Focus]], [[Improved Critical]].')],
           levels=[(1, 'Power Attack, Combat Reflexes (human)'), (2, 'guarded stance; DR 1/—'), (3, 'Toughness'), (4, 'superstition; Str +1'),
                   (5, 'Step Up'), (6, 'reflexive dodge'), (7, 'Iron Will'), (8, 'protect vitals'), (9, 'Improved Initiative'),
                   (10, 'internal fortitude; DR 5/—'), (11, 'Weapon Focus (glaive); greater rage'), (12, 'quick reflexes'),
                   (13, 'Improved Critical (glaive)'), (14, 'unexpected strike'), (15, 'Critical Focus'), (16, 'fearless rage'),
                   (17, 'Improved Iron Will'), (18, 'clear mind'), (19, 'Staggering Critical'), (20, 'flesh wound; DR 10/—; capstone: mighty rage')],
           items=[('[[Mithral]] breastplate', 'AC with fast movement'), ('[[Ring of Protection]]', 'AC in rage'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Belt of Physical Might]]', 'Str and Con')],
           weak=['DR/— doesn\'t stop energy or spells: superstition is your answer to casters.', 'You have no uncanny dodge, so you can be flanked '
                 'and caught flat-footed.'],
           eitr='Power Attack is removed (Risky Strike is free). Weapon Focus and Improved Critical cover all polearms.', classes=U)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Battlefield Bully', rating=4, tags=['melee', 'control', 'maneuvers'],
           pitch='Push, slam and throw foes around. [[Knockback]] makes a bull rush in place of a melee attack once a round with no attack of '
                 'opportunity, [[Strength Stance]] adds to every maneuver, and [[Raging Throw]] slams foes into walls and each other. Herd the '
                 'enemy into the party\'s area spells or off a ledge.',
           online='1st (Improved Bull Rush for a human); strong at 4th (knockback) and 9th (Raging Throw).',
           round='Round 1: rage, take strength stance and move up. Round 2+: full attack, replacing one attack with a knockback bull rush into an '
                 'ally\'s reach or a wall.',
           build=[('Race', '[[Human]] (Power Attack and Improved Bull Rush at 1st).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 14, Con 15, Int 10, Wis 12, Cha 8. Increases to Str.'),
                  ('Archetype', 'None, or [[Brutal Pugilist]] for maneuver bonuses at 3rd.'),
                  ('Rage powers', '[[Strength Stance]], [[Knockback]], [[Superstition]], [[Internal Fortitude]], [[Increased Damage Reduction]], '
                                  '[[Mighty Swing]], [[Fearless Rage]], [[Witch Hunter]], [[Clear Mind]].'),
                  ('Feats', '[[Power Attack]], [[Improved Bull Rush]], [[Improved Initiative]], [[Combat Reflexes]], [[Greater Bull Rush]], '
                            '[[Raging Throw]], [[Bull Rush Strike]].')],
           levels=[(1, 'Power Attack, Improved Bull Rush (human)'), (2, 'strength stance'), (3, 'Improved Initiative'), (4, 'knockback; Str +1'),
                   (5, 'Combat Reflexes'), (6, 'superstition'), (7, 'Greater Bull Rush'), (8, 'internal fortitude'), (9, 'Raging Throw'),
                   (10, 'increased damage reduction'), (11, 'Bull Rush Strike; greater rage'), (12, 'mighty swing'), (13, 'Iron Will'),
                   (14, 'fearless rage'), (15, 'Improved Critical (greatsword)'), (16, 'witch hunter'), (17, 'Improved Iron Will'),
                   (18, 'increased damage reduction'), (19, 'Toughness'), (20, 'clear mind; capstone: mighty rage')],
           items=[('[[Impact]] weapon', 'bull rush bonus and bigger damage'), ('[[Belt of Giant Strength]]', 'CMB'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Huge and bigger foes have high CMD; pick targets your size or one size larger.', 'Bull rushes need space behind the foe.'],
           eitr='Power Attack and Improved Bull Rush are removed: Risky Strike is free and Powerful Maneuvers covers bull rush, overrun and '
                'sunder. Raging Throw, Greater Bull Rush and Bull Rush Strike name the removed feats: agree with the GM that Powerful Maneuvers '
                'meets them.', ask=[ask['eitr']], classes=U)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Mad Dog', rating=4, tags=['melee', 'companion'],
           pitch='You and your beast fight as a pack. The [[Mad Dog]] gets an animal companion at full barbarian level from 1st, +4 flanking with '
                 'it, and a companion drag at 5th; with [[Ferocious Beast]] it rages beside you. Rage comes late (4th), and you trade five rage '
                 'powers for the companion.',
           online='1st (the companion); strong at 4th (rage) and 7th (a big wolf or cat).',
           round='Round 1: the companion moves to flank while you charge. Round 2+: full attacks from both sides of the foe, with +4 for '
                 'flanking. From 5th, command a drag to pull a foe to you as a swift action.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 12. Handle Animal ranks every level.'),
                  ('Archetype', '[[Mad Dog]]: loses the rage powers at 2nd, 6th, 10th, 14th and 18th, uncanny dodge, improved uncanny dodge '
                                'and indomitable will. Rage works as barbarian level –3.'),
                  ('Companion', 'A wolf (trip) or a big cat. Teach it the combat tricks first.'),
                  ('Rage powers', '[[Ferocious Beast]] (Core only), [[Ferocious Beast, Greater]], [[Powerful Stance]], [[Increased Damage '
                                  'Reduction]], [[Internal Fortitude]].'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Weapon Focus]], [[Iron Will]], [[Improved Critical]], '
                            '[[Critical Focus]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human); companion'), (2, 'pack tactics (+4 flanking)'), (3, 'Weapon Focus (greatsword)'),
                   (4, 'rage; ferocious beast; Str +1'), (5, 'Iron Will; ferocious fetch'), (7, 'Toughness'), (8, 'ferocious beast, greater'),
                   (9, 'Improved Critical (greatsword)'), (10, 'DR 1/— for you and the companion'), (11, 'Critical Focus'),
                   (12, 'powerful stance'), (13, 'Staggering Critical'), (14, 'throat cutter'), (15, 'Improved Iron Will'),
                   (16, 'increased damage reduction'), (17, 'Great Fortitude'), (19, 'Sickening Critical'), (20, 'internal fortitude; capstone: mighty rage')],
           items=[('[[Amulet of Mighty Fists]]', 'for the companion'), ('[[Barding]]', 'armor for the companion'),
                  ('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Ferocious beast costs extra rounds of rage each round, and rage comes 3 levels late.', 'A dead companion leaves you a weak '
                 'barbarian until it is replaced.', 'Running two creatures slows play: decide the companion\'s action before your turn.'],
           eitr='Power Attack is removed (Risky Strike is free). The EitR companion feat list applies to the companion.',
           ask=[ask['unchained'], ask['companion']], classes=U)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Mammoth Rider', rating=3, tags=['mounted', 'companion', 'multiclass'],
           pitch='Ride a mastodon into battle. A mad dog\'s horse carries you through the early levels with a lance; at 11th the [[Mammoth Rider]] '
                 'prestige class turns your companion into a Huge steed with up to +10 Str and reach, and its levels keep the companion growing.',
           online='1st (mounted charges); strong at 11th (gigantic steed) and 15th.',
           round='Round 1: rage and make a mounted charge with the lance (Spirited Charge doubles the damage). Round 2+: charge again with Ride-By '
                 'Attack, or full attack from the saddle while the steed attacks too.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 12. Ranks in Handle Animal and Ride every level, Survival to 5.'),
                  ('Archetype', '[[Mad Dog]] for barbarian 1 to 10 (a horse at full level from 1st).'),
                  ('Prestige class', '[[Mammoth Rider]] 1 to 10 from 11th: BAB +6, Handle Animal and Ride 9 ranks, Survival 5 ranks, and a '
                                     'companion with 6 Hit Dice, all met at 10th.'),
                  ('Feats', '[[Mounted Combat]], [[Power Attack]], [[Ride-By Attack]], [[Spirited Charge]], [[Weapon Focus]], [[Iron Will]].')],
           levels=[(1, 'Mounted Combat, Power Attack (human); a horse'), (3, 'Ride-By Attack'), (4, 'rage; ferocious beast'), (5, 'Spirited Charge'),
                   (7, 'Weapon Focus (lance)'), (8, 'ferocious beast, greater'), (9, 'Improved Critical (lance)'), (10, 'DR 1/—'),
                   (11, 'Mammoth Rider 1: gigantic steed; Critical Focus'), (13, 'Iron Will'), (15, 'Staggering Critical'),
                   (17, 'Improved Iron Will'), (19, 'Toughness'), (20, 'Mammoth Rider 10')],
           items=[('[[Barding]]', 'for the steed'), ('[[Amulet of Mighty Fists]]', 'the steed\'s attacks'), ('[[Furious]] lance', 'damage'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Dungeons and doors: a Huge steed can\'t follow you everywhere.', 'You stop at greater rage and give up ten levels of rage powers.',
                 'Pounce with a lance multiplies only the first attack (official FAQ).'],
           eitr='Power Attack is removed (Risky Strike is free).',
           ask=[ask['companion'], ask['unchained']], classes=[['Barbarian (Unchained)', 10], ['Mammoth Rider', 10]],
           sequence=[['Barbarian (Unchained)', 10], ['Mammoth Rider', 10]])

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Mounted Fury', rating=3, tags=['mounted', 'companion'],
           pitch='A horse-lord: a lance, a raging horse and the mount rage powers. The [[Mounted Fury]] adds 10 ft. to any mount and gets a bestial '
                 'mount at 5th; [[Boon Companion]] puts it at your full level. [[Ferocious Mount]] makes the horse rage too, and [[Ferocious '
                 'Trample]] runs foes down.',
           online='1st (mounted charges on a bought horse); strong at 5th (bestial mount and Boon Companion) and 8th (ferocious trample).',
           round='Round 1: rage and charge with the lance; the mount gets +2 Str while you rage on it. Round 2+: Ride-By Attack charges, or '
                 'trample through a line of foes.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 12. Ride and Handle Animal ranks.'),
                  ('Archetype', '[[Mounted Fury]]: loses fast movement, uncanny dodge and improved uncanny dodge.'),
                  ('Rage powers', '[[Ferocious Mount]], [[Powerful Stance]], [[Spirit Steed]], [[Ferocious Trample]], [[Ferocious Mount, '
                                  'Greater]], [[Ferocious Trample, Greater]], [[Superstition]], [[Internal Fortitude]].'),
                  ('Feats', '[[Mounted Combat]], [[Power Attack]], [[Ride-By Attack]], [[Boon Companion]], [[Spirited Charge]].')],
           levels=[(1, 'Mounted Combat, Power Attack (human)'), (2, 'ferocious mount'), (3, 'Ride-By Attack'), (4, 'powerful stance; Str +1'),
                   (5, 'Boon Companion; bestial mount (horse)'), (6, 'spirit steed'), (7, 'Spirited Charge'), (8, 'ferocious trample'),
                   (9, 'Weapon Focus (lance)'), (10, 'ferocious mount, greater'), (11, 'Improved Critical (lance); greater rage'),
                   (12, 'ferocious trample, greater'), (13, 'Critical Focus'), (14, 'superstition'), (15, 'Iron Will'),
                   (16, 'internal fortitude'), (17, 'Staggering Critical'), (18, 'increased damage reduction'), (19, 'Improved Iron Will'),
                   (20, 'fearless rage; capstone: mighty rage')],
           items=[('[[Furious]] lance', 'damage'), ('[[Barding]]', 'armor for the horse'), ('[[Amulet of Mighty Fists]]', 'the horse\'s hooves'),
                  ('[[Belt of Giant Strength]]', 'damage')],
           weak=['Indoors and underground the horse is a liability.', 'Ferocious mount spends extra rounds of rage.'],
           eitr='Power Attack is removed (Risky Strike is free).', ask=[ask['companion']], classes=U)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Hurler', rating=3, tags=['ranged', 'thrown'],
           pitch='Javelins and throwing axes, thrown as fast as a bow fires. Unchained rage adds its bonus to thrown weapon damage, [[Furious Draw]] '
                 'gives Quick Draw, [[Furious Barrage]] gives Rapid Shot with thrown weapons, and [[Hurling Charge]] lets you throw on the way '
                 'in. The [[Hurler]] adds 10 ft. of range.',
           online='2nd (furious draw); strong at 4th (furious barrage) and 6th (powerful stance on thrown damage).',
           round='Round 1: rage and full attack with thrown weapons, or hurling charge into melee. Round 2+: full attack from range; the '
                 '[[Blinkback Belt]] brings the weapons back.',
           build=[('Race', '[[Half-Orc]] or [[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 16, Con 14, Int 10, Wis 12, Cha 8. Increases to Str and Dex.'),
                  ('Archetype', '[[Hurler]]: loses fast movement.'),
                  ('Rage powers', '[[Furious Draw]], [[Furious Barrage]], [[Powerful Stance]], [[Hurling Charge]], [[Savage Hurl]], '
                                  '[[Superstition]], [[Internal Fortitude]], [[Increased Damage Reduction]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]], [[Improved Initiative]], [[Improved Critical]], '
                            '[[Critical Focus]].')],
           levels=[(1, 'Point-Blank Shot'), (2, 'furious draw'), (3, 'Precise Shot'), (4, 'furious barrage; Str +1'), (5, 'Weapon Focus (javelin)'),
                   (6, 'powerful stance'), (7, 'Improved Initiative'), (8, 'hurling charge'), (9, 'Iron Will'), (10, 'savage hurl'),
                   (11, 'Improved Critical (javelin); greater rage'), (12, 'superstition'), (13, 'Critical Focus'), (14, 'internal fortitude'),
                   (15, 'Staggering Critical'), (16, 'increased damage reduction'), (17, 'Improved Iron Will'), (18, 'fearless rage'),
                   (19, 'Toughness'), (20, 'clear mind; capstone: mighty rage')],
           items=[('[[Blinkback Belt]]', 'thrown weapons come back'), ('[[Returning]]', 'on a favourite javelin'),
                  ('[[Belt of Physical Might]]', 'Str and Dex'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Magic thrown weapons are expensive in quantity: the blinkback belt and returning solve it.', 'Rage adds to thrown damage, '
                 'not to ranged attack rolls.'],
           eitr='Point-Blank Shot needs Precise Shot under EitR: take Precise Shot at 1st. Weapon Focus covers all spears or all axes.', classes=U)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Primal Archer', rating=3, tags=['ranged', 'archer'],
           pitch='A barbarian with a bow. The [[Primal Hunter]] gets Exceptional Pull free and +2 on ranged attacks while raging (+4 at 20th), '
                 'and can use Stealth while raging. Rapid Shot and Manyshot do the rest, with rage\'s temporary hit points keeping you up.',
           online='1st (Point-Blank Shot and Precise Shot); strong at 7th (Manyshot) and 13th (Improved Precise Shot).',
           round='Round 1: rage and full attack. Round 2+: full attack; keep a reach weapon or greatsword for when foes close in.',
           build=[('Race', '[[Human]] (a bonus feat).'),
                  ('Scores', 'Str 15, Dex 19 (17 + 2), Con 14, Int 10, Wis 12, Cha 8. Increases to Dex.'),
                  ('Archetype', '[[Primal Hunter]]: loses fast movement, and loses rage\'s Will bonus.'),
                  ('Rage powers', '[[Superstition]], [[Low-Light Vision]], [[Night Vision]], [[Internal Fortitude]], [[Witch Hunter]], '
                                  '[[Increased Damage Reduction]], [[Clear Mind]], [[Fearless Rage]], [[Eater of Magic]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Deadly Aim]], [[Rapid Shot]], [[Manyshot]], [[Weapon Focus]], '
                            '[[Improved Precise Shot]], [[Pinpoint Targeting]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); Exceptional Pull (archetype)'), (2, 'superstition'), (3, 'Deadly Aim'),
                   (4, 'low-light vision; Dex +1'), (5, 'Rapid Shot'), (6, 'night vision'), (7, 'Manyshot'), (8, 'internal fortitude'),
                   (9, 'Weapon Focus (composite longbow)'), (10, 'witch hunter'), (11, 'Improved Critical (composite longbow)'),
                   (12, 'increased damage reduction'), (13, 'Improved Precise Shot'), (14, 'clear mind'), (15, 'Critical Focus'),
                   (16, 'fearless rage'), (17, 'Pinpoint Targeting'), (18, 'eater of magic'), (19, 'Iron Will'), (20, 'Capstone: mighty rage')],
           items=[('Composite longbow', 'strength rating +1 from Exceptional Pull'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('[[Cloak of Resistance]]', 'Will without rage\'s bonus'), ('[[Bracers of Falcon\'s Aim]]', 'criticals')],
           weak=['No Will bonus in rage: Iron Will and a cloak matter more.', 'A fighter or ranger archer gets more archery feats; you get hit '
                 'points and rage powers instead.'],
           eitr='Deadly Aim is removed (Risky Strike is free), Precise Shot comes before Point-Blank Shot, and Weapon Focus covers all bows.',
           granted=['Exceptional Pull'], ask=[ask['archetypes']], classes=U)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Titan Mauler', rating=3, tags=['melee', 'defense'],
           pitch='A greatsword in one hand and a shield in the other. The [[Titan Mauler]]\'s jotungrip wields a two-handed weapon one-handed at '
                 '–2, so you keep the d12 sword and add a heavy shield. +1 attack and AC against bigger foes, and enlarge person while raging at 14th.',
           online='2nd (jotungrip); strong at 5th (evade reach) and 14th (titanic rage).',
           round='Round 1: rage, take powerful stance and close in. Round 2+: full attack with the sword in one hand behind your shield. From '
                 '5th, a swift action shortens a giant\'s reach against you.',
           build=[('Race', '[[Human]] (a bonus feat).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 14, Con 15, Int 10, Wis 12, Cha 8. Increases to Str.'),
                  ('Archetype', '[[Titan Mauler]]: loses fast movement, uncanny dodge, trap sense, improved uncanny dodge and indomitable will.'),
                  ('Rage powers', '[[Powerful Stance]], [[Superstition]], [[Knockback]], [[Increased Damage Reduction]], [[Internal Fortitude]], '
                                  '[[Mighty Swing]], [[Fearless Rage]], [[Witch Hunter]], [[Clear Mind]].'),
                  ('Feats', '[[Power Attack]], [[Weapon Focus]], [[Shield Focus]], [[Improved Initiative]], [[Improved Critical]], '
                            '[[Critical Focus]].')],
           levels=[(1, 'Power Attack, Weapon Focus (greatsword) (human)'), (2, 'powerful stance; jotungrip'), (3, 'Shield Focus'),
                   (4, 'superstition; Str +1'), (5, 'Improved Initiative; evade reach'), (6, 'knockback'), (7, 'Iron Will'),
                   (8, 'increased damage reduction'), (9, 'Improved Critical (greatsword)'), (10, 'internal fortitude'),
                   (11, 'Critical Focus; greater rage'), (12, 'mighty swing'), (13, 'Staggering Critical'), (14, 'fearless rage; titanic rage'),
                   (15, 'Raging Brutality'), (16, 'witch hunter'), (17, 'Improved Iron Will'), (18, 'clear mind'), (19, 'Sickening Critical'),
                   (20, 'increased damage reduction; capstone: mighty rage')],
           items=[('Heavy steel shield', 'AC'), ('[[Furious]] greatsword', 'damage'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Jotungrip counts the weapon as one-handed: Str and Power Attack bonuses drop to the one-handed amounts (official FAQ).',
                 'No uncanny dodge or fast movement.'],
           eitr='Power Attack is removed (Risky Strike is free). Weapon Focus covers all heavy blades.', classes=U)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Core Berserker', rating=3, tags=['melee', 'striker', 'core'],
           pitch='For a table that uses the Core barbarian. Core rage adds +4 Str and Con (+8 at 20th): the biggest two-handed damage at high '
                 'level, with [[Raging Vitality]] for more Con. [[Reckless Abandon]] trades AC for accuracy and the [[Elemental Rage]] line '
                 'adds energy damage to every hit.',
           online='1st (rage); strong at 8th (elemental rage) and 11th (greater rage: +6 Str and Con).',
           round='Round 1: rage and charge. Round 2+: full attack with Power Attack and reckless abandon. Watch your hit points: Core rage\'s '
                 'extra Con hit points vanish when the rage ends and can drop you.',
           build=[('Race', '[[Half-Orc]] (+1 round of rage a level, ferocity, Blood Vengeance).'),
                  ('Scores', 'Str 20 (18 + 2), Dex 12, Con 15, Int 10, Wis 11, Cha 8. Increases to Str.'),
                  ('Archetype', 'None. Any archetype in [[ch:archetypes]] works as written on the Core class.'),
                  ('Rage powers', 'Core list: [[Superstition]], [[Elemental Rage, Lesser]], [[Reckless Abandon]], [[Elemental Rage]], [[Witch '
                                  'Hunter]], [[Elemental Rage, Greater]], [[Increased Damage Reduction]], [[Internal Fortitude]], [[Fearless Rage]].'),
                  ('Feats', '[[Power Attack]], [[Raging Vitality]], [[Furious Focus]], [[Extra Rage]], [[Improved Critical]], [[Critical Focus]], '
                            '[[Raging Brutality]].')],
           levels=[(1, 'Power Attack; rage (+4 Str and Con)'), (2, 'superstition'), (3, 'Raging Vitality'), (4, 'elemental rage, lesser; Str +1'),
                   (5, 'Furious Focus'), (6, 'reckless abandon'), (7, 'Extra Rage'), (8, 'elemental rage'), (9, 'Improved Critical (greataxe)'),
                   (10, 'witch hunter'), (11, 'Critical Focus; greater rage'), (12, 'elemental rage, greater'), (13, 'Staggering Critical'),
                   (14, 'increased damage reduction'), (15, 'Raging Brutality'), (16, 'internal fortitude'), (17, 'Iron Will'),
                   (18, 'fearless rage'), (19, 'Blood Vengeance'), (20, 'clear mind; capstone: mighty rage (+8 Str and Con)')],
           items=[('[[Furious]] greataxe', 'damage'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Belt of Mighty Constitution]]', 'hit points'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Recalculating Str and Con every rage slows play.', 'Many Core rage powers work once per rage; plan which round to use them.',
                 'Fatigue lasts twice as long as the rage.'],
           eitr='Power Attack is removed (Risky Strike is free). EitR suggests the Unchained barbarian instead of the Core class.',
           ask=[ask['eitr']], classes=C)

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Pack Rager', rating=3, tags=['melee', 'support', 'teamwork'],
           pitch='Your rage makes the whole party fight as a team. The [[Pack Rager]] gets a teamwork combat feat every four levels and, from 7th, '
                 'grants one to every ally within 30 ft. while raging (two at 13th, three at 19th). Allies don\'t need the prerequisites, so '
                 '[[Outflank]] and [[Precise Strike]] work for everyone.',
           online='7th (raging tactician); strong at 13th (two feats shared).',
           round='Round 1: rage and pick the teamwork feat to share (Outflank when two allies melee, Paired Opportunists against a big foe). '
                 'Round 2+: full attack with allies flanking beside you.',
           build=[('Race', '[[Human]] (a bonus feat).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 12. Increases to Str.'),
                  ('Archetype', '[[Pack Rager]]: loses the rage powers at 2nd, 6th, 10th, 14th and 18th, and damage reduction.'),
                  ('Rage powers', '[[Powerful Stance]], [[Superstition]], [[Internal Fortitude]], [[Fearless Rage]], [[Clear Mind]].'),
                  ('Feats', '[[Power Attack]], [[Outflank]], [[Precise Strike]], [[Paired Opportunists]], [[Shake It Off]], [[Coordinated Charge]], '
                            '[[Improved Initiative]], [[Iron Will]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human)'), (2, 'bonus teamwork: Precise Strike'), (3, 'Weapon Focus (greatsword)'),
                   (4, 'powerful stance; Str +1'), (5, 'Iron Will'), (6, 'bonus teamwork: Outflank'), (7, 'Toughness; raging tactician'),
                   (8, 'superstition'), (9, 'Improved Critical (greatsword)'), (10, 'bonus teamwork: Paired Opportunists'),
                   (11, 'Critical Focus; greater rage'), (12, 'internal fortitude'), (13, 'Staggering Critical; share two feats'),
                   (14, 'bonus teamwork: Shake It Off'), (15, 'Improved Iron Will'), (16, 'fearless rage; 60 ft.'), (17, 'Great Fortitude'),
                   (18, 'bonus teamwork: Coordinated Charge'), (19, 'Sickening Critical; share three feats'), (20, 'clear mind; capstone: mighty rage')],
           items=[('[[Furious]] greatsword', 'damage'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['A party of casters and archers gets little from flanking feats.', 'No DR and only five rage powers.'],
           eitr='Power Attack is removed (Risky Strike is free).', classes=U)

    # 15 --------------------------------------------------------------------------------------------
    c.path(name='The Drunken Rager', rating=3, tags=['melee', 'striker', 'defense'],
           pitch='A brawler from the tavern who fights better with a drink in hand. The [[Drunken Rager]] drinks while raging for drunken rage '
                 'points: while it holds them it has evasion from 2nd and improved evasion from 5th, and it spends them for speed, extra '
                 'rounds of rage or, from 12th, a wider threat range.',
           online='2nd (evasion); strong at 5th (improved evasion) and 12th (drunken swing).',
           round='Round 1: rage and drink (a standard action that doesn\'t provoke) to hold a point for evasion. Round 2+: full '
                 'attack; spend a point as a swift action for drunken swing on a big hit from 12th.',
           build=[('Race', '[[Half-Orc]] or [[Dwarf]].'),
                  ('Scores', 'Str 20 (18 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 8. Increases to Str.'),
                  ('Archetype', '[[Drunken Rager]]: loses fast movement, uncanny dodge, trap sense, improved uncanny dodge and the 12th-level rage power.'),
                  ('Rage powers', '[[Powerful Stance]], [[Superstition]], [[Knockback]], [[Internal Fortitude]], [[Increased Damage Reduction]], '
                                  '[[Fearless Rage]], [[Witch Hunter]], [[Clear Mind]].'),
                  ('Feats', 'As the Two-Handed Raider (path 1).')],
           levels=[(1, 'Power Attack; drunken rage'), (2, 'powerful stance; staggering evasion'), (3, 'Furious Focus; tolerance'),
                   (4, 'superstition; Str +1'), (5, 'Weapon Focus (greatsword); improved staggering evasion'), (6, 'knockback'),
                   (7, 'Improved Initiative'), (8, 'internal fortitude'), (9, 'Improved Critical (greatsword)'), (10, 'increased damage reduction'),
                   (11, 'Critical Focus; greater rage'), (12, 'drunken swing'), (13, 'Staggering Critical'), (14, 'fearless rage'),
                   (15, 'Raging Brutality'), (16, 'witch hunter'), (17, 'Iron Will'), (18, 'clear mind'), (19, 'Sickening Critical'),
                   (20, 'increased damage reduction; capstone: mighty rage')],
           items=[('Ale or strong drink', 'several units a day'), ('[[Furious]] greatsword', 'damage'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['You can drink for points only while raging, and each drink costs a standard action.', 'Points last an hour, and evasion needs at '
                 'least one (improved evasion two).'],
           eitr='As the Two-Handed Raider: Power Attack is removed (Risky Strike is free).', ask=[ask['eitr']], classes=U)
