"""Martial feat rows by fighting style. One row per feat across the whole guide (a feat sits in the chapter where it matters most;
other chapters point to it). @EITR = Ask Your GM number for "feats built on removed feats".
"""

WEAPON = '''
5 | Weapon Focus | +1 attack with one weapon. Cheap, and the gate to Weapon Specialization, Dazzling Display, the Grace feats and many styles. | also=Archery, Dex melee; eitr=5:Applies to a whole weapon group.
4 | Weapon Specialization | +2 damage with one weapon. Fighter 4 (or a class that counts as one). | eitr=4:Applies to a whole weapon group.
3 | Greater Weapon Focus | Another +1 attack. Fighter 8. | eitr=3:Applies to a whole weapon group.
3 | Greater Weapon Specialization | Another +2 damage. Fighter 12. | eitr=3:Applies to a whole weapon group.
5 | Advanced Weapon Training | Fighters only: an advanced weapon training option in place of a feat. Some options beat any feat (see the Fighter tome). |
4 | Martial Versatility | Humans, fighter 4: one weapon feat applies to the whole weapon group. | eitr=1:The core weapon feats already apply to a group.
3 | Penetrating Strike | Weapon Focus weapons ignore 5 points of DR (not DR/—). Fighter 12. |
2 | Greater Penetrating Strike | Ignore 10 points of DR, or 5 of DR/—. Fighter 16. |
3 | Arcane Strike | Any arcane caster: swift action, +1 damage (+1 per 5 caster levels) and weapons count as magic. A free damage bump for gishes and bloodragers. | also=Casters
2 | Weapon Versatility | Swift action: your Weapon Focus weapon deals any of B/P/S. Solves DR/bludgeoning and skeletons. |
'''

TWO_HANDED = '''
5 | Power Attack | –1 attack for +2 damage (+50% two-handed), scaling every 4 BAB. The core damage feat of every Str melee build and a gate to dozens of feats. | eitr=X:Risky Strike gives every character with BAB +1 the same trade without a feat.
5 | Furious Focus | No Power Attack penalty on your first attack each turn when wielding two-handed. Fixes the accuracy cost where it matters most. | eitr=3:Its prerequisite Power Attack is removed. Whether it works with Risky Strike is a table call.; ask=@EITR
3 | Vital Strike | Attack action: roll weapon dice twice. For turns when you must move. Best with big dice (enlarged, natural attacks, Large weapons). |
3 | Improved Vital Strike | Weapon dice three times. |
3 | Greater Vital Strike | Weapon dice four times. |
3 | Devastating Strike | +2 per extra Vital Strike die rolled, multiplied on a critical. Makes the Vital Strike line worth it. |
3 | Cleave | Standard action: hit one foe, then attack an adjacent second foe. –2 AC. Useful when you cannot full attack and foes are bunched. | eitr=3:Needs only Str 13 and BAB +1.
2 | Great Cleave | Cleave keeps going while you hit. | eitr=2:Needs Str 13, Cleave and BAB +4. EitR adds Whirling Cleave.
2 | Cleaving Finish | Drop a foe and attack another in reach at your full BAB, once a round. Good against swarms of minions. | eitr=2:Prerequisite Power Attack is removed.; ask=@EITR
2 | Improved Cleaving Finish | Cleaving Finish any number of times a round. | eitr=2:Prerequisite Power Attack is removed.; ask=@EITR
3 | Shield of Swings | Full attack two-handed at half damage for +4 shield AC and CMD. A defensive switch for big-weapon users. | eitr=3:Prerequisite Power Attack is removed.; ask=@EITR
3 | Dreadful Carnage | Drop a foe and demoralize everyone within 30 ft. as a free action. Late but strong with an Intimidate build. | eitr=3:Prerequisites Power Attack and Furious Focus.; ask=@EITR
2 | Pushing Assault | Trade Power Attack damage for a 5-foot push (10 ft. on a crit). Pushes foes off ledges or out of reach. | eitr=1:Prerequisite Power Attack is removed.; ask=@EITR
3 | Raging Brutality | Raging and Power Attacking: spend 3 rage rounds for +Con to damage on two-handed attacks. Big for barbarians at 12th. | eitr=3:Prerequisite Power Attack is removed.; ask=@EITR
2 | Death or Glory | Full-round single attack with +4 against a Large or bigger foe, which then gets a free attack on you. |
3 | Two-Handed Thrower | 1-1/2 Str on damage when you throw with two hands. The core of a Str thrower. | also=Archery
'''

