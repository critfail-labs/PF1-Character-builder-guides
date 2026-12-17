"""Barbarian tome: feats by role and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref. Lvl is filled in by the build (guidegen/checks.py) as the
earliest single-class barbarian level that meets the prerequisites (full BAB; ability scores aside). EitR lines are from The Elephant in the
Room (Ch. 1 feat table, Appendices I and II); EitR has no barbarian errata in Appendix III, but its feat changes still apply.
"""

PLAN_COLUMNS = ['Two-handed striker', 'Pouncing beast (beast totem)', 'Spell-breaker tank']
# A barbarian gets a feat at every odd level; a human adds one at 1st (the second feat shown at 1st).
PLANS = [
    ('1', 'Power Attack · Furious Focus (human)', 'Power Attack · Improved Initiative (human)', 'Power Attack · Iron Will (human)'),
    ('3', 'Weapon Focus (greatsword)', 'Extra Rage Power', 'Toughness'),
    ('5', 'Improved Initiative', 'Improved Natural Attack (claw)', 'Extra Rage Power'),
    ('7', 'Iron Will', 'Iron Will', 'Improved Initiative'),
    ('9', 'Improved Critical (greatsword)', 'Rending Claws', 'Improved Iron Will'),
    ('11', 'Critical Focus', 'Eldritch Claws', 'Extra Rage Power'),
    ('13', 'Staggering Critical', 'Extra Rage Power', 'Raging Brutality'),
    ('15', 'Raging Brutality', 'Raging Brutality', 'Great Fortitude'),
    ('17', 'Improved Iron Will', 'Improved Iron Will', 'Extra Rage Power'),
    ('19', 'Sickening Critical', 'Toughness', 'Lightning Reflexes'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Barbarian feats, then feats by role; feat plans to 20th', key='feats')
    c.bottom('[[Power Attack]] at 1st, always. Then [[Extra Rage Power]] is the barbarian\'s best feat: your rage powers are stronger than most '
             'feats. Add [[Improved Initiative]] and [[Iron Will]], [[Furious Focus]] for a two-hander, and the critical line ([[Improved Critical]], '
             '[[Critical Focus]], [[Staggering Critical]]) from 9th. A Core barbarian also wants [[Raging Vitality]]; an Unchained one gains '
             f'little from it (Ask Your GM #{ask["feats"]}).')
    c.p(f'Lvl is the earliest barbarian level that meets the prerequisites (ability scores aside). Feats that name Core rage\'s Strength and '
        f'Constitution bonus need a ruling for Unchained rage (Ask Your GM #{ask["feats"]}). Feats that name a feat EitR removes are Ask Your '
        f'GM #{ask["eitr"]} at a table that uses it.', 'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    F = f'ask={ask["feats"]}'
    c.rated('feat', f'''
5 | Extra Rage Power | One more rage power; take it as often as you like. Most rage powers beat a general feat. |
4 | Raging Brutality | While raging and using Power Attack, spend 3 rounds of rage as a swift action to add Con to melee and thrown damage this turn (1-1/2 Con two-handed). BAB +12. | eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Extra Rage | 6 more rounds of rage a day. Only if you run out before 6th or so. |
3 | Raging Vitality | Core rage: +2 more Con while raging, and rage doesn't end when you fall unconscious. Unchained rage gives no Con, so only the second half applies. Con 15. | {F}
3 | Ferocious Tenacity | Half-orc or orc with ferocity. Once a day when a hit would kill you, spend rounds of rage to cut its damage. |
3 | Raging Throw | Spend a round of rage to add Con to a bull rush, and slam the foe into others for Str + Con damage. Needs Improved Bull Rush, Power Attack and BAB +6. | eitr=2:Its prerequisites Power Attack and Improved Bull Rush are removed by EitR. {E}
2 | Raging Deathblow | Greater rage. Regain a round of rage (2 on a critical) when you drop a foe of CR at least your level. |
2 | Blood Vengeance | Half-orc or orc. When an ally falls, enter a weaker rage, or add +2 to Core rage's Str and Con. | {F}
''', title='Barbarian and rage feats', sort=True)
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage, rising every 4 BAB, +50% two-handed. Every barbarian takes it at 1st. | eitr=X:Removed. Risky Strike gives the same trade to everyone with BAB +1.
4 | Furious Focus | No Power Attack penalty on your first attack each turn with a two-handed weapon. Great on a charge or a single attack. | eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
4 | Weapon Focus | +1 attack with one weapon. | eitr=4:Needs BAB +1 and covers a whole weapon group.
4 | Improved Critical | Double the threat range of one weapon. Pairs with a greatsword, falchion or scimitar. | eitr=4:Covers a whole weapon group.
3 | Cleave | A standard action: if you hit, attack a second adjacent foe. | eitr=3:Needs only Str 13 and BAB +1 (no Power Attack).
3 | Great Cleave | Cleave keeps going while you hit. |
3 | Vital Strike | Double the weapon dice on one attack-action attack. Not on a charge (official FAQ). |
3 | Step Up | Follow a foe's 5-ft. step so it can't escape your full attack. |
3 | Lunge | +5 ft. reach for a turn at –2 AC. |
2 | Cleaving Finish | One free attack on another foe when you drop one. | eitr=2:Its prerequisites Power Attack and Cleave change with EitR. {E}
3 | Dreadful Carnage | Drop a foe and demoralize every enemy within 30 ft. as a free action. Str 15, Furious Focus, BAB +11. | eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Improved Vital Strike | Triple the weapon dice on one attack-action attack. For a barbarian who moves a lot. |
2 | Devastating Strike | +2 per extra Vital Strike die. |
2 | Pushing Assault | Trade the Power Attack damage for a 5-ft. push (10 ft. two-handed). | eitr=2:Its prerequisite Power Attack is removed by EitR. {E}
''', title='Two-handed weapons and damage', sort=True)
    c.rated('feat', f'''
4 | Improved Initiative | +4 initiative. Rage and charge first. |
4 | Iron Will | +2 Will, your weak save. |
4 | Critical Focus | +4 to confirm criticals, and the gate to the critical feats. |
3 | Staggering Critical | Criticals stagger (Fortitude). |
3 | Sickening Critical | Criticals sicken for a minute, no save. |
3 | Bleeding Critical | Criticals add 2d6 bleed. |
3 | Improved Iron Will | Reroll one Will save a day. |
3 | Toughness | +3 hit points, +1 per Hit Die past 3rd. |
3 | Combat Reflexes | More attacks of opportunity: for reach weapons, unexpected strike and taunting stance. |
3 | Great Fortitude | +2 Fortitude: makes a good save great. |
2 | Lightning Reflexes | +2 Reflex. |
2 | Diehard | Stay conscious below 0 hit points. Needs Endurance. |
2 | Endurance | Only as the prerequisite for Diehard. |
3 | Fight On | Dwarf, half-orc or orc. Once a day, temporary hit points equal to your Con modifier as you drop to 0. |
3 | Fey Foundling | 1st level only. +2 hit points per die of magical healing, and +2 on saves against death effects. |
2 | Dodge | +1 dodge AC. The gate to Mobility and Spring Attack. | eitr=2:Merged with Mobility.
2 | Spring Attack | Move, attack and move on. Needs Dodge, Mobility and BAB +4. |
2 | Stalwart | Trade the dodge AC from fighting defensively or total defense for DR that stacks with yours. Needs Diehard. |
2 | Bodyguard | Use an attack of opportunity to aid an adjacent ally's AC. For a defender with Combat Reflexes. |
2 | In Harm's Way | Take the hit for the ally you guard with Bodyguard. |
2 | Stand Still | Stop a foe that moves past you. Combat Reflexes. | eitr=X:Removed. The hamstring maneuver does the job.
3 | Combat Stamina | A stamina pool for Unchained combat tricks on your combat feats. | ask={ask["stamina"]}
''', title='Defense, critical and general feats', sort=True)
    c.rated('feat', f'''
3 | Dazzling Display | A full-round action to demoralize every foe within 30 ft. Needs Weapon Focus. |
3 | Shatter Defenses | Shaken and frightened foes are flat-footed against you. |
3 | Cornugon Smash | Damage with Power Attack and demoralize as a free action. Intimidate 6 ranks. | eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Hurtful | A swift-action attack on a foe you demoralize in reach. | eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
2 | Intimidating Prowess | Add Str to Intimidate as well as Cha. A Core barbarian's best Intimidate feat; with Unchained intimidating glare you already use Str. |
''', title='Intimidation', sort=True)
    c.rated('feat', f'''
3 | Improved Bull Rush | Bull rush without provoking, +2. For knockback, Raging Throw and strength stance. | eitr=X:Removed, merged into Powerful Maneuvers.
3 | Improved Trip | Trip without provoking, +2. Needs Int 13 and Combat Expertise. Knockdown stance makes it less needed. | eitr=X:Removed, merged into Deft Maneuvers.
3 | Improved Overrun | Overrun without provoking, +2. For the overbearing powers. | eitr=X:Removed, merged into Powerful Maneuvers.
3 | Greater Bull Rush | Your bull rushes provoke from allies. | eitr=3:Its prerequisites Improved Bull Rush and Power Attack are removed by EitR. {E}
2 | Greater Overrun | Your overruns knock foes prone and provoke from allies. | eitr=2:Its prerequisites Improved Overrun and Power Attack are removed by EitR. {E}
2 | Improved Sunder | Sunder without provoking. With smasher. | eitr=X:Removed, merged into Powerful Maneuvers.
2 | Improved Unarmed Strike | For a brawler barbarian or a brutal pugilist. | eitr=X:Removed, merged into Unarmed Combatant.
2 | Improved Grapple | Grapple without provoking. For a grappler. | eitr=X:Removed, merged into Unarmed Combatant.
2 | Combat Expertise | Needed only for Improved Trip. Int 13. | eitr=X:Removed. Defensive Stance is a free option.
''', title='Combat maneuvers', sort=True)
    c.rated('feat', f'''
4 | Improved Natural Attack | One natural attack deals damage one size larger. For the beast totem claws or a bite. |
3 | Rending Claws | Extra 1d6 when both claws hit one foe. Needs two claws and BAB +6. |
3 | Eldritch Claws | Natural attacks count as magic and silver for DR. Str 15, BAB +6. |
2 | Multiattack | –2 instead of –5 on secondary natural attacks. Three or more natural attacks. |
''', title='Natural weapons', sort=True)
    c.rated('feat', f'''
4 | Mounted Combat | Once a round, a Ride check to negate a hit on your mount. |
4 | Spirited Charge | Double damage on a mounted charge (triple with a lance). |
3 | Ride-By Attack | Move before and after a mounted charge. |
2 | Trample | Foes can't avoid your mounted overrun, and the mount kicks the ones you knock down. With ferocious trample. |
4 | Boon Companion | Your companion counts you as 4 levels higher (never above your character level). For the mounted fury and the burn rider. |
3 | Quick Draw | Draw a weapon as a free action: needed for a thrower. |
3 | Two-Handed Thrower | Throw with two hands for 1-1/2 Str on damage. With Quick Draw, at your full rate of attacks. Str 15. |
2 | Throw Anything | No penalty for improvised thrown weapons. | eitr=X:Removed, merged into Catch Off-Guard.
2 | Point-Blank Shot | +1 attack and damage within 30 ft. For a thrower or archer. | eitr=2:Needs Precise Shot first.
2 | Rapid Shot | One more ranged attack in a full attack. Furious barrage gives it with thrown weapons. |
2 | Exceptional Pull | +1 strength rating on a composite bow. Needs Deadly Aim. The primal hunter gets it free. | eitr=2:Its prerequisite Deadly Aim is removed by EitR. {E}
''', title='Mounted, companions and throwing', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='Prerequisites checked: Furious Focus Str 13, Power Attack and BAB +1; Improved Natural Attack BAB +4; Rending Claws and Eldritch '
                 'Claws BAB +6 (and two claws, from the lesser beast totem); Improved Critical BAB +8; Critical Focus BAB +9; Sickening '
                 'Critical BAB +11; Raging Brutality BAB +12; Staggering Critical BAB +13. A non-human drops the second 1st-level feat. Under EitR, '
                 'drop Power Attack (Risky Strike is free) and move every pick up one slot; Furious Focus and Raging Brutality need a ruling '
                 '(see [[ch:the-elephant-in-the-room]]).')
