"""Bard tome: multiclassing and prestige classes, gear and magic items."""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the bard class, and what it costs', key='multiclass')
    c.bottom('A pure bard is usually best: inspire courage, spells and versatile performance all scale with bard level. The Evangelist is the exception, '
             'because it keeps every bard feature after its 1st level. Dips cost a spell level and an inspire courage step for a long time.')
    c.rated('prestige', f'''
4 | Evangelist | From 2nd level, evangelist levels count as bard levels for every bard class feature (spells and performance included); you keep the evangelist's own HD, BAB and saves. Needs Deific Obedience to a deity. Costs one bard level in total. | ask={ask["obedience"]}
3 | MathFinder Chronicler | Bardic performance from 3rd level at an effective bard level 2 lower, stacking with bard levels; deep pockets, improved aid and epic tales. No spellcasting progression in the reference table. |
3 | Dragon Disciple | Charisma-friendly: natural armor, Str boosts, a bite and breath weapon. A melee bard or dragon-themed build. Read the class table for its spellcasting. |
2 | Arcane Trickster | Needs sneak attack; trades performance progression for sneak attack and tricky spells. Better for a Sandman or Archaeologist build. |
2 | Duelist | Dex melee defence (canny defense, parry). Gives up your class features for the duelist's levels. |
2 | Eldritch Knight | Needs martial proficiency with all martial weapons; a bard gains little over the Arcane Duelist archetype. |
2 | Loremaster | Secrets and lore; most of it repeats bardic knowledge. |
2 | Master Spy | A social infiltrator with sneak attack; loses performance progression. |
1 | Mystic Theurge | Needs divine casting too; slow for a 6-level caster. |
''')
    c.h('One-level and short dips')
    c.rated('multiclass', '''
3 | Paladin 1 or 2 | Divine grace at 2nd adds Cha to all saves. Lawful good only, and you lose a bard level of everything. | ref=no
2 | Sorcerer 1 | A bloodline arcana and power, cantrips. Rarely worth the lost bard level. | ref=no
2 | Fighter 1 | Armor, martial weapons and a combat feat for a melee bard. The Hidden Sun Goddess Dervish already covers most of this. | ref=no
2 | Rogue 1 (or Unchained Rogue 1) | Sneak attack and trapfinding. An Archaeologist already has trapfinding. | ref=no
1 | Any class past 2nd level | Every level away from bard delays your next spell level and inspire courage step. | ref=no
''')


def gear(g):
    c = g.chapter('Gear and Magic Items', 'What to buy or craft, by level', key='gear')
    c.bottom('Headband of alluring charisma first, then a cloak of resistance, then a belt for Dex and Con. A masterwork instrument and a wand of '
             'cure light wounds belong on every bard from 1st level. With Craft Wondrous Item, the wondrous items below cost you half.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 4', 'A masterwork instrument, a [[Chain Shirt]] (mithral when you can), a wand of [[Cure Light Wounds]], a [[Handy Haversack]] once affordable.'],
        ['5 to 8', '[[Headband of Alluring Charisma]] +2, [[Cloak of Resistance]] +2, a lesser [[Rod of Metamagic, Extend]], [[Runestone of Power]] (1st).'],
        ['9 to 12', 'Headband +4, [[Belt of Physical Might]] +2 (Dex, Con), [[Ring of Protection]] +2, [[Amulet of Natural Armor]] +2, a lesser [[Rod of Metamagic, Quicken]].'],
        ['13 to 16', 'Headband +6, belt +4, cloak +4, runestones for your best levels.'],
        ['17 to 20', 'A [[Tome of Leadership and Influence]] and a [[Manual of Bodily Health]], belt +6, cloak +5, a normal quicken rod.'],
    ], [0.12, 0.88], small=False)
    c.rated('item', '''
5 | Headband of Alluring Charisma | Cha: DCs, bonus spells, performance rounds and face skills. 4,000 / 16,000 / 36,000 gp. |
5 | Cloak of Resistance | +1 to +5 on all saves. |
4 | Belt of Physical Might | +2 to two physical scores: Dex and Con for a bard. |
4 | Ring of Protection | Deflection AC, also against touch attacks. |
4 | Runestone of Power | The spontaneous caster's pearl of power: recover a spent slot. |
4 | Rod of Metamagic, Quicken | The lesser rod (35,000 gp) quickens spells up to 3rd level three times a day: [[Haste]] and a second spell in round 1. |
3 | Rod of Metamagic, Extend | Lesser rod: double duration three times a day. |
3 | Amulet of Natural Armor | Natural armor AC. |
3 | Mithral | Light armor costs +1,000 gp: lighter, more Dex, less check penalty. A mithral chain shirt is the bard's armor. |
3 | Chain Shirt | The best light armor for a Dex bard. |
3 | Handy Haversack | Any item as a move action. |
3 | Boots of Striding and Springing | +10 ft. speed and better jumping. |
3 | Tome of Leadership and Influence | Inherent Cha for the late game. |
3 | Manual of Bodily Health | Inherent Con for the late game. |
3 | Rod of Beguiling | +5 competence on Bluff and Sleight of Hand, and more for a face (read the full text). 18,000 gp. |
2 | Harmonizing | Armor special ability: +5 competence on Perform with your performances. Read the full text for its drawbacks. |
2 | Staff of Accompaniment | A bard's staff of performance spells. |
2 | Lyre of Building | Construction out of combat. |
1 | Pipes of the Sewers | Calls rats. |
''', title='For every bard')
    c.rated('item', '''
4 | Scimitar | With Dervish Dance, Dex to attack and damage. A martial weapon: bards are not proficient, but the Hidden Sun Goddess Dervish and Dervish Dancer are. |
3 | Rapier | 1d6, 18–20, finesse. The duelist bard's weapon with Fencing Grace. |
3 | Shortbow | Proficient by default; your own inspire courage boosts your arrows. A composite longbow needs the Arrowsong Minstrel. |
3 | Buckler | +1 AC with no spell failure for bard spells, and your hand stays free enough to hold an instrument or wand. | db=Buckler
''', title='Weapons and armor')
