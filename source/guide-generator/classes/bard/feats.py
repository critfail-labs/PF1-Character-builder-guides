"""Bard tome: feats by role and feat plans 1 to 20."""

PLAN_COLUMNS = ['Maestro (sample build)', 'Enchanter', 'Dervish (melee)', 'Archer']
PLANS = [
    ('1', 'Lingering Performance · Spell Focus (enchantment) (race)', 'Spell Focus (enchantment) · Lingering Performance (race)',
     'Weapon Finesse · Lingering Performance (race)', 'Point-Blank Shot · Precise Shot (race)'),
    ('3', 'Improved Initiative', 'Improved Initiative', 'Weapon Focus (scimitar)', 'Rapid Shot'),
    ('5', 'Craft Wondrous Item', 'Greater Spell Focus (enchantment)', 'Fencing Grace or Arcane Strike', 'Lingering Performance'),
    ('7', 'Greater Spell Focus (enchantment)', 'Persistent Spell', 'Combat Reflexes', 'Deadly Aim'),
    ('9', 'Toughness', 'Craft Wondrous Item', 'Improved Initiative', 'Improved Initiative'),
    ('11', 'Discordant Voice', 'Discordant Voice', 'Discordant Voice', 'Discordant Voice'),
    ('13', 'Spell Penetration', 'Spell Penetration', 'Dodge', 'Manyshot'),
    ('15', 'Greater Spell Penetration', 'Heighten Spell', 'Toughness', 'Toughness'),
    ('17', 'Quicken Spell', 'Greater Spell Penetration', 'Improved Critical', 'Improved Critical'),
    ('19', 'Persistent Spell', 'Quicken Spell', 'Greater Spell Focus (enchantment)', 'Clustered Shots'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Performance, spellcasting, combat, defence and teamwork', key='feats')
    c.bottom('Every bard takes [[Lingering Performance]] at 1st and [[Discordant Voice]] when it opens at 10 Perform ranks. '
             '[[Improved Initiative]] and [[Spell Focus]] (enchantment) come next for a caster; a melee or archer bard spends the rest on its weapon. '
             'A bard gets no bonus feats, so every pick counts.')
    c.rated('feat', '''
5 | Lingering Performance | Bonuses last 2 rounds after you stop: one round of performance covers three. Take it at 1st. |
5 | Discordant Voice | While you perform a spell-like or supernatural effect, allies within 30 ft. deal +1d6 sonic damage on weapon hits. Needs Perform (oratory or sing) 10 ranks. | lvl=10
4 | Improved Dirge of Doom | Dirge reaches 60 ft., and foes already shaken by another effect become frightened. | lvl=8
3 | Greater Dirge of Doom | Dirge lingers 2 rounds after a foe leaves; already-shaken foes become frightened, frightened foes panicked. | lvl=8
4 | Spellsong | Hide spellcasting inside a performance, or maintain a concentration spell with your performance. Cha 13. |
3 | Harmonic Spell | Casting a spell while you maintain a performance keeps the performance going that round without spending a round. |
3 | Inspiring Mentor | Inspire competence affects every ally within 30 ft. who uses the chosen skill. Cha 13. | lvl=3
3 | Extra Performance | 6 more rounds a day; stacks. Rarely needed with Lingering Performance. |
3 | Wind Song | Three times a day, project a wind-instrument performance from a point you can see. Perform (wind) 5 ranks. | lvl=5
3 | Intimidating Performance | When you start a performance as a move or swift action, demoralize a foe with Perform as a standard action. | lvl=7
2 | Inspired by Fear | Allies in your dirge get +4 morale on saves against fear. | lvl=8
2 | Introspective Performance | Bonuses improve when you are the only creature a party-wide performance affects. A Hidden Sun Goddess Dervish already doubles them on itself. |
2 | Charming Performance | Use Perform instead of Diplomacy to improve an NPC's attitude. Versatile performance (oratory) already does most of this. |
2 | Harmonic Sage | Inside an artificial structure, a DC 15 Knowledge (engineering) check boosts your performance. | lvl=5
2 | Master Performer | +1 to every bonus your performances grant allies. A Hidden Name 149 Academy faction feat that needs Extra Performance. |
2 | Grand Master Performer | Another +1 on performance bonuses. Same faction; bard level 8. | lvl=8
2 | Verbose Performer | Doubles performance ranges. Same faction; bard level 8. | lvl=8
2 | Fey Performance | Spend an extra round to add nature's sights and sounds to a performance. |
2 | Battle Singer | Goblin bards: allies who speak Goblin add your inspire courage bonus to all saves. |
2 | Leaf Singer | Elf or half-elf: audible performances double their range in forests; +2 DC against fey. |
1 | Silent Performer | Audible performances as visual ones, at four times the round cost. Faction feat. | lvl=12
''', title='Performance feats', sort=True)
    c.rated('feat', '''
5 | Spell Focus | +1 DC for one school. Enchantment: [[Hideous Laughter]], [[Hold Person]], [[Confusion]], [[Hold Monster]], [[Irresistible Dance]]. |
4 | Greater Spell Focus | +1 more in the same school. |
4 | Craft Wondrous Item | Half price on headband, belt, cloak and more. Worth about 20,000 gp in the sample build at 12th. | lvl=3
4 | Persistent Spell | Targets must save twice. +2 levels; on a spontaneous caster a metamagic spell takes a full-round action. |
3 | Extend Spell | Double duration for +1 level. A lesser rod of extend metamagic does the job without a feat. |
3 | Heighten Spell | Raise a spell's level for its DC and to beat level-based defences. A spontaneous caster casts it as a full-round action. |
3 | Selective Spell | Exclude allies from an instantaneous area spell. Needs Spellcraft 10 ranks. | lvl=10
3 | Versatile Spontaneity | Each day, prepare one spell you do not know from a scroll or spellbook in a slot one level higher. Int or Wis 13. | lvl=4
3 | Knowledgeable Spellcaster | Identify a creature with Knowledge to gain a bonus on caster level checks against it. Caster level 7. | lvl=7
2 | Expanded Arcana | One more spell known (two if lower than your highest level). Useful early, when spells known are scarce. |
2 | Quicken Spell | +4 levels on a 6th-level caster is steep. Use a lesser rod of quicken metamagic instead. |
2 | Encouraging Spell | +1 to a spell's morale bonuses for +1 level. Cha 13 and Diplomacy 6 ranks. | lvl=6
2 | Spell Penetration | +2 on caster level checks against spell resistance. Only if your campaign has many spell-resistant foes. |
2 | Greater Spell Penetration | Another +2. |
2 | Combat Casting | +4 to cast defensively. Most bards stay out of reach; the melee bard wants it. |
2 | Eldritch Heritage | A sorcerer bloodline power (Arcane or Fey are good). Needs Skill Focus in the bloodline's skill. | lvl=3
2 | Scribe Scroll | Cheap scrolls; a bard rarely needs it. |
1 | Silent Spell | The feat says bard spells cannot be enhanced by it. |
''', title='Spellcasting and item feats', sort=True)
    c.rated('feat', f'''
4 | Improved Initiative | +4 initiative. Your performance and [[Haste]] land before allies act. |
4 | Weapon Finesse | Dex to attack with light weapons, the rapier and the whip. | eitr=X:Removed under EitR: finesse weapons always use Dex to hit. Feats that need it (Dervish Dance, Fencing Grace) need a ruling (Ask Your GM #{ask["eitr"]}).
4 | Dervish Dance | Dex to attack and damage with a one-handed scimitar. Needs Weapon Finesse and Perform (dance) 2 ranks. Free for the Hidden Sun Goddess Dervish. | lvl=2; eitr=4:Its Weapon Finesse prerequisite is gone under EitR. The usual ruling is that it is met (Ask Your GM #{ask["eitr"]}).
4 | Fencing Grace | Dex to damage with a one-handed rapier. Needs Weapon Finesse and Weapon Focus (rapier). | eitr=4:Its Weapon Finesse prerequisite is gone under EitR. The usual ruling is that it is met (Ask Your GM #{ask["eitr"]}).
3 | Slashing Grace | Dex to damage with one light or one-handed slashing weapon, such as the longsword. Needs Weapon Finesse and Weapon Focus. | eitr=3:As Fencing Grace (Ask Your GM #{ask["eitr"]}).
3 | Arcane Strike | Swift action: +1 damage (more at higher caster levels) and your weapons count as magic. Free for the Arcane Duelist. |
3 | Weapon Focus | +1 attack with one weapon; the gate to the Grace feats and Dazzling Display. |
3 | Point-Blank Shot | +1 attack and damage within 30 ft. The start of the archery chain. | eitr=3:EitR's feat table says it needs Precise Shot, but Appendix IV says it is removed (Ask Your GM #{ask["eitr"]}).
4 | Precise Shot | No –4 for shooting into melee. | eitr=4:No prerequisite under EitR.
3 | Rapid Shot | One extra arrow per full attack. |
3 | Deadly Aim | Trade attack for damage at range. | eitr=X:Removed under EitR: Risky Strike is a free option at BAB +1.
3 | Manyshot | Two arrows with the first attack of a full attack. BAB +6. | lvl=8
3 | Combat Reflexes | More attacks of opportunity; with [[Song of Hidden Lost Kingdom (Oratory, Sing)|Song of Hidden Lost Kingdom]] or a reach weapon. |
2 | Dazzling Display | Demoralize all foes within 30 ft. as a full-round action. Needs Weapon Focus. |
2 | Shatter Defenses | Shaken or frightened foes you hit become flat-footed. Pairs with dirge of doom, but a long chain. BAB +6. | lvl=8
2 | Battle Cry | Swift action, Cha bonus times a day: allies gain a +1 morale bonus on attacks. Perform (act, oratory or sing) 5 ranks. | lvl=5
2 | Diva Style | Feint with Perform when you start a performance. Cha 13. |
2 | Dodge | +1 dodge AC. | eitr=2:Dodge and Mobility are one feat under EitR.
1 | Power Attack | A dump-Strength bard gets little from it. | eitr=X:Removed under EitR: Risky Strike is a free option at BAB +1.
1 | Combat Expertise | Only as a prerequisite. | eitr=X:Removed under EitR: Defensive Stance is a free option at BAB +1.
''', title='Combat feats', sort=True)
    c.rated('feat', '''
3 | Toughness | +3 hit points, +1 per Hit Die past 3. A d8 class with a weak Fortitude needs it. |
3 | Noble Scion | Must be taken at 1st. Scion of the Arts adds performance rounds and Perform; Scion of War adds Cha to initiative. Check the full text for each scion. |
3 | Great Fortitude | +2 on your weak save. |
2 | Skill Focus | +3 on one skill (+6 at 10 ranks). The gate to Eldritch Heritage. |
2 | Iron Will | +2 Will. Your Will is already good. |
2 | Lightning Reflexes | +2 Reflex. Already good. |
2 | Voice of the Sibyl | +1 on Bluff, Diplomacy and Perform (oratory); +3 with 10 ranks. Cha 15. |
2 | Prodigy | +2 on two Craft, Perform or Profession skills; +4 with 10 ranks. |
2 | Steadfast Personality | Add Cha instead of Wis to Will saves against mind-affecting effects. |
3 | Leadership | A cohort and followers; Charisma-based, so a bard leads well. Many tables limit it. | lvl=7
''', title='Defence and general feats', sort=True)
    c.rated('feat', '''
3 | Precise Strike | +1d6 precision damage when flanking with an ally who has it. Grant it to the party with Battle Song of the People's Revolt. |
3 | Outflank | +4 flanking bonus with an ally who has it. BAB +4; a good Battle Song pick for a party of martial characters. | lvl=6
2 | Ensemble | Allies with the feat can aid your Perform checks. Perform 5 ranks. | lvl=5
2 | Allied Spellcaster | +2 on caster level checks against spell resistance when adjacent to an ally with the feat. |
2 | Shake It Off | +1 on saves per adjacent ally with the feat (max +4). |
''', title="Teamwork feats (for Battle Song of the People's Revolt)", sort=True)
    c.h('Feat plans, 1st to 20th level')
    c.p('Four general plans. Each Build Path in [[ch:build-paths]] has its own level table. Feats at odd levels; a human or a 25 RP custom race with Flexible '
        'Bonus Feat adds one more at 1st (marked "race"). A bard gets no class bonus feats.', 'small')
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='Under EitR the dervish skips Weapon Finesse (Dervish Dance needs a ruling, Ask your GM), and the archer takes Precise Shot first.')
    g.feat_plans = {'page': None, 'columns': PLAN_COLUMNS, 'rows': [{'lvl': l, 'plans': list(p)} for l, *p in PLANS]}
