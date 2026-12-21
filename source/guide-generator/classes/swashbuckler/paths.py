"""Swashbuckler tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Swashbuckler BAB equals swashbuckler level. Feats at odd levels (a human adds one at 1st) and a bonus combat feat at 4th, 8th, 12th, 16th
and 20th, marked (B); swashbuckler levels count as fighter levels for combat feat prerequisites, so fighter-level feats (Weapon
Specialization and the rest) sit on (B) levels. Deeds come at 1st, 3rd, 7th, 11th, 15th and 19th. Archetype facts are from each
archetype's text in builder-ref (text/archetypes.json); prestige facts from the Duelist class text. Point buys are 25 points and are
checked by the build.
"""

SW = [['Swashbuckler', 20]]
DEEDS1 = 'opportune parry and riposte, derring-do, dodging panache'
DEEDS3 = 'precise strike, menacing swordplay, swashbuckler initiative, kip-up; nimble +1'


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fifteen ways to play a swashbuckler, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, weapon, feats and items, then a level table. Use it with the rated chapters: every '
        'name links to its rating. Paths assume 25-point buy (the project standard) and official rules. (B) marks a swashbuckler bonus combat feat. '
        'The teal EitR line says what changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Rapier Duelist', rating=5, tags=['melee', 'damage', 'default'],
           pitch='The class as written, and the strongest simple build: a rapier, Dex to damage at 1st, precise strike on every hit, and opportune '
                 'parry and riposte to turn the enemy\'s best swing into your free attack.',
           online='1st ([[Fencing Grace]]); strong at 3rd (precise strike), 5th (weapon training and Improved Critical) and 11th (evasive).',
           round='Round 1: swashbuckler initiative usually puts you first. Close and attack, or take a 5-ft. step and full attack if the foe came '
                 'to you. Round 2+: full attack with precise strike on every hit. Keep 1 panache for precise strike; spend the rest on opportune '
                 'parry and riposte against big hits, and on a doubled precise strike when a foe is nearly down. Crits (15–20 with a rapier '
                 'from 5th) and kills refill you.',
           build=[('Race', '[[Human]]: a bonus feat (Weapon Focus and Fencing Grace at 1st) and +1/4 panache as a favored class bonus.'),
                  ('Scores', 'Str 10, Dex 19 (17 + 2), Con 14, Int 10, Wis 12, Cha 14. Every increase to Dex; a headband for Cha.'),
                  ('Archetype', 'None. Every core deed matters here.'),
                  ('Weapon', '[[Rapier]] and a [[Buckler]] (the buckler stays legal for precise strike; see [[ch:feats]] for Fencing Grace).'),
                  ('Feats', '[[Weapon Focus]], [[Fencing Grace]], [[Combat Reflexes]], [[Weapon Specialization]], [[Dodge]], [[Extra Panache]], '
                            '[[Greater Weapon Focus]], [[Critical Focus]], [[Iron Will]], [[Greater Weapon Specialization]], '
                            '[[Staggering Critical]], [[Blinding Critical]], [[Critical Mastery]].'),
                  ('Skills', 'Acrobatics, Perception, Sense Motive, Bluff or Diplomacy.')],
           levels=[(1, 'Weapon Focus (rapier), Fencing Grace; ' + DEEDS1), (2, 'charmed life 3/day'), (3, 'Combat Reflexes; ' + DEEDS3),
                   (4, 'Weapon Specialization (rapier) (B)'), (5, 'Dodge; weapon training +1 (rapier threatens 15–20)'),
                   (7, 'Extra Panache; targeted strike, superior feint, swashbuckler\'s grace'), (8, 'Greater Weapon Focus (rapier) (B)'),
                   (9, 'Critical Focus'), (11, 'Iron Will; evasive, bleeding wound, subtle blade'),
                   (12, 'Greater Weapon Specialization (rapier) (B)'), (13, 'Staggering Critical'),
                   (15, 'Extra Panache; perfect thrust, dizzying defense, swashbuckler\'s edge'), (16, 'Blinding Critical (B)'),
                   (17, 'Improved Iron Will'), (19, 'Toughness; deadly stab, stunning stab, cheat death'),
                   (20, 'Critical Mastery (B); weapon mastery')],
           items=[('[[Belt of Incredible Dexterity]]', 'attack, damage, AC'), ('[[Headband of Alluring Charisma]]', 'panache'),
                  ('[[Plume of Panache]]', 'a free point a day'), ('[[Cloak of Resistance]]', 'weak saves')],
           weak=['Oozes, elementals and incorporeal creatures such as ghosts ignore precise strike. Carry [[Structural Strike]] or take the Hilt Hammer '
                 'renowned deed if your campaign is full of them.',
                 'Fortitude and Will are low. Charmed life helps; buy a cloak early and take Iron Will.'],
           eitr='Weapon Finesse is gone, but Fencing Grace still works (swashbuckler finesse counts as Weapon Finesse). Weapon Focus and '
                'Specialization cover all light blades, so a backup dagger shares them. Dodge includes Mobility.',
           classes=SW)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Inspired Blade', rating=5, tags=['melee', 'damage', 'Int'],
           pitch='A rapier scholar: panache from Cha and Int together, Weapon Focus free, and rapier training that adds more damage than normal '
                 'weapon training. The deepest panache pool in the class.',
           online='1st (five panache and Fencing Grace); strong at 5th (rapier training +1/+2) and 11th (inspired strike).',
           round='As the Rapier Duelist, with more points to spend: parry freely and double precise strike more often. From 11th, inspired '
                 'strike adds Int to one attack, and 1 more panache turns the hit into a critical threat (no panache back on that crit).',
           build=[('Race', '[[Elf]] (+2 Dex, +2 Int). Favored class: +1/4 panache.'),
                  ('Scores', 'Str 8, Dex 19 (17 + 2), Con 12 (14 – 2), Int 16 (14 + 2), Wis 9, Cha 14. Panache 5 at 1st. Increases to Dex, '
                             'then Int.'),
                  ('Archetype', '[[Inspired Blade]]: panache only from rapier crits (no kills), Weapon Focus (rapier) free, rapier training, '
                                'inspired strike in place of bleeding wound, and rapier weapon mastery (14–20, auto-confirmed) at 20th.'),
                  ('Weapon', '[[Rapier]] only. Your class features don\'t work with anything else.'),
                  ('Feats', '[[Fencing Grace]], [[Dodge]], [[Weapon Specialization]], [[Combat Reflexes]], [[Extra Panache]], '
                            '[[Greater Weapon Focus]], [[Critical Focus]], [[Iron Will]], [[Greater Weapon Specialization]], '
                            '[[Staggering Critical]], [[Blinding Critical]], [[Critical Mastery]].')],
           levels=[(1, 'Fencing Grace; Weapon Focus (archetype); ' + DEEDS1), (3, 'Dodge; ' + DEEDS3),
                   (4, 'Weapon Specialization (rapier) (B)'), (5, 'Combat Reflexes; rapier training +1/+2'), (7, 'Extra Panache'),
                   (8, 'Greater Weapon Focus (rapier) (B)'), (9, 'Critical Focus'), (11, 'Iron Will; inspired strike, evasive, subtle blade'),
                   (12, 'Greater Weapon Specialization (rapier) (B)'), (13, 'Extra Panache'), (15, 'Staggering Critical'),
                   (16, 'Blinding Critical (B)'), (17, 'Improved Iron Will'), (19, 'Toughness'), (20, 'Critical Mastery (B); rapier weapon mastery')],
           items=[('[[Swashbuckler\'s Rapier]]', 'a cheap +1 rapier'), ('[[Belt of Incredible Dexterity]]', 'attack and damage'),
                  ('[[Headband of Mental Prowess]]', 'Int and Cha together'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No panache from kills: a run of bad luck on crits drains you. Extra Panache matters more here.',
                 'Elf Con penalty and low Wis. Buy hit points (Toughness, Con belt) and a cloak.'],
           eitr='Fencing Grace\'s Weapon Finesse prerequisite: inspired finesse counts as Weapon Finesse with the rapier, so it still works. '
                'Weapon Focus (rapier) becomes Weapon Focus (light blades).',
           granted=['Weapon Focus'], classes=SW)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Whirling Dervish', rating=4, tags=['melee', 'mobile', 'scimitar'],
           pitch='A scimitar dancer: the scimitar counts as a piercing blade for everything, Dex to damage comes free at 4th, and whirlwind dance '
                 'at 7th moves through a crowd striking each foe once at full attack bonus.',
           online='4th (dervish dance: Dex to damage); strong at 7th (whirlwind dance) and 11th (dance of dawn blinds).',
           round='Round 1: close and attack. Round 2+: full attack a single foe, or against a group spend 1 panache on whirlwind dance: move up to '
                 'your speed and attack a different creature with each of your attacks, all at your highest bonus (the movement provokes, so '
                 'parries and nimble matter). From 11th, 1 panache on a hit blinds the target for a round (Fort negates).',
           build=[('Race', '[[Ifrit]] (+2 Dex, +2 Cha) or [[Human]].'),
                  ('Scores', 'Str 10, Dex 19 (17 + 2), Con 14, Int 10, Wis 10 (12 – 2), Cha 16 (14 + 2). Increases to Dex.'),
                  ('Archetype', '[[Whirling Dervish]]: no panache from killing blows unless the foe is an evil outsider or undead, or the damage '
                                'was nonlethal (a surrender gives 1). Nothing in the off hand, so no buckler.'),
                  ('Weapon', '[[Scimitar]] (18–20; 15–20 with weapon training\'s Improved Critical).'),
                  ('Feats', '[[Weapon Focus]], [[Dodge]], [[Weapon Specialization]], [[Combat Reflexes]], [[Extra Panache]], '
                            '[[Greater Weapon Focus]], [[Critical Focus]], [[Iron Will]], [[Greater Weapon Specialization]], [[Staggering Critical]], '
                            '[[Wind Stance]], [[Blinding Critical]], [[Critical Mastery]].')],
           levels=[(1, 'Weapon Focus (scimitar); ' + DEEDS1), (3, 'Dodge; ' + DEEDS3),
                   (4, 'Weapon Specialization (scimitar) (B); dervish dance (archetype): Dex to damage'),
                   (5, 'Combat Reflexes; weapon training +1'), (7, 'Extra Panache; whirlwind dance, swashbuckler\'s grace'),
                   (8, 'Greater Weapon Focus (scimitar) (B)'), (9, 'Critical Focus'), (11, 'Iron Will; dance of dawn, evasive'),
                   (12, 'Greater Weapon Specialization (scimitar) (B)'), (13, 'Staggering Critical'), (15, 'Wind Stance'),
                   (16, 'Blinding Critical (B)'), (17, 'Improved Iron Will'), (19, 'Extra Panache; dance of mercy'),
                   (20, 'Critical Mastery (B)')],
           items=[('[[Belt of Incredible Dexterity]]', 'attack and damage'), ('[[Mithral]] chain shirt', 'AC'),
                  ('[[Boots of Speed]]', 'one more attack in a whirlwind dance'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Panache comes back mostly from crits: killing blows count only against evil outsiders, undead or with nonlethal damage.',
                 'Whirlwind dance provokes as you move. Use it when the foes are already engaged by your allies.'],
           eitr='Weapon Focus covers the heavy blades group (scimitar, longsword, falchion). Dervish dance is a class ability, so EitR doesn\'t touch it.',
           ask=[ask['races']], classes=SW)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Masked Avenger', rating=4, tags=['reach', 'whip', 'control'],
           pitch='A masked hero with a whip: the whip counts for every swashbuckler feature, Whip Mastery makes it lethal, and Improved Whip '
                 'Mastery lets you threaten the area around you. Avenger\'s target adds more bonuses on your studied foe.',
           online='3rd ([[Whip Mastery]]); strong at 5th (Improved Whip Mastery, avenger\'s target) and 10th (study as a swift action).',
           round='Before the fight: put on your disguise (+4 Disguise in your avenger identity). Round 1: study the main threat as a move action '
                 '(swift from 10th) and lash it from 15 ft. Round 2+: full attacks with precise strike from reach; foes closing on you or the '
                 'casters provoke. Spend charmed life on AC (greater charmed life) as well as saves.',
           build=[('Race', '[[Human]]. Good alignment only.'),
                  ('Scores', 'Str 10, Dex 19 (17 + 2), Con 14, Int 10, Wis 12, Cha 14.'),
                  ('Archetype', '[[Mysterious Avenger]]: whip proficiency, secret identity in place of nimble, greater charmed life (three more '
                                'uses, and Cha to AC) in place of the 4th-level bonus feat, avenger\'s target in place of weapon training (so no '
                                'free Improved Critical). Loses buckler proficiency.'),
                  ('Weapon', '[[Whip]] (reach 15 ft.); [[Slashing Grace]] for Dex to damage.'),
                  ('Feats', '[[Weapon Focus]], [[Slashing Grace]], [[Whip Mastery]], [[Improved Whip Mastery]], [[Combat Reflexes]], '
                            '[[Weapon Specialization]], [[Improved Critical]], [[Critical Focus]], [[Greater Weapon Focus]], [[Iron Will]], '
                            '[[Greater Whip Mastery]], [[Greater Weapon Specialization]], [[Staggering Critical]].')],
           levels=[(1, 'Weapon Focus (whip), Slashing Grace (whip); ' + DEEDS1), (3, 'Whip Mastery; secret identity, precise strike'),
                   (4, 'greater charmed life (archetype, no bonus feat)'), (5, 'Improved Whip Mastery; avenger\'s target +1'),
                   (7, 'Combat Reflexes'), (8, 'Weapon Specialization (whip) (B)'), (9, 'Improved Critical (whip)'),
                   (11, 'Critical Focus; evasive'), (12, 'Greater Weapon Focus (whip) (B)'), (13, 'Iron Will'), (15, 'Greater Whip Mastery'),
                   (16, 'Greater Weapon Specialization (whip) (B)'), (17, 'Staggering Critical'), (19, 'Improved Iron Will'),
                   (20, 'Blinding Critical (B)')],
           items=[('[[Belt of Incredible Dexterity]]', 'attack and damage'), ('[[Ring of Protection]]', 'no nimble, so AC from items'),
                  ('[[Amulet of Natural Armor]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No nimble and no buckler: your AC trails other swashbucklers by up to 5. Greater charmed life and items close the gap.',
                 'A whip\'s 1d3 is the smallest die in the tome; precise strike and Dex carry the damage.'],
           eitr='Exotic Weapon Proficiency is gone, but the archetype grants the whip anyway. Weapon Focus covers the whip\'s group. '
                'Slashing Grace keeps its Weapon Finesse prerequisite through avenger finesse.',
           classes=SW)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Flying Blade', rating=4, tags=['ranged', 'thrown', 'dagger'],
           pitch='Daggers in a bandolier and precise strike out to 60 feet. A thrower who still parries in melee with the same blades.',
           online='3rd (precise throw: precise strike within 60 ft.); strong at 5th (flying blade training) and 6th (subtle throw for a whole round).',
           round='Round 1: swashbuckler initiative, then throw. Round 2+: full attack with thrown daggers ([[Quick Draw]] draws each one free, '
                 '[[Rapid Shot]] adds one), each with precise strike. Spend 1 panache on subtle throw when a foe is adjacent (a whole round of '
                 'throws without provoking from 6th), and disrupting counter (an attack of opportunity; a hit gives –4 on its attacks) when one '
                 'swings at you.',
           build=[('Race', '[[Halfling]]: +2 Dex and Cha, Small (+1 attack). Favored class: +1/4 charmed life.'),
                  ('Scores', 'Str 8 (10 – 2), Dex 19 (17 + 2), Con 14, Int 10, Wis 12, Cha 16 (14 + 2).'),
                  ('Archetype', '[[Flying Blade]]: panache only from dagger or starknife crits and kills; subtle throw, disrupting counter, '
                                'precise throw, targeted and perfect throw, flying blade training in place of weapon training. Keeps opportune '
                                'parry and riposte.'),
                  ('Weapon', 'A dozen [[Dagger|daggers]] (or [[Starknife|starknives]], x3 critical); a [[Blinkback Belt]] returns them.'),
                  ('Feats', '[[Quick Draw]], [[Point-Blank Shot]], [[Rapid Shot]], [[Precise Shot]], [[Weapon Focus]], [[Weapon Specialization]], '
                            '[[Critical Focus]], [[Snap Shot]], [[Greater Weapon Focus]], [[Improved Snap Shot]], [[Clustered Shots]], '
                            '[[Greater Weapon Specialization]], [[Improved Precise Shot]], [[Staggering Critical]], [[Blinding Critical]].')],
           levels=[(1, 'Quick Draw; subtle throw, derring-do, opportune parry and riposte'), (3, 'Point-Blank Shot; precise throw, disrupting counter'),
                   (4, 'Rapid Shot (B)'), (5, 'Precise Shot; flying blade training +1'), (7, 'Weapon Focus (dagger); targeted throw'),
                   (8, 'Weapon Specialization (dagger) (B)'), (9, 'Critical Focus'), (11, 'Snap Shot; bleeding wound (thrown), evasive'),
                   (12, 'Greater Weapon Focus (dagger) (B)'), (13, 'Improved Snap Shot'), (15, 'Clustered Shots; perfect throw'),
                   (16, 'Greater Weapon Specialization (dagger) (B)'), (17, 'Improved Precise Shot'), (19, 'Staggering Critical'),
                   (20, 'Blinding Critical (B); flying blade mastery')],
           items=[('[[Blinkback Belt]]', 'daggers come back'), ('[[Belt of Incredible Dexterity]]', 'attack'),
                  ('[[Agile]] daggers', 'Dex to damage in melee; thrown is a GM call'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No Dex to damage when throwing: the Grace feats are melee only. Precise strike and flying blade training carry the damage.',
                 'You need many magic daggers, or a blinkback belt. Price it in.'],
           eitr='Take Precise Shot first: Point-Blank Shot needs it. Weapon Focus covers all light blades (dagger and starknife together).',
           ask=[ask['thrown']], classes=SW)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Rooftop Courser', rating=3, tags=['mobile', 'skirmish', 'tengu'],
           pitch='A tengu who runs on walls: Dodge free at 1st, Spring Attack free at 4th, +10 ft. speed while you hold panache, and a nimble '
                 'bonus that grows when you move. Hit and leave; never stand still.',
           online='4th (Spring Attack); strong at 7th (impossible leap, Wind Stance) and 11th (swift strikes hits two foes).',
           round='Every round: Spring Attack in, strike with precise strike, move away; nimble toes adds 1 AC when you moved 20 ft. From 11th, '
                 '1 panache lets one Spring Attack roll hit two foes. Wall run (1 panache) gets you to archers on rooftops.',
           build=[('Race', '[[Tengu]] only (+2 Dex, +2 Wis).'),
                  ('Scores', 'Str 10, Dex 19 (17 + 2), Con 12 (14 – 2), Int 10, Wis 14 (12 + 2), Cha 14.'),
                  ('Archetype', '[[Courser]]: loses opportune parry and riposte and the 4th-level bonus feat, menacing swordplay, superior feint '
                                'and bleeding wound for movement deeds.'),
                  ('Weapon', '[[Rapier]] with [[Fencing Grace]].'),
                  ('Feats', '[[Weapon Focus]], [[Fencing Grace]], [[Combat Reflexes]], [[Wind Stance]], [[Weapon Specialization]], '
                            '[[Critical Focus]], [[Lightning Stance]], [[Greater Weapon Focus]], [[Iron Will]], [[Extra Panache]], '
                            '[[Greater Weapon Specialization]], [[Staggering Critical]], [[Blinding Critical]].')],
           levels=[(1, 'Weapon Focus (rapier); Dodge (archetype), swift target'), (3, 'Fencing Grace; wall run, precise strike, nimble toes'),
                   (4, 'Spring Attack (archetype); +10 ft. speed'), (5, 'Combat Reflexes; weapon training +1'),
                   (7, 'Wind Stance; impossible leap'), (8, 'Weapon Specialization (rapier) (B)'), (9, 'Critical Focus'),
                   (11, 'Lightning Stance; swift strikes, evasive'), (12, 'Greater Weapon Focus (rapier) (B)'), (13, 'Iron Will'),
                   (15, 'Extra Panache'), (16, 'Greater Weapon Specialization (rapier) (B)'), (17, 'Staggering Critical'),
                   (19, 'Improved Iron Will'), (20, 'Blinding Critical (B)')],
           items=[('[[Boots of Striding and Springing]]', 'more speed and jumps'), ('[[Belt of Incredible Dexterity]]', 'attack, AC'),
                  ('[[Winged Boots]]', 'flight'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Spring Attack is one attack a round: you trade the full attack for safety. Your damage lags the Rapier Duelist after 6th.',
                 'No parry and riposte. Move or be hit.'],
           eitr='Dodge includes Mobility, which the archetype skips anyway. Spring Attack is free from the archetype either way.',
           granted=['Dodge'], ask=[ask['races']], classes=SW)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Hidden South Lands Bravo', rating=4, tags=['melee', 'intimidate', 'Hidden Dueling School'],
           pitch='A Hidden Swordlord City duellist with the Hidden Dueling School dueling sword: Slashing Grace makes it a piercing blade, Dazzling Display shakes every foe, and '
                 'dragon\'s rage adds an attack at full bonus from 11th.',
           online='3rd (Dazzling Display for 1 panache); strong at 7th (swift feint) and 11th (dragon\'s rage).',
           round='Round 1: Dazzling Display (1 panache) to shake every foe within 30 ft. Round 2+: full attack; once a round 1 panache adds an '
                 'attack at your highest bonus (11th), and a kill with it returns 2 panache. A swift-action feint (1 panache, 7th) and shaken '
                 'foes set up [[Shatter Defenses]] and [[Deadly Stroke]].',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 10, Dex 19 (17 + 2), Con 14, Int 10, Wis 12, Cha 14.'),
                  ('Archetype', '[[Hidden South Lands Bravo]]: Exotic Weapon Proficiency (Hidden Dueling School dueling sword) free, no bucklers. Its deeds work only '
                                'with a Hidden Dueling School dueling sword alone in hand.'),
                  ('Weapon', 'Hidden Dueling School dueling sword (1d8, exotic one-handed slashing) with [[Slashing Grace]].'),
                  ('Feats', '[[Weapon Focus]], [[Slashing Grace]], [[Quick Draw]], [[Hidden Dueling School Dueling Mastery]], [[Combat Reflexes]], '
                            '[[Shatter Defenses]], [[Weapon Specialization]], [[Critical Focus]], [[Iron Will]], [[Greater Weapon Focus]], '
                            '[[Deadly Stroke]], [[Greater Weapon Specialization]].')],
           levels=[(1, 'Weapon Focus (Hidden Dueling School dueling sword), Slashing Grace (Hidden Dueling School dueling sword); ' + DEEDS1),
                   (3, 'Quick Draw; Dazzling Display (archetype), precise strike'), (4, 'Hidden Dueling School Dueling Mastery (B)'),
                   (5, 'Combat Reflexes; weapon training +1'), (7, 'Shatter Defenses; sweeping wind feint'),
                   (8, 'Weapon Specialization (Hidden Dueling School dueling sword) (B)'), (9, 'Critical Focus'), (11, 'Iron Will; dragon\'s rage, evasive'),
                   (12, 'Greater Weapon Focus (Hidden Dueling School dueling sword) (B)'), (13, 'Deadly Stroke'), (15, 'Staggering Critical; terror of the great wyrm'),
                   (16, 'Greater Weapon Specialization (Hidden Dueling School dueling sword) (B)'), (17, 'Improved Iron Will'), (19, 'Extra Panache'),
                   (20, 'Blinding Critical (B)')],
           items=[('[[Belt of Incredible Dexterity]]', 'attack and damage'), ('[[Headband of Alluring Charisma]]', 'Intimidate and panache'),
                  ('[[Ring of Protection]]', 'no buckler'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Mind-affecting immunity stops the Intimidate half of the build.',
                 'Regional archetype: ask your GM. The [[Hidden Dueling School Swordlord]] prestige class is a natural next step, but costs deed levels.'],
           eitr='Exotic Weapon Proficiency is gone (the archetype gives the sword anyway); Weapon Focus covers heavy blades. Dazzling Display '
                'and Shatter Defenses are unchanged.',
           granted=['Dazzling Display'], ask=[ask['ap']], classes=SW)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Parrying Guardian', rating=4, tags=['defense', 'support', 'parry'],
           pitch='Stand beside the wizard and make the enemy miss. Combat Reflexes gives you five attacks of opportunity a round, Bodyguard adds AC '
                 'to allies, and In Harm\'s Way takes the hit no one else can.',
           online='3rd (Combat Reflexes); strong at 5th (Bodyguard) and 7th (In Harm\'s Way).',
           round='Round 1: step next to the ally the enemy wants. Every enemy turn: parry attacks against you (1 panache each), use Bodyguard '
                 '(an attack of opportunity) for an adjacent ally, and riposte when you hold panache. Your turn: full attack with precise strike '
                 'and crits to win panache back.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 10, Dex 19 (17 + 2), Con 14, Int 10, Wis 12, Cha 14.'),
                  ('Archetype', 'None (opportune parry and riposte is the point).'),
                  ('Weapon', '[[Rapier]] and a [[Buckler]].'),
                  ('Feats', '[[Weapon Focus]], [[Fencing Grace]], [[Combat Reflexes]], [[Weapon Specialization]], [[Bodyguard]], '
                            '[[In Harm\'s Way]], [[Greater Weapon Focus]], [[Extra Panache]], [[Iron Will]], [[Toughness]], [[Critical Focus]].')],
           levels=[(1, 'Weapon Focus (rapier), Fencing Grace; ' + DEEDS1), (3, 'Combat Reflexes; ' + DEEDS3),
                   (4, 'Weapon Specialization (rapier) (B)'), (5, 'Bodyguard; weapon training +1'), (7, 'In Harm\'s Way'),
                   (8, 'Greater Weapon Focus (rapier) (B)'), (9, 'Extra Panache'), (11, 'Iron Will; evasive'),
                   (12, 'Greater Weapon Specialization (rapier) (B)'), (13, 'Toughness'), (15, 'Extra Panache; dizzying defense'),
                   (16, 'Critical Focus (B)'), (17, 'Improved Iron Will'), (19, 'Great Fortitude; cheat death'), (20, 'Staggering Critical (B)')],
           items=[('[[Belt of Incredible Dexterity]]', 'more attacks of opportunity'), ('[[Plume of Panache]]', 'one more parry a day'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Panache-hungry: every parry costs a point. Extra Panache twice and a plume keep you going.',
                 'Area spells and ranged attacks go around you.'],
           eitr='Unchanged except Weapon Focus covering light blades. Combat Reflexes, Bodyguard and In Harm\'s Way are untouched.',
           classes=SW)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Guiding Blade Captain', rating=3, tags=['support', 'teamwork', 'Cha'],
           pitch='A captain who shares teamwork feats with the whole party for 1 panache, spends charmed life on allies\' saves, and redirects '
                 'attacks aimed at friends to herself.',
           online='1st (a shared teamwork feat); strong at 3rd (opportune redirection, interfering blade) and 7th (share as a swift action).',
           round='Round 1: standard action and 1 panache to give a teamwork feat to every ally within 30 ft. (swift action from 7th; two feats '
                 'at a time from 15th). Round 2+: fight beside the party; redirect attacks aimed at adjacent allies to yourself and riposte. '
                 'You regain panache when an ally drops a foe.',
           build=[('Race', '[[Half-Elf]] (+2 Cha). Favored class: +1/4 charmed life.'),
                  ('Scores', 'Str 10, Dex 17, Con 14, Int 10, Wis 12, Cha 16 (14 + 2).'),
                  ('Archetype', '[[Guiding Blade]]: a teamwork feat at 1st and every 4 levels instead of bonus combat feats; loses the 1st-, '
                                '7th- and 15th-level deeds (parry and riposte among them), nimble (interfering blade instead) and kip-up.'),
                  ('Weapon', '[[Rapier]] with [[Fencing Grace]].'),
                  ('Feats', 'Teamwork: [[Paired Opportunists]], [[Outflank]], [[Shake It Off]], [[Coordinated Defense]], [[Swap Places]], '
                            '[[Lookout]]. Normal: [[Weapon Focus]], [[Fencing Grace]], [[Combat Reflexes]], [[Extra Panache]], [[Iron Will]], '
                            '[[Critical Focus]].')],
           levels=[(1, 'Weapon Focus (rapier); Paired Opportunists (bonus teamwork)'), (2, 'charmed guardian'),
                   (3, 'Fencing Grace; opportune redirection, interfering blade, precise strike'), (4, 'Outflank (bonus teamwork)'),
                   (5, 'Combat Reflexes; weapon training +1'), (7, 'Extra Panache; daring teamwork as a swift action'),
                   (8, 'Shake It Off (bonus teamwork)'), (9, 'Iron Will'), (11, 'Critical Focus; evasive'),
                   (12, 'Coordinated Defense (bonus teamwork)'), (13, 'Extra Panache'), (15, 'Improved Iron Will; two teamwork feats at once'),
                   (16, 'Swap Places (bonus teamwork)'), (17, 'Staggering Critical'), (19, 'Toughness'), (20, 'Lookout (bonus teamwork)')],
           items=[('[[Headband of Alluring Charisma]]', 'panache and charmed life'), ('[[Plume of Panache]]', 'a free share'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Mithral]] chain shirt', 'AC without nimble')],
           weak=['Less personal damage and no Weapon Specialization line (no bonus combat feats, so swashbuckler levels no longer count as '
                 'fighter levels).', 'Shared teamwork feats end at once if you drop to 0 panache.'],
           eitr='Weapon Focus covers light blades. Teamwork feats are untouched.',
           classes=SW)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Underfoot Mouser', rating=3, tags=['control', 'Small', 'dirty trick'],
           pitch='A halfling who fights from inside a giant\'s space: when it misses you, move under it, give your allies a flank and make it '
                 'take –4 against everyone else. Dirty tricks and a staggering hamstring finish the job.',
           online='1st (underfoot assault); strong at 4th (Improved Dirty Trick) and 7th (hamstring staggers).',
           round='Round 1: close on the biggest foe. When it misses you, 1 panache moves you into its space. Round 2+: full attack with precise '
                 'strike; your allies adjacent to you and the foe are flanking it. From 7th, a hit while you hold panache lets you attempt a '
                 'dirty trick to stagger it as a swift action.',
           build=[('Race', '[[Halfling]] (Small). Favored class: +1/4 charmed life.'),
                  ('Scores', 'Str 8 (10 – 2), Dex 19 (17 + 2), Con 14, Int 10, Wis 12, Cha 16 (14 + 2).'),
                  ('Archetype', '[[Mouser]]: replaces opportune parry and riposte, menacing swordplay, targeted strike and bleeding wound. Its '
                                'deeds work only against foes larger than you.'),
                  ('Weapon', '[[Short Sword]] (light); an [[Agile]] one for Dex to damage.'),
                  ('Feats', '[[Weapon Focus]], [[Combat Expertise]], [[Improved Dirty Trick]], [[Dodge]], [[Extra Panache]], '
                            '[[Weapon Specialization]], [[Greater Dirty Trick]], [[Critical Focus]], [[Greater Weapon Focus]], [[Iron Will]], '
                            '[[Dastardly Trick]], [[Greater Weapon Specialization]].')],
           levels=[(1, 'Weapon Focus (short sword); underfoot assault, derring-do, dodging panache'), (3, 'Combat Expertise; quick steal, precise strike'),
                   (4, 'Improved Dirty Trick (B)'), (5, 'Dodge; weapon training +1'), (7, 'Extra Panache; hamstring'),
                   (8, 'Weapon Specialization (short sword) (B)'), (9, 'Greater Dirty Trick'), (11, 'Critical Focus; cat\'s charge, evasive'),
                   (12, 'Greater Weapon Focus (short sword) (B)'), (13, 'Iron Will'), (15, 'Dastardly Trick'),
                   (16, 'Greater Weapon Specialization (short sword) (B)'), (17, 'Staggering Critical'), (19, 'Improved Iron Will'),
                   (20, 'Blinding Critical (B)')],
           items=[('[[Agile]] short sword', 'Dex to damage'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('[[Ring of Freedom of Movement]]', 'big foes grapple'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Useless against Small and Medium foes, who are most humanoids. Keep it for a giant-heavy campaign.',
                 'No parry: being inside a big foe\'s space is dangerous.'],
           eitr=f'Combat Expertise and Improved Dirty Trick are gone; Greater Dirty Trick and Dastardly Trick need a ruling (Ask Your GM '
                f'#{ask["eitr"]}). Spend the freed feats on Dodge and Toughness.',
           ask=[ask['eitr']], classes=SW)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Picaroon Pistolero', rating=3, tags=['melee', 'firearm', 'two-weapon'],
           pitch='A rapier in one hand and a pistol in the other: free two-weapon fighting with the pair, a pistol shot in melee without provoking '
                 'for 1 panache, and a feint with the gun from 7th.',
           online='1st (melee shooter and the Two-Weapon Fighting effect); strong at 7th (Improved Two-Weapon Fighting, gun feint) and 11th '
                  '(lightning reload).',
           round='Round 1: shoot as foes close. Round 2+: full attack with rapier and pistol; 1 panache (swift) keeps the first shot from '
                 'provoking. Precise strike stops on any turn you attack with your off hand, so on a single-target round you may do better with '
                 'the rapier alone and the pistol held.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 10, Dex 19 (17 + 2), Con 14, Int 10, Wis 12, Cha 14.'),
                  ('Archetype', '[[Picaroon]]: one-handed firearm proficiency, panache from firearm crits and kills, melee shooter in place of '
                                'parry and riposte, quick clear, gun feint and lightning reload. Two-weapon finesse replaces swashbuckler '
                                'finesse (no Cha for Int).'),
                  ('Weapon', '[[Rapier]] and a [[Pistol]].'),
                  ('Feats', '[[Weapon Focus]], [[Rapid Reload]], [[Point-Blank Shot]], [[Weapon Specialization]], [[Precise Shot]], '
                            '[[Improved Two-Weapon Fighting]], [[Greater Weapon Focus]], [[Critical Focus]], [[Two-Weapon Defense]], '
                            '[[Greater Weapon Specialization]], [[Greater Two-Weapon Fighting]].')],
           levels=[(1, 'Weapon Focus (rapier), Rapid Reload (pistol); melee shooter, two-weapon finesse'),
                   (3, 'Point-Blank Shot; quick clear, precise strike'), (4, 'Weapon Specialization (rapier) (B)'),
                   (5, 'Precise Shot; weapon training +1'), (7, 'Improved Two-Weapon Fighting; gun feint'),
                   (8, 'Greater Weapon Focus (rapier) (B)'), (9, 'Critical Focus'), (11, 'Two-Weapon Defense; lightning reload, evasive'),
                   (12, 'Greater Weapon Specialization (rapier) (B)'), (13, 'Greater Two-Weapon Fighting'), (15, 'Iron Will'),
                   (16, 'Staggering Critical (B)'), (17, 'Improved Iron Will'), (19, 'Toughness'), (20, 'Blinding Critical (B)')],
           items=[('Alchemical cartridges', 'faster reloads'), ('[[Belt of Incredible Dexterity]]', 'both weapons'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No Dex to damage: the Grace feats stop working with a gun in the other hand.',
                 'Firearm rules (touch attacks, misfires) are only partly in the reference files: see the Gunslinger tome.'],
           eitr='Exotic Weapon Proficiency is gone and Weapon Focus covers light blades. Greater Two-Weapon Fighting absorbs Improved '
                'Two-Weapon Fighting: take it at 7th instead.',
           granted=['Two-Weapon Fighting'], classes=SW)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Arrow Champion', rating=3, tags=['ranged', 'bow', 'melee'],
           pitch='A bow at range and a rapier up close, switching as a swift action. Precise aim adds a quarter of your level to arrows within 30 '
                 'feet, and the stab deeds work through your bow.',
           online='1st (retaliation); strong at 3rd (precise aim, swift switch) and 5th (weapon versatility).',
           round='Round 1: shoot from 30 ft. or closer. Round 2+: full attack with the bow (Rapid Shot, Manyshot); when a foe closes, swift '
                 'switch to the rapier and use full precise strike. Retaliation (1 panache) answers any hit with an attack of opportunity, '
                 'melee or bow.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 12, Dex 19 (17 + 2), Con 14, Int 10, Wis 10, Cha 14. Str 12 for a +1 composite bow.'),
                  ('Archetype', '[[Arrow Champion]]: panache from bow kills, retaliation in place of parry and riposte, precise aim (bows get '
                                'only 1/4 level, never doubled), swift switch in place of initiative, archer\'s feint, weapon versatility in '
                                'place of weapon training (no Improved Critical).'),
                  ('Weapon', '[[Composite Longbow]] and a [[Rapier]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Quick Draw]], [[Weapon Focus]], [[Deadly Aim]], '
                            '[[Manyshot]], [[Clustered Shots]], [[Improved Precise Shot]], [[Weapon Specialization]], [[Snap Shot]], '
                            '[[Greater Weapon Focus]], [[Pinpoint Targeting]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot; retaliation, derring-do, dodging panache'), (3, 'Rapid Shot; precise aim, swift switch'),
                   (4, 'Quick Draw (B)'), (5, 'Weapon Focus (composite longbow); weapon versatility'), (7, 'Deadly Aim; archer\'s feint'),
                   (8, 'Manyshot (B)'), (9, 'Clustered Shots'), (11, 'Improved Precise Shot; evasive'),
                   (12, 'Weapon Specialization (composite longbow) (B)'), (13, 'Iron Will'), (15, 'Snap Shot'),
                   (16, 'Greater Weapon Focus (composite longbow) (B)'), (17, 'Improved Snap Shot'), (19, 'Pinpoint Targeting'),
                   (20, 'Greater Weapon Specialization (composite longbow) (B); versatile weapon mastery')],
           items=[('[[Adaptive]] composite longbow', 'Str to damage'), ('[[Efficient Quiver]]', 'special arrows'),
                  ('[[Belt of Incredible Dexterity]]', 'attack'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Bow damage is low: 1/4 level, not doubled. You are a swashbuckler who also shoots, not an archer.',
                 'Feats split between two weapons; no free Improved Critical.'],
           eitr='Take Precise Shot first. Deadly Aim is gone (Risky Strike works with bows), which frees the 7th-level feat.',
           classes=SW)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Inspired Duelist', rating=3, tags=['multiclass', 'prestige', 'Int', 'defense'],
           pitch='Inspired Blade 6, then ten levels of Duelist: Int to AC on top of Dex and nimble, a duelist\'s parry and riposte, and a second '
                 'precise strike if your GM lets them stack.',
           online='Duelist 1 (character level 7: canny defense and precise strike); strong at Duelist 4 (Combat Reflexes free) and 5 (riposte).',
           round='As the Inspired Blade. On a full attack, give up one attack to parry later (duelist parry), on top of opportune parry and '
                 'riposte with panache. Canny defense adds Int to AC (up to your duelist level) in light armor without a shield.',
           build=[('Race', '[[Elf]].'),
                  ('Scores', 'Str 8, Dex 19 (17 + 2), Con 12 (14 – 2), Int 16 (14 + 2), Wis 9, Cha 14.'),
                  ('Classes', 'Swashbuckler (Inspired Blade) 6 / Duelist 10 / Swashbuckler 4. Duelist needs BAB +6, Acrobatics and Perform 2 '
                              'ranks, Dodge, Mobility and Weapon Finesse (inspired finesse counts).'),
                  ('Weapon', '[[Rapier]]; no buckler (it is a shield for canny defense).'),
                  ('Feats', '[[Fencing Grace]], [[Dodge]], [[Weapon Specialization]], [[Mobility]], [[Extra Panache]], [[Critical Focus]], '
                            '[[Iron Will]], [[Spring Attack]], [[Staggering Critical]], [[Greater Weapon Focus]].')],
           levels=[(1, 'Swashbuckler 1: Fencing Grace; Weapon Focus (archetype)'), (3, 'Swashbuckler 3: Dodge; precise strike'),
                   (4, 'Swashbuckler 4: Weapon Specialization (rapier) (B)'), (5, 'Swashbuckler 5: Mobility; rapier training'),
                   (7, 'Duelist 1: Extra Panache; canny defense, precise strike'), (9, 'Duelist 3: Critical Focus'),
                   (10, 'Duelist 4: Combat Reflexes (free)'), (11, 'Duelist 5: Iron Will; riposte'), (13, 'Duelist 7: Spring Attack'),
                   (15, 'Duelist 9: Staggering Critical'), (16, 'Duelist 10: crippling critical'), (17, 'Swashbuckler 7: Improved Iron Will'),
                   (18, 'Swashbuckler 8: Greater Weapon Focus (rapier) (B)'), (19, 'Swashbuckler 9: Toughness')],
           items=[('[[Headband of Mental Prowess]]', 'Int and Cha'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('[[Mithral]] chain shirt', 'light armor'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No evasive, no 11th-level deeds, and swashbuckler precise strike stops at +10. Whether the duelist\'s precise strike stacks '
                 'decides whether this path is good.', 'Rapier training stops at +2/+3.'],
           multiclass='Swashbuckler (Inspired Blade) 6 / Duelist 10 / Swashbuckler 4.',
           eitr='Dodge includes Mobility, so the Duelist requirement is met a feat earlier (ASK YOUR GM). Weapon Finesse is gone; inspired '
                'finesse counts for it.',
           ask=[ask['prestige'], ask['eitr']], granted=['Weapon Focus'],
           classes=[['Swashbuckler', 10], ['Duelist', 10]],
           sequence=[['Swashbuckler', 6], ['Duelist', 10], ['Swashbuckler', 4]])

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Feinting Fencer', rating=3, tags=['melee', 'feint', 'support'],
           pitch='Make foes lose their guard for the whole party: Cha counts for Combat Expertise, Improved Feint makes feinting a move action, '
                 'and Greater Feint denies a foe its Dex bonus against everyone\'s melee attacks.',
           online='5th ([[Improved Feint]]); strong at 9th ([[Greater Feint]]).',
           round='Round 1: close in. Round 2+: feint as a move action, then attack; with Greater Feint the foe loses its Dex bonus against all '
                 'melee attacks until your next turn, so the party rogue gets sneak attack.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 10, Dex 19 (17 + 2), Con 14, Int 10, Wis 12, Cha 14. Cha counts as Int 13 for the feint feats.'),
                  ('Archetype', 'None. The [[Hidden South Lands Bravo]] adds a swift-action feint at 7th.'),
                  ('Weapon', '[[Rapier]] with [[Fencing Grace]].'),
                  ('Feats', '[[Weapon Focus]], [[Fencing Grace]], [[Combat Expertise]], [[Weapon Specialization]], [[Improved Feint]], '
                            '[[Combat Reflexes]], [[Greater Weapon Focus]], [[Greater Feint]], [[Extra Panache]], '
                            '[[Greater Weapon Specialization]], [[Critical Focus]], [[Iron Will]].')],
           levels=[(1, 'Weapon Focus (rapier), Fencing Grace; ' + DEEDS1), (3, 'Combat Expertise; ' + DEEDS3),
                   (4, 'Weapon Specialization (rapier) (B)'), (5, 'Improved Feint; weapon training +1'), (7, 'Combat Reflexes; superior feint'),
                   (8, 'Greater Weapon Focus (rapier) (B)'), (9, 'Greater Feint'), (11, 'Extra Panache; evasive'),
                   (12, 'Greater Weapon Specialization (rapier) (B)'), (13, 'Critical Focus'), (15, 'Iron Will'), (16, 'Staggering Critical (B)'),
                   (17, 'Improved Iron Will'), (19, 'Extra Panache; stunning stab'), (20, 'Blinding Critical (B)')],
           items=[('[[Dueling]] rapier', '+2 on feints'), ('[[Belt of Incredible Dexterity]]', 'attack'),
                  ('[[Headband of Alluring Charisma]]', 'Bluff and panache'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['A feint costs your move action, so you can\'t full attack in the same round. Use it when you would only get one attack anyway.',
                 'Foes that can\'t be feinted (mindless, Int 0) shrug it off.'],
           eitr=f'Combat Expertise and Improved Feint merge into Deft Maneuvers (Dex 13, feint as a move action); Greater Feint needs Deft '
                f'Maneuvers and BAB +6. You save two feats (Ask Your GM #{ask["eitr"]}).',
           ask=[ask['eitr']], classes=SW)

    # 15 --------------------------------------------------------------------------------------------
    c.path(name='The Noble Fencer', rating=3, tags=['face', 'social', 'Cha'],
           pitch='A courtier who duels with words as well as steel: 1 panache adds an exploding d6 to Bluff, Diplomacy, Intimidate or Sense '
                 'Motive, and the same rapier work as any swashbuckler when talk fails.',
           online='1st (social panache); strong at 7th (incredible aspirations: 5s explode too) and 11th (can\'t be demoralized).',
           round='Out of combat: spend panache on the social check that matters, after the roll and before the result. Before a verbal duel, '
                 'up to 4 panache buys edges. In combat: play as the Rapier Duelist, with [[Enrage Opponent]] to draw a foe off a weak ally.',
           build=[('Race', '[[Kitsune]] (+2 Dex, +2 Cha). Favored class: +1/4 panache.'),
                  ('Scores', 'Str 8 (10 – 2), Dex 19 (17 + 2), Con 14, Int 10, Wis 12, Cha 16 (14 + 2).'),
                  ('Archetype', '[[Noble Fencer]]: social panache in place of dodging panache, incredible aspirations in place of superior '
                                'feint, unshakable presence in place of subtle blade, and aristocratic discipline (+1 Will against mind '
                                'effects, rising) in place of charmed life.'),
                  ('Weapon', '[[Rapier]] and a [[Buckler]].'),
                  ('Feats', '[[Weapon Focus]], [[Fencing Grace]], [[Weapon Specialization]], [[Persuasive]], [[Enrage Opponent]], '
                            '[[Greater Weapon Focus]], [[Extra Panache]], [[Critical Focus]], [[Greater Weapon Specialization]], [[Iron Will]], '
                            '[[Skill Focus]].'),
                  ('Skills', 'Bluff, Diplomacy, Intimidate, Sense Motive, Acrobatics, Perception.')],
           levels=[(1, 'Weapon Focus (rapier); social panache, derring-do, opportune parry and riposte'), (2, 'aristocratic discipline +1'),
                   (3, 'Fencing Grace; ' + DEEDS3), (4, 'Weapon Specialization (rapier) (B)'), (5, 'Persuasive; weapon training +1'),
                   (7, 'Enrage Opponent; incredible aspirations'), (8, 'Greater Weapon Focus (rapier) (B)'), (9, 'Extra Panache'),
                   (11, 'Critical Focus; unshakable presence, evasive'), (12, 'Greater Weapon Specialization (rapier) (B)'), (13, 'Iron Will'),
                   (15, 'Skill Focus (Diplomacy)'), (16, 'Staggering Critical (B)'), (17, 'Extra Panache'), (19, 'Toughness'),
                   (20, 'Blinding Critical (B)')],
           items=[('[[Headband of Alluring Charisma]]', 'panache and every social skill'), ('[[Plume of Panache]]', 'a free social die'),
                  ('[[Belt of Incredible Dexterity]]', 'attack'), ('[[Cloak of Resistance]]', 'no charmed life, so saves from items')],
           weak=['No charmed life: Fortitude is weak and only mind-affecting Will saves get the discipline bonus.',
                 'Social panache spends the points you need for parries. Rest between talks and fights if you can.'],
           eitr='Weapon Focus covers light blades. Social feats are untouched.',
           ask=[ask['races']], classes=SW)
