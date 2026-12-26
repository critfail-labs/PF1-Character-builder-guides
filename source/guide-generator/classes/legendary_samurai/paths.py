"""Legendary Samurai tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Full BAB. Feats at odd levels (a human adds one at 1st); ability increases at 4th, 8th, 12th, 16th and 20th. Techniques at 1st, 5th, 9th,
13th and 17th; social talents at 2nd, 6th, 10th, 14th and 18th; kiai arts at 3rd and every four levels; Vital Strike line free at 6th, 11th
and 16th. Every array costs 25 points before racial modifiers. The builder's Quick build reads technique, talent and feat names from the
level lines, so each pick is written there by its full name.
"""

R = [['Legendary Samurai', 20]]
VITAL = {6: 'Vital Strike (free)', 11: 'Improved Vital Strike (free)', 16: 'Greater Vital Strike (free)'}


def levels(rows, vital=True):
    """Level lines from {level: text}, with the class's free Vital Strike feats added."""
    out = dict(rows)
    if vital:
        for lv, feat in VITAL.items():
            out[lv] = f'{out[lv]}; {feat}' if lv in out else feat
    return sorted(out.items())


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Thirteen ways to play a legendary samurai, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype or alternate features, techniques, feats and items, then a level table. Every '
        'name links to its rating. Paths assume 25-point buy; scores include racial modifiers. The class is THIRD-PARTY; feats and items are '
        'Official\'s unless the feats chapter says otherwise. Put the favored class bonus into 1/6 of a technique unless a path says otherwise: it '
        'gives an extra technique at 6th, 12th and 18th. The teal EitR line says what changes if your table uses The Elephant in the Room.',
        'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Iaijutsu Master', rating=5, tags=['striker', 'debuff', 'default'],
           pitch='The class as written, and the best place to start. A katana leaves its sheath once a round, hits as if in two hands, and leaves '
                 'the foe shaken, stunned or drained. You need no archetype and give nothing up.',
           online='1st (two techniques); strong at 6th (Vital Strike), 7th (Hindering Slash) and 10th (slash and cut together).',
           round='Round 1: challenge (swift), move and strike with Nightmare Slash. Round 2+: Hindering Slash or Soul Slash, rolling twice for 1 '
                 'spirit when you need the hit. When the foe is stunned, full attack in two hands. Keep 1 spirit for a bad save.',
           build=[('Race', '[[Human]] for a second technique at 1st, or [[Nagaji]] or [[Suli]] for the scores.'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 8, Cha 16. Increases to Str.'),
                  ('Techniques', '[[Nightmare Slash]], [[Ranged Cut]], [[Utility Slash]], [[Hindering Slash]], [[Soul Slash]], [[Tornado Cut]], '
                                 '[[Dispelling Slash]], [[Death Slash]].'),
                  ('Social talents', '[[Social Grace]] (Intimidate), [[Loyal Aid]], [[Safe House]], [[Celebrity Discount]], [[Gossip Collector]].'),
                  ('Feats', '[[Power Attack]], [[Extra Iaijutsu Technique]], [[Weapon Focus]], [[Iaijutsu Expert]], [[Improved Critical]], '
                            '[[Devastating Strike]], [[Critical Focus]], [[Staggering Critical]], [[Lightning Reflexes]].')],
           levels=levels({1: 'Power Attack, Extra Iaijutsu Technique (Ranged Cut) (human); Nightmare Slash (technique)',
                          2: 'Social Grace (talent)', 3: 'Weapon Focus (katana)', 5: 'Iaijutsu Expert (Nightmare Slash); Utility Slash (technique)',
                          6: 'Loyal Aid (talent)', 7: 'Extra Iaijutsu Technique (Hindering Slash)',
                          9: 'Improved Critical (katana); Soul Slash (technique)', 10: 'Safe House (talent), iaijutsu mastery',
                          11: 'Devastating Strike', 13: 'Critical Focus; Tornado Cut (technique)', 14: 'Celebrity Discount (talent)',
                          15: 'Staggering Critical', 17: 'Extra Iaijutsu Technique (Dispelling Slash); Death Slash (technique)',
                          18: 'Gossip Collector (talent)', 19: 'Lightning Reflexes', 20: 'Last stand'}),
           items=[('[[Katana]], then +1 and up', 'attack and damage'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Headband of Alluring Charisma]]', 'DCs and spirit'), ('[[O-yoroi]]', 'AC'), ('[[Scabbard of Vigor]]', 'a cheap boost once a day')],
           weak=['A weak Reflex save, and resolve can\'t reroll it.', 'Mindless foes and undead shrug off fear: use Utility or Hindering Slash.',
                 'One swing a round: a bad roll is a lost turn, so spend spirit on it.'],
           eitr='Power Attack is removed (Risky Strike is free): take another Extra Iaijutsu Technique at 1st. Weapon Focus and Improved Critical '
                'cover the heavy blades group.',
           ask=[ask['class'], ask['pa']], classes=R)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Daimyo', rating=5, tags=['leader', 'fear', 'face'],
           pitch='A commander whose shout breaks armies. High Charisma, a big Intimidate bonus and Soul-Rending Shout shake everyone within 60 '
                 'ft., undead included. Follow My Lead then turns your hit into everyone\'s damage.',
           online='3rd (Soul-Rending Shout and Follow My Lead); strong at 7th (Shatter Defenses) and 10th (greater banner).',
           round='Round 1: Soul-Rending Shout, for 2 spirit as a move action if you can, then strike. Round 2+: hit the main target and call Follow '
                 'My Lead. Shaken foes you hit are flat-footed to you.',
           build=[('Race', '[[Human]], [[Nagaji]] or [[Suli]].'),
                  ('Scores', 'Str 16, Dex 10, Con 14, Int 10, Wis 10, Cha 18 (16 + 2). Increases to Cha, or to Str if you miss often.'),
                  ('Favored class', '+1/2 on Intimidate checks to demoralize.'),
                  ('Techniques', '[[Nightmare Slash]], [[Tornado Cut]], [[Soul Slash]], [[Hindering Slash]], [[Dispelling Slash]], [[Death Slash]].'),
                  ('Social talents', '[[Social Grace]] (Intimidate), [[Loyal Aid]], [[Celebrity Discount]], [[Safe House]], [[Gossip Collector]].'),
                  ('Feats', '[[Power Attack]], [[Intimidating Prowess]], [[Weapon Focus]], [[Dazzling Display]], [[Shatter Defenses]], '
                            '[[Cornugon Smash]], [[Iaijutsu Expert]], [[Improved Critical]], [[Devastating Strike]].')],
           levels=levels({1: 'Power Attack, Intimidating Prowess (human); Nightmare Slash (technique)', 2: 'Social Grace (talent)',
                          3: 'Weapon Focus (katana)', 5: 'Dazzling Display; Tornado Cut (technique)', 6: 'Loyal Aid (talent)', 7: 'Shatter Defenses',
                          9: 'Cornugon Smash; Soul Slash (technique)', 10: 'Celebrity Discount (talent), iaijutsu mastery', 11: 'Iaijutsu Expert (Nightmare Slash)',
                          13: 'Extra Iaijutsu Technique (Hindering Slash); Dispelling Slash (technique)', 14: 'Safe House (talent)',
                          15: 'Improved Critical (katana)', 17: 'Devastating Strike; Death Slash (technique)', 18: 'Gossip Collector (talent)',
                          19: 'Improved Initiative', 20: 'Last stand'}),
           items=[('[[Headband of Alluring Charisma]]', 'everything you do'), ('[[Circlet of Persuasion]]', 'Intimidate and Diplomacy'),
                  ('[[Cruel]] blade', 'shaken foes you hit are sickened too'), ('[[Belt of Giant Strength]]', 'attack and Intimidate'), ('[[O-yoroi]]', 'AC')],
           weak=['Hits less often than the Iaijutsu Master.', 'The shout spends spirit fast in the first rounds.',
                 'Nightmare Slash and fear effects that aren\'t the shout still fail on foes immune to fear.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Cornugon Smash names Power Attack: agree that Risky Strike '
                'counts (Ask Your GM).',
           ask=[ask['class'], ask['eitr']], classes=R)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Unarmored Duelist', rating=4, tags=['finesse', 'striker'],
           pitch='A swordfighter in plain clothes. Samurai\'s Finesse lets Dexterity guide a katana, Slashing Grace adds it to damage, and AC Bonus '
                 'adds Charisma to AC, touch AC included. You have the best Reflex save and initiative of these paths.',
           online='1st (Dex to attack and damage, Cha to AC); strong at 7th and 10th.',
           round='Round 1: you act early. Challenge, move and strike. Round 2+: strike and step away with Flowing River Cut when the foe is dangerous.',
           build=[('Race', '[[Human]] for the feat, or [[Kitsune]] or [[Halfling]] for the scores.'),
                  ('Scores', 'Str 8, Dex 18 (16 + 2), Con 14, Int 10, Wis 12, Cha 16. Increases to Dex.'),
                  ('Alternate features', '[[Alternate feature: Samurai\'s Finesse]] and [[Alternate feature: AC Bonus]].'),
                  ('Techniques', '[[Nightmare Slash]], [[Flowing River Cut]], [[Hindering Slash]], [[Soul Slash]], [[Ranged Cut]], [[Dispelling '
                                 'Slash]], [[Death Slash]].'),
                  ('Social talents', '[[Social Grace]], [[Gossip Collector]], [[Celebrity Discount]], [[Safe House]], [[Loyal Aid]].'),
                  ('Feats', '[[Weapon Focus]], [[Slashing Grace]], [[Improved Initiative]], [[Iaijutsu Expert]], [[Extra Iaijutsu Technique]], '
                            '[[Improved Critical]], [[Devastating Strike]], [[Critical Focus]].')],
           levels=levels({1: 'Weapon Finesse (bonus), Weapon Focus (katana), Slashing Grace (katana) (human); Nightmare Slash (technique)',
                          2: 'Social Grace (talent)', 3: 'Improved Initiative', 5: 'Iaijutsu Expert (Nightmare Slash); Flowing River Cut (technique)',
                          6: 'Gossip Collector (talent)', 7: 'Extra Iaijutsu Technique (Hindering Slash)',
                          9: 'Improved Critical (katana); Soul Slash (technique)', 10: 'Celebrity Discount (talent), iaijutsu mastery',
                          11: 'Devastating Strike', 13: 'Critical Focus; Ranged Cut (technique)', 14: 'Safe House (talent)',
                          15: 'Extra Iaijutsu Technique (Dispelling Slash)', 17: 'Staggering Critical; Death Slash (technique)',
                          18: 'Loyal Aid (talent)', 19: 'Iron Will', 20: 'Last stand'}),
           items=[('[[Belt of Incredible Dexterity]]', 'attack, damage and AC'), ('[[Bracers of Armor]]', 'AC without wearing armor'),
                  ('[[Headband of Alluring Charisma]]', 'AC, DCs and spirit'), ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No Power Attack and no two-handed bonus: less damage a hit than the Iaijutsu Master.',
                 'Slashing Grace needs the other hand free, so you don\'t use sheathe block.', 'AC is low until you can afford bracers and a ring.'],
           eitr='Samurai\'s Finesse grants Weapon Finesse, which EitR removes: agree that the feature still lets you use Dex with a katana, and that '
                'Slashing Grace works with it (Ask Your GM).',
           ask=[ask['class'], ask['eitr']], classes=R)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Bodyguard', rating=4, tags=['tank', 'protector'],
           pitch='The Yojimbo stands beside one ally and makes sure nothing reaches it. Your Charisma goes to its AC, you can take its blows, and '
                 'your spirit pays for its saving throws.',
           online='1st (bonded challenge); strong at 4th (temporary hit points), 5th (switch places) and 9th (DR/adamantine).',
           round='Round 1: challenge the biggest threat to your ally, stay adjacent and strike with Utility Slash to trip. Between turns: Bodyguard '
                 'for its AC, then swap places if a blow would land.',
           build=[('Race', '[[Human]] or [[Ganzi]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 8, Cha 16. Increases to Str.'),
                  ('Archetype', '[[Yojimbo]].'),
                  ('Techniques', '[[Utility Slash]], [[Nightmare Slash]], [[Hindering Slash]], [[Tornado Cut]], [[Soul Slash]], [[Death Slash]].'),
                  ('Social talents', '[[Social Grace]] (Sense Motive), [[Safe House]], [[Loyal Aid]], [[Gossip Collector]], [[Celebrity Discount]].'),
                  ('Feats', '[[Combat Reflexes]], [[Bodyguard]], [[Power Attack]], [[Weapon Focus]], [[Toughness]], [[Improved Critical]], [[Extra '
                            'Iaijutsu Technique]], [[Iaijutsu Expert]].')],
           levels=levels({1: 'Combat Reflexes, Bodyguard (human); Utility Slash (technique)', 2: 'Social Grace (talent)', 3: 'Power Attack',
                          5: 'Weapon Focus (katana); Nightmare Slash (technique)', 6: 'Safe House (talent)', 7: 'Toughness',
                          9: 'Improved Critical (katana); Hindering Slash (technique)', 10: 'Loyal Aid (talent), iaijutsu mastery',
                          11: 'Extra Iaijutsu Technique (Tornado Cut)', 13: 'Iaijutsu Expert (Hindering Slash); Soul Slash (technique)',
                          14: 'Gossip Collector (talent)', 15: 'Devastating Strike', 17: 'Critical Focus; Death Slash (technique)',
                          18: 'Celebrity Discount (talent)', 19: 'Lightning Reflexes', 20: 'Last stand'}),
           items=[('Full plate or [[O-yoroi]]', 'AC'), ('[[Belt of Physical Might]] (Str and Con)', 'damage and hit points'),
                  ('[[Headband of Alluring Charisma]]', 'your ally\'s AC'), ('[[Fortification]]', 'fewer critical hits'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Only half challenge damage.', 'An ally who runs off alone gets little from you.',
                 'Your immediate action is in demand: swap, resolve or greater resolve, one a round.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat at 3rd: take Extra Iaijutsu Technique.',
           ask=[ask['class']], classes=R)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Oni Warrior', rating=4, tags=['striker', 'rage'],
           pitch='A raging giant of a warrior with an earth breaker or a tetsubo. Rage replaces challenge, no sheath is needed, and slashes ride on '
                 'hammer blows. From 6th a gore attack comes along with every strike.',
           online='1st (rage and a slash); strong at 6th (free gore attack) and 7th.',
           round='Round 1: rage (free), move and smash with Utility Slash. Round 2+: strike and gore. Full attack a foe that is prone.',
           build=[('Race', '[[Half-Orc]] or [[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 11, Con 14, Int 8, Wis 8, Cha 16. Increases to Str.'),
                  ('Archetype', '[[Oni Warrior]].'),
                  ('Techniques', '[[Utility Slash]], [[Forceful Slash]], [[Hindering Slash]], [[Soul Slash]], [[Armor-rending Slash]], [[Death Slash]].'),
                  ('Social talents', '[[Gossip Collector]], [[Social Grace]] (Intimidate), [[Loyal Aid]], [[Safe House]], [[Celebrity Discount]].'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Extra Rage Power]], [[Extra Iaijutsu Technique]], [[Vital Strike]] and its line, '
                            '[[Devastating Strike]], [[Improved Critical]].')],
           levels=levels({1: 'Power Attack; Intimidating Glare (power); Utility Slash (technique)', 2: 'Social Grace (talent)', 3: 'Furious Focus',
                          5: 'Extra Rage Power (Reckless Abandon); Forceful Slash (technique)', 6: 'Loyal Aid (talent), oni transformation',
                          7: 'Extra Iaijutsu Technique (Hindering Slash)', 9: 'Vital Strike; Soul Slash (technique)',
                          10: 'Safe House (talent), greater rage', 11: 'Improved Vital Strike',
                          13: 'Devastating Strike; Armor-rending Slash (technique)', 14: 'Gossip Collector (talent)', 15: 'Improved Critical (earth breaker)',
                          17: 'Greater Vital Strike; Death Slash (technique)', 18: 'Celebrity Discount (talent)', 19: 'Critical Focus', 20: 'Mighty rage'},
                         vital=False),
           items=[('[[Earth breaker]] or [[Tetsubo]]', '2d6 dice, or a ×4 critical hit'), ('[[Furious]]', 'better while raging'),
                  ('[[Belt of Giant Strength]]', 'attack and damage'), ('[[Impact]]', 'bigger dice for Vital Strike'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No cuts: flying foes are a problem.', 'No challenge, no free Vital Strike and no iaijutsu mastery.',
                 'Rage rounds run out, and rage lowers AC by 2.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Furious Focus names it (Ask Your GM).',
           ask=[ask['class'], ask['eitr']], classes=R)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Yumi Sniper', rating=4, tags=['ranged', 'debuff'],
           pitch='One arrow, one technique. The archetype puts slashes on a bow shot, so you trip, shake and stun from across the field. Studied '
                 'Target replaces the challenge you couldn\'t use and raises your DCs as well.',
           online='1st; strong at 5th (Utility Slash trips at range), 7th (swift Studied Target) and 10th (two arrows, both with the slash).',
           round='Round 1: study the target (move, swift from 7th) and shoot with a slash. Round 2+: keep shooting. From 10th, strike with Rapid Shot. '
                 'Full attack a foe that can\'t reach you.',
           build=[('Race', '[[Human]], or [[Kitsune]], [[Ifrit]] or [[Fetchling]] for the scores.'),
                  ('Scores', 'Str 12, Dex 18 (16 + 2), Con 14, Int 10, Wis 8, Cha 16. Increases to Dex.'),
                  ('Archetype', '[[Yumi Sniper]], with [[Alternate feature: Studied Target]] in place of challenge.'),
                  ('Techniques', '[[Nightmare Slash]], [[Utility Slash]], [[Hindering Slash]], [[Soul Slash]], [[Armor-rending Slash]], [[Dispelling '
                                 'Slash]], [[Death Slash]].'),
                  ('Social talents', '[[Social Grace]], [[Gossip Collector]], [[Loyal Aid]], [[Celebrity Discount]], [[Safe House]].'),
                  ('Feats', '[[Precise Shot]] free, [[Point-Blank Shot]], [[Deadly Aim]], [[Iaijutsu Expert]], [[Weapon Focus]], [[Extra Iaijutsu '
                            'Technique]], [[Improved Critical]], [[Improved Precise Shot]], [[Devastating Strike]].')],
           levels=levels({1: 'Precise Shot (bonus), Point-Blank Shot, Deadly Aim (human); Nightmare Slash (technique)', 2: 'Social Grace (talent)',
                          3: 'Iaijutsu Expert (Nightmare Slash)', 5: 'Weapon Focus (composite longbow); Utility Slash (technique)',
                          6: 'Gossip Collector (talent)', 7: 'Extra Iaijutsu Technique (Hindering Slash)',
                          9: 'Improved Critical (composite longbow); Soul Slash (technique)', 10: 'Loyal Aid (talent), Rapid Shot (bonus)',
                          11: 'Improved Precise Shot', 13: 'Devastating Strike; Armor-rending Slash (technique)', 14: 'Celebrity Discount (talent)',
                          15: 'Extra Iaijutsu Technique (Dispelling Slash)', 17: 'Critical Focus; Death Slash (technique)', 18: 'Safe House (talent)',
                          19: 'Lightning Reflexes', 20: 'Last stand'}),
           items=[('[[Composite longbow]] at your Strength', 'damage'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('[[Headband of Alluring Charisma]]', 'DCs and spirit'), ('[[Bracers of Falcon\'s Aim]]', 'accuracy'), ('[[Celestial Armor]]', 'AC and flight')],
           weak=['Shooting next to a foe provokes attacks.', 'Utility Slash uses your combat maneuver bonus, and your Strength is modest.',
                 'Lower damage than a full-attack archer: you win with techniques.'],
           eitr='Deadly Aim is removed (Risky Strike is free), so you gain a feat. Point-Blank Shot now needs Precise Shot, which you have. Weapon Focus '
                'covers the bows group.',
           ask=[ask['class'], ask['vital']], classes=R)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Master Striker', rating=4, tags=['unarmed', 'striker'],
           pitch='A martial artist whose fist is the sword. Monk\'s unarmed damage grows to 2d10, Vital Strike multiplies it, and Charisma adds to '
                 'AC. Cuts still work, so you can punch a foe across the room.',
           online='1st; strong at 6th (Vital Strike), 8th (1d10 fists) and 12th (2d6).',
           round='Round 1: challenge, move and strike. Round 2+: strike with whichever slash fits, or Ranged Cut at a flyer. You are never disarmed.',
           build=[('Race', '[[Human]], [[Nagaji]] or [[Suli]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 9, Wis 8, Cha 16. Increases to Str.'),
                  ('Archetype', '[[Master Striker]].'),
                  ('Techniques', '[[Nightmare Slash]], [[Ranged Cut]], [[Hindering Slash]], [[Soul Slash]], [[Tornado Cut]], [[Utility Slash]], [[Death '
                                 'Slash]].'),
                  ('Social talents', '[[Social Grace]] (Intimidate), [[Gossip Collector]], [[Safe House]], [[Loyal Aid]], [[Celebrity Discount]].'),
                  ('Feats', '[[Improved Unarmed Strike]], [[Power Attack]], [[Weapon Focus]], [[Iaijutsu Expert]], [[Extra Iaijutsu Technique]], '
                            '[[Improved Critical]], [[Devastating Strike]], [[Critical Focus]].')],
           levels=levels({1: 'Improved Unarmed Strike, Power Attack (human); Nightmare Slash (technique)', 2: 'Social Grace (talent)',
                          3: 'Weapon Focus (unarmed strike)', 5: 'Iaijutsu Expert (Nightmare Slash); Ranged Cut (technique)',
                          6: 'Gossip Collector (talent)', 7: 'Extra Iaijutsu Technique (Hindering Slash)',
                          9: 'Improved Critical (unarmed strike); Soul Slash (technique)', 10: 'Safe House (talent), iaijutsu mastery',
                          11: 'Devastating Strike', 13: 'Critical Focus; Tornado Cut (technique)', 14: 'Loyal Aid (talent)',
                          15: 'Extra Iaijutsu Technique (Utility Slash)', 17: 'Staggering Critical; Death Slash (technique)',
                          18: 'Celebrity Discount (talent)', 19: 'Lightning Reflexes', 20: 'Last stand'}),
           items=[('[[Amulet of Mighty Fists]]', 'attack and damage'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Headband of Alluring Charisma]]', 'AC, DCs and spirit'), ('[[Celestial Armor]]', 'light armor that keeps the AC bonus'),
                  ('[[Ring of Protection]]', 'AC')],
           weak=['The amulet costs more than a magic sword and takes the slot of a natural armor amulet.', 'Light armor only.',
                 'The archetype doesn\'t give Improved Unarmed Strike: never skip it.'],
           eitr='Take Unarmed Combatant (Dex 13) in place of Improved Unarmed Strike; the scores allow for it. Power Attack is removed (Risky Strike is '
                'free), so you gain a feat.',
           ask=[ask['class'], ask['fist']], classes=R)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Ancestral Inheritor', rating=5, tags=['pet', 'striker'],
           pitch='You and the spirit of an ancestor, side by side. The guardian is an eidolon at your full level that uses your weapons, so the '
                 'party gains a second front-line fighter and you always have a flanking partner.',
           online='1st (the guardian fights with you); strong at 4th (evolutions on the fly), 8th (a Large guardian) and 10th.',
           round='Round 1: strike, and send the guardian to flank with a full attack when it can. Round 2+: spend spirit on its attack rolls, its saves '
                 'or lesser evolution surge.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 8, Cha 16. Increases to Str.'),
                  ('Archetype', '[[Ancestral Inheritor]].'),
                  ('Guardian', 'Biped with a greatsword or a naginata. Spend evolution points on ability increase (Str), improved natural armor, and large '
                               'at 8th, which gives a biped 10-ft. reach. No evolution that adds a natural attack.'),
                  ('Techniques', '[[Utility Slash]], [[Nightmare Slash]], [[Hindering Slash]], [[Soul Slash]], [[Tornado Cut]], [[Death Slash]].'),
                  ('Social talents', '[[Social Grace]], [[Loyal Aid]], [[Safe House]], [[Celebrity Discount]], [[Gossip Collector]].'),
                  ('Feats', '[[Power Attack]], [[Extra Evolution]], [[Weapon Focus]], [[Extra Iaijutsu Technique]], [[Improved Critical]], [[Iaijutsu '
                            'Expert]], [[Devastating Strike]].')],
           levels=levels({1: 'Power Attack, Extra Evolution (human); Utility Slash (technique)', 2: 'Social Grace (talent)', 3: 'Weapon Focus (katana)',
                          5: 'Extra Evolution; Nightmare Slash (technique)', 6: 'Loyal Aid (talent)', 7: 'Extra Iaijutsu Technique (Hindering Slash)',
                          9: 'Improved Critical (katana); Soul Slash (technique)', 10: 'Safe House (talent), iaijutsu mastery', 11: 'Extra Evolution',
                          13: 'Iaijutsu Expert (Hindering Slash); Tornado Cut (technique)', 14: 'Celebrity Discount (talent)', 15: 'Extra Evolution',
                          17: 'Devastating Strike; Death Slash (technique)', 18: 'Gossip Collector (talent)', 19: 'Critical Focus', 20: 'Last stand'}),
           items=[('A magic weapon for each of you', 'two fighters, two blades'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Headband of Alluring Charisma]]', 'DCs and spirit'), ('[[O-yoroi]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No challenge and no kiai arts: you hit less hard than other paths.', 'Gold is split between two fighters.',
                 'Two sets of attacks to run: have the guardian\'s numbers ready, or your turns drag.'],
           eitr='Power Attack is removed (Risky Strike is free) for you and for the guardian, so you each gain a feat.',
           ask=[ask['class']], classes=R)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Ronin', rating=4, tags=['striker', 'skills'],
           pitch='A masterless blade who fights to win. The Ronin can\'t use challenge, so it trades it for Weapon Training: a bonus that is always on '
                 'and costs no spirit. Dirty Trick, rogue talents and uncanny dodge fill in the rest.',
           online='1st (Weapon Focus free); strong at 2nd (Weapon Specialization free) and 6th (Greater Dirty Trick).',
           round='Round 1: move and strike. Spirit goes to rolling twice and to saves, since nothing needs a challenge. Round 2+: full attack, or blind '
                 'a dangerous foe with a dirty trick.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 8, Cha 16. Increases to Str.'),
                  ('Archetype', '[[Ronin]], with [[Alternate feature: Weapon Training]] in place of challenge.'),
                  ('Techniques', '[[Utility Slash]], [[Nightmare Slash]], [[Hindering Slash]], [[Soul Slash]], [[Ranged Cut]], [[Tornado Cut]], '
                                 '[[Dispelling Slash]], [[Death Slash]].'),
                  ('Rogue talents', 'Combat Trick at 2nd for a combat feat, Trap Spotter or Resiliency at 6th, then the advanced talents '
                                    'Opportunist, Slippery Mind and "feat".'),
                  ('Feats', '[[Power Attack]], [[Extra Iaijutsu Technique]], [[Iaijutsu Expert]], [[Combat Reflexes]], [[Improved Initiative]], [[Improved '
                            'Critical]], [[Critical Focus]], [[Staggering Critical]].')],
           levels=levels({1: 'Weapon Focus (katana) (bonus), Power Attack, Extra Iaijutsu Technique (Nightmare Slash) (human); Utility Slash (technique)',
                          2: 'Weapon Specialization (katana) (bonus), Improved Dirty Trick (bonus), Combat Trick: Combat Reflexes (free with the talent)',
                          3: 'Iaijutsu Expert (Nightmare Slash)', 5: 'Improved Initiative; Ranged Cut (technique)',
                          6: 'Greater Dirty Trick (bonus), Trap Spotter (talent)', 7: 'Extra Iaijutsu Technique (Hindering Slash)',
                          9: 'Improved Critical (katana); Soul Slash (technique)', 10: 'Opportunist (talent), iaijutsu mastery', 11: 'Critical Focus',
                          13: 'Staggering Critical; Tornado Cut (technique)', 14: 'Slippery Mind (talent)', 15: 'Extra Iaijutsu Technique (Dispelling Slash)',
                          17: 'Devastating Strike; Death Slash (technique)', 18: 'Resiliency (talent)', 19: 'Lightning Reflexes', 20: 'Last stand'}),
           items=[('[[Katana]] or [[Falcata]]', 'choose it at 1st, all your bonuses follow it'), ('[[Gloves of Dueling]]', '+2 to weapon training'),
                  ('[[Belt of Giant Strength]]', 'attack and damage'), ('[[Headband of Alluring Charisma]]', 'DCs and spirit'), ('[[O-yoroi]]', 'AC')],
           weak=['No banner, and no way to shake off conditions with resolve.', 'All your bonuses sit on one kind of blade.',
                 'Your renown is tied to both of your identities, so trouble finds you.'],
           eitr='Weapon Training\'s free Weapon Focus and Weapon Specialization cover the heavy blades group. Improved Dirty Trick is folded into Deft '
                'Maneuvers: agree what the Ronin gets at 2nd (Ask Your GM). Power Attack is removed (Risky Strike is free), so you gain a feat.',
           ask=[ask['class'], ask['eitr']], classes=R)

    # 10 ---------------------------------------------------------------------------------------------
    c.path(name='The Steed Lord', rating=3, tags=['mounted', 'striker'],
           pitch='Horse and rider as one. The mount spends its move, you spend your attack action, and the iaijutsu strike lands at full strength. The '
                 'horse grows tougher at each step.',
           online='1st (mount); strong at 7th (spirit charge with your free move action) and 11th (DR 5/— for the horse).',
           round='Round 1: challenge, let the horse carry you in, and strike. From 7th, use your own move action for spirit charge. Round 2+: ride '
                 'past and strike again.',
           build=[('Race', '[[Human]], or [[Halfling]] on a Medium mount for indoor play.'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 8, Cha 16. Increases to Str.'),
                  ('Archetype', '[[Steed Lord]], with a horse.'),
                  ('Techniques', '[[Lunging Cut]], [[Nightmare Slash]], [[Utility Slash]], [[Hindering Slash]], [[Soul Slash]], [[Tornado Cut]], [[Death '
                                 'Slash]].'),
                  ('Social talents', '[[Social Grace]], [[Loyal Aid]], [[Safe House]], [[Celebrity Discount]], [[Gossip Collector]].'),
                  ('Feats', '[[Mounted Combat]], [[Power Attack]], [[Extra Iaijutsu Technique]], [[Weapon Focus]], [[Improved Critical]], [[Indomitable '
                            'Mount]], [[Devastating Strike]].')],
           levels=levels({1: 'Mounted Combat, Power Attack (human); Nightmare Slash (technique)', 2: 'Social Grace (talent)',
                          3: 'Extra Iaijutsu Technique (Lunging Cut)', 5: 'Weapon Focus (katana); Utility Slash (technique)', 6: 'Loyal Aid (talent)',
                          7: 'Extra Iaijutsu Technique (Hindering Slash)', 9: 'Improved Critical (katana); Soul Slash (technique)',
                          10: 'Safe House (talent), iaijutsu mastery', 11: 'Indomitable Mount',
                          13: 'Devastating Strike; Tornado Cut (technique)', 14: 'Celebrity Discount (talent)', 15: 'Iaijutsu Expert (Soul Slash)',
                          17: 'Critical Focus; Death Slash (technique)', 18: 'Gossip Collector (talent)', 19: 'Lightning Reflexes', 20: 'Last stand'}),
           items=[('[[Katana]]', 'attack and damage'), ('[[Belt of Giant Strength]]', 'attack and damage'), ('Barding, then magic barding', 'the horse\'s AC'),
                  ('[[Headband of Alluring Charisma]]', 'DCs and spirit'), ('[[Champion\'s Banner]]', '+4 challenge damage')],
           weak=['Indoors you are an ordinary samurai without unstoppable.', 'You can\'t strike on a mounted charge: it isn\'t an attack action.',
                 'Leave the horse out of Tornado Cut\'s area.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Mounted feats don\'t change.',
           ask=[ask['class'], ask['indoors']], classes=R)

    # 11 ---------------------------------------------------------------------------------------------
    c.path(name='The Soul Blade', rating=4, tags=['striker', 'magic weapon'],
           pitch='An ancestor lives in your sword. The spirit weapon grows from +1 at 3rd to +5 at 17th while it stores spirit, can\'t be broken, '
                 'and comes when called. The gold you save goes into everything else.',
           online='3rd (stored spirit and a free +1); strong at 5th (+2 and kiai resonance), 9th and 13th (spirit from critical hits).',
           round='Before the fight: keep 1 spirit in the sword, so you start ahead. Round 1: spend 1 spirit for the sword\'s attack and damage bonus, '
                 'move and strike. Round 2+: use a kiai art, and the next hit adds your Cha to damage.',
           build=[('Race', '[[Human]], [[Nagaji]] or [[Suli]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 8, Cha 16. Increases to Str.'),
                  ('Archetype', '[[Soul Blade]], with a [[Katana]] as the spirit weapon for its critical range.'),
                  ('Techniques', '[[Nightmare Slash]], [[Ranged Cut]], [[Utility Slash]], [[Hindering Slash]], [[Soul Slash]], [[Armor-rending Slash]], [[Death '
                                 'Slash]].'),
                  ('Social talents', '[[Social Grace]], [[Gossip Collector]], [[Loyal Aid]], [[Safe House]], [[Celebrity Discount]].'),
                  ('Feats', '[[Power Attack]], [[Extra Iaijutsu Technique]], [[Weapon Focus]], [[Vital Strike]] and its line, [[Improved Critical]], '
                            '[[Critical Focus]], [[Iaijutsu Expert]].')],
           levels=levels({1: 'Power Attack, Extra Iaijutsu Technique (Ranged Cut) (human); Nightmare Slash (technique)', 2: 'Social Grace (talent)',
                          3: 'Weapon Focus (katana)', 5: 'Extra Iaijutsu Technique (Armor-rending Slash); Utility Slash (technique)',
                          6: 'Gossip Collector (talent)', 7: 'Vital Strike', 9: 'Improved Critical (katana); Hindering Slash (technique)',
                          10: 'Loyal Aid (talent), iaijutsu mastery', 11: 'Improved Vital Strike', 13: 'Critical Focus; Soul Slash (technique)',
                          14: 'Safe House (talent)', 15: 'Iaijutsu Expert (Soul Slash)', 17: 'Greater Vital Strike; Death Slash (technique)',
                          18: 'Celebrity Discount (talent)', 19: 'Devastating Strike', 20: 'Form of the spirit'}, vital=False),
           items=[('The spirit weapon', 'free, and you can add special abilities to it from 3rd'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Headband of Alluring Charisma]]', 'DCs, spirit and kiai resonance'), ('[[O-yoroi]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No challenge damage, and you pay feats for Vital Strike.', 'The sword has a mind and an ego: don\'t cross it.',
                 'The enhancement bonus needs a spirit in the sword, so don\'t spend the last one.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat.',
           ask=[ask['class'], ask['soul']], classes=R)

    # 12 ---------------------------------------------------------------------------------------------
    c.path(name='The Gunblade Duelist', rating=3, tags=['firearm', 'finesse'],
           pitch='A gentleman\'s cane with a blade at one end and a bullet at the other. Every strike can also fire the pistol as a free action, without '
                 'provoking, and reloading is free when you sheathe. Samurai\'s Finesse lets Dexterity serve both halves.',
           online='1st (cut and shot together); strong at 10th (the slash can ride on the bullet).',
           round='Round 1: challenge, move and strike with Bullet Slash. Sheathe to reload (you need 1 spirit). Round 2+: from 10th add a second slash and '
                 'choose whether the blade or the bullet carries it.',
           build=[('Race', '[[Human]], or [[Kitsune]], [[Ifrit]] or [[Fetchling]] for the scores.'),
                  ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 10, Wis 10, Cha 16. Increases to Dex.'),
                  ('Archetype', '[[Gunblade Duelist]], with [[Alternate feature: Samurai\'s Finesse]].'),
                  ('Techniques', '[[Bullet Slash]], [[Nightmare Slash]], [[Hindering Slash]], [[Soul Slash]], [[Bloody Slash]], [[Dispelling Slash]], [[Death '
                                 'Slash]].'),
                  ('Social talents', '[[Social Grace]] (Bluff), [[Gossip Collector]], [[Loyal Aid]], [[Celebrity Discount]], [[Safe House]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Extra Iaijutsu Technique]], [[Precise Shot]], [[Iaijutsu Expert]], [[Deadly Aim]], [[Improved '
                            'Initiative]], [[Devastating Strike]].')],
           levels=levels({1: 'Weapon Finesse (bonus), Point-Blank Shot, Extra Iaijutsu Technique (Nightmare Slash) (human); Bullet Slash (technique)',
                          2: 'Social Grace (talent)', 3: 'Precise Shot', 5: 'Iaijutsu Expert (Nightmare Slash); Bloody Slash (technique)',
                          6: 'Gossip Collector (talent)', 7: 'Extra Iaijutsu Technique (Hindering Slash)', 9: 'Deadly Aim; Soul Slash (technique)',
                          10: 'Loyal Aid (talent), gun fusion', 11: 'Improved Initiative', 13: 'Devastating Strike; Dispelling Slash (technique)',
                          14: 'Celebrity Discount (talent)', 15: 'Weapon Focus (sword cane pistol)', 17: 'Lightning Reflexes; Death Slash (technique)',
                          18: 'Safe House (talent)', 19: 'Iron Will', 20: 'Last stand'}),
           items=[('[[Sword cane pistol]]', 'free at 1st, worth 775 gp'), ('[[Belt of Incredible Dexterity]]', 'attacks with both halves and AC'),
                  ('[[Headband of Alluring Charisma]]', 'DCs and spirit'), ('[[Celestial Armor]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['The blade is only 1d6, with no way to add Dex to its damage.', 'No resolve and no greater resolve: you are the most fragile path.',
                 'Early firearms can misfire until 6th lowers the chance.'],
           eitr='Deadly Aim is removed (Risky Strike is free), so you gain a feat. Precise Shot comes first and Point-Blank Shot needs it, so swap the 1st- '
                'and 3rd-level feats. Samurai\'s Finesse needs the same ruling as for the Unarmored Duelist (Ask Your GM).',
           ask=[ask['class'], ask['cane'], ask['eitr']], classes=R)

    # 13 ---------------------------------------------------------------------------------------------
    c.path(name='The Skirmisher', rating=4, tags=['striker', 'two-handed'],
           pitch='A nodachi, both hands, and never standing still. Skirmisher\'s Strike lets any slashing or piercing melee weapon deliver techniques '
                 'after you move 10 ft., so you get bigger dice, Furious Focus and a true two-handed swing.',
           online='1st (nodachi and Furious Focus); strong at 6th (Vital Strike) and 9th (15 to 20 critical range).',
           round='Every round: move 10 ft. or more, then strike. Pick your spot so you leave the last foe\'s reach safely. From 14th, spirit charge is '
                 'a swift action and fits in too.',
           build=[('Race', '[[Human]], [[Half-Orc]], [[Nagaji]] or [[Suli]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 8, Cha 16. Increases to Str.'),
                  ('Alternate feature', '[[Alternate feature: Skirmisher\'s Strike]].'),
                  ('Techniques', '[[Nightmare Slash]], [[Utility Slash]], [[Hindering Slash]], [[Soul Slash]], [[Tornado Cut]], [[Death Slash]].'),
                  ('Social talents', '[[Social Grace]] (Intimidate), [[Loyal Aid]], [[Safe House]], [[Celebrity Discount]], [[Gossip Collector]].'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Iaijutsu Expert]], [[Extra Iaijutsu Technique]], [[Improved '
                            'Critical]], [[Devastating Strike]], [[Cornugon Smash]], [[Critical Focus]], [[Staggering Critical]].')],
           levels=levels({1: 'Power Attack, Furious Focus (human); Nightmare Slash (technique)', 2: 'Social Grace (talent)', 3: 'Weapon Focus (nodachi)',
                          5: 'Iaijutsu Expert (Nightmare Slash); Utility Slash (technique)', 6: 'Loyal Aid (talent)',
                          7: 'Extra Iaijutsu Technique (Hindering Slash)', 9: 'Improved Critical (nodachi); Soul Slash (technique)',
                          10: 'Safe House (talent), iaijutsu mastery', 11: 'Devastating Strike', 13: 'Cornugon Smash; Tornado Cut (technique)',
                          14: 'Celebrity Discount (talent)', 15: 'Critical Focus', 17: 'Staggering Critical; Death Slash (technique)',
                          18: 'Gossip Collector (talent)', 19: 'Lightning Reflexes', 20: 'Last stand'}),
           items=[('[[Nodachi]]', '1d10, 18 to 20'), ('[[Belt of Giant Strength]]', 'attack and damage'), ('[[Impact]]', 'bigger dice for Vital Strike'),
                  ('[[Headband of Alluring Charisma]]', 'DCs and spirit'), ('[[Celestial Armor]] or [[O-yoroi]]', 'speed or AC')],
           weak=['No technique on a round when you can\'t move 10 ft.: grapples, webs and tight corners hurt.', 'Moving out of reach can provoke.',
                 'No sheathe block, since both hands are full.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Furious Focus and Cornugon Smash name it (Ask Your GM). Savage Charge, '
                'new in EitR, adds Vital Strike to a charge but not a technique.',
           ask=[ask['class'], ask['eitr']], classes=R)
