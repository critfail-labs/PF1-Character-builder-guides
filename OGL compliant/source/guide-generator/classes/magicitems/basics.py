"""Magic Item Guide: how to use it, how magic items work, and wealth / shopping by level."""
from guidegen import chapters
from .data import WBL, WBL_AT, gp, n, weapon_bonus_price, armor_bonus_price, MW_WEAPON, MW_ARMOR


def how_to_use(g, ask):
    c = g.chapter('How to Use This Guide', 'Find what you want to buy or build, read the price, check the rating', key='how-to-use', numbered=False)
    c.p('Magic items are where most of a MathFinder character\'s gold goes, and their rules are spread over many books. This guide puts them in '
        'the order you meet them: slots, what you can afford, **how to price and build a magic weapon or armor**, what each ability and material '
        'costs, and which items in each slot are worth the gold.', 'lead')
    c.callout('tip', 'Quick start: what do you want to do?',
              '**Price a magic weapon:** [[ch:weapons]] (recipe and price table), then [[ch:weapon-abilities]]. **Armor or a shield:** '
              '[[ch:armor]], then [[ch:armor-abilities]]. **Choose a metal:** [[ch:materials]].',
              '**Spend your gold this level:** [[ch:wealth]] has a shopping plan from 3rd to 20th level. **Pick a ring, cloak, belt or boots:** '
              '[[ch:slots]] goes slot by slot; slotless items and ioun stones are in [[ch:slotless]]. **Craft items:** [[ch:crafting]].',
              '**Look up any item:** Part II lists every magic item, alchemical item, poison and drug in the reference files, A to Z by type '
              'and slot, with its price and what it does. Start at [[ch:cat-weapons]] or use the Contents.')
    c.h('How to read a rated table')
    c.p('**Rating** runs from 5 (build-defining) to 1 (weak), for the characters who can use the item; tables are sorted best first. The '
        '**name** links to its rules on Archives of Nethys; under it in grey are the books and the **Price**: a gold amount, or "+N" for an '
        'ability priced as an extra +N of enhancement ([[ch:weapons]]). **Why** says what it does, who wants it and the catch; tags mark a '
        'Official FAQ, an Ask Your GM ruling, or an Elephant in the Room change.', 'body')
    chapters.ratings_and_labels(c, 'characters', g.noun)
    c.callout('note', 'Standard assumptions',
              '**Prices** are the market prices in the reference files. Selling an item gets half its price; crafting it costs half ([[ch:crafting]]).',
              '**Wealth:** the Core Rulebook wealth by level (3,000 gp at 3rd, 108,000 gp at 12th, 880,000 gp at 20th), printed in [[ch:wealth]].',
              f'**Availability:** every price assumes a settlement that sells the item. Big cities sell most things; villages don\'t (Ask Your GM #{ask["availability"]}).',
              '**Sources:** official material only for every main rule and rating. Third-party material appears only in teal, labelled THIRD-PARTY. '
              'D&D 3.5-era items that MathFinder never reprinted are marked [3.5e-era] in grey.',
              '**Ratings** are this guide\'s own (no community ratings), for a typical character who can use the item at the level its price '
              'fits. Every price table is computed from the Core Rulebook formulas.')
    return c


