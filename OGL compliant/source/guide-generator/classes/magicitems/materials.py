"""Magic Item Guide: special materials and how they change the price of weapons, armor and shields.

Price modifiers are copied from the material texts in builder-ref (equipment.json, special-materials). Weapon and armor
examples are computed from those modifiers and the base costs in builder-ref.
"""
from .data import gp, n, base_cost, weapon_bonus_price, armor_bonus_price, MW_WEAPON, MW_ARMOR
from .rows import rated

# name: (weapon price rule, includes masterwork?, one-line effect). A rule is ('flat', gp) | ('x', multiplier) |
# ('lb', gp per pound) | None (no weapons). The enchant surcharge is applied the first time the item is made magic.
WEAPON_MATS = [
    ('Adamantine', ('flat', 3000), True, 0, 'Ignores hardness under 20 when sundering or hitting objects; beats DR/adamantine.'),
    ('Cold Iron', ('x', 2), False, 2000, 'Beats DR/cold iron (demons, fey). Double the base cost, +2,000 gp the first time it is enchanted.'),
    ('Alchemical Silver', ('flat', 90), False, 0, 'Beats DR/silver (devils, lycanthropes). –1 damage with slashing or piercing weapons. Light +20, one-handed +90, two-handed +180.'),
    ('Mithral', ('lb', 500), True, 0, 'Counts as silver for DR and weighs half; no –1 damage. Priced per pound (+500 gp/lb).'),
    ('Hidden Name 113 Steel', ('x', 1.5), False, 3000, 'As cold iron, at 1.5 × the base cost, +3,000 gp the first time it is enchanted.'),
    ('Elysian Bronze', ('flat', 1000), False, 0, '+1 damage against magical beasts and monstrous humanoids, then +1 attack against that kind for a day.'),
    ('Fire-Forged Steel', ('flat', 600), True, 0, 'After taking 10 fire damage, +1d4 fire on attacks for 2 rounds.'),
    ('Living Steel', ('flat', 500), False, 0, 'Repairs 2 hit points a day. Against sunder and breakage.'),
    ('Blood Crystal', ('flat', 1500), False, 0, '+1 damage against a bleeding target. Half the normal hit points.'),
    ('Voidglass', ('flat', 1000), False, 0, 'Piercing or slashing weapons deal +1 damage on a hit.'),
    ('Spiresteel', ('flat', 2000), True, 0, 'On a confirmed critical, Will save (DC 10 + 2 × enhancement) or staggered 1 round.'),
    ('Hidden Name 100', ('flat', 6000), True, 0, '+1 circumstance bonus on attack rolls (not ammunition).'),
    ('Singing Steel', ('flat', 6000), True, 0, 'Counts as alchemical silver (with its –1 damage); start a bardic performance one action faster.'),
    ('Silversheen', ('flat', 750), True, 0, 'Counts as alchemical silver and never rusts.'),
    ('Noqual', ('flat', 500), False, 5000, 'Half weight, +4 on its saves against magic, +1 damage against created constructs and undead; +5,000 gp to make it magic.'),
    ('Siccatite', ('flat', 1000), False, 0, '+1 fire or cold damage per hit, and 1 point to the wielder each round in combat.'),
    ('Inubrix', ('flat', 5000), False, 0, 'Ignores iron and steel armor and shields; deals damage one size smaller and is always broken.'),
]

# name: (light, medium, heavy, shield) price change, masterwork included?, effect. None = can't be made in that type.
ARMOR_MATS = [
    ('Mithral', (1000, 4000, 9000, 1000), True, 'One category lighter for movement and class features; max Dex +2, check penalty –3, spell failure –10%, half weight.'),
    ('Adamantine', (5000, 10000, 15000, None), True, 'DR 1/— (light), 2/— (medium) or 3/— (heavy).'),
    ('Darkleaf Cloth', (750, 1500, None, None), True, 'Leather and hide armors only: max Dex +2, check penalty –3, spell failure –10%, half weight.'),
    ('Dragonhide', ('2x', '2x', '2x', '2x'), True, 'Twice the masterwork price. Not metal (druids can wear it); immune to its dragon\'s energy type.'),
    ('Eel Hide', (1200, 1800, None, None), True, 'Leather, hide or studded leather: max Dex +1, check penalty –1, electricity resistance 2.'),
    ('Angelskin', (1000, 2000, None, None), True, 'Reduces an evil aura by 10 HD; spells and supernatural abilities that single out evil have a 20% chance to treat an evil wearer as neutral (holy weapons are unaffected).'),
    ('Elysian Bronze', (1000, 2000, 3000, None), False, 'Adamantine-style DR, but only against magical beasts and monstrous humanoids.'),
    ('Fire-Forged Steel', (1000, 2500, 3000, None), True, 'Fire resistance 2. (Frost-forged: cold resistance 2, same prices.)'),
    ('Living Steel', (500, 1000, 1500, 100), False, 'Repairs itself; can break metal weapons that roll a natural 1 against you.'),
    ('Voidglass', (1000, 2000, 4500, 3000), False, '+1, +2 or +3 resistance bonus on saves against mind-affecting magic.'),
    ('Spiresteel', (1000, 2000, 3000, None), True, 'Half its armor bonus counts against incorporeal attackers.'),
    ('Singing Steel', (750, 9000, 12000, 7000), True, 'One category lighter; max Dex +1, check penalty –1, spell failure –5%; faster bardic performance.'),
    ('Noqual', (4000, 8000, 12000, 2000), False, 'One category lighter, max Dex +2, check penalty –3, but +20% spell failure on all magic; +2 resistance on saves against spells.'),
    ('Hidden Name 100', (10000, 30000, 60000, None), True, '+1, +2 or +3 on initiative checks.'),
    ('Siccatite', (6000, 6000, 6000, None), False, 'Fire or cold resistance 5, and 1 damage a round to the wearer.'),
]


