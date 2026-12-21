"""Arcanist tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Arcanist: 1/2 BAB (+1 at 2nd, +2 at 4th, +6 at 12th). Feats at odd levels (a human adds one at 1st). Exploits at 1st, 3rd and every odd
level; greater exploits from 11th. Exploits are written in lower case on the level lines (they are not feats). Spells: 1st level from 1st,
2nd from 4th, 3rd from 6th, 4th from 8th, 5th from 10th, 6th from 12th, 7th from 14th, 8th from 16th, 9th from 18th. Ability increases at
4th, 8th, 12th, 16th and 20th. Every array was checked with tools/tools_pointbuy.py (25 points before racial modifiers). Bonus feats from
the metamagic knowledge and item crafting exploits and from archetypes are marked "(bonus ...)" or "(archetype ...)".
"""

A = [['Arcanist', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fourteen ways to play an arcanist, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, exploits, feats and spells, then a level table. Use it with the rated chapters: '
        'every name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Exploits are named on the '
        'level lines in plain text. The teal EitR line says what changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Potent Controller', rating=5, tags=['control', 'default'],
           pitch='The plain arcanist at its best: a short list of control spells cast again and again, each one boosted by a reservoir point that '
                 '[[Potent Magic]] makes worth +2 DC. [[Quick Study]] swaps in whatever the day turns out to need.',
           online='1st ([[Grease]] and potent magic); strong at 4th ([[Glitterdust]]) and 8th ([[Black Tentacles]]); peaks with [[Wall of Force]] and [[Forcecage]].',
           round='Round 1: the biggest control spell you have prepared, with a point for +2 DC. Round 2: repeat it on the next group, or '
                 '[[Haste]] the party. Keep two points for [[Arcane Barrier]] or [[Dimensional Slide]] when something reaches you.',
           build=[('Race', '[[Human]] (Expanded Preparation and Improved Initiative at 1st), or an [[Elf]] for an extra reservoir point a level.'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 20 (18 + 2), Wis 10, Cha 10. Every increase to Int.'),
                  ('Archetype', 'None (or [[School Savant]], path 2).'),
                  ('Traits', '[[Magical Lineage]] (Glitterdust) and [[Reactionary]].'),
                  ('Exploits', '[[Potent Magic]], [[Quick Study]], [[Arcane Barrier]], [[Metamagic Knowledge]], [[Dimensional Slide]], '
                               '[[Greater Metamagic Knowledge]], [[Armored Mask]], [[Spell Disruption]], [[Greater Spell Disruption]].'),
                  ('Feats', '[[Expanded Preparation]] (three times), [[Improved Initiative]], [[Spell Focus]] (conjuration), [[Quicken Spell]], '
                            '[[Greater Spell Focus]], [[Extend Spell]], [[Spell Penetration]], [[Greater Spell Penetration]].'),
                  ('Spells', '[[Grease]], [[Mage Armor]], [[Glitterdust]], [[Web]], [[Slow]], [[Haste]], [[Black Tentacles]], [[Dimension Door]], '
                             '[[Wall of Force]], [[Teleport]], [[Contingency]], [[Forcecage]], [[Maze]], [[Time Stop]].')],
           levels=[(1, 'Expanded Preparation, Improved Initiative (human); exploit: potent magic; Grease, Mage Armor'),
                   (3, 'Spell Focus (conjuration); exploit: quick study'), (4, 'Glitterdust; Int +1'),
                   (5, 'Expanded Preparation; exploit: arcane barrier'), (6, 'Slow, Haste'),
                   (7, 'Extend Spell; exploit: metamagic knowledge (bonus: Persistent Spell)'), (8, 'Black Tentacles, Dimension Door'),
                   (9, 'Quicken Spell; exploit: dimensional slide'), (10, 'Wall of Force, Teleport'),
                   (11, 'Greater Spell Focus (conjuration); greater exploit: greater metamagic knowledge (bonus: Dazing Spell)'),
                   (12, 'Contingency'), (13, 'Spell Penetration; exploit: armored mask'), (14, 'Forcecage'),
                   (15, 'Expanded Preparation; exploit: spell disruption'), (16, 'Maze'),
                   (17, 'Greater Spell Penetration; greater exploit: greater spell disruption'), (18, 'Time Stop'),
                   (19, 'Toughness; exploit: swift consume'), (20, 'Capstone: Perfect Body, Flawless Mind or magical supremacy')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs and bonus slots'), ('[[Rod of Metamagic, Persistent]]', 'two saves on the big spell'),
                  ('[[Ring of Wizardry]]', 'double one level of slots'), ('[[Cloak of Resistance]]', 'saves'), ('[[Bracers of Armor]]', 'AC')],
           weak=['A level behind a wizard on every new spell level.', 'Four or five spells prepared per level: a bad morning guess needs Quick Study.',
                 'Low hit points: keep a point for Arcane Barrier.'],
           eitr='', classes=A)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The School Savant Conjurer', rating=5, tags=['control', 'summon'],
           pitch='A wizard school bolted onto an arcanist: conjuration powers at your full level and one extra conjuration spell prepared of '
                 'every level. The best control spells are conjurations, so the extra slot is never wasted.',
           online='1st (school powers and the extra spell); strong at 4th ([[Glitterdust]] and [[Web]] both prepared) and 8th.',
           round='Round 1: [[Glitterdust]], [[Web]] or [[Black Tentacles]] (all conjuration, none allow spell resistance). Later rounds: a '
                 'summon from the school slot, or the same control spell again on the next group.',
           build=[('Race', '[[Elf]] (Dex, Int and a reservoir point a level) or [[Human]].'),
                  ('Scores', 'Str 8, Dex 16 (14 + 2), Con 12 (14 – 2), Int 20 (18 + 2), Wis 10, Cha 10.'),
                  ('Archetype', '[[School Savant]]: [[Conjuration School]]; opposition schools enchantment and necromancy.'),
                  ('Traits', '[[Magical Lineage]] (Web) and [[Reactionary]].'),
                  ('Exploits', '[[Potent Magic]] (5th), [[Quick Study]], [[Arcane Barrier]], [[Metamagic Knowledge]], '
                               '[[Greater Metamagic Knowledge]], [[Dimensional Slide]], [[Armored Mask]].'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Improved Initiative]], [[Expanded Preparation]], [[Persistent Spell]], '
                            '[[Greater Spell Focus]], [[Quicken Spell]], [[Spell Penetration]].'),
                  ('Spells', '[[Grease]], [[Glitterdust]], [[Web]], [[Stinking Cloud]], [[Black Tentacles]], [[Wall of Force]], [[Acid Fog]], '
                             '[[Forcecage]], [[Maze]], [[Gate]].')],
           levels=[(1, 'Spell Focus (conjuration); school focus (archetype): conjuration school; Grease'), (3, 'Improved Initiative'),
                   (4, 'Glitterdust, Web; Int +1'), (5, 'Expanded Preparation; exploit: potent magic'), (6, 'Stinking Cloud, Haste'),
                   (7, 'Persistent Spell'), (8, 'Black Tentacles, Dimension Door'), (9, 'Greater Spell Focus (conjuration); exploit: quick study'),
                   (10, 'Wall of Force'), (11, 'Quicken Spell; exploit: arcane barrier'), (12, 'Acid Fog'),
                   (13, 'Expanded Preparation; exploit: metamagic knowledge (bonus: Dazing Spell)'), (14, 'Forcecage'),
                   (15, 'Spell Penetration; greater exploit: greater metamagic knowledge (bonus: Extend Spell)'), (16, 'Maze'),
                   (17, 'Expanded Preparation; exploit: dimensional slide'), (18, 'Gate'),
                   (19, 'Greater Spell Penetration; exploit: armored mask'), (20, 'Capstone: magical supremacy or Perfect Body, Flawless Mind')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Rod of Metamagic, Persistent]]', ''), ('[[Ring of Wizardry]]', ''),
                  ('[[Cloak of Resistance]]', '')],
           weak=['No exploit until 5th, and three fewer exploits over a career.', 'Opposition spells cost two preparations: charm and undead '
                 'spells are off the table.'],
           eitr='', classes=A)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Blood Arcanist Metamagician', rating=4, tags=['control', 'metamagic'],
           pitch='The arcane bloodline at full strength: +1 DC on every spell raised by metamagic, and metamagic adept to apply metamagic on the '
                 'fly with no longer casting time. An arcanist already chooses metamagic as she casts; this makes it free.',
           online='3rd (metamagic adept); strong at 7th (persistent and dazing spells on the fly).',
           round='Cast your control or damage spell with whatever metamagic the moment needs (persistent against a strong save, dazing on a blast), '
                 'at normal speed through metamagic adept, with +1 DC from the arcana and a point for more.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 20 (18 + 2), Wis 10, Cha 10.'),
                  ('Archetype', '[[Blood Arcanist]]: [[Arcane Bloodline]] (an arcane bond at 1st; take the familiar or a bonded item).'),
                  ('Traits', '[[Magical Lineage]] and [[Wayang Spellhunter]] on two different spells.'),
                  ('Exploits', '[[Potent Magic]] (5th), [[Quick Study]] (7th), [[Metamagic Knowledge]], [[Greater Metamagic Knowledge]], [[Metamixing]], [[Arcane Barrier]].'),
                  ('Feats', '[[Extend Spell]], [[Improved Initiative]], [[Persistent Spell]], [[Expanded Preparation]], [[Dazing Spell]], '
                            '[[Quicken Spell]], [[Selective Spell]], [[Spell Perfection]].'),
                  ('Spells', '[[Glitterdust]], [[Slow]], [[Fireball]], [[Black Tentacles]], [[Cone of Cold]], [[Chain Lightning]], [[Waves of Exhaustion]].')],
           levels=[(1, 'Extend Spell, Improved Initiative (human); bloodline (archetype): arcane; Grease'), (3, 'Persistent Spell; metamagic adept'),
                   (4, 'Glitterdust'), (5, 'Expanded Preparation; exploit: potent magic'), (6, 'Slow, Fireball'),
                   (7, 'Dazing Spell; exploit: quick study'), (8, 'Black Tentacles'), (9, 'Quicken Spell; new arcana'), (10, 'Cone of Cold'),
                   (11, 'Selective Spell; exploit: metamagic knowledge (bonus: Empower Spell)'), (12, 'Chain Lightning'),
                   (13, 'Expanded Preparation; greater exploit: greater metamagic knowledge (bonus: Maximize Spell)'),
                   (14, 'Waves of Exhaustion'), (15, 'Spell Perfection; school power'), (17, 'Expanded Preparation; exploit: metamixing'),
                   (19, 'Spell Penetration; exploit: arcane barrier'), (20, 'Arcane apotheosis (the bloodline replaces magical supremacy)')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Rod of Metamagic, Quicken]]', 'stacks with your feats'), ('[[Cloak of Resistance]]', '')],
           weak=['No exploits until 5th and four fewer overall.', 'Metamagic adept has limited uses a day until 19th.'],
           eitr='', classes=A)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The White Mage', rating=4, tags=['healer', 'buff'],
           pitch='An arcane healer: for a point, any slot casts a cleric cure spell, and from 10th a 5th-level slot and 5 points cast '
                 '[[Breath of Life]]. Between heals you are still a full arcane caster with [[Haste]] and [[Slow]].',
           online='1st (cure spells from slots); strong at 10th (breath of life) and 11th (fast healing for the party).',
           round='Buff or control first ([[Haste]], [[Glitterdust]]); a cure spell from a slot when someone drops. Spontaneous healing costs a '
                 'point, so keep a few back.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 18 (16 + 2), Wis 10, Cha 15.'),
                  ('Archetype', '[[White Mage]].'),
                  ('Traits', '[[Reactionary]] and [[Focused Mind]].'),
                  ('Exploits', '[[Potent Magic]] (3rd), [[Quick Study]], [[Arcane Barrier]], fast healing (11th), [[Philanthropic Magic]], [[Mending Flesh]].'),
                  ('Feats', '[[Expanded Preparation]], [[Improved Initiative]], [[Extend Spell]], [[Quicken Spell]], [[Empower Spell]], '
                            '[[Selective Spell]], [[Toughness]].'),
                  ('Spells', 'Cure spells from the cleric list, [[Breath of Life]], [[Haste]], [[Slow]], [[Glitterdust]], [[Dimension Door]], [[Teleport]].')],
           levels=[(1, 'Expanded Preparation, Improved Initiative (human); spontaneous healing (archetype); Grease'),
                   (3, 'Extend Spell; exploit: potent magic'), (4, 'Glitterdust; Int +1'), (5, 'Toughness; exploit: quick study'),
                   (6, 'Haste, Slow'), (7, 'Expanded Preparation; exploit: arcane barrier'), (8, 'Dimension Door'), (9, 'Quicken Spell'),
                   (10, 'Breath of Life from a 5th-level slot; Teleport'), (11, 'Empower Spell; greater exploit (archetype): fast healing'),
                   (13, 'Selective Spell; exploit: philanthropic magic'), (15, 'Expanded Preparation; exploit: mending flesh'),
                   (17, 'Spell Penetration; exploit: armored mask'), (19, 'Greater Spell Penetration; exploit: dimensional slide'),
                   (20, 'Capstone: Deep Reservoir (more points for healing)')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Ring of Wizardry]]', 'more slots to heal from'), ('[[Cloak of Resistance]]', '')],
           weak=['Each cure costs a slot and a point: a long day drains both.', 'Arcane cure spells are no stronger than a cleric\'s, and '
                 'you have fewer slots than a cleric.'],
           eitr='', classes=A)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Occultist Summoner', rating=4, tags=['summon', 'control'],
           pitch='Summon monsters for reservoir points instead of slots, as a standard action, and they stay a minute a level. Your slots stay '
                 'free for control spells, and [[Augment Summoning]] works on the summons.',
           online='1st (summon monster I for a point); strong from 5th (summon monster III) and 9th.',
           round='Round 1: conjurer\'s focus for the strongest summon you can afford, or a control spell if the summon is already out (one '
                 'at a time). The summon flanks and blocks while you control.',
           build=[('Race', '[[Elf]] (more points) or [[Gnome]] (+1/6 point a day).'),
                  ('Scores', 'Str 8, Dex 16 (14 + 2), Con 12 (14 – 2), Int 20 (18 + 2), Wis 10, Cha 10.'),
                  ('Archetype', '[[Occultist]].'),
                  ('Traits', '[[Reactionary]] and [[Magical Lineage]].'),
                  ('Exploits', '[[Potent Magic]] (3rd), [[Quick Study]], [[Arcane Barrier]], [[Metamagic Knowledge]], [[Dimensional Slide]], '
                               '[[Armored Mask]], [[Greater Metamagic Knowledge]], [[Swift Consume]].'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Augment Summoning]], [[Superior Summoning]], [[Extra Reservoir]], '
                            '[[Expanded Preparation]], [[Improved Initiative]], [[Quicken Spell]].'),
                  ('Spells', '[[Grease]], [[Glitterdust]], [[Web]], [[Haste]], [[Black Tentacles]], [[Wall of Force]], [[Teleport]].')],
           levels=[(1, 'Spell Focus (conjuration); conjurer\'s focus (archetype); Grease'), (3, 'Augment Summoning; exploit: potent magic'),
                   (4, 'Glitterdust; Int +1'), (5, 'Superior Summoning; exploit: quick study'), (6, 'Haste'),
                   (7, 'Extra Reservoir; planar contact'), (8, 'Black Tentacles'), (9, 'Expanded Preparation; exploit: arcane barrier'),
                   (10, 'Wall of Force'), (11, 'Improved Initiative; exploit: metamagic knowledge (bonus: Extend Spell)'),
                   (13, 'Extra Reservoir; exploit: dimensional slide'), (15, 'Quicken Spell; exploit: armored mask'),
                   (17, 'Expanded Preparation; greater exploit: greater metamagic knowledge (bonus: Persistent Spell); summon monster IX through conjurer\'s focus'), (19, 'Toughness; exploit: swift consume'),
                   (20, 'Perfect summoner (replaces magical supremacy)')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Cloak of Resistance]]', ''), ('[[Ring of Protection]]', '')],
           weak=['One conjurer\'s focus summon at a time, and higher summons cost a point per spell level.', 'Summons slow the table: agree how '
                 'you run them.'],
           eitr='', classes=A)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Brown-Fur Buffer', rating=4, tags=['buff', 'shape'],
           pitch='Transmutation buffs that hit harder and reach further: +2 more on every ability bonus from a transmutation (+6 [[Bull\'s Strength]]), '
                 'and from 9th, personal transmutations cast on allies by touch: a fighter in [[Beast Shape II]] or [[Transformation]].',
           online='4th (+6 ability buffs); strong at 9th (share transmutation) and 12th ([[Transformation]] on the fighter).',
           round='Before the fight: +6 [[Bull\'s Strength]] or [[Cat\'s Grace]] on the martial. Round 1: [[Haste]]. From 9th, a shared [[Beast Shape II]] '
                 'or [[Monstrous Physique II]] on an ally, then control.',
           build=[('Race', '[[Human]] or [[Elf]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 20 (18 + 2), Wis 10, Cha 10.'),
                  ('Archetype', '[[Brown-Fur Transmuter]].'),
                  ('Traits', '[[Magical Lineage]] (Haste) and [[Reactionary]].'),
                  ('Exploits', '[[Potent Magic]], [[Quick Study]], [[Arcane Barrier]], [[Metamagic Knowledge]], [[Dimensional Slide]], [[Hidden University City Shifter]].'),
                  ('Feats', '[[Extend Spell]], [[Improved Initiative]], [[Spell Focus]] (transmutation), [[Expanded Preparation]], [[Quicken Spell]], '
                            '[[Persistent Spell]].'),
                  ('Spells', '[[Enlarge Person]], [[Bull\'s Strength]], [[Cat\'s Grace]], [[Haste]], [[Slow]], [[Beast Shape II]], [[Monstrous Physique II]], '
                             '[[Transformation]], [[Giant Form I]], [[Shapechange]].')],
           levels=[(1, 'Extend Spell, Improved Initiative (human); exploit: potent magic; Enlarge Person'), (3, 'Spell Focus (transmutation); powerful change'),
                   (4, 'Bull\'s Strength, Cat\'s Grace; Int +1'), (5, 'Expanded Preparation; exploit: quick study'), (6, 'Haste, Slow'),
                   (7, 'Quicken Spell; exploit: arcane barrier'), (8, 'Beast Shape II, Monstrous Physique II'), (9, 'Expanded Preparation; share transmutation'),
                   (11, 'Persistent Spell; exploit: metamagic knowledge (bonus: Selective Spell)'), (12, 'Transformation'),
                   (13, 'Spell Penetration; exploit: dimensional slide'), (14, 'Giant Form I'), (15, 'Expanded Preparation; exploit: lepidstadt shifter'),
                   (17, 'Toughness; exploit: armored mask'), (18, 'Shapechange'), (19, 'Greater Spell Penetration; exploit: swift consume'),
                   (20, 'Transmutation supremacy (replaces magical supremacy)')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Rod of Metamagic, Extend]]', 'longer shared forms'), ('[[Cloak of Resistance]]', '')],
           weak=['Only one ability score per spell gets the +2.', 'Share transmutation fails on unwilling creatures.'],
           eitr='', classes=A)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Elemental Master (Fire)', rating=3, tags=['blast'],
           pitch='Fire in everything: an extra fire spell prepared of each level, [[Flame Arc]] at 3rd (d8 dice and a 60-ft. line from 9th), '
                 '[[Burning Flame]] at 11th, and a slot-free blast for a point whenever spells run low.',
           online='3rd (flame arc); strong at 9th (d8 dice) and 11th (targets keep burning).',
           round='Round 1: [[Fireball]] or [[Wall of Fire]] from a slot. Round 2+: flame arc for a point, 2 points with burning flame on a '
                 'tough target. Consume a low slot as a move action to keep the points coming.',
           build=[('Race', '[[Human]] or [[Halfling]] (an extra exploit every six levels).'),
                  ('Scores', 'Str 8, Dex 14, Con 12, Int 18 (16 + 2), Wis 10, Cha 16. Cha sets the blast\'s damage bonus and DC.'),
                  ('Archetype', '[[Elemental Master]], fire (water spells cost two preparations).'),
                  ('Traits', '[[Reactionary]] and [[Gifted Adept]] (Scorching Ray).'),
                  ('Exploits', 'Flame arc (3rd), [[Potent Magic]], [[Arcane Barrier]], burning flame (11th), [[Quick Study]], [[Energy Shield]] (feat), [[Metamagic Knowledge]], [[Swift Consume]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Extra Reservoir]], [[Improved Initiative]], [[Expanded Preparation]], '
                            '[[Toughness]], [[Quicken Spell]], [[Extra Arcanist Exploit]].'),
                  ('Spells', '[[Burning Hands]], [[Scorching Ray]], [[Fireball]], [[Wall of Fire]], [[Cone of Cold]], [[Chain Lightning]], '
                             '[[Delayed Blast Fireball]], [[Meteor Swarm]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); elemental focus (archetype): fire; Burning Hands'),
                   (3, 'Extra Reservoir; elemental attack: flame arc'), (4, 'Scorching Ray'), (5, 'Improved Initiative; exploit: potent magic'),
                   (6, 'Fireball'), (7, 'Expanded Preparation; exploit: arcane barrier'), (8, 'Wall of Fire'), (9, 'Toughness; powerful exploit'),
                   (10, 'Cone of Cold'), (11, 'Extra Reservoir; greater elemental attack: burning flame'), (12, 'Chain Lightning'),
                   (13, 'Quicken Spell; exploit: quick study'), (14, 'Delayed Blast Fireball'), (15, 'Extra Arcanist Exploit (energy shield); elemental movement'),
                   (17, 'Spell Penetration; exploit: metamagic knowledge (bonus: Empower Spell)'), (18, 'Meteor Swarm'),
                   (19, 'Extra Reservoir; exploit: swift consume'), (20, 'Capstone: Deep Reservoir')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Cloak of Resistance]]', ''), ('[[Ring of Protection]]', '')],
           weak=['Fire is the most resisted energy: carry [[Cone of Cold]] or an acid spell.', 'Two casting scores (Int and Cha) to raise.',
                 'Five exploits go to the archetype.'],
           eitr='Precise Shot loses its prerequisite and Point-Blank Shot needs Precise Shot: take Precise Shot first.', classes=A)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Mage Hunter', rating=3, tags=['control', 'anti-magic'],
           pitch='Built to beat other casters: counter their spells for a point and a slot, suppress or dispel their buffs by touch, and steal '
                 'the best one for yourself.',
           online='1st (counterspell); strong at 11th (greater counterspell and greater spell disruption).',
           round='No need to ready an action: counterspell is an immediate action. On your turn, [[Dispel Magic]] or spell disruption on the '
                 'enemy caster\'s best buff, then control the rest.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 18 (16 + 2), Wis 10, Cha 15. Cha adds to greater spell disruption\'s check.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]] and [[Classically Schooled]] (identify spells to counter them).'),
                  ('Exploits', '[[Counterspell]], [[Spell Disruption]], [[Potent Magic]], [[Quick Study]], [[Spell Tinkerer]], '
                               '[[Greater Counterspell]], [[Greater Spell Disruption]], [[Spell Thief]], [[Counter Drain]], [[Siphon Spell]].'),
                  ('Feats', '[[Improved Initiative]], [[Improved Counterspell]], [[Expanded Preparation]], [[Spell Penetration]], [[Quicken Spell]], [[Toughness]].'),
                  ('Spells', '[[Glitterdust]], [[Dispel Magic]], [[Slow]], [[Dimensional Anchor]], [[Greater Dispel Magic]], [[Mage\'s Disjunction]].')],
           levels=[(1, 'Improved Initiative, Improved Counterspell (human); exploit: counterspell'), (3, 'Expanded Preparation; exploit: spell disruption'),
                   (4, 'Glitterdust'), (5, 'Spell Penetration; exploit: potent magic'), (6, 'Dispel Magic, Slow'), (7, 'Toughness; exploit: quick study'),
                   (8, 'Dimensional Anchor'), (9, 'Expanded Preparation; exploit: spell tinkerer'), (11, 'Quicken Spell; greater exploit: greater counterspell'),
                   (12, 'Greater Dispel Magic'), (13, 'Greater Spell Penetration; greater exploit: greater spell disruption'),
                   (15, 'Expanded Preparation; greater exploit: spell thief'), (17, 'Iron Will; greater exploit: counter drain'),
                   (18, 'Mage\'s Disjunction'), (19, 'Persistent Spell; greater exploit: siphon spell'), (20, 'Capstone: Perfect Body, Flawless Mind')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Cloak of Resistance]]', ''), ('[[Ring of Wizardry]]', 'more slots to counter with')],
           weak=['Useless against foes who don\'t cast.', 'Counterspelling needs you to identify the spell first (Spellcraft).'],
           eitr='', classes=A)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Eldritch Font', rating=3, tags=['blast', 'nova'],
           pitch='More slots, fewer preparations, and a surge of +2 caster level and DC at the cost of fatigue. One spell prepared per level, '
                 'cast many times and surged when it matters.',
           online='3rd (eldritch surge); strong at 7th (rerolls) and 13th (forced save rerolls).',
           round='Round 1: the key spell with eldritch surge (+2 CL and DC). Later rounds: the same spell from your extra slots, boosted with '
                 'points instead (they don\'t stack with a surge). Rest is the only cure for the fatigue.',
           build=[('Race', '[[Human]] (Expanded Preparation offsets the lost preparation).'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 20 (18 + 2), Wis 10, Cha 10.'),
                  ('Archetype', '[[Eldritch Font]].'),
                  ('Traits', '[[Reactionary]] and [[Magical Lineage]].'),
                  ('Exploits', '[[Potent Magic]], [[Arcane Barrier]], [[Quick Study]], [[Metamagic Knowledge]], [[Greater Metamagic Knowledge]], [[Dimensional Slide]].'),
                  ('Feats', '[[Expanded Preparation]] (three times), [[Improved Initiative]], [[Persistent Spell]], [[Quicken Spell]], [[Toughness]].'),
                  ('Spells', '[[Glitterdust]], [[Slow]], [[Black Tentacles]], [[Wall of Force]], [[Disintegrate]], [[Forcecage]].')],
           levels=[(1, 'Expanded Preparation, Improved Initiative (human); exploit: potent magic; font of power'), (3, 'Toughness; eldritch surge'),
                   (4, 'New 2nd-level slots, with nothing prepared in them until 5th: consume them or use them for metamagic'),
                   (5, 'Expanded Preparation; exploit: arcane barrier; Glitterdust'), (7, 'Persistent Spell; improved surge; Slow'),
                   (9, 'Quicken Spell; exploit: quick study; Black Tentacles'),
                   (11, 'Expanded Preparation; exploit: metamagic knowledge (bonus: Dazing Spell); Wall of Force'),
                   (13, 'Spell Penetration; greater surge; Disintegrate'), (15, 'Greater Spell Penetration; greater exploit: greater metamagic knowledge (bonus: Extend Spell); Forcecage'),
                   (17, 'Iron Will; exploit: dimensional slide'), (19, 'Spell Focus (conjuration); exploit: armored mask'),
                   (20, 'Bottomless well (replaces magical supremacy)')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Ring of Wizardry]]', ''), ('[[Cloak of Resistance]]', '')],
           weak=['Fatigue, then exhaustion: two surges and you are slowed for the day.', 'One fewer spell prepared of each level, so each new spell '
                 'level has nothing prepared until the level after (or an Expanded Preparation).'],
           eitr='', classes=A)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Blade Adept', rating=3, tags=['melee', 'gish'],
           pitch='A rapier that grows into an intelligent black blade, magus arcana paid from the reservoir, and spellstrike for touch spells. '
                 'The arcanist\'s only real weapon build, held back by 1/2 BAB.',
           online='3rd (black blade); strong at 7th (spellstrike) and 9th ([[Hasted Assault]]).',
           round='Swift: [[Arcane Accuracy]] for your Int bonus on attacks. Standard: a touch spell such as [[Shocking Grasp]] or [[Vampiric Touch]] '
                 'delivered through the rapier with spellstrike. [[Mirror Image]] and [[Shield]] keep you alive.',
           build=[('Race', '[[Human]] or [[Elf]].'),
                  ('Scores', 'Str 8, Dex 16, Con 14, Int 18 (16 + 2), Wis 12, Cha 10.'),
                  ('Archetype', '[[Blade Adept]], bonded rapier.'),
                  ('Traits', '[[Focused Mind]] and [[Reactionary]].'),
                  ('Exploits', 'Magus arcana ([[Arcane Accuracy]], [[Hasted Assault]]), spell strike, Weapon Specialization (rapier), [[Potent Magic]], [[Arcane Barrier]].'),
                  ('Feats', '[[Weapon Finesse]], [[Combat Casting]], [[Weapon Focus]] (rapier), [[Arcane Strike]], [[Expanded Preparation]], [[Toughness]], '
                            '[[Improved Initiative]], [[Quicken Spell]].'),
                  ('Spells', '[[Shield]], [[Shocking Grasp]], [[Mirror Image]], [[Haste]], [[Vampiric Touch]], [[Greater Invisibility]], [[Transformation]].')],
           levels=[(1, 'Weapon Finesse, Combat Casting (human); sword bond (archetype); Shield, Shocking Grasp'), (3, 'Weapon Focus (rapier); black blade'),
                   (4, 'Mirror Image; Dex +1'), (5, 'Arcane Strike; adept exploit (archetype): magus arcana (arcane accuracy)'), (6, 'Haste, Vampiric Touch'),
                   (7, 'Expanded Preparation; adept exploit (archetype): spell strike'), (8, 'Greater Invisibility'), (9, 'Toughness'),
                   (11, 'Improved Initiative; adept exploit (archetype): Weapon Specialization (rapier)'),
                   (12, 'Transformation for a hard melee fight'), (13, 'Quicken Spell; adept exploit (archetype): magus arcana (hasted assault)'),
                   (15, 'Expanded Preparation; exploit: potent magic'), (17, 'Spell Penetration; exploit: arcane barrier'),
                   (19, 'Iron Will; exploit: dimensional slide'), (20, 'Capstone: With This Sword, on the black blade')],
           items=[('[[Headband of Vast Intelligence]]', 'Arcane Accuracy'), ('[[Bracers of Armor]]', 'AC with no spell failure'),
                  ('[[Spellguard Bracers]]', 'cast defensively'), ('[[Ring of Protection]]', '')],
           weak=['1/2 BAB: you hit like a wizard with a sword until Arcane Accuracy.', 'No armor; d6 hit points in melee.',
                 f'The black blade has an ego and a mission (Ask Your GM #{ask["blade"]}).'],
           eitr='Weapon Finesse is removed (finesse weapons use Dex to hit without it): spend that feat on Improved Initiative. Weapon Focus covers '
                'every light blade.', ask=[ask['blade']], classes=A)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Unlettered Arcanist', rating=3, tags=['healer', 'control', 'familiar'],
           pitch='Your spells live in a familiar, and you cast from the witch list with an arcanist\'s flexibility: healing, curses and '
                 'enchantments instead of fireballs. The familiar is a real companion from 1st.',
           online='1st (familiar and witch spells); strong at 8th and 10th when the witch list\'s big debuffs arrive.',
           round='Debuff the strongest foe, heal from slots when needed, and keep the familiar out of harm\'s way: it holds every spell you know.',
           build=[('Race', '[[Human]] or [[Elf]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 20 (18 + 2), Wis 10, Cha 10.'),
                  ('Archetype', '[[Unlettered Arcanist]].'),
                  ('Traits', '[[Reactionary]] and [[Magical Lineage]].'),
                  ('Exploits', '[[Potent Magic]], [[Quick Study]], [[Arcane Barrier]], [[Metamagic Knowledge]], [[Dimensional Slide]], [[Armored Mask]].'),
                  ('Feats', '[[Expanded Preparation]], [[Improved Initiative]], [[Improved Familiar]], [[Persistent Spell]], [[Quicken Spell]], [[Toughness]].'),
                  ('Spells', 'Witch spells: cure spells, [[Sleep]], [[Glitterdust]], [[Web]], [[Stinking Cloud]], [[Black Tentacles]], [[Hold Monster]], [[Feeblemind]], [[Heal]].')],
           levels=[(1, 'Expanded Preparation, Improved Initiative (human); familiar (archetype); exploit: potent magic'),
                   (3, 'Toughness; exploit: quick study'), (5, 'Persistent Spell; exploit: arcane barrier'), (7, 'Improved Familiar; exploit: metamagic knowledge (bonus: Extend Spell)'),
                   (9, 'Quicken Spell; exploit: dimensional slide'), (11, 'Expanded Preparation; exploit: armored mask'),
                   (13, 'Spell Penetration; exploit: swift consume'), (15, 'Expanded Preparation; greater exploit: greater metamagic knowledge (bonus: Dazing Spell)'),
                   (17, 'Greater Spell Penetration; exploit: spell disruption'), (19, 'Iron Will; greater exploit: greater spell disruption'),
                   (20, 'Capstone: magical supremacy')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Cloak of Resistance]]', ''), ('[[Ring of Wizardry]]', '')],
           weak=['Lose the familiar and you lose your spells until you replace it.', 'No [[Fireball]], [[Haste]] or [[Wall of Force]]: the '
                 'witch list is narrower.'],
           eitr='', classes=A)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Hidden University City Shapechanger', rating=2, tags=['shape', 'melee'],
           pitch='Polymorph yourself into a beast or a giant and keep casting: [[Hidden University City Shifter]] works like Natural Spell for a point, and '
                 '[[Altered Shifting]] changes form mid-fight.',
           online='8th ([[Beast Shape II]]); better at 12th ([[Form of the Dragon I]]) and 14th ([[Giant Form I]]).',
           round='Before the fight: [[Beast Shape II]] or a dragon form. In the fight, natural attacks, or a point to cast while transformed.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 20 (18 + 2), Wis 10, Cha 10. Polymorph sets your body\'s scores.'),
                  ('Archetype', 'None (or [[Brown-Fur Transmuter]] for +2 on a form\'s ability bonus).'),
                  ('Traits', '[[Focused Mind]] and [[Reactionary]].'),
                  ('Exploits', '[[Potent Magic]], [[Hidden University City Shifter]], [[Quick Study]], [[Arcane Barrier]], [[Altered Shifting]], [[Metamagic Knowledge]].'),
                  ('Feats', '[[Extend Spell]], [[Improved Initiative]], [[Spell Focus]] (transmutation), [[Expanded Preparation]], [[Toughness]], [[Quicken Spell]].'),
                  ('Spells', '[[Enlarge Person]], [[Alter Self]], [[Beast Shape I]], [[Beast Shape II]], [[Form of the Dragon I]], [[Giant Form I]], [[Shapechange]].')],
           levels=[(1, 'Extend Spell, Improved Initiative (human); exploit: potent magic; Enlarge Person'), (3, 'Spell Focus (transmutation); exploit: lepidstadt shifter'),
                   (4, 'Alter Self'), (5, 'Toughness; exploit: quick study'), (6, 'Beast Shape I'), (7, 'Expanded Preparation; exploit: arcane barrier'),
                   (8, 'Beast Shape II'), (9, 'Combat Casting; exploit: altered shifting'), (11, 'Quicken Spell; exploit: metamagic knowledge (bonus: Persistent Spell)'),
                   (12, 'Form of the Dragon I'), (13, 'Expanded Preparation; exploit: dimensional slide'), (14, 'Giant Form I'),
                   (15, 'Spell Penetration; exploit: armored mask'), (17, 'Iron Will; exploit: feral shifting'), (18, 'Shapechange'),
                   (19, 'Expanded Preparation; exploit: swift consume'), (20, 'Capstone: Perfect Body, Flawless Mind')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Amulet of Natural Armor]]', 'stacks with most forms'), ('[[Cloak of Resistance]]', '')],
           weak=['1/2 BAB: forms give strength, not accuracy.', 'Altered shifting lowers the spell\'s caster level each time.'],
           eitr='', classes=A)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Spell Specialist', rating=2, tags=['control', 'blast'],
           pitch='A few signature spells, always available without preparing them, at +1 DC, with points to bend lines, shape bursts and dismiss '
                 'them as a swift action.',
           online='1st (first signature spell); best at 8th to 10th with [[Black Tentacles]] and [[Cone of Cold]] reshaped to fit the fight.',
           round='Your signature control spell at +1 DC (and +2 more for a point with Potent Magic), shaped with spellwarp so allies stay out.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 20 (18 + 2), Wis 10, Cha 10.'),
                  ('Archetype', '[[Spell Specialist]]: signature spells [[Grease]], [[Glitterdust]], [[Slow]], [[Black Tentacles]], [[Cone of Cold]] and so on.'),
                  ('Traits', '[[Magical Lineage]] and [[Reactionary]].'),
                  ('Exploits', '[[Potent Magic]] (3rd), [[Quick Study]], [[Arcane Barrier]], [[Metamagic Knowledge]], [[Dimensional Slide]].'),
                  ('Feats', '[[Expanded Preparation]], [[Improved Initiative]], [[Spell Focus]] (conjuration), [[Persistent Spell]], [[Quicken Spell]].'),
                  ('Spells', 'Signature spells, then [[Haste]], [[Dimension Door]], [[Teleport]].')],
           levels=[(1, 'Expanded Preparation, Improved Initiative (human); signature spell (archetype): Grease'), (3, 'Spell Focus (conjuration); exploit: potent magic'),
                   (4, 'signature spell: Glitterdust'), (5, 'Persistent Spell; exploit: quick study'), (6, 'signature spell: Slow; Haste'),
                   (7, 'Expanded Preparation'), (8, 'signature spell: Black Tentacles'), (9, 'Quicken Spell; exploit: arcane barrier'),
                   (10, 'signature spell: Cone of Cold; Teleport'), (11, 'Toughness; exploit: metamagic knowledge (bonus: Dazing Spell)'),
                   (13, 'Expanded Preparation'), (15, 'Spell Penetration; exploit: dimensional slide'), (17, 'Greater Spell Penetration; exploit: armored mask'),
                   (19, 'Iron Will'), (20, 'Capstone: magical supremacy')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Cloak of Resistance]]', '')],
           weak=['An arcanist already casts spontaneously: a signature spell still costs a preparation of its level.', 'Four exploits lost.'],
           eitr='', classes=A)

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Hidden Jungle Academy Scholar', rating=3, tags=['prestige', 'healer', 'control'],
           pitch='A good-aligned arcanist of the Hidden Jungle Academy: druid and good cleric spells cast for points, Spell Mastery at 5th, then ten levels of '
                 'the [[Hidden Jungle Academy Arcanist]] prestige class with full casting, halcyon druid spells and spell mastery tricks.',
           online='5th (Spell Mastery); strong from 7th in the prestige class.',
           round='Arcane control as usual, with a druid or good cleric spell from halcyon spell lore when the arcane list lacks the answer: '
                 '[[Barkskin]], [[Cure Light Wounds|cure spells]] or a holy smite.',
           build=[('Race', '[[Human]] or [[Elf]]. Good alignment.'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 20 (18 + 2), Wis 10, Cha 10.'),
                  ('Classes', 'Arcanist 6 / [[Hidden Jungle Academy Arcanist]] 10 / Arcanist 4. Caster level 20.'),
                  ('Archetype', '[[Hidden Jungle Academy Initiate]].'),
                  ('Exploits', '[[Potent Magic]] (3rd), [[Quick Study]] (7th, from your later arcanist levels: arcanist 7 is character level 17).'),
                  ('Feats', '[[Scholar]], [[Improved Initiative]], [[Spell Focus]] (conjuration), Spell Mastery (free at 5th), [[Expanded Preparation]], [[Quicken Spell]].'),
                  ('Spells', '[[Grease]], [[Glitterdust]], [[Haste]], [[Black Tentacles]], [[Wall of Force]], plus druid and good cleric spells.')],
           levels=[(1, 'Arcanist 1: Scholar, Improved Initiative (human); halcyon spell lore'), (3, 'Arcanist 3: Spell Focus (conjuration); exploit: potent magic'),
                   (5, 'Arcanist 5: Expanded Preparation; Spell Mastery (archetype bonus feat)'), (6, 'Arcanist 6: 3rd-level arcane spells'),
                   (7, 'Hidden Jungle Academy Arcanist 1: Persistent Spell; halcyon magic'), (9, 'MA 3: Quicken Spell'),
                   (10, 'MA 4: spontaneous spell mastery'), (11, 'MA 5: Expanded Preparation'), (13, 'MA 7: Spell Penetration'),
                   (15, 'MA 9: Toughness; holy arcana'), (16, 'MA 10: timeless body'), (17, 'Arcanist 7: Greater Spell Penetration; exploit: quick study'),
                   (18, 'Arcanist 8: 9th-level arcane spells'), (19, 'Arcanist 9: Expanded Preparation'), (20, 'Arcanist 10: caster level 20')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Cloak of Resistance]]', '')],
           weak=['Good alignment and Hidden Jungle Academy ties.', 'Only a handful of exploits: the prestige class doesn\'t add any.'],
           eitr='', ask=[ask['regional']], multiclass='Hidden Jungle Academy Arcanist advances arcane casting at every level, so your spells keep pace. '
                'The Hidden Jungle Academy Initiate\'s reservoir counts its levels too.',
           classes=[['Arcanist', 10], ['Hidden Jungle Academy Arcanist', 10]],
           sequence=[['Arcanist', 6], ['Hidden Jungle Academy Arcanist', 10], ['Arcanist', 4]])
