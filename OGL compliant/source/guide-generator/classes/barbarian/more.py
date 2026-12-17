"""Barbarian tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in builder-ref (bq.py class NAME --text).
Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the barbarian class, and what it costs', key='multiclass')
    c.bottom('A barbarian gives up a rage power, damage reduction and greater rage for every level elsewhere, so most barbarians stay single-'
             'classed. The common exceptions: a barbarian 1 or 2 dip for other martials (rage, fast movement and a rage power), a fighter dip for '
             'bonus feats, and the [[Mammoth Rider]] for a mounted barbarian or mad dog. The [[Hidden Viking Guard]] keeps your rage growing.')
    c.rated('multiclass', '''
3 | Fighter 1 to 2 | Two bonus combat feats and heavy armor (fast movement then stops unless the armor is mithral). Good for an early feat-hungry build. | ref=no
3 | Ranger 1 to 2 | Favored enemy, track, 6 + Int skills and a combat style feat at 2nd. | ref=no
2 | Rogue (Unchained) 1 to 2 | Sneak attack and skills, and finesse training. Little use while raging. | ref=no
2 | Oracle 1 or more | The way into the [[Rage Prophet]]: an oracle's curse and 1st-level divine spells. | ref=no
''', title='Short dips')
    c.rated('multiclass', '''
4 | Fighter or slayer + barbarian 1 to 2 | Rage (+2 attack and damage, temporary hit points), fast movement, a rage power and uncanny dodge for one or two levels. The classic martial dip. | ref=no
3 | Ranger + barbarian 1 to 2 | The same, but the ranger's spells and style feats lose a level. Archery gains little from rage. | ref=no
3 | Druid + barbarian 1 | Rage while wild shaped adds to every natural attack. You can't cast while raging. | ref=no
2 | Bloodrager + barbarian | Rages don't stack (official FAQ): you pick one. Only for rage powers. | ref=no
2 | Skald + barbarian | A skald's raging song can stack with your rage only through master skald (official FAQ). | ref=no
1 | Paladin, monk or other lawful class | A lawful character can't take barbarian levels. | ref=no
''', title='Barbarian as a dip for other classes')
    c.rated('prestige', f'''
4 | Mammoth Rider | d12, full BAB. Your steed (a horse, camel, mastodon, triceratops and more) grows to Huge with up to +10 Str and +6 Con. Needs BAB +6, Handle Animal and Ride 9 ranks, Survival 5 ranks, and a companion or class mount with at least 6 Hit Dice: a mad dog or mounted fury (with [[Boon Companion]]) at 9th. | ask={ask["companion"]}
3 | Hidden Viking Guard | d10, full BAB, good Fort and Will. Its rage stacks with barbarian levels for rounds and rage powers, and guard dedications add greater rage or more rage powers. Needs BAB +5, Knowledge (nobility) 2, Perception 5 and Sense Motive 3 ranks, and Hidden Viking descent. | ask={ask["regional"]}
3 | Rage Prophet | d10, 3/4 BAB. Levels stack with barbarian for rage powers and with oracle for revelations and the curse, plus oracle spells. Needs BAB +5, Knowledge (religion) 5 ranks, an oracle\'s curse, 1st-level divine spells and the moment of clarity rage power (Core only). An official FAQ says its levels do not count toward rage power prerequisites. |
2 | Stalwart Defender | d12, full BAB. A defensive stance like a rage, but it can\'t be used while raging, so the two compete. Needs BAB +7, Dodge, Endurance and Toughness. |
2 | Horizon Walker | d10, full BAB, favored terrains and terrain mastery. Needs Endurance and Knowledge (geography) 6 ranks. Loses all your rage progression. |
1 | Hidden Order Knight | Lawful only: a lawful barbarian can\'t rage. |
''', title='Prestige classes')
    c.p('Requirements and level features are from each prestige class\'s rules text and table in the reference files. Prestige class levels don\'t '
        'add to rage, rage powers or damage reduction unless the class says so. Each prestige class also gets its own short guide in this project.',
        'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A two-handed weapon, a [[Breastplate]] (mithral later, which counts as medium armor for fast movement), a [[Belt of Giant Strength]] '
             'and a [[Cloak of Resistance]]. The [[Furious]] property makes your weapon +2 better while you rage. A beast totem barbarian puts '
             'its enhancement on an [[Amulet of Mighty Fists]]. Every barbarian carries a ranged backup for flying foes.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A [[Greatsword]], [[Greataxe]], [[Falchion]] or [[Scythe]], a [[Breastplate]] or [[Chain Shirt]], [[Javelin]]s or a '
                   '[[Composite Longbow]] for flying foes, potions of cure light wounds.'],
        ['4 to 6', 'A +1 weapon, [[Cloak of Resistance]] +1, [[Amulet of Natural Armor]] +1, mithral armor, cold iron and silver backup weapons.'],
        ['7 to 9', '[[Belt of Giant Strength]] +2 (or [[Belt of Physical Might]]), [[Headband of Inspired Wisdom]] +2 for Will, [[Furious]] on '
                   'your weapon, [[Ring of Protection]] +1.'],
        ['10 to 12', '[[Boots of Speed]], [[Winged Boots]] or another way to fly, [[Impact]] or [[Keen]] on your weapon.'],
        ['13 and up', '[[Ring of Freedom of Movement]], belts and cloaks to +4 and +6, a +5 total weapon.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Belt of Giant Strength | +2 to +6 Str: attack, damage and CMB. Your first big item. |
5 | Cloak of Resistance | +1 to +5 on all saves; your Reflex and Will need it. |
4 | Furious | A weapon quality (+1 bonus): +2 enhancement while you rage. A +1 furious weapon is +3 in rage. |
4 | Amulet of Natural Armor | An enhancement bonus of +1 to +5 to natural armor, so it stacks with the beast totem's natural armor bonus. Makes up for the AC rage costs. |
4 | Boots of Speed | Haste for up to 10 rounds a day: an extra attack in a full attack and +30 ft. speed. |
4 | Amulet of Mighty Fists | Enhancement and special abilities on all natural attacks: the beast totem barbarian's weapon. |
4 | Winged Boots | Fly on command. A barbarian with no answer to flyers needs one. |
4 | Belt of Physical Might | Two of Str, Dex and Con in one belt. |
3 | Impact | A weapon quality (+2 bonus): damage as one size larger and a bull rush bonus. |
3 | Keen | Double threat range on a slashing or piercing weapon. Doesn't stack with Improved Critical. |
3 | Ring of Protection | +1 to +5 deflection AC; it works in rage when your armor class drops. |
3 | Headband of Inspired Wisdom | +2 to +6 Wis: Will and Perception. |
3 | Ring of Freedom of Movement | Immune to grapples, paralysis and slowing magic. |
3 | Mithral | Mithral heavy armor counts as medium for fast movement (official FAQ). |
3 | Blinkback Belt | Thrown weapons from it come back after the attack: a thrower's ammunition. |
3 | Returning | A thrown weapon flies back to you. |
2 | Courageous | A weapon quality: a morale bonus on saves against fear. |
''')


def tactics(g, ask):
    c = g.chapter('Playing the Barbarian', 'Rounds of rage, charges, flyers, casters and the party', key='tactics')
    c.bottom('Rage at the start of each fight and end it when the fight ends. Charge when you can, full attack when you can\'t. Always carry an '
             'answer to flyers and a ranged weapon. Let the party\'s casters buff you before you rage, and stand where foes must go through you.')
    c.h('Budgeting rounds of rage')
    c.table(['Level', 'Rounds a day (Con 14)', 'What it means'], [
        ['1st', '6', 'Two short fights. Rage only when it matters; a single goblin doesn\'t need it.'],
        ['5th', '14', 'Three or four fights of 3 to 4 rounds. Extra Rage or a favored class bonus helps a long day.'],
        ['10th', '24 (more with a Con belt)', 'Enough for most days if you end every rage as the last foe falls.'],
        ['17th+', '38+', 'Tireless rage: no fatigue between fights, so you can rage again at once (Unchained: without new temporary hit points '
                         'for a minute).'],
    ], [0.12, 0.26, 0.62], small=False)
    c.p('Rounds are 4 + Con modifier at 1st, plus 2 a level after 1st (Unchained and Core alike). Temporary Con boosts don\'t add rounds. A '
        'Core barbarian\'s raging Con does not add rounds either.', 'small')
    c.h('In combat')
    c.bullets([
        '**Open with a charge.** +2 on the attack, and with pounce (greater beast totem) a full attack. Furious Focus removes the Power Attack '
        'penalty from that first hit.',
        '**Take your stance first** (Unchained). A move action at the start of the fight, then it lasts the whole rage. If you must charge on '
        'round 1, take the stance on round 2 with your move action and still make one attack.',
        '**Full attack whenever you can.** From 6th you have two attacks; staying put matters more than moving 5 extra ft. Step Up and a reach '
        'weapon stop foes from stepping away.',
        '**Use maneuvers in place of attacks.** Knockback, knockdown stance and strength stance trade one attack for a bull rush or trip without '
        'provoking.',
        '**Watch your AC.** Rage costs 2 AC. Guarded stance, beast totem and a ring of protection give it back. The temporary hit points (Unchained) '
        'soak the extra hits.',
        '**Don\'t rage alone in the open.** Unchained superstition makes the cleric\'s heal need a save. Drink potions instead, or end the rage '
        'before the party heals you.',
    ])
    c.h('Problem foes')
    c.table(['Problem', 'The barbarian\'s answer'], [
        ['**Flyers**', 'A composite bow matching your Str, javelins with a [[Blinkback Belt]], [[Winged Boots]] or a party fly spell. The raging '
                       'flyer and bestial flyer powers, or a strix, solve it for good.'],
        ['**Casters**', '[[Superstition]] and [[Witch Hunter]], then [[Disruptive]] at 8th. Charge the caster first and stand next to it.'],
        ['**Fear and mind control**', 'Rage\'s Will bonus, superstition, [[Clear Mind]] and [[Fearless Rage]]. Indomitable will adds +4 against '
                                      'enchantments at 14th.'],
        ['**Swarms and incorporeal foes**', 'Carry alchemist\'s fire for swarms. [[Ghost Rager]] or a ghost touch weapon for incorporeal foes.'],
        ['**Damage reduction**', 'Cold iron, silver and adamantine backup weapons until your main weapon is +3 or more.'],
        ['**Grapplers**', '[[Ring of Freedom of Movement]], or a high CMD from strength stance and rage.'],
    ], [0.26, 0.74], small=False)
    c.h('With the party')
    c.p('Ask the party for haste, enlarge person (more reach and damage), heroism and good hope before the fight: they stack with rage. A bard\'s '
        'inspire courage works alongside your rage. A skald\'s raging song and the rage spell are rages: the FAQ says you keep only one rage '
        'effect at a time, so you choose between them unless the skald has master skald. Agree with the healer who heals you while you rage.',
        'small')