DEFENSE = '''
4 | Shield Focus | +1 shield AC. Cheap, permanent AC for anyone with a shield. | eitr=4:Becomes +5 against ranged attacks (not spells or massive weapons).
3 | Greater Shield Focus | Another +1 shield AC. Fighter 8. | eitr=3:Also applies Shield Focus's ranged bonus to ranged touch attacks.
3 | Saving Shield | Immediate action: give an attacked adjacent ally a +2 shield bonus to AC. A defender's every-round help. |
3 | Missile Shield | Once a round, deflect one ranged weapon attack with your shield. |
2 | Ray Shield | Once a round, deflect a ray with your shield. Long chain (Spellbreaker needs fighter 10). |
3 | Bodyguard | Use an AoO to aid another for an adjacent ally's AC. With Combat Reflexes, a real defender role. |
3 | In Harm's Way | Take a hit aimed at an adjacent ally while aiding their AC. For a high-HP tank with DR. |
2 | Shield Specialization | +2 AC against crit confirmations and shield bonus applies to CMD. Fighter 4. |
2 | Greater Shield Specialization | More AC against crits, and once a day negate a critical hit. Fighter 12. |
3 | Improved Shield Bash | Keep your shield AC when you bash. The start of the shield-bash fighter. |
3 | Shield Slam | Free bull rush on each shield bash hit during a full attack. Pushes foes into allies' AoOs or off ledges. |
3 | Shield Master | No two-weapon penalties on shield bashes and the shield's enhancement applies to bashes. The payoff for shield-bash builds. |
2 | Bashing Finish | Free shield bash when you confirm a critical. |
2 | Armor Focus | +1 armor AC with one armor type. |
2 | Improved Armor Focus | –1 armor check penalty with your focus armor, and character level counts as BAB for armor mastery feats. |
2 | Tower Shield Proficiency | Tower shields: total cover on demand, but –2 to attack. A niche wall. |
2 | Shield Brace | Use a polearm or spear two-handed with a light or heavy shield. Lets a reach fighter keep a shield. |
2 | Two-Weapon Defense | +1 shield AC when fighting with two weapons. A Two-Weapon Fighting tax more than a pick. | also=Two-weapon
'''

DEX = '''
4 | Weapon Finesse | Dex to attack with light weapons, rapier, whip and spiked chain. The start of every Dex melee build. | eitr=X:Every character may use Dex to hit with finesse weapons (and the new agile weapons) without a feat.
5 | Slashing Grace | Dex to damage with one light or one-handed slashing weapon (longsword, scimitar), which also counts as a one-handed piercing weapon for feats and class features. See the FAQ on your other hand. | eitr=5:Weapon Finesse prerequisite is removed.; ask=@EITR
5 | Fencing Grace | Dex to damage with a rapier. The classic Dex rapier build. | eitr=5:Weapon Finesse prerequisite is removed.; ask=@EITR
4 | Dervish Dance | Dex to damage with a scimitar, no shield or off-hand. Needs Perform (dance) 2 ranks. Magus favorite. | eitr=4:Weapon Finesse prerequisite is removed.; ask=@EITR
3 | Starry Grace | Dex to damage with a starknife, melee or thrown. | eitr=3:Weapon Finesse prerequisite is removed.; ask=@EITR
3 | Piranha Strike | Power Attack for light finesse weapons (–1 attack, +2 damage, scaling). Dex builds' only Power Attack. | eitr=1:Risky Strike works with any weapon, so it does little.; ask=@EITR
2 | Agile Maneuvers | Dex instead of Str to CMB. Mostly useful for Dex grapplers and trippers. | db=Agile Maneuvers; eitr=3:Renamed Agile Combatant and extended to hamstring.
'''

