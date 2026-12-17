"""Summoner tome: summoner feats, feats for you by role, feats for the eidolon, and feat plans 1 to 20.

Prerequisites were checked against each feat's record and text in builder-ref. Lvl on your feats is the earliest single-class summoner level that
meets them with 3/4 BAB (BAB +1 at 2nd, +3 at 4th, +6 at 8th, +9 at 12th) and a feat at odd levels; the build fills in what it can work out.
Eidolon feats (kind efeat) use the eidolon's BAB, which equals its Hit Dice: Lvl there is the summoner level at which the eidolon first meets
the feat (eidolon BAB +1 at summoner 1st, +4 at 5th, +5 at 6th, +6 at 7th, +8 at 10th). EitR notes come from The Elephant in the Room.
"""

PLAN_COLUMNS = ['Eidolon striker', 'Summoning specialist', 'Controller']
# A summoner gets a feat at every odd level; a human adds one at 1st (the second feat shown at 1st).
PLANS = [
    ('1', 'Extra Evolution · Improved Initiative (human)', 'Spell Focus (conjuration) · Augment Summoning (human)',
     'Spell Focus (conjuration) · Improved Initiative (human)'),
    ('3', 'Resilient Eidolon', 'Superior Summoning', 'Extend Spell'),
    ('5', 'Extend Spell', 'Extra Summons', 'Extra Evolution'),
    ('7', 'Toughness', 'Evolved Summoned Monster', 'Greater Spell Focus (conjuration)'),
    ('9', 'Combat Casting', 'Improved Initiative', 'Spell Penetration'),
    ('11', 'Improved Share Spells', 'Extra Summons', 'Selective Spell'),
    ('13', 'Defending Eidolon', 'Resilient Eidolon', 'Persistent Spell'),
    ('15', 'Quicken Spell', 'Extra Summons', 'Quicken Spell'),
    ('17', 'Great Fortitude', 'Toughness', 'Greater Spell Penetration'),
    ('19', 'Spell Penetration', 'Greater Spell Focus (conjuration)', 'Toughness'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Summoner feats, feats for you, feats for the eidolon; feat plans to 20th', key='feats')
    c.bottom('Your 1st-level feat is [[Extra Evolution]] (one more point on a 1-point Unchained pool is a 100% increase) or [[Spell Focus]] '
             '(conjuration) for [[Augment Summoning]]. [[Resilient Eidolon]] keeps the eidolon fighting for rounds after you drop. The eidolon\'s '
             'own first feat is [[Power Attack]]: its BAB is +1 at your 1st level, so it qualifies even though you don\'t. Your feats are few, '
             'so skip combat feats for yourself.')
    c.p(f'Lvl on your feats is the earliest summoner level whose BAB, caster level, skill ranks and earlier feats meet the prerequisites (ability '
        f'scores aside). [[Extra Evolution]] can be taken once at 1st and again at 5th, 10th, 15th and 20th; [[Extra Summons]] once per five summoner '
        f'levels. Feats that EitR removes are Ask Your GM #{ask["eitr"]}.', 'small')
    c.rated('feat', '''
5 | Extra Evolution | +1 evolution point; again at 5th, 10th, 15th and 20th. The best feat for any eidolon build. | lvl=1
4 | Resilient Eidolon | If you fall unconscious, sleep or die, the eidolon stays for rounds equal to your level instead of vanishing at once. | lvl=1
4 | Augment Summoning | +4 Str and Con for every summoned creature. Needs Spell Focus (conjuration). | lvl=1
3 | Superior Summoning | One more creature whenever a summon conjures more than one. Caster level 3. | lvl=3
3 | Extra Summons | One more use of summon monster a day; once per five summoner levels. | lvl=5
3 | Eidolon Mount | The eidolon becomes a combat-trained mount; a biped can shift to a rideable quadruped or serpentine form one size larger than you. | lvl=1
3 | Evolved Summoned Monster | Each summoned creature gains a 1-point evolution (not pounce or reach). Needs Augment Summoning and Spell Focus (conjuration). |
3 | Defending Eidolon | While adjacent to the eidolon, it can take –1 on attacks for +1 dodge AC for you (more as its BAB rises). Shield ally (4th). | lvl=4
3 | Improved Share Spells | Your non-instantaneous spells on yourself also affect the eidolon. Spellcraft 10 ranks. | lvl=10
2 | Tempting Bargain | Unchained: an eidolon of any alignment, regardless of yours. Opens a demon or protean to a lawful summoner. | lvl=1
2 | Summoner's Call | +2 enhancement to the eidolon's Str, Dex or Con for 10 minutes after the summoning ritual. Rarely matters, since the eidolon stays out all day. | lvl=1
2 | Vigilant Eidolon | +4 Perception (+8 with 10 ranks) while the eidolon is within your reach. | lvl=1
2 | Focused Eidolon | +4 on concentration checks while adjacent to the eidolon. Shield ally (4th). | lvl=4
2 | Expanded Summon Monster | Two more creatures on each summon monster list. | lvl=1
2 | Versatile Summon Monster | Summon with aerial, aqueous, chthonic, dark, fiery or primordial templates instead of celestial or fiendish. Knowledge (arcana) and Knowledge (planes) 1 rank. | lvl=1
2 | Improved Spell Sharing | Teamwork (the eidolon needs it too): split a spell's duration between you and the adjacent eidolon. | lvl=1
2 | Share Healing | Teamwork (the eidolon needs it too): healing on you also heals the adjacent eidolon. | lvl=1
1 | Sense Link | +4 Perception while sharing the eidolon's senses. | lvl=2
''', title='Summoner and eidolon feats', sort=True)
    c.rated('feat', '''
4 | Improved Initiative | +4 initiative: your round-1 buff or control spell goes first. | lvl=1
4 | Extend Spell | Twice the duration: an extended haste or heroism. A spontaneous caster's metamagic takes longer to cast, so extend before the fight. | lvl=1
4 | Spell Focus | +1 DC in one school. Conjuration, for Augment Summoning and your clouds (stinking cloud, acid fog and the pits are conjurations). | lvl=1
3 | Combat Casting | +4 concentration when casting defensively. | lvl=1
3 | Toughness | +3 hit points, +1 per Hit Die past 3rd. You are the eidolon's weak point. | lvl=1
3 | Selective Spell | Exclude targets from an area spell: stinking cloud or cloudkill on top of the eidolon. Spellcraft 10 ranks. | lvl=10
3 | Greater Spell Focus | Another +1 DC in the same school. | lvl=1
3 | Spell Penetration | +2 to beat spell resistance; many outsiders have it. | lvl=1
3 | Quicken Spell | A swift-action spell for +4 levels: a quickened 2nd-level spell (glitterdust) from 16th. | lvl=1
2 | Persistent Spell | Foes must save twice. +2 levels. | lvl=1
2 | Reach Spell | A touch spell (rejuvenate eidolon) at close range for +1 level. | lvl=1
2 | Greater Spell Penetration | Another +2 against spell resistance. | lvl=1
2 | Great Fortitude | +2 Fortitude, your weak save. | lvl=1
2 | Lightning Reflexes | +2 Reflex, your other weak save. | lvl=1
2 | Mounted Combat | Ride check to negate a hit on your mount. For a rider on a mount eidolon. Ride 1 rank. | lvl=1
2 | Craft Wondrous Item | Your own cloak, headband and belt at half price. Caster level 3. | lvl=3
2 | Craft Wand | Wands of lesser rejuvenate eidolon. Caster level 5. | lvl=5
1 | Dodge | +1 AC. | lvl=1; eitr=2:Merged with Mobility.
''', title='Feats for you', sort=True)
    c.h('Feats for the eidolon')
    c.p('The eidolon gains feats with its Hit Dice (1 at your 1st level, 2 at 3rd, 3 at 6th, 4 at 9th, 5 at 11th, 6 at 14th, 7 at 17th, 8 at 19th). '
        'They are set once chosen; a feat whose prerequisite an evolution supplies stops working if you rebuild the evolution away. Lvl is the '
        'summoner level at which the eidolon\'s BAB meets the feat. It gains Multiattack free at 9th with three or more natural attacks.', 'small')
    c.rated('efeat', f'''
5 | Power Attack | –1 attack for +2 damage (half that on secondary natural attacks), more every 4 BAB. Eidolon BAB +1 at your 1st level. | lvl=1; db=Power Attack; eitr=X:Removed. Risky Strike is free at BAB +1 and works with primary natural attacks.
4 | Improved Natural Attack | One natural attack's damage rises a step. Eidolon BAB +4 (your 5th). | lvl=5; db=Improved Natural Attack
4 | Weapon Focus | +1 attack with one natural attack or weapon: Weapon Focus (claw) or (glaive). | lvl=1; db=Weapon Focus; eitr=3:Covers a whole weapon group.
4 | Combat Reflexes | More attacks of opportunity, for a reach eidolon. | lvl=1; db=Combat Reflexes
3 | Furious Focus | No Power Attack penalty on the first attack of the round, but only with a two-handed weapon (or one held in two hands), so never for natural attacks: the glaive, greataxe or longspear eidolon. Needs Str 13 and Power Attack. | lvl=1; db=Furious Focus
3 | Bodyguard | Use an attack of opportunity to aid an adjacent ally's AC (you, for a start). Needs Combat Reflexes. | lvl=1; db=Bodyguard
3 | Toughness | +3 hit points, more past 3 Hit Dice. | lvl=1; db=Toughness
3 | Multiattack | Secondary natural attacks at –2 instead of –5. Free at 9th; take it earlier if you have three natural attacks and several are secondary. | lvl=1; db=Multiattack
3 | Lunge | +5 ft. reach for –2 AC. Eidolon BAB +6 (your 7th). | lvl=7; db=Lunge
3 | Combat Patrol | Threaten a much larger area. Needs Combat Reflexes, Mobility (so Dodge first) and BAB +5 (your 6th). | lvl=6; db=Combat Patrol
3 | Iron Will | +2 Will, the eidolon's bad save on most forms. | lvl=1; db=Iron Will
2 | Improved Initiative | +4 initiative. | lvl=1; db=Improved Initiative
2 | Flyby Attack | Move, attack and keep moving while flying. Needs a fly speed. | lvl=5; db=Flyby Attack
2 | Vital Strike | Double weapon dice on a single attack. BAB +6. A weapon eidolon that moves a lot. | lvl=7; db=Vital Strike
2 | Cleave | An extra attack on an adjacent foe after a hit. Needs Power Attack. | lvl=1; db=Cleave
2 | Improved Critical | Double a weapon's threat range. BAB +8 (your 10th). For a weapon eidolon. | lvl=10; db=Improved Critical
2 | Ability Focus | +2 DC on one special attack: breath weapon, poison or frightful presence. | lvl=9; db=Ability Focus
2 | In Harm's Way | Take the hit for the ally you guard with Bodyguard. | lvl=6; db=In Harm's Way
2 | Mobility | +4 AC against attacks of opportunity for moving. Needs Dodge and Dex 13; the step before Combat Patrol. | lvl=1; db=Mobility; eitr=2:Merged with Dodge.
1 | Hover | Hover without Fly checks. | lvl=5; db=Hover
''', title='Eidolon feats', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='Your own feats only (a summoner gets one at each odd level; a human adds one at 1st). Checked: Augment Summoning needs Spell Focus '
                 '(conjuration); Superior Summoning caster level 3; Extra Summons once per five summoner levels (5th, 10th, 15th); Evolved Summoned '
                 'Monster needs Augment Summoning; Improved Share Spells and Selective Spell need Spellcraft 10 ranks (10th); Extra Evolution once '
                 'at 1st to 4th and again from 5th; Defending Eidolon needs shield ally (4th). A non-human drops the second 1st-level feat. The '
                 'eidolon\'s own feats go: Power Attack, then Weapon Focus (Furious Focus only for a two-handed weapon), Improved Natural Attack at 6th, Lunge or Combat '
                 'Reflexes for reach.')
