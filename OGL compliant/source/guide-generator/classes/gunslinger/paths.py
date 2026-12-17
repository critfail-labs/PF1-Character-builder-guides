"""Gunslinger tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Gunslinger: full BAB (+6 at 6th, +11 at 11th, +16 at 16th). Feats at odd levels (a human adds one at 1st); a combat or grit bonus feat at
4th, 8th, 12th, 16th and 20th, marked (B); Gunsmithing free at 1st. Deeds at 1st, 3rd, 7th, 11th, 15th and 19th; gun training at 5th, 9th,
13th and 17th; ability increases at 4th, 8th, 12th, 16th and 20th. Arrays are 25-point buy before racial modifiers; the build checks every
array and every feat's prerequisites by level. Archetype facts are from each archetype's text in builder-ref.
"""

G = [['Gunslinger', 20]]

STD = 'Str 10, Dex 19 (17 + 2), Con 14, Int 12, Wis 14, Cha 10.'


def build_paths(g, ask):
    E = ask['eitr']
    RR = (f'Rapid Reload has no firearm version under EitR: agree it takes the firearms group (Ask Your GM #{E}), or reload as a move action '
          f'with cartridges until lightning reload at 11th.')
    c = g.chapter('Build Paths', 'Fourteen ways to play a gunslinger, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, gun, feats and items, then a level table and a line on what the Gambit house rules '
        'change. Use it with the rated chapters: every name links to its rating. Paths assume 25-point buy and official rules; scores include '
        'racial modifiers. (B) marks a combat or grit bonus feat. The teal EitR line says what changes with The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Pistolero', rating=5, tags=['pistol', 'striker', 'default'],
           pitch='The default gunslinger: one pistol, a free-action reload, and a full attack against touch AC every round from 20 ft. Up close '
                 'and deadly adds precision dice to every hit, and pistol training adds Dex plus a growing bonus to damage.',
           online='1st (Rapid Reload, up close and deadly); strong at 5th (pistol training) and 7th (targeting).',
           round='Round 1: gunslinger initiative (+2) usually puts you first; close to within 20 ft. Round 2+: full attack '
                 'with Rapid Shot, reloading each shot as a free action with paper cartridges. Spend grit on up close and deadly for damage or on '
                 'targeting (legs or arms) when one foe matters most.',
           build=[('Race', '[[Human]] (a bonus feat and +1/4 grit favored class bonus), or a [[Half-Elf]].'),
                  ('Scores', STD + ' Every increase to Dex.'),
                  ('Archetype', '[[Pistolero]]: up close and deadly, twin shot knockdown, pistol training. Deadeye arrives at 7th.'),
                  ('Gun', '[[Pistol]] with [[Alchemical cartridge (paper, bullet or pellet)|paper cartridges]]; a [[Revolver]] where advanced firearms exist.'),
                  ('Feats', 'The pistol column of the feat plans: [[Rapid Reload]], [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], '
                            '[[Deadly Aim]], [[Extra Grit]], [[Weapon Focus]], [[Snap Shot]], [[Signature Deed]], [[Impressive Grit]].'),
                  ('Traits', '[[Reactionary]] and [[Just Like New]].'),
                  ('At the Gambit', 'HOUSE RULE (R0002): a revolver costs 400 gp, so buy one at 2nd or 3rd and keep the battered pistol as a backup.')],
           levels=[(1, 'Rapid Reload (pistol), Point-Blank Shot (human); up close and deadly 1d6'), (3, 'Precise Shot; gunslinger initiative'),
                   (4, '(B) Rapid Shot; Dex +1'), (5, 'Deadly Aim; pistol training, up close and deadly 2d6'),
                   (7, 'Extra Grit; deadeye, targeting, dead shot'), (8, '(B) Weapon Focus (pistol)'), (9, 'Snap Shot; pistol training +1'),
                   (11, 'Signature Deed (targeting); twin shot knockdown, lightning reload'), (12, '(B) Improved Critical (pistol)'),
                   (13, 'Clustered Shots'), (15, 'Impressive Grit (targeting); evasive, up close and deadly 4d6'),
                   (16, '(B) Improved Snap Shot'), (17, 'Iron Will'), (19, 'Extra Grit; cheat death'),
                   (20, '(B) Critical Focus; capstone: Personal Armory or Perfect Body, Flawless Mind')],
           items=[('+1 [[Reliable]] pistol', 'back to misfire 1 with cartridges'), ('[[Belt of Incredible Dexterity]]', 'attack, damage, AC'),
                  ('[[Distance]]', 'touch AC to 40 ft.'), ('[[Endless Bandolier]]', 'cartridges and spare guns'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['20-ft. range: you fight near the front line with light armor. Keep [[Gunslinger\'s Dodge]]-style escapes and a good AC.',
                 'Up close and deadly is precision damage: oozes, elementals and undead with immunity ignore it.',
                 'Shooting in melee provokes, and Snap Shot covers only attacks of opportunity: step away before a full attack.'],
           eitr=RR + ' Deadly Aim is removed (Risky Strike is free; whether it works on gun shots is Ask Your GM), and Precise Shot comes before Point-Blank Shot.',
           ask=[E, ask['deadly']], classes=G)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Musket Master', rating=5, tags=['musket', 'sniper'],
           pitch='A musket that reloads as fast as a pistol: fast musket at 3rd plus paper cartridges and the free Rapid Reload give a free-action '
                 'reload, so you full attack with a d12 gun from 40 ft. away, and musket training adds Dex plus a growing bonus to damage.',
           online='3rd (fast musket: free-action reloads); strong at 5th (musket training) and 7th (targeting from 40 ft.).',
           round='Round 1: steady aim (a move action, +10 ft. range) if you start far away, or a full attack if you are within 40 ft. Round 2+: '
                 'full attack with Rapid Shot. Deadeye for long shots; targeting the wings of a flier or the legs of a charger.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', STD),
                  ('Archetype', '[[Musket Master]]. It combines with [[Thronewarden]] (no shared features) for a surprise-round sniper.'),
                  ('Gun', '[[Musket]], later a [[Double-barreled musket]]; a [[Rifle]] (80 ft.) where advanced firearms exist.'),
                  ('Feats', 'The musket column of the feat plans: [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], '
                            '[[Extra Grit]], [[Weapon Focus]], [[Clustered Shots]], [[Signature Deed]], [[Bullseye Shot]], [[Impressive Grit]].'),
                  ('Traits', '[[Reactionary]] and [[Black Powder Fortune]].'),
                  ('At the Gambit', 'HOUSE RULE (R0002): the rifle costs 500 gp: twice the musket\'s range and misfire 1. Musket training covers '
                                    'every two-handed firearm.')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); Rapid Reload (archetype); steady aim'),
                   (3, 'Rapid Shot; fast musket: a free-action reload with paper cartridges'), (4, '(B) Deadly Aim'),
                   (5, 'Extra Grit; musket training'), (7, 'Weapon Focus (musket); targeting, dead shot'), (8, '(B) Clustered Shots'),
                   (9, 'Improved Initiative; musket training +1'), (11, 'Signature Deed (targeting); lightning reload'),
                   (12, '(B) Improved Critical (musket)'), (13, 'Bullseye Shot'), (15, 'Impressive Grit (targeting); evasive'),
                   (16, '(B) Critical Focus'), (17, 'Extra Grit'), (19, 'Iron Will; cheat death'), (20, '(B) Snap Shot; capstone')],
           items=[('+1 [[Reliable]] musket', 'misfire 1-2 becomes 1'), ('[[Far-Reaching Sight]]', 'touch AC at any range'),
                  ('[[Deadshot Vest]]', 'cheaper deadeye'), ('[[Belt of Incredible Dexterity]]', 'attack, damage, AC'), ('[[Seeking]]', 'concealment')],
           weak=['One-handed guns need a feat as written (moot at the Gambit).', 'A musket is heavy and slow before 3rd: one shot a round at 1st and 2nd.',
                 'No gunslinger\'s dodge: protect yourself with distance and cover.'],
           eitr=RR + ' The musket master\'s own Rapid Reload (muskets) is a class feature and still works. Deadly Aim is removed (Risky Strike is free).',
           ask=[E], granted=['Rapid Reload'], classes=G)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Mysterious Stranger', rating=5, tags=['pistol', 'striker', 'face'],
           pitch='Charisma does everything: grit, focused aim (your Cha modifier on every firearm damage roll for a swift action and 1 grit) and '
                 'the face skills. With Signature Deed at 11th, focused aim costs nothing once a round, so Dex and Cha both add to every shot.',
           online='1st (focused aim); strong at 9th (gun training returns) and 11th (Signature Deed makes focused aim free).',
           round='Round 1: act first and close in. Round 2+: swift action focused aim, then a full attack with Rapid Shot. Dead shot multiplies '
                 'focused aim by your hits against high hardness or DR. Clipping shot at 11th turns a miss into half damage.',
           build=[('Race', '[[Human]], or a [[Fetchling]] or [[Ifrit]] (Dex and Cha) with your GM\'s OK.'),
                  ('Scores', 'Str 8, Dex 19 (17 + 2), Con 14, Int 11, Wis 8, Cha 16. Increases to Dex and Cha in turn.'),
                  ('Archetype', '[[Mysterious Stranger]]; it combines with [[Black Powder Vaulter]] (path 7).'),
                  ('Gun', '[[Pistol]] with paper cartridges, or a [[Revolver]].'),
                  ('Feats', 'The Mysterious Stranger column of the feat plans, with [[Signature Deed]] on focused aim at 11th and [[Fabulist]] if '
                            'your table rewards tall tales.'),
                  ('Traits', '[[Reactionary]] and [[Indomitable Faith]].'),
                  ('At the Gambit', 'HOUSE RULE (R0002): take the human or fetchling +1/4 grit favored class bonus. A revolver at 400 gp.')],
           levels=[(1, 'Rapid Reload (pistol), Point-Blank Shot (human); focused aim'), (3, 'Precise Shot; gunslinger initiative'),
                   (4, '(B) Rapid Shot'), (5, 'Deadly Aim; stranger\'s fortune'), (7, 'Extra Grit; targeting, dead shot'),
                   (8, '(B) Weapon Focus (pistol)'), (9, 'Snap Shot; gun training (pistol)'), (11, 'Signature Deed (focused aim); clipping shot'),
                   (12, '(B) Clustered Shots'), (13, 'Improved Critical (pistol)'), (15, 'Impressive Grit (dead shot); evasive'),
                   (16, '(B) Critical Focus'), (17, 'Toughness'), (19, 'Extra Grit'), (20, '(B) Improved Snap Shot; capstone')],
           items=[('[[Headband of Alluring Charisma]]', 'grit and damage'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('+1 [[Reliable]] pistol', 'fewer misfires'), ('[[Cloak of Resistance]]', 'saves'), ('[[Gunman\'s Duster]]', 'more grit')],
           weak=['No nimble: lucky boosts Will instead, so your AC is lower than other gunslingers\'.',
                 'Two key scores leave Con and Wis thin: Perception and Will (lucky helps) suffer.',
                 'Focused aim needs a swift action and grit until 11th.'],
           eitr=RR + ' Deadly Aim is removed (Risky Strike is free).',
           ask=[E], classes=G)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Trick Shot', rating=4, tags=['pistol', 'control'],
           pitch='No archetype, a big grit pool and every deed: targeting knocks foes prone, disarms casters and confuses brutes, startling shot '
                 'sets up the rogue, and menacing shot frightens a room. Two Extra Grit feats and Signature Deed keep the grit flowing.',
           online='7th (targeting); strong at 11th (Signature Deed) and 15th (Impressive Grit, menacing shot, evasive).',
           round='Round 1: act first. Round 2+: targeting (arms on a caster or a two-handed fighter, legs on a charger, wings on a flier), or a full '
                 'attack when the foe is ordinary. Startling shot costs no grit: use it to hand an ally a flat-footed target.',
           build=[('Race', '[[Half-Elf]] (+2 Dex, +1/4 grit) or [[Human]].'),
                  ('Scores', 'Str 8, Dex 19 (17 + 2), Con 14, Int 10, Wis 16, Cha 9. Increases to Dex and Wis.'),
                  ('Archetype', 'None: you keep every deed. [[Thronewarden]] adds surprise-round control.'),
                  ('Gun', '[[Pistol]], then a [[Double-barreled pistol]] or [[Revolver]].'),
                  ('Feats', '[[Rapid Reload]], [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], two [[Extra Grit]], [[Deadly Aim]], '
                            '[[Signature Deed]], [[Impressive Grit]].'),
                  ('Traits', '[[Reactionary]] and [[Armed Grit]].'),
                  ('At the Gambit', 'HOUSE RULE (R0002): human or half-elf grit favored class bonus. Grit matters more than damage here.')],
           levels=[(1, 'Rapid Reload (pistol); deadeye, gunslinger\'s dodge, quick clear'), (3, 'Point-Blank Shot; gunslinger initiative'),
                   (4, '(B) Precise Shot'), (5, 'Rapid Shot; gun training (pistol)'), (7, 'Extra Grit; targeting, startling shot'),
                   (8, '(B) Deadly Aim'), (9, 'Extra Grit'), (11, 'Signature Deed (targeting); lightning reload'),
                   (12, '(B) Weapon Focus (pistol)'), (13, 'Snap Shot'), (15, 'Impressive Grit (targeting); menacing shot, evasive'),
                   (16, '(B) Clustered Shots'), (17, 'Iron Will'), (19, 'Improved Critical (pistol); stunning shot'),
                   (20, '(B) Critical Focus; true grit (targeting, menacing shot)')],
           items=[('[[Headband of Inspired Wisdom]]', 'grit and deed DCs'), ('[[Ring of Grit Mastery]]', 'stored grit'),
                  ('+1 [[Reliable]] pistol', 'fewer misfires'), ('[[Belt of Incredible Dexterity]]', 'attack and AC')],
           weak=['Less damage than the archetype paths.', 'Targeting fails against creatures immune to sneak attacks (and legs against four-legged '
                 'or trip-immune ones).', 'Menacing shot\'s burst doesn\'t spare allies.'],
           eitr=RR + ' Deadly Aim is removed (Risky Strike is free).',
           ask=[E], classes=G)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Two-Gun Kid', rating=3, tags=['pistol', 'two-weapon'],
           pitch='A pistol in each hand and every extra attack you can get: Two-Weapon Fighting, Rapid Shot and iterative shots. It looks great '
                 'and hits often, but reloading with both hands full is the problem to settle with your GM first.',
           online='5th (gun training, Rapid Shot); strong at 9th (Improved Two-Weapon Fighting).',
           round='Before the fight: load every barrel. Round 1: draw both guns with Quick Draw. Round 2+: full attack with both guns; reload as '
                 'your GM rules. Double-barreled pistols give four shots before any reload; revolvers six each.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD + ' Dex 15 for Two-Weapon Fighting is easy.'),
                  ('Archetype', 'None, or [[Black Powder Vaulter]] for mobility.'),
                  ('Gun', 'Two [[Double-barreled pistol|double-barreled pistols]], or two [[Revolver|revolvers]] (the cylinder turns itself, so no '
                          'free hand is needed between shots).'),
                  ('Feats', '[[Two-Weapon Fighting]], [[Quick Draw]], [[Rapid Reload]], [[Rapid Shot]], [[Improved Two-Weapon Fighting]], '
                            '[[Greater Two-Weapon Fighting]].'),
                  ('Traits', '[[Reactionary]] and [[Just Like New]].'),
                  ('At the Gambit', 'HOUSE RULE (R0002): two revolvers cost 800 gp: twelve shots before reloading, which solves most of the '
                                    'reload question.')],
           levels=[(1, 'Two-Weapon Fighting, Point-Blank Shot (human)'), (3, 'Quick Draw; gunslinger initiative'),
                   (4, '(B) Rapid Reload (pistol)'), (5, 'Rapid Shot; gun training (pistol)'), (7, 'Precise Shot; targeting'),
                   (8, '(B) Deadly Aim'), (9, 'Improved Two-Weapon Fighting'), (11, 'Signature Deed (targeting); lightning reload'),
                   (12, '(B) Weapon Focus (pistol)'), (13, 'Snap Shot'), (15, 'Extra Grit; evasive'), (16, '(B) Improved Critical (pistol)'),
                   (17, 'Greater Two-Weapon Fighting'), (19, 'Clustered Shots'), (20, '(B) Critical Focus')],
           items=[('Two +1 [[Reliable]] pistols', 'twice the cost of one gun'), ('[[Beneficial Bandolier]]', 'a swift-action reload'),
                  ('[[Belt of Incredible Dexterity]]', 'every shot'), ('[[Endless Bandolier]]', 'spare loaded guns')],
           weak=[f'Loading needs a free hand (firearm rules), so a gun in each hand slows reloading (Ask Your GM #{ask["reload"]}).',
                 'Enchanting two guns costs twice as much.', 'The two-weapon penalties stack with Rapid Shot\'s -2.'],
           eitr=RR + ' Improved Two-Weapon Fighting is merged into Greater Two-Weapon Fighting (BAB +6): both extra off-hand attacks at 9th, and '
                'the 17th-level feat is free for something else. Weapon Focus covers every firearm.',
           ask=[E, ask['reload']], classes=G)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Buccaneer', rating=3, tags=['melee', 'sword and pistol', 'face'],
           pitch='A rapier in one hand and a pistol in the other. The buccaneer\'s Sword and Pistol at 9th stops your shots provoking from foes your '
                 'blade threatens, Fencing Grace adds Dex to the rapier\'s damage, and Charisma powers grit, jargon and a captain\'s curse.',
           online='7th (Fencing Grace); strong at 9th (Sword and Pistol).',
           round='Round 1: close in. Round 2+: full attack with rapier and pistol (Two-Weapon Fighting). Spend grit on pirate\'s jargon to confuse a '
                 'foe, or targeting with the pistol. Drink for grog points before the fight.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 12, Dex 18 (16 + 2), Con 14, Int 10, Wis 8, Cha 16.'),
                  ('Archetype', '[[Buccaneer]]: grit from Charisma, grog, an exotic pet with evasion, Sword and Pistol free at 9th. Gun training '
                                'only at 13th.'),
                  ('Gun', '[[Pistol]] and a rapier.'),
                  ('Feats', '[[Weapon Finesse]], [[Two-Weapon Fighting]], [[Rapid Reload]], [[Fencing Grace]], [[Point-Blank Shot]], '
                            '[[Precise Shot]], [[Extra Grit]], [[Improved Two-Weapon Fighting]].'),
                  ('Traits', '[[Reactionary]] and [[Black Powder Fortune]].'),
                  ('At the Gambit', 'HOUSE RULE (R0002): guns are cheap, but this path spends most of its money on the rapier anyway.')],
           levels=[(1, 'Weapon Finesse, Two-Weapon Fighting (human); Sea Legs (archetype); seadog\'s gait'),
                   (3, 'Rapid Reload (pistol); pirate\'s jargon'), (4, '(B) Point-Blank Shot'), (5, 'Weapon Focus (rapier); exotic pet'),
                   (7, 'Fencing Grace; rope swing'), (8, '(B) Precise Shot'), (9, 'Extra Grit; Sword and Pistol (archetype)'),
                   (11, 'Signature Deed (pirate\'s jargon); captain\'s curse'), (12, '(B) Rapid Shot'), (13, 'Improved Two-Weapon Fighting; gun training (pistol)'),
                   (15, 'Extra Grit; evasive'), (16, '(B) Combat Reflexes'), (17, 'Improved Critical (rapier); raider\'s riposte'),
                   (19, 'Toughness'), (20, '(B) Critical Focus')],
           items=[('+1 rapier and pistol', 'both hands'), ('[[Headband of Alluring Charisma]]', 'grit and jargon DC'),
                  ('[[Belt of Incredible Dexterity]]', 'attack and damage'), ('[[Cloak of Resistance]]', 'Will')],
           weak=['Little gun damage before 13th.', 'No nimble: grog gives AC only against attacks of opportunity.', 'Two weapons to enchant.'],
           eitr=RR + ' Weapon Finesse is removed (finesse weapons always use Dex), which frees the 1st-level feat; Improved Two-Weapon Fighting '
                'merges into Greater Two-Weapon Fighting.',
           ask=[E], granted=['Sea Legs', 'Sword and Pistol'], classes=G)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Black Powder Vaulter', rating=4, tags=['pistol', 'mobile'],
           pitch='Run, jump and shoot. Mobile reload, the shot-on-the-run deed at 3rd, and art of the gun at 7th: no attacks of opportunity for '
                 'shooting or reloading, and you threaten with your gun. Keeps gun training and nimble.',
           online='3rd (shot on the run while you have grit); strong at 7th (art of the gun) and 11th (two shots on the run).',
           round='Round 1: daring vault (+20 ft.) to a good spot. Round 2+: full attack in melee range without provoking from 7th, or move-shoot-move '
                 'with the deed (two shots at 11th). Pistol-whip foes that provoke.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD),
                  ('Archetype', '[[Black Powder Vaulter]]; it combines with [[Mysterious Stranger]] for Charisma damage.'),
                  ('Gun', '[[Pistol]] or [[Revolver]].'),
                  ('Feats', '[[Rapid Reload]], [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Extra Grit]], '
                            '[[Improved Initiative]], [[Signature Deed]].'),
                  ('Traits', '[[Reactionary]] and [[Reckless Contempt]].'),
                  ('At the Gambit', 'HOUSE RULE (R0002): a revolver keeps you shooting while you move. R0007\'s belt potion helps a path that '
                                    'lives in melee range.')],
           levels=[(1, 'Rapid Reload (pistol), Point-Blank Shot (human); mobile reload, daring vault'),
                   (3, 'Precise Shot; the shot-on-the-run deed'), (4, '(B) Rapid Shot'), (5, 'Deadly Aim; gun training (pistol)'),
                   (7, 'Extra Grit; art of the gun, targeting'), (8, '(B) Weapon Focus (pistol)'), (9, 'Improved Initiative'),
                   (11, 'Signature Deed (targeting); two shots on the run, lightning reload'), (12, '(B) Clustered Shots'),
                   (13, 'Improved Critical (pistol)'), (15, 'Extra Grit; evasive'), (16, '(B) Critical Focus'), (17, 'Iron Will'),
                   (19, 'Toughness; cheat death'), (20, '(B) Combat Reflexes')],
           items=[('[[Boots of Speed]]', 'more movement and a shot'), ('+1 [[Reliable]] pistol', 'fewer misfires'),
                  ('[[Belt of Incredible Dexterity]]', 'attack and AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Before 7th, shooting in melee still provokes.', 'No deadeye: stay close.', 'Everything needs 1 grit in the pool.'],
           eitr=RR + ' Deadly Aim is removed (Risky Strike is free).',
           ask=[E], classes=G)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Scatter Gunner', rating=3, tags=['blunderbuss', 'area'],
           pitch='Cones of pellets that spare your friends. Careful shot lets you miss allies in the cone, scatter artist turns it into a line, and '
                 'overload and satchel shot at 7th double the cone or lob an explosive shell that sets foes on fire.',
           online='3rd (scatter artist); strong at 7th (overload, satchel shot).',
           round='Round 1: position for a cone that catches several foes. Round 2+: scattering shots (one attack roll against each creature in the '
                 'cone), overload for 1 grit when four or more foes are bunched. Dragon\'s breath cartridges for fire-weak foes.',
           build=[('Race', '[[Dwarf]] (Con and Wis; the misfire favored class bonus).'),
                  ('Scores', 'Str 10, Dex 17, Con 16 (14 + 2), Int 12, Wis 16 (14 + 2), Cha 8 (10 – 2).'),
                  ('Archetype', '[[Scatter Gunner]].'),
                  ('Gun', '[[Blunderbuss]], with a [[Dragon pistol]] backup; a [[Shotgun]] (30-ft. cone) where advanced firearms exist.'),
                  ('Feats', '[[Rapid Reload]], [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Extra Grit]], [[Deadly Aim]], '
                            '[[Signature Deed]].'),
                  ('Traits', '[[Hidden Gun City Engineer]] and [[Reactionary]].'),
                  ('At the Gambit', 'HOUSE RULE (R0002): the dwarf\'s misfire bonus is still the best for a misfire 1-2 gun; a shotgun at 500 gp.')],
           levels=[(1, 'Rapid Reload (blunderbuss); careful shot'), (3, 'Point-Blank Shot; scatter artist'), (4, '(B) Precise Shot'),
                   (5, 'Rapid Shot; gun training (blunderbuss)'), (7, 'Extra Grit; overload, satchel shot'), (8, '(B) Deadly Aim'),
                   (9, 'Weapon Focus (blunderbuss)'), (11, 'Signature Deed (overload); lightning reload'), (12, '(B) Improved Initiative'),
                   (13, 'Clustered Shots'), (15, 'Extra Grit'), (16, '(B) Snap Shot'), (17, 'Iron Will'), (19, 'Toughness'),
                   (20, '(B) Critical Focus')],
           items=[('+1 [[Reliable]] blunderbuss', 'misfire 1-2 becomes 1'), ('[[Sonic Boom]]', 'more area damage'),
                  ('[[Alchemical cartridge (dragon\'s breath)|Dragon\'s breath cartridges]]', 'fire cones'), ('[[Headband of Inspired Wisdom]]', 'grit and careful shot')],
           weak=['x2 critical: little grit back from criticals.', 'Low single-target damage against a boss.', 'Short range: 15-ft. cones put you up front.'],
           eitr=RR + ' Deadly Aim is removed (Risky Strike is free).',
           ask=[E], classes=G)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Siege Gunner', rating=2, tags=['siege', 'area', 'campaign'],
           pitch='Cannons and wide cones, run on Intelligence. Siege Engineer and Master Siege Engineer come free, targeted blast adds your level '
                 'to one creature in an area attack, and scattershot widens every cone.',
           online='4th (Siege Engineer); strong where your party has a cannon or a ship.',
           round='With a siege engine: lead the crew, aim with move actions from 8th, and fire. Without one: blunderbuss cones widened by '
                 'scattershot, with targeted blast on the most dangerous foe.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 12, Dex 16, Con 14, Int 18 (16 + 2), Wis 12, Cha 7.'),
                  ('Archetype', f'[[archetype:Siege Gunner]] (Ask Your GM #{ask["ap"]}: siege engines must exist in your campaign).'),
                  ('Gun', '[[Blunderbuss]], and the party\'s cannon.'),
                  ('Feats', '[[Rapid Reload]], [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Extra Grit]], [[feat:Siege Gunner]], '
                            '[[Cannon Master]].'),
                  ('Traits', '[[Hidden Gun City Engineer]] and [[Reactionary]].'),
                  ('At the Gambit', 'HOUSE RULE (R0002): firearm siege engines are not covered by the tenth price in the summary this tome uses (ASK YOUR GM).')],
           levels=[(1, 'Rapid Reload (blunderbuss), Point-Blank Shot (human); targeted blast'), (3, 'Precise Shot; scattershot'),
                   (4, 'Siege Engineer (archetype)'), (5, 'Rapid Shot; gun training (blunderbuss)'), (7, 'Extra Grit; targeting'),
                   (8, 'Master Siege Engineer (archetype)'), (9, 'Siege Gunner'), (11, 'Signature Deed (targeted blast)'),
                   (12, '(B) Deadly Aim'), (13, 'Cannon Master'), (15, 'Extra Grit'), (16, '(B) Weapon Focus (blunderbuss)'),
                   (17, 'Iron Will'), (19, 'Toughness'), (20, '(B) Improved Initiative')],
           items=[('[[Headband of Vast Intelligence|Headband of vast intelligence]]', 'grit'), ('+1 [[Reliable]] blunderbuss', 'misfires'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Without siege engines the archetype is a weaker scatter gunner.', 'No nimble and no gunslinger initiative.',
                 'Needs Knowledge (engineering) and Profession (siege engineer) ranks.'],
           eitr=RR + ' Deadly Aim is removed (Risky Strike is free).',
           ask=[E, ask['ap']], granted=['Siege Engineer', 'Master Siege Engineer'], classes=G)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Firebrand', rating=3, tags=['dragon pistol', 'area', 'bombs'],
           pitch='Explosives instead of precision. A dragon pistol firing dragon\'s breath cartridges with your Charisma on the DC, alchemist bombs '
                 'from 5th, and big boom at 7th: a 30-ft. cone of gun and bomb together.',
           online='5th (bombs); strong at 7th (big boom).',
           round='Round 1: dragon fire (swift, 1 grit) and a dragon\'s breath cone. Round 2+: bombs for single targets, big boom (2 grit and a bomb) '
                 'for crowds.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 8, Dex 16, Con 14, Int 11, Wis 8, Cha 19 (17 + 2).'),
                  ('Archetype', '[[Firebrand]]: grit and deed DCs from Charisma, bombs, scorched earth in place of the bonus feats.'),
                  ('Gun', '[[Dragon pistol]] with [[Alchemical cartridge (dragon\'s breath)|dragon\'s breath cartridges]].'),
                  ('Feats', '[[Rapid Reload]], [[Point-Blank Shot]], [[Precise Shot]], [[Extra Grit]], [[Rapid Shot]], [[Signature Deed]].'),
                  ('Traits', '[[Reactionary]] and [[Black Powder Fortune]].'),
                  ('At the Gambit', 'HOUSE RULE (R0002): if ammunition is a tenth too, dragon\'s breath cartridges cost 4 gp and this path '
                                    'gets much cheaper to run.')],
           levels=[(1, 'Rapid Reload (dragon pistol), Point-Blank Shot (human); dragon fire'), (3, 'Precise Shot; gunslinger initiative'),
                   (4, 'scorched earth +1d6'), (5, 'Extra Grit; bombs'), (7, 'Rapid Shot; big boom'), (8, 'scorched earth +2d6'),
                   (9, 'Improved Initiative'), (11, 'Signature Deed (big boom); lightning reload'), (12, 'scorched earth +3d6'),
                   (13, 'Extra Grit'), (15, 'Iron Will; evasive'), (17, 'Toughness'), (19, 'Lightning Reflexes'),
                   (20, 'scorched earth +5d6')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs and bombs'), ('+1 [[Reliable]] dragon pistol', 'misfires'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Endless Bandolier]]', 'cartridges')],
           weak=['No gun training: little single-target damage.', 'Dragon\'s breath cartridges are costly outside the Gambit.',
                 'Fire-immune foes shrug off most of your attacks.'],
           eitr=RR,
           ask=[E, ask['gambit']], classes=G)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Gun Tank', rating=3, tags=['musket', 'armor', 'defense'],
           pitch='Heavy armor and a musket. Armor training lets Dex through the plate, bullet deflection adds half your armor bonus as deflection '
                 'against enemy guns, and gun tank\'s resolve turns aside criticals and sneak attacks.',
           online='2nd (bullet deflection); strong at 15th (gun tank\'s resilience).',
           round='Stand in front where the enemy gunslingers and archers aim. Full attack with the musket; targeting from 7th.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 15, Dex 18 (16 + 2), Con 14, Int 10, Wis 14, Cha 8.'),
                  ('Archetype', '[[Gun Tank]]: all armor and shields, armor training in place of the bonus feats.'),
                  ('Gun', '[[Musket]] or [[Rifle]], in mithral full plate or a breastplate.'),
                  ('Feats', '[[Rapid Reload]], [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Extra Grit]], '
                            '[[Signature Deed]].'),
                  ('Traits', '[[Reactionary]] and [[Armed Grit]].'),
                  ('At the Gambit', 'HOUSE RULE (R0002): a rifle at 500 gp reloads as a free action with Rapid Reload (FAQ), which solves the '
                                    'musket\'s slow reload.')],
           levels=[(1, 'Rapid Reload (musket), Point-Blank Shot (human); gun tank\'s resolve'), (3, 'Precise Shot; gunslinger initiative'),
                   (4, 'armor training 1'), (5, 'Rapid Shot; gun training (musket)'), (7, 'Deadly Aim; targeting'), (9, 'Extra Grit'),
                   (11, 'Signature Deed (targeting); lightning reload'), (13, 'Weapon Focus (musket)'),
                   (15, 'Clustered Shots; gun tank\'s resilience'), (17, 'Iron Will'), (19, 'Improved Critical (musket); cheat death')],
           items=[('Mithral full plate', 'armor training and bullet deflection'), ('+1 [[Reliable]] musket', 'misfires'),
                  ('[[Belt of Incredible Dexterity]]', 'attack and AC'), ('[[Ring of Protection]]', 'touch AC')],
           weak=['No bonus feats: five fewer feats than other gunslingers.', 'A musket reloads slowly until lightning reload at 11th (or a rifle).',
                 'Heavy armor slows you.'],
           eitr=RR + ' Deadly Aim is removed (Risky Strike is free).',
           ask=[E], classes=G)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Bolt Ace', rating=3, tags=['crossbow', 'no guns'],
           pitch='The gunslinger for a campaign without guns: crossbows, grit and deeds. Rapid Reload with a light crossbow is a free-action reload '
                 'and a full attack like a bow, and crossbow training adds Dex to damage and raises the critical multiplier.',
           online='1st (Rapid Reload, sharp shoot); strong at 5th (crossbow training) and 11th (inexplicable reload).',
           round='Round 1: act first. Round 2+: full attack with Rapid Shot. Sharp shoot (1 grit) for a touch-AC shot against a heavily armored '
                 'foe; targeting and dead shot work with crossbows.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD),
                  ('Archetype', '[[Bolt Ace]].'),
                  ('Gun', 'A masterwork light crossbow (free at 1st).'),
                  ('Feats', '[[Rapid Reload]], [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Extra Grit]], '
                            '[[Improved Critical]], [[Signature Deed]], [[Snap Shot]].'),
                  ('Traits', '[[Reactionary]] and [[Indomitable Faith]].'),
                  ('At the Gambit', 'HOUSE RULE (R0002): the bolt ace has no reason to exist at the Gambit, where guns are simple and cheap, '
                                    'except as a flavor choice. Under EitR it is the one path whose Rapid Reload is untouched.')],
           levels=[(1, 'Rapid Reload (light crossbow), Point-Blank Shot (human); sharp shoot, vigilant loading'),
                   (3, 'Precise Shot; shooter\'s resolve'), (4, '(B) Rapid Shot'), (5, 'Deadly Aim; crossbow training (light crossbow)'),
                   (7, 'Extra Grit; distracting shot, targeting'), (8, '(B) Weapon Focus (light crossbow)'),
                   (9, 'Improved Critical (light crossbow)'), (11, 'Signature Deed (targeting); inexplicable reload'), (12, '(B) Snap Shot'),
                   (13, 'Clustered Shots'), (15, 'Extra Grit; pinning shot'), (16, '(B) Critical Focus'), (17, 'Iron Will'),
                   (19, 'Toughness'), (20, '(B) Improved Snap Shot')],
           items=[('+1 light crossbow', 'then [[Seeking]] or [[Distance]]'), ('[[Belt of Incredible Dexterity]]', 'attack and damage'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Normal AC, not touch AC, unless you pay 1 grit a shot.', 'Smaller dice than guns.', 'No misfires, but no gun deeds either.'],
           eitr='Rapid Reload (crossbows group) still works under EitR and no longer provokes. Deadly Aim is removed (Risky Strike is free, and '
                'crossbow shots are not touch attacks, so it applies in full).',
           classes=G)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Shieldmarshal', rating=4, tags=['prestige', 'pistol', 'investigator'],
           pitch='Hidden Gun City\'s gun-law. Five gunslinger levels for gun training, then ten Shieldmarshal levels: legal judgments that add to hit or '
                 'damage or grant DR and fast healing, initiative and surprise-round action, ranger quarry, and gunmarshal deeds that keep rising '
                 'with your gunslinger levels.',
           online='6th (legal judgment, eye for detail); strong at 13th (double jeopardy) and 14th (quarry).',
           multiclass='Gunslinger 5 / Shieldmarshal 10 / gunslinger 5.',
           round='Round 1: danger sense gets you acting in the surprise round; pronounce legal judgment (destruction or justice) as a swift action. '
                 'Round 2+: full attack; double jeopardy from 13th runs two judgments at once.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD),
                  ('Archetype', 'None (or [[Pistolero]]).'),
                  ('Gun', '[[Pistol]], later a [[Revolver]].'),
                  ('Skills', 'Diplomacy, Intimidate, Knowledge (local), Perception and Sense Motive 5 ranks each by 5th.'),
                  ('Feats', '[[Gunsmithing]] (free) and [[Quick Draw]] for entry; [[Rapid Reload]], [[Point-Blank Shot]], [[Precise Shot]], '
                            '[[Rapid Shot]], [[Deadly Aim]], [[Weapon Focus]], [[Snap Shot]].'),
                  ('Traits', '[[Reactionary]] and [[Black Powder Fortune]].'),
                  ('At the Gambit', 'HOUSE RULE (R0002): the Hidden Gun City ties are a campaign question (ASK YOUR GM).')],
           levels=[(1, 'Rapid Reload (pistol), Point-Blank Shot (human)'), (3, 'Quick Draw; gunslinger initiative'), (4, '(B) Precise Shot'),
                   (5, 'Rapid Shot; gun training (pistol)'), (6, 'shieldmarshal 1: legal judgment, eye for detail'),
                   (7, 'Deadly Aim; gunmarshal: deeds as a gunslinger of 6th'), (9, 'Weapon Focus (pistol)'),
                   (11, 'Extra Grit; deeds as a gunslinger of 8th'), (13, 'Snap Shot; double jeopardy'), (14, 'quarry'),
                   (15, 'Clustered Shots; high shieldmarshal, deeds as a gunslinger of 10th'), (16, 'gunslinger 6: nimble +2'),
                   (17, 'Improved Critical (pistol); gunslinger 7'), (18, 'gunslinger 8: (B) Critical Focus'),
                   (19, 'Iron Will; gunslinger 9: a second gun training'), (20, 'gunslinger 10: deeds as a gunslinger of 15th')],
           items=[('+1 [[Reliable]] pistol', 'misfires'), ('[[Belt of Incredible Dexterity]]', 'attack and damage'),
                  ('[[Headband of Inspired Wisdom]]', 'grit, Perception and Sense Motive'), ('Armor or a shield', 'for the bulletproof judgment')],
           weak=['No capstone, no Signature Deed (gunslinger 11th), and only two gun trainings.', 'Five skills at 5 ranks squeeze your Int.',
                 f'How gunmarshal stacks is Ask Your GM #{ask["prestige"]}; this path reads it as gunslinger level plus half the shieldmarshal level.'],
           eitr=RR + ' Deadly Aim is removed (Risky Strike is free).',
           ask=[E, ask['prestige']], classes=[['Gunslinger', 10], ['Shieldmarshal', 10]],
           sequence=[['Gunslinger', 5], ['Shieldmarshal', 10], ['Gunslinger', 5]])

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Black Powder Veteran', rating=3, tags=['multiclass', 'pistol', 'dip'],
           pitch='A fighter dip for feats. Gunslinger 1 for grit and the gun, then four fighter levels: three bonus feats, armor training and '
                 'Weapon Specialization in your pistol, which unlocks Point-Blank Master (no attacks of opportunity for shooting). Then back to '
                 'gunslinger for good.',
           online='5th (Weapon Specialization); strong at 7th (Point-Blank Master) and 9th (gun training).',
           multiclass='Gunslinger 1 / Fighter 4 / gunslinger 15.',
           round='Round 1: act first. Round 2+: full attack in melee range without provoking (Point-Blank Master), with Weapon Specialization on '
                 'every hit.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD),
                  ('Archetype', 'None (Pistolero works too, but its pistol training replaces the gun training this path waits for).'),
                  ('Gun', '[[Pistol]], later a [[Revolver]].'),
                  ('Feats', '[[Rapid Reload]], [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Weapon Focus]], '
                            '[[Weapon Specialization]], [[Point-Blank Master]], [[Snap Shot]], [[Signature Deed]].'),
                  ('Traits', '[[Reactionary]] and [[Just Like New]].'),
                  ('At the Gambit', 'HOUSE RULE (R0002): a fighter is already proficient with guns, so this path is about feats, not proficiency.')],
           levels=[(1, 'Rapid Reload (pistol), Point-Blank Shot (human); deadeye, quick clear'), (2, 'fighter 1: (B) Precise Shot'),
                   (3, 'Rapid Shot; fighter 2: (B) Deadly Aim'), (4, 'fighter 3: armor training'),
                   (5, 'Weapon Focus (pistol); fighter 4: (B) Weapon Specialization (pistol)'), (6, 'gunslinger 2: nimble'),
                   (7, 'Point-Blank Master (pistol); gunslinger 3'), (8, 'gunslinger 4: (B) Snap Shot'),
                   (9, 'Clustered Shots; gunslinger 5: gun training (pistol)'), (11, 'Improved Critical (pistol); gunslinger 7: targeting'),
                   (12, 'gunslinger 8: (B) Critical Focus'), (13, 'Extra Grit'), (15, 'Signature Deed (targeting); gunslinger 11'),
                   (16, 'gunslinger 12: (B) Improved Snap Shot'), (17, 'Impressive Grit (targeting)'), (19, 'Iron Will; gunslinger 15: evasive'),
                   (20, 'gunslinger 16: (B) Combat Reflexes')],
           items=[('+1 [[Reliable]] pistol', 'misfires'), ('[[Belt of Incredible Dexterity]]', 'attack and damage'),
                  ('[[Cloak of Resistance]]', 'Will')],
           weak=['Deeds and gun training come four levels late, and there is no capstone.', 'Fighter levels add no grit or deeds.',
                 'Greater Weapon Specialization needs fighter 12th: out of reach.'],
           eitr=RR + ' Weapon Focus and Specialization cover the firearms group; Point-Blank Master works with a ranged group. Deadly Aim is removed.',
           ask=[E], classes=[['Gunslinger', 16], ['Fighter', 4]],
           sequence=[['Gunslinger', 1], ['Fighter', 4], ['Gunslinger', 15]])
