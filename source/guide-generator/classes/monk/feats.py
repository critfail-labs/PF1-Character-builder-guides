"""Monk tome: the monk bonus feat list, style feats and other feats by role, and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref (bq.py get NAME --text). Lvl is the earliest level a
single-classed Unchained monk (full BAB) meets the prerequisites, ability scores aside; feats with a "monk level N" alternative use it.
A Core monk (3/4 BAB) needs BAB +1 at 2nd, +6 at 8th, +8 at 11th and +11 at 15th, so rows that need BAB say when a Core monk gets there.
Monk bonus feats (1st, 2nd, 6th, 10th, 14th and 18th) ignore prerequisites; rows on the monk list say from which level.
EitR lines are from The Elephant in the Room (Table 2-1 and 2-2, Appendices I to III).
"""

PLAN_COLUMNS = ['Striker (Unchained, default)', 'Defender (Unchained)', 'Tripper (Unchained, Int 13)', 'Zen archer (Core)']
# Normal feats at odd levels (a human adds one at 1st, marked "human"); (B) = a monk bonus feat, which ignores prerequisites.
PLANS = [
    ('1', 'Power Attack · Dodge (B) · Jabbing Style (human)', 'Dodge (B) · Crane Style · Iron Will (human)',
     'Combat Expertise · Combat Reflexes (B) · Power Attack (human)', 'Improved Initiative · Point-Blank Shot (B) · Toughness (human)'),
    ('2', 'Scorpion Style (B)', 'Combat Reflexes (B)', 'Dodge (B)', 'Precise Shot (B) · Weapon Focus (free)'),
    ('3', 'Dragon Style', 'Snake Style', 'Improved Trip', 'Deadly Aim · Point-Blank Master (free)'),
    ('5', 'Dragon Ferocity', 'Crane Wing', 'Vicious Stomp', 'Lightning Reflexes'),
    ('6', 'Mobility (B)', 'Mobility (B)', 'Mobility (B)', 'Improved Precise Shot (B) · Weapon Specialization (free)'),
    ('7', 'Jabbing Dancer', 'Crane Riposte', 'Greater Trip', 'Combat Reflexes'),
    ('9', 'Jabbing Master', 'Snake Sidewind', 'Tripping Strike', 'Clustered Shots'),
    ('10', 'Medusa\'s Wrath (B)', 'Deflect Arrows (B)', 'Medusa\'s Wrath (B)', 'Pinpoint Targeting (B)'),
    ('11', 'Pummeling Style', 'Snake Fang', 'Ki Throw', 'Improved Critical (longbow)'),
    ('13', 'Weapon Focus (unarmed strike)', 'Panther Style', 'Weapon Focus (unarmed strike)', 'Iron Will'),
    ('14', 'Improved Critical (B)', 'Snatch Arrows (B)', 'Improved Bull Rush (B)', 'Shot on the Run (B)'),
    ('15', 'Iron Will', 'Panther Claw', 'Improved Ki Throw', 'Improved Iron Will'),
    ('17', 'Pummeling Charge', 'Improved Iron Will', 'Iron Will', 'Critical Focus'),
    ('18', 'Spring Attack (B)', 'Spring Attack (B)', 'Spring Attack (B)', 'Snatch Arrows (B)'),
    ('19', 'Improved Initiative', 'Panther Parry', 'Improved Iron Will', 'Staggering Critical'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'The monk bonus feat list, style feats rated, and feats by role; feat plans to 20th', key='feats')
    c.bottom('Spend bonus feats on what the list gives that you could not take yet: [[Medusa\'s Wrath]] at 10th (no Gorgon\'s Fist or BAB +11 '
             'needed), [[Improved Trip]] at 6th, [[Snatch Arrows]] without Dex 15. Spend normal feats on [[Power Attack]] and one style chain: '
             '[[Dragon Style]] for damage, [[Jabbing Style]] to [[Jabbing Master]] for flurries, or [[Crane Style]] and [[Snake Style]] for '
             'defence. Add [[Iron Will]] for the Unchained monk\'s poor Will save.')
    c.p(f'Both monks get bonus feats at 1st, 2nd, 6th, 10th, 14th and 18th from the monk list below, ignoring prerequisites (style feats are '
        f'not on it: take them with normal feats). Normal feats come at odd levels. Lvl is the earliest Unchained monk level; a Core monk has BAB '
        f'+1 at 2nd, +6 at 8th, +8 at 11th and +11 at 15th. Feats that say "monk level N" as an alternative to BAB come at that level for both '
        f'monks. Lists that name feats EitR removes are Ask Your GM #{ask["eitr"]}.', 'small')
    c.rated('feat', f'''
5 | Medusa's Wrath | Two extra unarmed strikes at your highest BAB in a full attack against a dazed, flat-footed, paralyzed, staggered, stunned or unconscious foe. Stunning Fist or Spin Kick sets it up. A bonus feat from 10th with no prerequisites. | lvl=10; bonus=monk list at 10th; eitr=5:Still on the EitR monk list at 10th.
4 | Snatch Arrows | Catch a ranged attack you deflect and throw it back. A bonus feat from 10th without Dex 15. | lvl=10; bonus=monk list at 10th; eitr=4:On the EitR list at 10th.
4 | Improved Trip | Trip without provoking, +2. A bonus feat from 6th, skipping Int 13 and Combat Expertise. | lvl=6; bonus=monk list at 6th; eitr=X:Folded into Deft Maneuvers, on the EitR list at 6th.
4 | Dodge | +1 dodge AC; opens Crane Style, Mobility and the Jabbing chain. On the list from 1st. | lvl=1; bonus=monk list at 1st; eitr=4:Includes Mobility.
4 | Combat Reflexes | More attacks of opportunity (Dex bonus). Needed for Snake Fang, Panther Style and Vicious Stomp. On the list from 1st. | lvl=1; bonus=monk list at 1st
4 | Improved Critical | Doubles the unarmed strike threat range. Name the weapon (unarmed strike). A bonus feat from 10th; a Core monk can\'t take it as a normal feat until 11th. | lvl=10; bonus=monk list at 10th; eitr=4:Covers a whole weapon group.
3 | Deflect Arrows | Stop one ranged weapon attack a round with a free hand. On the list from 1st. | lvl=1; bonus=monk list at 1st; eitr=3:Needs Unarmed Combatant or a shield.
3 | Mobility | +4 AC against attacks of opportunity from moving. Needed for Jabbing Dancer. On the list from 6th. | lvl=6; bonus=monk list at 6th; eitr=X:Merged into Dodge.
3 | Improved Grapple | Grapple without provoking, +2. On the list from 1st, skipping Dex 13. | lvl=1; bonus=monk list at 1st; eitr=X:Folded into Unarmed Combatant, which the monk gets free.
3 | Spring Attack | Move, attack once and move on. You give up the flurry, so it is a late bonus pick. On the list from 10th. | lvl=10; bonus=monk list at 10th
3 | Gorgon's Fist | A standard-action unarmed strike that staggers a foe whose speed is reduced (Fortitude negates). Mostly a step to Medusa\'s Wrath, which the list gives without it. On the list from 6th. | lvl=6; bonus=monk list at 6th; eitr=3:Needs Scorpion Stance and makes an entangled or tripped foe flat-footed.
2 | Scorpion Style | A standard-action unarmed strike that cuts the foe\'s speed to 5 ft. (Fortitude negates). On the list from 1st. | lvl=1; bonus=monk list at 1st; eitr=X:Replaced by Scorpion Stance (on the EitR list at 1st).
2 | Improved Bull Rush | Bull rush without provoking, +2. On the list from 6th, skipping Str 13 and Power Attack. | lvl=6; bonus=monk list at 6th; eitr=X:Folded into Powerful Maneuvers, on the EitR list at 6th.
2 | Improved Disarm | Disarm without provoking, +2. On the list from 6th. | lvl=6; bonus=monk list at 6th; eitr=X:Folded into Deft Maneuvers.
2 | Improved Feint | Feint as a move action. On the list from 6th. | lvl=6; bonus=monk list at 6th; eitr=X:Folded into Deft Maneuvers.
2 | Catch Off-Guard | No penalty with improvised melee weapons. On the list from 1st. | lvl=1; bonus=monk list at 1st; eitr=2:Includes Throw Anything.
1 | Throw Anything | No penalty with improvised thrown weapons. On the list from 1st. | lvl=1; bonus=monk list at 1st; eitr=X:Merged into Catch Off-Guard.
''', title='The monk bonus feat list (both monks)', sort=True)
    c.rated('feat', f'''
5 | Improved Unarmed Strike | Free at 1st. Listed because so many feats need it. | eitr=5:The Unchained monk gets Unarmed Combatant instead (adds the Improved Grapple benefits).
5 | Stunning Fist | Free at 1st, one attempt per monk level a day plus one per 4 levels in other classes. Fortitude DC 10 + 1/2 level + Wis. New conditions every 4 levels (see [[ch:class-features]]). | lvl=1
5 | Power Attack | –1 attack for +2 damage, rising every 4 BAB, on every flurry hit. Unchained: 1st; Core: 2nd (BAB +1). | lvl=1; eitr=X:Removed. Risky Strike is a free option at BAB +1.
4 | Improved Initiative | +4 initiative. Reach the caster before it acts. |
4 | Iron Will | +2 Will. The Unchained monk\'s poor save. |
4 | Extra Ki | +2 ki. Can be taken again. Unchained: from 3rd; Core: from 4th. | lvl=3
3 | Weapon Focus | +1 attack with unarmed strike (name it). Unchained: 1st; Core: 2nd. | lvl=1; eitr=3:Covers a whole weapon group (the close group holds unarmed strike).
3 | Improved Iron Will | Reroll one Will save a day. |
3 | Dimensional Agility | Act normally after abundant step. Unchained: once you have the Abundant Step ki power (8th); Core: 12th. | lvl=9
3 | Dimensional Assault | Charge with abundant step, teleporting up to twice your speed. | lvl=9
4 | Dimensional Dervish | A full attack split around teleports (abundant step as a swift action): flurry across the battlefield. Core: 13th at the earliest. | lvl=11
3 | Step Up | Follow a foe who 5-ft. steps away, so it can\'t escape your flurry. | lvl=1
3 | Vicious Stomp | An unarmed attack of opportunity whenever a foe falls prone next to you. With Leg Sweep and trips. |
3 | Ki Throw | Throw a tripped foe into any square you threaten. | lvl=1
2 | Improved Ki Throw | Throw the foe into another creature with a bull rush. |
2 | Elemental Fist | +1d6 energy a few times a day. Small; free to the four winds monk. | lvl=8
2 | Punishing Kick | Push or knock prone a few times a day. Free to the hungry ghost monk. | lvl=8
2 | Perfect Strike | Roll twice with a kama, nunchaku, quarterstaff, sai or siangham. Free to the zen archer and weapon adept. | lvl=8
2 | Spider Step | Move across walls or water up to half your slow fall distance. Needs slow fall (the Core feature, or the Unchained ki power). Acrobatics and Climb 6 ranks. | lvl=6
2 | Combat Stamina | A stamina pool for the combat tricks printed in many feats. Optional Unchained rule (Ask Your GM #{ask["stamina"]}). |
2 | Toughness | +3 hit points, +1 per Hit Die past 3rd. |
2 | Lightning Reflexes | +2 Reflex. |
1 | Vital Strike | Needs the attack action: no help in a flurry. | lvl=6
1 | Weapon Finesse | Dex to hit with unarmed strikes, but damage stays on Str (agile amulet: Ask Your GM #{ask["agile"]}). Only for a Dex monk. | eitr=X:Removed. Unarmed strikes always use Dex to hit if better.
''', title='Unarmed strike, ki and general feats', sort=True)
    c.rated('feat', f'''
5 | Dragon Style | 1.5 times Str on the first unarmed hit each round, charge through allies and difficult terrain, +2 on saves against sleep, paralysis and stun. Str 15, Acrobatics 3 ranks. | lvl=3
4 | Dragon Ferocity | Twice Str on the first hit and 1.5 times Str on the rest (official FAQ), and a shaken foe when you crit. Acrobatics 5 ranks. | lvl=5
3 | Dragon Roar | A 15-ft. cone of unarmed damage that shakes, for two Stunning Fist uses. Acrobatics 8 ranks. | lvl=8
5 | Jabbing Style | +1d6 on each unarmed hit against a foe you already hit this round. The flurry of blows class feature meets its BAB +6 option, so it is open at 1st. | lvl=1
4 | Jabbing Dancer | A free 5-ft. step around the foe on each hit. Needs Dodge and Mobility. Monk level 5. | lvl=5; eitr=4:Mobility is folded into Dodge.
5 | Jabbing Master | The Jabbing bonus becomes 2d6 on the second hit and 4d6 on the third and later. Monk level 8; needs Power Attack. | lvl=8; eitr=5:Still names Power Attack (Ask Your GM #{ask["eitr"]}).
4 | Pummeling Style | Total all unarmed hits on one foe before DR. Open at 1st through flurry of blows. | lvl=1
5 | Pummeling Charge | A full attack (flurry) at the end of a charge: pounce for a monk. Monk level 8. | lvl=8
3 | Pummeling Bully | A free trip or reposition after a Pummeling flurry. Needs Improved Trip and Improved Reposition. Monk level 5. | lvl=5; eitr=3:Needs Deft Maneuvers in place of the removed feats (Ask Your GM).
4 | Crane Style | Fighting defensively costs only –2 and gives +1 more dodge AC. Dodge, monk level 1. | lvl=1
5 | Crane Wing | +4 dodge AC against melee while fighting defensively with a hand free. Monk level 5. | lvl=5
3 | Crane Riposte | Fighting defensively at –1, and an attack of opportunity when Crane Wing works. Monk level 7. | lvl=7
4 | Snake Style | Immediate action: a Sense Motive check in place of your AC against one attack. Piercing unarmed strikes. Sense Motive 3 ranks. | lvl=3
3 | Snake Sidewind | +4 CMD against trips, and a critical confirmation with Sense Motive. Sense Motive 6 ranks. | lvl=6
4 | Snake Fang | An unarmed attack of opportunity when a foe misses you, and a second if it hits. Needs Combat Reflexes and Sense Motive 9 ranks. | lvl=9
3 | Mantis Style | +1 Stunning Fist use and +2 to its DC. Heal 3 ranks. | lvl=3
2 | Mantis Wisdom | Half your other class levels count as monk levels for Stunning Fist conditions; cure a stun. Heal 6 ranks. | lvl=6
3 | Mantis Torment | Spend two Stunning Fist uses to daze and impose more penalties. Heal 9 ranks. | lvl=9
3 | Tiger Style | Slashing unarmed strikes, bleed on a crit, +2 CMD against bull rush, overrun and trip. Monk level 3. | lvl=3
3 | Tiger Claws | A two-handed single strike with a free bull rush. Monk level 5. | lvl=5
3 | Tiger Pounce | Power Attack penalty to AC instead of attack, and a half move toward a foe you hit. Monk level 8. | lvl=8
3 | Panther Style | A swift-action unarmed strike back at a foe that takes an attack of opportunity on your movement. Wis 13, Combat Reflexes. |
3 | Panther Claw | Retaliate as a free action, up to Wis-mod times. Wis 15. |
2 | Panther Parry | Your retaliation lands first and gives the foe –2. Wis 15. |
3 | Kraken Style | Wis to damage on each successful grapple check. Needs Improved Grapple. Monk level 3. | lvl=3
3 | Snapping Turtle Style | +1 shield AC with a hand free. Cheap early defence at monk level 1. | lvl=1
2 | Snapping Turtle Clutch | The shield bonus counts on touch AC and CMD, and grapple a foe who misses you. Needs Improved Grapple. Monk level 3. | lvl=3
2 | Snapping Turtle Shell | +2 shield AC and –4 on critical confirmations against you. Monk level 5. | lvl=5
2 | Boar Style | 2d6 once a round when two unarmed hits land on one foe. Intimidate 3 ranks. | lvl=3
2 | Monkey Style | Wis to Acrobatics, fight while prone, stand up as a swift action. Acrobatics and Climb 5 ranks. | lvl=5
3 | Wolf Style | Slow foes you hit hard with attacks of opportunity. Wis 13, Knowledge (nature) 3 ranks. | lvl=3
3 | Ascetic Style | Use a monk weapon with feats that need Improved Unarmed Strike. Needs Weapon Focus with it. Monk level 1. | lvl=1
3 | Ascetic Form | Use the weapon with style strikes and count as a monk of your character level for unarmed feats. Monk level 5. | lvl=5
3 | Ascetic Strike | The weapon deals unarmed strike damage as a monk 4 levels lower, if better. Monk level 7. | lvl=7
2 | Grabbing Style | Grapple one-handed without the –4, and keep Dex to AC while pinning. Open at 1st through flurry of blows. | lvl=1
2 | Efreeti Style | One more Elemental Fist a day, Wis to fire damage, and 1d6 fire even on a miss. Needs Elemental Fist (BAB +8, Core: 11th). | lvl=8
2 | Janni Style | –1 AC for charging and flankers get only +1. Perform (dance) 3 ranks. | lvl=3
2 | Kirin Style | Bonuses against creatures you identify with Knowledge. For an Int monk. Knowledge (arcana) 6 ranks. | lvl=6
1 | Earth Child Style | Dwarf or gnome only; bonuses against giants. |
''', title='Style feats (normal feats: not on the monk list)', sort=True)
    c.p('More style families and monk-only feats. Rows with "monk level N" use the monk level option, which a Core monk meets at the same level. '
        'Rows that need ki work from 3rd (Unchained) or 4th (Core).', 'small')
    c.rated('feat', '''
3 | Archon Style | Move action: adjacent allies get +2 dodge AC against one foe you threaten, and you take –2 AC against it. Needs Combat Expertise and Combat Reflexes. Monk level 1. | lvl=1
3 | Archon Diversion | Pull a melee attack aimed at an adjacent ally onto yourself, then the ally gets an attack of opportunity. A real bodyguard feat. Monk level 3. | lvl=3
2 | Asura Style | Monk weapon or unarmed hits sicken a foe who is casting a divine spell. Narrow. Monk level 5. | lvl=5
3 | Asura Sight | Improved uncanny dodge by character level while in Asura Style. Monk level 9. | lvl=9
3 | Cerberus Style | A standard-action unarmed strike that can hit two more foes in reach, at –2 AC for each. For a mobile monk who can't full attack. Needs Cleave. Monk level 6. | lvl=6
2 | Djinni Style | One more Elemental Fist a day, Wis to its electricity damage, +2 dodge AC against attacks of opportunity. Needs Elemental Fist (BAB +8, Core: 11th). | lvl=8
2 | Marid Style | One more Elemental Fist a day, Wis to cold damage, and +5 ft. unarmed reach while using it. Needs Elemental Fist (BAB +8, Core: 11th). | lvl=8
2 | Shaitan Style | One more Elemental Fist a day, Wis to acid damage, and 1d6 acid even on a miss. Needs Elemental Fist (BAB +8, Core: 11th). | lvl=8
2 | Electric Eel Style | One more Elemental Fist a day and +4 to grapple a foe you shock. For a grappler. Needs Elemental Fist (BAB +8, Core: 11th). | lvl=8
3 | Linnorm Style | –2 AC against melee, but once a foe attacks you, Wis replaces Str on your unarmed damage against it. For a Wis-heavy monk. Monk level 3. | lvl=3
2 | Linnorm Vengeance | +2 to hit a foe that hit you, while in Linnorm Style. Monk level 6. | lvl=6
2 | Kitsune Style | A dirty trick at the end of a charge. Needs Combat Expertise and Improved Dirty Trick. | lvl=1
3 | Street Style | Once a round, a swift action on an unarmed hit adds 1d6 damage and a bull rush. Needs Power Attack and Improved Bull Rush. Monk level 3. | lvl=3
2 | Perfect Style | Energy resistance 5 by House of Perfection. The gate to the Unblinking Flame, Unfolding Wind and Untwisting Iron feats. Monk level 5. | lvl=5
3 | Unblinking Flame Feint | Wis instead of Cha to feint, and Improved Feint for 1 ki. For a Sage Counselor or feint build. Monk level 9. | lvl=9
2 | Unfolding Wind Strike | Double range on thrown weapons, and returning or seeking for 1 ki. For a shuriken thrower. Monk level 9. | lvl=9
2 | Untwisting Iron Strength | Ignore hardness equal to your level, and Improved Sunder for 1 ki. Monk level 9. | lvl=9
3 | Dragonfly Style | Wis on Acrobatics, and +1 to hit next to a wall or tree. Cheap. Acrobatics and Climb 2 ranks. | lvl=2
3 | Octopus Style | Move action: a number of foes equal to your Dex modifier can't flank you. Needs Dodge. | lvl=1
2 | Owl Style | BAB in place of Stealth ranks, and charge while sneaking. Needs Skill Focus (Stealth). | lvl=1
3 | Monkey Moves | Climb and crawl at half speed, and a free 5-ft. step after two unarmed hits in a round. Acrobatics and Climb 8 ranks. | lvl=8
3 | Bull-Catcher Style | Standard action: grapple a foe that moves 10 ft. toward you into your reach, +2 against a charger. A grappler's readied counter. | lvl=1
4 | Combat Style Master | Switch styles as a free action and start every fight in a style, even in the surprise round. For anyone with two style feats. Monk level 5. | lvl=5
3 | Ki Stand | Stand up as a swift action while you have 1 ki (it still provokes). | lvl=3
3 | Practical Kata | Skip the damage on a hit to regain 1 ki, at most 1 a minute and 1 per 4 levels a day. | lvl=3
2 | Spiritual Balance | Still mind works against possession, and 1 ki doubles it. | lvl=4
2 | Deny Death | With 1 ki you don't lose hit points on failed stabilization checks, and ki heals you when you stabilize. Needs Endurance. | lvl=3
3 | One Finger | Stunning Fist as a melee touch attack, or spend a use for +Wis on a maneuver check. No Power Attack with it. Needs Weapon Finesse and ki strike. BAB +8 (Core: 10th, with flurry BAB not counting). | lvl=8
2 | Pinpoint Jab | Spend 1 ki on a full-round targeted strike at the hands or legs (head or torso at BAB +11). BAB +6 (Core: 8th). | lvl=6
2 | Crushing Blow | A full-round Stunning Fist that lowers the foe\'s AC by your Wis modifier for a minute. For a party of hitters. | lvl=1
3 | Stunning Fist Adept | +1 Stunning Fist DC. Does not stack with Mantis Style\'s DC bonus. BAB +3 (Core: 4th). | lvl=3
2 | Jawbreaker | A stun on a grappled, helpless or stunned foe can stop its bite, speech and verbal spells. Heal 6 ranks. | lvl=6
3 | Cornugon Stun | Use Stunning Fist with monk weapons. For a Temple Sword or Sohei build. | lvl=1
3 | Disorienting Blow | Stunning Fist can confuse in place of its other effects. BAB +11 (Core: 15th). | lvl=11
2 | Anticipate Dodge | Up to +2 to hit foes with a dodge bonus. Needs Dodge and Mobility. Monk level 4. | lvl=4
1 | Counter Reflexes | Foes with Mobility lose its bonus against your attacks of opportunity. Monk level 6. | lvl=6
2 | Sculpting the River | A foe you hit twice takes –1 on attacks against others. A combination feat. Needs Dodge. Monk level 6. | lvl=6
2 | Combat Rhythm | Each extra hit on one foe cuts your Power Attack penalty by 1. A combination feat. Monk level 6. | lvl=6
3 | Chokehold | Pin with –5 and choke: no breathing, no speech, no verbal spells. Needs Improved Grapple. Monk level 5. | lvl=5
2 | Overhead Flip | A Savage Slam trip also staggers (Fortitude negates). Monk level 6. | lvl=6
2 | Pinning Rend | Bleed equal to your unarmed damage dice when you damage a pinned foe. Needs Greater Grapple. Monk level 9. | lvl=9
3 | Rapid Grappler | After maintaining with Greater Grapple, a swift-action grapple check at –5. Monk level 9. | lvl=9
3 | Kraken Throttle | Kraken Style damage rises to Wis + 2. Monk level 5. | lvl=5
2 | Deadhand Style | Ki-fuelled strikes that can shake or frighten, +2 against fear. Nongood only. Knowledge (religion) 4 ranks. | lvl=4
2 | Shark Style | Piercing unarmed strikes that add 1d6 bleed. Swim 3 ranks. Monk level 3. | lvl=3
1 | Dolphin Style | +1 to hit a foe next to two of its allies. Swim 3 ranks. Monk level 3. | lvl=3
1 | Barracuda Style | Full unarmed strikes underwater, Wis on Swim. For an aquatic campaign. | lvl=3
''', title='More style families and monk feats', sort=True)
    c.rated('feat', '''
4 | Greater Trip | A tripped foe provokes. With Combat Reflexes and Vicious Stomp, a trip is two free hits. Needs Combat Expertise and Int 13 even if Improved Trip was a bonus feat. Core: 8th. | lvl=6; eitr=4:Needs Deft Maneuvers.
3 | Combat Expertise | Gate to the trip, disarm and feint chains. Int 13. | eitr=X:Removed. Defensive Stance is a free option.
3 | Tripping Strike | A free trip when you confirm a critical hit. BAB +9 (Core: 12th). | lvl=9
3 | Greater Grapple | Maintain a grapple as a move action. BAB +6 (Core: 8th). | lvl=6
3 | Stunning Pin | Spend a Stunning Fist use when you pin. | lvl=1
2 | Pinning Knockout | Double nonlethal damage against a pinned foe. Monk level 9. | lvl=9
2 | Savage Slam | Slam a grappled foe for a free trip. Free to the lifting hand. Monk level 1. | lvl=1
3 | Agile Maneuvers | Dex instead of Str for CMB. Only for a Dex monk. | eitr=3:Renamed Agile Combatant.
3 | Bodyguard | Use an attack of opportunity to aid an adjacent ally\'s AC. |
2 | In Harm's Way | Take the hit for an adjacent ally. |
3 | Wind Stance | 20% concealment against ranged attacks after you move more than 5 ft. Dex 15, BAB +6 (Core: 8th). | lvl=6
3 | Lightning Stance | 50% concealment when you move twice or withdraw. Dex 17, BAB +11 (Core: 15th). | lvl=11
2 | Nimble Moves | Move through 5 ft. of difficult terrain a round. Dex 13. |
2 | Step Up and Strike | Attack the foe as you follow it. Dex 13, BAB +6 (Core: 8th). | lvl=6
2 | Following Step | Follow up to 10 ft. Dex 13. | lvl=1
2 | Intimidating Prowess | Str to Intimidate. On the scaled fist\'s list. |
2 | Dazzling Display | Demoralize every foe within 30 ft. Needs Weapon Focus (unarmed strike). On the scaled fist\'s list. | lvl=1
3 | Shatter Defenses | Shaken foes are flat-footed against you, which turns on Medusa\'s Wrath. BAB +6 (Core: 8th). | lvl=6
''', title='Maneuver, mobility and defence feats', sort=True)
    c.rated('feat', '''
5 | Point-Blank Shot | A zen archer bonus feat at 1st. +1 attack and damage within 30 ft. | lvl=1; eitr=5:Needs Precise Shot under EitR.
5 | Precise Shot | A zen archer bonus feat at 1st. No –4 for firing into melee. | lvl=1; eitr=5:No prerequisite.
4 | Deadly Aim | –1 attack for +2 ranged damage. Not on the zen archer list: a normal feat at 3rd for a Core monk (BAB +1 at 2nd). | lvl=1; eitr=X:Removed. Risky Strike works with bows.
4 | Improved Precise Shot | Ignore cover and concealment short of total. A zen archer bonus feat from 6th. | lvl=11
3 | Clustered Shots | Total your full-attack damage before DR. A normal feat: BAB +6 (Core: 8th). | lvl=6
3 | Pinpoint Targeting | A standard-action shot that ignores armor. A zen archer bonus feat from 10th. | lvl=16
2 | Rapid Shot | A zen archer can\'t use it in a flurry. | lvl=1
2 | Manyshot | A zen archer can\'t use it in a flurry. | lvl=6
''', title='Zen archer feats (Core)', sort=True)
    c.page_break()
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='(B) is a monk bonus feat, which ignores prerequisites (the zen archer uses its own list). Normal feats meet their prerequisites at '
                 'that level: Dragon Style Str 15 and Acrobatics 3 ranks, Dragon Ferocity Acrobatics 5, Jabbing Dancer monk 5 with Dodge and '
                 'Mobility, Jabbing Master monk 8 with Power Attack, Crane Wing monk 5, Crane Riposte monk 7, Snake Style Sense Motive 3, '
                 'Snake Sidewind 6, Snake Fang 9 with Combat Reflexes, Panther Claw Wis 15, Greater Trip BAB +6 and Int 13, Tripping Strike BAB +9, '
                 'Improved Ki Throw Improved Bull Rush. The zen archer is a Core monk: Deadly Aim waits for BAB +1, Clustered Shots for BAB +6 (8th), '
                 'Improved Critical for BAB +8 (11th), Critical Focus BAB +9 (12th) and Staggering Critical BAB +13 (18th). A non-human drops the '
                 'third pick at 1st. Under EitR, Power Attack and Combat Expertise are free, Deft Maneuvers replaces the trip feats, and Dodge '
                 'includes Mobility (see [[ch:the-elephant-in-the-room]]).')
    g.feat_plans = {'page': None, 'columns': PLAN_COLUMNS, 'rows': [{'lvl': l, 'plans': list(p)} for l, *p in PLANS]}
