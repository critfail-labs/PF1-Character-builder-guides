"""Ranger tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in builder-ref (bq.py class NAME --text).
Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the ranger class, and what it costs', key='multiclass')
    c.bottom('A ranger loses little by dipping out after 2nd (the first style feat) or staying to 4th (spells and hunter\'s bond), but every level '
             'elsewhere delays your next style feat, favored enemy and companion level. The best exits: [[Mammoth Rider]] for a mounted '
             'ranger (its levels stack with yours for the companion), [[Hidden Lantern Bearer]] for a good-aligned archer (its favored enemy stacks), '
             'and [[Horizon Walker]] for a terrain specialist.')
    c.rated('multiclass', '''
3 | Fighter 1 to 2 | Bonus combat feats, heavy armor proficiency (which turns off your style feats) and tower shields. Feats the ranger list lacks: Weapon Focus, Power Attack, Deadly Aim. | ref=no
3 | Barbarian (Unchained) 1 to 2 | Rage and fast movement. Lawful characters can\'t take it. | ref=no
3 | Druid 1 to 4 | Druid and ranger levels stack for one companion (the animal companion rules: effective druid levels from more than one source stack), so the dip costs the companion nothing, and the druid list is wider. The Shapeshifting Hunter feat links wild shape and favored enemy. | ref=no
2 | Paladin 2 | Divine grace adds Cha to every save. Lawful good only, and you need Cha, which a ranger dumps. | ref=no
2 | Rogue (Unchained) 1 to 3 | Sneak attack, trapfinding and 8 + Int skills. | ref=no
2 | Wizard or Sorcerer 1 | 1st-level arcane spells: the entry to the Arcane Archer. | ref=no
1 | Any other dip | Your companion, spells and favored enemy all follow ranger level. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Mammoth Rider | d12, full BAB. Your steed grows to Huge with up to +10 Str and +6 Con, reach 10 ft. (15 at 7th), and mammoth rider levels stack with ranger levels for your effective druid level. Needs BAB +6, Handle Animal and Ride 9 ranks, Survival 5 ranks and a companion with 6 Hit Dice (9th at the earliest: Ride 9 ranks; [[Boon Companion]] can't raise it above your level). Steeds include the camel, elk, horse and wolf on the ranger list, and big cats. |
3 | Hidden Lantern Bearer | d10, full BAB, good Fort and Ref. Lantern arcana (spell-like abilities from Int), and a favored enemy at 2nd and 8th whose levels stack with ranger for favored enemy. Needs a good alignment, BAB +5, Knowledge (dungeoneering) 5, Knowledge (nature) 2 and Survival 5 ranks, and longbow proficiency. | ask={ask["regional"]}
3 | Horizon Walker | d10, full BAB, good Fort, 6 + Int skills. A favored terrain at 1st and six more levels, terrain mastery (bonuses for you and allies) and terrain dominance (your terrain bonus works as a favored enemy bonus against natives of that terrain). Needs [[Endurance]] (free at ranger 3) and Knowledge (geography) 6 ranks. |
3 | Stalwart Defender | d12, full BAB, good Fort and Will. A defensive stance, uncanny dodge and DR. Needs BAB +7, [[Dodge]], [[Endurance]] (free) and [[Toughness]]; a ranger is already proficient with medium armor. Entry at ranger 7. |
2 | Arcane Archer | d10, full BAB, +1 level of arcane casting at 7 of 10 levels, enhanced and imbued arrows. Needs BAB +6, [[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (a bow) and 1st-level arcane spells (a wizard, sorcerer or magus dip). |
2 | Duelist | d10, full BAB, good Reflex. Int to AC in light armor, precise strike with a light or one-handed piercing weapon. Needs BAB +6, Acrobatics and Perform 2 ranks, [[Dodge]], [[Mobility]] and [[Weapon Finesse]]. |
2 | Shadowdancer | Hide in plain sight anywhere, shadow jump and a shadow companion. Needs Stealth 5 ranks, Perform (dance) 2 ranks, [[Combat Reflexes]], [[Dodge]] and [[Mobility]]. A ranger gets hide in plain sight at 17th anyway. |
1 | Hidden Order Knight | Needs heavy armor proficiency, and heavy armor turns off your style feats. | ask={ask["regional"]}
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. Prestige class '
        'levels don\'t advance ranger spells, favored enemy, style feats or the companion unless the class says so. Each prestige class also gets '
        'its own short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('An archer buys an [[Adaptive]] composite longbow, an [[Efficient Quiver]] and a [[Belt of Incredible Dexterity]]; a melee ranger a '
             'good weapon and a [[Belt of Giant Strength]]. Everyone wants a [[Cloak of Resistance]] and a [[Mithral]] chain shirt or '
             'breastplate (heavy armor turns off your style feats). Give your companion an [[Amulet of Mighty Fists]] and [[Barding]].')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Composite longbow matching your Str (or two kukris, a greatsword or a lance), a chain shirt or breastplate, arrows of cold iron '
                   'and silver, potions of cure light wounds.'],
        ['4 to 6', 'A +1 [[Adaptive]] bow or +1 weapon, [[Cloak of Resistance]] +1, a [[Mithral]] chain shirt, [[Efficient Quiver]], '
                   '[[Barding]] for a mount.'],
        ['7 to 9', 'A [[Belt of Incredible Dexterity]] or [[Belt of Giant Strength]] +2, [[Headband of Inspired Wisdom]] +2, [[Bane]] on your '
                   'weapon (stacks well with favored enemy), [[Amulet of Mighty Fists]] for the companion.'],
        ['10 to 12', '[[Boots of Speed]], [[Winged Boots]], [[Ring of Protection]], [[Seeking]] or [[Endless Ammunition]] on your bow.'],
        ['13 and up', '[[Ring of Freedom of Movement]], [[Belt of Physical Might]], [[Collar of the True Companion]], +5 total weapon.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Adaptive | A composite bow that always matches your Str. Every archer\'s bow. |
5 | Cloak of Resistance | +1 to +5 on all saves, including your weak Will. |
5 | Belt of Incredible Dexterity | +2 to +6 Dex: attack, AC and Reflex for an archer. |
4 | Efficient Quiver | 60 arrows, 18 javelins and 6 bows. Carry special arrows for every kind of DR. |
4 | Belt of Giant Strength | +2 to +6 Str for a melee ranger, or damage on a composite bow. |
4 | Mithral | Lighter armor: a breastplate counts as light armor for movement. |
4 | Boots of Speed | Haste for up to 10 rounds a day: an extra attack in a full attack. |
4 | Amulet of Mighty Fists | Enhancement bonus and special abilities on all your companion\'s natural attacks. |
4 | Bane | +2 attack and +2d6 damage against one type: put it on your favored enemy or stack it on another. |
4 | Seeking | Ranged attacks ignore miss chances from concealment. |
3 | Headband of Inspired Wisdom | +2 to +6 Wis: spells, Will and Perception. |
3 | Barding | Armor for a mount; the companion fights in it if proficient (most get light armor proficiency as a feat). |
3 | Endless Ammunition | A bow or crossbow that makes its own nonmagical arrows or bolts. |
3 | Winged Boots | Fly on command: shoot down at foes that can\'t reach you. |
3 | Ring of Freedom of Movement | Immune to grapples, paralysis and slowing magic. |
3 | Bracers of Falcon\'s Aim | Aspect of the falcon once a day. |
3 | Collar of the True Companion | +2 Int for an animal companion: it can learn any feat it can use. |
3 | Cloak of Elvenkind | Stealth bonus. |
2 | Blinkback Belt | Thrown weapons from it teleport back after the attack: the thrown weapon ranger\'s answer to ammunition. |
2 | Training | The weapon grants one combat feat. |
''')
