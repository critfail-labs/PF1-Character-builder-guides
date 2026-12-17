"""Ninja tome: feats by role, and feat and trick plans 1 to 20.

Notes were written from each feat's text in builder-ref; lvl= is left to the build (checks.py fills the earliest level a
single-classed ninja meets the prerequisites: 3/4 BAB). Ninja feats come at odd levels; tricks (marked "trick") at even levels.
"""

MELEE = '''
5 | Two-Weapon Fighting | An off-hand attack every round at a smaller penalty. Each hit is another sneak attack. Dex 15. | eitr=5:needs only Dex 15 and also works with finesse weapons in the off hand at a lower penalty.
4 | Weapon Finesse | Dex instead of Str to attack with light weapons. Every Dex ninja needs it (or the finesse rogue talent). | eitr=X:Removed. EitR lets everyone use Dex to hit with finesse weapons.
4 | Improved Initiative | +4 initiative. Foes who haven\'t acted are flat-footed: a round of sneak attacks. |
4 | Shadow Strike | Precision damage (your sneak attack) against foes with concealment, not total. Fixes the ninja\'s worst gap. |
4 | Slashing Grace | Dex to damage with one light or one-handed slashing weapon, one-handed with the other hand free. A wakizashi is light and slashing: Dex to hit and damage from 3rd. Not with two-weapon fighting (official FAQ). | eitr=4:its Weapon Finesse prerequisite is removed by EitR. ASK YOUR GM.; ask={ASK_E}
3 | Improved Two-Weapon Fighting | A second off-hand attack at –5. | eitr=X:Removed. Folded into Greater Two-Weapon Fighting at BAB +6.
3 | Power Attack | Trade attack for damage. The Strength katana\'s feat, from 3rd (BAB +1). | eitr=X:Removed. Replaced by the free Risky Strike option.
3 | Dodge | +1 dodge AC. Opens Mobility, Spring Attack and the shadowdancer. | eitr=3:also includes Mobility.
3 | Weapon Focus | +1 attack with one weapon. The weapon training trick gives it free. Opens Slashing Grace and Dazzling Display. | eitr=3:covers a whole weapon group.
3 | Improved Feint | Feint as a move action; the foe is denied Dex against your next attack. Bluff is a class skill. | eitr=X:Removed. Folded into Deft Maneuvers (Dex 13).
3 | Greater Feint | A feinted foe loses its Dex against all melee attacks until your next turn (official FAQ). |
3 | Shatter Defenses | Shaken foes you hit are flat-footed to you: sneak attacks without a flank. |
2 | Greater Two-Weapon Fighting | A third off-hand attack. Needs Dex 19 and BAB +11 (15th). | eitr=3:gives both extra off-hand attacks at BAB +6 and +11.
2 | Double Slice | Full Str to off-hand damage. For a Strength two-weapon ninja. |
2 | Piranha Strike | Power Attack for light weapons with Weapon Finesse. | eitr=1:its Weapon Finesse prerequisite is removed, and Risky Strike does the same for free.
2 | Combat Expertise | Mostly a tax for Improved Feint and Gang Up (Int 13). | eitr=X:Removed. Defensive Stance is a free option.
2 | Dazzling Display | Demoralize everyone within 30 ft. Needs Weapon Focus; opens Shatter Defenses. |
2 | Gang Up | Count as flanking when two allies threaten the foe. Needs Combat Expertise. |
2 | Combat Reflexes | More attacks of opportunity. Opens the shadowdancer. |
2 | Mobility | +4 AC against attacks of opportunity from moving. Shadowdancer entry. | eitr=X:Removed. Folded into Dodge.
2 | Spring Attack | Move, attack, move. One attack, so one sneak attack. |
2 | Improved Critical | Double threat range: an 18 to 20 wakizashi threatens on 15 to 20. Sneak dice aren\'t multiplied. |
2 | Quick Draw | Draw as a free action. Shuriken already draw like ammunition; useful for thrown daggers. |
3 | Improved Dirty Trick | No attack of opportunity and +2 on dirty tricks. A blinded foe loses its Dex bonus to AC: a sneak attack for the whole party. Needs Combat Expertise. |
3 | Quick Dirty Trick | A dirty trick in place of your first melee attack in a full attack, so the rest are sneak attacks on a blinded foe. |
2 | Greater Dirty Trick | +2 more, and the condition lasts 1d4 rounds and longer. |
2 | Blind-Fight | Reroll a miss chance from concealment in melee. You still can\'t sneak attack a concealed foe without Shadow Strike. |
2 | Critical Focus | +4 to confirm crits. Opens Bleeding Critical (BAB +11). |
2 | Two-Weapon Rend | 1d10 + 1-1/2 Str once a round when both weapons hit. Needs Double Slice and BAB +11: a Strength two-weapon ninja only. |
2 | Step Up | Follow a foe\'s 5-foot step: keeps a flank. |
2 | Lunge | +5 ft. reach for a turn at –2 AC. |
2 | Fleet | +5 ft. speed in light armor. |
1 | Accomplished Sneak Attacker | +1d6 sneak attack, but never more dice than half your level: a single-classed ninja already has that many. |
1 | Vital Strike | Doubles weapon dice on a single attack; sneak dice aren\'t doubled. |
'''

