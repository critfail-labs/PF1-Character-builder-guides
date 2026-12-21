"""Ninja tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows).

The ninja class record and the ninja tricks carry no official FAQ in the reference files. Every summary below comes from the FAQ text
attached to the feat or talent named (text/feats.json, text/class-options.json).
"""
from classes.common.gambit_rows import weapon_talents

FAQS = [
    ('Offensive defense: a leaning ruling', 'Official leans toward this: the dodge bonus applies only against the creature you sneak attacked, '
     'and it doesn\'t stack with itself. Not a final ruling.', ['Offensive Defense']),
    ('Slashing Grace: one weapon, one hand', 'Bucklers are fine, most shields are not. Two-weapon fighting, flurries and spell combat don\'t '
     'work with it, nor thrown attacks with the weapon.', ['Slashing Grace']),
    ('Greater Feint helps the whole party', 'A greater-feinted foe loses its Dex bonus against all melee attacks by anyone until the start of '
     'your next turn.', ['Greater Feint']),
    ('Gang Up is melee only', 'It lets you count as flanking when two allies threaten the foe; ranged attacks don\'t benefit.', ['Gang Up']),
    ('Weapon Finesse and combat maneuvers', 'Dex replaces Str on CMB only for disarm, sunder and trip with a finesse weapon.', ['Weapon Finesse']),
    ('Manyshot locks in a full attack', 'Once you fire two arrows you can\'t cancel the full attack to move.', ['Manyshot']),
    ('Vital Strike needs an attack action', 'Not with Spring Attack or a charge.', ['Vital Strike']),
]

TRAPS = [
    ['Ki comes from Wisdom', 'A ninja\'s ki pool is 1/2 ninja level + Charisma modifier. (The rogue\'s ki pool talent uses Wisdom.)'],
    ['Sneak attack works through concealment', 'Not for a ninja: any concealment stops it. [[Shadow Strike]] allows it through concealment short '
     'of total; [[Sniper\'s Eye]] does the same for ranged attacks.'],
    ['Vanishing trick lasts all fight', 'It works as invisibility: it ends when you attack. [[Invisible Blade]] (a master trick, 10th) makes it '
     'greater invisibility.'],
    ['The ki extra attack works on any attack', 'Only in a full attack, and it uses your swift action, like vanishing trick and flurry of stars.'],
    ['Power Attack or Weapon Focus at 1st', 'A ninja has BAB +0 at 1st. They need BAB +1: 3rd as a feat, or 2nd through [[Combat Trick]] or '
     '[[Weapon Training]].'],
    ['A ninja has evasion like a rogue', 'Evasion is a master trick (10th at the earliest); improved evasion needs it first.'],
    ['Any rogue talent with the rogue talent trick', 'Not one that shares a ninja trick\'s name (bleeding attack, combat trick, fast stealth, feat, '
     'slow reactions, weapon training), and advanced talents only through the advanced talent master trick.'],
    ['Flanking works with shuriken', 'Flanking is for melee attacks. A thrower gets sneak attack from invisibility, flat-footed or blinded foes.'],
    ['Smoke bombs set up sneak attacks', 'The smoke gives concealment, and a ninja can\'t sneak attack a creature with concealment.'],
    ['Vanishing trick beats uncanny dodge', 'Uncanny dodge keeps a creature\'s Dex bonus against invisible attackers. Flank it instead.'],
    ['A critical hit multiplies sneak attack', 'Precision damage is not multiplied on a critical hit.'],
]

GAMBIT = [
    ['Firearms are simple weapons (R0002)', 'A ninja is proficient with simple weapons, so a pistol is a ranged sneak attack option within 30 ft. '
     'against a flat-footed foe, or any foe while you are invisible. Agree with the GM how ninja tricks that name thrown weapons treat a firearm.'],
    ['The best ninja favored class bonus (R0002)', 'No race in the reference files lists a ninja bonus, so the rule changes nothing unless the GM '
     'lets you use a race\'s rogue entry. ASK YOUR GM.'],
    ['Unchained is used (R0004, adopted)', 'The ninja has no Unchained version. Whether the rogue talent trick reads the Unchained rogue\'s '
     'rewritten talents is not stated: ASK YOUR GM.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Spontaneous progression and extra spells (R0002, R0005)', 'The ninja casts no spells, so these don\'t apply.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a '
     'special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. Both compete with vanishing trick and the '
     'ki attack for your swift action.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells (R0031 to R0037)', 'A ninja casts no spells, so the world spells don\'t apply. ASK YOUR GM.'],
    weapon_talents('A ninja has 3/4 BAB, so weapon talents grow more slowly than for a fighter. The Light blades group suits a short sword or '
                   'wakizashi ninja.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no ninja errata: its Appendix III covers only Core '
              'Rulebook classes. What changes is the feat tree under the ninja\'s weapons: Weapon Finesse, Improved Unarmed Strike, Power Attack, '
              'Deadly Aim, Combat Expertise and Improved Feint are removed, and the two-weapon and archery chains are rebuilt. Class features, '
              'ki, most tricks, archetypes and gear don\'t depend on it.')

EITR_ROWS = [
    ['Weapon Finesse', 'Removed; finesse weapons use Dex to hit with no feat.', 'Every Dex ninja saves a feat; the finesse rogue talent does '
     'nothing. Slashing Grace still names it: agree that it is met (Ask Your GM).', 'App. I; App. IV'],
    ['Two-Weapon Fighting chain', 'Two-Weapon Fighting needs only Dex 15; Greater Two-Weapon Fighting gives both extra off-hand attacks at BAB '
     '+6 and +11; Improved Two-Weapon Fighting is removed.', 'Two-weapon ninjas save a feat.', 'App. I; Table 2-2'],
    ['Improved Unarmed Strike', 'Removed; Unarmed Combatant replaces it in the swap table.', 'Unarmed combat training, deflect arrows, snatch '
     'arrows and unarmed combat mastery name it: read it as Unarmed Combatant (Ask Your GM).', 'App. I; App. III'],
    ['Power Attack and Deadly Aim', 'Removed; Risky Strike is a free option at BAB +1.', 'The katana and shuriken paths gain a feat.', 'App. I'],
    ['Combat Expertise and Improved Feint', 'Removed; Deft Maneuvers (Dex 13) feints as a move action.', 'The feint path reaches Greater Feint '
     'with two feats instead of three.', 'App. I'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Shadowdancer entry costs a feat less.', 'App. I'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot comes first; Point-Blank Shot and Rapid Shot need it.', 'The shuriken path takes the same '
     'feats in another order.', 'Table 1-1'],
    ['Weapon Focus, Improved Critical', 'Each applies to a fighter weapon group.', 'The weapon training trick covers both light blades.',
     'Table 1-1'],
    ['Extra Ki, Iron Will', 'Kept unchanged.', 'No change for the ninja\'s own feats.', 'Table 1-1'],
]
