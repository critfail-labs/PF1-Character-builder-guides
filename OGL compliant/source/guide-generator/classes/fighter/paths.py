"""Fighter tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Fighter BAB equals fighter level. A fighter gets a feat at every level: bonus combat feats at 1st and even levels, normal feats at odd
levels (a human adds one at 1st). Weapon training at 5th, 9th, 13th, 17th; armor training at 3rd, 7th, 11th, 15th. Archetype facts are from
each archetype's text in Reference files/classes/fighter-archetypes.md; prestige facts from prestige.md. Point buys checked with
scripts/pb.py (25 points, the project standard).
"""

FT = [['Fighter', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Twelve ways to play a fighter, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, weapon, feats and items, then a level table. Use it with the rated chapters: every '
        'name links to its rating. Paths assume 25-point buy (the project standard) and official rules. The teal EitR line says what changes if your table uses The '
        'Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Two-Handed Bruiser', rating=5, tags=['melee', 'damage', 'default'],
           pitch='The simplest strong fighter: a greatsword, Power Attack and double Strength on every swing. Hits harder than anyone from 1st '
                 'level and never runs out of anything.',
           online='1st ([[Power Attack]] and [[Furious Focus]]); strong at 3rd (overhand chop), 7th (backswing) and 11th (piledriver).',
           round='Round 1: close in. If you had to move, make one big attack: overhand chop doubles your Str bonus on it ([[Vital Strike]] from '
                 '6th adds dice). Round 2+: full attack with Power Attack; backswing doubles Str on every attack after the first. Piledriver '
                 'trips or bull rushes a foe as part of a single attack from 11th.',
           build=[('Race', '[[Half-Orc]] or [[Human]] (+2 Str).'),
                  ('Scores', 'Str 20 (18 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 8. Every increase to Str.'),
                  ('Archetype', '[[Two-Handed Fighter]]: trades bravery and armor training (keep a breastplate or banded mail) for double Str '
                                'damage. Keeps weapon training, so Advanced Weapon Training works.'),
                  ('Weapon', '[[Greatsword]] (heavy blades, 19–20) or [[Earth Breaker]] (hammers, x3). Weapon training and every weapon feat on '
                             'that group.'),
                  ('Feats', 'The two-handed column of the feat plans: [[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Improved Initiative]], '
                            '[[Weapon Specialization]], [[Vital Strike]], [[Iron Will]], [[Greater Weapon Focus]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Greater Weapon Specialization]], [[Staggering Critical]], [[Critical Mastery]].'),
                  ('Training', '[[Trained Initiative]] at 5th, [[Weapon Specialist]] at 10th, [[Warrior Spirit]] at 15th, [[Fighter\'s Reflexes]] '
                               'at 20th.')],
           levels=[(1, 'Power Attack, Furious Focus'), (2, 'Weapon Focus'), (3, 'Improved Initiative; overhand chop'), (4, 'Weapon Specialization'),
                   (5, 'Weapon training (heavy blades); Advanced Weapon Training'), (6, 'Vital Strike'), (7, 'Iron Will; backswing'),
                   (8, 'Greater Weapon Focus'), (9, 'Improved Critical'), (11, 'Critical Focus; piledriver'), (12, 'Greater Weapon Specialization'),
                   (13, 'Staggering Critical'), (15, 'Greater power attack (Power Attack damage doubled)'), (16, 'Critical Mastery'),
                   (19, 'Devastating blow'), (20, 'Weapon mastery')],
           items=[('[[Belt of Giant Strength]]', 'attack and damage'), ('[[Cloak of Resistance]]', 'saves'), ('[[Boots of Speed]]', 'one more attack'),
                  ('[[Winged Boots]]', 'reach flying foes')],
           weak=['Will saves: a charmed bruiser is the party\'s worst enemy. Take Iron Will early and buy a cloak.',
                 'Flying, incorporeal and ranged foes. Carry a composite bow and a way to fly by 10th.',
                 'No armor training: you move at reduced speed in heavy armor. Wear a breastplate or mithral.'],
           eitr=f'Power Attack is free (Risky Strike), and Weapon Focus, Specialization and Improved Critical cover the whole heavy blades group. '
                f'Whether Furious Focus works with Risky Strike is Ask Your GM #{ask["eitr"]}. Spend the freed slots on Powerful Maneuvers (no '
                f'AoO on piledriver\'s bull rush) and Iron Will.',
           ask=[ask['eitr']], classes=FT)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Longbow Archer', rating=5, tags=['ranged', 'damage'],
           pitch='Full attacks from 100 feet every round. The fighter\'s extra feats finish the archery chain by 6th, and weapon training adds '
                 'to every arrow.',
           online='1st ([[Point-Blank Shot]], [[Precise Shot]]); strong at 6th ([[Manyshot]]) and 11th ([[Improved Precise Shot]]).',
           round='Round 1: full attack if you can, or move to a spot with a clear line and shoot. Stay 30 ft. or less from the target for '
                 'Point-Blank Shot. Round 2+: full attack with [[Rapid Shot]], [[Manyshot]] and [[Deadly Aim]]; [[Clustered Shots]] pushes '
                 'through DR.',
           build=[('Race', '[[Human]] (three feats at 1st) or [[Elf]].'),
                  ('Scores', 'Str 14, Dex 20 (18 + 2), Con 14, Int 10, Wis 12, Cha 7. Increases to Dex; Str 14 for an [[Adaptive]] bow\'s damage.'),
                  ('Archetype', 'None, so you keep weapon training and Advanced Weapon Training. The [[Archer]] archetype is a fine swap: safe '
                                'shot (no AoOs, 9th) and volley in place of weapon training and the advanced options.'),
                  ('Weapon', '[[Composite Longbow]] (bows) with the [[Adaptive]] ability.'),
                  ('Feats', 'The archer column: [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Weapon Focus]], [[Weapon Specialization]], '
                            '[[Deadly Aim]], [[Manyshot]], [[Clustered Shots]], [[Greater Weapon Focus]], [[Improved Precise Shot]], '
                            '[[Pinpoint Targeting]], [[Snap Shot]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human: Rapid Shot)'), (2, 'Rapid Shot'), (3, 'Weapon Focus (composite longbow)'),
                   (4, 'Weapon Specialization'), (5, 'Deadly Aim; weapon training (bows)'), (6, 'Manyshot'), (7, 'Clustered Shots'),
                   (8, 'Greater Weapon Focus'), (9, 'Improved Initiative'), (10, 'Advanced Weapon Training (Trained Initiative)'),
                   (11, 'Improved Precise Shot'), (12, 'Greater Weapon Specialization'), (16, 'Pinpoint Targeting'), (18, 'Snap Shot')],
           items=[('[[Adaptive]] [[Composite Longbow]]', 'Str to damage'), ('[[Efficient Quiver]]', 'special arrows for DR'),
                  ('[[Belt of Incredible Dexterity]]', 'attack, AC'), ('[[Bracers of Falcon\'s Aim]]', 'a daily boost')],
           weak=['Firing in melee provokes until [[Snap Shot]] (or safe shot as an Archer). Step back first.',
                 'Wind walls, fog and total cover. Carry a reach or melee backup weapon.'],
           eitr='Take Precise Shot first: Point-Blank Shot and Rapid Shot need it. Deadly Aim is gone (Risky Strike works with bows), which frees a '
                'feat at 5th; Weapon Focus covers all bows.',
           classes=FT)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Lore Warden Tripper', rating=5, tags=['reach', 'control', 'Int'],
           pitch='An Int fighter with a guisarme: everything that comes within 10 feet provokes and falls prone. Lore warden skills make you '
                 'the party\'s Knowledge expert too.',
           online='3rd ([[Improved Trip]], with Combat Expertise counted from 2nd); strong at 6th ([[Greater Trip]]) and 9th ([[Felling Smash]]).',
           round='Before the fight: step to where foes must cross your reach. Round 1: they provoke as they close; trip each one with your AoOs '
                 '([[Combat Reflexes]]). Tripped foes provoke again when they stand (Greater Trip). Round 2+: full attack the prone, or '
                 'Felling Smash a single foe.',
           build=[('Race', '[[Human]] (+2 Str).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 14, Con 14, Int 14, Wis 11, Cha 7. Dex for more AoOs; Int 13 or more for the trip feats and skills.'),
                  ('Archetype', '[[Lore Warden]]: 2 extra Int skill ranks a level, counts as having Combat Expertise from 2nd (free at 6th), swords '
                                'secrets from 3rd. Light armor only, no shields, no armor training.'),
                  ('Weapon', '[[Guisarme]] (polearms, reach, trip). A [[Longspear]] or spiked gauntlet for adjacent foes.'),
                  ('Feats', '[[Power Attack]], [[Combat Reflexes]], [[Improved Trip]], [[Weapon Focus]], [[Weapon Specialization]], '
                            '[[Greater Trip]], [[Iron Will]], [[Greater Weapon Focus]], [[Felling Smash]], [[Disruptive]], [[Spellbreaker]].'),
                  ('Swords secrets', 'Maneuver training (trip) at 3rd, know thy enemy at 7th, exploit weakness at 11th.')],
           levels=[(1, 'Power Attack, Combat Reflexes (human: Weapon Focus)'), (2, 'Skill over strength (counts as Combat Expertise)'),
                   (3, 'Improved Trip; maneuver training'), (4, 'Weapon Specialization'), (5, 'Weapon training (polearms); Stand Still'),
                   (6, 'Greater Trip; Combat Expertise free'), (7, 'Iron Will; know thy enemy'), (8, 'Greater Weapon Focus'),
                   (9, 'Felling Smash'), (10, 'Advanced Weapon Training (Trained Initiative)'), (11, 'Disruptive; exploit weakness'),
                   (12, 'Spellbreaker'), (15, 'Advanced Weapon Training (Weapon Specialist)')],
           items=[('[[Mithral]] chain shirt', 'light armor with high max Dex'), ('[[Belt of Giant Strength]]', 'CMB and damage'),
                  ('[[Ring of Protection]]', 'AC without armor'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Light armor only: your AC lags behind other fighters. Buy deflection and natural armor early.',
                 'Huge and bigger foes, oozes and flyers can\'t be tripped (or not easily). Keep a plan B: just hit them.'],
           eitr=f'Combat Expertise and Improved Trip are gone. Deft Maneuvers (Dex 13) covers trip and disarm; skill over strength counting as '
                f'Combat Expertise does nothing, and Felling Smash loses its prerequisites. Ask Your GM #{ask["eitr"]} before you plan it.',
           ask=[ask['eitr']], classes=FT)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Mutagen Brute', rating=4, tags=['melee', 'damage', 'self-buff'],
           pitch='Drink a mutagen and become a monster: +4 Strength and natural armor at 3rd, claws and a bite with feral mutagen, and wings '
                 'later. A two-handed fighter who brews his own buff.',
           online='3rd (mutagen); strong at 7th (feral mutagen or another discovery).',
           round='Before the fight: drink the mutagen (it lasts 10 minutes per fighter level). Round 1+: two-handed full attacks as the '
                 'Bruiser, with the mutagen\'s Str. Feral mutagen adds natural attacks to your full attack.',
           build=[('Race', '[[Half-Orc]] (+2 Str).'),
                  ('Scores', 'Str 20 (18 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 8.'),
                  ('Archetype', '[[Mutation Warrior]]: the alchemist\'s mutagen at fighter level from 3rd, and a mutagen discovery at 7th, 11th, '
                                '15th and 19th (feral, greater and grand mutagen, wings and others; each needs its alchemist level). Loses armor '
                                'training and armor mastery: wear a breastplate.'),
                  ('Weapon', '[[Greataxe]] (axes, x3) or [[Greatsword]].'),
                  ('Feats', 'As the Two-Handed Bruiser, with [[Iron Will]] early: the mutagen lowers a mental score.')],
           levels=[(1, 'Power Attack, Furious Focus'), (2, 'Weapon Focus'), (3, 'Mutagen'), (4, 'Weapon Specialization'),
                   (5, 'Weapon training; Advanced Weapon Training'), (7, 'Mutagen discovery (feral mutagen)'), (11, 'Mutagen discovery'),
                   (15, 'Mutagen discovery'), (19, 'Mutagen discovery')],
           items=[('[[Belt of Giant Strength]]', 'stacks with the mutagen\'s alchemical bonus'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Mithral]] breastplate', 'speed without armor training')],
           weak=['One mutagen at a time, and it must be drunk: a surprise round catches you without it.',
                 'The mutagen lowers a mental score, and your Will save is already weak.'],
           eitr='As the Two-Handed Bruiser: Power Attack is free, and weapon feats cover the whole group.',
           classes=FT)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Mounted Lancer', rating=3, tags=['mounted', 'charge'],
           pitch='Lower the lance and charge: triple damage on a mounted charge with Spirited Charge, and Ride-By Attack to ride away again. '
                 'Huge burst where a horse can go.',
           online='2nd ([[Spirited Charge]]); strong at 5th (spear weapon training) and 11th (piercing lance).',
           round='Round 1: charge with the lance ([[Ride-By Attack]] to move before and after). Round 2+: charge again, or dismount and fight '
                 'with a reach weapon where the horse can\'t go.',
           build=[('Race', '[[Human]] (+2 Str).'),
                  ('Scores', 'Str 20 (18 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 8. Ride is a fighter class skill: max it.'),
                  ('Archetype', '[[Dragoon]]: [[Mounted Combat]] and [[Skill Focus]] (Ride) at 1st, spear weapon training (the lance is a spear), '
                                'spinning lance and a banner. Or [[Roughrider]] for a tougher mount and DR for both of you.'),
                  ('Mount', 'Buy a combat-trained heavy horse. A fighter has no class mount, so it doesn\'t grow with you: replace it, or ask '
                            'about a cohort mount.'),
                  ('Feats', '[[Mounted Combat]], [[Ride-By Attack]], [[Spirited Charge]], [[Power Attack]], [[Weapon Focus]] (lance), '
                            '[[Weapon Specialization]], [[Furious Focus]], [[Trample]], [[Unseat]], [[Iron Will]], [[Mounted Archery]].')],
           levels=[(1, 'Mounted Combat, Skill Focus (Ride), Ride-By Attack (human: Power Attack)'), (2, 'Spirited Charge'),
                   (3, 'Weapon Focus (lance)'), (4, 'Weapon Specialization'), (5, 'Spear training'), (7, 'Spinning lance'),
                   (9, 'Banner'), (11, 'Piercing lance'), (15, 'Leaping lance')],
           items=[('[[Lance]]', 'triple damage on a mounted charge with Spirited Charge'), ('[[Barding]]', 'the horse\'s AC'),
                  ('[[Belt of Giant Strength]]', 'damage')],
           weak=['Dungeons, stairs and small rooms. Most of your damage needs a charge lane.',
                 'A bought horse falls behind your level: it dies to area spells by the teens.'],
           eitr=f'Power Attack is free (Risky Strike). Unseat still lists Improved Bull Rush, which EitR removes (Ask Your GM #{ask["eitr"]}).',
           ask=[ask['eitr']], classes=FT)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Phalanx Wall', rating=4, tags=['defense', 'reach'],
           pitch='A longspear in one hand and a heavy shield in the other: reach, a high AC and cover for the whole front rank.',
           online='3rd (phalanx fighting: a polearm or spear one-handed with a shield); strong at 9th (shield ally).',
           round='Round 1: hold the line; foes must come through your reach. Round 2+: attack with the spear and use shield ally (a move action, '
                 'partial cover for you and adjacent allies) once enemies archers or casters target your friends.',
           build=[('Race', '[[Dwarf]] (Con and Wis, stability, never slowed by armor).'),
                  ('Scores', 'Str 17, Dex 13, Con 18 (16 + 2), Int 10, Wis 15 (13 + 2), Cha 5 (7 – 2).'),
                  ('Archetype', '[[Phalanx Soldier]]: stand firm (CMD against bull rush, drag, overrun and trip), phalanx fighting, ready pike, '
                                'deft shield (smaller tower shield penalties), shield ally. Loses most weapon training.'),
                  ('Weapon', '[[Longspear]] (spears, reach) and a [[Heavy Shield|heavy shield]].'),
                  ('Feats', '[[Combat Reflexes]], [[Shield Focus]], [[Weapon Focus]] (longspear), [[Weapon Specialization]], [[Power Attack]], '
                            '[[Saving Shield]], [[Stand Still]], [[Iron Will]], [[Greater Shield Focus]], [[Bodyguard]].')],
           levels=[(1, 'Combat Reflexes, Shield Focus'), (2, 'Weapon Focus (longspear); stand firm'), (3, 'Phalanx fighting'),
                   (4, 'Weapon Specialization'), (5, 'Ready pike'), (6, 'Saving Shield'), (7, 'Deft shield'), (8, 'Greater Shield Focus'),
                   (9, 'Shield ally'), (15, 'Irresistible advance'), (20, 'Shielded fortress')],
           items=[('[[Heavy Shield|Heavy shield]]', 'AC and shield ally'), ('[[Fortification]]', 'crit protection'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Belt of Giant Strength]]', 'damage')],
           weak=['Lower damage than a two-handed fighter. You win by holding space, not by killing fast.',
                 'Foes who fly over the line or teleport past it.'],
           eitr='Shield Focus adds +4 AC against ranged weapons, and Iron Guard (evasion with a heavy or tower shield) is a strong EitR-only pick. '
                'Stand Still is gone: Greater Hamstring replaces it.',
           classes=FT)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Twin Blades', rating=3, tags=['melee', 'two-weapon'],
           pitch='Two weapons and a storm of attacks. The fighter pays the two-weapon feat tax better than anyone, and the Two-Weapon Warrior '
                 'shrinks the penalties.',
           online='1st ([[Two-Weapon Fighting]]); strong at 6th ([[Improved Two-Weapon Fighting]]) and 11th (improved balance).',
           round='Round 1: close in; if you must move, one attack (doublestrike from 9th hits with both weapons as a standard action). Round 2+: '
                 'full attack with both weapons; defensive flurry gives a dodge bonus while you do.',
           build=[('Race', '[[Human]] (+2 Dex).'),
                  ('Scores', 'Str 16, Dex 18 (16 + 2), Con 14, Int 10, Wis 12, Cha 8. Dex at 4th for 19 (Greater TWF at 11th).'),
                  ('Archetype', '[[Two-Weapon Warrior]]: defensive flurry, twin blades (+1 attack and damage on two-weapon full attacks, rising), '
                                'doublestrike, smaller penalties at 11th and 15th. Loses weapon training.'),
                  ('Weapon', 'A [[Longsword]] and a [[Short Sword|short sword]] (or two [[Kukri|kukris]]); from 11th a one-handed off-hand weapon '
                             'counts as light.'),
                  ('Feats', '[[Two-Weapon Fighting]], [[Power Attack]], [[Double Slice]], [[Weapon Focus]], [[Weapon Specialization]], '
                            '[[Improved Two-Weapon Fighting]], [[Two-Weapon Defense]], [[Iron Will]], [[Improved Critical]], '
                            '[[Greater Two-Weapon Fighting]], [[Two-Weapon Rend]].')],
           levels=[(1, 'Two-Weapon Fighting, Power Attack (human: Double Slice)'), (2, 'Weapon Focus'), (3, 'Defensive flurry; Iron Will'),
                   (4, 'Weapon Specialization'), (5, 'Twin blades'), (6, 'Improved Two-Weapon Fighting'), (9, 'Doublestrike'),
                   (11, 'Greater Two-Weapon Fighting; improved balance'), (12, 'Two-Weapon Rend'), (15, 'Perfect balance')],
           items=[('Two +1 weapons', 'twice the cost of one'), ('[[Belt of Physical Might]]', 'Str and Dex'),
                  ('[[Boots of Speed]]', 'one more main-hand attack')],
           weak=['Two weapons to enchant. Every upgrade costs double.', 'Moving costs most of your attacks until doublestrike at 9th.'],
           eitr='Improved Two-Weapon Fighting is gone: Greater Two-Weapon Fighting (Dex 15, BAB +6) gives all your iterative off-hand attacks. '
                'That is two feats and four Dex saved.',
           classes=FT)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Free Hand Duelist', rating=4, tags=['melee', 'Dex', 'skirmish'],
           pitch='A rapier, an empty hand and nimble footwork. Dex to attack and damage, a dodge bonus that rises, and disarms that leave '
                 'foes flat-footed.',
           online='1st (human: [[Weapon Finesse]], [[Weapon Focus]] and [[Fencing Grace]]); strong at 5th (singleton) and 13th (interference).',
           round='Round 1: close in and attack; disarm a foe\'s weapon or push aside his shield (timely tip, 9th). Round 2+: full attack, or '
                 'interference (13th) to leave a foe flat-footed for your allies.',
           build=[('Race', '[[Human]] (+2 Dex).'),
                  ('Scores', 'Str 10, Dex 20 (18 + 2), Con 14, Int 13, Wis 12, Cha 8. Int 13 for Combat Expertise and Improved Disarm.'),
                  ('Archetype', '[[Free Hand Fighter]]: deceptive strike (disarm and feint), elusive (+1 dodge AC, rising, in light armor), '
                                'singleton, timely tip, interference. Loses weapon training.'),
                  ('Weapon', '[[Rapier]] with [[Fencing Grace]] (or a longsword with [[Slashing Grace]]).'),
                  ('Feats', '[[Weapon Finesse]], [[Weapon Focus]] (rapier), [[Fencing Grace]], [[Dodge]], [[Weapon Specialization]], '
                            '[[Piranha Strike]], [[Combat Expertise]], [[Improved Disarm]], [[Iron Will]], [[Greater Weapon Focus]], '
                            '[[Greater Disarm]], [[Improved Critical]].')],
           levels=[(1, 'Weapon Finesse, Weapon Focus, Fencing Grace (human)'), (2, 'Dodge; deceptive strike'), (3, 'Piranha Strike; elusive'),
                   (4, 'Weapon Specialization'), (5, 'Combat Expertise; singleton'), (6, 'Improved Disarm'), (7, 'Iron Will'),
                   (8, 'Greater Weapon Focus'), (9, 'Timely tip'), (10, 'Greater Disarm'), (13, 'Interference'), (19, 'Reversal')],
           items=[('[[Mithral]] chain shirt', 'light armor for elusive'), ('[[Belt of Incredible Dexterity]]', 'attack, damage, AC'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Lower damage than a two-handed fighter: one-handed, no Str.', 'Elusive works only in light armor and a light load.'],
           eitr=f'Weapon Finesse is gone: everyone uses Dex to hit with light and agile weapons (the rapier is agile). Fencing Grace loses its '
                f'prerequisite, and Combat Expertise and Improved Disarm become Deft Maneuvers (Ask Your GM #{ask["eitr"]}).',
           ask=[ask['eitr']], classes=FT)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Critical Weapon Master', rating=4, tags=['melee', 'critical', 'control'],
           pitch='A falchion that threatens on 15–20, critical feats that stagger and stun, and rerolls when it matters. Every critical hit '
                 'takes a foe out of the fight.',
           online='4th (Advanced Weapon Training); strong at 9th (Improved Critical) and 13th (Staggering Critical, deadly critical).',
           round='Round 1: close in. Round 2+: full attack; every confirmed critical staggers, and from 16th (Critical Mastery) also sickens '
                 'or blinds. Reliable strike rerolls a confirmation roll that matters.',
           build=[('Race', '[[Half-Orc]] (+2 Str; proficient with the falchion).'),
                  ('Scores', 'Str 20 (18 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 8.'),
                  ('Archetype', '[[Weapon Master]]: weapon training with one chosen weapon from 3rd, reliable strike (5th), mirror move, deadly '
                                'critical (13th), critical specialist (+4 to critical effect DCs, 17th). Advanced Weapon Training from 4th, and '
                                'as a bonus feat it doesn\'t count toward the once-per-5-levels limit.'),
                  ('Weapon', '[[Falchion]] (18–20, two-handed).'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Weapon Specialization]], [[Advanced Weapon Training]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Staggering Critical]], [[Critical Mastery]], [[Blinding Critical]], '
                            '[[Stunning Critical]].')],
           levels=[(1, 'Power Attack, Furious Focus'), (2, 'Weapon Focus'), (3, 'Weapon training (falchion)'), (4, 'Advanced Weapon Training '
                   '(Trained Initiative)'), (5, 'Reliable strike'), (6, 'Weapon Specialization'), (8, 'Improved Critical'), (9, 'Critical Focus'),
                   (13, 'Staggering Critical; deadly critical'), (14, 'Sickening Critical'), (16, 'Critical Mastery'), (17, 'Stunning Critical; '
                   'critical specialist'), (19, 'Unstoppable strike')],
           items=[('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves'), ('[[Boots of Speed]]', 'more criticals')],
           weak=['Creatures immune to critical hits (oozes, elementals and incorporeal creatures such as ghosts) blunt the whole build.',
                 'No armor training: heavy armor slows you.'],
           eitr='Improved Critical applies to all heavy blades. Power Attack is free; spend the slot on Iron Will.',
           waived=['Advanced Weapon Training'], classes=FT)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Viking Raider', rating=4, tags=['melee', 'rage', 'intimidate'],
           pitch='A fighter who rages: barbarian rage at full fighter level from 5th, rage powers in place of bonus feats, and a shield that '
                 'gets better every few levels.',
           online='5th (rage); strong at 6th (first rage power) and 10th (demoralize as a swift action).',
           round='Round 1: rage and close in; demoralize with fearsome (a move action, swift from 10th). Round 2+: full attack with a one-handed '
                 'weapon and a shield, or two-handed for more damage.',
           build=[('Race', '[[Human]] or [[Half-Orc]] (+2 Str).'),
                  ('Scores', 'Str 20 (18 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 8.'),
                  ('Archetype', '[[Viking]]: fearsome, shield defense (+1 shield AC in medium or lighter armor, rising), rage at fighter level '
                                '(5th), rage powers in place of fighter bonus feats from 6th. Loses weapon training.'),
                  ('Weapon', 'A battleaxe and a [[Heavy Shield|heavy shield]], or a [[Greataxe]].'),
                  ('Rage powers', 'Superstition (+2 rising on saves against spells), powerful blow, guarded stance, renewed vigor and '
                                  'knockback, from the barbarian list.'),
                  ('Feats', '[[Power Attack]], [[Shield Focus]], [[Weapon Focus]], [[Weapon Specialization]], [[Intimidating Prowess]], '
                            '[[Dazzling Display]], [[Cornugon Smash]], [[Iron Will]].')],
           levels=[(1, 'Power Attack, Shield Focus'), (2, 'Weapon Focus; fearsome'), (3, 'Intimidating Prowess; shield defense'),
                   (4, 'Weapon Specialization'), (5, 'Rage'), (6, 'Superstition'), (7, 'Iron Will'), (8, 'Powerful Blow'),
                   (10, 'Guarded Stance; demoralize as a swift action'), (12, 'Renewed Vigor')],
           items=[('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves'), ('[[Furious]] weapon', 'more enhancement while raging')],
           weak=['Rage is limited rounds a day, and you can\'t use skills that need patience or cast while raging.',
                 'Rage powers replace your bonus feats: fewer feats than other fighters.'],
           eitr='Power Attack is free; Powerful Maneuvers (bull rush, hamstring) fits Knockback.',
           classes=FT)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Bodyguard', rating=3, tags=['defense', 'support'],
           pitch='Choose one ally each day and keep them alive: step to their side as an immediate action, block attacks with your AoOs, and '
                 'take the hit if you must.',
           online='1st (right hand); strong at 4th (Bodyguard and In Harm\'s Way as bonus feats).',
           round='Round 1: stay next to your obligation (the wizard or healer). Round 2+: attack whoever threatens them; when a foe attacks your '
                 'ally, use an AoO to aid their AC (Bodyguard), or take the hit (In Harm\'s Way).',
           build=[('Race', '[[Human]] (+2 Str).'),
                  ('Scores', 'Str 20 (18 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 8. Str counts for your extra AoOs.'),
                  ('Archetype', '[[High Guardian]]: obligation, right hand (a 5-foot step to your ally as an immediate action), Combat Reflexes '
                                'with Str (2nd), Bodyguard and In Harm\'s Way (4th), and a rising bonus against compulsions.'),
                  ('Weapon', 'A longsword and a [[Heavy Shield|heavy shield]].'),
                  ('Feats', '[[Shield Focus]], [[Saving Shield]], [[Weapon Focus]], [[Weapon Specialization]], [[Iron Will]], '
                            '[[Greater Shield Focus]], [[Stand Still]].')],
           levels=[(1, 'Shield Focus; obligation, right hand'), (2, 'Combat Reflexes (Str); unassailable allegiance'), (3, 'Saving Shield'),
                   (4, 'Bodyguard, In Harm\'s Way'), (5, 'Weapon Focus; weapon training'), (7, 'Iron Will'), (8, 'Weapon Specialization'),
                   (9, 'Stand Still'), (10, 'Greater Shield Focus')],
           items=[('[[Fortification]]', 'you take extra hits'), ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Amulet of Natural Armor]]', 'AC')],
           weak=['Low damage. Your value shows in the hits your ally doesn\'t take.', 'Area spells ignore your protection.'],
           eitr='Shield Focus adds +4 AC against ranged weapons. Stand Still is gone (Greater Hamstring).',
           classes=FT)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Eldritch Knight', rating=3, tags=['multiclass', 'gish', 'caster'],
           pitch='Fighter 1, wizard 5, then the Eldritch Knight: full BAB with nine-tenths of a wizard\'s casting. Haste, fly and mirror image on '
                 'yourself, and a sword in your hand.',
           online='Eldritch Knight 1 (character level 7); strong at EK 3 (Weapon Specialization) and EK 10 (spell critical).',
           round='Before the fight: [[Shield]], [[Mirror Image]] and [[Fly]]. Round 1: [[Haste]] the party, or [[Enlarge Person]] on yourself. '
                 'Round 2+: full attack with a longsword or a reach weapon.',
           build=[('Race', '[[Human]] or [[Elf]] (+2 Int).'),
                  ('Scores', 'Str 14, Dex 14, Con 14, Int 19 (17 + 2), Wis 11, Cha 7. Increases to Int, then Str.'),
                  ('Classes', 'Fighter 1 / wizard 5 / Eldritch Knight 10 / wizard 4. Diverse training counts Eldritch Knight levels as fighter '
                              'levels for feats.'),
                  ('Weapon and armor', 'A longsword or [[Glaive]]; a [[Mithral]] chain shirt with [[Arcane Armor Training]].'),
                  ('Feats', '[[Weapon Focus]], [[Power Attack]], [[Arcane Armor Training]], [[Weapon Specialization]], [[Combat Casting]], '
                            '[[Improved Initiative]], [[Quicken Spell]], [[Extend Spell]], [[Greater Weapon Focus]].'),
                  ('Spells', '[[Shield]], [[Enlarge Person]], [[Mirror Image]], [[Haste]], [[Fly]], [[Displacement]], [[Greater Invisibility]], '
                             '[[Transformation]].')],
           levels=[(1, 'Fighter 1: Weapon Focus, Power Attack'), (3, 'Wizard 2: Combat Casting'), (5, 'Wizard 4: Arcane Armor Training (caster level 3)'), (6, 'Wizard 5: 3rd-level spells'),
                   (7, 'EK 1: bonus combat feat'), (9, 'EK 3: Weapon Specialization (fighter 4 by diverse training)'), (11, 'EK 5: bonus feat'),
                   (13, 'EK 7: Greater Weapon Focus'), (15, 'EK 9: bonus feat'), (16, 'EK 10: spell critical'), (20, 'Wizard 9')],
           items=[('[[Mithral]] chain shirt', '20% spell failure, lowered by Arcane Armor Training'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Belt of Giant Strength]]', 'melee'), ('Headband of Vast Intelligence', 'spells')],
           weak=['Weak at 2nd to 6th: a wizard who fights badly and casts badly. A fighter from 7th.',
                 'No weapon or armor training, and spells a level behind a wizard.'],
           multiclass='Fighter 1 / Wizard 5 / Eldritch Knight 10 / Wizard 4.',
           eitr='Power Attack is free, which frees a feat for Combat Casting or Quicken Spell.',
           classes=[['Fighter', 1], ['Wizard', 9], ['Eldritch Knight', 10]],
           sequence=[['Fighter', 1], ['Wizard', 5], ['Eldritch Knight', 10], ['Wizard', 4]])
