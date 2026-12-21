"""Kineticist tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Kineticist: 3/4 BAB (+1 at 2nd, +5 at 7th, +8 at 11th, +15 at 20th). Feats at odd levels (a human adds one at 1st); infusions at 1st, 3rd,
5th, 9th, 11th, 13th, 17th and 19th; utility talents at even levels; expanded element at 7th and 15th; ability increases at 4th, 8th, 12th,
16th and 20th. A level-N wild talent needs kineticist level 2N; an expanded element's talents count the kineticist 4 levels lower.
Wild talents are written in lower case on level lines so the feat check never mistakes one for a feat (Wings of Air, Firesight and Green
Tongue are also feat names). Every array costs 25 points before racial modifiers.
"""

K = [['Kineticist', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fourteen ways to play a kineticist, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, element choices, infusions, utility talents, feats and items, then a level table. Wild talents '
        'are in lower case on the level lines; every name links to its rating in the rated chapters. Paths assume 25-point buy and official rules; '
        'scores include racial modifiers. The teal EitR line says what changes if your table uses The Elephant in the Room. Blast damage numbers '
        f'follow the UNVERIFIED rules in [[ch:glance]] (Ask Your GM #{ask["blast"]}).', 'small')
    c.auto('path_index')
    EITR_BLAST = ('Take Precise Shot before Point-Blank Shot (swap the two picks), and agree with your GM that Weapon Focus (kinetic blast) '
                  'works when Weapon Focus covers weapon groups.')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Pyrokinetic', rating=5, tags=['fire', 'blaster', 'default'],
           pitch='Fire: the most damage infusions in the class. A fan of flames at 1st, flash infusion to blind at 9th, explosion anywhere in 120 '
                 'ft. at 17th, and blue flame blast from 7th. Searing flesh is a weak defense, so this path expands into earth at 15th for '
                 'flesh of stone.',
           online='1st (fan of flames); strong at 7th (blue flame blast) and 9th (flash infusion with infusion specialization 2).',
           round='Morning: accept 1 or 2 burn (searing flesh) to turn on elemental overflow. Each round: gather power as a move action, then '
                 'blast. Against a group, fan of flames or eruption; against one foe, a burning or flash fire blast. Gather for a full round '
                 'only for an explosion when nobody can reach you.',
           build=[('Race', '[[Half-Orc]] (+2 Con, +1/3 fire blast damage as the favored class bonus), or a [[Human]] for the extra feat.'),
                  ('Scores', 'Str 10, Dex 16, Con 19 (17 + 2), Int 11, Wis 14, Cha 7. Every increase to Con.'),
                  ('Elements', '[[Fire]], fire blast at 1st. Fire again at 7th (blue flame blast and an extra fire talent), [[Earth]] at 15th '
                               '(earth blast and magma blast).'),
                  ('Infusions', '[[Fan of Flames]], [[Extended Range]], [[Burning Infusion]], [[Flash Infusion]], [[Wall]], [[Eruption]], '
                                '[[Explosion]], [[Pure-Flame Infusion]].'),
                  ('Utility', '[[Fire\'s Fury]], [[Heat Adaptation]], [[Heat Wave]], [[Flame Jet]], [[Flame Jet, Greater|greater flame jet]], '
                              '[[Purging Flame]], [[Expanded Defense]] (flesh of stone), [[From the Ashes]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (kinetic blast), [[Extra Wild Talent]], [[Improved '
                            'Initiative]], [[Toughness]], [[Iron Will]], [[Improved Critical]].')],
           levels=[(1, 'Point-Blank Shot; fire blast, fan of flames'), (2, 'searing flesh, fire\'s fury'), (3, 'Precise Shot; extended range'),
                   (4, 'heat adaptation; Con +1'), (5, 'Weapon Focus (kinetic blast); burning infusion, empower'), (6, 'heat wave'),
                   (7, 'Extra Wild Talent (cold adaptation); expanded element fire: blue flame blast, flame jet'), (8, 'trail of flames'),
                   (9, 'Improved Initiative; flash infusion'), (10, 'greater flame jet'), (11, 'Toughness; wall, supercharge'),
                   (12, 'purging flame'), (13, 'Iron Will; unraveling infusion, quicken'), (14, 'smoke storm'), (15, 'Extra Wild Talent (detonation); expanded element earth: magma blast'),
                   (16, 'expanded defense: flesh of stone'), (17, 'Improved Critical (kinetic blast); explosion'), (18, 'from the ashes'),
                   (19, 'Extra Wild Talent; pure-flame infusion'), (20, 'Capstone: omnikinesis or Unbridled Power')],
           items=[('[[Belt of Mighty Constitution]]', 'damage, DCs and burn limit'), ('[[Kineticist\'s Diadem]] (red)', 'more fire dice'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Mithral]] chain shirt', 'AC'), ('[[Winged Boots]]', 'flight before 10th')],
           weak=['Fire-immune foes (fire elementals, red dragons, many devils) shut down fire blasts: blue flame blast is still fire. Magma blast at '
                 '15th is half bludgeoning.', 'Searing flesh does nothing against weapons until flesh of stone at 16th; stay back.',
                 'Area infusions hit allies too: aim eruption and explosion with care.'],
           eitr=EITR_BLAST, ask=[ask['eitr']], classes=K)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Telekinetic', rating=4, tags=['aether', 'blaster', 'healer'],
           pitch='Aether: throw your foes at each other. Foe throw hurls one enemy into another for full damage to both, telekinetic maneuvers '
                 'trips and disarms from range, kinetic healer patches the party, and force ward soaks hits. Aether three times makes your '
                 'aether talents hit harder.',
           online='1st (pushing telekinetic blast, kinetic healer at 2nd); strong at 7th (force blast and foe throw).',
           round='Carry a bag of fist-sized rocks (a telekinetic blast throws an object of up to 5 lb. per level). Round 1: gather and blast with '
                 'pushing or bowling to knock a foe down. From 7th, foe throw the nearest foe into the caster at the back. Heal between fights.',
           build=[('Race', '[[Human]] (+2 Con, a bonus feat; favored class: an Extra Wild Talent every 6 levels).'),
                  ('Scores', 'Str 10, Dex 16, Con 19 (17 + 2), Int 11, Wis 14, Cha 7.'),
                  ('Elements', '[[Aether]], telekinetic blast. Aether at 7th (force blast, aetheric boost, foe throw) and again at 15th (+1 attack, '
                               'damage and DCs for aether talents).'),
                  ('Infusions', '[[Pushing Infusion]], [[Extended Range]], [[Bowling Infusion]], [[Foe Throw]], [[Force Hook]], [[Wall]], '
                                '[[Disintegrating Infusion]], [[Many Throw]].'),
                  ('Utility', '[[Kinetic Healer]], [[Telekinetic Finesse]], [[Telekinetic Invisibility]], [[Self Telekinesis]], '
                              '[[Self Telekinesis, Greater|greater self telekinesis]], [[Telekinetic Maneuvers]], [[Spell Deflection]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (kinetic blast), [[Toughness]], [[Extra Wild Talent]], '
                            '[[Improved Initiative]], [[Improved Critical]], [[Iron Will]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); telekinetic blast, pushing infusion'), (2, 'force ward, kinetic healer'),
                   (3, 'Weapon Focus (kinetic blast); extended range'), (4, 'telekinetic finesse; Con +1'), (5, 'Toughness; bowling infusion'),
                   (6, 'telekinetic invisibility'), (7, 'Extra Wild Talent (kinetic cover); expanded element aether: force blast, foe throw'),
                   (8, 'self telekinesis'), (9, 'Improved Initiative; force hook'), (10, 'greater self telekinesis'),
                   (11, 'Improved Critical (kinetic blast); wall'), (12, 'telekinetic maneuvers'), (13, 'Iron Will; disintegrating infusion'),
                   (14, 'spell deflection'), (15, 'Extra Wild Talent; expanded element aether again'), (16, 'telekinetic deflection'),
                   (17, 'Extra Wild Talent; many throw'), (18, 'aether architect'), (20, 'Capstone: omnikinesis')],
           items=[('Bag of rocks or a sack of caltrops', 'ammunition for the blast'), ('[[Belt of Mighty Constitution]]', 'damage and DCs'),
                  ('[[Kineticist\'s Diadem]] (clear)', 'aether blast dice'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['A telekinetic blast needs an unattended object in range: an empty room or a dry desert can leave you with nothing to throw. '
                 'Force blast at 7th has no such need.', 'Foe throw allows a Fortitude save that negates the whole blast.',
                 'Force ward is temporary hit points: big single hits still get through.'],
           eitr=EITR_BLAST, ask=[ask['eitr']], classes=K)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Stormcaller', rating=4, tags=['air', 'blaster', 'flier'],
           pitch='Air: an electric blast against touch AC, wings of air at 6th for permanent flight, chain lightning through a group at 11th, and '
                 'celerity to haste the party. Enveloping winds turns aside arrows. Air twice adds air blast and thunderstorm blast.',
           online='1st (electric blast); strong at 6th (flight) and 11th (chain).',
           round='Fly above the fight from 6th. Gather and blast every round: torrent along a line of foes, chain into a group, synaptic infusion '
                 'to stagger the brute. Celerity on the party\'s fighter before a big fight.',
           build=[('Race', '[[Half-Elf]] (+2 Con, +1/4 overflow damage as the favored class bonus).'),
                  ('Scores', 'Str 10, Dex 16, Con 19 (17 + 2), Int 11, Wis 14, Cha 7.'),
                  ('Elements', '[[Air]], electric blast. Air at 7th (air blast, thunderstorm blast, torrent), [[Water]] at 15th (water blast, '
                               'charged water blast).'),
                  ('Infusions', '[[Extended Range]], [[Thundering Infusion]], [[Penetrating Infusion]], [[Torrent]], [[Synaptic Infusion]], '
                                '[[Chain]], [[Cyclone]], [[Cloud]].'),
                  ('Utility', '[[Air\'s Reach]], [[Air Cushion]], [[Wings of Air]], [[Celerity]], [[Aerial Evasion]], [[Suffocate]], '
                              '[[Sky Walk]], [[Hurricane Queen]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (kinetic blast), [[Extra Wild Talent]], [[Improved '
                            'Initiative]], [[Improved Critical]], [[Toughness]], [[Iron Will]].')],
           levels=[(1, 'Point-Blank Shot; electric blast, extended range'), (2, 'enveloping winds, air\'s reach'), (3, 'Precise Shot; thundering infusion'),
                   (4, 'air cushion; Con +1'), (5, 'Weapon Focus (kinetic blast); penetrating infusion'), (6, 'wings of air'),
                   (7, 'Extra Wild Talent (voice of the wind); expanded element air: thunderstorm blast, torrent'), (8, 'celerity'),
                   (9, 'Improved Initiative; synaptic infusion'), (10, 'aerial evasion'), (11, 'Improved Critical (kinetic blast); chain'),
                   (12, 'suffocate'), (13, 'Toughness; cyclone'), (14, 'sky walk'), (15, 'Iron Will; expanded element water: charged water blast'),
                   (16, 'weather master'), (17, 'Extra Wild Talent; cloud'), (18, 'hurricane queen'), (19, 'Extra Wild Talent; snake'),
                   (20, 'kinetic healer; Capstone: omnikinesis')],
           items=[('[[Belt of Mighty Constitution]]', 'damage and DCs'), ('[[Kineticist\'s Diadem]] (white)', 'air blast dice'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Mithral]] chain shirt', 'AC')],
           weak=['Electricity resistance is common (many outsiders and constructs): penetrating infusion helps, and thunderstorm blast is half '
                 'physical.', 'Enveloping winds does nothing against melee: keep flying.', 'Chain and torrent need foes lined up or close together.'],
           eitr=EITR_BLAST, ask=[ask['eitr']], classes=K)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Stone Wall', rating=5, tags=['earth', 'defender', 'control'],
           pitch='Earth: the toughest kineticist. Flesh of stone gives DR/adamantine that grows with level and burn, earth blast picks its damage '
                 'type, metal blast (earth twice) beats any DR with rare-metal infusion, and wall and deadly earth lock down the field.',
           online='2nd (flesh of stone); strong at 7th (metal blast) and 11th (wall).',
           round='Morning: put 2 or 3 burn into flesh of stone. Stand in front with the fighters. Gather and blast: pushing or entangling single '
                 'targets early, impale along a line, then wall and deadly earth to split the enemy.',
           build=[('Race', '[[Dwarf]] (+2 Con, +2 Wis, stability; +1/3 earth blast damage as the favored class bonus).'),
                  ('Scores', 'Str 10, Dex 16, Con 19 (17 + 2), Int 11, Wis 16 (14 + 2), Cha 5 (7 – 2).'),
                  ('Elements', '[[Earth]], earth blast. Earth at 7th (metal blast and impale), [[Water]] at 15th (water blast, mud blast, '
                               'kinetic healer).'),
                  ('Infusions', '[[Pushing Infusion]], [[Extended Range]], [[Entangling Infusion]], [[Impale]], [[Rare-Metal Infusion]], '
                                '[[Wall]], [[Deadly Earth]], [[Fragmentation]].'),
                  ('Utility', '[[Earth Walk]], [[Kinetic Cover]], [[Tremorsense]], [[Clockwork Heart]], [[Earth Climb]], [[Earth Glide]], '
                              '[[Stone Sculptor]], [[Seismic Master]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (kinetic blast), [[Extra Wild Talent]], [[Toughness]], '
                            '[[Improved Critical]], [[Iron Will]], [[Elemental Overload]]. Clockwork heart gives Improved Initiative and '
                            'Lightning Reflexes.')],
           levels=[(1, 'Point-Blank Shot; earth blast, pushing infusion'), (2, 'flesh of stone, earth walk'), (3, 'Precise Shot; extended range'),
                   (4, 'kinetic cover; Con +1'), (5, 'Weapon Focus (kinetic blast); entangling infusion'), (6, 'tremorsense'),
                   (7, 'Extra Wild Talent (skilled kineticist); expanded element earth: metal blast, impale'), (8, 'clockwork heart'),
                   (9, 'Toughness; rare-metal infusion'), (10, 'earth climb'), (11, 'Improved Critical (kinetic blast); wall'),
                   (12, 'earth glide'), (13, 'Iron Will; deadly earth'), (14, 'stone sculptor'), (15, 'Extra Wild Talent; expanded element water: mud blast'),
                   (16, 'kinetic healer'), (17, 'Extra Wild Talent; fragmentation'), (18, 'seismic master'), (19, 'Elemental Overload; grappling infusion'),
                   (20, 'Capstone: omnikinesis or Perfect Body, Flawless Mind')],
           items=[('[[Belt of Mighty Constitution]]', 'damage, DCs, hit points'), ('[[Kineticist\'s Diadem]] (green)', 'earth blast dice (d8s)'),
                  ('[[Mithral]] chain shirt', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No flight from earth: buy [[Winged Boots]].', 'Flesh of stone does nothing against spells and energy: Will is still your weak save.',
                 'Wall and deadly earth hurt allies who cross them: tell the party where they are.'],
           eitr=EITR_BLAST, ask=[ask['eitr']], classes=K)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Tidecaller', rating=5, tags=['water', 'control', 'healer'],
           pitch='Water: the most versatile kineticist. Shroud of water for AC, kinetic healer for the party, entangling and chilling infusions to '
                 'shut foes down, slick for the battlefield, and ice blast (water twice) with impale. Expanding into earth at 15th adds flesh of stone.',
           online='1st (pushing water blast); strong at 5th (entangling infusion) and 11th (chilling infusion staggers).',
           round='Morning: 1 or 2 burn into shroud of water. In a fight: slick under a charging brute, then entangling or chilling blasts. Heal '
                 'between fights and give the burn to the healed ally when you are near your own limit.',
           build=[('Race', '[[Human]] (+2 Con, a bonus feat, an extra talent every 6 levels).'),
                  ('Scores', 'Str 10, Dex 16, Con 19 (17 + 2), Int 11, Wis 14, Cha 7.'),
                  ('Elements', '[[Water]], water blast. Water at 7th (cold blast, ice blast and torrent), [[Earth]] at 15th (earth blast, mud blast).'),
                  ('Infusions', '[[Pushing Infusion]], [[Extended Range]], [[Entangling Infusion]], [[Torrent]], [[Impale]], [[Chilling Infusion]], '
                                '[[Spray]], [[Fragmentation]].'),
                  ('Utility', '[[Kinetic Healer]], [[Slick]], [[Waterdancer]], [[Healing Burst]], [[Shimmering Mirage]], [[Kinetic Revivification]], '
                              '[[Suffocate]], [[Expanded Defense]] (flesh of stone).'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (kinetic blast), [[Toughness]], [[Extra Wild Talent]], '
                            '[[Improved Initiative]], [[Improved Critical]], [[Iron Will]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); water blast, pushing infusion'), (2, 'shroud of water, kinetic healer'),
                   (3, 'Weapon Focus (kinetic blast); extended range'), (4, 'slick; Con +1'), (5, 'Toughness; entangling infusion'),
                   (6, 'waterdancer'), (7, 'Extra Wild Talent (kinetic cover); expanded element water: ice blast, torrent'), (8, 'healing burst'),
                   (9, 'Improved Initiative; impale'), (10, 'shimmering mirage'), (11, 'Improved Critical (kinetic blast); chilling infusion'),
                   (12, 'kinetic revivification'), (13, 'Iron Will; spray'), (14, 'suffocate'), (15, 'Extra Wild Talent; expanded element earth: mud blast'),
                   (16, 'expanded defense: flesh of stone'), (17, 'Extra Wild Talent; fragmentation'), (18, 'tidal wave'), (19, 'Lightning Reflexes; wall'),
                   (20, 'cryokinetic stasis; Capstone: omnikinesis')],
           items=[('[[Belt of Mighty Constitution]]', 'damage and healing'), ('[[Kineticist\'s Diadem]] (blue)', 'water blast dice'),
                  ('[[Hollow Rod]]', 'maximized healing'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Water blast is plain bludgeoning: cold blast and ice blast cover foes with DR, but many foes resist cold.',
                 'Kinetic healer costs burn each use (yours or the ally\'s): it is not a free wand.'],
           eitr=EITR_BLAST, ask=[ask['eitr']], classes=K)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Verdant Warden', rating=4, tags=['wood', 'control'],
           pitch='Wood: grasping vines and poison thorns. Wood blast with entangling and toxic infusions, impale through a line, spores that eat '
                 'foes alive, wood healer once you add positive blast at 7th, and four wooden golems every day from 16th.',
           online='1st (wood blast); strong at 9th (toxic infusion) and 16th (wood soldiers).',
           round='Entangle the fastest foe, then impale or toxic blasts on the rest. From 13th, deadly earth turns the ground into a trap. The golems '
                 'from wood soldiers hold the line for you.',
           build=[('Race', '[[Half-Elf]] (+2 Con, +1/4 overflow damage as the favored class bonus), or a [[Vine Leshy]] (1/5 Extra Wild Talent '
                           'for wood; Ask Your GM).'),
                  ('Scores', 'Str 10, Dex 16, Con 19 (17 + 2), Int 11, Wis 14, Cha 7.'),
                  ('Elements', '[[Wood]], wood blast. Wood at 7th (positive blast, verdant blast, impale), [[Earth]] at 15th (earth blast, autumn blast).'),
                  ('Infusions', '[[Pushing Infusion]], [[Extended Range]], [[Entangling Infusion]], [[Impale]], [[Toxic Infusion]], [[Spore Infusion]], '
                                '[[Deadly Earth]], [[Toxic Infusion, Greater|greater toxic infusion]].'),
                  ('Utility', '[[Woodland Step]], [[Kinetic Cover]], [[Warp Wood]], [[Wood Healer]], [[Woodland Step, Greater|greater woodland '
                              'step]], [[Tree Step]], [[Wood Soldiers]], [[Forest Siege]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (kinetic blast), [[Extra Wild Talent]], [[Improved '
                            'Initiative]], [[Improved Critical]], [[Toughness]], [[Iron Will]].')],
           levels=[(1, 'Point-Blank Shot; wood blast, pushing infusion'), (2, 'flesh of wood, woodland step'), (3, 'Precise Shot; extended range'),
                   (4, 'kinetic cover; Con +1'), (5, 'Weapon Focus (kinetic blast); entangling infusion'), (6, 'warp wood'),
                   (7, 'Extra Wild Talent (roots); expanded element wood: positive blast, verdant blast, impale'), (8, 'wood healer'),
                   (9, 'Improved Initiative; toxic infusion'), (10, 'greater woodland step'), (11, 'Improved Critical (kinetic blast); spore infusion'),
                   (12, 'herbal antivenom'), (13, 'Toughness; deadly earth'), (14, 'tree step'), (15, 'Iron Will; expanded element earth: autumn blast'),
                   (16, 'wood soldiers'), (17, 'Extra Wild Talent; greater toxic infusion'), (18, 'forest siege'), (19, 'Extra Wild Talent; wall'),
                   (20, 'expanded defense: flesh of stone; Capstone: omnikinesis')],
           items=[('[[Belt of Mighty Constitution]]', 'damage and DCs'), ('[[Esoteric Diadem]] (pink)', 'wood blast dice (d8s)'),
                  ('[[Amulet of Natural Armor]]', 'flesh of wood enhances it'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Toxic and spore infusions need piercing or slashing damage and fail against creatures immune to poison or disease.',
                 'Flesh of wood is a modest defense until flesh of stone at 20th: wear the best light armor you can.'],
           eitr=EITR_BLAST, ask=[ask['eitr']], classes=K)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Void Reaper', rating=3, tags=['void', 'control', 'flier'],
           pitch='Void: gravity that drags, pins and crushes. Gravity blast with pulling and weighing infusions, singularity to pull a crowd apart, '
                 'flight from gravity control at 7th, and void blast (void twice). Expanding into earth at 15th adds gravitic boost and flesh of stone.',
           online='1st (gravity blast with pulling infusion); strong at 10th (greater gravity control) and 17th (enervating infusion).',
           round='Pull the enemy caster into your fighters\' reach, weigh down the brute, and blast the rest. Hover out of reach from 10th.',
           build=[('Race', '[[Half-Orc]] (+2 Con), or a [[Wayang]] for +1/4 void talent DCs (Ask Your GM).'),
                  ('Scores', 'Str 10, Dex 16, Con 19 (17 + 2), Int 11, Wis 14, Cha 7.'),
                  ('Elements', '[[Void]], gravity blast. Void at 7th (negative blast, void blast, gravity control), [[Earth]] at 15th (earth blast, '
                               'gravitic boost).'),
                  ('Infusions', '[[Pulling Infusion]], [[Extended Range]], [[Weighing Infusion]], [[Singularity]], [[Wall]], [[Mobile Blast]], '
                                '[[Enervating Infusion]], [[Snake]].'),
                  ('Utility', '[[Eyes of the Void]], [[No Breath]], [[Undead Grip]], [[Curse Breaker]], [[Gravity Control, Greater|greater gravity '
                              'control]], [[Suffocate]], [[Expanded Defense]] (flesh of stone), [[Gravity Master]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (kinetic blast), [[Extra Wild Talent]], [[Improved '
                            'Initiative]], [[Improved Critical]], [[Toughness]], [[Iron Will]].')],
           levels=[(1, 'Point-Blank Shot; gravity blast, pulling infusion'), (2, 'emptiness, eyes of the void'), (3, 'Precise Shot; extended range'),
                   (4, 'no breath; Con +1'), (5, 'Weapon Focus (kinetic blast); weighing infusion'), (6, 'undead grip'),
                   (7, 'Extra Wild Talent (void healer); expanded element void: void blast, gravity control'),
                   (8, 'curse breaker'), (9, 'Improved Initiative; singularity'), (10, 'greater gravity control'), (11, 'Improved Critical (kinetic blast); wall'),
                   (12, 'suffocate'), (13, 'Toughness; mobile blast'), (14, 'greater eyes of the void'), (15, 'Iron Will; expanded element earth: gravitic boost'),
                   (16, 'expanded defense: flesh of stone'), (17, 'Extra Wild Talent; enervating infusion'), (18, 'gravity master'),
                   (19, 'Extra Wild Talent; snake'), (20, 'absentia; Capstone: omnikinesis')],
           items=[('[[Belt of Mighty Constitution]]', 'damage and DCs'), ('[[Esoteric Diadem]] (onyx)', 'void blast dice'),
                  ('[[Mithral]] chain shirt', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Emptiness is the weakest defense: flesh of stone arrives only at 16th.', 'Negative and void blasts do little to undead; stay with '
                 'gravity blast against them.', 'Void is from a Player Companion: confirm your table allows it.'],
           eitr=EITR_BLAST, ask=[ask['eitr']], classes=K)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Composite Blaster', rating=4, tags=['fire', 'earth', 'air', 'blaster'],
           pitch='Three elements, three big composites. Fire first, earth at 7th for magma blast (half bludgeoning, half fire, with both '
                 'elements\' infusions), air at 15th for plasma and sandstorm blast. Expanded Defense picks up flesh of stone at 8th.',
           online='7th (magma blast); strong at 8th (flesh of stone) and 16th (composite specialization).',
           round='Gather as a move action and fire a magma blast with burning or entangling: the composite\'s 2 burn falls to 1 with gathering, '
                 'to 0 with supercharge at 11th. Eruption against a group. From 15th, sandstorm with cyclone.',
           build=[('Race', '[[Human]] (+2 Con, a bonus feat).'),
                  ('Scores', 'Str 10, Dex 16, Con 19 (17 + 2), Int 11, Wis 14, Cha 7.'),
                  ('Elements', '[[Fire]], fire blast. [[Earth]] at 7th (earth blast, magma blast), [[Air]] at 15th (air blast, plasma blast, sandstorm blast).'),
                  ('Infusions', '[[Fan of Flames]], [[Extended Range]], [[Burning Infusion]], [[Eruption]], [[Wall]], [[Entangling Infusion]], '
                                '[[Explosion]], [[Cyclone]].'),
                  ('Utility', '[[Fire\'s Fury]], [[Heat Adaptation]], [[Flame Jet]], [[Expanded Defense]], [[Flame Jet, Greater|greater flame jet]], '
                              '[[Earth Walk]], [[Purging Flame]], [[From the Ashes]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (kinetic blast), [[Toughness]], [[Extra Wild Talent]], '
                            '[[Improved Initiative]], [[Improved Critical]], [[Iron Will]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); fire blast, fan of flames'), (2, 'searing flesh, fire\'s fury'),
                   (3, 'Weapon Focus (kinetic blast); extended range'), (4, 'heat adaptation; Con +1'), (5, 'Toughness; burning infusion'),
                   (6, 'flame jet'), (7, 'Extra Wild Talent (cold adaptation); expanded element earth: earth blast, magma blast'),
                   (8, 'expanded defense: flesh of stone'), (9, 'Improved Initiative; eruption'), (10, 'greater flame jet'),
                   (11, 'Improved Critical (kinetic blast); wall'), (12, 'earth walk'), (13, 'Iron Will; entangling infusion'), (14, 'purging flame'),
                   (15, 'Extra Wild Talent; expanded element air: plasma blast, sandstorm blast'), (16, 'trail of flames; composite specialization'),
                   (17, 'Extra Wild Talent; explosion'), (18, 'from the ashes'), (19, 'Extra Wild Talent; cyclone'), (20, 'tremorsense; Capstone: omnikinesis')],
           items=[('[[Belt of Mighty Constitution]]', 'damage and DCs'), ('[[Kineticist\'s Diadem]] (red)', 'fire blast dice: a composite with '
                  'fire counts'), ('[[Cloak of Resistance]]', 'saves'), ('[[Mithral]] chain shirt', 'AC')],
           weak=['Composites cost 2 burn before 16th: without gathering, you burn fast.', 'Expanded elements give talents 4 levels late, so your '
                 'earth and air talent picks stay small.'],
           eitr=EITR_BLAST, ask=[ask['eitr']], classes=K)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Kinetic Knight', rating=4, tags=['earth', 'melee', 'archetype'],
           pitch='Heavy armor, a shield and a sword made of stone. The [[Kinetic Knight]] gets kinetic blade free at 0 burn, blade rush at 3rd, a '
                 'tripping kinetic whip at 5th, blade whirlwind at 9th and whip hurricane at 11th, and wears full plate with an attuned shield that '
                 'doesn\'t stop gather power.',
           online='2nd (heavy armor and shields); strong at 5th (kinetic whip with reach) and 11th (whip hurricane).',
           round='Each round: kinetic whip as part of a full attack (whip damage is blast damage), then attacks of opportunity with Combat Reflexes '
                 'until your next turn. Against a crowd, blade whirlwind. Blade rush (swift from 13th) closes distance.',
           build=[('Race', '[[Human]] (+2 Con, a bonus feat).'),
                  ('Scores', 'Str 15, Dex 14, Con 19 (17 + 2), Int 11, Wis 13, Cha 7. Kinetic warrior uses Con in place of Int for combat feats.'),
                  ('Archetype', '[[Kinetic Knight]].'),
                  ('Elements', '[[Earth]], earth blast. Earth at 7th (metal blast, rare-metal infusion), [[Fire]] at 15th (fire blast, magma blast).'),
                  ('Infusions', 'Blade infusions are free from the archetype. Pick substances: [[Pushing Infusion]], [[Entangling Infusion]], '
                                '[[Rare-Metal Infusion]], [[Bowling Infusion]], [[Magnetic Infusion]], [[Burning Infusion]].'),
                  ('Utility', '[[Earth Walk]], [[Kinetic Cover]], [[Jagged Flesh]], [[Clockwork Heart]], [[Kinetic Form]] (Large: more whip reach), '
                              '[[Earth Climb]], [[Earth Glide]], [[Stone Sculptor]].'),
                  ('Feats', '[[Toughness]], [[Dodge]], [[Weapon Focus]] (kinetic blast), [[Combat Reflexes]], [[Shield Focus]], [[Power Attack]] '
                            '(ask your GM), [[Improved Critical]], [[Iron Will]], [[Lunge]].')],
           levels=[(1, 'Toughness, Dodge (human); kinetic blade (archetype), pushing infusion'), (2, 'earth walk; heavy armor, shields'),
                   (3, 'Weapon Focus (kinetic blast); blade rush (archetype), samurai resolve'), (4, 'flesh of stone (heavy armor and shield only), kinetic cover; Con +1'),
                   (5, 'Combat Reflexes; kinetic whip (archetype), entangling infusion'), (6, 'jagged flesh'),
                   (7, 'Shield Focus; expanded element earth: metal blast, tremorsense'), (8, 'clockwork heart'),
                   (9, 'Power Attack; blade whirlwind (archetype), rare-metal infusion'), (10, 'kinetic form'),
                   (11, 'Improved Critical (kinetic blast); whip hurricane (archetype), bowling infusion, greater resolve'), (12, 'earth climb'),
                   (13, 'Iron Will; magnetic infusion, swift blade rush'), (14, 'earth glide'), (15, 'Lunge; expanded element fire: magma blast'),
                   (16, 'stone sculptor'), (17, 'Extra Wild Talent; burning infusion'), (18, 'seismic master'), (19, 'Extra Wild Talent; flash infusion'),
                   (20, 'Capstone: omnikinesis')],
           items=[('[[Mithral]] full plate', 'heavy armor with a light penalty'), ('A heavy shield to attune', 'flesh of stone works only with it'),
                  ('[[Belt of Physical Perfection]]', 'Str to hit, Con to damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No ranged blast without a blade infusion: carry a crossbow (simple weapon).', 'Kinetic blade adds neither Strength nor elemental '
                 'overflow to damage.', 'Your elemental defense works only in heavy armor with an attuned shield.'],
           eitr='Power Attack and Dodge change: Power Attack becomes Risky Strike (free), Dodge and Mobility merge. Agree whether Risky Strike adds '
                'to kinetic blade damage. Weapon Focus (kinetic blast) needs a GM ruling.',
           ask=[ask['eitr'], ask['feats']], classes=K)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Blade Dancer', rating=3, tags=['water', 'melee'],
           pitch='A whip of water that reaches 10 ft. and lashes anyone who moves near you. Kinetic blade and kinetic whip with Weapon Finesse, '
                 'Combat Reflexes for attacks of opportunity, blade whirlwind and whip hurricane to hit every foe around you, and shroud of water '
                 'and kinetic healer to stay up.',
           online='1st (kinetic blade); strong at 9th (kinetic whip with Combat Reflexes) and 13th (whip hurricane).',
           round='Full attack with the kinetic whip (blast damage on every hit); the whip stays until your next turn, so you threaten 10 ft. and take '
                 'attacks of opportunity. In a crowd, blade whirlwind or whip hurricane.',
           build=[('Race', '[[Half-Elf]] (+2 Con).'),
                  ('Scores', 'Str 8, Dex 17, Con 19 (17 + 2), Int 10, Wis 14, Cha 7. Weapon Finesse for Dex to hit with a light blade.'),
                  ('Elements', '[[Water]], water blast. Water at 7th (cold blast, ice blast, waterdancer), [[Earth]] at 15th (mud blast).'),
                  ('Infusions', '[[Kinetic Blade]], [[Pushing Infusion]], [[Blade Rush]], [[Kinetic Whip]], [[Blade Whirlwind]], [[Whip Hurricane]], '
                                '[[Chilling Infusion]], [[Entangling Infusion]].'),
                  ('Utility', '[[Kinetic Healer]], [[Slick]], [[Healing Burst]], [[Kinetic Form]], [[Shimmering Mirage]], [[Suffocate]], '
                              '[[Waterdancer, Greater|greater waterdancer]], [[Expanded Defense]].'),
                  ('Feats', '[[Weapon Finesse]], [[Weapon Focus]] (kinetic blast), [[Combat Reflexes]], [[Dodge]], [[Mobility]], [[Improved '
                            'Critical]], [[Lunge]], [[Extra Wild Talent]], [[Toughness]], [[Iron Will]].')],
           levels=[(1, 'Weapon Finesse; water blast, kinetic blade'), (2, 'shroud of water, kinetic healer'), (3, 'Weapon Focus (kinetic blast); pushing infusion'),
                   (4, 'slick; Con +1'), (5, 'Combat Reflexes; blade rush'), (6, 'kinetic cover'), (7, 'Dodge; expanded element water: ice blast, waterdancer'),
                   (8, 'healing burst'), (9, 'Mobility; kinetic whip'), (10, 'kinetic form'), (11, 'Improved Critical (kinetic blast); blade whirlwind'),
                   (12, 'shimmering mirage'), (13, 'Lunge; whip hurricane'), (14, 'suffocate'), (15, 'Extra Wild Talent; expanded element earth: mud blast'),
                   (16, 'greater waterdancer'), (17, 'Toughness; chilling infusion'), (18, 'expanded defense: flesh of stone'), (19, 'Iron Will; entangling infusion'),
                   (20, 'kinetic revivification; Capstone: omnikinesis')],
           items=[('[[Belt of Mighty Constitution]]', 'blade damage and DCs'), ('[[Mithral]] chain shirt', 'AC with shroud of water'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Kinetic blade adds no Strength and no overflow damage; the diadem doesn\'t apply to it either.', 'A d8 kineticist in melee needs '
                 'shroud of water with burn in it every day.', 'Each blade or whip use is 1 to 4 burn before specialization: gather power whenever '
                 'you can.'],
           eitr='Weapon Finesse is removed (finesse weapons use Dex): agree whether a light kinetic blade counts, and spend the freed 1st-level '
                'feat on Toughness. Dodge and Mobility merge. Weapon Focus (kinetic blast) needs a GM ruling.',
           ask=[ask['eitr']], classes=K)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Elemental Ascetic', rating=4, tags=['water', 'melee', 'archetype'],
           pitch='A monk of the elements. The [[Elemental Ascetic]] gets Improved Unarmed Strike, kinetic fist at 0 burn and a flurry of blows with '
                 'fists that each carry blast damage, Wisdom to AC, and powerful fist to raise the fist dice. No ranged blasts at all.',
           online='1st (flurry with kinetic fist); strong at 5th (powerful fist d8s) and 13th (d12s).',
           round='Close in and flurry with kinetic fist every round; pay burn for powerful fist when a big foe is in reach. Kinetic healer between '
                 'fights.',
           build=[('Race', '[[Human]] (+2 Wis, a bonus feat).'),
                  ('Scores', 'Str 15, Dex 15, Con 15, Int 8, Wis 18 (16 + 2), Cha 7. Wisdom for AC and DCs; Con still adds to blast damage.'),
                  ('Archetype', '[[Elemental Ascetic]].'),
                  ('Elements', '[[Water]], water blast. Water at 7th (cold blast, ice blast, waterdancer), [[Earth]] at 15th (earth blast, mud blast).'),
                  ('Infusions', 'Kinetic fist is free. [[Pushing Infusion]], [[Kinetic Blade]], [[Chilling Infusion]], [[Entangling Infusion]], '
                                '[[Kinetic Whip]].'),
                  ('Utility', '[[Kinetic Healer]], [[Slick]], [[Waterdancer]], [[Healing Burst]], [[Kinetic Revivification]], [[Suffocate]], '
                              '[[Tidal Wave]].'),
                  ('Feats', '[[Dodge]], [[Toughness]], [[Weapon Focus]] (unarmed strike), [[Elemental Ki]] (ask your GM), [[Mobility]], '
                            '[[Improved Initiative]], [[Improved Critical]], [[Iron Will]], [[Lunge]].')],
           levels=[(1, 'Dodge, Toughness (human); Improved Unarmed Strike (archetype), kinetic fist, pushing infusion'),
                   (2, 'kinetic healer; Wis to AC'), (3, 'Weapon Focus (unarmed strike); kinetic blade'), (4, 'slick; Wis +1'),
                   (5, 'Elemental Ki (ask your GM); powerful fist d8'), (6, 'waterdancer'), (7, 'Mobility; expanded element water: ice blast, kinetic cover'),
                   (8, 'healing burst'), (9, 'Improved Initiative; powerful fist d10'), (10, 'greater waterdancer'),
                   (11, 'Improved Critical (unarmed strike); chilling infusion'), (12, 'kinetic revivification'), (13, 'Iron Will; powerful fist d12'),
                   (14, 'suffocate'), (15, 'Extra Wild Talent; expanded element earth: mud blast'), (16, 'earth walk'),
                   (17, 'Lunge; entangling infusion'), (18, 'tidal wave'), (19, 'Extra Wild Talent; kinetic whip'), (20, 'cryokinetic stasis; Capstone: omnikinesis')],
           items=[('[[Amulet of Mighty Fists]]', 'enhancement on every fist'), ('[[Headband of Inspired Wisdom]]', 'AC and DCs'),
                  ('[[Belt of Physical Perfection]]', 'Str to hit, Con to damage'), ('[[Bracers of Armor]]', 'AC without armor')],
           weak=['No ranged attack of any kind from the class: carry a sling.', 'No armor, no shield, no elemental defense: Wisdom and items carry '
                 'your AC.', 'Whether the ascetic\'s elemental flurry meets Elemental Ki\'s "flurry of blows class feature" is a GM call.'],
           eitr='Dodge and Mobility merge: one feat freed for Toughness or Improved Initiative earlier. Weapon Focus covers the close group (unarmed '
                'strike).',
           ask=[ask['feats']], classes=K, granted=['Improved Unarmed Strike'])

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Kinetic Chirurgeon', rating=4, tags=['water', 'healer', 'archetype'],
           pitch='The best healer a kineticist can be. The [[Kinetic Chirurgeon]] gets kinetic healer at 1st, a paladin mercy every other level, '
                 'extra healing dice, breath of life at 9th, swift self-healing at 13th and a double internal buffer for healing. It never uses '
                 'infusions, so its blast stays a plain single-target attack.',
           online='1st (kinetic healer); strong at 9th (breath of life through metahealer) and 13th.',
           round='Blast a single foe each round, and heal with a touch when someone drops. Hand the burn to the healed ally when you are near your '
                 'limit. Fill the doubled buffer every morning.',
           build=[('Race', '[[Human]] (+2 Con, a bonus feat, an extra talent every 6 levels).'),
                  ('Scores', 'Str 10, Dex 16, Con 19 (17 + 2), Int 11, Wis 14, Cha 7.'),
                  ('Archetype', '[[Kinetic Chirurgeon]]: pick mercies a paladin of your level could take (removing sickened, staggered, poisoned '
                                'and the like).'),
                  ('Elements', '[[Water]], water blast. Water at 7th (cold blast, ice blast), [[Aether]] at 15th (telekinetic blast, aetheric boost).'),
                  ('Utility', '[[Kinetic Healer]] (free), [[Slick]], [[Cold Adaptation]], [[Waterdancer]], [[Healing Burst]], [[Shimmering Mirage]], '
                              '[[Suffocate]], [[Cryokinetic Stasis]], [[Expanded Defense]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Toughness]], [[Weapon Focus]] (kinetic blast), [[Extra Wild Talent]], '
                            '[[Improved Initiative]], [[Iron Will]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); water blast, kinetic healer (archetype)'), (2, 'shroud of water, slick'),
                   (3, 'Toughness; first mercy'), (4, 'cold adaptation; Con +1'), (5, 'Weapon Focus (kinetic blast); metahealer: extra die'),
                   (6, 'waterdancer, healing buffer'), (7, 'Extra Wild Talent (kinetic cover); expanded element water: ice blast, icewalker'),
                   (8, 'healing burst'), (9, 'Improved Initiative; metahealer: breath of life'), (10, 'shimmering mirage'),
                   (11, 'Iron Will'), (12, 'suffocate'), (13, 'Extra Wild Talent; metahealer: swift self-healing'), (14, 'greater waterdancer'),
                   (15, 'Lightning Reflexes; expanded element aether: aetheric boost'), (16, 'cryokinetic stasis'),
                   (17, 'Extra Wild Talent; metahealer: two targets'), (18, 'tidal wave'), (19, 'Great Fortitude'),
                   (20, 'expanded defense: force ward; Capstone: omnikinesis')],
           items=[('[[Hollow Rod]]', 'three maximized heals a day'), ('[[Belt of Mighty Constitution]]', 'healing equals blast damage'),
                  ('[[Kineticist\'s Diadem]] (blue)', 'blast dice'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No infusions at all: no area damage, no control.', 'Every heal costs burn (yours or the ally\'s): the party must accept nonlethal '
                 'damage to be healed.'],
           eitr=EITR_BLAST, ask=[ask['eitr']], classes=K)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Overwhelming Soul', rating=3, tags=['fire', 'blaster', 'face', 'archetype'],
           pitch='A kineticist who never takes burn. The [[Overwhelming Soul]] uses Charisma for damage and DCs, adds Bluff and Diplomacy, and gets a '
                 'flat attack and damage bonus in place of elemental overflow. Every blast must cost 0 burn after gather power and infusion '
                 'specialization, so this path picks cheap infusions and gathers every turn.',
           online='3rd (overwhelming power); comfortable from 5th (infusion specialization makes 1-burn infusions free).',
           round='Gather as a move action and blast every round: a 1-burn infusion costs 0 with the gather. Before 5th, use the plain blast when '
                 'you need your move action. Talk before the fight starts.',
           build=[('Race', '[[Half-Elf]] (+2 Cha, +1/4 damage is lost with no overflow: take the hit point instead).'),
                  ('Scores', 'Str 8, Dex 16, Con 14, Int 10, Wis 9, Cha 19 (17 + 2).'),
                  ('Archetype', '[[Overwhelming Soul]].'),
                  ('Elements', '[[Fire]], fire blast. Fire at 7th (blue flame blast, usable after a full round of gathering), [[Air]] at 15th '
                               '(air blast, plasma blast).'),
                  ('Infusions', '[[Fan of Flames]], [[Extended Range]], [[Burning Infusion]], [[Flash Infusion]], [[Wall]], [[Eruption]], '
                                '[[Explosion]], [[Torrent]].'),
                  ('Utility', '[[Kinetic Awe]], [[Heat Adaptation]], [[Flame Jet]], [[Purifying Flames]], [[Flame Jet, Greater|greater flame jet]], '
                              '[[Trail of Flames]], [[Smoke Storm]], [[Air Cushion]], [[Wings of Air]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (kinetic blast), [[Extra Wild Talent]], [[Improved '
                            'Initiative]], [[Toughness]], [[Iron Will]], [[Improved Critical]].')],
           levels=[(1, 'Point-Blank Shot; fire blast, fan of flames'), (2, 'searing flesh, kinetic awe'), (3, 'Precise Shot; extended range, overwhelming power +1'),
                   (4, 'heat adaptation; Cha +1'), (5, 'Weapon Focus (kinetic blast); burning infusion'), (6, 'flame jet, one free burn reduction a day'),
                   (7, 'Extra Wild Talent (elemental whispers); expanded element fire: blue flame blast, fire sculptor'), (8, 'purifying flames'),
                   (9, 'Improved Initiative; flash infusion'), (10, 'greater flame jet'), (11, 'Toughness; wall'), (12, 'trail of flames'),
                   (13, 'Iron Will; torrent'), (14, 'smoke storm'), (15, 'Improved Critical (kinetic blast); expanded element air: plasma blast'),
                   (16, 'air cushion'), (17, 'Extra Wild Talent; explosion'), (18, 'wings of air'), (19, 'Extra Wild Talent; detonation'),
                   (20, 'celerity; Capstone: omnikinesis')],
           items=[('[[Headband of Alluring Charisma]]', 'damage and DCs'), ('[[Kineticist\'s Diadem]] (red)', 'fire blast dice'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Winged Boots]]', 'flight before 10th')],
           weak=['No burn means no elemental defense boosts and no big blasts on demand: you live on gather power.', 'Lower Con means fewer hit points '
                 'than other kineticists.', 'If you are forced to take burn (a failed gather), you gain a negative level instead.'],
           eitr=EITR_BLAST, ask=[ask['eitr']], classes=K)

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Esoteric Knight', rating=3, tags=['fire', 'prestige', 'multiclass'],
           pitch='A kineticist who trains like a fighter. Seven levels of kineticist (fire twice for blue flame blast), then ten of the [[Esoteric '
                 'Knight]]: full BAB, a bonus combat feat at every odd level with fighter-level prerequisites met by its levels, and psychic '
                 'esoterica paid for with burn. Every even Esoteric Knight level counts as a kineticist level for talents and burn per round.',
           online='8th (first bonus feat); strong at 12th (Weapon Specialization on the blast) and 16th (Greater Weapon Focus).',
           round='As the pyrokinetic: gather and blast, but with more feats on the blast (Weapon Focus, Weapon Specialization, Greater Weapon Focus) '
                 'and full BAB. Battle Mind gives a blast Point-Blank Shot and Precise Shot for 1 burn if you lack them.',
           build=[('Race', '[[Half-Orc]] (+2 Con).'),
                  ('Scores', 'Str 10, Dex 16, Con 19 (17 + 2), Int 11, Wis 14, Cha 7.'),
                  ('Classes', 'Kineticist 7, Esoteric Knight 10, kineticist 3. Effective kineticist level 15 at 20th for talents, blast level and '
                              'burn per round; blast damage, infusion specialization and supercharge follow your 10 real kineticist levels.'),
                  ('Elements', '[[Fire]], fire blast; fire again at 7th (blue flame blast).'),
                  ('Infusions', '[[Fan of Flames]], [[Extended Range]], [[Burning Infusion]], [[Eruption]], [[Flash Infusion]], [[Wall]], '
                                '[[Unraveling Infusion]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (kinetic blast), [[Toughness]]; bonus: [[Improved '
                            'Initiative]], [[Dodge]], Weapon Specialization (kinetic blast), [[Mobility]], Greater Weapon Focus (kinetic blast).')],
           levels=[(1, 'Point-Blank Shot; fire blast, fan of flames'), (2, 'searing flesh, fire\'s fury'), (3, 'Precise Shot; extended range'),
                   (4, 'heat adaptation; Con +1'), (5, 'Weapon Focus (kinetic blast); burning infusion'), (6, 'heat wave'),
                   (7, 'Toughness; expanded element fire: blue flame blast, eruption'), (8, 'Esoteric Knight 1: Improved Initiative (bonus); Con +1'),
                   (9, 'Iron Will; Esoteric Knight 2: Battle Mind, +1 kineticist level for talents (flame jet)'), (10, 'Esoteric Knight 3: Dodge (bonus)'),
                   (11, 'Improved Critical (kinetic blast); Esoteric Knight 4: an esoterica, flash infusion'),
                   (12, 'Esoteric Knight 5: Weapon Specialization (kinetic blast) (bonus); Con +1'), (13, 'Extra Wild Talent; Esoteric Knight 6: wall'),
                   (14, 'Esoteric Knight 7: Mobility (bonus)'), (15, 'Lightning Reflexes; Esoteric Knight 8: greater flame jet'),
                   (16, 'Esoteric Knight 9: Greater Weapon Focus (kinetic blast) (bonus); Con +1'), (17, 'Extra Wild Talent; Esoteric Knight 10: unraveling infusion'),
                   (18, 'kineticist 8: purging flame, infusion specialization 2'), (19, 'Extra Wild Talent; kineticist 9: maximize, explosion'),
                   (20, 'kineticist 10: from the ashes; Con +1')],
           items=[('[[Belt of Mighty Constitution]]', 'damage and DCs'), ('[[Kineticist\'s Diadem]] (red)', 'fire blast dice'),
                  ('[[Mithral]] chain shirt', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No capstone, and blast damage stays at kineticist level 10: 5d6 fire at 20th instead of 10d6 (UNVERIFIED blast rules).',
                 'No second expanded element, no supercharge, no metakinesis past maximize.', 'The Esoteric Knight text in the reference files is '
                 'cut off: check the full esoterica list with your GM.'],
           eitr=EITR_BLAST, ask=[ask['esoteric'], ask['eitr']], classes=[['Kineticist', 10], ['Esoteric Knight', 10]],
           multiclass='Kineticist 7 / Esoteric Knight 10 / Kineticist 3',
           sequence=[['Kineticist', 7], ['Esoteric Knight', 10], ['Kineticist', 3]])
