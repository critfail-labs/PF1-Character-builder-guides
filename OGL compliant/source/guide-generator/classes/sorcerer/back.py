"""Sorcerer tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""

# Every summary below comes from the FAQ text attached to the entry in the reference files.
FAQS = [
    ('Bloodline arcana applies to all your spells', 'An arcana affects every spell you cast, from any class, unless it says it applies only to sorcerer '
     'spells. A sorcerer-cleric\'s cleric spells get the arcana too.', []),
    ('Crossblooded and wildblooded don\'t combine', 'Both archetypes alter the bloodline arcana and powers, so one character can\'t take both. A GM may '
     'allow it, but then you can\'t pick a power the mutation replaced.', ['Crossblooded', 'Wildblooded']),
    ('Archetype powers through feats', 'Eldritch Heritage can\'t pick a power that exists only in an archetype, such as a wildblooded mutation\'s power.',
     ['Eldritch Heritage']),
    ('The Sage casts everything from Intelligence', 'A sage sorcerer uses Int for bloodline power uses too, including arcane bolt.', ['Sage']),
    ('Magical Lineage', 'The trait can\'t lower a spell below its original level.', ['Magical Lineage']),
    ('Prestige classes and spellcasting', 'Prestige classes that advance casting give spells per day, spells known and caster level only, not bloodline '
     'powers, unless the class says so.', ['Mystic Theurge', 'Eldritch Knight']),
    ('Dismissing a familiar', 'You can dismiss a familiar and take a new one (1 week and 200 gp), or replace it at once with Improved Familiar.',
     ['Improved Familiar']),
    ('The aquatic bloodline\'s geyser', 'An aquatic sorcerer learns [[Geyser]] as a 4th-level spell at 9th, even though it is 5th level for other arcane casters.',
     ['Aquatic Bloodline']),
    ('The shaitan bloodline\'s 20th-level power', 'It grants immunity to acid (not electricity) and plane shift to the Plane of Earth (not Water).',
     ['Shaitan Bloodline']),
]

TRAPS = [
    ['Metamagic is as fast for a sorcerer as for a wizard', 'A sorcerer adds metamagic when casting, and the spell takes longer (Core Rulebook pg. 113). '
     'Quicken Spell, metamagic adept and Preferred Spell are the exceptions.'],
    ['You can swap any spell known at any time', 'Only at 4th and every even level after, one spell, for another of the same level.'],
    ['Bloodline spells take up spells known', 'They are extra spells known on top of the table.'],
    ['The 1st-level bloodline power is your weapon', 'Most 1st-level powers are 3 + Cha uses of a small ray or touch: useful at 1st and 2nd, a backup after that.'],
    ['Crossblooded gives both powers at each level', 'You pick one of the two powers at each power level, and you lose a spell known at every level.'],
    ['A pearl of power works for a sorcerer', 'A pearl recalls a prepared spell. A sorcerer needs a runestone of power.'],
    ['Claws are always on', 'Abyssal and Draconic claws last 3 + Cha rounds a day.'],
    ['Wildblooded keeps the parent arcana', 'The mutation\'s arcana replaces the parent\'s. A Sylvan sorcerer loses the Fey +2 compulsion DC.'],
    ['Eschew Materials covers every component', 'Only inexpensive material components. Diamonds and other priced components are still needed.'],
    ['Selective Spell works on any area spell', 'Only area spells with an instantaneous duration.'],
]

GAMBIT = [
    ['Extra spell known per level (R0002, adopted)', 'HOUSE RULE: "you gain an extra spell known per level." The sorcerer gains the most from it: it '
     'covers a crossblooded sorcerer\'s lost spells known and lets you take a narrow spell or two. The rule doesn\'t say whether it means per class level '
     'or per spell level, so agree the count with the GM.'],
    ['The best sorcerer favored class bonus (R0002)', 'With any race\'s bonus allowed, the human\'s extra spell known each level is the strongest; '
     'the kitsune\'s +1/4 enchantment DC suits an enchanter.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The sorcerer has no Unchained version; Unchained feats and the Unchained rogue (for an Arcane Trickster) are options.'],
    ['World spells for sorcerers (R0031, R0034, R0109)', 'Filth Ward Mechanical (sorcerer 0: keeps firearms and machinery working for 24 hours), Exchange '
     'Heart (1st, all classes: pass a hero point to a willing ally or take one) and Blotch (sorcerer 2, an informal post: a 10-ft. burst of bleed, '
     'Fortitude halves the dice). HOUSE RULE: read the full text in the Gambit rules, and confirm Blotch with the GM.'],
    ['Caster tools (#caster-tools)', 'Gambit-only implements such as Puppet hands (cast touch spells through 15 to 30 ft. arms) and Rendering Diagnosis. '
     'Weapon talents and caster tools can\'t be combined. Read the full text before building around one.'],
]

EITR_INTRO = ('EitR changes almost nothing a casting sorcerer uses: metamagic, Spell Focus, Augment Summoning and Toughness are unchanged, and '
              'sorcerers do not get Light Armor Proficiency free. It matters for the blaster (Elemental Spell and the ray feats) and for the claw, '
              'Dragon Disciple and Eldritch Knight paths, whose combat feats are rewritten.')

EITR_ROWS = [
    ['Elemental Spell', 'Changes energy type with no level increase.', 'A blaster swaps energy freely; the genie and Elemental arcanas lose some value.', 'Ch. 1; App. I'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot loses its prerequisite; Point-Blank Shot needs Precise Shot.', 'A ray sorcerer takes Precise Shot first.', 'Ch. 1 feat table'],
    ['Power Attack', 'Removed; Risky Strike is a free option at BAB +1.', 'The Dragon Disciple, claw and Eldritch Knight paths each gain a feat.', 'App. I; App. II'],
    ['Martial Weapon Proficiency, Weapon Finesse', 'Removed. Weapon Proficiency picks a whole group; finesse weapons always use Dex.', 'A weapon gish needs one feat for a group.', 'Ch. 1; App. II'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Cheaper defence for melee paths.', 'Ch. 1'],
    ['Light Armor Proficiency', 'Free for every class except monks, sorcerers and wizards.', 'No change: armor still needs a feat or a dip.', 'Ch. 1'],
    ['Metamagic, Spell Focus, Augment Summoning, Toughness', 'Unchanged.', 'No change for casters and summoners.', 'Table 1-1'],
]
