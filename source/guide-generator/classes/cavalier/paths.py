"""Cavalier tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Cavalier: full BAB. Feats at odd levels (a human adds one at 1st), a bonus combat feat at 6th, 12th and 18th, and a teamwork feat from
tactician at 1st, 9th and 17th; ability increases at 4th, 8th, 12th, 16th and 20th. Challenge 1/day at 1st, +1 at 4th and every three
levels; order abilities at 2nd, 8th and 15th; cavalier's charge 3rd; banner 5th; mighty charge 11th; demanding challenge 12th; greater
banner 14th; supreme charge 20th. Every array costs 25 points before racial modifiers. Order and archetype facts come from each text in
builder-ref.
"""

R = [['Cavalier', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Thirteen ways to play a cavalier, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, order, archetype, feats and items, then a level table. Use it with the rated chapters: every '
        'name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Teamwork feats from tactician '
        'are marked "teamwork". The mounted paths need a campaign where you can ride (Ask Your GM '
        f'#{ask["indoors"]}). The teal EitR line says what changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Lance Charger', rating=5, tags=['mounted', 'striker', 'default'],
           pitch='The classic knight: full plate, a horse, a lance and a shield. A mounted charge with Spirited Charge deals triple lance damage, '
                 'cavalier\'s charge adds +4 to hit, and challenge adds your level against the foe you named. From 11th, mighty charge doubles '
                 'your threat range on the charge, so one hit can end a fight.',
           online='1st (Mounted Combat and challenge); strong at 3rd (cavalier\'s charge), 5th (Spirited Charge) and 11th (mighty charge).',
           round='Round 1: challenge (a swift action) and charge with Ride-By Attack, ending out of reach. Round 2+: wheel around and charge '
                 'again. If you can\'t charge, the mount full attacks while you attack once. Save tactician for a round when allies can flank.',
           build=[('Race', '[[Human]] (a bonus feat; +1/4 banner bonus as favored class) or [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. Increases to Str. Max ranks in Ride.'),
                  ('Order', '[[Order of the Sword]]: +1 attack while mounted on your challenge target, and a mounted feat at 8th.'),
                  ('Mount', '[[Horse]], with light [[Barding]] at 1st and better barding later.'),
                  ('Feats', '[[Mounted Combat]], [[Power Attack]], [[Ride-By Attack]], [[Spirited Charge]], [[Weapon Focus]], [[Shield Focus]], '
                            '[[Mounted Shield]], [[Critical Focus]], [[Staggering Critical]], [[Blinding Critical]].'),
                  ('Teamwork', '[[Pack Attack]], [[Outflank]], [[Coordinated Charge]].')],
           levels=[(1, 'Mounted Combat, Power Attack (human); teamwork: Pack Attack'), (2, 'By my honor'), (3, 'Ride-By Attack; cavalier\'s charge'),
                   (5, 'Spirited Charge; banner'), (6, 'Weapon Focus (lance)'), (7, 'Shield Focus'),
                   (8, 'Trample (bonus); mounted mastery'), (9, 'Mounted Shield; teamwork: Outflank'), (11, 'Critical Focus; mighty charge'),
                   (12, 'Mounted Blade; demanding challenge'), (13, 'Staggering Critical'), (15, 'Iron Will; knight\'s challenge'),
                   (17, 'Blinding Critical; teamwork: Coordinated Charge'), (18, 'Mounted Onslaught'), (19, 'Improved Iron Will'),
                   (20, 'Supreme charge')],
           items=[('+1 lance, then [[Valiant]]', 'more damage on your challenge target'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Horseshoes of Speed]]', 'longer charges'), ('[[Champion\'s Banner]]', 'challenge as if 4 levels higher'),
                  ('[[War Lance]]', 'a shield bonus for you and the mount')],
           weak=['Indoors, in tight dungeons or on stairs, the charge is gone; carry a longsword.', 'A weak Will save.',
                 'Your mount is a target; keep its hit points and AC up.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Weapon Focus covers the spear group, which holds the lance.',
           ask=[ask['indoors'], ask['charge']], classes=R)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Dragon Tactician', rating=5, tags=['mounted', 'leader', 'support'],
           pitch='You make the whole party better. Your challenge gives every ally +1 (rising) on melee attacks against your target, aid another '
                 'gives +3, and tactician hands out your teamwork feats. At 8th, strategy grants +2 AC, +2 attack or a free move to every ally; '
                 'at 15th, act as one lets the whole party move and attack at +2.',
           online='1st (challenge and tactician); strong at 8th (strategy) and 9th (greater tactician as a swift action).',
           round='Round 1: challenge, then tactician (a swift action from 9th) so allies share Outflank and Paired Opportunists. Round 2: '
                 'strategy (a standard action) when the party needs AC or attack. Then attack or aid another the ally who hits hardest.',
           build=[('Race', '[[Human]] or [[Half-Elf]] (+1 ft. mount speed).'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 8, Cha 16. Increases to Str, then Cha.'),
                  ('Order', '[[Order of the Dragon]].'),
                  ('Mount', '[[Horse]].'),
                  ('Feats', '[[Power Attack]], [[Mounted Combat]], [[Combat Reflexes]], [[Practiced Tactician]], [[Ride-By Attack]], '
                            '[[Spirited Charge]], [[Improved Critical]], [[Seize the Moment]], [[Chain Challenge]].'),
                  ('Teamwork', '[[Paired Opportunists]], [[Outflank]], [[Coordinated Charge]]; [[Shake It Off]] as a feat.')],
           levels=[(1, 'Power Attack, Mounted Combat (human); teamwork: Paired Opportunists'), (2, 'Aid allies'), (3, 'Combat Reflexes'),
                   (5, 'Practiced Tactician; banner'), (6, 'Ride-By Attack'), (7, 'Shake It Off'), (8, 'Strategy'),
                   (9, 'Spirited Charge; teamwork: Outflank; greater tactician'), (11, 'Improved Critical (longsword); mighty charge'),
                   (12, 'Seize the Moment'), (13, 'Chain Challenge'), (15, 'Iron Will; act as one'),
                   (17, 'Practiced Tactician; teamwork: Coordinated Charge; master tactician'), (18, 'Critical Focus'), (19, 'Improved Iron Will'),
                   (20, 'Tactical Genius (capstone)')],
           items=[('[[Commander\'s Banner]]', 'one more tactician, 60 ft. and longer'), ('[[Horsemaster\'s Saddle]]', 'the mount shares your teamwork feats'),
                  ('[[Knight-Captain\'s Lance]]', '+2 for allies on your target'), ('[[Headband of Alluring Charisma]]', 'more Chain Challenges'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Less damage than the lance charger; you win through the party.', 'Teamwork feats need allies who stand where they work.',
                 'Strategy works on each ally once per combat.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Improved Critical covers a whole weapon group.',
           ask=[ask['eitr']], classes=R)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Gendarme', rating=5, tags=['mounted', 'striker', 'archetype'],
           pitch='All charge, no tactics. The [[Gendarme]] trades tactician for seven mounted bonus feats (at 1st, 5th and every three levels), '
                 'so you have the whole mounted line by 5th and Unseat by 11th. At 20th, transfixing charge triples mounted charge damage '
                 '(quadruple with a lance) and maximizes the weapon\'s damage on a critical.',
           online='1st (Mounted Combat free); strong at 5th (Spirited Charge free) and 11th (mighty charge and Unseat).',
           round='Round 1: challenge and charge. Round 2+: Ride-By Attack charges, Unseat a mounted foe, Trample anything that falls. Spring '
                 'Attack from 14th lets you hit and move away when you fight on foot.',
           build=[('Race', '[[Half-Orc]] (+1 hit point for the mount) or [[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 11, Wis 8, Cha 14. Increases to Str. Dex 13 for Dodge and Spring Attack, '
                             'the last feat on the gendarme list.'),
                  ('Order', '[[Order of the Sword]] (Trample from mounted mastery at 8th).'),
                  ('Archetype', '[[Gendarme]]: bonus feats from Improved Bull Rush, Mounted Combat, Power Attack, Ride-By Attack, Spirited '
                                'Charge, Spring Attack and Unseat, then any combat feat.'),
                  ('Feats', '[[Power Attack]], [[Ride-By Attack]], [[Dodge]], [[Mobility]], [[Critical Focus]], [[Weapon Focus]], '
                            '[[Staggering Critical]], [[Iron Will]], [[Blinding Critical]].')],
           levels=[(1, 'Mounted Combat (bonus), Power Attack'), (2, 'By my honor'), (3, 'Ride-By Attack; cavalier\'s charge'),
                   (5, 'Spirited Charge (bonus), Dodge; banner'), (7, 'Mobility'), (8, 'Improved Bull Rush (bonus), Trample (bonus); mounted mastery'),
                   (9, 'Critical Focus'), (11, 'Unseat (bonus), Weapon Focus (lance); mighty charge'), (12, 'Demanding challenge'),
                   (13, 'Staggering Critical'), (14, 'Spring Attack (bonus)'), (15, 'Iron Will; knight\'s challenge'),
                   (17, 'Mounted Onslaught (bonus), Blinding Critical'), (19, 'Improved Iron Will'), (20, 'Lunge (bonus); transfixing charge')],
           items=[('+1 lance, then [[Impact]]', 'bigger dice and bull rush for Unseat'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Horseshoes of Speed]]', 'charge range'), ('[[Lance of Jousting]]', 'unseat riders'), ('[[Amulet of Natural Armor]]', 'for the mount')],
           weak=['No teamwork feats or tactician: you help the party only by killing things.', 'Every bonus feat is mounted until the list runs out.',
                 'Indoors you are a fighter with fewer feats.'],
           eitr='Power Attack, Improved Bull Rush and Mobility are removed (Dodge now includes Mobility; Spring Attack needs Dex 13, Dodge and BAB +4). '
                'Agree what replaces them on the gendarme list; EitR\'s sorcerer table (Powerful Maneuvers, Greater Bull Rush, Spring Attack) is a '
                'fair guide. Unseat needs Powerful Maneuvers instead of Improved Bull Rush. ASK YOUR GM.',
           ask=[ask['eitr'], ask['charge']], classes=R)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Banner Knight', rating=4, tags=['leader', 'support', 'archetype'],
           pitch='Your banner leads the army. The [[Standard Bearer]] raises the banner at 1st (bonuses grow at 5th and every five levels), '
                 'gets the mount at 5th, and at 11th waves the banner for temporary hit points and +2 damage for every ally within 60 ft. The '
                 'order of the star adds your Charisma to one roll of each kind after a prayer, and to attacks from 8th.',
           online='1st (banner); strong at 8th (for the faith), 11th (banner of solace) and 20th (awesome pennon: allies immune to fear).',
           round='Before the fight: calling (a standard action) for Cha on attack and saves. Round 1: challenge and tactician. From 11th, wave '
                 'the banner (a full-round action) once a day when the party is hurt. Then fight from the saddle.',
           build=[('Race', '[[Human]] (+1/4 banner bonus as favored class).'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 8, Cha 16. Increases to Str and Cha.'),
                  ('Order', '[[Order of the Star]]: pick a faith your party shares, so for the faith helps them too.'),
                  ('Archetype', '[[Standard Bearer]]: no cavalier\'s banner at 5th, no mighty charge or supreme charge.'),
                  ('Feats', '[[Power Attack]], [[Mounted Combat]], [[Improved Initiative]], [[Ride-By Attack]], [[Spirited Charge]], [[Shield Focus]], '
                            '[[Mounted Shield]], [[Practiced Tactician]], [[Critical Focus]], [[Staggering Critical]].'),
                  ('Teamwork', '[[Shake It Off]], [[Outflank]], [[Coordinated Charge]].')],
           levels=[(1, 'Power Attack, Mounted Combat (human); teamwork: Shake It Off; banner'), (2, 'Calling'), (3, 'Improved Initiative; cavalier\'s charge'),
                   (5, 'Ride-By Attack; mount'), (6, 'Shield Focus'), (7, 'Spirited Charge'), (8, 'For the faith'),
                   (9, 'Mounted Shield; teamwork: Outflank; greater tactician'), (11, 'Practiced Tactician; banner of solace'),
                   (12, 'Trample; demanding challenge'), (13, 'Critical Focus'), (14, 'Greater banner'), (15, 'Staggering Critical; retribution'),
                   (17, 'Iron Will; teamwork: Coordinated Charge'), (18, 'Mounted Onslaught'), (19, 'Improved Iron Will'), (20, 'Awesome pennon')],
           items=[('[[Commander\'s Banner]]', 'more tactician'), ('[[Courageous]] weapon', 'bigger fear saves with your banner'),
                  ('[[Headband of Alluring Charisma]]', 'calling and for the faith'), ('[[Knight-Captain\'s Lance]]', 'a pennon that is your banner'),
                  ('[[Belt of Giant Strength]]', 'damage')],
           weak=['No mount until 5th, and no mighty charge.', 'For the faith helps only allies of your faith.',
                 'Your banner must be visible; darkness and walls stop it.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Shield Focus also gives +4 AC against ranged weapons.',
           ask=[ask['eitr']], classes=R)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Halfling Wolf Rider', rating=4, tags=['mounted', 'striker', 'small'],
           pitch='A Small knight on a Medium wolf fits through every door and down every stair, so the charge works where a horse can\'t go. '
                 'The wolf trips with its bite and grows to Large at 7th-level advancement; the order of the paw shields it and turns it into '
                 'a bull rusher at 8th.',
           online='1st (a Medium wolf from day one); strong at 5th (Spirited Charge) and 8th (canine ferocity).',
           round='Round 1: challenge, then charge through the corridor; the wolf bites and trips. Round 2+: if the foe is prone, the wolf gets '
                 '+4 to hit it. Use danger ward (a standard action) before a fight with a big caster.',
           build=[('Race', '[[Halfling]] (+1/2 level on attacks of opportunity against your challenge target, as favored class).'),
                  ('Scores', 'Str 15 (17 – 2), Dex 14 (12 + 2), Con 14, Int 10, Wis 8, Cha 17 (15 + 2). Increases to Str.'),
                  ('Order', '[[Order of the Paw]]: your mount must be a wolf or a dog.'),
                  ('Mount', '[[Wolf]], Medium at 1st and Large at 7th-level advancement; a [[Wolfdog]] also works.'),
                  ('Feats', '[[Mounted Combat]], [[Ride-By Attack]], [[Spirited Charge]], [[Power Attack]], [[Toughness]], [[Improved Initiative]], '
                            '[[Critical Focus]], [[Staggering Critical]], [[Blinding Critical]].'),
                  ('Teamwork', '[[Pack Attack]], [[Paired Opportunists]], [[Coordinated Charge]].')],
           levels=[(1, 'Mounted Combat; teamwork: Pack Attack'), (2, 'Danger ward'), (3, 'Ride-By Attack; cavalier\'s charge'),
                   (5, 'Spirited Charge; banner'), (6, 'Power Attack'), (7, 'Toughness'), (8, 'Trample (bonus); canine ferocity'),
                   (9, 'Improved Initiative; teamwork: Paired Opportunists'), (11, 'Critical Focus; mighty charge'),
                   (12, 'Mounted Blade; demanding challenge'), (13, 'Staggering Critical'), (15, 'Iron Will; giant slayer'),
                   (17, 'Blinding Critical; teamwork: Coordinated Charge'), (18, 'Mounted Onslaught'), (19, 'Improved Iron Will'), (20, 'Supreme charge')],
           items=[('Small +1 lance', 'triple damage with Spirited Charge'), ('[[Amulet of Natural Armor]]', 'for the wolf'),
                  ('Chain shirt [[Barding]]', 'Medium barding costs ×2'), ('[[Belt of Giant Strength]]', 'make up for Str 15'),
                  ('[[Champion\'s Banner]]', 'challenge damage')],
           weak=['Lower Str than a Medium knight, so less damage per hit.', 'A Medium wolf has fewer hit points than a horse until it grows.',
                 'Your Small lance deals 1d6, not 1d8.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Nothing else changes.',
           ask=[ask['indoors']], classes=R)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Pistoleer', rating=4, tags=['ranged', 'striker', 'archetype'],
           pitch='A cavalier with a gun. The [[Musketeer]] gets a gifted pistol and firearm proficiency; the [[Luring Cavalier]] adds far '
                 'challenge, a separate daily ability that adds your level to ranged damage. A firearm targets touch AC in its first range increment, and '
                 'careful aim stretches that to two. One heavy shot a round with Vital Strike hits hard and almost never misses.',
           online='1st (pistol and far challenge); strong at 3rd (careful aim), 6th (Vital Strike) and 8th (gifted focus with Improved Critical).',
           round='Round 1: far challenge (a swift action) on the biggest foe and shoot. Round 2+: shoot with Vital Strike (an attack action), '
                 'then reload (a move action with Rapid Reload). Far challenge gives the target +4 to hit you, so stay behind the front line.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 13, Dex 19 (17 + 2), Con 14, Int 11, Wis 8, Cha 14. Increases to Dex.'),
                  ('Order', '[[Order of the Star]]: calling and for the faith add Cha to your shots.'),
                  ('Archetypes', '[[Musketeer]] (replaces the mount and expert trainer) and [[Luring Cavalier]] (replaces cavalier\'s charge, '
                                 'mighty charge, demanding challenge and supreme charge; far challenge is extra, and your normal challenge stays). They replace nothing in common, so you can take both.'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]], [[Improved Initiative]], [[Vital Strike]], [[Improved Vital Strike]], '
                            '[[Improved Precise Shot]], [[Greater Vital Strike]], [[Critical Focus]].'),
                  ('Teamwork', '[[Lookout]], [[Target of Opportunity]], [[Shake It Off]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); teamwork: Lookout; gifted firearm (pistol)'), (2, 'Calling'), (3, 'Weapon Focus (pistol); careful aim'),
                   (4, 'Rapid Reload (archetype)'), (5, 'Improved Initiative; banner'), (6, 'Vital Strike'), (7, 'Toughness'),
                   (8, 'For the faith; gifted focus'), (9, 'Iron Will; teamwork: Target of Opportunity'), (11, 'Improved Vital Strike'),
                   (12, 'Critical Focus'), (13, 'Improved Precise Shot'), (15, 'Staggering Critical; retribution'),
                   (17, 'Greater Vital Strike; teamwork: Shake It Off'), (18, 'Blinding Critical'), (19, 'Improved Iron Will')],
           items=[('+1 pistol, then [[Reliable]]', 'fewer misfires'), ('[[Distance]]', 'longer touch-AC range'),
                  ('Mithral chain shirt', 'no heavy armor'), ('[[Cloak of Resistance]]', 'saves'), ('[[Headband of Alluring Charisma]]', 'calling')],
           weak=['Firearms are rare and expensive in many campaigns; ask your GM. Misfires break the gun.', 'No mount and no mighty charge.',
                 'Far challenge gives the target +4 to hit you until it hits you in melee.'],
           eitr='Weapon Focus covers the firearms group. Improved Precise Shot needs Dex 19, Precise Shot and BAB +11 (Table 1-1).',
           ask=[], classes=R)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Daring Champion', rating=4, tags=['melee', 'finesse', 'archetype'],
           pitch='A swashbuckling knight with a rapier and no horse. The [[Daring Champion]] has Weapon Finesse free, a dodge bonus in light '
                 'armor, panache with precise strike from 4th and superior feint and targeted strike from 11th. At 20th, its threats confirm '
                 'automatically. The order of the lion adds AC against your target and Cha to the party\'s attacks.',
           online='3rd (Fencing Grace for Dex to damage); strong at 4th (panache and precise strike) and 8th (for the king).',
           round='Round 1: challenge (+1 dodge AC against the target from the lion). Round 2+: full attack with the rapier; precise strike adds '
                 'damage while you have panache. Once a combat, for the king (a swift action) adds Cha to every ally\'s attack and damage.',
           build=[('Race', '[[Human]], [[Half-Elf]] or [[Catfolk]].'),
                  ('Scores', 'Str 12, Dex 18 (16 + 2), Con 14, Int 10, Wis 8, Cha 16. Increases to Dex.'),
                  ('Order', '[[Order of the Lion]].'),
                  ('Archetype', '[[Daring Champion]]: light and medium armor and bucklers; no mount or charge features.'),
                  ('Feats', '[[Weapon Focus]], [[Dodge]], [[Fencing Grace]], [[Improved Initiative]], [[Mobility]], [[Combat Reflexes]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Spring Attack]], [[Staggering Critical]].'),
                  ('Teamwork', '[[Paired Opportunists]], [[Outflank]], [[Coordinated Charge]].')],
           levels=[(1, 'Weapon Finesse (archetype), Weapon Focus (rapier), Dodge (human); teamwork: Paired Opportunists'), (2, 'Lion\'s call'),
                   (3, 'Fencing Grace; nimble'), (4, 'Panache and deeds'), (5, 'Improved Initiative; banner'), (6, 'Mobility'), (7, 'Combat Reflexes'),
                   (8, 'For the king'), (9, 'Improved Critical (rapier); teamwork: Outflank'), (11, 'Critical Focus; advanced deeds'),
                   (12, 'Spring Attack'), (13, 'Staggering Critical'), (15, 'Iron Will; shield of the liege'),
                   (17, 'Blinding Critical; teamwork: Coordinated Charge'), (18, 'Lunge'), (19, 'Improved Iron Will'), (20, 'Champion\'s weapon mastery')],
           items=[('+1 rapier, then keen or more enhancement', 'a wide threat range'), ('Mithral chain shirt', 'keeps nimble'),
                  ('[[Headband of Alluring Charisma]]', 'panache and for the king'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Ring of Protection]]', 'AC')],
           weak=['No mount and no charge features: you are a duelist, not a knight.', 'Light armor: nimble needs light or no armor.',
                 'Fencing Grace is rapier only; another weapon needs another grace feat.'],
           eitr='Weapon Finesse is removed (the rapier is an agile weapon anyone may use Dex with), and Dodge now includes Mobility, so you gain a '
                'feat at 6th. Weapon Focus and Improved Critical cover the light blades group.',
           ask=[], classes=R)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Honor Guard', rating=4, tags=['melee', 'defender', 'archetype'],
           pitch='You keep one ally alive. The [[Honor Guard]] names a ward with each challenge and gives it +1 dodge AC; Bodyguard comes free '
                 'at 3rd, warding charge at 11th lets you charge any foe that attacks the ward, and from 12th your target takes –2 on attacks '
                 'against anyone but you. The order of the shield turns lethal damage nonlethal and stops foes with Stand Still.',
           online='3rd (Bodyguard); strong at 8th (stem the tide), 11th (warding charge) and 12th (defensive challenge).',
           round='Round 1: challenge the biggest threat and name the party\'s caster as ward; stand next to the ward. Round 2+: attack the target, '
                 'and use attacks of opportunity for Bodyguard. A foe that moves past you stops on a hit.',
           build=[('Race', '[[Dwarf]] (+1/2 damage on your challenge target, as favored class) or [[Human]].'),
                  ('Scores', 'Str 17, Dex 12, Con 16 (14 + 2), Int 10, Wis 12 (10 + 2), Cha 12 (14 – 2). Increases to Str and Con.'),
                  ('Order', '[[Order of the Shield]].'),
                  ('Archetype', '[[Honor Guard]]: no cavalier\'s charge or mighty charge, so fight on foot with a longsword and a heavy shield.'),
                  ('Feats', '[[Shield Focus]], [[Combat Reflexes]], [[Power Attack]], [[In Harm\'s Way]], [[Toughness]], [[Iron Will]], '
                            '[[Improved Shield Bash]], [[Weapon Focus]], [[Lunge]], [[Step Up]].'),
                  ('Teamwork', '[[Shield Wall]], [[Paired Opportunists]], [[Coordinated Charge]].')],
           levels=[(1, 'Shield Focus; teamwork: Shield Wall; sworn defense'), (2, 'Resolute'), (3, 'Combat Reflexes; Bodyguard (archetype)'),
                   (5, 'Power Attack; banner'), (6, 'In Harm\'s Way'), (7, 'Toughness'), (8, 'Stand Still (bonus); stem the tide'),
                   (9, 'Iron Will; teamwork: Paired Opportunists'), (11, 'Improved Shield Bash; warding charge'),
                   (12, 'Weapon Focus (longsword); defensive challenge'), (13, 'Improved Iron Will'), (15, 'Lunge; protect the meek'),
                   (17, 'Step Up; teamwork: Coordinated Charge'), (18, 'Vital Strike'), (19, 'Lightning Reflexes')],
           items=[('+1 heavy shield, then more', 'AC and Shield Wall'), ('Full plate, then [[Fortification]]', 'resolute works in heavy armor'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Belt of Physical Might]]', 'Str and Con')],
           weak=['Low damage for a full-BAB class.', 'Your ward must stay next to you for sworn defense.', 'Bodyguard spends your attacks of opportunity.'],
           eitr='Shield Focus also gives +4 AC against ranged weapons, and Iron Guard (Shield Focus, BAB +6) gives evasion with a heavy shield. '
                'Power Attack is removed, so you gain a feat. Stand Still is removed too, so stem the tide needs a ruling. ASK YOUR GM.',
           ask=[ask['eitr']], classes=R)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Fell Rider', rating=4, tags=['mounted', 'fear', 'archetype'],
           pitch='A brute on a brute steed, trampling foes and terrifying the rest. The [[Fell Rider]] gets Trample free at 3rd, a free '
                 'demoralize on every foe it tramples or charges from 4th, –2 on fear saves for enemies within 60 ft. from 5th, and terror at 14th. '
                 'The order of the cockatrice adds Dazzling Display and +2 to hit demoralized foes, and Shatter Defenses makes them flat-footed.',
           online='3rd (Trample); strong at 4th (dread rider), 9th (Shatter Defenses) and 14th (terror). Weapon Focus comes first so braggart\'s Dazzling Display has its prerequisite.',
           round='Round 1: challenge and charge or overrun; dread rider demoralizes for free. Round 2+: shaken foes are flat-footed to you and '
                 'take +2 from braggart. Mounted Onslaught from 12th tramples a line of foes.',
           build=[('Race', '[[Half-Orc]] or [[Orc]]. The archetype is written for them; other races are Ask Your GM.'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. Increases to Str. Max ranks in Intimidate and Ride.'),
                  ('Order', '[[Order of the Cockatrice]]: you fight for yourself.'),
                  ('Archetype', '[[Fell Rider]]: no cavalier\'s charge, expert trainer, banner, mighty charge, greater banner or supreme charge.'),
                  ('Mount', '[[Horse]], +2 Str and –2 Dex from brute steed.'),
                  ('Feats', '[[Mounted Combat]], [[Ride-By Attack]], [[Spirited Charge]], [[Power Attack]], [[Weapon Focus]], [[Shatter Defenses]], '
                            '[[Critical Focus]], [[Mounted Onslaught]], [[Staggering Critical]], [[Improved Overrun]].')],
           levels=[(1, 'Weapon Focus (lance); teamwork: Pack Attack; brute steed'), (2, 'Dazzling Display (bonus); braggart'), (3, 'Mounted Combat; Trample (archetype)'),
                   (4, 'Dread rider'), (5, 'Ride-By Attack; fell presence'), (6, 'Power Attack'), (7, 'Spirited Charge'), (8, 'Steal glory'),
                   (9, 'Shatter Defenses; teamwork: Outflank'), (11, 'Critical Focus; deadly rampage'), (12, 'Mounted Onslaught'),
                   (13, 'Staggering Critical'), (14, 'Terror'), (15, 'Iron Will; moment of triumph'),
                   (17, 'Blinding Critical; teamwork: Coordinated Charge'), (18, 'Improved Overrun'), (19, 'Improved Iron Will')],
           items=[('+1 lance', 'charges'), ('[[Belt of Giant Strength]]', 'overrun and damage'), ('[[Barding]] for the brute steed', 'it takes hits'),
                  ('[[Headband of Alluring Charisma]]', 'terror DC'), ('[[Horseshoes of Speed]]', 'reach the next foe')],
           weak=['No cavalier\'s charge or mighty charge: your charge is weaker than a lancer\'s.', 'Fear-immune foes (undead, constructs) ignore half '
                 'your build.', 'The cockatrice\'s edicts are selfish; agree them with the party.'],
           eitr='Power Attack and Improved Overrun are removed (Risky Strike is free; Powerful Maneuvers covers overrun): take Powerful Maneuvers at 18th. '
                'Dazzling Display and Shatter Defenses keep their place.',
           ask=[ask['eitr'], ask['edicts']], classes=R)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Dismounted Knight', rating=4, tags=['melee', 'striker', 'indoors'],
           pitch='For a campaign of dungeons and cities, where a horse can\'t follow. Fight on foot with a greatsword: challenge adds your level '
                 'to every hit, and the order of the flame chains glorious challenges from foe to foe, adding +2 damage per foe while your AC '
                 'drops. Keep the mount for travel and outdoor fights.',
           online='1st (Power Attack and challenge); strong at 2nd (foolhardy rush) and 8th (daunting success).',
           round='Round 1: on a good initiative roll, foolhardy rush moves you up before anyone acts; challenge and attack. Round 2+: full attack. '
                 'When the target drops, issue a glorious challenge to the next foe within 15 ft. and Cleave into it.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. Increases to Str.'),
                  ('Order', '[[Order of the Flame]]: no challenge bonus, but glorious challenges after each kill.'),
                  ('Mount', '[[Horse]] for travel; it waits outside.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Improved Initiative]], [[Cleave]], [[Toughness]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Great Cleave]], [[Staggering Critical]], [[Dazing Assault]].'),
                  ('Teamwork', '[[Paired Opportunists]], [[Outflank]], [[Coordinated Charge]].')],
           levels=[(1, 'Power Attack, Furious Focus (human); teamwork: Paired Opportunists'), (2, 'Foolhardy rush'), (3, 'Weapon Focus (greatsword)'),
                   (5, 'Improved Initiative; banner'), (6, 'Cleave'), (7, 'Toughness'), (8, 'Daunting success'),
                   (9, 'Improved Critical (greatsword); teamwork: Outflank'), (11, 'Critical Focus'), (12, 'Great Cleave; demanding challenge'),
                   (13, 'Staggering Critical'), (15, 'Iron Will; blaze of glory'), (17, 'Blinding Critical; teamwork: Coordinated Charge'),
                   (18, 'Dazing Assault'), (19, 'Improved Iron Will'), (20, 'Perfect Body, Flawless Mind (capstone)')],
           items=[('+1 greatsword, then [[Valiant]]', 'challenge damage'), ('[[Belt of Giant Strength]]', 'damage'), ('Full plate', 'your AC drops with '
                  'each glorious challenge'), ('[[Cloak of Resistance]]', 'saves'), ('[[Amulet of Natural Armor]]', 'AC')],
           weak=['Glorious challenges stack AC penalties fast; stop chaining when you are hurt.', 'No mounted charge bonuses on foot.',
                 'Foolhardy rush needs an 11 or more on the initiative die.'],
           eitr='Power Attack is removed (Risky Strike is free); Furious Focus, Great Cleave and Dazing Assault still name it, so agree that they '
                'work with Risky Strike. Cleave needs only Str 13 and BAB +1.',
           ask=[ask['eitr']], classes=R)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Field Marshal (Strategist)', rating=4, tags=['leader', 'support', 'archetype'],
           pitch='The party\'s drill sergeant. The [[Strategist]] uses tactician more often (twice at 5th, up to five times at 17th), and from '
                 '4th drill instructor spends a challenge and 10 minutes to give four allies one of your teamwork feats before the fight. '
                 'The [[Order of the Lion]] adds AC against your target, lion\'s call gives every ally +1 to hit, and for the king adds your '
                 'Charisma to the party\'s attack and damage once a combat. You fight on foot with sword and board as the anchor they flank around.',
           online='1st (tactician and challenge); strong at 4th (drill instructor), 8th (for the king) and 9th (greater tactician as a swift action).',
           round='Before the fight: drill instructor shares Outflank or Coordinated Defense with four allies. Round 1: challenge and lion\'s call '
                 '(a standard action) if the fight will be long; otherwise tactician and attack. Once a combat, for the king (a swift action) on '
                 'the round everyone can hit. Bodyguard turns your spare attacks of opportunity into AC for the ally next to you.',
           build=[('Race', '[[Human]] (a bonus feat; +1/4 banner bonus as favored class) or [[Half-Elf]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 8, Cha 16. Increases to Str, then Cha.'),
                  ('Order', '[[Order of the Lion]]: you serve a sovereign, so agree who it is (Ask Your GM on edicts).'),
                  ('Archetype', '[[Strategist]]: no expert trainer, greater banner or 18th-level bonus feat.'),
                  ('Mount', '[[Horse]] for travel and open battlefields; the path works on foot.'),
                  ('Feats', '[[Power Attack]], [[Combat Reflexes]], [[Bodyguard]], [[Shield Focus]], [[Weapon Focus]], [[Outflank]], '
                            '[[In Harm\'s Way]], [[Improved Critical]], [[Seize the Moment]], [[Practiced Tactician]], [[Critical Focus]], '
                            '[[Iron Will]], [[Staggering Critical]].'),
                  ('Teamwork', '[[Paired Opportunists]], [[Coordinated Defense]], [[Coordinated Charge]]; [[Outflank]] as a feat.')],
           levels=[(1, 'Power Attack, Combat Reflexes (human); teamwork: Paired Opportunists; tactician 1/day'), (2, 'Lion\'s call'),
                   (3, 'Bodyguard; cavalier\'s charge'), (4, 'Drill instructor; challenge 2/day'), (5, 'Shield Focus; banner; tactician 2/day'),
                   (6, 'Weapon Focus (longsword) (bonus)'), (7, 'Outflank; challenge 3/day'), (8, 'For the king'),
                   (9, 'In Harm\'s Way; teamwork: Coordinated Defense; greater tactician; tactician 3/day'), (10, 'Challenge 4/day'),
                   (11, 'Improved Critical (longsword); mighty charge'), (12, 'Seize the Moment (bonus); demanding challenge'),
                   (13, 'Practiced Tactician; tactician 4/day'), (14, 'Tactical advantage'), (15, 'Critical Focus; shield of the liege'),
                   (16, 'Challenge 6/day'), (17, 'Iron Will; teamwork: Coordinated Charge; master tactician; tactician 5/day'),
                   (18, 'Strategic supremacy'), (19, 'Staggering Critical; challenge 7/day'), (20, 'Supreme charge')],
           items=[('[[Commander\'s Banner]]', 'one more tactician, wider and longer'), ('[[Headband of Alluring Charisma]]', 'for the king and lion\'s call'),
                  ('+1 longsword, heavy shield and full plate', 'you stand in front'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Your damage is ordinary; the party must stand where your teamwork feats work.', 'Drill instructor costs a challenge, so you have '
                 'fewer for yourself.', 'For the king works once per combat; spend it on the round that matters.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Improved Critical and Weapon Focus cover the whole heavy '
                'blades group.',
           ask=[ask['edicts'], ask['eitr']], classes=R)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Beast Knight (Beast Rider)', rating=4, tags=['mounted', 'striker', 'archetype'],
           pitch='A knight on a war beast. The [[Beast Rider]] rides an exotic mount at full druid level; from 7th a Medium rider takes an '
                 'arsinoitherium, Large with a 2d8 gore, powerful charge and trample. The [[Order of the Beast (ACG)]] gives the mount +1 to hit '
                 'your challenge target (rising), turns it into another animal from 8th and into a dragon from 15th, and frightens what you charge.',
           online='1st (Mounted Combat and challenge on a horse); strong at 7th (the arsinoitherium) and 11th (mighty charge).',
           round='Round 1: challenge and charge with Ride-By Attack; the mount\'s gore adds powerful charge damage. Round 2+: charge again, or '
                 'stand and let the mount full attack while you attack once. Trample anything small in the way.',
           build=[('Race', '[[Human]] or [[Half-Orc]] (+1 hit point for the mount as favored class).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. Increases to Str. Max ranks in Ride.'),
                  ('Order', '[[Order of the Beast (ACG)]]: protect nature (its edicts limit when you may kill animals).'),
                  ('Archetype', '[[Beast Rider]]: light and medium armor only; no expert trainer. The mount begins with Endurance.'),
                  ('Mount', '[[Horse]] to 6th, then [[mount:Megafauna (Arsinoitherium)|arsinoitherium]] or [[mount:Dinosaur (Triceratops)|triceratops]] '
                            'at 7th, when its 7th-level advancement makes it Large.'),
                  ('Feats', '[[Mounted Combat]], [[Power Attack]], [[Ride-By Attack]], [[Spirited Charge]], [[Weapon Focus]], [[Trample]], '
                            '[[Shield Focus]], [[Mounted Shield]], [[Mounted Blade]], [[Critical Focus]], [[Iron Will]], [[Staggering Critical]], '
                            '[[Mounted Onslaught]].'),
                  ('Teamwork', '[[Pack Attack]], [[Outflank]], [[Coordinated Charge]].')],
           levels=[(1, 'Mounted Combat, Power Attack (human); teamwork: Pack Attack; mount: horse'), (2, 'Wild empathy'),
                   (3, 'Ride-By Attack; cavalier\'s charge'), (4, 'Challenge 2/day'), (5, 'Spirited Charge; banner'),
                   (6, 'Weapon Focus (lance) (bonus)'), (7, 'Trample; new mount: arsinoitherium'), (8, 'Wild mount shape'),
                   (9, 'Shield Focus; teamwork: Outflank'), (10, 'Challenge 4/day; wild mount shape 2/day'),
                   (11, 'Mounted Shield; mighty charge'), (12, 'Critical Focus (bonus); demanding challenge'), (13, 'Mounted Blade'),
                   (14, 'Greater banner; wild mount shape 3/day'), (15, 'Iron Will; ferocious charge; dragon form for the mount'),
                   (16, 'Challenge 6/day'), (17, 'Mounted Onslaught; teamwork: Coordinated Charge'), (18, 'Staggering Critical (bonus); wild mount shape 4/day'),
                   (19, 'Improved Iron Will'), (20, 'Supreme charge')],
           items=[('+1 lance, then [[Valiant]]', 'challenge damage'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Amulet of Natural Armor]]', 'for the mount'), ('[[Barding]]', 'medium or heavy, for the mount'),
                  ('Mithral breastplate', 'your best armor without heavy armor')],
           weak=['A horse until 7th, and the big mount fits through even fewer doors than a horse.', 'Medium armor only, so your AC trails the '
                 'lance charger\'s.', 'The order\'s edicts make you spare animals and magical beasts you could calm.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Weapon Focus covers the spear group, which holds the lance.',
           ask=[ask['beast'], ask['indoors'], ask['charge'], ask['edicts']], classes=R)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Monster Pike (Disciple of the Pike)', rating=3, tags=['melee', 'control', 'archetype'],
           pitch='A Hidden Order Knight monster hunter on foot. The [[Disciple of the Pike]] trades the mount and banner for a dodge bonus against bigger '
                 'foes, a +4 pike charge with no AC penalty, untrained monster lore and a fighter\'s weapon training with polearms. The '
                 '[[Order of the Seal]] adds a free trip (or bull rush) that doesn\'t provoke every time you full attack your challenge target, '
                 'so a guisarme puts the foe on the ground at reach and your attacks of opportunity hit it as it stands.',
           online='1st (challenge and Power Attack); strong at 3rd (pike charge and Improved Trip), 5th (weapon training) and 7th (Greater Trip).',
           round='Round 1: challenge and charge with the guisarme (+4, no AC penalty). Round 2+: full attack the target; the seal\'s free trip comes '
                 'first, then Greater Trip\'s attack of opportunity as it falls and another when it stands. Against something huge, the dodge '
                 'bonus from bigger they are keeps you standing.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 14, Con 14, Int 13, Wis 12, Cha 10. Increases to Str. Int 13 for Combat Expertise.'),
                  ('Order', '[[Order of the Seal]]: you guard a charge (a place, thing or secret).'),
                  ('Archetype', '[[Disciple of the Pike]]: no mount, cavalier\'s charge, expert trainer, banner, greater banner, mighty charge or '
                                'supreme charge.'),
                  ('Weapon', 'A guisarme (reach, trip).'),
                  ('Feats', '[[Power Attack]], [[Combat Expertise]], [[Improved Trip]], [[Combat Reflexes]], [[Furious Focus]], [[Greater Trip]], '
                            '[[Weapon Focus]], [[Felling Smash]], [[Lunge]], [[Critical Focus]], [[Dazing Assault]], [[Staggering Critical]], '
                            '[[Stand Still]], [[Iron Will]].'),
                  ('Teamwork', '[[Paired Opportunists]], [[Outflank]], [[Coordinated Charge]].')],
           levels=[(1, 'Power Attack, Combat Expertise (human); teamwork: Paired Opportunists; bigger they are'), (2, 'Keeper'),
                   (3, 'Improved Trip; pike charge'), (4, 'Monster hunter; challenge 2/day'), (5, 'Combat Reflexes; weapon training (polearms) +1'),
                   (6, 'Furious Focus (bonus); bigger they are +3'), (7, 'Greater Trip; challenge 3/day'), (8, 'I shall not be moved'),
                   (9, 'Weapon Focus (guisarme); teamwork: Outflank; weapon training +2'), (10, 'Challenge 4/day'),
                   (11, 'Felling Smash; agile charger'), (12, 'Lunge (bonus); demanding challenge; bigger they are +4'),
                   (13, 'Critical Focus; weapon training +3'), (14, 'Monster hunter +7'), (15, 'Dazing Assault; staggering assault'),
                   (16, 'Challenge 6/day'), (17, 'Staggering Critical; teamwork: Coordinated Charge; weapon training +4'),
                   (18, 'Stand Still (bonus)'), (19, 'Iron Will'), (20, 'Deadly charge')],
           items=[('+1 guisarme, then [[Valiant]]', 'challenge damage'), ('[[Belt of Giant Strength]]', 'attack, damage and CMB'),
                  ('Full plate', 'heavy armor is still yours'), ('[[Cloak of Resistance]]', 'saves'), ('[[Amulet of Natural Armor]]', 'AC')],
           weak=['Oozes, swarms, flyers and creatures with many legs or no legs can\'t be tripped, or resist it.', 'No mount and no mighty charge: '
                 'outdoors you are slower than the other cavaliers.', 'A reach weapon can\'t hit adjacent foes; Lunge and a backup weapon help.'],
           eitr='Power Attack, Combat Expertise and Improved Trip are removed (Risky Strike is free; Deft Maneuvers covers trip and needs Dex 13): '
                'take Deft Maneuvers at 1st and keep Int 13 only if you want it. Greater Trip and Felling Smash name removed feats, so agree how '
                'they read. Weapon Focus covers the polearms group. ASK YOUR GM.',
           ask=[ask['regional'], ask['edicts'], ask['eitr']], classes=R)
