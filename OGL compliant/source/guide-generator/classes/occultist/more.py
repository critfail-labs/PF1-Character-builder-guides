"""Occultist tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and spell progression were read from each class's table ("+1 level" column) and text in builder-ref.
An occultist casts psychic spells (the Silksworn arcane, the Reliquarian divine), so prestige classes that need arcane or divine spells
are closed to most occultists. Item texts are from builder-ref (magic-items, equipment)."""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the occultist class, and what it costs', key='multiclass')
    c.bottom('Stay an occultist. Mental focus, focus powers, schools, spells known and every resonant power cap follow occultist level, so every '
             'level elsewhere costs several features at once. The one prestige class that suits a weapon occultist is the [[Esoteric Knight]] '
             '(full BAB and five bonus combat feats for five lost caster levels). The [[Ritualist]] and [[MathFinder Savant]] keep casting but '
             'stop focus from growing; the [[Evangelist]] keeps every occultist feature from its 2nd level.')
    c.callout('faq', 'Psychic, not arcane or divine',
              f'Occultist spells are psychic. Prestige classes that ask for arcane spells (Eldritch Knight, Arcane Trickster, Dragon Disciple, '
              f'Mystic Theurge, Arcane Archer) or divine spells are usually read as closed (Ask Your GM #{ask["arcane"]}); the [[Silksworn]] casts '
              'arcane spells and the [[Reliquarian]] divine ones, which opens those doors. Classes that ask for "spells", "psychic spells" or '
              '"spells of Nth level" are open. A class that adds "+1 level of spellcasting" gives spells per day, spells known and caster level '
              'only: never mental focus, focus powers, new schools or resonant power growth. The build checks in this tome count prestige '
              'casting only for arcane and divine classes, so the Build Paths state an occultist\'s real casting in words.')
    c.rated('multiclass', '''
3 | Fighter 1 or 2 | Heavy armor, tower shields and one or two combat feats; a fighter level also counts for Weapon Specialization. Costs a whole caster level and a point of focus each. | ref=no
2 | Paladin 2 | Charisma to all saves and smite evil. Lawful good, and a weak Charisma for an occultist. | ref=no
2 | Kineticist 1 | A kinetic blast as a ranged backup and the Esoteric Knight door. Costs a caster level for an at-will attack you already have in energy ray. | ref=no
1 | Any other dip | Focus pool, powers, schools, spell levels and resonant caps all slow down. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Esoteric Knight | d10, full BAB, 4 + Int skills. A bonus combat feat at 1st, 3rd, 5th, 7th and 9th (its levels count as fighter levels for feats), and psychic esoterica at even levels (eldritch armor adds Int to armor enhancement, eldritch weapon, battle mind). Casting advances at 2nd, 4th, 6th, 8th and 10th only. Needs BAB +5 (occultist 7) and 1st-level psychic spells. The gish\'s prestige class: you trade five caster levels and all focus growth for BAB and feats. |
3 | Evangelist | From its 2nd level every level counts as an occultist level for every class feature (aligned class), on its own d8 and 3/4 BAB. Needs Deific Obedience and a deity, plus BAB +5, 3rd-level spells or 5 ranks in a skill other than Knowledge (religion). Costs one occultist level overall. | ask={ask["deity"]}
3 | Ritualist | d6, casting at all 10 levels, esoteric discoveries for occult rituals. Knowledge (arcana or history) 8 ranks, 3rd-level spells, membership in an occult group and one occult ritual already cast. Entry at occultist 8. Focus and powers stop growing for ten levels. | ask={ask["regional"]}
3 | MathFinder Savant | d6, casting at 9 of 10 levels, adept activation of scrolls and wands, item mastery at 10th. Magical Aptitude, an item creation feat, 5 ranks in Knowledge (arcana), Spellcraft and Use Magic Device, 2nd-level spells. Entry at occultist 5. Magic item skill already covers most of what it gives. |
2 | Enchanting Courtesan | d6, casting at 9 of 10 levels; covert spells, enchanting touch, higher DCs against unaware foes. Spell Focus (enchantment or divination), Bluff 5, Sense Motive 5, two divination and two enchantment spells (one of each 2nd level or higher). Entry at occultist 5 with both schools. |
2 | Veiled Illusionist | d6, casting at all 10 levels and a sorcerer/wizard illusion spell added each level. Spell Focus (illusion), Bluff 5, Disguise 5, three illusion spells (one 2nd level or higher): occultist 7, or 5 with illusion picked twice. |
1 | Loremaster | Seven divination spells known (one 3rd level or higher), three metamagic or item creation feats and Skill Focus. An occultist needs divination picked twice and reaches it only at 10th. |
''', title='Prestige classes', sort=True)
    c.table(['Prestige class', 'Earliest entry', 'What the occultist gives up'], [
        ['Esoteric Knight', 'Occultist 7 (BAB +5)', 'Five caster levels; focus, powers and schools frozen for ten levels'],
        ['Evangelist', 'Occultist 5 (5 ranks)', 'One occultist level (its 1st level)'],
        ['MathFinder Savant', 'Occultist 5 (5 ranks)', 'One caster level; focus, powers and schools frozen'],
        ['Enchanting Courtesan', 'Occultist 5 (5 ranks)', 'One caster level; focus, powers and schools frozen'],
        ['Veiled Illusionist', 'Occultist 5 to 7', 'Focus, powers and schools frozen'],
        ['Ritualist', 'Occultist 8 (8 ranks)', 'Focus, powers and schools frozen'],
    ], [0.24, 0.24, 0.52], title='Prestige entry timing')
    c.table(['Plan', 'Casts as an occultist of level', 'Focus powers, schools and resonant caps at 20th'], [
        ['Occultist 20', '20', 'Full, with implement mastery'],
        ['Occultist 7 / Esoteric Knight 10 / Occultist 3', '15', 'As a 10th-level occultist (BAB +17)'],
        ['Occultist 10 / Evangelist 10', '19', 'As a 19th-level occultist, no capstone'],
        ['Occultist 8 / Ritualist 10 / Occultist 2', '20', 'As a 10th-level occultist'],
        ['Occultist 5 / MathFinder Savant 10 / Occultist 5', '19', 'As a 10th-level occultist'],
    ], [0.4, 0.22, 0.38], title='What a plan costs by 20th level')
    c.callout('tip', 'Should you take a prestige class?',
              'Rarely. An occultist\'s power is in focus powers, and every prestige class here freezes them. The Esoteric Knight is the one '
              'worth it, for a weapon occultist who wants full BAB and feats more than 5th- and 6th-level spells: see the Build Path. The '
              'Evangelist is nearly free if your deity allows it.')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level, and which items clash with your resonant powers', key='gear')
    c.bottom('Buy a [[Headband of Vast Intelligence]] first: DCs, bonus spells, skill ranks and 1 more focus point per +2. Then armor and a '
             '[[Ring of Protection]], and a [[Runestone of Power]]. Skip the items your resonant powers already give: a belt of physical might '
             'duplicates physical enhancement, and a cloak of resistance duplicates warding talisman. Carry a spare 10 gp '
             '[[Occultist\'s implement]] for every school.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'An [[Occultist\'s kit]] (two implements), a spare implement per school, a breastplate or chain shirt and a heavy shield for a '
                   'gish, a wand of [[Cure Light Wounds]] (magic item skill), a longbow or crossbow.'],
        ['4 to 6', '[[Headband of Vast Intelligence]] +2, a mithral breastplate, [[Ring of Protection]] +1, a 1st-level [[Runestone of Power]].'],
        ['7 to 9', 'Armor with the mental focus quality, an [[Amulet of Natural Armor]], a [[Handy Haversack]] for wands, a [[Refocusing Rod]].'],
        ['10 to 12', '+4 headband, [[Ring of Freedom of Movement]] or a [[Cloak of Displacement (Minor)|minor cloak of displacement]], higher runestones.'],
        ['13 and up', '+6 headband, a [[Tome of Clear Thought]], [[Rod of Metamagic, Quicken|quicken rods]], belt slot for something your resonant powers don\'t give.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Headband of Vast Intelligence | DCs, bonus spells, skills and mental focus (level + Int) all rise. |
4 | Runestone of Power | Once a day, cast a spell of its level without a slot. Made for spontaneous casters. |
4 | Refocusing Rod | Once a day, shift focus without losing a point. 5,000 gp. |
4 | Mental focus (armor quality) | +2 on concentration and, once a day after an hour attuning, 1 more point of mental focus while you wear the armor. +3,000 gp. | db=Mental Focus
4 | Ring of Protection | Deflection AC, also against touch. |
4 | Occultist's implement | A 10 gp nonmagical implement. A spare for each school means a lost implement never stops your casting. |
3 | Amulet of Natural Armor | AC. |
3 | Handy Haversack | Wands and scrolls as a move action. |
3 | Ring of Freedom of Movement | Grapples and paralysis don\'t stop you. |
3 | Tome of Clear Thought | Inherent Intelligence, which stacks with the headband. |
3 | Rod of Metamagic, Quicken | A swift-action spell plus a focus power in one round. |
2 | Cloak of Resistance | Doesn\'t stack with warding talisman. Buy it if you have no abjuration, or lend your abjuration implement and wear the cloak. |
2 | Belt of Physical Might | Doesn\'t stack with physical enhancement on the same score. Buy it for a score your transmutation implement doesn\'t raise. |
''', title='Magic items', sort=True)
    c.callout('tip', 'Your implements can be magic items',
              'An implement only needs to be an item of the right kind: a belt, boots or weapon for transmutation, a cloak, amulet, armor or shield '
              'for abjuration, a headband or goggles for divination. Make your magic items your implements and you carry nothing extra: a +1 '
              'weapon is a transmutation implement, a ring of protection an illusion implement, a headband of vast intelligence a divination '
              'implement. Nonmagical implements don\'t take a magic item slot even when worn.')
