"""Warpriest tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every summary below comes from the FAQ text attached to the entry in the reference files.
FAQS = [
    ('Believer\'s Boon and archetype powers', 'Feats like Believer\'s Boon can\'t pick powers that exist only in an archetype.', ['Believer\'s Boon']),
    ('Protection from evil and mind control', 'It blocks only charm and compulsion effects where the caster controls the target (charm person, command, dominate), '
     'not effects like sleep or confusion.', ['Protection from Evil']),
    ('Paragon surge is the same all day', 'The first casting each day fixes the feat and its choices; later castings that day must make the same choices.', ['Paragon Surge']),
    ('Shield Master', 'It removes only the two-weapon fighting penalties on attacks with the shield, not other penalties.', ['Shield Master']),
    ('Manyshot locks in a full attack', 'Once you fire two arrows with Manyshot, you can\'t cancel the full attack to move.', ['Manyshot']),
    ('Cleave and mirror image', 'You can\'t cleave to or from a mirror image.', ['Cleave']),
    ('Weapon Specialization for rays and bombs', 'Weapon Specialization (ray) and Improved Critical (ray or bomb) are valid choices; ray specialization adds only to hit point damage.',
     ['Weapon Specialization']),
    ('Vital Strike needs the attack action', 'Vital Strike works neither with Spring Attack nor on a charge.', ['Vital Strike']),
]

TRAPS = [
    ['Fervor can cast any spell as a swift action', 'Only spells with a casting time of 1 round or less, and the spell can target only you. Weapon and armor spells '
     'probably don\'t count (Ask Your GM).'],
    ['Sacred weapon works with any weapon', 'Only your deity\'s favored weapon and weapons you have Weapon Focus with. Take a second Weapon Focus for a backup weapon.'],
    ['Sacred weapon enhancement stacks past +5', 'It stacks with the weapon\'s own bonus only up to +5 in total, abilities included. A +5 weapon gets nothing but the dice.'],
    ['You can change sacred weapon abilities each fight', 'They are set the first time you use the ability each day and can\'t change until the next day.'],
    ['Warpriest level counts as fighter level for every feat', 'Only for bonus feats. Weapon Specialization in a normal feat slot needs real fighter levels.'],
    ['Channel energy has its own uses', 'Each channel costs two uses of fervor.'],
    ['Divine Power stacks with haste', 'Its extra attack doesn\'t stack with haste, boots of speed or speed weapons.'],
    ['Sacred armor works on a shield', 'The text says it can\'t be applied to a shield (the Shieldbearer has its own sacred shield).'],
    ['You can pick any two blessings', 'They must come from your deity\'s list, and Chaos, Evil, Good and Law need a matching alignment.'],
    ['Aspect of war gives extra attacks forever', 'Once a day, for 1 minute.'],
    ['A cult leader still gets Weapon Focus free', 'No: the archetype replaces the focus weapon feature (well-hidden).'],
]

GAMBIT = [
    ['Spontaneous progression option (R0005, adopted)', 'A prepared caster may use sorcerer spell progression instead. The warpriest is a six-level caster, '
     'so agree what that means before you choose it.'],
    ['Unchained is used (R0004, adopted)', 'Combat Stamina and its combat tricks are available; Divine Interference and the Weapon of the Chosen chain are unchanged.'],
    weapon_talents(),
]

EITR_INTRO = ('EitR doesn\'t rewrite the warpriest, but it rewrites the feats a warpriest builds around. The biggest change is that Weapon Focus covers a '
              'whole weapon group, and sacred weapon keys off Weapon Focus.')

EITR_ROWS = [
    ['Weapon Focus, Specialization, Improved Critical', 'Each applies to a fighter weapon group instead of one weapon.', 'Sacred weapon may then cover the whole '
     'group: agree it first (Ask Your GM). A focus-weapon falchion would make every heavy blade a sacred weapon.', 'App. I'],
    ['Power Attack, Deadly Aim', 'Removed; Risky Strike is a free option at BAB +1, for melee and ranged.', 'Two feats freed for every build. Furious Focus, '
     'Piranha Strike and Cornugon Smash still name Power Attack: agree they work with Risky Strike.', 'App. I; App. II'],
    ['Combat Expertise', 'Removed; Defensive Stance is a free option.', 'Maneuver chains lose their Int 13 tax.', 'App. I; App. II'],
    ['Improved Trip, Disarm, Feint', 'Removed; Deft Maneuvers covers them.', 'One feat opens the Greater maneuver feats.', 'App. I'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot comes first; Point-Blank Shot and Rapid Shot need it.', 'Same feats for the archer, in another order.', 'Table 1-1'],
    ['Weapon Finesse', 'Removed; anyone uses Dex to hit with light weapons, and the rapier is agile.', 'The Dex builds save a feat. Slashing Grace on a '
     'scimitar still names Weapon Finesse: agree it is met.', 'App. IV'],
    ['Dodge and Mobility', 'Merged into one feat.', 'One feat less for Spring Attack.', 'App. I'],
    ['Improved and Greater Two-Weapon Fighting', 'Greater Two-Weapon Fighting gives both extra off-hand attacks.', 'Two-weapon builds save a feat.', 'Table 2-2'],
    ['Cleave', 'No longer needs Power Attack; Whirling Cleave adds a 5-ft. step.', 'Cleave is cheaper.', 'Table 1-1'],
    ['Improved Unarmed Strike', 'Replaced by Unarmed Combatant, which adds Improved Grapple.', 'The Sacred Fist gets free grapple benefits.', 'App. I'],
    ['Shield Focus', 'Also +4 AC against ranged attacks.', 'Better for the Shield of Hidden Forge God path.', 'Table 2-2'],
]
