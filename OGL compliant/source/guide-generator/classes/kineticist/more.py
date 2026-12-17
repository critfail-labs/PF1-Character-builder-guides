"""Kineticist tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and features were read from each class's table and text in builder-ref (bq.py class NAME --text).
The Esoteric Knight text in builder-ref is cut off partway through its psychic esoterica list (after 'Eldritch Weapon'); the rows say so.
Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the kineticist class, and what it costs', key='multiclass')
    c.bottom('Mostly, don\'t. Every other class level delays blast damage, infusion specialization, your burn limit and expanded element. The one '
             'prestige class built for kineticists is the [[Esoteric Knight]]: its levels count for wild talents, blast level and burn per round, '
             'and it adds bonus combat feats, but it does not advance blast damage dice, infusion specialization or other class features.')
    c.rated('multiclass', '''
3 | Monk (Unchained) 1 to 2 | Flurry of blows (the Elemental Ki and Kundalini Infusion prerequisites), a bonus feat, Wisdom to AC and good saves. For a kinetic fist build. An elemental ascetic already has flurry. | ref=no
2 | Fighter 1 | Heavy armor and shields and a combat feat. A kinetic knight gets all of this anyway. Costs a level of blast damage. | ref=no
2 | Brawler 1 | Brawler\'s flurry (an Elemental Ki prerequisite) and martial flexibility. | ref=no
1 | Any other dip | Your blast damage, burn limit and talents all follow kineticist level. A 1-level dip pushes every infusion and talent back a level. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Esoteric Knight | d10, full BAB, good Fort and Will, 10 levels. Needs BAB +5 (kineticist 7th) and kinetic blast. A bonus combat feat at odd levels (its levels count as fighter levels for feats, and with burn you can retrain the latest one), psychic esoterica at even levels (burn pays their costs: Battle Mind gives a blast Point-Blank Shot and Precise Shot), and at 2nd, 4th, 6th, 8th and 10th +1 effective kineticist level for talent levels, blast and defense level and burn per round, and new talents and infusions as kineticist levels. It does not raise blast damage or infusion specialization. The reference text is cut off partway through the esoterica list: read the full list in Chronicle of Legends. | ask={ask["esoteric"]}
2 | Stalwart Defender | d12, full BAB. A defensive stance, uncanny dodge and DR. Needs BAB +7 (kineticist 9th), [[Dodge]], Endurance, [[Toughness]] and proficiency with light and medium armor (a kinetic knight has it). Loses kineticist progression entirely. |
1 | Duelist | Needs [[Weapon Finesse]], [[Dodge]], Mobility and BAB +6. Precise strike needs a light or one-handed piercing weapon you wield, and a kinetic blade is never wielded. |
1 | Hidden Order Knight | Needs heavy armor proficiency (a kinetic knight has it). Gives nothing to wild talents. | ask={ask["regional"]}
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. No other prestige '
        'class in the reference files names the kineticist, kinetic blast or burn. Each prestige class also gets its own short guide in this project.',
        'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A [[Belt of Mighty Constitution]] first (damage, DCs, burn limit and hit points), a [[Cloak of Resistance]] and a [[Mithral]] chain '
             'shirt. At 10th, a [[Kineticist\'s Diadem]] (or an [[Esoteric Diadem]] for wood or void) adds 1d6 to 3d6 (d8s for physical blasts) '
             'to your element\'s blasts. Telekineticists carry a bag of fist-sized rocks to throw.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A [[Chain shirt]] or leather armor, a light crossbow you will rarely need, potions of cure light wounds, a bag of rocks for '
                   'a telekinetic blast.'],
        ['4 to 6', '[[Belt of Mighty Constitution]] +2, [[Cloak of Resistance]] +1, a [[Mithral]] chain shirt, [[Winged Boots]] if your element '
                   'gives no flight before 10th.'],
        ['7 to 9', '[[Ring of Protection]], [[Amulet of Natural Armor]], [[Headband of Inspired Wisdom]] for Will (or the score your archetype uses).'],
        ['10 to 12', '[[Kineticist\'s Diadem]] (lesser, 18,000 gp), [[Celestial Armor]], [[Ring of Freedom of Movement]].'],
        ['13 and up', '[[Belt of Physical Perfection]], a normal or greater diadem, [[Hollow Rod]] for three maximized blasts a day.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', f'''
5 | Belt of Mighty Constitution | +2 to +6 Con: blast damage, DCs, burn limit and hit points. Your first big item. |
5 | Kineticist\'s Diadem | +1d6, 2d6 or 3d6 on simple and composite blasts of one element (d8s for physical blasts); not with kinetic blade or whip. 18,000 to 98,000 gp. |
5 | Esoteric Diadem | The diadem for void or wood. 18,000 to 98,000 gp. |
5 | Cloak of Resistance | +1 to +5 on all saves, including your weak Will. |
4 | Mithral | A mithral chain shirt: light armor with a low check penalty. A kineticist has no arcane spell failure to worry about. |
4 | Belt of Physical Perfection | +2 to +6 Str, Dex and Con: attack and damage in one slot. |
4 | Winged Boots | Flight before your element gives it. |
4 | Hollow Rod | Three times a day, a maximized blast or kinetic healer. 121,500 gp. |
3 | Ring of Protection | Deflection bonus to AC. |
3 | Amulet of Natural Armor | Natural armor bonus to AC (a flesh of wood kineticist already has an enhancement to natural armor). |
3 | Celestial Armor | +3 chainmail that counts as light armor (max Dex +8) and casts fly once a day. Made by a good creator. |
3 | Headband of Inspired Wisdom | +2 to +6 Wis: Will, Perception, and damage for a psychokineticist or AC for an elemental ascetic. |
3 | Ring of Freedom of Movement | Grapples and paralysis can\'t stop your hands. |
3 | Amulet of Mighty Fists | Enhancement for kinetic fist unarmed strikes. Elemental ascetic only. |
2 | Overflowing Rod | Elemental overflow as if 3 levels higher. 25,000 gp. |
2 | Rift-Rending Bracers | Plane shift for 3 burn (4 with up to 8 allies). |
2 | Skyspirit Stone | An aerokineticist negates 1 burn for an hour once a day. |
2 | Headband of Alluring Charisma | +2 to +6 Cha for an overwhelming soul. |
''')
