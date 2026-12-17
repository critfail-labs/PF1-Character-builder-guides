"""Skald tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in builder-ref (bq.py class NAME, core.json
req and adv). Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the skald class, and what it costs', key='multiclass')
    c.bottom('Stay skald to 20th unless a prestige class gives you something big: raging song rounds, the inspired rage bonuses, rage powers, '
             'DR and spells all follow skald level, and master skald is one of the best capstones in the game for a martial party. The '
             '[[Dragon Disciple]] is the one strong exception for a Strength skald who doesn\'t mind a slower song.')
    c.rated('multiclass', '''
2 | Barbarian 1 or 2 | Rage, fast movement and (at 2nd) a rage power for you only. Your own rage replaces your inspired rage on you (official FAQ); your skald powers work in it. Costs a skald level of everything. | ref=no
2 | Fighter 1 | A combat feat and heavy armor proficiency. Heavy armor gives spell failure to somatic skald spells. | ref=no
2 | Paladin 2 | Divine grace adds Cha to all saves. Lawful good only. | ref=no
1 | Any longer dip | Every level away from skald delays your next spell level, inspired rage step and rage power. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Dragon Disciple | d12, +2 Str at 2nd and 4th, +2 Con at 6th, natural armor, a bite, a breath weapon, blindsense, dragon form and wings. Arcane casting advances at 7 of 10 levels. Needs 1st-level arcane spells cast without preparation (a skald qualifies), Knowledge (arcana) 5 ranks and Draconic: skald 5, so entry at 6th. Song, rage powers and DR stop growing while you take it. |
3 | Eldritch Knight | d10, full BAB, bonus combat feats at 1st, 5th and 9th, arcane casting at 9 of 10 levels. Needs martial weapons (a skald has them) and 3rd-level arcane spells: skald 7, so entry at 8th. You give up nine levels of song, rage powers and DR. |
3 | Argent Dramaturge | d6, +1 level of spellcasting at every level and argent performances (breath of life at 5th). Needs Skill Focus (Perform), Perform (sing) 6 ranks, Spellcraft 6 ranks, Knowledge (arcana) and (history) 2 ranks each, and a 2nd-level sonic or language-dependent spell: entry at 7th. Read its own guide: the song stops growing. |
2 | Battle Herald | Needs challenge and inspire courage class features, which a skald doesn\'t have. Not reachable without a cavalier and bard dip. |
2 | MathFinder Chronicler | Needs Perform (oratory) 5 ranks, Linguistics 3 and Profession (scribe) 5, and a paid piece of writing. Its performance is a bardic performance; read its own guide before you trade skald levels for it. |
2 | Arcane Archer | Needs BAB +6 (skald 8), Point-Blank Shot, Precise Shot and Weapon Focus (a bow). For an archer skald who wants imbue arrow. |
2 | Loremaster | Needs seven divination spells and three metamagic or item creation feats. The bard list has few divinations. |
1 | Rage Prophet | Needs an oracle\'s curse, divine 1st-level spells, BAB +5 and the moment of clarity rage power (Ask Your GM #{ask["eligible"]}). A three-class build. |
''', title='Prestige classes')
    c.p('A prestige class that adds "+1 level of existing arcane spellcasting class" advances skald spells per day, spells known and caster level '
        'only, not raging song, inspired rage, rage powers or DR. Each prestige class also has its own short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A [[Headband of Alluring Charisma]] and a [[Belt of Giant Strength]] (or a [[Belt of Physical Might]] for Str and Con), a '
             '[[Cloak of Resistance]], and [[Mithral]] medium armor. Your weapon gets enhancement first and [[Furious]] if you have the money. '
             'A [[Runestone of Power]] gives back a spent [[Haste]].')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A greatsword or longsword and heavy shield, a [[Breastplate]] or scale mail, a masterwork instrument, a wand of [[Cure Light Wounds]].'],
        ['4 to 6', '+1 weapon, [[Cloak of Resistance]] +1, [[Headband of Alluring Charisma]] +2, a [[Mithral]] breastplate when you can.'],
        ['7 to 9', '[[Belt of Giant Strength]] +2 or [[Belt of Physical Might]] +2, +1 armor, a [[Handy Haversack]], a [[Runestone of Power]] (3rd).'],
        ['10 to 12', '+2 weapon or +1 [[Furious]], [[Ring of Protection]] +2, [[Amulet of Natural Armor]] +2, headband +4.'],
        ['13 and up', 'Belt and headband +6, cloak +4 or +5, a lesser [[Rod of Metamagic, Quicken]] for [[Haste]], [[Ring of Freedom of Movement]].'],
    ], [0.15, 0.85], small=False)
    c.rated('item', f'''
5 | Headband of Alluring Charisma | +2 to +6 Cha: DCs, bonus spells, song rounds and the spirit totem slam. |
5 | Cloak of Resistance | +1 to +5 on all saves. |
4 | Belt of Physical Might | +2 to two physical scores: Str and Con. |
4 | Belt of Giant Strength | +2 to +6 Str for a front-liner. |
4 | Mithral | Medium armor counts as light for class features and is lighter, with more Dex and less check penalty. Skald spells have no failure in medium armor anyway. |
4 | Runestone of Power | The spontaneous caster\'s pearl of power: a spent slot back once a day. |
4 | Ring of Protection | Deflection AC, also against touch attacks. |
3 | Furious | A weapon ability: enhancement +2 better while the wielder rages or is under a rage spell. Whether inspired rage counts is a table call. | ask={ask["furious"]}
3 | Amulet of Natural Armor | An enhancement bonus to natural armor, so it adds to beast totem\'s natural armor bonus. |
3 | Rod of Metamagic, Quicken | The lesser rod quickens spells up to 3rd: [[Haste]] and a second spell in round 1. |
3 | Rod of Metamagic, Extend | Longer [[Heroism]] and [[Good Hope]]. |
3 | Handy Haversack | Draw any item as a move action. |
3 | Ring of Freedom of Movement | Grapples and paralysis don\'t stop you. |
3 | Breastplate | The best medium armor in mithral. |
2 | Harmonizing | Armor ability: +5 competence on Perform with your performances. Read the full text for its drawbacks. |
''', sort=True)
    c.h('Wands and scrolls')
    c.p('Wands and scrolls of bard spells need no Use Magic Device check. Scribe Scroll is free at 1st: scroll the narrow spells you don\'t want '
        'to learn. Spell kenning (from 5th) casts a cleric or wizard spell from your own slot; scrolls of those spells need Use Magic Device.', 'small')
    c.table(['Item', 'Spell', 'Why'], [
        ['Wand', '[[Cure Light Wounds]]', 'Healing between fights.'],
        ['Scroll', '[[Heroism]], [[Good Hope]]', 'Buffs before a known fight, saving slots.'],
        ['Scroll', '[[Remove Curse]], [[Dispel Magic]], [[Tongues]]', 'Fixes and narrow answers.'],
    ], [0.12, 0.42, 0.46], small=False)
