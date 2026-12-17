"""Druid tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Druid BAB by level: 1st +0, 3rd +2, 5th +3, 7th +5, 8th +6, 11th +8, 12th +9, 14th +10, 15th +11, 19th +14. Feats come at odd levels (a human
adds one at 1st). New spell levels at odd levels (2nd-level spells at 3rd ... 9th at 17th). Wild shape at 4th; beast shape II at 6th,
beast shape III and plant shape I at 8th, elemental body III and plant shape II at 10th, elemental body IV and plant shape III at 12th.
Archetype facts are from each archetype's text in Reference files/classes/druid-archetypes.md.
"""

DR = [['Druid', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Twelve ways to play a druid, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, nature bond, archetype, feats, spells and items, then a level table. Use it with the rated '
        'chapters: every name links to its rating. Paths assume official rules; the sample builds keep the 20-point buy of their source. The teal EitR line says '
        'what changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Field Controller', rating=5, tags=['caster', 'control', 'default'],
           pitch='Shape the battlefield with walls, storms and difficult terrain, fill the gaps with summons, and let a tiger finish what gets '
                 'through. The first sample build.',
           online='1st ([[Entangle]] and Augment Summoning); strong at 5th ([[Sleet Storm]], [[Spike Growth]]) and 9th ([[Wall of Thorns]], Quicken Spell).',
           round='Round 1: an area control spell on the enemy group ([[Entangle]], [[Spike Growth]], [[Sleet Storm]]). Round 2: drop a prepared '
                 'spell you don\'t need into a summon nature\'s ally: Augment and Superior Summoning make it one more, stronger creature. The '
                 'tiger pounces anything that gets out.',
           build=[('Race', '[[Human]] (two feats at 1st).'),
                  ('Scores', 'Str 12, Dex 14, Con 14, Int 8, Wis 20 (18 + 2), Cha 8. Every ability increase to Wis.'),
                  ('Nature bond', 'A [[Cat, Big (Lion, Tiger)|big cat]] companion.'),
                  ('Archetype', 'None, or [[Menhir Savant]] (+1 caster level on demand) if you don\'t need wild empathy.'),
                  ('Feats', 'The controller column of the feat plans: [[Spell Focus]] (conjuration), [[Augment Summoning]], [[Improved Initiative]], '
                            '[[Natural Spell]], [[Superior Summoning]], [[Quicken Spell]], [[Extend Spell]], [[Persistent Spell]].'),
                  ('Spells', '[[Entangle]], [[Spike Growth]], [[Sleet Storm]], [[Wall of Thorns]], [[Baleful Polymorph]], [[Wall of Stone]], '
                             '[[Fire Storm]], [[Whirlwind]], [[Shapechange]].')],
           levels=[(1, 'Spell Focus (conjuration), Augment Summoning; big cat'), (3, 'Improved Initiative'),
                   (5, 'Natural Spell; sleet storm, spike growth'), (7, 'Superior Summoning; 4th-level spells'), (9, 'Quicken Spell; wall of thorns, baleful polymorph'),
                   (11, 'Extend Spell; wall of stone'), (13, 'Spell Penetration; fire storm'), (15, 'Greater Spell Penetration'),
                   (17, 'Persistent Spell; shapechange'), (19, 'Selective Spell')],
           items=[('[[Headband of Inspired Wisdom]]', 'DCs and bonus spells'), ('[[Pearl of Power]]', 'more control spells'),
                  ('[[Rod of Metamagic, Extend|Extend rod]]', 'long buffs'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Spell resistance and creatures that fly over the terrain you made.', 'Low hit points and AC: stay behind the tiger.'],
           classes=DR)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Pouncing Brawler', rating=5, tags=['melee', 'wild shape'],
           pitch='Fight as a Large or Huge predator: charge, pounce, grab and rake, and cast your buffs in animal form. The second sample build.',
           online='6th (a Large tiger with pounce); strong at 8th (Huge [[Allosaurus]], rake) and 9th ([[Powerful Shape]]).',
           round='Before the fight: [[Barkskin]] and wild shape. Round 1: charge and pounce for a full attack (bite, two claws, then rake when you '
                 'grab). Round 2+: full attack, or grapple a caster. Between fights, cast buffs in animal form with Natural Spell.',
           build=[('Race', '[[Half-Orc]] (+2 Wis), or a human.'),
                  ('Scores', 'Str 16, Dex 12, Con 14, Int 10, Wis 18 (16 + 2), Cha 8. Wis at 4th (Wis 19 for Mutated Shape), then Str.'),
                  ('Nature bond', 'The [[Plains Domain]] (or any domain): no companion competing for the front line.'),
                  ('Feats', 'The brawler column: [[Improved Initiative]], [[Power Attack]], [[Natural Spell]], [[Planar Wild Shape]], '
                            '[[Powerful Shape]], [[Mutated Shape]], [[Lunge]], [[Quicken Spell]].'),
                  ('Forms', '[[Dire Tiger (Smilodon)]] at 6th, [[Allosaurus]] at 8th, [[Huge Earth Elemental]] against crits from 12th.')],
           levels=[(1, 'Improved Initiative'), (3, 'Power Attack'), (4, 'Wild shape (Medium animals)'), (5, 'Natural Spell'),
                   (6, 'Large animals: pounce and grab'), (7, 'Planar Wild Shape (celestial or fiendish forms)'), (8, 'Huge animals: rake'),
                   (9, 'Powerful Shape'), (11, 'Mutated Shape: one more natural attack'), (13, 'Lunge'), (15, 'Quicken Spell'),
                   (17, 'Combat Reflexes'), (19, 'Improved Natural Attack (bite)')],
           items=[('[[Wild]] hide armor', 'keeps your AC in form'), ('[[Amulet of Mighty Fists]]', 'every natural attack'),
                  ('[[Belt of Physical Might]]', 'Str and Con'), ('[[Druid\'s Vestment]]', 'one more form a day')],
           weak=['Only one form a day at 4th and 5th; carry a weapon for the rest.', 'Full attacks need you to start next to the foe; '
                 'pounce needs a clear charge lane.', f'Feats that need a natural attack work only in forms that have it (Ask Your GM #{ask["natural"]}).'],
           eitr='Take Powerful Maneuvers at 3rd instead of Power Attack: Risky Strike is free, and big forms bull rush and overrun without provoking. '
                'Natural attacks are always finesse.',
           ask=[ask['natural']], classes=DR)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Summoner', rating=4, tags=['caster', 'summons'],
           pitch='Every spare slot becomes a summon nature\'s ally. Augmented, extra creatures flank, grapple and soak hits while you cast.',
           online='1st (Augment Summoning); strong at 7th (Superior Summoning, summon nature\'s ally IV).',
           round='Round 1: start a summon (it takes a round). Round 2: the creatures act on your turn; cast control or buffs. A druid converts '
                 'any prepared spell into a summon of the same level, so you never run out.',
           build=[('Race', '[[Human]], or a [[Half-Orc]] for [[Ferocious Summons]].'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 20 (18 + 2), Cha 7.'),
                  ('Nature bond', 'A companion, or a domain with good summoning spells.'),
                  ('Archetype', '[[Menhir Savant]]: place magic raises your caster level for a round.'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Augment Summoning]], [[Superior Summoning]], [[Natural Spell]], [[Moonlight Summons]] or '
                            '[[Sunlight Summons]] (silver or magic natural weapons), [[Versatile Summon Nature\'s Ally]], [[Summon Guardian Spirit]], '
                            '[[Extend Spell]].')],
           levels=[(1, 'Spell Focus (conjuration), Augment Summoning (human)'), (3, 'Superior Summoning'), (5, 'Natural Spell; summon nature\'s ally III'),
                   (7, 'Moonlight Summons'), (9, 'Versatile Summon Nature\'s Ally'), (11, 'Extend Spell'), (13, 'Quicken Spell'),
                   (17, 'Summon nature\'s ally IX')],
           items=[('[[Headband of Inspired Wisdom]]', 'more slots to convert'), ('[[Pearl of Power]]', 'more slots'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['A summon takes a full round, and you can lose it if hit while casting.', 'Many creatures slow down play: know their stat blocks.'],
           classes=DR)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Beast Master', rating=4, tags=['companion', 'support'],
           pitch='Your companion is the fighter. You buff it, share spells with it, give it an aspect, and keep it alive.',
           online='1st (a big cat or deinonychus); strong at 7th, when a big cat becomes Large with grab, pounce and rake.',
           round='Before the fight: [[Barkskin]] and [[Greater Magic Fang|greater magic fang]] on the companion '
                 f'(Ask Your GM #{ask["gmf"]}). Round 1: the companion charges; you control or summon. Later: [[Improved Share Spells]] puts your self '
                 'buffs on it too.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 20 (18 + 2), Cha 7.'),
                  ('Companion', '[[Cat, Big (Lion, Tiger)|big cat]] or [[Dinosaur (Deinonychus)]]; a companion archetype such as [[Bodyguard]] '
                                'to protect you.'),
                  ('Feats', 'The companion master column: [[Improved Initiative]], [[Totem Beast]], [[Natural Spell]], [[Extend Spell]], '
                            '[[Quicken Spell]], [[Improved Share Spells]].'),
                  ('Companion feats', 'Power Attack, Improved Natural Attack, Iron Will and armor proficiency for barding; see Feats your '
                                      'companion takes.')],
           levels=[(1, 'Improved Initiative; companion'), (3, 'Totem Beast'), (5, 'Natural Spell'),
                   (7, 'Extend Spell; the big cat becomes Large'), (9, 'Quicken Spell'), (11, 'Improved Share Spells'), (13, 'Persistent Spell')],
           items=[('Barding and an amulet for the companion', f'Ask Your GM #{ask["slots"]}'), ('[[Headband of Inspired Wisdom]]', 'DCs'),
                  ('[[Rod of Metamagic, Extend|Extend rod]]', 'buffs last all day')],
           weak=['A dead companion takes a day to replace.', 'You buff more than you cast offensively.'],
           eitr='The companion uses the shorter EitR feat list (Powerful Maneuvers instead of Power Attack). Risky Strike is free.',
           ask=[ask['gmf'], ask['slots']], classes=DR)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Goliath', rating=5, tags=['melee', 'wild shape'],
           pitch='Grow into a giant. Large giant forms at 6th, giant form I at 12th and Huge giants at 14th, plus enlarge person cast from any slot.',
           online='6th (Large giant form, +4 Str); strong at 12th (giant form I) and 14th (Huge giants).',
           round='Before the fight: wild shape into a giant (or cast [[Enlarge Person]] from any prepared slot at low levels). Round 1+: '
                 'full attack. Animal forms are limited to dinosaurs and megafauna.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 16, Dex 12, Con 14, Int 10, Wis 18 (16 + 2), Cha 8.'),
                  ('Archetype', '[[Goliath Druid]]. A domain must be Animal, Destruction or Strength, or the Ferocity, Growth or Rage subdomain.'),
                  ('Nature bond', '[[Growth Subdomain]] (more enlarging) or a dinosaur companion.'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Natural Spell]], [[Powerful Shape]], [[Combat Reflexes]], [[Lunge]], '
                            '[[Vital Strike]].')],
           levels=[(1, 'Improved Initiative; enlarge person on yourself'), (3, 'Power Attack'), (4, 'Wild shape: dinosaurs and megafauna only'),
                   (5, 'Natural Spell'), (6, 'Large giant form (as alter self, +4 Str)'), (9, 'Powerful Shape'), (12, 'Giant form I'),
                   (14, 'Huge giants (giant form II)')],
           items=[('[[Belt of Physical Might]]', 'Str and Con'), ('[[Wild]] armor', 'AC in form'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No elemental or plant forms.', f'Whether your weapon and armor work in giant form, and at what size, is a table call (Ask Your GM '
                 f'#{ask["giant"]}).'],
           eitr='Power Attack is removed (Risky Strike is free); take Powerful Maneuvers for bull rush and overrun.',
           ask=[ask['giant']], classes=DR)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Saurian', rating=5, tags=['melee', 'wild shape', 'summons'],
           pitch='Dinosaur forms at druid level +2: a Huge allosaurus at 6th. Claws and a bite on your own body from 2nd, and dinosaur summons as a '
                 'standard action.',
           online='2nd (totem transformation); very strong at 6th (wild shape as an 8th-level druid in dinosaur forms).',
           round='Low levels: totem transformation (bite, claws, rake and +2 grapple) and cast normally. From 6th: wild shape into an '
                 '[[Allosaurus]] or [[Deinonychus]] and pounce. From 5th, summon dinosaurs as a standard action; they get temporary hit points.',
           build=[('Race', '[[Half-Orc]] or [[Human]].'),
                  ('Scores', 'Str 16, Dex 12, Con 14, Int 10, Wis 18 (16 + 2), Cha 8. Wis at 4th (Wis 19 for Mutated Shape), then Str.'),
                  ('Archetype', '[[Saurian Shaman]]. A companion must be a dinosaur; a domain must be Animal, Destruction, Strength or War.'),
                  ('Nature bond', '[[Dinosaur (Deinonychus)]] or [[Dinosaur (Velociraptor)]] companion.'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Natural Spell]], [[Powerful Shape]], [[Mutated Shape]]; bonus feats '
                            'at 9th, 13th and 17th from its list (Power Attack, Vital Strike, Nimble Moves, Improved Overrun, Skill Focus '
                            '[Intimidate]).')],
           levels=[(1, 'Improved Initiative; dinosaur companion'), (2, 'Totem transformation'), (3, 'Power Attack'), (5, 'Natural Spell; totemic summons'),
                   (6, 'Wild shape: dinosaurs as an 8th-level druid (Huge)'), (9, 'Powerful Shape; bonus feat: Vital Strike'),
                   (11, 'Mutated Shape'), (13, 'Bonus feat')],
           items=[('[[Amulet of Mighty Fists]]', 'natural attacks'), ('[[Wild]] hide armor', 'AC in form'), ('[[Belt of Physical Might]]', 'Str and Con')],
           weak=['No wild shape until 6th, and non-dinosaur forms work at druid level -2.', 'Two dinosaurs (you and the companion) crowd small rooms.'],
           eitr='Its bonus-feat list names Power Attack and Improved Overrun, which EitR removes: agree the replacements with your GM.',
           ask=[ask['eitr']], classes=DR)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Elemental', rating=3, tags=['melee', 'wild shape'],
           pitch='A brawler who becomes an earth elemental from 10th: immune to critical hits and sneak attack, gliding through stone. Air forms fly.',
           online='10th (Large earth elemental); best at 12th (Huge, DR 5/—).',
           round='Animal forms until 10th, like the Pouncing Brawler. From 10th: earth elemental against rogues and crit fishers, air elemental to fly '
                 'over the fight; earth glide to ambush from the floor.',
           build=[('Race', '[[Half-Orc]] or [[Human]].'),
                  ('Scores', 'Str 16, Dex 12, Con 14, Int 10, Wis 18 (16 + 2), Cha 8. Wis at 4th (Wis 19 for Energized Wild Shape), then Str.'),
                  ('Nature bond', 'The [[Earth]] domain, or a companion.'),
                  ('Feats', '[[Improved Initiative]], [[Power Attack]], [[Natural Spell]], [[Energized Wild Shape]], [[Powerful Shape]], '
                            '[[Vital Strike]].'),
                  ('Forms', '[[Large Earth Elemental]] at 10th, [[Huge Earth Elemental]] and [[Huge Air Elemental]] at 12th.')],
           levels=[(1, 'Improved Initiative'), (3, 'Power Attack'), (5, 'Natural Spell'), (6, 'Large animals'), (9, 'Energized Wild Shape'),
                   (10, 'Large elementals'), (11, 'Powerful Shape'), (12, 'Huge elementals'), (13, 'Vital Strike')],
           items=[('[[Wild]] armor', 'AC in form'), ('[[Amulet of Mighty Fists]]', 'slams'), ('[[Druid\'s Vestment]]', 'one more form')],
           weak=['Elementals have fewer attacks than a pouncing animal: less damage.', 'Nothing special before 10th.'],
           eitr='Power Attack is removed (Risky Strike is free).', classes=DR)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Treesinger', rating=3, tags=['wild shape', 'companion'],
           pitch='A plant druid: plant forms at full druid level, a plant companion or plant domain, and command over growing things.',
           online='8th (full plant shape I abilities); strong at 12th (Huge [[Treant]] and [[Giant Flytrap]]).',
           round='Low levels: cast and let the plant companion fight. From 10th: a [[Shambling Mound]] grabs and constricts; from 12th a [[Treant]] '
                 'tramples or a [[Giant Flytrap]] bites four times.',
           build=[('Race', 'Elf or vine leshy (the archetype\'s requirement).'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 18, Cha 7, before racial adjustments.'),
                  ('Archetype', '[[Treesinger]]: no animal or elemental forms.'),
                  ('Nature bond', 'A plant companion, or the [[Plant]] domain or [[Growth Subdomain]].'),
                  ('Feats', '[[Natural Spell]], [[Improved Initiative]], [[Powerful Shape]], [[Augment Summoning]] (via Spell Focus), '
                            '[[Summon Plant Ally]].'),
                  ('Spells', '[[Entangle]], [[Command Plants]], [[Wall of Thorns]], [[Liveoak]], [[Changestaff]].')],
           levels=[(1, 'Plant companion or Plant domain'), (4, 'Small or Medium plant forms'), (5, 'Natural Spell'), (8, 'Full plant shape I'),
                   (10, 'Large plants'), (12, 'Huge plants: treant, flytrap')],
           items=[('[[Wild]] armor', 'AC in form'), ('[[Headband of Inspired Wisdom]]', 'DCs'), ('[[Staff of the Woodlands]]', 'plant spells')],
           weak=['Plant forms before 8th lack constrict and poison.', 'Race-locked.'],
           classes=DR)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Sky Sniper', rating=4, tags=['caster', 'ranged', 'scout'],
           pitch='Fly high, stay unseen and rain lightning. Fly from 5th, flying forms at druid level +1, and a permanent fly speed at 13th.',
           online='5th (Skymaster: fly for a minute per level a day); strong at 6th (flying wild shapes) and 13th (fly speed).',
           round='Before the fight: an [[Owl]] or [[Eagle]] form, high above. Round 1: [[Call Lightning]] (a bolt each round as a standard action, '
                 'for minutes). Later: [[Flame Strike]], [[Call Lightning Storm]], [[Sunbeam]]. Natural Spell lets you cast in bird form; '
                 '[[Reach Spell]] pushes touch and close spells out.',
           build=[('Race', '[[Human]] (a bonus feat at 1st).'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 12, Wis 20 (18 + 2), Cha 8.'),
                  ('Archetype', '[[Sky Druid]]: a flying companion or the Air, Animal, Liberation or Weather domain; no falling damage from 2nd.'),
                  ('Nature bond', 'The [[Weather]] or [[Air]] domain, or a flying companion such as a [[Roc]] or [[Owl, Giant]].'),
                  ('Feats', '[[Natural Spell]], [[Improved Initiative]], [[Reach Spell]], [[Extend Spell]], [[Quicken Spell]], [[Spell Penetration]].')],
           levels=[(1, 'Improved Initiative; Weather domain'), (2, 'Sky\'s embrace: no falling damage'), (3, 'Reach Spell'),
                   (5, 'Natural Spell; skymaster (fly); call lightning'), (6, 'Wild shape, flying forms as a 7th-level druid'),
                   (7, 'Extend Spell; flame strike'), (9, 'Quicken Spell; call lightning storm'), (13, 'Fly speed (good)'), (13, 'Sunbeam')],
           items=[('[[Headband of Inspired Wisdom]]', 'DCs'), ('[[Cloak of Resistance]]', 'saves'), ('[[Pearl of Power]]', 'more lightning')],
           weak=['Indoors and in dungeons, you lose the sky.', 'No wild shape until 6th; small bird forms have few hit points.'],
           classes=DR)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Storm Druid', rating=4, tags=['caster', 'control', 'blaster'],
           pitch='Give up the companion for weather: cast any domain spell spontaneously, see through your own fog, and take a second domain at 9th.',
           online='1st (spontaneous domain casting); strong at 9th (a second domain) and 13th (immune to wind and deafness).',
           round='Round 1: [[Obscuring Mist]], [[Sleet Storm]] or [[Wind Wall]]: you see 10 ft. or more through it, foes don\'t. Round 2+: '
                 '[[Call Lightning]] bolts, or a domain spell converted from any prepared slot.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 12, Wis 20 (18 + 2), Cha 8.'),
                  ('Archetype', '[[Storm Druid]]: no companion; the Air or Weather domain, or the Cloud, Storm or Wind subdomain.'),
                  ('Nature bond', '[[Weather]], then [[Air]] or a subdomain at 9th.'),
                  ('Feats', '[[Improved Initiative]], [[Natural Spell]], [[Reach Spell]], [[Extend Spell]], [[Quicken Spell]], [[Selective Spell]].'),
                  ('Spells', '[[Call Lightning]], [[Sleet Storm]], [[Control Winds]], [[Whirlwind]], [[Storm of Vengeance]].')],
           levels=[(1, 'Weather domain; spontaneous domain spells'), (3, 'Reach Spell'), (4, 'Eyes of the storm: see 10 ft. through fog'),
                   (5, 'Natural Spell; call lightning'), (9, 'Second domain; Quicken Spell'), (11, 'Selective Spell'), (13, 'Storm lord'),
                   (15, 'Whirlwind'), (17, 'Storm of vengeance')],
           items=[('[[Headband of Inspired Wisdom]]', 'DCs'), ('[[Pearl of Power]]', 'more storms'), ('[[Ring of Freedom of Movement]]', 'grapples')],
           weak=['No companion: you are alone at the back.', 'Electricity resistance is common at higher levels.'],
           classes=DR)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Restorer', rating=3, tags=['healer', 'support'],
           pitch='The party healer who still controls the field: convert any prepared spell into a cure spell, and reincarnate the fallen from 13th.',
           online='1st (spontaneous cures); strong at 13th (reincarnate without components) and 13th-level [[Heal]].',
           round='Round 1: control the field like any druid. When someone drops: convert a prepared spell into a cure spell. Out of combat, a '
                 'wand of [[Cure Light Wounds]] does the topping up.',
           build=[('Race', '[[Human]] or a race with Wis.'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 20 (18 + 2), Cha 7.'),
                  ('Archetype', '[[Restorer]]: cures instead of spontaneous summons; +2 Heal checks.'),
                  ('Nature bond', 'A companion, or a domain with healing spells.'),
                  ('Feats', '[[Improved Initiative]], [[Natural Spell]], [[Extend Spell]], [[Selective Spell]], [[Quicken Spell]].'),
                  ('Spells', '[[Cure Light Wounds]] to cure critical through spontaneous casting, [[Cure Light Wounds, Mass]] and [[Heal]].')],
           levels=[(1, 'Spontaneous cure spells'), (3, 'Extend Spell'), (5, 'Natural Spell'), (11, 'Mass cure light wounds'), (13, 'Heal; '
                   'reincarnate once a day without components')],
           items=[('Wand of [[Cure Light Wounds]]', 'cheap healing'), ('[[Headband of Inspired Wisdom]]', 'bonus spells'), ('[[Pearl of Power]]', 'more cures')],
           weak=['You lose spontaneous summons.', 'Healing in combat is usually worse than ending the fight.'],
           classes=DR)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Nature Fang', rating=3, tags=['melee', 'striker'],
           pitch='A druid slayer: studied target, slayer talents every other level and sneak attack, with druid spells and a companion to flank.',
           online='1st (studied target); strong at 4th (sneak attack, first talent) and 9th (study as a swift action).',
           round='Round 1: study a target (a move action, a swift action from 9th) and attack. With the companion flanking, add sneak attack. '
                 'Buffs like [[Barkskin]] and [[Bull\'s Strength]] before the fight.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 16, Dex 12, Con 14, Int 10, Wis 18 (16 + 2), Cha 8.'),
                  ('Archetype', '[[Nature Fang]]: no wild shape; slayer talents from 4th.'),
                  ('Nature bond', 'A [[Wolf]] or [[Cat, Big (Lion, Tiger)|big cat]] companion for flanks.'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Outflank]], [[Combat Reflexes]], [[Vital Strike]].'),
                  ('Talents', 'Ranger combat style, camouflage, bleeding attack; assassinate at 12th or later.')],
           levels=[(1, 'Studied target; Improved Initiative'), (3, 'Power Attack'), (4, 'Sneak attack +1d6; slayer talent'), (7, 'Outflank'), (9, 'Swift studied target'),
                   (12, 'Advanced talents')],
           items=[('[[Scimitar]]', 'the best druid weapon'), ('[[Belt of Physical Might]]', 'Str and Con'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['3/4 BAB and medium armor in melee.', 'Sneak attack stays at +1d6 from the archetype.'],
           eitr='Power Attack is removed (Risky Strike is free). Outflank is unchanged.', classes=DR)
