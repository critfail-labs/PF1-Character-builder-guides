"""Shaman tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and spell progression were read from each class's table and text in builder-ref (text/classes.json).
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the shaman class, and what it costs', key='multiclass')
    c.bottom('Stay a shaman. Spells, spirit magic, hexes, the spirit and the wandering spirit all follow shaman level. The one prestige class built '
             'for you is the [[Hidden Name 90 Emissary]]: its levels stack with shaman levels for your spirit, spirit magic and hexes, it advances casting at '
             '7 of 10 levels, and it turns your spirit animal into a summoned outsider. Its cost is the wandering spirit, which it doesn\'t advance.')
    c.rated('multiclass', '''
3 | Witch 1 to 3 | Witch hexes as a witch, and your spirit animal becomes the conduit to your patron and stores your witch spells. Each level delays your spells. The way to arcane 2nd-level spells for the Mystic Theurge. | ref=no
2 | Oracle 1 | Charisma to a revelation, but your spirit and mystery must match (change one with your GM). Costs a spell level. | ref=no
2 | Fighter 1 | Heavy armor, martial weapons and a combat feat for a battle shaman. Costs a spell level for the whole game. | ref=no
1 | Any other dip | Spirit abilities, hexes and spirit magic all follow shaman level. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
5 | Hidden Name 90 Emissary | Its levels stack with shaman levels for your spirit, spirit magic and hexes; +1 level of casting at 7 of 10 levels (not 1st, 5th or 9th). Your spirit animal gains eidolon evolutions; from 2nd it becomes an animus, a summoned outsider (summon monster IV, rising to VIII) that keeps its spirit animal ability. Manifest will (Wis on a physical check or save) and calm spirit. Needs Iron Will, Spirit Beacon (Wis 15), Diplomacy and Knowledge (religion) 5 ranks, and a spirit animal: reachable at 6th. Doesn't advance the wandering spirit. |
4 | Exalted | +1 level of divine casting at all 10 levels, boons at 3rd, 6th and 9th, an extra domain at 5th. Needs a deity of your alignment, Deific Obedience, Skill Focus (Knowledge [religion]), Diplomacy and Knowledge (religion) 5 ranks and 3rd-level divine spells. Hexes and spirit abilities stop growing. | ask={ask["deity"]}
3 | Divine Scion | +1 level of divine casting at all 10 levels and damage against an opposed alignment. Needs Iron Will, Weapon Focus with your deity's favored weapon, three skills at 5 ranks and a deity of identical alignment. Hexes stop growing. | ask={ask["deity"]}
3 | Mystic Theurge | +1 arcane and +1 divine caster level at every level. Needs 2nd-level arcane spells (witch 3 or wizard 3) as well as divine. Both lists fall behind, and hexes stop. |
3 | Evangelist | Each level after the first counts as a shaman level for your class features, with its own 3/4 BAB and d8. Needs Deific Obedience and 3rd-level spells. Costs one shaman level overall. | ask={ask["deity"]}
2 | Green Faith Acolyte | A neutral nature priest's class that advances a druid's companion and wild empathy; a shaman has neither. Needs the Green Faith Acolyte feat. |
2 | Holy Vindicator | Needs the channel energy class feature: the Life spirit's channel or the Witch Doctor's may qualify (ask your GM). Full BAB and d10, but loses three caster levels and all hex progression. |
''', title='Prestige classes')
    c.p('Requirements above are from each prestige class\'s rules text in the reference files. "+1 level of casting" adds spells per day and caster '
        'level only; spirit magic slots follow your spell levels, but hexes, spirit abilities and the wandering spirit don\'t advance unless the class '
        'says so. Only the Hidden Name 90 Emissary\'s spirit bond does.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('Buy a [[Headband of Inspired Wisdom]] first: more spells and higher spell and hex DCs. Then a [[Cloak of Resistance]], a lesser '
             '[[Rod of Metamagic, Extend|extend rod]] for long buffs, and [[Pearl of Power|pearls of power]]. A wand of [[Cure Light Wounds]] does the '
             'out-of-combat healing, and with [[Enhanced Cures]] each charge heals far more. Protect your spirit animal: an [[Amulet of Natural Armor]] '
             'or [[Ring of Protection]] works on it if it can wear one, by GM ruling.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Breastplate or a chain shirt, a longspear or a heavy crossbow, a wand of [[Cure Light Wounds]].'],
        ['4 to 6', '[[Headband of Inspired Wisdom]] +2, [[Cloak of Resistance]] +1, mithral breastplate, a [[Pearl of Power]] (1st).'],
        ['7 to 9', 'Lesser extend rod, +1 armor, [[Ring of Protection]] +1, a wand of [[Restoration, Lesser|lesser restoration]].'],
        ['10 to 12', '+4 headband, [[Belt of Physical Might]] (Con and Dex, or Str for a battle shaman), [[Phylactery of Positive Channeling]] for a Life channeler.'],
        ['13 and up', '+6 headband, [[Ring of Freedom of Movement]], higher pearls of power, a lesser quicken rod.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', f'''
5 | Headband of Inspired Wisdom | More spells and higher spell and hex DCs. |
4 | Cloak of Resistance | Saves: your Fortitude and Reflex are poor. |
4 | Rod of Metamagic, Extend | Three extended spells a day without a higher slot. |
4 | Pearl of Power | Recover a prepared spell slot of its level once a day. Whether it works on a spirit magic slot is Ask Your GM #{ask["runestone"]}. | ask={ask["runestone"]}
4 | Ring of Protection | Deflection AC. Doesn\'t stack with the ward hex. |
3 | Phylactery of Positive Channeling | +2d6 on the Life spirit\'s channel. |
3 | Belt of Physical Might | Con and Dex for most shamans, Str and Con for a battle shaman. |
3 | Amulet of Natural Armor | AC. |
3 | Ring of Freedom of Movement | Permanent freedom of movement: the shaman list lacks the spell. |
3 | Handy Haversack | Utility. |
2 | Headband of Alluring Charisma | Only for a spirit-ability or channel shaman with Cha in the plan. |
''', title='Magic items')
    c.rated('item', '''
5 | Mithral | Armor counts one category lighter for movement, with a higher max Dex. It doesn't change proficiency. |
4 | Breastplate | Medium armor with a decent max Dex. |
3 | Longspear | Reach for a battle shaman. Simple. |
3 | Heavy Crossbow | A ranged option. Simple. |
''', title='Armor and weapons')
