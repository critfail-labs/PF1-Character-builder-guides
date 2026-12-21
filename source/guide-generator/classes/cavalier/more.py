"""Cavalier tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in the reference files (prestige.md, via
scripts/prest.py). Item notes and prices are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the cavalier class, and what it costs', key='multiclass')
    c.bottom('Most cavaliers should stay cavaliers: challenge damage, the mount, order abilities and tactician all follow cavalier level, and '
             'mighty charge at 11th is worth waiting for. A fighter dip buys feats, and a bard dip opens the [[Battle Herald]], the one '
             'prestige class built for a cavalier. A [[Mammoth Rider]] keeps a mount growing.')
    c.p(f'The cavalier class text has no rule against multiclassing. A dip slows your mount unless you take [[Horse Master]] (Ride 6 ranks), '
        f'which uses your character level for it. Organization prestige classes need an invitation or a deed (Ask Your GM #{ask["regional"]}).',
        'small')
    c.rated('multiclass', '''
3 | Fighter 1 to 2 | Two bonus combat feats, and Fighter levels count for Weapon Specialization. Costs a level of challenge and mount. | ref=no
3 | Bard 1 | Inspire courage, the gate to the Battle Herald, and Cha-based spells. Perform (oratory) is a skill you need anyway. | ref=no
2 | Paladin 1 to 2 | Smite evil at 1st and Cha to saves at 2nd. Needs a lawful good alignment and its code. | ref=no
2 | Oracle 1 | Cha-based divine spells, cure spells and a revelation. | ref=no
1 | Any other dip | Every key cavalier feature follows cavalier level; a dip delays mighty charge and your order abilities. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Battle Herald | d10, full BAB, good Fort and Will. Inspiring commands stack with inspire courage; demanding challenge at 4th; cavalier levels stack for the banner at 5th; a teamwork feat at 6th that tactician grants as a move action. Needs BAB +4, challenge and inspire courage (a bard or skald level), Diplomacy, Intimidate and Perform (oratory) 5 ranks, Profession (soldier) 2 ranks. |
3 | Mammoth Rider | d12, full BAB. A huge steed that grows (+10 Str, +6 Con by 10th) and replaces your mount. Needs BAB +6, Handle Animal and Ride 9 ranks, Survival 5 ranks and a mount with 6 Hit Dice. Its levels stack with classes that grant an animal companion; whether the cavalier mount counts is a GM call. | ask={ask["mount_slots"]}
3 | Hidden Golden Legionnaire | d10, full BAB. Authoritative commands and defenses for allies. Needs a good alignment, heavy armor proficiency, BAB +5, Diplomacy and Intimidate 5 ranks and a Hidden Eagle Order knight\'s invitation. A leader\'s option. | ask={ask["regional"]}
3 | Hidden Order Knight | d10, full BAB. Smite chaos, Hidden Order Knight armor and an order. Needs a lawful alignment, heavy armor, BAB +5, Intimidate 5 and Knowledge (planes) 2 ranks, and slaying a devil with more Hit Dice than your level, witnessed. | ask={ask["regional"]}
3 | Stalwart Defender | d12, full BAB, good Fort and Will. A defensive stance, uncanny dodge and DR. Needs BAB +7, [[Dodge]], Endurance and [[Toughness]]. For an [[Honor Guard]] on foot. |
2 | Knight of Hidden Watch | d10, full BAB. Aegis feats and abilities against undead. Needs heavy armor and shield proficiency, longsword proficiency, Knowledge (religion) 5 ranks and worship of Hidden Valor Goddess. | ask={ask["regional"]}
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. Prestige class '
        'levels don\'t advance challenge, the mount, order abilities or tactician unless the class says so. Each prestige class also gets '
        'its own short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy for you and your mount, by level', key='gear')
    c.bottom('Full plate (or [[Mithral]] full plate), a [[Lance]] and a heavy shield, a military [[Saddle]] and [[Barding]] for the mount. Then '
             'the big three for you ([[Cloak of Resistance]], [[Belt of Giant Strength]], [[Headband of Alluring Charisma]]) and the mount '
             '([[Amulet of Natural Armor]], [[Horseshoes of Speed]]). [[Valiant]] was made for your challenge, and a [[Champion\'s Banner]] '
             'or [[Commander\'s Banner]] boosts your class features.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Banded mail or half-plate, then full plate; a lance, a longsword or other backup weapon and a heavy shield; a military '
                   '[[Saddle]] (+2 on Ride to stay in the saddle); light [[Barding]] for the mount (×4 cost for Large). Potions of cure light '
                   'wounds.'],
        ['4 to 6', '+1 lance, [[Cloak of Resistance]] +1, chain shirt or better barding, [[Horseshoes of Speed]] (+30 ft. for the mount).'],
        ['7 to 9', '[[Belt of Giant Strength]] +2, [[Amulet of Natural Armor]] +1 for the mount, [[Champion\'s Banner]] or '
                   '[[Commander\'s Banner]], [[Valiant]] on the lance, [[Mithral]] full plate.'],
        ['10 to 12', '+2 or +3 weapon ([[War Lance]] is a +3 lance that shields you and the mount), [[Ring of Protection]] +2, '
                     '[[Headband of Alluring Charisma]] +2, [[Fortification]] on armor.'],
        ['13 and up', '[[Belt of Physical Might]], [[Ring of Freedom of Movement]], [[Knight-Captain\'s Lance]] for a dragon or lion '
                      'leader, [[Horsemaster\'s Saddle]] so the mount shares your teamwork feats.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Lance | 1d8 ×3, reach. Double damage from a charging mount, one hand while mounted; Spirited Charge makes it triple. |
5 | Belt of Giant Strength | +2 to +6 Str: attack and damage. |
5 | Cloak of Resistance | +1 to +5 on all saves; your Will and Reflex are weak. |
4 | Champion\'s Banner | Your challenge works as if you were 4 levels higher (damage and order bonuses, not uses). 8,000 gp. |
4 | Commander\'s Banner | One more tactician use a day, 60 ft. range and 2 rounds longer. 10,000 gp. |
4 | Valiant | A +1 weapon property: +1d6 damage against your challenge target, and help against its disarm and sunder. |
4 | Barding | Armor for the mount at ×2 cost for Medium, ×4 for Large. Medium or heavy barding slows it. |
4 | Horseshoes of Speed | +30 ft. land speed for a hoofed mount. 3,000 gp. |
4 | Amulet of Natural Armor | +1 to +5 natural armor for you or the mount. |
4 | Mithral | Lighter armor: full plate counts as medium for movement and has less armor check penalty. |
4 | War Lance | A +3 lance that gives you and your mount a +2 shield bonus while mounted. 10,310 gp. |
3 | Saddle | A military saddle gives +2 on Ride to stay in the saddle and a 75% chance to stay on if knocked out. |
3 | Horsemaster\'s Saddle | +5 on Ride, +5 on the mount\'s Acrobatics, and the mount gains your teamwork feats. 12,000 gp. |
3 | Knight-Captain\'s Lance | A +2 silver lance whose pennon can be your banner; three times a day a hit gives allies +2 against that target. 22,710 gp. |
3 | Headband of Alluring Charisma | +2 to +6 Cha: order abilities that scale with Cha, Diplomacy and Intimidate. |
3 | Impact | A +2 weapon property: damage as one size larger, and its enhancement on bull rush (Unseat). |
3 | Ring of Protection | +1 to +5 deflection AC. |
3 | Equestrian Belt | Ride checks for staying on and fighting succeed automatically in medium or lighter armor; +4 on other Ride checks. 3,200 gp. |
3 | Courageous | Morale bonuses on saves against fear grow; pairs with your banner. |
2 | Lance of Jousting | A +1 lance; a hit on a mounted foe forces a Ride check to stay in the saddle. 4,310 gp. |
2 | Collar of the True Companion | +2 Int for an animal: the mount understands a language. 10,000 gp. |
2 | War Saddle | The wearer acts as combat trained and the rider gets +5 on Ride. Your mount is combat trained already. 5,000 gp. |
''')
    c.p(f'Which item slots a mount can use, and whether its natural attacks can take [[Amulet of Mighty Fists]], are Ask Your GM '
        f'#{ask["mount_slots"]}.', 'small')
