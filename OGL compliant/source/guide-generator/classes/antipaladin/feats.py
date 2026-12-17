"""Antipaladin tome: feats by role and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref; lvl is the earliest single-class antipaladin level that
meets the prerequisites (full BAB; ability scores and skill ranks noted), including the class feature a feat needs (touch of corruption at
2nd, channel negative energy at 4th; channel dice are 1d6 per two levels rounded up, so 3d6 at 5th, 4d6 at 7th, 6d6 at 11th). EitR lines
are from The Elephant in the Room (Table 1-1, Appendices I to III).
"""

PLAN_COLUMNS = ['Two-handed reaver', 'Fear and Intimidate', 'Channel smiter']
# An antipaladin gets a feat at every odd level and no class bonus feats. A human adds a feat at 1st (the second feat shown at 1st).
PLANS = [
    ('1', 'Power Attack · Furious Focus (human)', 'Power Attack · Weapon Focus (greatsword) (human)', 'Power Attack · Furious Focus (human)'),
    ('3', 'Weapon Focus (greatsword)', 'Dazzling Display', 'Extra Lay On Hands'),
    ('5', 'Extra Lay On Hands', 'Hurtful', 'Channel Smite'),
    ('7', 'Iron Will', 'Shatter Defenses', 'Lingering Smite'),
    ('9', 'Improved Critical (greatsword)', 'Cornugon Smash', 'Selective Channeling'),
    ('11', 'Critical Focus', 'Improved Critical (greatsword)', 'Extra Lay On Hands'),
    ('13', 'Staggering Critical', 'Critical Focus', 'Iron Will'),
    ('15', 'Dazing Assault', 'Staggering Critical', 'Dazing Assault'),
    ('17', 'Blinding Critical', 'Iron Will', 'Weapon Focus (greatsword)'),
    ('19', 'Improved Iron Will', 'Improved Iron Will', 'Improved Iron Will'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Antipaladin feats, then feats by role; feat plans to 20th', key='feats')
    c.bottom('An antipaladin has only ten feats: spend them on your weapon first ([[Power Attack]] and the critical line), then on what makes '
             'your class tick. [[Extra Lay On Hands]] gives two more touches of corruption. [[Channel Smite]] turns channel negative energy into '
             'extra damage on a living target. A fear build takes [[Dazzling Display]], [[Shatter Defenses]] and [[Hurtful]] to make the most of '
             'aura of cowardice.')
    c.p(f'Lvl is the earliest antipaladin level that meets the prerequisites (ability scores aside), counting the class feature a feat needs. '
        f'Feats that name a feat EitR removes are Ask Your GM #{ask["eitr"]}.', 'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('feat', f'''
5 | Extra Lay On Hands | Two more touch of corruption uses a day; stacks. The class text names this feat. | lvl=2
4 | Channel Smite | Spend a channel (two touch uses) as a swift action to add your channel negative energy damage to a melee hit on a living creature. | lvl=4
3 | Lingering Smite | Channel Smite\'s damage repeats the next round. Channel energy 3d6. | lvl=5
3 | Selective Channeling | Exclude Cha-mod targets from a channel, so you can channel next to allies. Cha 13. | lvl=4
3 | Command Undead | Spend a channel to enslave undead within 30 ft. (Will negates). For a seal-breaker or necromantic antipaladin. | lvl=4
3 | Crusader\'s Fist | Spend a touch of corruption use to add its damage to an unarmed hit. Improved Unarmed Strike and BAB +6. For the [[Iron Tyrant]]. | lvl=6
3 | Extra Channel | Two more channels a day. Its Special line names only the paladin, so how it counts for an antipaladin (who channels from touch uses) is unclear. | lvl=4; ask={ask["interactions"]}
2 | Channel Viciousness | Spend a channel to give allies\' melee weapons vicious for minutes equal to your Cha bonus. Channel energy 4d6, Hidden Battle God only. | lvl=7; ask={ask["patron"]}
2 | Angelbane Strike | Channel Smite against good targets treats 1s as 2s, and more against good outsiders and divine casters. Demon lord patron, caster level 5th. | lvl=8; ask={ask["patron"]}
2 | Touch of Evil | Three channels and a touch: the target saves or obeys a suggestion. Channel energy 6d6. | lvl=11
2 | Fiendish Obedience | A daily obedience to a fiendish patron for skill bonuses and, with enough Hit Dice, boons. Knowledge (religion) 3 ranks. | lvl=3; ask={ask["patron"]}
''', title='Antipaladin feats', sort=True)
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage, rising every 4 BAB, +50% two-handed. Every Str antipaladin takes it at 1st. | lvl=1; eitr=X:Removed. Risky Strike gives the same trade to everyone.
4 | Furious Focus | No Power Attack penalty on your first attack each turn with a two-handed weapon. | lvl=1; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
4 | Improved Critical | Double the threat range of one weapon. It doesn\'t stack with keen, so don\'t spend boon points on keen once you have it. | lvl=8; eitr=4:Applies to a whole weapon group.
3 | Weapon Focus | +1 attack with one weapon; the gate to Dazzling Display. | lvl=1; eitr=3:Applies to a whole weapon group.
3 | Critical Focus | +4 to confirm criticals, and the gate to the critical feats. | lvl=9
3 | Staggering Critical | Criticals stagger (Fortitude). | lvl=13
3 | Blinding Critical | Criticals blind permanently (Fortitude for dazzled). | lvl=15
3 | Dazing Assault | –5 on attacks to daze everyone you hit (Fortitude). Aura of despair makes the save harder. | lvl=11; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Vital Strike | Double the weapon dice on a single attack-action attack. | lvl=6
3 | Cleave | A standard action: if you hit, attack an adjacent second foe. | lvl=1; eitr=3:Needs only Str 13 and BAB +1.
''', title='Two-handed weapons and critical hits', sort=True)
    c.rated('feat', f'''
4 | Dazzling Display | A full-round action: Intimidate to demoralize every foe within 30 ft. who sees you. Weapon Focus. | lvl=1
4 | Shatter Defenses | Shaken, frightened or panicked foes you hit are flat-footed to you. Dazzling Display and BAB +6. | lvl=6
4 | Hurtful | When you demoralize a foe in reach, a swift-action melee attack against it. Str 13 and Power Attack. | lvl=1; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Cornugon Smash | Damage with Power Attack lets you demoralize as a free action. Intimidate 6 ranks. | lvl=6; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Enforcer | Nonlethal melee damage lets you demoralize as a free action. Intimidate 1 rank. | lvl=1
3 | Intimidating Prowess | Add Str to Intimidate as well as Cha. | lvl=1
3 | Dreadful Carnage | Drop a foe and demoralize everyone within 30 ft. as a free action. Str 15, Furious Focus and BAB +11. | lvl=11; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
''', title='Fear and Intimidate', sort=True)
    c.rated('feat', f'''
4 | Shield Focus | +1 shield AC. | lvl=1; eitr=4:Also +4 AC against ranged weapons.
3 | Combat Reflexes | Extra attacks of opportunity (Dex bonus). | lvl=1
3 | Improved Shield Bash | Keep your shield bonus when you bash with it. | lvl=1
3 | Fortified Armor Training | Turn a critical hit into a normal hit; your armor or shield breaks. | lvl=1
3 | Toughness | +3 hit points, +1 per Hit Die past 3rd. Worth more to a class that can\'t heal itself. | lvl=1
2 | Step Up | Follow a foe\'s 5-foot step with your own. | lvl=1
''', title='Shield and tank', sort=True)
    c.rated('feat', f'''
4 | Improved Initiative | +4 initiative: smite or touch before the foe acts. | lvl=1
3 | Mounted Combat | Once a round, a Ride check to negate a hit on your mount. For a seal-breaker on a corpse mount. | lvl=1
3 | Ride-By Attack | Move before and after a mounted charge. | lvl=1
3 | Spirited Charge | Double damage on a mounted charge, triple with a lance. | lvl=3
3 | Augment Summoning | Summoned creatures get +4 Str and Con. Spell Focus (conjuration). Whether it covers the fiendish servant (a spell-like ability) is not stated. | lvl=1; ask={ask["servant"]}
3 | Combat Stamina | A stamina pool for Unchained combat tricks. | lvl=1; ask={ask["stamina"]}
2 | Iron Will | +2 Will. Your Will is already good and unholy resilience adds Cha, so take it late. | lvl=1
2 | Improved Iron Will | Reroll one Will save a day. | lvl=1
''', title='General, mounted and summoning', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='Prerequisites checked: Furious Focus Str 13, Power Attack and BAB +1; Dazzling Display Weapon Focus; Hurtful Str 13 and Power '
                 'Attack; Shatter Defenses Dazzling Display and BAB +6; Cornugon Smash Power Attack and Intimidate 6 ranks; Improved Critical '
                 'BAB +8; Critical Focus BAB +9; Dazing Assault BAB +11; Staggering Critical BAB +13; Blinding Critical BAB +15; Channel Smite '
                 'at 4th (channel negative energy); Lingering Smite Channel Smite and channel 3d6 (5th). A non-human drops the second '
                 '1st-level feat. Under EitR, drop Power Attack (Risky Strike is free); Furious Focus, Hurtful, Cornugon Smash and Dazing '
                 'Assault need a ruling (see [[ch:the-elephant-in-the-room]]).')