def basics(g, ask):
    c = g.chapter('Magic Item Basics', 'Slots, activation, identifying, buying and selling', key='basics')
    c.p('Five rules cover almost every question about an item you already own: which **slot** it uses, how you **activate** it, how you learn '
        'what it does, what happens when it is damaged, and what it sells for.', 'body')
    c.h('Item slots: what you can wear at once')
    c.p('A humanoid body can wear 15 magic items at once: one in each of 14 slots, and two rings. Extra items in a full slot do nothing. Items that use no '
        'slot ("slotless", such as ioun stones and bags) cost double for the same power (Table 15-29), because you can carry any number of them.', 'body')
    c.table(['Slot', 'What goes there', 'The usual first item', 'Other strong choices'], [
        ['**Armor**', 'Suits of armor', 'Magic armor ([[ch:armor]])', '[[Celestial Armor]], [[Mithral Full Plate of Speed]]'],
        ['**Shield**', 'Shields', 'Magic shield', '[[Ring of Force Shield]] (a shield with no slot cost)'],
        ['**Belt**', 'Belts, girdles', '[[Belt of Giant Strength]] or Incredible Dexterity or Mighty Constitution', '[[Belt of Physical Might]] (two scores)'],
        ['**Body**', 'Robes, vestments', '—', '[[Monk\'s Robe]], [[Robe of Arcane Heritage]]'],
        ['**Chest**', 'Mantles, shirts, vests', '[[Quick Runner\'s Shirt]]', '[[Sash of the War Champion]] (fighters)'],
        ['**Eyes**', 'Lenses, goggles', '[[Eyes of the Eagle]]', '[[Lenses of Detection]], [[Goggles of Night]]'],
        ['**Feet**', 'Boots, shoes, slippers', '[[Boots of Speed]] (later)', '[[Boots of Striding and Springing]], [[Winged Boots]]'],
        ['**Hands**', 'Gloves, gauntlets', '—', '[[Glove of Storing]], [[Gloves of Dueling]]'],
        ['**Head**', 'Hats, helms, circlets, masks', '[[Hat of Disguise]]', '[[Jingasa of the Fortunate Soldier]], [[Circlet of Persuasion]]'],
        ['**Headband**', 'Headbands, phylacteries', 'Headband of Vast Intelligence, Inspired Wisdom or Alluring Charisma', '[[Headband of Mental Prowess]] (two scores)'],
        ['**Neck**', 'Amulets, brooches, periapts', '[[Amulet of Natural Armor]]', '[[Amulet of Mighty Fists]] (natural and unarmed attackers)'],
        ['**Ring ×2**', 'Rings', '[[Ring of Protection]]', '[[Ring of Freedom of Movement]], [[Ring of Evasion]]'],
        ['**Shoulders**', 'Cloaks, capes', '[[Cloak of Resistance]]', '[[Cloak of Displacement (Minor)|Minor cloak of displacement]]'],
        ['**Wrists**', 'Bracers, bracelets', '[[Bracers of Armor]] (no-armor characters)', '[[Bracers of Falcon\'s Aim]]'],
        ['**Weapon**', 'Held weapons', 'Magic weapon ([[ch:weapons]])', '[[Amulet of Mighty Fists]] for unarmed and natural attacks'],
    ], [0.12, 0.2, 0.32, 0.36], title='Table: the 14 slots, plus held weapons (Core Rulebook pg. 459)')
    c.h('Activating an item')
    c.table(['Method', 'Items', 'Action', 'Who can use it'], [
        ['**Use-activated**', 'Worn items, potions, weapons, armor', 'None (worn, wielded) or the action of using it (drink a potion: standard, provokes)', 'Anyone'],
        ['**Command word**', 'Most items with powers you switch on', 'Standard action; does not provoke', 'Anyone who knows the word (Knowledge (arcana or history) DC 30, or detect magic/identify reveals it)'],
        ['**Spell trigger**', 'Wands, staves', 'Standard action; does not provoke', 'Anyone with the spell on their class list (even a paladin with no spells yet), or Use Magic Device DC 20'],
        ['**Spell completion**', 'Scrolls', 'Standard action or the casting time; provokes like casting', 'Casters with the spell on their list (caster level check if theirs is lower), or Use Magic Device DC 20 + caster level'],
    ], [0.17, 0.22, 0.3, 0.31], title='Table: the four ways to activate an item (Core Rulebook pg. 458)')
    c.p('**Taking an item off ends its effect on you.** An item that gives an effect to its wearer stops the moment you remove it, even if the '
        'effect has a duration left (official FAQ, Magic Items, Wearers, and Durations). Using a potion, scroll, staff or wand is **not casting a '
        'spell** for feats and class features (official FAQ, Items as Spells): Spell Focus, an evoker\'s bonus damage and bloodline powers don\'t apply.', 'small')
    c.h('Identifying, using unfamiliar items, and damage')
    c.table(['Task', 'How', 'DC or number'], [
        ['Identify a magic item', 'Spellcraft while using detect magic or identify; 3 rounds per item; once per item per day', '15 + the item\'s caster level'],
        ['Identify a potion by taste', 'Perception', '15 + the potion\'s caster level'],
        ['Decipher a scroll', 'Spellcraft (or read magic)', '20 + spell level'],
        ['Use a wand without the spell on your list', 'Use Magic Device', '20'],
        ['Use a scroll without the spell on your list', 'Use Magic Device', '20 + caster level'],
        ['Use an item meant for another class, race or alignment', 'Use Magic Device', '20 class feature · 25 race · 30 alignment'],
        ['Activate an item without its command word', 'Use Magic Device', '25'],
        ['Item saving throw', 'Only if unattended, targeted, or you roll a natural 1 on your save', '2 + half its caster level, for every save'],
        ['Repair a broken item', 'Half the materials and half the time to make it, or [[Make Whole]]', '—'],
    ], [0.34, 0.44, 0.22], title='Table: the numbers (Core Rulebook pg. 106, 108, 459, 477)')
    c.h('Buying and selling')
    c.p('You **sell** any item, including one you made, for **half its price** (trade goods are the only exception). What you can **buy** depends '
        f'on the settlement: each has a base value, and any item at or under it has a 75% chance to be on sale. Over that, only a few random items '
        f'are offered (Ask Your GM #{ask["availability"]}).', 'body')
    c.table(['Settlement', 'Base value', 'Minor items', 'Medium items', 'Major items'], [
        ['Thorp', '50 gp', '1d4', '—', '—'], ['Hamlet', '200 gp', '1d6', '—', '—'], ['Village', '500 gp', '2d4', '1d4', '—'],
        ['Small town', '1,000 gp', '3d4', '1d6', '—'], ['Large town', '2,000 gp', '3d4', '2d4', '1d4'], ['Small city', '4,000 gp', '4d4', '3d4', '1d6'],
        ['Large city', '8,000 gp', '4d4', '3d4', '2d4'], ['Metropolis', '16,000 gp', 'nearly all', '4d4', '3d4'],
    ], [0.24, 0.19, 0.19, 0.19, 0.19], title='Table 15-1: available magic items (Core Rulebook pg. 460)')
    c.bottom('Wear one item per slot, keep a little gold for consumables, and remember the half-price rule both ways: selling loses half, '
             'crafting saves half. A metropolis is where the expensive shopping happens.')
    return c


