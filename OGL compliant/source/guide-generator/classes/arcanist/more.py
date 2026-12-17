"""Arcanist tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in builder-ref (bq.py class NAME --text).
Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the arcanist class, and what it costs', key='multiclass')
    c.bottom('Most arcanists should stay arcanist to 20th: exploits, the reservoir and consume spells follow arcanist level only, and you are '
             'already a level behind a wizard on spells. The exceptions are the [[Hidden Jungle Academy Arcanist]] (full casting and spell mastery '
             'tricks for a good Hidden Jungle Academy Initiate), the [[Loremaster]] (full casting and secrets for a divination-minded scholar) and the '
             '[[Mystic Theurge]] for a two-list caster.')
    c.rated('multiclass', '''
2 | Sorcerer 1 | A bloodline\'s 1st-level power and arcana; the bloodline development exploit then stacks your arcanist levels on it. Costs a spell level\'s timing. | ref=no
2 | Wizard 1 | An arcane school and bond; school understanding then stacks your arcanist levels on the school powers. Costs a spell level\'s timing. | ref=no
2 | Cleric 3 or Oracle 3 | The divine half of a Mystic Theurge. | ref=no
2 | Fighter 1 | Martial weapons and armor proficiency for an Eldritch Knight, and a combat feat. | ref=no
1 | Any other dip | Exploits, the reservoir and spells all follow arcanist level. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Hidden Jungle Academy Arcanist | d6, +1 level of arcane casting at every level. Halcyon druid spells, spontaneous and immediate spell mastery, and for a Hidden Jungle Academy Initiate the reservoir keeps growing. Needs a good alignment, [[Scholar]], [[Spell Mastery]], Spellcraft, Knowledge (arcana) and (nature) 5 ranks each, and 3rd-level arcane spells prepared: arcanist 6 with the Hidden Jungle Academy Initiate archetype, so entry at 7th. | ask={ask["regional"]}
3 | Loremaster | d6, +1 level of arcane casting at every level, secrets, lore and bonus languages. Needs two Knowledge skills at 7 ranks, three metamagic or item creation feats, [[Skill Focus]] (a Knowledge) and seven divination spells (one of 3rd level): arcanist 8 at the earliest. You lose exploits past arcanist 7. |
3 | Mystic Theurge | +1 level of arcane and divine casting at every level, and combined spells. Needs 2nd-level arcane and divine spells: arcanist 4 and cleric 3, so entry at 8th. Two spell lists, both behind. |
2 | Eldritch Knight | d10, full BAB and bonus combat feats, +1 arcane casting at nine of ten levels. Needs martial weapons (a fighter dip) and 3rd-level arcane spells: fighter 1 and arcanist 6, so entry at 8th. |
2 | Arcane Trickster | Sneak attack and tricky spells. Needs sneak attack +2d6 and Disable Device and Escape Artist 4 ranks: a rogue dip and a late start. |
2 | Hidden Order Knight Signifer | +1 casting at every level. Needs medium armor proficiency (an arcanist has none), [[Arcane Armor Training]] or Warrior Priest, 3rd-level spells and a slain devil. Lawful only. |
1 | Dragon Disciple | Needs 1st-level arcane spells cast without preparation. An arcanist prepares her spells first, so most GMs say no. |
1 | Arcane Archer | Needs BAB +6 and archery feats; an arcanist has BAB +6 only at 12th. |
''', title='Prestige classes')
    c.p('A prestige class that adds "+1 level of existing arcane spellcasting class" advances arcanist spells per day, spells prepared and caster '
        'level only (official FAQ), not exploits or the reservoir, and gives no free spellbook spells. Each prestige class also has its own short '
        'guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A [[Headband of Vast Intelligence]], a [[Cloak of Resistance]], [[Bracers of Armor]] or the armored mask exploit, and a '
             '[[Ring of Protection]]. Then metamagic rods and a [[Ring of Wizardry]], which doubles your slots of one level. Wands carry the '
             f'spells you cast every day so your preparations go further. Items written for wizards or spontaneous casters are Ask Your GM #{ask["items"]}.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A spellbook, a spell component pouch, a light crossbow and a dagger, potions or a wand of cure light wounds, scrolls of '
                   '[[Mage Armor]] if you don\'t prepare it.'],
        ['4 to 6', '[[Cloak of Resistance]] +1, [[Headband of Vast Intelligence]] +2, a wand of [[Mage Armor]] or [[Shield]], scrolls of the '
                   'narrow spells.'],
        ['7 to 9', '[[Bracers of Armor]] +2, a [[Handy Haversack]], [[Belt of Mighty Constitution]] +2, a lesser [[Rod of Metamagic, Extend]].'],
        ['10 to 12', '[[Ring of Protection]] +2, headband +4, a lesser [[Rod of Metamagic, Persistent]], a [[Ring of Wizardry]] I or II.'],
        ['13 and up', '[[Rod of Metamagic, Quicken]] (lesser), [[Ring of Freedom of Movement]], [[Belt of Physical Might]], headband +6, '
                      '[[Cloak of Displacement (Minor)]], more rings of wizardry.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', f'''
5 | Headband of Vast Intelligence | +2 to +6 Int: spell DCs, bonus spells and skill ranks. The headband\'s skill ranks are the retroactive ranks, not extra ones (official FAQ). |
5 | Cloak of Resistance | +1 to +5 on all saves. |
4 | Ring of Wizardry | Doubles your arcane spells per day of one level (I to IV for 1st to 4th; bonus spells from Int aren\'t doubled). An arcanist casts from slots, so this is pure power. |
4 | Rod of Metamagic, Quicken | Three quickened spells a day. Use rods for metamagic you lack as feats. |
4 | Rod of Metamagic, Persistent | Three persistent spells a day: the controller\'s rod. |
4 | Bracers of Armor | +1 to +8 armor bonus with no spell failure. The armored mask exploit gives mage armor for a point instead. |
4 | Ring of Protection | Deflection AC, which works against touch attacks. |
3 | Rod of Metamagic, Extend | Longer buffs. Cheap. |
3 | Belt of Mighty Constitution | +2 to +6 Con: hit points. |
3 | Belt of Physical Might | Two physical scores: Dex and Con. |
3 | Handy Haversack | Draw any item, including scrolls and wands, as a move action. |
3 | Ring of Freedom of Movement | Grapples, paralysis and slowing magic don\'t stop your casting. |
3 | Cloak of Displacement (Minor) | A constant 20% miss chance. |
3 | Staff of Power | Strong spells in a staff, and a staff is something consume magic items can drain once a day. |
2 | Pearl of Power | Recalls a prepared spell "prepared and then cast". An arcanist\'s spells aren\'t used up, so whether it restores a slot is a GM call. | ask={ask["items"]}
2 | Runestone of Power | A free spell a day for spontaneous casters. An arcanist casts spontaneously from prepared spells: ask before you buy one. | ask={ask["items"]}
2 | Blessed Book | 1,000 pages of spells with no copying cost, but its text names a wizard. | ask={ask["items"]}
2 | Spellguard Bracers | +2 to cast defensively. For a blade adept. |
2 | Rod of Absorption | Absorbs targeted spells and pays for your prepared spells with the levels. |
''', sort=True)
    c.h('Wands and scrolls')
    c.p('Wands and scrolls of sorcerer/wizard spells need no Use Magic Device check. Wands carry what you cast every day, so your few prepared '
        'spells go further; scrolls carry what you need once a week. Consume magic items drains 5 charges from a wand for points (a wand with fewer than 5 left is destroyed for nothing).', 'small')
    c.table(['Item', 'Spell', 'Why'], [
        ['Wand', '[[Mage Armor]], [[Shield]]', 'Defenses without a preparation or a slot.'],
        ['Wand', '[[Infernal Healing]]', 'Cheap healing between fights.'],
        ['Wand', '[[Enlarge Person]], [[Bull\'s Strength]]', 'Buffs for the party\'s fighter.'],
        ['Scroll', '[[Knock]], [[Water Breathing]], [[Tongues]]', 'Answers you need a few times a campaign.'],
        ['Scroll', '[[Remove Curse]], [[Break Enchantment]], [[Dispel Magic]]', 'Fixes for bad days; keep one each.'],
        ['Scroll', '[[Teleport]], [[Plane Shift]]', 'Travel before you can cast it, or a spare.'],
    ], [0.12, 0.42, 0.46], small=False)
