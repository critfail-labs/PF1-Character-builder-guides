"""Slayer tome: feats by role, and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref (featb.py). EitR notes come from The Elephant in the
Room feat list (data/eitr.json). Slayer BAB equals slayer level; feats at odd levels (a human adds one at 1st). A slayer has no fighter
levels, so Weapon Specialization and the feats that need it are out of reach.
"""

PLAN_COLUMNS = ['Two-handed (Str)', 'Archer (Dex)', 'Fencer (Dex, deceptive style)']
PLANS = [
    ('1', 'Power Attack · Furious Focus (human)', 'Point-Blank Shot · Precise Shot (human)', 'Weapon Focus (rapier) · Dodge (human)'),
    ('2', 'talent: weapon training (Weapon Focus)', 'style: Rapid Shot', 'talent: finesse rogue (Weapon Finesse)'),
    ('3', 'Step Up', 'Deadly Aim', 'Fencing Grace'),
    ('4', '', '', 'style: Improved Feint'),
    ('5', 'Improved Initiative', 'Weapon Focus (longbow)', 'Improved Initiative'),
    ('6', 'talent: combat trick (Dazzling Display)', 'style: Manyshot', 'style: Greater Feint'),
    ('7', 'Shatter Defenses', 'Improved Initiative', 'Combat Reflexes'),
    ('9', 'Combat Reflexes', 'Clustered Shots', 'Improved Critical (rapier)'),
    ('10', '', 'style: Improved Precise Shot', ''),
    ('11', 'Improved Critical', 'Improved Critical (longbow)', 'Critical Focus'),
    ('13', 'Critical Focus', 'Critical Focus', 'Iron Will'),
    ('15', 'Dreadful Carnage', 'Iron Will', 'Sickening Critical'),
    ('17', 'Staggering Critical', 'Snap Shot', 'Improved Iron Will'),
    ('19', 'Improved Iron Will', 'Improved Snap Shot', 'Staggering Critical'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Feats by fighting style, then general feats; feat plans to 20th', key='feats')
    c.bottom('A slayer gets a feat at every odd level and BAB equal to its level, so the BAB feats come on time. Spend your talents on the '
             'feats with the worst prerequisites (a combat style skips them all) and your own feats on the rest: [[Power Attack]] and '
             '[[Furious Focus]] for a two-hander, the archery line for a bow, [[Dazzling Display]] and [[Shatter Defenses]] for sneak attacks '
             'without a flank.')
    c.p(f'Lvl is the earliest slayer level that meets the prerequisites (ability scores aside). A slayer has no fighter levels, so [[Weapon '
        f'Specialization]] and the feats built on it are closed. Feats that name a feat EitR removes are Ask Your GM #{ask["eitr"]}.', 'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage (+3 two-handed), growing every 4 BAB. Str 13, BAB +1. | lvl=1; eitr=X:Removed. Risky Strike gives the same trade free from BAB +1.
4 | Furious Focus | No Power Attack penalty on your first attack each turn with a two-handed weapon. | eitr=3:Still names Power Attack. Agree it applies to Risky Strike. {E}
4 | Dazzling Display | A full-round action demoralizes every foe within 30 ft. who can see you. Weapon Focus. | eitr=4:Unchanged, but Weapon Focus now covers a weapon group.
5 | Shatter Defenses | Foes you hit while they are shaken or worse are flat-footed to your attacks until the end of your next turn: sneak attack without a flank. Dazzling Display, BAB +6. |
4 | Improved Initiative | +4 initiative: more first-round sneak attacks. |
4 | Step Up | Follow a foe that steps away, keeping your flank. BAB +1. |
4 | Iron Will | +2 Will, your bad save. |
3 | Weapon Focus | +1 attack with one weapon. Free through the weapon training rogue talent. BAB +1. | eitr=4:Needs BAB +1 and covers a whole fighter weapon group.
3 | Combat Reflexes | More attacks of opportunity: with a reach weapon, opportunist and Bodyguard. |
3 | Improved Critical | Doubles your threat range. BAB +8. |
3 | Critical Focus | +4 to confirm critical hits. BAB +9. |
3 | Staggering Critical | A confirmed crit staggers. Critical Focus, BAB +13. |
3 | Sickening Critical | A confirmed crit sickens. Critical Focus, BAB +11. |
3 | Bleeding Critical | A confirmed crit deals 2d6 bleed. Critical Focus, BAB +11. |
3 | Dreadful Carnage | When you drop a foe, a free Intimidate check demoralizes every foe within 30 ft. Str 15, Power Attack, Furious Focus, BAB +11. | eitr=3:Names Power Attack. {E}
3 | Enforcer | Each time you deal nonlethal damage in melee, a free Intimidate check demoralizes the foe. Intimidate 1 rank. With Shatter Defenses, a bounty hunter\'s engine. |
3 | Shadow Strike | Precision damage (sneak attack) against foes with concealment, not total. Your sneak attack otherwise fails against any concealment. BAB +1. |
3 | Toughness | +3 hit points, +1 per Hit Die beyond 3. |
3 | Extra Slayer Talent | One more slayer talent; take it as often as you like. |
2 | Following Step | Step Up moves 10 ft. Dex 13, Step Up. |
2 | Improved Iron Will | Reroll a Will save once a day. Iron Will. |
2 | Vital Strike | One big hit when you can\'t full attack. Not on a charge (official FAQ). BAB +6. |
2 | Blind-Fight | Reroll miss chance for concealment. For darkness and invisible foes. |
2 | Lightning Reflexes | +2 Reflex. Your Reflex is already good. |
2 | Bodyguard | Use an attack of opportunity to aid an adjacent ally\'s AC. Combat Reflexes. |
2 | In Harm\'s Way | Take a hit meant for the ally you aid. Bodyguard. |
''', title='Melee and general feats', sort=True)
    c.rated('feat', f'''
5 | Two-Weapon Fighting | Lighter penalties for an off-hand attack each round. Dex 15; the two-weapon style gives it without. | eitr=5:Dex 15, and finesse weapons count as light.
4 | Improved Two-Weapon Fighting | A second off-hand attack at –5. Dex 17, BAB +6; the style gives it at 6th without. | eitr=X:Removed. Greater Two-Weapon Fighting gives both extra attacks.
4 | Double Slice | Full Strength on off-hand damage. Dex 15, Two-Weapon Fighting. |
3 | Greater Two-Weapon Fighting | A third off-hand attack at –10. Dex 19, BAB +11; the style gives it at 10th without. | eitr=5:Gives the second and third off-hand attacks, Dex 15, BAB +6.
3 | Two-Weapon Rend | Hit with both weapons and rend for 1d10 + 1-1/2 Str. Dex 17, Double Slice, Improved Two-Weapon Fighting, BAB +11. |
2 | Two-Weapon Defense | +1 shield AC while fighting with two weapons. Dex 15, Two-Weapon Fighting. |
''', title='Two-weapon feats', sort=True)
    c.rated('feat', f'''
4 | Weapon Finesse | Dex instead of Str on attacks with light weapons and the rapier. Free through the finesse rogue talent. | eitr=X:Removed. Finesse and agile weapons use Dex to hit by default.
4 | Fencing Grace | Dex instead of Str to damage with a rapier, one-handed. Dex 13, Weapon Finesse, Weapon Focus (rapier). | eitr=3:Names Weapon Finesse, which EitR removes. Agree it needs only Weapon Focus. {E}
4 | Improved Feint | Feint as a move action. Int 13, Combat Expertise; the deceptive style gives it without. | eitr=X:Folded into Deft Maneuvers (Dex 13).
4 | Greater Feint | A feinted foe is denied Dex against all melee attacks until your next turn (official FAQ). Improved Feint, BAB +6; the deceptive style gives it at 6th without. | eitr=4:Needs Deft Maneuvers, Dex 13 and BAB +6.
3 | Slashing Grace | Dex to damage with one one-handed slashing weapon. Dex 13, Weapon Finesse, Weapon Focus with it. Not with a shield or a second weapon (official FAQ). | eitr=3:Names Weapon Finesse. {E}
3 | Dodge | +1 dodge AC. Dex 13. | eitr=4:Includes Mobility.
2 | Mobility | +4 AC against attacks of opportunity for moving. Dodge. | eitr=X:Folded into Dodge.
2 | Combat Expertise | Only as the step to Improved Feint and the dirty trick feats. Int 13. | eitr=X:Removed. Defensive Stance is free.
''', title='Finesse and feint feats', sort=True)
    c.rated('feat', f'''
5 | Point-Blank Shot | +1 attack and damage within 30 ft., where your ranged sneak attacks work. The gateway to every archery feat. | eitr=5:Needs Precise Shot.
5 | Rapid Shot | One more arrow in a full attack at –2. Dex 13, Point-Blank Shot; the archery style gives it without. | eitr=5:Needs Precise Shot instead of Point-Blank Shot.
4 | Precise Shot | No –4 for shooting into melee. Point-Blank Shot. | eitr=5:No prerequisite: take it first.
4 | Deadly Aim | –1 ranged attack for +2 damage, growing every 4 BAB. Dex 13, BAB +1. | lvl=1; eitr=X:Removed. Risky Strike covers ranged attacks.
4 | Manyshot | Two arrows on your first full-attack shot; sneak attack applies once (official FAQ). Dex 17, Rapid Shot, BAB +6; the style gives it at 6th without. |
3 | Clustered Shots | Total your full-attack damage before damage reduction. Precise Shot, BAB +6. |
3 | Improved Precise Shot | Ignore cover and concealment short of total. Dex 19, BAB +11; the style gives it at 6th or 10th without. |
3 | Snap Shot | Threaten 5 ft. with a ranged weapon. Weapon Focus, Rapid Shot, BAB +6. |
2 | Improved Snap Shot | Threaten 10 ft. with a ranged weapon. Dex 15, Snap Shot, BAB +9. |
3 | Quick Draw | Draw a weapon as a free action: thrown weapons and holy water. BAB +1. |
3 | Close-Quarters Thrower | No attacks of opportunity for throwing in melee. |
2 | Far Shot | Halve range penalties. Point-Blank Shot. | eitr=2:Needs Precise Shot.
2 | Distance Thrower | Less range penalty with thrown weapons. |
''', title='Archery and thrown feats', sort=True)
    c.rated('feat', f'''
4 | Improved Trip | Trip without provoking, +2 on trips. Free through the unbalancing trick talent. Int 13, Combat Expertise. | eitr=X:Merged into Deft Maneuvers (Dex 13).
4 | Greater Trip | A foe you trip provokes attacks of opportunity. Improved Trip, BAB +6 (unbalancing trick waives the rest). | eitr=4:Needs Deft Maneuvers, Dex 13, BAB +6.
3 | Combat Patrol | A full-round action stretches your reach by 5 ft. per 5 BAB for attacks of opportunity. Combat Reflexes, Mobility, BAB +5. |
3 | Sap Adept | +1 damage per sneak attack die on nonlethal sneak attacks with a bludgeoning weapon. Sneak attack +1d6. |
3 | Sap Master | Roll nonlethal sneak attack dice twice against a flat-footed foe with a bludgeoning weapon. Sap Adept, sneak attack +3d6. |
2 | Improved Dirty Trick | Dirty tricks without provoking, +2. Int 13, Combat Expertise. | eitr=2:Combat Expertise is removed. ASK YOUR GM how to reach it.; ask={ask["eitr"]}
2 | Catch Off-Guard | No penalty with improvised weapons; unarmed foes are flat-footed to them. Free through sticks and stones. | eitr=2:Needs Unarmed Combatant and Dex 13, and includes Throw Anything.
2 | Mounted Combat | Negate a hit on your mount with a Ride check. For a dune rider. Ride 1 rank. |
2 | Learn Ranger Trap | One ranger trap. Survival 5 ranks. |
''', title='Maneuvers, nonlethal and other feats', sort=True)
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='Human bonus feats follow a dot at 1st. Rows with a talent or style show the feat it grants. Check every prerequisite against '
                 'your own scores: Manyshot needs Dex 17 and Improved Snap Shot Dex 15 unless a style grants them, Dreadful Carnage needs Str 15.')