TWF = '''
4 | Two-Weapon Fighting | One extra off-hand attack per full attack, penalties to –2/–2 with a light off-hand. The core of every two-weapon build. | eitr=4:Needs Dex 15 only and reduces the penalties more.
4 | Improved Two-Weapon Fighting | A second off-hand attack at –5. Dex 17, BAB +6. | eitr=X:Merged into Greater Two-Weapon Fighting.
3 | Greater Two-Weapon Fighting | A third off-hand attack at –10. Dex 19, BAB +11. | eitr=4:Needs Dex 15 and BAB +6, and gives all your iterative off-hand attacks.
3 | Double Slice | Full Str to damage with the off-hand weapon. Big for Str two-weapon builds. |
2 | Two-Weapon Rend | Hit with both weapons: an extra 1d10 + 1-1/2 Str. Long chain for a modest bonus. |
3 | Two-Weapon Feint | Give up your first primary attack to feint, so your next attack lands while the foe is denied its Dex bonus. Sneak attackers love it. | eitr=2:Combat Expertise is removed, and Deft Maneuvers covers feinting.; ask=@EITR
2 | Improved Two-Weapon Feint | The foe you feint with Two-Weapon Feint stays denied its Dex bonus until the end of your turn, so every remaining attack benefits. | eitr=2:Prerequisites changed.; ask=@EITR
1 | Twin Thunders | Dwarves and gnomes with two bludgeoning weapons: off-hand dice rolled twice, but only against giants. |
'''

RANGED = '''
4 | Point-Blank Shot | +1 attack and damage within 30 ft. The gate to almost every archery feat. | eitr=4:Needs Precise Shot first.
5 | Precise Shot | No –4 for shooting into melee. No ranged build works without it. | eitr=5:No prerequisite. Take it at 1st.
5 | Rapid Shot | One extra shot per full attack, all shots at –2. | eitr=5:Needs Dex 13 and Precise Shot.
5 | Deadly Aim | Power Attack for ranged attacks: –1 attack for +2 damage, scaling with BAB. | eitr=X:Risky Strike covers ranged attacks too.
5 | Manyshot | The first shot of a full attack fires two arrows. Bows only. |
4 | Clustered Shots | Total your full-attack damage against one target before DR. Solves DR for archers. |
4 | Improved Precise Shot | Ignore cover and concealment short of total. Dex 19, BAB +11. |
2 | Pinpoint Targeting | One standard-action shot that ignores armor, natural armor and shield AC. BAB +16 and a full chain. |
3 | Snap Shot | Threaten 5 ft. with your ranged weapon and take AoOs with it. Lets an archer stand next to the melee. |
2 | Improved Snap Shot | Threaten 5 ft. more (10 ft.) with Snap Shot. |
2 | Greater Snap Shot | Ranged AoOs that hit get +2 damage and +2 to confirm crits (+4 at BAB +16, +6 at +20). |
2 | Far Shot | Range-increment penalty halved. Mostly for snipers and thrown weapons. | eitr=2:Needs Precise Shot.
2 | Shot on the Run | Move, shoot once, keep moving. For skirmishers, not full-attacking archers. |
2 | Parting Shot | Once per encounter, shoot during a withdraw. |
2 | Focused Shot | Standard-action shot within 30 ft. that adds Int to damage. For Int-based archers. |
3 | Bullseye Shot | Move action: +4 on your next ranged attack this turn. Helps a sniper or Vital Striking archer. |
3 | Rapid Reload | Reload a hand or light crossbow as a free action, a heavy crossbow or one-handed firearm as a move action, a two-handed firearm as a standard action. Still provokes. | eitr=3:Covers slings and sling staves too.
3 | Crossbow Mastery | Reload any crossbow as a free action and full attack with it as with a bow. The crossbow's Manyshot. |
2 | Distance Thrower | Range penalties with thrown weapons reduced by 2. |
2 | Point-Blank Master | Shooting one chosen ranged weapon type does not provoke. Needs Weapon Specialization (archery rangers can take it with Weapon Focus). | eitr=2:Applies to a whole ranged weapon group.
2 | Splash Weapon Mastery | Better splash-weapon damage and accuracy for a bomb-and-flask thrower. |
3 | Startoss Style | One thrown-group weapon, nothing in the off hand: +2 damage, +2 more per Startoss feat (max +6). The thrown-weapon damage engine. |
3 | Startoss Comet | Standard action: hit, then a second thrown attack at a foe within one range increment. Cleave for throwers. |
3 | Startoss Shower | Startoss Comet keeps going: more attacks as long as you hit (1 + 1 per 5 BAB). |
3 | Amateur Gunslinger | Non-gunslingers: 1 grit and one 1st-level deed. Opens grit feats. |
2 | Gunsmithing | With a gunsmith's kit, make and restore firearms, bullets and black powder without Craft checks. For gun users outside the gunslinger class. |
2 | Signature Deed | Gunslinger 11: one deed costs one less grit. |
'''

