"""Skills, teamwork, racial, wild shape and dispel rows."""

SKILLS = '''
3 | Skill Focus | +3 on one skill (+6 at 10 ranks). The gate to Eldritch Heritage, and a real boost to UMD, Stealth or Perception. |
2 | Persuasive | +2 Diplomacy and Intimidate (+4 at 10 ranks). |
2 | Deceitful | +2 Bluff and Disguise (+4 at 10 ranks). |
2 | Stealthy | +2 Escape Artist and Stealth (+4 at 10 ranks). |
2 | Magical Aptitude | +2 Spellcraft and Use Magic Device (+4 at 10 ranks). |
2 | Acrobatic | +2 Acrobatics and Fly (+4 at 10 ranks). |
1 | Athletic | +2 Climb and Swim (+4 at 10 ranks). |
2 | Self-Sufficient | +2 Heal and Survival (+4 at 10 ranks). |
1 | Deft Hands | +2 Disable Device and Sleight of Hand (+4 at 10 ranks). |
1 | Animal Affinity | +2 Handle Animal and Ride (+4 at 10 ranks). |
2 | Prodigy | +2 on two Craft, Perform or Profession skills. For a crafter or performer. |
2 | Nimble Moves | Move through 5 ft. of difficult terrain a round as normal, and 5-foot step into it. |
2 | Acrobatic Steps | 15 ft. more of difficult terrain a round. |
2 | Cosmopolitan | Two languages and two Int, Wis or Cha skills become class skills. |
'''

TEAMWORK = '''
4 | Outflank | Flanking bonus becomes +4 with an ally who has it, and your crits provoke from that ally. The best teamwork feat for melee pairs. |
4 | Precise Strike | +1d6 precision damage on every hit while flanking with an ally who has it. |
4 | Paired Opportunists | +4 on AoOs against foes you both threaten, and foes that provoke from your ally provoke from you. |
3 | Shake It Off | +1 on saves per adjacent ally who has it (max +4). |
3 | Lookout | Act in the surprise round if an adjacent ally with it can. |
3 | Coordinated Maneuvers | +2 on combat maneuver checks next to an ally who has it. |
3 | Seize the Moment | When an ally with it confirms a crit on a foe you threaten, you get an AoO. |
3 | Enfilading Fire | +2 on ranged attacks against a foe flanked by an ally who has it. |
3 | Target of Opportunity | An ally with it hits with a ranged attack: you shoot the same foe as an immediate action. |
2 | Coordinated Defense | +2 CMD next to an ally who has it. |
2 | Swap Places | Swap squares with an adjacent ally who has it as part of your move. |
2 | Escape Route | Allies with it don't provoke for moving next to you. |
2 | Allied Spellcaster | +2 on caster level checks against SR next to an ally who has it, and more if you cast the same spell. |
2 | Duck and Cover | Next to an ally who has it, take the better of your two Reflex rolls. |
2 | Back to Back | +2 AC against flankers while flanked next to an ally who has it. |
2 | Pack Attack | 5-foot step after your first melee attack next to an ally who has it, even if you have moved. |
2 | Tandem Trip | Roll trip checks twice against a foe your ally with it threatens. |
2 | Coordinated Charge | Charge as an immediate action when an ally with it charges. |
2 | Distracting Charge | +2 on your next attack against a foe an ally with it hit with a charge. |
2 | Feint Partner | A foe your ally with it feints is also flat-footed to your next attack. |
2 | Shielded Caster | +4 on concentration checks next to an ally who has it, more if that ally carries a shield. |
2 | Shield Wall | Shield AC improves next to an ally with it who also has a shield. |
3 | Practiced Tactician | One more use a day of a class's tactician ability, which hands out teamwork feats. |
3 | Shadow Strike | Deal precision damage (sneak attack) to foes with concealment. Not a teamwork feat, but every sneak attacker wants it. |
2 | Hammer the Gap | Each consecutive hit on the same foe in a full attack adds +1 damage per earlier hit. Better with many attacks. |
'''

