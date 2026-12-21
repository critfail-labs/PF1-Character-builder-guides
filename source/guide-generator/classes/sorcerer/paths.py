"""Sorcerer tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Every array was checked with tools/tools_pointbuy.py (25 points before racial modifiers). Bloodline spells, powers and feats were read
from each bloodline's text in builder-ref; prestige class levels from each class's table.
"""

CASTER_LEVELS = ('Spell level N arrives at sorcerer level 2N (1st at 1st); bloodline spells come at 3rd and every two levels, bloodline powers at '
                 '1st, 3rd, 9th, 15th and 20th, and bloodline feats at 7th, 13th and 19th.')


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Twelve ways to play a sorcerer, and how to build each one', key='build-paths')
    c.p('Each path gives the bloodline, race, ability scores, archetype, feats, spells known and items, then a level table from 1st to 20th. Use it '
        'with the rated chapters: every name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. '
        + CASTER_LEVELS + ' The level tables list the new spells known worth taking; fill the rest from [[ch:spells]]. The teal EitR line says what '
        'changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Arcane Metamagician', rating=5, tags=['controller', 'default'],
           pitch='The default sorcerer: control spells that skip spell resistance, cast every round, with the Arcane bloodline\'s +1 DC on metamagic '
                 'spells and metamagic adept to keep persistent and quickened spells fast. The strongest all-round sorcerer and the easiest to play well.',
           online='1st ([[Grease]]); big steps at 3rd (metamagic adept), 6th ([[Haste]], [[Slow]]), 8th ([[Black Tentacles]]) and 9th (a free spell known).',
           round='Round 1: control the biggest group ([[Glitterdust]], [[Web]], [[Slow]], [[Black Tentacles]]); use metamagic adept for a persistent '
                 'version at normal speed. Round 2+: more control, [[Haste]] for the party, or a blast on a foe already stuck. From 11th, a '
                 'quickened control spell plus a standard spell in one round.',
           build=[('Bloodline', '[[Arcane Bloodline|Arcane]]. Arcane bond: a bonded item (one free cast of any spell known a day) or a familiar.'),
                  ('Race', '[[Human]]: a bonus feat and an extra spell known every level (favored class).'),
                  ('Scores', 'Str 7, Dex 14, Con 14, Int 12, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', 'None. [[Seeker]] if MathFinder Society options are allowed (better concentration and cheaper metamagic on bloodline spells).'),
                  ('Traits', '[[Magical Lineage]] on your best control spell, [[Reactionary]].'),
                  ('Feats', 'The controller column of the feat plans: [[Spell Focus]] (conjuration), [[Improved Initiative]], [[Extend Spell]], '
                            '[[Persistent Spell]], [[Quicken Spell]], [[Dazing Spell]], [[Greater Spell Focus]]. Bloodline feats: Spell Focus, Still Spell, Iron Will.'),
                  ('Spells known', '[[Grease]], [[Mage Armor]], [[Glitterdust]], [[Web]], [[Haste]], [[Slow]], [[Black Tentacles]], [[Wall of Force]], '
                                   '[[Forcecage]], [[Maze]]. Bloodline adds [[Invisibility]], [[Dispel Magic]] and [[Dimension Door]].')],
           levels=[(1, 'Spell Focus (conjuration), Improved Initiative (human); Grease, Mage Armor'), (3, 'Extend Spell; metamagic adept 1/day'),
                   (4, 'Glitterdust, Web'), (5, 'Craft Wondrous Item'), (6, 'Haste, Slow'), (7, 'Persistent Spell; bloodline feat: Spell Focus (enchantment)'),
                   (8, 'Black Tentacles'), (9, 'Quicken Spell; new arcana (one more spell known)'), (10, 'Wall of Stone or Cone of Cold'),
                   (12, 'Disintegrate'), (14, 'Forcecage'), (15, 'School power (+2 DC conjuration)'), (16, 'Maze'), (18, 'Time Stop'),
                   (20, 'Arcane apotheosis (all metamagic at normal speed)')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs and spells'), ('[[Runestone of Power]]', 'a free cast a day'),
                  ('[[Rod of Metamagic, Extend|Lesser extend rod]]', 'long buffs'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Few hit points: stay back and use [[Mage Armor]] and [[Shield]].', 'Mindless and spell-resistant foes: lean on conjuration (no spell resistance).'],
           classes=[['Sorcerer', 20]])

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Crossblooded Blaster', rating=4, tags=['blaster'],
           pitch='Orc and red Draconic bloodlines together: +1 damage per die from each on every fire spell, so a [[Fireball]] deals 10d6+20. You give '
                 'up a spell known per level and 2 Will, and get the biggest damage numbers in the class.',
           online='1st ([[Burning Hands]]); strong at 6th ([[Fireball]]); Intensified Spell lifts the damage cap from 11th.',
           round='Round 1: an area blast on the largest group ([[Fireball]], later [[Cone of Cold]] changed to fire if you add [[Elemental Spell]]). '
                 'Round 2+: [[Scorching Ray]] or more area damage. Dazing Spell from 11th turns a blast into control.',
           build=[('Bloodline', '[[Crossblooded]]: [[Orc Bloodline|Orc]] and [[Draconic Bloodline|Draconic]] (red or gold, fire). Take claws or touch '
                                'of rage at 1st and dragon resistances at 3rd.'),
                  ('Race', '[[Half-Orc]] (+2 Cha, +1/2 fire damage per level as favored class), or [[Human]] for the extra spell known that offsets '
                           'the crossblooded cost.'),
                  ('Scores', 'Str 7, Dex 14, Con 14, Int 12, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', '[[Crossblooded]].'),
                  ('Traits', '[[Gifted Adept]] ([[Scorching Ray]]), [[Reactionary]].'),
                  ('Feats', 'The blaster column: [[Spell Focus]] (evocation), [[Point-Blank Shot]], [[Precise Shot]], [[Intensified Spell]], '
                            '[[Empower Spell]], [[Quicken Spell]], [[Selective Spell]], [[Dazing Spell]], [[Iron Will]] for the Will penalty.'),
                  ('Spells known', '[[Burning Hands]], [[Magic Missile]], [[Scorching Ray]], [[Fireball]], [[Wall of Fire]], [[Fire Snake]], '
                                   '[[Delayed Blast Fireball]], [[Meteor Swarm]]. Fill the rest with control and [[Haste]].')],
           levels=[(1, 'Spell Focus (evocation), Improved Initiative (human); Burning Hands, Magic Missile'), (3, 'Point-Blank Shot'),
                   (4, 'Scorching Ray'), (5, 'Precise Shot'), (6, 'Fireball'), (7, 'Intensified Spell; bloodline feat: Improved Initiative or Toughness'),
                   (8, 'Wall of Fire'), (9, 'Empower Spell; breath weapon or strength of the beast'), (10, 'Fire Snake'),
                   (11, 'Spell Penetration'), (13, 'Quicken Spell; bloodline feat'), (14, 'Delayed Blast Fireball'), (15, 'Selective Spell'),
                   (17, 'Dazing Spell'), (18, 'Meteor Swarm'), (19, 'Spell Perfection')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs'), ('[[Rod of Metamagic, Quicken|Lesser quicken rod]]', 'two blasts a round'),
                  ('[[Cloak of Resistance]]', 'saves, Will most of all'), ('[[Runestone of Power]]', 'an extra Fireball')],
           weak=['Fire is the most resisted energy: carry one spell of another energy type, or take [[Elemental Spell]].',
                 'One fewer spell known at each level: every pick must count.', '–2 on Will saves, on a class that fears domination.'],
           eitr='Elemental Spell costs no level: change energy type freely. Precise Shot comes before Point-Blank Shot.',
           ask=[ask['stack']], classes=[['Sorcerer', 20]])

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Fey Enchanter', rating=4, tags=['enchanter', 'controller'],
           pitch='+2 DC on every compulsion: [[Hideous Laughter]], [[Hold Person]], [[Confusion]], [[Dominate Person]] and [[Irresistible Dance]] land '
                 'when other casters\' spells fail. A kitsune adds more enchantment DC every level.',
           online='1st ([[Sleep]], [[Charm Person]]); strong at 4th ([[Hideous Laughter]]) and 8th ([[Confusion]]).',
           round='Round 1: the strongest foe gets [[Hold Person]] or [[Hideous Laughter]]; groups get [[Confusion]]. Round 2+: coup de grace with allies, '
                 'or the next foe. Keep a non-mind spell ([[Glitterdust]]) for undead, constructs and oozes.',
           build=[('Bloodline', '[[Fey Bloodline|Fey]]. Bonus spells [[Hideous Laughter]], [[Deep Slumber]], [[Mislead]] and [[Irresistible Dance]] are compulsions or nearly.'),
                  ('Race', '[[Kitsune]] (Dex and Cha; favored class +1/4 enchantment DC) or [[Human]].'),
                  ('Scores', 'Str 6, Dex 16, Con 14, Int 10, Wis 10, Cha 20 (kitsune: 8, 14, 14, 10, 10, 18 before race).'),
                  ('Archetype', 'None, or [[Nine-Tailed Heir]] (kitsune only): Magical Tail spell-likes in place of bloodline spells.'),
                  ('Traits', '[[Magical Lineage]] ([[Hold Person]]), [[Reactionary]].'),
                  ('Feats', '[[Spell Focus]] and [[Greater Spell Focus]] (enchantment), [[Improved Initiative]], [[Persistent Spell]], [[Extend Spell]], '
                            '[[Quicken Spell]] (a Fey bloodline feat), [[Spell Penetration]].'),
                  ('Spells known', '[[Sleep]], [[Charm Person]], [[Grease]], [[Hold Person]], [[Glitterdust]], [[Haste]], [[Confusion]], '
                                   '[[Dominate Person]], [[Hold Monster]], [[Mass Suggestion]], [[Power Word Stun]], [[Dominate Monster]].')],
           levels=[(1, 'Spell Focus (enchantment); Sleep, Charm Person'), (3, 'Improved Initiative; woodland stride'), (4, 'Hideous Laughter'),
                   (5, 'Persistent Spell'), (6, 'Haste'), (7, 'Greater Spell Focus (enchantment); bloodline feat: Quicken Spell; Hold Person'),
                   (8, 'Confusion'), (9, 'Extend Spell; fleeting glance (invisibility)'), (10, 'Dominate Person'), (11, 'Spell Penetration'),
                   (12, 'Mass Suggestion'), (13, 'Craft Wondrous Item; bloodline feat'), (15, 'Fey magic (reroll spell resistance checks)'),
                   (16, 'Power Word Stun'), (18, 'Dominate Monster')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs'), ('[[Rod of Metamagic, Persistent|Persistent rod]]', 'save twice'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Mindless foes ignore your best spells: keep two non-mind control spells.', 'Charm and compulsion are often blocked by protection from evil.'],
           ask=[ask['races']], classes=[['Sorcerer', 20]])

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Silver Tongue', rating=3, tags=['face', 'enchanter'],
           pitch='The Infernal bloodline\'s +2 DC on charms, high Charisma and a sorcerer\'s skills make you the party\'s voice. [[Charm Person]], '
                 '[[Suggestion]] and [[Dominate Person]] end fights before they start; [[Glitterdust]] and [[Slow]] handle the ones that start anyway.',
           online='1st ([[Charm Person]]); 6th ([[Suggestion]]); 10th ([[Dominate Person]]).',
           round='Out of combat: Diplomacy and Bluff first, [[Charm Person]] or [[Suggestion]] when talk fails. In combat: control ([[Slow]], [[Glitterdust]]), '
                 'then turn a foe with [[Dominate Person]].',
           build=[('Bloodline', '[[Infernal Bloodline|Infernal]]: Diplomacy class skill; bonus spells [[Suggestion]], [[Charm Monster]] and [[Dominate Person]].'),
                  ('Race', '[[Half-Elf]] (Skill Focus) or [[Human]].'),
                  ('Scores', 'Str 7, Dex 12, Con 14, Int 14, Wis 10, Cha 20 (18 + 2). Int 14 for Diplomacy, Bluff, Sense Motive and Knowledge.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Magical Lineage]], [[Reactionary]].'),
                  ('Feats', '[[Spell Focus]] and [[Greater Spell Focus]] (enchantment), [[Improved Initiative]], [[Extend Spell]] (an Infernal bloodline '
                            'feat), [[Persistent Spell]], [[Spell Penetration]] (an Infernal bloodline feat).'),
                  ('Spells known', '[[Charm Person]], [[Silent Image]], [[Glitterdust]], [[Hideous Laughter]], [[Slow]], [[Haste]], [[Confusion]], '
                                   '[[Dominate Person]], [[Mass Suggestion]], [[Demand]].')],
           levels=[(1, 'Spell Focus (enchantment); Charm Person, Silent Image'), (3, 'Improved Initiative'), (4, 'Glitterdust, Hideous Laughter'),
                   (5, 'Persistent Spell'), (6, 'Slow, Haste'), (7, 'Greater Spell Focus; bloodline feat: Extend Spell'), (8, 'Confusion'),
                   (9, 'Craft Wondrous Item; hellfire'), (10, 'Teleport'), (11, 'Dominate Person (bloodline)'), (12, 'Mass Suggestion'),
                   (13, 'Quicken Spell; bloodline feat: Spell Penetration'), (15, 'On dark wings'), (16, 'Demand')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs and skills'), ('[[Hat of Disguise]]', 'social cover'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Charm spells end when you threaten the target, and many foes are immune to mind-affecting effects.',
                 'Strongest in intrigue campaigns; weaker in dungeon crawls.'],
           classes=[['Sorcerer', 20]])

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Summoner', rating=4, tags=['summoner'],
           pitch='Abyssal or Celestial: every summon gains DR equal to half your level, and Augment Summoning comes as a bloodline feat. With a '
                 'sorcerer\'s deep slots you summon every fight, and at 15th the Abyssal adds an extra demon to every summon.',
           online='1st ([[Summon Monster I]]); strong at 4th (Augment Summoning) and 6th ([[Summon Monster III]]).',
           round='Round 1: summon (a full round) before the fight if you can, or control. Round 2+: control or buff while the summons fight; summon '
                 'again when they fall. Augment and Superior Summoning make each summon two strong bodies.',
           build=[('Bloodline', '[[Abyssal Bloodline|Abyssal]] (DR/good, Augment Summoning and Empower Spell on the feat list, an extra creature at 15th) '
                                'or [[Celestial Bloodline|Celestial]] (DR/evil, Extend Spell on the list).'),
                  ('Race', '[[Aasimar]] or [[Human]].'),
                  ('Scores', 'Str 7, Dex 14, Con 14, Int 12, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Arcane Temper]] or [[Focused Mind]].'),
                  ('Feats', 'The summoner column: [[Spell Focus]] (conjuration), [[Augment Summoning]], [[Superior Summoning]], [[Extend Spell]], '
                            '[[Quicken Spell]], [[Greater Spell Focus]].'),
                  ('Spells known', 'One [[Summon Monster I|summon monster]] spell at each level, plus [[Grease]], [[Glitterdust]], [[Haste]], '
                                   '[[Black Tentacles]], [[Planar Binding]].')],
           levels=[(1, 'Spell Focus (conjuration), Improved Initiative (human); Summon Monster I, Grease'), (3, 'Augment Summoning'),
                   (4, 'Summon Monster II, Glitterdust'), (5, 'Craft Wondrous Item'), (6, 'Summon Monster III, Haste'),
                   (7, 'Superior Summoning; bloodline feat: Empower Spell or Extend Spell'), (8, 'Summon Monster IV, Black Tentacles'),
                   (9, 'Extend Spell'), (10, 'Summon Monster V'), (11, 'Quicken Spell'), (12, 'Summon Monster VI, Planar Binding'),
                   (14, 'Summon Monster VII'), (15, 'Added summonings (Abyssal)'), (16, 'Summon Monster VIII'), (18, 'Summon Monster IX (Celestial adds Gate at 19th)')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs'), ('[[Runestone of Power]]', 'an extra summon'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['A summon monster spell takes a full round to cast.', 'Many summons slow play: know their stat blocks before the session.'],
           classes=[['Sorcerer', 20]])

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Grave-Touched Necromancer', rating=3, tags=['necromancer', 'controller'],
           pitch='The Undead bloodline makes humanoid undead count as humanoids for your mind-affecting spells: [[Hold Person]] stops a ghoul and '
                 '[[Dominate Person]] takes a vampire. Add fear, negative energy and [[Animate Dead]] as a bloodline spell.',
           online='1st ([[Cause Fear]], [[Chill Touch]]); 8th ([[Animate Dead]] from the bloodline at 9th or known earlier); 12th ([[Circle of Death]]).',
           round='Round 1: fear and control ([[Scare]], [[Fear]], [[Hold Person]]) on living or humanoid undead. Round 2+: [[Enervation]] on a caster, '
                 'or your animated undead fight while you control.',
           build=[('Bloodline', '[[Undead Bloodline|Undead]], or the [[Sanguine]] mutation for +1 caster level on necromancy.'),
                  ('Race', '[[Human]].'),
                  ('Scores', 'Str 7, Dex 14, Con 14, Int 12, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', 'None (or [[Wildblooded]] for Sanguine).'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]].'),
                  ('Feats', '[[Spell Focus]] (necromancy), [[Improved Initiative]], [[Undead Master]], [[Extend Spell]], [[Persistent Spell]], '
                            '[[Quicken Spell]]. Bloodline feats: Spell Focus, Still Spell, Toughness.'),
                  ('Spells known', '[[Cause Fear]], [[Ray of Enfeeblement]], [[Scare]], [[Hold Person]], [[Fear]], [[Enervation]], [[Circle of Death]], '
                                   '[[Create Undead]], [[Control Undead]].')],
           levels=[(1, 'Spell Focus (necromancy), Improved Initiative (human); Cause Fear, Ray of Enfeeblement'), (3, 'Extend Spell; death\'s gift'),
                   (4, 'Scare'), (5, 'Persistent Spell'), (6, 'Haste, Vampiric Touch (bloodline at 7th)'), (7, 'Craft Wondrous Item; bloodline feat: Toughness; Hold Person'),
                   (8, 'Fear, Enervation'), (9, 'Undead Master; Animate Dead (bloodline); grasp of the dead'), (11, 'Quicken Spell'), (12, 'Circle of Death'),
                   (14, 'Control Undead'), (15, 'Incorporeal form'), (16, 'Horrid Wilting (bloodline at 17th)')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs'), ('Onyx gems', 'for animate dead'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Animate Dead and Create Undead are evil spells: check your alignment and your table.', 'Mindless undead are still immune to mind-affecting spells.'],
           ask=[ask['undead']], classes=[['Sorcerer', 20]])

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Dragon Disciple', rating=4, tags=['melee', 'gish'],
           pitch='A sorcerer who becomes a dragon: claws and bite, +4 Str and +2 Con, natural armor, breath weapon, wings and form of the dragon, while '
                 'still casting 8th-level spells. Self-buff, then fight in melee with a caster\'s answers ready.',
           online='1st (claws); strong at 8th (Dragon Disciple 2: bite and Str) and 11th (form of the dragon at Dragon Disciple 7).',
           round='Round 1: buff ([[Haste]], [[Greater Invisibility]], or dragon form from Dragon Disciple 7); round 2+: full attack with claws '
                 'and bite, or cast if melee is the wrong answer.',
           build=[('Bloodline', '[[Draconic Bloodline|Draconic]] (any color; red or gold for fire).'),
                  ('Race', '[[Half-Orc]] or [[Human]] (+2 Str).'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 8, Cha 16.'),
                  ('Archetype', 'None. [[Eldritch Scrapper]] trades the 1st, 9th and 15th-level powers, which a Dragon Disciple needs.'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]] ([[Haste]]).'),
                  ('Feats', '[[Power Attack]] (a Draconic bloodline feat), [[Improved Initiative]], [[Arcane Strike]], [[Improved Natural Attack]], '
                            '[[Extend Spell]], [[Quicken Spell]], [[Combat Casting]].'),
                  ('Spells known', '[[Enlarge Person]], [[Shield]], [[Mage Armor]] (bloodline), [[Bull\'s Strength]], [[Haste]], [[Fly]], '
                                   '[[Greater Invisibility]], [[Stoneskin]], [[Transformation]], [[Form of the Dragon I]].')],
           levels=[(1, 'Improved Initiative; claws; Enlarge Person, Shield'), (3, 'Arcane Strike; dragon resistances'), (4, 'Bull\'s Strength'),
                   (5, 'Combat Casting; Knowledge (arcana) 5 ranks'), (6, 'Haste'), (7, 'Dragon Disciple 1; Power Attack; natural armor +1'),
                   (8, 'Dragon Disciple 2: bite, Str +2, bloodline feat'), (9, 'Dragon Disciple 3: breath weapon; Extend Spell'),
                   (10, 'Dragon Disciple 4: Str +2, natural armor'), (11, 'Dragon Disciple 5: blindsense, bloodline feat; Improved Natural Attack'),
                   (12, 'Dragon Disciple 6: Con +2'), (13, 'Dragon Disciple 7: form of the dragon; Quicken Spell'),
                   (14, 'Dragon Disciple 8: Int +2, bloodline feat'), (15, 'Dragon Disciple 9: wings'), (16, 'Dragon Disciple 10: form of the dragon II'),
                   (17, 'Sorcerer 7: bloodline spells and powers resume'), (20, 'Sorcerer 10. Caster level 17.')],
           items=[('[[Amulet of Mighty Fists]]', 'claws and bite'), ('[[Belt of Giant Strength]]', 'Str'), ('[[Headband of Alluring Charisma]]', 'DCs'),
                  ('[[Bracers of Armor]]', 'AC')],
           weak=['Three caster levels behind a pure sorcerer.', 'Claws last 3 + Cha rounds a day, and the bite comes only with them. Buffs take a round.'],
           eitr='Power Attack becomes Risky Strike, free at BAB +1: one feat freed.',
           multiclass='Sorcerer 6, Dragon Disciple 10, then sorcerer 7 to 10. Knowledge (arcana) 5 ranks and Draconic language by 6th. Caster level at 20th: 17.',
           classes=[['Sorcerer', 10], ['Dragon Disciple', 10]],
           sequence=[['Sorcerer', 6], ['Dragon Disciple', 10], ['Sorcerer', 4]])

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Abyssal Brawler', rating=3, tags=['melee'],
           pitch='Abyssal claws, +6 inherent Strength and the Eldritch Scrapper\'s martial flexibility: a single-classed sorcerer who fights in '
                 'melee with buffs and still reaches 9th-level spells.',
           online='3rd (claws and martial flexibility); 9th (Strength of the Abyss) and 13th (+4 Str).',
           round='Round 1: buff ([[Enlarge Person]], [[Haste]], [[Transformation]] later) or martial flexibility for the feat you need. Round 2+: claws '
                 'with Power Attack and Arcane Strike.',
           build=[('Bloodline', '[[Abyssal Bloodline|Abyssal]]: claws (taken at 3rd as a scrapper), Strength of the Abyss, Power Attack on the feat list.'),
                  ('Race', '[[Half-Orc]] or [[Human]] (+2 Str).'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 8, Cha 16.'),
                  ('Archetype', '[[Eldritch Scrapper]]: martial flexibility in place of the 1st, 9th and 15th-level powers; claws come at 3rd.'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]] ([[Enlarge Person]]).'),
                  ('Feats', '[[Arcane Strike]], [[Power Attack]], [[Improved Natural Attack]], [[Combat Casting]], [[Extend Spell]], [[Quicken Spell]].'),
                  ('Spells known', '[[Enlarge Person]], [[Shield]], [[Bull\'s Strength]] (bloodline), [[Haste]], [[Rage]] (bloodline), '
                                   '[[Stoneskin]] (bloodline), [[Transformation]] (bloodline).')],
           levels=[(1, 'Arcane Strike; martial flexibility; Enlarge Person, Shield'), (3, 'Power Attack; claws'), (4, 'Mirror Image'),
                   (5, 'Combat Casting'), (6, 'Haste'), (7, 'Extend Spell; bloodline feat: Great Fortitude'),
                   (9, 'Improved Natural Attack; martial flexibility: two feats'), (11, 'Quicken Spell'), (13, '+4 Str; Transformation (bloodline)'),
                   (15, 'Martial flexibility: three feats'), (17, '+6 Str')],
           items=[('[[Amulet of Mighty Fists]]', 'claws'), ('[[Belt of Giant Strength]]', 'Str'), ('[[Bracers of Armor]]', 'AC')],
           weak=['1/2 BAB: you hit less often than a martial class, so buffs matter.', 'Claws last 3 + Cha rounds a day.'],
           eitr='Power Attack becomes Risky Strike, free at BAB +1: one feat freed.',
           classes=[['Sorcerer', 20]])

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Sylvan Beastmaster', rating=4, tags=['pet', 'controller'],
           pitch='The Sylvan mutation of the Fey bloodline gives an animal companion at your level –3. The companion fights in front while you control '
                 'the field with Fey compulsions and buff your pet.',
           online='1st (companion at druid level 1); 4th and up as the companion grows; strong at 6th ([[Haste]]).',
           round='Round 1: control or [[Haste]]. Round 2+: the companion attacks; you control, buff it ([[Enlarge Person]] works only on humanoids, so '
                 'so pick buffs that work on animals, such as [[Haste]]) or blast.',
           build=[('Bloodline', '[[Sylvan]] (Fey): animal companion in place of the arcana and laughing touch; fey wings at 15th.'),
                  ('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 7, Dex 14, Con 14, Int 12, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', '[[Wildblooded]].'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]].'),
                  ('Feats', '[[Improved Initiative]], [[Spell Focus]] (enchantment), [[Extend Spell]], [[Quicken Spell]] (a Fey bloodline feat), '
                            '[[Persistent Spell]].'),
                  ('Spells known', '[[Grease]], [[Hold Person]], [[Glitterdust]], [[Haste]], [[Confusion]], [[Greater Invisibility]], plus the Fey '
                                   'bloodline spells.')],
           levels=[(1, 'Improved Initiative; animal companion; Grease'), (3, 'Spell Focus (enchantment)'), (4, 'Glitterdust'),
                   (6, 'Haste'), (7, 'Extend Spell; bloodline feat: Quicken Spell; Hold Person'), (8, 'Confusion, Greater Invisibility'),
                   (9, 'Fleeting glance'), (11, 'Persistent Spell'), (15, 'Fey wings')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs'), ('Barding and an [[Amulet of Mighty Fists]] for the companion', 'its AC and attacks')],
           weak=['The companion is three levels behind a druid\'s.', 'You lose the Fey arcana (+2 compulsion DC).'],
           classes=[['Sorcerer', 20]])

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Arcane Trickster', rating=3, tags=['skills', 'multiclass'],
           pitch='Rogue skills, sneak attack and sorcerer spells: invisible rays with sneak attack, tricky spells that need no words or gestures, and '
                 'every spell adding sneak attack against flat-footed foes at the end.',
           online='3rd (sneak attack +2d6); 8th (Arcane Trickster); 17th (surprise spells).',
           round='Round 1: [[Greater Invisibility]] or [[Vanish]]; round 2+: rays ([[Scorching Ray]]) with sneak attack on flat-footed or flanked foes, '
                 'or control. Ranged legerdemain disarms traps from 30 ft.',
           build=[('Bloodline', '[[Arcane Bloodline|Arcane]] (bonded item) or [[Shadow Bloodline|Shadow]] (Stealth).'),
                  ('Race', '[[Half-Elf]] or [[Human]].'),
                  ('Scores', 'Str 8, Dex 18, Con 12, Int 12, Wis 10, Cha 17 (8, 16, 12, 12, 10, 17 + 2 Dex).'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (ray), [[Improved Initiative]], [[Quicken Spell]].'),
                  ('Spells known', '[[Mage Hand]] (required), [[Vanish]], [[Scorching Ray]], [[Invisibility]], [[Haste]], [[Greater Invisibility]], '
                                   '[[Disintegrate]].')],
           levels=[(1, 'Rogue 1: Point-Blank Shot'), (2, 'Rogue 2'), (3, 'Rogue 3: sneak attack +2d6; Precise Shot'), (4, 'Sorcerer 1: Mage Hand'),
                   (7, 'Sorcerer 4: Scorching Ray; Improved Initiative'), (8, 'Arcane Trickster 1'), (12, 'Arcane Trickster 5: tricky spells'),
                   (17, 'Arcane Trickster 10: surprise spells'), (20, 'Sorcerer 7. Caster level 17.')],
           items=[('[[Ring of Invisibility]]', 'flat-footed foes'), ('[[Headband of Alluring Charisma]]', 'DCs'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Three levels without casting at the start.', 'Bloodline powers stop at sorcerer 7.'],
           eitr='Precise Shot needs no prerequisite: take it first.',
           multiclass='Rogue 3, sorcerer 4, Arcane Trickster 10, sorcerer 5 to 7. Nonlawful; Disable Device, Escape Artist and Knowledge (arcana) 4 ranks by 7th.',
           classes=[['Rogue', 3], ['Sorcerer', 7], ['Arcane Trickster', 10]],
           sequence=[['Rogue', 3], ['Sorcerer', 4], ['Arcane Trickster', 10], ['Sorcerer', 3]])

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Eldritch Knight', rating=3, tags=['gish', 'multiclass'],
           pitch='A fighter level, then sorcerer to 3rd-level spells, then the Eldritch Knight: full BAB from there, a weapon, and spells to 8th or 9th '
                 'level. A buff-and-strike gish.',
           online='7th (Eldritch Knight); strong at 11th with [[Haste]], [[Greater Invisibility]] and full BAB.',
           round='Round 1: [[Haste]] or a quickened buff; round 2+: full attack with a reach or two-handed weapon, or cast when melee is wrong.',
           build=[('Bloodline', '[[Abyssal Bloodline|Abyssal]] (Strength of the Abyss) or [[Draconic Bloodline|Draconic]] (natural armor and wings).'),
                  ('Race', '[[Human]] (+2 Cha).'),
                  ('Scores', 'Str 15, Dex 14, Con 14, Int 10, Wis 8, Cha 18 (16 + 2).'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]] ([[Haste]]).'),
                  ('Feats', '[[Power Attack]], [[Arcane Strike]], [[Combat Casting]], [[Weapon Focus]], [[Quicken Spell]], [[Improved Initiative]].'),
                  ('Spells known', '[[Shield]], [[Enlarge Person]], [[Mirror Image]], [[Haste]], [[Greater Invisibility]], [[Stoneskin]], '
                                   '[[Transformation]].')],
           levels=[(1, 'Fighter 1: martial weapons, armor, Power Attack and a bonus feat'), (2, 'Sorcerer 1'), (7, 'Sorcerer 6: Haste'),
                   (8, 'Eldritch Knight 1: bonus combat feat'), (12, 'Eldritch Knight 5: bonus combat feat'), (17, 'Eldritch Knight 10'),
                   (20, 'Sorcerer 9. Caster level 18.')],
           items=[('[[Bracers of Armor]]', 'AC with no spell failure'), ('[[Belt of Giant Strength]]', 'Str'), ('[[Headband of Alluring Charisma]]', 'DCs')],
           weak=['Armor adds spell failure: use bracers of armor and spells.', 'Two caster levels behind, and bloodline powers stop at sorcerer 9.'],
           eitr='Power Attack becomes Risky Strike, free at BAB +1; Martial Weapon Proficiency picks a whole weapon group.',
           multiclass='Fighter 1, sorcerer 6, Eldritch Knight 10, sorcerer 7 to 9.',
           classes=[['Fighter', 1], ['Sorcerer', 9], ['Eldritch Knight', 10]],
           sequence=[['Fighter', 1], ['Sorcerer', 6], ['Eldritch Knight', 10], ['Sorcerer', 3]])

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Empyreal Theurge', rating=3, tags=['caster', 'multiclass'],
           pitch='The Empyreal mutation makes your sorcerer spells run on Wisdom, like a cleric\'s. One high score powers both lists through the Mystic '
                 'Theurge: arcane control and divine healing and buffs in one character.',
           online='7th (Mystic Theurge); strong from 11th.',
           round='Round 1: arcane control ([[Slow]], [[Black Tentacles]]) or a divine buff ([[Prayer]]); round 2+: whichever list fits. Heal from '
                 'cleric slots between fights.',
           build=[('Bloodline', '[[Empyreal]] (Celestial): Wisdom casting; keeps heavenly fire and the Celestial spells and feats.'),
                  ('Race', '[[Human]] or [[Aasimar]] (+2 Wis).'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 10, Wis 20, Cha 10 (8, 14, 14, 10, 18, 10 + 2).'),
                  ('Archetype', '[[Wildblooded]].'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]].'),
                  ('Feats', '[[Improved Initiative]], [[Extend Spell]], [[Spell Focus]] (conjuration), [[Quicken Spell]], [[Persistent Spell]].'),
                  ('Spells known', 'Arcane: [[Grease]], [[Glitterdust]], [[Slow]], [[Black Tentacles]], [[Wall of Force]]. Divine (prepared): '
                                   '[[Bless]], [[Prayer]], [[Freedom of Movement]], [[Breath of Life]], [[Heal]].')],
           levels=[(1, 'Sorcerer 1'), (4, 'Sorcerer 4: 2nd-level arcane spells'), (5, 'Cleric 1'), (7, 'Cleric 3: 2nd-level divine spells'),
                   (8, 'Mystic Theurge 1'), (17, 'Mystic Theurge 10'), (20, 'Sorcerer 7. Arcane caster level 17, divine 13.')],
           items=[('[[Headband of Inspired Wisdom]]', 'both lists'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Both lists trail a single-class caster by two to four levels.', 'Bloodline powers stop at sorcerer 7.'],
           multiclass='Sorcerer 4, cleric 3, Mystic Theurge 10, sorcerer 5 to 7. Knowledge (arcana) and (religion) 3 ranks by 7th.',
           classes=[['Sorcerer', 7], ['Cleric', 3], ['Mystic Theurge', 10]],
           sequence=[['Sorcerer', 4], ['Cleric', 3], ['Mystic Theurge', 10], ['Sorcerer', 3]])
