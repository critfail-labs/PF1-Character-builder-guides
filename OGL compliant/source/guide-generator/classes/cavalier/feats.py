"""Cavalier tome: feats by role, teamwork feats, and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref; lvl is the earliest single-class cavalier level that
meets the prerequisites (full BAB; skill ranks count as one rank a level), including the class feature a feat needs (tactician and
the mount at 1st, expert trainer at 4th, banner at 5th). EitR lines are from The Elephant in the Room (Table 1-1, Appendices I to III).
"""

PLAN_COLUMNS = ['Lance charger (sword)', 'Dragon tactician', 'Halfling wolf rider']
# A cavalier gets a feat at every odd level, a bonus combat feat at 6th, 12th and 18th, and a teamwork feat from tactician at 1st, 9th
# and 17th (shown after "teamwork:"). A human adds a feat at 1st (marked "human"). The orders of the sword and the paw add a mounted feat at 8th.
PLANS = [
    ('1', 'Mounted Combat · Power Attack (human) · teamwork: Pack Attack',
          'Power Attack · Mounted Combat (human) · teamwork: Paired Opportunists',
          'Mounted Combat · teamwork: Pack Attack'),
    ('3', 'Ride-By Attack', 'Combat Reflexes', 'Ride-By Attack'),
    ('5', 'Spirited Charge', 'Practiced Tactician', 'Spirited Charge'),
    ('6 B', 'Weapon Focus (lance)', 'Ride-By Attack', 'Power Attack'),
    ('7', 'Shield Focus', 'Shake It Off', 'Toughness'),
    ('8 O', 'Trample (mounted mastery)', '—', 'Trample (canine ferocity)'),
    ('9', 'Mounted Shield · teamwork: Outflank', 'Spirited Charge · teamwork: Outflank', 'Improved Initiative · teamwork: Paired Opportunists'),
    ('11', 'Critical Focus', 'Improved Critical (longsword)', 'Critical Focus'),
    ('12 B', 'Mounted Blade', 'Seize the Moment', 'Mounted Blade'),
    ('13', 'Staggering Critical', 'Chain Challenge', 'Staggering Critical'),
    ('15', 'Iron Will', 'Iron Will', 'Iron Will'),
    ('17', 'Blinding Critical · teamwork: Coordinated Charge', 'Practiced Tactician · teamwork: Coordinated Charge',
           'Blinding Critical · teamwork: Coordinated Charge'),
    ('18 B', 'Mounted Onslaught', 'Critical Focus', 'Mounted Onslaught'),
    ('19', 'Improved Iron Will', 'Improved Iron Will', 'Improved Iron Will'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Mounted and cavalier feats, teamwork feats, then feats by role; feat plans to 20th', key='feats')
    c.bottom('Take the mounted line first: [[Mounted Combat]] at 1st, [[Ride-By Attack]] and [[Spirited Charge]] by 5th. Spirited Charge '
             'doubles a lance charge\'s damage three times over. Then [[Power Attack]] and the critical line, which pays off once mighty '
             'charge doubles your threat range at 11th. Pick teamwork feats your party will use: tactician hands them out for free, '
             'so [[Outflank]], [[Paired Opportunists]] and [[Coordinated Charge]] work even if no one else took them.')
    c.p(f'Lvl is the earliest cavalier level that meets the prerequisites (ability scores aside), counting skill ranks at one a level and the '
        f'class feature a feat needs. Feats that name a feat EitR removes are Ask Your GM #{ask["eitr"]}.', 'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('feat', f'''
5 | Mounted Combat | Once a round, a Ride check (an immediate action) negates a hit on your mount. The gate to every mounted feat. | lvl=1
5 | Ride-By Attack | On a mounted charge, move, attack and keep moving; no attack of opportunity from the foe you charged. | lvl=1
5 | Spirited Charge | Double damage on a mounted charge with a melee weapon, triple with a lance. The cavalier\'s signature feat. | lvl=1; ask={ask["charge"]}
4 | Mounted Shield | Add your shield bonus (with Shield Focus) to your mount\'s AC and to Mounted Combat checks. Shield Focus. | lvl=1
4 | Trample | A mounted overrun can\'t be avoided, and your mount gets a hoof attack on a foe you knock down. | lvl=1
3 | Mounted Onslaught | Overrun more than one creature in a turn (–5 per extra attempt). Trample and Ride 5 ranks. | lvl=5
3 | Unseat | A lance hit on a mounted charge gives a free bull rush to knock the rider off. Str 13, Power Attack, Improved Bull Rush. | lvl=1; eitr=3:Str 13, Ride 1 rank, Mounted Combat, Powerful Maneuvers and BAB +1 (no Power Attack or Improved Bull Rush).
3 | Armored Rider | No armor check penalty on Ride, and you stay in the saddle if knocked out. Ride 3 ranks. Your mount already waives it. | lvl=3
3 | Mounted Blade | When a Ride-By Attack hits, attack a foe adjacent to the first at –5. Ride 3 ranks. | lvl=3
3 | Trick Riding | In light or no armor, Ride tasks of DC 15 or less need no roll, and Mounted Combat works twice a round. Ride 9 ranks. | lvl=9
3 | Mounted Skirmisher | Full attack after your mount moves its speed or less. Trick Riding and Ride 14 ranks, so light armor too. | lvl=14
2 | Mounted Archery | Halves the penalty for ranged attacks while mounted. For a [[Luring Cavalier]] or a mounted [[Musketeer]]. | lvl=1
2 | Cavalry Formation | Share space with, and charge through, an allied mount whose rider has it. | lvl=1
''', title='Mounted combat', sort=True)
    c.rated('feat', f'''
5 | Practiced Tactician | One more use of tactician a day; you can take it more than once. | lvl=1
4 | Monstrous Mount | Pick a monstrous mount (an exotic beast) in place of an animal. Handle Animal and Ride 4 ranks, effective druid level 4. | lvl=4; ask={ask["mount_slots"]}
4 | Huntmaster | A horse mount counts you as one level higher, and +2 on Handle Animal with horses. Human only. | lvl=1
4 | Horse Master | Your character level sets your mount\'s level, for a multiclassed cavalier. Expert trainer and Ride 6 ranks. | lvl=6
3 | Chain Challenge | When your challenge target drops, challenge a new foe within 30 ft. without spending a use (Cha bonus times). Character level 7th. | lvl=7
3 | Undersized Mount | Ride a creature of your own size: a Medium rider on a Medium wolf or axe beak. | lvl=1
3 | Wolf Rider | Pick a wolf as your mount (with Undersized Mount, or at effective level 7th). Knowledge (nature) 1 rank. | lvl=1
3 | Celestial Servant | Your mount gets the celestial template and becomes a magical beast. Aasimar only. | lvl=1; ask={ask["races"]}
3 | Beast Rider | Adds elephant, pteranodon, rhinoceros, stegosaurus or triceratops to your mount list at +2 effective druid level. Character level 7th, half-orc or orc. | lvl=7
2 | Bully Breed | Your mount can demoralize as a move action after it damages a foe. Handle Animal and Intimidate 4 ranks. | lvl=4
2 | Banner of Doom | Enemies within 60 ft. of your banner take –2 on saves against fear. BAB +8, banner, tiefling. | lvl=8; ask={ask["races"]}
2 | Leadership | A cohort and followers. Character level 7th. | lvl=7; ask={ask["leadership"]}
''', title='Cavalier and mount feats', sort=True)
    c.p('Tactician grants a teamwork feat to every ally within 30 ft. who can see and hear you, even without its prerequisites, for 3 rounds '
        'plus 1 per two levels. Your mount is an ally too. Teamwork feats that need an adjacent ally or a flank give the most.', 'small')
    c.rated('feat', f'''
5 | Outflank | When you and an ally with it flank a foe, the flanking bonus becomes +4, and your crits give the ally an attack of opportunity. BAB +4. | lvl=4
5 | Paired Opportunists | +4 on attacks of opportunity next to an ally with it, and you both threaten when one provokes. | lvl=1
4 | Coordinated Charge | When an ally with it charges, you charge the same foe as an immediate action. Two other teamwork feats and BAB +10. | lvl=10
4 | Pack Attack | Next to an ally with it, an immediate-action 5-foot step the first time you attack a foe, even after moving. BAB +1. | lvl=1
4 | Precise Strike | +1d6 precision damage when you flank with an ally who has it. Dex 13. | lvl=1
4 | Shake It Off | +1 on saves for each adjacent ally with it (max +4). | lvl=1
3 | Seize the Moment | When an ally with it confirms a critical on a foe you threaten, you get an attack of opportunity. Combat Reflexes and Improved Critical. | lvl=8
3 | Lookout | Act in the surprise round if an adjacent ally with it can. | lvl=1
3 | Coordinated Maneuvers | +2 on combat maneuvers next to an ally with it (+4 to break a grapple). | lvl=1
3 | Shield Wall | Your shield bonus rises when the adjacent ally with it carries a shield. | lvl=1
3 | Target of Opportunity | When an ally with it hits a foe within 30 ft. at range, a ranged attack at it. Point-Blank Shot and BAB +6. For the [[Musketeer]]. | lvl=6
3 | Escape Route | An adjacent ally with it moves through your squares without provoking. | lvl=1
2 | Broken Wing Gambit | A free action after a hit gives the foe +2 to hit you; an ally with it gets an attack of opportunity if it attacks you. Bluff 5 ranks. | lvl=5
2 | Swap Places | Trade places with an adjacent ally with it as part of your move. | lvl=1
2 | Back to Back | +2 AC against flanking when an adjacent ally with it is flanked too. Perception 3 ranks. | lvl=3
2 | Duck and Cover | Use the better Reflex roll of you and an adjacent ally with it. | lvl=1
2 | Tandem Trip | Roll twice to trip a foe threatened by an ally with it. | lvl=1
''', title='Teamwork feats', sort=True)
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage, rising every 4 BAB, +50% two-handed. Spirited Charge multiplies it. | lvl=1; eitr=X:Removed. Risky Strike gives the same trade to everyone.
4 | Critical Focus | +4 to confirm criticals, and the gate to the critical feats. Mighty charge doubles your threat range on a charge at 11th. | lvl=9
4 | Weapon Focus | +1 attack with one weapon. | lvl=1; eitr=3:Applies to a whole weapon group.
3 | Improved Critical | Double the threat range of one weapon. It doesn\'t stack with mighty charge, so take it for a weapon you full attack with. | lvl=8; eitr=4:Applies to a whole weapon group.
3 | Staggering Critical | Criticals stagger (Fortitude). | lvl=13
3 | Blinding Critical | Criticals blind permanently (Fortitude for dazzled). | lvl=15
3 | Furious Focus | No Power Attack penalty on your first attack each turn with a two-handed weapon. A lance is two-handed only on foot. | lvl=1; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Improved Bull Rush | No attack of opportunity when you bull rush, +2 CMB. A gate to Unseat. Str 13 and Power Attack. | lvl=1; eitr=X:Removed. Powerful Maneuvers (Str 13, BAB +1) covers bull rush, overrun and sunder.
3 | Cleave | A standard action: if you hit, attack an adjacent second foe. | lvl=1; eitr=3:Needs only Str 13 and BAB +1.
2 | Vital Strike | Double the weapon dice on an attack action. It doesn\'t work on a charge. | lvl=6
2 | Lunge | +5 ft. reach this turn for –2 AC until your next turn. | lvl=6
2 | Dazzling Display | Demoralize every foe within 30 ft. as a full-round action. The [[Order of the Cockatrice]] gets it free. | lvl=1
''', title='Weapons and critical hits', sort=True)
    c.rated('feat', f'''
4 | Weapon Finesse | Dex to attack with light weapons and a rapier. The [[Daring Champion]] has it free. | lvl=1; eitr=X:Removed. Anyone may use Dex to hit with light (finesse) weapons and agile weapons such as the rapier.
4 | Point-Blank Shot | +1 attack and damage within 30 ft. The gate for a [[Musketeer]]. | lvl=1
4 | Rapid Reload | Faster reloading for one firearm or crossbow. The musketeer gets it as a class feature. | lvl=1
3 | Precise Shot | No –4 for shooting into melee. Point-Blank Shot. | lvl=1
3 | Deadly Aim | –1 ranged attack for +2 damage, rising every 4 BAB. Dex 13. | lvl=1; eitr=X:Removed. Risky Strike gives the same trade to everyone.
''', title='Finesse and firearms', sort=True)
    c.rated('feat', f'''
4 | Improved Initiative | +4 initiative: challenge and charge before the foe acts. | lvl=1
4 | Shield Focus | +1 shield AC; the gate to Mounted Shield. | lvl=1; eitr=4:Also +4 AC against ranged weapons.
3 | Combat Reflexes | Extra attacks of opportunity (Dex bonus). A gate to Bodyguard and Seize the Moment. | lvl=1
3 | Bodyguard | Use an attack of opportunity to aid an adjacent ally\'s AC. The [[Honor Guard]] gets it free at 3rd. | lvl=1
3 | In Harm\'s Way | Take a hit meant for the ally you are aiding. Bodyguard. | lvl=1
3 | Toughness | +3 hit points, +1 per Hit Die past 3rd. | lvl=1
3 | Iron Will | +2 Will, your weak save. | lvl=1
2 | Improved Iron Will | Reroll one Will save a day. | lvl=1
2 | Stand Still | Stop a foe moving past you. The [[Order of the Shield]] gets a version free at 8th. | lvl=1; eitr=X:Removed by EitR. What stem the tide grants instead needs a ruling. ASK YOUR GM.; ask={ask["eitr"]}
2 | Combat Stamina | A stamina pool for Unchained combat tricks; mounted feats have good ones. | lvl=1; ask={ask["stamina"]}
''', title='Defense and general', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='B is the bonus combat feat at 6th, 12th and 18th; O is the order\'s mounted feat at 8th. Prerequisites checked: Ride-By Attack and Trample Mounted Combat; Spirited Charge Ride-By Attack; Mounted Shield Shield '
                 'Focus; Mounted Onslaught Trample and Ride 5 ranks; Outflank BAB +4; Improved Critical BAB +8; Critical Focus BAB +9; '
                 'Mounted Blade Ride-By Attack and Ride 3 ranks; Seize the Moment Combat Reflexes and Improved Critical; Chain Challenge character level 7th; Coordinated Charge two other '
                 'teamwork feats and BAB +10; Staggering Critical BAB +13; Blinding Critical BAB +15. The halfling takes Power Attack at 6th '
                 'with Str 15. A non-human drops the second 1st-level feat. Under EitR, drop Power Attack (Risky Strike is free).')
