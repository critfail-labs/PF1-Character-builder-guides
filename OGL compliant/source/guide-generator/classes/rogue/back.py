"""Rogue tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every summary below comes from the FAQ text attached to the entry in the reference files.
FAQS = [
    ('Offensive defense: leaning ruling', 'Official leans toward this: the dodge bonus applies only against the creature you sneak attacked, and it '
     'doesn\'t stack with itself. Not final (Ask Your GM).', ['Offensive Defense']),
    ('Finesse training off-hand and two-handed', 'With an off-hand weapon you add half your Dex bonus to damage; two-handed, 1-1/2 times. If an effect '
     'stops you adding Strength, you add no Dex either.', ['Finesse training']),
    ('Greater Feint helps the whole party', 'A greater-feinted foe loses its Dex bonus against all melee attacks by anyone until the start of your next '
     'turn, so every melee rogue in the party gets sneak attacks.', ['Greater Feint']),
    ('Gang Up is melee only', 'It lets you count as flanking when two allies threaten the foe; ranged attacks don\'t benefit.', ['Gang Up']),
    ('Weapon Finesse and combat maneuvers', 'Dex replaces Str on CMB only for disarm, sunder and trip with a finesse weapon. Agile Maneuvers covers '
     'the rest.', ['Weapon Finesse']),
    ('Manyshot locks in a full attack', 'Once you fire two arrows, you can\'t cancel the full attack to move. Precision damage such as sneak attack '
     'applies once.', ['Manyshot']),
]

TRAPS = [
    ['Sneak attack works on anything flat-footed', 'Uncanny dodge stops it, and creatures immune to precision damage take none. Total concealment '
     'stops it (and, for the Core rogue, any concealment).'],
    ['Ranged sneak attack works at any range', 'Only within 30 ft. The Sniper archetype and Deadly Range extend it.'],
    ['Each debilitating injury stacks', 'One penalty at a time; a new one ends the old one. More sneak attacks extend it by a round. Any healing '
     'ends it. [[Double Debilitation]] allows two.'],
    ['Invisibility lasts the whole fight', 'Invisibility and vanish end when you attack. Only greater invisibility (or invisible blade) lasts.'],
    ['Finesse training works with any weapon', 'Only the weapon type you choose (one at 3rd, another at 11th and 19th), and only weapons that can be '
     'used with Weapon Finesse.'],
    ['Opportunist plus Combat Reflexes means many attacks', 'Opportunist can be used only once a round, Core or Unchained.'],
    ['A critical hit multiplies sneak attack', 'Precision damage is not multiplied on a critical hit.'],
    ['Evasion works in any armor', 'Only light or no armor; a mithral breastplate counts as light for this (official FAQ).'],
    ['Grappling a foe gives sneak attacks', 'Grappled doesn\'t deny Dex; pinned does.'],
    ['Accomplished Sneak Attacker always adds a die', 'Not past half your character level; a single-classed rogue already has that many.'],
]

GAMBIT = [
    ['Unchained is used (R0004, adopted)', 'The Unchained rogue is the default at the Gambit table, so this tome\'s Unchained ratings apply. '
     'Combat Stamina and its combat tricks are available too.'],
    weapon_talents(),
]

EITR_INTRO = ('EitR doesn\'t rewrite the rogue, but it removes or merges several feats rogues build around: Weapon Finesse, Combat Expertise, '
              'Improved Feint and Improved Two-Weapon Fighting. Most Dex and feint rogues save feats.')

EITR_ROWS = [
    ['Weapon Finesse', 'Removed; finesse and agile weapons use Dex to hit by default.', 'The Core rogue saves a feat; the Finesse Rogue talent does '
     'nothing. The Unchained rogue gets Deft Maneuvers in its place.', 'App. IV'],
    ['Combat Expertise, Improved Feint', 'Removed; Deft Maneuvers (Dex 13) covers feinting, disarm and trip, and Defensive Stance is a free option.',
     'A feint duelist reaches Greater Feint with two feats instead of three.', 'App. I'],
    ['Improved and Greater Two-Weapon Fighting', 'Greater Two-Weapon Fighting gives both extra off-hand attacks, at BAB +6 and +11.', 'Two-weapon '
     'rogues save a feat and need only Dex 15.', 'Table 2-2'],
    ['Power Attack, Deadly Aim', 'Removed; Risky Strike is a free option at BAB +1, half on the off hand.', 'A Dex rogue gets a damage trade for '
     'free; Piranha Strike loses its point.', 'App. I'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Spring Attack and Shadowdancer entry cost a feat less.', 'App. I'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot comes first; Point-Blank Shot and Rapid Shot need it.', 'A sniper takes the same feats in '
     'another order.', 'Table 1-1'],
    ['Weapon Focus, Improved Critical', 'Each applies to a fighter weapon group.', 'One Weapon Focus covers both light blades and a backup dagger.',
     'App. I'],
    ['Improved Trip, Steal and the other maneuver feats', 'Folded into Deft Maneuvers.', 'Talents that grant them (Unbalancing Trick, Combat Swipe, '
     'Sneaky Maneuver) need a ruling (Ask Your GM).', 'App. I'],
]
