"""Hunter tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements were read from each class's rules text in builder-ref (prest.py); the nature warden and horizon walker facts
match the prestige guides in classes/prestige_nature_warden and prestige_horizon_walker. Item notes follow the druid and ranger tomes.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the hunter class, and what it costs', key='multiclass')
    c.bottom('Stay a hunter. The companion, animal focus and teamwork feats all follow hunter level, and [[Boon Companion]] can only close a '
             'four-level gap. The one prestige class that keeps the companion growing is the [[Nature Warden]], whose levels stack fully for '
             'the companion, but it needs favored terrain, which a hunter lacks without a dip.')
    c.rated('multiclass', '''
3 | Fighter 1 to 2 | Heavy armor, a combat feat or two and +1 BAB. Boon Companion keeps the companion at full level for up to four non-hunter levels. | ref=no
3 | Horizon Walker 1 | Favored terrain at its 1st level (Endurance, Knowledge [geography] 6 ranks): the way into the Nature Warden. | ref=no
2 | Ranger 3 | Favored enemy, a combat style feat and favored terrain at 3rd, which opens the Nature Warden. Costs three levels of spells, focus and teamwork feats. | ref=no
2 | Barbarian 1 | Rage and fast movement for a melee hunter. Rage stops your spells. | ref=no
1 | Any other dip | Spells, focus and teamwork feats all follow hunter level. | ref=no
''', title='Short dips')
    c.rated('prestige', '''
3 | Nature Warden | Its levels stack fully with hunter levels for the companion; seven of ten levels add divine casting; DR for the companion and your summons, and more favored terrains. Needs BAB +4, an animal companion, favored terrain, wild empathy, 2nd-level divine spells, and Handle Animal, Knowledge (geography), Knowledge (nature) and Survival 5 ranks. |
2 | Horizon Walker | Full BAB and seven favored terrains, but no casting and no companion growth. One level is enough for the Nature Warden. |
2 | Green Faith Acolyte | Ten levels of divine casting, but the companion stops growing. Any neutral, the Green Faith Acolyte feat, Handle Animal, Knowledge (nature) and Survival 5 ranks, 3rd-level divine spells. |
2 | Hidden Halfling Railroad Tiller | Any two teamwork feats are among its requirements, but it also needs sneak attack +2d6 (or two vigilante talents), chaotic good, Disguise and Stealth 5 ranks. A hunter rarely qualifies. |
2 | Arcane Archer | Needs 1st-level arcane spells. Not for a hunter without a long arcane dip. |
''', title='Prestige classes')
    c.p('Requirements above are from each prestige class\'s rules text in the reference files. "+1 level of casting" adds spells per day, spells '
        'known and caster level only; animal focus and teamwork feats don\'t advance.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy for you and the companion, by level', key='gear')
    c.bottom('Buy for two. Your weapon and armor first, then an [[Amulet of Mighty Fists]] or barding for the companion, a [[Cloak of '
             'Resistance]] for your bad Will, and a [[Headband of Inspired Wisdom]] only when you want more spells: you never need Wisdom above '
             '16 to cast. A [[Belt of Physical Might]] stacks with your animal focus only once it is bigger than the focus.')
    c.p(f'Which item slots a companion has is Ask Your GM #{ask["slots"]}.', 'small')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A breastplate or chain shirt, a two-handed weapon or a composite longbow at your Strength, a wand of cure light wounds.'],
        ['4 to 6', 'A +1 weapon, [[Cloak of Resistance]] +1, studded leather or chain shirt barding for the companion.'],
        ['7 to 9', '[[Amulet of Mighty Fists]] +1 for the companion, [[Ring of Protection]] +1, a +2 weapon or bow.'],
        ['10 to 12', '[[Belt of Physical Might]] +4 (more than your +4 focus only on the second score), [[Headband of Inspired Wisdom]] +2.'],
        ['13 and up', 'Bigger amulet and armor for the companion, [[Ring of Freedom of Movement]], a +3 weapon or better.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Amulet of Mighty Fists | An enhancement bonus on all the companion\'s natural attacks, and later special abilities. The companion\'s weapon. |
4 | Cloak of Resistance | Saves: your Will is bad. |
4 | Belt of Physical Might | Two physical scores. On you, it beats your focus only once it passes the focus bonus: then move your focus to another aspect. |
4 | Ring of Protection | Deflection AC. |
3 | Headband of Inspired Wisdom | Bonus spells and DCs. You never need it to cast: Wisdom 16 covers 6th-level spells. |
3 | Handy Haversack | Utility. |
3 | Ring of Freedom of Movement | Permanent freedom of movement, so you don\'t spend a spell known on it. |
3 | Boots of Speed | Haste for you, rounds a day: an extra attack. Haste is not on your list. |
2 | Bracers of Armor | For a companion that can\'t wear barding. Doesn\'t stack with barding\'s armor bonus. |
''', title='Magic items')
    c.rated('item', '''
5 | Mithral | Armor counts one category lighter for movement and other limits, with a higher max Dex. A mithral breastplate. |
4 | Breastplate | The best medium armor for a Strength hunter. |
4 | Composite Longbow | An archer\'s weapon; buy it at your Strength rating. |
4 | Greatsword | A two-handed weapon for Power Attack and Furious Focus. Any two-handed martial weapon works. |
3 | Glaive | Reach: flank with the companion from 10 ft., and more attacks of opportunity with Paired Opportunists. |
3 | Lance | Double damage on a mounted charge (triple with Spirited Charge). For a mounted hunter. |
3 | Chain Shirt | Light armor for a Dexterity archer. |
''', title='Armor and weapons')
