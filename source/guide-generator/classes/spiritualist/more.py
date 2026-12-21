"""Spiritualist tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and spell progression were read from each class's table ("+1 level" column) and text in builder-ref. A
spiritualist casts psychic spells (the Hag-Haunted arcane, the Onmyoji and Involutionist divine), so prestige classes that need arcane or
divine spells are read as closed to the others (Ask Your GM). The phantom's abilities follow spiritualist level only (Phantom Ally aside)."""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the spiritualist class, and what it costs', key='multiclass')
    c.bottom('Stay a spiritualist. The phantom\'s Hit Dice, BAB, slams, DR and focus powers all follow your spiritualist level, so every level '
             'elsewhere weakens your second body as well as your spells. [[Phantom Ally]] softens it (the phantom counts you 4 levels higher, up to '
             'your character level). The prestige classes worth a look keep casting: the [[Agent of the Grave]] for an evil necromancer, the '
             '[[Ritualist]], and the [[Evangelist]], which keeps every spiritualist feature from its 2nd level.')
    c.callout('faq', 'Psychic, not arcane or divine',
              f'Spiritualist spells are psychic. Prestige classes that ask for arcane spells (Eldritch Knight, Arcane Trickster, Mystic Theurge) or '
              f'divine spells (Holy Vindicator, Exalted) are usually read as closed (Ask Your GM #{ask["arcane"]}). The Hag-Haunted casts arcane '
              'spiritualist spells and the Onmyoji and Involutionist cast divine ones, which may open them. Classes that ask for "spells" or a named '
              'spell are open. A prestige class that adds "+1 level of existing class" gives spells per day, spells known and caster level only, '
              'never phantom growth. The build checks in this tome credit "+1 level" only to arcane and divine classes, so spiritualist prestige '
              'caster levels are stated in words.')
    c.rated('multiclass', '''
3 | Phantom Ally with any dip | A one- to three-level dip with [[Phantom Ally]] leaves the phantom at full strength (4 levels higher, up to your character level). The dip still costs spell levels and bonded manifestation rounds. | ref=no
2 | Fighter 1 or 2 | Martial weapons, heavy armor and a bonus feat for a bonded-manifestation melee spiritualist. Costs spells and phantom levels unless you take Phantom Ally. | ref=no
2 | Cleric 1 or Oracle 1 | A domain or mystery, more healing, still a Wisdom caster (cleric). Weak for a whole level. | ref=no
1 | Any other dip | Your spells, the phantom and bonded manifestation all slow down. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Evangelist | From its 2nd level every level counts as a spiritualist level for class features (aligned class), phantom included, on its own d8, 3/4 BAB and good Reflex. Protective grace (+1, then +2 dodge AC). Needs Deific Obedience and 5 ranks in a skill other than Knowledge (religion), BAB +5 or 3rd-level spells. Costs one spiritualist level overall. |
3 | Agent of the Grave | Five levels, casting at levels 2 to 5. Inspired necromancy, lich\'s touch, undead manipulation, death\'s shroud. Any evil, Knowledge (arcana) and (religion) 5 ranks, able to cast [[Animate Dead]] (a 3rd-level spiritualist spell: entry at spiritualist 7), and a year in the Hidden Whispering Cult. Loses one caster level and five phantom levels. | ask={ask["evil"]}
3 | Ritualist | d6, casting at all 10 levels and occult ritual tools. Knowledge (arcana or history) 8 ranks, 3rd-level spells and membership in an occult group with a ritual already cast. Entry at spiritualist 8. The phantom stops growing. | ask={ask["regional"]}
2 | Esoteric Knight | d10, full BAB, a bonus combat feat at odd levels, psychic esoterica at even levels; casting only at even levels. Needs BAB +5 (spiritualist 7) and psychic spells. For a Phantom Blade or Ectoplasmatist willing to lose five caster levels. |
2 | Mortal Usher | d8, reaping strike and mortal talents, no spellcasting. Any neutral, Knowledge (planes) and (religion) 6 ranks. A grim fit for the class, but the phantom and your spells stop growing. |
2 | MathFinder Savant | Casting at 9 of 10 levels and scroll, wand and identification tricks. Magical Aptitude, an item creation feat, Knowledge (arcana), Spellcraft and Use Magic Device 5 ranks, 2nd-level spells. |
2 | Loremaster | Casting at all 10 levels. Seven different divination spells known (one 3rd level or higher), three metamagic or item creation feats, Skill Focus (Knowledge) and two Knowledge skills at 7 ranks. Your few spells known make it costly. |
1 | Stalwart Defender | Needs BAB +7, Dodge, Endurance, Toughness and medium armor proficiency (a feat for a spiritualist). No spells or phantom growth. |
1 | Hidden Name 90 Emissary | Needs Iron Will, Spirit Beacon and a familiar or spirit animal: only a Soul Warden qualifies. |
''', title='Prestige classes', sort=True)
    c.callout('tip', 'Should you take a prestige class?',
              'Rarely. Ten levels out of the class leave a 10th-level phantom against 20th-level foes. The Evangelist is the exception where your deity '
              'allows it, because aligned class keeps the phantom growing. The Agent of the Grave is only five levels, so a spiritualist 15 / Agent 5 '
              'still has a 15th-level phantom and casts as a 19th-level spiritualist. For classes without casting (Mortal Usher, Stalwart Defender), '
              'the cost is too high.')
    c.table(['Prestige class', 'Earliest entry', 'What the spiritualist gives up'], [
        ['Evangelist', 'Spiritualist 5 (5 ranks)', 'One spiritualist level (its 1st level)'],
        ['MathFinder Savant', 'Spiritualist 5 (5 ranks)', 'One caster level, and phantom growth while in it'],
        ['Agent of the Grave', 'Spiritualist 7 (animate dead)', 'One caster level, and five phantom levels'],
        ['Esoteric Knight', 'Spiritualist 7 (BAB +5)', 'Half the caster levels taken in it'],
        ['Loremaster', 'Spiritualist 7 (7 ranks)', 'Phantom growth while in it'],
        ['Ritualist', 'Spiritualist 8 (8 ranks)', 'Phantom growth while in it'],
    ], [0.24, 0.28, 0.48], title='Prestige entry timing')
    c.table(['Plan', 'Spells at 20th', 'Phantom and class features at 20th'], [
        ['Spiritualist 20', 'As a 20th-level spiritualist', 'Full, with the capstone'],
        ['Spiritualist 15 / Agent of the Grave 5', 'As a 19th-level spiritualist', 'As a 15th-level spiritualist (no dual bond at 17th)'],
        ['Spiritualist 5 / Evangelist 10 / Spiritualist 5', 'As a 19th-level spiritualist', 'As a 19th-level spiritualist, no capstone'],
        ['Spiritualist 10 / Ritualist 10', 'As a 20th-level spiritualist', 'As a 10th-level spiritualist'],
        ['Spiritualist 18 / Fighter 2 with Phantom Ally', 'As an 18th-level spiritualist', 'Phantom as a 20th-level spiritualist\'s; your features as 18th'],
    ], [0.38, 0.27, 0.35], title='What a plan costs by 20th level')
    c.p('Requirements above are from each prestige class\'s rules text in the reference files. Deity rules (Evangelist) and organizations (Agent of '
        'the Grave, Ritualist) depend on entries this tome does not cover.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level, for two bodies that share one set of slots', key='gear')
    c.bottom('You and the phantom share magic item slots: one amulet between you, two rings in total, and your items win a conflict. Give the '
             'phantom the [[Amulet of Mighty Fists]] (it boosts both slams) and keep the [[Headband of Inspired Wisdom]], [[Cloak of Resistance]] and '
             'a [[Runestone of Power]] yourself. Buy wands of [[Cure Light Wounds]] early: the phantom never heals on its own.')
    c.callout('note', 'Shared slots, in practice',
              'The link rule: if you wear a magic ring, the phantom can wear only one; items it wears go dormant if they clash with yours. It needs '
              'the right body parts, can\'t wear armor (official FAQ), and drops what it carries when it returns to your mind. So put the phantom\'s '
              'items in slots you leave empty: an amulet, a belt if your Wisdom headband is all you need, a second ring.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A chain shirt (light armor), a scythe or light crossbow, a wand of [[Cure Light Wounds]], [[Remove Fear]] scrolls.'],
        ['4 to 6', '[[Headband of Inspired Wisdom]] +2, [[Cloak of Resistance]] +1, a mithral chain shirt, an [[Amulet of Mighty Fists]] +1 for the phantom.'],
        ['7 to 9', '[[Ring of Protection]] +1 (yours), a 1st-level [[Runestone of Power]], a lesser [[Rod of Metamagic, Extend|extend rod]].'],
        ['10 to 12', 'Headband +4, [[Belt of Physical Might]] for whichever of you needs it more, amulet +2, wands of [[Cure Moderate Wounds]].'],
        ['13 and up', 'Headband +6, amulet +3 and up, [[Ring of Freedom of Movement]], higher runestones.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Headband of Inspired Wisdom | DCs and bonus spells. |
5 | Amulet of Mighty Fists | +1 to +5 enhancement (or special abilities) on the phantom\'s slams; the official FAQ lowered its price to 4,000 gp for +1. The best phantom item. |
4 | Cloak of Resistance | Your saves; Reflex is your poor one. |
4 | Runestone of Power | Once a day, cast a spell of its level without a slot. Made for spontaneous casters. |
4 | Ring of Protection | Deflection AC for you or the phantom (it already adds Cha to AC when incorporeal). |
4 | Belt of Physical Might | Dex and Con, for you or for a Dex phantom. |
3 | Shawl of the Lingering Phantom | 3,200 gp head slot: Skill Focus in the focus skills while the phantom is out, +4 on them while it is in your mind. Competes with nothing until you want a head-slot item. |
3 | Rod of Metamagic, Extend | Long buffs: greater magic fang and heroism all day. |
3 | Handy Haversack | Wands and scrolls as a move action. |
3 | Ring of Freedom of Movement | Grapples and paralysis don\'t stop you. |
3 | Mithral Shirt | Light armor with no check penalty until the +6 bonded manifestation armor at 13th. |
2 | Candle of Spirit Protection | Keeps phantoms, haunts, incorporeal creatures and ethereal creatures out of a 10-ft. radius. Useful against enemy spirits; your own phantom is shut out too. |
1 | Pearl of Power | Recalls a prepared spell, so it does nothing for a spiritualist. Buy a runestone of power. |
''', title='Magic items', sort=True)
