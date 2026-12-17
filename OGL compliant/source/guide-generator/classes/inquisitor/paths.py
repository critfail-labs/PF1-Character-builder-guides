"""Inquisitor tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Inquisitor: 3/4 BAB (+1 at 2nd, +4 at 6th, +6 at 8th, +8 at 11th, +9 at 12th, +11 at 15th). Feats at odd levels (a human adds one at
1st), a bonus teamwork feat at 3rd and every three levels; ability increases at 4th, 8th, 12th, 16th and 20th. Judgment 1/day at 1st,
+1 at 4th and every three levels; cunning initiative 2nd; solo tactics 3rd; bane 5th; second judgment 8th; stalwart 11th; greater bane
12th; exploit weakness 14th; third judgment 16th; slayer 17th; true judgment 20th. Every array costs 25 points before racial modifiers.
Archetype, inquisition and domain facts come from each text in builder-ref (dumps in /tmp/inq/).

Level lines write the bonus teamwork feat as "teamwork: <feat>"; the checks still test its prerequisites, as the class text requires.
"""

R = [['Inquisitor', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Thirteen ways to play an inquisitor, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, domain or inquisition, archetype, feats, spells and items, then a level table. Use it with '
        'the rated chapters: every name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Class '
        'features are listed after the feats on each level, and "teamwork:" marks the bonus teamwork feat. The teal EitR line says what '
        'changes if your table uses The Elephant in the Room. Your weapon is your deity\'s if it suits the path (Ask Your GM); otherwise the '
        'path names a weapon and how you become proficient with it.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Judge', rating=5, tags=['striker', 'default'],
           pitch='The classic inquisitor: a two-handed weapon, judgment of destruction for damage and justice for accuracy, bane on the foe in '
                 'front of you, and teamwork feats that work alone. You hit like a fighter in a long fight, act first thanks to Wisdom on '
                 'initiative, and still have 6 + Int skills and divine spells for everything else.',
           online='1st (judgment); strong at 5th (bane), 8th (second judgment) and 12th (greater bane).',
           round='Round 1: judgment of destruction (a swift action) and close in. Round 2: bane on your weapon (a swift action), then full attack. '
                 'From 8th, pronounce destruction and justice together; from 9th, Instant Judgment frees your swift action for bane on round '
                 'one. Before a hard fight, cast Divine Favor or Divine Power.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 14, Cha 10. Increases to Str, then Wis.'),
                  ('Domain', '[[Travel]]: +10 ft. speed and short teleports from 8th, so you reach the foe and full attack.'),
                  ('Weapon', 'A greatsword, through the [[Heirloom Weapon]] trait (proficiency), or your deity\'s two-handed weapon.'),
                  ('Feats', '[[Improved Initiative]], [[Combat Reflexes]], [[Power Attack]], [[Furious Focus]], [[Extended Bane]], '
                            '[[Instant Judgment]], [[Improved Critical]], [[Critical Focus]], [[Dazing Assault]], [[Judgment Surge]], '
                            '[[Iron Will]]. Teamwork: [[Paired Opportunists]], [[Outflank]], [[Shake It Off]], [[Seize the Moment]], '
                            '[[Back to Back]], [[Coordinated Defense]].'),
                  ('Spells', '[[Divine Favor]], [[Wrath]], [[Weapon of Awe]], [[Heroism]], [[Righteous Vigor]], [[Divine Power]], '
                             '[[Righteous Might]].')],
           levels=[(1, 'Improved Initiative, Combat Reflexes (human); judgment, Travel domain'), (2, 'Cunning initiative'),
                   (3, 'Power Attack; teamwork: Paired Opportunists; solo tactics'), (5, 'Furious Focus; bane'), (6, 'teamwork: Outflank'),
                   (7, 'Extended Bane'), (8, 'Second judgment'), (9, 'Instant Judgment; teamwork: Shake It Off'),
                   (11, 'Improved Critical (greatsword)'), (12, 'teamwork: Seize the Moment; greater bane'), (13, 'Critical Focus'),
                   (14, 'Exploit weakness'), (15, 'Dazing Assault; teamwork: Back to Back'), (16, 'Third judgment'),
                   (17, 'Judgment Surge; slayer'), (18, 'teamwork: Coordinated Defense'), (19, 'Iron Will'), (20, 'True judgment')],
           items=[('+1 greatsword, then +2', 'attack and damage'), ('[[Bane Baldric]]', 'greater bane at 7th'),
                  ('[[Belt of Giant Strength]]', 'damage'), ('[[Headband of Inspired Wisdom]]', 'spells and initiative'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['3/4 BAB: Improved Critical waits for 11th, and your iteratives come late.', 'Few judgments early: one a day at 1st, two at 4th.',
                 'Bane needs a swift action, the same action as judgment, until Instant Judgment.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat; Furious Focus and Dazing Assault still name it (Ask Your '
                'GM). Weapon Focus and Improved Critical apply to the heavy blades group.',
           ask=[ask['eitr'], ask['deity']], classes=R)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Bow Inquisitor', rating=5, tags=['ranged', 'striker'],
           pitch='The longbow is on your proficiency list, and judgment and bane add to every arrow. Coordinated Shot and Enfilading Fire work '
                 'alone thanks to solo tactics, so you get +4 against a foe your fighter is flanking. You stay out of reach, act first, and '
                 'switch judgments as the fight turns.',
           online='1st (Point-Blank Shot); strong at 3rd (Rapid Shot), 5th (bane) and 9th (Manyshot).',
           round='Round 1: judgment of destruction (a swift action) and shoot. Round 2: bane (a swift action) on the bow and a full attack. '
                 'Stay within 30 ft. for Point-Blank Shot, but out of reach. Switch to healing judgment between foes.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Elf]] (more spells known).'),
                  ('Scores', 'Str 12, Dex 19 (17 + 2), Con 14, Int 12, Wis 14, Cha 8. Increases to Dex, then Wis.'),
                  ('Domain', '[[Luck]]: a touch lets an ally roll twice for a round; reroll a d20 from 6th.'),
                  ('Weapon', 'A composite longbow that matches your Strength (+1).'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Weapon Focus]], [[Manyshot]], '
                            '[[Clustered Shots]], [[Improved Critical]], [[Improved Precise Shot]], [[Instant Judgment]], [[Iron Will]]. '
                            'Teamwork: [[Coordinated Shot]], [[Enfilading Fire]], [[Target of Opportunity]], [[Lookout]], [[Shake It Off]], '
                            '[[Duck and Cover]].'),
                  ('Spells', '[[Divine Favor]], [[Longshot]], [[Weapon of Awe]], [[Magic Weapon, Greater]], [[Channel Vigor]], '
                             '[[Divine Power]], [[True Seeing]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); judgment, Luck domain'), (2, 'Cunning initiative'),
                   (3, 'Rapid Shot; teamwork: Coordinated Shot; solo tactics'), (5, 'Deadly Aim; bane'), (6, 'teamwork: Enfilading Fire'),
                   (7, 'Weapon Focus (longbow)'), (8, 'Second judgment'), (9, 'Manyshot; teamwork: Target of Opportunity'),
                   (11, 'Clustered Shots'), (12, 'teamwork: Lookout; greater bane'), (13, 'Improved Critical (longbow)'), (14, 'Exploit weakness'),
                   (15, 'Improved Precise Shot; teamwork: Shake It Off'), (16, 'Third judgment'), (17, 'Instant Judgment; slayer'),
                   (18, 'teamwork: Duck and Cover'), (19, 'Iron Will'), (20, 'True judgment')],
           items=[('+1 composite longbow, then +2', 'attack and damage'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('[[Bane Baldric]]', 'greater bane at 7th'), ('[[Headband of Inspired Wisdom]]', 'spells and initiative'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Bane and judgment both need swift actions; plan round one and two.', 'Enfilading Fire needs an ally flanking the target.',
                 'Point-Blank Shot means standing within 30 ft. of the foe.'],
           eitr='Deadly Aim is removed (Risky Strike is free), so you gain a feat. Point-Blank Shot now needs Precise Shot: take Precise Shot first. '
                'Weapon Focus and Improved Critical cover the bows group.',
           ask=[ask['eitr'], ask['teamwork']], classes=R)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Sacred Huntsmaster', rating=5, tags=['striker', 'archetype', 'pet'],
           pitch='Hunt with a beast. The [[Sacred Huntsmaster]] trades judgment for an animal companion at full level (as the hunter\'s) that '
                 'gets every teamwork feat you know, without prerequisites. You and your wolf flank with Outflank and Paired Opportunists, '
                 'and from 4th you take an animal focus as a swift action. You keep bane, spells and the inquisitor\'s skills.',
           online='1st (animal companion); strong at 3rd (hunter tactics), 4th (animal focus) and 6th (Outflank for both of you).',
           round='Round 1: animal focus (a swift action) and move to flank with your companion. Round 2: bane (a swift action) and full attack; '
                 'your companion trips with its bite. Outflank gives both of you +4 and attacks of opportunity on each other\'s criticals.',
           build=[('Race', '[[Half-Orc]] or [[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 14, Cha 10. Increases to Str, then Wis.'),
                  ('Domain', '[[Travel]] or [[Strength]]: you have no judgment to spend, so pick a domain that helps every fight.'),
                  ('Archetype', '[[Sacred Huntsmaster]]: no judgment, solo tactics, slayer or true judgment.'),
                  ('Weapon', 'A longspear (simple, reach, two-handed): attack past your companion.'),
                  ('Feats', '[[Improved Initiative]], [[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Extended Bane]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Dazing Assault]], [[Iron Will]], [[Improved Iron Will]]. '
                            'Teamwork: [[Paired Opportunists]], [[Outflank]], [[Pack Attack]], [[Shake It Off]], [[Back to Back]], '
                            '[[Coordinated Defense]].'),
                  ('Spells', '[[Divine Favor]], [[Wrath]], [[Weapon of Awe]], [[Heroism]], [[Divine Power]].')],
           levels=[(1, 'Improved Initiative; animal companion (wolf)'), (2, 'Cunning initiative'),
                   (3, 'Power Attack; teamwork: Paired Opportunists; hunter tactics'), (4, 'Animal focus'), (5, 'Furious Focus; bane'),
                   (6, 'teamwork: Outflank'), (7, 'Weapon Focus (longspear)'), (8, 'Improved empathic link'),
                   (9, 'Extended Bane; teamwork: Pack Attack'), (11, 'Improved Critical (longspear)'),
                   (12, 'teamwork: Shake It Off; greater bane'), (13, 'Critical Focus'), (14, 'Exploit weakness'), (15, 'Dazing Assault; teamwork: Back to Back'),
                   (16, 'Raise animal companion'), (17, 'Iron Will; second animal focus'), (18, 'teamwork: Coordinated Defense'),
                   (19, 'Improved Iron Will'), (20, 'Greater empathic link')],
           items=[('+1 longspear, then +2', 'attack and damage'), ('[[Amulet of Natural Armor]] for the companion', 'its AC'),
                  ('[[Belt of Giant Strength]]', 'damage'), ('[[Bane Baldric]]', 'greater bane at 7th'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No judgment at all: your accuracy comes from feats, spells and bane.', 'A dead companion costs you most of your teamwork '
                 'feats until it is raised (16th gives you the spell-like ability).',
                 'Two bodies to gear: the companion needs barding and an amulet.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Weapon Focus and Improved Critical apply to the spears group.',
           ask=[ask['eitr'], ask['deity']], classes=R)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Sanctified Slayer', rating=4, tags=['striker', 'archetype', 'flanker'],
           pitch='The faith\'s assassin. The [[Sanctified Slayer]] trades judgment for the slayer\'s studied target at your inquisitor level and '
                 'sneak attack from 4th (+1d6 every three levels), and slayer talents from 8th. Teamwork feats and solo tactics make every '
                 'flank count, and bane stacks on top: a flanking full attack with sneak attack and bane is your best round.',
           online='1st (studied target); strong at 4th (sneak attack), 6th (Outflank) and 7th (studied target as a swift action).',
           round='Round 1: study the target (a move action, a swift action from 7th) and move to flank. Round 2: bane (a swift action) and full '
                 'attack; every hit while flanking adds sneak attack and Precise Strike.',
           build=[('Race', '[[Human]] (a bonus feat).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 11, Wis 14, Cha 8. Increases to Str. Dex 13 is for Precise Strike.'),
                  ('Inquisition', '[[Persistence Inquisition]]: Step Up free and +10 ft. speed as a swift action, to reach the flank.'),
                  ('Archetype', '[[Sanctified Slayer]]: no judgment, slayer or true judgment.'),
                  ('Weapon', 'A greatsword through [[Heirloom Weapon]], or your deity\'s two-handed weapon.'),
                  ('Feats', '[[Improved Initiative]], [[Combat Reflexes]], [[Power Attack]], [[Furious Focus]], [[Extended Bane]], '
                            '[[Vital Strike]], [[Improved Critical]], [[Critical Focus]], [[Dazing Assault]], [[Iron Will]]. Teamwork: '
                            '[[Precise Strike]], [[Outflank]], [[Paired Opportunists]], [[Seize the Moment]], [[Shake It Off]], '
                            '[[Coordinated Defense]].'),
                  ('Spells', '[[Divine Favor]], [[Invisibility]], [[Heroism]], [[Invisibility, Greater]], [[Divine Power]].')],
           levels=[(1, 'Improved Initiative, Combat Reflexes (human); studied target, Persistence Inquisition'), (2, 'Cunning initiative'),
                   (3, 'Power Attack; teamwork: Precise Strike; solo tactics'), (4, 'Sneak attack +1d6'), (5, 'Furious Focus; bane'),
                   (6, 'teamwork: Outflank'), (7, 'Extended Bane; studied target as a swift action'), (8, 'Slayer talent: bleeding attack'),
                   (9, 'Vital Strike; teamwork: Paired Opportunists'), (11, 'Improved Critical (greatsword)'),
                   (12, 'teamwork: Seize the Moment; greater bane'), (13, 'Critical Focus; sneak attack +4d6'), (14, 'Exploit weakness'),
                   (15, 'Dazing Assault; teamwork: Shake It Off'), (16, 'Slayer talent: combat trick'), (17, 'Iron Will; slayer talent: studied ally'),
                   (18, 'teamwork: Coordinated Defense'), (19, 'Improved Iron Will; sneak attack +6d6'), (20, 'Slayer talent: combat trick')],
           items=[('+1 greatsword, then +2', 'attack and damage'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Bane Baldric]]', 'greater bane at 7th'),
                  ('[[Ring of Protection]]', 'AC while you flank'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No judgment: no healing or protection to switch to.', 'Sneak attack needs a flank or a flat-footed foe, and fails against '
                 'concealment.', 'You and the fighter both want the same flanking square.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat; Furious Focus and Dazing Assault still name it (Ask Your GM). '
                'Weapon Focus and Improved Critical apply to the heavy blades group.',
           ask=[ask['eitr'], ask['teamwork']], classes=R)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Tactical Leader', rating=4, tags=['support', 'archetype', 'teamwork'],
           pitch='Lead the faithful into battle. The [[Tactical Leader]] gives its teamwork feats to every ally within 30 ft. for several rounds, '
                 'a swift action from 12th, two feats at once from 18th. With the [[Tactics Inquisition|tactics inquisition]] you haste an ally '
                 'or add your Wisdom to the whole party\'s initiative, and leader\'s words make you the party\'s voice.',
           online='3rd (tactician); strong at 9th (Outflank for the party), 12th (tactician as a swift action) and 14th (battle acumen).',
           round='Round 1: grant a teamwork feat to the party (a standard action; a swift action from 12th) and pronounce judgment (a swift '
                 'action). Round 2+: fight beside your allies. From 14th, an immediate action lends your judgment to one ally.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Half-Elf]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 14, Cha 10. Increases to Str and Wis.'),
                  ('Inquisition', '[[Tactics Inquisition]]: inquisitor\'s direction hastes an ally; grant the initiative at 8th.'),
                  ('Archetype', '[[Tactical Leader]]: no stern gaze, solo tactics, normal teamwork feats or exploit weakness.'),
                  ('Weapon', 'A greatsword through [[Heirloom Weapon]], or your deity\'s weapon.'),
                  ('Feats', '[[Improved Initiative]], [[Iron Will]], [[Power Attack]], [[Furious Focus]], [[Weapon Focus]], '
                            '[[Extended Bane]], [[Improved Critical]], [[Critical Focus]], [[Quicken Spell]], [[Instant Judgment]], '
                            '[[Improved Iron Will]]. Tactician: [[Shake It Off]], [[Outflank]], [[Paired Opportunists]].'),
                  ('Spells', '[[Bless]], [[Tactical Acumen]], [[Prayer]], [[Coordinated Effort]], [[Shared Wrath]], [[Heroes\' Feast]].')],
           levels=[(1, 'Improved Initiative, Iron Will (human); judgment, leader\'s words, Tactics Inquisition'), (2, 'Cunning initiative'),
                   (3, 'Power Attack; tactician: Shake It Off'), (5, 'Furious Focus; bane'), (6, 'Tactician 2/day'),
                   (7, 'Weapon Focus (greatsword)'), (8, 'Second judgment, grant the initiative'), (9, 'Extended Bane; tactician: Outflank'),
                   (11, 'Improved Critical (greatsword)'), (12, 'Tactician as a swift action; greater bane'), (13, 'Critical Focus'),
                   (14, 'Battle acumen'), (15, 'Quicken Spell'), (16, 'Third judgment'), (17, 'Instant Judgment; slayer'),
                   (18, 'Tactician: Paired Opportunists, two feats at once'), (19, 'Improved Iron Will'), (20, 'True judgment')],
           items=[('[[Ring of Tactical Precision]]', '+1 to every teamwork bonus'), ('+1 greatsword', 'attack and damage'),
                  ('[[Headband of Inspired Wisdom]]', 'spells and battle acumen uses'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Belt of Giant Strength]]', 'damage')],
           weak=['Tactician uses are few early (once a day at 3rd).', 'Allies must see and hear you.',
                 'No solo tactics: teamwork feats help you only beside an ally who has them.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Teamwork feats are unchanged.',
           ask=[ask['eitr'], ask['inquisition']], classes=R)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Silver Tongue', rating=4, tags=['face', 'caster'],
           pitch='The faith\'s voice. The [[Conversion Inquisition|conversion inquisition]] puts Wisdom on Bluff, Diplomacy and Intimidate, so '
                 'your best score runs your spells, your social skills and your initiative. Stern gaze adds to Intimidate and Sense Motive, '
                 'and swaying word at 8th turns a foe into an ally for a minute. In a fight you control with litanies and Hold Person and '
                 'share your judgments.',
           online='1st (conversion, Command); strong at 4th (Hold Person), 8th (swaying word, Shared Judgment at 9th) and 10th (Hold Monster).',
           round='Round 1: judgment of protection or purity (a swift action) and a control spell. Round 2+: a litany (a swift action) and Hold '
                 'Person, or attack with a bow. Out of combat, talk.',
           build=[('Race', '[[Human]] (one more spell known per level) or [[Aasimar]].'),
                  ('Scores', 'Str 14, Dex 13, Con 14, Int 11, Wis 19 (17 + 2), Cha 8. Increases to Wis.'),
                  ('Inquisition', '[[Conversion Inquisition]]: charm of Wisdom; swaying word at 8th.'),
                  ('Weapon', 'A longbow, and a spear for close quarters.'),
                  ('Feats', '[[Improved Initiative]], [[Iron Will]], [[Toughness]], [[Spell Bane]], [[Extended Bane]], '
                            '[[Shared Judgment]], [[Quicken Spell]], [[Divine Interference]], [[Judgment Surge]], [[Instant Judgment]], '
                            '[[Improved Iron Will]]. Teamwork: [[Allied Spellcaster]], [[Shake It Off]], [[Lookout]], '
                            '[[Coordinated Defense]], [[Duck and Cover]], [[Back to Back]].'),
                  ('Spells', '[[Command]], [[Litany of Sloth]], [[Hold Person]], [[Zone of Truth]], [[Litany of Eloquence]], '
                             '[[Hold Monster]], [[Command, Greater]], [[Litany of Madness]].')],
           levels=[(1, 'Improved Initiative, Iron Will (human); judgment, Conversion Inquisition, Command'), (2, 'Cunning initiative'),
                   (3, 'Toughness; teamwork: Allied Spellcaster; solo tactics'), (4, 'Hold Person'), (5, 'Spell Bane; bane'),
                   (6, 'teamwork: Shake It Off'), (7, 'Extended Bane; Litany of Eloquence'), (8, 'Second judgment, swaying word'),
                   (9, 'Shared Judgment; teamwork: Lookout'), (10, 'Hold Monster'), (11, 'Quicken Spell'),
                   (12, 'teamwork: Coordinated Defense; greater bane'), (13, 'Divine Interference; Command, Greater'), (14, 'Exploit weakness'),
                   (15, 'Judgment Surge; teamwork: Duck and Cover'), (16, 'Third judgment; Litany of Madness'), (17, 'Instant Judgment; slayer'),
                   (18, 'teamwork: Back to Back'), (19, 'Improved Iron Will'), (20, 'True judgment')],
           items=[('[[Headband of Inspired Wisdom]]', 'DCs, skills and initiative'), ('[[Stole of Justice]]', 'Sense Motive and zone of truth'),
                  ('[[Page of Spell Knowledge]]', 'a spell you lack'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Your weapon attacks lag behind a fighting inquisitor.', 'Hold Person needs a humanoid; litanies affect one creature each.',
                 'Swaying word is once a day.'],
           eitr='This path takes no feat EitR removes. Weapon Focus, if you add it, covers a whole weapon group.',
           ask=[ask['inquisition'], ask['deity']], classes=R)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Vigilant Defender', rating=4, tags=['support', 'archetype', 'defense'],
           pitch='Shield the flock. The [[Vigilant Defender]] can give every ally within 60 ft. its judgments for a round, then that use ends: '
                 'judgment of justice or destruction for the whole party on the round that matters. A dwarf\'s favored class bonus raises '
                 'one judgment further. With a shield, Shield Wall and Coordinated Defense, you hold the line.',
           online='1st (shared judgments); strong at 8th (two judgments shared), 9th (Instant Judgment) and 16th (three).',
           round='Round 1: Instant Judgment (an immediate action, from 9th) and share it with the party (a swift action) on the round they all '
                 'attack. Otherwise keep the judgment for yourself and fight with sword and board.',
           build=[('Race', '[[Dwarf]] (favored class: one judgment counts higher).'),
                  ('Scores', 'Str 16, Dex 12, Con 15 (13 + 2), Int 12, Wis 18 (16 + 2), Cha 6 (8 – 2). Increases to Wis.'),
                  ('Domain', '[[Protection]]: a bonus on saves you can lend with a touch.'),
                  ('Archetype', '[[Vigilant Defender]]: no stern gaze or exploit weakness.'),
                  ('Weapon', 'A morningstar (simple) and a heavy shield.'),
                  ('Feats', '[[Improved Initiative]], [[Weapon Focus]], [[Shield Focus]], [[Power Attack]], [[Instant Judgment]], '
                            '[[Iron Will]], [[Quicken Spell]], [[Toughness]], [[Judgment Surge]], [[Improved Iron Will]]. Teamwork: '
                            '[[Shield Wall]], [[Shake It Off]], [[Coordinated Defense]], [[Back to Back]], [[Lookout]], [[Duck and Cover]].'),
                  ('Spells', '[[Shield of Faith]], [[Litany of Defense]], [[Prayer]], [[Lend Judgment, Greater]], [[Heroes\' Feast]].')],
           levels=[(1, 'Improved Initiative; judgment, shared judgments, Protection domain'), (2, 'Cunning initiative'),
                   (3, 'Weapon Focus (morningstar); teamwork: Shield Wall; solo tactics'), (5, 'Shield Focus; bane'),
                   (6, 'teamwork: Shake It Off'), (7, 'Power Attack'), (8, 'Second judgment'),
                   (9, 'Instant Judgment; teamwork: Coordinated Defense'), (11, 'Iron Will'), (12, 'teamwork: Back to Back; greater bane'),
                   (13, 'Quicken Spell'), (14, 'Bolster the wounded'), (15, 'Toughness; teamwork: Lookout'), (16, 'Third judgment'),
                   (17, 'Judgment Surge; slayer'), (18, 'teamwork: Duck and Cover'), (19, 'Improved Iron Will'),
                   (20, 'True judgment (true vengeance: DC +2 against a foe that killed an ally, –2 if it harmed none)')],
           items=[('Heavy shield +1, then more', 'AC'), ('[[Headband of Inspired Wisdom]]', 'spells and initiative'),
                  ('[[Inquisitor\'s Bastion Vambraces]]', 'CMD under protection'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Ring of Protection]]', 'AC')],
           weak=['Sharing ends the judgment use after one round.', 'Your own damage is low.', 'Cha 6 makes social skills hard.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Shield Focus also gives +4 AC against ranged weapons.',
           ask=[ask['eitr'], ask['deity']], classes=R)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Monster Tactician', rating=4, tags=['summoner', 'archetype', 'teamwork'],
           pitch='Call the faith\'s servants. The [[Monster Tactician]] trades judgment for summon monster as a spell-like ability, 3 + Wis '
                 'times a day, lasting a minute a level and rising a spell level every two levels. From 5th, every summoned creature has one '
                 'of your teamwork feats (two at 8th, three at 16th): a pack of summons with Outflank and Paired Opportunists swarms a foe.',
           online='1st (summon monster I); strong at 5th (summon tactics), 7th (summon monster IV) and 8th (two feats).',
           round='Round 1: summon (a standard action) next to the foe, choosing Outflank or Precise Strike for the pack. Round 2+: bane on your '
                 'own weapon (a swift action) and flank alongside them, or cast. Only one summon of this ability is active at a time.',
           build=[('Race', '[[Human]] (a bonus feat, more spells known).'),
                  ('Scores', 'Str 14, Dex 13, Con 14, Int 11, Wis 19 (17 + 2), Cha 8. Increases to Wis.'),
                  ('Domain', '[[Luck]] or [[Travel]].'),
                  ('Archetype', '[[Monster Tactician]]: no judgment, discern lies, slayer or true judgment.'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Augment Summoning]], [[Improved Initiative]], [[Superior Summoning]], '
                            '[[Toughness]], [[Combat Casting]], [[Iron Will]], [[Quicken Spell]], [[Divine Interference]], '
                            '[[Improved Iron Will]], [[Skill Focus]]. Teamwork: [[Paired Opportunists]], [[Outflank]], [[Pack Attack]], [[Precise Strike]], '
                            '[[Coordinated Defense]], [[Shake It Off]].'),
                  ('Spells', '[[Bless]], [[Tactical Acumen]], [[Prayer]], [[Coordinated Effort]], [[Freedom of Movement]], [[Heal]].')],
           levels=[(1, 'Spell Focus (conjuration), Augment Summoning (human); summon monster I'), (2, 'Cunning initiative'),
                   (3, 'Improved Initiative; teamwork: Paired Opportunists; solo tactics, summon monster II'), (5, 'Superior Summoning; bane, summon tactics'),
                   (6, 'teamwork: Outflank'), (7, 'Toughness; summon monster IV'), (8, 'Two summon tactics feats'),
                   (9, 'Combat Casting; teamwork: Pack Attack'), (11, 'Iron Will; stalwart'), (12, 'teamwork: Precise Strike; greater bane'),
                   (13, 'Quicken Spell'), (14, 'Exploit weakness'), (15, 'Divine Interference; teamwork: Coordinated Defense'), (16, 'Three summon tactics feats'),
                   (17, 'Improved Iron Will; summon monster IX'), (18, 'teamwork: Shake It Off'), (19, 'Skill Focus (Perception)'),
                   (20, 'All teamwork feats for summons')],
           items=[('[[Headband of Inspired Wisdom]]', 'more summons a day'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Page of Spell Knowledge]]', 'a spell you lack'),
                  ('[[Amulet of Natural Armor]]', 'AC')],
           weak=['No judgment.', 'Augment Summoning on a spell-like ability is a GM call at some tables.',
                 'Summons take a standard action and a turn to matter.'],
           eitr='This path takes no feat EitR removes.',
           ask=[ask['teamwork'], ask['deity']], classes=R)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Witch Hunter', rating=3, tags=['control', 'archetype', 'anti-caster'],
           pitch='Hunt the arcane. The [[Witch Hunter]] adds Wisdom to Spellcraft, gains a bonus against spells it identifies, can trace a spell '
                 'to its caster, and at 14th has a judgment that punishes arcane casting nearby. The [[Spellkiller Inquisition|spellkiller '
                 'inquisition]] gives Disruptive free and lets a hit stagger an arcane caster; a reach weapon and Combat Reflexes make '
                 'casting near you a gamble.',
           online='1st (Disruptive and spell sage); strong at 3rd (Step Up), 6th (Outflank) and 14th (witch\'s bane).',
           round='Round 1: judgment and move to threaten the caster. Round 2+: full attack; Step Up keeps you adjacent, and Disruptive makes '
                 'its defensive casting hard. After a kill, the spellkiller AC bonus can be spent to stagger an arcane caster you hit.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 14, Cha 10. Increases to Str and Wis.'),
                  ('Inquisition', '[[Spellkiller Inquisition]]: Disruptive free.'),
                  ('Archetype', '[[Witch Hunter]]: no monster lore, detect alignment, discern lies, track, exploit weakness or true judgment.'),
                  ('Weapon', 'A longspear (simple, reach).'),
                  ('Feats', '[[Improved Initiative]], [[Combat Reflexes]], [[Step Up]], [[Power Attack]], [[Weapon Focus]], '
                            '[[Instant Judgment]], [[Improved Critical]], [[Iron Will]], [[Improved Iron Will]], [[Critical Focus]], '
                            '[[Judgment Surge]]. Teamwork: [[Paired Opportunists]], [[Outflank]], [[Shake It Off]], [[Seize the Moment]], '
                            '[[Lookout]], [[Coordinated Defense]].'),
                  ('Spells', '[[Litany of Sloth]], [[Silence]], [[Dispel Magic]], [[Dimensional Anchor]], [[Spell Immunity]], '
                             '[[True Seeing]], [[Dispel Magic, Greater]].')],
           levels=[(1, 'Improved Initiative, Combat Reflexes (human); judgment, spell sage, Disruptive (bonus), Spellkiller Inquisition'),
                   (2, 'Knowledgeable defense'), (3, 'Step Up; teamwork: Paired Opportunists; solo tactics'), (5, 'Power Attack; bane'),
                   (6, 'teamwork: Outflank; spell scent'), (7, 'Weapon Focus (longspear)'), (8, 'Second judgment'),
                   (9, 'Instant Judgment; teamwork: Shake It Off'), (11, 'Improved Critical (longspear)'),
                   (12, 'teamwork: Seize the Moment; greater bane'), (13, 'Iron Will'), (14, 'Witch\'s bane judgment'),
                   (15, 'Improved Iron Will; teamwork: Lookout'), (16, 'Third judgment'), (17, 'Critical Focus; slayer'),
                   (18, 'teamwork: Coordinated Defense'), (19, 'Judgment Surge'),
                   (20, 'Knowledgeable defense for all allies')],
           items=[('+1 longspear, then +2', 'attack and damage'), ('[[Cloak of Resistance]]', 'saves against spells'),
                  ('[[Headband of Inspired Wisdom]]', 'Spellcraft and spells'), ('[[Ring of Freedom of Movement]]', 'against holds'),
                  ('[[Belt of Giant Strength]]', 'damage')],
           weak=['Most of its features need an arcane foe.', 'No capstone: knowledgeable defense replaces true judgment.',
                 'A foe adjacent to you is inside your reach: carry a backup weapon.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Weapon Focus and Improved Critical apply to the spears group.',
           ask=[ask['eitr'], ask['inquisition']], classes=R)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Shadow Judge', rating=3, tags=['stealth', 'archetype', 'ranged'],
           pitch='Strike from the dark. The [[Umbral Stalker]] takes the Darkness domain (Night subdomain), a stalking judgment (+2 on attacks '
                 'against foes unaware of you, +2 more every five levels) in place of justice, and half its level on Acrobatics and Stealth. '
                 'Invisibility and later Greater Invisibility keep foes unaware while you shoot.',
           online='1st (stalking judgment); strong at 4th (Invisibility), 10th (Greater Invisibility) and 14th (deadly efficiency).',
           round='Before the fight: Stealth or Invisibility. Round 1: stalking and destruction judgments (from 8th) and shoot an unaware foe. '
                 'Round 2+: bane and a full attack; Greater Invisibility keeps the stalking bonus going.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Halfling]].'),
                  ('Scores', 'Str 12, Dex 19 (17 + 2), Con 14, Int 12, Wis 14, Cha 8. Increases to Dex, then Wis.'),
                  ('Archetype', '[[Umbral Stalker]]: Darkness domain (Night subdomain); stalking replaces the justice judgment; no stern gaze.'),
                  ('Weapon', 'A composite shortbow or longbow.'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Stealthy]], [[Manyshot]], '
                            '[[Weapon Focus]], [[Clustered Shots]], [[Improved Precise Shot]], [[Instant Judgment]], [[Iron Will]]. '
                            'Teamwork: [[Coordinated Shot]], [[Enfilading Fire]], [[Lookout]], [[Target of Opportunity]], [[Shake It Off]], '
                            '[[Duck and Cover]].'),
                  ('Spells', '[[Disguise Self]], [[Invisibility]], [[Effortless Armor]], [[Invisibility, Greater]], [[True Seeing]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); stalking judgment, swift and silent, dark descent'), (2, 'Cunning initiative'),
                   (3, 'Rapid Shot; teamwork: Coordinated Shot; solo tactics'), (4, 'Invisibility'), (5, 'Deadly Aim; bane'),
                   (6, 'teamwork: Enfilading Fire'), (7, 'Stealthy'), (8, 'Second judgment'), (9, 'Manyshot; teamwork: Lookout'),
                   (10, 'Invisibility, Greater'), (11, 'Weapon Focus (longbow)'), (12, 'teamwork: Target of Opportunity; greater bane'),
                   (13, 'Clustered Shots'), (14, 'Deadly efficiency'), (15, 'Improved Precise Shot; teamwork: Shake It Off'),
                   (16, 'Third judgment'), (17, 'Instant Judgment; slayer'), (18, 'teamwork: Duck and Cover'), (19, 'Iron Will'),
                   (20, 'True judgment')],
           items=[('+1 composite longbow', 'attack and damage'), ('[[Belt of Incredible Dexterity]]', 'attack, AC and Stealth'),
                  ('[[Headband of Inspired Wisdom]]', 'spells and initiative'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Bane Baldric]]', 'greater bane at 7th')],
           weak=['Once a foe knows where you are, stalking does nothing.', 'See invisibility and true seeing end your edge.',
                 'Darkness domain powers suit a melee scout more than an archer.'],
           eitr='Deadly Aim is removed (Risky Strike is free), so you gain a feat. Point-Blank Shot now needs Precise Shot: take Precise Shot first.',
           ask=[ask['eitr'], ask['deity']], classes=R)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Book of Judgment (Living Grimoire)', rating=4, tags=['striker', 'archetype', 'caster'],
           pitch='Fight with scripture. The [[Living Grimoire]] trades judgment and bane for a holy book that hits as a warpriest\'s sacred '
                 'weapon (1d6 at 1st, 1d8 at 5th, 1d10 at 10th, 2d6 at 15th), gains +1 enhancement as a swift action at 4th (+5 by 20th) '
                 'that can become bane or another special ability, and prepares inquisitor spells from Intelligence with a warpriest\'s '
                 'slots. Blessed script tattoos a spell as a daily spell-like ability, and word of god at 20th kills on a failed save.',
           online='1st (holy book and sacred word); strong at 4th (enhancement), 5th (blessed script) and 8th (a second tattoo).',
           round='Round 1: sacred word on the book (a swift action; rounds a day equal to your level) and close in, or cast a tattooed buff as '
                 'a spell-like ability. Round 2+: full attack with book and shield; War domain battle rage adds damage on the round it matters.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 16, Wis 10, Cha 8. Increases to Str and Int.'),
                  ('Domain', '[[War]]: battle rage adds half your level to melee damage for a round. Domain uses count from Intelligence.'),
                  ('Archetype', '[[Living Grimoire]]: no monster lore, cunning initiative, judgments, bane, greater bane or true judgment; '
                                'keeps solo tactics, teamwork feats, stalwart and exploit weakness.'),
                  ('Weapon', 'The holy book (a cold iron light mace for damage, with +1 to hit) and a heavy steel shield.'),
                  ('Feats', '[[Improved Initiative]], [[Combat Reflexes]], [[Power Attack]], [[Shield Focus]], [[Weapon Focus]], '
                            '[[Extend Spell]], [[Improved Critical]], [[Iron Will]], [[Critical Focus]], [[Improved Iron Will]], '
                            '[[Toughness]]. Teamwork: [[Paired Opportunists]], [[Outflank]], [[Shake It Off]], '
                            '[[Seize the Moment]], [[Back to Back]], [[Coordinated Defense]].'),
                  ('Spells', 'Prepared from the book: [[Divine Favor]], [[Shield of Faith]], [[Weapon of Awe]], [[Heroism]], '
                             '[[Freedom of Movement]], [[Divine Power]], [[Righteous Might]], [[True Seeing]]. Tattoos: Weapon of Awe (5th), '
                             'Heroism (8th), Freedom of Movement (12th), Righteous Might (16th).')],
           levels=[(1, 'Improved Initiative, Combat Reflexes (human); holy book, sacred word, War domain'), (2, 'detect alignment, track'),
                   (3, 'Power Attack; teamwork: Paired Opportunists; solo tactics'), (4, 'sacred word +1; Shield of Faith'),
                   (5, 'Shield Focus; blessed script: Weapon of Awe'), (6, 'teamwork: Outflank'), (7, 'Weapon Focus (holy book); Heroism'),
                   (8, 'blessed script: Heroism; sacred word +2'), (9, 'Extend Spell; teamwork: Shake It Off'),
                   (10, 'Freedom of Movement, Divine Power'), (11, 'Improved Critical (holy book); stalwart'),
                   (12, 'teamwork: Seize the Moment; blessed script: Freedom of Movement; sacred word +3'), (13, 'Iron Will; Righteous Might'),
                   (14, 'exploit weakness'), (15, 'Critical Focus; teamwork: Back to Back'),
                   (16, 'blessed script: Righteous Might; sacred word +4; True Seeing'), (17, 'Improved Iron Will'),
                   (18, 'teamwork: Coordinated Defense'), (19, 'Toughness'), (20, 'word of god; sacred word +5')],
           items=[('Enchant the holy book +1, then +2', 'stacks with sacred word to +5'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Headband of Vast Intelligence]]', 'spells, DCs and domain uses'), ('[[Cloak of Resistance]]', 'saves, Will most'),
                  ('[[Ring of Protection]]', 'AC')],
           weak=['No judgments and no bane: your accuracy comes from the book\'s +1, sacred word and spells.',
                 'Wisdom 10 leaves your Will save weak; take Iron Will and a cloak.',
                 'Slayer (17th) does nothing without judgment; you gain no class feature that level.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Shield Focus also gives +4 AC against ranged weapons. Weapon '
                'Focus and Improved Critical apply to the hammers group, if your GM counts the book as a light mace.',
           ask=[ask['eitr'], ask['grimoire'], ask['deity']], classes=R)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Twin-Mace Preacher (Preacher)', rating=3, tags=['striker', 'archetype', 'two-weapon'],
           pitch='A light mace in each hand and a word of warning. The [[Preacher]] gives up solo tactics for determination: once a day at '
                 'first, and once more each time you skip a bonus teamwork feat, reroll your own attack, add +4 AC against one hit, or make a foe '
                 'reroll an attack against an ally. Double Bane puts bane on both maces, and judgments add to every swing.',
           online='1st (Two-Weapon Fighting); strong at 5th (Double Bane), 9th (Improved Two-Weapon Fighting) and 15th (Two-Weapon Rend).',
           round='Round 1: judgment of destruction (a swift action) and close in. Round 2: bane (a swift action; Double Bane copies it to the '
                 'second mace) and full attack with both. Save determination for the hit that would drop you or an ally.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 15, Con 13, Int 10, Wis 14, Cha 10. Increases to Dex (17 at 8th, 19 at 16th).'),
                  ('Domain', '[[Destruction]]: destructive smite adds half your level to one attack\'s damage, 3 + Wis times a day.'),
                  ('Archetype', '[[Preacher]]: determination in place of solo tactics; every bonus teamwork feat becomes one more use a day.'),
                  ('Weapon', 'Two light maces (simple, light).'),
                  ('Feats', '[[Two-Weapon Fighting]], [[Improved Initiative]], [[Power Attack]], [[Double Bane]], [[Double Slice]], '
                            '[[Improved Two-Weapon Fighting]], [[Improved Critical]], [[Iron Will]], [[Two-Weapon Rend]], '
                            '[[Greater Two-Weapon Fighting]], [[Critical Focus]].'),
                  ('Spells', '[[Divine Favor]], [[Wrath]], [[Weapon of Awe]], [[Heroism]], [[Magic Weapon, Greater]], [[Divine Power]], '
                             '[[Righteous Might]].')],
           levels=[(1, 'Two-Weapon Fighting, Improved Initiative (human); judgment, Destruction domain'), (2, 'Cunning initiative'),
                   (3, 'Power Attack; determination, one more use a day in place of the bonus teamwork feat'), (4, 'judgment 2 a day; Weapon of Awe'), (5, 'Double Bane; bane'),
                   (6, 'determination one more use a day'), (7, 'Double Slice; Heroism'), (8, 'second judgment'),
                   (9, 'Improved Two-Weapon Fighting; determination one more use a day'), (10, 'judgment 4 a day; Divine Power'),
                   (11, 'Improved Critical (light mace); stalwart'), (12, 'determination one more use a day; greater bane'),
                   (13, 'Iron Will; Righteous Might'), (14, 'exploit weakness'),
                   (15, 'Two-Weapon Rend; determination one more use a day'), (16, 'third judgment'),
                   (17, 'Greater Two-Weapon Fighting; slayer'), (18, 'determination one more use a day'), (19, 'Critical Focus'),
                   (20, 'True judgment')],
           items=[('Two +1 light maces, then +2', 'attack and damage'), ('[[Belt of Physical Might]]', 'Str and Dex'),
                  ('[[Bane Baldric]]', 'greater bane at 7th'), ('[[Headband of Inspired Wisdom]]', 'spells and initiative'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['3/4 BAB and the two-weapon penalties: you miss more than a fighter, so judgment of justice matters.',
                 'Two weapons to enchant, and greater magic weapon covers only one.',
                 'No solo tactics: the teamwork feats you skip are part of the trade.'],
           eitr='Power Attack is removed (Risky Strike is free), and Improved Two-Weapon Fighting is merged into Greater Two-Weapon Fighting '
                '(Dex 15, BAB +6): you gain two feats. Two-Weapon Rend still names Improved Two-Weapon Fighting (Ask Your GM).',
           ask=[ask['eitr'], ask['deity']], classes=R)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Witch-Breaker (Hexenhammer)', rating=3, tags=['control', 'archetype', 'debuff'],
           pitch='Turn the witch\'s tools on the wicked. The [[Hexenhammer]] demoralizes with a withering gaze that lays the evil eye (-2 on AC, '
                 'attacks, saves, checks or ability checks), learns slumber or misfortune at 3rd and more hexes later, and can trade judgments '
                 'for extra hexes. Witchcraft swaps spells known for witch spells such as ill omen and bestow curse. A Wisdom of 18 sets every DC.',
           online='3rd (a hex); strong at 6th (two hexes), 9th (Accursed Hex) and 12th (agony).',
           round='Round 1: demoralize with Intimidate (a standard action) to lay the evil eye on the strongest foe. Round 2: slumber or '
                 'misfortune on it, then melee. Pride and penance: after a hex, your inquisition and domain powers stop until 1 minute of prayer, '
                 'so use withering gaze before the hex.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Half-Elf]].'),
                  ('Scores', 'Str 16, Dex 12, Con 14, Int 10, Wis 18 (16 + 2), Cha 8. Increases to Wis, then Str.'),
                  ('Inquisition', '[[Reformation Inquisition]]: Wisdom on Intimidate, so your withering gaze lands.'),
                  ('Archetype', '[[Hexenhammer]]: no monster lore, stern gaze, cunning initiative, teamwork feats or solo tactics.'),
                  ('Weapon', 'A heavy mace (simple) and a light steel shield.'),
                  ('Feats', '[[Persuasive]], [[Improved Initiative]], [[Skill Focus]] (Intimidate), [[Power Attack]], [[Weapon Focus]], '
                            '[[Accursed Hex]], [[Improved Critical]], [[Iron Will]], [[Toughness]], [[Improved Iron Will]], [[Critical Focus]].'),
                  ('Spells', '[[Command]], [[Hold Person]], [[Prayer]], [[Hold Monster]], [[True Seeing]]. Witchcraft: [[Ill Omen]], '
                             '[[Glitterdust]], [[Bestow Curse]], [[Enervation]], [[Suffocation]].')],
           levels=[(1, 'Persuasive, Improved Initiative (human); judgment, withering gaze, Reformation Inquisition; Command'),
                   (2, 'cunning mind; track'), (3, 'Skill Focus (Intimidate); slumber (hex), dark trade'), (4, 'judgment 2 a day; Hold Person'),
                   (5, 'Power Attack; bane; witchcraft: Ill Omen'), (6, 'misfortune (hex)'), (7, 'Weapon Focus (heavy mace); Prayer'),
                   (8, 'second judgment; witchcraft: Glitterdust'), (9, 'Accursed Hex; one more use of a hex (hex)'),
                   (10, 'judgment 4 a day; Hold Monster'), (11, 'Improved Critical (heavy mace); stalwart; witchcraft: Bestow Curse'),
                   (12, 'agony (hex); greater bane'), (13, 'Iron Will; True Seeing'), (14, 'exploit weakness; witchcraft: Enervation'),
                   (15, 'Toughness; nightmares (hex)'), (16, 'third judgment'),
                   (17, 'Improved Iron Will; slayer; witchcraft: Suffocation'), (18, 'one more use of a hex (hex)'), (19, 'Critical Focus'),
                   (20, 'True judgment')],
           items=[('+1 heavy mace, then +2', 'attack and damage'), ('[[Headband of Inspired Wisdom]]', 'hex DCs, spells and Intimidate'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Ring of Protection]]', 'AC')],
           weak=['Each hex works once a day per use, and most can\'t target the same creature again for a day.',
                 'Pride and penance switches off your inquisition after a hex; dark trade switches it off until you next regain spells.',
                 'The evil eye from withering gaze is a 1st-level witch\'s: -2, never -4, for 3 + Int rounds.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat. Weapon Focus and Improved Critical apply to the hammers '
                'group. Hexes and witchcraft are unchanged.',
           ask=[ask['eitr'], ask['hexenhammer'], ask['inquisition']], waived=['Accursed Hex'], classes=R)
