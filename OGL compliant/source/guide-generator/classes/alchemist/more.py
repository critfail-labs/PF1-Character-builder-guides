"""Alchemist tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in builder-ref (bq.py class NAME --text).
Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the alchemist class, and what it costs', key='multiclass')
    c.bottom('Most alchemists should stay single-classed: every level elsewhere costs a bomb die, a discovery or an extract level. The one strong '
             'exit is the [[Master Chymist]] for a mutagen brute (its levels add to bomb damage and advance extracts at 7 of 10 levels). A rogue '
             'dip adds sneak attack that stacks with the [[Vivisectionist]]\'s.')
    c.rated('multiclass', '''
3 | Rogue (Unchained) 1 to 2 | Sneak attack, which stacks with a vivisectionist\'s for dice, plus finesse training and 8 + Int skills. Costs a bomb die and a discovery. | ref=no
2 | Fighter 1 | Medium and heavy armor, shields, martial weapons and a combat feat for a mutagen brute. Delays extracts by a level. | ref=no
2 | Barbarian (Unchained) 1 | Rage (its bonuses are a different type from the mutagen\'s, so both apply) and fast movement for a brute. Not lawful. | ref=no
1 | Any other dip | Bombs, discoveries and extracts all follow alchemist level. Investigator and alchemist share many ideas but their alchemy doesn\'t stack. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Master Chymist | d10, full BAB, good Fort and Ref. Mutagenic form (an alter ego in mutagen form, switched with mutate 2 to 5 times a day), advanced mutagens every even level, brutality (+2 to +6 damage) and bomb-thrower: master chymist levels add to alchemist levels for bomb damage. +1 alchemist level at 2nd, 3rd, 5th, 6th, 7th, 9th and 10th. Needs 3rd-level extracts (alchemist 7) and the mutagen with feral mutagen or infuse mutagen. |
2 | Hidden Poisoners Guild Poisoner | d8, 3/4 BAB. Poison mastery and tricks, trapster, and +2d6 sneak attack by 10th. Needs Craft (alchemy), Craft (traps), Heal and Sleight of Hand 5 ranks, the poison use feature and 1,000 gp of poisons donated to the guild. Only for a dedicated poisoner. | ask={ask["regional"]}
2 | Hidden Elixir Land Alchemist | d6, 1/2 BAB. Healing solutions, Hidden Elixir Land discoveries, curative enhancements, and bombs at 3rd, 6th and 9th. Needs Brew Potion, Craft (alchemy), Knowledge (nature), Profession (herbalist) and Spellcraft 5 ranks, and 2nd-level extracts. Whether its "+1 level of arcane spellcasting" advances extracts is a GM call. | ask={ask["prestige"]}
2 | Shadowdancer | Hide in plain sight, shadow jump and a shadow companion for a stealthy vivisectionist. Needs Stealth 5 ranks, Perform (dance) 2 ranks, Combat Reflexes, Dodge and Mobility. Costs sneak attack and extract levels. |
1 | Brewkeeper | d8, 3/4 BAB. Distilled spells and homebrews. Needs a good alignment, a required patron deity, Brew Potion, Craft (alchemy) or Profession (brewer) 5 ranks and 2nd-level extracts. | ask={ask["prestige"]}
1 | Master Spy | Disguise and mind-reading defenses for an interrogator. Needs Deceitful, Iron Will, Bluff and Disguise 7 ranks. Costs every alchemist feature. |
1 | Duelist | Needs BAB +6, Dodge, Mobility and Weapon Finesse: alchemist 8 at the earliest, and the class gives up bombs and extracts. |
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. Prestige class levels '
        'don\'t advance alchemist bombs, discoveries or extracts unless the class says so. Each prestige class also gets its own short guide in this '
        'project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A [[Headband of Vast Intelligence]] first (bomb damage, DCs, bombs and extracts), then a [[Belt of Incredible Dexterity]] for a bomber '
             'or [[Belt of Giant Strength]] for a brute, a [[Cloak of Resistance]] and [[Boro Bead|boro beads]] to recall your best extracts. A '
             'brute adds an [[Amulet of Mighty Fists]] for the claws and bite.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A chain shirt or [[Haramaki]], a light crossbow or sling as backup, an [[Alchemist\'s Kit|alchemist\'s kit]], a '
                   '[[Bandolier]], [[Antitoxin]], [[Tanglefoot Bag|tanglefoot bags]] and potions of cure light wounds you brew yourself.'],
        ['4 to 6', '[[Headband of Vast Intelligence]] +2, [[Cloak of Resistance]] +1, a [[Mithral]] chain shirt, a wand of [[Cure Light Wounds]] '
                   '(it works for you), a 1st-level [[Boro Bead]].'],
        ['7 to 9', '[[Belt of Incredible Dexterity]] or [[Belt of Giant Strength]] +2, [[Amulet of Natural Armor]], [[Handy Haversack]], '
                   '[[Amulet of Mighty Fists]] for a brute.'],
        ['10 to 12', '[[Headband of Vast Intelligence]] +4, [[Ring of Protection]], [[Boots of Speed]] (an extra bomb a round with fast bombs), '
                     'a 2nd- or 3rd-level boro bead.'],
        ['13 and up', '[[Ring of Freedom of Movement]], [[Belt of Physical Might]], [[Headband of Mental Prowess]], [[Winged Boots]], a 4th-level '
                      'boro bead for [[Invisibility, Greater|greater invisibility]].'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Headband of Vast Intelligence | +2 to +6 Int: bomb damage and DCs, more bombs, bonus extracts and skills. Your first big item. |
5 | Cloak of Resistance | +1 to +5 on all saves, including your weak Will. |
4 | Boro Bead | Once a day, recall one extract of the bead\'s level that you drank that day. Works on infusions. The alchemist\'s pearl of power. |
4 | Belt of Incredible Dexterity | +2 to +6 Dex: bomb attacks, AC and Reflex. |
4 | Belt of Giant Strength | +2 to +6 Str for a brute. Stacks with a Str mutagen (enhancement and alchemical bonuses are different types). |
4 | Amulet of Mighty Fists | Enhancement bonus and special abilities on all your natural attacks: the brute\'s weapon. |
4 | Boots of Speed | Haste for 10 rounds a day without spending a 3rd-level extract. |
4 | Mithral | A mithral chain shirt: light armor with a low check penalty and a high Dex cap. |
3 | Amulet of Natural Armor | +1 to +5 enhancement to natural armor, which stacks with the mutagen\'s natural armor (but not with [[Barkskin]]). |
3 | Ring of Protection | +1 to +5 deflection AC. |
3 | Handy Haversack | Retrieve any item as a move action. |
3 | Bandolier | Holds eight flasks; retrieve one as a stored item. Keep alchemical items and potions handy. |
3 | Ring of Freedom of Movement | Immune to grapples and paralysis all day. |
3 | Winged Boots | Fly on command: bomb from above. |
3 | Headband of Mental Prowess | Int and a second mental score in one item. |
3 | Belt of Physical Might | Two physical scores in one item. |
2 | Haramaki | A light silk-and-chain sash: cheap light armor for a low-level bomber. |
2 | Bracers of Armor | Armor AC with no check penalty or spell failure. Alchemists have no spell failure anyway; buy a mithral shirt instead. |
2 | Alchemist\'s Kit | An alchemy crafting kit plus the usual adventuring basics (backpack, bedroll, rations, torches) in one purchase. |
2 | Tanglefoot Bag | Entangle a foe before you have the tanglefoot bomb discovery. |
2 | Antitoxin | +5 on saves against poison for an hour. |
2 | Goggles of Night | Darkvision 60 ft. for races without it. |
''')