# ---------------------------------------------------------------- wealth and the shopping plan
# (level, weapon total bonus, armor total bonus, cloak, ring, amulet, [stat items]) : a martial character's "big six" by level.
# Weapon = masterwork longsword (315 gp) + bonus; armor = masterwork breastplate (350 gp) + bonus.
PLAN = [(3, 0, 1, 0, 0, 0, []), (4, 1, 1, 0, 0, 0, []), (5, 1, 1, 1, 1, 0, []), (6, 1, 1, 1, 1, 0, [2]), (7, 1, 2, 1, 1, 1, [2]),
        (8, 2, 2, 1, 1, 1, [2]), (9, 2, 2, 2, 1, 1, [2, 2]), (10, 3, 2, 2, 1, 1, [2, 2]), (11, 3, 3, 2, 1, 1, [4, 2]), (12, 3, 3, 3, 2, 2, [4, 2]),
        (13, 4, 3, 3, 2, 2, [4, 2]), (14, 4, 4, 3, 3, 2, [4, 4]), (15, 5, 4, 4, 3, 3, [4, 4]), (16, 5, 5, 4, 3, 3, [6, 4]),
        (17, 6, 5, 5, 4, 3, [6, 4]), (18, 7, 6, 5, 4, 4, [6, 6]), (19, 7, 6, 5, 5, 4, [6, 6]), (20, 8, 7, 5, 5, 5, [6, 6])]
STAT = {2: 4000, 4: 16000, 6: 36000}


def plan_rows():
    rows = []
    for lvl, w, a, cl, ri, am, st in PLAN:
        cost = (MW_WEAPON + 15 + weapon_bonus_price(w)) + (MW_ARMOR + 200 + armor_bonus_price(a)) + 1000 * cl * cl + 2000 * ri * ri + \
            2000 * am * am + sum(STAT[x] for x in st)
        share = cost / WBL_AT[lvl]
        assert share <= 0.75, f'shopping plan at {lvl}th spends {share:.0%} of wealth'
        rows.append([str(lvl), n(WBL_AT[lvl]), f'+{w}' if w else 'mw', f'+{a}' if a else 'mw', f'+{cl}' if cl else '—', f'+{ri}' if ri else '—',
                     f'+{am}' if am else '—', ', '.join(f'+{x}' for x in st) or '—', n(cost), f'{share:.0%}'])
    return rows


