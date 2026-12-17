"""Min-Max Tome: buying numbers (wealth by level, gold per +1, the AC ladder, consumables, slots)."""

WBL = [(2, 1000), (3, 3000), (4, 6000), (5, 10500), (6, 16000), (7, 23500), (8, 33000), (9, 46000), (10, 62000), (11, 82000),
       (12, 108000), (13, 140000), (14, 185000), (15, 240000), (16, 315000), (17, 410000), (18, 530000), (19, 685000), (20, 880000)]

# Core Rulebook Table 15-29 (Magic Item Gold Piece Values): base price = bonus squared x this
CURVES = [
    ('Ability score (enhancement)', 1000, 'Belts, headbands', 'Only even bonuses (+2, +4, +6) are sold'),
    ('Armor or shield (enhancement)', 1000, 'Magic armor and shields', 'Plus the masterwork item; +5 at most, specials count toward +10'),
    ('Armor bonus (bracers)', 1000, '[[Bracers of Armor]]', 'Doesn\'t stack with worn armor (both armor bonuses)'),
    ('Saving throws (resistance)', 1000, '[[Cloak of Resistance]]', 'The cheapest save bonus in the game'),
    ('AC (deflection)', 2000, '[[Ring of Protection]]', 'Also works against touch attacks'),
    ('Natural armor (enhancement)', 2000, '[[Amulet of Natural Armor]]', 'Stacks with racial natural armor'),
    ('Weapon (enhancement)', 2000, 'Magic weapons, [[Amulet of Mighty Fists]] (neck slot, 4,000 gp × bonus²)', 'Attack and damage; specials count toward +10'),
    ('Saving throws (other: luck, insight, sacred, profane)', 2000, '[[Stone of Good Luck (Luckstone)|luckstone]] (luck, also skills and checks)', 'Custom items need the GM'),
    ('AC (other: luck, insight, sacred, profane)', 2500, '[[Dusty Rose Prism (Normal) Ioun Stone|dusty rose prism ioun stone]] (+1 insight)', 'Custom items need the GM'),
    ('Skill (competence)', 100, 'Skill items (+5 at 2,500 gp, +10 at 10,000 gp)', 'The cheapest number go up per point'),
]


def gp(x):
    return f'{x:,}'


def ac_ladder():
    """Cheapest-first purchase order for AC from four item lines (armor enhancement, shield enhancement, deflection, natural armor)."""
    lines = {'armor +': 1000, 'shield +': 1000, 'ring +': 2000, 'amulet +': 2000, 'ioun/insight +': 2500}
    have = {k: 0 for k in lines}
    total, out = 0, []
    for step in range(1, 26):
        best, cost = None, None
        for k, m in lines.items():
            if have[k] >= 5: continue
            if k == 'ioun/insight +' and have[k] >= 1: continue     # only the +1 dusty rose prism is a published item
            c = m * ((have[k] + 1) ** 2 - have[k] ** 2) if k != 'ioun/insight +' else 5000
            if cost is None or c < cost: best, cost = k, c
        if best is None: break
        have[best] += 1
        total += cost
        out.append((step, best, cost, total))
    return out


