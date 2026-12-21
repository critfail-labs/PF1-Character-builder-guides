"""Alchemist tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Alchemist: 3/4 BAB (+1 at 2nd, +3 at 4th, +4 at 6th, +5 at 7th, +6 at 8th, +8 at 11th, +9 at 12th, +11 at 15th, +12 at 16th, +15 at 20th).
Feats at odd levels (a human adds one at 1st); discoveries at even levels; ability increases at 4th, 8th, 12th, 16th and 20th. Extracts:
1st level from 1st, 2nd from 4th, 3rd from 7th, 4th from 10th, 5th from 13th, 6th from 16th. Every array was checked with
tools/tools_pointbuy.py (25 points before racial modifiers). Archetype facts are from each archetype's text in builder-ref.
"""

A = [['Alchemist', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Thirteen ways to play an alchemist, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, discoveries, feats and extracts, then a level table. Use it with the rated chapters: '
        'every name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Discoveries are named on the '
        'even levels; extracts are named when you can first make them. The teal EitR line says what changes if your table uses The Elephant in '
        'the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Bomber', rating=5, tags=['ranged', 'blaster', 'default'],
           pitch='The classic alchemist: a bomb every round from 1st level, aimed at touch AC, with a damage type for every foe. [[Precise Bombs]] '
                 'keeps the party out of the splash, [[Frost Bomb]] and [[Tanglefoot Bomb]] lock foes down, and [[Fast Bombs]] at 8th turns every '
                 'round into a full attack of bombs.',
           online='1st (a bomb for 1d6 + Int every round); strong at 8th (fast bombs) and 10th (blinding bomb, 4th-level extracts).',
           round='Before the fight: [[Shield]] or a Dex mutagen if you expect to be hit. Round 1: throw a bomb of the type the foe is weak to, '
                 'or [[Haste]] first from 7th. Round 2+: one bomb a round until 8th, then a full attack of bombs (Rapid Shot and haste add more). '
                 'Use [[Tanglefoot Bomb]] or [[Blinding Bomb]] on the most dangerous foe first.',
           build=[('Race', '[[Human]] (a bonus feat and an extra formula a level), or a [[Tiefling]] for +1/2 bomb damage a level.'),
                  ('Scores', 'Str 8, Dex 16, Con 14, Int 19 (17 + 2), Wis 11, Cha 8. Every increase to Int.'),
                  ('Archetype', 'None, or [[Grenadier]] (path 2). The [[Vivisectionist]] can\'t take this path: it has no bombs.'),
                  ('Discoveries', '[[Precise Bombs]], [[Frost Bomb]], [[Explosive Bomb]], [[Tanglefoot Bomb]], [[Fast Bombs]], [[Blinding Bomb]], '
                                  '[[Dispelling Bomb]], [[Force Bomb]], [[Confusion Bomb]].'),
                  ('Feats', 'The bomber column of the feat plans: [[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (bomb), [[Extra '
                            'Discovery]], [[Rapid Shot]], [[Improved Initiative]], [[Concentrated Splash]].'),
                  ('Extracts', '[[Shield]], [[Targeted Bomb Admixture]], [[True Strike]], [[Cat\'s Grace]], [[Fox\'s Cunning]], [[Haste]], '
                               '[[Displacement]], [[Invisibility, Greater|greater invisibility]], [[Dragon\'s Breath]], [[Caging Bomb Admixture]].'),
                  ('Traits', '[[Firebug]] and [[Reactionary]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human)'), (2, 'Discovery: Precise Bombs'), (3, 'Weapon Focus (bomb)'),
                   (4, 'Discovery: Frost Bomb; Int +1; 2nd-level extracts'), (5, 'Extra Discovery (Explosive Bomb)'),
                   (6, 'Discovery: Tanglefoot Bomb'), (7, 'Rapid Shot; Haste'), (8, 'Discovery: Fast Bombs; Int +1'),
                   (9, 'Improved Initiative'), (10, 'Discovery: Blinding Bomb; 4th-level extracts'), (11, 'Concentrated Splash'),
                   (12, 'Discovery: Dispelling Bomb; Int +1'), (13, 'Extra Discovery (Force Bomb)'), (14, 'Discovery: Confusion Bomb'),
                   (15, 'Iron Will'), (16, 'Discovery: Sticky Bomb; Int +1'), (17, 'Extra Bombs'), (18, 'Discovery: Madness Bomb'),
                   (19, 'Toughness'), (20, 'Grand discovery: Awakened Intellect, or the Vast Explosions capstone')],
           items=[('[[Headband of Vast Intelligence]]', 'damage, DCs and bombs'), ('[[Belt of Incredible Dexterity]]', 'bomb attacks and AC'),
                  ('[[Boro Bead]]', 'recall haste or greater invisibility'), ('[[Boots of Speed]]', 'haste without the extract'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Mithral]] chain shirt', 'AC')],
           weak=['Bombs provoke: stay out of reach or take [[Abjuring Step]] and Dodge.', 'Energy resistance and immunity: carry several bomb types '
                 '(force bomb at 8th is never resisted).', 'Light armor and a d8: you are a target once foes reach you.'],
           eitr='Precise Shot comes first, then Point-Blank Shot; Rapid Shot needs only Dex 13 and Precise Shot. Agree that free Throw Anything '
                'becomes Catch Off-Guard and whether Weapon Focus (bomb) exists.',
           ask=[ask['eitr']], classes=A)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Grenadier', rating=5, tags=['ranged', 'blaster', 'archer'],
           pitch='A bomber who also shoots: the [[Grenadier]] trades Brew Potion and the poison features for a longbow, free precise bombs, a '
                 '20-ft. cone blast and staggering critical bombs. [[Explosive Missile]] puts a bomb inside an arrow, so you can fight past bomb '
                 'range.',
           online='2nd (free precise bombs and a discovery); strong at 8th (fast bombs) and 10th (staggering blast).',
           round='Round 1: a bomb, or an arrow carrying one with [[Explosive Missile]] when the foe is far. Round 2+: a full attack of bombs from '
                 '8th; use directed blast to catch a line of foes in a cone without hitting the ally in front. Alchemical weapon puts '
                 'alchemist\'s fire or a tanglefoot effect on your arrows as a move action.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 8, Dex 17, Con 14, Int 18 (16 + 2), Wis 11, Cha 8. Increases to Dex at 4th and 8th, then Int.'),
                  ('Archetype', '[[Grenadier]] (or the identical Monster Codex grenadier). Martial proficiency: longbow.'),
                  ('Discoveries', '[[Explosive Bomb]], [[Explosive Missile]], [[Frost Bomb]], [[Fast Bombs]], [[Blinding Bomb]], [[Dispelling Bomb]], '
                                  '[[Force Bomb]], [[Confusion Bomb]], [[Sticky Bomb]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (bomb), [[Rapid Shot]], [[Improved Critical]] (bomb: '
                            'staggering blast works on crits), [[Concentrated Splash]], [[Improved Precise Shot]].'),
                  ('Extracts', '[[Shield]], [[Bomber\'s Eye]], [[Cat\'s Grace]], [[Haste]], [[Displacement]], [[Invisibility, Greater|greater '
                               'invisibility]], [[Viper Bomb Admixture]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human)'), (2, 'Precise bombs (archetype); Discovery: Explosive Bomb'),
                   (3, 'Weapon Focus (bomb)'), (4, 'Discovery: Explosive Missile; Dex +1'), (5, 'Rapid Shot'),
                   (6, 'Directed blast; Discovery: Frost Bomb'), (7, 'Improved Initiative; Haste'), (8, 'Discovery: Fast Bombs; Dex +1'),
                   (9, 'Extra Discovery (Tanglefoot Bomb)'), (10, 'Staggering blast; Discovery: Blinding Bomb'),
                   (11, 'Improved Critical (bomb)'), (12, 'Discovery: Dispelling Bomb'), (13, 'Concentrated Splash'),
                   (14, 'Discovery: Force Bomb'), (15, 'Improved Precise Shot'), (16, 'Discovery: Confusion Bomb'), (17, 'Iron Will'),
                   (18, 'Discovery: Sticky Bomb'), (19, 'Extra Discovery (Madness Bomb)'), (20, 'Grand discovery: Awakened Intellect')],
           items=[('Composite longbow', 'for explosive missiles and alchemical arrows'), ('[[Headband of Vast Intelligence]]', 'bomb damage'),
                  ('[[Belt of Incredible Dexterity]]', 'every attack'), ('[[Boro Bead]]', 'recall your best extract'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Two ability scores to raise (Dex for Improved Precise Shot, Int for damage).', 'No Brew Potion: buy your cure potions.',
                 'Explosive Missile is a standard action, so it never joins a full attack.'],
           eitr='As the Bomber: Precise Shot first, Rapid Shot without Point-Blank Shot. Weapon Focus and Improved Critical (bomb) need a GM ruling '
                'on weapon groups; the longbow is in the bows group.',
           ask=[ask['eitr']], classes=A, lost=['Brew Potion'])

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Mutagenic Brute', rating=4, tags=['melee', 'natural attacks'],
           pitch='Drink the mutagen and grow claws: [[Feral Mutagen]] gives two claws and a bite, all primary, with +4 Str and natural armor. '
                 '[[Enlarge Person]], [[Haste]] and later [[Greater Mutagen]] stack on top. You still keep bombs for foes you can\'t reach.',
           online='2nd (feral mutagen); strong at 7th (haste, Improved Natural Attack) and 12th (greater mutagen).',
           round='Before the fight: drink the Str mutagen (from 14th it lasts all day). Round 1: [[Enlarge Person]] or [[Haste]], or charge. '
                 'Round 2+: full attack with two claws and a bite. Throw a bomb at fliers.',
           build=[('Race', '[[Human]], or a [[Half-Orc]] or [[Orc]] for Strength.'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 14, Wis 11, Cha 8. Increases to Str.'),
                  ('Archetype', 'None, or [[Beastmorph]] (path 4), [[Ragechemist]] (+6 Str) or [[Vivisectionist]] (sneak attack on every claw).'),
                  ('Discoveries', '[[Feral Mutagen]], [[Spontaneous Healing]], [[Wings]], [[Preserve Organs]], [[Greater Mutagen]], [[Grand '
                                  'Mutagen]], [[True Mutagen]].'),
                  ('Feats', 'The brute column of the feat plans: [[Power Attack]] at 3rd, [[Improved Natural Attack]], [[Rending Claws]], '
                            '[[Eldritch Claws]], [[Lunge]].'),
                  ('Extracts', '[[Enlarge Person]], [[Shield]], [[Barkskin]], [[Bull\'s Strength]], [[Haste]], [[Heroism]], [[Pouncing Fury]], '
                               '[[Stoneskin]], [[Freedom of Movement]], [[Transformation]].')],
           levels=[(1, 'Toughness, Improved Initiative (human); Enlarge Person'), (2, 'Discovery: Feral Mutagen'), (3, 'Power Attack'),
                   (4, 'Discovery: Spontaneous Healing; Str +1; Barkskin'), (5, 'Extra Discovery (Preserve Organs)'),
                   (6, 'Discovery: Wings'), (7, 'Improved Natural Attack (bite); Haste'), (8, 'Discovery: Healing Touch; Str +1'),
                   (9, 'Rending Claws'), (10, 'Discovery: Mummification; Stoneskin'), (11, 'Eldritch Claws'),
                   (12, 'Discovery: Greater Mutagen'), (13, 'Iron Will'), (14, 'Discovery: Preserve Organs; persistent mutagen'),
                   (15, 'Lunge'), (16, 'Discovery: Grand Mutagen; Transformation'), (17, 'Extra Discovery (Lingering Spirit)'),
                   (18, 'Discovery: Preserve Organs'), (19, 'Improved Natural Attack (claw)'), (20, 'Grand discovery: True Mutagen')],
           items=[('[[Amulet of Mighty Fists]]', 'enhancement on every claw and bite'), ('[[Belt of Giant Strength]]', 'stacks with the mutagen'),
                  ('[[Amulet of Natural Armor]]', 'stacks with the mutagen\'s armor'), ('[[Mithral]] chain shirt', 'AC'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Medium BAB: you hit less often than a fighter. Haste and enlarge help.', 'Light armor only: your AC leans on the mutagen.',
                 'The Str mutagen lowers Int, which lowers your bombs and extracts while it lasts.'],
           eitr='Power Attack is removed (Risky Strike is free), which frees the 3rd-level feat. Natural attacks are unchanged.', classes=A)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Beastmorph', rating=5, tags=['melee', 'natural attacks', 'pounce'],
           pitch='The brute\'s best archetype: the [[Beastmorph]]\'s mutagen adds monster abilities. At 6th it grants two beast shape I '
                 'abilities, and pounce means a full attack with claws and bite at the end of every charge. Flight, scent and more follow at '
                 '10th and 14th.',
           online='2nd (feral mutagen); strong at 6th (pounce) and 10th (three beast shape II abilities).',
           round='Before the fight: drink the mutagen and pick its abilities (pounce and scent, or pounce and a climb or fly speed). Round 1: charge '
                 'and full attack. Round 2+: full attack, or charge the next foe.',
           build=[('Race', '[[Half-Orc]] (a flexible +2 and darkvision), or [[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 14, Wis 11, Cha 8. Increases to Str.'),
                  ('Archetype', '[[Beastmorph]]. It gives up only swift alchemy and the poison features, so it combines with [[Vivisectionist]].'),
                  ('Discoveries', '[[Feral Mutagen]], [[Spontaneous Healing]], [[Preserve Organs]], [[Healing Touch]], [[Greater Mutagen]], '
                                  '[[Grand Mutagen]], [[True Mutagen]].'),
                  ('Feats', '[[Improved Initiative]], [[Power Attack]], [[Toughness]], [[Improved Natural Attack]], [[Rending Claws]], '
                            '[[Eldritch Claws]], [[Lunge]].'),
                  ('Extracts', '[[Enlarge Person]], [[Shield]], [[Barkskin]], [[Haste]], [[Heroism]], [[Freedom of Movement]], '
                               '[[Stoneskin]], [[Legendary Proportions]].')],
           levels=[(1, 'Improved Initiative; Enlarge Person'), (2, 'Discovery: Feral Mutagen'), (3, 'Power Attack; beastform mutagen'),
                   (4, 'Discovery: Spontaneous Healing; Str +1'), (5, 'Toughness'), (6, 'Improved beastform: pounce and scent; Discovery: '
                   'Preserve Organs'), (7, 'Improved Natural Attack (bite); Haste'), (8, 'Discovery: Healing Touch; Str +1'),
                   (9, 'Rending Claws'), (10, 'Greater beastform; Discovery: Mummification'), (11, 'Eldritch Claws'),
                   (12, 'Discovery: Greater Mutagen'), (13, 'Lunge'), (14, 'Grand beastform; Discovery: Preserve Organs'), (15, 'Iron Will'),
                   (16, 'Discovery: Grand Mutagen; Legendary Proportions'), (17, 'Combat Reflexes'), (18, 'Discovery: Lingering Spirit'),
                   (19, 'Improved Natural Attack (claw)'), (20, 'Grand discovery: True Mutagen')],
           items=[('[[Amulet of Mighty Fists]]', 'every natural attack'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Amulet of Natural Armor]]', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Boots of Speed]]', 'haste without the extract')],
           weak=['No persistent mutagen (the archetype replaces it): a 10-minute-a-level mutagen must be timed, so drink it just before the fight.',
                 'Pounce needs a clear charge lane.', 'Medium BAB, light armor.'],
           eitr='Power Attack is removed (Risky Strike is free). Pounce and natural attacks are unchanged.', classes=A)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Vivisectionist', rating=5, tags=['melee', 'sneak attack', 'two weapons'],
           pitch='Bombs traded for a rogue\'s full sneak attack. Two kukris, Weapon Finesse and [[Invisibility, Greater|greater invisibility]] mean '
                 'every hit adds sneak attack dice, and the alchemist list gives you [[Displacement]], [[Haste]] and later [[Transformation]] for '
                 'full BAB.',
           online='1st (sneak attack +1d6, two weapons for a human); strong at 7th (haste, displacement) and 10th (greater invisibility).',
           round='Before the fight: a Dex mutagen. Round 1: [[Invisibility]] (later greater invisibility) or move to flank. Round 2+: full attack '
                 'with both kukris while flanking or unseen; every hit adds sneak attack.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 12, Dex 19 (17 + 2), Con 14, Int 14, Wis 12, Cha 8. Increases to Dex.'),
                  ('Archetype', '[[Vivisectionist]]. It combines with [[Beastmorph]] (claws and pounce instead of kukris).'),
                  ('Discoveries', '[[Spontaneous Healing]], [[Preserve Organs]], bleeding attack (a rogue talent), [[Wings]], crippling strike, '
                                  '[[Greater Mutagen]], [[Grand Mutagen]].'),
                  ('Feats', 'The vivisectionist column of the feat plans: [[Weapon Finesse]], [[Two-Weapon Fighting]], [[Weapon Focus]] (kukri), '
                            '[[Improved Initiative]], [[Improved Two-Weapon Fighting]], [[Improved Critical]] (kukri), [[Greater Two-Weapon '
                            'Fighting]].'),
                  ('Extracts', '[[Shield]], [[Cat\'s Grace]], [[Invisibility]], [[Haste]], [[Displacement]], [[Invisibility, Greater|greater '
                               'invisibility]], [[Freedom of Movement]], [[Transformation]].')],
           levels=[(1, 'Weapon Finesse, Two-Weapon Fighting (human); sneak attack +1d6'), (2, 'Discovery: Spontaneous Healing'),
                   (3, 'Weapon Focus (kukri)'), (4, 'Discovery: Preserve Organs; Dex +1; Invisibility'), (5, 'Improved Initiative'),
                   (6, 'Discovery: bleeding attack (rogue talent)'), (7, 'Iron Will; Haste'), (8, 'Discovery: Wings; Dex +1'),
                   (9, 'Improved Two-Weapon Fighting'), (10, 'Discovery: crippling strike (rogue talent); greater invisibility'),
                   (11, 'Improved Critical (kukri)'), (12, 'Discovery: Greater Mutagen'), (13, 'Toughness'), (14, 'Discovery: Preserve Organs'),
                   (15, 'Greater Two-Weapon Fighting'), (16, 'Discovery: Grand Mutagen; Transformation'), (17, 'Extra Discovery (Mummification)'),
                   (18, 'Discovery: Preserve Organs'), (19, 'Two-Weapon Defense'), (20, 'Grand discovery: True Mutagen')],
           items=[('Two +1 kukris', 'enhance both'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('[[Mithral]] chain shirt', 'AC'), ('[[Boro Bead]]', 'recall greater invisibility'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No bombs: fliers and foes immune to precision damage (oozes, many undead) are hard.', 'Sneak attack needs flanking or an unaware foe.',
                 'Enchanting two weapons costs twice as much.'],
           eitr='Weapon Finesse is removed (finesse weapons always use Dex) and Improved Two-Weapon Fighting merges into Greater Two-Weapon Fighting, '
                'which is still Dex 19 and BAB +11. Weapon Focus covers the light blades group.', classes=A)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Chirurgeon', rating=4, tags=['healer', 'ranged', 'support'],
           pitch='The party\'s medic who still throws bombs. The [[Chirurgeon]]\'s cure extracts work as infusions anyone can drink, and you can '
                 'swap unused ones out each morning. [[Infusion]] at 2nd extends that to every buff, and [[Healing Touch]] heals by touch.',
           online='2nd (infused cures and infusion); strong at 6th (healing touch) and 10th (aromatic extract, restoration).',
           round='Before the fight: hand out infused [[Heroism]], [[Haste]] or [[Barkskin]]. Round 1+: bombs, or a cure extract into a fallen ally\'s '
                 'mouth. After the fight: healing touch and cure extracts.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 11, Dex 14, Con 14, Int 18 (16 + 2), Wis 12, Cha 12. Increases to Int.'),
                  ('Archetype', '[[Chirurgeon]], and [[Wasteland Blightbreaker]] if you like: they replace different features, so they combine.'),
                  ('Discoveries', '[[Infusion]], [[Spontaneous Healing]], [[Healing Touch]], [[Healing Bomb]], [[Combine Extracts]], [[Aromatic '
                                  'Extract]], [[Dispelling Bomb]], [[Elixir of Life]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (bomb), [[Extra Discovery]], [[Iron Will]], '
                            '[[Improved Initiative]], [[Rapid Shot]].'),
                  ('Extracts', '[[Cure Light Wounds]], [[Restoration, Lesser|lesser restoration]], [[Cure Serious Wounds]], [[Remove Curse]], '
                               '[[Heroism]], [[Haste]], [[Restoration]], [[Death Ward]], [[Heal]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); Cure Light Wounds'), (2, 'Infused curative; Discovery: Infusion'),
                   (3, 'Weapon Focus (bomb)'), (4, 'Discovery: Spontaneous Healing; Int +1; lesser restoration'),
                   (5, 'Extra Discovery (Healing Bomb); anaesthetic (archetype: a bonus Skill Focus for the healing skill)'), (6, 'Discovery: Healing Touch'),
                   (7, 'Iron Will; Cure Serious Wounds, Heroism'), (8, 'Discovery: Fast Bombs; Int +1'), (9, 'Improved Initiative'),
                   (10, 'Power over death; Discovery: Combine Extracts; Restoration'), (11, 'Extra Discovery (Aromatic Extract)'),
                   (12, 'Discovery: Frost Bomb'), (13, 'Toughness'), (14, 'Discovery: Dispelling Bomb'), (15, 'Rapid Shot'),
                   (16, 'Discovery: Elixir of Life; Heal'), (17, 'Extra Discovery (Preserve Organs)'), (18, 'Discovery: Blinding Bomb'),
                   (19, 'Lightning Reflexes'), (20, 'Grand discovery: Awakened Intellect')],
           items=[('Wand of [[Cure Light Wounds]]', 'out-of-combat healing; it works for you'), ('[[Headband of Vast Intelligence]]', 'more extracts'),
                  ('[[Boro Bead]]', 'recall a cure'), ('[[Cloak of Resistance]]', 'saves'), ('[[Bandolier]]', 'infusions ready to hand over')],
           weak=['Breath of life can never actually raise the dead in time (an official FAQ).', 'Infusions keep your slots used until someone drinks them.',
                 'Healing in combat costs your bomb for the round.'],
           eitr='As the Bomber for the bomb feats. Healing is unchanged.', ask=[ask['eitr']], classes=A)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Infusion Apothecary', rating=4, tags=['support', 'buffer', 'ranged'],
           pitch='The party\'s buffer: with [[Infusion]] your extracts work on others, so the whole party gets [[Haste]] (from a 3rd-level slot each), '
                 '[[Heroism]], [[Barkskin]], [[Fly]] and [[Greater Invisibility]]. [[Aromatic Extract]] at 10th turns one touch extract into a '
                 '10-ft. spread.',
           online='2nd (infusion); strong at 7th (haste and heroism for everyone) and 10th (aromatic extract).',
           round='Morning: hand out long buffs ([[False Life]], [[Barkskin]], [[Heroism]]). Round 1: the fighter drinks your infused [[Haste]] or '
                 '[[Displacement]]; you throw a bomb. Round 2+: bombs, or another infusion where it matters.',
           build=[('Race', '[[Human]] (an extra formula a level: you need many).'),
                  ('Scores', 'Str 8, Dex 16, Con 14, Int 19 (17 + 2), Wis 11, Cha 8. Increases to Int.'),
                  ('Archetype', 'None, or [[Perfumer]] (atomized extracts for adjacent allies), or [[Mnemostiller]] (infusion free at 2nd).'),
                  ('Discoveries', '[[Infusion]], [[Precise Bombs]], [[Frost Bomb]], [[Combine Extracts]], [[Aromatic Extract]], [[Glimmering '
                                  'Infusion]], [[Fast Bombs]], [[Dispelling Bomb]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (bomb), [[Extra Discovery]], [[Improved Initiative]], '
                            '[[Iron Will]].'),
                  ('Extracts', '[[Shield]], [[Barkskin]], [[False Life]], [[Haste]], [[Heroism]], [[Fly]], [[Displacement]], [[Invisibility, '
                               'Greater|greater invisibility]], [[Freedom of Movement]], [[Stoneskin]], [[Polymorph]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); Shield'), (2, 'Discovery: Infusion'), (3, 'Weapon Focus (bomb)'),
                   (4, 'Discovery: Precise Bombs; Int +1; Barkskin'), (5, 'Extra Discovery (Frost Bomb)'), (6, 'Discovery: Glimmering Infusion'),
                   (7, 'Improved Initiative; Haste, Heroism'), (8, 'Discovery: Combine Extracts; Int +1'), (9, 'Iron Will'),
                   (10, 'Discovery: Aromatic Extract; Freedom of Movement'), (11, 'Extra Discovery (Fast Bombs)'),
                   (12, 'Discovery: Dispelling Bomb'), (13, 'Toughness; Polymorph'), (14, 'Discovery: Blinding Bomb'), (15, 'Rapid Shot'),
                   (16, 'Discovery: Extend Potion'), (17, 'Extra Discovery (Eternal Potion)'),
                   (18, 'Discovery: Force Bomb'), (19, 'Lightning Reflexes'), (20, 'Grand discovery: Awakened Intellect')],
           items=[('[[Boro Bead]]', 'recall haste'), ('[[Headband of Vast Intelligence]]', 'more extracts'), ('[[Bandolier]]', 'infusions in reach'),
                  ('[[Handy Haversack]]', 'gear'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['An infused haste helps one ally per 3rd-level slot (it becomes a one-target spell).', 'Allies must spend their own action to drink.',
                 'Infusions you haven\'t handed out still use your slots.'],
           eitr='As the Bomber for the bomb feats. Infusions are unchanged.', ask=[ask['eitr']], classes=A)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Mindchemist', rating=4, tags=['skills', 'ranged', 'knowledge'],
           pitch='Int 20 at 1st, and a cognatogen that adds +4 more. The [[Mindchemist]] adds Int twice to Knowledge checks, so you know every '
                 'monster, and the cognatogen adds +2 to bomb damage and DCs. A bomber and the party\'s brain in one.',
           online='1st (cognatogen); strong at 8th (fast bombs) and 12th (greater cognatogen).',
           round='Before the fight: drink the Int cognatogen. Round 1: a Knowledge check to name the foe\'s weakness, then a bomb of that type. '
                 'Round 2+: bombs.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 20 (18 + 2), Wis 12, Cha 8. Increases to Int, then Dex.'),
                  ('Archetype', '[[Mindchemist]].'),
                  ('Discoveries', '[[Precise Bombs]], [[Collective Memory]], [[Frost Bomb]], [[Fast Bombs]], [[Blinding Bomb]], [[Greater '
                                  'Cognatogen]], [[Grand Cognatogen]], [[Force Bomb]], [[Confusion Bomb]]. Skill Focus or three languages can '
                                  'replace a discovery.'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (bomb), [[Extra Discovery]], [[Rapid Shot]], '
                            '[[Improved Initiative]], [[Concentrated Splash]].'),
                  ('Extracts', '[[Heightened Awareness]], [[Shield]], [[Investigative Mind]], [[Fox\'s Cunning]], [[Haste]], [[Tongues]], '
                               '[[Invisibility, Greater|greater invisibility]], [[Contact Other Plane]], [[True Seeing]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); cognatogen'), (2, 'Perfect recall; Discovery: Precise Bombs'),
                   (3, 'Weapon Focus (bomb)'), (4, 'Discovery: Collective Memory; Int +1; Investigative Mind'),
                   (5, 'Extra Discovery (Frost Bomb)'), (6, 'Discovery: Tanglefoot Bomb'), (7, 'Rapid Shot; Haste, Tongues'),
                   (8, 'Discovery: Fast Bombs; Int +1'), (9, 'Improved Initiative'), (10, 'Discovery: Blinding Bomb'), (11, 'Iron Will'),
                   (12, 'Discovery: Greater Cognatogen'), (13, 'Extra Discovery (Dispelling Bomb); Contact Other Plane'),
                   (14, 'Discovery: Force Bomb'), (15, 'Concentrated Splash'), (16, 'Discovery: Grand Cognatogen; True Seeing'),
                   (17, 'Toughness'), (18, 'Discovery: Confusion Bomb'), (19, 'Extra Bombs'), (20, 'Grand discovery: Awakened Intellect')],
           items=[('[[Headband of Vast Intelligence]]', 'stacks with the cognatogen'), ('[[Belt of Incredible Dexterity]]', 'bomb attacks'),
                  ('[[Boro Bead]]', 'recall an extract'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No physical mutagen unless you spend a discovery on [[Mutagen]].', 'The cognatogen lowers a physical score and leaves ability '
                 'damage behind from greater cognatogen on.', 'Low Str and Dex 14: you are fragile.'],
           eitr='As the Bomber.', ask=[ask['eitr']], classes=A)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Preservationist', rating=4, tags=['summoner', 'ranged'],
           pitch='Bottled allies: the [[Preservationist]] gets summon nature\'s ally as extracts, reaching IV at 8th, VII at 14th and IX at 18th, '
                 'while keeping bombs and mutagen. Summons flank, block and grab while you bomb.',
           online='2nd (summon nature\'s ally I); strong at 8th (IV as a 3rd-level extract) and 14th (VII as a 5th-level extract).',
           round='Round 1: open a bottled ally (a standard action like any extract) in the foe\'s path. Round 2+: bombs while the summon fights. '
                 'Bottled allies last as the spell does.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 11, Dex 14, Con 14, Int 18 (16 + 2), Wis 12, Cha 12. Increases to Int.'),
                  ('Archetype', '[[Preservationist]].'),
                  ('Discoveries', '[[Precise Bombs]], [[Infusion]], [[Frost Bomb]], [[Fast Bombs]], [[Blinding Bomb]], [[Dispelling Bomb]], '
                                  '[[Force Bomb]].'),
                  ('Feats', '[[Spell Focus]] (conjuration) and [[Augment Summoning]] (+4 Str and Con on summons; agree with your GM that bottled '
                            'allies count), [[Point-Blank Shot]], [[Precise Shot]], [[Improved Initiative]], [[Iron Will]].'),
                  ('Extracts', 'Bottled allies, plus [[Shield]], [[Haste]], [[Displacement]], [[Invisibility, Greater|greater invisibility]].')],
           levels=[(1, 'Spell Focus (conjuration), Point-Blank Shot (human)'), (2, 'Bottled ally I; Discovery: Precise Bombs'),
                   (3, 'Augment Summoning'), (4, 'Discovery: Frost Bomb; Int +1'), (5, 'Bottled ally II; Precise Shot'),
                   (6, 'Discovery: Infusion'), (7, 'Improved Initiative; Haste'), (8, 'Bottled ally III (summon nature\'s ally IV); Discovery: '
                   'Fast Bombs'), (9, 'Iron Will'), (10, 'Bottled ally IV (V); Discovery: Blinding Bomb'), (11, 'Extra Discovery (Tanglefoot Bomb)'),
                   (12, 'Discovery: Dispelling Bomb'), (13, 'Toughness'), (14, 'Bottled ally V (VII); Discovery: Force Bomb'),
                   (15, 'Weapon Focus (bomb)'), (16, 'Discovery: Confusion Bomb'), (17, 'Extra Discovery (Sticky Bomb)'),
                   (18, 'Bottled ally VI (IX)'), (19, 'Rapid Shot'), (20, 'Grand discovery: Awakened Intellect')],
           items=[('[[Headband of Vast Intelligence]]', 'more extracts for summons'), ('[[Boro Bead]]', 'recall a summon'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Handy Haversack]]', 'bottles to hand')],
           weak=['Summons take time to run at the table; decide their actions before your turn.', 'A summon uses an extract slot you might want for '
                 'haste or displacement.', 'No 18th-level discovery (bottled ally VI takes it).'],
           eitr='Precise Shot comes before Point-Blank Shot. Augment Summoning is unchanged.', ask=[ask['summons']], classes=A)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Interrogator', rating=3, tags=['face', 'control', 'skills'],
           pitch='No bombs: injections with serums instead. A melee touch delivers charm, hypnosis, confusion, suggestion, hold person or truth '
                 'serum, with –2 on the Will save. Intimidate and Sense Motive join your class skills. The alchemist as spy and enforcer.',
           online='1st (charm and hypnosis serums); strong at 8th (compliance and paralytic serums).',
           round='Out of combat: a truth or charming injection on a captive or a mark. Round 1: [[Invisibility]] or close in. Round 2+: a paralytic '
                 'or confusion injection on the most dangerous foe (melee touch), then let the party finish it.',
           build=[('Race', '[[Human]], or a [[Half-Elf]] for social skills.'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 19 (17 + 2), Wis 12, Cha 12. Increases to Int.'),
                  ('Archetype', '[[Interrogator]]. It replaces bombs and the mutagen; it combines with [[Chirurgeon]], which changes neither.'),
                  ('Discoveries', '[[Infusion]], [[Spontaneous Healing]], [[Pheromones]], [[Vestigial Arm]], [[Chameleon]], [[Combine Extracts]].'),
                  ('Feats', '[[Persuasive]], [[Iron Will]], [[Improved Initiative]], [[Dodge]], [[Skill Focus]] (Diplomacy), [[Toughness]].'),
                  ('Extracts', '[[Disguise Self]], [[Shield]], [[Invisibility]], [[Detect Thoughts]], [[Eagle\'s Splendor]], [[Tongues]], '
                               '[[Discern Lies]], [[Invisibility, Greater|greater invisibility]].')],
           levels=[(1, 'Persuasive, Iron Will (human); charming and hypnosis serums'), (2, 'Discovery: Pheromones'), (3, 'Improved Initiative'),
                   (4, 'Discovery: Infusion; Int +1; Invisibility, Detect Thoughts'), (5, 'Dodge'), (6, 'Confusion serum; Discovery: Vestigial Arm'),
                   (7, 'Skill Focus (Diplomacy); Tongues'), (8, 'Compliance and paralytic serums; Discovery: Spontaneous Healing'),
                   (9, 'Toughness'), (10, 'Discovery: Combine Extracts; Discern Lies'), (11, 'Extra Discovery (Chameleon)'),
                   (12, 'Memory modification serum; Discovery: Healing Touch'), (13, 'Lightning Reflexes'), (14, 'Discovery: Preserve Organs'),
                   (15, 'Alertness'), (16, 'Discovery: Wings'), (17, 'Extra Discovery (Lingering Spirit)'), (18, 'Discovery: Preserve Organs'),
                   (19, 'Skill Focus (Sense Motive)'), (20, 'Grand discovery: Awakened Intellect')],
           items=[('[[Headband of Vast Intelligence]]', 'serum DCs'), ('[[Cloak of Resistance]]', 'saves'), ('[[Mithral]] chain shirt', 'AC in melee'),
                  ('[[Ring of Protection]]', 'AC')],
           weak=['Injections need a melee touch, and a d8 with light armor must step into reach.', 'Mind-affecting serums fail on undead, '
                 'constructs and vermin.', 'No bombs and no mutagen.'],
           eitr='Nothing in this path depends on EitR.', classes=A)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Saboteur', rating=4, tags=['ranged', 'stealth', 'blaster'],
           pitch='A stealthy bomber. The [[Saboteur]]\'s chameleon mutagen gives a Stealth bonus and a climb speed; greater chameleon mutagen at 12th '
                 'adds hide in plain sight anywhere, and the true chameleon mutagen at 20th is permanent greater invisibility while it lasts. '
                 'Complex bomb mixes two bomb types in one throw.',
           online='1st (chameleon mutagen); strong at 8th (fast bombs) and 12th (hide in plain sight).',
           round='Before the fight: the chameleon mutagen and a high perch (climb speed). Round 1: bombs from hiding. Round 2+: bombs, moving between '
                 'hiding places when you can.',
           build=[('Race', '[[Ratfolk]] (Small, Dex and Int, 1/6 of a discovery a level as the favored class bonus) or [[Human]].'),
                  ('Scores', 'Str 6 (8 – 2), Dex 18 (16 + 2), Con 14, Int 19 (17 + 2), Wis 11, Cha 8. Increases to Int.'),
                  ('Archetype', '[[Saboteur]].'),
                  ('Discoveries', '[[Precise Bombs]], [[Smoke Bomb]], [[Frost Bomb]], [[Fast Bombs]], complex bomb, [[Stink Bomb]], greater, grand '
                                  'and true chameleon mutagen.'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (bomb), [[Rapid Shot]], [[Improved Initiative]], '
                            '[[Skill Focus]] (Stealth).'),
                  ('Extracts', '[[Shield]], [[Invisibility]], [[Haste]], [[Displacement]], [[Invisibility, Greater|greater invisibility]], '
                               '[[Caging Bomb Admixture]].')],
           levels=[(1, 'Point-Blank Shot; chameleon mutagen'), (2, 'Discovery: Precise Bombs'), (3, 'Precise Shot'),
                   (4, 'Discovery: Smoke Bomb; Int +1'), (5, 'Weapon Focus (bomb)'), (6, 'Discovery: Frost Bomb'), (7, 'Rapid Shot; Haste'),
                   (8, 'Discovery: Fast Bombs; Int +1'), (9, 'Improved Initiative'), (10, 'Discovery: complex bomb'),
                   (11, 'Skill Focus (Stealth)'), (12, 'Discovery: greater chameleon mutagen'), (13, 'Iron Will'), (14, 'Discovery: Stink Bomb'),
                   (15, 'Concentrated Splash'), (16, 'Discovery: grand chameleon mutagen'), (17, 'Toughness'), (18, 'Discovery: Blinding Bomb'),
                   (19, 'Extra Bombs'), (20, 'Grand discovery: true chameleon mutagen')],
           items=[('[[Headband of Vast Intelligence]]', 'damage and DCs'), ('[[Belt of Incredible Dexterity]]', 'attacks and Stealth'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Boro Bead]]', 'recall an extract')],
           weak=['A bomb gives away your position unless you hide again.', 'Str 6: watch your carrying capacity.', 'The chameleon mutagen costs '
                 'Strength, not a mental score; no physical mutagen.'],
           eitr='As the Bomber.', ask=[ask['eitr'], ask['races']], classes=A)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Master Chymist', rating=4, tags=['melee', 'natural attacks', 'prestige'],
           pitch='A brute who leaves at 7th for the [[Master Chymist]]: d10, full BAB, a mutagenic alter ego you switch into, brutality on damage, '
                 'and advanced mutagens. Its levels add to bomb damage and advance extracts at 7 of 10 levels.',
           online='2nd (feral mutagen); strong at 8th (master chymist: full BAB) and 14th (four advanced mutagens).',
           round='Before the fight: switch to your mutagenic form (mutate). Round 1: [[Haste]] or charge. Round 2+: full attack with claws and bite.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 14, Wis 11, Cha 8. Increases to Str.'),
                  ('Archetype', 'None, or [[Beastmorph]] (its 3rd- and 6th-level mutagen powers come before you leave).'),
                  ('Discoveries', '[[Feral Mutagen]] (a requirement), [[Spontaneous Healing]], [[Wings]], then after you return [[Fast Bombs]] and '
                                  '[[Healing Touch]].'),
                  ('Feats', '[[Improved Initiative]], [[Toughness]], [[Power Attack]], [[Improved Natural Attack]], [[Rending Claws]], [[Eldritch '
                            'Claws]], [[Lunge]].'),
                  ('Extracts', '[[Enlarge Person]], [[Shield]], [[Barkskin]], [[Haste]], [[Heroism]], [[Stoneskin]], [[Freedom of Movement]].')],
           levels=[(1, 'Toughness, Improved Initiative (human); Enlarge Person'), (2, 'Discovery: Feral Mutagen'), (3, 'Power Attack'),
                   (4, 'Discovery: Spontaneous Healing; Str +1; Barkskin'), (5, 'Extra Discovery (Preserve Organs)'), (6, 'Discovery: Wings'),
                   (7, 'Improved Natural Attack (bite); Haste'), (8, 'Master chymist 1: mutagenic form, mutate; Str +1'),
                   (9, 'Rending Claws; master chymist 2: advanced mutagen'), (10, 'Master chymist 3: brutality +2'),
                   (11, 'Eldritch Claws'), (12, 'Master chymist 5; Str +1'), (13, 'Lunge'), (15, 'Improved Natural Attack (claw)'),
                   (17, 'Iron Will; master chymist 10'), (18, 'Alchemist 8: Discovery: Fast Bombs'), (19, 'Combat Reflexes'),
                   (20, 'Alchemist 10: Discovery: Healing Touch; Str +1')],
           items=[('[[Amulet of Mighty Fists]]', 'every natural attack'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Amulet of Natural Armor]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No persistent mutagen, greater or grand mutagen: alchemist level stops at 7 until 18th.', 'Two alignments and an alter ego to '
                 'roleplay.', 'Extracts lag: caster level at 20th is 17 (alchemist 10 plus 7 advancing levels).'],
           eitr='Power Attack is removed (Risky Strike is free).',
           multiclass='Alchemist 7 / Master Chymist 10 / Alchemist 3. Caster level at 20th: 17.',
           classes=[['Alchemist', 10], ['Master Chymist', 10]],
           sequence=[['Alchemist', 7], ['Master Chymist', 10], ['Alchemist', 3]])

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Crypt Breaker', rating=3, tags=['skills', 'traps', 'ranged'],
           pitch='The dungeon delver: acid alkahest bombs aimed at constructs and corporeal undead, trapfinding with alchemist levels as rogue '
                 'levels, a draught for +4 Perception and darkvision or scent, and the rogue\'s trap talents as discoveries.',
           online='1st (trapfinding and alkahest bombs); strong at 8th (fast bombs) and 14th (enhanced alkahest).',
           round='Exploring: drink the draught, lead with Perception and Disable Device. Round 1: an acid bomb at the construct or undead. Round 2+: '
                 'bombs, switching bomb types for other foes.',
           build=[('Race', '[[Human]], or a [[Dwarf]] for a cautious delver.'),
                  ('Scores', 'Str 8, Dex 16, Con 14, Int 19 (17 + 2), Wis 11, Cha 8. Increases to Int.'),
                  ('Archetype', '[[Crypt Breaker]].'),
                  ('Discoveries', '[[Precise Bombs]], trap spotter (rogue talent), [[Frost Bomb]], [[Fast Bombs]], [[Blinding Bomb]], [[Sunlight '
                                  'Bomb]], [[Force Bomb]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (bomb), [[Rapid Shot]], [[Improved Initiative]], '
                            '[[Skill Focus]] (Disable Device).'),
                  ('Extracts', '[[Heightened Awareness]], [[Shield]], [[See Invisibility]], [[Haste]], [[Remove Curse]], [[Death Ward]], '
                               '[[True Seeing]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); trapfinding'), (2, 'Discovery: Precise Bombs'), (3, 'Weapon Focus (bomb)'),
                   (4, 'Discovery: trap spotter (rogue talent); Int +1; See Invisibility'), (5, 'Skill Focus (Disable Device)'),
                   (6, 'Discovery: Frost Bomb'), (7, 'Rapid Shot; Haste, Remove Curse'), (8, 'Discovery: Fast Bombs; Int +1'),
                   (9, 'Improved Initiative'), (10, 'Discovery: Blinding Bomb; Death Ward'), (11, 'Iron Will'), (12, 'Discovery: Sunlight Bomb'),
                   (13, 'Concentrated Splash'), (14, 'Enhanced alkahest; Discovery: Force Bomb'), (15, 'Toughness'),
                   (16, 'Discovery: Dispelling Bomb; True Seeing'), (17, 'Extra Discovery (Confusion Bomb)'), (18, 'Discovery: Sticky Bomb'),
                   (19, 'Extra Bombs'), (20, 'Grand discovery: Awakened Intellect')],
           items=[('Masterwork thieves\' tools', 'Disable Device'), ('[[Headband of Vast Intelligence]]', 'bombs and skills'),
                  ('[[Goggles of Night]]', 'darkvision without the draught'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No mutagen and no Brew Potion.', 'The draught gives light blindness while it lasts.', 'Alkahest bombs are acid: some foes resist it.'],
           eitr='As the Bomber.', ask=[ask['eitr']], classes=A, lost=['Brew Potion'])
