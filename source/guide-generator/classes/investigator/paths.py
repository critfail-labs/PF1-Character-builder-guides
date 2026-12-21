"""Investigator tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Investigator: 3/4 BAB (+1 at 2nd, +3 at 4th, +4 at 6th, +6 at 8th, +8 at 11th, +9 at 12th, +11 at 15th, +12 at 16th). Feats at odd levels
(a human adds one at 1st); talents at 3rd and every odd level after; extract level N at 1st, 4th, 7th, 10th, 13th and 16th; ability
increases at 4th, 8th, 12th, 16th and 20th. Studied combat and studied strike from 4th, melee only. Every array costs 25 points before
racial modifiers. Class and archetype facts come from the texts in builder-ref (dumps in /tmp/inv/).

Level lines list feats first, then talents marked "(talent)" (rogue talents and discoveries too), then class features in lower case, then the
extracts (or spells known) worth adding. Deeds are "(deed)", amplifications and judgments "(power)", prestige features "(feature)".
"""

R = [['Investigator', 20]]

INTRO = ('Each path gives the race, ability scores, archetype, weapon, feats, talents and extracts, then a level table that runs from 1st to '
         '20th. Use it with the rated chapters: every name links to its rating. Paths assume 25-point buy and official rules; scores include '
         'racial modifiers. Level lines list feats first, then talents (marked "talent"), then class features, then the extracts worth adding '
         'to your formula book at that level; fill the rest from [[ch:spells]]. Ability increases (4th, 8th, 12th, 16th and 20th) go to the '
         'first score named in the Scores line unless it says otherwise. The teal EitR line says what changes if your table uses The Elephant '
         'in the Room.')


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fourteen ways to play an investigator, and how to build each one', key='build-paths')
    c.p(INTRO, 'small')
    c.auto('path_index')
    E = ask['eitr']

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Studied Duelist', rating=5, tags=['melee', 'default', 'skills'],
           pitch='The class as written, done well. You fight with a rapier, Dexterity to hit and, from 5th, Dexterity to damage with Fencing '
                 'Grace. Quick Study at 3rd lets you study a foe as a swift action, so studied combat (half your level to hit and damage) and '
                 'studied strike (extra d6s) are both ready in round one. Outside combat you are the party\'s skill expert: inspiration adds '
                 'a d6 free to every trained Knowledge, Linguistics and Spellcraft check, and to any other check for one use.',
           online='4th (studied combat and studied strike); strong at 5th (Fencing Grace, Sapping Offensive) and 9th (Studied Defense or Toppling '
                  'Strike).',
           round='Round 1: drink [[Shield]] or [[Heroism]] if you had warning, then move in and study the foe as a swift action (Quick Study). '
                 'Round 2+: full attack with the study bonus; when the foe is nearly down or about to flee, turn the last hit into a studied '
                 'strike, which ends the study.',
           build=[('Race', '[[Human]]: the bonus feat buys Improved Initiative at 1st. [[Half-Elf]] or [[Elf]] for an Int score.'),
                  ('Scores', 'Str 10, Dex 16, Con 14, Int 18 (16 + 2), Wis 10, Cha 10. Increases to Int, one to Dex at 8th (17) and 12th (18).'),
                  ('Archetype', 'None, or [[Empiricist]] for Int on Perception and Sense Motive (see the next path).'),
                  ('Weapon', 'A rapier. A short sword works too, but Fencing Grace names the rapier.'),
                  ('Feats', '[[Weapon Finesse]], [[Improved Initiative]], [[Weapon Focus]] (rapier), [[Fencing Grace]], [[Dodge]], '
                            '[[Extra Inspiration]], [[Improved Critical]], [[Critical Focus]], [[Bleeding Critical]], [[Iron Will]], '
                            '[[Lightning Reflexes]].'),
                  ('Talents', '[[Quick Study]], [[Sapping Offensive]], [[Amazing Inspiration]], [[Studied Defense]], [[Combat Inspiration]], '
                              '[[Prolonged Study]], [[Toppling Strike]], [[Blinding Strike]], [[Confusing Strike]].'),
                  ('Extracts', '[[Shield]], [[Cure Light Wounds]], [[Invisibility]], [[Cat\'s Grace]], [[Haste]], [[Heroism]], '
                               '[[Freedom of Movement]], [[Greater Invisibility]], [[Overland Flight]], [[True Seeing]].')],
           levels=[(1, 'Weapon Finesse, Improved Initiative (human); inspiration, trapfinding; Shield, Cure Light Wounds'),
                   (2, 'poison lore, poison resistance; Long Arm, True Strike'),
                   (3, 'Weapon Focus (rapier); Quick Study (talent); keen recollection'),
                   (4, 'studied combat, studied strike +1d6, swift alchemy; Invisibility, Cat\'s Grace'),
                   (5, 'Fencing Grace; Sapping Offensive (talent)'), (6, 'studied strike +2d6; Blur, Barkskin'),
                   (7, 'Dodge; Amazing Inspiration (talent); Haste, Heroism'), (8, 'studied strike +3d6; Displacement'),
                   (9, 'Extra Inspiration; Studied Defense (talent)'), (10, 'studied strike +4d6; Freedom of Movement, Greater Invisibility'),
                   (11, 'Improved Critical (rapier); Combat Inspiration (talent); poison immunity'), (12, 'studied strike +5d6; Death Ward'),
                   (13, 'Critical Focus; Prolonged Study (talent); Overland Flight'), (14, 'studied strike +6d6; Spell Resistance'),
                   (15, 'Bleeding Critical; Toppling Strike (talent)'), (16, 'studied strike +7d6; True Seeing, Transformation'),
                   (17, 'Iron Will; Blinding Strike (talent)'), (18, 'studied strike +8d6; Heal'),
                   (19, 'Lightning Reflexes; Confusing Strike (talent)'), (20, 'true inspiration; studied strike +9d6')],
           items=[('+1 [[Agile]] rapier', 'Dex to damage before Fencing Grace, then a straight +2'), ('[[Headband of Vast Intelligence]]', 'every skill and extract'),
                  ('[[Mithral]] [[Chain Shirt]]', 'AC with your Dex'), ('[[Cloak of Resistance]]', 'your bad Fortitude'),
                  ('[[Belt of Incredible Dexterity]]', 'attack, damage and AC')],
           weak=['One attack until 8th and a d8 Hit Die: you are a second-rank melee fighter, not a tank.',
                 'Studied strike ends the study, so a big strike costs you the study bonus on the next foe until you study again.'],
           eitr='Weapon Finesse is removed (the rapier uses Dex to hit by default): agree that Fencing Grace still works without it, then spend the '
                '1st-level feat on Toughness. Mobility is folded into Dodge.', classes=R, ask=[E])

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Empiricist', rating=5, tags=['skills', 'melee', 'face'],
           pitch='Intelligence does nearly everything. From 2nd level the empiricist uses Int for Disable Device, Perception, Sense Motive and Use '
                 'Magic Device, and for Diplomacy to gather information, so one score runs the skills that matter most out of combat. You '
                 'trade away poison lore, poison resistance and swift alchemy for it, and at 20th master intellect replaces true inspiration '
                 'with free inspiration on every skill and ability check. In combat you still have studied combat and a rapier.',
           online='2nd (ceaseless observation); strong at 4th (studied combat) and 7th (Amazing Inspiration).',
           round='Round 1: study the foe (a move action until Quick Study, then swift) and step in. Round 2+: attack with the study bonus, or use '
                 'your turn on a skill (Use Magic Device on a wand, Disable Device on a trap) while the fighters hold the line.',
           build=[('Race', '[[Human]], [[Elf]] or [[Half-Elf]] (+2 Int).'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 19 (17 + 2), Wis 12, Cha 10. Every increase to Int.'),
                  ('Archetype', '[[Empiricist]]. It combines with [[Conspirator]] or [[Forensic Physician]] for more free inspiration.'),
                  ('Weapon', 'A rapier with Fencing Grace, or a sword cane if you want the disguise (one-handed, so no Dex to hit).'),
                  ('Feats', '[[Weapon Finesse]], [[Skill Focus]] (Use Magic Device), [[Weapon Focus]] (rapier), [[Fencing Grace]], '
                            '[[Extra Inspiration]], [[Signature Skill]] (Perception), [[Iron Will]], [[Improved Initiative]], [[Dodge]], '
                            '[[Toughness]], [[Lightning Reflexes]].'),
                  ('Talents', '[[Quick Study]], [[Effortless Aid]], [[Amazing Inspiration]], [[Combat Inspiration]], [[Eidetic Recollection]], '
                              '[[Item Lore]], [[Expanded Inspiration]], [[Tenacious Inspiration]], [[Inspired Alertness]].'),
                  ('Extracts', '[[Identify]], [[Comprehend Languages]], [[Detect Secret Doors]], [[Invisibility]], [[Fox\'s Cunning]], '
                               '[[Arcane Sight]], [[Tongues]], [[Discern Lies]], [[Contact Other Plane]], [[True Seeing]].')],
           levels=[(1, 'Weapon Finesse, Skill Focus (Use Magic Device) (human); inspiration; Identify, Comprehend Languages'),
                   (2, 'ceaseless observation (archetype); Detect Secret Doors, Shield'),
                   (3, 'Weapon Focus (rapier); Quick Study (talent); keen recollection'),
                   (4, 'studied combat, studied strike +1d6, unfailing logic +2; Invisibility, Fox\'s Cunning'),
                   (5, 'Fencing Grace; Effortless Aid (talent)'), (6, 'studied strike +2d6; See Invisibility'),
                   (7, 'Extra Inspiration; Amazing Inspiration (talent); Arcane Sight, Tongues'), (8, 'unfailing logic +4; Haste'),
                   (9, 'Signature Skill (Perception); Combat Inspiration (talent)'), (10, 'Discern Lies, Freedom of Movement'),
                   (11, 'Iron Will; Eidetic Recollection (talent); poison immunity'), (12, 'Arcane Eye'),
                   (13, 'Improved Initiative; Item Lore (talent); Contact Other Plane'), (14, 'Sending'),
                   (15, 'Dodge; Expanded Inspiration (talent)'), (16, 'unfailing logic (immune to disbelieved illusions); True Seeing, Analyze Dweomer'),
                   (17, 'Toughness; Tenacious Inspiration (talent)'), (18, 'Heal'),
                   (19, 'Lightning Reflexes; Inspired Alertness (talent)'), (20, 'master intellect (archetype): free inspiration on every skill and ability check')],
           items=[('[[Headband of Vast Intelligence]]', 'the whole build in one item'), ('[[Eyes of the Eagle]]', 'Perception'),
                  ('+1 [[Agile]] rapier', 'damage before Fencing Grace'), ('[[Cloak of Resistance]]', 'saves'), ('[[Handy Haversack]]', 'tools and kits')],
           weak=['You lose poison resistance and swift alchemy, and you never get true inspiration.',
                 'Int-first scores leave Dex and Con low for a melee character: stay behind the fighter.'],
           eitr='Weapon Finesse is removed: agree Fencing Grace without it and spend the 1st-level feat on Toughness. Mobility is folded into '
                'Dodge. The archetype itself doesn\'t depend on EitR.', classes=R, ask=[E])

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Twin-Blade Mutagenist', rating=4, tags=['melee', 'two-weapon', 'self-buff'],
           pitch='Two short swords and a Dexterity mutagen. The alchemist discovery talent at 3rd buys [[Mutagen]]: +4 Dex and +2 natural armor for '
                 '10 minutes per level, at -2 Wis. With Two-Weapon Fighting from 1st you make two attacks a round long before other '
                 'investigators, and every one of them gets the studied combat bonus. Double Slice adds full Strength to the off hand (low here), '
                 'so the real gain is attack count and Two-Weapon Rend late.',
           online='4th (studied combat, mutagen); strong at 9th (Improved Two-Weapon Fighting).',
           round='Before the fight: drink the mutagen. Round 1: study and close. Round 2+: full attack with both swords; finish with a studied '
                 'strike on the last blow that drops the foe.',
           build=[('Race', '[[Human]] for two feats at 1st.'),
                  ('Scores', 'Str 10, Dex 19 (17 + 2), Con 14, Int 15, Wis 12, Cha 8. Increases to Dex (21 at 8th) and Int.'),
                  ('Archetype', 'None (keep alchemy for the mutagen).'),
                  ('Weapon', 'Two short swords. Both are light, so Weapon Finesse applies.'),
                  ('Feats', '[[Weapon Finesse]], [[Two-Weapon Fighting]], [[Double Slice]], [[Weapon Focus]] (short sword), [[Improved Two-Weapon Fighting]], '
                            '[[Dodge]], [[Improved Critical]], [[Two-Weapon Rend]], [[Critical Focus]], [[Iron Will]], [[Bleeding Critical]].'),
                  ('Talents', '[[Alchemist Discovery]] ([[Mutagen]]), [[Quick Study]], [[Sapping Offensive]], [[Studied Defense]], [[Combat Inspiration]], '
                              '[[Prolonged Study]], [[Toppling Strike]], [[Blinding Strike]], [[Confusing Strike]].'),
                  ('Extracts', '[[Shield]], [[Cure Light Wounds]], [[True Strike]], [[Blur]], [[Barkskin]], '
                               '[[Haste]], [[Displacement]], [[Greater Invisibility]], [[Stoneskin]].')],
           levels=[(1, 'Weapon Finesse, Two-Weapon Fighting (human); Shield, Cure Light Wounds'), (2, 'poison lore; True Strike'),
                   (3, 'Double Slice; Alchemist Discovery: mutagen (talent)'), (4, 'studied combat, studied strike +1d6; Blur, Barkskin'),
                   (5, 'Weapon Focus (short sword); Quick Study (talent)'), (6, 'studied strike +2d6; Cat\'s Grace'),
                   (7, 'Dodge; Sapping Offensive (talent); Haste, Displacement'), (8, 'studied strike +3d6'),
                   (9, 'Improved Two-Weapon Fighting; Studied Defense (talent)'), (10, 'Greater Invisibility, Stoneskin'),
                   (11, 'Improved Critical (short sword); Combat Inspiration (talent)'), (12, 'studied strike +5d6; Death Ward'),
                   (13, 'Critical Focus; Prolonged Study (talent); Spell Resistance'), (14, 'Communal Stoneskin'),
                   (15, 'Two-Weapon Rend; Toppling Strike (talent)'), (16, 'Transformation, Heal'),
                   (17, 'Iron Will; Blinding Strike (talent)'), (18, 'studied strike +8d6'),
                   (19, 'Bleeding Critical; Confusing Strike (talent)'), (20, 'true inspiration')],
           items=[('two +1 [[Agile]] short swords', 'Dex to damage on both hands'), ('[[Belt of Incredible Dexterity]]', 'everything'),
                  ('[[Mithral]] [[Chain Shirt]]', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Two magic weapons cost twice as much, and Agile on both is a big gold bill.',
                 'The mutagen lowers Wisdom, so your Will save drops while it lasts.'],
           eitr='Weapon Finesse is removed (free 1st-level feat). Improved Two-Weapon Fighting becomes Greater Two-Weapon Fighting (Dex 15; the third '
                'attack comes at BAB +11): follow the EitR two-weapon tree. Mutagen depends on the mutagen ask in [[ch:ask-your-gm]].',
           classes=R, ask=[E, ask['mutagen']])

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Infusion Alchemist', rating=4, tags=['support', 'buffer', 'skills'],
           pitch='The party\'s potion shop. The alchemist discovery talent buys [[Infusion]], so your extracts work for anyone who drinks them: the '
                 'fighter gets [[Haste]] in a bottle, the cleric gets [[Heroism]], and the scout gets [[Fly]]. '
                 'Later discoveries stretch the slots: [[Extend Potion]], [[Combine Extracts]] at 8th and [[Dilution]] at 12th. You still '
                 'have studied combat for days when you have to fight.',
           online='3rd (infusion); strong at 7th (Haste and Heroism for the party) and 9th (combine extracts).',
           round='Before the fight: hand out infused extracts. Round 1: drink or throw a buff, or study a foe. Round 2+: aid another with '
                 'inspiration (Effortless Aid) or attack with a light crossbow or rapier.',
           build=[('Race', '[[Elf]] (+2 Dex, +2 Int) or [[Human]].'),
                  ('Scores', 'Str 10, Dex 16 (14 + 2), Con 12 (14 - 2), Int 19 (17 + 2), Wis 12, Cha 10. Every increase to Int.'),
                  ('Archetype', 'None: you need alchemy and the discovery talent.'),
                  ('Weapon', 'A rapier or a light crossbow; you won\'t fight much.'),
                  ('Feats', '[[Improved Initiative]], [[Extra Investigator Talent]] (for more discoveries), [[Extra Inspiration]], [[Brew Potion]], '
                            '[[Toughness]], [[Iron Will]], [[Lightning Reflexes]], [[Great Fortitude]], [[Skill Focus]], [[Dodge]].'),
                  ('Talents', '[[Alchemist Discovery]] ([[Infusion]], [[Extend Potion]], [[Combine Extracts]], [[Enhance Potion]], [[Dilution]], '
                              '[[Eternal Potion]]), [[Effortless Aid]], [[Quick Study]], [[Amazing Inspiration]].'),
                  ('Extracts', '[[Shield]], [[Enlarge Person]], [[Bull\'s Strength]], [[Cat\'s Grace]], [[Haste]], [[Heroism]], [[Fly]], '
                               '[[Freedom of Movement]], [[Stoneskin]], [[Communal Stoneskin]], [[Heal]].')],
           levels=[(1, 'Improved Initiative; inspiration; Shield, Enlarge Person'),
                   (2, 'poison lore; Cure Light Wounds, Bomber\'s Eye'),
                   (3, 'Alchemist Discovery: infusion (talent); Extra Investigator Talent: Effortless Aid (talent)'),
                   (4, 'studied combat, swift alchemy; Bull\'s Strength, Cat\'s Grace, Barkskin'),
                   (5, 'Extra Inspiration; Alchemist Discovery: extend potion (talent)'),
                   (6, 'Resist Energy, Lesser Restoration'), (7, 'Brew Potion; Amazing Inspiration (talent); Haste, Heroism, Fly'),
                   (8, 'Protection from Energy'), (9, 'Toughness; Alchemist Discovery: combine extracts (talent)'),
                   (10, 'Freedom of Movement, Stoneskin, Death Ward'), (11, 'Iron Will; Alchemist Discovery: enhance potion (talent)'),
                   (12, 'Restoration'), (13, 'Lightning Reflexes; Alchemist Discovery: dilution (talent); Communal Stoneskin, Spell Resistance'),
                   (14, 'Communal Air Walk'), (15, 'Great Fortitude; Quick Study (talent)'), (16, 'Heal, Greater Neutralize Poison, True Seeing'),
                   (17, 'Skill Focus (alchemy crafting); Alchemist Discovery: eternal potion (talent)'), (18, 'Wind Walk'),
                   (19, 'Dodge; Alchemist Discovery: elixir of life (talent)'), (20, 'true inspiration')],
           items=[('[[Headband of Vast Intelligence]]', 'more extracts'), ('[[Alchemist\'s Lab]]', '+2 on Craft (alchemy)'),
                  ('[[Handy Haversack]]', 'bottles within reach'), ('[[Cloak of Resistance]]', 'saves'), ('[[Mithral]] [[Chain Shirt]]', 'AC')],
           weak=['Every discovery costs a talent you could spend on studied strike or inspiration.',
                 'Infused personal-range extracts (true strike, shield) for others rest on a FAQ the designers said they might close.'],
           eitr='EitR has no investigator errata; Weapon Finesse is removed (free feat). The infusion of personal spells follows the infusion ask.',
           classes=R, ask=[ask['infusion']])

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Star-Thrower', rating=4, tags=['thrown', 'ranged', 'archetype'],
           pitch='The one investigator who studies foes at range. The [[Star Watcher]] trades trapfinding and swift alchemy for horoscopes and its '
                 'own talents; Shooting Star lets studied combat, studied strike and the strike talents work with a thrown starknife, and '
                 'Returning Star brings the knife back when you throw it at your studied target. Startoss Style adds +2 to +6 damage, and '
                 'Startoss Comet and Startoss Shower chain one throw into several foes.',
           online='4th (studied combat at range); strong at 7th (Startoss Comet) and 9th (Startoss Shower).',
           round='Round 1: study the foe (swift with Quick Study) and throw. Round 2+: Startoss Comet as a standard action to hit two foes, or a '
                 'full attack on the studied foe; finish with a thrown studied strike.',
           build=[('Race', '[[Human]] for a second feat at 1st.'),
                  ('Scores', 'Str 12, Dex 18 (16 + 2), Con 14, Int 15, Wis 12, Cha 9. Increases to Dex, one to Int.'),
                  ('Archetype', '[[Star Watcher]]: starknife proficiency (not the rapier); horoscopes are keyed to one creature, so you can\'t hand them out.'),
                  ('Weapon', 'Two or three starknives. Returning Star only works against your studied target: carry spares.'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (starknife), Startoss Style, Startoss Comet, Startoss Shower, '
                            '[[Rapid Shot]], [[Quick Draw]], [[Improved Critical]], [[Critical Focus]], [[Iron Will]].'),
                  ('Talents', 'Shooting Star, Returning Star, [[Quick Study]], Precognition, [[Sapping Offensive]], [[Combat Inspiration]], '
                              '[[Prolonged Study]], [[Toppling Strike]], [[Blinding Strike]].'),
                  ('Extracts', '[[Shield]], [[Longshot]], [[Cat\'s Grace]], [[Invisibility]], [[Haste]], [[Displacement]], [[Greater Invisibility]], '
                               '[[Overland Flight]], [[True Seeing]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); astrology, starfinding; Shield, Longshot'),
                   (2, 'poison lore; Cure Light Wounds'), (3, 'Weapon Focus (starknife); Shooting Star (talent)'),
                   (4, 'studied combat, studied strike +1d6; Cat\'s Grace, Invisibility'), (5, 'Startoss Style; Returning Star (talent)'),
                   (6, 'studied strike +2d6; Blur'), (7, 'Startoss Comet; Quick Study (talent); Haste, Displacement'), (8, 'studied strike +3d6'),
                   (9, 'Startoss Shower; Sapping Offensive (talent)'), (10, 'Greater Invisibility, Freedom of Movement'),
                   (11, 'Rapid Shot; Combat Inspiration (talent); poison immunity'), (12, 'Death Ward'),
                   (13, 'Improved Critical (starknife); Precognition (talent); Overland Flight'), (14, 'studied strike +6d6'),
                   (15, 'Critical Focus; Prolonged Study (talent)'), (16, 'True Seeing, Transformation'),
                   (17, 'Quick Draw; Toppling Strike (talent)'), (18, 'studied strike +8d6'),
                   (19, 'Iron Will; Blinding Strike (talent)'), (20, 'true inspiration')],
           items=[('+1 returning starknife (a backup)', 'a knife that comes back from any target'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('[[Eyes of the Eagle]]', 'Perception'), ('[[Cloak of Resistance]]', 'saves'), ('[[Mithral]] [[Chain Shirt]]', 'AC')],
           weak=['Startoss Style needs your off hand empty (a buckler is fine).',
                 'You lose the rapier and swift alchemy, and horoscopes only affect the creature they are keyed to.'],
           eitr='Point-Blank Shot now needs Precise Shot: take them in that order at 1st. Weapon Focus covers the whole thrown group, so the Startoss '
                'line works with other thrown weapons too (Ask Your GM).', classes=R, ask=[E])

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Mastermind', rating=4, tags=['face', 'support', 'intrigue'],
           pitch='The spider at the center of the web. The [[Mastermind]] gets free inspiration on Diplomacy and Intimidate, and a quiet word lets an '
                 'ally make one of those checks with your ranks (and, for one inspiration, your die). From 4th you can spend inspiration to '
                 'penalize an attack against you, and at 9th divinations that allow a save simply fail against you. It costs trapfinding, '
                 'trap sense, swift alchemy and the 9th-level talent.',
           online='1st (a quiet word); strong at 9th (impregnable mind) and 12th (a quiet word for every skill you inspire for free).',
           round='Round 1: study a foe or drink an extract. Round 2+: attack with a rapier, or Intimidate to demoralize; spend inspiration on '
                 'mastermind defense when a big hit comes your way.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 18 (16 + 2), Wis 12, Cha 14. Increases to Int.'),
                  ('Archetype', '[[Mastermind]]. It combines with [[Bonded Investigator]] for a familiar to run errands.'),
                  ('Weapon', 'A rapier or a sword cane.'),
                  ('Feats', '[[Persuasive]], [[Weapon Finesse]], [[Skill Focus]] (Diplomacy), [[Iron Will]], [[Extra Inspiration]], [[Leadership]], '
                            '[[Improved Initiative]], [[Toughness]], [[Dodge]], [[Lightning Reflexes]], [[Great Fortitude]].'),
                  ('Talents', '[[Inspired Intimidator]], [[Underworld Inspiration]], [[Effortless Aid]], [[Combat Inspiration]], [[Hidden Agendas]], '
                              '[[Expanded Inspiration]], [[Tenacious Inspiration]], [[Inspirational Expertise]].'),
                  ('Extracts', '[[Disguise Self]], [[Comprehend Languages]], [[Invisibility]], [[Eagle\'s Splendor]], [[Tongues]], [[Discern Lies]], '
                               '[[Sending]], [[Mislead]].')],
           levels=[(1, 'Persuasive, Weapon Finesse (human); a quiet word (archetype); Disguise Self, Comprehend Languages'),
                   (2, 'poison lore; Shield'), (3, 'Skill Focus (Diplomacy); Inspired Intimidator (talent); a quiet word 2/day'),
                   (4, 'studied combat, mastermind defense (archetype); Invisibility, Eagle\'s Splendor'),
                   (5, 'Iron Will; Underworld Inspiration (talent)'), (6, 'a quiet word 3/day; Undetectable Alignment'),
                   (7, 'Extra Inspiration; Effortless Aid (talent); Tongues, Nondetection'), (8, 'Seek Thoughts'),
                   (9, 'Leadership; impregnable mind (archetype; replaces the 9th-level talent)'), (10, 'Discern Lies, Greater Invisibility'),
                   (11, 'Improved Initiative; Hidden Agendas (talent)'), (12, 'a quiet word for any skill you inspire free; Arcane Eye'),
                   (13, 'Toughness; Combat Inspiration (talent); Sending, Mask from Divination'), (14, 'Dream'),
                   (15, 'Dodge; Inspirational Expertise (talent)'), (16, 'Mislead, True Seeing'),
                   (17, 'Lightning Reflexes; Expanded Inspiration (talent)'), (18, 'Shadow Walk'),
                   (19, 'Great Fortitude; Tenacious Inspiration (talent)'), (20, 'true inspiration (or The Boss capstone)')],
           items=[('[[Circlet of Persuasion]]', 'Charisma checks'), ('[[Headband of Mental Prowess]]', 'Int and Cha'),
                  ('[[Hat of Disguise]]', 'meetings under another face'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Weak in a dungeon crawl: you give up trapfinding and a talent.',
                 'Leadership is banned or limited at many tables.'],
           eitr='Weapon Finesse is removed (free feat); Persuasive and Skill Focus are unchanged, so the archetype plays the same.',
           classes=R, ask=[E, ask['leadership']])

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Questioner', rating=4, tags=['caster', 'skills', 'stealth'],
           pitch='A bard\'s spells on an Int chassis. The [[Questioner]] casts spontaneously from the bard list as a bard of your level, with '
                 'cantrips, Int-based: [[Grease]], [[Hideous Laughter]], [[Invisibility]], [[Haste]], [[Greater Invisibility]], with free '
                 'inspiration on trained Knowledge, Linguistics and Stealth checks and a growing Know-It-All bonus. You give up alchemy, so no '
                 'discoveries, and poison lore.',
           online='1st (spells); strong at 7th (Haste) and 10th (Greater Invisibility).',
           round='Round 1: Grease, Hideous Laughter or Haste, depending on level. Round 2+: study and stab with a rapier, or cast again.',
           build=[('Race', '[[Human]], [[Elf]] or [[Half-Elf]].'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 19 (17 + 2), Wis 12, Cha 10. Every increase to Int.'),
                  ('Archetype', '[[Questioner]]. It doesn\'t combine with mastermind or conspirator.'),
                  ('Weapon', 'A rapier.'),
                  ('Feats', '[[Weapon Finesse]], [[Improved Initiative]], [[Spell Focus]] (enchantment), [[Weapon Focus]] (rapier), [[Fencing Grace]], '
                            '[[Extra Inspiration]], [[Greater Spell Focus]], [[Combat Casting]], [[Iron Will]], [[Toughness]], [[Lightning Reflexes]].'),
                  ('Talents', '[[Quick Study]], [[Sapping Offensive]], [[Amazing Inspiration]], [[Combat Inspiration]], [[Item Lore]], '
                              '[[Prolonged Study]], [[Toppling Strike]], [[Expanded Inspiration]], [[Tenacious Inspiration]]; '
                              '[[Eidetic Recollection]] comes free at 5th.'),
                  ('Spells known', '[[Grease]], [[Hideous Laughter]], [[Invisibility]], [[Glitterdust]], [[Haste]], [[Displacement]], '
                                   '[[Greater Invisibility]], [[Dimension Door]], [[Mislead]].')],
           levels=[(1, 'Weapon Finesse, Improved Initiative (human); spells (bard list); Grease, Hideous Laughter'),
                   (2, 'know-it-all +1 (archetype); Silent Image'), (3, 'Spell Focus (enchantment); Quick Study (talent)'),
                   (4, 'studied combat, studied strike +1d6; Invisibility, Glitterdust'),
                   (5, 'Weapon Focus (rapier); Sapping Offensive (talent); eidetic recollection (archetype)'), (6, 'Mirror Image'),
                   (7, 'Fencing Grace; Amazing Inspiration (talent); Haste, Displacement'), (8, 'know-it-all +3; Good Hope'),
                   (9, 'Extra Inspiration; Combat Inspiration (talent)'), (10, 'Greater Invisibility, Dimension Door'),
                   (11, 'Greater Spell Focus (enchantment); Item Lore (talent)'), (12, 'Freedom of Movement'),
                   (13, 'Combat Casting; Prolonged Study (talent); 5th-level spells'), (14, 'know-it-all +5'),
                   (15, 'Iron Will; Toppling Strike (talent)'), (16, 'Mislead'),
                   (17, 'Toughness; Expanded Inspiration (talent); know-it-all +6'), (18, 'studied strike +8d6'),
                   (19, 'Lightning Reflexes; Tenacious Inspiration (talent)'), (20, 'true inspiration')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs and bonus spells'), ('+1 [[Agile]] rapier', 'damage'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Mithral]] [[Chain Shirt]]', 'AC (arcane spell failure applies: check your GM\'s reading)'),
                  ('[[Ring of Protection]]', 'AC')],
           weak=['A bard\'s spells known are few: every pick matters.', 'No discoveries, no infusion, no mutagen.'],
           eitr='Weapon Finesse is removed (free feat); agree Fencing Grace without it.', classes=R, ask=[E])

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Psychic Detective', rating=4, tags=['caster', 'occult', 'skills'],
           pitch='Psychic spells and a phrenic pool. The [[Psychic Detective]] casts from the psychic list (up to 6th level) plus a few detective '
                 'spells, spontaneously and Int-based, as a bard of your level. At 3rd you get a phrenic pool of half your level and one '
                 'amplification in place of the talent. The archetype gives up alchemy, poison lore, poison resistance, swift alchemy and '
                 'poison immunity, and you can\'t take alchemist discoveries.',
           online='1st (spells); strong at 3rd (an amplification) and 7th (3rd-level spells).',
           round='Round 1: a Mind Thrust or a control spell, amplified when it matters. Round 2+: study and stab, or cast again.',
           build=[('Race', '[[Human]] or [[Elf]].'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 19 (17 + 2), Wis 12, Cha 10. Every increase to Int.'),
                  ('Archetype', '[[Psychic Detective]].'),
                  ('Weapon', 'A rapier or a light crossbow.'),
                  ('Feats', '[[Weapon Finesse]], [[Improved Initiative]], [[Spell Focus]] (enchantment), [[Extra Inspiration]], [[Combat Casting]], '
                            '[[Greater Spell Focus]], [[Iron Will]], [[Toughness]], [[Lightning Reflexes]], [[Great Fortitude]], [[Dodge]].'),
                  ('Talents', 'Intense Focus or Phrenic Strike at 3rd (the amplification), [[Quick Study]], [[Amazing Inspiration]], '
                              '[[Combat Inspiration]], [[Eidetic Recollection]], [[Expanded Phrenic Pool]] and one extra amplification (both allowed '
                              'as talents), [[Hidden Agendas]], [[Prolonged Study]].'),
                  ('Spells known', 'Mind Thrust (I to VI), [[Detect Thoughts]], [[Invisibility]], [[Tongues]], [[Dimension Door]], '
                                   '[[True Seeing]], greater scrying.')],
           levels=[(1, 'Weapon Finesse, Improved Initiative (human); spells (psychic list); Mind Thrust I, Detect Chaos'),
                   (2, 'psychic meddler +1 (archetype); Sleep'), (3, 'Spell Focus (enchantment); Intense Focus (power): phrenic dabbler'),
                   (4, 'studied combat, studied strike +1d6; Detect Thoughts, Invisibility'), (5, 'Extra Inspiration; Quick Study (talent)'),
                   (6, 'Mind Thrust II'), (7, 'Combat Casting; Amazing Inspiration (talent); Tongues, Calm Spirit'), (8, 'psychic meddler +3'),
                   (9, 'Greater Spell Focus (enchantment); Combat Inspiration (talent)'), (10, 'Dimension Door, Modify Memory'),
                   (11, 'Iron Will; Eidetic Recollection (talent)'), (12, 'Mind Thrust IV'),
                   (13, 'Toughness; Expanded Phrenic Pool (talent); 5th-level spells'), (14, 'psychic meddler +5'),
                   (15, 'Lightning Reflexes; Extra Amplification: Overpowering Mind (talent)'), (16, 'True Seeing, Moment of Prescience'),
                   (17, 'Great Fortitude; Hidden Agendas (talent); psychic meddler +6'), (18, 'Banishment'),
                   (19, 'Dodge; Prolonged Study (talent)'), (20, 'true inspiration')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs and bonus spells'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Mithral]] [[Chain Shirt]]', 'AC'), ('[[Handy Haversack]]', 'gear')],
           weak=['You can\'t qualify for the Extra Amplification feat: you get one extra amplification, as a talent.',
                 'You lose every poison feature and swift alchemy.'],
           eitr='No change to the psychic side; Weapon Finesse is removed (free feat).', classes=R, ask=[E])

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Jinyiwei', rating=4, tags=['caster', 'divine', 'melee'],
           pitch='Inquisitor spells and judgments. The [[Jinyiwei]] casts as an inquisitor of your level, from Wisdom, adds Wisdom (not Int) to the '
                 'inspiration pool, and adds half your level to Sense Motive and to spotting forgeries, disguises, hidden creatures and secret '
                 'doors. At 4th you gain judgment as an inquisitor three levels lower, a second judgment at 11th and a third at 19th. It costs '
                 'trapfinding, trap sense and swift alchemy, and it is a Lung Wa archetype.',
           online='4th (judgment); strong at 7th (3rd-level spells) and 11th (two judgments).',
           round='Round 1: start a judgment (destruction or justice) and study the foe. Round 2+: full attack with both bonuses; cast Divine Favor '
                 'or a heal when you need it.',
           build=[('Race', '[[Human]] or [[Half-Elf]] (+2 Wis).'),
                  ('Scores', 'Str 10, Dex 16 (14 + 2), Con 14, Int 14, Wis 16, Cha 10. Increases to Wis, one to Dex.'),
                  ('Archetype', '[[Jinyiwei]] (ask: Lung Wa archetype).'),
                  ('Weapon', 'A rapier with Fencing Grace.'),
                  ('Feats', '[[Weapon Finesse]], [[Improved Initiative]], [[Weapon Focus]] (rapier), [[Fencing Grace]], [[Dodge]], [[Extra Inspiration]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Bleeding Critical]], [[Iron Will]], [[Lightning Reflexes]].'),
                  ('Talents', '[[Quick Study]], [[Sapping Offensive]], [[Studied Defense]], [[Combat Inspiration]], [[Prolonged Study]], '
                              '[[Toppling Strike]], [[Blinding Strike]], [[Confusing Strike]], [[Amazing Inspiration]].'),
                  ('Spells known', 'Divine Favor, [[Shield of Faith]], [[Cure Moderate Wounds]], Weapon of Awe, Prayer, [[Heroism]], '
                                   '[[Freedom of Movement]], [[Greater Invisibility]], [[True Seeing]], Blade Barrier.')],
           levels=[(1, 'Weapon Finesse, Improved Initiative (human); spells (inquisitor list); Divine Favor, Shield of Faith'),
                   (2, 'suspicious mind (archetype); Bless'), (3, 'Weapon Focus (rapier); Quick Study (talent); celestial insight +1'),
                   (4, 'studied combat, studied strike +1d6; imperial judgment (power); Cure Moderate Wounds, Weapon of Awe'),
                   (5, 'Fencing Grace; Sapping Offensive (talent)'), (6, 'celestial insight +2'),
                   (7, 'Dodge; Amazing Inspiration (talent); Prayer, Heroism'), (8, 'studied strike +3d6'),
                   (9, 'Extra Inspiration; Studied Defense (talent)'), (10, 'Freedom of Movement, Greater Invisibility'),
                   (11, 'Improved Critical (rapier); Combat Inspiration (talent); second judgment (power)'), (12, 'celestial insight +4'),
                   (13, 'Critical Focus; Prolonged Study (talent); 5th-level spells'), (14, 'studied strike +6d6'),
                   (15, 'Bleeding Critical; Toppling Strike (talent)'), (16, 'True Seeing, Blade Barrier'),
                   (17, 'Iron Will; Blinding Strike (talent)'), (18, 'celestial insight +6'),
                   (19, 'Lightning Reflexes; Confusing Strike (talent); third judgment (power)'), (20, 'true inspiration')],
           items=[('[[Headband of Mental Prowess]]', 'Wis (spells, pool) and Int (skills)'), ('+1 [[Agile]] rapier', 'damage'),
                  ('[[Mithral]] [[Chain Shirt]]', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Belt of Incredible Dexterity]]', 'attack and AC')],
           weak=['Int 14 gives fewer skill points than other investigators, and Wis must carry spells and the pool.',
                 'A setting-bound archetype: check the campaign uses it.'],
           eitr='Weapon Finesse is removed (free feat); agree Fencing Grace without it.', classes=R, ask=[E, ask['regional']])

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Sleuth', rating=3, tags=['melee', 'skills', 'luck'],
           pitch='No alchemy, all luck. The [[Sleuth]] gets a luck pool equal to Charisma that refills on natural 20s on Knowledge or Sense Motive and '
                 'on inspiration rolls of 6 or more while investigating. Deeds spend it: daring adds exploding d6s to Acrobatics and other '
                 'movement skills, opportunistic evasion turns a made Reflex save into no damage, and you get +2 initiative while you have a '
                 'point. At 4th make it count borrows a strike talent you don\'t know for one studied strike, and run like hell adds 20 feet of '
                 'speed and AC. Later deeds were not read for this tome.',
           online='1st (luck and deeds); strong at 4th (make it count, run like hell).',
           round='Round 1: you act early (+2 initiative), study and close. Round 2+: full attack; spend luck on make it count for a big studied '
                 'strike, or on opportunistic evasion when a fireball lands.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 10, Dex 16 (14 + 2), Con 14, Int 16, Wis 10, Cha 14. Increases to Int, one to Dex.'),
                  ('Archetype', '[[Sleuth]]. No alchemist discoveries or talents that affect alchemy.'),
                  ('Weapon', 'A rapier or short sword; Quick Draw lets you draw it during initiative.'),
                  ('Feats', '[[Weapon Finesse]], [[Quick Draw]], [[Weapon Focus]] (rapier), [[Fencing Grace]], [[Toughness]], [[Dodge]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Iron Will]], [[Bleeding Critical]], [[Lightning Reflexes]].'),
                  ('Talents', '[[Quick Study]], [[Combat Inspiration]], [[Amazing Inspiration]], [[Rogue Talent]], [[Underworld Inspiration]], '
                              '[[Tenacious Inspiration]], [[Inspired Alertness]], [[Effortless Aid]], [[Hidden Agendas]].'),
                  ('Extracts', 'None: the sleuth has no alchemy. Buy potions and wands (with Use Magic Device).')],
           levels=[(1, 'Weapon Finesse (human); daring (deed), opportunistic evasion (deed), sleuth\'s initiative (deed)'),
                   (2, 'poison lore, poison resistance'), (3, 'Quick Draw; Quick Study (talent)'),
                   (4, 'studied combat, studied strike +1d6; make it count (deed), run like hell (deed), second chance (deed)'),
                   (5, 'Weapon Focus (rapier); Underworld Inspiration (talent)'), (6, 'studied strike +2d6'),
                   (7, 'Fencing Grace; Amazing Inspiration (talent)'), (8, 'studied strike +3d6'),
                   (9, 'Toughness; Combat Inspiration (talent)'), (10, 'studied strike +4d6'),
                   (11, 'Improved Critical (rapier); Hidden Agendas (talent); poison immunity'), (12, 'studied strike +5d6'),
                   (13, 'Critical Focus; Tenacious Inspiration (talent)'), (14, 'studied strike +6d6'),
                   (15, 'Dodge; Rogue Talent: Resiliency (talent)'), (16, 'studied strike +7d6'),
                   (17, 'Iron Will; Inspired Alertness (talent)'), (18, 'studied strike +8d6'),
                   (19, 'Bleeding Critical; Effortless Aid (talent)'), (20, 'true inspiration')],
           items=[('+1 [[Agile]] rapier', 'damage'), ('[[Headband of Mental Prowess]]', 'Int and Cha (luck)'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Mithral]] [[Chain Shirt]]', 'AC'), ('[[Wayfinder]]', 'cheap light and a slot for an ioun stone')],
           weak=['No extracts at all: no shield, no invisibility, no healing of your own.',
                 'Luck refills only "while on an investigation", which the GM decides.'],
           eitr='Weapon Finesse is removed (free feat). Feats that grant grit can grant luck, but a luck user doesn\'t count as a grit user for '
                'prerequisites, so Extra Grit is left out.',
           classes=R, ask=[E, ask['luck']])

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Steel Hound', rating=3, tags=['ranged', 'firearms'],
           pitch='An investigator with a gun. The [[Steel Hound]] is proficient with one firearm, the rapier and the sap, gets Amateur Gunslinger and '
                 'Gunsmithing at 2nd with a battered gun, can take Extra Grit or Rapid Reload as talents, ignores concealment with blind shot '
                 'at 4th, and takes gunslinger deeds (of your level - 4) as talents from 11th. Studied combat and studied strike stay melee, so '
                 'your gun never gets them: you shoot well, but the class\'s damage engine stays in the holster.',
           online='2nd (the gun and grit); strong at 11th (deeds as talents).',
           round='Round 1: shoot the target touch AC. Round 2+: keep shooting; draw the rapier and study a foe only when one gets close.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 15, Wis 14, Cha 8. Increases to Dex, one to Wis (grit).'),
                  ('Archetype', '[[Steel Hound]] (ask: firearms in the campaign).'),
                  ('Weapon', 'A pistol at first, a double-barreled pistol or musket later.'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Weapon Focus]] (pistol), [[Deadly Aim]], '
                            '[[Improved Initiative]], [[Iron Will]], [[Improved Critical]], [[Critical Focus]], [[Toughness]], [[Lightning Reflexes]].'),
                  ('Talents', '[[Rapid Reload]] (as a talent), [[Extra Grit]] (as a talent), [[Quick Study]], [[Amazing Inspiration]], '
                              '[[Combat Inspiration]], then the deeds Targeting, Bleeding Wound, Expert Loading and Menacing Shot.'),
                  ('Extracts', '[[Shield]], [[Longshot]], [[Cat\'s Grace]], [[Haste]], [[Displacement]], [[Greater Invisibility]], [[True Seeing]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); Shield, Longshot'),
                   (2, 'Amateur Gunslinger (bonus), Gunsmithing (bonus); battered gun'),
                   (3, 'Rapid Shot; Rapid Reload (talent)'), (4, 'blind shot (deed); Cat\'s Grace'),
                   (5, 'Weapon Focus (pistol); Extra Grit (talent)'), (6, 'Blur'),
                   (7, 'Deadly Aim; Amazing Inspiration (talent); Haste, Displacement'), (8, 'studied strike +3d6 (melee only)'),
                   (9, 'Improved Initiative; Quick Study (talent)'), (10, 'Greater Invisibility'),
                   (11, 'Improved Critical (pistol); Targeting (deed)'), (12, 'Death Ward'),
                   (13, 'Iron Will; Combat Inspiration (talent)'), (14, 'Spell Resistance'),
                   (15, 'Critical Focus; Bleeding Wound (deed)'), (16, 'True Seeing'),
                   (17, 'Toughness; Expert Loading (deed)'), (18, 'Heal'),
                   (19, 'Lightning Reflexes; Menacing Shot (deed)'), (20, 'true inspiration')],
           items=[('+1 pistol, then +2', 'attack and damage'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Mithral]] [[Chain Shirt]]', 'AC'), ('alchemical cartridges', 'faster loading')],
           weak=['Studied combat and studied strike are melee only, and the archetype doesn\'t change that.',
                 'No shields and no martial weapons beyond the rapier and sap.'],
           eitr='Deadly Aim is removed (Risky Strike is free) and Point-Blank Shot needs Precise Shot: take Precise Shot first, then spend the freed '
                'feat on Toughness.', classes=R, ask=[E, ask['firearms']], granted=['Amateur Gunslinger', 'Gunsmithing'])

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Trapfinder Scout', rating=3, tags=['skills', 'stealth', 'scout'],
           pitch='The party\'s eyes and hands. You keep trapfinding and trap sense, take [[Rogue Talent]] for [[Trap Spotter]] and [[Fast Stealth]], and '
                 'fill your formula book with [[Invisibility]], [[Spider Climb]] and [[Darkvision]]. Inspiration on Perception and Disable Device '
                 'makes your checks nearly sure. In a fight you study and stab with a short sword from the shadows.',
           online='1st (trapfinding and inspiration); strong at 4th (Invisibility) and 7th (Haste).',
           round='Round 1: you are usually ahead of the party: study the foe and retreat or strike. Round 2+: attack with the study bonus.',
           build=[('Race', '[[Human]] or [[Halfling]].'),
                  ('Scores', 'Str 10, Dex 16, Con 14, Int 18 (16 + 2), Wis 12, Cha 8. Increases to Int, one to Dex.'),
                  ('Archetype', 'None: you keep trapfinding.'),
                  ('Weapon', 'A short sword or rapier.'),
                  ('Feats', '[[Weapon Finesse]], [[Skill Focus]] (Perception), [[Weapon Focus]] (rapier), [[Fencing Grace]], [[Alertness]], '
                            '[[Improved Initiative]], [[Dodge]], [[Signature Skill]] (Disable Device), [[Iron Will]], [[Toughness]], [[Lightning Reflexes]].'),
                  ('Talents', '[[Rogue Talent]] ([[Trap Spotter]], [[Fast Stealth]], [[Quick Disable]]), [[Device Talent]], [[Quick Study]], '
                              '[[Amazing Inspiration]], [[Inspired Alertness]], [[Combat Inspiration]], [[Eidetic Recollection]].'),
                  ('Extracts', '[[Detect Secret Doors]], [[Keen Senses]], [[Invisibility]], [[Spider Climb]], [[Darkvision]], [[Arcane Sight]], '
                               '[[Greater Invisibility]], [[Arcane Eye]], [[True Seeing]].')],
           levels=[(1, 'Weapon Finesse, Skill Focus (Perception) (human); trapfinding; Detect Secret Doors, Keen Senses'),
                   (2, 'poison lore; Shield'), (3, 'Weapon Focus (rapier); Rogue Talent: Trap Spotter (talent); trap sense +1'),
                   (4, 'studied combat, studied strike +1d6; Invisibility, Spider Climb, Darkvision'),
                   (5, 'Fencing Grace; Rogue Talent: Fast Stealth (talent)'), (6, 'trap sense +2; See Invisibility'),
                   (7, 'Alertness; Amazing Inspiration (talent); Arcane Sight, Haste'), (8, 'studied strike +3d6'),
                   (9, 'Improved Initiative; Quick Study (talent)'), (10, 'Greater Invisibility, Arcane Eye'),
                   (11, 'Dodge; Inspired Alertness (talent); poison immunity'), (12, 'trap sense +4'),
                   (13, 'Signature Skill (Disable Device); Combat Inspiration (talent)'), (14, 'Mask from Divination'),
                   (15, 'Iron Will; Rogue Talent: Quick Disable (talent)'), (16, 'True Seeing'),
                   (17, 'Toughness; Device Talent (talent)'), (18, 'trap sense +6'),
                   (19, 'Lightning Reflexes; Eidetic Recollection (talent)'), (20, 'true inspiration')],
           items=[('[[Eyes of the Eagle]]', 'Perception'), ('masterwork thieves\' tools', 'Disable Device'),
                  ('[[Ring of Freedom of Movement]]', 'escape grapples and webs'), ('[[Cloak of Resistance]]', 'saves'), ('[[Handy Haversack]]', 'tools')],
           weak=['Few combat talents: you are a scout first, and studying a foe takes a move action until 9th.',
                 'Rogue talents cost investigator talents one for one.'],
           eitr='Weapon Finesse is removed (free feat); agree Fencing Grace without it. Mobility is folded into Dodge.', classes=R, ask=[E])

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Infiltrator', rating=3, tags=['face', 'intrigue', 'disguise'],
           pitch='The spy who becomes someone else. The [[Infiltrator]] disguises in 1d3 minutes with smaller penalties for gender, race, age and '
                 'size, mimics voices from 2nd, and treats you as 2 levels higher for [[Disguise Self]] and polymorph extracts on yourself, with '
                 '+10 on Disguise as a specific person. It trades trapfinding, poison lore and poison resistance. [[Alter Self]] at 4th and '
                 '[[Polymorph]] at 13th let you walk into any room.',
           online='1st (master of disguise); strong at 4th (Alter Self) and 13th (Polymorph).',
           round='In a fight you are a rapier investigator: study and stab. The archetype pays off before the fight, when you get past the guards.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 18 (16 + 2), Wis 12, Cha 14. Increases to Int.'),
                  ('Archetype', '[[Infiltrator]].'),
                  ('Weapon', 'A sword cane or a rapier.'),
                  ('Feats', '[[Deceitful]], [[Weapon Finesse]], [[Skill Focus]] (Disguise), [[Iron Will]], [[Persuasive]], [[Weapon Focus]] (rapier), '
                            '[[Fencing Grace]], [[Improved Initiative]], [[Dodge]], [[Toughness]], [[Lightning Reflexes]].'),
                  ('Talents', '[[Quick Study]], [[Underworld Inspiration]], [[Amazing Inspiration]], [[Combat Inspiration]], [[Hidden Agendas]], '
                              '[[Rogue Talent]] ([[Convincing Lie]]), [[Expanded Inspiration]], [[Tenacious Inspiration]], [[Prolonged Study]].'),
                  ('Extracts', '[[Disguise Self]], [[Vocal Alteration]], [[Alter Self]], [[Invisibility]], [[Tongues]], [[Nondetection]], '
                               '[[Greater Invisibility]], [[Polymorph]], [[Mislead]].')],
           levels=[(1, 'Deceitful, Weapon Finesse (human); master of disguise (archetype); Disguise Self, Vocal Alteration'),
                   (2, 'voice mimicry (archetype), mimic mastery (archetype); Shield'), (3, 'Skill Focus (Disguise); Underworld Inspiration (talent)'),
                   (4, 'studied combat, studied strike +1d6; Alter Self, Invisibility'), (5, 'Iron Will; Quick Study (talent)'),
                   (6, 'Undetectable Alignment'), (7, 'Persuasive; Amazing Inspiration (talent); Tongues, Nondetection'),
                   (8, 'voice mimicry improves'), (9, 'Weapon Focus (rapier); Combat Inspiration (talent)'),
                   (10, 'Greater Invisibility, Monstrous Physique II'), (11, 'Fencing Grace; Hidden Agendas (talent); poison immunity'),
                   (12, 'Seek Thoughts'), (13, 'Improved Initiative; Rogue Talent: Convincing Lie (talent); Polymorph, Mask from Divination'),
                   (14, 'Dream'), (15, 'Dodge; Expanded Inspiration (talent)'), (16, 'Mislead, Shadow Walk'),
                   (17, 'Toughness; Tenacious Inspiration (talent)'), (18, 'Twin Form'),
                   (19, 'Lightning Reflexes; Prolonged Study (talent)'), (20, 'true inspiration')],
           items=[('[[Hat of Disguise]]', 'disguise self at will'), ('[[Circlet of Persuasion]]', 'Bluff and Diplomacy'),
                  ('[[Headband of Mental Prowess]]', 'Int and Cha'), ('[[Cloak of Resistance]]', 'saves'), ('[[Sword Cane]]', 'a hidden weapon')],
           weak=['A campaign without intrigue wastes the archetype.', 'You lose trapfinding and poison resistance.'],
           eitr='Weapon Finesse is removed (free feat); agree Fencing Grace without it. Deceitful and Persuasive are unchanged.', classes=R, ask=[E])

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Master Spy', rating=3, tags=['prestige', 'intrigue', 'multiclass'],
           multiclass='Investigator 7 / Master Spy 10 / Investigator 3.',
           pitch='Investigator 7, then ten levels of [[Master Spy]], then three more investigator levels. The prestige class adds its level to Bluff, '
                 'Disguise and Sense Motive, sneak attack +1d6 every three levels (+4d6), glib lie against truth magic, nondetection at its 5th '
                 'level and a constant mind blank at 9th. You stop gaining extracts, talents and studied strike while in it.',
           online='8th (art of deception); strong at 12th (elude detection) and 16th (hidden mind).',
           round='Round 1: study the foe and strike while it is flat-footed (studied strike and sneak attack both apply). Round 2+: full attack, '
                 'flanking for sneak attack.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 8, Dex 16, Con 14, Int 16 (14 + 2), Wis 12, Cha 14. Increases to Dex and Int.'),
                  ('Classes', 'Investigator 7 (Deceitful and Iron Will by 7th; Bluff and Disguise 7 ranks, Perception and Sense Motive 5), '
                              'Master Spy 10, Investigator 3. BAB +14 at 20th.'),
                  ('Weapon', 'A rapier or sword cane.'),
                  ('Feats', '[[Deceitful]], [[Weapon Finesse]], [[Iron Will]], [[Weapon Focus]] (rapier), [[Fencing Grace]], [[Improved Initiative]], '
                            '[[Dodge]], [[Combat Reflexes]], [[Improved Critical]], [[Critical Focus]], [[Persuasive]].'),
                  ('Talents', '[[Quick Study]], [[Underworld Inspiration]], [[Amazing Inspiration]], [[Sapping Offensive]].'),
                  ('Extracts', 'Up to 3rd level from your investigator levels: [[Disguise Self]], [[Shield]], [[Invisibility]], [[Alter Self]], '
                               '[[Haste]], [[Tongues]].')],
           levels=[(1, 'Deceitful, Weapon Finesse (human); Disguise Self, Shield'), (2, 'poison lore'),
                   (3, 'Iron Will; Quick Study (talent)'), (4, 'studied combat, studied strike +1d6; Invisibility, Alter Self'),
                   (5, 'Weapon Focus (rapier); Underworld Inspiration (talent)'), (6, 'studied strike +2d6'),
                   (7, 'Fencing Grace; Amazing Inspiration (talent); Haste, Tongues'),
                   (8, 'Master Spy 1: art of deception (feature), master of disguise (feature), sneak attack +1d6 (feature)'),
                   (9, 'Improved Initiative; glib lie (feature), mask alignment (feature)'),
                   (10, 'nonmagical aura (feature), superficial knowledge (feature)'),
                   (11, 'Dodge; concealed thoughts (feature), quick change (feature), sneak attack +2d6 (feature)'),
                   (12, 'elude detection (feature), slippery mind (feature)'), (13, 'Combat Reflexes; shift alignment (feature)'),
                   (14, 'sneak attack +3d6 (feature)'), (15, 'Improved Critical (rapier); death attack (feature), fool casting (feature)'),
                   (16, 'hidden mind (feature)'), (17, 'Critical Focus; assumption (feature), sneak attack +4d6 (feature)'),
                   (18, 'Investigator 8: studied strike +3d6'), (19, 'Persuasive; Sapping Offensive (talent)'),
                   (20, 'Investigator 10: studied strike +4d6')],
           items=[('[[Hat of Disguise]]', 'disguise at will'), ('+1 [[Agile]] rapier', 'damage'),
                  ('[[Headband of Mental Prowess]]', 'Int and Cha'), ('[[Cloak of Resistance]]', 'saves'), ('[[Mithral]] [[Chain Shirt]]', 'AC')],
           weak=['Ten levels without extracts or talents: you end with only 3rd-level extracts.',
                 'Studied strike stops at +4d6, though sneak attack adds +4d6 more.'],
           eitr='Weapon Finesse is removed (free feat); agree Fencing Grace without it. Deceitful and Iron Will, the entry feats, are unchanged.', classes=[['Investigator', 10], ['Master Spy', 10]],
           sequence=[['Investigator', 7], ['Master Spy', 10], ['Investigator', 3]], ask=[E])