RANGED = '''
4 | Point-Blank Shot | +1 attack and damage within 30 ft., which is your sneak attack range anyway. | eitr=4:needs Precise Shot first.
4 | Precise Shot | No –4 for shooting into melee, where your foes are. | eitr=4:comes first in the chain, with no prerequisite.
4 | Rapid Shot | One more ranged attack in a full attack at –2. Works with shuriken. | eitr=4:needs Precise Shot instead of Point-Blank Shot.
3 | Deadly Aim | Power Attack for ranged attacks. | eitr=X:Removed. Replaced by the free Risky Strike option.
2 | Clustered Shots | Total your full-attack damage before damage reduction. Shuriken deal tiny base damage, so it helps. |
2 | Manyshot | Two arrows with the first shot in a full attack, bow only (sneak attack once). For a shortbow ninja. |
2 | Snap Shot | Threaten 5 ft. with a ranged weapon you have Weapon Focus with. Needs Rapid Shot and BAB +6. |
2 | Improved Precise Shot | Ignore cover and concealment short of total. Dex 19, BAB +11. |
'''

KI = '''
4 | Extra Ninja Trick | One more ninja trick (the prerequisites still apply). Can be taken again. | lvl=3
3 | Extra Ki | +2 ki points. Can be taken again. Two vanishing tricks for a feat. | lvl=3
2 | Terrifying Assassination | A target that survives your assassinate is shaken for 2d4 rounds. Needs the assassinate master trick. | lvl=11
1 | Silent Kill | Hide who did it after a surprise-round kill. Stealth 12 ranks and assassinate. |
1 | Ki Stand | Stand up as a swift action (1 ki: without provoking). |
1 | Deny Death | Ki helps you stabilize. Needs Endurance. |
'''

TEAM = '''
3 | Precise Strike | +1d6 precision damage on each melee hit while you and an ally with the feat flank the same foe. Stacks with sneak attack. |
3 | Outflank | Flanking bonus +4 with an ally who has the feat, and your crits on the flanked foe provoke from that ally. |
2 | Paired Opportunists | +4 on attacks of opportunity next to an ally with the feat, and you share their provocations. |
2 | Stealth Synergy | You and allies with the feat all use the best Stealth roll. Fixes a noisy party\'s scouting. |
2 | Shake It Off | +1 on saves per adjacent ally with the feat (up to +4). |
2 | Swap Places | Trade squares with an adjacent ally with the feat as part of your move. |
'''

DEFENSE = '''
3 | Iron Will | +2 Will, your weak save. |
2 | Great Fortitude | +2 Fortitude. |
2 | Toughness | +3 hit points, +1 per level past 3rd. |
2 | Skill Focus | +3 on one skill (+6 at 10 ranks). Stealth or Disguise for an infiltrator. |
2 | Stealthy | +2 Escape Artist and Stealth (+4 at 10 ranks). |
2 | Deceitful | +2 Bluff and Disguise (+4 at 10 ranks). Master spy entry. |
1 | Lightning Reflexes | +2 Reflex, already your good save. |
'''

