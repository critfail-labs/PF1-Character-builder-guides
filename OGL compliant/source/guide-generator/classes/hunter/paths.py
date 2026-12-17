"""Hunter tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Hunter: 3/4 BAB (+1 at 2nd, +4 at 6th, +6 at 8th, +8 at 11th, +9 at 12th, +11 at 15th, +13 at 18th). Feats at odd levels (a human adds
one at 1st); precise companion at 2nd; a bonus teamwork feat at 3rd and every three levels; spell level N at 1st, 4th, 7th, 10th, 13th
and 16th; ability increases at 4th, 8th, 12th, 16th and 20th. Every array costs 25 points before racial modifiers. Class and archetype
facts come from the texts in builder-ref (dumps in /tmp/hun/).

Level lines list feats first ("teamwork:" marks the bonus teamwork feat), then class features in lower case, then new spells known worth
taking. Animal foci are written "focus: bull" (yours / the companion's).
"""

R = [['Hunter', 20]]

INTRO = ('Each path gives the race, ability scores, companion, archetype, feats, spells known and items, then a level table. Use it with the '
         'rated chapters: every name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Level '
         'lines list feats first, then class features, then the spells known worth taking at that level; fill the rest from [[ch:spells]]. '
         'Every summon nature\'s ally is known free and isn\'t listed. The teal EitR line says what changes if your table uses The Elephant in '
         'the Room.')


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Twelve ways to play a hunter, and how to build each one', key='build-paths')
    c.p(INTRO, 'small')
    c.auto('path_index')
    E = f'ask={ask["eitr"]}'

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Pack Flanker', rating=5, tags=['melee', 'default', 'companion'],
           pitch='The class at its best. You and a big cat fight side by side with Outflank and Pack Flanking: whenever the cat is next to you '
                 'and you both threaten a foe, you both flank it, wherever you stand, for +4 to hit each. Paired Opportunists doubles your '
                 'attacks of opportunity, Precise Strike adds 1d6 to every hit of yours and every bite and claw of the cat\'s, and from 7th '
                 'the cat pounces into a full attack every time it charges.',
           online='3rd (Pack Flanking with Outflank); strong at 7th (the cat grows to Large with pounce) and 12th (Seize the Moment).',
           round='Round 1: swift action for bull on yourself (the cat wears bull all day), then charge or close beside the cat; at low level '
                 'cast [[Lead Blades]] first. Round 2+: full attack while the cat full attacks; both of you flank the foe as long as the cat is '
                 'adjacent to you.',
           build=[('Race', '[[Human]]: the bonus feat buys Paired Opportunists at 1st. [[Half-Orc]] for companion hit points.'),
                  ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 13, Wis 14, Cha 9. Int 13 for Combat Expertise; increases to Str, one to Wis.'),
                  ('Companion', '[[Cat, Big (Lion, Tiger)]], or [[Dinosaur (Deinonychus)]] for five attacks on a charge.'),
                  ('Archetype', 'None: hunter tactics and the teamwork feats are the build.'),
                  ('Weapon', 'A greatsword (or any two-handed martial weapon). Not a reach weapon: Paired Opportunists wants you next to the cat.'),
                  ('Feats', '[[Combat Expertise]], [[Paired Opportunists]], [[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Combat Reflexes]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Iron Will]], [[Improved Iron Will]], [[Staggering Critical]]; teamwork: '
                            '[[Outflank]] (2nd), [[Pack Flanking]], [[Precise Strike]], [[Pack Attack]], [[Seize the Moment]], [[Shake It Off]], '
                            '[[Coordinated Charge]].'),
                  ('Spells known', '[[Lead Blades]], [[Magic Fang]], [[Longstrider]], [[Barkskin]], [[Restoration, Lesser|Lesser Restoration]], '
                                   '[[Strong Jaw]], [[Magic Fang, Greater|Greater Magic Fang]], [[Freedom of Movement]], [[Dispel Magic]], '
                                   '[[Stoneskin]], [[Stoneskin, Communal|Communal Stoneskin]].')],
           levels=[(1, 'Combat Expertise, Paired Opportunists (human); companion: big cat; focus: bull / bull; Lead Blades, Magic Fang'),
                   (2, 'precise companion: Outflank (bonus); Longstrider'), (3, 'Power Attack; teamwork: Pack Flanking; hunter tactics; Cure Light Wounds'),
                   (4, 'Barkskin, Lesser Restoration'), (5, 'Furious Focus; woodland stride; Lockjaw'), (6, 'teamwork: Precise Strike; Protection from Energy'),
                   (7, 'Weapon Focus (greatsword); the cat grows to Large with pounce; Strong Jaw, Greater Magic Fang'),
                   (8, 'second animal focus (bull and tiger / bull and bear); Neutralize Poison'), (9, 'Combat Reflexes; teamwork: Pack Attack; Remove Disease'),
                   (10, 'raise animal companion; Freedom of Movement, Dispel Magic'), (11, 'Improved Critical (greatsword); Animal Growth'),
                   (12, 'teamwork: Seize the Moment; Aspect of the Wolf'), (13, 'Critical Focus; Stoneskin, Death Ward'), (14, 'Baleful Polymorph'),
                   (15, 'Iron Will; teamwork: Shake It Off; Cure Critical Wounds'), (16, 'Communal Stoneskin, Greater Dispel Magic'),
                   (17, 'Improved Iron Will; one with the wild'), (18, 'teamwork: Coordinated Charge; Antilife Shell'), (19, 'Staggering Critical'),
                   (20, 'Great Beast capstone (+4 Str, Dex, Con and Wis for the cat)')],
           items=[('+1 greatsword, then +2', 'attack and damage'), ('[[Amulet of Mighty Fists]]', 'the cat\'s natural attacks'),
                  ('mithral breastplate', 'AC'), ('[[Cloak of Resistance]]', 'your bad Will'), ('barding for the cat', 'its AC')],
           weak=['Everything hangs on the cat being next to you: a foe that kills or separates it halves your damage.',
                 'Int 13 costs points that Strength wants; under EitR (Combat Expertise removed) you may not need it.'],
           eitr='Power Attack is removed (Risky Strike is free) and Combat Expertise is gone: agree that Pack Flanking keeps working without it (Ask '
                'Your GM), then spend both feats elsewhere (Toughness, Improved Initiative).', classes=R, ask=[ask['eitr']])

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Bonded Archer', rating=5, tags=['archer', 'companion'],
           pitch='A longbow archer whose companion holds the line. Precise companion gives Precise Shot at 2nd, so you shoot into the melee where '
                 'your companion always is; Coordinated Shot and Enfilading Fire add to every arrow when the companion threatens or flanks your '
                 'target. [[Gravity Bow]] at 1st makes your arrows hit like a larger bow, and the companion wears tiger or bull all day.',
           online='2nd (Precise Shot); strong at 6th (Enfilading Fire) and 9th (Manyshot).',
           round='Round 1: swift action for tiger on yourself, send the companion in, and shoot (or cast [[Gravity Bow]] at low level). Round 2+: '
                 'full attacks with Rapid Shot and Manyshot into the foe your companion threatens.',
           build=[('Race', '[[Human]] (a bonus feat at 1st) or [[Tengu]] (Dex and Wis).'),
                  ('Scores', 'Str 14, Dex 18 (16 + 2), Con 14, Int 10, Wis 15, Cha 8. Increases to Dex, one to Wis at 4th (16).'),
                  ('Companion', '[[Dinosaur (Deinonychus)]] or [[Cat, Big (Lion, Tiger)]] to engage foes; a [[Wolf]] trips them for your arrows.'),
                  ('Archetype', 'None.'),
                  ('Weapon', 'A composite longbow at your Strength.'),
                  ('Feats', '[[Point-Blank Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Weapon Focus]] (longbow), [[Improved Initiative]], [[Manyshot]], '
                            '[[Clustered Shots]], [[Improved Critical]], [[Improved Precise Shot]], [[Iron Will]], [[Critical Focus]]; precise '
                            'companion: [[Precise Shot]]; teamwork: [[Coordinated Shot]], [[Enfilading Fire]], [[Lookout]], [[Outflank]], '
                            '[[Shake It Off]], [[Duck and Cover]].'),
                  ('Spells known', '[[Gravity Bow]], [[Abundant Ammunition]], [[Magic Fang]], [[Barkskin]], [[Hunter\'s Eye]], [[Strong Jaw]], '
                                   '[[Magic Fang, Greater|Greater Magic Fang]], [[Bow Spirit]], [[Freedom of Movement]], [[Stoneskin]].')],
           levels=[(1, 'Point-Blank Shot, Rapid Shot (human); companion: deinonychus; focus: tiger / bull; Gravity Bow, Abundant Ammunition'),
                   (2, 'precise companion: Precise Shot (bonus); Magic Fang'), (3, 'Deadly Aim; teamwork: Coordinated Shot; hunter tactics; Longstrider'),
                   (4, 'Barkskin, Lesser Restoration'), (5, 'Weapon Focus (longbow); Hunter\'s Eye'), (6, 'teamwork: Enfilading Fire; Protection from Energy'),
                   (7, 'Improved Initiative; the deinonychus grows to Medium with pounce; Strong Jaw, Greater Magic Fang'),
                   (8, 'second animal focus (tiger and bear / bull and tiger)'), (9, 'Manyshot; teamwork: Lookout; Neutralize Poison'),
                   (10, 'raise animal companion; Bow Spirit, Freedom of Movement'), (11, 'Clustered Shots; Aspect of the Falcon'),
                   (12, 'teamwork: Outflank; Dispel Magic'), (13, 'Improved Critical (longbow); Stoneskin, Death Ward'), (14, 'Cure Moderate Wounds'),
                   (15, 'Improved Precise Shot; teamwork: Shake It Off'), (16, 'Communal Stoneskin, Greater Dispel Magic'), (17, 'Iron Will'),
                   (18, 'teamwork: Duck and Cover'), (19, 'Critical Focus'), (20, 'Huntmaster capstone (a second companion at 16th level)')],
           items=[('+1 composite longbow, then +2', 'attack and damage'), ('[[Belt of Physical Might]]', 'Dex and Con'),
                  ('[[Amulet of Mighty Fists]]', 'the companion\'s attacks'), ('mithral chain shirt', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Your later teamwork feats are weak: the companion doesn\'t shoot, and you don\'t stand next to it.',
                 'A foe that ignores the companion and comes for you meets a d8 archer in light armor.'],
           eitr='Deadly Aim is removed (Risky Strike covers ranged attacks), and Point-Blank Shot now needs Precise Shot: take Precise Shot from precise '
                'companion at 2nd and Point-Blank Shot after it, and pick a different 1st-level feat.', classes=R)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Wild Hunter (Feral Hunter)', rating=4, tags=['shapechanger', 'summoner'],
           pitch='No companion: you are the beast. Feral focus keeps your animal aspect on yourself with no time limit, wild shape at 4th turns you '
                 'into an animal at your full level, and summon pack adds one more animal of your aspect\'s kind to every summon nature\'s ally '
                 'from 6th. Your teamwork feats go to every animal you summon, so the pack flanks for you.',
           online='4th (wild shape); strong at 6th (summon pack) and 8th (a Large animal form).',
           round='Round 1: wild shape (a standard action) into a big cat or bear, with bull and tiger as your foci from 8th, or summon nature\'s '
                 'ally for an extra wolf. Round 2+: full attacks in animal form; cast with Natural Spell from 5th.',
           build=[('Race', '[[Human]] (two feats at 1st) or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 14, Con 14, Int 10, Wis 14, Cha 10. Increases to Str and Wis.'),
                  ('Archetype', '[[Feral Hunter]]. No companion; the teamwork feat at 3rd is your only one.'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Augment Summoning]], [[Power Attack]], [[Natural Spell]], [[Superior Summoning]], '
                            '[[Furious Focus]], [[Combat Reflexes]], [[Toughness]], [[Iron Will]], [[Quicken Spell]], [[Improved Iron Will]]; teamwork: '
                            '[[Paired Opportunists]].'),
                  ('Spells known', '[[Magic Fang]], [[Entangle]], [[Barkskin]], [[Restoration, Lesser|Lesser Restoration]], [[Magic Fang, Greater|Greater '
                                   'Magic Fang]], [[Strong Jaw]], [[Freedom of Movement]], [[Dispel Magic]], [[Stoneskin]].')],
           levels=[(1, 'Spell Focus (conjuration), Augment Summoning (human); feral focus: bull; Magic Fang, Entangle'),
                   (2, 'precise summoned animal: Outflank (bonus); Longstrider'), (3, 'Power Attack; teamwork: Paired Opportunists; Cure Light Wounds'),
                   (4, 'wild shape; Barkskin, Lesser Restoration'), (5, 'Natural Spell; woodland stride'),
                   (6, 'summon pack; Protection from Energy'), (7, 'Superior Summoning; Greater Magic Fang, Strong Jaw'),
                   (8, 'second animal focus (bull and tiger)'), (9, 'Furious Focus; Remove Disease'), (10, 'Freedom of Movement, Dispel Magic'),
                   (11, 'Combat Reflexes'), (12, 'Aspect of the Wolf'), (13, 'Toughness; Stoneskin, Death Ward'), (15, 'Iron Will'),
                   (16, 'Communal Stoneskin'), (17, 'Quicken Spell; one with the wild'), (19, 'Improved Iron Will'),
                   (20, 'Perfect Body, Flawless Mind capstone')],
           items=[('[[Amulet of Mighty Fists]]', 'your natural attacks in animal form'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('wild armor (Ask Your GM on penalties)', 'AC that works in animal form'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Headband of Inspired Wisdom]]', 'DCs and bonus spells')],
           weak=['Your gear melds into your animal form unless it is slotless or wild.',
                 'Five teamwork feats are gone: summon pack replaces them. Animal forms give only what the beast shape spell lists.'],
           eitr='Power Attack is removed (Risky Strike is free in animal form too): take Toughness or Improved Initiative instead.', classes=R,
           waived=['Natural Spell'])

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Beast Rider', rating=4, tags=['mounted', 'companion'],
           pitch='A Small hunter on a big cat. The cat is Medium from 1st, so it carries you from the start; you charge with a lance for double '
                 'damage (triple with Spirited Charge), and when the cat charges it pounces from 7th. Distracting Charge and Precise Strike '
                 'reward the two of you for hitting the same foe, and Coordinated Charge from 15th lets you both charge on one turn.',
           online='5th (Spirited Charge); strong at 7th (the cat grows to Large with pounce).',
           round='Round 1: swift action for bull on yourself, then a mounted charge with the lance (Ride-By Attack carries you past). Round 2+: '
                 'charge again, or stay and full attack while the cat full attacks.',
           build=[('Race', '[[Halfling]] (Small, Dex) or [[Gnome]] (Small, companion DR/magic).'),
                  ('Scores', 'Str 14 (16 – 2), Dex 16 (14 + 2), Con 14, Int 10, Wis 14, Cha 12 (10 + 2). Increases to Str, one to Wis.'),
                  ('Companion', '[[Cat, Big (Lion, Tiger)]]: a Medium mount at 1st, Large with pounce at 7th.'),
                  ('Archetype', 'None.'),
                  ('Weapon', 'A lance (two-handed, used in one hand while mounted) and a shield.'),
                  ('Feats', '[[Mounted Combat]], [[Ride-By Attack]], [[Spirited Charge]], [[Power Attack]], [[Weapon Focus]] (lance), '
                            '[[Improved Critical]], [[Critical Focus]], [[Iron Will]], [[Improved Iron Will]], [[Staggering Critical]]; teamwork: '
                            '[[Outflank]] (2nd), [[Distracting Charge]], [[Lookout]], [[Precise Strike]], [[Coordinated Defense]], '
                            '[[Coordinated Charge]], [[Shake It Off]].'),
                  ('Spells known', '[[Lead Blades]], [[Magic Fang]], [[Longstrider]], [[Barkskin]], [[Strong Jaw]], [[Magic Fang, Greater|Greater Magic '
                                   'Fang]], [[Freedom of Movement]], [[Animal Growth]], [[Stoneskin]].')],
           levels=[(1, 'Mounted Combat; companion: big cat; focus: bull / bull; Lead Blades, Magic Fang'),
                   (2, 'precise companion: Outflank (bonus); Longstrider'), (3, 'Ride-By Attack; teamwork: Distracting Charge; hunter tactics'),
                   (4, 'Barkskin, Lesser Restoration'), (5, 'Spirited Charge; Cure Light Wounds'), (6, 'teamwork: Lookout; Protection from Energy'),
                   (7, 'Power Attack; the cat grows to Large with pounce; Strong Jaw, Greater Magic Fang'), (8, 'second animal focus (bull and stag)'),
                   (9, 'Weapon Focus (lance); teamwork: Precise Strike'), (10, 'raise animal companion; Freedom of Movement, Animal Growth'),
                   (11, 'Improved Critical (lance)'), (12, 'teamwork: Coordinated Defense; Dispel Magic'), (13, 'Critical Focus; Stoneskin'),
                   (15, 'Iron Will; teamwork: Coordinated Charge'), (16, 'Communal Stoneskin'), (17, 'Improved Iron Will'),
                   (18, 'teamwork: Shake It Off'), (19, 'Staggering Critical'), (20, 'Great Beast capstone')],
           items=[('+1 lance, then +2', 'charge damage'), ('[[Amulet of Mighty Fists]]', 'the cat\'s attacks'),
                  ('barding for the cat', 'its AC'), ('mithral breastplate and a heavy shield', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Mounted charges need open ground; in a dungeon you fight from the saddle without the charge.',
                 'Small size and Str 14 mean low base damage until Spirited Charge.'],
           eitr='Power Attack is removed (Risky Strike is free): take Toughness at 7th.', classes=R)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Wolf Pack Tripper', rating=4, tags=['control', 'melee', 'companion'],
           pitch='You and a wolf put every foe on the ground. The wolf trips on every bite from 1st; Tandem Trip makes both of you roll twice; '
                 'Paired Opportunists and Combat Reflexes punish every foe who stands up. Your guisarme reaches 10 ft. and trips too, and Greater '
                 'Trip at 9th gives you an attack of opportunity on every trip.',
           online='3rd (Tandem Trip on the wolf\'s bites); strong at 9th (Greater Trip and Pack Flanking).',
           round='Round 1: swift action for bull on yourself; the wolf charges and trips. Round 2+: trip with the guisarme in place of an attack; '
                 'foes who stand provoke from both of you.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 13, Wis 14, Cha 9. Int 13 for Combat Expertise and the trip feats.'),
                  ('Companion', '[[Wolf]]: trip on every bite, Large at 7th.'),
                  ('Archetype', 'None.'),
                  ('Weapon', 'A guisarme (reach, trip).'),
                  ('Feats', '[[Combat Expertise]], [[Improved Trip]], [[Power Attack]], [[Combat Reflexes]], [[Furious Focus]], [[Greater Trip]], '
                            '[[Weapon Focus]], [[Iron Will]], [[Improved Critical]], [[Critical Focus]], [[Improved Iron Will]]; teamwork: [[Outflank]] '
                            '(2nd), [[Tandem Trip]], [[Paired Opportunists]], [[Pack Flanking]], [[Coordinated Maneuvers]], [[Shake It Off]], '
                            '[[Seize the Moment]].'),
                  ('Spells known', '[[Lead Blades]], [[Entangle]], [[Barkskin]], [[Bull\'s Strength]], [[Strong Jaw]], [[Magic Fang, Greater|Greater '
                                   'Magic Fang]], [[Freedom of Movement]], [[Stoneskin]].')],
           levels=[(1, 'Combat Expertise, Improved Trip (human); companion: wolf; focus: bull / bull; Lead Blades, Entangle'),
                   (2, 'precise companion: Outflank (bonus); Magic Fang'), (3, 'Power Attack; teamwork: Tandem Trip; hunter tactics'),
                   (4, 'Barkskin, Lesser Restoration'), (5, 'Combat Reflexes; Cure Light Wounds'), (6, 'teamwork: Paired Opportunists; Bull\'s Strength'),
                   (7, 'Furious Focus; the wolf grows to Large; Strong Jaw, Greater Magic Fang'), (8, 'second animal focus (bull and snake)'),
                   (9, 'Greater Trip; teamwork: Pack Flanking'), (10, 'raise animal companion; Freedom of Movement, Dispel Magic'),
                   (11, 'Weapon Focus (guisarme)'), (12, 'teamwork: Coordinated Maneuvers'), (13, 'Iron Will; Stoneskin'),
                   (15, 'Improved Critical (guisarme); teamwork: Shake It Off'), (16, 'Communal Stoneskin'), (17, 'Critical Focus'),
                   (18, 'teamwork: Seize the Moment'), (19, 'Improved Iron Will'), (20, 'Great Beast capstone')],
           items=[('+1 guisarme, then +2', 'attack, damage and trip'), ('[[Amulet of Mighty Fists]]', 'the wolf\'s bite'),
                  ('[[Belt of Physical Might]]', 'Str and Con'), ('mithral breastplate', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Oozes, swarms, fliers and creatures with many legs can\'t be tripped or resist it.',
                 'A reach weapon doesn\'t threaten adjacent squares: carry a backup weapon or armor spikes.'],
           eitr=f'Combat Expertise is removed and Improved Trip and Greater Trip become Deft Maneuvers (Dex 13): you save two feats and need no Int 13, '
                f'but Pack Flanking needs a ruling. Power Attack is removed. Ask Your GM.', classes=R, ask=[ask['eitr']])

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Forester Tactician', rating=4, tags=['melee', 'party support'],
           pitch='No companion: your whole party is your pack. Tactician gives one of your teamwork feats to every ally within 30 ft. for rounds, '
                 'so the fighter and rogue flank with Outflank and punish with Paired Opportunists. Four bonus combat feats, evasion, favored '
                 'terrain and hide in plain sight make you a scout who fights like a fighter.',
           online='3rd (tactician); strong at 9th (Shatter Defenses) and 11th (Improved Critical).',
           round='Round 1: tactician (a standard action) to give the party Outflank or Paired Opportunists; bull on yourself. Round 2+: '
                 'Dazzling Display or full attacks beside the party\'s melee.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 14, Con 14, Int 10, Wis 14, Cha 10. Increases to Str, one to Wis.'),
                  ('Archetype', '[[Forester]]: bonus combat feats at 2nd, 7th, 13th and 19th; favored terrain from 5th.'),
                  ('Weapon', 'A greatsword.'),
                  ('Feats', '[[Combat Reflexes]], [[Improved Initiative]], [[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Dazzling '
                            'Display]], [[Toughness]], [[Shatter Defenses]], [[Improved Critical]], [[Critical Focus]], [[Cornugon Smash]], '
                            '[[Iron Will]], [[Improved Iron Will]], [[Staggering Critical]]; teamwork: [[Paired Opportunists]], [[Outflank]], '
                            '[[Precise Strike]], [[Seize the Moment]], [[Shake It Off]], [[Lookout]].'),
                  ('Spells known', '[[Lead Blades]], [[Longstrider]], [[Barkskin]], [[Bull\'s Strength]], [[Restoration, Lesser|Lesser Restoration]], '
                                   '[[Aspect of the Stag]], [[Freedom of Movement]], [[Aspect of the Wolf]], [[Stoneskin]].')],
           levels=[(1, 'Combat Reflexes, Improved Initiative (human); focus: bull; Lead Blades, Longstrider'),
                   (2, 'Power Attack (bonus)'), (3, 'Furious Focus; teamwork: Paired Opportunists; tactician'),
                   (4, 'evasion; Barkskin, Lesser Restoration'), (5, 'Weapon Focus (greatsword); favored terrain'),
                   (6, 'teamwork: Outflank; Bull\'s Strength'), (7, 'Toughness, Dazzling Display (bonus); camouflage; Aspect of the Stag'),
                   (8, 'second animal focus (bull and bear)'), (9, 'Shatter Defenses; teamwork: Precise Strike'),
                   (10, 'breath of life once a day; Freedom of Movement'), (11, 'Improved Critical (greatsword); improved evasion'),
                   (12, 'teamwork: Seize the Moment; Aspect of the Wolf'), (13, 'Critical Focus, Cornugon Smash (bonus); Stoneskin'),
                   (14, 'hide in plain sight'), (15, 'Iron Will; teamwork: Shake It Off'), (17, 'Improved Iron Will'),
                   (18, 'teamwork: Lookout'), (19, 'Staggering Critical (bonus)'), (20, 'Perfect Body, Flawless Mind capstone')],
           items=[('+1 greatsword, then +2', 'attack and damage'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('mithral breastplate', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Handy Haversack]]', 'scouting gear')],
           weak=['Tactician costs a standard action and lasts only rounds: use it before the party engages.',
                 'Without a companion your damage is a 3/4-BAB fighter\'s.'],
           eitr='Power Attack is removed (Risky Strike is free): take Step Up or Toughness with the 2nd-level bonus feat. Dazzling Display and Shatter '
                'Defenses are unchanged; Cornugon Smash names Power Attack (Ask Your GM).', classes=R, ask=[ask['eitr']])

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Scapegoat Duelist (Colluding Scoundrel)', rating=4, tags=['melee', 'two-weapon', 'companion'],
           pitch='Two short swords and a companion that takes the blame. Scapegoat makes a foe take –2 (–6 at 15th) on attacks against anyone but '
                 'your companion; backstabber adds 2d6 precision damage to every hit of yours on that foe from 8th (3d6 at 15th), and Precise '
                 'Strike adds 1d6 more while you flank. Two-weapon fighting turns all those dice into a lot of damage.',
           online='3rd (Precise Strike); strong at 8th (backstabber) and 9th (Improved Two-Weapon Fighting).',
           round='Round 1: swift action for scapegoat on the biggest foe, naming the companion next to it; close and flank. Round 2+: full '
                 'attacks with both swords, each hit adding backstabber and Precise Strike dice.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 12, Dex 19 (17 + 2), Con 14, Int 10, Wis 14, Cha 10. Increases to Dex.'),
                  ('Companion', '[[Dinosaur (Allosaurus)]] or [[Bear]]: it soaks the attacks scapegoat pushes onto it.'),
                  ('Archetype', '[[Colluding Scoundrel]]: no animal focus, so buy your own belt.'),
                  ('Weapon', 'Two short swords.'),
                  ('Feats', '[[Weapon Finesse]], [[Two-Weapon Fighting]], [[Weapon Focus]], [[Double Slice]], [[Combat Reflexes]], [[Improved '
                            'Two-Weapon Fighting]], [[Improved Critical]], [[Critical Focus]], [[Iron Will]], [[Greater Two-Weapon Fighting]], '
                            '[[Staggering Critical]]; teamwork: [[Outflank]] (2nd), [[Precise Strike]], [[Paired Opportunists]], [[Pack Attack]], '
                            '[[Seize the Moment]], [[Shake It Off]], [[Lookout]].'),
                  ('Spells known', '[[Magic Fang]], [[Longstrider]], [[Barkskin]], [[Cat\'s Grace]], [[Strong Jaw]], [[Magic Fang, Greater|Greater '
                                   'Magic Fang]], [[Freedom of Movement]], [[Stoneskin]].')],
           levels=[(1, 'Weapon Finesse, Two-Weapon Fighting (human); companion: allosaurus; scapegoat; Magic Fang, Longstrider'),
                   (2, 'precise companion: Outflank (bonus); Cure Light Wounds'), (3, 'Weapon Focus (short sword); teamwork: Precise Strike; hunter tactics'),
                   (4, 'Barkskin, Cat\'s Grace'), (5, 'Double Slice'), (6, 'teamwork: Paired Opportunists; Lesser Restoration'),
                   (7, 'Combat Reflexes; Strong Jaw, Greater Magic Fang'), (8, 'backstabber +2d6'),
                   (9, 'Improved Two-Weapon Fighting; teamwork: Pack Attack'), (10, 'raise animal companion; Freedom of Movement, Dispel Magic'),
                   (11, 'Improved Critical (short sword)'), (12, 'teamwork: Seize the Moment'), (13, 'Critical Focus; Stoneskin'),
                   (15, 'Iron Will; teamwork: Shake It Off; backstabber +3d6'), (16, 'Communal Stoneskin'), (17, 'Greater Two-Weapon Fighting'),
                   (18, 'teamwork: Lookout'), (19, 'Staggering Critical'), (20, 'master backstabber')],
           items=[('two +1 short swords, then +2', 'attack and damage'), ('[[Belt of Physical Might]]', 'Dex and Con'),
                  ('[[Amulet of Mighty Fists]]', 'the companion'), ('mithral chain shirt', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Precision damage fails against oozes, elementals and anything immune to critical hits.',
                 'Str 12 means low base damage; the dice do the work, so you need to flank and to keep scapegoat up.'],
           eitr='Weapon Finesse is removed (finesse weapons always use Dex): take Toughness at 1st. Improved Two-Weapon Fighting is removed and Greater '
                'Two-Weapon Fighting gives both extra off-hand attacks from BAB +6.', classes=R)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Sky Hunter', rating=4, tags=['archer', 'mounted', 'flying'],
           pitch='A Small archer on a roc. The roc flies 80 ft. from 1st and carries a Small rider; you shoot from the saddle with Mounted Archery '
                 'while the roc dives on foes, and from 7th it is Large with grab. Coordinated Shot and Enfilading Fire add to your arrows while '
                 'the roc threatens your target.',
           online='1st (a flying mount); strong at 5th (Mounted Archery) and 9th (Manyshot).',
           round='Round 1: swift action for tiger on yourself; the roc flies you into range. Round 2+: full attacks from the saddle (the roc moves '
                 'only 5 ft. so you take no penalty), or the roc attacks while you shoot.',
           build=[('Race', '[[Halfling]] (Small, Dex) or [[Gathlain]] (Small, flies on its own).'),
                  ('Scores', 'Str 12 (14 – 2), Dex 18 (16 + 2), Con 14, Int 10, Wis 15, Cha 10 (8 + 2). Increases to Dex, one to Wis.'),
                  ('Companion', '[[Roc]]: fly 80 ft. from 1st, Large with grab at 7th.'),
                  ('Archetype', 'None.'),
                  ('Weapon', 'A composite longbow at your Strength.'),
                  ('Feats', '[[Point-Blank Shot]], [[Mounted Combat]], [[Mounted Archery]], [[Rapid Shot]], [[Manyshot]], [[Deadly Aim]], '
                            '[[Clustered Shots]], [[Improved Precise Shot]], [[Weapon Focus]] (longbow), [[Iron Will]]; precise companion: [[Precise '
                            'Shot]]; teamwork: [[Coordinated Shot]], [[Enfilading Fire]], [[Lookout]], [[Distracting Charge]], [[Shake It Off]], '
                            '[[Duck and Cover]].'),
                  ('Spells known', '[[Gravity Bow]], [[Abundant Ammunition]], [[Barkskin]], [[Hunter\'s Eye]], [[Strong Jaw]], [[Magic Fang, '
                                   'Greater|Greater Magic Fang]], [[Bow Spirit]], [[Freedom of Movement]], [[Stoneskin]].')],
           levels=[(1, 'Point-Blank Shot; companion: roc; focus: tiger / bull; Gravity Bow, Abundant Ammunition'),
                   (2, 'precise companion: Precise Shot (bonus); Longstrider'), (3, 'Mounted Combat; teamwork: Coordinated Shot; hunter tactics'),
                   (4, 'Barkskin, Hunter\'s Eye'), (5, 'Mounted Archery; Lesser Restoration'), (6, 'teamwork: Enfilading Fire'),
                   (7, 'Rapid Shot; the roc grows to Large with grab; Strong Jaw, Greater Magic Fang'), (8, 'second animal focus (tiger and bear)'),
                   (9, 'Manyshot; teamwork: Lookout'), (10, 'raise animal companion; Bow Spirit, Freedom of Movement'), (11, 'Deadly Aim'),
                   (12, 'teamwork: Distracting Charge; Dispel Magic'), (13, 'Clustered Shots; Stoneskin'),
                   (15, 'Improved Precise Shot; teamwork: Shake It Off'), (16, 'Communal Stoneskin'), (17, 'Weapon Focus (longbow)'),
                   (18, 'teamwork: Duck and Cover'), (19, 'Iron Will'), (20, 'Great Beast capstone')],
           items=[('+1 composite longbow, then +2', 'attack and damage'), ('[[Belt of Physical Might]]', 'Dex and Con'),
                  ('barding for the roc', 'its AC'), ('[[Amulet of Mighty Fists]]', 'the roc\'s talons'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Indoors the roc can\'t fly well, and a Medium party member can\'t ride it until 7th.',
                 'A grounded or killed roc drops you: carry a feather fall item.'],
           eitr='Deadly Aim is removed (Risky Strike is free) and Point-Blank Shot needs Precise Shot: take Precise Shot at 2nd first, then Point-Blank '
                'Shot, and use the 1st-level feat on Mounted Combat.', classes=R)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Celestial Warden (Divine Hunter)', rating=3, tags=['melee', 'companion', 'divine'],
           pitch='A hunter in a god\'s service. At 3rd your companion gains the celestial template (or fiendish, for an evil hunter), with its '
                 'smite and resistances, and you gain a domain\'s powers at your level –2 and its spells added to your spells known. You give up '
                 'the bonus teamwork feats and hunter tactics, but Outflank from precise companion still goes to the companion.',
           online='3rd (domain and the celestial companion); strong at 6th and 9th (domain spells).',
           round='Round 1: swift action for bull on yourself; use your domain power or a buff. Round 2+: full attacks beside the companion, both '
                 'with Outflank.',
           build=[('Race', '[[Human]] or [[Aasimar]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 14, Con 14, Int 10, Wis 14, Cha 10. Increases to Str, one to Wis.'),
                  ('Companion', '[[Cat, Big (Lion, Tiger)]] with the celestial template.'),
                  ('Archetype', f'[[Divine Hunter]]. Your domain comes from your deity\'s list (Ask Your GM #{ask["deity"]}).'),
                  ('Weapon', 'A greatsword.'),
                  ('Feats', '[[Improved Initiative]], [[Toughness]], [[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Combat Reflexes]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Iron Will]], [[Improved Iron Will]], [[Staggering Critical]]; precise '
                            'companion: [[Outflank]].'),
                  ('Spells known', '[[Lead Blades]], [[Magic Fang]], [[Barkskin]], [[Strong Jaw]], [[Magic Fang, Greater|Greater Magic Fang]], '
                                   '[[Freedom of Movement]], [[Stoneskin]], and your domain spells.')],
           levels=[(1, 'Improved Initiative, Toughness (human); companion: big cat; focus: bull / bull; Lead Blades, Magic Fang'),
                   (2, 'precise companion: Outflank (bonus)'), (3, 'Power Attack; domain and domain spell (1st); celestial companion'),
                   (4, 'Barkskin, Lesser Restoration'), (5, 'Furious Focus'), (6, 'domain spell (2nd)'),
                   (7, 'Weapon Focus (greatsword); Strong Jaw, Greater Magic Fang'), (8, 'second animal focus'), (9, 'Combat Reflexes; domain spell (3rd)'),
                   (10, 'raise animal companion; Freedom of Movement'), (11, 'Improved Critical (greatsword)'), (12, 'domain spell (4th)'),
                   (13, 'Critical Focus; Stoneskin'), (15, 'Iron Will; domain spell (5th)'), (17, 'Improved Iron Will'),
                   (18, 'domain spell (6th)'), (19, 'Staggering Critical'), (20, 'Great Beast capstone')],
           items=[('+1 greatsword, then +2', 'attack and damage'), ('[[Amulet of Mighty Fists]]', 'the companion'),
                  ('mithral breastplate', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('barding', 'the companion\'s AC')],
           weak=['Six teamwork feats and hunter tactics are a big price; the domain must be worth it.',
                 'Your domain must be one your deity grants: the 20 core deities\' domains are in the reference files, others are your GM\'s ruling.'],
           eitr='Power Attack is removed (Risky Strike is free): take Toughness or Lookout instead.', classes=R, ask=[ask['deity']])

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Beast Caller', rating=3, tags=['summoner', 'companion'],
           pitch='A hunter who fields a small army. Every summon nature\'s ally is known free, so your spells known go to buffs while your slots '
                 'summon; Augment Summoning makes each summon tougher and Superior Summoning adds one more. Your companion fights beside them, '
                 'and if it falls, your summons last a minute a level.',
           online='1st (Augment Summoning); strong at 7th (summon nature\'s ally III brings 1d3 wolves, plus one).',
           round='Round 1: summon nature\'s ally (a 1-round casting) while the companion closes. Round 2+: more summons, [[Entangle]] or '
                 '[[Sleet Storm]] for control, or buffs on the companion.',
           build=[('Race', '[[Human]] or [[Tengu]].'),
                  ('Scores', 'Str 14, Dex 14, Con 14, Int 10, Wis 18 (16 + 2), Cha 10. Increases to Wis.'),
                  ('Companion', '[[Dinosaur (Deinonychus)]] or [[Cat, Big (Lion, Tiger)]].'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Augment Summoning]], [[Superior Summoning]], [[Improved Initiative]], [[Toughness]], '
                            '[[Iron Will]], [[Quicken Spell]], [[Combat Casting]], [[Improved Iron Will]], [[Extend Spell]], [[Combat Reflexes]]; teamwork: [[Outflank]] '
                            '(2nd), [[Paired Opportunists]], [[Shake It Off]], [[Lookout]], [[Coordinated Defense]], [[Duck and Cover]], [[Swap Places]].'),
                  ('Spells known', '[[Entangle]], [[Magic Fang]], [[Barkskin]], [[Restoration, Lesser|Lesser Restoration]], [[Sleet Storm]], '
                                   '[[Magic Fang, Greater|Greater Magic Fang]], [[Freedom of Movement]], [[Dispel Magic]], [[Stoneskin]], '
                                   '[[Wall of Stone]].')],
           levels=[(1, 'Spell Focus (conjuration), Augment Summoning (human); companion: deinonychus; focus: tiger / bull; Entangle, Magic Fang'),
                   (2, 'precise companion: Outflank (bonus); Cure Light Wounds'), (3, 'Superior Summoning; teamwork: Paired Opportunists; hunter tactics'),
                   (4, 'Barkskin, Lesser Restoration'), (5, 'Improved Initiative; Spike Growth'), (6, 'teamwork: Shake It Off'),
                   (7, 'Toughness; Sleet Storm, Greater Magic Fang'), (8, 'second animal focus'), (9, 'Iron Will; teamwork: Lookout'),
                   (10, 'raise animal companion; Freedom of Movement, Dispel Magic'), (11, 'Quicken Spell'), (12, 'teamwork: Coordinated Defense'),
                   (13, 'Combat Casting; Stoneskin, Wall of Thorns'), (15, 'Improved Iron Will; teamwork: Duck and Cover'),
                   (16, 'Wall of Stone, Greater Dispel Magic'), (17, 'Extend Spell'), (18, 'teamwork: Swap Places'), (19, 'Combat Reflexes'),
                   (20, 'Deep Magics capstone')],
           items=[('[[Headband of Inspired Wisdom]]', 'bonus spells and DCs'), ('[[Cloak of Resistance]]', 'saves'),
                  ('breastplate', 'AC'), ('[[Amulet of Mighty Fists]]', 'the companion'), ('wand of [[Cure Light Wounds]]', 'healing')],
           weak=['Summoning takes a full round, and summoned creatures are weak against foes of your level.',
                 'Few of your feats help your own attacks: you are a support character.'],
           eitr='No change for the feats this path takes.', classes=R)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Trap Warden (Patient Ambusher)', rating=3, tags=['archer', 'control', 'traps'],
           pitch='An archer who fights from ground you prepared. In place of the teamwork feats you learn ranger traps: a snare at 3rd and a new '
                 'trap every three levels, used half your level + Wis times a day. A sleet or smoke trap shuts down a corridor, and from 10th '
                 'launch trap fires a magic trap on an arrow, so you can drop a sleet storm on a foe 60 ft. away. Your companion holds foes '
                 'inside the area.',
           online='3rd (snare trap); strong at 6th (sleet or smoke trap) and 10th (launch trap).',
           round='Before the fight: set traps on the approach (each takes a full-round action). Round 1: swift action for tiger on yourself; '
                 'shoot, or from 10th launch a trap at the foes. Round 2+: full attacks while the companion keeps foes in the trapped squares.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 14, Dex 18 (16 + 2), Con 14, Int 10, Wis 15, Cha 8. Increases to Dex and Wis (trap uses and DCs).'),
                  ('Companion', '[[Wolf]]: trips foes so they stay in your traps.'),
                  ('Archetype', '[[Patient Ambusher]]: trapfinding, ranger traps in place of the teamwork feats. Keeps the companion and animal focus.'),
                  ('Weapon', 'A composite longbow at your Strength.'),
                  ('Traps', '[[trap:Snare Trap (Ex or Su)|Snare Trap]] (3rd), [[trap:Sleet Trap (Su)|Sleet Trap]], [[trap:Smoke Trap (Ex or Su)|Smoke Trap]], [[trap:Toxic Fumes Trap* (Ex or Su)|Toxic Fumes Trap]], [[trap:Summoned Ally Trap (Su)|Summoned Ally Trap]] (8th or later), '
                            '[[trap:Firework Trap* (Ex or Su)|Firework Trap]], [[trap:Tar Trap (Ex or Su)|Tar Trap]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Weapon Focus]] (longbow), [[Improved Initiative]], '
                            '[[Manyshot]], [[Clustered Shots]], [[Improved Critical]], [[Improved Precise Shot]], [[Iron Will]], [[Critical Focus]]; '
                            'precise companion: [[Precise Shot]].'),
                  ('Spells known', '[[Gravity Bow]], [[Abundant Ammunition]], [[Magic Fang]], [[Barkskin]], [[Hunter\'s Eye]], [[Strong Jaw]], '
                                   '[[Magic Fang, Greater|Greater Magic Fang]], [[Freedom of Movement]], [[Bow Spirit]], [[Stoneskin]], [[Spike Stones]].')],
           levels=[(1, 'Point-Blank Shot, Rapid Shot (human); companion: wolf; focus: tiger / bull; trapfinding; Gravity Bow, Abundant Ammunition'),
                   (2, 'precise companion: Precise Shot (bonus); Magic Fang'), (3, 'Deadly Aim; snare trap and sleet trap (T)'),
                   (4, 'Barkskin, Hunter\'s Eye'), (5, 'Weapon Focus (longbow); woodland stride'), (6, 'smoke trap (T); Lesser Restoration'),
                   (7, 'Improved Initiative; the wolf grows to Large; Strong Jaw, Greater Magic Fang'), (8, 'second animal focus (tiger and bear)'),
                   (9, 'Manyshot; toxic fumes trap (T)'), (10, 'launch trap; Freedom of Movement, Bow Spirit'), (11, 'Clustered Shots'),
                   (12, 'summoned ally trap (T); Dispel Magic'), (13, 'Improved Critical (longbow); Stoneskin'), (14, 'Spike Stones'), (15, 'Improved Precise Shot; firework trap (T)'),
                   (16, 'Communal Stoneskin'), (17, 'Iron Will'), (18, 'tar trap (T)'), (19, 'Critical Focus'), (20, 'Great Beast capstone')],
           items=[('+1 composite longbow, then +2', 'attack and damage'), ('[[Headband of Inspired Wisdom]]', 'trap uses and DCs'),
                  ('[[Belt of Physical Might]]', 'Dex and Con'), ('mithral chain shirt', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Traps take a full-round action each to set: they shine on defence and ambush, less when foes find you first.',
                 'No teamwork feats: your companion fights on its own numbers.'],
           eitr='Deadly Aim is removed (Risky Strike covers ranged attacks), and Point-Blank Shot needs Precise Shot: take Precise Shot from precise '
                'companion at 2nd, then Point-Blank Shot, and use the human feat on Improved Initiative.', classes=R)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Urban Captor (Urban Hunter)', rating=3, tags=['control', 'melee', 'city'],
           pitch='A city hunter who brings foes in alive. Your companion passes for a tame animal, and you both take no penalty for nonlethal '
                 'damage. At 6th and every three levels, you and the companion both gain a combat maneuver feat from the captor list, without '
                 'its prerequisites, and at 12th the greater versions open. With a guisarme you trip at reach while an axe beak pins foes down.',
           online='6th (Improved Trip for both of you); strong at 12th (Greater Trip for both).',
           round='Round 1: swift action for bull on yourself; the axe beak closes. Round 2+: trip with the guisarme; foes who stand provoke from you '
                 'both.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 14, Con 14, Int 10, Wis 14, Cha 10. Increases to Str, one to Wis.'),
                  ('Companion', 'An axe beak (Large at 4th, bite with 1-1/2 times its Strength) or a dog: the urban list only.'),
                  ('Archetype', f'[[Urban Hunter]]: captor bonus feats in place of hunter tactics and the teamwork feats (Ask Your GM #{ask["regional"]}).'),
                  ('Weapon', 'A guisarme (reach, trip).'),
                  ('Feats', '[[Combat Reflexes]], [[Improved Initiative]], [[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Iron Will]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Improved Iron Will]], [[Toughness]], [[Staggering Critical]]; captor: '
                            '[[Improved Trip]], [[Improved Dirty Trick]], [[Greater Trip]], [[Combat Patrol]], [[Greater Dirty Trick]]; precise '
                            'companion: [[Outflank]].'),
                  ('Spells known', '[[Lead Blades]], [[Longstrider]], [[Barkskin]], [[Bull\'s Strength]], [[Strong Jaw]], [[Magic Fang, Greater|Greater '
                                   'Magic Fang]], [[Freedom of Movement]], [[Stoneskin]], [[Baleful Polymorph]].')],
           levels=[(1, 'Combat Reflexes, Improved Initiative (human); companion: axe beak; focus: bull / bull; Lead Blades, Longstrider'),
                   (2, 'precise companion: Outflank (bonus); Magic Fang'), (3, 'Power Attack; captor (no nonlethal penalty)'),
                   (4, 'the axe beak grows to Large; Barkskin, Bull\'s Strength'), (5, 'Furious Focus; animal insight'),
                   (6, 'Improved Trip (bonus); Lesser Restoration'), (7, 'Weapon Focus (guisarme); Strong Jaw, Greater Magic Fang'),
                   (8, 'second animal focus (bull and snake)'), (9, 'Iron Will; Improved Dirty Trick (bonus)'),
                   (10, 'raise animal companion; Freedom of Movement, Dispel Magic'), (11, 'Improved Critical (guisarme)'),
                   (12, 'Greater Trip (bonus)'), (13, 'Critical Focus; Stoneskin'), (14, 'Baleful Polymorph'), (15, 'Improved Iron Will; Combat Patrol (bonus)'),
                   (16, 'Communal Stoneskin'), (17, 'Toughness; frightful ferocity'), (18, 'Greater Dirty Trick (bonus)'),
                   (19, 'Staggering Critical'), (20, 'Great Beast capstone')],
           items=[('+1 guisarme, then +2', 'attack, damage and trip'), ('[[Amulet of Mighty Fists]]', 'the companion\'s bite'),
                  ('[[Belt of Physical Might]]', 'Str and Con'), ('mithral breastplate', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['The urban list has no pouncers; the companion is a weaker fighter than a big cat.',
                 'A reach weapon doesn\'t threaten adjacent squares: carry a backup weapon.'],
           eitr='Power Attack is removed (Risky Strike is free), Improved Trip and Greater Trip become Deft Maneuvers, and Improved Dirty Trick and '
                'Greater Dirty Trick are folded into the maneuver feats: agree which feats captor grants under EitR (Ask Your GM).', classes=R,
           ask=[ask['eitr']])