RACIAL = '''
4 | Racial Heritage | Humans count as another humanoid race for feats and items. Opens racial feats, weapons and favored class options. |
3 | Fast Learner | Humans with Int 13: +1 hit point and +1 skill rank from your favored class each level. |
3 | Eclectic | Humans: a second favored class. |
3 | Heroic Will | Humans: once a day, a new Will save against an ongoing effect, even while dominated. |
3 | Defiant Luck | Humans: once a day reroll a natural 1 on a save, or make an enemy reroll a confirmed crit. |
3 | Inexplicable Luck | Humans: once a day +8 on a d20 roll (+4 after the roll). |
2 | Surge of Success | Humans: a crit or natural 20 on a save gives +2 on another roll that turn. |
3 | Multitalented Mastery | Half-elves: every class is a favored class. Good for multiclass half-elves. |
3 | Exile's Path | Half-elves: once a day reroll a failed Will save against enchantment. |
2 | Sociable | Half-elves: move action, +2 Diplomacy for allies within 30 ft. |
2 | Shared Insight | Half-elves: move action, +2 Perception for allies within 30 ft. |
3 | Elven Accuracy | Elves: reroll concealment misses with a longbow or shortbow. |
3 | Fortunate One | Halflings: one more use a day of adaptable luck. |
3 | Cautious Fighter | Halflings: +2 more dodge AC when fighting defensively or in total defense. |
2 | Uncanny Defense | Halflings fighting defensively add half the dodge bonus to Reflex and CMD. |
1 | Halfling Slinger | Halflings: +1 attack with slings. |
3 | Ironguts | Dwarves, half-orcs and orcs: +2 against nausea, sickness and ingested poison. |
2 | Hard-Headed | Dwarves: helmet attacks and +2 saves against staggering and stunning. |
3 | Ferocious Resolve | Half-orcs: full ferocity, fighting at negative hit points. |
2 | Razortusk | Half-orcs: a 1d4 bite attack. |
2 | Gnome Weapon Focus | Gnomes: +1 attack with gnome weapons. |
2 | Orc Weapon Expertise | Orcs: a benefit (crit confirm, disarm defense and others) with orc weapons. |
4 | Angelic Blood | Aasimars: +2 saves against evil effects and stabilizing, and it opens Angel Wings. |
4 | Angel Wings | Aasimars, 10th: permanent wings, fly 30 ft. (20 ft. in medium or heavy armor). |
3 | Armor of the Pit | Tieflings: +2 natural armor. |
2 | Deadly Horns | Tieflings: a 1d6 gore attack. |
3 | Fiendish Heritage | Tieflings, 1st level only: pick a fiend heritage's ability scores and traits. |
4 | Magical Tail | Kitsune: two spell-like abilities a day from a growing list, up to dominate. Take it several times for a Cha kitsune. |
3 | Tengu Wings | Tengu, 5th: once a day sprout wings with a 30 ft. fly speed. |
3 | Wings of Air | Sylphs, 9th: a fly speed equal to your base speed. |
3 | Drow Nobility | Drow: detect magic at will, feather fall and levitate. Starts the drow nobility chain. |
2 | Aquatic Ancestry | Undines: amphibious and +10 ft. swim. |
'''

WILD = '''
4 | Powerful Shape | Druid 8: count as one size larger for CMB and CMD while wild shaped. Grappling druids want it. |
3 | Planar Wild Shape | Spend another wild shape use to add the celestial or fiendish template to an animal form. |
3 | Aspect of the Beast | A bestial trait: low-light vision and darkvision, claws, running jumps without a run-up, or +2 initiative and Survival. |
2 | Destructive Dispel | A successful targeted dispel also stuns on a failed Fort save. |
2 | Dispel Synergy | Dispel something on a foe: –2 to its saves against your spells. |
'''
