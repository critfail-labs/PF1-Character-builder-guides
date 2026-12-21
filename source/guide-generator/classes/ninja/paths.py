"""Ninja tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Ninja BAB by level: 1st +0, 2nd +1, 3rd +2, 5th +3, 7th +5, 8th +6, 11th +8, 12th +9, 15th +11, 20th +15. Feats come at odd levels,
tricks (marked "(trick)", which the rules checks skip) at even levels, master tricks from 10th. A feat a trick grants is written
"Weapon Focus (wakizashi) (bonus: weapon training trick)" so the checks count it for later prerequisites.
"""

NJ = [['Ninja', 20]]
HUMAN_TWF = 'Str 10, Dex 19 (17 + 2), Con 14, Int 12, Wis 10, Cha 14.'


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fourteen ways to play a ninja, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, feats, tricks and items, then a level table. Use it with the rated chapters: every '
        'name links to its rating. Paths assume 25-point buy and official rules; "(trick)" marks a ninja trick. The teal EitR line says what changes '
        'if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Vanishing Blade', rating=5, tags=['melee', 'default'],
           pitch='Two short swords, a flank when you have one and vanishing trick when you don\'t, and the ki attack in every full attack. From 10th, '
                 'invisible blade keeps you invisible all fight: every attack is a sneak attack.',
           online='2nd ([[Vanishing Trick]]); strong at 9th ([[Improved Two-Weapon Fighting]]) and 10th ([[Invisible Blade]]).',
           round='Swift: vanishing trick (1 ki). Then attack: the first hit is a sneak attack. When a flank is open, full attack with both blades and '
                 'spend 1 ki for one more attack instead. From 10th, vanish once and full attack every round.',
           build=[('Race', '[[Human]] (bonus feat), [[Kitsune]] or [[Fetchling]].'),
                  ('Scores', HUMAN_TWF),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Indomitable Faith]].'),
                  ('Feats', 'The two-weapon column of the feat plans: [[Two-Weapon Fighting]], [[Weapon Finesse]], [[Improved Initiative]], [[Dodge]], '
                            '[[Improved Two-Weapon Fighting]], [[Improved Critical]], [[Extra Ki]], [[Greater Two-Weapon Fighting]].'),
                  ('Tricks', '[[Vanishing Trick]], [[Shadow Clone]], [[Combat Trick]] ([[Shadow Strike]]), [[Rogue Talent]] ([[Offensive Defense]]), '
                             '[[Invisible Blade]], [[Evasion]], [[See the Unseen]], [[Advanced Talent]] ([[Improved Evasion]], [[Opportunist]]).')],
           levels=[(1, 'Two-Weapon Fighting, Weapon Finesse (human)'), (2, 'Vanishing Trick (trick); ki pool'), (3, 'Improved Initiative'),
                   (4, 'Shadow Clone (trick); uncanny dodge; Dex +1'), (5, 'Dodge'),
                   (6, 'Combat Trick (trick): Shadow Strike; light steps'), (7, 'Iron Will'),
                   (8, 'Rogue Talent (trick): Offensive Defense; Dex +1'), (9, 'Improved Two-Weapon Fighting'),
                   (10, 'Invisible Blade (trick)'), (11, 'Improved Critical (short sword)'), (12, 'Evasion (trick); Dex +1'),
                   (13, 'Extra Ki'), (14, 'See the Unseen (trick)'), (15, 'Greater Two-Weapon Fighting'),
                   (16, 'Advanced Talent (trick): Improved Evasion; Dex +1'), (17, 'Double Slice'),
                   (18, 'Advanced Talent (trick): Opportunist'), (19, 'Two-Weapon Rend'),
                   (20, 'Ghost Step (trick); Dex +1; Capstone: hidden master')],
           items=[('[[Mithral chain shirt]]', 'AC'), ('[[Agile]] short swords', 'Dex to damage from 7th'), ('[[Belt of Incredible Dexterity]]', 'everything'),
                  ('[[Headband of Alluring Charisma]]', 'ki')],
           weak=['Before 10th, invisibility ends with your first attack: one sneak attack a round unless someone flanks.',
                 'No Dex to damage until you buy agile weapons; Strength 10 means small hits.'],
           eitr='Weapon Finesse is removed (you hit with Dex anyway); Greater Two-Weapon Fighting gives both extra attacks at BAB +6 and +11, so '
                'Improved Two-Weapon Fighting is gone and 1st and 9th each free a feat.',
           ask=[ask['talents']], classes=NJ)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Single Blade', rating=4, tags=['melee'],
           pitch='One wakizashi with Dex to attack and damage from 3rd ([[Slashing Grace]]), a free hand, vanishing trick and the ki attack.',
           online='3rd (Slashing Grace); strong at 10th ([[Invisible Blade]]).',
           round='Swift: vanishing trick, then attack. Full attacks with one blade plus 1 ki for an extra attack. The free hand drinks potions, climbs '
                 'and throws smoke.',
           build=[('Race', '[[Kitsune]] (Dex and Cha), [[Fetchling]] or [[Catfolk]].'),
                  ('Scores', 'Str 6 (8 – 2), Dex 20 (18 + 2), Con 14, Int 10, Wis 10, Cha 16 (14 + 2).'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Dirty Fighter]].'),
                  ('Feats', 'The single-blade column of the feat plans: [[Weapon Finesse]], [[Slashing Grace]], [[Improved Initiative]], '
                            '[[Shadow Strike]], [[Dodge]], [[Improved Critical]], [[Extra Ki]].'),
                  ('Tricks', '[[Weapon Training]] (Weapon Focus), [[Vanishing Trick]], [[Shadow Clone]], [[Rogue Talent]] ([[Offensive Defense]]), '
                             '[[Invisible Blade]], [[Evasion]], [[See the Unseen]].')],
           levels=[(1, 'Weapon Finesse'), (2, 'Weapon Focus (wakizashi) (bonus: weapon training trick)'),
                   (3, 'Slashing Grace (wakizashi)'), (4, 'Vanishing Trick (trick); Dex +1'), (5, 'Improved Initiative'),
                   (6, 'Shadow Clone (trick)'), (7, 'Shadow Strike'), (8, 'Rogue Talent (trick): Offensive Defense; Dex +1'), (9, 'Dodge'),
                   (10, 'Invisible Blade (trick)'), (11, 'Improved Critical (wakizashi)'), (12, 'Evasion (trick); Dex +1'),
                   (13, 'Extra Ki'), (14, 'See the Unseen (trick)'), (15, 'Iron Will'),
                   (16, 'Advanced Talent (trick): Improved Evasion; Dex +1'), (17, 'Critical Focus'), (18, 'Ghost Step (trick)'),
                   (19, 'Bleeding Critical'), (20, 'Advanced Talent (trick): Opportunist; Dex +1; Capstone: hidden master')],
           items=[('[[Wakizashi]]', 'light, slashing, 18 to 20'), ('[[Belt of Incredible Dexterity]]', 'attack and damage'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Fewer attacks than two-weapon fighting.', 'Slashing Grace stops working if the other hand holds anything but a buckler.'],
           eitr='Slashing Grace still names Weapon Finesse, which EitR removes: agree that it is met (Ask Your GM). Weapon Focus covers the light '
                'blades group.', ask=[ask['eitr'], ask['races']], classes=NJ)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Shuriken Storm', rating=4, tags=['ranged'],
           pitch='Shuriken by the handful: drawn like ammunition, [[Rapid Shot]] and [[Flurry of Stars]] for extra throws, and sneak attack on every '
                 'one once [[Invisible Blade]] keeps you hidden.',
           online='3rd ([[Rapid Shot]]); weak before 10th, very strong after (invisible blade).',
           round='Before 10th: vanishing trick, then throw: the first shuriken is a sneak attack (flanking doesn\'t work at range). From 10th: '
                 'vanish once, then full attack every round with flurry of stars (1 ki) and Rapid Shot, all within 30 ft.',
           build=[('Race', '[[Human]], [[Kitsune]] or [[Halfling]].'),
                  ('Scores', 'Str 12, Dex 19 (17 + 2), Con 14, Int 12, Wis 8, Cha 14.'),
                  ('Archetype', 'None.'),
                  ('Feats', 'The shuriken column of the feat plans: [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Improved Initiative]], '
                            '[[Deadly Aim]], [[Clustered Shots]], [[Improved Precise Shot]].'),
                  ('Tricks', '[[Flurry of Stars]], [[Vanishing Trick]], [[Deadly Range]], [[Rogue Talent]] ([[Sniper\'s Eye]]), [[Invisible Blade]], '
                             '[[Evasion]], [[See the Unseen]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human)'), (2, 'Flurry of Stars (trick)'), (3, 'Rapid Shot'),
                   (4, 'Vanishing Trick (trick); Dex +1'), (5, 'Improved Initiative'), (6, 'Deadly Range (trick)'), (7, 'Deadly Aim'),
                   (8, "Rogue Talent (trick): Sniper's Eye; Dex +1"), (9, 'Clustered Shots'), (10, 'Invisible Blade (trick)'),
                   (11, 'Extra Ki'), (12, 'Evasion (trick); Dex +1'), (13, 'Iron Will'), (14, 'See the Unseen (trick)'),
                   (15, 'Improved Precise Shot'), (16, 'Advanced Talent (trick): Improved Evasion; Dex +1'),
                   (17, 'Weapon Focus (shuriken)'), (18, 'Deadly Range (trick)'), (19, 'Lightning Reflexes'),
                   (20, 'Ghost Step (trick); Dex +1; Capstone: hidden master')],
           items=[('[[Shuriken]]', 'buy them masterwork, then magic'), ('[[All the Stars in the Sky]]', 'a trick, not an item: never run out'),
                  ('[[Belt of Incredible Dexterity]]', 'attack')],
           weak=['Ranged attacks can\'t flank: until 10th, sneak attacks come from vanishing trick, flat-footed foes or blinded ones.',
                 'Shuriken deal 1d2: without sneak attack the damage is tiny. Flurry of stars and the ki attack both need your swift action.'],
           eitr='Precise Shot comes first; Point-Blank Shot and Rapid Shot need it. Deadly Aim becomes the free Risky Strike option.', classes=NJ)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Katana', rating=3, tags=['melee', 'strength'],
           pitch='A Strength ninja with a katana one-handed (the class grants proficiency), Power Attack from 3rd, and sneak attack from vanishing trick.',
           online='3rd ([[Power Attack]]); strong at 10th ([[Invisible Blade]]).',
           round='Swift: vanishing trick, then a Power Attack hit with sneak attack. Full attacks plus 1 ki for an extra attack when a flank is open.',
           build=[('Race', '[[Human]] or [[Half-Elf]] (+2 Str).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 14, Con 14, Int 10, Wis 10, Cha 12.'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Improved Initiative]], [[Dodge]], [[Power Attack]], [[Furious Focus]] (with the katana in two hands), [[Shadow Strike]], [[Improved Critical]], [[Critical Focus]].'),
                  ('Tricks', '[[Vanishing Trick]], [[Weapon Training]], [[Shadow Clone]], [[Rogue Talent]] ([[Offensive Defense]]), [[Invisible Blade]], '
                             '[[Evasion]].')],
           levels=[(1, 'Improved Initiative, Dodge (human)'), (2, 'Vanishing Trick (trick)'), (3, 'Power Attack'),
                   (4, 'Weapon Focus (katana) (bonus: weapon training trick); Str +1'), (5, 'Furious Focus (katana in two hands)'), (6, 'Shadow Clone (trick)'),
                   (7, 'Shadow Strike'), (8, 'Rogue Talent (trick): Offensive Defense; Str +1'), (9, 'Iron Will'),
                   (10, 'Invisible Blade (trick)'), (11, 'Improved Critical (katana)'), (12, 'Evasion (trick); Str +1'), (13, 'Extra Ki'),
                   (14, 'See the Unseen (trick)'), (15, 'Critical Focus'), (16, 'Advanced Talent (trick): Improved Evasion; Str +1'),
                   (17, 'Bleeding Critical'), (18, 'Advanced Talent (trick): Crippling Strike'), (19, 'Improved Iron Will'),
                   (20, 'Ghost Step (trick); Str +1; Capstone: hidden master')],
           items=[('[[Katana]]', '1d8, 18 to 20'), ('[[Belt of Giant Strength]]', 'attack and damage'), ('[[Mithral chain shirt]]', 'AC with a low Dex')],
           weak=['Lower AC and Reflex than a Dex ninja.', 'One weapon: fewer attacks than two-weapon fighting.'],
           eitr='Power Attack is removed; the free Risky Strike option replaces it, so 3rd and 5th free two feats. Dodge includes Mobility.',
           classes=NJ)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Smoke Master', rating=3, tags=['control', 'support'],
           pitch='Smoke bombs that stagger, then blind, everything inside, thrown for 1 ki. A controller and escape artist with a big ki pool.',
           online='6th ([[Choking Bomb]]); strong at 10th ([[Blinding Bomb]]).',
           round='Standard: throw a smoke bomb into the foes (staggered on a failed Fort save; blinded from 10th). The smoke gives concealment, '
                 'which stops sneak attacks, so strike the foes who stumble out, or use it to escape.',
           build=[('Race', '[[Kitsune]], [[Fetchling]] or [[Ifrit]] (Dex and Cha).'),
                  ('Scores', 'Str 8 (10 – 2), Dex 18 (16 + 2), Con 14, Int 10, Wis 10, Cha 18 (16 + 2).'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Weapon Finesse]], [[Two-Weapon Fighting]], [[Improved Initiative]], [[Extra Ki]] twice, [[Improved Two-Weapon Fighting]].'),
                  ('Tricks', '[[Smoke Bomb]], [[Poison Bomb]], [[Choking Bomb]], [[Vanishing Trick]], [[Blinding Bomb]], [[See the Unseen]].')],
           levels=[(1, 'Weapon Finesse'), (2, 'Smoke Bomb (trick)'), (3, 'Two-Weapon Fighting'), (4, 'Poison Bomb (trick); Dex +1'),
                   (5, 'Improved Initiative'), (6, 'Choking Bomb (trick)'), (7, 'Extra Ki'), (8, 'Vanishing Trick (trick); Cha +1'),
                   (9, 'Improved Two-Weapon Fighting'), (10, 'Blinding Bomb (trick)'), (11, 'Extra Ki'),
                   (12, 'Invisible Blade (trick); Cha +1'), (13, 'Iron Will'), (14, 'Evasion (trick)'),
                   (15, 'Greater Two-Weapon Fighting'), (16, 'See the Unseen (trick); Cha +1'), (17, 'Extra Ki'),
                   (18, 'Advanced Talent (trick): Improved Evasion'), (19, 'Lightning Reflexes'),
                   (20, 'Ghost Step (trick); Cha +1; Capstone: hidden master')],
           items=[('[[Headband of Alluring Charisma]]', 'save DCs and ki'), ('[[Insanity mist]]', 'inhaled poison for poison bombs'),
                  ('[[Belt of Incredible Dexterity]]', 'AC')],
           weak=['The smoke blocks your party\'s sight as much as the foes\'.', 'Fortitude saves: big monsters shrug it off.'],
           ask=[ask['races']], classes=NJ)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Poisoner', rating=3, tags=['melee', 'poison'],
           pitch='Poison use from 1st, free ki venom every day, poison applied as a swift action, and two doses on one blade: every sneak attack '
                 'carries a save.',
           online='2nd ([[Swift Poisoner]]); strong at 6th ([[Ki Venom]]).',
           round='Swift: apply poison. Then attack a flanked or flat-footed foe: sneak attack plus a Fortitude save each round for several rounds. '
                 'Vanish when you can\'t flank.',
           build=[('Race', '[[Vishkanya]] (poison use, toxic) or [[Drow]].'),
                  ('Scores', 'Str 10, Dex 19 (17 + 2), Con 14, Int 12, Wis 8 (10 – 2), Cha 16 (14 + 2).'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Two-Weapon Fighting]], [[Weapon Finesse]], [[Improved Initiative]], [[Improved Two-Weapon Fighting]], [[Shadow Strike]].'),
                  ('Tricks', '[[Swift Poisoner]], [[Vanishing Trick]], [[Ki Venom]], [[Rogue Talent]] ([[Deadly Cocktail]]), [[Invisible Blade]].')],
           levels=[(1, 'Two-Weapon Fighting'), (2, 'Swift Poisoner (trick)'), (3, 'Weapon Finesse'),
                   (4, 'Vanishing Trick (trick); Cha +1'), (5, 'Improved Initiative'), (6, 'Ki Venom (trick)'), (7, 'Iron Will'),
                   (8, 'Rogue Talent (trick): Deadly Cocktail; Cha +1'), (9, 'Improved Two-Weapon Fighting'),
                   (10, 'Invisible Blade (trick)'), (11, 'Shadow Strike'), (12, 'Evasion (trick); Cha +1'), (13, 'Extra Ki'),
                   (14, 'Advanced Talent (trick): Crippling Strike'), (15, 'Greater Two-Weapon Fighting'),
                   (16, 'Greater Ki Venom (trick); Cha +1'), (17, 'Double Slice'), (18, 'Advanced Talent (trick): Improved Evasion'),
                   (19, 'Lightning Reflexes'), (20, 'See the Unseen (trick); Cha +1; Capstone: hidden master')],
           items=[('[[Large scorpion venom]]', 'cheap Str damage'), ('[[Wyvern poison]]', 'Con damage'), ('[[Deathblade]]', 'the target that matters')],
           weak=['Constructs, undead and many outsiders are immune to poison.', 'Poison costs gold every fight unless you use ki venom.'],
           ask=[ask['races']], classes=NJ)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Infiltrator', rating=3, tags=['social', 'stealth'],
           pitch='A face and spy: disguise as a swift action, a second identity, then any specific person from 10th, with Bluff, Diplomacy and '
                 'Disguise as class skills.',
           online='2nd ([[Sudden Disguise]]); 10th ([[Master Disguise]]).',
           round='Out of combat: talk, sneak, impersonate. In combat: vanish and strike, or slip away under a new face.',
           build=[('Race', '[[Kitsune]] (change shape, Dex and Cha) or [[Human]].'),
                  ('Scores', 'Str 6 (8 – 2), Dex 18 (16 + 2), Con 12, Int 14, Wis 10, Cha 18 (16 + 2).'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Weapon Finesse]], [[Deceitful]], [[Skill Focus]] (Disguise), [[Improved Initiative]], [[Iron Will]].'),
                  ('Tricks', '[[Sudden Disguise]], [[Vanishing Trick]], [[Deep Cover]], [[Many Guises]], [[Master Disguise]], [[Occulted Soul]], [[Invisible Blade]].')],
           levels=[(1, 'Weapon Finesse'), (2, 'Sudden Disguise (trick)'), (3, 'Deceitful'), (4, 'Vanishing Trick (trick); Cha +1'),
                   (5, 'Skill Focus (Disguise)'), (6, 'Deep Cover (trick)'), (7, 'Improved Initiative'),
                   (8, 'Many Guises (trick); Cha +1'), (9, 'Iron Will'), (10, 'Master Disguise (trick)'), (11, 'Skill Focus (Bluff)'),
                   (12, 'Occulted Soul (trick); Cha +1'), (13, 'Improved Iron Will'), (14, 'Invisible Blade (trick)'),
                   (15, 'Lightning Reflexes'), (16, 'See the Unseen (trick); Cha +1'), (17, 'Toughness'),
                   (18, 'Advanced Talent (trick): Slippery Mind'), (19, 'Dodge'),
                   (20, 'Ghost Step (trick); Cha +1; Capstone: hidden master')],
           items=[('[[Hat of Disguise]]', 'a backup disguise'), ('[[Headband of Alluring Charisma]]', 'Bluff, Disguise and ki'),
                  ('[[Wakizashi]]', 'one blade')],
           weak=['Thin combat feats.', 'Strong only where the campaign talks as much as it fights.'], ask=[ask['races']], classes=NJ)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Gunpowder Bombardier', rating=4, tags=['ranged', 'blaster'],
           pitch='The archetype: 1 ki throws a gunpowder bomb (1d6, +1d6 at 5th and every 2 levels, to 9d6), 1 more adds a condition; from 8th the '
                 'bombs nauseate or stun on a failed Reflex save.',
           online='2nd (gunpowder bomb); strong at 8th (nauseated or stunned).',
           round='Standard: a bomb at the foes\' grid point (ranged attack against AC 5). Spend 1 more ki for a 20-ft. burst or a condition. Between '
                 'bombs, flank with a short sword.',
           build=[('Race', '[[Ratfolk]] (the archetype\'s home race, and swarming), or [[Kitsune]].'),
                  ('Scores', 'Str 8 (10 – 2), Dex 19 (17 + 2), Con 14, Int 14 (12 + 2), Wis 10, Cha 14.'),
                  ('Archetype', '[[Gunpowder Bombardier]] (replaces the 2nd-level trick and the uncanny dodge line).'),
                  ('Feats', '[[Improved Initiative]], [[Weapon Finesse]], [[Extra Ki]] (three times), [[Iron Will]].'),
                  ('Tricks', '[[Vanishing Trick]], [[Shadow Clone]], [[Rogue Talent]] ([[Surprise Attack]]), [[Invisible Blade]], [[Evasion]].')],
           levels=[(1, 'Improved Initiative'), (2, 'gunpowder bomb 1d6 (archetype); ki pool'), (3, 'Weapon Finesse'),
                   (4, 'explosive impairment (archetype); Vanishing Trick (trick); Dex +1'), (5, 'Extra Ki; bomb 2d6'),
                   (6, 'Shadow Clone (trick); light steps'), (7, 'Extra Ki; bomb 3d6'),
                   (8, 'delayed explosive (archetype): nauseated or stunned bombs; Rogue Talent (trick): Surprise Attack; Dex +1'),
                   (9, 'Iron Will; bomb 4d6'), (10, 'Invisible Blade (trick)'), (11, 'Extra Ki; bomb 5d6'),
                   (12, 'Evasion (trick); Dex +1'), (13, 'Lightning Reflexes; bomb 6d6'), (14, 'See the Unseen (trick)'),
                   (15, 'Toughness; bomb 7d6'), (16, 'Advanced Talent (trick): Improved Evasion; Dex +1'),
                   (17, 'Improved Iron Will; bomb 8d6'), (18, 'Ghost Step (trick)'), (19, 'Great Fortitude; bomb 9d6'),
                   (20, 'Unbound Steps (trick); Dex +1; Capstone: hidden master')],
           items=[('[[Headband of Alluring Charisma]]', 'ki'), ('[[Belt of Incredible Dexterity]]', 'bomb DC and AC')],
           weak=['Ki runs out fast at 2 to 3 points a bomb.', 'No uncanny dodge: flat-footed in the first round.'],
           ask=[ask['races']], classes=NJ)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Hunting Serpent', rating=3, tags=['melee'],
           pitch='The archetype: mark a foe you sneak attacked, gain a growing bonus against it, and from 10th your first attack on it each round is '
                 'a sneak attack no matter what.',
           online='4th (death mark); strong at 10th (certain demise).',
           round='Sneak attack the boss once (flank or vanish), mark it as a swift action, then every round your first attack on it adds sneak attack.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'), ('Scores', HUMAN_TWF),
                  ('Archetype', '[[Hunting Serpent]] (replaces no trace, the uncanny dodge line and the tricks at 10th, 12th and 16th).'),
                  ('Feats', '[[Two-Weapon Fighting]], [[Weapon Finesse]], [[Improved Initiative]], [[Dodge]], [[Improved Two-Weapon Fighting]], '
                            '[[Greater Two-Weapon Fighting]].'),
                  ('Tricks', '[[Vanishing Trick]], [[Rogue Talent]] ([[Offensive Defense]]), [[Shadow Clone]], [[Combat Trick]], [[Invisible Blade]] at 14th, [[Evasion]].')],
           levels=[(1, 'Two-Weapon Fighting, Weapon Finesse (human)'), (2, 'Vanishing Trick (trick)'), (3, 'Improved Initiative'),
                   (4, 'death mark 1/day (archetype); Rogue Talent (trick): Offensive Defense; Dex +1'), (5, 'Dodge'),
                   (6, 'Shadow Clone (trick)'), (7, 'Iron Will'), (8, 'Combat Trick (trick): Shadow Strike; death mark 2/day; Dex +1'),
                   (9, 'Improved Two-Weapon Fighting'), (10, 'certain demise (archetype)'), (11, 'Extra Ki'),
                   (12, 'death mark 3/day (archetype); Dex +1'), (13, 'Improved Critical (short sword)'), (14, 'Invisible Blade (trick)'),
                   (15, 'Greater Two-Weapon Fighting'), (16, 'death mark 4/day (archetype); Dex +1'), (17, 'Double Slice'),
                   (18, 'Evasion (trick)'), (19, 'Two-Weapon Rend'), (20, 'See the Unseen (trick); Dex +1; Capstone: hidden master')],
           items=[('[[Agile]] short swords', 'Dex to damage'), ('[[Belt of Incredible Dexterity]]', 'everything')],
           weak=['Three fewer tricks; invisible blade waits until 14th.', 'Certain demise helps one attack a round, against one foe.'],
           eitr='Weapon Finesse is removed and Improved Two-Weapon Fighting folds into Greater Two-Weapon Fighting at BAB +6.', classes=NJ)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Feint Ninja', rating=3, tags=['melee', 'social'],
           pitch='Bluff is a class skill and Charisma your second score: feint for sneak attacks, and from 9th [[Greater Feint]] denies the foe its Dex '
                 'against the whole party.',
           online='1st ([[Improved Feint]] for a human); strong at 9th (Greater Feint).',
           round='Move: feint. Standard: a sneak attack with your wakizashi. From 9th the feint lasts until your next turn for everyone in melee.',
           build=[('Race', '[[Human]].'), ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 13, Wis 10, Cha 15.'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Combat Expertise]], [[Improved Feint]], [[Weapon Finesse]], [[Slashing Grace]], [[Improved Initiative]], [[Greater Feint]].'),
                  ('Tricks', '[[Vanishing Trick]], [[Weapon Training]], [[Shadow Clone]], [[Rogue Talent]] ([[Offensive Defense]]), [[Invisible Blade]].')],
           levels=[(1, 'Combat Expertise, Improved Feint (human)'), (2, 'Vanishing Trick (trick)'), (3, 'Weapon Finesse'),
                   (4, 'Weapon Focus (wakizashi) (bonus: weapon training trick); Dex +1'), (5, 'Slashing Grace (wakizashi)'),
                   (6, 'Shadow Clone (trick)'), (7, 'Improved Initiative'), (8, 'Rogue Talent (trick): Offensive Defense; Dex +1'),
                   (9, 'Greater Feint'), (10, 'Invisible Blade (trick)'), (11, 'Shadow Strike'), (12, 'Evasion (trick); Dex +1'),
                   (13, 'Extra Ki'), (14, 'See the Unseen (trick)'), (15, 'Improved Critical (wakizashi)'),
                   (16, 'Advanced Talent (trick): Improved Evasion; Dex +1'), (17, 'Iron Will'),
                   (18, 'Advanced Talent (trick): Opportunist'), (19, 'Critical Focus'),
                   (20, 'Ghost Step (trick); Dex +1; Capstone: hidden master')],
           items=[('[[Wakizashi]]', 'light and slashing'), ('[[Headband of Alluring Charisma]]', 'Bluff and ki')],
           weak=['Feinting costs a move action: one attack a round.', 'Creatures that can\'t be fooled, or have no Int.'],
           eitr='Combat Expertise and Improved Feint are removed; Deft Maneuvers (Dex 13) feints as a move action, so Greater Feint costs two feats.',
           classes=NJ)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Dread Assassin', rating=3, tags=['melee', 'control'],
           pitch='Dazzling Display and Shatter Defenses: shaken foes are flat-footed to you, so you sneak attack without a flank, then '
                 '[[Assassinate]] the foe that matters.',
           online='3rd ([[Dazzling Display]]); strong at 9th ([[Shatter Defenses]]) and 10th (assassinate).',
           round='Demoralize (or Dazzling Display everyone within 30 ft.), then hit: from 9th every shaken foe you hit is flat-footed to you. Study a '
                 'target for assassinate while it doesn\'t know you.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'), ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 10, Wis 10, Cha 16.'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Weapon Finesse]], [[Improved Initiative]], [[Dazzling Display]], [[Slashing Grace]], [[Shatter Defenses]], '
                            '[[Terrifying Assassination]], [[Silent Kill]].'),
                  ('Tricks', '[[Weapon Training]], [[Vanishing Trick]], [[Shadow Clone]], [[Assassinate]], [[Invisible Blade]].')],
           levels=[(1, 'Weapon Finesse, Improved Initiative (human)'), (2, 'Weapon Focus (wakizashi) (bonus: weapon training trick)'),
                   (3, 'Dazzling Display'), (4, 'Vanishing Trick (trick); Dex +1'), (5, 'Slashing Grace (wakizashi)'),
                   (6, 'Shadow Clone (trick)'), (7, 'Iron Will'), (8, 'Rogue Talent (trick): Offensive Defense; Dex +1'),
                   (9, 'Shatter Defenses'), (10, 'Assassinate (trick)'), (11, 'Terrifying Assassination'),
                   (12, 'Invisible Blade (trick); Dex +1'), (13, 'Extra Ki'), (14, 'Evasion (trick)'), (15, 'Silent Kill'),
                   (16, 'Advanced Talent (trick): Improved Evasion; Dex +1'), (17, 'Improved Critical (wakizashi)'),
                   (18, 'See the Unseen (trick)'), (19, 'Critical Focus'), (20, 'Ghost Step (trick); Dex +1; Capstone: hidden master')],
           items=[('[[Wakizashi]]', 'light and slashing'), ('[[Headband of Alluring Charisma]]', 'Intimidate, DCs and ki')],
           weak=['Creatures immune to fear.', 'Assassinate fails against a target that knows you are an enemy.'],
           eitr='Weapon Finesse is removed; Slashing Grace still names it (Ask Your GM). Shatter Defenses keeps Dazzling Display and BAB +6.',
           ask=[ask['eitr']], classes=NJ)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Petal Ninja', rating=3, tags=['control', 'stealth'],
           pitch='The ghoran archetype: set aside sneak attack dice for a cloud of petals that conceals, dazzles and then staggers or nauseates; '
                 'turn into a cloud of blossoms to slip away.',
           online='2nd (blossom shower); strong at 10th (5 dice: staggered).',
           round='Standard: blossom shower on the foes (Will save, DC 10 + twice the dice + Cha). Then flank and strike with your remaining dice.',
           build=[('Race', '[[Ghoran]] (required).'), ('Scores', 'Str 10, Dex 16, Con 16 (14 + 2), Int 8 (10 – 2), Wis 10, Cha 18 (16 + 2).'),
                  ('Archetype', '[[Petal Ninja]] (replaces the 2nd-level trick, no trace, the uncanny dodge line and light steps).'),
                  ('Feats', '[[Weapon Finesse]], [[Two-Weapon Fighting]], [[Improved Initiative]], [[Extra Ki]], [[Improved Two-Weapon Fighting]].'),
                  ('Tricks', '[[Vanishing Trick]], [[Shadow Clone]], [[Rogue Talent]] ([[Offensive Defense]]), [[Invisible Blade]], [[Evasion]].')],
           levels=[(1, 'Weapon Finesse'), (2, 'blossom shower (archetype)'), (3, 'Two-Weapon Fighting'),
                   (4, 'burst of blossoms (archetype); Vanishing Trick (trick); Dex +1'), (5, 'Improved Initiative'),
                   (6, 'sundial (archetype); Shadow Clone (trick)'), (7, 'Extra Ki'),
                   (8, 'Rogue Talent (trick): Offensive Defense; Cha +1'), (9, 'Improved Two-Weapon Fighting'),
                   (10, 'Invisible Blade (trick)'), (11, 'Iron Will'), (12, 'Evasion (trick); Cha +1'), (13, 'Extra Ki'),
                   (14, 'See the Unseen (trick)'), (15, 'Lightning Reflexes'), (16, 'Advanced Talent (trick): Improved Evasion; Cha +1'),
                   (17, 'Toughness'), (18, 'Ghost Step (trick)'), (19, 'Improved Iron Will'),
                   (20, 'Advanced Talent (trick): Opportunist; Cha +1; Capstone: hidden master')],
           items=[('[[Headband of Alluring Charisma]]', 'shower DCs and ki'), ('[[Belt of Incredible Dexterity]]', 'attack and AC')],
           weak=['Dice spent on the shower are gone until it ends.', 'Ghoran only; no light steps or uncanny dodge.'],
           ask=[ask['races']], classes=NJ)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Shadowdancer', rating=4, tags=['stealth', 'mobile'],
           pitch='Ninja into Shadowdancer: hide in plain sight, evasion and improved evasion without spending master tricks, a shadow companion '
                 'and teleporting between shadows.',
           online='Shadowdancer 1 (hide in plain sight); shadow jump from its 4th level.',
           round='Hide in plain sight, strike from hiding (the foe is flat-footed), shadow jump away. Your shadow drains Strength.',
           build=[('Race', '[[Fetchling]] (shadow blending) or [[Human]].'), ('Scores', HUMAN_TWF),
                  ('Classes', 'Ninja 5 / Shadowdancer 10 / Ninja 5.'),
                  ('Feats', '[[Weapon Finesse]], [[Dodge]], [[Mobility]], [[Combat Reflexes]] (entry), then [[Two-Weapon Fighting]] and '
                            '[[Improved Two-Weapon Fighting]].'),
                  ('Skills', 'Stealth 5 ranks and Perform (dance) 2 ranks by 5th (both are ninja class skills).')],
           levels=[(1, 'Weapon Finesse, Dodge (human)'), (2, 'Vanishing Trick (trick); ki pool'), (3, 'Mobility'),
                   (4, 'Shadow Clone (trick); uncanny dodge; Dex +1'), (5, 'Combat Reflexes'), (6, 'Shadowdancer 1: hide in plain sight'),
                   (7, 'Shadowdancer 2: evasion, darkvision; Two-Weapon Fighting'),
                   (8, 'Shadowdancer 3: summon shadow, shadow illusion; Rogue Talent (talent): Offensive Defense; Dex +1'),
                   (9, 'Shadowdancer 4: shadow jump 40 ft., shadow call; Improved Two-Weapon Fighting'),
                   (10, 'Shadowdancer 5: defensive roll, improved uncanny dodge'),
                   (11, 'Shadowdancer 6: shadow jump 80 ft.; Rogue Talent (talent): Fast Stealth; Shadow Strike'),
                   (12, 'Shadowdancer 7: slippery mind; Dex +1'),
                   (13, 'Shadowdancer 8: shadow power, shadow jump 160 ft.; Improved Critical (short sword)'),
                   (14, 'Shadowdancer 9: Rogue Talent (talent): Surprise Attack'),
                   (15, 'Shadowdancer 10: improved evasion, shadow master; Iron Will'),
                   (16, 'Ninja 6: light steps; Wall Climber (trick); Dex +1'), (17, 'Ninja 7: sneak attack 4d6; Lightning Reflexes'),
                   (18, 'Ninja 8: Combat Trick (trick): Two-Weapon Defense'), (19, 'Ninja 9: sneak attack 5d6; Great Fortitude'),
                   (20, 'Ninja 10: master tricks; Invisible Blade (trick); Dex +1')],
           items=[('[[Cloak of Elvenkind]]', 'Stealth'), ('[[Belt of Incredible Dexterity]]', 'everything')],
           weak=['Sneak attack stops at 5d6 (ninja 10).', 'Invisible blade waits until 20th; bright light shuts off hide in plain sight.'],
           eitr='Dodge includes Mobility: entry costs a feat less.', multiclass='Ninja 5 / Shadowdancer 10 / Ninja 5',
           classes=[['Ninja', 10], ['Shadowdancer', 10]], sequence=[['Ninja', 5], ['Shadowdancer', 10], ['Ninja', 5]])

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Assassin', rating=3, tags=['melee', 'stealth'],
           pitch='Ninja into Assassin: sneak attack keeps pace (10d6 at 19th), death attack after three rounds of study, poison use and hide in '
                 'plain sight. Evil only.',
           online='Assassin 1 (death attack); hide in plain sight at assassin 8.',
           round='Study a target for 3 rounds unseen, then a sneak attack with death attack. In open fights, vanish and strike as any ninja.',
           build=[('Race', '[[Human]], [[Fetchling]] or [[Drow]].'), ('Scores', HUMAN_TWF),
                  ('Classes', 'Ninja 5 / Assassin 10 / Ninja 5. Evil; Disguise 2 and Stealth 5 ranks; a killing to join.'),
                  ('Feats', '[[Two-Weapon Fighting]], [[Weapon Finesse]], [[Improved Initiative]], [[Dodge]], [[Improved Two-Weapon Fighting]].')],
           levels=[(1, 'Two-Weapon Fighting, Weapon Finesse (human)'), (2, 'Vanishing Trick (trick); ki pool'), (3, 'Improved Initiative'),
                   (4, 'Shadow Clone (trick); uncanny dodge; Dex +1'), (5, 'Dodge'), (6, 'Assassin 1: death attack, sneak attack 4d6'),
                   (7, 'Assassin 2: +1 on saves against poison; Iron Will'), (8, 'Assassin 3: sneak attack 5d6; Dex +1'),
                   (9, 'Assassin 4: hidden weapons, true death; Improved Two-Weapon Fighting'),
                   (10, 'Assassin 5: improved uncanny dodge, sneak attack 6d6'), (11, 'Assassin 6: quiet death; Extra Ki'),
                   (12, 'Assassin 7: sneak attack 7d6; Dex +1'), (13, 'Assassin 8: hide in plain sight; Improved Critical (short sword)'),
                   (14, 'Assassin 9: swift death, sneak attack 8d6'), (15, 'Assassin 10: angel of death; Lightning Reflexes'),
                   (16, 'Ninja 6: light steps; Rogue Talent (trick): Offensive Defense; Dex +1'),
                   (17, 'Ninja 7: sneak attack 9d6; Greater Two-Weapon Fighting'), (18, 'Ninja 8: Combat Trick (trick): Shadow Strike'),
                   (19, 'Ninja 9: Double Slice; sneak attack 10d6'), (20, 'Ninja 10: master tricks; Invisible Blade (trick); Dex +1')],
           items=[('[[Deathblade]]', 'poison for death attacks'), ('[[Agile]] short swords', 'Dex to damage')],
           weak=['Evil only, and a killing to join.', 'Invisible blade waits until 20th.'], multiclass='Ninja 5 / Assassin 10 / Ninja 5',
           classes=[['Ninja', 10], ['Assassin', 10]], sequence=[['Ninja', 5], ['Assassin', 10], ['Ninja', 5]])
