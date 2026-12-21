"""Witch tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in builder-ref (bq.py class NAME --text).
Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the witch class, and what it costs', key='multiclass')
    c.bottom('Most witches should stay witch to 20th: hexes, the familiar and patron spells follow witch level only, and a prestige class that adds '
             '"+1 level of spellcasting" doesn\'t add patron spells (official FAQ). The big exception is the [[prestige:Winter Witch|Winter Witch]] prestige class, whose '
             'levels stack with witch levels for hexes, the familiar and every witch class ability. The [[Evangelist]] is the other prestige class '
             'that keeps your hexes growing.')
    c.rated('multiclass', '''
2 | Cleric or Oracle 1 to 3 | Armor proficiency, divine healing and a second spell list. Only on the way to the [[Mystic Theurge]]: every level delays your spells and hexes. | ref=no
2 | Fighter 1 | Martial weapons and armor for an [[Eldritch Knight]] entry, or a White-Haired Witch who wants armor. Armor still gives arcane spell failure. | ref=no
1 | Wizard or Sorcerer 1 | A second arcane list that never catches up. Your familiar levels stack, but it only stores witch spells. | ref=no
1 | Any other dip | Hexes, the familiar and patron spells all follow witch level. A dip costs a hex and a spell level. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
5 | Winter Witch | d6, 1/2 BAB, good Will. +1 level of witch spellcasting and patron spells at nine of ten levels, and every level stacks with witch levels for hexes, the familiar and major and grand hexes. Ice tomb, hoarfrost and numbing chill as winter hexes, then cold that halves resistance and partly ignores immunity. Needs the ice magic feature (the [[Winter Witch]] archetype), a patron, Knowledge (arcana) 5 and Spellcraft 5 ranks, and three cold spells, one of 3rd level: witch 5, so prestige from 6th. Fire spells are lost for good. | ask={ask["regional"]}
3 | Evangelist | d8, 3/4 BAB, good Fort and Ref. From 2nd every level counts as a level of your aligned class for its features, hexes and spells included. Needs a single deity, Deific Obedience (Knowledge (religion) 3 ranks) and 3rd-level spells. You lose one level of witch progress and gain obedience boons. | ask={ask["deity"]}
3 | Mystic Theurge | d6, 1/2 BAB. +1 level of arcane and divine casting every level. Needs 2nd-level arcane and divine spells and Knowledge (arcana) and (religion) 3 ranks: witch 3 and cleric or oracle 3. Hexes and patron spells stop at your witch level, so you are a caster with two lists and few hexes. |
2 | Loremaster | d6, 1/2 BAB, +1 caster level every level and secrets. Needs seven divination spells (one of 3rd level), three metamagic or item creation feats, Skill Focus (Knowledge) and 7 ranks in two Knowledge skills: witch 7 at the earliest. Hexes stop. |
2 | MathFinder Savant | d6, 1/2 BAB, +1 caster level at nine of ten levels, scroll and wand mastery. Needs [[Magical Aptitude]], an item creation feat, Knowledge (arcana), Spellcraft and Use Magic Device 5 ranks and 2nd-level spells. Hexes stop. |
2 | Souldrinker | d6, 1/2 BAB, +1 caster level at eight of ten levels, a cacodaemon familiar and enervation. Neutral evil, a daemon faith, [[Great Fortitude]] and Fiendish Obedience. For an evil necromancer campaign only. |
1 | Eldritch Knight | Full BAB and +1 arcane caster level at nine of ten levels, but it needs martial weapons (a fighter dip) and you lose hexes. A witch has nothing to fight with. |
1 | Arcane Trickster | Needs mage hand, which is not on the witch list, and sneak attack +2d6. |
1 | Hidden Order Knight Signifer | Needs medium armor proficiency and Arcane Armor Training; a witch has neither. |
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. A prestige class that '
        'adds "+1 level of spellcasting" advances your spells per day and caster level only: no hexes, patron spells or familiar growth, unless '
        'its own text says otherwise (the Winter Witch and Evangelist do). Each prestige class also gets its own short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A [[Headband of Vast Intelligence]] first: it raises every hex and spell DC. Then [[Cloak of Resistance]], [[Ring of Protection]] and '
             'a [[Pearl of Power]] for your best spell. Keep your familiar in a [[Familiar satchel]] and carry scrolls of your key spells in case it dies.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A [[Spell component pouch]], a [[Familiar satchel]] for your familiar, a dagger or quarterstaff, potions or a wand of cure light '
                   'wounds, and scrolls of your two best spells.'],
        ['4 to 6', '[[Headband of Vast Intelligence]] +2, [[Cloak of Resistance]] +1, a [[Hexing Doll]] for the big foe, a 1st-level [[Pearl of Power]].'],
        ['7 to 9', '[[Ring of Protection]] +1, [[Bracers of Armor]] or a wand of [[Mage Armor]], [[Belt of Mighty Constitution]] +2, [[Handy Haversack]].'],
        ['10 to 12', 'Headband +4, [[Amulet of Natural Armor]], [[Rod of Metamagic, Extend]], a [[Ring of Spell Storing]] or more pearls.'],
        ['13 and up', 'Headband +6, [[Belt of Physical Might]], [[Ring of Freedom of Movement]], [[Rod of Metamagic, Persistent]] or '
                      '[[Rod of Metamagic, Quicken]], [[Ring of Mind Shielding]].'],
    ], [0.15, 0.85], small=False)
    c.rated('item', f'''
5 | Headband of Vast Intelligence | +2 to +6 Int: spell and hex DCs, bonus spells and skill points. Your most important item. |
5 | Cloak of Resistance | +1 to +5 on all saves, including your weak Fortitude and Reflex. |
4 | Pearl of Power | Recalls one prepared spell of its level a day. A witch prepares spells, so it works. |
4 | Ring of Protection | Deflection AC, which also works against touch attacks. |
4 | Hexing Doll | Stuffed with a creature's hair, +2 DC on your hexes against that creature. Hunt one foe. |
4 | Familiar satchel | An armored case that gives a Tiny familiar total cover. Cheap insurance for your spellbook. | ask={ask["familiar"]}
4 | Belt of Mighty Constitution | +2 to +6 Con: hit points and Fortitude on a d6. |
3 | Bracers of Armor | Armor bonus with no spell failure; mage armor does the same for less. |
3 | Amulet of Natural Armor | Natural armor AC. |
3 | Rod of Metamagic, Extend | Extend three spells a day without a bigger slot. |
3 | Rod of Metamagic, Persistent | A second save against your best spell, three times a day. |
3 | Rod of Metamagic, Quicken | A swift-action spell three times a day: a hex and a spell in one round. |
3 | Ring of Spell Storing | Five levels of spells ready to cast. |
3 | Handy Haversack | Draw scrolls and wands as a move action. |
3 | Ring of Freedom of Movement | Immune to grapples and paralysis. |
3 | Ring of Mind Shielding | Hides your alignment and thoughts. |
3 | Belt of Physical Might | Dex and Con at once. |
2 | Cauldron of Brewing | +5 on Craft (alchemy) for a cauldron witch. |
2 | Spell component pouch | Your material components. |
2 | Boots of Speed | Haste for the party's melee if no patron gives it. |
2 | Winged Boots | Fly on command if you skipped the flight hex. |
2 | Runestone of Power | The spontaneous version of a pearl: for a Ley Line Guardian only. |
''', title='Magic items and gear')
    c.h('Answers to common problems')
    c.table(['Problem', 'Answer'], [
        ['A foe saves against your hex', '[[Accursed Hex]] retries a once-a-day hex at once; [[Hex Vulnerability]] lets you use it again later. '
                                         '[[Evil Eye]] (saves) and [[Ill Omen]] first make the next save worse.'],
        ['Spell resistance', 'Hexes are supernatural: spell resistance doesn\'t apply. Spells that skip it: [[Glitterdust]], [[Web]], '
                             '[[Black Tentacles]], [[Solid Fog]].'],
        ['Mind-immune foes', 'Slumber, charm and [[Evil Eye]] (mind-affecting) fail; use [[Misfortune]], [[Agony]], [[Ice Tomb]], [[Baleful Polymorph]] and '
                             'curse spells. Agony, Ice Tomb and Baleful Polymorph need a Fortitude save, which undead and constructs ignore: against those, lean on Misfortune.'],
        ['Your familiar dies', 'Replace it a day later (500 gp per witch level). Keep scrolls of your key spells to reteach it.'],
        ['Taking too many hits', '[[Mage Armor]], [[False Life]], the [[Iceplant]] hex, a [[Ring of Protection]] and staying 30 ft. back.'],
        ['Flying foes', 'The [[Flight]] hex at 5th, or [[Fly]]. Most hexes don\'t need line to the ground, only range.'],
        ['Out of spells', 'Hexes have no daily limit. Spend the rest of the day on slumber, evil eye and misfortune.'],
    ], [0.26, 0.74], small=False)
    c.h('Wands and scrolls')
    c.p('Wands and scrolls of spells on the witch list need no Use Magic Device check. Scrolls also teach your familiar new spells (Learn from a '
        'Scroll), so a scroll is a spell known you can add the day you need it.', 'small')
    c.table(['Item', 'Spell', 'Why'], [
        ['Wand', '[[Cure Light Wounds]]', 'Healing between fights after the healing hex is used.'],
        ['Wand', '[[Mage Armor]]', 'Armor for you and the familiar without a slot.'],
        ['Wand', '[[Infernal Healing]]', 'Cheap healing out of combat.'],
        ['Scroll', '[[Remove Curse]], [[Remove Disease]], [[Neutralize Poison]]', 'Answers you need a few times a campaign.'],
        ['Scroll', '[[Dimension Door]], [[Teleport]]', 'Escape and travel.'],
        ['Scroll', '[[Raise Dead]], [[Break Enchantment]]', 'Emergencies.'],
    ], [0.12, 0.42, 0.46], small=False)