CRITS = '''
4 | Improved Critical | Double the threat range of one weapon (doesn't stack with keen). BAB +8. The base of every crit build. | eitr=4:Applies to a whole weapon group.
3 | Critical Focus | +4 to confirm criticals. A tax for the critical feats more than a pick on its own. |
4 | Staggering Critical | A confirmed crit staggers for 1d4+1 rounds (Fort: 1 round). A staggered foe can't full attack. Best critical feat by BAB +13. |
3 | Stunning Critical | A confirmed crit stuns for 1d4 rounds (Fort to stagger). BAB +17. |
3 | Bleeding Critical | A confirmed crit with a slashing or piercing weapon adds 2d6 bleed. |
3 | Sickening Critical | A confirmed crit sickens for 1 minute, no save. |
3 | Blinding Critical | A confirmed crit permanently blinds (Fort to dazzle). BAB +15. |
2 | Tiring Critical | A confirmed crit fatigues. |
2 | Exhausting Critical | A confirmed crit exhausts. |
2 | Deafening Critical | A confirmed crit deafens permanently (Fort: 1 round); hurts enemy casters. |
2 | Crippling Critical | A confirmed crit halves speed for a minute (Fort: 1d4 rounds). |
3 | Critical Mastery | Apply two critical feats to every critical. Fighter 14. |
2 | Impaling Critical | Impale a foe on a piercing crit for extra damage each round. |
3 | Sneaking Critical | A confirmed sneak-attack crit adds sneak attack dice equal to the weapon's multiplier. |
2 | Dispelling Critical | Swift action on a crit: cast a prepared dispel magic as a targeted dispel on the foe. |
2 | Bloody Assault | –5 attack for 1d4 bleed on every hit. Rarely worth the penalty. |
'''

MANEUVERS = '''
3 | Combat Expertise | –1 attack for +1 dodge AC, scaling with BAB. The Int 13 tax for every Int-based maneuver feat. | eitr=X:Defensive Stance gives every character with BAB +1 the same trade, Deft Maneuvers replaces it as a prerequisite.
4 | Improved Trip | +2 to trip and no AoO. Trip plus reach plus Combat Reflexes is the best control in the game. | eitr=X:Merged into Deft Maneuvers (trip, disarm and feint).
4 | Greater Trip | +2 more, and foes you trip provoke AoOs as they fall. | eitr=4:Needs Deft Maneuvers, Dex 13 and BAB +6.
3 | Improved Bull Rush | +2 to bull rush and no AoO. | eitr=X:Merged into Powerful Maneuvers.
3 | Greater Bull Rush | Foes you bull rush provoke from your allies. | eitr=3:Needs Powerful Maneuvers.
3 | Improved Disarm | +2 to disarm and no AoO. Ends fights against weapon users. | eitr=X:Merged into Deft Maneuvers.
3 | Greater Disarm | Disarmed weapons land 15 ft. away. | eitr=3:Needs Deft Maneuvers.
3 | Improved Dirty Trick | +2 to dirty trick and no AoO: blind, deafen, entangle, shake or sicken. Hits foes immune to trip and grapple. |
3 | Greater Dirty Trick | Dirty tricks last 1d4 rounds longer and need a standard action to remove. |
4 | Quick Dirty Trick | A dirty trick in place of your first attack in a full attack. |
3 | Improved Reposition | +2 to reposition and no AoO. |
2 | Greater Reposition | Repositioned foes provoke from your allies. |
2 | Improved Overrun | +2 to overrun and no AoO. | eitr=X:Merged into Powerful Maneuvers.
2 | Greater Overrun | Overrun foes provoke as they fall prone. | eitr=2:Needs Powerful Maneuvers.
2 | Improved Sunder | +2 to sunder and no AoO. | eitr=X:Merged into Powerful Maneuvers.
2 | Greater Sunder | Damage left over from a sunder carries through to the wielder. | eitr=2:Needs Powerful Maneuvers.
2 | Improved Drag | +2 to drag and no AoO. |
1 | Improved Steal | +2 to steal and no AoO. Few things worth stealing mid-fight. |
3 | Improved Feint | Feint as a move action. For sneak attackers and Two-Weapon Feint. | eitr=X:Merged into Deft Maneuvers.
3 | Greater Feint | A feinted foe loses its Dex to AC for a full round. | eitr=3:Needs Deft Maneuvers.
3 | Improved Grapple | +2 to grapple and no AoO. | eitr=X:Merged into Unarmed Combatant.
3 | Greater Grapple | Keep a grapple as a move action, so you can grapple twice a round. | eitr=3:Needs Unarmed Combatant.
2 | Rapid Grappler | After keeping a grapple with Greater Grapple, a swift-action grapple check at –5. |
2 | Pinning Knockout | Double the nonlethal damage you deal by grapple to a pinned foe. |
3 | Felling Smash | Single attack with Power Attack: free trip attempt if you hit. | eitr=2:Prerequisites Combat Expertise, Improved Trip and Power Attack are removed.; ask=@EITR
3 | Dirty Fighting | When flanking, give up the +2 to avoid provoking with a maneuver, and counts as Combat Expertise for maneuver feats. Removes the Int 13 tax. |
2 | Fury's Fall | Add Dex to CMB on trips. |
3 | Ki Throw | Trip unarmed and throw the foe into a square of your choice. |
2 | Improved Ki Throw | Throw a tripped foe into other creatures. |
2 | Bull Rush Strike | A confirmed crit gives a free bull rush. |
2 | Disarming Strike | A confirmed crit gives a free disarm. |
2 | Tripping Staff | Your quarterstaff gains the trip feature. For staff magi and quarterstaff trippers. |
'''

