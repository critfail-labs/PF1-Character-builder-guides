"""Magic Item Guide: crafting magic items (feats, cost, time, the check, custom pricing, upgrades) and the unusual items
(intelligent, cursed, artifacts). Rules from builder-ref rules.json (Magic Item Creation, Core Rulebook pg. 548-553) and feats.json."""
from .data import gp, n, weapon_bonus_price, MW_WEAPON

FEATS = [
    ['[[Scribe Scroll]]', '1st', 'Scrolls of any spell you know', '2 hours (base price 250 gp or less), else 1 day per 1,000 gp'],
    ['[[Brew Potion]]', '3rd', 'Potions of spells of 3rd level or lower you know that target creatures or objects', '2 hours (250 gp or less), else 1 day per 1,000 gp'],
    ['[[Craft Wondrous Item]]', '3rd', 'Belts, cloaks, boots, amulets, ioun stones: everything that isn\'t another type', '1 day per 1,000 gp'],
    ['[[Craft Magic Arms and Armor]]', '5th', 'Magic weapons, armor and shields (you supply the masterwork item)', '1 day per 1,000 gp of the magic'],
    ['[[Craft Wand]]', '5th', 'Wands of spells of 4th level or lower you know', '1 day per 1,000 gp'],
    ['[[Forge Ring]]', '7th', 'Rings', '1 day per 1,000 gp'],
    ['[[Craft Rod]]', '9th', 'Rods', '1 day per 1,000 gp'],
    ['[[Craft Staff]]', '11th', 'Staves (always made with 10 charges)', '1 day per 1,000 gp'],
]

# (effect, formula, example) from Table 15-29 (Core Rulebook pg. 550)
BONUS_TABLE = [
    ['Ability bonus (enhancement)', 'Bonus² × 1,000 gp', '[[Belt of Incredible Dexterity]] +2'],
    ['Armor bonus (enhancement)', 'Bonus² × 1,000 gp', '+1 chainmail'],
    ['Bonus spell', 'Spell level² × 1,000 gp', '[[Pearl of Power]]'],
    ['AC bonus (deflection)', 'Bonus² × 2,000 gp', '[[Ring of Protection]] +3'],
    ['AC bonus (other: luck, insight, sacred, profane)', 'Bonus² × 2,500 gp', '[[Dusty Rose Prism (Normal) Ioun Stone|Ioun stone (dusty rose prism)]]'],
    ['Natural armor bonus (enhancement)', 'Bonus² × 2,000 gp', '[[Amulet of Natural Armor]] +1'],
    ['Save bonus (resistance)', 'Bonus² × 1,000 gp', '[[Cloak of Resistance]] +5'],
    ['Save bonus (other: luck, insight, sacred, profane)', 'Bonus² × 2,000 gp', '[[Stone of Good Luck (Luckstone)|Stone of good luck]]'],
    ['Skill bonus (competence)', 'Bonus² × 100 gp', '[[Cloak of Elvenkind]]'],
    ['Spell resistance', '10,000 gp per point over SR 12 (SR 13 minimum)', '[[Mantle of Spell Resistance]]'],
    ['Weapon bonus (enhancement)', 'Bonus² × 2,000 gp', '+1 longsword'],
]
SPELL_TABLE = [
    ['Single use, spell completion (scroll)', 'Spell level × caster level × 25 gp', 'Scroll of haste'],
    ['Single use, use-activated (potion)', 'Spell level × caster level × 50 gp', 'Potion of cure light wounds'],
    ['50 charges, spell trigger (wand)', 'Spell level × caster level × 750 gp', 'Wand of fireball'],
    ['Command word', 'Spell level × caster level × 1,800 gp', '[[Cape of the Mountebank]]'],
    ['Use-activated or continuous', 'Spell level × caster level × 2,000 gp ²', '[[Lantern of Revealing]]'],
]
SPECIAL_TABLE = [
    ['Charges per day', 'Divide by (5 ÷ charges per day)', '[[Boots of Teleportation]]'],
    ['No space limitation (slotless) ³', 'Multiply the entire cost by 2', 'Ioun stone'],
    ['Multiple different abilities', 'Multiply the lower item cost by 1.5', '[[Helm of Brilliance]]'],
    ['Charged (50 charges)', '½ the unlimited-use base price', '[[Ring of the Ram]]'],
    ['Armor, shield or weapon', 'Add the cost of the masterwork item', '+1 composite longbow'],
    ['Spell with a material component cost', 'Add it into the price per charge ⁴', 'Wand of stoneskin'],
]


