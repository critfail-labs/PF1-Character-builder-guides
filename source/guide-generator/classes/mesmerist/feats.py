"""Mesmerist tome: feats by role and feat plans 1 to 20 (stare feats are in stares.py and trick feats in tricks.py).

Prerequisites and benefits were checked against each feat's text in builder-ref; the build works out each feat's earliest level from
the mesmerist's 3/4 BAB (BAB +1 at 2nd, +6 at 8th). EitR notes come from The Elephant in the Room."""

PLAN_COLUMNS = ['Enchanter (no archetype)', 'Trick support (no archetype)', 'Feint fighter (Vexing Daredevil)']
PLANS = [
    ('1', 'Spell Focus (enchantment) · Improved Initiative (human)', 'Extra Mesmerist Tricks · Improved Initiative (human)', 'Weapon Finesse · Mesmerizing Feint (human)'),
    ('3', 'Greater Spell Focus (enchantment)', 'Reflexive Trick', 'Weapon Focus (rapier) · Improved Feint (bonus)'),
    ('5', 'Toughness', 'Split Trick', 'Perturbing Stare'),
    ('7', 'Persistent Spell', 'Extra Mesmerist Tricks', 'Intense Pain'),
    ('9', 'Craft Wondrous Item', 'Spell Focus (enchantment)', 'Manifold Stare'),
    ('11', 'Spell Penetration', 'Toughness', 'Toughness'),
    ('13', 'Quicken Spell', 'Spell Trick', 'Compounded Pain'),
    ('15', 'Expanded Arcana', 'Extra Mesmerist Tricks', 'Blinding Stare'),
    ('17', 'Greater Spell Penetration', 'Bouncing Trick', 'Confusing Stare'),
    ('19', 'Extend Spell', 'Greater Spell Focus (enchantment)', 'Great Fortitude'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Spellcasting, metamagic, feint and weapon, face, defence and crafting feats; then feat plans to 20th', key='feats')
    c.bottom('A mesmerist gets ten feats (eleven as a human) and no bonus feats. An enchanter takes [[Spell Focus]] and [[Greater Spell Focus]] '
             '(enchantment) and [[Improved Initiative]] early, then [[Persistent Spell]] and [[Quicken Spell]]. A support mesmerist takes '
             '[[Extra Mesmerist Tricks]] and the trick feats ([[ch:tricks]]); a fighter takes the stare feats ([[ch:stares]]) and the feint chain, '
             'which consummate liar opens without Combat Expertise or Int 13.')
    c.p('Lvl is the earliest mesmerist level at which a single-classed mesmerist can take the feat. Stare feats are rated in [[ch:stares]] and trick '
        'feats in [[ch:tricks]]; they are the class\'s own feats and often beat the general ones below.', 'small')
    c.rated('feat', '''
5 | Spell Focus | +1 DC for one school. Take enchantment (most of your control) or illusion (phantasms and shadows). Needed for the Enchanting Courtesan and Veiled Illusionist. | lvl=1
4 | Improved Initiative | +4 initiative: stare and control before the foes act. | lvl=1
4 | Greater Spell Focus | +1 more DC in the same school. | lvl=1
4 | Persistent Spell | A foe that saves must save again. +2 levels, and the longer casting time of spontaneous metamagic. Worth it on [[Hold Person]], [[Confusion]] and [[Dominate Person]]. | lvl=1
4 | Quicken Spell | Cast as a swift action for +4 levels, with no longer casting time. Competes with the swift-action stare: stare first, quicken next round. | lvl=1
3 | Extend Spell | Double duration for +1 level. Cast before the fight, when the longer casting time costs nothing. | lvl=1
3 | Expanded Arcana | One more spell known, or two at least one level below your highest. Fixes the short list of spells known. | lvl=1
3 | Spell Penetration | +2 to beat spell resistance; [[Greater Spell Penetration]] adds +2 more. Enchantments allow spell resistance. | lvl=1
3 | Greater Spell Penetration | +2 more on spell resistance checks. | lvl=1
3 | Toughness | +3 hit points, +1 per Hit Die beyond 3. | lvl=1
3 | Combat Casting | +4 to cast defensively. Thought components already make concentration harder. | lvl=1
3 | Heighten Spell | Cast a low spell in a higher slot for a higher DC. Useful when [[Command]] or [[Hideous Laughter]] still works at high level. | lvl=1
2 | Intuitive Spell | Drop the thought component for +1 level. Rarely needed. | lvl=1
2 | Logical Spell | Drop the emotion component for +1 level: cast while shaken or frightened. Keep a slot in mind when fear is common. | lvl=1
2 | Disruptive Spell | Targets must make concentration checks to cast for a round. | lvl=1
2 | Psychic Sensitivity | Occult skill unlocks for skills you have ranks in. You already have them as a psychic caster; only for a non-caster dip. | lvl=1
2 | Subtle Enchantments | A foe that saves against your enchantment may not notice. Needs Deceitful and Spell Focus (enchantment). Spy work. | lvl=1
1 | Spell Specialization | +2 caster level for one spell. Needs Int 13, which most mesmerists lack. | lvl=1
1 | Iron Will | +2 Will. Your Will is already your best save. | lvl=1
''', title='Spellcasting and metamagic feats', sort=True)
    c.rated('feat', '''
4 | Improved Feint | Feint as a move action. Consummate liar lets you take it with no Combat Expertise or Int 13, and your Bluff is huge. The Vexing Daredevil gets it free at 3rd. | lvl=1; eitr=X:Removed under EitR. Deft Maneuvers (Dex 13) feints as a move action.
3 | Greater Feint | A feinted foe loses its Dex bonus against everyone until your next turn. BAB +6. Free for the Vexing Daredevil at 6th. | lvl=8; eitr=4:Under EitR it needs Deft Maneuvers and BAB +6.
3 | Mesmerizing Feint | Feint non-humanoids and animals under your stare at lower penalties (none with Bluff 10 ranks). | lvl=1
3 | Greater Mesmerizing Feint | Feint mindless creatures under your stare (–4, 50% to ignore). Needs [[Psychic Inception]] and Bluff 10 ranks. Free for the Vexing Daredevil at 10th. | lvl=10
3 | Weapon Finesse | Dex to attack with a light weapon, rapier, whip or sword cane. | lvl=1; eitr=X:Removed under EitR. Finesse weapons always use Dex.
2 | Weapon Focus | +1 attack with one weapon. BAB +1. | lvl=2; eitr=5:Covers a whole weapon group under EitR.
2 | Ranged Feint | Feint with a thrown weapon or one shot. BAB +2 and Bluff 3 ranks. | lvl=3
2 | Point-Blank Shot | +1 attack and damage within 30 ft. with your hand crossbow. | lvl=1; eitr=3:Under EitR it needs Precise Shot first.
2 | Precise Shot | No –4 for shooting into melee. | lvl=1; eitr=4:No prerequisite under EitR: take it first.
2 | Rapid Reload | Reload a hand crossbow as a free action, so you can make full attacks. | lvl=1
2 | Dodge | +1 dodge AC. | lvl=1; eitr=3:Merged with Mobility into one feat under EitR.
''', title='Feint and weapon feats', sort=True)
    c.rated('feat', f'''
3 | Great Fortitude | +2 Fortitude, your one poor save. | lvl=1
3 | Leadership | A cohort and followers. The Cult Master gets it free at 7th. | lvl=7; ask={ask["leadership"]}
2 | Skill Focus | +3 (+6 at 10 ranks) on one skill: Bluff, Diplomacy or Perform for the Enchanting Courtesan. | lvl=1
2 | Deceitful | +2 Bluff and Disguise (+4 at 10 ranks). Needed for Subtle Enchantments. | lvl=1
2 | Persuasive | +2 Diplomacy and Intimidate (+4 at 10 ranks). | lvl=1
''', title='Defence and face feats', sort=True)
    c.rated('feat', f'''
4 | Craft Wondrous Item | Half price on your headband, cloak and belt. Caster level 3rd. | lvl=3; ask={ask["crafting"]}
2 | Craft Wand | Wands of 4th-level or lower spells you know. Caster level 5th. | lvl=5; ask={ask["crafting"]}
2 | Scribe Scroll | Scrolls of spells you know. | lvl=1; ask={ask["crafting"]}
''', title='Item creation feats', sort=True)
    c.h('Feat plans, 1st to 20th level')
    c.p('Three general plans. Each Build Path in [[ch:build-paths]] has its own level table. Feats at odd levels; a human adds one more at 1st. '
        'Stare feats need the mesmerist level they name (Perturbing Stare 5th, Intense Pain 7th, Compounded Pain 13th); Manifold Stare can also '
        'be taken in place of a bold stare.', 'small')
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='The feint fighter\'s Improved Feint, Greater Feint (6th) and Greater Mesmerizing Feint (10th) are Vexing Daredevil bonus feats. Spell Trick '
                 'needs masterful tricks and 4th-level spells (12th).')
