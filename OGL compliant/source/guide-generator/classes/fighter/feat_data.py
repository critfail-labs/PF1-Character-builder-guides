"""Fighter tome: feat rows by fighting style. Every note is checked against the feat text in builder-ref; lvl is the earliest
single-class fighter level from the prerequisites (computed with scripts/minlvl.py, then checked by hand). EitR lines are from
The Elephant in the Room Table 1-1 and Appendix I. Placeholders: {ASK_EITR}, {ASK_LEAD}, {ASK_STAMINA}.
"""

FEAT_GROUPS = [
    ('Weapon feats and fighter-only feats', '''
5 | Weapon Focus | +1 attack with one weapon. Opens Weapon Specialization and the fighter-only line. | lvl=1; eitr=5:Applies to a whole weapon group.
5 | Weapon Specialization | +2 damage with one weapon. The fighter's own damage feat, and the gate to the rest of this list. | lvl=4; eitr=5:Applies to a whole weapon group, and needs only Weapon Focus and fighter 4.
5 | Advanced Weapon Training | One advanced weapon training option (see [[ch:training]]). Take it at 5th, 10th, 15th and 20th. | lvl=5
4 | Greater Weapon Focus | Another +1 attack with one weapon. | lvl=8; eitr=4:Applies to a whole weapon group.
4 | Greater Weapon Specialization | Another +2 damage with one weapon. | lvl=12; eitr=4:Applies to a whole weapon group.
4 | Advanced Armor Training | One advanced armor training option (see [[ch:training]]). Once per 3 fighter levels. | lvl=3
4 | Martial Versatility | Humans only: one weapon feat (Weapon Focus and the like) works with every weapon in its group. | lvl=4; eitr=2:Weapon Focus, Weapon Specialization and Improved Critical already apply to a whole group, so it does little.
4 | Martial Mastery | Humans only: every one of your weapon feats works with its whole group. | lvl=16; eitr=1:Redundant for the core weapon feats, which already apply to a group.
3 | Penetrating Strike | Your Weapon Focus weapons ignore 5 points of typed DR (not DR/—). | lvl=12
3 | Greater Penetrating Strike | Ignore 10 points of typed DR, or 5 of DR/—. | lvl=16
3 | Disruptive | Enemies in your reach take +4 on the DC to cast defensively. | lvl=6
3 | Spellbreaker | Enemies who fail to cast defensively in your reach provoke from you. With Disruptive, casters near you rarely finish a spell. | lvl=10
3 | Critical Mastery | Apply two critical feats to every critical hit. | lvl=14
2 | Shield Specialization | +2 AC against critical confirmations with one shield type, and its shield bonus adds to CMD. | lvl=4
2 | Greater Shield Specialization | +2 more against confirmations, and once a day negate a critical hit. | lvl=12
2 | Point-Blank Master | Fire one ranged weapon without provoking attacks of opportunity. | lvl=4; eitr=2:Applies to a ranged weapon group.
'''),
    ('Two-handed weapons and power', '''
5 | Power Attack | –1 attack for +2 damage, rising every 4 BAB, and +50% with two hands. The core of every Str fighter. | lvl=1; eitr=X:Removed. Risky Strike gives the same trade to everyone for free.
5 | Furious Focus | No Power Attack penalty on your first attack each turn with a two-handed weapon. | lvl=1; eitr=3:Its prerequisite Power Attack is removed by EitR. Whether it works with Risky Strike is a table call. ASK YOUR GM.; ask={ASK_EITR}
4 | Vital Strike | Double the weapon dice on a single attack-action attack. For turns when you must move. | lvl=6
3 | Improved Vital Strike | Triple the weapon dice. | lvl=11
3 | Greater Vital Strike | Quadruple the weapon dice. | lvl=16
3 | Devastating Strike | +2 per extra Vital Strike die (+6 max), multiplied on a critical. | lvl=9
3 | Cleave | A standard action: if you hit, attack an adjacent second foe, at –2 AC. | lvl=1; eitr=3:Needs only Str 13 and BAB +1 (no Power Attack).
2 | Great Cleave | Cleave keeps going while you hit. | lvl=4; eitr=2:Needs Str 13, Cleave and BAB +4. EitR adds Whirling Cleave (a 5-foot step during a Cleave).
2 | Cleaving Finish | Drop a foe and make another attack at your full BAB against a foe in reach, once a round. | lvl=1; eitr=2:Prerequisite Power Attack is removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
2 | Improved Cleaving Finish | Cleaving Finish any number of times a round. | lvl=6; eitr=2:Prerequisite Power Attack is removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
3 | Shield of Swings | On a full attack with a two-handed weapon, halve your damage for +4 shield AC and CMD. A defensive switch. | lvl=1; eitr=3:Prerequisite Power Attack is removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
3 | Dreadful Carnage | Drop a foe and demoralize everyone within 30 ft. as a free action. | lvl=11; eitr=3:Prerequisites Power Attack and Furious Focus. ASK YOUR GM.; ask={ASK_EITR}
2 | Pushing Assault | Trade your Power Attack damage for a 5-foot push (10 ft. on a critical). | lvl=1; eitr=1:Prerequisite Power Attack is removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
'''),
    ('Archery', '''
5 | Point-Blank Shot | +1 attack and damage within 30 ft. The gate to every archery feat. | lvl=1; eitr=5:Needs Precise Shot first.
5 | Precise Shot | No –4 for firing into melee. Every archer needs it. | lvl=1; eitr=5:No prerequisite. Take it at 1st.
5 | Rapid Shot | One extra arrow in a full attack, all at –2. | lvl=1; eitr=5:Needs Dex 13 and Precise Shot.
5 | Deadly Aim | –1 attack for +2 ranged damage, rising with BAB. | lvl=1; eitr=X:Removed. Risky Strike works with bows too.
5 | Manyshot | Your first full-attack shot fires two arrows. | lvl=6
4 | Clustered Shots | Total your full-attack damage against one foe before DR. Solves DR for an archer. | lvl=6
4 | Improved Precise Shot | Ignore cover and concealment short of total. | lvl=11
3 | Pinpoint Targeting | One shot as a standard action that ignores armor, natural armor and shield bonuses, if you don't move that round. | lvl=16
3 | Snap Shot | Threaten 5 ft. with your bow and make attacks of opportunity with it. | lvl=6
2 | Improved Snap Shot | Threaten 10 ft. with your bow. | lvl=9
2 | Far Shot | Range penalties halved. | lvl=1; eitr=2:Needs Precise Shot.
2 | Shot on the Run | Move, shoot and move in one action. | lvl=4; eitr=2:Needs Dex 13, Dodge, Precise Shot and BAB +4.
2 | Focused Shot | Add Int to damage on a single standard-action shot within 30 ft. For a lore warden archer. | lvl=1; eitr=2:Prerequisite chain changed (Point-Blank Shot now needs Precise Shot).
3 | Crossbow Mastery | Reload any crossbow as a free action and fire it as often as a bow. The crossbowman's full attack. | lvl=1
3 | Rapid Reload | Reload a hand or light crossbow as a free action, a heavy one as a move action. | lvl=1; eitr=3:Slings and sling staves too.
'''),
    ('Two-weapon fighting', '''
4 | Two-Weapon Fighting | An extra off-hand attack in each full attack; penalties –2 with a light off-hand weapon. | lvl=1
4 | Improved Two-Weapon Fighting | A second off-hand attack at –5. Dex 17. | lvl=6; eitr=X:Removed, merged into Greater Two-Weapon Fighting.
3 | Greater Two-Weapon Fighting | A third off-hand attack at –10. Dex 19. | lvl=11; eitr=4:Needs Dex 15, Two-Weapon Fighting and BAB +6, and gives all your iterative off-hand attacks.
3 | Double Slice | Your full Str bonus on off-hand damage. | lvl=1
2 | Two-Weapon Defense | +1 shield AC while fighting with two weapons. | lvl=1
2 | Two-Weapon Rend | Extra 1d10 + 1-1/2 Str damage when both weapons hit one foe in a round. | lvl=11; eitr=2:Needs Double Slice, Greater Two-Weapon Fighting and BAB +11.
'''),
    ('Shields and defense', '''
4 | Shield Focus | +1 shield AC. | lvl=1; eitr=4:Also +4 AC against ranged weapons.
3 | Greater Shield Focus | Another +1 shield AC. | lvl=8; eitr=3:Its bonus also works against ranged touch attacks and rays.
3 | Improved Shield Bash | Keep your shield bonus when you bash with it. | lvl=1
3 | Shield Slam | Foes you hit with a shield bash are bull rushed too, without provoking. | lvl=6; eitr=3:Needs Improved Shield Bash, Two-Weapon Fighting and BAB +6.
2 | Shield Master | No two-weapon penalties with your shield, and its enhancement bonus adds to bash attacks. | lvl=11; eitr=2:Needs Shield Slam and BAB +11.
2 | Bashing Finish | A free shield bash when you confirm a critical with a melee weapon. | lvl=11
3 | Saving Shield | An immediate action: +2 shield AC to an adjacent ally who is attacked. | lvl=1
3 | Missile Shield | Deflect one ranged weapon attack a round with your shield. | lvl=1; eitr=2:EitR Shield Focus already gives +4 AC against ranged weapons, and Deflect Arrows can be taken with Shield Focus.
2 | Ray Shield | Deflect one ray or ranged touch attack a round with your shield. | lvl=10
2 | Shield Brace | Use a polearm or spear two-handed with a light, heavy or tower shield. The Phalanx Soldier gets a better version. | lvl=1
2 | Armor Focus | +1 armor bonus with one armor type. Counts as armor training for the armor mastery feats. | lvl=1
2 | Improved Armor Focus | –1 armor check penalty with that armor, and character level as BAB for armor mastery feats. | lvl=6
'''),
    ('Finesse and Dexterity', '''
3 | Weapon Finesse | Dex instead of Str to hit with light weapons, the rapier, whip and spiked chain. | lvl=1; eitr=X:Removed. Everyone uses Dex to hit with light weapons and agile weapons (rapier, elven curve blade, spiked chain, whip).
4 | Slashing Grace | Dex to damage with one one-handed slashing weapon (a longsword or scimitar) with nothing in the other hand. | lvl=1; eitr=4:Prerequisite Weapon Finesse is removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
4 | Fencing Grace | Dex to damage with a rapier with nothing in the other hand. | lvl=1; eitr=4:Prerequisite Weapon Finesse is removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
3 | Dervish Dance | Dex to attack and damage with a scimitar. Needs Perform (dance) 2 ranks, which is not a fighter class skill. | lvl=2; eitr=3:Prerequisite Weapon Finesse is removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
3 | Piranha Strike | Power Attack for light weapons with Weapon Finesse. | lvl=1; eitr=X:Risky Strike works with any weapon, so it is redundant.
2 | Agile Maneuvers | Dex to CMB. | lvl=1; eitr=2:Renamed Agile Combatant.
'''),
    ('Combat maneuvers', '''
4 | Combat Expertise | –1 attack for +1 dodge AC, rising with BAB. Mostly a tax for the trip and disarm feats. Int 13. | lvl=1; eitr=X:Removed. Defensive Stance is free for everyone, and Deft Maneuvers replaces it as a prerequisite.
4 | Improved Trip | +2 trip and no AoO. With a reach weapon and Combat Reflexes, the fighter's best control. | lvl=1; eitr=X:Removed, merged into Deft Maneuvers (Dex 13), which also covers disarm and feint.
4 | Greater Trip | +2 more, and a foe you trip provokes attacks of opportunity. | lvl=6; eitr=4:Needs Deft Maneuvers and BAB +6.
3 | Improved Disarm | +2 disarm and no AoO. | lvl=1; eitr=X:Removed, merged into Deft Maneuvers.
3 | Greater Disarm | +2 more, and the weapon lands 15 ft. away. | lvl=6; eitr=3:Needs Deft Maneuvers and BAB +6.
3 | Improved Bull Rush | +2 bull rush and no AoO. | lvl=1; eitr=X:Removed, merged into Powerful Maneuvers (Str 13, BAB +1), which also covers overrun, sunder and hamstring.
3 | Greater Bull Rush | +2 more, and allies get AoOs as the foe moves. | lvl=6; eitr=3:Needs Powerful Maneuvers and BAB +6.
3 | Improved Dirty Trick | +2 dirty trick and no AoO. Blind or entangle a foe. | lvl=1; eitr=3:Prerequisite Combat Expertise is removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
3 | Improved Reposition | +2 reposition and no AoO. | lvl=1; eitr=2:Prerequisite Combat Expertise is removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
3 | Felling Smash | A single Power Attack hit lets you trip as a swift action. | lvl=6; eitr=2:Prerequisites Combat Expertise, Improved Trip and Power Attack are removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
2 | Improved Grapple | +2 grapple and no AoO. | lvl=1; eitr=X:Removed, merged into Unarmed Combatant (Dex 13).
'''),
    ('Reach, attacks of opportunity and mobility', '''
5 | Combat Reflexes | Extra attacks of opportunity (Dex modifier) and AoOs while flat-footed. The core of a reach fighter. | lvl=1
4 | Stand Still | A foe who provokes by moving through your reach is stopped with a combat maneuver. | lvl=1; eitr=X:Removed. Greater Hamstring (hamstring stops movement) replaces it.
3 | Lunge | +5 ft. reach for a turn at –2 AC. | lvl=6
3 | Step Up | Follow a foe's 5-foot step as an immediate action. | lvl=1
2 | Following Step | Step Up up to 10 ft. | lvl=1
2 | Step Up and Strike | Attack when you follow. | lvl=6
3 | Bodyguard | Use an AoO to aid another on an adjacent ally's AC. | lvl=1
3 | In Harm's Way | Take an attack aimed at the ally you are guarding. | lvl=1
2 | Combat Patrol | Your threatened area grows 5 ft. per 5 BAB for a round, and you move to make AoOs. | lvl=5; eitr=2:Mobility is merged into Dodge, so Combat Patrol needs Combat Reflexes, Dodge and BAB +5. ASK YOUR GM.; ask={ASK_EITR}
2 | Strike Back | Ready an attack against a foe that hits you from beyond your reach. | lvl=11
2 | Dodge | +1 dodge AC. | lvl=1; eitr=3:Also +4 AC against AoOs from moving (Mobility merged in).
1 | Mobility | +4 AC against AoOs from moving. | lvl=1; eitr=X:Removed, merged into Dodge.
2 | Spring Attack | Move, attack, move. | lvl=4; eitr=3:Needs only Dex 13, Dodge and BAB +4.
1 | Whirlwind Attack | One attack against every foe in reach as a full-round action. | lvl=4; eitr=2:Needs Dex 13, Combat Reflexes, Spring Attack and BAB +4 (no Int 13 or Combat Expertise).
'''),
    ('Critical feats', '''
4 | Improved Critical | Double the threat range of one weapon. | lvl=8; eitr=4:Applies to a whole weapon group.
3 | Critical Focus | +4 to confirm criticals. Gate to the critical feats. | lvl=9
3 | Staggering Critical | Criticals stagger the foe (Fort save). | lvl=13
3 | Bleeding Critical | Criticals add 2d6 bleed. | lvl=11
3 | Sickening Critical | Criticals sicken the foe for a minute, no save. | lvl=11
3 | Blinding Critical | Criticals blind the foe (Fort to reduce to dazzled). | lvl=15
3 | Stunning Critical | Criticals stun the foe (Fort to reduce to staggered). | lvl=17
2 | Tiring Critical | Criticals fatigue the foe. | lvl=13
2 | Exhausting Critical | Criticals exhaust the foe. | lvl=15
'''),
    ('Intimidation', '''
3 | Intimidating Prowess | Add Str to Intimidate as well as Cha. | lvl=1
3 | Dazzling Display | Demoralize every foe within 30 ft. as a full-round action. | lvl=1
3 | Shatter Defenses | Shaken or frightened foes you hit are flat-footed to you. | lvl=6; eitr=3:Reworded to cover hindered foes. Read its EitR text. ASK YOUR GM.; ask={ASK_EITR}
3 | Deadly Stroke | A standard action against a stunned or flat-footed foe: double damage and 1 Con bleed. Shatter Defenses makes shaken foes flat-footed to you. | lvl=11
3 | Cornugon Smash | Demoralize a foe you hit with Power Attack as a free action. Needs Intimidate 6 ranks. | lvl=6; eitr=3:Prerequisite Power Attack is removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
2 | Hurtful | A swift-action attack on a foe you just demoralized in reach. | lvl=1; eitr=2:Prerequisite Power Attack is removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
'''),
    ('Mounted combat', '''
4 | Mounted Combat | Once a round, a Ride check to negate a hit on your mount. | lvl=1
4 | Ride-By Attack | Move before and after a mounted charge. | lvl=1
4 | Spirited Charge | Double damage on a mounted charge (triple with a lance). | lvl=1
2 | Trample | Overrun on horseback; the foe can't avoid you, and your mount hooves it. | lvl=1
2 | Unseat | Bull rush a foe off his mount after a lance hit. | lvl=1; eitr=2:Still lists Improved Bull Rush, which EitR removes. ASK YOUR GM.; ask={ASK_EITR}
2 | Mounted Archery | Half the penalty for ranged attacks while mounted. | lvl=1
2 | Mounted Skirmisher | Full attack after your mount moves. Needs Ride 14 ranks and Trick Riding. | lvl=14
'''),
    ('Saves, initiative, stamina and general', '''
4 | Improved Initiative | +4 initiative. | lvl=1
4 | Iron Will | +2 Will, your weak save. | lvl=1
3 | Improved Iron Will | Reroll one Will save a day. | lvl=1
3 | Combat Stamina | A stamina pool for Unchained combat tricks: every combat feat you have gains a trick, and you can spend stamina on attack rolls. | lvl=1; ask={ASK_STAMINA}
3 | Quick Draw | Draw a weapon as a free action. Swap between your bow, reach weapon and backup weapon. | lvl=1
3 | Toughness | +3 hp, +1 per Hit Die past 3rd. | lvl=1
2 | Lightning Reflexes | +2 Reflex. | lvl=1
2 | Great Fortitude | +2 Fortitude, already your good save. | lvl=1
2 | Blind-Fight | Reroll concealment miss chances. | lvl=1
2 | Weapon Versatility | Change your weapon's damage type as a swift action. | lvl=1
2 | Ironhide | +1 natural armor. Dwarf, half-orc or orc. | lvl=1
2 | Shake It Off | +1 on saves per adjacent ally with this feat (max +4). A team feat. | lvl=1
2 | Leadership | A cohort and followers. | lvl=7; ask={ASK_LEAD}
'''),
]