def crafting(g, ref, ask):
    c = g.chapter('Crafting Magic Items', 'Half price, one day per 1,000 gp, and a Spellcraft check', key='crafting')
    c.p('Crafting is the biggest discount in MathFinder: **an item costs half its price to make**. A crafter in the party effectively has 50% more '
        'wealth to spend, and the party usually shares it. The price is the catch: a feat, a day per 1,000 gp of downtime, and the spells the item requires.', 'lead')
    c.callout('tip', 'Crafting in five steps',
              '**1. Feat.** Have the item creation feat for its type (table below). It is the one requirement you can never skip.',
              '**2. Requirements.** Meet the spells and other requirements in the item\'s entry, or accept **+5 to the DC** for each one you skip.',
              '**3. Pay.** Spend half the base price in raw materials when you start, plus the full cost of the masterwork weapon or armor and any costly material component.',
              '**4. Work.** 8 hours of work per 1,000 gp of base price (minimum 8 hours), no more than 8 hours a day and one item a day.',
              f'**5. Check.** Spellcraft (or the Craft skill listed for the item) against **DC 5 + the item\'s caster level**; you can take 10 (official FAQ). Crafting rules can vary (Ask Your GM #{ask["crafting"]}).')
    c.h('The item creation feats')
    c.table(['Feat', 'Caster level', 'Makes', 'Time'], FEATS, [0.27, 0.11, 0.38, 0.24], title='Table: item creation feats (Core Rulebook pg. 119-132)')
    c.p('The caster level requirement is for the feat. An item\'s own caster level is not a requirement to make it unless its Requirements line says so '
        '(official FAQ). A caster level from a spell-like ability doesn\'t qualify for the feat (official FAQ), but a spell-like ability can supply a '
        'spell requirement (official FAQ). [[Master Craftsman]] lets a non-caster use ranks in one Craft or Profession skill as caster level for Craft '
        'Wondrous Item and Craft Magic Arms and Armor (not wands, scrolls or other spell items), and [[Cooperative Crafting]] adds +2 on the check '
        'and doubles the gold you craft each day.', 'body')
    c.h('The rules, one by one')
    c.table(['Rule', 'What it says'], [
        ['**Cost**', 'Half the base price in magic supplies. Armor, shields and weapons add the masterwork item\'s cost on top (it isn\'t halved); '
                     'items with costly material components add those in full.'],
        ['**Time**', '8 hours per 1,000 gp of base price, minimum 8 hours (potions and scrolls of 250 gp or less: 2 hours). Up to 8 hours a day, one item '
                     'a day. Days needn\'t be consecutive.'],
        ['**Faster**', '+5 DC halves the time: 4 hours per 1,000 gp.'],
        ['**While adventuring**', '4 hours a day of work counts as 2. A distracting or dangerous place halves progress the same way.'],
        ['**The check**', 'DC 5 + caster level, +5 for each requirement you don\'t meet (anything but the feat; potions, scrolls, wands and staves '
                          'still need their spells). Take 10 allowed. Fail and the item doesn\'t work; fail by 5 or more and it is **cursed**.'],
        ['**Spell requirements**', 'You can supply a spell from your own slots, a scroll or wand, a spell-like ability, or another caster. A scroll '
                                   'of the other tradition works if you can activate it (Use Magic Device).'],
        ['**Caster level**', 'You choose a caster level no lower than the minimum to cast the spell and no higher than your own. Weapons and armor '
                             'need caster level 3 × the enhancement bonus (skippable for +5 DC: Official FAQ).'],
        ['**One at a time**', 'Starting a new item wastes the materials of the one in progress.'],
    ], [0.2, 0.8], title='Table: magic item creation (Core Rulebook pg. 548)')
    # worked example
    blade = MW_WEAPON + 15
    magic = weapon_bonus_price(2)
    c.callout('note', 'Worked example: crafting a +1 flaming longsword',
              f'**Price:** masterwork longsword {n(blade)} + total bonus +2 ({n(magic)}) = {gp(blade + magic)}.',
              f'**Cost to craft:** {n(blade)} for the masterwork sword (you supply it) + half of {n(magic)} = **{gp(blade + magic // 2)}**.',
              f'**Time:** {magic // 1000} days ({n(magic)} gp of magic: 8 hours a day). **Check:** [[wability:Flaming|Flaming]] has caster level 10th, so the item does: '
              'Spellcraft DC 15 (5 + 10), DC 20 if you can\'t supply fireball, flame blade or flame strike. You need caster level 5th for the feat, not 10th.',
              f'You save {gp(blade + magic - (blade + magic // 2))}: exactly the price of a +2 cloak of resistance.')
    c.h('Pricing a custom item (Table 15-29)')
    c.p('For an item not in the books, find the closest published item first: that is the price the GM will compare against. Otherwise, '
        'Table 15-29 gives the starting formula. Every custom item needs the GM\'s approval '
        f'(Ask Your GM #{ask["custom"]}).', 'body')
    c.table(['Effect', 'Base price', 'Example'], BONUS_TABLE, [0.38, 0.33, 0.29], title='Table 15-29: bonuses (Core Rulebook pg. 550)')
    c.table(['Spell effect', 'Base price', 'Example'], SPELL_TABLE, [0.38, 0.33, 0.29], title='Table 15-29: spell effects')
    c.table(['Special', 'Adjustment', 'Example'], SPECIAL_TABLE, [0.38, 0.33, 0.29], title='Table 15-29: adjustments')
    c.p('² A continuous item based on a spell measured in rounds costs ×4; 1 minute/level ×2; 10 minutes/level ×1.5; 24 hours or more ×½. '
        '³ An item that doesn\'t take up a body slot costs double. ⁴ A continuous or unlimited item is priced as if it had 100 charges; one with a '
        'daily limit as if it had 50. A 0-level spell counts as ½ level.', 'small')
    c.table(['Situation', 'Rule'], [
        ['**Several similar abilities, no body slot**', 'The most costly ability in full, plus 75% of the next, plus ½ of each other.'],
        ['**Different abilities** (a save bonus and a spell)', 'Add them together. On a slotted item, each extra ability costs +50%.'],
        ['**Needs a skill to use**', 'About 10% cheaper.'],
        ['**Only one class or alignment can use it**', '30% cheaper.'],
        ['**Who sets the price**', 'Always the lowest-level caster who could make it, whoever actually makes it.'],
        ['**Cost multipliers** (size, material)', 'Base item with its material first, then size multipliers, then masterwork, then crafting discounts (official FAQ).'],
    ], [0.36, 0.64], title='Table: putting a custom price together (Core Rulebook pg. 549)')
    c.h('Adding abilities to an item you own')
    c.p('Upgrading costs **the new item\'s price minus the old one\'s**: a +1 longsword becomes a +2 vorpal longsword for the difference '
        'between the two. Weapons and armor pay no surcharge ([[ch:weapons]] has the upgrade table). Adding a new ability to an item that '
        'takes a body slot costs **+50%**: adding invisibility to a ring of protection +2 costs a ring of invisibility × 1.5. That surcharge is why '
        'combining two cheap slotted items is rarely a bargain. The same feat lets you mend a broken item for half the materials and time.', 'body')
    c.bottom('Craft the big six first, spend downtime in 8-hour blocks, take 10 on the check, and treat every custom item as a conversation with your GM.')
    return c


