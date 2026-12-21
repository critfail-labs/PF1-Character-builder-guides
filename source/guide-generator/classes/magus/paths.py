"""Magus tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Magus: 3/4 BAB (+1 at 2nd, +5 at 7th, +6 at 8th, +8 at 11th, +9 at 12th, +11 at 15th, +12 at 16th, +13 at 18th). Feats at odd levels
(a human adds one at 1st); bonus feats (combat, item creation or metamagic) at 5th, 11th and 17th, written "bonus feat:" on the level
lines. Arcana at 3rd, 6th, 9th, 12th, 15th and 18th. Spells: 1st level from 1st, 2nd from 4th, 3rd from 7th, 4th from 10th, 5th from
13th, 6th from 16th. Ability increases at 4th, 8th, 12th, 16th and 20th. Every array was checked with tools/tools_pointbuy.py (25 points
before racial modifiers). Weapon Specialization and Greater Weapon Focus need fighter levels, which fighter training (half magus level,
from 10th) or the kensai and myrmidarch's fighter training (magus level –3, from 7th) supply: they are taken as bonus feats or marked
"(archetype ...)" because the generator does not model fighter training.
"""

M = [['Magus', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fourteen ways to play a magus, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, arcana, feats and spells, then a level table. Use it with the rated chapters: every '
        'name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Arcana are named on the level '
        'lines as plain text. The teal EitR line says what changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Shocking Grasp Crit-Fisher', rating=5, tags=['melee', 'striker', 'default'],
           pitch='The classic magus: a scimitar with Dex to damage, keen from the arcane pool, and an intensified [[Shocking Grasp]] on every '
                 'spell combat round. A keen scimitar threatens on 15 to 20, and a critical hit doubles the spell\'s dice as well as the blade\'s.',
           online='3rd (Dervish Dance and Arcane Accuracy); strong at 5th (keen) and 7th (intensified 7d6, haste); peaks at 12th with critical strike.',
           round='Before the fight: pool on the scimitar (keen from 5th, keen and flaming from 9th). Round 1: [[Shield]] or [[Mirror Image]] if foes '
                 'are not yet adjacent. Round 2+: spell combat. Cast [[Shocking Grasp]] defensively, deliver it with the free spellstrike attack, '
                 'then make your other attacks; a swift Arcane Accuracy when you need the hits.',
           build=[('Race', '[[Human]] (a bonus feat: Weapon Finesse and Combat Casting at 1st), or a [[Tiefling]] for Dex and Int.'),
                  ('Scores', 'Str 10, Dex 16, Con 14, Int 18 (16 + 2), Wis 10, Cha 10. Increases to Int and Dex. Put 1 rank a level into '
                             'Perform (dance) at 1st and 2nd for Dervish Dance.'),
                  ('Archetype', 'None, or [[Kensai]] (path 3) or [[Bladebound]] (path 5).'),
                  ('Traits', '[[Magical Lineage]] (Shocking Grasp: intensified in a 1st-level slot) and [[Reactionary]].'),
                  ('Arcana', '[[Arcane Accuracy]], [[Empowered Magic]], [[Hasted Assault]], [[Critical Strike]], [[Quickened Magic]], '
                             '[[Spell Shield]] (or Spell Shield early with Extra Arcana).'),
                  ('Feats', '[[Weapon Finesse]], [[Combat Casting]], [[Dervish Dance]], [[Intensified Spell]], [[Weapon Focus]], '
                            '[[Improved Initiative]], [[Extra Arcana]], [[Weapon Specialization]], [[Critical Focus]], [[Quicken Spell]].'),
                  ('Spells', '[[Shocking Grasp]], [[Shield]], [[Frigid Touch]], [[Mirror Image]], [[Haste]], [[Vampiric Touch]], '
                             '[[Dimension Door]], [[Corrosive Consumption]], [[Disintegrate]].')],
           levels=[(1, 'Weapon Finesse, Combat Casting (human); Shocking Grasp'), (2, 'Spellstrike'), (3, 'Dervish Dance; arcana: arcane accuracy'),
                   (4, 'Spell recall; Frigid Touch; Int +1'), (5, 'Intensified Spell; bonus feat: Weapon Focus (scimitar); pool adds keen'),
                   (6, 'Arcana: empowered magic'), (7, 'Improved Initiative; Haste; medium armor'), (9, 'Extra Arcana (spell shield); arcana: hasted assault'),
                   (10, 'Dimension Door; fighter training'), (11, 'Toughness; bonus feat: Weapon Specialization (scimitar)'),
                   (12, 'Arcana: critical strike'), (13, 'Critical Focus; Corrosive Consumption'), (15, 'Quicken Spell; arcana: quickened magic'),
                   (16, 'Disintegrate'), (17, 'Bleeding Critical; bonus feat: Greater Weapon Focus (scimitar)'), (19, 'Staggering Critical'),
                   (20, 'Capstone: true magus, or Perfect Body, Flawless Mind')],
           items=[('+1 [[Scimitar]]', 'the pool adds keen and flaming'), ('[[Mithral]] chain shirt, then breastplate', 'AC without losing Dex'),
                  ('[[Headband of Vast Intelligence]]', 'pool, DCs and Arcane Accuracy'), ('[[Belt of Incredible Dexterity]]', 'attack and damage'),
                  ('[[Pearl of Power]]', 'more shocking grasps'), ('[[Spellguard Bracers]]', 'concentration before 8th')],
           weak=['Low hit points in melee: keep Shield and Mirror Image up, and take Toughness.', 'Electricity-immune foes: carry [[Corrosive Touch]] '
                 'and [[Frigid Touch]].', 'Spell combat is a full-round action: once you move, you lose the round\'s spell and attacks.'],
           eitr='Weapon Finesse is removed, so the scimitar\'s Dex to hit depends on how EitR classes it, and Dervish Dance loses its Weapon Finesse '
                'prerequisite: agree with your GM that Dervish Dance works (Ask Your GM). Spend the freed 1st-level feat on Improved Initiative.',
           ask=[ask['eitr'], ask['dex']], classes=M)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Strength Blade', rating=4, tags=['melee', 'striker'],
           pitch='A longsword, Power Attack and medium armor from 7th: the simplest magus to run. You hit harder per swing than the Dex magus and '
                 'need fewer feats to get going, then teleport around the battlefield with the Dimensional feats.',
           online='3rd (Power Attack); strong at 7th (breastplate and haste); 15th to 19th with the Dimensional chain.',
           round='Round 1: pool on the longsword; [[Enlarge Person]] for reach if you lack a party buffer. Round 2+: spell combat with '
                 '[[Shocking Grasp]] or [[Frigid Touch]] and Power Attack on every swing. From 19th, Dimensional Dervish turns spell combat into '
                 'a full attack spread over several foes.',
           build=[('Race', '[[Human]] (+2 Str and a bonus feat) or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 16, Wis 10, Cha 8. Increases to Int and Str.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Magical Lineage]] (Shocking Grasp) and [[Armor Expert]].'),
                  ('Arcana', '[[Arcane Accuracy]], [[Spell Shield]], [[Hasted Assault]], [[Maximized Magic]], [[Quickened Magic]], [[Accurate Strike]].'),
                  ('Feats', '[[Combat Casting]], [[Improved Initiative]], [[Power Attack]], [[Intensified Spell]], [[Weapon Focus]], '
                            '[[Extra Arcana]], [[Weapon Specialization]], [[Critical Focus]], [[Dimensional Agility]], [[Dimensional Assault]], '
                            '[[Dimensional Dervish]].'),
                  ('Spells', '[[Shocking Grasp]], [[Enlarge Person]], [[Frigid Touch]], [[Bull\'s Strength]], [[Haste]], [[Force Punch]], '
                             '[[Dimension Door]], [[Wall of Force]], [[Chain Lightning]].')],
           levels=[(1, 'Combat Casting, Improved Initiative (human)'), (3, 'Power Attack; arcana: arcane accuracy'),
                   (5, 'Intensified Spell; bonus feat: Weapon Focus (longsword)'), (6, 'Arcana: spell shield'), (7, 'Extra Arcana; Haste; breastplate'),
                   (9, 'Toughness; arcana: hasted assault'), (10, 'Dimension Door'), (11, 'Quicken Spell; bonus feat: Weapon Specialization (longsword)'),
                   (12, 'Arcana: maximized magic'), (13, 'Critical Focus; heavy armor'), (15, 'Dimensional Agility; arcana: quickened magic'),
                   (17, 'Dimensional Assault; bonus feat: Greater Weapon Focus (longsword)'), (19, 'Dimensional Dervish'),
                   (20, 'Capstone: Legendary Blade or true magus')],
           items=[('+1 [[Longsword]]', 'keen, flaming, speed from the pool'), ('[[Mithral]] breastplate, then full plate', 'AC'),
                  ('[[Belt of Giant Strength]]', 'damage'), ('[[Headband of Vast Intelligence]]', 'pool and DCs'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Dex 12 means low AC until medium armor at 7th.', 'Power Attack doesn\'t add to the spell, only the weapon.',
                 'Dimensional Dervish needs [[Dimension Door]] slots: one cast per round.'],
           eitr='Power Attack is removed: Risky Strike is free at BAB +1 (from 2nd) but never adds to touch attacks. Take Improved Initiative at '
                '3rd instead.',
           ask=[ask['eitr']], classes=M)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Kensai', rating=5, tags=['melee', 'defense', 'crit'],
           pitch='A swordsman with no armor: Int to AC through canny defense, Weapon Focus free, perfect strike to maximize or multiply your '
                 'damage, and critical perfection at 9th, which lets magus level stand in for BAB on every critical feat. The best crit-fisher.',
           online='1st (canny defense); strong at 9th (Critical Focus) and 11th (Bleeding Critical, superior reflexes).',
           round='Round 1: pool on the scimitar (keen), Iaijutsu puts you first. Round 2+: spell combat with [[Shocking Grasp]]; on a confirmed '
                 'crit, spend 2 points for +1 multiplier (perfect strike) or use critical strike for a second spell.',
           build=[('Race', '[[Human]], or an [[Elf]] for Dex and Int (the Con penalty hurts with no armor).'),
                  ('Scores', 'Str 10, Dex 16, Con 12, Int 19 (17 + 2), Wis 10, Cha 10. Every increase to Int: it is AC, initiative and pool.'),
                  ('Archetype', '[[Kensai]], chosen weapon scimitar. No armor and one fewer spell a level.'),
                  ('Traits', '[[Magical Lineage]] (Shocking Grasp) and [[Killer]].'),
                  ('Arcana', '[[Arcane Accuracy]], [[Spell Shield]] (6th), no arcana at 9th, [[Critical Strike]], [[Quickened Magic]], [[Hasted Assault]].'),
                  ('Feats', 'Weapon Focus (scimitar) is free. [[Weapon Finesse]], [[Combat Casting]], [[Dervish Dance]], [[Intensified Spell]], '
                            '[[Arcane Strike]], [[Combat Reflexes]], [[Critical Focus]], [[Bleeding Critical]], [[Staggering Critical]].'),
                  ('Spells', '[[Shocking Grasp]], [[Shield]], [[Frigid Touch]], [[Mirror Image]], [[Haste]], [[Displacement]], [[Dimension Door]].')],
           levels=[(1, 'Weapon Finesse, Combat Casting (human); canny defense'), (3, 'Dervish Dance; arcana: arcane accuracy'),
                   (4, 'Perfect strike'), (5, 'Intensified Spell; bonus feat: Arcane Strike'), (6, 'Arcana: spell shield'),
                   (7, 'Combat Reflexes; iaijutsu; Haste'), (9, 'Critical Focus (critical perfection: magus level as BAB)'),
                   (11, 'Bleeding Critical; bonus feat: Weapon Specialization (scimitar); superior reflexes'), (12, 'Arcana: critical strike'),
                   (13, 'Staggering Critical; iaijutsu focus'), (15, 'Quicken Spell; arcana: quickened magic'),
                   (17, 'Sickening Critical; bonus feat: Greater Weapon Focus (scimitar)'), (19, 'Improved Initiative; iaijutsu master'),
                   (20, 'Weapon mastery (replaces true magus)')],
           items=[('+1 [[Scimitar]]', 'keen from the pool'), ('[[Headband of Vast Intelligence]]', 'AC through canny defense'),
                  ('[[Ring of Protection]]', 'AC with no armor'), ('[[Amulet of Natural Armor]]', 'AC'), ('[[Belt of Incredible Dexterity]]', 'damage')],
           weak=['No armor and one fewer spell a level: early levels are fragile.', 'Canny defense only with your chosen weapon in hand.',
                 'No improved spell recall or knowledge pool: fewer spells over a long day.'],
           eitr='Weapon Finesse is removed and Dervish Dance loses that prerequisite (Ask Your GM). The kensai\'s free Weapon Focus covers a whole '
                'weapon group.',
           ask=[ask['eitr'], ask['dex']], waived=['Critical Focus', 'Bleeding Critical', 'Staggering Critical', 'Sickening Critical'],
           granted=['Weapon Focus'], classes=M)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Hexcrafter', rating=4, tags=['melee', 'control'],
           pitch='Witch hexes on a sword arm. Misfortune and evil eye make one foe roll badly all fight, slumber ends fights against anything that '
                 'fails its save, and accursed strike delivers curse spells through your blade.',
           online='4th (the first hex); strong from 6th with two hexes and Accursed Hex.',
           round='Round 1: misfortune or evil eye on the main foe (a standard action), or slumber on a dangerous one. Round 2+: spell combat with '
                 '[[Shocking Grasp]]; a move action for cackle keeps the hex going if you take it.',
           build=[('Race', '[[Elf]] (Dex and Int) or [[Human]].'),
                  ('Scores', 'Str 10, Dex 18 (16 + 2), Con 12 (14 – 2), Int 18 (16 + 2), Wis 10, Cha 10.'),
                  ('Archetype', '[[Hexcrafter]] (replaces spell recall). Hexes use your magus level as witch level.'),
                  ('Traits', '[[Magical Lineage]] (Shocking Grasp) and [[Focused Mind]].'),
                  ('Hexes and arcana', 'Arcane accuracy (3rd); misfortune (4th); evil eye and slumber in place of the 6th and 9th arcana; '
                                       'accursed strike (12th) or a major hex such as agony; quickened magic (15th).'),
                  ('Feats', '[[Weapon Finesse]], [[Dervish Dance]], [[Intensified Spell]], [[Arcane Strike]], [[Accursed Hex]], [[Extra Hex]], '
                            '[[Riving Strike]], [[Weapon Focus]], [[Quicken Spell]], [[Dazing Spell]].'),
                  ('Spells', '[[Shocking Grasp]], [[Shield]], [[Frigid Touch]], [[Mirror Image]], [[Haste]], [[Slow]], curse spells added by the archetype.')],
           levels=[(1, 'Weapon Finesse; Shocking Grasp'), (3, 'Dervish Dance; arcana: arcane accuracy'), (4, 'Hex: misfortune'),
                   (5, 'Intensified Spell; bonus feat: Arcane Strike'), (6, 'Hex: evil eye (in place of an arcana)'), (7, 'Accursed Hex; Haste'),
                   (9, 'Extra Hex (cackle); hex: slumber'), (11, 'Riving Strike; bonus feat: Weapon Focus (scimitar)'),
                   (12, 'Arcana: accursed strike, or a major hex'), (13, 'Extra Arcana'), (15, 'Quicken Spell; arcana: quickened magic'),
                   (17, 'Extra Hex; bonus feat: Dazing Spell'), (18, 'Grand hex or another hex'), (19, 'Toughness')],
           items=[('+1 [[Scimitar]]', 'keen from the pool'), ('[[Headband of Vast Intelligence]]', 'hex DCs'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Pearl of Power]]', 'no spell recall, so recall spells this way')],
           weak=['No spell recall: fewer spells per day than a normal magus.', 'Most hexes work on a creature once a day, save or not (Accursed Hex '
                 'gives one retry).', 'Hexes that name witch features need a GM ruling.'],
           eitr='Weapon Finesse is removed and Dervish Dance loses that prerequisite (Ask Your GM). Hexes are unchanged.',
           ask=[ask['hexes'], ask['eitr'], ask['dex']], classes=M)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Bladebound', rating=4, tags=['melee', 'striker'],
           pitch='Your scimitar is alive. The black blade grows from +1 to +5 for free, has its own pool for bonus damage, and stacks with your '
                 'arcane pool enhancements, so you never buy a weapon. In return your own pool is smaller.',
           online='3rd (the black blade); strong at 9th (+3 blade, teleport blade) and 13th (+4).',
           round='Round 1: your pool on the blade for keen and flaming (the blade\'s own +1 to +5 is already there). Round 2+: spell combat; the '
                 'blade\'s strike (from its own pool) adds damage on key hits.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 10, Dex 16, Con 14, Int 18 (16 + 2), Wis 10, Cha 10.'),
                  ('Archetype', '[[Bladebound]], black blade a scimitar (one-handed slashing). Pool 1/3 level + Int.'),
                  ('Traits', '[[Magical Lineage]] (Shocking Grasp) and [[Bladed Magic]].'),
                  ('Arcana', 'No 3rd-level arcana; [[Arcane Accuracy]] (6th), [[Hasted Assault]], [[Critical Strike]], [[Quickened Magic]], [[Spell Shield]].'),
                  ('Feats', '[[Weapon Finesse]], [[Combat Casting]], [[Dervish Dance]], [[Intensified Spell]], [[Weapon Focus]], [[Extra Arcane Pool]], '
                            '[[Extra Arcana]], [[Weapon Specialization]], [[Critical Focus]], [[Quicken Spell]].'),
                  ('Spells', '[[Shocking Grasp]], [[Shield]], [[Frigid Touch]], [[Mirror Image]], [[Haste]], [[Vampiric Touch]], [[Dimension Door]].')],
           levels=[(1, 'Weapon Finesse, Combat Casting (human)'), (3, 'Dervish Dance; black blade'), (5, 'Intensified Spell; bonus feat: Weapon Focus (scimitar)'),
                   (6, 'Arcana: arcane accuracy'), (7, 'Extra Arcane Pool; Haste'), (9, 'Extra Arcana (spell shield); arcana: hasted assault; teleport blade'),
                   (11, 'Toughness; bonus feat: Weapon Specialization (scimitar)'), (12, 'Arcana: critical strike'), (13, 'Critical Focus'),
                   (15, 'Quicken Spell; arcana: quickened magic'), (17, 'Extra Arcane Pool; bonus feat: Greater Weapon Focus (scimitar)'),
                   (19, 'Improved Initiative'), (20, 'Capstone: true magus')],
           items=[('[[Mithral]] chain shirt, then breastplate', 'AC'), ('[[Headband of Vast Intelligence]]', 'a bigger pool'),
                  ('[[Belt of Incredible Dexterity]]', 'damage'), ('[[Cloak of Resistance]]', 'saves against the blade\'s ego')],
           weak=['A smaller arcane pool: fewer spell recalls.', 'The blade has an ego and a mission, and the GM can use them against you.',
                 'You can\'t improve the blade with Craft Magic Arms and Armor (official FAQ).'],
           eitr='Weapon Finesse is removed and Dervish Dance loses that prerequisite (Ask Your GM).',
           ask=[ask['blade'], ask['eitr'], ask['dex']], classes=M)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Myrmidarch Archer', rating=4, tags=['ranged', 'striker'],
           pitch='A bow magus who leans martial: ranged spellstrike at 4th, weapon training in bows, fighter level for feats from 7th, and armor '
                 'training. You lose some spells, the spell recall line and the later arcana.',
           online='4th (ranged spellstrike); strong at 7th (Weapon Specialization) and 11th (several rays through one full attack).',
           round='Round 1: a standard action [[Snowball]] or [[Scorching Ray]] delivered through an arrow (ranged spellstrike), then a move. From '
                 '11th: a full-round action to send several rays through a full attack. Plain full attacks with Rapid Shot and Manyshot otherwise. '
                 'Spell combat still needs a melee weapon.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 12, Dex 18 (16 + 2), Con 14, Int 16, Wis 10, Cha 8.'),
                  ('Archetype', '[[Myrmidarch]]. One fewer spell a level.'),
                  ('Traits', '[[Reactionary]] and [[Magical Lineage]] (Snowball).'),
                  ('Arcana', '[[Arcane Accuracy]] (3rd), [[Hasted Assault]] (9th), [[Quickened Magic]] (15th); 6th, 12th and 18th are weapon training.'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Weapon Focus]], [[Weapon Specialization]], '
                            '[[Manyshot]], [[Clustered Shots]], [[Intensified Spell]], [[Improved Critical]].'),
                  ('Spells', '[[Snowball]], [[Shield]], [[Scorching Ray]], [[Mirror Image]], [[Haste]], [[Ray of Exhaustion]], [[Dimension Door]], '
                             '[[Hellfire Ray]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); Snowball'), (3, 'Rapid Shot; arcana: arcane accuracy'), (4, 'Ranged spellstrike; Scorching Ray'),
                   (5, 'Deadly Aim; bonus feat: Weapon Focus (composite longbow)'), (6, 'Weapon training (bows)'),
                   (7, 'Weapon Specialization (composite longbow) (archetype fighter training: magus level –3); Haste'),
                   (8, 'Armor training'), (9, 'Manyshot; arcana: hasted assault'), (11, 'Clustered Shots; bonus feat: Intensified Spell; several rays per full attack'),
                   (13, 'Improved Initiative'), (15, 'Greater Weapon Focus (composite longbow) (archetype fighter training); arcana: quickened magic'),
                   (16, 'Hellfire Ray'), (17, 'Quicken Spell; bonus feat: Improved Critical (composite longbow)'), (19, 'Toughness'),
                   (20, 'Armor mastery: DR 5/– in armor')],
           items=[('[[Adaptive]] composite longbow', 'Str to damage'), ('[[Efficient Quiver]]', 'arrows'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('[[Bracers of Falcon\'s Aim]]', 'better crits'), ('[[Mithral]] breastplate', 'armor training lets you move')],
           weak=['Ranged spellstrike works only with single-target ranged touch spells (one ray at a time before 11th).', 'No spell combat with a bow.',
                 'One fewer spell a level and no spell recall.'],
           eitr='Deadly Aim is removed (Risky Strike is free but doesn\'t add to touch attacks), and Precise Shot comes before Point-Blank Shot.',
           ask=[ask['eitr'], ask['thirdparty']], classes=M)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Eldritch Archer', rating=5, tags=['ranged', 'striker'],
           pitch='Spell combat with a bow. You cast and full attack in the same round, and a ranged-attack spell rides on the first arrow, one ray '
                 'per arrow for multi-ray spells. It costs only counterstrike.',
           online='2nd (ranged spellstrike); strong at 7th (haste, intensified spells) and 8th (two attacks).',
           round='Round 1: pool on the bow. Round 2+: ranged spell combat: cast [[Snowball]] (or [[Scorching Ray]], one ray per arrow) and deliver '
                 'it with the free shot, then full attack with Rapid Shot. You can\'t trade attack penalty for concentration, so cast from a '
                 'distance where you don\'t need to cast defensively.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 12, Dex 18 (16 + 2), Con 14, Int 16, Wis 10, Cha 8.'),
                  ('Archetype', '[[Eldritch Archer]]. A bonded composite longbow; Perception as a class skill.'),
                  ('Traits', '[[Magical Lineage]] (Snowball) and [[Reactionary]].'),
                  ('Arcana', '[[Arcane Accuracy]], [[Empowered Magic]], [[Hasted Assault]], [[Maximized Magic]], [[Quickened Magic]], [[Spell Shield]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Weapon Focus]], [[Intensified Spell]], '
                            '[[Manyshot]], [[Clustered Shots]], [[Improved Critical]], [[Quicken Spell]].'),
                  ('Spells', '[[Snowball]], [[Shield]], [[Scorching Ray]], [[Mirror Image]], [[Haste]], [[Fly]], [[Dimension Door]], [[Disintegrate]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); Snowball'), (2, 'Ranged spellstrike'), (3, 'Rapid Shot; arcana: arcane accuracy'),
                   (4, 'Scorching Ray'), (5, 'Deadly Aim; bonus feat: Weapon Focus (composite longbow)'), (6, 'Arcana: empowered magic'),
                   (7, 'Intensified Spell; Haste'), (9, 'Manyshot; arcana: hasted assault'),
                   (11, 'Clustered Shots; bonus feat: Improved Critical (composite longbow)'), (12, 'Arcana: maximized magic'),
                   (13, 'Extra Arcana (spell shield)'), (15, 'Quicken Spell; arcana: quickened magic'), (16, 'Focusing spellstrike; Disintegrate'),
                   (17, 'Improved Initiative; bonus feat: Weapon Specialization (composite longbow)'), (19, 'Toughness'), (20, 'Capstone: true magus')],
           items=[('[[Adaptive]] composite longbow', 'your bonded bow'), ('[[Efficient Quiver]]', 'arrows'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('[[Headband of Vast Intelligence]]', 'pool and DCs'), ('[[Seeking]]', 'no miss chance from concealment')],
           weak=['No attack-for-concentration trade: casting in melee is risky.', 'Ranged spellstrike doesn\'t extend the spell\'s range.',
                 'The pool can\'t add keen (distance, nimble shot and returning instead).'],
           eitr='Deadly Aim is removed (Risky Strike is free but doesn\'t add to touch attacks), and Precise Shot comes before Point-Blank Shot.',
           ask=[ask['eitr'], ask['thirdparty']], classes=M)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Spire Defender', rating=3, tags=['melee', 'mobile'],
           pitch='An unarmored skirmisher who never stops moving: Combat Expertise and Dodge free at 1st, arcane augmentation for +5 to +10 on '
                 'Acrobatics, and a scimitar that strikes on the move.',
           online='5th (Mobility); strong at 7th (Spring Attack) and 11th.',
           round='Round 1: [[Shield]] or [[Blurred Movement]]; arcane augmentation on Acrobatics. Round 2+: spell combat when a foe is pinned '
                 'down; otherwise cast [[Shocking Grasp]], move with Spring Attack, and deliver it with the attack (official FAQ: cast, move, then '
                 'strike is legal).',
           build=[('Race', '[[Elf]] (the archetype\'s home; non-elves need GM approval).'),
                  ('Scores', 'Str 10, Dex 18 (16 + 2), Con 12 (14 – 2), Int 18 (16 + 2), Wis 10, Cha 10.'),
                  ('Archetype', '[[Spire Defender]]. No armor proficiency.'),
                  ('Traits', '[[Magical Lineage]] (Shocking Grasp) and [[Deft Dodger]].'),
                  ('Arcana', '[[Arcane Accuracy]], [[Spell Shield]], [[Prescient Defense]], [[Critical Strike]], [[Quickened Magic]], [[Hasted Assault]].'),
                  ('Feats', 'Combat Expertise and Dodge are free. [[Weapon Finesse]], [[Dervish Dance]], [[Mobility]], [[Intensified Spell]], '
                            '[[Spring Attack]], [[Extra Arcana]], [[Weapon Focus]], [[Critical Focus]], [[Quicken Spell]], [[Dimensional Agility]].'),
                  ('Spells', '[[Shocking Grasp]], [[Shield]], [[Blurred Movement]], [[Mirror Image]], [[Blur]], [[Displacement]], [[Haste]], '
                             '[[Dimension Door]].')],
           levels=[(1, 'Weapon Finesse; the archetype\'s two free feats'), (3, 'Dervish Dance; arcana: arcane accuracy'), (4, 'Arcane augmentation'),
                   (5, 'Mobility; bonus feat: Intensified Spell'), (6, 'Arcana: spell shield'), (7, 'Spring Attack; Haste'),
                   (9, 'Extra Arcana; arcana: prescient defense'), (11, 'Toughness; bonus feat: Weapon Focus (scimitar)'), (12, 'Arcana: critical strike'),
                   (13, 'Critical Focus'), (15, 'Quicken Spell; arcana: quickened magic'),
                   (17, 'Dimensional Agility; bonus feat: Weapon Specialization (scimitar)'), (19, 'Dimensional Assault')],
           items=[('[[Ring of Protection]]', 'AC with no armor'), ('[[Amulet of Natural Armor]]', 'AC'), ('[[Belt of Incredible Dexterity]]', 'AC and damage'),
                  ('[[Headband of Vast Intelligence]]', 'Spell Shield and Prescient Defense'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No armor: your AC is Dex, spells and rings.', 'Spring Attack and spell combat don\'t mix: you choose mobility or a full round.',
                 'A regional archetype: GM approval for non-elves.'],
           eitr='Combat Expertise is removed (Defensive Stance is free), Dodge and Mobility merge (a feat back at 5th), and Weapon Finesse is removed '
                '(Dervish Dance: Ask Your GM).',
           ask=[ask['regional'], ask['eitr'], ask['dex']], granted=['Combat Expertise', 'Dodge'], classes=M)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Eldritch Scion', rating=3, tags=['melee', 'spontaneous'],
           pitch='A spontaneous Charisma magus with a bloodrager bloodline. You know fewer spells but never prepare, and the eldritch pool fuels '
                 'both your bloodline powers and the arcane pool.',
           online='4th (the eldritch pool works as an arcane pool); strong at 8th (spell combat at any time).',
           round='Before 8th: a swift action and 1 eldritch point for mystical focus (2 rounds), which turns on spell combat and your bloodline '
                 'powers. Round 2+: spell combat. Metamagic makes a spontaneous spell a full-round action, so it won\'t fit spell combat; use '
                 'Quicken Spell or the metamagic arcana instead.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 8, Cha 16. Charisma replaces Intelligence for spells, the pool and arcana.'),
                  ('Archetype', '[[Eldritch Scion]], with a bloodrager bloodline (for example Draconic or Arcane). Bard spells per day and spells known.'),
                  ('Traits', '[[Reactionary]] and [[Armor Expert]].'),
                  ('Arcana', '[[Arcane Accuracy]] (Cha to hit), [[Spell Shield]], [[Hasted Assault]], [[Empowered Magic]], [[Quickened Magic]].'),
                  ('Feats', '[[Combat Casting]], [[Improved Initiative]], [[Power Attack]], [[Arcane Strike]], [[Weapon Focus]], [[Extra Arcana]], '
                            '[[Weapon Specialization]], [[Critical Focus]], [[Quicken Spell]], [[Extra Arcane Pool]].'),
                  ('Spells known', '[[Shocking Grasp]], [[Shield]], [[Frigid Touch]], [[Mirror Image]], [[Haste]], [[Vampiric Touch]], '
                                   '[[Dimension Door]].')],
           levels=[(1, 'Combat Casting, Improved Initiative (human); bloodline'), (3, 'Power Attack; arcana: arcane accuracy'), (4, 'Eldritch pool as arcane pool'),
                   (5, 'Arcane Strike; bonus feat: Weapon Focus (longsword)'), (6, 'Arcana: spell shield'), (7, 'Extra Arcana; bloodline spell'),
                   (8, 'Spell combat at any time'), (9, 'Toughness; arcana: hasted assault'), (11, 'Lunge; bonus feat: Weapon Specialization (longsword)'),
                   (13, 'Critical Focus'), (14, 'Improved spell combat'), (15, 'Quicken Spell; arcana: quickened magic'),
                   (17, 'Extra Arcane Pool; bonus feat: Greater Weapon Focus (longsword)'), (18, 'Greater spell combat'), (19, 'Iron Will')],
           items=[('+1 [[Longsword]]', 'the pool adds properties'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Runestone of Power]]', 'spontaneous spell recall'),
                  ('[[Mithral]] breastplate', 'AC')],
           weak=['Few spells known: pick one damage touch spell per level and buffs.', 'No intensified spells in spell combat (metamagic is a '
                 'full-round cast).', 'Spell combat improvements come late (14th and 18th).'],
           eitr='Power Attack is removed: Risky Strike is free at BAB +1 but never adds to touch attacks. Take Weapon Focus at 3rd instead.',
           ask=[ask['eitr']], classes=M)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Skirnir Shield-Vassal', rating=3, tags=['melee', 'defense'],
           pitch='The magus with a shield: a bonded shield, spellstrike through shield bashes, and the arcane pool on weapon and shield both. Spell '
                 'combat returns at 8th with the bonded shield. The tankiest magus.',
           online='3rd (arcane redoubt); strong at 8th (shielded spell combat).',
           round='Before 8th: cast [[Shocking Grasp]] and deliver it with a shield bash (spellstrike), or fight with sword and shield. From 8th: '
                 'spell combat with the bonded shield hand (you lose the shield\'s AC that round unless it is a buckler). Arcane redoubt adds your '
                 'shield bonus to touch AC.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 16, Wis 10, Cha 8.'),
                  ('Archetype', '[[Skirnir]]. One fewer spell a level; magus level counts as fighter level for shield feats.'),
                  ('Traits', '[[Armor Expert]] and [[Magical Lineage]] (Shocking Grasp).'),
                  ('Arcana', '[[Arcane Redoubt]], [[Arcane Accuracy]], [[Prescient Defense]], [[Arcane Redoubt, Greater]], [[Reflection]], [[Quickened Magic]].'),
                  ('Feats', '[[Improved Shield Bash]], [[Combat Casting]], [[Power Attack]], [[Shield Focus]], [[Intensified Spell]], [[Extra Arcana]], '
                            '[[Weapon Focus]], [[Critical Focus]], [[Quicken Spell]], [[Greater Shield Focus]].'),
                  ('Spells', '[[Shocking Grasp]], [[Enlarge Person]], [[Frigid Touch]], [[Mirror Image]], [[Haste]], [[Fly]], [[Stoneskin]].')],
           levels=[(1, 'Improved Shield Bash, Combat Casting (human); bonded shield'), (3, 'Power Attack; arcana: arcane redoubt'), (4, 'Shield pool'),
                   (5, 'Shield Focus; bonus feat: Intensified Spell'), (6, 'Arcana: arcane accuracy'), (7, 'Extra Arcana; spellshield; Haste'),
                   (8, 'Shielded spell combat'), (9, 'Toughness; arcana: prescient defense'), (11, 'Improved Initiative; bonus feat: Weapon Focus (longsword)'),
                   (12, 'Arcana: arcane redoubt, greater'), (13, 'Critical Focus; heavy armor'), (15, 'Quicken Spell; arcana: reflection'),
                   (17, 'Greater Shield Focus (archetype: magus level as fighter level for shield feats); bonus feat: Weapon Specialization (longsword)'),
                   (19, 'Lightning Reflexes')],
           items=[('+1 heavy shield, your bond', 'the pool enhances it'), ('+1 [[Longsword]]', 'the pool'), ('[[Mithral]] breastplate, then full plate', 'AC'),
                  ('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No spell combat until 8th.', 'One fewer spell a level and no spell recall.', 'The shield\'s AC drops on spell combat rounds unless it is a buckler.'],
           eitr='Power Attack is removed (Risky Strike is free). EitR\'s Shield Focus also adds +4 AC against ranged attacks.',
           ask=[ask['eitr']], classes=M)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Staff Magus', rating=3, tags=['melee', 'control'],
           pitch='A quarterstaff in one hand for spell combat (Quarterstaff Master free), then trips with spellstrike through Tripping Staff, a staff '
                 'that shields you from 7th, and magic staves as weapons from 10th.',
           online='7th (quarterstaff defense); strong at 11th (Tripping Staff: spellstrike on trips).',
           round='Round 1: pool on the staff (it raises quarterstaff defense too). Round 2+: spell combat one-handed; from 11th a trip attempt can '
                 'carry the spell.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 16, Wis 10, Cha 8.'),
                  ('Archetype', '[[Staff Magus]]. Simple weapons and light armor only.'),
                  ('Traits', '[[Magical Lineage]] (Shocking Grasp) and [[Reactionary]].'),
                  ('Arcana', '[[Arcane Accuracy]], [[Spell Shield]], [[Hasted Assault]], [[Critical Strike]], [[Quickened Magic]], [[Maneuver Mastery]] (trip).'),
                  ('Feats', 'Quarterstaff Master is free. [[Combat Casting]], [[Improved Initiative]], [[Power Attack]], [[Weapon Focus]], '
                            '[[Intensified Spell]], [[Combat Expertise]], [[Improved Trip]], [[Tripping Staff]], [[Tripping Twirl]].'),
                  ('Spells', '[[Shocking Grasp]], [[Shield]], [[Frigid Touch]], [[Mirror Image]], [[Haste]], [[Displacement]], [[Black Tentacles]].')],
           levels=[(1, 'Combat Casting, Improved Initiative (human); the archetype\'s free quarterstaff feat'), (3, 'Power Attack; arcana: arcane accuracy'),
                   (5, 'Weapon Focus (quarterstaff); bonus feat: Intensified Spell'), (6, 'Arcana: spell shield'), (7, 'Combat Expertise; quarterstaff defense; Haste'),
                   (9, 'Improved Trip; arcana: hasted assault'), (10, 'Staff weapon'), (11, 'Tripping Staff; bonus feat: Weapon Specialization (quarterstaff)'),
                   (12, 'Arcana: critical strike'), (13, 'Critical Focus'), (15, 'Quicken Spell; arcana: quickened magic'),
                   (17, 'Tripping Twirl; bonus feat: Greater Weapon Focus (quarterstaff)'), (19, 'Toughness')],
           items=[('+1 quarterstaff', 'the pool raises its AC bonus too'), ('[[Mithral]] chain shirt', 'light armor only'),
                  ('[[Belt of Giant Strength]]', 'damage'), ('[[Headband of Vast Intelligence]]', 'pool and DCs')],
           weak=['Light armor only for life: AC lags.', 'Tripping Staff and Tripping Twirl come late and need Combat Expertise.',
                 'Quarterstaff Master works only in light or no armor.'],
           eitr='Power Attack, Combat Expertise and Improved Trip are removed (Deft Maneuvers covers trips): Tripping Staff\'s chain needs a GM '
                'ruling. Ask Your GM.',
           ask=[ask['eitr']], granted=['Quarterstaff Master'], classes=M)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Ray Magus', rating=4, tags=['melee', 'striker'],
           pitch='Close range at 3rd turns rays into melee touch spells, so spellstrike carries [[Scorching Ray]], [[Ray of Exhaustion]], '
                 '[[Disintegrate]] and [[Hellfire Ray]]. Big single-target damage through the blade, with spell penetration to make it stick.',
           online='4th (Scorching Ray through spellstrike); strong at 16th (Disintegrate).',
           round='Round 2+: spell combat with a ray delivered as a melee touch through the scimitar. Only one ray of a multi-ray spell is delivered, '
                 'so pick single-ray spells as you level.',
           build=[('Race', '[[Elf]] (Dex and Int).'),
                  ('Scores', 'Str 10, Dex 18 (16 + 2), Con 12 (14 – 2), Int 18 (16 + 2), Wis 10, Cha 10.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Magical Lineage]] (Scorching Ray) and [[Reactionary]].'),
                  ('Arcana', '[[Close Range]] (3rd), [[Arcane Accuracy]], [[Hasted Assault]], [[Critical Strike]], [[Quickened Magic]], [[Maximized Magic]].'),
                  ('Feats', '[[Weapon Finesse]], [[Dervish Dance]], [[Weapon Focus]], [[Spell Penetration]], [[Extra Arcana]], '
                            '[[Greater Spell Penetration]], [[Quicken Spell]], [[Critical Focus]].'),
                  ('Spells', '[[Shocking Grasp]], [[Shield]], [[Scorching Ray]], [[Mirror Image]], [[Ray of Exhaustion]], [[Haste]], [[Dimension Door]], '
                             '[[Disintegrate]], [[Hellfire Ray]].')],
           levels=[(1, 'Weapon Finesse; Shocking Grasp'), (3, 'Dervish Dance; arcana: close range'), (4, 'Scorching Ray'),
                   (5, 'Toughness; bonus feat: Weapon Focus (scimitar)'), (6, 'Arcana: arcane accuracy'), (7, 'Spell Penetration; Ray of Exhaustion'),
                   (9, 'Extra Arcana (spell shield); arcana: hasted assault'), (11, 'Greater Spell Penetration; bonus feat: Quicken Spell'),
                   (12, 'Arcana: critical strike'), (13, 'Critical Focus'), (15, 'Improved Initiative; arcana: quickened magic'),
                   (16, 'Disintegrate'), (17, 'Bleeding Critical; bonus feat: Weapon Specialization (scimitar)'), (18, 'Arcana: maximized magic'),
                   (19, 'Lightning Reflexes')],
           items=[('+1 [[Scimitar]]', 'keen from the pool'), ('[[Headband of Vast Intelligence]]', 'pool and DCs'), ('[[Belt of Incredible Dexterity]]', 'damage'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Only one ray per multi-ray spell through spellstrike.', 'Many rays allow spell resistance: Spell Penetration matters.',
                 'The elf\'s Con penalty on a d8 front-liner.'],
           eitr='Weapon Finesse is removed and Dervish Dance loses that prerequisite (Ask Your GM).',
           ask=[ask['eitr'], ask['dex']], classes=M)

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Iron-Ring Striker', rating=3, tags=['melee', 'maneuvers'],
           pitch='An unarmed magus who trips and bull rushes with a spell riding on the maneuver. Monk unarmed damage, a maneuver feat with no '
                 'prerequisites at 5th, and from 7th the power to burn a spell to count as a much larger creature for maneuvers.',
           online='5th (the free maneuver feat); strong at 7th (spell maneuvers and empower combat).',
           round='Round 1: pool on your unarmed strikes; burn a spell for empower combat against a big foe. Round 2+: spell combat with your fists; '
                 'deliver [[Shocking Grasp]] or [[Force Punch]] as part of a trip or bull rush (spell maneuvers, light or no armor).',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 16, Wis 10, Cha 8.'),
                  ('Archetype', '[[Iron-Ring Striker]]. Simple weapons only, one fewer spell a level, light armor for life.'),
                  ('Traits', '[[Magical Lineage]] (Shocking Grasp) and [[Reactionary]].'),
                  ('Arcana', '[[Arcane Accuracy]], [[Maneuver Mastery]] (trip), [[Hasted Assault]], [[Critical Strike]], [[Quickened Magic]], [[Spell Shield]].'),
                  ('Feats', 'Improved Unarmed Strike is free. [[Combat Casting]], [[Improved Initiative]], [[Power Attack]], [[Intensified Spell]], '
                            '[[Extra Arcana]], [[Weapon Focus]], [[Weapon Specialization]], [[Critical Focus]], [[Quicken Spell]].'),
                  ('Spells', '[[Shocking Grasp]], [[Shield]], [[Frigid Touch]], [[Mirror Image]], [[Haste]], [[Force Punch]], [[Black Tentacles]].')],
           levels=[(1, 'Combat Casting, Improved Initiative (human); unarmed spellstrike'), (3, 'Power Attack; arcana: arcane accuracy'),
                   (5, 'Intensified Spell; bonus feat: Improved Trip (no prerequisites for this archetype)'), (6, 'Arcana: maneuver mastery (trip)'),
                   (7, 'Extra Arcana (spell shield); empower combat and spell maneuvers; Haste'), (9, 'Weapon Focus (unarmed strike); arcana: hasted assault'),
                   (11, 'Toughness; bonus feat: Weapon Specialization (unarmed strike)'), (12, 'Arcana: critical strike'), (13, 'Critical Focus'),
                   (15, 'Quicken Spell; arcana: quickened magic'), (16, 'Reflexive spell maneuver'),
                   (17, 'Extra Arcana; bonus feat: Greater Weapon Focus (unarmed strike)'), (19, 'Iron Will')],
           items=[('[[Mithral]] chain shirt', 'light armor keeps spell maneuvers working'), ('[[Belt of Giant Strength]]', 'CMB and damage'),
                  ('[[Headband of Vast Intelligence]]', 'pool and DCs'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Light armor only, one fewer spell a level, no knowledge pool or counterstrike.', 'Big foes resist maneuvers: empower combat costs a spell.',
                 'Unarmed strikes need the pool for magic and DR.'],
           eitr='Improved Unarmed Strike, Improved Trip and Power Attack are removed. Read the archetype\'s grants as Unarmed Combatant and Deft '
                'Maneuvers (Ask Your GM); Risky Strike is free.',
           ask=[ask['eitr']], granted=['Improved Unarmed Strike'], classes=M)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Hidden Order Knight Signifer', rating=3, tags=['melee', 'multiclass'],
           pitch='Seven magus levels, then the Hidden Order Knight Signifer for ten. Every signifer level advances your magus spells, so you reach 6th-level '
                 'magus spells on time while gaining arcane armor expertise and the signifer\'s mask and aura. You give up the later arcana and '
                 'bonus feats.',
           online='7th (entry); the signifer adds its own features from 8th.',
           round='As the Strength blade: spell combat with [[Shocking Grasp]] or [[Frigid Touch]] and Power Attack. Your spell combat stays at the '
                 'magus 7 level of improvement until you return to magus at 18th.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 16, Wis 10, Cha 8.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Armor Expert]] and [[Magical Lineage]] (Shocking Grasp).'),
                  ('Arcana', '[[Arcane Accuracy]] (3rd), [[Spell Shield]] (6th), [[Hasted Assault]] at magus 9.'),
                  ('Feats', '[[Combat Casting]], [[Improved Initiative]], [[Power Attack]], [[Arcane Armor Training]], [[Intensified Spell]], '
                            '[[Extra Arcana]], [[Arcane Armor Mastery]], [[Quicken Spell]], [[Critical Focus]].'),
                  ('Spells', '[[Shocking Grasp]], [[Frigid Touch]], [[Haste]], [[Dimension Door]], [[Wall of Force]], [[Chain Lightning]].')],
           levels=[(1, 'Magus 1: Combat Casting, Improved Initiative (human)'), (3, 'Magus 3: Power Attack'), (5, 'Magus 5: Arcane Armor Training; bonus feat: Intensified Spell'),
                   (7, 'Magus 7: Extra Arcana; medium armor; 3rd-level spells. Intimidate 2, Knowledge (planes) 5 and Spellcraft 5 ranks'),
                   (8, 'Hidden Order Knight Signifer 1'), (9, 'Toughness'), (11, 'Arcane Armor Mastery'), (13, 'Quicken Spell'), (15, 'Spell Penetration'),
                   (17, 'Hidden Order Knight Signifer 10; Critical Focus'), (18, 'Magus 8: improved spell combat'), (19, 'Magus 9: Dimensional Agility; arcana: hasted assault'),
                   (20, 'Magus 10. Caster level 20.')],
           items=[('+1 [[Longsword]]', 'the pool'), ('[[Mithral]] breastplate', 'AC'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Headband of Vast Intelligence]]', 'DCs')],
           weak=['You stop at magus 10: no improved spell recall, greater spell combat, counterstrike or capstone, and only four arcana.',
                 'A lawful Hidden Order Knight order, with its own duties.', 'BAB stays at 3/4 through the signifer levels.'],
           eitr='Power Attack is removed (Risky Strike is free). Arcane Armor Training is unchanged.',
           multiclass='Magus 7, Hidden Order Knight Signifer 10, magus 3. Lawful, Hidden Order Knight membership, Arcane Armor Training, Intimidate 2, Knowledge '
                      '(planes) 5 and Spellcraft 5 ranks by 7th.',
           ask=[ask['regional'], ask['eitr']],
           classes=[['Magus', 10], ['Hidden Order Knight Signifer', 10]],
           sequence=[['Magus', 7], ['Hidden Order Knight Signifer', 10], ['Magus', 3]])
