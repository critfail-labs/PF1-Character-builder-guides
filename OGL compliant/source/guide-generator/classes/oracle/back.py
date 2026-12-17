"""Oracle tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows).

FAQs are the oracle entries in text/classes.json (index 39; dump in /tmp/ora/faq.txt) and the FAQs attached to mysteries and curses
(mysteries.txt, curses.txt), plus the Mystic Theurge entry in prestige.md. EitR facts are from data/eitr.json and text/eitr.json.
"""
from classes.common.gambit_rows import weapon_talents

FAQS = [
    ('A revelation can\'t be taken twice', 'Unless the revelation says it can, each revelation is taken only once.', ['Oracle']),
    ('Wisdom-keyed cleric spells', 'Cleric spells that name Wisdom (such as spiritual weapon) use the oracle\'s Wisdom as written. Official calls letting '
     'an oracle use Charisma instead a perfectly reasonable house rule.', ['Oracle']),
    ('Sidestep secret, CMD and flat-footed', 'Sidestep secret doesn\'t change CMD, which still uses Dexterity, and you lose the Charisma bonus to AC '
     'whenever you are flat-footed.', ['Lore']),
    ('Energy body heals once a round', 'An ally is healed by energy body only once per round, whoever moves through whom.', ['Life']),
    ('Raise the dead needs no corpse', 'The bones revelation summons a human skeleton or zombie from the Bestiary, modified as the revelation says; no '
     'corpse is needed.', ['Bones']),
    ('Mantle of moonlight forces a rage', 'The touch puts the target in a state like the rage spell, though rage normally needs a willing target. No '
     'save.', ['Heavens']),
    ('Iron weapon and wooden weapon last minutes', 'The weapon lasts 1 minute per oracle level; the sentence about 1-minute increments is cut.',
     ['Metal']),
    ('Haunted and your gear', 'The haunted curse slows "retrieve a stored item", not drawing a weapon from a sheath, and not your spell component '
     'pouch.', ['Haunted']),
    ('Spirit guide and arcane enlightenment', 'An oracle doesn\'t prepare spells, so that hex does nothing for a spirit guide.', ['Spirit Guide']),
    ('Two spontaneous classes and the Mystic Theurge', 'An oracle/sorcerer/mystic theurge can use either class\'s slots for the other\'s spells '
     'through combined spells; the "prepared that day" limit applies only to a prepared class.', ['Mystic Theurge']),
]

TRAPS = [
    ['Spend spells known on cure spells', 'You know every cure (or inflict) spell free. A spell known spent on one is wasted.'],
    ['Metamagic is free for a spontaneous caster', 'A metamagic spell takes a full-round action to cast, except with Quicken Spell; a metamagic rod '
     'does the same.'],
    ['Wear armor with an armor revelation', 'Coat of many stars, spirit shield and the rest are armor bonuses: they don\'t stack with armor or bracers. '
     'Go without armor and buy deflection and natural armor.'],
    ['Pick a curse for its high-level benefit', 'You live with the drawback from 1st level; the benefits come at 5th, 10th and 15th. A curse that '
     'hurts your role (wasting on a face, blackened on a warrior) is a trap.'],
    ['Take a revelation before its level', 'Revelations with a minimum level (wings at 7th, spirit of the warrior at 11th) can\'t be picked earlier; '
     'Extra Revelation follows the same rule.'],
    ['Buy a pearl of power', 'It recalls prepared spells only. A spontaneous caster needs a runestone of power.'],
    ['Expect a deity to grant your powers', 'An oracle\'s power comes from the mystery, not a deity: no alignment or code to break. A prestige class '
     'that needs a deity still needs one.'],
    ['Take the human favored class spell at 1st', 'The extra spell known must be at least one level below your highest, so until 4th it can only be an '
     'orison.'],
    ['Choose lich or vampirism and keep cure spells', 'Positive energy harms you with those curses: take inflict spells and plan your healing.'],
]

GAMBIT = [
    ['Extra spell known per level (R0002, adopted)', 'HOUSE RULE: "you gain an extra spell known per level." An oracle gains a lot from it: '
     'spells known are the class\'s tightest limit. The rule doesn\'t say whether it means per class level or per spell level, so agree the count '
     'with the GM.'],
    ['The best oracle favored class bonus (R0002)', 'With any race\'s bonus allowed, the human\'s extra spell known is the strongest; the aasimar\'s '
     '+1/6 revelation level suits an armor revelation (see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The oracle has no Unchained version; Unchained feats and skill unlocks are options.'],
    ['Oracles and firearms (R0002)', 'Oracles are proficient with all simple weapons, so with firearms counted as simple, every oracle can use one.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. Hero '
     'points are in use too. Background skills help an oracle with Craft, Profession and Knowledge.'],
    weapon_talents('An oracle has 3/4 BAB, so weapon talents grow more slowly for it than for a fighter; only a battle oracle will invest in them.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) rewrites the combat feat tree. It has no oracle errata: '
              'class features, mysteries, revelations, curses, spells and archetypes do not depend on it. Casting feats, Extra Revelation, '
              'Expanded Arcana and the channel feats are unchanged. It matters for the battle oracle and the flame prophet\'s ray feats.')

EITR_ROWS = [
    ['Extra Revelation, Expanded Arcana, metamagic, Spell Focus', 'Unchanged.', 'No change for any casting path.', 'Table 1-1'],
    ['Power Attack', 'Removed; Risky Strike is a free option at BAB +1.', 'The battle oracle gains a feat. Furious Focus still names Power Attack: '
     'agree it works with Risky Strike. ASK YOUR GM.', 'App. I; App. II'],
    ['Weapon Focus and Improved Critical', 'Select a fighter weapon group, not one weapon.', 'Weapon mastery\'s free feats cover the whole group: '
     'agree this with your GM.', 'Table 1-1'],
    ['Martial and Exotic Weapon Proficiency', 'Removed. Weapon Proficiency lets you use one fighter weapon group without penalty.', 'An oracle '
     'without skill at arms gets a whole martial group for one feat.', 'Table 1-1'],
    ['Point-Blank Shot and Precise Shot', 'Point-Blank Shot needs Precise Shot.', 'The flame prophet takes Precise Shot first.', 'Table 1-1'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Waves\' fluid nature grants Dodge: agree whether it grants the merged feat.', 'App. I'],
    ['Armor Proficiency feats', 'Named Light, Medium and Heavy; oracles have Light and Medium free.', 'Heavy still costs a feat without skill at arms.',
     'Table 1-1'],
]
