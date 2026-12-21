"""Arcanist tome: arcanist feats, metamagic, feats by role, and feat plans 1 to 20.

Prerequisites were checked against each feat's record and text in builder-ref. Lvl is the earliest single-class arcanist level that meets
the prerequisites (1/2 BAB: +1 at 2nd, +2 at 4th, +6 at 12th; caster level equals arcanist level; 1st-level spells at 1st, 2nd at 4th, 3rd
at 6th, 4th at 8th, 5th at 10th). An arcanist has no bonus feats of her own: feats come at odd levels, a human adds one at 1st, and the
metamagic knowledge and item crafting exploits give bonus feats (marked "(bonus ...)" in the plans). EitR notes come from The Elephant in
the Room (Table 1-1, Appendices I and II).
"""

PLAN_COLUMNS = ['Controller (no archetype)', 'Exploit blaster (Elemental Master)', 'Blade adept (rapier)']
# Feats at every odd level; a human adds a feat at 1st (the second feat shown at 1st).
PLANS = [
    ('1', 'Expanded Preparation · Improved Initiative (human)', 'Point-Blank Shot · Precise Shot (human)',
     'Weapon Finesse · Arcane Strike (human)'),
    ('3', 'Spell Focus (conjuration)', 'Extra Reservoir', 'Combat Casting'),
    ('5', 'Expanded Preparation', 'Improved Initiative', 'Weapon Focus (rapier)'),
    ('7', 'Persistent Spell', 'Expanded Preparation', 'Expanded Preparation'),
    ('9', 'Quicken Spell', 'Toughness', 'Toughness'),
    ('11', 'Greater Spell Focus (conjuration)', 'Extra Arcanist Exploit', 'Improved Initiative'),
    ('13', 'Dazing Spell', 'Quicken Spell', 'Quicken Spell'),
    ('15', 'Spell Penetration', 'Extra Reservoir', 'Extra Arcanist Exploit'),
    ('17', 'Expanded Preparation', 'Spell Penetration', 'Spell Penetration'),
    ('19', 'Spell Perfection', 'Extra Arcanist Exploit', 'Extra Reservoir'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Arcanist feats, metamagic, then feats by role; feat plans to 20th', key='feats')
    c.bottom('[[Expanded Preparation]] is the arcanist\'s best feat: more spells prepared is more choice for every slot. Then the metamagic you '
             'will use most ([[Persistent Spell]], [[Quicken Spell]], [[Dazing Spell]]), [[Improved Initiative]] and [[Spell Focus]] in your '
             'main school. [[Extra Arcanist Exploit]] and [[Extra Reservoir]] are good once your exploits carry your build. The metamagic '
             'knowledge and item crafting exploits hand out feats too.')
    c.p(f'Lvl is the earliest arcanist level whose BAB, caster level, skill ranks and earlier feats meet the prerequisites (ability scores aside). '
        f'Spell Mastery and Expanded Arcana are Ask Your GM #{ask["mastery"]}.', 'small')
    c.rated('feat', f'''
5 | Expanded Preparation | One more spell prepared of your highest level when you take it, or two of a lower level. Up to three times. Prepared counts are the arcanist\'s bottleneck; this fixes it. | lvl=1
4 | Extra Arcanist Exploit | One more exploit. Take it as often as you like. For an exploit-heavy build, or to get Quick Study and Arcane Barrier both early. | lvl=1
3 | Extra Reservoir | +3 points a day and +3 to the reservoir\'s cap. Stacks. For a blaster or an exploit user who runs dry. | lvl=1
2 | Eldritch Aid | A standard action and a spent slot: an ally\'s next instantaneous spell gets +2 caster level (+4 if your slot is twice its level). An arcanist can take it as an exploit. | lvl=1
2 | Spell Mastery | Prepare a few spells without your book. Needs 1st-level wizard: only the [[Hidden Jungle Academy Initiate]] gets it (free at 5th), or a GM who allows it. | lvl=5; bonus=Hidden Jungle Academy Initiate; ask={ask["mastery"]}
1 | Expanded Arcana | Two more spells known. It needs a class with a limited list of spells known; an arcanist knows any number, so most GMs say no. | lvl=1; ask={ask["mastery"]}
''', title='Arcanist feats', sort=True)
    c.rated('feat', '''
5 | Quicken Spell | +4 levels: a swift-action spell beside your standard one. Added as you cast it is still a swift action (official FAQ). A quickened [[Glitterdust]] from 12th (6th-level slot). | lvl=1
4 | Persistent Spell | +2 levels: a foe who saves must save again. The controller\'s answer to high saves. | lvl=1
4 | Dazing Spell | +3 levels: a damage spell dazes for rounds equal to its level on a failed save. Turns a blast into control. | lvl=1
3 | Extend Spell | +1 level: double duration. Extended [[Haste]] or [[Mirror Image]]. | lvl=1
3 | Selective Spell | +1 level: leave allies out of an instantaneous area spell (official FAQ: instantaneous only). Spellcraft 10 ranks. | lvl=10
3 | Empower Spell | +2 levels: +50% to variable numbers, including the bonus on cure spells (official FAQ). For a blaster or a white mage. | lvl=1
3 | Intensified Spell | +1 level: a damage spell\'s dice cap rises by 5 levels. [[Shocking Grasp]] and [[Fireball]] keep growing. | lvl=1
3 | Spell Perfection | One spell gets one metamagic for free, and doubles your Spell Focus bonuses on it. Spellcraft 15 ranks and three metamagic feats. | lvl=15
2 | Maximize Spell | +3 levels: maximum numbers. Empower is usually better. | lvl=1
2 | Heighten Spell | Cast a spell as a higher level. The official FAQ says a spontaneous caster pays the longer casting time; prepare it heightened instead. | lvl=1
2 | Widen Spell | +3 levels: double an area. Does nothing to lines (official FAQ). | lvl=1
2 | Silent Spell | +1 level: no verbal component. For silence and grapples. | lvl=1
2 | Still Spell | +1 level: no somatic component. Cast while bound. | lvl=1
2 | Reach Spell | +1 level a step: a touch spell at close range. | lvl=1
2 | Bouncing Spell | +1 level: a single-target spell that fails on one foe jumps to another. | lvl=1
2 | Toppling Spell | +1 level: force spells knock foes prone. For force spells such as [[Magic Missile]]. | lvl=1
1 | Elemental Spell | +1 level: change a spell\'s energy type. A blood arcanist with the elemental bloodline does it free. | lvl=1; eitr=3:No level increase under EitR.
1 | Enlarge Spell | +1 level: double range. Rarely worth it. | lvl=1
''', title='Metamagic', sort=True)
    c.rated('feat', f'''
4 | Improved Initiative | +4 initiative. A controller wins by casting first. | lvl=1
3 | Spell Focus | +1 DC in one school. Conjuration or enchantment for a controller; needed for Augment Summoning. | lvl=1
2 | Greater Spell Focus | Another +1 DC in that school. | lvl=1
3 | Spell Penetration | +2 on caster level checks against spell resistance. Points on caster level do the same job early. | lvl=1
3 | Greater Spell Penetration | Another +2. | lvl=1
3 | Toughness | +3 hit points, +1 per Hit Die past 3rd. | lvl=1
4 | Augment Summoning | Summons get +4 Str and Con. Works on the occultist\'s conjurer\'s focus: the official FAQ says spell-like summons count. Needs Spell Focus (conjuration). | lvl=1
3 | Superior Summoning | One more creature when you summon more than one. Caster level 3. | lvl=3
2 | Combat Casting | +4 on concentration to cast defensively. For a blade adept or a caster who gets caught. | lvl=1
2 | Spell Specialization | +2 caster level with one spell, changed as you level. Needs Int 13 and Spell Focus. | lvl=1
2 | Hidden Frontier Tattoo | +1 caster level in one school. Needs Spell Focus. | lvl=1
2 | Improved Familiar | A better familiar for the familiar exploit or an unlettered arcanist. | lvl=7
2 | Iron Will | +2 Will. | lvl=1
2 | Lightning Reflexes | +2 Reflex. | lvl=1
2 | Great Fortitude | +2 Fortitude, your weak save. | lvl=1
1 | Eschew Materials | No cheap material components. A spell component pouch does the job. | lvl=1
1 | Scholar | +2 on two Knowledge skills. A prerequisite for the Hidden Jungle Academy arcanist prestige class. | lvl=1
1 | Psychic Sensitivity | Occult skill unlocks. The Harrowed Society student gets it free. | lvl=1
1 | Eye of the Hidden Arcane Lord | An eldritch eye for magic sight; the gate to the third eye exploit. Knowledge (arcana) 4 ranks. | lvl=4
''', title='Spellcasting and general feats', sort=True)
    c.rated('feat', '''
4 | Craft Wondrous Item | Your headband, cloak and belt at half price. Caster level 3. The item crafting exploit can give it. | lvl=3
3 | Scribe Scroll | Scrolls of the narrow spells you don\'t want to prepare. | lvl=1
3 | Craft Wand | Wands of [[Mage Armor]], [[Shield]] or [[Infernal Healing]]. Caster level 5. | lvl=5
2 | Forge Ring | Rings of protection and a ring of wizardry. Caster level 7. | lvl=7
2 | Craft Rod | Metamagic rods. Caster level 9. | lvl=9
2 | Craft Staff | Staves (and, with consume magic items, staves you can drain). Caster level 11. | lvl=11
1 | Craft Magic Arms and Armor | Only for a blade adept. Caster level 5. | lvl=5
1 | Brew Potion | Potions of spells of 3rd level or lower. | lvl=3
''', title='Item creation', sort=True)
    c.rated('feat', '''
3 | Weapon Finesse | Dex to hit with light weapons, rapiers and the like. The blade adept can take it as an exploit. | lvl=1; eitr=X:Removed. Finesse weapons use Dex to hit with no feat.
3 | Arcane Strike | A swift action: +1 weapon damage (+1 per five caster levels) and magic for DR. The blade adept can take it as an exploit. | lvl=1
3 | Weapon Focus | +1 attack with one weapon; name it: Weapon Focus (rapier). BAB +1. A blade adept\'s gate to the Weapon Specialization exploit. | lvl=2; eitr=3:Covers a whole weapon group.
2 | Point-Blank Shot | +1 attack and damage within 30 ft., rays and exploit blasts included. | lvl=1; eitr=2:Needs Precise Shot first.
2 | Precise Shot | No –4 for shooting into melee, for rays and ranged touch blasts. | lvl=1; eitr=3:No prerequisite.
1 | Dodge | +1 dodge AC. Not worth a feat for a caster. | lvl=1; eitr=2:Merged with Mobility.
''', title='Combat feats (blade adept and blaster)', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='An arcanist gets a feat at odd levels; a human adds one at 1st. Checked: Weapon Focus needs BAB +1 (2nd, so the 3rd or 5th-level '
                 'feat); Selective Spell Spellcraft 10 ranks; Spell Perfection Spellcraft 15 ranks and three metamagic feats; Superior '
                 'Summoning caster level 3. Expanded Preparation can be taken three times. A non-human drops the second 1st-level feat. Under '
                 'EitR, drop Weapon Finesse and take Precise Shot before Point-Blank Shot (see [[ch:the-elephant-in-the-room]]).')
