"""Mesmerist tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and spell progression were read from each class's table ("+1 level" column) and text in builder-ref.
A mesmerist casts psychic spells, so every prestige class that needs arcane or divine spells is closed to it."""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the mesmerist class, and what it costs', key='multiclass')
    c.bottom('Stay a mesmerist. Your stare penalty, painful stare, bold stares, tricks and spells all follow mesmerist level, so every level elsewhere '
             'costs several features at once. The prestige classes that keep full casting are the [[Enchanting Courtesan]] (higher DCs against '
             'unaware foes), the [[Veiled Illusionist]] (a sorcerer/wizard illusion spell added each level) and the [[Evangelist]] (keeps every '
             'mesmerist feature from its 2nd level).')
    c.callout('faq', 'Psychic, not arcane or divine',
              f'Mesmerist spells are psychic. Prestige classes that ask for arcane spells (Arcane Trickster, Eldritch Knight, Dragon Disciple, Mystic '
              f'Theurge, Arcane Archer) or divine spells are usually read as closed to a mesmerist (Ask Your GM #{ask["arcane"]}). Classes that ask for "spells" or '
              '"spells of Nth level" are open. A class that adds "+1 level of spellcasting class" gives spells per day, spells known and caster level only, '
              'never tricks, stares or touch treatment.')
    c.rated('multiclass', '''
3 | Unchained Rogue 2 | Sneak attack +1d6, finesse training and a talent for a feint fighter: every feint, Misdirection trick and Perturbing Stare turns it on. Costs two caster levels for the whole game. | ref=no
2 | Paladin 2 | Cha to every save (divine grace) and smite evil, with heavy armor. Lawful good only, two caster levels lost. | ref=no
2 | Oracle 1 or Sorcerer 1 | Two more 0-level spells and a mystery or bloodline power, still Charisma. Weak for a whole caster level. | ref=no
1 | Any other dip | Stare penalty, painful stare, tricks a day and spell levels all slow down. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Enchanting Courtesan | d6, 6 + Int skills, casting at 9 of 10 levels. Covert spells (cast unnoticed with Bluff), enchanting touch (deliver enchantments and divinations by touch, –4 to notice), +1 to +3 DC and spell resistance checks against unaware foes, overwhelming touch (roll twice on saves) at 8th, touch of ecstasy at 10th. Spell Focus (enchantment or divination), Bluff 5, Sense Motive 5, Knowledge (arcana) 2, Perform (act or dance) 2, two divination and two enchantment spells (one of each 2nd level or higher). Entry at mesmerist 5. The face and spy\'s home. |
4 | Evangelist | From its 2nd level every level counts as a mesmerist level for every class feature (aligned class), on its own d8, 3/4 BAB and good Reflex. Protective grace (+1, then +2 dodge AC) and divine boons. Needs Deific Obedience and 5 ranks in a skill other than Knowledge (religion). Costs one mesmerist level overall. | ask={ask["obedience"]}
3 | Veiled Illusionist | d6, 2 + Int skills, casting at all 10 levels. Add a sorcerer/wizard illusion spell to your list each level (Hidden Illusion Goddess\'s human veil), disguise self from a veil pool, a true seeing flash and a real polymorph disguise at 10th. Spell Focus (illusion), Bluff 5, Disguise 5, Knowledge (arcana) 2, three illusion spells (one 2nd level or higher). Entry at mesmerist 5. Loses tricks, stares and touch treatment growth. |
3 | Argent Dramaturge | d6, casting at all 10 levels, argent performances against evil outsiders (banishment at 9th). Skill Focus (Perform), Perform (sing) 6, Spellcraft 6, Knowledge (arcana) 2 and (history) 2, a 2nd-level language-dependent or sonic spell ([[Suggestion]] counts). |
3 | Ritualist | Casting at all 10 levels and occult ritual tools. Knowledge (arcana or history) 8 ranks, 3rd-level spells, membership in an occult group and a ritual already cast. | ask={ask["regional"]}
2 | Esoteric Knight | d10, full BAB, a bonus combat feat at odd levels, psychic esoterica; casting only at even levels. Needs BAB +5 (mesmerist 7) and psychic spells. For a weapon mesmerist willing to lose five caster levels. |
2 | MathFinder Savant | Casting at 9 of 10 levels and scroll, wand and identification tricks. Magical Aptitude, an item creation feat, and 5 ranks in Knowledge (arcana), Spellcraft and Use Magic Device. |
1 | Umbral Court Agent | Casting at 7 of 10 levels. Lawful evil, a specific faith and Deceitful. |
1 | Loremaster | Seven different divination spells known, which a mesmerist can\'t spare. |
''', title='Prestige classes', sort=True)
    c.callout('tip', 'Should you take a prestige class?',
              'Take one only when its main feature is the reason you play. The Enchanting Courtesan suits a face or spy whose targets rarely see '
              'the spell coming, and the Veiled Illusionist suits an illusionist who wants the sorcerer/wizard illusion list. Both stop your stare '
              'penalty, painful stare, tricks a day and bold stares from growing for ten levels, so finish your last mesmerist levels at 16th to 20th '
              'for the higher stare and the capstone. The Build Paths for both classes show the full plan. Every other class here costs more than '
              'it gives a mesmerist, except the Evangelist where your deity allows it.')
    c.table(['Prestige class', 'Earliest entry', 'What the mesmerist gives up'], [
        ['Enchanting Courtesan', 'Mesmerist 5 (5 ranks)', 'One caster level, and stare, trick and touch growth while in it'],
        ['Evangelist', 'Mesmerist 5 (5 ranks)', 'One mesmerist level (its 1st level)'],
        ['Veiled Illusionist', 'Mesmerist 5 (5 ranks)', 'Stare, trick and touch growth while in it'],
        ['MathFinder Savant', 'Mesmerist 5 (5 ranks)', 'One caster level, and stare and trick growth'],
        ['Argent Dramaturge', 'Mesmerist 6 (6 ranks)', 'Stare, trick and touch growth while in it'],
        ['Esoteric Knight', 'Mesmerist 7 (BAB +5)', 'Half the caster levels taken in it'],
        ['Ritualist', 'Mesmerist 8 (8 ranks)', 'Stare, trick and touch growth while in it'],
    ], [0.24, 0.24, 0.52], title='Prestige entry timing')
    c.table(['Plan', 'Caster level at 20th', 'Stare, tricks and bold stares at 20th'], [
        ['Mesmerist 20', '20', 'Full, with the rule minds capstone'],
        ['Mesmerist 18 / Unchained Rogue 2', '18', 'As an 18th-level mesmerist, no capstone'],
        ['Mesmerist 10 / Enchanting Courtesan 10', '19', 'As a 10th-level mesmerist'],
        ['Mesmerist 10 / Veiled Illusionist 10', '20', 'As a 10th-level mesmerist'],
        ['Mesmerist 10 / Evangelist 10', '19', 'As a 19th-level mesmerist, no capstone'],
        ['Mesmerist 10 / Esoteric Knight 10', '15', 'As a 10th-level mesmerist'],
    ], [0.38, 0.2, 0.42], title='What a plan costs by 20th level')
    c.p('Requirements above are from each prestige class\'s rules text in the reference files. Deity rules (Evangelist) depend on your deity\'s '
        'own entry, which this tome does not cover.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('Buy a [[Headband of Alluring Charisma]] first: higher DCs, more spells, more tricks and a better Will. Then a [[Cloak of Resistance]], a '
             '[[Belt of Physical Might]] for Dex and Con and a [[Runestone of Power]], the spontaneous caster\'s free spell. The [[Mask of the Mesmerist]] '
             'is the class item: longer stare, –2 on the stare target\'s attacks against you and a free trick a day.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A [[Mesmerist\'s kit]], studded leather or a chain shirt, a light crossbow or hand crossbow, a wand of [[Cure Light Wounds]] (Use Magic Device), [[Remove Fear]] scrolls.'],
        ['4 to 6', '[[Headband of Alluring Charisma]] +2, [[Cloak of Resistance]] +1, a mithral chain shirt, a 1st-level [[Runestone of Power]].'],
        ['7 to 9', '[[Belt of Physical Might]] (Dex and Con) +2, [[Ring of Protection]] +1, a lesser [[Rod of Metamagic, Extend|extend rod]].'],
        ['10 to 12', '+4 headband, [[Mask of the Mesmerist]] (a head-slot item, so a headband still fits), a lesser [[Rod of Metamagic, Persistent|persistent rod]].'],
        ['13 and up', '+6 headband, [[Ring of Freedom of Movement]], higher runestones, a [[Tome of Leadership and Influence]].'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Headband of Alluring Charisma | DCs, bonus spells, trick uses, touch treatment uses and towering ego all rise. |
4 | Mask of the Mesmerist | +10 ft. stare range, stare targets take –2 to attack you, and one free trick a day that doesn\'t count against your active limit. 25,000 gp, head slot. |
4 | Runestone of Power | Once a day, cast a spell of its level without a slot. Made for spontaneous casters. |
4 | Cloak of Resistance | Saves; Fortitude is your weak one. |
4 | Belt of Physical Might | Dex and Con together. |
4 | Rod of Metamagic, Persistent | Three persistent spells a day without a higher slot (still the longer casting time). |
4 | Ring of Protection | Deflection AC, also against touch. |
3 | Rod of Metamagic, Extend | Long buffs and charms. |
3 | Chain shirt | +4 armor in light armor; buy it in mithral (a special material) for a lower check penalty and more Dex. |
3 | Amulet of Natural Armor | AC. |
3 | Handy Haversack | Wands and scrolls as a move action. |
3 | Ring of Freedom of Movement | Grapples and paralysis don\'t stop you. |
3 | Tome of Leadership and Influence | Inherent Charisma. |
3 | Circlet of Persuasion | +3 on Charisma-based checks for a face. Head slot, so it competes with the mask. |
2 | Hypnotic Tattoo | While you perform, one creature that sees the tattoo takes –2 on Perception and Sense Motive. A distraction for a spy. Needs a tattooist. |
1 | Pearl of Power | Recalls a prepared spell, so it does nothing for a mesmerist. Buy a runestone of power. |
''', title='Magic items', sort=True)
