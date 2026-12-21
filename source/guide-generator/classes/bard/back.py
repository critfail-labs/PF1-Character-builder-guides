"""Bard tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows), and the closing chapters."""

FAQS = [
    ('Lore master and taking 10', 'You can take 10 on Knowledge checks normally; lore master adds "even when threatened or distracted".', ['Lore master']),
    ('Inspire courage and rays', 'Inspire courage adds to weapon damage rolls, not to spells like fireball, but rays count as weapons: the bonus applies to ray attack '
     'and damage rolls, and to weapon-like spells such as spiritual weapon.', ['Inspire Courage']),
    ('Stacking bard archetypes', 'Two archetypes that replace different bardic performances can stack, even though bardic performance is one class feature. An archetype '
     'that changes how all performances work (even adding a round a day) cannot stack with one that alters any single performance.', ['Archaeologist', 'Hidden Sun Goddess Dervish']),
    ('Weird words (errata)', 'Up to one word per 4 bard levels, each 4d6 sonic plus your Cha modifier as a 30-ft. ranged touch attack. Words on the same target combine '
     'into one attack for resistance and damage bonuses. Each word costs 1 round of performance.', ['Sound Striker']),
    ('Mithral armor', 'Mithral counts as one category lighter for class limits: a bard casts bard spells in a mithral breastplate without arcane spell failure.', ['Mithral']),
    ('Maestro bloodline', 'The sorcerer maestro bloodline\'s Mystic Motif bonus feat is replaced with Lingering Performance.', ['Lingering Performance']),
    ('Crafting with spell-like abilities', 'A spell-like ability can supply an item\'s spell requirement.', ['Craft Wondrous Item']),
]

TRAPS = [
    ['Inspire courage stacks with heroism on everything', 'Its attack and damage bonus is competence and stacks with heroism\'s morale bonus; its save bonus is morale and does not.'],
    ['Dirge of doom frightens shaken foes', 'Not by itself: the class text says it cannot make a creature frightened or panicked. [[Improved Dirge of Doom]] does.'],
    ['Versatile performance gives you ranks', 'It lets you use your Perform bonus in place of the two skills. It does not give ranks for feat or prestige class prerequisites.'],
    ['You can run two performances at once', 'Only one at a time, unless a spell such as [[Virtuoso Performance]] says otherwise.'],
    ['Lingering Performance extends every effect', 'It extends bonuses and penalties for 2 rounds; anything with other conditions (range, a finished performance) still follows its own text.'],
    ['Bards are proficient with the scimitar', 'Not the core bard: the scimitar is martial. The Hidden Sun Goddess Dervish and Dervish Dancer gain it.'],
    ['Bards cannot cast with a shield', 'They can: bard spells have no arcane spell failure in light armor or with a shield (not a tower shield). Medium and heavy armor still cause it, except mithral (official FAQ).'],
    ['A Hidden Sun Goddess Dervish buffs the party', 'Battle dance doubles performance bonuses, but they affect only the dervish.'],
    ['Masterpieces cost only a feat', 'You can pay with a bard spell known of the listed level instead, usually the cheaper choice.'],
    ['Silent Spell hides bard spells', 'The feat cannot enhance bard spells. Use [[Spellsong]] to hide casting in a performance.'],
]

GAMBIT = [
    ['An extra spell known per level', 'Huge for a bard, whose spells known are scarce: one more buff or control spell at every level.'],
]

EITR_INTRO = ('A bard\'s performance and spellcasting feats are unchanged. The melee, archery and finesse Build Paths change the most.')

EITR_ROWS = [
    ['Weapon Finesse', 'Removed; finesse weapons always use Dex to hit.', 'Dervish Dance, Fencing Grace and Slashing Grace still name it as a prerequisite: agree that it is met (Ask Your GM).', 'App. IV'],
    ['Power Attack, Deadly Aim, Combat Expertise', 'Removed; Risky Strike and Defensive Stance become free options at BAB +1.', 'The archer gets Deadly Aim\'s effect free.', 'App. II'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot loses its prerequisite; the feat table keeps Point-Blank Shot (needing Precise Shot) but Appendix IV says it is gone.', 'The archer takes Precise Shot first.', 'Table 1-1; App. IV'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Cheaper defence for the dervish.', 'Ch. 1'],
    ['Martial Weapon Proficiency', 'Removed; Weapon Proficiency picks a whole weapon group.', 'A bard who wants the scimitar without the dervish archetypes takes one feat for the whole heavy blades group.', 'Ch. 1; App. II'],
    ['Light Armor and Shield Proficiency', 'Free for most classes, including bards.', 'No change: bards already have both.', 'Ch. 1'],
]
