"""Rogue tome: feat rows by group (from the Rogue Complete Guide v1.1, checked against the feat texts)."""

FEAT_GROUPS = [
    ('Sneak attack and melee', '''
4 | Improved Initiative | +4 initiative. Acting before foes means they are flat-footed for your first attack: free sneak attacks. |
3 | Weapon Focus | +1 attack with one weapon. Also opens Dazzling Display and the Shatter Defenses line. | eitr=3:applies to a whole fighter weapon group, so one feat covers both of your blades and your backup dagger.
3 | Combat Reflexes | Extra attacks of opportunity (each can be a sneak attack on a flanked or flat-footed foe), and AoOs while flat-footed. | eitr=3:EitR adds that Combat Reflexes does not let you use opportunist more than once a round.
3 | Dodge | +1 dodge AC. Prerequisite for Mobility and Spring Attack. | eitr=3:EitR Dodge also includes Mobility (+5 total AC against movement AoOs): one feat for two.
2 | Mobility | +4 AC against AoOs from moving. Acrobatics already covers most of this. | eitr=X:Removed. Removed by EitR, folded into Dodge.
2 | Spring Attack | Move, attack, move. Only one attack, so only one sneak attack a round. | eitr=2:needs only Dex 13, Dodge and BAB +4 (no Mobility).
3 | Improved Critical | Double threat range. Each critical multiplies weapon damage, not sneak attack. | eitr=3:applies to a weapon group.
4 | Weapon Finesse | Dex to attack with light weapons, rapier, whip and spiked chain. Core rogues need it; Unchained rogues get it free at 1st. | eitr=X:Removed. Removed by EitR: everyone uses Dex to hit with finesse and agile weapons. The Unchained rogue gets Deft Maneuvers instead.
4 | Piranha Strike | Power Attack for light weapons with finesse: -1 attack for +2 damage, scaling. The main damage feat for a Dex rogue. | eitr=4:EitR gives everyone Risky Strike (the same trade, usable with any weapon) for free, and Piranha Strike's Weapon Finesse prerequisite no longer exists.
1 | Power Attack | Needs Str 13 and does not work with light weapons as well as Piranha Strike does. | eitr=X:Removed. Removed by EitR: replaced by the free Risky Strike option, which a Dex rogue can use too.
2 | Vital Strike | Doubles weapon dice on a standard-action attack; sneak dice are not doubled. Weak for rogues. |
2 | Step Up | Follow a foe's 5-foot step. Keeps flanks intact. |
2 | Following Step | Step Up up to 10 ft. |
2 | Step Up and Strike | Attack when you follow. Three feats for one extra attack. |
2 | Lunge | +5 ft. reach for a turn at -2 AC. |
3 | Shadow Strike | Precision damage against foes with concealment. Unchained rogues already sneak attack through normal concealment (official FAQ). |
3 | Blind-Fight | Reroll concealment miss chances; invisible attackers get no edge on you in melee. |
2 | Improved Blind-Fight | Ignore partial concealment in melee. Needs Perception 10 ranks. |
3 | Fencing Grace | Dex to damage with a rapier. Core rogues only; Unchained finesse training already does it. | eitr=3:Prerequisite Weapon Finesse is removed by EitR, and an Unchained rogue already has Dex to damage. ASK YOUR GM.; ask={ASK_EITR}
2 | Slashing Grace | Dex to damage with one slashing weapon one-handed (no off-hand weapon). | eitr=2:Prerequisite Weapon Finesse is removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
2 | Dervish Dance | Dex to attack and damage with a scimitar; needs Perform (dance). | eitr=2:Prerequisite Weapon Finesse is removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
2 | Weapon Versatility | Change your weapon's damage type as a swift action. |
2 | Critical Focus | +4 to confirm crits. Opens the critical feats. |
3 | Combat Expertise | -1 attack for +1 dodge AC, scaling. Mostly a tax for Improved Feint, Gang Up and dirty tricks. | eitr=X:Removed. Removed by EitR, the free Defensive Stance option replaces it, and Deft Maneuvers replaces it as a prerequisite.
3 | Improved Feint | Feint as a move action. A feinted foe is denied Dex against your next attack: a sneak attack without a flank. | eitr=X:Removed. Removed by EitR, folded into Deft Maneuvers (Dex 13), with Improved Trip and Improved Disarm.
4 | Greater Feint | A feinted foe loses its Dex bonus until your next turn, against everyone's melee attacks (official FAQ). Costs Combat Expertise and Improved Feint first. | eitr=4:needs only Deft Maneuvers and BAB +6. Two feats instead of three, and Deft Maneuvers is strong on its own.
3 | Enforcer | Nonlethal hits demoralize as a free action. Pair with a sap and Shatter Defenses. |
3 | Dazzling Display | Full-round demoralize of everyone within 30 ft. Needs Weapon Focus. |
3 | Shatter Defenses | Shaken or more frightened foes you hit are flat-footed to you: sneak attacks without flanking. | eitr=3:EitR rewords the trigger ("hindered foes"), read its text and ASK YOUR GM.; ask={ASK_EITR}
3 | Sap Adept | Bonus on nonlethal sneak damage with a bludgeoning weapon. |
3 | Sap Master | Roll sneak dice twice for nonlethal sneak attacks on flat-footed foes. A knock-out specialist. |
2 | Bludgeoner | No penalty for nonlethal damage with lethal bludgeoning weapons. | eitr=2:EitR removes the -4 penalty for nonlethal damage with lethal weapons for everyone, so this is redundant.
1 | Accomplished Sneak Attacker | +1d6 sneak attack, but total dice cannot exceed half your character level (rounded up). A single-classed rogue is already at the cap and gains nothing. For multiclass and arcane trickster entry it is a 5. |
'''),
    ('Two-weapon fighting', '''
5 | Two-Weapon Fighting | An extra attack with your off hand every full attack: an extra sneak attack. The core of melee rogue damage. |
4 | Improved Two-Weapon Fighting | A second off-hand attack at -5. Dex 17, BAB +6. | eitr=X:Removed. Removed by EitR, merged into Greater Two-Weapon Fighting.
2 | Greater Two-Weapon Fighting | A third off-hand attack at -10. Dex 19 and BAB +11 put it at 15th for a rogue. | eitr=2:Dex 15, Two-Weapon Fighting, BAB +6, and it grants both the second and (at BAB +11) third off-hand attacks. One feat replaces two.
1 | Double Slice | Full Strength on off-hand damage. Does nothing for Dex damage (official FAQ on finesse training). |
1 | Two-Weapon Rend | Extra damage when both weapons hit; Strength-based. |
3 | Two-Weapon Feint | Give up your first main-hand attack to feint: your next attack gets sneak attack on the feinted foe (Improved Two-Weapon Feint makes it last the whole turn). | eitr=3:Prerequisite Combat Expertise is removed by EitR (use Deft Maneuvers as the swap). ASK YOUR GM.; ask={ASK_EITR}
3 | Improved Two-Weapon Feint | The feint lasts for every attack in the full attack. | eitr=3:Prerequisites changed by EitR (Combat Expertise, Improved TWF removed). ASK YOUR GM.; ask={ASK_EITR}
2 | Two-Weapon Defense | +1 shield AC while fighting with two weapons. |
'''),
    ('Flanking, feinting and teamwork', '''
3 | Gang Up | Count as flanking whenever two allies threaten your foe. Melee only (official FAQ). | eitr=3:Prerequisite Combat Expertise is removed by EitR (Deft Maneuvers is the swap). ASK YOUR GM.; ask={ASK_EITR}
4 | Outflank | +4 flanking bonus (not +2) with an ally who has it; crits provoke from that ally. Needs a partner. |
3 | Precise Strike | +1d6 precision damage when flanking with a partner who has it. |
3 | Paired Opportunists | +4 on AoOs beside a partner; foes provoke from both of you. |
3 | Ranged Feint | Feint with a thrown weapon or arrow. Needs BAB +2 and Bluff 3 ranks. |
2 | Feint Partner | Your partner's feints work for your next attack too. |
2 | Improved Feint Partner | Your partner's feints provoke AoOs from you. |
2 | Enfilading Fire | +2 ranged attack against a foe your teammates flank. |
2 | Swift Aid | Aid another as a swift action. | eitr=2:Prerequisite Combat Expertise removed by EitR. ASK YOUR GM.; ask={ASK_EITR}
2 | Disengaging Feint | Feint to move away without provoking. |
2 | Coordinated Maneuvers | +2 on combat maneuvers beside a partner. |
'''),
    ('Ranged and thrown', '''
4 | Point-Blank Shot | +1 attack and damage within 30 ft., which is exactly sneak attack range. | eitr=4:needs Precise Shot first.
4 | Precise Shot | No -4 for firing into melee. Essential when your ally is the one flanking. | eitr=4:no prerequisite, so a ranged rogue can take it at 1st.
4 | Rapid Shot | An extra ranged attack in a full attack: another sneak attack. | eitr=4:needs Dex 13 and Precise Shot (not Point-Blank Shot).
3 | Deadly Aim | -1 attack for +2 ranged damage, scaling. | eitr=X:Removed. Removed by EitR, replaced by the free Risky Strike option.
3 | Manyshot | First full-attack shot fires two arrows; sneak attack applies once (official rule in the feat). |
2 | Clustered Shots | Total your ranged damage before DR. |
2 | Snap Shot | Threaten adjacent squares with a ranged weapon. | eitr=2:Prerequisite chain changed by EitR (Point-Blank Shot now needs Precise Shot). ASK YOUR GM.; ask={ASK_EITR}
2 | Improved Snap Shot | Threaten 10 ft. with Snap Shot. |
3 | Quick Draw | Draw as a free action; throw weapons at your full rate of attacks. |
3 | Rapid Reload | Reload a hand or light crossbow as a free action. Needed for a hand-crossbow full attack. |
3 | Expert Sniper | Another -10 off the sniping Stealth penalty. Needs Stealth 3 ranks. |
2 | Startoss Style | Damage bonus with one thrown weapon (starknife); needs Point-Blank Shot and Weapon Focus. |
1 | Point-Blank Master | Needs Weapon Specialization, which needs fighter levels. |
'''),
    ('Combat maneuvers and dirty tricks', '''
3 | Improved Dirty Trick | No AoO and +2 on dirty tricks. Blind or dazzle a foe so allies can sneak attack it. | eitr=3:Dirty trick feats are not in EitR, and Combat Expertise is removed. ASK YOUR GM.; ask={ASK_EITR}
3 | Greater Dirty Trick | Longer conditions; the foe must use a standard action to remove them. |
3 | Quick Dirty Trick | A dirty trick in place of your first melee attack. |
3 | Dirty Fighting | Trade your flanking bonus so a maneuver does not provoke. Counts as Dex 13, Int 13, Combat Expertise and Improved Unarmed Strike for the improved maneuver feats: skips the Combat Expertise tax. | eitr=3:Combat Expertise does not exist in EitR, so the shortcut matters less. Not an EitR feat, ASK YOUR GM.; ask={ASK_EITR}
2 | Agile Maneuvers | Dex to CMB for all maneuvers. | eitr=2:Renamed Agile Combatant in EitR, finesse weapons already use Dex for disarm, sunder and trip there.
'''),
    ('Defense and saves', '''
4 | Iron Will | +2 Will, your weak save. Charm and domination turn you on the party. |
3 | Toughness | +3 hp, +1 per Hit Die past 3rd. |
2 | Lightning Reflexes | +2 Reflex. Your best save already. |
2 | Great Fortitude | +2 Fortitude. |
'''),
    ('Skills and utility', '''
3 | Extra Rogue Talent | One more rogue talent. Good when you need a second magic or combat talent early. | eitr=3:Included in EitR (adapted from the APG).
3 | Skill Focus | +3 on one skill (+6 at 10 ranks). Stealth, Perception or UMD. |
3 | Signature Skill | A skill unlock in one more skill (needs 5 ranks). Unchained rogues get several free; this adds another. |
3 | Additional Traits | Two more traits: often a +2 initiative and +1 Will. |
3 | Go Unnoticed | In the first round, flat-footed foes have not noticed you: hide before they act. Small size, Dex 13. |
2 | Stealthy | +2 Stealth and Escape Artist (+4 at 10 ranks). |
2 | Deceitful | +2 Bluff and Disguise (+4 at 10 ranks). |
2 | Magical Aptitude | +2 Spellcraft and UMD (+4 at 10 ranks). |
2 | Alertness | +2 Perception and Sense Motive (+4 at 10 ranks). |
2 | Acrobatic | +2 Acrobatics and Fly (+4 at 10 ranks). |
2 | Deft Hands | +2 Disable Device and Sleight of Hand (+4 at 10 ranks). |
2 | Persuasive | +2 Diplomacy and Intimidate (+4 at 10 ranks). |
2 | Fleet | +5 ft. speed in light or no armor. |
'''),
]
