"""Occultist tome: feats by role and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref; the build works out each feat's earliest level from
the occultist's 3/4 BAB (BAB +1 at 2nd, +6 at 8th) and caster level (= occultist level). EitR notes come from The Elephant in the Room."""

PLAN_COLUMNS = ['Weapon gish (transmutation, human)', 'Summoner (conjuration, elf)', 'Blaster (evocation, elf)']
PLANS = [
    ('1', 'Extra Focus Power · Toughness (human)', 'Spell Focus (conjuration)', 'Point-Blank Shot'),
    ('3', 'Power Attack', 'Augment Summoning', 'Precise Shot'),
    ('5', 'Furious Focus', 'Extra Focus Power', 'Extra Mental Focus'),
    ('7', 'Extra Mental Focus', 'Extra Mental Focus', 'Weapon Focus (ray)'),
    ('9', 'Vital Strike', 'Improved Initiative', 'Extra Focus Power'),
    ('11', 'Improved Critical (greatsword)', 'Extra Focus Power', 'Spell Focus (evocation)'),
    ('13', 'Extra Focus Power', 'Quicken Spell', 'Quicken Spell'),
    ('15', 'Extend Resonant Power (transmutation)', 'Toughness', 'Extra Focus Power'),
    ('17', 'Lunge', 'Extra Focus Power', 'Selective Spell'),
    ('19', 'Extra Focus Power', 'Greater Spell Focus (conjuration)', 'Greater Spell Focus (evocation)'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Occultist feats, combat, spellcasting and crafting feats; then feat plans to 20th', key='feats')
    c.bottom('An occultist gets ten feats (eleven as a human) and no bonus feats outside archetypes. [[Extra Focus Power]] and [[Extra Mental Focus]] '
             'are the class\'s best feats at every level: more powers to choose from, and more points to spend. A weapon occultist adds '
             '[[Power Attack]] and [[Furious Focus]]; a summoner [[Spell Focus]] (conjuration) and [[Augment Summoning]]; a ray blaster '
             '[[Point-Blank Shot]] and [[Precise Shot]].')
    c.p('Lvl is the earliest occultist level at which a single-classed occultist can take the feat. Focus powers are spell-like or supernatural '
        'abilities, not spells: feats that name spells (Spell Focus, metamagic, Elemental Focus) don\'t change them unless a power says so.', 'small')
    c.h('Occultist feats')
    c.rated('feat', f'''
5 | Extra Focus Power | One more focus power from your schools. You can take it once per school you know (seven times by 18th). The class\'s best feat. | lvl=1
4 | Extra Mental Focus | +2 focus points a day. Two more servitors, rays or quickness casts, or one more step of a resonant power. | lvl=1
3 | Extend Resonant Power | Pick a school: invest as if with half the points, and an ally within 30 ft. gets the same resonant power. Physical enhancement for you and the fighter. Caster level 7th. | lvl=7
2 | Implement Focus | Pick a school: generic focus spent through its implements costs the normal amount. Makes a small generic reserve affordable. Occultist 3rd. | lvl=3
2 | Rapid Focus Shift | Once a day, shift focus as a full-round action instead of 1 minute (concentration if hurt). Caster level 5th. | lvl=5
2 | Efficient Focus Shift | Twice a day, shift focus without losing a point. Occultist 7th. | lvl=7
2 | Occult Conduit | Wyrwood only: your body is an implement of one school (no resonant power, +1 level on that school\'s focus powers). Caster level 5th. | lvl=5; ask={ask["races"]}
1 | Implement Mastery | Use your implements with item mastery feats and take item mastery feats in place of focus powers. Rarely worth a focus power. Not the 20th-level class feature of the same name. |
''', sort=True)
    c.h('Combat and defence feats')
    c.rated('feat', '''
4 | Power Attack | –1 attack for +2 damage (more with two hands), rising with BAB. BAB +1, so 3rd level for a single-classed occultist. | lvl=3; eitr=X:Removed under EitR. Risky Strike gives the same trade to anyone with BAB +1, no feat.
4 | Improved Initiative | +4 initiative: a servitor or quickness before the foes act. | lvl=1
3 | Furious Focus | No Power Attack penalty on your first attack each turn with a two-handed weapon (or a one-handed weapon in two hands). | lvl=3; eitr=X:Its prerequisite Power Attack is removed under EitR. ASK YOUR GM whether it works with Risky Strike.
3 | Weapon Focus | +1 attack with one weapon, or with rays (energy ray, color beam). BAB +1. | lvl=2; eitr=5:Covers a whole weapon group under EitR.
3 | Toughness | +3 hit points, +1 per Hit Die beyond 3. | lvl=1
3 | Vital Strike | Double weapon dice on a standard-action attack: use it on the rounds you also move. BAB +6. | lvl=8
3 | Point-Blank Shot | +1 attack and damage within 30 ft. Energy ray has a 30-ft. range, so every ray gets it. | lvl=1; eitr=3:Under EitR it needs Precise Shot first.
3 | Precise Shot | No –4 for rays and shots into melee. | lvl=1; eitr=4:No prerequisite under EitR: take it first.
3 | Shield Focus | +1 shield AC. BAB +1. | lvl=2; eitr=4:Under EitR it also gives +4 AC against ranged attacks.
3 | Improved Critical | Double threat range with one weapon. BAB +8. | lvl=11
3 | Combat Reflexes | More attacks of opportunity; pairs with a reach weapon and size alteration. | lvl=1
2 | Armor Proficiency, Heavy | Heavy armor for an abjuration tank (the Battle Host gets it free). | lvl=1
2 | Cleave | An extra attack on an adjacent foe when the first hits. | lvl=3; eitr=3:Under EitR it needs only Str 13 and BAB +1 (no Power Attack).
2 | Lunge | +5 ft. reach for –2 AC. BAB +6. | lvl=8
2 | Dodge | +1 dodge AC. | lvl=1; eitr=3:Merged with Mobility into one feat under EitR.
2 | Lightning Reflexes | +2 Reflex, your poor save. | lvl=1
''', sort=True)
    c.h('Spellcasting and metamagic feats')
    c.rated('feat', f'''
4 | Spell Focus | +1 DC for one school\'s spells. Take conjuration for Augment Summoning, or your main control school. | lvl=1
4 | Quicken Spell | Cast as a swift action for +4 levels, with no longer casting time: a buff and a focus power in one round. | lvl=1
3 | Augment Summoning | +4 Str and Con on creatures you summon with a summon spell. Whether it covers servitor (a spell-like ability that functions as summon monster) is a table call; this tome assumes yes. | lvl=1; ask={ask["summon"]}
3 | Extend Spell | Double duration for +1 level: [[Haste]], [[Fly]], [[Mage Armor]]. | lvl=1
3 | Selective Spell | Exclude squares from an area spell. Spellcraft 10 ranks. Shape mastery does the same for evocation for focus. | lvl=10
3 | Expanded Arcana | One more spell known (or two lower ones). Your spells known are few; the spell must still come from a school you know. | lvl=1
3 | Greater Spell Focus | +1 more DC in the same school. | lvl=1
3 | Spell Penetration | +2 on caster level checks against spell resistance. | lvl=1
2 | Empower Spell | +50% damage for +2 levels. Fireball and Cone of Cold only. | lvl=1
2 | Elemental Focus | +1 DC on spells of one energy type. Spells only: not energy ray or energy blast. | lvl=1
2 | Combat Casting | +4 to cast defensively. | lvl=1
2 | Logical Spell | Drop the emotion component for +1 level: cast while shaken or frightened. | lvl=1
1 | Superior Summoning | One more creature when a summon spell conjures several. Servitor and most of your summons conjure one. | lvl=3
''', sort=True)
    c.h('Item creation and skill feats')
    c.rated('feat', f'''
4 | Craft Wondrous Item | Half price on your headband, cloak and belt. Caster level 3rd. | lvl=3; ask={ask["crafting"]}
3 | Craft Magic Arms and Armor | Half price on your weapon and armor. Caster level 5th. | lvl=5; ask={ask["crafting"]}
2 | Scribe Scroll | Scrolls of spells you know. | lvl=1; ask={ask["crafting"]}
2 | Craft Wand | Wands of 4th-level or lower spells you know. | lvl=5; ask={ask["crafting"]}
2 | Magical Aptitude | +2 Spellcraft and Use Magic Device. Needed for the MathFinder Savant. | lvl=1
''', sort=True)
    c.h('Feat plans, 1st to 20th level')
    c.p('Three general plans. Each Build Path in [[ch:build-paths]] has its own level table. Feats at odd levels; a human adds one more at 1st. '
        'Extra Focus Power can be taken once per school you know, so a plan with five schools can take it five times.', 'small')
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='Power Attack, Furious Focus and Weapon Focus need BAB +1 (occultist 2nd); Vital Strike and Lunge BAB +6 (8th); Improved Critical '
                 'BAB +8 (11th); Selective Spell 10 ranks of Spellcraft.')
