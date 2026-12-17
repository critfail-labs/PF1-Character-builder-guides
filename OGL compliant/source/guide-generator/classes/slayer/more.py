"""Slayer tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements were read from each class's rules text in builder-ref (prest.py); the assassin's table is from its class
record (sneak attack +1d6 at its 1st, 3rd, 5th, 7th and 9th levels). Item names were checked against builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the slayer class, and what it costs', key='multiclass')
    c.bottom('Stay a slayer. Studied target, talents and sneak attack all follow slayer level, and full BAB means no dip improves your '
             'attacks. The one prestige class worth a look is the [[Assassin]], which adds sneak attack dice and a death attack, for an '
             'evil slayer only.')
    c.rated('multiclass', '''
3 | Fighter 1 to 2 | Heavy armor and a bonus combat feat or two. You lose a talent and a level of studied target, but no BAB. | ref=no
2 | Rogue 1 to 2 | +1d6 sneak attack, trapfinding and a talent (Unchained: finesse training). Sneak attack dice from two classes stack. | ref=no
2 | Barbarian 1 | Rage and fast movement for a two-handed slayer. | ref=no
1 | Any other dip | Talents, studied target and sneak attack all follow slayer level. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
3 | Assassin | +1d6 sneak attack at its 1st, 3rd, 5th, 7th and 9th levels (stacking with yours), death attack (study a foe 3 rounds, then a sneak attack can kill or paralyze), poison use, uncanny dodge and hide in plain sight. Needs an evil alignment, Disguise 2 ranks, Stealth 5 ranks and a killing done only to qualify: a slayer qualifies at 6th. | ask={ask["evil"]}
2 | Shadowdancer | Hide in plain sight, evasion, shadow jumps and a shadow companion, but 3/4 BAB. Stealth 5 ranks, Perform (dance) 2 ranks, Combat Reflexes, Dodge and Mobility. |
2 | Master Spy | Sneak attack and disguise abilities for a spy. Deceitful, Iron Will, Bluff and Disguise 7 ranks, Perception and Sense Motive 5 ranks. |
2 | Horizon Walker | Full BAB and favored terrains, but you lose talents and studied target growth. Endurance and Knowledge (geography) 6 ranks. |
2 | Duelist | Int to AC and parries for a fencer, but no studied target or talents. BAB +6, Acrobatics and Perform 2 ranks, Dodge, Mobility and Weapon Finesse. |
2 | Hidden Poisoners Guild Poisoner | A poisoner\'s class. Needs the poison use class ability (the poison use talent), Craft (alchemy), Craft (traps), Heal and Sleight of Hand 5 ranks, and a donation of poisons. |
1 | Hidden Halfling Railroad Tiller | Needs sneak attack +2d6, two teamwork feats, chaotic good and four skills. A vanguard can qualify, but the class is built around its favored barns. |
1 | Arcane Trickster | Needs arcane spells of 2nd level: a long dip for a class with no casting. |
''', title='Prestige classes')
    c.p('Requirements above are from each prestige class\'s rules text in the reference files. Sneak attack dice from the slayer and a prestige '
        'class add together; studied target and talents do not advance in the prestige class.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('Your weapon first, then armor, a [[Cloak of Resistance]] for your bad Will, and a belt for your attack score. A [[Headband of '
             'Vast Intelligence]] adds skill ranks and talent DCs. Buy [[Ring of Invisibility]] or [[Dust of Disappearance]] for sneak attacks '
             'without a flank, and [[Goggles of Night]] if you scout in the dark.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A breastplate (Str) or chain shirt (Dex), your main weapon, a backup ranged weapon, a few tanglefoot bags.'],
        ['4 to 6', 'A +1 weapon, [[Cloak of Resistance]] +1, a mithral breastplate or chain shirt.'],
        ['7 to 9', '[[Belt of Giant Strength]] or [[Belt of Incredible Dexterity]] +2, [[Ring of Protection]] +1, [[Amulet of Natural Armor]] +1.'],
        ['10 to 12', 'A +2 or +3 weapon, [[Ring of Invisibility]], [[Headband of Vast Intelligence]] +2, [[Boots of Speed]].'],
        ['13 and up', '[[Belt of Physical Might]] +4 or +6, [[Ring of Freedom of Movement]], bigger cloak, ring and amulet.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Belt of Giant Strength | Strength for a melee or bow slayer. |
5 | Belt of Incredible Dexterity | Dexterity for an archer or fencer. |
4 | Cloak of Resistance | Saves: your Will is bad. |
4 | Ring of Invisibility | Invisibility as the spell when you activate it: your next attack is a sneak attack. |
4 | Boots of Speed | Haste for rounds a day: an extra attack on a full attack. |
4 | Ring of Protection | Deflection AC. |
4 | Amulet of Natural Armor | Natural armor AC. |
3 | Belt of Physical Might | Two physical scores once you need both. |
3 | Headband of Vast Intelligence | Skill ranks and the DCs of assassinate, slowing strike and master slayer. |
3 | Dust of Disappearance | Greater invisibility for 2d6 rounds, which attacking doesn\'t end: a fight\'s worth of sneak attacks. |
3 | Ring of Freedom of Movement | Grapples and paralysis can\'t stop you. |
3 | Goggles of Night | Darkvision for scouting. |
3 | Hat of Disguise | Disguise self at will for a spy or cleaner. |
3 | Efficient Quiver | Carries arrows and a spare bow. |
3 | Handy Haversack | Utility. |
2 | Cloak of Elvenkind | +5 Stealth. |
2 | Boots of Elvenkind | +5 Acrobatics. |
2 | Robe of Blending | Alter self once a day for an hour, with the form\'s languages. A spy\'s disguise. |
2 | Blinkback Belt | Throw a weapon drawn from it and it teleports back to the belt: for a knife thrower. |
''', title='Magic items')
    c.rated('item', '''
5 | Mithral | Armor counts one category lighter, with a higher max Dex. A mithral breastplate or chain shirt. |
4 | Breastplate | The best medium armor for a Strength slayer. |
4 | Chain Shirt | Light armor for a Dex slayer or an archer. |
4 | Greatsword | A two-handed weapon for Power Attack. |
4 | Composite Longbow | An archer\'s weapon; buy it at your Strength rating. |
4 | Rapier | The fencer\'s weapon, for Fencing Grace. |
3 | Falchion | Two-handed and slashing, 18–20: crits for Shatter Defenses and critical feats. |
3 | Guisarme | A reach trip weapon for a tripping slayer. |
3 | Short Sword | A light weapon for two-weapon fighting. |
3 | Dagger | Light and thrown: a backup, or a knife thrower\'s whole kit. |
3 | Greatclub | A two-handed bludgeoning weapon for nonlethal sneak attacks with Sap Adept. |
3 | Tanglefoot Bag | Entangles a foe: a cheap way to slow it. |
2 | Full Plate | Heavy armor, for a slayer with armored marauder. |
2 | Holy Water | Splash damage against undead; a grave warden pours it on the weapon. |
''', title='Armor, weapons and tools')
