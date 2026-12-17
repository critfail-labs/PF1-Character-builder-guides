"""Sorcerer tome: feats by role and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref; the earliest levels were checked with
tools/tools_minlvl.py --bab 1/2 (BAB +1 at 2nd, so BAB feats come at 3rd at the earliest). EitR notes come from The Elephant in the Room.
"""

PLAN_COLUMNS = ['Controller (Arcane)', 'Blaster (crossblooded Orc/Draconic)', 'Summoner (Abyssal or Celestial)']
PLANS = [
    ('1', 'Spell Focus (conjuration) · Improved Initiative (human)', 'Spell Focus (evocation) · Improved Initiative (human)', 'Spell Focus (conjuration) · Improved Initiative (human)'),
    ('3', 'Extend Spell', 'Point-Blank Shot', 'Augment Summoning'),
    ('5', 'Craft Wondrous Item', 'Precise Shot', 'Craft Wondrous Item'),
    ('7', 'Persistent Spell · bloodline feat: Spell Focus (enchantment)', 'Intensified Spell · bloodline feat: Improved Initiative or Toughness', 'Superior Summoning · bloodline feat: Empower Spell or Extend Spell'),
    ('9', 'Quicken Spell', 'Empower Spell', 'Extend Spell'),
    ('11', 'Dazing Spell', 'Spell Penetration', 'Quicken Spell'),
    ('13', 'Greater Spell Focus (conjuration) · bloodline feat: Still Spell', 'Quicken Spell · bloodline feat: Quicken Spell or Toughness', 'Spell Penetration · bloodline feat'),
    ('15', 'Selective Spell', 'Selective Spell', 'Greater Spell Focus (conjuration)'),
    ('17', 'Spell Perfection', 'Dazing Spell', 'Toughness'),
    ('19', 'Spell Penetration · bloodline feat', 'Spell Perfection · bloodline feat', 'Greater Spell Penetration · bloodline feat'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Metamagic, spellcasting, bloodline, crafting, defence and melee feats; then feat plans to 20th', key='feats')
    c.bottom('A sorcerer gets ten normal feats plus three bloodline feats from a short list. Take [[Improved Initiative]] early (or as a bloodline feat), '
             'Spell Focus in your main school, and [[Quicken Spell]] once you have 5th-level slots. Metamagic on a spontaneous caster makes the spell '
             'take longer to cast, so the best metamagic feats for you are the ones you apply to long buffs before a fight ([[Extend Spell]]) or that '
             'keep their speed ([[Quicken Spell]]).')
    c.p('Lvl is the earliest sorcerer level at which a single-classed sorcerer can take the feat. Bloodline feats come at 7th, 13th and 19th from your '
        'bloodline\'s list (see [[ch:bloodlines]]).', 'small')
    c.rated('feat', '''
5 | Quicken Spell | Cast a spell as a swift action for four levels higher. Usable spontaneously with no longer casting time: the only metamagic that keeps a sorcerer fast. On the Draconic, Fey, Astral, Psychic, Phoenix and Solar feat lists. | lvl=1
4 | Persistent Spell | A foe that saves must save again. +2 levels; worth the full-round cast on your best control spell. | lvl=1
4 | Extend Spell | Double duration for +1 level. Cast extended buffs before the fight, when the longer casting time costs nothing. | lvl=1
4 | Dazing Spell | Damage spells daze on a failed save. +3 levels; the blaster's finisher. | lvl=1
3 | Empower Spell | +50% to variable numbers for +2 levels. On many bloodline lists (Abyssal, Elemental and the genie bloodlines). | lvl=1
3 | Intensified Spell | Raises a damage dice cap by 5 levels ([[Fireball]] past 10d6). +1 level. | lvl=1
3 | Selective Spell | Leave a number of targets equal to your casting ability modifier out of an instantaneous area spell. Spellcraft 10 ranks. | lvl=10
3 | Silent Spell | Cast while silenced or hiding. | lvl=1
3 | Still Spell | Cast while bound or grappled. On the Arcane and Undead feat lists. | lvl=1
3 | Elemental Spell | Change an energy spell's damage type. An Elemental, Djinni, Marid, Shaitan or Efreeti sorcerer already does this through the arcana. | lvl=1; eitr=4:Costs no spell level under EitR.
3 | Reach Spell | Touch spells at range. | lvl=1
3 | Heighten Spell | Cast a spell at a higher level for a higher DC. Needed for Preferred Spell. | lvl=1
2 | Maximize Spell | Maximum damage for +3 levels; Empower is usually better per slot. | lvl=1
2 | Rime Spell | Cold spells also entangle. | lvl=1
2 | Toppling Spell | Force spells knock the target prone. Pairs with [[Magic Missile]]. | lvl=1
2 | Bouncing Spell | A single-target spell that fails can bounce to another foe. | lvl=1
2 | Sickening Spell | Damage spells sicken. | lvl=1
2 | Ectoplasmic Spell | Spells affect incorporeal creatures fully. On the Ectoplasm feat list. | lvl=1
1 | Widen Spell | Double area for +3 levels. On the Orc feat list. | lvl=1
''', title='Metamagic feats')
    c.rated('feat', f'''
5 | Improved Initiative | +4 initiative: act before foes and control the fight. On many bloodline feat lists. | lvl=1
4 | Spell Focus | +1 DC for one school; also the gate to [[Augment Summoning]]. | lvl=1
4 | Expanded Arcana | One more spell known, or two at least one level below your highest. The fix for the sorcerer's biggest weakness. | lvl=1
4 | Augment Summoning | +4 Str and Con for your summons. Spell Focus (conjuration). On the Abyssal and Vestige feat lists. | lvl=1
3 | Greater Spell Focus | +1 more DC in the same school. | lvl=1
3 | Superior Summoning | One more creature when you summon more than one. Caster level 3rd. | lvl=3
3 | Spell Penetration | +2 to beat spell resistance; Greater Spell Penetration adds +2 more. | lvl=1
3 | Hidden Frontier Tattoo | +1 caster level in one school you have Spell Focus in. Free for the [[Tattooed Sorcerer]]. | lvl=1
3 | Spell Perfection | Double the bonuses of feats on one spell and add one metamagic free. Spellcraft 15 ranks and three metamagic feats. | lvl=15
3 | Preferred Spell | Apply metamagic to one chosen spell without the longer casting time. Spellcraft 5 ranks and Heighten Spell. | lvl=5
3 | Eldritch Heritage | A second bloodline's 1st-level power at your level –2. Needs Cha 13 and Skill Focus in that bloodline's class skill. Mostly for non-sorcerers; Improved Eldritch Heritage (11th) adds a 3rd or 9th-level power. | lvl=3
3 | Combat Casting | +4 to cast defensively. For a melee sorcerer. | lvl=1
2 | Elemental Focus | +1 DC for one energy type. | lvl=1; eitr=2:Same feat under EitR, now in the Core tree.
2 | Spell Specialization | +2 caster level with one spell. Needs Int 13, which many sorcerers lack. | lvl=5
2 | Arcane Blast | Turn a spare slot into a ray (2d6 plus 1d6 per spell level). Caster level 10th. Deep slots make this better for you than for a wizard. | lvl=10
2 | Uncanny Concentration | No checks for violent motion or weather, +2 on others. Combat Casting first. | lvl=1
2 | Improved Familiar | A stronger familiar, if your Arcane bond or archetype gave you one. | lvl=7
2 | Ancient Draconic | +1 to beat spell resistance with verbal spells. Speaks Draconic, caster level 5th. | lvl=5
1 | Eschew Materials | You already have it. |
''', title='Spellcasting and bloodline feats')
    c.rated('feat', f'''
4 | Craft Wondrous Item | Half price on your headband, cloak and belt. Caster level 3rd. | lvl=3; ask={ask["crafting"]}
3 | Craft Wand | Wands of the spells you don't know, at half price. Caster level 5th. | lvl=5; ask={ask["crafting"]}
3 | Forge Ring | Rings at half price. Caster level 7th. | lvl=7; ask={ask["crafting"]}
3 | Craft Rod | Metamagic rods at half price. Caster level 9th. | lvl=9; ask={ask["crafting"]}
2 | Scribe Scroll | Scrolls of the spells you don't know. On the Arcane feat list. | lvl=1; ask={ask["crafting"]}
''', title='Item creation feats')
    c.rated('feat', '''
4 | Toughness | +3 hp, +1 per Hit Die beyond 3. A real defence for a d6 caster. | lvl=1
3 | Great Fortitude | +2 Fortitude, your weakest save. On several bloodline lists. | lvl=1
2 | Lightning Reflexes | +2 Reflex. | lvl=1
2 | Iron Will | +2 Will. A crossblooded sorcerer wants it to offset the –2. | lvl=1
2 | Dodge | +1 dodge AC. For the melee paths. | lvl=1; eitr=2:Merged with Mobility into one feat under EitR.
''', title='Defence feats')
    c.rated('feat', '''
3 | Point-Blank Shot | +1 ray attack and damage within 30 ft. Rays count as weapons (official FAQ). | lvl=1; eitr=3:Under EitR it needs Precise Shot first.
3 | Precise Shot | No –4 for firing rays into melee. | lvl=1; eitr=4:No prerequisite under EitR: take it first.
3 | Weapon Focus | +1 attack with rays, or with your claws. BAB +1. | lvl=3; eitr=5:Covers a whole weapon group under EitR.
''', title='Ray feats')
    c.rated('feat', f'''
4 | Arcane Strike | Swift action: +1 damage (more at higher caster levels) and your attacks count as magic. Works with claws. | lvl=1
4 | Power Attack | Trade attack for damage. Str 13, BAB +1. On the Abyssal, Draconic and Orc feat lists. | lvl=3; eitr=X:Removed. Risky Strike gives the same numbers free from BAB +1.
3 | Improved Natural Attack | Claws deal damage as one size larger. BAB +4. | lvl=9
3 | Eldritch Claws | Claws count as magic and silver. Str 15, BAB +6. | lvl=13
2 | Martial Weapon Proficiency | One martial weapon for a weapon gish. | lvl=1; eitr=2:Removed under EitR: Weapon Proficiency picks a whole group.
2 | Arcane Armor Training | –10% spell failure in armor as a swift action. Needs Light Armor Proficiency first. On the Rakshasa feat list with Light Armor Proficiency. | lvl=3
2 | Combat Reflexes | More attacks of opportunity once you have reach. | lvl=1
''', title='Melee feats (claw and gish paths)')
    c.h('Feat plans, 1st to 20th level')
    c.p('Three general plans. Each Build Path in [[ch:build-paths]] has its own level table. Feats at odd levels; bloodline feats at 7th, 13th and 19th '
        '(marked "bloodline feat", from that bloodline\'s list). A human adds one more feat at 1st.', 'small')
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='Check bloodline feats against your own bloodline\'s list: the plan names a feat from the bloodline in its column header. Selective Spell needs '
                 'Spellcraft 10 ranks; Spell Perfection needs Spellcraft 15 and three metamagic feats.')
