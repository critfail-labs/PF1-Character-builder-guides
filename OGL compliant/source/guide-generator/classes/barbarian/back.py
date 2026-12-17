"""Barbarian tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows).

Every FAQ summary comes from the FAQ text attached to the entry in the reference files (text/classes.json, text/class-options.json,
text/archetypes.json, text/equipment.json, text/feats.json, text/races.json, text/magic-items.json). Trap rows quote the rules text they name.
"""
from classes.common.gambit_rows import weapon_talents

FAQS = [
    ('Rages don\'t stack', 'If you are raging and another rage affects you (a skald\'s raging song, a bloodrage, the rage spell), you choose which '
     'one to keep, as with polymorph effects. You can\'t stack the bonuses. The skald\'s master skald ability is the one exception.', ['Rage']),
    ('One totem only', 'A barbarian cannot select rage powers from more than one group of totem rage powers. A line in Ultimate Combat that '
     'said otherwise for the totem warrior was an error.', ['Totem Warrior']),
    ('Increased damage reduction and the invulnerable rager', 'The power adds to the damage reduction class feature only, so it does nothing '
     'for the invulnerable rager\'s invulnerability.', ['Increased Damage Reduction', 'Invulnerable Rager']),
    ('Who the spirits attack', 'With lesser spirit totem, you choose the target each round. The spirits ignore effects that help or hurt their '
     'attacks (bless, bane, bardic performance), always strike from your direction, and don\'t flank.', ['Spirit Totem, Lesser']),
    ('Dragon totem resilience', 'The energy resistance (not the DR) rises by 2 for each dragon totem rage power you have.',
     ['Dragon Totem Resilience']),
    ('Mithral armor and fast movement', 'Mithral armor counts as one category lighter for class features, so a barbarian keeps fast movement in '
     'mithral full plate.', ['Fast movement', 'Mithral']),
    ('Animal fury and other bites', 'A creature can use each natural weapon once a round, so animal fury doesn\'t give a second bite to a '
     'half-orc who already has one.', ['Animal Fury']),
    ('Pounce with a lance', 'If you pounce with a lance, only the first attack gets the charge damage multiplier.', ['Beast Totem, Greater']),
    ('Power Attack with a lance', 'A two-handed weapon used in one hand, such as a lance while mounted, still gets the two-handed Power Attack '
     'bonus. A weapon that an ability lets you treat as one-handed (jotungrip) uses the one-handed bonus.', ['Power Attack', 'Titan Mauler']),
    ('Vital Strike on a charge', 'Vital Strike works only with the attack action, not with a charge or Spring Attack.', ['Vital Strike']),
    ('Mooncursed size', 'A mooncursed turns into a Medium version of her animal even if it is normally Large, with the abilities beast shape I '
     'gives.', ['Mooncursed']),
    ('Rage prophet levels', 'Savage seer does not let rage prophet levels stack with barbarian or oracle levels to qualify for rage powers or '
     'mysteries.', ['Rage Prophet']),
    ('Courageous weapons', 'Courageous helps only on saves against fear; the general morale wording was an error.', ['Courageous']),
]

TRAPS = [
    ['Rage powers work all day', 'Only while you rage, unless the power says otherwise (stances need a move action each rage).'],
    ['Unchained rage raises Str and Con', 'No: it adds +2 to melee attack, melee and thrown damage, and Will, plus temporary hit points. Feats and '
     'items that add to rage\'s Con bonus (Raging Vitality) don\'t work the same way.'],
    ['Temporary hit points come back every rage', 'Unchained rage gives no new temporary hit points if you rage again within 1 minute of the last '
     'rage ending.'],
    ['You can rage in any armor', 'You can, but fast movement stops in heavy armor (unless it is mithral) or with a heavy load.'],
    ['Intimidate is fine while raging', 'Intimidate is one of the few Cha-based skills rage allows, along with Acrobatics, Fly and Ride. Bluff, '
     'Diplomacy, Use Magic Device and Stealth are not.'],
    ['Potions and scrolls while raging', 'You can drink potions while raging. You can\'t read scrolls or use anything that needs concentration '
     '(Unchained calm stance is the exception).'],
    ['A lawful barbarian is fine', 'A barbarian who becomes lawful loses the ability to rage and can\'t gain barbarian levels.'],
    ['Pounce on any charge', 'Greater beast totem needs 10th level and both earlier beast totem powers. You still need a straight charge lane.'],
    ['Stances stack', 'Only one stance can be active at a time; changing is a move action.'],
    ['Claws add attacks to a greatsword', 'Not with a two-handed weapon in a full attack: your hands are busy. The claws matter on a pounce with '
     'no weapon or when you lose your weapon.'],
]

