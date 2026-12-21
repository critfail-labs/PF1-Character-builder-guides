"""Shifter tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows).

The shifter FAQs are the four attached to the shifter class text in builder-ref (text/classes.json index 167); the reference text already
carries their errata. The others are attached to feats, items and the oozemorph archetype a shifter uses (featb.py). EitR facts are from
data/eitr.json and text/eitr.json.
"""
from classes.common.gambit_rows import weapon_talents

FAQS = [
    ('Wild shape is hours a day, not once a day', 'You can shift back and forth: wild shape lasts your level + Wis modifier hours a day, in '
     '1-hour blocks, and each hour counts as a use for abilities that count uses. The reference text already reads this way.', ['Wild shape']),
    ('Claws count as magic from 3rd', 'At 3rd level the claws also count as magic for damage reduction, beside cold iron and silver.',
     ['Shifter claws']),
    ('Major forms give only what they list', 'A major form gives its listed abilities plus size changes and natural armor; with no listed land '
     'speed, use 30 feet. The FAQ supplied missing attacks (the tiger\'s claws 2d4 and bite 2d6, the bear\'s claws, bite, grab and 40 ft., the '
     'owl\'s talons and fly 60 ft. and others); the reference text includes them.', ['Tiger', 'Bear', 'Owl', 'Wolf', 'Deinonychus']),
    ('Shifter\'s fury and the 18th-level abilities', 'The errata added shifter\'s fury at 6th, a thousand faces and timeless body at 18th, and '
     'at-will forms to final aspect.', ['Shifter\'s fury']),
    ('Shifter\'s Edge adds half your level, with conditions', 'Only when you use Weapon Finesse (Dex to hit) and your Strength modifier on '
     'damage, with claws or a natural attack augmented by your claws.', ['Shifter\'s Edge']),
    ('Oozemorph bodies and items', 'The ooze base form counts as an ooze only for effects that target creature type; it keeps its race\'s land '
     'speed and senses but loses form-based abilities. It can carry attuned items in its mass and equip them when it takes humanoid form.',
     ['Oozemorph']),
    ('Amulet of mighty fists and speed', 'A speed amulet doesn\'t give an extra attack with each natural weapon.', ['Amulet of Mighty Fists']),
    ('Vital Strike needs the attack action', 'It works neither on a charge nor with Spring Attack, so not with pounce.', ['Vital Strike']),
]

TRAPS = [
    ['Wear metal armor', 'Metal armor or a metal shield shuts off your claws, aspects and wild shape for 24 hours after you take it off. Wooden '
     'armor and wooden shields only.'],
    ['Fight with a weapon in one hand and a claw in the other', 'The claw becomes a secondary natural attack (–5 and half Strength). Use two '
     'claws, or a weapon alone.'],
    ['Stack the bull minor form with a belt of giant strength', 'Both are enhancement bonuses to Strength: only the higher counts. The same goes '
     'for tiger and Dexterity, bear and Constitution, and the snapping turtle and a headband of Wisdom.'],
    ['Wear armor and expect defensive instinct', 'Nonmetal armor or a nonmetal shield halves the Wisdom bonus, and the half bonus is to AC only, not '
     'CMD. In metal armor you get no Wisdom bonus at all.'],
    ['Count on Multiattack in tiger form', 'All of a dire tiger\'s attacks are primary; Multiattack only helps secondary attacks.'],
    ['Take Natural Spell or Quick Wild Shape', 'You cast no spells, and Quick Wild Shape needs caster level 8th.'],
    ['Leave a minor form running between fights', 'Minor forms last 3 + level minutes a day, in 1-minute blocks. Drop them (a free action on your '
     'turn) when the fight ends.'],
    ['Pick an aspect only for its minor form', 'Your aspects are also your only wild shape forms, and you never swap them. Make sure at least one '
     'has a strong major form (tiger, deinonychus, bear) by 4th.'],
    ['Assume your gear works in a major form', 'Gear melds into the form. Armor needs the wild property to keep its bonus; held weapons are gone. '
     'The weretouched\'s hybrid form is the exception.'],
]

GAMBIT = [
    ['The best shifter favored class bonus (R0002)', 'With any race\'s bonus allowed, the orc\'s or catfolk\'s +1/5 claw damage on every claw, '
     'or the half-orc\'s critical confirmation, are the strongest (see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The shifter has no Unchained version; Unchained feats and the Unchained barbarian dip are options.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. Power '
     'Attack and Weapon Finesse are gone (Risky Strike instead, and natural attacks use Dex to hit freely), Shifter\'s Edge needs a ruling, '
     'and the trip feats fold into Deft Maneuvers.'],
    weapon_talents('Claws are natural weapons, not a weapon group: agree with the GM whether any talent group (Close is the nearest) covers them.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) rewrites the combat feat tree. It has no shifter errata: '
              'class features, aspects, wild shape and archetypes do not depend on it. It changes the feats a shifter takes: Power Attack and '
              'Weapon Finesse are removed, so Shifter\'s Edge needs a ruling; Mobility folds into Dodge; Combat Expertise and Improved Unarmed '
              'Strike are gone, which touches the trip feats and Feral Combat Training.')

EITR_ROWS = [
    ['Power Attack', 'Removed; Risky Strike is a free option at BAB +1, +50% with a primary natural attack that adds 1-1/2 Str.', 'Every Strength '
     'path gains a feat. Dazing Assault still names Power Attack: agree it works with Risky Strike. ASK YOUR GM.', 'App. I; Combat Errata'],
    ['Weapon Finesse', 'Removed; unarmed strikes and natural attacks are always finesse weapons.', 'Dex to hit with claws is free. Shifter\'s Edge '
     'names Weapon Finesse: agree that it works with free finesse. ASK YOUR GM.', 'Equipment Errata'],
    ['Dodge and Mobility', 'Mobility is merged into Dodge (+5 against attacks of opportunity for moving).', 'Spring Attack needs only Dodge: a '
     'skirmisher saves a feat.', 'App. I'],
    ['Combat Expertise and Improved Trip', 'Removed; Defensive Stance is free and the trip feats become Deft Maneuvers (Dex 13).', 'A wolf '
     'tripper saves two feats and Int 13.', 'App. I'],
    ['Improved Unarmed Strike', 'Merged into Unarmed Combatant (Dex 13).', 'Feral Combat Training names it; the style shifter\'s natural strikes '
     'need a ruling. ASK YOUR GM.', 'App. I'],
    ['Weapon Focus', 'Needs BAB +1 and covers a whole weapon group.', 'Agree which group your claws belong to.', 'App. I'],
    ['Improved Natural Attack and Multiattack', 'Kept; Improved Natural Attack also lists the 1d10 progression (2d8, 3d8 and up).',
     'Unchanged for you: 1d10 claws at 13th become 2d8 with the feat.', 'App. III'],
]
