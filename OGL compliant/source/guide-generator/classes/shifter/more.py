"""Shifter tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements were read from each class's rules text in builder-ref (prest.py); the horizon walker and stalwart defender
facts match the prestige guides in classes/prestige_horizon_walker and prestige_stalwart_defender. Item facts are from the item texts in
builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the shifter class, and what it costs', key='multiclass')
    c.bottom('Stay a shifter. Claw damage, aspects, wild shape hours, chimeric aspects and the capstone all follow shifter level, and no prestige '
             'class advances them. If you leave, leave late and briefly: the [[Horizon Walker]] keeps full BAB and a d10 and suits a '
             'travelling campaign.')
    c.rated('multiclass', '''
3 | Fighter 1 to 2 | A combat feat or two. Claws, aspects and wild shape stall for those levels. | ref=no
3 | Barbarian (Unchained) 1 | Rage and fast movement. Check how rage\'s bonuses stack with your minor forms (a minor form\'s bonus is an enhancement bonus). | ref=no
2 | Druid 1 or more | A druid\'s wild shape doesn\'t stack with yours; Shaping Focus helps only a multiclassed druid\'s own wild shape. Spells, but your claws stall. | ref=no
2 | Monk (Unchained) 1 | Improved Unarmed Strike and a good Will, but the monk\'s AC bonus doesn\'t stack with defensive instinct. For a style shifter at most. | ref=no
1 | Any other dip | Everything the class does follows shifter level. | ref=no
''', title='Short dips')
    c.rated('prestige', '''
2 | Horizon Walker | Full BAB, d10, seven favored terrains, terrain masteries and dominances. Knowledge (geography) 6 ranks (cross-class for you) and Endurance. Claws and aspects stall for every level. |
2 | Stalwart Defender | Full BAB, d12, a defensive stance, a dodge AC bonus and DR. BAB +7, Dodge, Endurance, Toughness, light and medium armor proficiency. Its stance holds you in place, the opposite of a pouncer. |
1 | Nature Warden | Needs an animal companion, favored terrain and 2nd-level divine spells. A shifter has none of them. |
1 | Green Faith Acolyte | Needs 3rd-level divine spells. |
''', title='Prestige classes')
    c.p('Requirements above are from each prestige class\'s rules text in the reference files. Shifter levels count as druid levels only for '
        'feats and abilities that need wild shape.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level, when you fight unarmored with claws', key='gear')
    c.bottom('An [[Amulet of Mighty Fists]] is your magic weapon. A [[Belt of Physical Might]] and a [[Headband of Inspired Wisdom]] '
             '(Wisdom is AC for you), a [[Cloak of Resistance]] for Will, and a [[Ring of Protection]]. Stay unarmored for defensive instinct; '
             'if you wear armor, it must be nonmetal, and [[Wild]] armor keeps its bonus in a major form.')
    c.p(f'Your claws already pass cold iron, magic and silver DR from 3rd. Whether bracers of armor count as being armored for defensive instinct '
        f'is Ask Your GM #{ask["armor"]}.', 'small')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'No armor (Wisdom AC) or wooden armor, potions of cure light wounds, a sling or darts for range.'],
        ['4 to 6', '[[Amulet of Mighty Fists]] +1, [[Cloak of Resistance]] +1.'],
        ['7 to 9', '[[Ring of Protection]] +1, [[Belt of Physical Might]] +2 or [[Headband of Inspired Wisdom]] +2, [[Amulet of Natural Armor]] +1.'],
        ['10 to 12', 'Amulet of Mighty Fists +2, Belt of Physical Might +4, [[Druid\'s Vestment]] for one more hour of wild shape.'],
        ['13 and up', 'Amulet of Mighty Fists +3 and up, [[Ring of Freedom of Movement]], [[Boots of Speed]].'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Amulet of Mighty Fists | An enhancement bonus to attack and damage with all your natural weapons and unarmed strikes, or weapon special abilities in its place. Your weapon. |
4 | Belt of Physical Might | Two physical scores. It doesn\'t stack with the bull or tiger minor form (both enhancement): put the belt on the score your minor form doesn\'t cover. |
4 | Headband of Inspired Wisdom | Wisdom is your AC unarmored, your wild shape hours and your Will. |
4 | Cloak of Resistance | Saves: your Will is bad. |
4 | Ring of Protection | Deflection AC, which adds to defensive instinct. |
3 | Amulet of Natural Armor | An enhancement bonus to natural armor. It shares the neck slot with the amulet of mighty fists, so take one. |
3 | Druid\'s Vestment | One more use of wild shape a day: an hour for you. |
3 | Wild | An armor property that keeps the armor bonus in wild shape. Only if you wear (nonmetal) armor. |
3 | Bracers of Armor | An armor bonus without armor, if your GM agrees it keeps defensive instinct. |
3 | Ring of Freedom of Movement | Grapplers and grab forms hate being grappled back. |
3 | Boots of Speed | Haste for rounds a day: one more attack with your best claw. |
2 | Monk\'s Robe | A non-monk gets a 5th-level monk\'s AC and unarmed damage: the AC doesn\'t stack with defensive instinct. Skip it. |
''', title='Magic items')
    c.rated('item', '''
4 | Darkwood | Light wooden shields and wooden armor that weigh half: a nonmetal shield for a shifter who carries one. |
3 | Wooden | Wooden armor: +3 armor bonus, nonmetal. Halves defensive instinct\'s Wisdom bonus. |
3 | Leaf armor | Nonmetal armor, +3 armor bonus, max Dex +5, no armor check penalty. |
2 | Hide shirt | Nonmetal armor, +3 armor bonus. |
''', title='Armor')