PLAN_COLUMNS = ['Two-weapon (human, short swords)', 'Shuriken storm (human)', 'Single blade (kitsune, wakizashi)']
PLANS = [
    ('1', 'Two-Weapon Fighting · Weapon Finesse (human)', 'Point-Blank Shot · Precise Shot (human)', 'Weapon Finesse'),
    ('2', 'Vanishing Trick (trick)', 'Flurry of Stars (trick)', 'Weapon Training (trick): Weapon Focus (wakizashi)'),
    ('3', 'Improved Initiative', 'Rapid Shot', 'Slashing Grace (wakizashi)'),
    ('4', 'Shadow Clone (trick)', 'Vanishing Trick (trick)', 'Vanishing Trick (trick)'),
    ('5', 'Dodge', 'Improved Initiative', 'Improved Initiative'),
    ('6', 'Combat Trick (trick): Shadow Strike', 'Deadly Range (trick)', 'Shadow Clone (trick)'),
    ('7', 'Iron Will', 'Deadly Aim', 'Shadow Strike'),
    ('8', 'Rogue Talent (trick): Offensive Defense', 'Rogue Talent (trick): Sniper\'s Eye', 'Rogue Talent (trick): Offensive Defense'),
    ('9', 'Improved Two-Weapon Fighting', 'Clustered Shots', 'Dodge'),
    ('10', 'Invisible Blade (trick)', 'Invisible Blade (trick)', 'Invisible Blade (trick)'),
    ('11', 'Improved Critical (short sword)', 'Extra Ki', 'Improved Critical (wakizashi)'),
    ('12', 'Evasion (trick)', 'Evasion (trick)', 'Evasion (trick)'),
    ('13', 'Extra Ki', 'Iron Will', 'Extra Ki'),
    ('14', 'See the Unseen (trick)', 'See the Unseen (trick)', 'See the Unseen (trick)'),
    ('15', 'Greater Two-Weapon Fighting', 'Improved Precise Shot', 'Iron Will'),
    ('16', 'Advanced Talent (trick): Improved Evasion', 'Advanced Talent (trick): Improved Evasion', 'Advanced Talent (trick): Improved Evasion'),
    ('17', 'Toughness', 'Toughness', 'Toughness'),
    ('18', 'Advanced Talent (trick): Opportunist', 'Deadly Range (trick)', 'Advanced Talent (trick): Opportunist'),
    ('19', 'Great Fortitude', 'Great Fortitude', 'Great Fortitude'),
    ('20', 'Ghost Step (trick); hidden master', 'Ghost Step (trick); hidden master', 'Ghost Step (trick); hidden master'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Two-weapon, single blade, shuriken and bow, ki, defense and skills', key='feats')
    c.bottom('A ninja gets only the normal feats (1st and every odd level), but [[Combat Trick]], [[Weapon Training]] and [[Feat]] add more. '
             'Spend them on your style\'s core chain: [[Two-Weapon Fighting]] for a melee ninja, [[Point-Blank Shot]], [[Precise Shot]] and '
             '[[Rapid Shot]] for a thrower, [[Weapon Finesse]] and [[Slashing Grace]] for a single blade. [[Shadow Strike]] and [[Improved '
             'Initiative]] pay off for every ninja.')
    c.p('3/4 BAB: BAB +1 at 2nd, so Power Attack, Weapon Focus and Shadow Strike wait for 3rd as feats (or 2nd through combat trick); BAB +6 at '
        '8th (Improved Two-Weapon Fighting and Clustered Shots at 9th); +11 at 15th. A ninja has no Dex to damage of her own: [[Slashing Grace]] '
        'with one wakizashi, or the agile weapon ability (see [[ch:gear]]), gives it.', 'small')
    e = str(ask['eitr'])
    for title, rows in (('Melee and sneak attack', MELEE), ('Shuriken and bow', RANGED), ('Ki and ninja feats', KI),
                        ('Teamwork (with a flanking partner who takes them too)', TEAM), ('Defense, saves and skills', DEFENSE)):
        c.h(title)
        c.rated('feat', rows.replace('{ASK_E}', e))
    c.h('Feat and trick plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='25-point buy. Two-weapon and shuriken: human, Dex 17 + 2. Single blade: kitsune, Dex 18 + 2. "trick" marks a ninja trick. '
                 'Prerequisites are checked: Improved Two-Weapon Fighting and Clustered Shots need BAB +6 (9th), Improved Critical BAB +8 (11th), '
                 'Greater Two-Weapon Fighting and Improved Precise Shot BAB +11 and Dex 19 (15th).')
