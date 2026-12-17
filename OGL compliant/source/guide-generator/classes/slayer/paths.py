"""Slayer tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Slayer: full BAB (BAB = level), feats at odd levels (a human adds one at 1st), a talent at every even level (advanced talents from 10th),
sneak attack +1d6 at 3rd and every three levels, ability increases at 4th, 8th, 12th, 16th and 20th. Every array costs 25 points before
racial modifiers. Class, talent and archetype facts come from the texts in builder-ref (dumps in /tmp/sla/).

Level lines list feats first, then class features in lower case. "talent: X (T)" marks a slayer or rogue talent (the checks skip it);
"(bonus)" marks a feat a talent, combat style or archetype grants without its prerequisites.
"""

R = [['Slayer', 20]]

INTRO = ('Each path gives the race, ability scores, archetype, weapon, feats and talents, then a level table. Use it with the rated chapters: '
         'every name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Level lines list feats '
         'first, then talents ("talent:"), then class features. "(bonus)" marks a feat that a talent, combat style or archetype grants without '
         'its prerequisites. The teal EitR line says what changes if your table uses The Elephant in the Room.')

MELEE = 'Str 18 (16 + 2), Dex 14, Con 14, Int 14, Wis 12, Cha 8. Increases to Str.'
ARCHER = 'Str 14, Dex 18 (16 + 2), Con 14, Int 14, Wis 12, Cha 8. Increases to Dex.'


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fourteen ways to play a slayer, and how to build each one', key='build-paths')
    c.p(INTRO, 'small')
    c.auto('path_index')
    E = ask['eitr']
    A = ask['advanced']
    S = ask['style']

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Headsman', rating=5, tags=['melee', 'default'],
           pitch='The class at its simplest and strongest. A greatsword, Power Attack and your studied target bonus on every swing; Dazzling '
                 'Display frightens the room and Shatter Defenses makes every shaken foe flat-footed to you, so your sneak attack works without '
                 'a flank. Bleeding attack and slowing strike make each sneak attack hurt for rounds after.',
           online='1st (Power Attack and studied target); strong at 7th (Shatter Defenses) and 10th (opportunist).',
           round='Round 1: study the most dangerous foe (move action) and attack, or charge. Round 2+: full attack the studied target from a flank; '
                 'against a lone foe, use Dazzling Display once and then Shatter Defenses gives you sneak attacks without a flank.',
           build=[('Race', '[[Human]] (a bonus feat and 1/6 talent a level) or [[Half-Orc]] (sneak attack critical confirmation).'),
                  ('Scores', MELEE),
                  ('Archetype', 'None.'),
                  ('Weapon', 'A greatsword (or any two-handed martial weapon).'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Step Up]], [[Improved Initiative]], [[Shatter Defenses]], [[Combat Reflexes]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Dreadful Carnage]], [[Staggering Critical]], [[Improved Iron Will]].'),
                  ('Talents', '[[Weapon Training]] (Weapon Focus), [[Bleeding Attack]], [[Combat Trick]] (Dazzling Display), [[Slowing Strike]], '
                              '[[Opportunist]], [[Hunter\'s Surprise]], [[Feat (advanced)|a feat]] (Iron Will), [[Powerful Sneak]], [[Deadly Sneak]], '
                              '[[Studied Ally]].')],
           levels=[(1, 'Power Attack, Furious Focus (human); studied target, track'),
                   (2, 'talent: weapon training (T); Weapon Focus (greatsword) (bonus)'), (3, 'Step Up; sneak attack +1d6'),
                   (4, 'talent: bleeding attack (T)'), (5, 'Improved Initiative; 2nd studied target'),
                   (6, 'talent: combat trick (T); Dazzling Display (bonus); sneak attack +2d6'),
                   (7, 'Shatter Defenses; stalker (study as a swift action)'), (8, 'talent: slowing strike (T)'),
                   (9, 'Combat Reflexes; sneak attack +3d6'), (10, 'advanced talent: opportunist (T); 3rd studied target'),
                   (11, 'Improved Critical (greatsword); swift tracker'), (12, 'advanced talent: hunter\'s surprise (T); sneak attack +4d6'),
                   (13, 'Critical Focus; slayer\'s advance'), (14, 'advanced talent: feat (T); Iron Will (bonus); quarry'),
                   (15, 'Dreadful Carnage; 4th studied target, sneak attack +5d6'), (16, 'talent: powerful sneak (T)'),
                   (17, 'Staggering Critical; slayer\'s advance 2/day'), (18, 'advanced talent: deadly sneak (T); sneak attack +6d6'),
                   (19, 'Improved Iron Will; improved quarry'), (20, 'talent: studied ally (T); 5th studied target; The Right Spot capstone')],
           items=[('+1 greatsword, then +2', 'attack and damage'), ('[[Belt of Giant Strength]]', 'Str'), ('mithral breastplate', 'AC'),
                  ('[[Cloak of Resistance]]', 'your bad Will'), ('[[Boots of Speed]]', 'an extra attack')],
           weak=['Dazzling Display costs a full round, and creatures immune to fear ignore it: against them you need a flank.',
                 'Medium armor and a two-handed weapon: AC is middling. Keep Con up.'],
           eitr='Power Attack is removed (Risky Strike is free): take Toughness at 1st. Furious Focus and Dreadful Carnage still name Power Attack '
                '(Ask Your GM). Weapon Focus covers all heavy blades.', classes=R, ask=[E])

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Bow Slayer', rating=5, tags=['archer', 'default'],
           pitch='A longbow, the archery combat style and Deadly Range. The style hands you Rapid Shot at 2nd and Manyshot at 6th without their '
                 'prerequisites, and each Deadly Range pushes your ranged sneak attack 10 ft. further. Studied target adds to every arrow; '
                 'from 12th, marksman\'s shot doubles the sneak attack dice of one shot at your studied target.',
           online='2nd (Rapid Shot); strong at 6th (Manyshot) and 8th (sneak attack to 50 ft.).',
           round='Round 1: study a foe (move action) and shoot; foes who haven\'t acted are flat-footed, so every arrow within range adds sneak '
                 'attack. Round 2+: full attacks at the studied target; shoot the foe an ally flanks.',
           build=[('Race', '[[Human]], or [[Catfolk]] for +1/3 sneak attack damage.'),
                  ('Scores', ARCHER),
                  ('Archetype', 'None (or [[Sniper]], which costs only track: see the Hidden Sniper path).'),
                  ('Weapon', 'A composite longbow at your Strength.'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Deadly Aim]], [[Weapon Focus]] (longbow), [[Improved Initiative]], '
                            '[[Clustered Shots]], [[Improved Critical]], [[Critical Focus]], [[Iron Will]], [[Snap Shot]], [[Improved Snap Shot]]; '
                            'style: [[Rapid Shot]], [[Manyshot]], [[Improved Precise Shot]].'),
                  ('Talents', '[[Ranger Combat Style]] ([[Archery]]) three times, [[Deadly Range]] four times, [[Marksman\'s Shot]], '
                              '[[Sniper\'s Eye]], [[Studied Ally]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); studied target'),
                   (2, 'talent: ranger combat style, archery (T); Rapid Shot (bonus)'), (3, 'Deadly Aim; sneak attack +1d6'),
                   (4, 'talent: deadly range (T)'), (5, 'Weapon Focus (longbow); 2nd studied target'),
                   (6, 'talent: ranger combat style, archery (T); Manyshot (bonus); sneak attack +2d6'),
                   (7, 'Improved Initiative; stalker'), (8, 'talent: deadly range (T)'), (9, 'Clustered Shots; sneak attack +3d6'),
                   (10, 'talent: ranger combat style, archery (T); Improved Precise Shot (bonus); 3rd studied target'),
                   (11, 'Improved Critical (longbow); swift tracker'), (12, 'talent: marksman\'s shot (T); sneak attack +4d6'),
                   (13, 'Critical Focus; slayer\'s advance'), (14, 'talent: deadly range (T); quarry'),
                   (15, 'Iron Will; 4th studied target, sneak attack +5d6'), (16, 'talent: sniper\'s eye (T)'),
                   (17, 'Snap Shot'), (18, 'talent: deadly range (T); sneak attack +6d6'), (19, 'Improved Snap Shot; improved quarry'),
                   (20, 'talent: studied ally (T); 5th studied target; The Right Spot capstone')],
           items=[('+1 composite longbow, then +2', 'attack and damage'), ('[[Belt of Incredible Dexterity]]', 'Dex'),
                  ('mithral chain shirt', 'AC'), ('[[Efficient Quiver]]', 'arrows'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Sneak attack still needs a flat-footed or flanked foe: in a long fight you shoot for studied target damage alone.',
                 'Concealment stops your sneak attack; sniper\'s eye helps only within 30 ft.'],
           eitr='Deadly Aim is removed (Risky Strike covers ranged attacks): take Toughness. The archery style list changes (Point-Blank Master and '
                'Parting Shot open at 6th); Rapid Shot and Point-Blank Shot need Precise Shot, which you already take at 1st.', classes=R,
           ask=[E, S, A])

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Twin Fangs', rating=4, tags=['melee', 'two-weapon'],
           pitch='Two short swords on a Strength chassis. The two-weapon combat style gives Two-Weapon Fighting at 2nd, Improved Two-Weapon '
                 'Fighting at 6th and Greater Two-Weapon Fighting at 10th without their Dexterity prerequisites, so Dex 15 is enough. Every '
                 'off-hand hit adds studied target damage and sneak attack, and bleeding attack stacks bleed from all of them.',
           online='2nd (Two-Weapon Fighting); strong at 6th (two off-hand attacks) and 10th (three).',
           round='Round 1: study the foe and move into a flank. Round 2+: full attack with both swords; Step Up keeps you in the flank. Shatter '
                 'Defenses from 9th covers foes you can\'t flank.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 15, Con 14, Int 14, Wis 10, Cha 8. Increases to Str.'),
                  ('Archetype', 'None.'),
                  ('Weapon', 'Two short swords (or a longsword and a short sword).'),
                  ('Feats', '[[Power Attack]], [[Weapon Focus]] (short sword), [[Double Slice]], [[Step Up]], [[Dazzling Display]], [[Shatter Defenses]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Combat Reflexes]], [[Bleeding Critical]], [[Iron Will]]; style: '
                            '[[Two-Weapon Fighting]], [[Improved Two-Weapon Fighting]], [[Greater Two-Weapon Fighting]].'),
                  ('Talents', '[[Ranger Combat Style]] ([[Two-Weapon Combat]]) three times, [[Bleeding Attack]], [[Slowing Strike]], [[Opportunist]], '
                              '[[Powerful Sneak]], [[Deadly Sneak]], [[Studied Ally]], [[Unwitting Ally]].')],
           levels=[(1, 'Power Attack, Weapon Focus (short sword) (human); studied target'),
                   (2, 'talent: ranger combat style, two-weapon combat (T); Two-Weapon Fighting (bonus)'), (3, 'Double Slice; sneak attack +1d6'),
                   (4, 'talent: bleeding attack (T)'), (5, 'Step Up; 2nd studied target'),
                   (6, 'talent: ranger combat style, two-weapon combat (T); Improved Two-Weapon Fighting (bonus); sneak attack +2d6'),
                   (7, 'Dazzling Display; stalker'), (8, 'talent: slowing strike (T)'), (9, 'Shatter Defenses; sneak attack +3d6'),
                   (10, 'talent: ranger combat style, two-weapon combat (T); Greater Two-Weapon Fighting (bonus); 3rd studied target'),
                   (11, 'Improved Critical (short sword); swift tracker'), (12, 'advanced talent: opportunist (T); sneak attack +4d6'),
                   (13, 'Critical Focus; slayer\'s advance'), (14, 'talent: powerful sneak (T); quarry'),
                   (15, 'Combat Reflexes; 4th studied target, sneak attack +5d6'), (16, 'advanced talent: deadly sneak (T)'),
                   (17, 'Bleeding Critical'), (18, 'talent: studied ally (T); sneak attack +6d6'), (19, 'Iron Will; improved quarry'),
                   (20, 'talent: unwitting ally (T); 5th studied target; master slayer')],
           items=[('two +1 short swords, then +2', 'attack and damage'), ('[[Belt of Giant Strength]]', 'Str'), ('mithral breastplate', 'AC'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Amulet of Natural Armor]]', 'AC')],
           weak=['You must full attack: a foe that moves away each round costs you most of your damage.',
                 'Two magic weapons cost twice as much.', 'Only one sneak attack talent applies to each hit, so pick bleeding attack for most hits.'],
           eitr='Power Attack is removed. The EitR two-weapon list puts Greater Two-Weapon Fighting (both extra attacks) at 6th, so take '
                'Two-Weapon Rend with the 10th-level pick. Weapon Focus covers all light blades.', classes=R, ask=[E, S])

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Fencer', rating=4, tags=['melee', 'finesse', 'solo'],
           pitch='A rapier, Dexterity to hit and to damage, and the deceptive combat style: Improved Feint at 4th and Greater Feint at 6th with '
                 'no Combat Expertise or Int 13. A feint as a move action denies the foe its Dex against you, and Greater Feint denies it '
                 'against every melee attack until your next turn, so you and your allies get sneak attacks without a flank.',
           online='4th (move-action feint); strong at 6th (Greater Feint).',
           round='Round 1: study the foe and attack (it is flat-footed if it hasn\'t acted). Round 2+: feint (move action) and attack, or, '
                 'once an ally flanks with you, full attack. From 7th, study is a swift action.',
           build=[('Race', '[[Half-Elf]] (feint favored class bonus) or [[Human]].'),
                  ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 14, Wis 14, Cha 10. Increases to Dex.'),
                  ('Archetype', 'None.'),
                  ('Weapon', 'A rapier.'),
                  ('Feats', '[[Weapon Focus]] (rapier), [[Dodge]], [[Fencing Grace]], [[Improved Initiative]], [[Combat Reflexes]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Iron Will]], [[Sickening Critical]], [[Improved Iron Will]], '
                            '[[Staggering Critical]]; style: [[Improved Feint]], [[Greater Feint]].'),
                  ('Talents', '[[Finesse Rogue]] (Weapon Finesse), [[Ranger Combat Style]] ([[Deceptive]]) twice, [[Slowing Strike]], '
                              '[[Opportunist]], [[Bleeding Attack]], [[Powerful Sneak]], [[Deadly Sneak]], [[Hunter\'s Surprise]], [[Fast Stealth]].')],
           levels=[(1, 'Weapon Focus (rapier), Dodge (human); studied target'),
                   (2, 'talent: finesse rogue (T); Weapon Finesse (bonus)'), (3, 'Fencing Grace; sneak attack +1d6'),
                   (4, 'talent: ranger combat style, deceptive (T); Improved Feint (bonus)'), (5, 'Improved Initiative; 2nd studied target'),
                   (6, 'talent: ranger combat style, deceptive (T); Greater Feint (bonus); sneak attack +2d6'),
                   (7, 'Combat Reflexes; stalker'), (8, 'talent: slowing strike (T)'), (9, 'Improved Critical (rapier); sneak attack +3d6'),
                   (10, 'advanced talent: opportunist (T); 3rd studied target'), (11, 'Critical Focus; swift tracker'),
                   (12, 'talent: bleeding attack (T); sneak attack +4d6'), (13, 'Iron Will; slayer\'s advance'),
                   (14, 'talent: powerful sneak (T); quarry'), (15, 'Sickening Critical; 4th studied target, sneak attack +5d6'),
                   (16, 'advanced talent: deadly sneak (T)'), (17, 'Improved Iron Will'),
                   (18, 'advanced talent: hunter\'s surprise (T); sneak attack +6d6'), (19, 'Staggering Critical; improved quarry'),
                   (20, 'talent: fast stealth (T); 5th studied target; The Right Spot capstone')],
           items=[('+1 rapier, then +2', 'attack and damage'), ('[[Belt of Incredible Dexterity]]', 'attack, damage and AC'),
                  ('mithral chain shirt', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Feinting costs your move action: one attack a round until an ally flanks with you.',
                 'Creatures that can\'t be fooled (mindless, or with no Int) ignore feints: flank them instead.'],
           eitr='Weapon Finesse is removed, so the finesse rogue talent does nothing (take weapon training). Fencing Grace names Weapon Finesse, '
                'and the deceptive style should give Deft Maneuvers in place of Improved Feint: agree both (Ask Your GM).', classes=R, ask=[E, S])

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Shadow Killer (Stygian Slayer)', rating=4, tags=['melee', 'stealth', 'assassin'],
           pitch='Invisibility from 4th, a falchion and assassinate. Each use of invisibility makes your next attack a sneak attack, and from '
                 '7th spell use lets you use wands of greater invisibility and other illusions. Shadowy mist form carries you through '
                 'keyholes and out of trouble. From 12th, a foe that never saw you coming can die from one blow.',
           online='4th (invisibility); strong at 7th (spell use) and 12th (assassinate).',
           round='Before the fight: go invisible and study the target. Round 1: a sneak attack from invisibility (or assassinate after a round of '
                 'study). Round 2+: full attack from a flank; Shadow Strike keeps sneak attack working in darkness and fog.',
           build=[('Race', '[[Human]].'),
                  ('Scores', MELEE),
                  ('Archetype', '[[Stygian Slayer]]: light armor only; invisibility (4th), spell use (7th), shadowy mist form (10th).'),
                  ('Weapon', 'A falchion: two-handed, 18–20.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Improved Initiative]], [[Shadow Strike]], [[Iron Will]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Dreadful Carnage]], [[Staggering Critical]], [[Improved Iron Will]], [[Combat Reflexes]].'),
                  ('Talents', '[[Weapon Training]], [[Slowing Strike]], [[Surprise Attack]], [[Assassinate]], [[Fast Stealth]], '
                              '[[Hunter\'s Surprise]], [[Powerful Sneak]], [[Deadly Sneak]].')],
           levels=[(1, 'Power Attack, Furious Focus (human); studied target'),
                   (2, 'talent: weapon training (T); Weapon Focus (falchion) (bonus)'), (3, 'Improved Initiative; sneak attack +1d6'),
                   (4, 'invisibility 1/day (archetype)'), (5, 'Shadow Strike; 2nd studied target'),
                   (6, 'talent: slowing strike (T); sneak attack +2d6'), (7, 'Iron Will; spell use (archetype)'),
                   (8, 'talent: surprise attack (T); invisibility 2/day'), (9, 'Improved Critical (falchion); sneak attack +3d6'),
                   (10, 'shadowy mist form (archetype); 3rd studied target'), (11, 'Critical Focus; swift tracker'),
                   (12, 'advanced talent: assassinate (T); invisibility 3/day; sneak attack +4d6'), (13, 'Dreadful Carnage; slayer\'s advance'),
                   (14, 'talent: fast stealth (T); quarry'), (15, 'Staggering Critical; 4th studied target, sneak attack +5d6'),
                   (16, 'advanced talent: hunter\'s surprise (T); invisibility 4/day'), (17, 'Improved Iron Will'),
                   (18, 'talent: powerful sneak (T); sneak attack +6d6'), (19, 'Combat Reflexes; improved quarry'),
                   (20, 'advanced talent: deadly sneak (T); invisibility 5/day; master slayer')],
           items=[('+1 falchion, then +2', 'attack and damage'), ('mithral chain shirt', 'light armor'), ('a wand of greater invisibility', 'from 7th'),
                  ('[[Belt of Giant Strength]]', 'Str'), ('[[Cloak of Elvenkind]]', 'Stealth')],
           weak=['Light armor only, on a front-liner: buy mithral and a ring of protection early.',
                 'Invisibility ends when you attack; only greater invisibility from a wand lasts the fight.'],
           eitr='Power Attack is removed: take Toughness at 1st. Furious Focus and Dreadful Carnage name Power Attack (Ask Your GM).', classes=R,
           ask=[E])

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Trip Hunter', rating=4, tags=['melee', 'control', 'reach'],
           pitch='A guisarme, reach and the unbalancing trick talent: Improved Trip at 2nd with no Combat Expertise, and Greater Trip at 6th. '
                 'Foes who close on you provoke, foes you trip provoke again, and Combat Patrol stretches your threatened area. Slowing strike '
                 'and opportunist turn every flank into a cage.',
           online='2nd (Improved Trip); strong at 6th (Greater Trip) and 11th (Combat Patrol).',
           round='Round 1: study the foe and attack from 10 ft. Round 2+: trip in place of your first attack (Greater Trip gives a free attack '
                 'when it falls), then full attack; a prone foe that stands provokes. Flank with an ally for sneak attack.',
           build=[('Race', '[[Human]].'),
                  ('Scores', MELEE),
                  ('Archetype', 'None.'),
                  ('Weapon', 'A guisarme (reach, trip).'),
                  ('Feats', '[[Power Attack]], [[Combat Reflexes]], [[Weapon Focus]] (guisarme), [[Furious Focus]], [[Dodge]], [[Mobility]], '
                            '[[Combat Patrol]], [[Improved Critical]], [[Critical Focus]], [[Staggering Critical]], [[Iron Will]]; talents: '
                            '[[Improved Trip]], [[Greater Trip]].'),
                  ('Talents', '[[Unbalancing Trick]], [[Slowing Strike]], [[Combat Trick]] (Greater Trip), [[Bleeding Attack]], [[Opportunist]], '
                              '[[Studied Ally]], [[Powerful Sneak]], [[Deadly Sneak]], [[Blood Reader]], [[Woodland Stride]].')],
           levels=[(1, 'Power Attack, Combat Reflexes (human); studied target'),
                   (2, 'talent: unbalancing trick (T); Improved Trip (bonus)'), (3, 'Weapon Focus (guisarme); sneak attack +1d6'),
                   (4, 'talent: slowing strike (T)'), (5, 'Furious Focus; 2nd studied target'),
                   (6, 'talent: combat trick (T); Greater Trip (bonus); sneak attack +2d6'), (7, 'Dodge; stalker'),
                   (8, 'talent: bleeding attack (T)'), (9, 'Mobility; sneak attack +3d6'), (10, 'advanced talent: opportunist (T); 3rd studied target'),
                   (11, 'Combat Patrol; swift tracker'), (12, 'talent: studied ally (T); sneak attack +4d6'),
                   (13, 'Improved Critical (guisarme); slayer\'s advance'), (14, 'talent: powerful sneak (T); quarry'),
                   (15, 'Critical Focus; 4th studied target, sneak attack +5d6'), (16, 'advanced talent: deadly sneak (T)'),
                   (17, 'Staggering Critical'), (18, 'talent: blood reader (T); sneak attack +6d6'), (19, 'Iron Will; improved quarry'),
                   (20, 'advanced talent: woodland stride (T); 5th studied target; master slayer')],
           items=[('+1 guisarme, then +2', 'attack, damage and trips'), ('[[Belt of Giant Strength]]', 'Str'), ('mithral breastplate', 'AC'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Freedom of Movement]]', 'grapples')],
           weak=['Prone foes take –4 AC against melee but are not denied Dex: you still need a flank for sneak attack.',
                 'Big and many-legged foes are hard or impossible to trip.'],
           eitr='Improved Trip is folded into Deft Maneuvers: agree that unbalancing trick grants it (Ask Your GM). Greater Trip then needs Deft '
                'Maneuvers, Dex 13 and BAB +6. Power Attack is removed; Mobility is part of Dodge, so take Toughness at 9th.', classes=R, ask=[E])

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Iron Warden', rating=4, tags=['melee', 'defender'],
           pitch='Full plate, a heavy shield and a longsword: the slayer as bodyguard. Armored marauder and armored swiftness let you wear heavy '
                 'armor at full speed; Studied Ally adds your studied target bonus to aid another, and Bodyguard spends your attacks of '
                 'opportunity on an adjacent ally\'s AC. In Harm\'s Way takes the hit that would have dropped the party\'s caster.',
           online='3rd (Bodyguard); strong at 6th (full speed in heavy armor) and 7th (In Harm\'s Way).',
           round='Round 1: study the foe (or your most fragile ally, with Studied Ally) and step next to the caster. Round 2+: attack the foe '
                 'that engages you; aid the ally\'s AC with attacks of opportunity; flank when you can for sneak attack.',
           build=[('Race', '[[Human]] or [[Halfling]] (dodge AC against your studied target).'),
                  ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 14, Wis 12, Cha 10. Increases to Str.'),
                  ('Archetype', 'None.'),
                  ('Weapon', 'A longsword and a heavy shield, in full plate.'),
                  ('Feats', '[[Combat Reflexes]], [[Power Attack]], [[Bodyguard]], [[Weapon Focus]] (longsword), [[In Harm\'s Way]], [[Step Up]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Iron Will]], [[Improved Iron Will]], [[Staggering Critical]].'),
                  ('Talents', '[[Armored Marauder]], [[Studied Ally]], [[Armored Swiftness]], [[Combat Trick]], [[Opportunist]], [[Slowing Strike]], '
                              '[[Bleeding Attack]], [[Feat (advanced)|a feat]] (Toughness), [[Blood Reader]], [[Powerful Sneak]].')],
           levels=[(1, 'Combat Reflexes, Power Attack (human); studied target'),
                   (2, 'talent: armored marauder (T)'), (3, 'Bodyguard; sneak attack +1d6'), (4, 'talent: studied ally (T)'),
                   (5, 'Weapon Focus (longsword); 2nd studied target'), (6, 'talent: armored swiftness (T); sneak attack +2d6'),
                   (7, 'In Harm\'s Way; stalker'), (8, 'talent: combat trick (T); Shield Focus (bonus)'), (9, 'Step Up; sneak attack +3d6'),
                   (10, 'advanced talent: opportunist (T); 3rd studied target'), (11, 'Improved Critical (longsword); swift tracker'),
                   (12, 'talent: slowing strike (T); sneak attack +4d6'), (13, 'Critical Focus; slayer\'s advance'),
                   (14, 'talent: bleeding attack (T); quarry'), (15, 'Iron Will; 4th studied target, sneak attack +5d6'),
                   (16, 'advanced talent: feat (T); Toughness (bonus)'), (17, 'Improved Iron Will'),
                   (18, 'talent: blood reader (T); sneak attack +6d6'), (19, 'Staggering Critical; improved quarry'),
                   (20, 'talent: powerful sneak (T); 5th studied target; master slayer')],
           items=[('[[Full Plate]], +1 then +2', 'AC'), ('+1 longsword, then +2', 'attack and damage'), ('heavy shield, +1 then +2', 'AC'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Less damage than any other slayer: a one-handed weapon and feats spent on defense.',
                 'Armored marauder may be an advanced talent at your table (Ask Your GM); if so, start in a breastplate and take it at 10th.'],
           eitr='Power Attack is removed: take Toughness at 1st and drop the advanced talent feat for another talent. Shield Focus also adds +4 AC '
                'against ranged attacks under EitR.', classes=R, ask=[A, E])

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Bounty Hunter', rating=3, tags=['melee', 'nonlethal', 'control'],
           pitch='Bring them back alive. A greatclub, Enforcer and Shatter Defenses: every nonlethal hit lets you demoralize the foe for free, and '
                 'Shatter Defenses makes a shaken foe flat-footed, so your sneak attacks land and Sap Master rolls their dice twice. Jaguar\'s '
                 'grace makes the whole kit nonlethal with no penalty, and incapacitate knocks a studied foe out from 10th.',
           online='4th (nonlethal sneak attack with jaguar\'s grace); strong at 9th (Sap Master) and 13th (Shatter Defenses).',
           round='Round 1: study the foe and hit it: Enforcer demoralizes it. Round 2+: full attack; against a shaken foe Shatter Defenses (13th) '
                 'makes every hit a flat-footed sneak attack. Swap a sneak attack for a dirty trick (blind, entangle) when you need control.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 12, Wis 10, Cha 14. Cha for Intimidate; increases to Str.'),
                  ('Archetype', '[[Bounty Hunter]]: light armor and light shields; dirty trick (2nd), submission hold (6th), incapacitate (10th).'),
                  ('Weapon', 'A greatclub (two-handed, bludgeoning), plus a net and a lasso.'),
                  ('Feats', '[[Power Attack]], [[Enforcer]], [[Sap Adept]], [[Furious Focus]], [[Weapon Focus]] (greatclub), [[Sap Master]], '
                            '[[Dazzling Display]], [[Shatter Defenses]], [[Improved Critical]], [[Critical Focus]], [[Iron Will]].'),
                  ('Talents', '[[Jaguar\'s Grace]], [[Jaguar\'s Pounce]], [[Jaguar\'s Protection]], [[Slowing Strike]], [[Knock-Out Blow]], '
                              '[[Hard to Fool]], [[Foil Scrutiny]].')],
           levels=[(1, 'Power Attack, Enforcer (human); studied target'), (2, 'dirty trick (archetype)'), (3, 'Sap Adept; sneak attack +1d6'),
                   (4, 'talent: jaguar\'s grace (T)'), (5, 'Furious Focus; 2nd studied target'),
                   (6, 'submission hold (archetype); sneak attack +2d6'), (7, 'Weapon Focus (greatclub); stalker'),
                   (8, 'talent: jaguar\'s pounce (T)'), (9, 'Sap Master; sneak attack +3d6'), (10, 'incapacitate (archetype); 3rd studied target'),
                   (11, 'Dazzling Display; swift tracker'), (12, 'talent: jaguar\'s protection (T); sneak attack +4d6'),
                   (13, 'Shatter Defenses; slayer\'s advance'), (14, 'talent: slowing strike (T); quarry'),
                   (15, 'Improved Critical (greatclub); 4th studied target, sneak attack +5d6'), (16, 'advanced talent: knock-out blow (T)'),
                   (17, 'Critical Focus'), (18, 'talent: hard to fool (T); sneak attack +6d6'), (19, 'Iron Will; improved quarry'),
                   (20, 'talent: foil scrutiny (T); 5th studied target; master slayer (knock out)')],
           items=[('+1 greatclub, then +2', 'attack and damage'), ('mithral chain shirt', 'light armor'), ('[[Belt of Giant Strength]]', 'Str'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Tanglefoot Bag]]', 'slow a runner')],
           weak=['Undead, constructs and many oozes are immune to nonlethal damage: carry a lethal weapon and switch.',
                 'Shatter Defenses comes late (13th); before that you need a flank like everyone else.'],
           eitr='Power Attack is removed: take Toughness at 1st. EitR already removes the –4 for nonlethal damage, but you can\'t confirm critical '
                'hits on nonlethal attacks, so drop Improved Critical and Critical Focus for Toughness and Iron Will earlier.', classes=R, ask=[E])

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Hidden Sniper (Sniper)', rating=4, tags=['archer', 'stealth'],
           pitch='A longbow from hiding. The sniper archetype costs only track: it halves range penalties, and your first shot at a foe that '
                 'doesn\'t know you are there ignores the 30-ft. sneak attack limit and adds your slayer level to the sneak attack. Camouflage '
                 'and stealthy sniper keep you hidden between shots, and marksman\'s shot doubles the dice of one shot at your studied target.',
           online='2nd (deadly sniper); strong at 10th (stealthy sniper) and 12th (marksman\'s shot).',
           round='Before the fight: hide, study the target from cover. Round 1: the opening shot (deadly sniper; from 12th, marksman\'s shot), then '
                 'Stealth to snipe again (–20, –10 from 10th). Round 2+: snipe, or full attack once you are found.',
           build=[('Race', '[[Human]], [[Elf]] or [[Wayang]] (studied target Stealth from the favored class bonus).'),
                  ('Scores', ARCHER),
                  ('Archetype', '[[Sniper]]: accuracy (1st), deadly sniper (2nd); replaces only track.'),
                  ('Weapon', 'A composite longbow at your Strength.'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Deadly Aim]], [[Weapon Focus]] (longbow), [[Improved Initiative]], '
                            '[[Clustered Shots]], [[Improved Critical]], [[Critical Focus]], [[Iron Will]], [[Improved Iron Will]], '
                            '[[Staggering Critical]]; style: [[Rapid Shot]], [[Manyshot]].'),
                  ('Talents', '[[Ranger Combat Style]] ([[Archery]]) twice, [[Camouflage]], [[Sniper\'s Eye]], [[Stealthy Sniper]], '
                              '[[Marksman\'s Shot]], [[Deadly Range]] twice, [[Assassinate]], [[Fast Stealth]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); accuracy (archetype)'),
                   (2, 'deadly sniper (archetype); talent: ranger combat style, archery (T); Rapid Shot (bonus)'), (3, 'Deadly Aim; sneak attack +1d6'),
                   (4, 'talent: camouflage (T)'), (5, 'Weapon Focus (longbow); 2nd studied target'),
                   (6, 'talent: ranger combat style, archery (T); Manyshot (bonus); sneak attack +2d6'), (7, 'Improved Initiative; stalker'),
                   (8, 'talent: sniper\'s eye (T)'), (9, 'Clustered Shots; sneak attack +3d6'), (10, 'advanced talent: stealthy sniper (T); 3rd studied target'),
                   (11, 'Improved Critical (longbow); swift tracker'), (12, 'talent: marksman\'s shot (T); sneak attack +4d6'),
                   (13, 'Critical Focus; slayer\'s advance'), (14, 'talent: deadly range (T); quarry'),
                   (15, 'Iron Will; 4th studied target, sneak attack +5d6'), (16, 'advanced talent: assassinate (T)'), (17, 'Improved Iron Will'),
                   (18, 'talent: deadly range (T); sneak attack +6d6'), (19, 'Staggering Critical; improved quarry'),
                   (20, 'talent: fast stealth (T); 5th studied target; master slayer')],
           items=[('+1 composite longbow, then +2', 'attack and damage'), ('[[Cloak of Elvenkind]]', 'Stealth'),
                  ('[[Belt of Incredible Dexterity]]', 'Dex'), ('[[Eyes of the Eagle]]', 'Perception'), ('mithral chain shirt', 'AC')],
           weak=['Deadly sniper works once per foe: after the first shot it knows you are there.',
                 'Sniping takes your move action, so you make one attack a round while you stay hidden.'],
           eitr='Deadly Aim is removed: take Toughness. The archery style list changes; Rapid Shot and Point-Blank Shot need Precise Shot, taken at '
                '1st.', classes=R, ask=[E, S, A])

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Vanguard (Vanguard)', rating=4, tags=['melee', 'teamwork', 'party'],
           pitch='The slayer as squad leader. Tactician gives a teamwork feat at 2nd and lets you share one with every ally within 30 ft. for '
                 'rounds; with Precise Strike shared, every flanking ally adds 1d6 to each hit. Vanguard\'s bond hands allies half your studied '
                 'target bonus, and from 7th you always act in the surprise round. Outflank and Paired Opportunists round out the kit.',
           online='2nd (tactician: Precise Strike for the party); strong at 4th (vanguard\'s bond) and 9th (Paired Opportunists).',
           round='Round 1: you always act in the surprise round. Share Precise Strike (standard action) or study the foe and attack. Round 2+: '
                 'vanguard\'s bond (move action) on the main foe, then attack from a flank.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 15, Wis 12, Cha 8. Int for vanguard\'s bond rounds; increases to Str.'),
                  ('Archetype', '[[Vanguard]]: lookout (1st), tactician (2nd), vanguard\'s bond (4th), ever ready (7th).'),
                  ('Weapon', 'A greataxe.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Weapon Focus]] (greataxe), [[Outflank]], [[Combat Reflexes]], '
                            '[[Paired Opportunists]], [[Improved Critical]], [[Critical Focus]], [[Shake It Off]], [[Staggering Critical]], '
                            '[[Iron Will]]; tactician: [[Precise Strike]].'),
                  ('Talents', 'Extra tactician uses at 8th, 14th and 20th; [[Slowing Strike]], [[Opportunist]], [[Bleeding Attack]], '
                              '[[Studied Ally]], [[Hunter\'s Surprise]].')],
           levels=[(1, 'Power Attack, Furious Focus (human); lookout (archetype)'), (2, 'tactician: Precise Strike (bonus)'),
                   (3, 'Weapon Focus (greataxe); sneak attack +1d6'), (4, 'vanguard\'s bond (archetype)'), (5, 'Outflank; 2nd studied target'),
                   (6, 'talent: slowing strike (T); sneak attack +2d6'), (7, 'Combat Reflexes; ever ready (archetype)'),
                   (8, 'one more tactician use a day (archetype)'), (9, 'Paired Opportunists; sneak attack +3d6'),
                   (10, 'advanced talent: opportunist (T); 3rd studied target'), (11, 'Improved Critical (greataxe); swift tracker'),
                   (12, 'talent: bleeding attack (T); sneak attack +4d6'), (13, 'Critical Focus; slayer\'s advance'),
                   (14, 'one more tactician use a day (archetype); quarry'), (15, 'Shake It Off; 4th studied target, sneak attack +5d6'),
                   (16, 'talent: studied ally (T)'), (17, 'Staggering Critical'), (18, 'advanced talent: hunter\'s surprise (T); sneak attack +6d6'),
                   (19, 'Iron Will; improved quarry'), (20, 'one more tactician use a day (archetype); 5th studied target; master slayer')],
           items=[('+1 greataxe, then +2', 'attack and damage'), ('[[Belt of Giant Strength]]', 'Str'), ('mithral breastplate', 'AC'),
                  ('[[Headband of Vast Intelligence]]', 'bond rounds and skills'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Sharing a teamwork feat costs a standard action, once a day until you spend talents on more uses.',
                 'Vanguard\'s bond doesn\'t stack with an ally\'s own favored enemy or studied target.'],
           eitr='Power Attack is removed: take Toughness at 1st. Furious Focus names Power Attack (Ask Your GM). Teamwork feats are unchanged.',
           classes=R, ask=[E])

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Knife Thrower (Cutthroat)', rating=3, tags=['ranged', 'thrown', 'urban'],
           pitch='A city killer with a bandolier of daggers. Quick Draw and the thrown weapon combat style let you throw from both hands in a full '
                 'attack, and Close-Quarters Thrower lets you do it in melee without provoking. The cutthroat studies a foe for free in the '
                 'surprise round, so your opening volley is all sneak attacks with your studied target bonus.',
           online='4th (two-weapon throwing); strong at 9th (Improved Two-Weapon Fighting) and 15th (Greater).',
           round='Round 1 (surprise): study a foe for free with opportune target and throw at it while it is flat-footed. Round 2+: full attack '
                 'with daggers from both hands within 30 ft. (sneak attack range), or from a flank in melee.',
           build=[('Race', '[[Human]] or [[Catfolk]].'),
                  ('Scores', ARCHER),
                  ('Archetype', '[[Cutthroat]]: street stalker (1st), opportune target (2nd), stab and grab (6th).'),
                  ('Weapon', 'Ten or more daggers (a [[Blinkback Belt]] returns them).'),
                  ('Feats', '[[Point-Blank Shot]], [[Quick Draw]], [[Precise Shot]], [[Rapid Shot]], [[Weapon Focus]] (dagger), '
                            '[[Improved Two-Weapon Fighting]], [[Improved Critical]], [[Critical Focus]], [[Greater Two-Weapon Fighting]], '
                            '[[Iron Will]], [[Sickening Critical]]; style: [[Two-Weapon Fighting]], [[Close-Quarters Thrower]].'),
                  ('Talents', '[[Ranger Combat Style]] ([[Thrown Weapon]]) twice, [[Deadly Range]] twice, [[Bleeding Attack]], '
                              '[[Powerful Sneak]], [[Deadly Sneak]], [[Slowing Strike]].')],
           levels=[(1, 'Point-Blank Shot, Quick Draw (human); street stalker (archetype)'), (2, 'opportune target (archetype)'),
                   (3, 'Precise Shot; sneak attack +1d6'), (4, 'talent: ranger combat style, thrown weapon (T); Two-Weapon Fighting (bonus)'),
                   (5, 'Rapid Shot; 2nd studied target'), (6, 'stab and grab (archetype); sneak attack +2d6'),
                   (7, 'Weapon Focus (dagger); stalker'), (8, 'talent: ranger combat style, thrown weapon (T); Close-Quarters Thrower (bonus)'),
                   (9, 'Improved Two-Weapon Fighting; sneak attack +3d6'), (10, 'talent: deadly range (T); 3rd studied target'),
                   (11, 'Improved Critical (dagger)'), (12, 'talent: bleeding attack (T); sneak attack +4d6'), (13, 'Critical Focus; slayer\'s advance'),
                   (14, 'talent: deadly range (T); quarry'), (15, 'Greater Two-Weapon Fighting; 4th studied target, sneak attack +5d6'),
                   (16, 'talent: powerful sneak (T)'), (17, 'Iron Will'), (18, 'advanced talent: deadly sneak (T); sneak attack +6d6'),
                   (19, 'Sickening Critical; improved quarry'), (20, 'talent: slowing strike (T); 5th studied target; master slayer')],
           items=[('+1 daggers', 'attack and damage'), ('[[Blinkback Belt]]', 'returning daggers'), ('[[Belt of Incredible Dexterity]]', 'Dex'),
                  ('mithral chain shirt', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Daggers deal 1d4: your damage is studied target, sneak attack and Strength.',
                 'Every dagger needs its own enchantment; a blinkback belt holds only four light weapons.'],
           eitr='Rapid Shot and Point-Blank Shot need Precise Shot: take Precise Shot at 1st and Point-Blank Shot at 3rd. Greater Two-Weapon '
                'Fighting gives both extra attacks (Dex 15, BAB +6), so take it at 9th and Toughness at 15th.', classes=R, ask=[E, S])

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Grave Warden (Grave Warden)', rating=3, tags=['melee', 'undead'],
           pitch='A hunter of the dead with a longsword and a satchel of holy water. Quick Draw pulls a flask as a weapon; a swift action pours it '
                 'on your blade so your next hit on an undead adds holy water damage. You ward yourself against death at 7th and destroy a '
                 'studied undead with dustbringer from 10th. Trapfinding handles the tombs.',
           online='2nd (holy water sprinkler); strong at 7th (death ward) and 10th (dustbringer).',
           round='Round 1: study the undead (move action), pour holy water on your sword (swift action), attack. Round 2+: attack, pouring again '
                 'each round you can spare the swift action; flank for sneak attack.',
           build=[('Race', '[[Human]].'),
                  ('Scores', MELEE),
                  ('Archetype', '[[Grave Warden]]: holy water sprinkler (2nd), death ward (7th), dustbringer (10th).'),
                  ('Weapon', 'A longsword in one hand, the other free for holy water.'),
                  ('Feats', '[[Power Attack]], [[Quick Draw]], [[Weapon Focus]] (longsword), [[Blind-Fight]], [[Improved Initiative]], [[Iron Will]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Improved Iron Will]], [[Toughness]], [[Lightning Reflexes]].'),
                  ('Talents', '[[Trapfinding]], [[Combat Trick]] (Step Up), [[Studied Ally]], [[Slowing Strike]], [[Opportunist]], '
                              '[[Powerful Sneak]], [[Deadly Sneak]], [[Trap Spotter]].')],
           levels=[(1, 'Power Attack, Quick Draw (human); studied target'), (2, 'holy water sprinkler (archetype)'),
                   (3, 'Weapon Focus (longsword); sneak attack +1d6'), (4, 'talent: trapfinding (T)'), (5, 'Blind-Fight; 2nd studied target'),
                   (6, 'talent: combat trick (T); Step Up (bonus); sneak attack +2d6'), (7, 'Improved Initiative; death ward (archetype)'),
                   (8, 'talent: studied ally (T)'), (9, 'Iron Will; sneak attack +3d6'), (10, 'dustbringer (archetype); 3rd studied target'),
                   (11, 'Improved Critical (longsword); swift tracker'), (12, 'talent: slowing strike (T); sneak attack +4d6'),
                   (13, 'Critical Focus; slayer\'s advance'), (14, 'advanced talent: opportunist (T); quarry'),
                   (15, 'Improved Iron Will; 4th studied target, sneak attack +5d6'), (16, 'talent: powerful sneak (T)'), (17, 'Toughness'),
                   (18, 'advanced talent: deadly sneak (T); sneak attack +6d6'), (19, 'Lightning Reflexes; improved quarry'),
                   (20, 'talent: trap spotter (T); 5th studied target; master slayer')],
           items=[('+1 longsword, then a ghost touch longsword', 'incorporeal undead'), ('[[Holy Water]]', 'by the case'),
                  ('mithral breastplate', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Goggles of Night]]', 'tombs are dark')],
           weak=['Outside an undead campaign the archetype does little; holy water costs 25 gp a flask.',
                 'Sneak attack needs a flank, and some undead are immune to it as their entry says.'],
           eitr='Power Attack is removed: take Toughness at 1st and Shadow Strike at 17th.', classes=R, ask=[E])

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Ghost Hunter (Spiritslayer)', rating=3, tags=['melee', 'undead', 'invisible foes'],
           pitch='A greatsword against ghosts, shadows and invisible stalkers. Spirit sense gives Blind-Fight at 2nd and lets you pinpoint '
                 'invisible creatures without the +20 to the DC; the spiritslayer\'s own talents add Improved and Greater Blind-Fight. From 7th '
                 'your attacks count as magic against an incorporeal studied target, and your sneak attack works on it.',
           online='2nd (spirit sense); strong at 7th (ghost slayer) and 10th (greater spirit sense).',
           round='Round 1: Perception to pinpoint the invisible foe, then study it as a swift action and attack. Round 2+: full attack; Blind-Fight '
                 'rerolls miss chances and slowing strike drops a flier\'s maneuverability.',
           build=[('Race', '[[Human]].'),
                  ('Scores', MELEE),
                  ('Archetype', '[[Spiritslayer]]: spirit sense (2nd), ghost slayer (7th), spiritslayer talents.'),
                  ('Weapon', 'A greatsword, ghost touch when you can afford it.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Weapon Focus]] (greatsword), [[Improved Initiative]], [[Iron Will]], [[Step Up]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Improved Iron Will]], [[Dreadful Carnage]], [[Staggering Critical]]; '
                            'spirit sense: [[Blind-Fight]].'),
                  ('Talents', 'Improved spirit sense, disrupt possession and greater spirit sense (spiritslayer talents); [[Slowing Strike]], '
                              '[[Opportunist]], [[Studied Ally]], [[Powerful Sneak]], [[Deadly Sneak]], [[Foil Scrutiny]].')],
           levels=[(1, 'Power Attack, Furious Focus (human); studied target'), (2, 'spirit sense: Blind-Fight (bonus)'),
                   (3, 'Weapon Focus (greatsword); sneak attack +1d6'), (4, 'talent: slowing strike (T)'), (5, 'Improved Initiative; 2nd studied target'),
                   (6, 'talent: improved spirit sense (T); Improved Blind-Fight (bonus); sneak attack +2d6'), (7, 'Iron Will; ghost slayer (archetype)'),
                   (8, 'talent: disrupt possession (T)'), (9, 'Step Up; sneak attack +3d6'),
                   (10, 'talent: greater spirit sense (T); Greater Blind-Fight (bonus); 3rd studied target'),
                   (11, 'Improved Critical (greatsword); swift tracker'), (12, 'advanced talent: opportunist (T); sneak attack +4d6'),
                   (13, 'Critical Focus; slayer\'s advance'), (14, 'talent: studied ally (T); quarry'),
                   (15, 'Improved Iron Will; 4th studied target, sneak attack +5d6'), (16, 'talent: powerful sneak (T)'), (17, 'Dreadful Carnage'),
                   (18, 'advanced talent: deadly sneak (T); sneak attack +6d6'), (19, 'Staggering Critical; improved quarry'),
                   (20, 'talent: foil scrutiny (T); 5th studied target; master slayer')],
           items=[('+1 greatsword, then +1 ghost touch', 'incorporeal foes'), ('[[Belt of Giant Strength]]', 'Str'),
                  ('mithral breastplate', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Without a ghost touch weapon, your damage against incorporeal foes is halved (sneak attack too, until 14th).',
                 'Strongest only where ghosts and invisible foes are common.'],
           eitr='Power Attack is removed: take Toughness at 1st. Furious Focus and Dreadful Carnage name Power Attack (Ask Your GM).', classes=R,
           ask=[E])

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Contract Killer (Assassin)', rating=3, tags=['melee', 'assassin', 'prestige'],
           pitch='Slayer 5, assassin 10, slayer 5, with a scythe. Reaping stalker makes the scythe hit as a larger weapon and threaten on 19–20 '
                 'at ×4. The assassin adds five sneak attack dice and the death attack: study a foe for 3 rounds and one sneak attack can kill '
                 'or paralyze it. You end with 8d6 sneak attack, two more dice than a single-classed slayer.',
           online='6th (death attack); strong at 15th (angel of death and 7d6 sneak attack).',
           round='Before the fight: study the target for 3 rounds unseen, then strike: death attack. In a fight: study a foe, flank it and full '
                 'attack with the scythe; Shatter Defenses on a shaken foe gives sneak attacks without a flank.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', MELEE),
                  ('Prestige class', '[[Assassin]] at 6th: evil, Disguise 2 ranks, Stealth 5 ranks, and a killing done only to qualify.'),
                  ('Weapon', 'A scythe (two-handed, ×4).'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Weapon Focus]] (scythe), [[Improved Initiative]], [[Dazzling Display]], '
                            '[[Shatter Defenses]], [[Critical Focus]], [[Iron Will]], [[Dreadful Carnage]], [[Staggering Critical]], '
                            '[[Improved Iron Will]].'),
                  ('Talents', '[[Reaping Stalker]], [[Slowing Strike]], [[Bleeding Attack]], [[Surprise Attack]], [[Opportunist]].')],
           levels=[(1, 'Power Attack, Furious Focus (human); slayer 1: studied target'), (2, 'talent: reaping stalker (T)'),
                   (3, 'Weapon Focus (scythe); sneak attack +1d6'), (4, 'talent: slowing strike (T)'), (5, 'Improved Initiative; 2nd studied target'),
                   (6, 'assassin 1: sneak attack +1d6 (2d6 in all), death attack, poison use'), (7, 'Dazzling Display; assassin 2: uncanny dodge'),
                   (8, 'assassin 3: sneak attack +1d6'), (9, 'Shatter Defenses; assassin 4: hidden weapons, true death'),
                   (10, 'assassin 5: improved uncanny dodge, sneak attack +1d6'), (11, 'Critical Focus; assassin 6: quiet death'),
                   (12, 'assassin 7: sneak attack +1d6'), (13, 'Iron Will; assassin 8: hide in plain sight'),
                   (14, 'assassin 9: sneak attack +1d6 (6d6 in all), swift death'), (15, 'Dreadful Carnage; assassin 10: angel of death'),
                   (16, 'slayer 6: talent: bleeding attack (T); sneak attack +1d6'), (17, 'Staggering Critical; slayer 7: stalker'),
                   (18, 'slayer 8: talent: surprise attack (T)'), (19, 'Improved Iron Will; slayer 9: sneak attack +1d6 (8d6 in all)'),
                   (20, 'slayer 10: advanced talent: opportunist (T); 3rd studied target')],
           items=[('+1 scythe, then +2', 'attack and damage'), ('[[Belt of Giant Strength]]', 'Str'), ('mithral breastplate', 'AC'),
                  ('[[Hat of Disguise]]', 'getting close'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Evil only, and the assassin demands a murder to qualify: many tables bar it.',
                 'Studied target stays at +2 until slayer 10 at 20th, and the assassin\'s 3/4 BAB delays your critical feats.',
                 'Reaping stalker may be an advanced talent at your table (Ask Your GM): if so, take slowing strike at 2nd and a falchion.'],
           eitr='Power Attack is removed: take Toughness at 1st. Furious Focus and Dreadful Carnage name Power Attack (Ask Your GM).',
           ask=[ask['evil'], A, E], multiclass='Slayer 5 / Assassin 10 / Slayer 5',
           classes=[['Slayer', 10], ['Assassin', 10]], sequence=[['Slayer', 5], ['Assassin', 10], ['Slayer', 5]])
