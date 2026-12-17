"""Inquisitor tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in the reference files (prestige.md, via
scripts/prest.py). Item notes and prices are from the item texts in builder-ref (scripts/peek.py).
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the inquisitor class, and what it costs', key='multiclass')
    c.bottom('Most inquisitors should stay inquisitors: judgment uses, second and third judgment, bane, teamwork feats and spells all follow '
             'inquisitor level. The [[Evangelist]] is the one prestige class that keeps your class features going. A one-level fighter dip '
             'buys heavy armor, martial weapons and a feat.')
    c.p(f'The inquisitor class text has no rule against multiclassing. Deity-bound prestige classes need a patron deity and an alignment close '
        f'to it (Ask Your GM #{ask["deity"]}); organization classes need a deed or an invitation (#{ask["regional"]}).', 'small')
    c.rated('multiclass', '''
3 | Fighter 1 | Heavy armor, all martial weapons and a bonus combat feat. Costs a spell level\'s timing and a judgment use. | ref=no
2 | Paladin 2 | Smite evil and Cha to saves. Needs lawful good and the paladin\'s code. | ref=no
2 | Barbarian 1 | Rage and fast movement. You can\'t cast spells while raging. | ref=no
1 | Any other dip | Judgment, bane, teamwork feats and spells all follow inquisitor level; a dip delays each of them. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Evangelist | d8, 3/4 BAB, good Reflex. From 2nd, every evangelist level counts as an inquisitor level for all class features (aligned class), so you lose only one level. Protective grace (+1 dodge AC), skills, and three divine boons from your deity. Needs a single deity, an alignment within one step of it, and the deity\'s obedience. | ask={ask["deity"]}
3 | Divine Scion | d8, 3/4 BAB, good Will, +1 level of spellcasting at every level, but no judgment, bane or teamwork feats. Domain specialization (3rd), divine wrath (4th). Needs Iron Will, Weapon Focus with your deity\'s weapon, Knowledge (planes), Knowledge (religion) and Spellcraft 5 ranks, and the same alignment as your deity. For a caster inquisitor. | ask={ask["deity"]}
3 | Sentinel | d10, full BAB, good Fort. Symbolic weapon (+1 to +4 sacred attack and damage with your deity\'s weapon), two bonus feats, divine boons, but no spells. Needs BAB +5, Deific Obedience and Weapon Focus with your deity\'s weapon. | ask={ask["deity"]}
2 | Hidden Order Knight Signifer | d8, 3/4 BAB, +1 level of spellcasting at every level. Armor training for casters, discern lies, a mask. Needs a lawful alignment, Warrior Priest or Arcane Armor Training, Intimidate 2, Knowledge (planes) and Spellcraft 5 ranks, 3rd-level spells, and slaying a devil with more Hit Dice than your level, witnessed by a Hidden Order Knight. | ask={ask["regional"]}
2 | Hidden Order Knight | d10, full BAB. Smite chaos, Hidden Order Knight armor and an order. Needs a lawful alignment, heavy armor proficiency (a fighter level or a feat), BAB +5, Intimidate 5 and Knowledge (planes) 2 ranks, and slaying a devil. No spells. | ask={ask["regional"]}
2 | Mammoth Rider | d12, full BAB. A huge steed that grows. Needs BAB +6, Handle Animal and Ride 9 ranks, Survival 5 ranks and an animal companion with 6 Hit Dice: only a [[Sacred Huntsmaster]] has one. | ask={ask["regional"]}
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. Prestige class '
        'levels don\'t advance judgment, bane or teamwork feats unless the class says so; the evangelist\'s aligned class does. Each prestige '
        'class also gets its own short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A breastplate and your best weapon, then the big three ([[Cloak of Resistance]], [[Belt of Giant Strength]] or [[Belt of '
             'Incredible Dexterity]], [[Ring of Protection]]). The [[Bane Baldric]] makes your bane five levels higher: greater bane at 7th. '
             'Spontaneous casters gain most from a [[Page of Spell Knowledge]].')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A breastplate or chainmail; your weapon (your deity\'s, a simple weapon or a longbow); a backup ranged weapon. Potions or '
                   'a wand of cure light wounds.'],
        ['4 to 6', '+1 weapon, [[Cloak of Resistance]] +1, [[Headband of Inspired Wisdom]] +2. An archer buys a composite longbow that matches '
                   'its Strength.'],
        ['7 to 9', '[[Belt of Giant Strength]] +2 (or [[Belt of Incredible Dexterity]] for a bow), [[Bane Baldric]] (10,000 gp), [[Ring of '
                   'Protection]] +1, mithral armor.'],
        ['10 to 12', '+2 or +3 weapon, [[Amulet of Natural Armor]] +2, [[Page of Spell Knowledge]] for a spell you lack, [[Stole of Justice]] '
                     'for a face.'],
        ['13 and up', '[[Belt of Physical Might]], [[Ring of Freedom of Movement]], higher headbands and cloaks.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Bane Baldric | An inquisitor wearing it uses bane and greater bane as five levels higher: 4d6 from 7th. 10,000 gp. |
5 | Cloak of Resistance | +1 to +5 on all saves. Reflex is your weak save. |
5 | Headband of Inspired Wisdom | +2 to +6 Wis: spells, initiative, monster lore and inquisition powers. |
5 | Belt of Giant Strength | +2 to +6 Str for melee. |
4 | Belt of Incredible Dexterity | +2 to +6 Dex for a bow, and AC. |
4 | Page of Spell Knowledge | A spontaneous caster adds one spell from its list to its spells known while it carries the page. 1,000 gp for a 1st-level spell, 4,000 for 2nd, 9,000 for 3rd. |
4 | Ring of Protection | +1 to +5 deflection AC. |
4 | Amulet of Natural Armor | +1 to +5 natural armor. |
3 | Inquisitor\'s Bastion Vambraces | Under the protection judgment, its AC bonus also adds to CMD and to casting defensively. 4,000 gp. |
3 | Ring of Tactical Precision | +1 to every bonus from a teamwork feat or aid another, and lend one teamwork feat to the wearer. 11,000 gp. |
3 | Stole of Justice | +5 Sense Motive, zone of truth 5 minutes a day, and faster detect alignment. 18,000 gp. |
3 | Jurist | A +1 weapon quality: while you use judgment, +1 to +3 enhancement on Perception and CMD. |
3 | Exorcist\'s Aspergillum | Detect undead with your detect alignment; once a day spend a judgment use to make your spells of 3rd level or lower work fully on incorporeal foes. 8,000 gp. |
2 | Ring of Freedom of Movement | Constant freedom of movement. |
''')
