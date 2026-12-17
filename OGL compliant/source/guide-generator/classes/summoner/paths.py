"""Summoner tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Summoner: 3/4 BAB (+1 at 2nd, +3 at 4th, +5 at 7th, +6 at 8th, +9 at 12th). Feats at odd levels (a human adds one at 1st). Spells: 1st level from
1st, 2nd from 4th, 3rd from 7th, 4th from 10th, 5th from 13th, 6th from 16th; spell levels on the level lines are Unchained-list levels, which the
build checks (Core paths name spells only where they are castable on both lists). Ability increases at 4th, 8th, 12th, 16th and 20th. The
eidolon's own feats use its BAB (its Hit Dice), not yours, so they are written "(free: eidolon's feat)" on the level lines and are not checked
against your BAB. Evolutions are written in lower case. Every array was checked with tools/tools_pointbuy.py (25 points before racial
modifiers).
"""

U = [['Summoner (Unchained)', 20]]
C = [['Summoner', 20]]
EF = "(free: eidolon's feat)"


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fourteen ways to play a summoner and an eidolon, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, subtype and form, feats for you and the eidolon, and spells, then a level table. '
        'Use it with the rated chapters: every name links to its rating. Paths assume 25-point buy and official rules; scores include racial '
        'modifiers. The first eleven use the Unchained summoner (the Gambit default); the last three are Core. Eidolon picks on the level lines '
        'follow "eidolon:". The teal EitR line says what changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Pouncing Demon', rating=5, tags=['eidolon striker', 'unchained', 'default'],
           pitch='The classic summoner: a demon quadruped with claws, a bite and rake that pounces from 7th and grows Large at 8th, while you buff '
                 'it from inside its reach and control the field. The strongest single eidolon on the Unchained list.',
           online='1st (claws and Power Attack on the eidolon); strong at 7th (pounce and haste); peaks at 8th to 12th (Large, an extra point, an '
                  'ability increase).',
           round='Round 1: [[Haste]] (from 7th) or a control spell while the eidolon closes. Round 2+: the eidolon pounces (claws, bite, rakes '
                 'on a grappled foe) with Power Attack; you stay in its reach for shield ally, cast control, and heal it with rejuvenate eidolon '
                 'when it drops below half.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Half-Elf]] (+1/4 evolution point a level, if allowed for Unchained).'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 10, Cha 19 (17 + 2). Increases to Cha.'),
                  ('Alignment', 'Chaotic neutral or neutral evil (the demon is chaotic evil, one step away).'),
                  ('Eidolon', '[[Demon]] [[Quadruped|quadruped]]: bite and two pairs of legs free. Evolutions: [[Claws]], [[Rake]] (4th), '
                              '[[Pounce]] (7th), [[Large]] (8th), then [[Improved Natural Armor]] and [[Ability Increase]] (Str).'),
                  ('Traits', '[[Greater Link]] and [[Reactionary]].'),
                  ('Feats', '[[Extra Evolution]], [[Improved Initiative]], [[Resilient Eidolon]], [[Extend Spell]], [[Toughness]], '
                            '[[Combat Casting]], [[Improved Share Spells]], [[Defending Eidolon]].'),
                  ('Eidolon feats', '[[Power Attack]], [[Weapon Focus]] (claw), [[Improved Natural Attack]] (bite), [[Lunge]], [[Combat Reflexes]].'),
                  ('Spells', '[[Mage Armor]], [[Grease]], [[Glitterdust]], [[Lesser Evolution Surge]], [[Haste]], [[Stinking Cloud]], '
                             '[[Greater Invisibility]], [[Black Tentacles]], [[Teleport]], [[Greater Heroism]].')],
           levels=[(1, f'Extra Evolution, Improved Initiative (human); Mage Armor, Grease; eidolon: claws, Power Attack {EF}'),
                   (2, 'Bond senses; eidolon evasion'), (3, f'Resilient Eidolon; eidolon: Weapon Focus (claw) {EF}'),
                   (4, 'Shield ally; Glitterdust; eidolon: rake; Cha +1'), (5, 'Extend Spell; Evolution Surge, Lesser; eidolon ability increase'),
                   (6, f'Maker\'s call; eidolon: Improved Natural Attack (bite) {EF}'), (7, 'Toughness; Haste, Stinking Cloud; eidolon: pounce'),
                   (8, 'Transposition; Rejuvenate Eidolon; eidolon: large, +1 point from the subtype; Cha +1'),
                   (9, f'Combat Casting; Heroism; eidolon multiattack, Lunge {EF}'), (10, 'Aspect; Greater Invisibility, Black Tentacles'),
                   (11, f'Improved Share Spells; eidolon: Combat Reflexes {EF}'), (12, 'Greater shield ally; Solid Fog; eidolon DR 5/good, ability increase; Cha +1'),
                   (13, 'Defending Eidolon; Teleport'), (14, 'Life bond'), (15, 'Quicken Spell'), (16, 'Merge forms; Greater Heroism; Cha +1'),
                   (17, 'Great Fortitude'), (18, 'Greater aspect'), (19, 'Gate; Spell Penetration'),
                   (20, 'Capstone: twin eidolon, or Grand Eidolon; Cha +1')],
           items=[('[[Amulet of Mighty Fists]]', 'on the eidolon: every natural attack'), ('[[Belt of Giant Strength]]', 'on the eidolon'),
                  ('[[Headband of Alluring Charisma]]', 'your DCs and summons'), ('[[Cloak of Resistance]]', 'your saves keep it on the field'),
                  ('[[Eidolon Anchoring Harness]]', 'one more round when it would vanish')],
           weak=['You are the off switch: stay in its reach for shield ally and keep Con up.', 'Before 7th the quadruped makes one attack after a '
                 'charge: move into position first.', 'Flying foes: [[Lesser Evolution Surge]] for flight, or fall back on summon monster.'],
           eitr='Power Attack is removed: the eidolon uses the free Risky Strike instead and takes Toughness at 1st.',
           ask=[ask['eitr'], ask['costs'], ask['fcb']], classes=U)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Azata Blade', rating=5, tags=['eidolon striker', 'reach', 'unchained'],
           pitch='A chaotic good weapon eidolon. The azata starts with martial weapon proficiency, so it swings a glaive with Power Attack from '
                 '1st, flies on its own wings at 8th, and threatens a wide area once Large. You keep it hasted and invisible.',
           online='1st (a glaive and Power Attack); strong at 8th (wings, Large); peaks at 12th (DR 5/evil, Combat Patrol).',
           round='Round 1: [[Haste]] or [[Greater Invisibility]] on the azata. Round 2+: it full-attacks with the glaive and makes attacks of '
                 'opportunity on anything that approaches; you stand behind it inside its reach. Remember weapon attacks count against the '
                 'Unchained maximum attacks.',
           build=[('Race', '[[Half-Elf]] or [[Human]].'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 10, Cha 19 (17 + 2).'),
                  ('Alignment', 'Chaotic good, neutral good or chaotic neutral.'),
                  ('Eidolon', '[[Azata]] [[Biped (Unchained)|biped]]: martial weapon training free. Evolutions: [[Improved Natural Armor]], '
                              '[[Ability Increase]] (Str), [[Magic Attacks]] is wasted on a weapon, so buy [[Large]] at 8th, then more '
                              'ability increases. Wings arrive free at 8th.'),
                  ('Traits', '[[Reactionary]] and [[Perpetual Companion]].'),
                  ('Feats', '[[Extra Evolution]], [[Improved Initiative]], [[Resilient Eidolon]], [[Extend Spell]], [[Toughness]], '
                            '[[Combat Casting]], [[Improved Share Spells]], [[Quicken Spell]], [[Great Fortitude]], [[Spell Penetration]].'),
                  ('Eidolon feats', '[[Power Attack]], [[Combat Reflexes]], [[Dodge]], [[Mobility]], [[Combat Patrol]], [[Bodyguard]], '
                                    '[[Weapon Focus]] (glaive), [[Furious Focus]].'),
                  ('Spells', '[[Mage Armor]], [[Long Arm]], [[Glitterdust]], [[Bull\'s Strength]], [[Haste]], [[Heroism]], '
                             '[[Greater Invisibility]], [[Solid Fog]], [[Overland Flight]], [[Greater Heroism]].')],
           levels=[(1, f'Extra Evolution, Improved Initiative (human); Mage Armor, Long Arm; eidolon: glaive, Power Attack {EF}'),
                   (3, f'Resilient Eidolon; eidolon: Combat Reflexes {EF}'), (4, 'Shield ally; Glitterdust; Cha +1'),
                   (5, 'Extend Spell; Bull\'s Strength'), (6, f'Maker\'s call; eidolon: Dodge {EF}'),
                   (7, 'Toughness; Haste'), (8, 'Transposition; Heroism; eidolon: large, wings from the subtype; Cha +1'),
                   (9, f'Combat Casting; eidolon: Mobility {EF}'), (10, 'Aspect; Greater Invisibility'),
                   (11, f'Improved Share Spells; eidolon: Combat Patrol {EF}'), (12, 'Greater shield ally; Solid Fog; eidolon DR 5/evil; Cha +1'),
                   (13, 'Defending Eidolon; Overland Flight'), (14, f'Life bond; eidolon: Bodyguard {EF}'), (15, 'Quicken Spell'), (16, 'Merge forms; Greater Heroism; eidolon ability increase; Cha +1'),
                   (17, f'Great Fortitude; eidolon: Weapon Focus (glaive) {EF}'), (19, f'Gate; Spell Penetration; eidolon: Furious Focus {EF}'), (20, 'Capstone: Grand Eidolon; eidolon energy form')],
           items=[('+1 glaive', 'the eidolon\'s weapon (an amulet of mighty fists does nothing for it)'), ('[[Belt of Giant Strength]]', 'eidolon'),
                  ('[[Headband of Alluring Charisma]]', 'you'), ('[[Ring of Protection]]', 'whoever is hit more')],
           weak=['Weapon attacks use up the Unchained maximum attacks: don\'t buy claws as well.', 'No natural attack evolutions: Magic Attacks '
                 'and Energy Attacks do nothing for the glaive. Buy a magic weapon.', 'Combat Patrol needs Combat Reflexes, Dodge and '
                 'Mobility first; the biped reaches Dex 13 for Dodge at 2nd.'],
           eitr='Power Attack is removed (Risky Strike is free with a two-handed glaive); the eidolon takes Weapon Focus (glaive) at 1st and '
                'Weapon Focus covers all polearms. Dodge and Mobility merge, so Combat Patrol comes a feat sooner.',
           ask=[ask['eitr']], classes=U)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Elemental Striker', rating=4, tags=['eidolon striker', 'neutral', 'unchained'],
           pitch='The neutral pouncer. An elemental quadruped buys the same claws, bite and pounce as a demon, gets an extra evolution point at '
                 '4th, and air elementals gain magical flight at 8th. Immunities make it hard to stop.',
           online='4th (extra point, rake); 7th (pounce); 8th (air: magical flight); 12th (immune to bleed, poison, stun, flanking).',
           round='As [[bp:The Pouncing Demon]]: buff, pounce, control. From 8th an air elemental pounces from the air.',
           build=[('Race', '[[Human]], [[Aasimar]] or [[Half-Elf]].'),
                  ('Scores', 'Str 7, Dex 14, Con 14, Int 12, Wis 10, Cha 20 (18 + 2).'),
                  ('Alignment', 'Any neutral or one step from neutral (N, LN, CN, NG, NE).'),
                  ('Eidolon', '[[Elemental]] (air) quadruped: immunity to electricity, paralysis and sleep. Evolutions: [[Claws]], [[Rake]], '
                              '[[Pounce]], [[Large]], [[Gore]], [[Improved Natural Armor]].'),
                  ('Traits', '[[Greater Link]] and [[Arcane Temper]].'),
                  ('Feats', '[[Extra Evolution]], [[Resilient Eidolon]], [[Extend Spell]], [[Spell Focus]] (conjuration), [[Toughness]], '
                            '[[Improved Initiative]], [[Selective Spell]], [[Greater Spell Focus]], [[Quicken Spell]].'),
                  ('Eidolon feats', '[[Power Attack]], [[Weapon Focus]] (claw), [[Improved Natural Attack]] (bite), [[Lunge]].'),
                  ('Spells', '[[Mage Armor]], [[Grease]], [[Glitterdust]], [[Haste]], [[Stinking Cloud]], [[Black Tentacles]], [[Cloudkill]], '
                             '[[Acid Fog]].')],
           levels=[(1, f'Extra Evolution, Combat Casting (human); Mage Armor, Grease; eidolon: claws, Power Attack {EF}'),
                   (3, f'Resilient Eidolon; eidolon: Weapon Focus (claw) {EF}'), (4, 'Shield ally; Glitterdust; eidolon +1 point, rake; Cha +1'),
                   (5, 'Extend Spell'), (6, f'Eidolon: Improved Natural Attack (bite) {EF}'), (7, 'Spell Focus (conjuration); Haste, Stinking Cloud; eidolon: pounce'),
                   (8, 'Eidolon: large, magical flight from the subtype; Cha +1'), (9, f'Toughness; eidolon: Lunge {EF}'),
                   (10, 'Black Tentacles'), (11, 'Selective Spell'), (12, 'Eidolon immune to bleed, poison and stun; Cha +1'),
                   (13, 'Improved Initiative; Cloudkill'), (15, 'Greater Spell Focus (conjuration)'), (16, 'Acid Fog; eidolon immune to critical hits; Cha +1'),
                   (17, 'Quicken Spell'), (19, 'Spell Penetration'),
                   (20, 'Capstone: Grand Eidolon; eidolon whirlwind')],
           items=[('[[Amulet of Mighty Fists]]', 'eidolon'), ('[[Belt of Giant Strength]]', 'eidolon'), ('[[Headband of Alluring Charisma]]', 'you')],
           weak=['Low Strength: you carry little. A [[Handy Haversack]] helps.', 'Selective Spell lets you drop clouds on the eidolon\'s fight '
                 'without hurting it.'],
           eitr='Power Attack is removed: the eidolon uses Risky Strike and takes Toughness at 1st.', ask=[ask['eitr']], classes=U)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Protean Grappler', rating=4, tags=['eidolon striker', 'grapple', 'unchained'],
           pitch='A chaotic neutral serpent that grabs everything it bites. Grab comes free at 1st, constrict at 8th, and perfect flight and '
                 'blindsense at 12th. A grappled foe can\'t reach you.',
           online='1st (free grab); 8th (constrict free); 12th (flight and blindsense).',
           round='The eidolon bites and grabs; each round it keeps the grapple it deals bite damage again with constrict. You cast [[Haste]] and '
                 '[[Glitterdust]], and never stand where a foe can reach you.',
           build=[('Race', '[[Human]] or [[Tiefling]].'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 10, Cha 19 (17 + 2).'),
                  ('Alignment', 'Chaotic neutral, chaotic good, chaotic evil or neutral.'),
                  ('Eidolon', '[[Protean]] serpentine: bite, grab (tail slap), tail and tail slap free; set grab on the bite. Evolutions: '
                              '[[Reach]] (bite), [[Improved Damage]] (bite), [[Large]] at 8th, [[Rend]] is out of reach without claws, so '
                              '[[Tentacle]] and [[Ability Increase]] instead.'),
                  ('Traits', '[[Reactionary]] and [[Greater Link]].'),
                  ('Feats', '[[Extra Evolution]], [[Improved Initiative]], [[Resilient Eidolon]], [[Extend Spell]], [[Toughness]], '
                            '[[Combat Casting]], [[Improved Share Spells]], [[Defending Eidolon]], [[Quicken Spell]], [[Great Fortitude]], [[Spell Penetration]].'),
                  ('Eidolon feats', '[[Power Attack]], [[Improved Natural Attack]] (bite), [[Toughness]], [[Iron Will]].'),
                  ('Spells', '[[Mage Armor]], [[Grease]], [[Glitterdust]], [[Haste]], [[Slow]], [[Greater Invisibility]], [[Hold Monster]].')],
           levels=[(1, f'Extra Evolution, Improved Initiative (human); Mage Armor, Grease; eidolon: grab on the bite, Power Attack {EF}'),
                   (3, f'Resilient Eidolon; eidolon: Toughness {EF}'), (4, 'Glitterdust; eidolon: reach (bite); Cha +1'), (5, 'Extend Spell'),
                   (6, f'Eidolon: Improved Natural Attack (bite) {EF}'), (7, 'Toughness; Haste, Slow'),
                   (8, 'Eidolon: constrict from the subtype, large; Cha +1'), (9, f'Combat Casting; eidolon: Iron Will {EF}'),
                   (10, 'Greater Invisibility'), (11, 'Improved Share Spells'), (12, 'Eidolon: blindsense, perfect flight, DR 5/lawful; Cha +1'),
                   (13, 'Defending Eidolon; Hold Monster'), (15, 'Quicken Spell'), (17, 'Great Fortitude'), (19, 'Spell Penetration'),
                   (20, 'Capstone: Grand Eidolon; eidolon freedom of movement')],
           items=[('[[Amulet of Mighty Fists]]', 'eidolon'), ('[[Belt of Giant Strength]]', 'eidolon: grapple checks')],
           weak=['Grab works only on foes a size smaller: go Large at 8th.', 'Foes with freedom of movement ignore it: switch to plain attacks.'],
           eitr='Improved Grapple is removed, but the grab evolution\'s +4 doesn\'t need it. Power Attack becomes Risky Strike.',
           ask=[ask['eitr']], classes=U)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Genie Giant', rating=4, tags=['eidolon striker', 'reach', 'unchained'],
           pitch='A genie eidolon with a reach weapon that grows Large twice a day from 4th, four levels before anyone else. It flies, burrows or '
                 'swims from 8th and opens plane shift at 12th.',
           online='4th (Large twice a day); 8th (flight); 12th (energy immunity, plane shift).',
           round='Round 1: the genie grows Large (a full-round action, lasting a round per Hit Die) while you cast [[Haste]] or [[Glitterdust]]. '
                 'Round 2+: a reach weapon with Power Attack and attacks of opportunity.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 10, Cha 19 (17 + 2).'),
                  ('Alignment', 'Neutral, chaotic neutral, lawful neutral, chaotic good or lawful evil.'),
                  ('Eidolon', '[[Genie]] biped: martial weapon training and one energy resistance free. Evolutions: [[Improved Natural Armor]], '
                              '[[Ability Increase]] (Str); buy [[Large]] at 8th only if you want it all day (the genie then gains a point back).'),
                  ('Traits', '[[Genie-Caller]] (Hidden Desert Satrapy) and [[Reactionary]].'),
                  ('Feats', '[[Extra Evolution]], [[Improved Initiative]], [[Resilient Eidolon]], [[Extend Spell]], [[Toughness]], '
                            '[[Combat Casting]], [[Improved Share Spells]], [[Defending Eidolon]], [[Quicken Spell]], [[Great Fortitude]], [[Spell Penetration]].'),
                  ('Eidolon feats', '[[Power Attack]], [[Combat Reflexes]], [[Weapon Focus]] (longspear), [[Lunge]].'),
                  ('Spells', '[[Mage Armor]], [[Long Arm]], [[Glitterdust]], [[Haste]], [[Heroism]], [[Greater Invisibility]], [[Teleport]].')],
           levels=[(1, f'Extra Evolution, Improved Initiative (human); Mage Armor, Long Arm; eidolon: longspear, Power Attack {EF}'),
                   (3, f'Resilient Eidolon; eidolon: Combat Reflexes {EF}'), (4, 'Shield ally; Glitterdust; eidolon grows Large twice a day; Cha +1'),
                   (5, 'Extend Spell'), (6, f'Eidolon: Weapon Focus (longspear) {EF}'), (7, 'Toughness; Haste'),
                   (8, 'Heroism; eidolon flight; Cha +1'), (9, f'Combat Casting; eidolon: Lunge {EF}'), (10, 'Greater Invisibility'),
                   (11, 'Improved Share Spells'), (12, 'Eidolon energy immunity, plane shift; Cha +1'), (13, 'Defending Eidolon; Teleport'),
                   (15, 'Quicken Spell'), (16, 'Eidolon wish-boost; Cha +1'), (17, 'Great Fortitude'), (19, 'Spell Penetration'),
                   (20, 'Capstone: Grand Eidolon')],
           items=[('+1 longspear', 'the genie\'s weapon'), ('[[Belt of Giant Strength]]', 'eidolon')],
           weak=['Growing takes a full round: do it before the fight when you can.', 'Twice a day: buy the Large evolution once fights '
                 'come often.'],
           eitr='Power Attack becomes Risky Strike; Weapon Focus covers all polearms.', ask=[ask['eitr'], ask['regional']], classes=U)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Shadow Bodyguard', rating=4, tags=['defender', 'support', 'unchained'],
           pitch='A shadow eidolon that is hard to hit (concealment from 4th, 50% in dim light) and guards you with Bodyguard and compel '
                 'hostility, while you play a full caster. Good for a summoner who wants to cast every round.',
           online='4th (concealment); 8th (DR 5/magic, extra point); 12th (deeper darkness, see in darkness).',
           round='The eidolon stands beside you and threatens. You cast control ([[Grease]], [[Glitterdust]], [[Black Tentacles]]); cast '
                 '[[Compel Hostility]] on it so foes that attack you must attack it instead. Darkness plus its see in darkness (12th) is a '
                 'fight you win.',
           build=[('Race', '[[Fetchling]] or [[Human]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 12, Wis 12, Cha 19 (17 + 2).'),
                  ('Alignment', 'Any nongood.'),
                  ('Eidolon', '[[Shadow]] biped (claws free). Evolutions: [[Improved Natural Armor]], [[Reach]], [[Ability Increase]], '
                              '[[Large]] at 8th for reach.'),
                  ('Traits', '[[Perpetual Companion]] and [[Focused Mind]].'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Improved Initiative]], [[Extend Spell]], [[Resilient Eidolon]], '
                            '[[Greater Spell Focus]], [[Selective Spell]], [[Toughness]], [[Persistent Spell]], [[Quicken Spell]], [[Spell Penetration]], [[Greater Spell Penetration]].'),
                  ('Eidolon feats', '[[Combat Reflexes]], [[Bodyguard]], [[In Harm\'s Way]], [[Toughness]].'),
                  ('Spells', '[[Grease]], [[Compel Hostility]], [[Glitterdust]], [[Create Pit]], [[Stinking Cloud]], [[Slow]], '
                             '[[Black Tentacles]], [[Solid Fog]], [[Cloudkill]], [[Acid Fog]].')],
           levels=[(1, f'Spell Focus (conjuration), Improved Initiative (human); Grease, Compel Hostility; eidolon: Combat Reflexes {EF}'),
                   (3, f'Extend Spell; eidolon: Bodyguard {EF}'), (4, 'Glitterdust; eidolon concealment; Cha +1'), (5, 'Resilient Eidolon; Create Pit'),
                   (6, f'Eidolon: In Harm\'s Way {EF}'), (7, 'Greater Spell Focus (conjuration); Stinking Cloud, Slow'),
                   (8, 'Eidolon DR 5/magic, +1 point, large; Cha +1'), (9, f'Toughness; eidolon: Toughness {EF}'), (10, 'Black Tentacles, Solid Fog'),
                   (11, 'Selective Spell'), (13, 'Persistent Spell; Cloudkill'), (15, 'Quicken Spell'), (16, 'Acid Fog; eidolon spell resistance; Cha +1'),
                   (17, 'Spell Penetration'), (19, 'Greater Spell Penetration'), (20, 'Capstone: twin eidolon')],
           items=[('[[Headband of Alluring Charisma]]', 'your DCs'), ('[[Ring of Protection]]', 'eidolon'), ('[[Cloak of Resistance]]', 'you')],
           weak=['Bright light ends the concealment.', 'Low damage: the party\'s martial characters must finish what you hold down.'],
           eitr='No change for your feats; Dodge and Mobility merge.', ask=[ask['old']], classes=U)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Soulbound Champion', rating=5, tags=['eidolon striker', 'archetype', 'unchained'],
           pitch='The soulbound summoner gives up summon monster entirely and bears an oracle curse. In return the eidolon gains 12 extra evolution '
                 'points by 19th and ignores subtype limits from 7th: an angel that flies at 8th and buys claws, a bite and rend.',
           online='3rd (first bonus point); 7th (no subtype limits); 11th (+2 points at a time); 13th (the eidolon casts your spells).',
           round='The eidolon fights as a striker with far more points than usual; you buff it and heal it through life link (which now heals it '
                 'directly, even after it dies). No summon monster backup, so keep it alive.',
           build=[('Race', '[[Aasimar]] or [[Human]].'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 10, Cha 19 (17 + 2).'),
                  ('Archetype', '[[Soulbound Summoner]]. Curse: a mild one such as clouded vision or tongues.'),
                  ('Eidolon', '[[Angel]] biped (slam). Before 7th: [[Improved Natural Armor]], [[Ability Increase]]. From 7th: [[Claws]], '
                              '[[Bite]], [[Rend]], then [[Large]] at 8th, wings free at 8th.'),
                  ('Traits', '[[Loyalty across Lifetimes]] and [[Greater Link]].'),
                  ('Feats', '[[Extra Evolution]], [[Toughness]], [[Resilient Eidolon]], [[Extend Spell]], [[Improved Initiative]], '
                            '[[Combat Casting]], [[Improved Share Spells]], [[Defending Eidolon]], [[Quicken Spell]], [[Great Fortitude]], [[Spell Penetration]].'),
                  ('Eidolon feats', '[[Power Attack]], [[Weapon Focus]] (slam), [[Improved Natural Attack]] (slam), [[Multiattack]] (free at 9th).'),
                  ('Spells', '[[Mage Armor]], [[Shield]], [[Bull\'s Strength]], [[Haste]], [[Heroism]], [[Greater Invisibility]], '
                             '[[Greater Heroism]].')],
           levels=[(1, f'Extra Evolution, Toughness (human); Mage Armor, Shield; eidolon: slam, Power Attack {EF}'),
                   (3, f'Resilient Eidolon; eidolon +1 point, Weapon Focus (slam) {EF}'), (4, 'Shield ally; Bull\'s Strength; Cha +1'),
                   (5, 'Extend Spell; eidolon +1 point'), (6, f'Eidolon: Improved Natural Attack (slam) {EF}'),
                   (7, 'Improved Initiative; Haste; eidolon +1 point, ignores subtype limits: claws, bite'),
                   (8, 'Heroism; eidolon wings, large; Cha +1'), (9, 'Combat Casting; eidolon +1 point, rend'), (10, 'Greater Invisibility'),
                   (11, 'Improved Share Spells; eidolon +2 points'), (13, 'Defending Eidolon; eidolon casts your spells with two of your slots'),
                   (15, 'Quicken Spell; eidolon +2 points'), (16, 'Greater Heroism; Cha +1'), (17, 'Great Fortitude; eidolon +2 points'),
                   (19, 'Spell Penetration; eidolon +2 points'),
                   (20, 'Capstone: Grand Eidolon')],
           items=[('[[Amulet of Mighty Fists]]', 'eidolon, from 7th'), ('[[Belt of Giant Strength]]', 'eidolon'), ('[[Cloak of Resistance]]', 'you')],
           weak=['No summon monster at all: if the eidolon dies, you are a weak caster until tomorrow (or until life link heals it above 0).',
                 'The curse is permanent. Read it with your GM first.'],
           eitr='Power Attack becomes Risky Strike.', ask=[ask['eitr']], classes=U)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Construct Caller', rating=3, tags=['eidolon striker', 'archetype', 'unchained'],
           pitch='An inevitable eidolon of any alignment, built like a construct: no Con score, bonus hit points by size, immunities that grow every '
                 'four levels, and 5 extra evolution points by 19th. A weapon or slam bruiser that shrugs off spells.',
           online='3rd (first bonus point); 8th (immune to death, disease and poison); 12th (DR 5/adamantine).',
           round='The eidolon walks into the enemy line with a two-handed weapon or slam while you haste and heroism it. Few things disable it.',
           build=[('Race', '[[Dwarf]] is poor (–2 Cha); take a [[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 10, Cha 19 (17 + 2).'),
                  ('Archetype', '[[Construct Caller]] (whether it loses all summon monster or only summon monster I needs a ruling).'),
                  ('Eidolon', '[[Inevitable]] biped (slam). Evolutions: [[Weapon Training]] (martial), [[Improved Natural Armor]], '
                              '[[Ability Increase]], [[Large]] at 8th.'),
                  ('Traits', '[[Reactionary]] and [[Greater Link]].'),
                  ('Feats', '[[Extra Evolution]], [[Improved Initiative]], [[Resilient Eidolon]], [[Extend Spell]], [[Toughness]], '
                            '[[Combat Casting]], [[Improved Share Spells]], [[Defending Eidolon]], [[Quicken Spell]], [[Great Fortitude]], [[Spell Penetration]].'),
                  ('Eidolon feats', '[[Power Attack]], [[Weapon Focus]] (greataxe), [[Furious Focus]], [[Vital Strike]].'),
                  ('Spells', '[[Mage Armor]], [[Shield]], [[Bull\'s Strength]], [[Haste]], [[Heroism]], [[Greater Invisibility]].')],
           levels=[(1, f'Extra Evolution, Improved Initiative (human); Mage Armor, Shield; eidolon: Power Attack {EF}'),
                   (3, f'Resilient Eidolon; eidolon +1 point, weapon training, Weapon Focus (greataxe) {EF}'), (4, 'Bull\'s Strength; Cha +1'),
                   (5, 'Extend Spell'), (6, f'Eidolon: Furious Focus {EF}'), (7, 'Toughness; Haste; eidolon +1 point'),
                   (8, 'Heroism; eidolon: large; Cha +1'), (9, f'Combat Casting; eidolon: Vital Strike {EF}'), (10, 'Greater Invisibility'),
                   (11, 'Improved Share Spells; eidolon +1 point'), (12, 'Eidolon DR 5/adamantine; Cha +1'), (13, 'Defending Eidolon'),
                   (15, 'Quicken Spell; eidolon +1 point'), (17, 'Great Fortitude'), (19, 'Spell Penetration; eidolon +1 point'),
                   (20, 'Capstone: Grand Eidolon')],
           items=[('+1 greataxe', 'eidolon'), ('[[Belt of Giant Strength]]', 'eidolon')],
           weak=['Inevitables can\'t buy claws or bites: the slam and a weapon are all it has.', 'No Con score means no Con-based hit points; the '
                 'construct bonus replaces them.'],
           eitr='Power Attack becomes Risky Strike; Weapon Focus covers all axes.', ask=[ask['eitr']], classes=U)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Battlefield Controller', rating=4, tags=['controller', 'caster', 'unchained'],
           pitch='The summoner as a wizard-style controller: conjuration DCs, selective clouds and pits, and an eidolon that guards you and '
                 'picks off what your spells hold. The Unchained list\'s cloud spells make this work.',
           online='1st (grease); 7th (stinking cloud, slow); 10th (black tentacles, solid fog); 16th (acid fog).',
           round='Round 1: the best control spell for the fight. Round 2+: another, or [[Haste]] for the party; the eidolon kills nauseated or '
                 'grappled foes and protects you.',
           build=[('Race', '[[Aasimar]] (Wis and Cha) or [[Human]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 12, Wis 12, Cha 19 (17 + 2).'),
                  ('Eidolon', '[[Elemental]] or [[Psychopomp]] quadruped, built as a striker but on a smaller budget (see path 1).'),
                  ('Traits', '[[Magical Lineage]] (Stinking Cloud) and [[Reactionary]].'),
                  ('Feats', 'The controller column: [[Spell Focus]] (conjuration), [[Improved Initiative]], [[Extend Spell]], [[Extra Evolution]], '
                            '[[Greater Spell Focus]], [[Spell Penetration]], [[Selective Spell]], [[Persistent Spell]], [[Quicken Spell]], [[Greater Spell Penetration]], [[Toughness]].'),
                  ('Eidolon feats', '[[Power Attack]], [[Combat Reflexes]], [[Bodyguard]].'),
                  ('Spells', '[[Grease]], [[Glue Seal]], [[Glitterdust]], [[Create Pit]], [[Stinking Cloud]], [[Slow]], [[Black Tentacles]], '
                             '[[Solid Fog]], [[Cloudkill]], [[Hold Monster]], [[Acid Fog]].')],
           levels=[(1, f'Spell Focus (conjuration), Improved Initiative (human); Grease, Glue Seal; eidolon: Power Attack {EF}'),
                   (3, f'Extend Spell; eidolon: Combat Reflexes {EF}'), (4, 'Glitterdust; Cha +1'), (5, 'Extra Evolution; Create Pit'),
                   (6, f'Eidolon: Bodyguard {EF}'), (7, 'Greater Spell Focus (conjuration); Stinking Cloud, Slow'), (8, 'Cha +1'),
                   (9, 'Spell Penetration'), (10, 'Black Tentacles, Solid Fog'), (11, 'Selective Spell'), (12, 'Cha +1'),
                   (13, 'Persistent Spell; Cloudkill, Hold Monster'), (15, 'Quicken Spell'), (16, 'Acid Fog; Cha +1'),
                   (17, 'Greater Spell Penetration'), (19, 'Toughness'), (20, 'Capstone: Deep Magics')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs'), ('[[Runestone of Power]]', 'more control spells a day'),
                  ('[[Rod of Metamagic, Extend]]', 'extended clouds without a longer casting time')],
           weak=['Few spells known: don\'t take two spells that do the same job.', 'Mind-immune and non-breathing foes ignore many clouds; keep '
                 'pits and walls.'],
           eitr='', ask=[ask['old']], classes=U)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Astral Summoner', rating=3, tags=['summoner', 'unchained'],
           pitch='A summoner who summons. The astral eidolon melds into the creatures you call from 4th, granting them evolutions and hit points, '
                 'and its text lets you use summon monster while it waits to meld. Augment Summoning and Superior Summoning make the crowd tough.',
           online='4th (meld three times a day); 12th (five times, with evasion and devotion); 20th (meld with every summon).',
           round='Ready the eidolon to meld, then summon: the strongest creature gains its evolutions and temporary hit points. Cast control '
                 'while the summons fight.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 7, Dex 14, Con 14, Int 12, Wis 10, Cha 20 (18 + 2).'),
                  ('Eidolon', '[[Astral]] biped. Its Str and Dex grow at half rate; give it the evolutions you want your summons to gain '
                              '([[Energy Attacks]], [[Magic Attacks]], [[Improved Natural Armor]]).'),
                  ('Traits', '[[Outsider Ties]] and [[Genie-Caller]].'),
                  ('Feats', 'The summoning column: [[Spell Focus]] (conjuration), [[Augment Summoning]], [[Superior Summoning]], '
                            '[[Extra Summons]], [[Evolved Summoned Monster]], [[Improved Initiative]], [[Resilient Eidolon]], [[Toughness]], [[Greater Spell Focus]].'),
                  ('Spells', '[[Grease]], [[Mage Armor]], [[Glitterdust]], [[Haste]], [[Summon Monster IV]], [[Black Tentacles]], '
                             '[[Greater Heroism]].')],
           levels=[(1, 'Spell Focus (conjuration), Augment Summoning (human); Grease, Mage Armor'), (3, 'Superior Summoning'),
                   (4, 'Glitterdust; eidolon melds into summons; Cha +1'), (5, 'Extra Summons'), (7, 'Evolved Summoned Monster; Haste'),
                   (8, 'Eidolon flight; Cha +1'), (9, 'Improved Initiative'), (10, 'Black Tentacles'),
                   (11, 'Extra Summons'), (12, 'Eidolon melds five times a day; Cha +1'), (13, 'Resilient Eidolon'), (15, 'Extra Summons'),
                   (16, 'Greater Heroism; more aspect points; Cha +1'), (17, 'Toughness'), (19, 'Greater Spell Focus (conjuration)'),
                   (20, 'Capstone; eidolon melds with every summon')],
           items=[('[[Headband of Alluring Charisma]]', 'more summons a day'), ('[[Eidolon Anchoring Harness]]', 'eidolon')],
           weak=['A weak eidolon in a straight fight.', 'Many creatures slow play (Ask Your GM).'],
           eitr='', ask=[ask['hordes'], ask['third']], classes=U)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Mounted Summoner', rating=3, tags=['rider', 'unchained'],
           pitch='A Small summoner riding a Medium eidolon into battle: the eidolon moves and full-attacks, you cast from the saddle '
                 'and stay next to it for shield ally. Eidolon Mount makes any subtype a combat-trained mount.',
           online='1st (mounted at once); 7th (pounce); 8th (Large carries a Medium friend).',
           round='The eidolon charges or pounces with you on its back; you cast [[Haste]], [[Glitterdust]] or [[Stinking Cloud]]. Mounted Combat '
                 'negates a hit on it once a round.',
           build=[('Race', '[[Gnome]] (Con and Cha, Small) or [[Halfling]].'),
                  ('Scores', 'Str 9 (11 – 2), Dex 14, Con 16 (14 + 2), Int 11, Wis 10, Cha 19 (17 + 2).'),
                  ('Eidolon', '[[Elemental]] (earth or air) or [[Agathion]] quadruped with [[Claws]], [[Rake]], [[Pounce]]; [[Mount]] for '
                              'elementals, or the [[Eidolon Mount]] feat for an agathion.'),
                  ('Traits', '[[Desperate Speed]] and [[Greater Link]].'),
                  ('Feats', '[[Eidolon Mount]], [[Mounted Combat]], [[Extra Evolution]], [[Resilient Eidolon]], [[Extend Spell]], [[Toughness]], [[Combat Casting]], [[Improved Share Spells]], [[Quicken Spell]], [[Great Fortitude]].'),
                  ('Eidolon feats', '[[Power Attack]], [[Weapon Focus]] (claw), [[Improved Natural Attack]] (bite).'),
                  ('Spells', '[[Mage Armor]], [[Grease]], [[Glitterdust]], [[Haste]], [[Stinking Cloud]], [[Greater Invisibility]].')],
           levels=[(1, f'Eidolon Mount; Mage Armor, Grease; 1 rank in Ride; eidolon: claws, Power Attack {EF}'), (3, 'Mounted Combat'),
                   (4, 'Glitterdust; eidolon: rake; Cha +1'), (5, 'Extra Evolution'), (6, f'Eidolon: Weapon Focus (claw) {EF}'),
                   (7, 'Resilient Eidolon; Haste, Stinking Cloud; eidolon: pounce'), (8, 'Cha +1'), (9, f'Extend Spell; eidolon: Improved Natural Attack (bite) {EF}'),
                   (10, 'Greater Invisibility'), (11, 'Toughness'), (13, 'Combat Casting'), (15, 'Improved Share Spells'), (17, 'Quicken Spell'),
                   (19, 'Great Fortitude'), (20, 'Capstone: Grand Eidolon')],
           items=[('Military saddle', 'stay on when hit'), ('[[Amulet of Mighty Fists]]', 'eidolon')],
           weak=['Shield ally needs you within its reach: riding it counts by position, but ask your GM.', 'Large at 8th makes it two sizes '
                 'larger than you, which is still fine for riding.'],
           eitr='Power Attack becomes Risky Strike.', ask=[ask['eitr'], ask['races']], classes=U)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Master Summoner', rating=4, tags=['summoner', 'core'],
           pitch='Core. Summon monster 5 + Cha times a day with no limit on how many summons you keep (one at a time while the eidolon is out), '
                 'Augment Summoning free at 2nd, and an eidolon at half your level. Fill the battlefield.',
           online='3rd (Superior Summoning: two or three creatures a casting); 5th (summon monster III); every odd level.',
           round='Round 1: summon (dismiss the half-level eidolon first for unlimited summons). Round 2+: summon again; you can keep several '
                 'summon monster effects running at once.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 7, Dex 14, Con 14, Int 12, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', '[[Master Summoner]].'),
                  ('Eidolon', 'A Core [[Quadruped]] at half your level with pounce: a flanker and bodyguard.'),
                  ('Traits', '[[Outsider Ties]] and [[Genie-Caller]].'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Augment Summoning]] (free at 2nd), [[Superior Summoning]], [[Extra Summons]], '
                            '[[Evolved Summoned Monster]], [[Improved Initiative]], [[Versatile Summon Monster]], [[Greater Spell Focus]], [[Spell Penetration]], [[Toughness]].'),
                  ('Spells', '[[Grease]], [[Mage Armor]], [[Glitterdust]], [[Haste]] (Core 2nd), [[Black Tentacles]] (Core 3rd).')],
           levels=[(1, 'Spell Focus (conjuration), Improved Initiative (human); Grease, Mage Armor'), (2, 'Augment Summoning (free: master summoner)'),
                   (3, 'Superior Summoning'), (4, 'Glitterdust; Cha +1'), (5, 'Extra Summons'), (7, 'Evolved Summoned Monster; Haste'),
                   (9, 'Versatile Summon Monster'), (10, 'Black Tentacles'), (11, 'Extra Summons'), (13, 'Greater Spell Focus (conjuration)'),
                   (15, 'Extra Summons'), (17, 'Spell Penetration'), (19, 'Toughness'),
                   (20, 'Capstone: Perfect Body, Flawless Mind (+8 Cha)')],
           items=[('[[Headband of Alluring Charisma]]', 'more summons'), ('Stat cards', 'for speed')],
           weak=['Slow turns: prepare stat cards (Ask Your GM).', 'A half-level eidolon is fragile.'],
           eitr='', ask=[ask['hordes'], ask['archetypes']], classes=C)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Synthesist', rating=4, tags=['melee', 'core'],
           pitch='Core. You wear the eidolon as living armor: its Str, Dex, Con, BAB, natural armor and evolutions, with its hit points as '
                 'temporary hit points over yours. One creature that fights like a pouncing monster and casts summoner spells.',
           online='1st (fused, claws and a bite); 5th (flight); 8th (Large).',
           round='Fuse before the fight (the ritual takes a minute). Cast [[Haste]] on yourself, then full-attack with the eidolon\'s claws and '
                 'bite. Heal the temporary hit points only with rejuvenate eidolon.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 7, Dex 12, Con 12, Int 14, Wis 13, Cha 18. Your physical scores barely matter while fused. A half-elf or '
                             'human puts +2 into Cha (20).'),
                  ('Archetype', '[[Synthesist]].'),
                  ('Eidolon', 'A Core [[Biped]]: claws, then [[Bite]], [[Ability Increase]] (Str), [[Improved Natural Armor]], [[Flight]] '
                              '(5th), [[Large]] (8th).'),
                  ('Traits', '[[Reactionary]] and [[Arcane Temper]].'),
                  ('Feats', '[[Extra Evolution]], [[Toughness]], [[Power Attack]] (with the eidolon\'s Str and BAB), [[Combat Casting]], '
                            '[[Weapon Focus]] (claw), [[Lunge]], [[Improved Initiative]], [[Great Fortitude]], [[Lightning Reflexes]].'),
                  ('Spells', '[[Mage Armor]] is useless while fused; take [[Shield]], [[Lesser Rejuvenate Eidolon]], [[Haste]], '
                             '[[Rejuvenate Eidolon]], [[Greater Invisibility]].')],
           levels=[(1, 'Extra Evolution, Toughness (human); Shield, Rejuvenate Eidolon, Lesser'),
                   (3, 'Power Attack (archetype: eidolon\'s Str and BAB while fused)'), (5, 'Weapon Focus (claw); eidolon flight'),
                   (7, 'Combat Casting; Haste, Rejuvenate Eidolon'), (8, 'Eidolon large'), (9, 'Lunge'), (10, 'Greater Invisibility'),
                   (11, 'Extra Evolution'), (13, 'Improved Initiative'), (15, 'Extra Evolution'), (16, 'Split forms'), (17, 'Great Fortitude'),
                   (19, 'Lightning Reflexes'), (20, 'Capstone: twin eidolon')],
           items=[('[[Amulet of Mighty Fists]]', 'your fused attacks'), ('Wand of [[Lesser Rejuvenate Eidolon]]', 'your only healing for the '
                  'temporary hit points')],
           weak=['Banished or dismissed: you are a 7-Str caster at once.', 'Many tables ban or limit it (Ask Your GM).'],
           eitr='Power Attack is removed; use Risky Strike and take Improved Initiative instead.', ask=[ask['synthesist'], ask['eitr']], classes=C)

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Half-Elf Wild Caller', rating=3, tags=['eidolon striker', 'core'],
           pitch='Core, Advanced Race Guide wild caller: a quarter of your level in bonus evolution points (5 at 20th) for a savage eidolon that '
                 'can\'t take magical evolutions. A Core quadruped pounces from 1st, and you summon nature\'s allies instead of monsters.',
           online='1st (pounce on the Core list); 4th (first bonus point); 8th (Large).',
           round='As [[bp:The Pouncing Demon]], a level ahead: the Core quadruped pounces from 1st.',
           build=[('Race', '[[Half-Elf]] (required).'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 10, Cha 19 (17 + 2).'),
                  ('Archetype', '[[Wild Caller (ARG)]]. The half-elf favored class bonus adds +1/4 point a level on top.'),
                  ('Eidolon', 'A Core [[Quadruped]]: [[Pounce]], [[Claws]], [[Rake]] (4th), [[Large]] (8th), [[Improved Natural Armor]]. No '
                              'energy attacks, weapon training or breath weapon.'),
                  ('Traits', '[[Greater Link]] and [[Reactionary]].'),
                  ('Feats', '[[Extra Evolution]], [[Resilient Eidolon]], [[Extend Spell]], [[Toughness]], [[Improved Initiative]], [[Combat Casting]], [[Improved Share Spells]], [[Great Fortitude]], [[Spell Penetration]].'),
                  ('Spells', '[[Mage Armor]], [[Grease]], [[Glitterdust]], [[Haste]] (Core 2nd), [[Greater Invisibility]] (Core 3rd).')],
           levels=[(1, f'Extra Evolution; Mage Armor, Grease; eidolon: pounce, Power Attack {EF}'), (3, 'Resilient Eidolon'),
                   (4, 'Glitterdust; eidolon +1 point, rake; Cha +1'), (5, 'Extend Spell'), (7, 'Toughness; Haste'),
                   (8, 'Eidolon +1 point, large; Cha +1'), (9, 'Improved Initiative'), (10, 'Greater Invisibility'), (11, 'Combat Casting'),
                   (13, 'Improved Share Spells'), (15, 'Extra Evolution'), (17, 'Great Fortitude'), (19, 'Spell Penetration'),
                   (20, 'Capstone: twin eidolon')],
           items=[('[[Amulet of Mighty Fists]]', 'eidolon'), ('[[Belt of Giant Strength]]', 'eidolon')],
           weak=['No magic evolutions: no flight by magic, no energy attacks. Buy flight with wings.', 'Summon nature\'s ally replaces summon monster.'],
           eitr='Power Attack becomes Risky Strike for the eidolon.', ask=[ask['eitr'], ask['races']], classes=C)