GAMBIT = [
    ['Unchained is used (R0004, adopted)', 'The Unchained barbarian is the default at the Gambit table, so this tome\'s Unchained ratings and Build '
     'Paths apply as written. Core-only rage powers and archetypes written for Core rage still need a GM ruling. Combat Stamina and its tricks '
     'are available too.'],
    ['The best barbarian favored class bonus (R0002)', 'With any race\'s bonus allowed, the half-orc, orc, dwarf or strix +1 round of rage, the '
     'human or tengu +1/3 superstition bonus and the gathlain +1/4 DR are the strongest (see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Firearms are simple weapons (R0002)', 'A barbarian is proficient with them anyway: a cheap pistol or musket is a ranged backup for flying '
     'foes. Rage adds nothing to firearm damage.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a '
     'special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. A potion of cure light wounds is a good '
     'default; you can drink it while raging.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['Spontaneous progression and extra spells (R0002, R0005)', 'The barbarian casts no spells, so these don\'t apply.'],
    ['World spells (R0034)', 'Exchange Heart (1st, all classes) matters only if a caster in the party has it. HOUSE RULE: read the full text in '
     'the Gambit rules.'],
    weapon_talents('A barbarian has full BAB, so weapon talents grow as fast as a fighter\'s. The Axes and Heavy blades talents suit a two-hander.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no barbarian errata in Appendix III: it suggests the '
              'Unchained barbarian instead, which this tome already uses. Its feat changes still matter: Power Attack is removed (Risky Strike is a '
              'free option), the maneuver feats merge, and Weapon Focus and Improved Critical cover a whole weapon group. Class features, rage '
              'powers and most archetypes do not depend on it.')

EITR_ROWS = [
    ['Barbarian class errata', 'None. Appendix III covers every Core class except the barbarian, monk and rogue, and suggests their Unchained '
     'versions.', 'Use the Unchained barbarian, as this tome does by default.', 'App. III'],
    ['Power Attack', 'Removed; Risky Strike (–1 attack and maneuvers for +2 damage, +50% two-handed, rising with BAB) is free at BAB +1.', 'Every '
     'path gains a feat at 1st. Furious Focus, Raging Brutality, Raging Throw, Cornugon Smash, Hurtful and Pushing Assault still name Power '
     'Attack: agree they work with Risky Strike. ASK YOUR GM.', 'App. I, App. II'],
    ['Maneuver feats', 'Improved Bull Rush, Overrun and Sunder become Powerful Maneuvers; Improved Trip, Disarm and Feint become Deft Maneuvers; '
     'Improved Unarmed Strike and Improved Grapple become Unarmed Combatant.', 'A maneuver barbarian saves feats. Knockback, knockdown stance and '
     'strength stance work as before.', 'Table 2-1'],
    ['Combat Expertise', 'Removed; Defensive Stance is a free option.', 'Improved Trip no longer needs Int 13 and a feat tax.', 'App. I, App. II'],
    ['Weapon Focus, Improved Critical', 'Weapon Focus needs BAB +1; both cover a whole weapon group.', 'One feat covers every heavy blade or axe.',
     'Ch. 1 feat table'],
    ['Cleave', 'Needs Str 13 and BAB +1, not Power Attack. Whirling Cleave adds a 5-ft. step.', 'Cleave stays open without Power Attack.',
     'Ch. 1 feat table'],
    ['Vital Strike', 'Savage Charge (a new feat) lets you use it on a charge.', 'A charging barbarian can use Vital Strike.', 'Table 2-1'],
    ['Throw Anything', 'Merged into Catch Off-Guard.', 'The feral gnasher and wildborn bonus feats need a ruling. ASK YOUR GM.', 'Table 2-2'],
    ['Deadly Aim', 'Removed.', 'Exceptional Pull names it; the primal hunter gets Exceptional Pull free anyway.', 'App. I'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Stalwart Defender\'s Dodge requirement is cheaper to meet.', 'Table 2-2'],
]
