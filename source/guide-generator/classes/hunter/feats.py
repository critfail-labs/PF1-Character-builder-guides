"""Hunter tome: teamwork feats, feats by role, and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref (featb.py). EitR notes come from The Elephant in the
Room feat list (data/eitr.json). Hunter BAB: +1 at 2nd, +4 at 6th, +6 at 8th, +8 at 11th, +9 at 12th, +10 at 14th, +11 at 15th,
+13 at 18th, +14 at 19th.
"""

PLAN_COLUMNS = ['Melee pack flanker (Int 13)', 'Archer', 'Feral hunter']
PLANS = [
    ('1', 'Combat Expertise · Paired Opportunists (human)', 'Point-Blank Shot · Rapid Shot (human)', 'Spell Focus (conjuration) · Augment Summoning (human)'),
    ('2', 'Outflank (precise companion)', 'Precise Shot (precise companion)', 'Outflank (precise summoned animal)'),
    ('3', 'Power Attack · Pack Flanking (teamwork)', 'Deadly Aim · Coordinated Shot (teamwork)', 'Power Attack · Paired Opportunists (teamwork)'),
    ('5', 'Furious Focus', 'Weapon Focus (longbow)', 'Natural Spell'),
    ('6', 'Precise Strike (teamwork)', 'Enfilading Fire (teamwork)', '(none: summon pack)'),
    ('7', 'Weapon Focus', 'Improved Initiative', 'Superior Summoning'),
    ('9', 'Combat Reflexes · Pack Attack (teamwork)', 'Manyshot · Target of Opportunity (teamwork)', 'Furious Focus'),
    ('11', 'Improved Critical', 'Clustered Shots', 'Improved Initiative'),
    ('12', 'Seize the Moment (teamwork)', 'Outflank (teamwork)', ''),
    ('13', 'Critical Focus', 'Improved Critical (longbow)', 'Toughness'),
    ('15', 'Iron Will · Shake It Off (teamwork)', 'Improved Precise Shot · Shake It Off (teamwork)', 'Iron Will'),
    ('17', 'Improved Iron Will', 'Iron Will', 'Quicken Spell'),
    ('18', 'Coordinated Charge (teamwork)', 'Lookout (teamwork)', ''),
    ('19', 'Staggering Critical', 'Critical Focus', 'Improved Iron Will'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Teamwork feats first, then melee, archery and companion feats; feat plans to 20th', key='feats')
    c.bottom('Your bonus teamwork feats go to the ones that fire every round you and the companion fight side by side: [[Outflank]] (free at '
             '2nd), [[Pack Flanking]], [[Paired Opportunists]] and [[Precise Strike]]. Your own feats go to [[Power Attack]] and [[Furious '
             'Focus]], or to the archery line. With 3/4 BAB, the BAB feats come later than a ranger\'s.')
    c.p(f'Lvl is the earliest hunter level that meets the prerequisites (ability scores aside). Hunter tactics (3rd) gives the companion every '
        f'teamwork feat you have, without their prerequisites, so the two of you always qualify (Ask Your GM #{ask["teamwork"]}). You must meet '
        f'the prerequisites of your bonus teamwork feats yourself. Feats that name a feat EitR removes are Ask Your GM #{ask["eitr"]}.', 'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('feat', f'''
5 | Outflank | +4 instead of +2 when you both flank, and your critical hits on the foe provoke an attack of opportunity from your partner. BAB +4, but precise companion gives it at 2nd without the BAB. | lvl=6
5 | Pack Flanking | You and the companion flank any foe you both threaten while it is adjacent to you, wherever you stand. With Outflank: +4 to hit for both of you, all fight. A combat feat (official FAQ). Int 13, Combat Expertise. | lvl=1; eitr=4:Combat Expertise is removed (Defensive Stance is free), so agree that the prerequisite falls away. {E}
5 | Paired Opportunists | Side by side: +4 on attacks of opportunity against foes you both threaten, and a foe that provokes from one of you provokes from both. | lvl=1
4 | Precise Strike | +1d6 precision damage on each melee hit while you both flank. The companion gets it on every bite and claw. Dex 13, BAB +1. | lvl=2
4 | Shake It Off | +1 on saves for each adjacent ally with the feat (max +4). Covers your bad Will. | lvl=1
4 | Lookout | Act in the surprise round whenever an adjacent ally can. | lvl=1
4 | Coordinated Shot | +1 on ranged attacks against a foe your companion threatens without giving it cover (+2 if it flanks). Point-Blank Shot. | lvl=1
4 | Enfilading Fire | +2 on ranged attacks against a foe flanked by an ally with the feat. Point-Blank Shot, Precise Shot and one other teamwork feat. | lvl=3
4 | Seize the Moment | When your partner confirms a critical hit on a foe you threaten, you get an attack of opportunity. Combat Reflexes and Improved Critical. | lvl=11
3 | Pack Attack | The first time you attack a foe while adjacent to your partner, an immediate action gives you a 5-foot step. BAB +1. | lvl=2
3 | Distracting Charge | When your partner charges and hits, you get +2 on your next attack against that foe. | lvl=1
3 | Coordinated Charge | When your partner charges a foe within your speed, you may charge it too as an immediate action. Two other teamwork feats, BAB +10. | lvl=14
3 | Tandem Trip | Roll twice on a trip against a foe your partner threatens. A wolf trips with two rolls. | lvl=1
3 | Coordinated Maneuvers | +2 on combat maneuvers while adjacent to your partner (+4 to break free). | lvl=1
3 | Coordinated Defense | +2 CMD while adjacent to your partner (+4 against larger foes). | lvl=1
3 | Back to Back | +2 AC against flankers while adjacent to your partner. Perception 3 ranks. | lvl=3
3 | Swap Places | Trade places with an adjacent partner as part of your movement. Pull a hurt companion out of reach. | lvl=1
2 | Duck and Cover | Use an adjacent ally\'s Reflex roll if it is better. | lvl=1
2 | Target of Opportunity | When an ally with the feat hits with a ranged attack, you shoot as an immediate action. Your companion doesn\'t shoot, so only with a party archer. Point-Blank Shot, BAB +6. | lvl=8
2 | Broken Wing Gambit | Bait a foe into attacking you so your partner gets an attack of opportunity. Bluff 5 ranks, not a class skill. | lvl=5
2 | Escape Route | Allies don\'t provoke for moving through squares next to you. | lvl=1
''', title='Teamwork feats (hunter tactics gives them to your companion)', sort=True)
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage (+3 two-handed), growing every 4 BAB. Str 13, BAB +1. Take it for the companion too. | lvl=2; eitr=X:Removed. Risky Strike gives the same trade free from BAB +1.
4 | Furious Focus | No Power Attack penalty on your first attack each turn with a two-handed weapon. | lvl=2; eitr=3:Still names Power Attack. Agree it applies to Risky Strike. {E}
4 | Improved Initiative | +4 initiative: you and the companion act before the foe closes. | lvl=1
4 | Iron Will | +2 Will, your bad save. | lvl=1
3 | Combat Expertise | Only as the step to Pack Flanking (and Improved Trip). Int 13. | lvl=1; eitr=X:Removed. Defensive Stance is free.
3 | Weapon Focus | +1 attack with one weapon. BAB +1. | lvl=2; eitr=4:Needs BAB +1 and covers a whole fighter weapon group.
3 | Improved Critical | Doubles your threat range. BAB +8. | lvl=11
3 | Critical Focus | +4 to confirm critical hits. BAB +9. | lvl=12
3 | Staggering Critical | A confirmed crit staggers. Critical Focus, BAB +13. | lvl=18
3 | Combat Reflexes | More attacks of opportunity: with Paired Opportunists, a reach weapon and the snake aspect. Needed for Seize the Moment. | lvl=1
3 | Toughness | +3 hit points, +1 per Hit Die beyond 3. | lvl=1
3 | Mounted Combat | Negate a hit on your mount with a Ride check. For a mounted hunter. Ride 1 rank. | lvl=1
3 | Ride-By Attack | Move, attack and keep moving on a mounted charge. Mounted Combat. | lvl=1
3 | Spirited Charge | Double damage on a mounted charge (triple with a lance). Ride-By Attack. | lvl=1
3 | Improved Trip | Trip without provoking, +2 on trips. With a wolf and Tandem Trip. Int 13, Combat Expertise. | lvl=1; eitr=X:Merged into Deft Maneuvers (Dex 13).
2 | Vital Strike | One big hit when you can\'t full attack. Not on a charge (official FAQ). BAB +6. | lvl=8
2 | Improved Iron Will | Reroll a Will save once a day. Iron Will. | lvl=1
''', title='Melee and general feats', sort=True)
    c.rated('feat', '''
5 | Point-Blank Shot | +1 attack and damage within 30 ft. The gateway to every archery feat. | lvl=1
5 | Rapid Shot | One more arrow in a full attack at –2. Dex 13, Point-Blank Shot. | lvl=1
5 | Deadly Aim | –1 ranged attack for +2 damage, growing every 4 BAB. Dex 13, BAB +1. | lvl=2; eitr=X:Removed. Risky Strike covers ranged attacks.
4 | Precise Shot | No –4 for shooting into melee, where your companion always is. Precise companion gives it at 2nd. | lvl=1
4 | Manyshot | Two arrows on your first full-attack shot. Dex 17, Rapid Shot, BAB +6. | lvl=8
4 | Improved Precise Shot | Ignore cover (short of total) and concealment (short of total). Dex 19, Precise Shot, BAB +11. | lvl=15
3 | Clustered Shots | Total your full-attack damage before damage reduction. Precise Shot, BAB +6. | lvl=8
2 | Mounted Archery | Halve the penalty for shooting from a moving mount. Mounted Combat. | lvl=1
''', title='Archery', sort=True)
    c.rated('feat', f'''
4 | Natural Spell | Cast spells in wild shape. For the feral hunter only (it needs the wild shape class feature). Wis 13. | lvl=4
3 | Augment Summoning | +4 Str and Con for your summons. Spell Focus (conjuration). | lvl=1
3 | Superior Summoning | One more creature each time you summon more than one. Caster level 3rd. | lvl=3
3 | Spell Focus | Conjuration, for Augment Summoning. | lvl=1
2 | Quicken Spell | A buff as a swift action, at four levels higher: late, and your animal focus already takes your swift action in round 1. | lvl=1
2 | Extend Spell | Doubles minute-per-level buffs. A metamagic spontaneous spell takes a full-round action, so cast it before a fight. | lvl=1
2 | Combat Casting | +4 to cast defensively. | lvl=1
1 | Boon Companion | The companion counts as four levels higher, but never above your character level. A single-classed hunter is already at full level, so it does nothing; for a multiclassed hunter it closes the gap. | lvl=1
2 | Leadership | A cohort and followers. Character level 7th. | lvl=7; ask={ask["leadership"]}
2 | Craft Wand | Make your own wands of cure light wounds. | lvl=5; ask={ask["crafting"]}
''', title='Companion, summoning and casting feats', sort=True)
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='Human bonus feats are shown after a dot at 1st, bonus teamwork feats after a dot or alone at 3rd, 6th, 9th, 12th, 15th and 18th. '
                 'The feral hunter keeps only the teamwork feat at 3rd. Check every prerequisite against your own scores: Manyshot needs Dex 17, '
                 'Improved Precise Shot Dex 19, and Coordinated Charge two other teamwork feats and BAB +10.')
