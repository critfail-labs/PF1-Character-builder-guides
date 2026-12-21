"""Samurai tome: feats by role and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref. Lvl is the earliest single-class samurai level that meets
the prerequisites; Weapon Specialization and the Greater feats count samurai levels as fighter levels from 3rd (weapon expertise), so
they are read as taken with the chosen weapon. EitR lines are from data/eitr.json and The Elephant in the Room text.
"""

PLAN_COLUMNS = ['Katana master (warrior)', 'Naginata ronin', 'Sword saint']
# A samurai gets a feat at every odd level and a bonus combat feat at 6th, 12th and 18th (B). A human adds a feat at 1st.
PLANS = [
    ('1', 'Power Attack · Furious Focus (human)', 'Power Attack', 'Power Attack · Weapon Focus (katana) (human)'),
    ('3', 'Weapon Focus (katana)', 'Combat Reflexes', 'Improved Initiative'),
    ('5', 'Weapon Specialization (katana)', 'Weapon Focus (naginata)', 'Weapon Specialization (katana)'),
    ('6 B', 'Improved Initiative', 'Weapon Specialization (naginata)', 'Dazzling Display'),
    ('7', 'Iron Will', 'Step Up', 'Shatter Defenses'),
    ('9', 'Improved Critical (katana)', 'Improved Critical (naginata)', 'Improved Critical (katana)'),
    ('11', 'Critical Focus', 'Critical Focus', 'Critical Focus'),
    ('12 B', 'Greater Weapon Focus (katana)', 'Greater Weapon Focus (naginata)', 'Greater Weapon Focus (katana)'),
    ('13', 'Staggering Critical', 'Staggering Critical', 'Staggering Critical'),
    ('15', 'Dazing Assault', 'Iron Will', 'Blinding Critical'),
    ('17', 'Blinding Critical', 'Blinding Critical', 'Iron Will'),
    ('18 B', 'Greater Weapon Specialization (katana)', 'Greater Weapon Specialization (naginata)', 'Greater Weapon Specialization (katana)'),
    ('19', 'Improved Iron Will', 'Improved Iron Will', 'Improved Iron Will'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Feats by role; feat plans to 20th', key='feats')
    c.bottom('Weapon expertise makes the fighter\'s weapon line yours: [[Weapon Focus]] at 1st to 3rd, [[Weapon Specialization]] from 4th, '
             '[[Greater Weapon Focus]] from 8th and [[Greater Weapon Specialization]] from 12th, all with your expertise weapon. Add '
             '[[Power Attack]] and the critical line: weapon expertise already gives +2 to confirm.')
    c.p(f'Lvl is the earliest samurai level that meets the prerequisites (ability scores aside). Feats that name a feat EitR removes are Ask '
        f'Your GM #{ask["eitr"]}.', 'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('feat', f'''
5 | Weapon Specialization | +2 damage with your expertise weapon. Samurai levels count as fighter levels for it from 3rd. | lvl=4
5 | Power Attack | –1 attack for +2 damage, rising every 4 BAB, +50% two-handed. | lvl=1; eitr=X:Removed. Risky Strike gives the same trade to everyone.
4 | Weapon Focus | +1 attack with one weapon; take it with your expertise weapon. | lvl=1; eitr=3:Applies to a whole weapon group.
4 | Greater Weapon Focus | Another +1 attack with your expertise weapon (fighter level 8, which samurai levels count as). | lvl=8
4 | Greater Weapon Specialization | Another +2 damage with your expertise weapon (fighter level 12). | lvl=12
4 | Furious Focus | No Power Attack penalty on your first attack each turn with a two-handed weapon: a two-handed katana or naginata. | lvl=1; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
4 | Improved Critical | Double the threat range: a katana threatens on 15 to 20. | lvl=8; eitr=4:Applies to a whole weapon group.
4 | Critical Focus | +4 to confirm criticals, stacking with weapon expertise\'s +2; the gate to the critical feats. | lvl=9
3 | Staggering Critical | Criticals stagger (Fortitude). | lvl=13
3 | Blinding Critical | Criticals blind permanently (Fortitude for dazzled). | lvl=15
3 | Dazing Assault | –5 on attacks to daze everyone you hit (Fortitude). | lvl=11; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Vital Strike | Double the weapon dice on an attack action. A sword saint\'s iaijutsu is a full-round or standard action, so it doesn\'t combine. | lvl=6
2 | Cleave | A standard action: if you hit, attack an adjacent second foe. | lvl=1; eitr=3:Needs only Str 13 and BAB +1.
''', title='Weapons and critical hits', sort=True)
    c.rated('feat', f'''
4 | Improved Initiative | +4 initiative: challenge and strike first. A sword saint needs it most. | lvl=1
4 | Dazzling Display | Demoralize every foe within 30 ft. as a full-round action. Weapon Focus. | lvl=1
4 | Shatter Defenses | Shaken or frightened foes you hit are flat-footed to you. Pairs with terrifying iaijutsu. Dazzling Display and BAB +6. | lvl=6
3 | Combat Reflexes | Extra attacks of opportunity; with a naginata\'s reach you control a wide area. | lvl=1
3 | Step Up | Follow a foe\'s 5-foot step with your own. | lvl=1
3 | Intimidating Prowess | Add Str to Intimidate as well as Cha. | lvl=1
3 | Combat Expertise | –1 attack for +1 dodge AC; the gate to the trip and feint lines. Int 13. | lvl=1; eitr=X:Removed. Defensive Stance gives the same trade to everyone.
3 | Improved Trip | Trip without provoking, +2. Int 13 and Combat Expertise. For an [[Ironbound Sword]] with a naginata. | lvl=1; eitr=3:Its prerequisite Combat Expertise is removed by EitR. {E}
3 | Greater Trip | Foes you trip provoke attacks of opportunity. Improved Trip and BAB +6. | lvl=6
''', title='Control and fear', sort=True)
    c.rated('feat', f'''
4 | Point-Blank Shot | +1 attack and damage within 30 ft. The gate for an archer. | lvl=1
4 | Rapid Shot | One more arrow on a full attack, –2 on all. Dex 13. | lvl=1
4 | Manyshot | Two arrows with your first full-attack shot. Dex 17 and BAB +6. | lvl=6
3 | Precise Shot | No –4 for shooting into melee. | lvl=1
3 | Deadly Aim | –1 ranged attack for +2 damage, rising every 4 BAB. Dex 13. | lvl=1; eitr=X:Removed. Risky Strike gives the same trade to everyone.
3 | Improved Precise Shot | Ignore cover and concealment short of total. Dex 19 and BAB +11. | lvl=11
3 | Pinpoint Targeting | One ranged attack ignores armor and shield. BAB +16. | lvl=16
3 | Mounted Combat | Once a round, a Ride check negates a hit on your mount. Mounted archer already halves your ranged penalty. | lvl=1
''', title='Archery and mounted', sort=True)
    c.rated('feat', f'''
4 | Iron Will | +2 Will; resolve rerolls it, so this makes the reroll count. | lvl=1
3 | Improved Iron Will | Reroll one Will save a day. | lvl=1
3 | Toughness | +3 hit points, +1 per Hit Die past 3rd; more time below 0 with unstoppable. | lvl=1
3 | Diehard | Stay conscious below 0 hit points. Resolve\'s unstoppable already does this once a use. Endurance. | lvl=1
3 | Bodyguard | Use an attack of opportunity to aid an adjacent ally\'s AC. The [[Yojimbo]] gets it at 4th. | lvl=1
3 | In Harm\'s Way | Take a hit meant for the ally you are aiding. Bodyguard. | lvl=1
3 | Two-Weapon Fighting | Fight with two weapons at lower penalties. The [[Brawling Blademaster]] gets it free. Dex 15. | lvl=1
3 | Dodge | +1 dodge AC; the gate to Spring Attack. Dex 13. | lvl=1; eitr=4:Now includes Mobility.
2 | Lightning Reflexes | +2 Reflex, your weak save that resolve can\'t reroll. | lvl=1
2 | Combat Stamina | A stamina pool for Unchained combat tricks. | lvl=1; ask={ask["stamina"]}
''', title='Defense and general', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='B is the bonus combat feat at 6th, 12th and 18th. Weapon expertise picks the same weapon at 3rd, so Weapon Specialization '
                 '(fighter 4), Greater Weapon Focus (fighter 8) and Greater Weapon Specialization (fighter 12) are met at 5th, 12th and 18th. '
                 'Other prerequisites: Furious Focus Str 13 and Power Attack; Shatter Defenses Dazzling Display and BAB +6; Improved Critical '
                 'BAB +8; Critical Focus BAB +9; Dazing Assault BAB +11; Staggering Critical BAB +13; Blinding Critical BAB +15. A non-human '
                 'drops the second 1st-level feat. Under EitR, drop Power Attack (Risky Strike is free).')