REACH = '''
3 | Lunge | +5 ft. reach until your turn ends at –2 AC. Reaches foes a step too far. |
3 | Step Up | Follow a foe who 5-foot steps away. Keeps casters and archers stuck to you. |
2 | Following Step | Step Up lets you follow up to 10 ft. |
2 | Step Up and Strike | Attack the foe you followed with Step Up. |
4 | Stand Still | An AoO that stops a moving foe. The core of a reach-control build. | eitr=X:Replaced by the hamstring maneuver (any character), Powerful Maneuvers removes its AoO.
3 | Combat Patrol | Full round: threaten 5 ft. more per 5 BAB until your next turn. |
3 | Disruptive | +4 to the DC to cast defensively in your threatened area. Fighter 6. Shuts down casters near you. |
3 | Spellbreaker | Casters who fail to cast defensively near you provoke. Fighter 10. |
3 | Pin Down | Foes you threaten provoke when they 5-foot step or withdraw. Fighter 11. |
2 | Strike Back | Ready an attack against anyone who hits you in melee, even out of reach. Answers reach monsters. |
2 | Spring Attack | Move, attack once, keep moving, no AoO from the target. A skirmisher's feat; a full attack usually does more. | eitr=2:Needs Dex 13, Dodge and BAB +4 (Mobility is folded into Dodge).
2 | Whirlwind Attack | Full round: one attack against every foe in reach. Long chain (Int 13, Combat Expertise, Spring Attack). | eitr=2:Needs Dex 13, Combat Reflexes, Dodge and Spring Attack (no Int or Combat Expertise).
3 | Vicious Stomp | A foe that falls prone next to you provokes an unarmed AoO. Great with trip builds. |
'''

MOUNTED = '''
4 | Mounted Combat | Once a round, Ride check to negate a hit on your mount. Keeps the horse alive. |
4 | Ride-By Attack | Charge, attack and keep moving. A charge lancer's core feat. |
5 | Spirited Charge | Double damage on a mounted charge (triple with a lance). The mounted damage payoff. |
3 | Trample | Overrun on horseback; foes can't avoid it and the mount gets a hoof attack. |
3 | Mounted Archery | Halve the ranged penalty while your mount moves. |
3 | Trick Riding | In light or no armor, no Ride checks for DC 15 tasks, and Mounted Combat works twice a round. |
3 | Mounted Skirmisher | Mount moves and you still full attack. Ride 14. |
2 | Unseat | Knock a mounted foe off on a lance charge. | eitr=2:Needs Powerful Maneuvers instead of Power Attack and Improved Bull Rush.
'''