def economy(g, ask):
    c = g.chapter('Buying Numbers', 'Wealth, the gold price of every +1, and where your gold goes first', key='economy')
    c.p('Gold is the slowest number-go-up resource but the most permanent one: an item bonus works in every round of every fight. The magic item '
        'pricing rules make the price of a bonus grow with its **square**, so every bonus gets more expensive per point as it grows. That '
        'makes the min-max rule simple: **buy the cheapest next +1**, whichever number it lands on, and spread your gold across many bonus '
        'types instead of piling it into one.', 'body')
    c.h('Wealth by level')
    rows = []
    half = (len(WBL) + 1) // 2
    for i in range(half):
        a = WBL[i]
        b = WBL[i + half] if i + half < len(WBL) else ('', '')
        rows.append([str(a[0]), gp(a[1]) + ' gp', '', str(b[0]), (gp(b[1]) + ' gp') if b[1] != '' else ''])
    c.table(['Level', 'Wealth', '', 'Level', 'Wealth'], rows, [0.15, 0.3, 0.1, 0.15, 0.3], title='Table: character wealth by level (Core Rulebook)')
    c.p(f'For 1st-level characters see starting gold by class. Buying any item at its price assumes a market that sells it (Ask Your GM #{ask["availability"]}).', 'small')
    c.h('The gold price of +1')
    c.p('Core Rulebook Table 15-29 prices a bonus as **bonus² × a fixed amount**. The amount depends on the bonus type, and it is the best map of which '
        f'bonuses are cheap. Published items follow it closely; a custom item priced from it needs your GM (Ask Your GM #{ask["custom"]}).', 'body')
    rows = []
    for what, k, items, note in CURVES:
        prices = [k * b * b for b in (1, 2, 3, 4, 5)]
        if what.startswith('Ability'):
            cells = ['—', gp(k * 4), '—', gp(k * 16), '—']
        else:
            cells = [gp(p) for p in prices]
        rows.append([f'**{what}**', *cells, items, note])
    c.table(['Bonus', '+1', '+2', '+3', '+4', '+5', 'Classic item', 'Notes'], rows, [0.19, 0.065, 0.065, 0.065, 0.075, 0.075, 0.24, 0.225],
            title='Table: base price by bonus (gp; ability items also +6 at 36,000)')
    c.p('**Read across a row for the marginal price.** A cloak goes from +4 to +5 for 9,000 gp; a ring of protection from +4 to +5 for 18,000 gp. '
        'Early on, every +1 is cheap; past +3, each new point costs more than a whole new bonus type at +1 or +2. A slotless item costs double '
        '(ioun stones), and adding a new ability to an item you wear costs 50% more than making it alone (Adding New Abilities, Core Rulebook).', 'small')
    c.h('The AC ladder: cheapest next +1 first')
    lad = ac_ladder()
    rows = []
    for i in range(0, len(lad), 2):
        a = lad[i]
        b = lad[i + 1] if i + 1 < len(lad) else None
        rows.append([f'+{a[0]}', a[1].replace(' +', f' +{_count(lad, i, a[1])}'), gp(a[2]), gp(a[3]), '',
                     *( [f'+{b[0]}', b[1].replace(' +', f' +{_count(lad, i + 1, b[1])}'), gp(b[2]), gp(b[3])] if b else ['', '', '', ''])])
    c.table(['AC', 'Buy', 'Costs', 'Total', '', 'AC', 'Buy', 'Costs', 'Total'], rows,
            [0.06, 0.15, 0.1, 0.12, 0.04, 0.06, 0.15, 0.1, 0.12], title='Table: the cheapest order to buy +1 AC (enhancement prices only; add the masterwork armor and shield)')
    c.p('Armor and shield enhancement are the cheapest, then the ring and amulet, then the +1 insight ioun stone. A character without a shield '
        'skips those steps and pays the ring and amulet prices sooner. Every rung is a different item, so all of them stack.', 'small')
    c.h('Consumables: renting a number by the fight')
    c.p('When a permanent item is out of reach, a wand or potion rents the same bonus by the fight. By the item price rules, a potion costs '
        '50 × spell level × caster level, a scroll 25 × spell level × caster level, and a 50-charge wand 750 × spell level × caster level: '
        '15 × spell level × caster level a charge.', 'body')
    rows = []
    for name, sl, cl, why in [('[[Shield of Faith]]', 1, 1, '+2 deflection AC for 1 minute'), ('[[Mage Armor]]', 1, 1, '+4 armor AC for 1 hour'),
                              ('[[Bless]]', 1, 1, '+1 morale attack, party, 1 minute'), ('[[Enlarge Person]]', 1, 1, '+2 size Str, reach'),
                              ('[[Bull\'s Strength]]', 2, 3, '+4 enhancement Str, 3 minutes'), ('[[Barkskin]]', 2, 3, '+2 natural armor for 30 minutes'),
                              ('[[Heroism]]', 3, 5, '+2 morale attack, saves, skills, 50 minutes'), ('[[Haste]]', 3, 5, 'extra attack, 5 rounds (scroll or wand)')]:
        rows.append([name, f'{sl} / CL {cl}', gp(50 * sl * cl), gp(25 * sl * cl), gp(750 * sl * cl), gp(15 * sl * cl), why])
    c.table(['Buff', 'Level / CL', 'Potion', 'Scroll', 'Wand (50)', 'Per wand charge', 'What it buys'], rows,
            [0.17, 0.11, 0.09, 0.09, 0.1, 0.12, 0.32], title='Table: consumable prices by the formula (gp)')
    c.p('[[Brew Potion]] makes potions only of spells of 3rd level or lower that target creatures or objects (no personal spells); anyone can drink one, but a wand or scroll needs the spell on '
        'your list (or Use Magic Device). A potion\'s numbers use its caster level, so a CL 1 [[Shield of Faith]] is only +2.', 'small')
    c.h('Where the gold goes: the slot map')
    c.table(['Slot', 'The number item', 'Bonus type', 'Alternatives that compete for the slot'], [
        ['**Headband**', 'Headband of Vast Intelligence / Inspired Wisdom / Alluring Charisma', 'Enhancement to a mental score', 'Two-score and three-score headbands'],
        ['**Belt**', '[[Belt of Giant Strength]], Incredible Dexterity, Mighty Constitution', 'Enhancement to a physical score', '[[Belt of Physical Might]], [[Belt of Physical Perfection]]'],
        ['**Shoulders**', '[[Cloak of Resistance]]', 'Resistance to saves', 'Many utility cloaks; a cloak of resistance is usually worth keeping'],
        ['**Neck**', '[[Amulet of Natural Armor]]', 'Enhancement to natural armor', '[[Amulet of Mighty Fists]] for natural or unarmed fighters'],
        ['**Ring ×2**', '[[Ring of Protection]]', 'Deflection to AC', 'One ring of protection and one utility ring is the usual split'],
        ['**Armor / shield**', 'Magic armor and shield', 'Enhancement to the armor or shield bonus', '[[Bracers of Armor]] (wrists) for casters and monks'],
        ['**Weapon**', 'Magic weapon', 'Enhancement to attack and damage', '[[Amulet of Mighty Fists]] (neck)'],
        ['**Slotless**', 'Ioun stones, manuals and tomes, [[Stone of Good Luck (Luckstone)|luckstone]]', 'Insight, enhancement, inherent, luck', 'No slot limit, so they cost double'],
    ], [0.14, 0.34, 0.2, 0.32])
    c.bottom('The big six (weapon or amulet, armor, ring, amulet, cloak, belt/headband) come first because they are cheap at +1 and +2. After that, '
             'the cheapest next +1 is usually a new bonus type, not the next step of an item you already own.')


def _count(lad, i, key):
    return sum(1 for x in lad[:i + 1] if x[1] == key)
