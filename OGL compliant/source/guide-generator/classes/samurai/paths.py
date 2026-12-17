"""Samurai tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Samurai: full BAB. Feats at odd levels (a human adds one at 1st), a bonus combat feat at 6th, 12th and 18th; ability increases at 4th,
8th, 12th, 16th and 20th. Challenge 1/day at 1st, +1 at 4th and every three levels; resolve 1/day +1 per two levels; order abilities at
2nd, 8th and 15th; weapon expertise 3rd; mounted archer 4th; banner 5th; greater resolve 9th; honorable stand 11th; demanding challenge
12th; greater banner 14th; true resolve 17th; last stand 20th. Every array costs 25 points before racial modifiers. Order and archetype
facts come from each text in builder-ref (dumps in /tmp/sam/).

Level lines name the weapon expertise pick, "weapon expertise (katana)", so the generator's checks count samurai levels as fighter
levels for that weapon's feats; the ironbound sword's "merciful combatant" line does the same for every feat.
"""

R = [['Samurai', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Thirteen ways to play a samurai, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, order, archetype, feats and items, then a level table. Use it with the rated chapters: every '
        'name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Order and class features '
        'are listed after the feats on each level. The teal EitR line says what changes if your table uses The Elephant in the Room.',
        'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Katana Master', rating=5, tags=['striker', 'default'],
           pitch='The classic samurai: heavy armor, a katana in both hands, and the fighter\'s weapon line for one blade. Weapon expertise lets '
                 'samurai levels count as fighter levels for katana feats, so Weapon Specialization comes at 5th and the Greater feats at 12th '
                 'and 18th. Challenge adds your level to damage against the foe that matters, and the order of the warrior adds DR against it.',
           online='1st (challenge and Power Attack); strong at 5th (Weapon Specialization), 11th (honorable stand) and 15th (strike true).',
           round='Round 1: challenge (a swift action) and close in or attack. Round 2+: full attack the challenged foe. Spend resolve to reroll '
                 'a failed Fort or Will save, or to shake off shaken or sickened. From 11th, declare an honorable stand on a foe you will not '
                 'run from.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. Increases to Str.'),
                  ('Order', '[[Order of the Warrior]]: DR against your challenge target, and honor in all things for a +4 on the roll that '
                            'matters.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Weapon Specialization]], [[Improved Initiative]], '
                            '[[Iron Will]], [[Improved Critical]], [[Critical Focus]], [[Greater Weapon Focus]], [[Staggering Critical]], '
                            '[[Dazing Assault]], [[Blinding Critical]], [[Greater Weapon Specialization]].')],
           levels=[(1, 'Power Attack, Furious Focus (human); challenge, resolve'), (2, 'Honor in all things'),
                   (3, 'Weapon Focus (katana); weapon expertise (katana)'), (5, 'Weapon Specialization (katana); banner'),
                   (6, 'Improved Initiative'), (7, 'Iron Will'), (8, 'Way of the samurai'), (9, 'Improved Critical (katana); greater resolve'),
                   (11, 'Critical Focus; honorable stand'), (12, 'Greater Weapon Focus (katana); demanding challenge'),
                   (13, 'Staggering Critical'), (15, 'Dazing Assault; strike true'), (17, 'Blinding Critical; true resolve'),
                   (18, 'Greater Weapon Specialization (katana)'), (19, 'Improved Iron Will'), (20, 'Last stand')],
           items=[('+1 [[Katana]], then +2', 'attack and damage'), ('[[Headband of Deathless Devotion]]', 'resolve as if two levels higher'),
                  ('[[Belt of Giant Strength]]', 'attack and damage'), ('[[O-yoroi]]', 'AC'), ('[[Champion\'s Banner]]', 'challenge as if 4 levels higher')],
           weak=['A weak Reflex save, and resolve can\'t reroll it.', 'Few challenges a day early on: save them for the big foe.',
                 'No ranged option beyond a backup bow.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat; Furious Focus and Dazing Assault still name it (Ask Your GM). '
                'Weapon Focus and the weapon line apply to a weapon group (heavy blades); whether expertise counts for a group feat is a GM call.',
           ask=[ask['eitr'], ask['defeat']], classes=R)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Mounted Archer', rating=3, tags=['ranged', 'mounted'],
           pitch='The horse archer of old: weapon expertise with the longbow, mounted archer at 4th (only –2 on shots while your horse double '
                 'moves), and the full archery line. You trade challenge damage, which is melee only, for safety and range. Challenge still '
                 'gives its order effect, and resolve still keeps you up.',
           online='1st (Point-Blank Shot); strong at 4th (mounted archer), 7th (Manyshot) and 11th (Improved Precise Shot).',
           round='Round 1: challenge for the order effect if it helps, and shoot. Round 2+: full attack from 30 ft. if you can stand still; if '
                 'you need to move, let the horse double move and shoot at –2. Close to melee with a katana only when a foe is already hurt.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Hobgoblin]].'),
                  ('Scores', 'Str 14, Dex 19 (17 + 2), Con 14, Int 12, Wis 10, Cha 10. Increases to Dex.'),
                  ('Order', '[[Order of the Warrior]]: honor in all things helps a save or skill check, and way of the samurai pays resolve '
                            'for a triple-rolled shot.'),
                  ('Mount', 'A [[Horse]] with light barding.'),
                  ('Feats', '[[Point-Blank Shot]], [[Mounted Combat]], [[Precise Shot]], [[Weapon Focus]], [[Rapid Shot]], [[Manyshot]], '
                            '[[Weapon Specialization]], [[Improved Precise Shot]], [[Greater Weapon Focus]], [[Deadly Aim]], [[Clustered Shots]], '
                            '[[Pinpoint Targeting]], [[Greater Weapon Specialization]].')],
           levels=[(1, 'Point-Blank Shot, Mounted Combat (human); challenge, resolve'), (2, 'Honor in all things'),
                   (3, 'Precise Shot; weapon expertise (longbow)'), (4, 'Mounted archer'), (5, 'Weapon Focus (longbow); banner'),
                   (6, 'Rapid Shot'), (7, 'Manyshot'), (8, 'Way of the samurai'), (9, 'Weapon Specialization (longbow); greater resolve'),
                   (11, 'Improved Precise Shot; honorable stand'), (12, 'Greater Weapon Focus (longbow)'), (13, 'Deadly Aim'),
                   (15, 'Clustered Shots; strike true'), (17, 'Pinpoint Targeting; true resolve'), (18, 'Greater Weapon Specialization (longbow)'),
                   (19, 'Iron Will'), (20, 'Last stand')],
           items=[('+1 composite longbow at your Strength', 'damage'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('[[Daikyu of Commanding Presence]]', 'a seeking bow that matches your Strength'), ('[[Headband of Deathless Devotion]]', 'resolve'),
                  ('[[Amulet of Natural Armor]]', 'for the horse')],
           weak=['No challenge damage on arrows: an archer fighter or ranger out-damages you.', 'Indoors, the horse and its double move are gone.',
                 'Mounted Archery adds nothing: mounted archer already gives the same –2 and –4.'],
           eitr='Deadly Aim is removed (Risky Strike is free), so you gain a feat. Point-Blank Shot now needs Precise Shot: take Precise Shot at 1st '
                'and Point-Blank Shot at 3rd. Weapon Focus covers the bows group.',
           ask=[ask['bow'], ask['indoors']], classes=R)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Naginata Ronin', rating=5, tags=['striker', 'control'],
           pitch='A masterless warrior with a reach blade. The naginata\'s reach and Combat Reflexes let you strike anything that comes close, '
                 'and its ×4 critical pairs with weapon expertise\'s +2 to confirm. As a ronin you write your own edicts; your challenge pays '
                 'off against a foe that targets you first, and without master keeps you on your feet once a combat.',
           online='1st (Power Attack with a reach weapon); strong at 6th (Weapon Specialization) and 8th (without master).',
           round='Round 1: challenge (a swift action) and step to threaten as much ground as you can. Round 2+: full attack, and take attacks '
                 'of opportunity on every foe that walks in. Step Up keeps a foe from slipping out of reach.',
           build=[('Race', '[[Half-Orc]] or [[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. Increases to Str.'),
                  ('Order', '[[Ronin]]: self reliant, without master and chosen destiny, with edicts you write (Ask Your GM).'),
                  ('Feats', '[[Power Attack]], [[Combat Reflexes]], [[Weapon Focus]], [[Weapon Specialization]], [[Step Up]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Greater Weapon Focus]], [[Staggering Critical]], [[Iron Will]], '
                            '[[Blinding Critical]], [[Greater Weapon Specialization]], [[Improved Iron Will]].')],
           levels=[(1, 'Power Attack; challenge, resolve'), (2, 'Self reliant'), (3, 'Combat Reflexes; weapon expertise (naginata)'),
                   (5, 'Weapon Focus (naginata); banner'), (6, 'Weapon Specialization (naginata)'), (7, 'Step Up'), (8, 'Without master'),
                   (9, 'Improved Critical (naginata); greater resolve'), (11, 'Critical Focus; honorable stand'),
                   (12, 'Greater Weapon Focus (naginata); demanding challenge'), (13, 'Staggering Critical'), (15, 'Iron Will; chosen destiny'),
                   (17, 'Blinding Critical; true resolve'), (18, 'Greater Weapon Specialization (naginata)'), (19, 'Improved Iron Will'),
                   (20, 'Last stand')],
           items=[('+1 [[Naginata]]', 'attack and damage'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Headband of Deathless Devotion]]', 'resolve'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Fortification]]', 'fewer critical hits')],
           weak=['The ronin challenge bonus waits for a foe to target you first.', 'A foe adjacent to you is inside your reach: step back, or carry a '
                 '[[Wakizashi]] as a backup.',
                 'No human feat: the plan is lean until 6th.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Weapon Focus and the weapon line apply to the polearms group.',
           ask=[ask['edicts'], ask['eitr']], classes=R)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Sword Saint', rating=5, tags=['striker', 'archetype', 'duelist'],
           pitch='One perfect draw. The [[Sword Saint]] challenges a foe, then draws and strikes in one motion for +1d6 damage at 1st, rising to '
                 '+10d6 at 19th. From 5th the strike shakes every foe within 30 ft., and Dazzling Display and Shatter Defenses turn shaken foes '
                 'flat-footed. You give up the mount and banner; every iaijutsu strike needs a sheathed sword and an empty off hand.',
           online='1st (iaijutsu strike); strong at 5th (terrifying iaijutsu), 7th (Shatter Defenses) and 10th (iaijutsu as a standard action).',
           round='Before the fight: keep the katana sheathed. Round 1: challenge (a swift action), then iaijutsu strike (a full-round action until '
                 '10th, then a standard action, so you can move first). Round 2+: full attack the shaken, flat-footed foe. Each foe takes one '
                 'iaijutsu strike a day.',
           build=[('Race', '[[Human]] (a bonus feat).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. Increases to Str. Cha sets terrifying iaijutsu\'s DC.'),
                  ('Order', '[[Order of the Warrior]], or [[Ronin]] for a wanderer.'),
                  ('Archetype', '[[Sword Saint]]: no mount, mounted archer, banner or greater banner; weapon expertise must pick the katana or '
                                'the wakizashi.'),
                  ('Feats', '[[Power Attack]], [[Weapon Focus]], [[Improved Initiative]], [[Weapon Specialization]], [[Dazzling Display]], '
                            '[[Shatter Defenses]], [[Improved Critical]], [[Critical Focus]], [[Greater Weapon Focus]], [[Staggering Critical]], '
                            '[[Blinding Critical]], [[Iron Will]], [[Greater Weapon Specialization]].')],
           levels=[(1, 'Power Attack, Weapon Focus (katana) (human); iaijutsu strike'), (2, 'Honor in all things'),
                   (3, 'Improved Initiative; weapon expertise (katana), brutal slash'), (5, 'Weapon Specialization (katana); terrifying iaijutsu'),
                   (6, 'Dazzling Display'), (7, 'Shatter Defenses'), (8, 'Way of the samurai'), (9, 'Improved Critical (katana); greater resolve'),
                   (10, 'Iaijutsu as a standard action'), (11, 'Critical Focus; honorable stand'),
                   (12, 'Greater Weapon Focus (katana); demanding challenge'), (13, 'Staggering Critical'), (14, 'Roaring iaijutsu'),
                   (15, 'Blinding Critical; strike true'), (17, 'Iron Will; true resolve'), (18, 'Greater Weapon Specialization (katana)'),
                   (19, 'Improved Iron Will'), (20, 'Last stand')],
           items=[('+1 [[Katana]], then +2', 'the iaijutsu strike'), ('[[Headband of Deathless Devotion]]', 'resolve'),
                  ('[[Belt of Giant Strength]]', 'damage'), ('[[Headband of Alluring Charisma]]', 'terrifying iaijutsu DC'),
                  ('[[Champion\'s Banner]]', 'challenge as if 4 levels higher')],
           weak=['Iaijutsu works once per foe per day, and only before you attack that foe: a long fight runs on the normal katana line.',
                 'One-handed: no two-handed Power Attack bonus.', 'Until 10th the strike is a full-round action, so you must start adjacent.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Dazzling Display and Shatter Defenses are kept. Weapon '
                'Focus applies to the heavy blades group.',
           ask=[ask['eitr'], ask['regional']], classes=R)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Yojimbo', rating=4, tags=['tank', 'support', 'archetype'],
           pitch='The bodyguard. Each time you challenge, the [[Yojimbo]] names an ally as its ward, and while adjacent you can spend your resolve '
                 'on the ward: a rerolled save, a removed condition, staying up below 0. Bodyguard at 4th (and +1 more when you aid AC) and '
                 'In Harm\'s Way let you take the blow yourself. Armor expertise gives armor training in your chosen armor.',
           online='1st (resolute defense); strong at 4th (Bodyguard), 5th (In Harm\'s Way) and 9th (greater resolve on the ward).',
           round='Round 1: challenge the foe going for your ward, and step next to the ward. Round 2+: attack the challenged foe, and use your '
                 'attacks of opportunity for Bodyguard (aid the ward\'s AC by +3). If the ward fails a Will save against a deadly spell, '
                 'resolute lets the ward roll twice.',
           build=[('Race', '[[Dwarf]] (Con and Wis).'),
                  ('Scores', 'Str 17, Dex 12, Con 16 (14 + 2), Int 10, Wis 12 (10 + 2), Cha 12 (14 – 2). Increases to Str.'),
                  ('Order', '[[Order of the Warrior]] for one master, or [[Order of the Shield]] to protect the weak (Ask Your GM).'),
                  ('Archetype', '[[Yojimbo]]: no mount, weapon expertise or mounted archer. Armor expertise with [[O-yoroi]] or full plate.'),
                  ('Feats', '[[Power Attack]], [[Combat Reflexes]], [[Bodyguard]] (free), [[In Harm\'s Way]], [[Shield Focus]], '
                            '[[Weapon Focus]], [[Saving Shield]], [[Iron Will]], [[Improved Critical]], [[Critical Focus]], [[Staggering Critical]], '
                            '[[Improved Iron Will]], [[Step Up]], [[Toughness]].')],
           levels=[(1, 'Power Attack; resolute defense'), (2, 'Honor in all things'), (3, 'Combat Reflexes; armor expertise'),
                   (4, 'Bodyguard (archetype); intercept'), (5, 'In Harm\'s Way; banner'), (6, 'Shield Focus'), (7, 'Weapon Focus (longsword)'),
                   (8, 'Way of the samurai'), (9, 'Saving Shield; greater resolve'), (11, 'Iron Will; honorable stand'),
                   (12, 'Improved Critical (longsword); demanding challenge'), (13, 'Critical Focus'), (15, 'Staggering Critical; strike true'),
                   (17, 'Improved Iron Will; true resolve'), (18, 'Step Up'), (19, 'Toughness'), (20, 'Last stand')],
           items=[('[[O-yoroi]], then mithral', 'AC with armor training'), ('+1 heavy shield', 'AC'), ('[[Headband of Deathless Devotion]]', 'resolve for two'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No weapon expertise: Weapon Specialization and the Greater feats are out of reach.', 'You must stay adjacent to the ward to '
                 'share resolve.', 'Your own damage is low; you win by keeping the party alive.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Shield Focus is improved (+4 AC against ranged weapons) and '
                'Iron Guard (Shield Focus, BAB +6) gives evasion with a heavy shield: take it at 7th.',
           ask=[ask['edicts'], ask['regional']], classes=R)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Warrior Poet', rating=4, tags=['duelist', 'skirmisher', 'archetype'],
           pitch='Combat as an art. The [[Warrior Poet]] fights in no armor with Charisma to AC, finesses a katana, naginata or glaive with '
                 'Dexterity, and adds half its level to damage from 4th. Spring Attack comes free at 6th, then Improved and Greater Spring '
                 'Attack at 12th and 18th, so you hit and move every round. Flourishes add speed, uncanny dodge and Vital Strike on the move.',
           online='1st (Weapon Finesse and dancer\'s grace); strong at 4th (graceful strike), 6th (Spring Attack) and 13th (Vital Strike with '
                  'Spring Attack).',
           round='Round 1: challenge (a swift action), then move, strike and move away with Spring Attack. Round 2+: keep moving: challenge '
                 'damage applies only to your first hit each round, so one big hit a round costs you little.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Elf]].'),
                  ('Scores', 'Str 10, Dex 19 (17 + 2), Con 13, Int 11, Wis 8, Cha 16. Increases to Dex, then Cha.'),
                  ('Order', '[[Order of the Songbird]] (written for the samurai: dodge AC and saves against your target in no armor, and '
                            'poetic inspiration at 8th) or [[Order of the Warrior]].'),
                  ('Archetype', '[[Warrior Poet]]: no medium or heavy armor or shields, no mount, weapon expertise, banners, mounted archer, '
                                'demanding challenge or bonus combat feats.'),
                  ('Flourishes', 'Exodus of Hidden Elf Isle at 1st (+10 ft.), Kitsune\'s Mystique at 3rd (Improved Feint), Hidden Name 871\'s Guidance at 5th '
                                 '(uncanny dodge), Exodus of Hidden Elf Isle at 9th, Chrysanthemum\'s Blooming at 13th, Hidden Name 871\'s Guidance at 17th, '
                                 'Petals on the Wind at 20th.'),
                  ('Feats', '[[Dodge]], [[Weapon Focus]], [[Combat Reflexes]], [[Improved Initiative]], [[Iron Will]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Toughness]], [[Improved Vital Strike]], [[Staggering Critical]], [[Improved Iron Will]].')],
           levels=[(1, 'Weapon Finesse (archetype), Dodge, Weapon Focus (katana) (human); flourish: Exodus of Hidden Elf Isle'), (2, 'Versatile performance'),
                   (3, 'Combat Reflexes, Improved Feint (archetype); flourish: Kitsune\'s Mystique'), (4, 'Graceful strike'), (5, 'Improved Initiative; flourish: Hidden Name 871\'s Guidance'),
                   (6, 'Spring Attack (archetype)'), (7, 'Iron Will'), (8, 'Poetic inspiration'), (9, 'Improved Critical (katana); flourish: Exodus of Hidden Elf Isle'),
                   (11, 'Critical Focus; honorable stand'), (12, 'Improved Spring Attack (archetype)'),
                   (13, 'Toughness, Vital Strike (archetype); flourish: Chrysanthemum\'s Blooming'), (15, 'Improved Vital Strike'), (17, 'Staggering Critical; flourish: Hidden Name 871\'s Guidance'),
                   (18, 'Greater Spring Attack (archetype)'), (19, 'Improved Iron Will'), (20, 'Last stand; flourish: Petals on the Wind')],
           items=[('+1 [[Katana]]', 'attack and damage'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('[[Headband of Alluring Charisma]]', 'dancer\'s grace AC'), ('[[Ring of Protection]]', 'AC'), ('[[Bracers of Armor]]', 'armor AC in no armor')],
           weak=['Low hit points (Con 13) for a front-liner, and no armor; Toughness at 13th helps a little.', 'Challenge damage only once a round.', 'Graceful strike needs a '
                 'Dex-to-hit attack, so Str stays low and damage comes from half your level.'],
           eitr='Weapon Finesse is removed, but EitR finesse covers only light and agile weapons: the warrior poet\'s own rule still matters for a '
                'katana. Dodge includes Mobility. Improved Feint becomes Deft Maneuvers. The Spring Attack line is free and ignores prerequisites, '
                'so nothing else changes.',
           ask=[ask['regional'], ask['eitr']], classes=R)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Brawling Blademaster', rating=4, tags=['striker', 'archetype'],
           pitch='Blade and fist. The [[Brawling Blademaster]] strikes with a katana in one hand and kicks and punches with the rest, with monk '
                 'unarmed damage. Two-Weapon Fighting comes free at 3rd; from 4th, mixing a blade and a fist against your challenge target '
                 'costs no extra –2, and from 5th challenge no longer lowers your AC. Bonus feats from the two-weapon line ignore their Dex '
                 'prerequisites.',
           online='3rd (Two-Weapon Fighting); strong at 4th (harmonious flow), 6th (Improved Two-Weapon Fighting) and 12th (Greater).',
           round='Round 1: challenge (a swift action) and close. Round 2+: full attack with the katana and unarmed strikes against the challenged '
                 'foe; challenge damage adds to every hit, so more attacks means more damage.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 15, Con 14, Int 10, Wis 10, Cha 10. Increases to Str. Dex 15 for Double Slice.'),
                  ('Order', '[[Order of the Warrior]].'),
                  ('Archetype', '[[Brawling Blademaster]]: light armor and no shields; no mount, weapon expertise, mounted archer or banners.'),
                  ('Feats', '[[Improved Unarmed Strike]] (free), [[Power Attack]], [[Weapon Focus]], [[Two-Weapon Fighting]] (free), '
                            '[[Improved Initiative]], [[Double Slice]], [[Improved Two-Weapon Fighting]], [[Combat Reflexes]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Greater Two-Weapon Fighting]], [[Staggering Critical]], [[Blinding Critical]], [[Two-Weapon Rend]].')],
           levels=[(1, 'Improved Unarmed Strike (archetype), Power Attack, Weapon Focus (katana) (human); challenge, resolve'),
                   (2, 'Honor in all things; nimble'), (3, 'Two-Weapon Fighting (archetype), Improved Initiative'), (4, 'Harmonious flow'),
                   (5, 'Double Slice; perfect clarity'), (6, 'Improved Two-Weapon Fighting (bonus feat, no Dex prerequisite)'), (7, 'Combat Reflexes'), (8, 'Way of the samurai'),
                   (9, 'Improved Critical (katana); greater resolve'), (11, 'Critical Focus; honorable stand'),
                   (12, 'Greater Two-Weapon Fighting (bonus feat, no Dex prerequisite); demanding challenge'), (13, 'Staggering Critical'), (14, 'Superior focus'),
                   (15, 'Blinding Critical; strike true'), (17, 'Iron Will; true resolve'), (18, 'Two-Weapon Rend (bonus feat, no Dex prerequisite)'), (19, 'Improved Iron Will'),
                   (20, 'Last stand')],
           items=[('+1 [[Katana]]', 'attack and damage'), ('[[Amulet of Mighty Fists]]', 'enhancement for unarmed strikes'),
                  ('[[Belt of Giant Strength]]', 'damage on every hit'), ('Mithral chain shirt', 'light armor AC'), ('[[Headband of Deathless Devotion]]', 'resolve')],
           weak=['Light armor only: lower AC than other samurai, though perfect clarity removes the challenge penalty.', 'No weapon expertise: '
                 'no Weapon Specialization.', 'Two weapons to enchant (the katana and an amulet for your fists).'],
           eitr='Power Attack is removed (Risky Strike is free). Improved Unarmed Strike becomes Unarmed Combatant and Improved Two-Weapon '
                'Fighting merges into Greater Two-Weapon Fighting (Dex 15, BAB +6): take Greater at 6th and gain a feat at 12th. Agree what the '
                'archetype\'s free Improved Unarmed Strike grants (Ask Your GM).',
           ask=[ask['eitr'], ask['regional']], classes=R)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Ironbound Sword', rating=4, tags=['control', 'archetype'],
           pitch='Win without killing. The [[Ironbound Sword]] deals nonlethal damage with any weapon at no penalty, gets +2 on maneuvers against '
                 'a foe its last hit struck nonlethally, and from 3rd counts samurai levels as fighter levels for every fighter prerequisite. '
                 'With a naginata and the trip line you knock foes down and strike them as they rise; subduing knockout ends a fight once a day.',
           online='1st (Improved Trip); strong at 3rd (merciful combatant), 5th (subduing knockout) and 6th (Greater Trip).',
           round='Round 1: challenge, then trip from reach. Round 2+: full attack with nonlethal blows; a tripped foe that stands provokes from '
                 'Greater Trip. Save subduing knockout for the foe you most need out of the fight.',
           build=[('Race', '[[Human]] (a bonus feat).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 13, Wis 8, Cha 13. Increases to Str.'),
                  ('Order', '[[Order of the Blue Rose]]: offer surrender, then fight; flat of the blade fits the archetype (Ask Your GM).'),
                  ('Archetype', '[[Ironbound Sword]]: no weapon expertise, banner or greater banner.'),
                  ('Feats', '[[Combat Expertise]], [[Improved Trip]], [[Power Attack]], [[Weapon Focus]], [[Greater Trip]], '
                            '[[Weapon Specialization]], [[Combat Reflexes]], [[Felling Smash]], [[Improved Critical]], [[Critical Focus]], '
                            '[[Greater Weapon Focus]], [[Staggering Critical]], [[Greater Weapon Specialization]].')],
           levels=[(1, 'Combat Expertise, Improved Trip (human); challenge, resolve'), (2, 'Flat of the blade'),
                   (3, 'Power Attack; merciful combatant'), (5, 'Weapon Focus (naginata); subduing knockout'), (6, 'Greater Trip'),
                   (7, 'Weapon Specialization (naginata)'), (8, 'Inner peace'), (9, 'Combat Reflexes; greater resolve'),
                   (11, 'Felling Smash; honorable stand'), (12, 'Improved Critical (naginata); demanding challenge'), (13, 'Critical Focus'),
                   (14, 'Blade reversal'), (15, 'Greater Weapon Focus (naginata); shield of blades'), (17, 'Staggering Critical; true resolve'),
                   (18, 'Greater Weapon Specialization (naginata)'), (19, 'Iron Will'), (20, 'Last stand')],
           items=[('+1 [[Naginata]], then +2', 'attack, damage and trip'), ('[[Belt of Giant Strength]]', 'maneuvers'),
                  ('[[Headband of Deathless Devotion]]', 'resolve'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Large and four-legged foes are hard to trip.', 'Nonlethal does nothing to undead and constructs: switch to lethal blows.',
                 'Int 13 and Dex 13 thin out your Str and Con.'],
           eitr='Combat Expertise and Improved Trip merge into Deft Maneuvers (Dex 13); Greater Trip needs Deft Maneuvers, Dex 13 and BAB +6. '
                'Power Attack is removed. You gain two feats and can drop Int to 10. Felling Smash names removed feats (Ask Your GM).',
           ask=[ask['edicts'], ask['eitr']], classes=R)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Daisho Duelist', rating=4, tags=['striker', 'two-weapon'],
           pitch='The paired swords: a katana in the main hand and a wakizashi in the other. Samurai are proficient with both, so the katana '
                 'needs no exotic feat. Weapon expertise puts the fighter\'s weapon line on the katana, and challenge adds your full level to '
                 'every hit on the challenged foe, so each extra attack from the two-weapon line is worth more to you than to most fighters.',
           online='1st (Two-Weapon Fighting); strong at 6th (Improved Two-Weapon Fighting), 11th (Greater) and 13th (Two-Weapon Rend).',
           round='Round 1: challenge (a swift action) and close. Round 2+: full attack with both blades; challenge damage applies to every hit '
                 'on your target. Weapon expertise draws the katana as a free action, so you can start with a bow and switch.',
           build=[('Race', '[[Human]] (a bonus feat).'),
                  ('Scores', 'Str 16, Dex 17 (15 + 2), Con 14, Int 10, Wis 11, Cha 12. Increases to Dex at 4th and 8th (19 for Greater '
                             'Two-Weapon Fighting), then Str.'),
                  ('Order', '[[Order of the Warrior]]: DR against your target makes up for the lighter armor a Dex build wears.'),
                  ('Weapons', 'A [[Katana]] (main hand) and a [[Wakizashi]] (off hand, light).'),
                  ('Feats', '[[Two-Weapon Fighting]], [[Weapon Focus]], [[Double Slice]], [[Weapon Specialization]], '
                            '[[Improved Two-Weapon Fighting]], [[Two-Weapon Defense]], [[Improved Critical]], [[Greater Two-Weapon Fighting]], '
                            '[[Greater Weapon Focus]], [[Two-Weapon Rend]], [[Critical Focus]], [[Staggering Critical]], '
                            '[[Greater Weapon Specialization]], [[Iron Will]].')],
           levels=[(1, 'Two-Weapon Fighting, Weapon Focus (katana) (human); challenge, resolve'), (2, 'Honor in all things'),
                   (3, 'Double Slice; weapon expertise (katana)'), (4, 'Challenge 2/day; Dex to 18'), (5, 'Weapon Specialization (katana); banner'),
                   (6, 'Improved Two-Weapon Fighting'), (7, 'Two-Weapon Defense; challenge 3/day'), (8, 'Way of the samurai; Dex to 19'),
                   (9, 'Improved Critical (katana); greater resolve'), (10, 'Challenge 4/day'), (11, 'Greater Two-Weapon Fighting; honorable stand'),
                   (12, 'Greater Weapon Focus (katana); demanding challenge'), (13, 'Two-Weapon Rend'), (14, 'Greater banner'),
                   (15, 'Critical Focus; strike true'), (16, 'Challenge 6/day'), (17, 'Staggering Critical; true resolve'),
                   (18, 'Greater Weapon Specialization (katana)'), (19, 'Iron Will'), (20, 'Last stand')],
           items=[('+1 [[Katana]] and +1 [[Wakizashi]]', 'two weapons to enchant'), ('[[Belt of Physical Might]]', 'Str and Dex'),
                  ('[[Mithral]] breastplate', 'medium armor with a higher Dex cap'), ('[[Headband of Deathless Devotion]]', 'resolve'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Two weapons to enchant and a split between Str and Dex: each hit is smaller than a two-hander\'s.',
                 'Full attacks or nothing: a foe that keeps moving leaves you with one katana swing a round.',
                 'The wakizashi gets none of the katana\'s feats; weapon expertise covers one weapon only.'],
           eitr='Improved Two-Weapon Fighting merges into Greater Two-Weapon Fighting (Dex 15, BAB +6): take Greater at 6th and gain a feat '
                'at 11th. Weapon Focus and the weapon line apply to the heavy blades group, which covers the katana; whether weapon expertise '
                'counts for a group feat is a GM call.',
           ask=[ask['eitr']], classes=R)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Glory Seeker (Order of the Flame)', rating=3, tags=['striker', 'intimidate'],
           pitch='Fame at any price. The [[Order of the Flame]] has no flat challenge bonus: when you drop your challenge target you issue a '
                 'glorious challenge to a foe within 15 ft., and each one in a row adds +2 more damage and –2 more AC. Cornugon Smash '
                 'demoralizes with every Power Attack hit, daunting success shakes everyone near you on a critical, and Shatter Defenses makes '
                 'the shaken foes flat-footed.',
           online='1st (Power Attack and challenge); strong at 7th (Cornugon Smash), 8th (daunting success) and 9th (Shatter Defenses).',
           round='Round 1: challenge (a swift action) the weakest foe you can drop fast, and close. Round 2+: full attack; each Power Attack hit '
                 'demoralizes. When the target drops, issue a glorious challenge to the next foe within 15 ft. and keep going. Stop the chain '
                 'before the AC penalty gets you killed.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. Increases to Str. Cha for Intimidate and blaze of glory.'),
                  ('Order', '[[Order of the Flame]]: foolhardy rush (2nd), daunting success (8th), blaze of glory (15th). Knowledge (local) and '
                            'Survival become class skills, and you add 1/2 your level to Intimidate while at full hit points.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Weapon Specialization]], [[Dazzling Display]], '
                            '[[Cornugon Smash]], [[Shatter Defenses]], [[Improved Critical]], [[Greater Weapon Focus]], [[Critical Focus]], '
                            '[[Staggering Critical]], [[Deadly Stroke]], [[Greater Weapon Specialization]], [[Iron Will]].')],
           levels=[(1, 'Power Attack, Furious Focus (human); challenge, resolve'), (2, 'Foolhardy rush'),
                   (3, 'Weapon Focus (katana); weapon expertise (katana)'), (4, 'Challenge 2/day; Str to 20'),
                   (5, 'Weapon Specialization (katana); banner'), (6, 'Dazzling Display'), (7, 'Cornugon Smash; challenge 3/day'),
                   (8, 'Daunting success'), (9, 'Shatter Defenses; greater resolve'), (10, 'Challenge 4/day'),
                   (11, 'Improved Critical (katana); honorable stand'), (12, 'Greater Weapon Focus (katana); demanding challenge'),
                   (13, 'Critical Focus'), (14, 'Greater banner'), (15, 'Staggering Critical; blaze of glory'), (16, 'Challenge 6/day'),
                   (17, 'Deadly Stroke; true resolve'), (18, 'Greater Weapon Specialization (katana)'), (19, 'Iron Will'), (20, 'Last stand')],
           items=[('+1 [[Katana]], then +2', 'attack and damage'), ('[[Belt of Giant Strength]]', 'attack, damage and Intimidate'),
                  ('[[Headband of Alluring Charisma]]', 'Intimidate'), ('[[Headband of Deathless Devotion]]', 'resolve'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Each glorious challenge stacks –2 AC: a long chain against a crowd can drop you.', 'No flat challenge bonus: the order pays '
                 'off only when foes fall one after another.', 'Demoralizing does nothing to mindless foes and those immune to fear.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat; Furious Focus and Cornugon Smash name it (Ask Your GM). '
                'Dazzling Display, Shatter Defenses and Deadly Stroke are kept. Weapon Focus applies to the heavy blades group.',
           ask=[ask['edicts'], ask['eitr']], classes=R)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Dragon Captain (Order of the Dragon)', rating=4, tags=['support', 'tank', 'teamwork'],
           pitch='A samurai who fights for the band. The [[Order of the Dragon]] gives every ally +1 to hit your challenge target while you '
                 'threaten it (rising every four levels), +3 when you aid another, and from 8th a standard action that gives the whole party '
                 'AC, attack or a free move. With a wakizashi and a heavy shield you hold the line, share teamwork feats with the party\'s '
                 'melee and take hits meant for others.',
           online='1st (Paired Opportunists and the shield); strong at 2nd (aid allies), 8th (strategy) and 15th (act as one).',
           round='Round 1: challenge the foe the party is fighting, and step to flank it with an ally. Round 2+: attack, or use aid another for '
                 '+3 on an ally\'s attack or AC. From 8th, open a hard fight with strategy (+2 attack for everyone in 30 ft.).',
           build=[('Race', '[[Human]] (a bonus feat).'),
                  ('Scores', 'Str 18 (16 + 2), Dex 14, Con 14, Int 10, Wis 13, Cha 12. Increases to Str.'),
                  ('Order', '[[Order of the Dragon]]: Perception and Survival become class skills.'),
                  ('Weapons', 'A [[Wakizashi]] and a heavy steel shield; [[Full Plate]] or [[O-yoroi]].'),
                  ('Feats', '[[Shield Focus]], [[Paired Opportunists]], [[Weapon Focus]], [[Outflank]], [[Weapon Specialization]], '
                            '[[Saving Shield]], [[Combat Reflexes]], [[Bodyguard]], [[Greater Weapon Focus]], [[In Harm\'s Way]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Greater Weapon Specialization]], [[Iron Will]].')],
           levels=[(1, 'Shield Focus, Paired Opportunists (human); challenge, resolve'), (2, 'Aid allies'),
                   (3, 'Weapon Focus (wakizashi); weapon expertise (wakizashi)'), (4, 'Challenge 2/day'), (5, 'Outflank; banner'),
                   (6, 'Weapon Specialization (wakizashi)'), (7, 'Saving Shield; challenge 3/day'), (8, 'Strategy'),
                   (9, 'Combat Reflexes; greater resolve'), (10, 'Challenge 4/day'), (11, 'Bodyguard; honorable stand'),
                   (12, 'Greater Weapon Focus (wakizashi); demanding challenge'), (13, 'In Harm\'s Way'), (14, 'Greater banner'),
                   (15, 'Improved Critical (wakizashi); act as one'), (16, 'Challenge 6/day'), (17, 'Critical Focus; true resolve'),
                   (18, 'Greater Weapon Specialization (wakizashi)'), (19, 'Iron Will'), (20, 'Last stand')],
           items=[('+1 [[Wakizashi]]', 'attack and damage'), ('+1 heavy shield, then +3', 'AC'), ('[[Full Plate]]', 'AC'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Champion\'s Banner]]', 'challenge as if 4 levels higher')],
           weak=['Teamwork feats need an ally who has them too: talk to the party before you take Paired Opportunists and Outflank.',
                 'Low damage of your own; you win by making the party hit harder.', 'Strategy and act as one cost a standard action each.'],
           eitr='Shield Focus is improved (+4 AC against ranged weapons), and Iron Guard (Shield Focus, BAB +6) gives evasion with a heavy '
                'shield: take it at 7th in place of Saving Shield if you like. Weapon Focus applies to the light blades group.',
           ask=[ask['edicts'], ask['eitr']], classes=R)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Mounted Lancer (Order of the Lion)', rating=3, tags=['mounted', 'charger'],
           pitch='The charging horseman. A samurai\'s mount is a combat-trained horse at your full level, and a lance deals triple damage with '
                 'Spirited Charge, plus your level against the challenge target. Ride-By Attack lets you charge through and keep moving, the '
                 'banner adds to every charge, and the [[Order of the Lion]] gives AC against your target and rallies allies for your lord.',
           online='1st (Mounted Combat); strong at 3rd (Ride-By Attack), 5th (Spirited Charge and the banner) and 8th (for the king).',
           round='Round 1: challenge (a swift action), then charge with the lance; Ride-By Attack carries you past. Round 2+: charge again '
                 'from a distance, or dismount and fight with a katana where the horse can\'t go.',
           build=[('Race', '[[Human]] (a bonus feat).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. Increases to Str. Cha for for the king.'),
                  ('Order', '[[Order of the Lion]]: lion\'s call (2nd), for the king (8th), shield of the liege (15th).'),
                  ('Mount', 'A [[Horse]] with barding.'),
                  ('Weapons', 'A [[Lance]] for the charge and a [[Katana]] for the ground (weapon expertise draws it as a free action).'),
                  ('Feats', '[[Mounted Combat]], [[Power Attack]], [[Ride-By Attack]], [[Spirited Charge]], [[Weapon Focus]], [[Trample]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Iron Will]], [[Staggering Critical]], [[Improved Iron Will]], '
                            '[[Blinding Critical]], [[Toughness]], [[Improved Initiative]].')],
           levels=[(1, 'Mounted Combat, Power Attack (human); challenge, resolve, mount'), (2, 'Lion\'s call'),
                   (3, 'Ride-By Attack; weapon expertise (katana)'), (4, 'Mounted archer; challenge 2/day'), (5, 'Spirited Charge; banner'),
                   (6, 'Weapon Focus (lance)'), (7, 'Trample; challenge 3/day'), (8, 'For the king'),
                   (9, 'Improved Critical (lance); greater resolve'), (10, 'Challenge 4/day'), (11, 'Iron Will; honorable stand'),
                   (12, 'Critical Focus; demanding challenge'), (13, 'Staggering Critical'), (14, 'Greater banner'),
                   (15, 'Improved Iron Will; shield of the liege'), (16, 'Challenge 6/day'), (17, 'Toughness; true resolve'),
                   (18, 'Blinding Critical'), (19, 'Improved Initiative; challenge 7/day'), (20, 'Last stand')],
           items=[('+1 [[Lance]], then +2', 'attack and charge damage'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('Barding and an [[Amulet of Natural Armor]]', 'for the horse'), ('[[Champion\'s Banner]]', 'challenge and banner'),
                  ('[[Headband of Deathless Devotion]]', 'resolve')],
           weak=['Indoors and in dungeons the horse is left behind, and so is most of this build.', 'One big hit a round: charges need a '
                 'straight, clear line.', 'The katana gets no feats: on foot you are a plain fighter with challenge.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. The mounted feats are unchanged. Weapon Focus applies to '
                'the spears group.',
           ask=[ask['indoors'], ask['edicts'], ask['eitr']], classes=R)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Sovereign Blade', rating=3, tags=['striker', 'archetype'],
           pitch='A samurai taught by the sovereign dragons. The [[Sovereign Blade]] gives up the mount and the three bonus feats for +2 on saves '
                 'against spells of an opposed alignment descriptor, resolve spent to turn your armor golden (energy resistance equal to half '
                 'your level) from 4th, and from 6th a 30-ft. sonic cone that works as dragon\'s breath. Weapon expertise and the banner stay, '
                 'so the katana line is intact, one feat lighter at each of 6th, 12th and 18th.',
           online='1st (Power Attack); strong at 4th (golden armor), 5th (Weapon Specialization) and 6th (sovereign breath).',
           round='Round 1: challenge, and if foes are bunched, breathe the sonic cone first. Round 2+: full attack the challenged foe. Before '
                 'a dragon or a fire-caster, spend resolve on golden armor.',
           build=[('Race', '[[Human]] (a bonus feat).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. Increases to Str.'),
                  ('Order', '[[Order of the Warrior]].'),
                  ('Archetype', '[[Sovereign Blade]]: no mount, mounted archer or bonus feats. Alignment must be partly neutral.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Weapon Specialization]], [[Improved Initiative]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Greater Weapon Focus]], [[Staggering Critical]], [[Iron Will]], '
                            '[[Greater Weapon Specialization]].')],
           levels=[(1, 'Power Attack, Furious Focus (human); dogmatic denial'), (2, 'Honor in all things'),
                   (3, 'Weapon Focus (katana); weapon expertise (katana)'), (4, 'Golden armor'), (5, 'Weapon Specialization (katana); banner'),
                   (6, 'Sovereign breath 1/day'), (7, 'Improved Initiative'), (8, 'Way of the samurai'),
                   (9, 'Improved Critical (katana); greater resolve'), (10, 'Challenge 4/day'), (11, 'Critical Focus; honorable stand'),
                   (12, 'Sovereign breath 2/day; demanding challenge'), (13, 'Greater Weapon Focus (katana)'), (14, 'Greater banner'),
                   (15, 'Staggering Critical; strike true'), (16, 'Challenge 6/day'), (17, 'Iron Will; true resolve'),
                   (18, 'Sovereign breath 3/day'), (19, 'Greater Weapon Specialization (katana)'), (20, 'Last stand')],
           items=[('+1 [[Katana]], then +2', 'attack and damage'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[O-yoroi]]', 'AC, and golden armor'), ('[[Headband of Deathless Devotion]]', 'resolve, which golden armor spends'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Three fewer feats than any other samurai.', 'The breath\'s caster level is only half your level, so it falls behind as a '
                 'damage source.', 'Golden armor spends the resolve that keeps you alive.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat back; Furious Focus names it (Ask Your GM). Weapon Focus '
                'applies to the heavy blades group.',
           ask=[ask['regional'], ask['eitr']], classes=R)