UNARMED = '''
3 | Improved Unarmed Strike | Unarmed strikes count as armed and deal lethal damage. Monks and brawlers have it free. A tax for every style feat. | eitr=X:Replaced by Unarmed Combatant (Dex 13), which also covers Improved Grapple.
4 | Stunning Fist | Stun a foe on a hit, Fort negates. Monks get it free and use it as a delivery for Medusa's Wrath and Dragon Ferocity. |
4 | Medusa's Wrath | Two extra unarmed strikes in a full attack against dazed, flat-footed, stunned or staggered foes. | eitr=4:Needs Scorpion Stance in place of Scorpion Style.
2 | Scorpion Style | Standard-action strike reduces the target's speed to 5 ft. | eitr=X:Replaced by Scorpion Stance.
2 | Gorgon's Fist | Standard-action strike staggers a slowed foe. Mostly a tax for Medusa's Wrath. |
3 | Elemental Fist | Add 1d6 energy damage to an unarmed strike, a few times a day. |
4 | Dragon Style | Charge through allies and difficult terrain, 1-1/2 Str on your first unarmed hit, saves vs stun. |
4 | Dragon Ferocity | Double Str on your first unarmed hit (1-1/2 on the rest), and crits or stuns shake the foe. |
4 | Crane Style | Fight defensively at –2 for +1 extra dodge AC. |
4 | Crane Wing | Fighting defensively with a hand free: +4 dodge AC against melee, lost until your next turn once an attack misses you by 4 or less. In total defense, deflect one melee attack a round instead. (This is the errata text; the old free deflection while fighting defensively is gone.) |
3 | Crane Riposte | Fighting defensively at only –1, and an AoO when you deflect. |
4 | Snake Style | Immediate action: use a Sense Motive check as your AC against one attack. |
3 | Snake Sidewind | +4 CMD against trip and +4 against being knocked prone, and Sense Motive helps you confirm unarmed critical hits. |
3 | Snake Fang | Unarmed AoO when a foe misses you; immediate-action strike after. |
3 | Panther Style | Swift action: retaliate against AoOs provoked by moving. |
2 | Panther Claw | Panther Style retaliations become free actions, up to Wis modifier a turn. |
3 | Snapping Turtle Style | +1 shield AC with a free hand. A cheap AC bump for unarmed builds. |
3 | Tiger Style | Slashing unarmed strikes with bleed on crits, and +2 CMD vs maneuvers. |
3 | Mantis Style | Extra Stunning Fist use and +2 to its DC. |
2 | Wolf Style | AoOs slow foes; the chain trips fleeing foes. |
4 | Jabbing Style | Hitting the same target again in a round adds 1d6, and more with flurries. Brawlers love it. |
4 | Jabbing Master | Jabbing Style bonus becomes 2d6 for two hits and 4d6 for three or more. A big brawler payoff at 12th. |
4 | Pummeling Style | Total all unarmed full-attack damage before DR, like one big hit. Brawlers get the most from it. |
3 | Boar Style | Slashing unarmed strikes, and 2d6 extra once a round for two hits on one foe. |
2 | Monkey Style | Fight from prone without penalties and stand as a swift action. |
2 | Kirin Style | Swift Knowledge check vs a creature for +2 saves and dodge AC against it. Kirin Strike adds twice Int to damage. |
3 | Ascetic Style | Use a monk weapon with unarmed-strike feats. The chain gives a monk weapon unarmed damage. |
3 | Ascetic Form | The style weapon works with class abilities that need unarmed strikes. |
3 | Ascetic Strike | The style weapon deals a monk's unarmed damage (4 levels lower). |
2 | Perfect Style | Energy resistance 5 by your chosen House of Perfection; the chain adds more. |
3 | Feral Combat Training | Use a natural weapon with unarmed-strike feats (and flurry, for monks). |
4 | Improved Natural Attack | One natural attack's damage dice go up a step. Animal companions and eidolons want it. | also=Companions
'''

FEAR = '''
3 | Intimidating Prowess | Add Str to Intimidate. Cheap, strong for Str builds that demoralize. |
3 | Dazzling Display | Full round: demoralize everyone within 30 ft. who sees you. Opens Shatter Defenses. Weak without action help. |
4 | Shatter Defenses | Shaken or worse foes are flat-footed to you. Stacks with sneak attack. |
2 | Deadly Stroke | Double damage and 1 Con bleed against a stunned or flat-footed foe. BAB +11, long chain. |
3 | Gory Finish | Attack action with your focus weapon: if it drops the foe, a swift-action demoralize on everyone within 30 ft. |
4 | Cornugon Smash | Free demoralize when you hit with Power Attack. Ranks well for any Str Intimidate build. | eitr=3:Prerequisite Power Attack is removed.; ask=@EITR
3 | Hurtful | Demoralize a foe and spend a swift action to attack it. |
3 | Enforcer | Nonlethal hits demoralize for free. |
2 | Antagonize | Diplomacy or Intimidate to force a foe to attack you. A tank's taunt. |
'''