def strange(g, ref, ask):
    c = g.chapter('Intelligent Items, Cursed Items and Artifacts', 'The items you can\'t (or shouldn\'t) buy', key='strange')
    c.table(['Kind', 'What it is', 'What it means for you'], [
        ['**Intelligent items**', 'Permanent items with Intelligence, Wisdom and Charisma, treated as constructs. They have senses, powers, '
                                  'sometimes a special purpose, and an **Ego** score. Potions, scrolls and wands are never intelligent.',
         'Powers on top of the item\'s own. When you go against its alignment or purpose, you make a Will save against its Ego or the item is dominant for a day.'],
        ['**Cursed items**', 'Usually crafting failures (a check failed by 5 or more). A curse can be a drawback, a delusion or the opposite effect.',
         'Identifying the item only reveals the curse if the check beats the DC by 10 or more. Some can\'t be thrown away until [[Remove Curse]] succeeds (caster level check DC 10 + the item\'s caster level).'],
        ['**Minor artifacts**', 'Items that can no longer be made by mortal means, though more than one may exist.',
         'Found, never bought or crafted.'],
        ['**Major artifacts**', 'Unique items of campaign-changing power, each with one specific means of destruction.',
         'A story, not a purchase: the GM decides when they appear and leave.'],
    ], [0.18, 0.44, 0.38], title='Table: the unusual magic items (Core Rulebook pg. 532-547)')
    c.p('An intelligent item adds to its Ego for its base price: +1 above 1,000 gp, rising to +12 above 200,000 gp. A magic item\'s Ego counts '
        'only once it is intelligent. Artifacts can never be purchased, nor are they found in random treasure.', 'small')
    return c
