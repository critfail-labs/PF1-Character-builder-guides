"""Bloodrager tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows).

Every FAQ summary comes from the FAQ text attached to the entry in the reference files (text/classes.json, text/feats.json, text/spells.json,
text/magic-items.json). Trap rows quote the rules text they name.
"""
from classes.common.gambit_rows import weapon_talents

FAQS = [
    ('Rages don\'t stack', 'If you are bloodraging and another rage affects you (a skald\'s raging song, a barbarian\'s rage, the rage spell), you '
     'choose which one to keep, as with polymorph effects. You can\'t stack the bonuses. The skald\'s master skald ability is the one exception.',
     ['Bloodrage', 'Rage']),
    ('Dragon disciple and the draconic bloodrager', 'The dragon disciple\'s blood of dragons raises a draconic bloodrager\'s bloodline powers, not '
     'only a sorcerer\'s.', ['Dragon Disciple', 'Draconic Bloodline']),
    ('Sorcerer-only items', 'A bloodrager can\'t use abilities or items that need sorcerer levels or sorcerer bloodlines, such as a robe of arcane '
     'heritage. Some hybrids have a feature for that; the bloodrager doesn\'t.', ['Bloodline']),
    ('Power Attack with a lance', 'A two-handed weapon used in one hand, such as a lance while mounted, still gets the two-handed Power Attack '
     'bonus. A two-handed weapon an ability lets you treat as one-handed uses the one-handed bonus when held in one hand.', ['Power Attack']),
    ('Vital Strike on a charge', 'Vital Strike works only with the attack action, not with a charge or Spring Attack.', ['Vital Strike']),
    ('Impact and lead blades', 'The impact weapon ability and the lead blades spell are similar effects and don\'t stack.', ['Impact']),
    ('Haste and unarmed strikes', 'Haste\'s extra attack works with unarmed strikes and other full-attack attacks, but not with a held touch spell '
     'delivered round by round.', ['Haste']),
    ('Mirror image and miss chances', 'A hit or a miss by 5 or less both pop an image, so you rarely roll blur\'s miss chance against an attack '
     'that would hit an image. Magic missile always hits the real you.', ['Mirror Image']),
    ('Cleave and mirror image', 'You can\'t cleave to or from a mirror image.', ['Cleave']),
]

TRAPS = [
    ['Temporary Con adds rounds of bloodrage', 'It doesn\'t: bloodrage, bear\'s endurance and belts never add rounds. Only your base Con, '
     'favored class bonuses and Extra Rage do.'],
    ['You can cast anything while bloodraging', 'Blood casting covers bloodrager spells only. Spells from other classes need [[Mad Magic]].'],
    ['Greater bloodrage applies any spell', 'Only a bloodrager spell you know of 2nd level or lower with a range of touch or personal, and it '
     'costs a slot. [[Enlarge Person]] (close) and [[Haste]] (3rd, close) don\'t qualify.'],
    ['Bloodline powers work all day', 'Unless the power says so, it works only while you bloodrage. The 20th-level powers are always on.'],
    ['Enlarge person stacks with demonic bulk', 'Multiple magical effects that increase size don\'t stack.'],
    ['Claws add attacks to a greatsword', 'Your hands are on the weapon in a full attack. Claws matter with no weapon, on a pounce or with '
     '[[Pouncing Fury]].'],
    ['You can take Extra Rage Power', 'Bloodrage counts as rage, not as the rage power class feature. Even a primalist\'s rage powers don\'t count '
     'for feat prerequisites.'],
    ['A shield is free for a bloodrager', 'A shield (or heavy armor) brings back arcane spell failure for spells with somatic components.'],
    ['Bonus feats skip prerequisites', 'Bloodline feats must meet their prerequisites. Only the arcane and vestige bloodlines let bloodrager levels '
     'count as fighter levels, and only for their marked feats.'],
    ['Your spells start at 1st level', 'Spells start at 4th, with one slot; you need Cha 11 for 1st-level spells and Cha 14 for 4th.'],
]

