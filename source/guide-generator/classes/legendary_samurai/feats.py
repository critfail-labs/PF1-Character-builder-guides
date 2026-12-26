"""Legendary Samurai tome: feats by role and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text. Lvl is the earliest legendary samurai level that meets the
prerequisites; Quick Draw and the Vital Strike line are free from the class. EitR facts are from data/eitr.json and text/eitr.json.
"""

PLAN_COLUMNS = ['Iaijutsu master', 'Daimyo', 'Skirmisher (nodachi)']
PLANS = [
    ('1', 'Power Attack · Extra Iaijutsu Technique (human)', 'Power Attack · Intimidating Prowess (human)', 'Power Attack · Furious Focus (human)'),
    ('3', 'Weapon Focus (katana)', 'Weapon Focus (katana)', 'Weapon Focus (nodachi)'),
    ('5', 'Iaijutsu Expert', 'Dazzling Display', 'Iaijutsu Expert'),
    ('6 free', 'Vital Strike', 'Vital Strike', 'Vital Strike'),
    ('7', 'Extra Iaijutsu Technique', 'Shatter Defenses', 'Extra Iaijutsu Technique'),
    ('9', 'Improved Critical (katana)', 'Cornugon Smash', 'Improved Critical (nodachi)'),
    ('11', 'Devastating Strike', 'Iaijutsu Expert', 'Devastating Strike'),
    ('11 free', 'Improved Vital Strike', 'Improved Vital Strike', 'Improved Vital Strike'),
    ('13', 'Critical Focus', 'Extra Iaijutsu Technique', 'Cornugon Smash'),
    ('15', 'Staggering Critical', 'Improved Critical (katana)', 'Critical Focus'),
    ('16 free', 'Greater Vital Strike', 'Greater Vital Strike', 'Greater Vital Strike'),
    ('17', 'Extra Iaijutsu Technique', 'Devastating Strike', 'Staggering Critical'),
    ('19', 'Lightning Reflexes', 'Improved Initiative', 'Lightning Reflexes'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Feats by role; feat plans to 20th', key='feats')
    c.bottom('You get no bonus feats beyond [[Quick Draw]] and the [[Vital Strike]] line, so be choosy: [[Power Attack]], then more techniques '
             '([[Extra Iaijutsu Technique]]) and better DCs ([[Iaijutsu Expert]]), then critical hits.')
    c.p(f'Lvl is the earliest level that meets the prerequisites (ability scores aside). Feats that name a feat EitR removes are Ask Your GM '
        f'#{ask["eitr"]}.', 'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('feat', '''
5 | Extra Iaijutsu Technique | One more technique. Repeatable, and the best use of a spare slot all game. | lvl=1
5 | Iaijutsu Expert | +2 DC on one technique and +1 on all the others. | lvl=1
4 | Wizened Samurai | Wisdom in place of Charisma for all class abilities, and +2 on one Wis skill. Only before or at 1st level. Pairs with dwarves and oreads. | lvl=1
3 | Scholarly Samurai | The same with Intelligence, for more skills. Only before or at 1st level. | lvl=1
3 | Legacy Weapon | A masterwork weapon worth up to 500 gp, +1 damage with it, and it can be enhanced as if you had [[Craft Magic Arms and Armor]]. 1st level only. | lvl=1
1 | Blind Warrior | You are permanently blind in return for blindsense and a short blindsight. A roleplaying choice. | lvl=1
''', title='The class\'s own feats (THIRD-PARTY, Legendary Games)', sort=True)
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage, rising every 4 BAB, +50% in two hands. | lvl=1; eitr=X:Removed. Risky Strike gives the same trade to everyone.
4 | Weapon Focus | +1 attack with one weapon, and the gate to [[Dazzling Display]] and [[Slashing Grace]]. | lvl=1; eitr=4:Applies to a whole weapon group.
4 | Improved Critical | Double the threat range: a katana threatens on 15 to 20. | lvl=8; eitr=4:Applies to a whole weapon group.
4 | Devastating Strike | +2 damage for each extra Vital Strike die roll, +6 at most, and a critical hit multiplies it. | lvl=9
4 | Critical Focus | +4 to confirm critical hits; the gate to the critical feats. | lvl=9
4 | Furious Focus | No Power Attack penalty on your first attack each turn, but the weapon must really be in both hands. For the Skirmisher and the Oni Warrior. | lvl=1; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Staggering Critical | Critical hits stagger (Fortitude halves the time). | lvl=13
3 | Blinding Critical | Critical hits blind (Fortitude for dazzled). | lvl=15
3 | Improved Devastating Strike | The Devastating Strike bonus also helps confirm critical hits. | lvl=13
3 | Staggering Blow | –2 on a Vital Strike attack to stagger the foe (Fortitude, Str-based). Once it recovers, that foe is immune for 24 hours. | lvl=8; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Death or Glory | One attack as a full-round action at +4 or more on attack, damage and confirmation against Large or larger foes, and it works with Vital Strike. The foe gets an attack back. | lvl=6; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Slashing Grace | Dex to damage with one light or one-handed slashing weapon. For [[Alternate feature: Samurai\'s Finesse]]. Your other hand must be free, so no sheathe block. | lvl=1; eitr=4:Its prerequisite Weapon Finesse is removed by EitR. ASK YOUR GM.
2 | Furious Finish | Maximum Vital Strike dice while raging, but the rage ends. Oni Warrior only. | lvl=6
2 | Painful Blow | Twice a day a Vital Strike hit forces concentration checks. | lvl=6
''', title='The strike (official)', sort=True)
    c.rated('feat', f'''
4 | Intimidating Prowess | Add Str to Intimidate as well as Cha. | lvl=1
4 | Cornugon Smash | A free demoralize whenever a Power Attack does damage. Intimidate 6 ranks. | lvl=6; eitr=4:It names Power Attack. {E}
4 | Hurtful | After you demoralize a foe in reach, one more melee attack as a swift action. | lvl=1; eitr=4:It names Power Attack. {E}
4 | Shatter Defenses | Shaken or frightened foes you hit are flat-footed to you. Follows [[Nightmare Slash]] perfectly. | lvl=6
3 | Dazzling Display | Frighten everyone within 30 ft. as a full-round action. [[Soul-Rending Shout]] does it better, so take this only for Shatter Defenses. | lvl=1
3 | Dreadful Carnage | Drop a foe and demoralize every enemy within 30 ft. BAB +11. | lvl=11; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Gory Finish | Drop a foe with an attack action, then demoralize those nearby as a swift action. | lvl=1
3 | Combat Reflexes | More attacks of opportunity. Only one a round can be an iaijutsu strike. | lvl=1
3 | Improved Initiative | +4 initiative. | lvl=1
3 | Lightning Reflexes | +2 Reflex, your weak save. | lvl=1
2 | Iron Will | +2 Will. The save is already good. | lvl=1
2 | Lunge | +5 ft. reach on your turn, –2 AC. Doesn\'t stack with [[Lunging Cut]]. | lvl=6
''', title='Fear, control and staying alive (official)', sort=True)
    c.rated('feat', f'''
5 | Improved Unarmed Strike | Fists as armed, lethal attacks. The [[Master Striker]] must take it at 1st, because the archetype doesn\'t grant it. | lvl=1; for=Master Striker; eitr=X:Replaced by Unarmed Combatant (Dex 13), which the Master Striker takes in its place.
4 | Extra Rage Power | One more rage power. | for=Oni Warrior
3 | Raging Vitality | +2 more Con while raging, and rage survives unconsciousness. Con 15. | for=Oni Warrior
3 | Extra Rage | 6 more rounds of rage a day. | for=Oni Warrior
4 | Point-Blank Shot | +1 attack and damage within 30 ft. | lvl=1; for=Yumi Sniper, Gunblade Duelist; eitr=3:Now needs Precise Shot, which the Yumi Sniper has free.
4 | Deadly Aim | –1 attack for +2 ranged damage, rising with BAB. | lvl=1; for=Yumi Sniper; eitr=X:Removed. Risky Strike gives the same trade to everyone.
4 | Improved Precise Shot | Ignore cover and concealment short of total. Dex 19. | lvl=11; for=Yumi Sniper
3 | Precise Shot | Shoot into melee without the –4. Free for the Yumi Sniper. | lvl=1; for=Gunblade Duelist; eitr=4:No longer needs Point-Blank Shot.
4 | Extra Evolution | +1 evolution point for the guardian, once at 1st and again at 5th, 10th, 15th and 20th. | for=Ancestral Inheritor
2 | Resilient Eidolon | The guardian stays a while after you fall. | for=Ancestral Inheritor
4 | Mounted Combat | A Ride check negates one hit on your mount each round. | lvl=1; for=Steed Lord
3 | Indomitable Mount | A Ride check in place of one mount saving throw a round. | lvl=5; for=Steed Lord
3 | Bodyguard | Use an attack of opportunity to aid an adjacent ally\'s AC. | lvl=1; for=Yojimbo
3 | Weapon Specialization | +2 damage with your weapon. Needs fighter levels, which this class doesn\'t count: get it through [[Alternate feature: Weapon Training]] or [[Alternate feature: Bonus Feats]]. | for=Weapon Training, Bonus Feats; eitr=3:Applies to a whole weapon group.
''', title='For one archetype or path (official)', extra='for')
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lv, [a, b, d]) for lv, a, b, d in PLANS],
            note='"Free" rows are the class\'s advanced blade feats. A non-human drops the second 1st-level feat. Prerequisites: Dazzling Display '
                 'Weapon Focus; Shatter Defenses Dazzling Display and BAB +6; Cornugon Smash Power Attack and Intimidate 6 ranks; Improved Critical '
                 'BAB +8; Devastating Strike Vital Strike and BAB +9; Critical Focus BAB +9; Staggering Critical Critical Focus and BAB +13. '
                 'Under EitR, drop Power Attack (Risky Strike is free) and take a technique in its place.')
    g.feat_plans = {name: {lv: row[i] for lv, *row in PLANS} for i, name in enumerate(PLAN_COLUMNS)}
