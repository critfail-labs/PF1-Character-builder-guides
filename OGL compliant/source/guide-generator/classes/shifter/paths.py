"""Shifter tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Shifter: full BAB (BAB = level). Feats at odd levels (a human adds one at 1st); ability increases at 4th, 8th, 12th, 16th and 20th.
Aspects at 1st, 5th, 10th, 15th (and a fifth with final aspect at 20th); wild shape at 4th; shifter's fury at 6th; chimeric aspect at
9th, greater at 14th; claws 1d6 at 7th, 1d8 at 11th, 1d10 at 13th, x3 at 17th. Every array costs 25 points before racial modifiers.
Class, aspect and archetype facts come from the texts in builder-ref (dumps in /tmp/shf/).

Level lines list feats first, then class features in lower case. Aspects are written "aspect: tiger". Monster feats a form grants are
marked "(free)" so the prerequisite check skips them.
"""

R = [['Shifter', 20]]

INTRO = ('Each path gives the race, ability scores, aspects, archetype, feats and items, then a level table. Use it with the rated chapters: '
         'every name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Level lines list feats '
         'first, then class features. Minor-form numbers grow at 8th and 15th. The teal EitR line says what changes if your table uses The '
         'Elephant in the Room.')

STD = 'Str 18 (16 + 2), Dex 14, Con 14, Int 10, Wis 14, Cha 10.'
FIN = 'Str 14, Dex 18 (16 + 2), Con 14, Int 10, Wis 14, Cha 10.'


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fifteen ways to play a shifter, and how to build each one', key='build-paths')
    c.p(INTRO, 'small')
    c.auto('path_index')
    E = ask['eitr']

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Tiger Pouncer', rating=5, tags=['melee', 'default', 'wild shape'],
           pitch='The class at its best. You fight in your own body with two claws and the tiger\'s Dexterity at 1st, and from 4th you become a '
                 'dire tiger: bite and two claws with grab on all three, and pounce, so every charge is a full attack. Shifter\'s Rush lets you '
                 'change during the charge itself, and Chimeric Adept keeps the bull\'s Strength in tiger form from 9th.',
           online='4th (dire tiger with pounce); strong at 5th (Shifter\'s Rush) and 9th (Chimeric Adept with the bull\'s Strength).',
           round='Round 1: charge, and shift into the dire tiger as a free action during the move (Shifter\'s Rush): a full attack with bite and '
                 'claws at the end, and grab on a hit. Round 2+: full attack, or keep the grapple.',
           build=[('Race', '[[Human]]: the bonus feat buys Improved Initiative at 1st. [[Half-Orc]] for critical confirmation.'),
                  ('Scores', STD + ' Increases to Str, one to Wis.'),
                  ('Aspects', '[[Tiger]] (1st), [[Bull]] (5th), [[Mouse]] (10th), [[Giant Wasp]] (15th), [[Snapping Turtle]] (20th).'),
                  ('Archetype', 'None: aspects, wild shape and chimeric aspects are the build.'),
                  ('Armor', 'None: defensive instinct adds Wisdom and its level bonus to AC.'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Weapon Focus]] (claw), [[Shifter\'s Rush]], [[Toughness]], [[Chimeric '
                            'Adept]], [[Raking Claws]], [[Improved Natural Attack]] (claw), [[Chimeric Master]], [[Improved Critical]] (claw), '
                            '[[Critical Focus]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human); aspect: tiger; shifter claws; wild empathy'),
                   (2, 'defensive instinct; track'), (3, 'Weapon Focus (claw); claws pass cold iron, magic and silver DR; woodland stride'),
                   (4, 'wild shape: dire tiger (pounce, grab); defensive instinct +1'), (5, 'Shifter\'s Rush; aspect: bull; trackless step'),
                   (6, 'shifter\'s fury'), (7, 'Toughness; claws 1d6'), (8, 'minor forms +4; the tiger form gains +4 Stealth; defensive instinct +2'),
                   (9, 'Chimeric Adept; chimeric aspect (bull and tiger)'), (10, 'aspect: mouse (evasion)'),
                   (11, 'Raking Claws; claws 1d8; a third fury attack'), (12, 'improved evasion (mouse); defensive instinct +3'),
                   (13, 'Improved Natural Attack (claw); claws 1d10'), (14, 'greater chimeric aspect (bull, tiger and mouse)'),
                   (15, 'Chimeric Master; aspect: giant wasp; minor forms +6; rake in tiger form'), (16, 'a fourth fury attack; defensive instinct +4'),
                   (17, 'Improved Critical (claw); claws x3'), (18, 'a thousand faces; timeless body'),
                   (19, 'Critical Focus; claws pass DR/adamantine and DR/—'),
                   (20, 'final aspect: snapping turtle as fifth aspect, every minor form at once, forms at will')],
           items=[('[[Amulet of Mighty Fists]]', 'attack and damage on every natural attack'), ('[[Belt of Physical Might]]', 'Con and Dex (bull covers Str)'),
                  ('[[Headband of Inspired Wisdom]]', 'AC and wild shape hours'), ('[[Cloak of Resistance]]', 'your bad Will'),
                  ('[[Ring of Protection]]', 'AC')],
           weak=['Pounce needs room to charge: in a crowded room, fight as yourself with two claws.',
                 'Your gear melds into the tiger: only items that keep working in a polymorph form help there.'],
           eitr='Power Attack is removed (Risky Strike is free, +50% with primary natural attacks that add 1-1/2 Str): take Iron Will at 1st instead.',
           classes=R)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Finesse Claw', rating=5, tags=['melee', 'dexterity'],
           pitch='A quick fighter who never changes shape in a fight. Weapon Finesse puts Dexterity on your claws and Shifter\'s Edge adds half '
                 'your shifter level to every claw\'s damage (+10 at 20th) while Strength still adds too. The tiger\'s minor form raises Dexterity '
                 'by up to +6, and Wisdom covers your AC unarmored.',
           online='1st (Weapon Finesse and Shifter\'s Edge for a human); strong at 7th (Rending Claws) and 9th (tiger and deinonychus together).',
           round='Round 1: swift action for claws and the tiger minor form (deinonychus too from 9th), then move in. Round 2+: full attack with both '
                 'claws; Rending Claws adds 1d6 when both hit.',
           build=[('Race', '[[Human]] for both feats at 1st, or [[Catfolk]] for +1/5 claw damage a level.'),
                  ('Scores', FIN + ' Increases to Dex, one to Wis.'),
                  ('Aspects', '[[Tiger]] (1st), [[Deinonychus]] (5th), [[Mouse]] (10th), [[Snapping Turtle]] (15th), [[Giant Wasp]] (20th).'),
                  ('Archetype', 'None.'),
                  ('Armor', 'None: defensive instinct.'),
                  ('Feats', '[[Weapon Finesse]], [[Shifter\'s Edge]], [[Weapon Focus]] (claw), [[Improved Natural Attack]] (claw), [[Rending '
                            'Claws]], [[Improved Critical]] (claw), [[Critical Focus]], [[Improved Initiative]], [[Staggering Critical]], [[Iron '
                            'Will]], [[Improved Iron Will]].')],
           levels=[(1, 'Weapon Finesse, Shifter\'s Edge (human); aspect: tiger; shifter claws'),
                   (2, 'defensive instinct; track'), (3, 'Weapon Focus (claw); claws pass cold iron, magic and silver DR'),
                   (4, 'wild shape (for scouting); defensive instinct +1'), (5, 'Improved Natural Attack (claw); aspect: deinonychus'),
                   (6, 'shifter\'s fury'), (7, 'Rending Claws; claws 1d6'), (8, 'minor forms +4; defensive instinct +2'),
                   (9, 'Improved Critical (claw); chimeric aspect (tiger and deinonychus)'), (10, 'aspect: mouse (evasion)'),
                   (11, 'Critical Focus; claws 1d8'), (12, 'improved evasion; defensive instinct +3'), (13, 'Improved Initiative; claws 1d10'),
                   (14, 'greater chimeric aspect (tiger, deinonychus and mouse)'), (15, 'Staggering Critical; aspect: snapping turtle; minor forms +6'),
                   (16, 'a fourth fury attack; defensive instinct +4'), (17, 'Iron Will; claws x3'), (18, 'a thousand faces; timeless body'),
                   (19, 'Improved Iron Will; claws pass DR/adamantine and DR/—'), (20, 'final aspect: giant wasp, every minor form at once')],
           items=[('[[Amulet of Mighty Fists]]', 'attack and damage'), ('[[Belt of Physical Might]]', 'Str and Con (tiger covers Dex)'),
                  ('[[Headband of Inspired Wisdom]]', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Two attacks until fury and Rending Claws: low damage at 1st to 5th beside a two-handed fighter.',
                 'Shifter\'s Edge needs Strength on damage, so don\'t dump Strength below 12.'],
           eitr='Weapon Finesse is removed (natural attacks use Dex to hit by default) and Shifter\'s Edge names it: agree that Shifter\'s Edge still '
                'works (Ask Your GM), then take Improved Initiative at 1st.', classes=R, ask=[E])

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Weretouched Hybrid (Weretouched)', rating=5, tags=['melee', 'wild shape', 'gear'],
           pitch='Half beast, half you. From 4th your wild shape takes a hybrid form at your own size: +2 Strength, +2 natural armor, the dire '
                 'tiger\'s bite, claws, grab and pounce, and you keep every item you wear and can still extend shifter claws. You are locked to '
                 'one aspect for life, but DR/silver from 5th and the gear you keep make up for it.',
           online='4th (hybrid form); strong at 5th (Shifter\'s Rush, DR/silver) and 9th (Raking Claws).',
           round='Round 1: charge and take the hybrid form during the move (Shifter\'s Rush): a pouncing full attack in your own gear. Round 2+: '
                 'full attack with bite and claws; grab on a hit.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', STD + ' Increases to Str, one to Wis.'),
                  ('Aspects', '[[Tiger]] only: the weretouched gains no other aspect.'),
                  ('Archetype', f'[[Weretouched]]: hybrid form in place of the major form (Ask Your GM #{ask["natural"]} for the attack line).'),
                  ('Armor', 'None: defensive instinct, and the hybrid keeps your belt, cloak and amulet.'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Weapon Focus]] (claw), [[Shifter\'s Rush]], [[Improved Natural Attack]] '
                            '(bite), [[Raking Claws]], [[Improved Critical]] (claw), [[Critical Focus]], [[Iron Will]], [[Staggering Critical]], '
                            '[[Improved Iron Will]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human); lycanthrope aspect: tiger; shifter claws; lycanthropic empathy'),
                   (2, 'defensive instinct; track'), (3, 'Weapon Focus (claw); claws pass cold iron, magic and silver DR'),
                   (4, 'hybrid form (+2 Str, +2 natural armor, tiger bite and claws, grab, pounce); defensive instinct +1'),
                   (5, 'Shifter\'s Rush; DR 2/silver; immune to lycanthropy'), (6, 'shifter\'s fury; DR 3/silver'),
                   (7, 'Improved Natural Attack (bite); claws 1d6'), (8, 'tiger minor form +4 Dex; +4 Stealth in hybrid form; defensive instinct +2'),
                   (9, 'Raking Claws'), (10, 'DR 5/silver'), (11, 'Improved Critical (claw); claws 1d8'), (12, 'defensive instinct +3'),
                   (13, 'Critical Focus; claws 1d10'), (14, 'DR 7/silver'), (15, 'Iron Will; rake in hybrid form; tiger minor form +6 Dex'),
                   (16, 'a fourth fury attack; defensive instinct +4'), (17, 'Staggering Critical; claws x3'), (18, 'a thousand faces; DR 9/silver'),
                   (19, 'Improved Iron Will; claws pass DR/adamantine and DR/—'), (20, 'final aspect: minor and major forms at will; DR 10/silver')],
           items=[('[[Amulet of Mighty Fists]]', 'every natural attack'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('[[Headband of Inspired Wisdom]]', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['One aspect: no flying or swimming form, no chimeric aspects worth the name, and no evasion from the mouse.',
                 'DR/silver doesn\'t stop silvered weapons; werewolf hunters carry them.'],
           eitr='Power Attack is removed (Risky Strike is free): take Toughness at 1st.', classes=R, ask=[ask['natural']])

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Bear Grappler', rating=4, tags=['grapple', 'melee', 'wild shape'],
           pitch='Grab and hold. The dire bear\'s claws grab on a hit, so every full attack can start a grapple as a free action; Powerful Shape '
                 'counts you a size larger for it, and the crocodile\'s minor form adds up to +6 on grapple checks. The bear\'s Constitution and '
                 'your hit points keep you standing while the foe can\'t act.',
           online='4th (dire bear with grab); strong at 11th (Powerful Shape) and 15th (x3 claws and Awesome Blow in bear form).',
           round='Round 1: shift into the bear (or charge in with Shifter\'s Rush) and full attack: a claw hit grabs. Round 2+: maintain the grapple '
                 'and damage the foe, or pin it.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 16, Int 10, Wis 13, Cha 10. Increases to Str, one to Con.'),
                  ('Aspects', '[[Bear]] (1st), [[Bull]] (5th), [[Crocodile]] (10th), [[Giant Wasp]] (15th), [[Mouse]] (20th).'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Weapon Focus]] (claw), [[Shifter\'s Rush]], [[Toughness]], [[Chimeric '
                            'Adept]], [[Powerful Shape]], [[Improved Natural Attack]] (bite), [[Improved Critical]] (claw), [[Critical Focus]], '
                            '[[Iron Will]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human); aspect: bear; shifter claws'), (2, 'defensive instinct; track'),
                   (3, 'Weapon Focus (claw); claws pass cold iron, magic and silver DR'), (4, 'wild shape: dire bear (claws with grab, 40 ft.)'),
                   (5, 'Shifter\'s Rush; aspect: bull'), (6, 'shifter\'s fury'), (7, 'Toughness; claws 1d6'),
                   (8, 'Improved Natural Attack (free) for bear form claws; minor forms +4'), (9, 'Chimeric Adept (bull Str in bear form); chimeric aspect'),
                   (10, 'aspect: crocodile (+grapple)'), (11, 'Powerful Shape; claws 1d8'), (12, 'defensive instinct +3'),
                   (13, 'Improved Natural Attack (bite); claws 1d10'), (14, 'greater chimeric aspect (bull, bear and crocodile)'),
                   (15, 'Improved Critical (claw); aspect: giant wasp; Awesome Blow (free) in bear form; x3 claws in bear form'),
                   (16, 'a fourth fury attack; defensive instinct +4'), (17, 'Critical Focus; claws x3'), (18, 'a thousand faces; timeless body'),
                   (19, 'Iron Will; claws pass DR/adamantine and DR/—'), (20, 'final aspect: mouse, every minor form at once')],
           items=[('[[Amulet of Mighty Fists]]', 'claws and bite'), ('[[Ring of Freedom of Movement]]', 'never get pinned back'),
                  ('[[Belt of Physical Might]]', 'Str and Con'), ('[[Headband of Inspired Wisdom]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Grappling ties you to one foe; that foe\'s friends hit you freely.',
                 'Big, slippery or incorporeal foes resist grapples: keep a plain full attack ready.'],
           eitr='Power Attack is removed (Risky Strike is free): take Iron Will at 1st.', classes=R)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Coiled Sentinel', rating=4, tags=['control', 'melee', 'reach'],
           pitch='Nobody walks past you. The snake\'s minor form adds up to +6 on attacks of opportunity and to AC against them; the mantis gives '
                 'Lunge free and, from 12th, 5 more feet of reach. Combat Reflexes, Step Up and Following Step keep foes inside your claws, and '
                 'from 9th both minor forms run together.',
           online='5th (Lunge from the mantis); strong at 9th (snake and mantis together) and 12th (mantis reach).',
           round='Round 1: swift action for claws and the snake minor form (both from 9th); stand where foes must pass. Round 2+: full attack the '
                 'nearest foe; strike everyone who provokes; Step Up after anyone who steps away.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', STD + ' Increases to Str, one to Dex for more attacks of opportunity.'),
                  ('Aspects', '[[Snake]] (1st), [[Mantis]] (5th), [[Mouse]] (10th), [[Giant Wasp]] (15th), [[Bull]] (20th).'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Combat Reflexes]], [[Power Attack]], [[Weapon Focus]] (claw), [[Step Up]], [[Following Step]], [[Improved Natural '
                            'Attack]] (claw), [[Improved Critical]] (claw), [[Critical Focus]], [[Iron Will]], [[Staggering Critical]], '
                            '[[Improved Iron Will]].')],
           levels=[(1, 'Combat Reflexes, Power Attack (human); aspect: snake; shifter claws'), (2, 'defensive instinct; track'),
                   (3, 'Weapon Focus (claw); claws pass cold iron, magic and silver DR'), (4, 'wild shape: emperor cobra (Combat Reflexes in form)'),
                   (5, 'Step Up; aspect: mantis; Lunge (free) in mantis minor form'), (6, 'shifter\'s fury'), (7, 'Following Step; claws 1d6'),
                   (8, 'minor forms +4; defensive instinct +2'), (9, 'Improved Natural Attack (claw); chimeric aspect (snake and mantis)'),
                   (10, 'aspect: mouse'), (11, 'Improved Critical (claw); claws 1d8'), (12, 'mantis minor form: +5 ft. reach; defensive instinct +3'),
                   (13, 'Critical Focus; claws 1d10'), (14, 'greater chimeric aspect (snake, mantis and mouse)'),
                   (15, 'Iron Will; aspect: giant wasp; minor forms +6'), (16, 'a fourth fury attack; defensive instinct +4'),
                   (17, 'Staggering Critical; claws x3'), (18, 'a thousand faces; timeless body'),
                   (19, 'Improved Iron Will; claws pass DR/adamantine and DR/—'), (20, 'final aspect: bull, every minor form at once')],
           items=[('[[Amulet of Mighty Fists]]', 'attack and damage'), ('[[Belt of Physical Might]]', 'Str and Dex'),
                  ('[[Headband of Inspired Wisdom]]', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Foes that stand and fight never provoke: your edge is in the opportunity attacks, not in the full attack.',
                 'Lunge costs 2 AC until your next turn.'],
           eitr='Power Attack is removed (Risky Strike is free): take Toughness at 1st.', classes=R)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Raptor Charger', rating=4, tags=['melee', 'wild shape', 'mobile'],
           pitch='First to act and farthest to charge. The deinonychus minor form adds up to +6 initiative; its major form runs 60 feet and '
                 'pounces with a bite and two talons that take your claw damage. From 9th the dragonfly\'s minor form rides along in raptor '
                 'shape and adds up to 30 feet to every charge; at 15th the raptor gains Spring Attack.',
           online='4th (deinonychus with pounce); strong at 9th (Chimeric Adept with the dragonfly\'s charge speed).',
           round='Round 1: you act first; charge up to 120 ft. as a raptor (Shifter\'s Rush) and full attack. Round 2+: full attack, or charge the '
                 'next foe.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD + ' Increases to Str, one to Wis.'),
                  ('Aspects', '[[Deinonychus]] (1st), [[Dragonfly]] (5th), [[Bull]] (10th), [[Mouse]] (15th), [[Tiger]] (20th).'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Weapon Focus]] (claw), [[Shifter\'s Rush]], [[Dodge]], [[Chimeric '
                            'Adept]], [[Raking Claws]], [[Improved Natural Attack]] (claw), [[Improved Critical]] (claw), [[Critical Focus]], '
                            '[[Staggering Critical]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human); aspect: deinonychus; shifter claws'), (2, 'defensive instinct; track'),
                   (3, 'Weapon Focus (claw); claws pass cold iron, magic and silver DR'), (4, 'wild shape: deinonychus (60 ft., pounce)'),
                   (5, 'Shifter\'s Rush; aspect: dragonfly'), (6, 'shifter\'s fury'), (7, 'Dodge; claws 1d6'),
                   (8, 'foreclaws and +4 Acrobatics in raptor form; minor forms +4'), (9, 'Chimeric Adept (dragonfly charge speed in raptor form)'),
                   (10, 'aspect: bull'), (11, 'Raking Claws; claws 1d8'), (12, 'defensive instinct +3'),
                   (13, 'Improved Natural Attack (claw); claws 1d10'), (14, 'greater chimeric aspect'),
                   (15, 'Improved Critical (claw); aspect: mouse; Spring Attack (free) in deinonychus form; +30 ft. on charges'),
                   (16, 'a fourth fury attack; defensive instinct +4'), (17, 'Critical Focus; claws x3'), (18, 'a thousand faces; timeless body'),
                   (19, 'Staggering Critical; claws pass DR/adamantine and DR/—'), (20, 'final aspect: tiger, every minor form at once')],
           items=[('[[Amulet of Mighty Fists]]', 'bite and talons'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('[[Headband of Inspired Wisdom]]', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['No grab: foes you charge can walk away, and you must charge again.',
                 'Charging needs a clear line; difficult terrain and allies in the way stop it.'],
           eitr='Power Attack is removed (Risky Strike is free) and Mobility is folded into Dodge: take Toughness at 1st.', classes=R)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Wolf Tripper', rating=4, tags=['control', 'trip', 'wild shape'],
           pitch='Every bite knocks a foe down. The dire wolf\'s bite carries a free trip attempt; Improved Trip adds +2 and Greater Trip gives you '
                 'an attack of opportunity each time a foe falls. From 9th the bull\'s Strength rides along in wolf form, and from 10th the snake '
                 'adds to every attack of opportunity a fallen foe gives you by standing up.',
           online='4th (dire wolf); strong at 7th (Greater Trip) and 10th (snake for the attacks of opportunity).',
           round='Round 1: charge in wolf form (Shifter\'s Rush) and bite: a hit trips. Round 2+: full attack; each foe you trip provokes, and each '
                 'that stands provokes again.',
           build=[('Race', '[[Human]] for both trip feats at 1st.'),
                  ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 13, Wis 14, Cha 9. Int 13 for Combat Expertise; increases to Str.'),
                  ('Aspects', '[[Wolf]] (1st), [[Bull]] (5th), [[Snake]] (10th), [[Mouse]] (15th), [[Giant Wasp]] (20th).'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Combat Expertise]], [[Improved Trip]], [[Power Attack]], [[Shifter\'s Rush]], [[Greater Trip]], [[Chimeric Adept]], '
                            '[[Combat Reflexes]], [[Improved Natural Attack]] (bite), [[Improved Critical]] (bite), [[Critical Focus]], [[Iron '
                            'Will]].')],
           levels=[(1, 'Combat Expertise, Improved Trip (human); aspect: wolf; shifter claws'), (2, 'defensive instinct; track'),
                   (3, 'Power Attack; claws pass cold iron, magic and silver DR'), (4, 'wild shape: dire wolf (bite trips, 50 ft.)'),
                   (5, 'Shifter\'s Rush; aspect: bull'), (6, 'shifter\'s fury (the bite alone, with iteratives)'), (7, 'Greater Trip; claws 1d6'),
                   (8, '+4 Survival and scent 40 ft. in wolf form; minor forms +4'), (9, 'Chimeric Adept (bull Str in wolf form)'),
                   (10, 'aspect: snake (+attacks of opportunity)'), (11, 'Combat Reflexes; claws 1d8'), (12, 'defensive instinct +3'),
                   (13, 'Improved Natural Attack (bite); claws 1d10'), (14, 'greater chimeric aspect'),
                   (15, 'Improved Critical (bite); aspect: mouse; Improved Natural Attack (free) for the wolf form bite'),
                   (16, 'a fourth fury attack; defensive instinct +4'), (17, 'Critical Focus; claws x3'), (18, 'a thousand faces; timeless body'),
                   (19, 'Iron Will; claws pass DR/adamantine and DR/—'), (20, 'final aspect: giant wasp, every minor form at once')],
           items=[('[[Amulet of Mighty Fists]]', 'the bite'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('[[Headband of Inspired Wisdom]]', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Flyers, oozes and many-legged foes can\'t be tripped or resist it.',
                 'One bite a round until shifter\'s fury: low damage early.'],
           eitr='Combat Expertise is removed and Improved Trip and Greater Trip fold into Deft Maneuvers (Dex 13): agree the Greater Trip effect '
                '(Ask Your GM), and spend the saved feats on Improved Initiative and Toughness. Power Attack is removed (Risky Strike is free).',
           classes=R, ask=[E])

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Raging Giant (Rageshaper)', rating=4, tags=['melee', 'rage', 'big'],
           pitch='No aspects, no wild shape: just fury. Devastating form is a barbarian\'s rage that also makes you a size larger (two at 10th with '
                 'greater rage, three at 20th with mighty rage), with natural armor and DR/— from 2nd. Your claws become slams that break '
                 'doors and walls, and shifter\'s fury still gives the slams iterative attacks.',
           online='1st (devastating form); strong at 10th (two sizes larger, greater rage).',
           round='Before the fight or round 1: devastating form (a full-round action that provokes; it takes effect at the start of your next turn). '
                 'Round 2+: full attack with both slams at your bigger size and reach.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 14, Con 16, Int 10, Wis 12, Cha 8. Increases to Str and Con.'),
                  ('Aspects', 'None: devastating form replaces them.'),
                  ('Archetype', '[[Rageshaper]]: nonlawful. Devastating form, terrible slam, invulnerable defenses, unrestrained stride, terrible leap.'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Weapon Focus]] (slam), [[Improved Natural Attack]] (slam), [[Step Up]], '
                            '[[Toughness]], [[Improved Critical]] (slam), [[Critical Focus]], [[Dazing Assault]], [[Staggering Critical]], [[Iron '
                            'Will]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human); devastating form (rage, one size larger); terrible slam (ignore 5 hardness)'),
                   (2, 'invulnerable defenses (+2 natural armor, DR 2/— in devastating form); track'),
                   (3, 'Weapon Focus (slam); unrestrained stride'), (4, 'four rounds of devastating form per day'),
                   (5, 'Improved Natural Attack (slam); terrible leap; slams ignore 10 hardness'), (6, 'shifter\'s fury'), (7, 'Step Up; slams 1d6'),
                   (8, 'more rounds of devastating form'), (9, 'Toughness'), (10, 'devastating form: up to two sizes larger, greater rage; ignore 15 hardness'),
                   (11, 'Improved Critical (slam); slams 1d8'), (12, 'more rounds'), (13, 'Critical Focus; slams 1d10'), (14, 'more rounds'),
                   (15, 'Dazing Assault; ignore 20 hardness'), (16, 'a fourth fury attack'), (17, 'Staggering Critical; slams x3'),
                   (18, 'a thousand faces; timeless body'), (19, 'Iron Will; slams pass DR/adamantine and DR/—'),
                   (20, 'devastating form: up to three sizes larger, mighty rage; final aspect does nothing for you: take Perfect Body, Flawless Mind')],
           items=[('[[Amulet of Mighty Fists]]', 'slams'), ('[[Belt of Physical Might]]', 'Str and Con'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Bracers of Armor]]', 'AC with no defensive instinct to lose')],
           weak=['Entering devastating form takes a full round and provokes: start it before the door opens.',
                 'Ending it takes a Will save, and running out of rounds sends you into a confused frenzy. Count your rounds.'],
           eitr='Power Attack is removed (Risky Strike is free) and Dazing Assault names it: agree it works with Risky Strike (Ask Your GM).',
           classes=R, ask=[E])

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Adaptive Survivor (Adaptive Shifter)', rating=4, tags=['melee', 'utility', 'wild shape'],
           pitch='A body that answers every problem. Reactive aspect takes a form as an immediate or swift action until your next turn: giant form '
                 '(enlarge), restoring form (healing), a climb, swim or fly speed, DR/adamantine, spines. From 5th a lasting adaptation keeps one '
                 'form all day, and from 6th you get the druid\'s own wild shape for half your level in hours.',
           online='5th (a lasting giant form all day); strong at 6th (unfettered wild shape) and 9th (two reactive forms at once).',
           round='Round 1: claws out; your lasting giant form is already on, so you are Large with reach. Round 2+: full attack; spend an immediate '
                 'action on a reactive form (adaptive defense, restoring form) when a hit or spell comes.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD + ' Increases to Str, one to Wis (more reactive uses).'),
                  ('Reactive forms', 'Giant form and restoring form (1st), sprinting (2nd), climbing (4th), sky hunter (6th), durable (8th), spiked '
                                     '(10th), sensory (12th), resistant (14th), sky hunter again (16th), evasive (18th); all forms at 20th.'),
                  ('Archetype', '[[Adaptive Shifter]]: reactive aspect and lasting adaptation in place of aspects; unfettered wild shape.'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Weapon Focus]] (claw), [[Improved Natural Attack]] (claw), [[Rending '
                            'Claws]], [[Improved Critical]] (claw), [[Critical Focus]], [[Powerful Shape]], [[Staggering Critical]], [[Iron Will]], '
                            '[[Improved Iron Will]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human); reactive aspect; giant form and restoring form; shifter claws'),
                   (2, 'defensive instinct; sprinting form'), (3, 'Weapon Focus (claw); claws pass cold iron, magic and silver DR'),
                   (4, 'climbing form; defensive instinct +1'), (5, 'Improved Natural Attack (claw); lasting adaptation (giant form all day)'),
                   (6, 'unfettered wild shape (as a druid, half your level in hours); sky hunter form; shifter\'s fury'),
                   (7, 'Rending Claws; claws 1d6'), (8, 'durable form (DR 5/adamantine); defensive instinct +2'),
                   (9, 'Improved Critical (claw); two reactive forms at once'), (10, 'spiked form'), (11, 'Critical Focus; claws 1d8'),
                   (12, 'sensory form; defensive instinct +3'), (13, 'Powerful Shape; claws 1d10'), (14, 'resistant form; three reactive forms at once'),
                   (15, 'Staggering Critical; two lasting adaptations (giant and sky hunter)'), (16, 'sky hunter form again (fly +20 ft., good)'),
                   (17, 'Iron Will; claws x3'), (18, 'evasive form; a thousand faces'), (19, 'Improved Iron Will; claws pass DR/adamantine and DR/—'),
                   (20, 'every reactive form; double Wis for reactive uses')],
           items=[('[[Amulet of Mighty Fists]]', 'attack and damage'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('[[Headband of Inspired Wisdom]]', 'AC and reactive uses'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['No minor-form ability boosts: your numbers come from items and giant form.',
                 'Unfettered wild shape lasts only half your level in hours, and you lose woodland stride and track.'],
           eitr='Power Attack is removed (Risky Strike is free): take Toughness at 1st.', classes=R)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Sky Hunter', rating=3, tags=['flying', 'wild shape', 'scout'],
           pitch='Hunt from the air. The owl\'s major form flies 60 feet with two talons that take your claw damage; at 8th it gains Flyby Attack, '
                 'and at 15th a Large owl that snatches smaller foes. Its minor form adds up to +8 Stealth, and from 9th the bull\'s Strength '
                 'flies with you.',
           online='4th (owl form, fly 60 ft.); strong at 8th (Flyby Attack) and 9th (bull Strength in owl form).',
           round='Round 1: shift into the owl (Shifter\'s Rush on a flying move) and strike with Flyby Attack out of reach. Round 2+: full attack a '
                 'foe that can\'t reach you, or keep flying by.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD + ' Increases to Str, one to Wis.'),
                  ('Aspects', '[[Owl]] (1st), [[Bull]] (5th), [[Bat]] (10th), [[Falcon]] (15th), [[Mouse]] (20th).'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Weapon Focus]] (talon), [[Shifter\'s Rush]], [[Improved Natural '
                            'Attack]] (talon), [[Chimeric Adept]], [[Raking Claws]], [[Improved Critical]] (talon), [[Critical Focus]], '
                            '[[Staggering Critical]], [[Iron Will]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human); aspect: owl (+4 Stealth); shifter claws'), (2, 'defensive instinct; track'),
                   (3, 'Weapon Focus (talon); claws pass cold iron, magic and silver DR'), (4, 'wild shape: Medium owl (fly 60 ft., two talons)'),
                   (5, 'Shifter\'s Rush; aspect: bull'), (6, 'shifter\'s fury'), (7, 'Improved Natural Attack (talon); claws 1d6'),
                   (8, 'Flyby Attack (free) in owl form; darkvision 120 ft.; minor forms +4'), (9, 'Chimeric Adept (bull Str in owl form)'),
                   (10, 'aspect: bat (blind fighting in the dark)'), (11, 'Raking Claws; claws 1d8'), (12, 'defensive instinct +3'),
                   (13, 'Improved Critical (talon); claws 1d10'), (14, 'greater chimeric aspect'),
                   (15, 'Critical Focus; aspect: falcon; Large owl with Snatch (free) in owl form'), (16, 'a fourth fury attack; defensive instinct +4'),
                   (17, 'Staggering Critical; claws x3'), (18, 'a thousand faces; timeless body'),
                   (19, 'Iron Will; claws pass DR/adamantine and DR/—'), (20, 'final aspect: mouse, every minor form at once')],
           items=[('[[Amulet of Mighty Fists]]', 'talons'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('[[Headband of Inspired Wisdom]]', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Two talons are fewer attacks than a tiger\'s three, and a Medium owl gets no Strength from size until 15th.',
                 'Indoors and underground, flight matters less.'],
           eitr='Power Attack is removed (Risky Strike is free): take Toughness at 1st.', classes=R)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Fey Skirmisher (Feyform Shifter)', rating=3, tags=['flying', 'dexterity', 'defense'],
           pitch='A blur with wings. The fey aspect gives concealment (a miss chance against every attack) and DR/cold iron, and from 5th '
                 'butterfly wings fly 30 feet. Finesse claws with Shifter\'s Edge carry the damage. From 9th an animal aspect rides beside the fey '
                 'one: the tiger\'s Dexterity.',
           online='5th (wings); strong at 9th (tiger beside the fey aspect) and 10th (DR 5/cold iron).',
           round='Round 1: swift action for the fey aspect (and the tiger from 9th); fly to the foe. Round 2+: full attack with both claws while '
                 'concealment makes them miss.',
           build=[('Race', '[[Human]] or [[Catfolk]].'),
                  ('Scores', FIN + ' Increases to Dex, one to Wis.'),
                  ('Aspects', 'The fey aspect; [[Tiger]] at 9th, [[Mouse]] at 14th, [[Snapping Turtle]] at 20th.'),
                  ('Archetype', '[[Feyform Shifter]]: fey aspect, fey shape (fey form I to IV, 1 minute per use).'),
                  ('Feats', '[[Weapon Finesse]], [[Shifter\'s Edge]], [[Weapon Focus]] (claw), [[Flyby Attack]], [[Rending Claws]], [[Dodge]], '
                            '[[Improved Natural Attack]] (claw), [[Improved Critical]] (claw), [[Critical Focus]], [[Iron Will]], [[Staggering '
                            'Critical]].')],
           levels=[(1, 'Weapon Finesse, Shifter\'s Edge (human); fey aspect (concealment, DR 1/cold iron); shifter claws'),
                   (2, 'defensive instinct; track'), (3, 'Weapon Focus (claw); claws pass cold iron, magic and silver DR'),
                   (4, 'fey shape (fey form I, 1 minute per use); defensive instinct +1'), (5, 'Flyby Attack; wings (fly 30 ft.); DR 2/cold iron'),
                   (6, 'shifter\'s fury'), (7, 'Rending Claws; claws 1d6'), (8, 'fey form II; defensive instinct +2'),
                   (9, 'Dodge; fey shifter: tiger beside the fey aspect'), (10, 'DR 5/cold iron; +4 against enchantments; fey form III'),
                   (11, 'Improved Natural Attack (claw); claws 1d8'), (12, 'defensive instinct +3'), (13, 'Improved Critical (claw); claws 1d10'),
                   (14, 'greater fey shifter: mouse as a third aspect; fey form IV'), (15, 'Critical Focus; DR 7/cold iron; good flight'),
                   (16, 'a fourth fury attack; defensive instinct +4'), (17, 'Iron Will; claws x3'), (18, 'a thousand faces; timeless body'),
                   (19, 'Staggering Critical; claws pass DR/adamantine and DR/—'),
                   (20, 'final aspect: snapping turtle; DR 10/cold iron, freedom of movement, spell resistance')],
           items=[('[[Amulet of Mighty Fists]]', 'claws'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('[[Headband of Inspired Wisdom]]', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['No animal minor forms until 9th: no Strength or Dexterity boost early.',
                 'Fey shape lasts only 1 minute per use: your animal major forms are gone.'],
           eitr='Weapon Finesse is removed and Shifter\'s Edge names it: agree that Shifter\'s Edge still works (Ask Your GM), then take Improved '
                'Initiative at 1st.', classes=R, ask=[E])

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Wyrm Blood (Dragonblood Shifter)', rating=3, tags=['melee', 'breath', 'dragon'],
           pitch='A dragon in the making. The draconic aspect gives resistance to one energy (5, rising to 20) and, from 10th, a breath weapon of '
                 '1d6 per level in a 30-ft. cone. Wild shape comes late, at 9th, but it is form of the dragon I (II from 14th): flight, a breath '
                 'and big natural attacks for minutes a day.',
           online='9th (dragon form); strong at 10th (breath weapon) and 14th (form of the dragon II).',
           round='Round 1: swift action for the draconic aspect and claws; from 10th, breathe on the crowd. Round 2+: full attack with claws, or '
                 'shift into a dragon (from 9th) for the hard fights.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 14, Con 14, Int 8, Wis 12, Cha 14. Cha 14 for the breath DC; increases to Str.'),
                  ('Aspects', 'The draconic aspect (choose a dragon type each time you use it).'),
                  ('Archetype', '[[Dragonblood Shifter]]: draconic aspect; wyrmshifter at 9th, improved at 14th, greater at 20th.'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Weapon Focus]] (claw), [[Improved Natural Attack]] (claw), [[Toughness]], '
                            '[[Rending Claws]], [[Improved Critical]] (claw), [[Critical Focus]], [[Iron Will]], [[Staggering Critical]], '
                            '[[Improved Iron Will]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human); draconic aspect (scent, resistance 5); shifter claws'),
                   (2, 'defensive instinct; track'), (3, 'Weapon Focus (claw); claws pass cold iron, magic and silver DR'),
                   (4, 'no wild shape yet; defensive instinct +1'), (5, 'Improved Natural Attack (claw); resistance 10'), (6, 'shifter\'s fury'),
                   (7, 'Toughness; claws 1d6'), (8, 'defensive instinct +2'),
                   (9, 'Rending Claws; wyrmshifter: wild shape as form of the dragon I, minutes a day'),
                   (10, 'breath weapon 1/day (1d6 per level, Reflex half); resistance 15'), (11, 'Improved Critical (claw); claws 1d8'),
                   (12, 'defensive instinct +3'), (13, 'Critical Focus; claws 1d10'), (14, 'improved wyrmshifter: form of the dragon II'),
                   (15, 'Iron Will; breath 2/day; resistance 20'), (16, 'a fourth fury attack; defensive instinct +4'),
                   (17, 'Staggering Critical; claws x3'), (18, 'a thousand faces; timeless body'),
                   (19, 'Improved Iron Will; claws pass DR/adamantine and DR/—'),
                   (20, 'greater wyrmshifter: dragon form for hours; energy immunity, spell resistance, breath 3/day')],
           items=[('[[Amulet of Mighty Fists]]', 'claws and dragon attacks'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC'), ('[[Headband of Inspired Wisdom]]', 'AC')],
           weak=['No minor-form ability boosts and no wild shape until 9th: a plain claw fighter for eight levels.',
                 'Dragon form lasts minutes a day until 20th.'],
           eitr='Power Attack is removed (Risky Strike is free): take Toughness at 1st and Iron Will at 7th.', classes=R)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Panther Style Shifter (Style Shifter)', rating=3, tags=['control', 'styles', 'melee'],
           pitch='A martial artist with claws. Your claws count for Improved Unarmed Strike feats, and you get free style feats at 1st, 5th and '
                 'every 5 levels. Panther Style answers every attack of opportunity a foe takes on you with a claw strike, Panther Claw makes '
                 'those strikes free actions, and the form of the panther adds your Wisdom (twice it at 8th) to their damage.',
           online='3rd (Panther Claw); strong at 5th (Panther Parry and Snake Style) and 10th (Tiger Style).',
           round='Round 1: enter Panther Style (and its style aspect) and walk through the foes\' reach: each attack of opportunity on you earns a '
                 'claw strike back. Round 2+: full attack; keep moving through threatened squares.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 14, Con 14, Int 10, Wis 15, Cha 8. Wis 15 for Panther Claw; increases to Str and Wis.'),
                  ('Style aspects', 'Form of the panther in Panther Style; form of the snake and form of the tiger as you add styles.'),
                  ('Archetype', f'[[Style Shifter]]: style feats in place of aspects; no medium armor or shields (Ask Your GM #{ask["regional"]}).'),
                  ('Feats', '[[Combat Reflexes]], [[Power Attack]], [[Panther Claw]], [[Panther Parry]], [[Weapon Focus]] (claw), [[Improved '
                            'Natural Attack]] (claw), [[Tiger Claws]], [[Improved Critical]] (claw), [[Critical Focus]], [[Staggering Critical]], '
                            '[[Iron Will]]; style: Panther Style, Snake Style, Tiger Style.')],
           levels=[(1, 'Combat Reflexes, Power Attack (human); style: Panther Style (bonus); natural strikes; form of the panther; shifter claws'),
                   (2, 'defensive instinct; track'), (3, 'Panther Claw; claws pass cold iron, magic and silver DR'), (4, 'defensive instinct +1'),
                   (5, 'Panther Parry; style: Snake Style (bonus)'), (6, 'form of the wild (wild shape, a third of your level in hours); shifter\'s fury'),
                   (7, 'Weapon Focus (claw); claws 1d6'), (8, 'form of the panther: twice Wis to retaliatory damage; defensive instinct +2'),
                   (9, 'Improved Natural Attack (claw)'), (10, 'style: Tiger Style (bonus)'), (11, 'Tiger Claws; claws 1d8'),
                   (12, 'defensive instinct +3'), (13, 'Improved Critical (claw); claws 1d10'), (14, 'no new feature: style shifting replaces greater chimeric aspect'),
                   (15, 'Critical Focus; a wildcard style slot (bonus)'), (16, 'a fourth fury attack; defensive instinct +4'),
                   (17, 'Staggering Critical; claws x3'), (18, 'a thousand faces; timeless body'),
                   (19, 'Iron Will; claws pass DR/adamantine and DR/—'), (20, 'style: Snake Sidewind (bonus); defensive instinct +5')],
           items=[('[[Amulet of Mighty Fists]]', 'claws and retaliatory strikes'), ('[[Headband of Inspired Wisdom]]', 'AC and panther damage'),
                  ('[[Belt of Physical Might]]', 'Str and Con'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Foes who don\'t take attacks of opportunity give Panther Style nothing.',
                 'You lose aspects and chimeric forms, and form of the wild is short.'],
           eitr='Improved Unarmed Strike is merged into Unarmed Combatant, and natural strikes name it: agree how the style shifter\'s natural strikes '
                'read (Ask Your GM). Power Attack is removed (Risky Strike is free).', classes=R, granted=['Improved Unarmed Strike'], ask=[E])

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Living Ooze (Oozemorph)', rating=3, tags=['melee', 'defense', 'odd'],
           pitch='A blob that can\'t be flanked or crit. In your ooze body you are immune to critical hits and precision damage, and you make two '
                 'primary morphic weapons of 1d6 from anywhere on your body (three at 6th, four at 15th), with DR/slashing and compression. You '
                 'take a humanoid form when you need hands, speech or items.',
           online='1st (morphic weapons, immunity); strong at 6th (a third morphic weapon) and 8th (beast shape I forms).',
           round='Round 1: form your morphic weapons (a move action) and close. Round 2+: full attack with every morphic weapon; rogues and '
                 'flankers waste their tricks on you.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 14, Con 16, Int 10, Wis 12, Cha 8. Increases to Str and Con.'),
                  ('Aspects', 'None: fluidic body replaces them.'),
                  ('Archetype', f'[[Oozemorph]]: fluidic body, morphic weaponry, compression, DR/slashing (Ask Your GM #{ask["ooze"]}).'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Weapon Focus]] (morphic weapon), [[Improved Natural Attack]] (morphic '
                            'weapon), [[Toughness]], [[Combat Reflexes]], [[Improved Critical]] (morphic weapon), [[Critical Focus]], [[Iron Will]], '
                            '[[Staggering Critical]], [[Improved Iron Will]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human); fluidic body; morphic weaponry (two 1d6); compression; ooze empathy'),
                   (2, 'DR 4/slashing; track'), (3, 'Weapon Focus (morphic weapon)'), (4, 'clinging ooze (climb 10 ft.); DR 6/slashing'),
                   (5, 'Improved Natural Attack (morphic weapon)'), (6, 'a third morphic weapon; shifter\'s fury'), (7, 'Toughness'),
                   (8, 'fluidic body as beast shape I; DR 8/slashing'), (9, 'Combat Reflexes'), (10, 'trackless step'),
                   (11, 'Improved Critical (morphic weapon)'), (12, 'DR 10/slashing'), (13, 'Critical Focus'), (14, 'seven humanoid-form uses per day'),
                   (15, 'Iron Will; a fourth morphic weapon; beast shape II or giant shape I'), (16, 'DR 12/slashing; a fourth fury attack'),
                   (17, 'Staggering Critical'), (18, 'a thousand faces; timeless body'), (19, 'Improved Iron Will'),
                   (20, 'DR 14/slashing; final aspect does little for you: take Perfect Body, Flawless Mind')],
           items=[('Items for your humanoid form', 'your ooze body has no item slots'), ('[[Amulet of Mighty Fists]]', 'in humanoid form'),
                  ('[[Belt of Physical Might]]', 'Str and Con'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['No item slots in your strongest form: magic items help only in humanoid form.',
                 'Simple weapons and light armor only; antimagic or unconsciousness drops you back into ooze form.'],
           eitr='Power Attack is removed (Risky Strike is free): take Toughness at 1st.', classes=R, ask=[ask['ooze']])

    # 15 --------------------------------------------------------------------------------------------
    c.path(name='The Terrain Stalker (Shifter / Horizon Walker)', rating=2, tags=['multiclass', 'prestige', 'scout'],
           pitch='A guide for a travelling campaign. Six shifter levels give claws, a tiger form and Shifter\'s Rush; four horizon walker levels '
                 'add favored terrains (+2 initiative, Perception, Stealth and Survival there), a terrain mastery and a terrain dominance; then '
                 'back to shifter. It costs four levels of claw growth, aspects and the capstone.',
           online='4th (tiger form); the horizon walker levels at 7th to 10th.',
           round='Round 1: in a favored terrain you act first; charge in tiger form (Shifter\'s Rush). Round 2+: full attack.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD + ' Increases to Str, one to Wis.'),
                  ('Aspects', '[[Tiger]] (1st), [[Bull]] (shifter 5th), [[Mouse]] (shifter 10th), [[Giant Wasp]] (shifter 15th).'),
                  ('Classes', 'Shifter 6, horizon walker 4, shifter 10. Horizon walker needs Knowledge (geography) 6 ranks (cross-class: 6 ranks at '
                              '6th) and Endurance.'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Weapon Focus]] (claw), [[Endurance]], [[Shifter\'s Rush]], '
                            '[[Toughness]], [[Raking Claws]], [[Chimeric Adept]], [[Improved Critical]] (claw), [[Critical Focus]], [[Iron Will]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human); aspect: tiger; shifter claws'), (2, 'defensive instinct; track'),
                   (3, 'Weapon Focus (claw); claws pass cold iron, magic and silver DR'), (4, 'wild shape: dire tiger'),
                   (5, 'Endurance; aspect: bull'), (6, 'shifter\'s fury; 6 ranks in Knowledge (geography)'),
                   (7, 'Shifter\'s Rush; horizon walker 1: favored terrain'), (8, 'horizon walker 2: favored terrain, terrain mastery'),
                   (9, 'Toughness; horizon walker 3: terrain dominance'), (10, 'horizon walker 4: favored terrain, terrain mastery'),
                   (11, 'Raking Claws; shifter 7: claws 1d6'), (12, 'shifter 8: minor forms +4'),
                   (13, 'Chimeric Adept; shifter 9: chimeric aspect'), (14, 'shifter 10: aspect: mouse'),
                   (15, 'Improved Critical (claw); shifter 11: claws 1d8'), (16, 'shifter 12: defensive instinct +3'),
                   (17, 'Critical Focus; shifter 13: claws 1d10'), (18, 'shifter 14: greater chimeric aspect'),
                   (19, 'Iron Will; shifter 15: aspect: giant wasp'), (20, 'shifter 16: a fourth fury attack, defensive instinct +4')],
           items=[('[[Amulet of Mighty Fists]]', 'every natural attack'), ('[[Belt of Physical Might]]', 'Con and Dex'),
                  ('[[Headband of Inspired Wisdom]]', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Four levels behind a single-classed shifter in claws, aspects and chimeric forms, and no capstone.',
                 'Terrain bonuses help only where the campaign goes.'],
           eitr='Power Attack is removed (Risky Strike is free): take Toughness at 1st.',
           classes=[['Shifter', 16], ['Horizon Walker', 4]], sequence=[['Shifter', 6], ['Horizon Walker', 4], ['Shifter', 10]],
           multiclass='Shifter 6 / Horizon Walker 4 / Shifter 10.')
