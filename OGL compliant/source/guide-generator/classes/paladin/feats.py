"""Paladin tome: feats by role and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref; lvl is the earliest single-class paladin level that meets
the prerequisites (full BAB; ability scores aside), including the class feature a feat needs (lay on hands at 2nd, mercy at 3rd, channel
positive energy at 4th, divine bond at 5th, aura of resolve at 8th). EitR lines are from The Elephant in the Room (Table 1-1, Appendices I
to III).
"""

PLAN_COLUMNS = ['Two-handed smiter', 'Sword and board', 'Mounted knight']
# A paladin gets a feat at every odd level and no class bonus feats. A human adds a feat at 1st (the second feat shown at 1st).
PLANS = [
    ('1', 'Power Attack · Furious Focus (human)', 'Power Attack · Shield Focus (human)', 'Mounted Combat · Power Attack (human)'),
    ('3', 'Weapon Focus (greatsword)', 'Extra Lay On Hands', 'Ride-By Attack'),
    ('5', 'Extra Lay On Hands', 'Combat Reflexes', 'Spirited Charge'),
    ('7', 'Iron Will', 'Bodyguard', 'Weapon Focus (lance)'),
    ('9', 'Improved Critical (greatsword)', 'Improved Critical (longsword)', 'Improved Critical (lance)'),
    ('11', 'Critical Focus', 'In Harm\'s Way', 'Critical Focus'),
    ('13', 'Staggering Critical', 'Critical Focus', 'Extra Lay On Hands'),
    ('15', 'Dazing Assault', 'Staggering Critical', 'Staggering Critical'),
    ('17', 'Blinding Critical', 'Iron Will', 'Iron Will'),
    ('19', 'Improved Iron Will', 'Improved Iron Will', 'Improved Iron Will'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Paladin feats, then feats by role; feat plans to 20th', key='feats')
    c.bottom('A paladin has only ten feats, so spend them on your weapon first: [[Power Attack]] and the critical line for a smiter, '
             '[[Shield Focus]] and [[Bodyguard]] for a defender, [[Mounted Combat]] to [[Spirited Charge]] for a knight. Then one or two '
             '[[Extra Lay On Hands]] and, for a healer, [[Extra Mercy]] and [[Greater Mercy]]. [[Fey Foundling]] at 1st is worth it for any '
             'paladin who will be healed often.')
    c.p(f'Lvl is the earliest paladin level that meets the prerequisites (ability scores aside), counting the class feature a feat needs. '
        f'Feats that name a feat EitR removes are Ask Your GM #{ask["eitr"]}.', 'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('feat', f'''
5 | Extra Lay On Hands | Two more lay on hands uses a day; stacks. The simplest way to heal more. | lvl=2
4 | Extra Mercy | One more mercy you qualify for. | lvl=3
4 | Fey Foundling | +2 hit points per die from magical healing you receive, and +2 on saves against death effects; +1 damage from cold iron. 1st level only. | lvl=1
4 | Dual Enhancement | Your weapon bond enhances two weapons or both ends of a double weapon with one use. For a two-weapon or shield-bashing paladin. | lvl=5
3 | Greater Mercy | When your target has no condition your mercies remove, lay on hands heals 1d6 more. Cha 13. | lvl=3
3 | Ultimate Mercy | Spend 10 lay on hands uses to raise the dead (as raise dead). Cha 19 and Greater Mercy. Expensive, but it saves a trip to the temple. | lvl=5
3 | Word of Healing | Lay on hands at 30 ft. as a standard action, healing half. No more running to the fallen. | lvl=2
3 | Reward of Life | Each time you lay on hands on someone else, you heal your Cha bonus too. | lvl=2
3 | Protector\'s Strike | When you smite, one ally gets your smite\'s deflection bonus against the target instead of you. BAB +5. | lvl=5
3 | Fearless Aura | Aura of courage reaches 20 ft. and makes allies immune to fear. Needs caster level 8th (paladin 11th). | lvl=11
3 | Unsanctioned Knowledge | One spell of each level from the bard, cleric, inquisitor or oracle list added to yours. Int 13. | lvl=4
3 | Channel Smite | Spend a channel (two lay on hands uses) as a swift action to add channel damage to a melee hit on an undead creature. | lvl=4
3 | Resilient Armor | DR equal to your armor\'s enhancement bonus while a divine bond (armor or shield) is active. For the [[Divine Defender]] and [[Sacred Shield]]. | lvl=5
3 | Monstrous Mount | An exotic steed from the monstrous mounts list as your bonded mount. Handle Animal and Ride 4 ranks. | lvl=5
3 | Huntmaster | Human with a horse mount: +2 Handle Animal and you count as a level higher for your horse. | lvl=5
3 | Divine Interference | Sacrifice a prepared spell to make an enemy reroll a hit on an ally. Caster level 10th (paladin 13th). | lvl=13
3 | Crusader\'s Fist | Spend a lay on hands use to add its damage to an unarmed hit. For the [[Hidden Perfection God Paladin]]. BAB +6. | lvl=6
2 | Reward of Grace | +1 sacred bonus on attacks for a round after each lay on hands. | lvl=2
2 | Radiant Charge | On a charge hit, spend all remaining lay on hands uses for 1d6 per use + Cha damage that ignores DR. A big but one-shot nova. | lvl=2
2 | Channel Surge | Two channel or lay on hands uses as a full-round action for +50% healing or damage. | lvl=2
2 | Adept Champion | Trade smite damage for half that bonus on combat maneuvers against the target. BAB +5. | lvl=5
2 | Ultimate Resolve | Aura of resolve reaches 20 ft. and works while you are unconscious. | lvl=8
2 | Extra Channel | Four more lay on hands uses a day, only to channel. A hospitaler should ask how it works with its own pool. | lvl=4; ask={ask["hosp_channel"]}
2 | Selective Channeling | Exclude Cha-mod targets from a channel. Cha 13. | lvl=4
2 | Lingering Smite | Channel Smite\'s damage repeats the next round. Channel energy 3d6. | lvl=6
2 | Smite Evil Magic | Spend a smite to sunder an evil creature\'s ongoing spell. | lvl=1
2 | Unsanctioned Detection | A swift action: +10 sacred bonus on Perception or Sense Motive from your detect evil. | lvl=1
2 | Weapon of the Chosen | A swift action makes your next attack with your deity\'s favored weapon count as magic and reroll concealment. | lvl=1; ask={ask["deity"]}
1 | Divine Protection | Add Cha to one save a day. It doesn\'t stack with divine grace, which already adds Cha. | lvl=5
''', title='Paladin feats', sort=True)
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage, rising every 4 BAB, +50% two-handed. Every Str paladin takes it at 1st. | lvl=1; eitr=X:Removed. Risky Strike gives the same trade to everyone.
4 | Furious Focus | No Power Attack penalty on your first attack each turn with a two-handed weapon. | lvl=1; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
4 | Improved Critical | Double the threat range of one weapon. | lvl=8; eitr=4:Applies to a whole weapon group.
3 | Weapon Focus | +1 attack with one weapon. | lvl=1; eitr=3:Applies to a whole weapon group.
3 | Critical Focus | +4 to confirm criticals, and the gate to the critical feats. | lvl=9
3 | Staggering Critical | Criticals stagger (Fortitude). | lvl=13
3 | Blinding Critical | Criticals blind permanently (Fortitude for dazzled). | lvl=15
3 | Dazing Assault | –5 on attacks to daze everyone you hit (Fortitude). | lvl=11; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Vital Strike | Double the weapon dice on a single attack-action attack. | lvl=6
3 | Lunge | +5 ft. reach until your turn ends, –2 AC. | lvl=6
3 | Cleave | A standard action: if you hit, attack an adjacent second foe. | lvl=1; eitr=3:Needs only Str 13 and BAB +1.
2 | Shield of Swings | Halve full-attack damage for +4 shield AC and CMD with a two-handed weapon. | lvl=1; eitr=2:Its prerequisite Power Attack is removed by EitR. {E}
''', title='Two-handed weapons and critical hits', sort=True)
    c.rated('feat', f'''
4 | Shield Focus | +1 shield AC. | lvl=1; eitr=4:Also +4 AC against ranged weapons.
4 | Bodyguard | An attack of opportunity to aid another an adjacent ally\'s AC. Needs Combat Reflexes. | lvl=1
4 | In Harm\'s Way | Take a hit meant for an ally you are aiding. Your saves and hit points make you the right target. | lvl=3
3 | Combat Reflexes | Extra attacks of opportunity (Dex bonus). The gate to Bodyguard. | lvl=1
3 | Saving Shield | An immediate action: +2 shield AC for an adjacent ally who is attacked. | lvl=1
3 | Fortified Armor Training | Turn a critical hit into a normal hit; your armor or shield breaks. | lvl=1
2 | Shield Wall | Higher shield AC beside an ally with the feat and a shield. Teamwork. | lvl=1
2 | Improved Shield Bash | Keep your shield bonus when you bash with it. | lvl=1
2 | Shield Slam | A free bull rush with each shield bash hit. Needs Two-Weapon Fighting. | lvl=6
2 | Step Up | Follow a foe\'s 5-foot step with your own. | lvl=1
''', title='Shield and defender', sort=True)
    c.rated('feat', f'''
5 | Spirited Charge | Double damage on a mounted charge, triple with a lance. | lvl=3
4 | Mounted Combat | Once a round, a Ride check to negate a hit on your mount. | lvl=1
4 | Ride-By Attack | Move before and after a mounted charge. | lvl=1
3 | Trick Riding | Ride checks easier in light or no armor; Mounted Combat twice a round. Ride 9 ranks. | lvl=9
3 | Mounted Skirmisher | A full attack after your mount moves its speed. Ride 14 ranks and Trick Riding. | lvl=14
2 | Mounted Archery | Half the penalty for ranged attacks while mounted. | lvl=1
''', title='Mounted combat', sort=True)
    c.rated('feat', f'''
5 | Precise Shot | No –4 for firing into melee. The [[Divine Hunter]] gets it free. | lvl=1; eitr=5:No prerequisite.
5 | Deadly Aim | –1 attack for +2 ranged damage, rising with BAB. | lvl=1; eitr=X:Removed. Risky Strike works with bows too.
5 | Point-Blank Shot | +1 attack and damage within 30 ft. | lvl=1; eitr=5:Needs Precise Shot first.
5 | Rapid Shot | One extra shot in a full attack, all at –2. | lvl=1; eitr=5:Needs Dex 13 and Precise Shot.
5 | Manyshot | Your first full-attack shot fires two arrows. Dex 17 and BAB +6. | lvl=6
4 | Clustered Shots | Total your full-attack damage against one foe before DR. | lvl=6
4 | Improved Precise Shot | Ignore cover and concealment short of total. Dex 19 and BAB +11. | lvl=11
3 | Rapid Reload | Reload one crossbow or one firearm faster. For the [[Holy Gun]]. | lvl=1
3 | Extra Grit | Two more grit. For the [[Holy Gun]]. | lvl=1
''', title='Ranged (Divine Hunter and Holy Gun)', sort=True)
    c.rated('feat', f'''
4 | Fencing Grace | Dex to damage with a rapier wielded one-handed. The [[Virtuous Bravo]] counts as having Weapon Finesse. | lvl=1; eitr=4:Its prerequisite Weapon Finesse is removed by EitR. {E}
3 | Extra Panache | Two more panache. For the [[Virtuous Bravo]]. | lvl=4
2 | Dodge | +1 dodge AC. Dex 13. | lvl=1; eitr=3:Merged with Mobility.
''', title='Finesse (Virtuous Bravo)', sort=True)
    c.rated('feat', f'''
4 | Improved Initiative | +4 initiative: smite before the foe acts. | lvl=1
3 | Outflank | +4 flanking bonus beside an ally with the feat. Teamwork; the [[Holy Tactician]] shares it. | lvl=4
3 | Precise Strike | +1d6 precision damage when flanking with an ally who has it. Teamwork. Dex 13. | lvl=1
3 | Shake It Off | +1 on saves per adjacent ally with the feat (max +4). Teamwork. | lvl=1
3 | Combat Stamina | A stamina pool for Unchained combat tricks. | lvl=1; ask={ask["stamina"]}
2 | Iron Will | +2 Will. Your Will is already good and divine grace adds Cha, so take it late. | lvl=1
2 | Improved Iron Will | Reroll one Will save a day. | lvl=1
2 | Paired Opportunists | +4 on attacks of opportunity beside an ally with the feat. Teamwork. | lvl=1
2 | Toughness | +3 hit points, +1 per Hit Die past 3rd. | lvl=1
''', title='General and teamwork', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='Prerequisites checked: Furious Focus Str 13, Power Attack and BAB +1; Improved Critical BAB +8; Critical Focus BAB +9; Dazing '
                 'Assault Power Attack and BAB +11; Staggering Critical BAB +13; Blinding Critical BAB +15; Bodyguard Combat Reflexes; In Harm\'s '
                 'Way Bodyguard; Ride-By Attack Mounted Combat; Spirited Charge Ride-By Attack. Extra Lay On Hands needs lay on hands (2nd). A '
                 'non-human drops the second 1st-level feat. Under EitR, drop Power Attack (Risky Strike is free), and Furious Focus and Dazing '
                 'Assault need a ruling (see [[ch:the-elephant-in-the-room]]).')