def weapon_table(ref):
    ls = base_cost(ref, 'Longsword')
    rows = []
    for name, (how, amt), mw, ench, what in WEAPON_MATS:
        if how == 'flat': mundane = ls + amt
        elif how == 'x': mundane = ls * amt
        else: mundane = ls + amt * 4                     # a longsword weighs 4 lb.
        if not mw: mundane += MW_WEAPON
        magic = mundane + weapon_bonus_price(1) + ench
        rule = {'flat': f'+{n(amt)}', 'x': f'× {amt:g} base cost', 'lb': f'+{n(amt)} per lb.'}[how]
        if ench: rule += f', +{n(ench)} to enchant'
        rows.append([f'[[material:{name}|{name}]]', rule, 'yes' if mw else 'no', gp(mundane), gp(magic), what])
    return rows


def armor_table(ref):
    base = [base_cost(ref, 'Chain shirt'), base_cost(ref, 'Breastplate'), base_cost(ref, 'Full plate'), base_cost(ref, 'Heavy steel')]
    rows = []
    for name, mods, mw, what in ARMOR_MATS:
        cells = []
        for b, m in zip(base, mods):
            if m is None: cells.append('—'); continue
            if m == '2x': cells.append(gp(2 * (b + MW_ARMOR))); continue
            cells.append(gp(b + m + (0 if mw else MW_ARMOR)))
        rows.append([f'[[material:{name}|{name}]]', *cells, 'yes' if mw else 'no', what])
    return rows


MATERIAL_ROWS = '''
5 | Mithral | Armor one category lighter (a mithral breastplate is light armor for movement, evasion, bardic casting and class features), max Dex +2, check penalty –3, half weight. Weapons count as silver. The best armor material in the game. | faq=Mithral armor
5 | Adamantine | Weapons beat DR/adamantine and ignore hardness under 20, so they sunder and cut through walls; armor gives DR 1/— to 3/—. A heavy-armor fighter's endgame armor, and an adamantine backup weapon belongs on every martial character.
4 | Cold Iron | The cheapest way to beat DR/cold iron (demons, fey) at low level. A cold iron backup weapon costs little until you enchant it.
4 | Alchemical Silver | Beats DR/silver (devils, lycanthropes) for 20 to 180 gp. Take it on a backup weapon or a stack of arrows; the –1 damage is small.
4 | Darkwood | Wooden items weigh half and count as masterwork; darkwood shields have 2 less armor check penalty. A darkwood heavy wooden shield has no armor check penalty at all. +10 gp per pound of the normal item.
4 | Dragonhide | Masterwork armor that isn't metal, so druids can wear heavy armor. Twice the masterwork price.
3 | Darkleaf Cloth | Mithral's effects for leather and hide armors (and druids). A darkleaf hide armor is a druid's best non-metal medium armor.
3 | Hidden Name 100 | +1 to +3 initiative from armor, +1 attack from weapons. Very expensive (+60,000 gp for heavy armor), but initiative is hard to buy.
2 | Voidglass | +1 to +3 saves against mind-affecting magic from armor, +1 damage from blades. The save bonus is a resistance bonus, so it doesn't stack with a cloak of resistance.
3 | Singing Steel | Light-armor-like medium armor for bards, and faster bardic performances.
3 | Elysian Bronze | +1 damage against magical beasts and monstrous humanoids; armor gives DR against them. Good in campaigns full of them.
3 | Eel Hide | Better leather armor with electricity resistance 2. Cheap.
2 | Living Steel | Self-repairing; breaks foes' metal weapons on a natural 1. Cheap insurance against sunder.
2 | Fire-Forged Steel | Fire resistance 2 from armor; weapons need a fire source first.
2 | Spiresteel | Crit-staggering weapons and armor that works against incorporeal foes. Late-game niche.
2 | Hidden Name 113 Steel | Cold iron that costs less to make but more to enchant. Only for a low-level weapon you never enchant.
2 | Noqual | Light and magic-resistant, but +20% spell failure on all magic, including divine. Not for casters.
2 | Angelskin | Hides an evil aura. For evil characters among paladins.
2 | Blood Crystal | +1 damage to bleeding targets. Pairs with bleed builds only.
2 | Silversheen | A rust-proof silver blade for +750 gp. Alchemical silver is cheaper.
1 | Inubrix | Ignores metal armor, but always broken and a size smaller in damage. A trick, not a weapon.
1 | Siccatite | +1 energy damage that also burns you every round.
'''


