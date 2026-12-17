"""Sorcerer tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and spell progression were read from each class's table and text in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the sorcerer class, and what it costs', key='multiclass')
    c.bottom('Stay a sorcerer unless a prestige class keeps your casting. The [[Dragon Disciple]] is the sorcerer\'s own prestige class: it stacks with '
             'your bloodline powers and adds Strength, natural armor and a bite for a melee build, at the cost of three caster levels. The '
             '[[Evangelist]], [[Loremaster]], [[Arcane Trickster]] and [[Mystic Theurge]] keep full casting once you are in.')
    c.callout('faq', 'What a prestige class does not give you',
              'Prestige classes that add "+1 level of existing class" give spells per day, spells known and caster level only. They do not advance '
              'bloodline powers, bloodline spells or bloodline feats, unless the class says so (the Dragon Disciple and the Evangelist do).')
    c.rated('multiclass', '''
3 | Rogue 3 (or Unchained Rogue 3) | Sneak attack +2d6, the Arcane Trickster's entry. Three levels without casting. | ref=no
3 | Oracle 3 or Cleric 3 | 2nd-level divine spells for the Mystic Theurge. With the [[Empyreal]] mutation, a cleric shares your Wisdom. | ref=no
2 | Fighter 1 | Martial weapons, armor and a combat feat: the Eldritch Knight's entry for a race without martial weapons. | ref=no
2 | Paladin 2 | Cha to all saves (divine grace) and smite evil. Lawful good only; two caster levels lost for the rest of the game. | ref=no
1 | Any other dip | Your spell levels and bloodline powers both follow sorcerer level, so every level elsewhere costs twice. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Dragon Disciple | d12, 3/4 BAB, good Fort and Will. Its levels stack with sorcerer for bloodline powers. +1 natural armor at 1st, 4th and 7th, +4 Str (2nd and 4th), +2 Con (6th) and +2 Int (8th), a bite with your claws at 2nd, bloodline feats at 2nd, 5th and 8th, breath weapon, blindsense, form of the dragon at 7th and wings at 9th. Casting at 7 of 10 levels. Draconic bloodline, Knowledge (arcana) 5 ranks, Draconic language, spontaneous arcane casting. The melee sorcerer's home. |
4 | Evangelist | From its 2nd level, each level counts as a sorcerer level for every sorcerer class feature (spells, bloodline); you use its own d8, 3/4 BAB and saves. Protective grace and boons. Deific Obedience and 3rd-level spells. Costs one sorcerer level overall. | ask={ask["obedience"]}
3 | Arcane Trickster | Casting at every level, sneak attack to +5d6, ranged legerdemain, still and silent spells for free (tricky spells), and sneak attack on spells against flat-footed foes at 10th. Nonlawful, Disable Device, Escape Artist and Knowledge (arcana) 4 ranks, mage hand, 2nd-level spells and sneak attack +2d6. |
3 | Eldritch Knight | d10, full BAB, casting at 9 of 10 levels and bonus combat feats at 1st and 5th. Martial weapon proficiency and 3rd-level arcane spells. The weapon gish. |
3 | Mystic Theurge | +1 arcane and +1 divine caster level at every level. 2nd-level divine and arcane spells, Knowledge (arcana) and (religion) 3 ranks. Two lists, each two to three levels behind. |
2 | Loremaster | Casting at every level, secrets and lore. Needs seven divination spells known (one of 3rd level or higher), which a sorcerer can rarely afford, and three metamagic or item creation feats. |
2 | MathFinder Savant | Casting at 9 of 10 levels and scroll, wand and identification tricks. Magical Aptitude, an item creation feat, and 5 ranks in Knowledge (arcana), Spellcraft and Use Magic Device. |
2 | Hidden Order Knight Signifer | Casting at every level, an aura of law and armor tricks. Lawful, medium armor proficiency, Arcane Armor Training, and you must slay a devil. Built for a gish with armor feats. |
1 | Arcane Archer | For an archer with BAB +6, not a sorcerer. |
1 | Hidden Jungle Academy Arcanist | Needs the ability to prepare 3rd-level arcane spells; a sorcerer can't qualify. |
''', title='Prestige classes')
    c.p('Requirements above are from each prestige class\'s rules text in the reference files.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('Buy a [[Headband of Alluring Charisma]] first: more spells, higher DCs and more bloodline power uses. Then a [[Cloak of Resistance]], a '
             '[[Belt of Physical Might]] for Dex and Con, and a [[Runestone of Power]], an item made for spontaneous casters. Wands and scrolls of the spells '
             'you don\'t know cover your gaps, and Charisma makes you good at Use Magic Device.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A spell component pouch, a light crossbow or spear, a wand of [[Mage Armor]], scrolls of situational spells.'],
        ['4 to 6', '[[Headband of Alluring Charisma]] +2, [[Cloak of Resistance]] +1, a 1st-level [[Runestone of Power]].'],
        ['7 to 9', '[[Belt of Physical Might]] (Dex and Con) +2, [[Ring of Protection]] +1, a lesser [[Rod of Metamagic, Extend|extend rod]].'],
        ['10 to 12', '+4 headband, [[Amulet of Natural Armor]], runestones of your best levels, a lesser [[Rod of Metamagic, Quicken|quicken rod]].'],
        ['13 and up', '+6 headband, [[Ring of Freedom of Movement]], higher runestones and rods, a [[Tome of Leadership and Influence]].'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Headband of Alluring Charisma | More spells, higher DCs and more bloodline power uses. |
4 | Runestone of Power | Once a day, cast a spell of its level without using a slot. Only for spontaneous casters: the sorcerer's answer to the wizard's pearl of power. |
4 | Cloak of Resistance | Saves; Fortitude needs the help. |
4 | Belt of Physical Might | Dex and Con together: AC, initiative, hit points, Fortitude. |
4 | Ring of Protection | Deflection AC, also against touch attacks. |
4 | Rod of Metamagic, Extend | Three extended spells a day without a higher slot (lesser rod for spells up to 3rd). |
3 | Rod of Metamagic, Quicken | Quicken without the feat. Expensive. |
3 | Bracers of Armor | Armor AC with no spell failure, if you skip mage armor. |
3 | Amulet of Natural Armor | AC. |
3 | Handy Haversack | Wands and scrolls as a move action. |
3 | Tome of Leadership and Influence | Inherent Charisma for the late game. |
3 | Ring of Freedom of Movement | Grapples and paralysis do not stop you. |
3 | Boots of Speed | Haste for 10 rounds a day without a spell known. |
1 | Pearl of Power | Recalls a prepared spell, so it does nothing for a sorcerer. Buy a runestone of power instead. |
''', title='Magic items')
    c.rated('item', '''
4 | Amulet of Mighty Fists | Enhancement bonus on claws and bites: the Dragon Disciple's and claw fighter's weapon. |
3 | Belt of Giant Strength | Str for a claw fighter. |
''', title='For specific Build Paths')