def wealth(g, ask):
    c = g.chapter('Wealth and Shopping by Level', 'What you can afford, and a plan for spending it', key='wealth')
    c.p('MathFinder assumes a character\'s gear is worth about the **wealth by level** below. A GM uses it to balance treasure; you use it to '
        'know what you can afford. Spend about **two-thirds on permanent items that raise numbers** and keep the rest for utility items and consumables.', 'body')
    rows = []
    half = (len(WBL) + 1) // 2
    for i in range(half):
        a = WBL[i]
        b = WBL[i + half] if i + half < len(WBL) else None
        rows.append([str(a[0]), gp(a[1]), '', str(b[0]) if b else '', gp(b[1]) if b else ''])
    c.table(['Level', 'Wealth', '', 'Level', 'Wealth'], rows, [0.15, 0.3, 0.1, 0.15, 0.3],
            title='Table: character wealth by level (Core Rulebook Table 12-4)')
    c.p('At 1st level you start with your class\'s starting gold instead (for example 2d6 × 10 gp for a wizard, 5d6 × 10 gp for a fighter).', 'small')
    c.h('The big six')
    c.p('Six items raise the numbers every character needs, and they are the cheapest +1s in the game. Buy them first, then fill the other '
        'slots with utility items.', 'body')
    c.table(['Item', 'Bonus type', 'Price at +1 / +2 / +3 / +4 / +5', 'Raises'], [
        ['Magic weapon (or [[Amulet of Mighty Fists]])', 'Enhancement', '2,000 / 8,000 / 18,000 / 32,000 / 50,000 + the weapon', 'Attack and damage; overcomes DR'],
        ['Magic armor (and shield)', 'Enhancement to armor', '1,000 / 4,000 / 9,000 / 16,000 / 25,000 + the armor', 'AC'],
        ['[[Cloak of Resistance]]', 'Resistance', '1,000 / 4,000 / 9,000 / 16,000 / 25,000', 'All three saves'],
        ['[[Ring of Protection]]', 'Deflection', '2,000 / 8,000 / 18,000 / 32,000 / 50,000', 'AC, including touch AC'],
        ['[[Amulet of Natural Armor]]', 'Enhancement to natural armor', '2,000 / 8,000 / 18,000 / 32,000 / 50,000', 'AC (not touch)'],
        ['Belt and headband', 'Enhancement to ability scores', '+2: 4,000 · +4: 16,000 · +6: 36,000', 'One score each (two- and three-score versions cost more)'],
    ], [0.26, 0.17, 0.33, 0.24], title='Table: the big six')
    c.page_break()   # keeps the 18-row plan table whole on one page
    c.h('A shopping plan from 3rd to 20th level')
    c.p('One way to spend the wealth above on the big six, for a martial character with a longsword and a breastplate. The **weapon** and **armor** '
        'columns are the total bonus (enhancement plus special abilities: a +1 flaming sword is a +2 total). The plan leaves a quarter or more of '
        'your wealth for boots, utility items and consumables, and the last column shows how much of your wealth the big six take. '
        'Casters swap the weapon for a [[Pearl of Power]] or [[Rod of Metamagic, Extend|metamagic rod]] and the armor for [[Bracers of Armor]].', 'body')
    c.table(['Lvl', 'Wealth', 'Weapon', 'Armor', 'Cloak', 'Ring', 'Amulet', 'Belt / headband', 'Big six cost', '% of wealth'], plan_rows(),
            [0.06, 0.11, 0.08, 0.08, 0.08, 0.08, 0.08, 0.15, 0.14, 0.14], title='Table: the big six by level (computed: longsword and breastplate)')
    c.p('**Order of upgrades.** Every bonus costs bonus² × a fixed amount, so each +1 costs more than the last. Buy the cheapest next +1 '
        'first: armor and cloak steps are the cheapest, weapon, ring and amulet steps cost double. Past +3, a new item at +1 or +2 is usually '
        'cheaper than another step on an item you already own.', 'small')
    c.h('Consumables every party should carry')
    c.p('Keep 5% to 10% of your wealth in consumables. The usual kit: a [[Cure Light Wounds|wand of cure light wounds]] (750 gp, 50 heals), '
        'two or three potions of [[Cure Light Wounds|cure light wounds]] for when the healer is down, alchemist\'s fire or acid for swarms, a '
        'scroll or potion of [[Lesser Restoration|lesser restoration]] and [[Remove Disease|remove disease]], and from 9th level a scroll of '
        '[[Breath of Life]] or [[Raise Dead]] money. [[ch:consumables]] has the prices.', 'small')
    c.bottom('Big six first, cheapest +1 first, about two-thirds of your wealth on permanent bonuses, and a healing wand from the first time you can afford it.')
    return c