GAMBIT = [
    ['Unchained is used (R0004, adopted)', 'The bloodrager has no Unchained version. It matters for a [[Primalist]], whose rage powers could come '
     f'from the Unchained list (see [[ch:rage-powers]]), and for an Unchained barbarian dip. Combat Stamina and its tricks are available too.'],
    ['The best bloodrager favored class bonus (R0002)', 'With any race\'s bonus allowed, the gnome or shabti +1/4 level for bloodline powers is the '
     'strongest for a bloodline whose numbers grow (verdant fast healing, draconic breath); otherwise +1 round of bloodrage (see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Firearms are simple weapons (R0002)', 'A bloodrager is proficient with them anyway: a cheap pistol or musket is a ranged backup for flying foes.'],
    ['Spontaneous progression option (R0005, adopted)', 'A bloodrager is already a spontaneous caster, but a four-level one with no sorcerer-style '
     'table. Whether the option changes anything for it is unclear. ASK YOUR GM.'],
    ['Extra spell known per level (R0002, adopted)', 'HOUSE RULE: "you gain an extra spell known per level." With only two to six spells known of '
     'each level, this is a big gain for a bloodrager: take [[Pouncing Fury]] and [[Mirror Image]] both. Agree whether it means per class level or '
     'per spell level.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a '
     'special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. A potion of cure light wounds is a good '
     'default; you can drink it while raging.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally or take one). HOUSE RULE: read the full text in '
     'the Gambit rules, and ask which other world spells the bloodrager list gets.'],
    weapon_talents('A bloodrager has full BAB, so weapon talents grow as fast as a fighter\'s. The Heavy blades, Axes or Polearms talents suit a two-hander.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no bloodrager errata. Its Appendix III swap table for '
              'sorcerer bloodline feats (Power Attack to Powerful Maneuvers, Improved Bull Rush to Greater Bull Rush and so on) is the obvious model '
              'for bloodrager bloodline feat lists, but EitR doesn\'t say so. Class features, bloodlines, rage powers, archetypes and spells do '
              'not depend on it.')

EITR_ROWS = [
    ['Bloodrager class errata', 'None. Appendix III covers the Core classes only.', 'Bloodline feat lists still name removed feats (Power Attack, '
     'Improved Bull Rush, Improved Sunder, Improved Grapple, Improved Unarmed Strike, Improved Disarm, Mobility). Using the sorcerer swap table '
     'for them is a GM call. ASK YOUR GM.', 'App. III'],
    ['Sorcerer bloodline swap table', 'Combat Expertise to Deft Maneuvers; Improved Bull Rush, Disarm, Feint, Grapple, Overrun, Sunder and Trip to '
     'their Greater versions; Improved Unarmed Strike to Unarmed Combatant; Mobility to Spring Attack; Power Attack to Powerful Maneuvers; '
     'Weapon Finesse to Agile Combatant.', 'The model for bloodrager lists if your GM agrees.', 'App. III'],
    ['Power Attack', 'Removed; Risky Strike (–1 attack for +2 damage, +50% two-handed, rising with BAB) is free at BAB +1.', 'Every path gains a '
     'feat at 1st. Furious Focus, Raging Brutality, Cornugon Smash and Hurtful still name Power Attack: agree they work with Risky Strike. ASK '
     'YOUR GM.', 'App. I, App. II'],
    ['Maneuver feats', 'Improved Bull Rush, Overrun and Sunder become Powerful Maneuvers; Improved Trip, Disarm and Feint become Deft Maneuvers; '
     'Improved Unarmed Strike and Improved Grapple become Unarmed Combatant.', 'A blood conduit or rowdy saves feats; their bonus-feat lists need '
     'a ruling.', 'Table 2-1'],
    ['Weapon Focus, Improved Critical', 'Weapon Focus needs BAB +1; both cover a whole weapon group.', 'One feat covers every heavy blade or polearm.',
     'Ch. 1 feat table'],
    ['Cleave', 'Needs Str 13 and BAB +1, not Power Attack.', 'Cleave stays open without Power Attack.', 'Ch. 1 feat table'],
    ['Stand Still', 'Removed; the hamstring maneuver replaces it.', 'The spell-breaker path takes another feat at 11th.', 'App. I, App. II'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Stalwart Defender\'s Dodge requirement is cheaper to meet.', 'Table 2-2'],
    ['Martial Weapon Proficiency', 'Removed; Weapon Proficiency picks a whole group.', 'A hag-riven, who loses martial weapons, buys a group with one feat.',
     'Ch. 1, App. I'],
]
