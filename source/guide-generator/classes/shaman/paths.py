"""Shaman tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Every array was checked with tools/tools_pointbuy.py (25 points before racial modifiers). Spells on level lines are named only at the shaman
level that can cast them (spell level N at 2N - 1); spirit magic spells that sit lower on a spirit's list than on the shaman list are written in
lower case or left out of the level lines.
"""

CASTER_LEVELS = 'Spell level N arrives at shaman level 2N–1; hexes come at 2nd, 4th, 8th, 10th, 12th, 16th, 18th and 20th.'
HEX_ARRAY = 'Str 10, Dex 14, Con 14, Int 10, Wis 19 (17 + 2), Cha 12.'


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Thirteen ways to play a shaman, and how to build each one', key='build-paths')
    c.p('Each path gives the spirit, race, ability scores, archetype, hexes, feats, spells and items, then a level table from 1st to 20th. Every name '
        'links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. ' + CASTER_LEVELS + ' The wandering spirit '
        'line is a default: change it each morning for the day ahead. The teal EitR line says what changes if your table uses The Elephant in the '
        'Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Star-Cursed Hexer', rating=5, tags=['hexer', 'default'],
           pitch='The default shaman: misfortune, enveloping void and slumber every round, stardust to strip a foe\'s invisibility, and a full '
                 'prepared list behind them. Strong from 2nd level to 20th, and simple to play.',
           online='2nd (misfortune); 4th (slumber through Witch Hex); 8th (misfortune lasts 2 rounds, evil eye –4).',
           round='Round 1: [[Misfortune]] on the boss, then a save spell ([[Hold Person]], [[Solid Fog]]) while it rolls twice. Round 2+: '
                 '[[Slumber]] or enveloping void on a second foe, [[Evil Eye]] when nothing else is worth casting. [[Chant]] as a move action keeps '
                 'misfortune and evil eye running.',
           build=[('Spirit', '[[Heavens Spirit|Heavens]]; wandering spirit Life (healing) or Lore (insight).'),
                  ('Race', '[[Human]] (+2 Wis, a bonus feat, and an extra cleric spell a level).'),
                  ('Scores', HEX_ARRAY),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]].'),
                  ('Hexes', '[[Misfortune]], [[Witch Hex]] ([[Slumber]]), [[Enveloping Void]], [[Evil Eye]], [[Chant]], [[Fortune]], [[Lure of the '
                            'Heavens]], [[Ward]]; plus three [[Extra Hex]] picks.'),
                  ('Feats', 'The hexer column: [[Extend Spell]], [[Improved Initiative]], [[Accursed Hex]], [[Extra Hex]], [[Spell Focus]], '
                            '[[Quicken Spell]], [[Persistent Spell]], [[Greater Spell Focus]].'),
                  ('Spells', '[[Bless]], [[Sleep]], [[Hold Person]], [[Aid]], [[Fly]], [[Dispel Magic]], [[Solid Fog]], [[Baleful Polymorph]], '
                             '[[Planar Ally]], [[Heal]], [[Irresistible Dance]], [[Foresight]].')],
           levels=[(1, 'Extend Spell, Improved Initiative (human); Bless, Sleep; stardust'), (2, 'Misfortune'),
                   (3, 'Accursed Hex; Hold Person'), (4, 'Witch Hex (slumber); wandering spirit'), (5, 'Extra Hex (evil eye); Fly'),
                   (6, 'Wandering hex'), (7, 'Spell Focus (enchantment); Solid Fog'), (8, 'Enveloping Void; void adaptation'),
                   (9, 'Quicken Spell; Baleful Polymorph'), (10, 'Chant'), (11, 'Extra Hex (fortune); Planar Ally'), (12, 'Lure of the Heavens'),
                   (13, 'Persistent Spell; Heal'), (15, 'Greater Spell Focus (enchantment); Irresistible Dance'), (16, 'Ward; phantasmagoric display'),
                   (17, 'Extra Hex (heaven\'s leap); Foresight'), (18, 'Starburn'), (19, 'Spell Perfection'), (20, 'Guiding Star; manifestation')],
           items=[('[[Headband of Inspired Wisdom]]', 'hex and spell DCs'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Rod of Metamagic, Extend|Lesser extend rod]]', 'long buffs'), ('[[Pearl of Power]]', 'more control spells')],
           weak=['Hexes target Will or Fort; mindless and high-Will foes shrug them off. Keep a damage spell or summon ready.',
                 'Most hexes work once a day per target: one big foe gets one misfortune (two with Accursed Hex).'],
           ask=[ask['witchhex']], classes=[['Shaman', 20]])

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Loremaster', rating=5, tags=['caster', 'control'],
           pitch='Arcane enlightenment puts haste, slow and black tentacles on a divine list; confusion curse and the Lore spirit\'s insight do the '
                 'rest, and at 20th you cast wish once a day.',
           online='2nd (arcane enlightenment); 4th (confusion curse); 17th (time stop as spirit magic).',
           round='Round 1: a borrowed wizard spell (slow on a group, haste on the party) or [[Hold Person]]. Round 2+: confusion curse on the brute, '
                 'monstrous insight on a strange monster for +2 attack and AC, then save spells.',
           build=[('Spirit', '[[Lore Spirit|Lore]]; wandering spirit Life or Heavens.'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', 'Str 8, Dex 12, Con 14, Int 14, Wis 19 (17 + 2), Cha 12. Int 14 casts arcane spells up to 4th; raise Int with a '
                             'headband of mental prowess for higher ones.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]].'),
                  ('Hexes', '[[Arcane Enlightenment]] (haste, slow, black tentacles, then wall of force), [[Confusion Curse]], [[Misfortune]], '
                            '[[Benefit of Wisdom]], [[Witch Hex]] ([[Slumber]]), [[Evil Eye]], [[Chant]], [[Fortune]].'),
                  ('Feats', '[[Extend Spell]], [[Improved Initiative]], [[Accursed Hex]], [[Spell Focus]], [[Extra Hex]], [[Quicken Spell]], '
                            '[[Persistent Spell]], [[Greater Spell Focus]].'),
                  ('Spells', '[[Bless]], [[Hold Person]], [[Fly]], [[Dispel Magic]], [[Solid Fog]], [[Befuddled Combatant]], [[Wall of Stone]], '
                             '[[Heal]], [[Discern Location]], [[Foresight]].')],
           levels=[(1, 'Extend Spell, Improved Initiative (human); monstrous insight'), (2, 'Arcane Enlightenment'), (3, 'Accursed Hex; Hold Person'),
                   (4, 'Confusion Curse; wandering spirit'), (5, 'Spell Focus (enchantment); Fly, Dispel Magic'), (6, 'Wandering hex'),
                   (7, 'Extra Hex (misfortune); Solid Fog'), (8, 'Benefit of Wisdom; automatic writing'), (9, 'Quicken Spell; Befuddled Combatant'),
                   (10, 'Witch Hex (slumber)'), (11, 'Extra Hex (evil eye); Wall of Stone'), (12, 'Chant'), (13, 'Persistent Spell; Heal'),
                   (15, 'Greater Spell Focus (enchantment); Discern Location'), (16, 'Fortune; perfect knowledge'), (17, 'Extra Hex (brain drain); Foresight'),
                   (18, 'Ward'), (19, 'Spell Perfection'), (20, 'Healing; manifestation: a wish a day')],
           items=[('[[Headband of Inspired Wisdom]]', 'DCs'), ('[[Pearl of Power]]', 'arcane spells again'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Arcane enlightenment picks are limited to your Cha modifier, and Int 10 + spell level caps them.',
                 'Few damage spells: the party does the killing.'],
           ask=[ask['witchhex']], classes=[['Shaman', 20]])

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Spirit Healer', rating=4, tags=['healer', 'channel'],
           pitch='The Life spirit: channel energy, enhanced cures, life link and spirit magic restoration, breath of life and heal. The healer a party '
                 'without a cleric needs, who still curses foes between heals.',
           online='1st (channel); 2nd (enhanced cures); 9th (breath of life); 11th (heal as spirit magic); 16th (swift-action cures).',
           round='Round 1: [[Bless]] or a hex. When two or more allies are hurt: channel, or [[Quick Channel]] for two bursts in a round. When one '
                 'ally is dying: [[Breath of Life]] from spirit magic. Life link keeps the front line topped up for free.',
           build=[('Spirit', '[[Life Spirit|Life]]; wandering spirit Heavens or Lore.'),
                  ('Race', '[[Aasimar]] (+2 Wis, +2 Cha).'),
                  ('Scores', 'Str 8, Dex 12, Con 14, Int 10, Wis 19 (17 + 2), Cha 17 (15 + 2): six channels a day.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]].'),
                  ('Hexes', '[[Enhanced Cures]], [[Healing]], [[Life Link]], [[Misfortune]], [[Ward]], [[Fortune]], [[Chant]], [[Evil Eye]].'),
                  ('Feats', 'The healer column: [[Selective Channeling]], [[Reach Spell]], [[Quick Channel]], [[Extra Channel]], [[Quicken Spell]], '
                            '[[Channeled Revival]], [[Extra Hex]], [[Selective Spell]], [[Accursed Hex]], [[Divine Interference]].'),
                  ('Spells', '[[Bless]], [[Aid]], [[Restoration, Lesser|Lesser restoration]], [[Remove Disease]], [[Restoration]], [[Breath of Life]], '
                             '[[Raise Dead]], [[Heal]], [[Resurrection]], [[Heal, Mass|Mass heal]].')],
           levels=[(1, 'Selective Channeling; channel 1d6'), (2, 'Enhanced Cures'), (3, 'Reach Spell; Aid'), (4, 'Healing; wandering spirit'),
                   (5, 'Quick Channel; Remove Disease'), (6, 'Wandering hex'), (7, 'Extra Channel; Restoration'), (8, 'Life Link; healer\'s touch'),
                   (9, 'Quicken Spell; Breath of Life'), (10, 'Misfortune'), (11, 'Channeled Revival; Raise Dead'), (12, 'Ward'),
                   (13, 'Extra Hex (fortune); Heal'), (15, 'Selective Spell'), (16, 'Chant; quick healing'), (17, 'Accursed Hex'),
                   (18, 'Evil Eye'), (19, 'Divine Interference'), (20, 'Healing for everyone after each fight; manifestation')],
           items=[('[[Phylactery of Positive Channeling]]', '+2d6 channel'), ('[[Headband of Inspired Wisdom]]', 'spells'),
                  ('[[Headband of Alluring Charisma]]', 'channels; a combined headband is best'), ('Wand of [[Cure Light Wounds]]', 'with Enhanced Cures')],
           weak=['Two key scores (Wis and Cha) leave little for Dex.', 'Channel heals a little each; one ally losing 60 a round still needs [[Heal]].'],
           classes=[['Shaman', 20]])

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Battle Shaman', rating=4, tags=['melee', 'buffer'],
           pitch='A longspear or a greatclub, medium armor and the Battle spirit: an aura of morale bonuses for the whole party, free Weapon '
                 'Specialization, bane on demand and righteous might from spirit magic. You fight beside the fighter and still cast 9th-level spells.',
           online='1st (battle spirit aura); 3rd ([[Power Attack]]); 8th (Weapon Specialization and enemies\' bane); 9th (righteous might).',
           round='Round 1: battle spirit (+1 to +3 attack and damage for allies within 30 ft.) and move up; from 7th, [[Divine Power]] first. '
                 'Round 2+: attack with Power Attack, hampering hex on a foe your allies flank, battle master for extra attacks of opportunity.',
           build=[('Spirit', '[[Battle Spirit|Battle]]; wandering spirit Life or Mammoth (Strength of the beast at 12th).'),
                  ('Race', '[[Half-Orc]] (+2 Str; the cleric favored class spell for [[Divine Favor]]).'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 8, Wis 16, Cha 10.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]].'),
                  ('Hexes', '[[Battle Master]], [[Hampering Hex]], [[Battle Ward]], [[Misfortune]], [[Evil Eye]], [[Fury]], [[Chant]], [[Ward]].'),
                  ('Feats', 'The battle shaman column: [[Extend Spell]], [[Power Attack]], [[Furious Focus]], [[Accursed Hex]], [[Quicken Spell]], '
                            '[[Improved Critical]], [[Extra Hex]], [[Critical Focus]], [[Toughness]], [[Staggering Critical]].'),
                  ('Spells', '[[Bless]], [[Barkskin]], [[Bull\'s Strength]], [[Magic Vestment]], [[Divine Power]], [[Stoneskin]], '
                             '[[Bull\'s Strength, Mass|Mass bull\'s strength]], [[Heal]].')],
           levels=[(1, 'Extend Spell; battle spirit; Bless'), (2, 'Battle Master'), (3, 'Power Attack; Barkskin, Bull\'s Strength'),
                   (4, 'Hampering Hex; wandering spirit'), (5, 'Furious Focus; Magic Vestment'), (6, 'Wandering hex'), (7, 'Accursed Hex; Divine Power'),
                   (8, 'Battle Ward; enemies\' bane; battle master grants Weapon Specialization (bonus feat, longspear)'), (9, 'Quicken Spell; Stoneskin'),
                   (10, 'Misfortune'), (11, 'Improved Critical (longspear)'), (12, 'Evil Eye'), (13, 'Extra Hex (fury); Heal'),
                   (15, 'Critical Focus'), (16, 'Chant; paragon of battle; battle master grants Greater Weapon Focus (bonus feat, longspear)'),
                   (17, 'Toughness'), (18, 'Ward'), (19, 'Staggering Critical'), (20, 'Fortune; manifestation: full attack and move')],
           items=[('[[Longspear]]', 'reach'), ('[[Belt of Physical Might]]', 'Str and Con'), ('[[Mithral]] breastplate', 'AC'),
                  ('[[Headband of Inspired Wisdom]]', 'spells and hexes')],
           weak=['3/4 BAB and Wis 16: you hit less often than a fighter and your DCs trail a hexer\'s.', 'Self-buffs cost your first round until Quicken Spell.'],
           eitr='Power Attack becomes Risky Strike, free at BAB +1: one feat freed (take Combat Reflexes). Furious Focus still names Power Attack, so agree it works with Risky Strike.',
           classes=[['Shaman', 20]])

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Beast Caller', rating=4, tags=['summoner'],
           pitch='The Nature spirit\'s friend to animals turns every spirit magic slot into a summon nature\'s ally, Augment Summoning makes the '
                 'summons hit hard, and at 16th your spirit animal becomes a full animal companion.',
           online='2nd (friend to animals); 3rd (Augment Summoning); 16th (companion animal).',
           round='Round 1: summon from a spirit magic slot (one round to cast), or [[Entangle]] the field. Round 2: entangling curse on the brute while '
                 'your summons flank it. Keep prepared slots for buffs and control.',
           build=[('Spirit', '[[Nature Spirit|Nature]]; wandering spirit Life or Battle (its aura also boosts your summons).'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', HEX_ARRAY),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]].'),
                  ('Hexes', '[[Friend to Animals]], [[Entangling Curse]], [[Misfortune]], [[Stormwalker]], [[Evil Eye]], [[Fortune]], [[Chant]], [[Ward]].'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Augment Summoning]], [[Superior Summoning]], [[Extend Spell]], [[Accursed Hex]], '
                            '[[Quicken Spell]], [[Extra Hex]], [[Improved Initiative]], [[Toughness]].'),
                  ('Spells', '[[Entangle]], [[Summon Nature\'s Ally I|summon nature\'s ally]] (any level, spontaneous), [[Barkskin]], [[Fog Cloud]], '
                             '[[Stinking Cloud]], [[Solid Fog]], [[Wall of Thorns]], [[Wall of Stone]], [[Creeping Doom]], [[Elemental Swarm]].')],
           levels=[(1, 'Spell Focus (conjuration), Improved Initiative (human); Entangle'), (2, 'friend to animals hex'), (3, 'Augment Summoning; Barkskin'),
                   (4, 'Entangling Curse; wandering spirit'), (5, 'Superior Summoning; Stinking Cloud'), (6, 'Wandering hex'), (7, 'Extend Spell; Solid Fog'),
                   (8, 'Misfortune; spirit of nature'), (9, 'Accursed Hex; Wall of Thorns'), (10, 'Stormwalker'), (11, 'Quicken Spell; Wall of Stone'),
                   (12, 'Evil Eye'), (13, 'Extra Hex (fortune); Creeping Doom'), (15, 'Toughness'), (16, 'Chant; companion animal'),
                   (17, 'Extra Hex (ward); Elemental Swarm'), (18, 'Speak with Animals'), (19, 'Iron Will'), (20, 'Erosion Curse; manifestation')],
           items=[('[[Headband of Inspired Wisdom]]', 'more slots to summon with'), ('[[Rod of Metamagic, Extend|Lesser extend rod]]', 'summons that last'),
                  ('[[Pearl of Power]]', 'more summons')],
           weak=['Spontaneous summons from spirit magic take a full round, and summons slow play; know the stat blocks.',
                 'Spirit magic gives one slot a level: prepared summons cost real slots.'],
           classes=[['Shaman', 20]])

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Bone Speaker', rating=3, tags=['necromancer', 'debuffer'],
           pitch='The Bones spirit: animate dead from spirit magic at 5th, bone lock to stagger, fearful gaze to rout, and blur on your spirit animal. '
                 'A dark controller with a band of undead. Evil spells: check your table first.',
           online='2nd (bone lock); 5th (animate dead from spirit magic); 8th (bone lock for rounds); 16th (no save to end it).',
           round='Before the fight: your undead are standing. Round 1: bone lock on the strongest melee foe, or [[Fear]] on a crowd. Round 2+: '
                 'fearful gaze, [[Hold Person]], touch of the grave on a foe that gets close.',
           build=[('Spirit', '[[Bones Spirit|Bones]]; wandering spirit Life (keep the living party up) or Heavens.'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', HEX_ARRAY),
                  ('Archetype', 'None, or [[Spirit Warden]] for an undead-hunting reverse of this path.'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]].'),
                  ('Hexes', '[[Bone Lock]], [[Fearful Gaze]], [[Misfortune]], [[Bone Ward]], [[Evil Eye]], [[Chant]], [[Ward]], [[Fortune]].'),
                  ('Feats', '[[Extend Spell]], [[Improved Initiative]], [[Accursed Hex]], [[Spell Focus]] (necromancy), [[Undead Master]], '
                            '[[Quicken Spell]], [[Extra Hex]], [[Persistent Spell]], [[Greater Spell Focus]].'),
                  ('Spells', '[[Bless]], [[Hold Person]], [[Animate Dead]], [[Fear]], [[Slay Living]], [[Create Undead]], [[Harm]], [[Horrid Wilting]], '
                             '[[Wail of the Banshee]].')],
           levels=[(1, 'Extend Spell, Improved Initiative (human); touch of the grave'), (2, 'Bone Lock'), (3, 'Accursed Hex; Hold Person'),
                   (4, 'Fearful Gaze; wandering spirit'), (5, 'Spell Focus (necromancy); Animate Dead'), (6, 'Wandering hex'),
                   (7, 'Undead Master; Fear'), (8, 'Misfortune; shard soul'), (9, 'Quicken Spell'), (10, 'Bone Ward'), (11, 'Extra Hex (evil eye); Slay Living, Create Undead'),
                   (12, 'Chant'), (13, 'Persistent Spell; Harm'), (15, 'Greater Spell Focus (necromancy); Horrid Wilting'), (16, 'Ward; shedding form'),
                   (17, 'Extra Hex (fortune); Wail of the Banshee'), (18, 'Grave Sight'), (19, 'Toughness'), (20, 'Deathly Being; manifestation')],
           items=[('Onyx gems', 'animate dead costs 25 gp per Hit Die'), ('[[Headband of Inspired Wisdom]]', 'DCs'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Evil spells and a band of undead: not every table allows it.', 'Positive energy and turn undead wreck the band.'],
           ask=[ask['undead']], classes=[['Shaman', 20]])

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Overseer', rating=4, tags=['enchanter', 'control'],
           pitch='The Overseer archetype: hold person, crushing despair, feeblemind and dominate monster as spirit magic, and single-target mind spells '
                 'delivered by your spirit animal at +2 caster level. The Slums spirit adds bad penny and doors that teleport you.',
           online='1st (charm person spirit magic); 3rd (spirit surge); 5th (hold person from spirit magic and slots).',
           round='Round 1: bad penny is already planted; [[Misfortune]] on the target, then [[Hold Person]] (prepared or spirit magic). Round 2+: '
                 'your spirit animal delivers a single-target enchantment at +2 caster level while you hex.',
           build=[('Spirit', '[[Slums Spirit|Slums]]; wandering spirit Heavens or Life.'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', HEX_ARRAY),
                  ('Archetype', '[[Overseer]].'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]].'),
                  ('Hexes', '[[Misfortune]], [[Bad Penny]], [[Witch Hex]] ([[Slumber]]), [[Evil Eye]], [[Accident]], [[Chant]], [[Fortune]], [[Ward]].'),
                  ('Feats', 'The hexer column: [[Extend Spell]], [[Improved Initiative]], [[Accursed Hex]], [[Spell Focus]] (enchantment), '
                            '[[Extra Hex]], [[Quicken Spell]], [[Persistent Spell]], [[Greater Spell Focus]].'),
                  ('Spells', '[[Charm Person]], [[Sleep]], [[Hold Person]], [[Deep Slumber]], [[Befuddled Combatant]], [[Dominate Person]], '
                             '[[Irresistible Dance]] and the Overseer spirit magic list.')],
           levels=[(1, 'Extend Spell, Improved Initiative (human); Sleep, Charm Person'), (2, 'Misfortune'), (3, 'Spell Focus (enchantment); spirit surge; Hold Person'),
                   (4, 'Bad Penny; wandering spirit'), (5, 'Accursed Hex; Deep Slumber'), (6, 'Wandering hex'), (7, 'Extra Hex (evil eye)'),
                   (8, 'Witch Hex (slumber); city\'s shroud'), (9, 'Quicken Spell; Befuddled Combatant, Dominate Person'), (10, 'Accident'),
                   (11, 'Persistent Spell'), (12, 'Chant'), (13, 'Extra Hex (fortune)'), (15, 'Greater Spell Focus (enchantment); Irresistible Dance'),
                   (16, 'Ward'), (17, 'Spell Perfection'), (18, 'Ward of the City'), (19, 'Toughness'), (20, 'City Spirit; manifestation')],
           items=[('[[Headband of Inspired Wisdom]]', 'DCs'), ('[[Cloak of Resistance]]', 'saves'), ('[[Pearl of Power]]', 'more enchantments')],
           weak=['Mind-affecting spells fail against undead, constructs and many outsiders: keep a summon or a damage spell.',
                 'Your spirit animal must reach the target for spirit surge, so protect it.'],
           ask=[ask['witchhex']], classes=[['Shaman', 20]])

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Unsworn Wanderer', rating=4, tags=['flexible', 'hexer'],
           pitch='The Unsworn Shaman: no fixed spirit, but two wandering spirits and a fresh set of hexes every morning, witch hexes included. The '
                 'most adaptable shaman, at the cost of a manifestation and a few hexes.',
           online='1st (a daily hex); 2nd (wandering spirit and spirit magic); 6th (second wandering spirit).',
           round='Depends on the day: Life and Heavens for a dungeon, Battle and Slums for a war, Lore and Wind for the unknown. Pick slumber and '
                 'misfortune as minor spirit hexes most days and cast save spells behind them.',
           build=[('Spirit', 'None: minor spirits each day. Wandering spirits from 2nd and 6th.'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', HEX_ARRAY),
                  ('Archetype', '[[Unsworn Shaman]].'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]].'),
                  ('Hexes', 'Minor spirit hexes, chosen each morning: one at 1st, two at 4th, then one more at 8th, 12th, 16th and 20th. By official FAQ '
                            'these are your only hexes. Most days: [[Slumber]], [[Misfortune]], [[Evil Eye]], [[Fortune]], [[Ward]] and a wandering '
                            'spirit hex.'),
                  ('Feats', '[[Extend Spell]], [[Improved Initiative]], [[Accursed Hex]], [[Spell Focus]], [[Quicken Spell]], [[Persistent Spell]], '
                            '[[Greater Spell Focus]], [[Toughness]], [[Divine Interference]].'),
                  ('Spells', '[[Bless]], [[Hold Person]], [[Fly]], [[Solid Fog]], [[Baleful Polymorph]], [[Planar Ally]], [[Heal]], [[Foresight]].')],
           levels=[(1, 'Extend Spell, Improved Initiative (human); minor spirit hex (slumber)'), (2, 'Wandering spirit; spirit magic'),
                   (3, 'Accursed Hex; Hold Person'), (4, 'Second minor spirit hex (misfortune)'), (5, 'Spell Focus (enchantment); Fly'),
                   (6, 'Second wandering spirit'), (7, 'Quicken Spell; Solid Fog'), (8, 'Third minor spirit hex'),
                   (9, 'Persistent Spell; Baleful Polymorph'), (10, 'Greater version of the first wandering spirit'), (11, 'Divine Interference; Planar Ally'),
                   (12, 'Fourth minor spirit hex'), (13, 'Greater Spell Focus (enchantment); Heal'), (14, 'Greater version of the second wandering spirit'),
                   (15, 'Toughness'), (16, 'Fifth minor spirit hex'), (17, 'Iron Will; Foresight'), (18, 'True version of the first wandering spirit'),
                   (19, 'Spell Perfection'), (20, 'Sixth minor spirit hex; true version of the second wandering spirit')],
           items=[('[[Headband of Inspired Wisdom]]', 'DCs'), ('[[Cloak of Resistance]]', 'saves'), ('[[Pearl of Power]]', 'flexibility')],
           weak=['No main spirit: no manifestation, and the spirit animal bonus changes daily from 2nd.',
                 'Six hexes by 20th instead of eight, and Extra Hex needs a hex from your spirit, which you don\'t have (ask your GM).'],
           ask=[ask['witchhex']], classes=[['Shaman', 20]])

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Witch Doctor', rating=4, tags=['healer', 'defender'],
           pitch='The Witch Doctor archetype: channel energy from 4th, dispel and remove curse from spirit magic slots at 8th, and counterspells with '
                 'a hex at 10th, on top of the Wind spirit\'s air barrier and wind ward. A healer who stops enemy casters.',
           online='4th (channel energy); 8th (counter curse); 10th (countering hex).',
           round='Before the fight: air barrier. Round 1: [[Bless]] or a hex. When the party is hurt: channel. Ready a countering hex against an '
                 'enemy caster, and trade a spirit magic slot for [[Dispel Magic]] when an ally is cursed or charmed.',
           build=[('Spirit', '[[Wind Spirit|Wind]]; wandering spirit Life (spirit magic healing) or Heavens.'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', 'Str 8, Dex 13, Con 14, Int 11, Wis 19 (17 + 2), Cha 14.'),
                  ('Archetype', '[[Witch Doctor]] (not evil).'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]].'),
                  ('Hexes', '[[Air Barrier]] (2nd), [[Wind Ward]] (16th), [[Misfortune]] (18th), [[Ward]] (20th), and [[Healing]] through Extra Hex; the '
                            'archetype takes the hexes of 4th, 8th, 10th and 12th.'),
                  ('Feats', '[[Selective Channeling]], [[Extend Spell]], [[Reach Spell]], [[Quick Channel]], [[Extra Hex]], [[Quicken Spell]], '
                            '[[Divine Interference]], [[Extra Channel]], [[Accursed Hex]], [[Toughness]].'),
                  ('Spells', '[[Bless]], [[Aid]], [[Dispel Magic]], [[Restoration]], [[Breath of Life]], [[Dispel Magic, Greater|Greater dispel '
                             'magic]], [[Heal]], [[Foresight]].')],
           levels=[(1, 'Selective Channeling, Extend Spell (human); shocking touch'), (2, 'Air Barrier'), (3, 'Reach Spell; Aid'),
                   (4, 'Channel energy (1d6); wandering spirit'), (5, 'Quick Channel; Dispel Magic'), (6, 'Wandering hex'), (7, 'Extra Hex (healing); Restoration'),
                   (8, 'Counter curse; spark soul'), (9, 'Quicken Spell; Breath of Life'), (10, 'Countering hex'), (11, 'Divine Interference; Dispel Magic, Greater'),
                   (12, 'Channel energy 5d6'), (13, 'Extra Channel; Heal'), (15, 'Accursed Hex'), (16, 'Wind Ward'), (17, 'Toughness; Foresight'),
                   (18, 'Misfortune'), (19, 'Iron Will'), (20, 'Ward; manifestation')],
           items=[('[[Phylactery of Positive Channeling]]', '+2d6 channel'), ('[[Headband of Inspired Wisdom]]', 'spells'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Channel is at shaman level –3, and it doesn\'t stack with the Life spirit\'s channel.', 'Only four hexes from the class by 20th.'],
           classes=[['Shaman', 20]])

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Flame Caller', rating=3, tags=['blaster'],
           pitch='The Flame spirit: fireball from spirit magic at 5th, flame curse to make a foe vulnerable to fire, a cone of fire at 8th and a fire '
                 'elemental body at 16th. The shaman list\'s few blasts, made to count.',
           online='5th (fireball as spirit magic); 8th (fiery soul cone); 9th ([[Wall of Fire]]).',
           round='Round 1: flame curse on the big foe (no save), then a fire spell: it takes half again as much. Round 2+: fiery soul cone, [[Call '
                 'Lightning]] bolts, or a control spell when blasting is wasted.',
           build=[('Spirit', '[[Flame Spirit|Flame]]; wandering spirit Wind or Frost for a second blast at 12th.'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', HEX_ARRAY),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]] (fireball).'),
                  ('Hexes', '[[Flame Curse]], [[Fire Nimbus]], [[Misfortune]], [[Cinder Dance]], [[Evil Eye]], [[Chant]], [[Ward]], [[Fortune]].'),
                  ('Feats', '[[Extend Spell]], [[Improved Initiative]], [[Spell Focus]] (evocation), [[Accursed Hex]], [[Quicken Spell]], '
                            '[[Selective Spell]], [[Extra Hex]], [[Spell Penetration]], [[Greater Spell Focus]].'),
                  ('Spells', '[[Burning Hands]], [[Resist Energy]], [[Call Lightning]], [[Ice Storm]], [[Wall of Fire]], [[Cone of Cold]], [[Sunbeam]], '
                             '[[Fire Storm]], [[Sunburst]], [[Storm of Vengeance]].')],
           levels=[(1, 'Extend Spell, Improved Initiative (human); touch of flame; Burning Hands'), (2, 'Flame Curse'), (3, 'Spell Focus (evocation); Resist Energy'),
                   (4, 'Fire Nimbus; wandering spirit'), (5, 'Accursed Hex; Call Lightning; fireball from spirit magic'), (6, 'Wandering hex'),
                   (7, 'Quicken Spell; Ice Storm'), (8, 'Misfortune; fiery soul'), (9, 'Extra Hex (evil eye); Wall of Fire'), (10, 'Cinder Dance'),
                   (11, 'Selective Spell; Cone of Cold'), (12, 'Chant'), (13, 'Spell Penetration; Sunbeam'), (15, 'Greater Spell Focus (evocation); Fire Storm, Sunburst'),
                   (16, 'Ward; elemental form'), (17, 'Extra Hex (fortune); Storm of Vengeance'), (18, 'Ward of Flames'), (19, 'Toughness'),
                   (20, 'Gaze of Flames; manifestation')],
           items=[('[[Headband of Inspired Wisdom]]', 'DCs'), ('[[Rod of Metamagic, Extend|Lesser extend rod]]', 'long buffs'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Fire resistance and immunity are common at high level: switch to call lightning and cone of cold.', 'Spirit magic gives one fireball a day '
                 'at each level, not many.'],
           classes=[['Shaman', 20]])

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Mammoth Rider', rating=3, tags=['melee', 'companion'],
           pitch='The Mammoth spirit: +2 to +6 Strength, a dazing smash, phantom stampede to set up trips, and at 16th your spirit animal becomes a '
                 'megafauna animal companion. An oread\'s Str and Wis carry a big two-handed fighter with 9th-level spells.',
           online='3rd ([[Power Attack]]); 8th (Strength of the beast +2); 14th (+4); 16th (megafauna companion).',
           round='Round 1: [[Enlarge Person]] or [[Divine Power]] and close in. Round 2+: attack with Power Attack; phantom stampede on a foe before '
                 'allies trip it; powerful smash to daze a caster.',
           build=[('Spirit', '[[Mammoth Spirit|Mammoth]]; wandering spirit Battle (aura) or Life.'),
                  ('Race', f'[[Oread]] (+2 Str, +2 Wis, –2 Cha). Ask Your GM #{ask["races"]}; a half-orc works too.'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 8, Wis 18 (16 + 2), Cha 8 (10 – 2).'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]].'),
                  ('Hexes', '[[Phantom Stampede]], [[Mammoth\'s Hide]], [[Misfortune]], [[Evil Eye]], [[Fury]], [[Chant]], [[Ward]], [[Fortune]].'),
                  ('Feats', '[[Power Attack]], [[Extend Spell]], [[Furious Focus]], [[Combat Reflexes]], [[Quicken Spell]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Accursed Hex]], [[Toughness]].'),
                  ('Spells', '[[Bless]], [[Barkskin]], [[Bull\'s Strength]], [[Magic Vestment]], [[Divine Power]], [[Stoneskin]], [[Heal]].')],
           levels=[(1, 'Extend Spell; powerful smash; Bless'), (2, 'Phantom Stampede'), (3, 'Power Attack; Barkskin'), (4, 'Mammoth\'s Hide; wandering spirit'),
                   (5, 'Furious Focus; Magic Vestment'), (6, 'Wandering hex'), (7, 'Combat Reflexes; Divine Power'), (8, 'Misfortune; Strength of the beast +2'),
                   (9, 'Quicken Spell; Stoneskin'), (10, 'Evil Eye'), (11, 'Improved Critical (greatclub)'), (12, 'Fury'), (13, 'Accursed Hex; Heal'),
                   (14, 'Strength of the beast +4'), (15, 'Critical Focus'), (16, 'Chant; megafauna companion'), (17, 'Toughness'), (18, 'Ward'),
                   (19, 'Iron Will'), (20, 'Fortune; Strength of the beast +6; manifestation')],
           items=[('Greatclub', 'a simple two-handed weapon'), ('[[Belt of Physical Might]]', 'Str and Con'), ('[[Mithral]] breastplate', 'AC'),
                  ('[[Headband of Inspired Wisdom]]', 'spells')],
           weak=['Cha 8 means few powerful smashes and short hexes that use Cha.', 'A megafauna companion only arrives at 16th.'],
           eitr='Power Attack becomes Risky Strike, free at BAB +1: take Combat Reflexes at 3rd and an extra hex later. Agree that Furious Focus works with Risky Strike.',
           ask=[ask['races'], ask['companion']], classes=[['Shaman', 20]])

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Hidden Name 90 Emissary', rating=4, tags=['summoner', 'prestige'],
           pitch='Shaman 6, then the Hidden Name 90 Emissary prestige class: its levels stack with shaman levels for your spirit, spirit magic and hexes, '
                 'it keeps 7 of 10 casting levels, and from its 2nd level your spirit animal becomes an animus, a summoned outsider that fights for '
                 'you and keeps its spirit animal ability.',
           online='6th (shaman 6); character level 8th (animus, summon monster IV); character level 11th (Augment Summoning on the animus).',
           round='Round 1: call the animus (summon monster IV to VIII, one creature), then a hex or a control spell while it fights. Manifest will '
                 'puts your Wisdom on a Fortitude or Reflex save that matters.',
           build=[('Spirit', '[[Heavens Spirit|Heavens]] (its fly speed and stardust carry on the animus); wandering spirit Life.'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', HEX_ARRAY),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]].'),
                  ('Classes', 'Shaman 6, [[Hidden Name 90 Emissary]] 10, shaman 4. Iron Will, Spirit Beacon, Diplomacy 5 ranks and Knowledge (religion) 5 '
                              'ranks by 6th.'),
                  ('Hexes', '[[Misfortune]], [[Enveloping Void]], [[Witch Hex]] ([[Slumber]]), [[Evil Eye]], [[Chant]], [[Fortune]].'),
                  ('Feats', '[[Iron Will]], [[Spirit Beacon]], [[Accursed Hex]], [[Extend Spell]], [[Quicken Spell]], [[Extra Hex]], [[Spell Focus]], '
                            '[[Improved Initiative]], [[Persistent Spell]].'),
                  ('Spells', 'The hexer\'s list: [[Bless]], [[Hold Person]], [[Fly]], [[Solid Fog]], [[Heal]], [[Foresight]].')],
           levels=[(1, 'Shaman 1: Iron Will, Improved Initiative (human)'), (2, 'Shaman 2: Misfortune'), (3, 'Shaman 3: Spirit Beacon'),
                   (4, 'Shaman 4: Enveloping Void; wandering spirit'), (5, 'Shaman 5: Accursed Hex; 3rd-level spells'), (6, 'Shaman 6: wandering hex'),
                   (7, 'Hidden Name 90 1: Extend Spell; spirit bond'), (8, 'Hidden Name 90 2: animus'), (9, 'Hidden Name 90 3: Quicken Spell; manifest will'),
                   (10, 'Hidden Name 90 4'), (11, 'Hidden Name 90 5: Spell Focus (conjuration); spirit conduit'), (12, 'Hidden Name 90 6'), (13, 'Hidden Name 90 7: Extra Hex'),
                   (14, 'Hidden Name 90 8'), (15, 'Hidden Name 90 9: Persistent Spell'), (16, 'Hidden Name 90 10: animus (summon monster VIII)'),
                   (17, 'Shaman 7: Toughness'), (18, 'Shaman 8: Witch Hex (slumber); greater spirit'), (19, 'Shaman 9: Spell Penetration'),
                   (20, 'Shaman 10: Evil Eye; caster level 17, 9th-level spells')],
           items=[('[[Headband of Inspired Wisdom]]', 'DCs'), ('[[Cloak of Resistance]]', 'saves'), ('[[Pearl of Power]]', 'spells')],
           weak=['No wandering spirit growth (no greater wandering spirit at 12th, no true at 20th) and no manifestation.',
                 'Three levels without casting progress, and fewer hexes than a pure shaman.'],
           multiclass='Shaman 6, Hidden Name 90 Emissary 10, shaman 7 to 10. Spirit bond counts all Hidden Name 90 levels as shaman levels for the spirit, spirit '
                      'magic and hexes. Caster level at 20th: 17.',
           classes=[['Shaman', 10], ['Hidden Name 90 Emissary', 10]],
           sequence=[['Shaman', 6], ['Hidden Name 90 Emissary', 10], ['Shaman', 4]])

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Fluid Caster', rating=4, tags=['caster', 'flexible'],
           pitch='The Waves spirit\'s fluid magic lets you prepare spirit magic spells in normal slots, so your wandering spirit adds a whole second '
                 'list every morning: Life\'s heals, Heavens\' patterns, Slums\' hold person. A prepared caster with the widest list in the game.',
           online='2nd (fluid magic); 4th (wandering spirit: a second list to prepare from).',
           round='Round 1: a control spell from whichever list you prepared (a pattern from Heavens, hold person from Slums). Round 2+: hex, or the '
                 'wandering spirit\'s ability (stardust, channel, battle spirit).',
           build=[('Spirit', '[[Waves Spirit|Waves]]; wandering spirit Heavens, Life or Slums by day.'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', HEX_ARRAY),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]].'),
                  ('Hexes', '[[Fluid Magic]], [[Misfortune]], [[Mist\'s Shroud]], [[Witch Hex]] ([[Slumber]]), [[Evil Eye]], [[Chant]], [[Fortune]], [[Ward]].'),
                  ('Feats', 'The hexer column: [[Extend Spell]], [[Improved Initiative]], [[Accursed Hex]], [[Extra Hex]], [[Spell Focus]], '
                            '[[Quicken Spell]], [[Persistent Spell]], [[Greater Spell Focus]].'),
                  ('Spells', 'Shaman list plus the day\'s wandering list: [[Bless]], [[Hold Person]], [[Fly]], [[Solid Fog]], [[Breath of Life]], '
                             '[[Heal]], [[Foresight]].')],
           levels=[(1, 'Extend Spell, Improved Initiative (human); wave strike'), (2, 'Fluid Magic'), (3, 'Accursed Hex; Hold Person'),
                   (4, 'Misfortune; wandering spirit'), (5, 'Extra Hex (evil eye); Fly'), (6, 'Wandering hex'), (7, 'Spell Focus (enchantment); Solid Fog'),
                   (8, 'Witch Hex (slumber); fluid mastery'), (9, 'Quicken Spell; Breath of Life'), (10, 'Mist\'s Shroud'), (11, 'Extra Hex (fortune)'),
                   (12, 'Chant; greater wandering spirit'), (13, 'Persistent Spell; Heal'), (15, 'Greater Spell Focus (enchantment)'), (16, 'Ward; elemental form'),
                   (17, 'Extra Hex (crashing waves); Foresight'), (18, 'Water Sight'), (19, 'Spell Perfection'), (20, 'Beckoning Chill; manifestation; true wandering spirit')],
           items=[('[[Headband of Inspired Wisdom]]', 'spells'), ('[[Pearl of Power]]', 'more slots'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Changing the wandering spirit empties the slots holding its spells.', 'The Waves spirit\'s own abilities are modest.'],
           ask=[ask['witchhex']], classes=[['Shaman', 20]])
