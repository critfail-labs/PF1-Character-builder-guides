"""Psychic tome: feats by role and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref; the build works out each feat's earliest level from
the psychic's 1/2 BAB and caster level (= psychic level). EitR notes come from The Elephant in the Room."""

PLAN_COLUMNS = ['Controller (enchantment, human)', 'Mind-blaster (divination, elf)', 'Support (Tranquility, half-elf)']
PLANS = [
    ('1', 'Spell Focus (enchantment) · Extra Amplification (human)', 'Spell Focus (divination)', 'Extend Spell'),
    ('3', 'Improved Initiative', 'Empower Spell', 'Improved Initiative'),
    ('5', 'Persistent Spell', 'Improved Initiative', 'Extra Amplification'),
    ('7', 'Greater Spell Focus (enchantment)', 'Extra Amplification', 'Toughness'),
    ('9', 'Extra Amplification', 'Dazing Spell', 'Quicken Spell'),
    ('11', 'Quicken Spell', 'Quicken Spell', 'Expanded Phrenic Pool'),
    ('13', 'Spell Penetration', 'Spell Penetration', 'Reach Spell'),
    ('15', 'Greater Spell Penetration', 'Maximize Spell', 'Spell Penetration'),
    ('17', 'Expanded Phrenic Pool', 'Greater Spell Penetration', 'Logical Spell'),
    ('19', 'Toughness', 'Expanded Phrenic Pool', 'Persistent Spell'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Psychic feats, metamagic, spellcasting, defence and crafting; then feat plans to 20th', key='feats')
    c.bottom('A psychic gets ten feats (eleven as a human) and no bonus feats outside archetypes and disciplines. [[Extra Amplification]] and '
             '[[Expanded Phrenic Pool]] grow the class\'s own engine. Then the sorcerer\'s staples: [[Spell Focus]] in your main school, '
             '[[Improved Initiative]], [[Persistent Spell]] for a controller, [[Quicken Spell]] from 11th, [[Spell Penetration]]. '
             '[[Logical Spell]] lets you cast while shaken or frightened.')
    c.p('Lvl is the earliest psychic level at which a single-classed psychic can take the feat. Mind thrust and synapse overload are divination '
        'spells, so Spell Focus (divination) raises their DCs; most control spells are enchantment.', 'small')
    c.h('Psychic feats')
    c.rated('feat', f'''
5 | Extra Amplification | One more phrenic amplification (not a major one). Can be taken again. Another overpowering mind, relentless casting or will of the dead. | lvl=1
4 | Expanded Phrenic Pool | +2 phrenic pool points. Two more amplified spells a day, or one more overpowering mind. | lvl=1
4 | Logical Spell | Metamagic, +1 level: cast without the emotion component, so fear and shaken don't stop the spell. Keep a few slots for it, or use a rod. | lvl=1
3 | Elongated Cranium | Ovoid compression: +2 Int checks and Int skills, once a day +1 caster level on a psychic spell. Sagittal elongation: once a day +1 DC on a psychic spell (Wis skills +2). Each has a –1 on two other abilities' checks. Best at 1st (later takes 6 painful months). | lvl=1
2 | Intuitive Spell | Metamagic, +1 level: no thought component, so no +10 to concentration DCs. A move action to center yourself does the same for free. | lvl=1
2 | Disciplinary Devotee | +1 caster level and concentration with your discipline's bonus spells, +1 insight on saves against them. | lvl=1
2 | Third Eye | Open a third eye once a day: +8 Perception to spot invisible creatures and see through disguises and polymorph, read aura in 1 minute. Fatigued afterward. | lvl=1
2 | Spirit Sense | +5 to notice haunts, and 75% chance for non-damaging corporeal effects to affect incorporeal creatures. | lvl=1
1 | Psychic Maestro | Two occult skill unlocks once more a day each. | lvl=1
1 | Psychic Combatant | Extra manifestation points in psychic duels, or +1 or +2 on saves against psychic spells. Duel rules aren't in the reference files. | lvl=3; ask={ask["duel"]}
1 | Psychic Defender | Temporary hit points in each psychic duel. | lvl=3; ask={ask["duel"]}
''', sort=True)
    c.h('Metamagic feats')
    c.p('Metamagic makes a spontaneous spell a full-round action (Core Rulebook pg. 113) except Quicken Spell. Mimic metamagic (a major '
        'amplification) applies a chosen feat with no higher slot and no longer casting time, and you don\'t need the feat for it.', 'small')
    c.rated('feat', '''
5 | Quicken Spell | +4 levels: cast as a swift action. Two spells a round from 10th (a quickened mind thrust I or 1st-level control spell), 2nd-level spells from 12th. | lvl=1
5 | Persistent Spell | +2 levels: the target saves twice. The controller's best feat: hold person, confusion, dominate person. | lvl=1
4 | Dazing Spell | +3 levels: a creature damaged by the spell is dazed for rounds equal to the spell's level (save negates). A dazing mind thrust or telekinetic storm. | lvl=1
3 | Extend Spell | +1 level: double duration. Heroism, overland flight, telekinetic strikes, telepathic bond (the class text names it). | lvl=1
3 | Reach Spell | +1 level per step: touch spells at close range (synapse overload). Superiority psychics get it free and pay points instead. | lvl=1
3 | Empower Spell | +2 levels: +50% damage. Mind thrust and telekinetic storm. | lvl=1
3 | Toppling Spell | +1 level: a force spell that damages, moves or is failed also trips the target (caster level + Int vs. CMD). Force punch, burst of force, telekinetic storm. | lvl=1
3 | Maximize Spell | +3 levels: maximum damage. Late-game mind thrust. | lvl=1
2 | Selective Spell | +1 level: exclude allies from an area spell (synaptic pulse, burst of force). Spellcraft 10 ranks. | lvl=10
2 | Heighten Spell | Raise a spell's level for a higher DC. Undercast spells already scale, so it matters less to a psychic. | lvl=1
2 | Furious Spell | Damage spells add twice the spell's level to damage, and can be cast while raging, even with an emotion component. | lvl=1
''', sort=True)
    c.h('Spellcasting and defence feats')
    c.rated('feat', '''
4 | Spell Focus | +1 DC in one school. Enchantment for a controller, divination for a mind-blaster. | lvl=1
4 | Improved Initiative | +4 initiative. A full caster wins by acting first. | lvl=1
3 | Greater Spell Focus | +1 more DC in the same school. | lvl=1
3 | Spell Penetration | +2 on caster level checks against spell resistance. Nearly every psychic spell allows SR. | lvl=1
3 | Greater Spell Penetration | +2 more against spell resistance. | lvl=1
3 | Toughness | +3 hit points, +1 per Hit Die beyond 3. A d6 needs it. | lvl=1
3 | Expanded Arcana | One more spell known (or two of lower levels). A human's favored class bonus does the same every level. | lvl=1
3 | Combat Casting | +4 on concentration checks to cast defensively. Thought components make concentration harder. | lvl=1
2 | Great Fortitude | +2 Fortitude, a poor save. | lvl=1
2 | Lightning Reflexes | +2 Reflex, a poor save. | lvl=1
2 | Armor Proficiency, Light | Light armor. Psychic spells have no somatic components, so most tables allow it without spell failure. Free under EitR. | lvl=1; eitr=X:Every class but monks, sorcerers and wizards gets Light Armor Proficiency free under EitR.
2 | Dodge | +1 dodge AC. | lvl=1; eitr=3:Merged with Mobility into one feat under EitR.
''', sort=True)
    c.h('Item creation and skill feats')
    c.rated('feat', f'''
4 | Craft Wondrous Item | Half price on your headband, cloak and belt. Caster level 3rd. | lvl=3; ask={ask["crafting"]}
3 | Craft Wand | Wands of 4th-level or lower spells you know. Caster level 5th. | lvl=5; ask={ask["crafting"]}
3 | Craft Rod | Metamagic rods (persistent, quicken). Caster level 9th. | lvl=9; ask={ask["crafting"]}
3 | Forge Ring | Rings of protection and wizardry-style rings. Caster level 7th. | lvl=7; ask={ask["crafting"]}
2 | Scribe Scroll | Psychic scrolls of spells you know (only psychic casters can use them). | lvl=1; ask={ask["crafting"]}
2 | Skill Focus | +3 on one skill (+6 at 10 ranks). Knowledge for a prestige class, or Bluff for a face. | lvl=1
''', sort=True)
    c.h('Feat plans, 1st to 20th level')
    c.p('Three general plans. Each Build Path in [[ch:build-paths]] has its own level table. Feats at odd levels; a human adds one more at 1st. '
        'Dazing Spell first fits at 8th on mind thrust I (a 4th-level slot); Quicken Spell at 10th on a 1st-level spell (a 5th-level slot).', 'small')
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='Greater Spell Focus needs Spell Focus in the same school; Greater Spell Penetration needs Spell Penetration; Selective Spell '
                 '10 ranks of Spellcraft.')