def materials(g, ref, ask):
    c = g.chapter('Special Materials', 'Mithral, adamantine, cold iron and the rest: what they do and what they add to the price', key='materials')
    c.p('A special material changes the **mundane** part of a weapon or armor: its base cost and, for most metals, the masterwork cost. The magic '
        'on top is priced exactly as before, so a +1 mithral chain shirt is a mithral chain shirt plus +1 (1,000 gp). The few exceptions (cold iron, '
        'nexavaran steel, noqual) charge extra once, the first time the item is enchanted.', 'body')
    c.table(['Rule', 'What it means'], [
        ['**Masterwork included**', 'Adamantine, mithral, darkleaf cloth, dragonhide and most rare metals are always masterwork, and the price change '
                                    'already includes it: don\'t add 150 or 300 gp again. The "mw in price" column below says which.'],
        ['**Which items can use it**', 'Metal materials need metal parts (an adamantine arrow yes, an adamantine quarterstaff no). Wood materials need a '
                                       'mostly wooden item. Cloth and hide materials make only leather and hide armors.'],
        ['**Mithral is still its real category for proficiency**', 'Mithral full plate is treated as medium armor for speed and class features but is still '
                                    'heavy armor for proficiency and for abilities that require light armor, such as brawling (official FAQ, Mithral armor).'],
        ['**Order of multipliers**', 'Base item and material first, then any size multiplier, then masterwork if not included (official FAQ, Cost Multipliers for Items).'],
        ['**Enchanted material surcharges**', 'Cold iron +2,000 gp, nexavaran steel +3,000 gp, noqual +5,000 gp: paid once, the first time the item becomes magic.'],
    ], [0.3, 0.7], title='Table: how a material changes the price (Ultimate Equipment pg. 48)')
    c.h('Weapons: what a longsword costs in each material')
    c.table(['Material', 'Price change', 'mw in price', 'Masterwork longsword', '+1 longsword', 'What it does'], weapon_table(ref),
            [0.15, 0.15, 0.07, 0.12, 0.11, 0.40], title='Table: weapon materials (computed for a 15 gp, 4 lb. longsword)')
    c.p('Ammunition prices per piece: adamantine +60 gp, cold iron double, alchemical silver +2 gp, blood crystal +30 gp, Elysian bronze +20 gp, '
        'fire-forged +15 gp, living steel and spiresteel +10 gp. Darkwood (+10 gp/lb.), sunsilver (+25 gp/lb.) and greenwood (+50 gp/lb.) are added to '
        'the masterwork price by the item\'s weight; whipwood is +500 gp and wyroot +1,000 to +4,000 gp.', 'small')
    c.h('Armor: what a suit costs in each material')
    c.table(['Material', 'Chain shirt (light)', 'Breastplate (medium)', 'Full plate (heavy)', 'Heavy steel shield', 'mw in price', 'What it does'],
            armor_table(ref), [0.13, 0.11, 0.12, 0.11, 0.11, 0.07, 0.35], title='Table: armor materials (computed: non-magic suit or shield in that material)')
    c.p('Add the magic on top: a +1 suit costs 1,000 gp more, a +2 suit 4,000 gp more ([[ch:armor]]). Dragonhide doubles the masterwork price of whatever '
        'it replaces. Darkwood shields add 10 gp per pound to a masterwork wooden shield.', 'small')
    c.h('Beating damage reduction')
    c.table(['DR type', 'Who has it', 'Cheapest answer', 'Permanent answer'], [
        ['DR/magic', 'Many summoned and magical creatures', '[[Magic Weapon]], any +1 weapon', 'A +1 weapon'],
        ['DR/silver', 'Devils, lycanthropes', 'Alchemical silver (+20 to +180 gp)', 'Mithral weapon, or enhancement +3'],
        ['DR/cold iron', 'Demons, fey', 'A cold iron weapon (double base cost)', 'Enhancement +3'],
        ['DR/adamantine', 'Golems, some constructs', 'Adamantine ammunition (+60 gp each)', 'Adamantine weapon, or enhancement +4'],
        ['DR/good, evil, law or chaos', 'Outsiders, aligned creatures', '[[Bless Weapon]], [[Align Weapon]]', 'Holy, unholy, axiomatic or anarchic, or enhancement +5'],
        ['DR/bludgeoning, piercing or slashing', 'Skeletons, zombies, oozes', 'Carry a weapon of each damage type', '—'],
    ], [0.2, 0.22, 0.29, 0.29], title='Table: which material or bonus beats which DR')
    rated(c, ref, 'material', MATERIAL_ROWS.replace(' | faq=Mithral armor', ''), title='Table: special materials rated (best first)')
    c.bottom('Mithral for armor, adamantine for the big hitter, and cheap cold iron and silver backups. Everything else is a niche bonus: '
             'buy it only for its exact problem.')
    return c
