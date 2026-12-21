"""Wizard tome: multiclassing and prestige classes, gear and magic items."""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the wizard class, and what it costs', key='multiclass')
    c.bottom('A pure wizard is the strongest caster. Leave only for a concept the wizard cannot reach alone: a weapon gish (Eldritch Knight), a skill-monkey '
             'spell thief (Arcane Trickster), or two full lists at once (Mystic Theurge). Every level away from wizard delays your next spell level.')
    c.callout('faq', 'What a prestige class does not give you (official FAQ)',
              'Prestige classes that advance spellcasting give caster level, spells per day and spells known only. They do not advance school powers or arcane bond, '
              'and a wizard gets no free spellbook spells for those levels.')
    c.rated('prestige', '''
4 | Loremaster | Spells per day each level, plus lore and secrets. Costs little for a pure caster. |
4 | Eldritch Knight | A fighter-wizard. Full BAB and a bonus combat feat, spells per day at most levels. The weapon gish's home ([[bp:The Eldritch Knight (weapon gish)]]). |
3 | Arcane Trickster | Rogue and wizard together: sneak attack with rays and ranged legerdemain. See the Rogue guide for the entry tricks. |
3 | Mystic Theurge | Two casting classes at once; both fall behind a single-class caster. [[bp:The Mystic Theurge]]. |
3 | Hidden Jungle Academy Arcanist | A good-aligned path that adds healing spells; check the class table for its casting. |
2 | Hidden Order Knight Signifer | Hidden Order Knight order caster. Heavy entry cost for a wizard. |
2 | MathFinder Savant | Item and lore tricks. |
1 | Arcane Archer | For an archer, not a wizard. |
''')
    c.h('One-level and short dips')
    c.rated('multiclass', '''
3 | Fighter 1 | Martial and armor proficiency, a combat feat and d10 hit points at the start. The cleanest Eldritch Knight entry. | ref=no
3 | Rogue 1 (or Unchained Rogue 1) | Sneak attack and skills. The Arcane Trickster entry; Accomplished Sneak Attacker can speed it up (Ask your GM). | ref=no
3 | Cleric 1 or Oracle 1 | Divine casting for Mystic Theurge. A cleric's domain adds a few useful powers. | ref=no
2 | Magus 1 to 3 | Spell combat and arcane pool. Tempting for a gish, but two prepared arcane classes split your caster level badly. | ref=no
2 | Sorcerer 1 | A bloodline power (such as claws for a shapechanger) at the cost of a caster level. Rarely worth it. | ref=no
1 | Any martial class past 1st | Each level away from wizard costs a spell level for a long time. | ref=no
''')


def gear(g):
    c = g.chapter('Gear and Magic Items', 'What to buy or craft, by level', key='gear')
    c.bottom('Headband of vast intelligence first, then a cloak of resistance, then a belt for Dex and Con. Pearls of power turn a great spell into two. '
             'With Craft Wondrous Item, every item below costs you half.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 4', 'Scrolls of situational spells, a wand of [[Mage Armor]] or [[Magic Missile]], a [[Spell Component Pouch]], a [[Handy Haversack]] once you can afford it.'],
        ['5 to 8', '[[Headband of Vast Intelligence]] +2, [[Cloak of Resistance]] +2, [[Pearl of Power]] (1st and 2nd), a lesser [[Metamagic Rod, Extend]].'],
        ['9 to 12', 'Headband +4, [[Belt of Physical Might]] +2 (Dex, Con), [[Ring of Protection]] +2, [[Amulet of Natural Armor]] +2 as your bonded object, pearls of power (3rd).'],
        ['13 to 16', 'Headband +6, belt +4, cloak +4, a [[Metamagic Rod, Quicken]], pearls of power for your best levels.'],
        ['17 to 20', 'A [[Tome of Clear Thought]] and a [[Manual of Bodily Health]], belt +6, cloak +5, a greater [[Metamagic Rod, Persistent]], pearls of power (8th, 9th).'],
    ], [0.12, 0.88], small=False)
    c.rated('item', '''
5 | Headband of Vast Intelligence | Your most important item: DCs, bonus spells, and fixed skill ranks. | ask=6
5 | Pearl of Power | Recall a spent spell. A cheap way to cast your best spell twice. |
4 | Cloak of Resistance | Better saves; Fortitude and Reflex need it. |
4 | Belt of Physical Might | Dex and Con together: AC, initiative, hit points, Fortitude. |
4 | Metamagic Rod, Extend | Lesser version: three extended spells a day (up to 3rd level) for 3,000 gp. | db=Rod of Metamagic, Extend
4 | Metamagic Rod, Quicken | Quicken without the feat. Expensive, but two spells a round. | db=Rod of Metamagic, Quicken
4 | Metamagic Rod, Persistent | Persistent without the feat. | db=Rod of Metamagic, Persistent
4 | Ring of Protection | Deflection AC, also against touch attacks. |
3 | Amulet of Natural Armor | AC, and a good bonded object. | ask=7
3 | Blessed Book | A spellbook with free inscription for 1,000 pages. |
3 | Handy Haversack | Any item as a move action, and room for your library. |
3 | Boots of Speed | Haste for 10 rounds a day without a spell slot. |
3 | Bracers of Armor | Armor bonus with no spell failure if you skip mage armor. |
3 | Ring of Wizardry | Doubles your base spells per day of one level (1st to 4th); bonus slots are not doubled. Very expensive. |
3 | Tome of Clear Thought | Inherent Int for the late game. |
3 | Manual of Bodily Health | Inherent Con for the late game. |
2 | Hat of Disguise | Disguise self at will. |
2 | Robe of the Archmagi | +5 armor AC, +4 resistance on saves, spell resistance 18 and +2 on checks to beat spell resistance (not allowed under the level-12 standard). 75,000 gp and alignment-locked. |
1 | Runestone of Power | Works only for spontaneous casters. Useless to a wizard: buy a pearl of power. |
1 | Mnemonic Vestment | Lets a spontaneous caster cast once a day from a scroll or spellbook with a spent slot. A wizard, who prepares spells, gets nothing from it. |
''', title='For every wizard')
    c.rated('item', '''
4 | Ring of Invisibility | Invisibility at will. The sniper's escape button. |
3 | Cloak of Elvenkind | +5 Stealth. The sniper hides after every shot. |
3 | Winged Boots | Fly three times a day without a slot. |
3 | Amulet of Mighty Fists | Enhancement bonus on natural attacks and unarmed strikes: the shapechanger's weapon. |
3 | Belt of Giant Strength | Str for the weapon gish (and for your forms, until polymorph sets your Str). |
3 | Ring of Freedom of Movement | Grapples and paralysis do not stop you. Melee wizards need it. |
3 | Sleeves of Many Garments | Change clothes and look instantly. The infiltrator's friend. |
''', title='For specific Build Paths')
