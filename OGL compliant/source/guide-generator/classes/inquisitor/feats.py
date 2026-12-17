"""Inquisitor tome: teamwork feats, judgment and bane feats, feats by role and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref (scripts/featb.py). Lvl is the earliest single-class
inquisitor level that meets the prerequisites: the inquisitor has 3/4 BAB, so BAB +1 comes at 2nd, +4 at 6th, +6 at 8th, +8 at 11th,
+9 at 12th and +11 at 15th. EitR lines are from data/eitr.json and The Elephant in the Room text.
"""

PLAN_COLUMNS = ['Judge (two-handed)', 'Bow inquisitor', 'Caster or face']
# An inquisitor gets a feat at every odd level and a bonus teamwork feat at 3rd and every three levels (T). A human adds a feat at 1st.
PLANS = [
    ('1', 'Improved Initiative · Combat Reflexes (human)', 'Point-Blank Shot · Precise Shot (human)', 'Improved Initiative · Iron Will (human)'),
    ('3', 'Power Attack', 'Rapid Shot', 'Toughness'),
    ('3 T', 'Paired Opportunists', 'Coordinated Shot', 'Allied Spellcaster'),
    ('5', 'Furious Focus', 'Deadly Aim', 'Spell Bane'),
    ('6 T', 'Outflank', 'Enfilading Fire', 'Shake It Off'),
    ('7', 'Extended Bane', 'Weapon Focus (longbow)', 'Extended Bane'),
    ('9', 'Instant Judgment', 'Manyshot', 'Shared Judgment'),
    ('9 T', 'Shake It Off', 'Target of Opportunity', 'Lookout'),
    ('11', 'Improved Critical', 'Clustered Shots', 'Quicken Spell'),
    ('12 T', 'Seize the Moment', 'Lookout', 'Coordinated Defense'),
    ('13', 'Critical Focus', 'Improved Critical (longbow)', 'Divine Interference'),
    ('15', 'Dazing Assault', 'Improved Precise Shot', 'Judgment Surge'),
    ('15 T', 'Back to Back', 'Shake It Off', 'Duck and Cover'),
    ('17', 'Judgment Surge', 'Instant Judgment', 'Instant Judgment'),
    ('18 T', 'Coordinated Defense', 'Duck and Cover', 'Back to Back'),
    ('19', 'Iron Will', 'Iron Will', 'Improved Iron Will'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Teamwork feats, judgment and bane feats, feats by role; feat plans to 20th', key='feats')
    c.bottom('Solo tactics makes every teamwork feat yours alone: [[Outflank]] and [[Paired Opportunists]] for melee, [[Coordinated Shot]] '
             'and [[Enfilading Fire]] for a bow, [[Shake It Off]] for everyone. Then [[Instant Judgment]], [[Extended Bane]] and [[Judgment '
             'Surge]]. Your own feats go to [[Power Attack]] or the archery line: with 3/4 BAB, most BAB feats come later than a fighter\'s.')
    c.p(f'Lvl is the earliest inquisitor level that meets the prerequisites (ability scores aside): BAB +1 at 2nd, +6 at 8th. Teamwork feats '
        f'normally work only when an ally also has the feat; solo tactics (3rd) treats allies as having yours, for your benefit (Ask Your GM '
        f'#{ask["teamwork"]}). Feats that name a feat EitR removes are Ask Your GM #{ask["eitr"]}.', 'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('feat', '''
5 | Outflank | +4 instead of +2 when flanking. With solo tactics, an ally\'s critical hit on the foe you both flank gives you an attack of opportunity, but not the reverse (official FAQ). BAB +4. | lvl=6
5 | Paired Opportunists | Next to an ally: +4 on attacks of opportunity against foes you both threaten, and foes that provoke from the ally provoke from you. | lvl=1
5 | Shake It Off | +1 on saves per adjacent ally (max +4). | lvl=1
4 | Precise Strike | +1d6 precision damage when you and an ally flank. Dex 13, BAB +1. | lvl=2
4 | Coordinated Shot | +1 on ranged attacks against a foe your ally threatens without giving it cover (+2 if that ally flanks it). Point-Blank Shot. | lvl=1
4 | Enfilading Fire | +2 on ranged attacks against a foe flanked by an ally. Point-Blank Shot, Precise Shot and one other teamwork feat. | lvl=3
4 | Seize the Moment | When an ally confirms a critical hit on a foe you threaten, you get an attack of opportunity on it. Combat Reflexes and Improved Critical. | lvl=11
4 | Target of Opportunity | When an ally hits a foe within 30 ft. of you with a ranged attack, an immediate action gives you a ranged attack on it. Point-Blank Shot, BAB +6. | lvl=8
4 | Lookout | Act in the surprise round whenever an adjacent ally could. | lvl=1
3 | Coordinated Defense | +2 CMD while adjacent to an ally (+4 against larger foes). | lvl=1
3 | Back to Back | +2 AC against flankers while adjacent to an ally. Perception 3 ranks. | lvl=3
3 | Duck and Cover | Take an adjacent ally\'s Reflex roll if it is better. | lvl=1
3 | Allied Spellcaster | +2 on caster level checks against spell resistance while adjacent to an ally. Caster level 1st. | lvl=1
3 | Coordinated Maneuvers | +2 on combat maneuver checks while adjacent to an ally (+4 to break free). | lvl=1
3 | Pack Attack | The first time you attack a foe while adjacent to an ally, an immediate action gives you a 5-foot step. BAB +1. | lvl=2
3 | Swap Places | Trade places with an adjacent ally as part of your movement. | lvl=1
2 | Escape Route | Allies don\'t provoke for moving through squares next to you. Solo tactics doesn\'t help it, since the benefit is your ally\'s. | lvl=1
2 | Tandem Trip | Roll twice on trip against a foe an ally threatens. | lvl=1
2 | Shield Wall | A bigger shield bonus next to an ally with a shield. Shield Proficiency. | lvl=1
''', title='Teamwork feats (solo tactics makes them yours)', sort=True)
    c.rated('feat', '''
5 | Instant Judgment | Pronounce or change a judgment as an immediate action, freeing your swift action for bane or a quickened spell. Second judgment. | lvl=8
4 | Extended Bane | Add Wis bonus to your bane rounds a day. | lvl=5
4 | Judgment Surge | Once a day, your judgments count as 3 levels higher. | lvl=1
4 | Shared Judgment | Give one adjacent ally your judgment in place of your second judgment (two allies at 16th). Second judgment. | lvl=8
4 | Spell Bane | +2 on your spell DCs against your bane\'s creature type. | lvl=5
4 | Baneful Judgment | A swift action, a Knowledge check and a round of bane: one more judgment (not healing) against that creature for a few rounds. Bane, judgment and monster lore. | lvl=5
3 | Extra Bane | 3 more bane rounds a day. | lvl=5
3 | Branded for Retribution | A standard action and 3 bane rounds: a touch brands a foe, and allies\' weapons gain your bane against it for a round. | lvl=5
3 | Favored Judgment | Judgment bonuses +1 against one favored-enemy type. Wis 13. | lvl=1
3 | Righteous Healing | Cure spells heal 1 + 1 per three inquisitor levels more while a judgment is active. | lvl=1
3 | Intimidating Bane | +2 on Dazzling Display against your bane\'s type, and they stay shaken while bane lasts. Dazzling Display, Weapon Focus, character level 8. | lvl=8
2 | Double Bane | Bane on two weapons (2 rounds a round). Two-Weapon Fighting. | lvl=5
2 | Heavenly Bane | Your bane weapon counts as good and lawful for DR. Smiting judgment covers much of it. | lvl=5
''', title='Judgment and bane feats', sort=True)
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage, rising every 4 BAB, +50% two-handed. Str 13, BAB +1. | lvl=2; eitr=X:Removed. Risky Strike gives the same trade to everyone.
4 | Improved Initiative | +4 initiative, on top of cunning initiative. | lvl=1
4 | Furious Focus | No Power Attack penalty on your first attack each turn with a two-handed weapon. | lvl=2; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
4 | Weapon Focus | +1 attack with one weapon. BAB +1. | lvl=2; eitr=3:Applies to a whole weapon group.
3 | Combat Reflexes | Extra attacks of opportunity; with Paired Opportunists you take many. | lvl=1
3 | Improved Critical | Double the threat range. BAB +8. | lvl=11; eitr=4:Applies to a whole weapon group.
3 | Critical Focus | +4 to confirm criticals. BAB +9. | lvl=12
3 | Dazing Assault | –5 on attacks to daze everyone you hit (Fortitude). Power Attack, BAB +11. | lvl=15; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Vital Strike | Double the weapon dice on an attack action. BAB +6. | lvl=8
3 | Dazzling Display | Demoralize every foe within 30 ft. as a full-round action; stern gaze helps. Weapon Focus. | lvl=2
3 | Shatter Defenses | Shaken foes you hit are flat-footed to you. Dazzling Display, BAB +6. | lvl=8
3 | Martial Weapon Proficiency | Proficiency with one martial weapon, if your deity\'s weapon is a poor one. | lvl=1; eitr=4:Removed. Weapon Proficiency gives a whole fighter weapon group.
2 | Two-Weapon Fighting | Fight with two weapons. Dex 15. | lvl=1; eitr=3:Altered.
''', title='Melee', sort=True)
    c.rated('feat', f'''
5 | Point-Blank Shot | +1 attack and damage within 30 ft. The gate for an archer. | lvl=1; eitr=3:Now needs Precise Shot.
5 | Rapid Shot | One more arrow on a full attack, –2 on all. Dex 13, Point-Blank Shot. | lvl=1; eitr=3:Needs Dex 13 and Precise Shot.
4 | Precise Shot | No –4 for shooting into melee. Point-Blank Shot. | lvl=1; eitr=4:No prerequisite now.
4 | Manyshot | Two arrows with your first full-attack shot. Dex 17, Rapid Shot, BAB +6. | lvl=8
4 | Deadly Aim | –1 ranged attack for +2 damage, rising every 4 BAB. Dex 13, BAB +1. | lvl=2; eitr=X:Removed. Risky Strike gives the same trade to everyone.
3 | Clustered Shots | Total a full attack\'s damage before DR. Point-Blank Shot, Precise Shot, BAB +6. | lvl=8
3 | Improved Precise Shot | Ignore cover and concealment short of total. Dex 19, BAB +11. | lvl=15
''', title='Archery', sort=True)
    c.rated('feat', '''
4 | Quicken Spell | Cast a spell as a swift action, at four levels higher. With Instant Judgment you can quicken and judge in one round. | lvl=1
4 | Iron Will | +2 Will. | lvl=1
3 | Improved Iron Will | Reroll one Will save a day. Iron Will. | lvl=1
3 | Toughness | +3 hit points, +1 per Hit Die past 3rd. | lvl=1
3 | Divine Interference | An immediate action: spend a spell slot to make a foe reroll a hit on an ally, at a penalty equal to the spell level. Caster level 10th. | lvl=10
3 | Combat Casting | +4 on concentration to cast defensively or while grappled. | lvl=1
3 | Persuasive | +2 Diplomacy and Intimidate (+4 at 10 ranks). For a face. | lvl=1
2 | Skill Focus | +3 on one skill (+6 at 10 ranks). | lvl=1
''', title='Casting, defense and skills', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='T is the bonus teamwork feat at 3rd and every three levels. With 3/4 BAB, Power Attack, Deadly Aim and Weapon Focus wait for '
                 'BAB +1 at 2nd, so the 1st-level picks are feats without a BAB need. Other prerequisites: Outflank BAB +4; Enfilading Fire '
                 'Point-Blank Shot, Precise Shot and another teamwork feat; Manyshot Dex 17 and BAB +6; Instant and Shared Judgment second '
                 'judgment (8th); Improved Critical BAB +8; Critical Focus BAB +9; Divine Interference caster level 10; Dazing Assault and '
                 'Improved Precise Shot BAB +11. The judge uses a weapon it is proficient with: its deity\'s, or one from a trait. A non-human '
                 'drops the second 1st-level feat. Under EitR, drop Power Attack and Deadly Aim (Risky Strike is free) and take Precise '
                 'Shot before Point-Blank Shot.')
