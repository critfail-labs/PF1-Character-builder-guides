"""Rogue tome: multiclassing and prestige classes, gear and magic items."""
from .gear_data import WEAPONS, ARMOR, MAGIC, CONSUMABLES


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the rogue class, and what it costs', key='multiclass')
    c.bottom('A single-classed Unchained rogue is strong: sneak attack, talents, edge and debilitating injury all follow rogue level. The arcane '
             'trickster is the one road that pays: rogue 1 (or 3), wizard 3, then the prestige class, with invisibility turning every attack and '
             'ray into a sneak attack. Shadowdancer and Assassin trade sneak dice for their own tricks.')
    c.rated('multiclass', f'''
3 | Fighter 1 or 2 | A combat feat per level, armor and martial weapons. Costs a sneak die and skill ranks. | ref=no
3 | Ranger 1 or 2 | A combat style feat, favored enemy and better Fortitude and Will. | ref=no
2 | Wizard or sorcerer 3 | Only on the way to arcane trickster: 2nd-level spells and mage hand are its entry requirements. | ref=no
1 | Any class past 2nd level | Every level away from rogue costs sneak dice, talents and, for the Unchained rogue, edge and debilitating injury. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
5 | Arcane Trickster | d6, +1 caster level at every level, sneak attack +1d6 at 2nd, 4th, 6th, 8th and 10th, impromptu sneak attack, tricky spells (still and silent), invisible thief (greater invisibility as a free action) and surprise spells (sneak dice on damaging spells against flat-footed foes). Needs sneak attack +2d6, mage hand and a 2nd-level arcane spell, Disable Device, Escape Artist and Knowledge (arcana) 4 ranks, not lawful. [[Accomplished Sneak Attacker]] gets rogue 1 / wizard 3 in at 5th (Ask Your GM #{ask["accomplished"]}). |
3 | Shadowdancer | d8. Hide in plain sight at 1st, evasion, darkvision and uncanny dodge, a shadow companion, shadow jump (teleport between shadows), rogue talents at 3rd, 6th and 9th. No sneak attack progression. Needs [[Combat Reflexes]], [[Dodge]], [[Mobility]], Stealth 5 and Perform (dance) 2 ranks. |
3 | Assassin | d8, sneak attack +1d6 at odd levels (keeps pace), death attack after 3 rounds of study, poison use, hide in plain sight at 8th. Evil only, Disguise 2 and Stealth 5 ranks, and a killing to join. |
3 | Master Spy | d8, sneak attack +1d6 at 1st, 4th, 7th and 10th, disguise and mind-reading defenses, death attack at 8th. Needs [[Deceitful]], [[Iron Will]], Bluff and Disguise 7 ranks, Perception and Sense Motive 5. |
3 | Sleepless Detective | d8, sneak attack +1d6 at 1st, 4th, 7th and 10th, plus investigation powers. Needs [[Alertness]], Craft (alchemy), Perception and Sense Motive 5 ranks, Knowledge (local) 2. |
2 | Duelist | d10, full BAB, Int to AC in light or no armor (canny defense), precise strike, parry and riposte. No sneak attack progression. Needs BAB +6, [[Dodge]], [[Mobility]], [[Weapon Finesse]], Acrobatics and Perform 2 ranks. |
2 | Hidden Poisoners Guild Poisoner | d8, poison mastery, sneak attack only at 5th and 10th. Needs poison use, four skills at 5 ranks and a donation of poisons. |
2 | Hidden Mantis Order Assassin | Lawful evil. Sneak attack +1d6 at 1st and every 3 levels, its own spells, sabre fighting with the sawtooth sabre, and mantis powers. Needs Exotic Weapon Proficiency and Weapon Focus (sawtooth sabre), [[Two-Weapon Fighting]], [[Alertness]], Intimidate, Perception and Stealth 5 ranks. |
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. Each prestige class '
        'also gets its own short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A [[Mithral chain shirt]] and two light blades (or a rapier) carry you most of the game. Put gold into a [[Belt of Incredible '
             'Dexterity]], a [[Cloak of Resistance]] for your weak saves, and a wand of [[Wand of invisibility|invisibility]] for sneak attacks '
             'on demand. [[Use Magic Device]] makes every wand yours.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Studded leather or a chain shirt, two short swords (or a rapier), thieves\' tools, a wand of [[Cure Light Wounds]] for the party.'],
        ['4 to 6', '[[Mithral chain shirt]], [[Cloak of Resistance]] +1, [[Belt of Incredible Dexterity]] +2, a wand of [[Invisibility]].'],
        ['7 to 9', '+1 weapons, [[Ring of Protection]] +1, [[Amulet of Natural Armor]] +1, [[Headband of Vast Intelligence]] +2.'],
        ['10 to 12', '+4 Dex belt, [[Boots of Speed]], +2 cloak, ring and amulet.'],
        ['13 and up', '+6 belt, weapon abilities like keen or holy, a [[Ring of Freedom of Movement]].'],
    ], [0.15, 0.85], small=False)
    c.rated('item', WEAPONS, title='Weapons')
    c.p('Finesse training (Unchained) picks one weapon type at 3rd: choose the weapon you will use for the whole game. Ranged sneak attacks work '
        'only within 30 ft.', 'small')
    c.rated('item', ARMOR, title='Armor')
    c.p('Evasion needs light or no armor. Mithral armor counts as one category lighter for class features (official FAQ).', 'small')
    c.rated('item', MAGIC, title='Magic items')
    c.rated('item', CONSUMABLES, title='Wands and consumables')
