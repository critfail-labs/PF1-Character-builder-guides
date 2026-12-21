"""Spiritualist tome: feats by role and feat plans 1 to 20. Phantom feats are in the phantom chapter (phantom.py).

Prerequisites and benefits were checked against each feat's text in builder-ref; the build works out each feat's earliest level from the
spiritualist's 3/4 BAB (BAB +1 at 2nd, +6 at 8th, +8 at 11th) and caster level (equal to spiritualist level). The reference files hold no
Extra Ectoplasm or extra bonded manifestation feat, so none is rated. EitR notes come from The Elephant in the Room."""

PLAN_COLUMNS = ['Phantom master (no archetype)', 'Bonded-manifestation melee (no archetype)', 'Phantom Blade']
PLANS = [
    ('1', 'Emotional Conduit · Improved Initiative (human)', 'Emotional Conduit · Combat Reflexes (human)', 'Improved Initiative · Toughness (human)'),
    ('3', 'Toughness', 'Power Attack', 'Power Attack · Weapon Focus (bonus)'),
    ('5', 'Extend Spell', 'Furious Focus', 'Furious Focus'),
    ('7', 'Craft Wondrous Item', 'Weapon Focus (scythe)', 'Extend Spell'),
    ('9', 'Phantom Fortification', 'Toughness', 'Iron Will · Improved Critical (bonus, at 8th)'),
    ('11', 'Spell Focus (necromancy)', 'Improved Critical (scythe)', 'Lightning Reflexes'),
    ('13', 'Quicken Spell', 'Lunge', 'Quicken Spell · Lunge (bonus)'),
    ('15', 'Lightning Reflexes', 'Iron Will', 'Combat Reflexes'),
    ('17', 'Greater Spell Focus (necromancy)', 'Step Up', 'Step Up'),
    ('19', 'Persistent Spell', 'Lightning Reflexes', 'Greater Weapon Focus (bonus, at 18th) · Great Fortitude'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Spiritualist feats, then casting, melee, defence and crafting feats; then feat plans to 20th', key='feats')
    c.bottom('A spiritualist gets ten feats (eleven as a human); the phantom picks its own ([[ch:phantom]]). Take [[Emotional Conduit]] at 1st: six '
             'extra spells known, one per spell level, from your phantom\'s focus. Then [[Toughness]] (your hit points shield the phantom), '
             '[[Extend Spell]] for long buffs, and [[Phantom Fortification]] at 9th for a phantom that shrugs off critical hits and sneak attacks.')
    c.p('Lvl is the earliest spiritualist level at which a single-classed spiritualist can take the feat. Feats that name a class feature (phantom, '
        'spiritual interference, magic attacks) open at the level that feature arrives.', 'small')
    c.rated('feat', '''
5 | Emotional Conduit | Six spells, one of each level 1st to 6th, join your list and your spells known, free. Zeal adds heroism and greater heroism, anger rage and transformation, jealousy dominate person. See the lists in [[ch:foci]]. Greed, lust, pride, suffering and desperation have no list. | lvl=1
4 | Phantom Fortification | The ectoplasmic phantom ignores critical hits and precision damage half the time (as moderate fortification). Needs incorporeal flight (9th). Not against ghost touch or force weapons. | lvl=9
3 | Vigilant Phantom | +4 Perception (+8 with 10 ranks) while the phantom is within your reach. Perception isn\'t a class skill. | lvl=1
3 | Phantom Fighter | Ghost touch slams, and Ectoplasmic Spell for free on touch spells the phantom delivers. Needs magic attacks (4th). | lvl=5
3 | Focused Phantom | +4 on concentration checks while adjacent to the phantom or with it in your mind. Thought components add 10 to the DC. Needs spiritual interference (4th). | lvl=5
3 | Shared Soul | +2 against death effects, energy drain and possession while the phantom is in your mind, and once a day shunt one of them into it. | lvl=1
3 | Spirit Symbiosis | Cast [[Speak with Dead]] to swap the phantom\'s focus for any other for 10 minutes per level. A new aura for the day\'s fight, at the cost of a 3rd-level slot. | lvl=7
2 | Phantom Ally | The phantom\'s abilities count you as 4 levels higher, up to your character level. Only worth it if you multiclass. | lvl=1
2 | Spiritualist\'s Call | +2 enhancement to the phantom\'s Str, Dex or Cha for 10 minutes after you summon it. | lvl=1
2 | Distant Delivery | The phantom delivers touch spells 20 ft. farther. | lvl=3
2 | Overwhelming Phantom | Three times a day the phantom tries greater possession on a living creature, but the DC is only 1/2 its HD + Cha modifier (no 10 +). | lvl=15
1 | Magical Enigma | A story feat: treat your level as 1 higher for phantom abilities, or a score as 2 higher, once you have an unknown secret. | lvl=1
''', title='Spiritualist and phantom feats', sort=True)
    c.rated('feat', '''
4 | Extend Spell | Double duration for +1 level: [[Heroism]], [[Fly]], [[Death Ward]], [[Magic Fang, Greater|greater magic fang]] all day. | lvl=1
4 | Quicken Spell | +4 levels: a swift-action [[Shield]], [[Remove Fear]] or [[Cure Moderate Wounds]] from a 5th or 6th slot. Spontaneous casters keep it a swift action. | lvl=1
3 | Spell Focus | +1 DC in one school: necromancy (fear, [[Ray of Exhaustion]], [[Slay Living]]) or enchantment ([[Confusion]], [[Dominate Person]]). | lvl=1
3 | Greater Spell Focus | +1 more DC in the same school. | lvl=1
3 | Persistent Spell | A foe that saves must save again. +2 levels. | lvl=1
3 | Logical Spell | Drop the emotion component for +1 level: cast while shaken or frightened. | lvl=1
3 | Ectoplasmic Spell | +1 level: full effect on incorporeal and ethereal targets. For ghost-heavy campaigns. | lvl=1
3 | Combat Casting | +4 to cast defensively. Pair it with centering yourself against thought components. | lvl=1
2 | Spell Penetration | +2 on caster level checks against spell resistance. | lvl=1
1 | Intuitive Spell | Drop the thought component for +1 level. Centering yourself (a move action) does almost the same for free. | lvl=1
''', title='Spellcasting and metamagic feats', sort=True)
    c.rated('feat', '''
4 | Power Attack | –1 attack for +2 damage (+3 two-handed with a scythe), growing with BAB. For a spiritualist who fights in bonded manifestation. | lvl=3; eitr=X:Removed under EitR. Risky Strike is a free combat option at BAB +1.
3 | Furious Focus | No Power Attack penalty on your first attack each round, with a two-handed weapon (or a one-handed weapon in two hands). | lvl=5; eitr=X:Its prerequisite is removed under EitR.
3 | Weapon Focus | +1 attack with the scythe or kukri. Tendrils use the phantom\'s attack bonus, so this helps only your own weapon. | lvl=3; eitr=5:Covers a whole weapon group under EitR.
3 | Improved Critical | Doubles the scythe\'s threat range (19-20, ×4). BAB +8. | lvl=11
3 | Combat Reflexes | More attacks of opportunity. Desperation phantoms give it to you while confined. | lvl=1
3 | Armor Proficiency, Medium | Medium armor for a melee spiritualist until the +6 bonded manifestation armor at 13th. | lvl=1
2 | Lunge | +5 ft. reach for a round at –2 AC. BAB +6. | lvl=8
2 | Step Up | Follow a foe who 5-foot steps away. | lvl=3
2 | Two-Weapon Fighting | Two kukris. Dex 15 on a Wisdom class. | lvl=1; eitr=4:Altered under EitR.
2 | Point-Blank Shot | +1 attack and damage within 30 ft. with a light crossbow. Your phantom is the better ranged option. | lvl=1; eitr=4:Needs Precise Shot under EitR.
''', title='Melee and weapon feats', sort=True)
    c.rated('feat', f'''
5 | Toughness | +3 hit points, +1 per Hit Die beyond 3: more to spend through etheric tether. | lvl=1
4 | Improved Initiative | +4 initiative: act before foes reach your phantom. | lvl=1
4 | Lightning Reflexes | +2 Reflex, your only poor save. | lvl=1
3 | Dodge | +1 dodge AC. | lvl=1; eitr=4:Merged with Mobility into one feat under EitR.
2 | Iron Will | +2 Will. Your Will is good and shared consciousness adds +4 against mind-affecting effects; dedication phantoms give it free. | lvl=1
2 | Great Fortitude | +2 Fortitude, already a good save. | lvl=1
2 | Skill Focus | +3 on Perception (+6 at 10 ranks). The phantom already gives Skill Focus in two skills. | lvl=1
2 | Leadership | A cohort and followers. | lvl=7; ask={ask["leadership"]}
''', title='Defence and social feats', sort=True)
    c.rated('feat', f'''
4 | Craft Wondrous Item | Half price on your headband, cloak and belt, and on items for the phantom\'s shared slots. Caster level 3rd. | lvl=3; ask={ask["crafting"]}
3 | Craft Wand | Wands of [[Cure Light Wounds]] for the phantom at half price. Caster level 5th. | lvl=5; ask={ask["crafting"]}
2 | Craft Magic Arms and Armor | Your scythe and armor; the phantom can wear neither. Caster level 5th. | lvl=5; ask={ask["crafting"]}
''', title='Item creation feats', sort=True)
    c.h('Feat plans, 1st to 20th level')
    c.p('Three general plans. Each Build Path in [[ch:build-paths]] has its own level table. Feats at odd levels; a human adds one more at 1st. '
        'Phantom Blade bonus combat feats arrive at 3rd, 8th, 13th and 18th, with your spiritualist level as BAB for their prerequisites.', 'small')
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='The phantom picks its own feats on top of these (one at 1st, eight by 19th): see the phantom feat plans in the phantom chapter.')
