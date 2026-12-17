"""Rogue tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Rogue BAB by level: 1st +0, 3rd +2, 5th +3, 7th +5, 9th +6, 11th +8, 13th +9, 15th +11, 17th +12, 19th +14. Feats come at odd levels,
talents (T) at even levels, rogue's edge at 5th, 10th, 15th and 20th.
"""

UR = [['Rogue (Unchained)', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Twelve ways to play a rogue, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, feats, talents and items, then a level table. Use it with the rated chapters: every '
        'name links to its rating. Paths assume the Unchained rogue, 25-point buy and official rules; (T) marks a rogue talent and "edge" the rogue\'s '
        'edge skill. The teal EitR line says what changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Twin Blades', rating=5, tags=['melee', 'default'],
           pitch='Two short swords, Dex to damage from finesse training, a flanking partner, and debilitating injury on every hit. The first sample build.',
           online='1st ([[Two-Weapon Fighting]]); strong at 4th (debilitating injury) and 9th ([[Improved Two-Weapon Fighting]]).',
           round='Round 1: attack a flat-footed foe, or move to flank. Round 2+: full attack with both blades; each sneak attack bewilders (you and the '
                 'party hit more) or disorients (it misses you more).',
           build=[('Race', '[[Human]] (bonus feat, favored class talents), [[Goblin]] or [[Hobgoblin]].'),
                  ('Scores', 'Str 10, Dex 18, Con 14, Int 13, Wis 12, Cha 8.'),
                  ('Archetype', 'None, or [[Scout]] for sneak attacks without a flank.'),
                  ('Traits', '[[Reactionary]], [[Indomitable Faith]].'),
                  ('Feats', 'The two-weapon column of the feat plans: [[Two-Weapon Fighting]], [[Improved Initiative]], [[Dodge]], [[Combat Reflexes]], '
                            '[[Improved Two-Weapon Fighting]], [[Improved Critical]], [[Greater Two-Weapon Fighting]].'),
                  ('Talents', '[[Weapon Training]], [[Minor Magic]], [[Major Magic]] ([[Vanish]]), [[Offensive Defense]], [[Dispelling Attack]], '
                              '[[Improved Evasion]], [[Opportunist]], [[Double Debilitation]].')],
           levels=[(1, 'Two-Weapon Fighting, Improved Initiative (human); Weapon Finesse free'), (2, 'Weapon Training (T)'),
                   (3, 'Dodge; finesse training: short sword'), (4, 'Minor Magic (T); debilitating injury'), (5, 'Combat Reflexes; edge: Stealth'),
                   (6, 'Major Magic (T): vanish'), (8, 'Offensive Defense (T)'), (9, 'Improved Two-Weapon Fighting'),
                   (10, 'Dispelling Attack (T); edge: Acrobatics'), (11, 'Improved Critical'), (12, 'Improved Evasion (T)'),
                   (14, 'Opportunist (T)'), (15, 'Greater Two-Weapon Fighting'), (16, 'Double Debilitation (T)'), (20, 'Master strike')],
           items=[('[[Mithral chain shirt]]', 'AC with evasion'), ('[[Belt of Incredible Dexterity]]', 'attack, damage, AC'),
                  ('[[Cloak of Resistance]]', 'weak saves'), ('[[Boots of Speed]]', 'one more attack')],
           weak=['Needs a melee partner for flanks; alone, use vanish or a feint.', 'Two enchanted weapons cost twice as much.'],
           eitr='Weapon Finesse is removed (you get Deft Maneuvers instead). Greater Two-Weapon Fighting gives both extra attacks at BAB +6 '
                'and +11: Improved Two-Weapon Fighting is gone, so 9th frees a feat.',
           ask=[ask['offensive']], classes=UR)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Arcane Trickster', rating=5, tags=['caster', 'ranged'],
           pitch='Rogue 1, wizard 3, then ten levels of arcane trickster: full wizard casting, invisibility, and sneak attack on every ray. The second sample build.',
           online='5th (enters arcane trickster); strong at 9th trickster level (invisible thief).',
           round='Before the fight: invisibility. Round 1: a ray (such as [[Scorching Ray]]) at a flat-footed foe within 30 ft.: each ray adds sneak '
                 'attack. Later: greater invisibility as a free action, and tricky spells cast without a sound or gesture.',
           build=[('Race', 'Elf, [[Tiefling]] or a 25 RP custom race (Int and Dex).'),
                  ('Scores', 'Str 8, Dex 16, Con 14, Int 17, Wis 11, Cha 8.'),
                  ('Classes', 'Rogue 1 / wizard 3 / arcane trickster 10, then wizard to 20th.'),
                  ('Feats', '[[Accomplished Sneak Attacker]] by 3rd (sneak attack +2d6 for entry), [[Point-Blank Shot]], [[Precise Shot]], '
                            '[[Improved Initiative]]; wizard metamagic later.'),
                  ('Spells', '[[Invisibility]], [[Scorching Ray]], [[Greater Invisibility]], then the wizard list.')],
           levels=[(1, 'Rogue 1: sneak attack +1d6; Point-Blank Shot'), (2, 'Wizard 1'), (3, 'Wizard 2; Accomplished Sneak Attacker'),
                   (4, 'Wizard 3: 2nd-level spells and mage hand'), (5, 'Arcane trickster 1'), (6, 'Arcane trickster 2: +1d6 sneak attack'),
                   (9, 'Arcane trickster 5: tricky spells'), (13, 'Arcane trickster 9: invisible thief'), (14, 'Arcane trickster 10: surprise spells'),
                   (20, 'Wizard 9')],
           items=[('[[Headband of Vast Intelligence]]', 'spells and skills'), ('[[Wand of invisibility]]', 'before you have the spell'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['A d6 caster\'s hit points.', 'Sneak attack only within 30 ft. and against foes not immune to precision damage.'],
           eitr='Point-Blank Shot needs Precise Shot first. Nothing else changes.',
           ask=[ask['accomplished'], ask['race']], multiclass='Rogue 1 / Wizard 3 / Arcane Trickster 10 / Wizard 6',
           classes=[['Rogue (Unchained)', 1], ['Wizard', 9], ['Arcane Trickster', 10]],
           sequence=[['Rogue (Unchained)', 1], ['Wizard', 3], ['Arcane Trickster', 10], ['Wizard', 6]])

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Knife Master', rating=4, tags=['melee'],
           pitch='Daggers and kukris with d8 sneak dice, a dodge bonus against light blades, and a thrown dagger when the foe is out of reach.',
           online='1st (d8 sneak dice); grows with every sneak die.',
           round='Full attack with two light blades; throw daggers within 30 ft. when you can\'t reach a flank.',
           build=[('Race', '[[Human]], [[Goblin]] or [[Halfling]].'), ('Scores', 'Str 10, Dex 18, Con 14, Int 13, Wis 12, Cha 8.'),
                  ('Archetype', '[[Knife Master]] (sneak dice are d8s with daggers and similar blades, d4s otherwise).'),
                  ('Feats', '[[Two-Weapon Fighting]], [[Improved Initiative]], [[Quick Draw]], [[Weapon Focus]], [[Improved Two-Weapon Fighting]].'),
                  ('Talents', '[[Weapon Training]], [[Offensive Defense]], [[Minor Magic]], [[Major Magic]], [[Improved Evasion]], [[Opportunist]].')],
           levels=[(1, 'Two-Weapon Fighting, Improved Initiative (human)'), (3, 'Quick Draw; finesse training: dagger'), (4, 'Offensive Defense (T)'),
                   (5, 'Combat Reflexes'), (9, 'Improved Two-Weapon Fighting'), (11, 'finesse training: kukri (needs proficiency)'),
                   (12, 'Improved Evasion (T)'), (14, 'Opportunist (T)')],
           items=[('[[Dagger]]', 'light and thrown'), ('[[Kukri]]', '18–20, needs proficiency'), ('[[Belt of Incredible Dexterity]]', 'everything')],
           weak=['d4 sneak dice with any other weapon, rays included.', 'Daggers have small base dice.'],
           eitr='Weapon Focus covers the light blades group: one feat for daggers and kukris.', classes=UR)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Feint Duelist', rating=4, tags=['melee', 'solo'],
           pitch='A rapier and [[Greater Feint]]: the feinted foe loses its Dex against every melee attack until your next turn, so you and the party get sneak attacks without a flank.',
           online='1st ([[Improved Feint]] for a human); strong at 9th (Greater Feint).',
           round='Move action: feint (Bluff). Standard: attack with sneak attack. From 9th the feint lasts a round for everyone\'s melee attacks.',
           build=[('Race', '[[Human]] or [[Half-Elf]] (feint favored class bonus).'), ('Scores', 'Str 8, Dex 16, Con 14, Int 14, Wis 12, Cha 14.'),
                  ('Archetype', 'None, or [[Rake]] for Intimidate.'), ('Traits', '[[Reactionary]], [[Clever Wordplay]] (Bluff on Int).'),
                  ('Feats', 'The feint column of the feat plans: [[Combat Expertise]], [[Improved Feint]], [[Dodge]], [[Greater Feint]], [[Improved Critical]].'),
                  ('Talents', '[[Weapon Training]], [[Minor Magic]], [[Major Magic]], [[Offensive Defense]], [[Dispelling Attack]].')],
           levels=[(1, 'Combat Expertise, Improved Feint (human)'), (3, 'Dodge; finesse training: rapier'), (5, 'Improved Initiative; edge: Bluff'),
                   (9, 'Greater Feint'), (11, 'Improved Critical'), (15, 'Combat Reflexes')],
           items=[('[[Rapier]]', '18–20'), ('[[Mithral chain shirt]]', 'AC'), ('[[Belt of Incredible Dexterity]]', 'attack and damage')],
           weak=['Feinting costs a move action: one attack a round until Greater Feint, and fewer full attacks.', 'Creatures with no Int or that can\'t be fooled.'],
           eitr='Combat Expertise and Improved Feint are removed; Deft Maneuvers (Dex 13) lets you feint as a move action, so Greater Feint costs two feats.',
           classes=UR)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Vanisher', rating=4, tags=['melee', 'stealth'],
           pitch='Ninja tricks for a rogue: 1 ki, a swift action, and you vanish; your next attack is a sneak attack. From 10th, invisible blade makes it greater invisibility.',
           online='4th (ki pool and vanishing trick); peaks at 10th ([[Invisible Blade]] through [[Master Tricks]]).',
           round='Swift: [[Vanishing Trick]]. Then attack: the first hit is a sneak attack (normal invisibility ends). From 10th every attack is.',
           build=[('Race', '[[Human]] or [[Vanara]] (Wis for ki).'), ('Scores', 'Str 10, Dex 18, Con 14, Int 12, Wis 14, Cha 7.'),
                  ('Feats', '[[Two-Weapon Fighting]], [[Improved Initiative]], [[Dodge]], [[Combat Reflexes]].'),
                  ('Talents', '[[Ki Pool]], [[Ninja Trick]] (vanishing trick), [[Unlock Ki]], [[Master Tricks]] (invisible blade).')],
           levels=[(2, 'Ki Pool (T)'), (4, 'Ninja Trick (T): Vanishing Trick'), (6, 'Ninja Trick (T): Shadow Clone'), (8, 'Weapon Training (T)'),
                   (10, 'Master Tricks (T): Invisible Blade'), (12, 'Unlock Ki (T)')],
           items=[('[[Belt of Incredible Dexterity]]', 'attack and damage'), ('Headband of Inspired Wisdom', 'more ki')],
           weak=['Ki pool is Wis modifier only (minimum 1) until [[Unlock Ki]].', 'See invisibility and blindsight undo it.'],
           ask=[ask['ninja']], classes=UR)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Shadow Sniper', rating=3, tags=['ranged', 'stealth'],
           pitch='A shortbow from hiding within 30 ft. The Sniper archetype extends the range; the Stealth unlocks keep the foe denied Dex for your whole turn from 15th.',
           online='1st (Point-Blank and Precise Shot); strong at 9th ([[Manyshot]]) and 15th (Stealth unlock).',
           round='Round 1: shoot a flat-footed foe. Later: shoot and hide again (sniping), or full attack when a flank is open for your ally.',
           build=[('Race', '[[Human]], [[Elf]] or [[Halfling]].'), ('Scores', 'Str 12, Dex 18, Con 14, Int 13, Wis 12, Cha 7.'),
                  ('Archetype', '[[Sniper]] (range penalties halved; sneak range +10 ft. at 3rd and every 3 levels).'),
                  ('Feats', 'The sniper column of the feat plans: [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Manyshot]], [[Clustered Shots]].'),
                  ('Talents', '[[Weapon Training]], [[Stealthy Sniper]], [[Superior Sniper]], [[Improved Evasion]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human)'), (3, 'Rapid Shot'), (5, 'Improved Initiative; edge: Stealth'), (7, 'Deadly Aim'),
                   (8, 'Stealthy Sniper (T)'), (9, 'Manyshot'), (11, 'Clustered Shots'), (14, 'Superior Sniper (T)'), (15, 'Improved Precise Shot')],
           items=[('[[Shortbow]]', 'composite'), ('[[Cloak of Elvenkind]]', 'Stealth'), ('[[Belt of Incredible Dexterity]]', 'attack')],
           weak=['Sneak attack ends at 30 ft. without the archetype.', 'Sniping is a move action at a Stealth penalty: one shot a round.'],
           eitr='Point-Blank Shot and Rapid Shot need Precise Shot first. Deadly Aim becomes the free Risky Strike option.', classes=UR)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Scout', rating=4, tags=['melee', 'mobile'],
           pitch='Sneak attack on a charge from 4th and after moving more than 10 ft. from 8th: no flank needed, so you pick your target.',
           online='4th (scout\'s charge); strong at 8th (skirmisher).',
           round='Move more than 10 ft. and attack: a sneak attack. With [[Spring Attack]], move in, strike and move out.',
           build=[('Race', '[[Human]] or [[Hobgoblin]].'), ('Scores', 'Str 10, Dex 18, Con 14, Int 13, Wis 12, Cha 8.'),
                  ('Archetype', '[[Scout]] (gives up only the uncanny dodge lines).'),
                  ('Feats', '[[Dodge]], [[Mobility]], [[Spring Attack]] (BAB +4), [[Improved Initiative]], [[Lunge]].'),
                  ('Talents', '[[Weapon Training]], [[Positioning Attack]], [[Fast Stealth]], [[Improved Evasion]].')],
           levels=[(1, 'Dodge, Improved Initiative (human)'), (3, 'Mobility; finesse training: rapier'), (4, 'Scout\'s charge'),
                   (7, 'Spring Attack (BAB +5)'), (8, 'Skirmisher'), (9, 'Lunge')],
           items=[('[[Rapier]]', 'one good weapon'), ('[[Boots of Speed]]', 'more movement')],
           weak=['One attack a round on most turns.', 'Not against foes with uncanny dodge.'],
           eitr='Dodge includes Mobility, so Spring Attack costs a feat less.', classes=UR)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Thug Enforcer', rating=3, tags=['melee', 'control'],
           pitch='A sap, nonlethal sneak attacks that demoralize, and [[Shatter Defenses]]: shaken foes are flat-footed to you, so you sneak attack without a flank.',
           online='1st ([[Enforcer]] with a sap); strong at 9th ([[Shatter Defenses]], BAB +6).',
           round='Hit with the sap: Enforcer demoralizes for free. From 9th every shaken foe you hit is flat-footed to you until your next turn, '
                 'so the rest of your full attack is sneak attacks. The Thug archetype makes the shaken last longer or frightens.',
           build=[('Race', '[[Half-Orc]] (Intimidate) or [[Human]].'), ('Scores', 'Str 10, Dex 18, Con 14, Int 10, Wis 12, Cha 11.'),
                  ('Archetype', '[[Thug]] (longer shaken, frightened; trade a sneak die to sicken from 3rd).'),
                  ('Traits', '[[Reactionary]], [[Dirty Fighter]].'),
                  ('Feats', '[[Enforcer]], [[Weapon Focus]] (sap), [[Sap Adept]], [[Dazzling Display]], [[Sap Master]], [[Shatter Defenses]], '
                            '[[Two-Weapon Fighting]].'),
                  ('Talents', '[[Weapon Training]] (if Weapon Focus is not a feat), [[Offensive Defense]], [[Knock-Out Blow]], [[Improved Evasion]], [[Opportunist]].'),
                  ('Edge', 'Intimidate (frightened at 5 ranks over the DC).')],
           levels=[(1, 'Enforcer, Sap Adept (human)'), (2, 'Offensive Defense (T)'), (3, 'Weapon Focus: sap; finesse training: sap'),
                   (4, 'Knock-Out Blow (T)'), (5, 'Dazzling Display; edge: Intimidate'), (7, 'Sap Master'), (9, 'Shatter Defenses'),
                   (11, 'Two-Weapon Fighting'), (12, 'Improved Evasion (T)'), (14, 'Opportunist (T)')],
           items=[('[[Sap]]', 'nonlethal, finessable'), ('[[Belt of Incredible Dexterity]]', 'attack and damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Creatures immune to fear or to nonlethal damage.', 'Nonlethal only, unless you switch weapons.'],
           eitr='Shatter Defenses is reworded in EitR: read its text and agree how it works (Ask Your GM).', ask=[ask['eitr'], ask['old']], classes=UR)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Trapfinder', rating=3, tags=['skills', 'support'],
           pitch='The best skill user in the game: trap spotter, certainty, skill mastery and four rogue\'s edge skills, with a rapier for flanks.',
           online='2nd ([[Trap Spotter]]); 5th (first skill unlock).',
           round='Out of combat: scout, find and disarm traps, open locks, use wands. In combat: flank, or use a wand when you can\'t.',
           build=[('Race', '[[Human]], [[Elf]] or [[Ratfolk]] (Int for ranks).'), ('Scores', 'Str 10, Dex 16, Con 14, Int 16, Wis 12, Cha 8.'),
                  ('Archetype', 'None, or [[Burglar]] or [[Escapologist]].'), ('Traits', '[[Pragmatic Activator]] (UMD on Int), [[Reactionary]].'),
                  ('Feats', '[[Skill Focus]] (Disable Device), [[Improved Initiative]], [[Signature Skill]], [[Dodge]].'),
                  ('Talents', '[[Trap Spotter]], [[Fast Stealth]], [[Certainty]], [[Quick Disable]], [[Skill Mastery]], [[Cutting Edge]].'),
                  ('Edge', 'Disable Device, Stealth, Perception, Use Magic Device.')],
           levels=[(1, 'Skill Focus (Disable Device), Improved Initiative (human)'), (2, 'Trap Spotter (T)'), (3, 'Dodge'), (4, 'Fast Stealth (T)'),
                   (5, 'Signature Skill (Perception); edge: Disable Device'), (6, 'Certainty (T): Disable Device'), (8, 'Quick Disable (T)'),
                   (10, 'Skill Mastery (T); edge: Stealth'), (12, 'Cutting Edge (T)'), (15, 'edge: Use Magic Device'), (20, 'edge: Acrobatics')],
           items=[('[[Vest of Escape]]', 'Disable Device and Escape Artist'), ('[[Eyes of the Eagle]]', 'Perception'),
                  ('[[Headband of Vast Intelligence]]', 'more ranks')],
           weak=['Less damage than the combat paths.', 'Trap-heavy campaigns only reward it fully.'], classes=UR)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Face', rating=3, tags=['social', 'support'],
           pitch='The party\'s talker: Bluff and Diplomacy with rerolls, information from anyone, and a rapier for flanks.',
           online='2nd ([[Charmer]] or [[Honeyed Words]]); 5th (Diplomacy unlock).',
           round='Talk first. In combat, flank or feint; demoralize when you can\'t reach.',
           build=[('Race', '[[Half-Elf]] (feint and gather-information bonus), [[Halfling]] or [[Human]].'),
                  ('Scores', 'Str 8, Dex 16, Con 14, Int 14, Wis 12, Cha 14.'),
                  ('Archetype', '[[Discretion Specialist]] (+1/2 level on Bluff, Diplomacy and Intimidate) or [[Rake]].'),
                  ('Traits', '[[Clever Wordplay]], [[Reactionary]].'),
                  ('Feats', '[[Persuasive]], [[Improved Initiative]], [[Combat Expertise]], [[Improved Feint]], [[Skill Focus]] (Bluff).'),
                  ('Talents', '[[Charmer]], [[Honeyed Words]], [[Coax Information]], [[Black Market Connections]], [[Weapon Training]].'),
                  ('Edge', 'Diplomacy, Bluff, Sense Motive.')],
           levels=[(1, 'Persuasive, Improved Initiative (human)'), (2, 'Charmer (T)'), (3, 'Combat Expertise'), (4, 'Honeyed Words (T)'),
                   (5, 'Improved Feint; edge: Diplomacy'), (6, 'Coax Information (T)'), (8, 'Black Market Connections (T)'), (10, 'edge: Bluff'),
                   (15, 'edge: Sense Motive')],
           items=[('[[Hat of Disguise]]', 'disguise'), ('[[Mithral chain shirt]]', 'AC'), ('[[Rapier]]', 'one good weapon')],
           weak=['Thin combat feats.', 'Strong only where the campaign talks as much as it fights.'], classes=UR)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Eldritch Scoundrel', rating=3, tags=['caster'],
           pitch='A single-classed rogue who prepares wizard spells to 6th level, at the cost of slower sneak attack and fewer talents.',
           online='1st (spells); strong from 4th, when invisibility is a 2nd-level spell slot away.',
           round='Invisibility before the fight, then a sneak attack; or a ray within 30 ft. at a flat-footed foe. Buff yourself with mirror image and haste.',
           build=[('Race', '[[Elf]] or [[Tiefling]] (Int and Dex).'), ('Scores', 'Str 8, Dex 16, Con 14, Int 17, Wis 11, Cha 8.'),
                  ('Archetype', '[[Eldritch Scoundrel]]: sneak attack from 3rd (+1d6 at 3rd, 7th and every 4 levels), a talent every 4 levels.'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Improved Initiative]], [[Weapon Finesse]].'),
                  ('Spells', '[[Shield]], [[Invisibility]], [[Scorching Ray]], [[Greater Invisibility]].')],
           levels=[(1, 'Spells; Point-Blank Shot, Precise Shot (human)'), (3, 'Sneak attack +1d6; Improved Initiative'), (4, 'Rogue or ninja talent'),
                   (7, 'Sneak attack +2d6'), (8, 'Rogue talent'), (11, 'Sneak attack +3d6'), (12, 'Rogue talent')],
           items=[('[[Headband of Vast Intelligence]]', 'spells'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Sneak attack and talents arrive much slower.', 'No uncanny dodge unless you spend talents.'], classes=UR)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Shadowdancer', rating=3, tags=['stealth', 'mobile'],
           pitch='Rogue into Shadowdancer: hide in plain sight, a shadow companion, and teleporting between shadows.',
           online='Shadowdancer 1 (hide in plain sight); shadow jump from its 4th level.',
           round='Hide, strike from hiding (the foe is flat-footed), then shadow jump away. Your shadow companion drains Strength.',
           build=[('Race', '[[Fetchling]] (shadow blending) or [[Human]].'), ('Scores', 'Str 10, Dex 18, Con 14, Int 12, Wis 12, Cha 9.'),
                  ('Feats', '[[Combat Reflexes]], [[Dodge]], [[Mobility]] (entry), then [[Improved Initiative]], [[Two-Weapon Fighting]].'),
                  ('Skills', 'Stealth 5 ranks and Perform (dance) 2 ranks by 5th.'),
                  ('Talents', '[[Fast Stealth]], [[Weapon Training]]; the prestige class adds three more.')],
           levels=[(1, 'Dodge, Improved Initiative (human)'), (2, 'Weapon Training (T)'), (3, 'Mobility'), (4, 'Fast Stealth (T)'),
                   (5, 'Combat Reflexes'), (6, 'Shadowdancer 1: hide in plain sight'), (7, 'Shadowdancer 2: evasion, darkvision'),
                   (8, 'Shadowdancer 3: summon shadow, rogue talent'), (9, 'Shadowdancer 4: shadow jump 40 ft.'), (15, 'Shadowdancer 10: improved evasion, shadow master')],
           items=[('[[Cloak of Elvenkind]]', 'Stealth'), ('[[Belt of Incredible Dexterity]]', 'everything')],
           weak=['No sneak attack progression in the prestige class.', 'Bright light shuts off hide in plain sight.'],
           eitr='Dodge includes Mobility: entry costs a feat less.', multiclass='Rogue 5 / Shadowdancer 10 / Rogue 5',
           classes=[['Rogue (Unchained)', 10], ['Shadowdancer', 10]],
           sequence=[['Rogue (Unchained)', 5], ['Shadowdancer', 10], ['Rogue (Unchained)', 5]])
