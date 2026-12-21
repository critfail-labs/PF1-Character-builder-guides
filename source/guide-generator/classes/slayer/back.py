"""Slayer tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows).

The slayer's own FAQ is in its class text (studied target skill bonuses); the others are attached to feats a slayer uses (featb.py, each
summary from the FAQ text in builder-ref). EitR facts are from data/eitr.json and text/eitr.json (the ranger errata changes the archery
and two-weapon style lists; there is no slayer errata).
"""
from classes.common.gambit_rows import weapon_talents

FAQS = [
    ('Studied target skill bonuses grow too', 'The bonus on Bluff, Knowledge, Perception, Sense Motive and Survival rises at 5th, 10th, 15th '
     'and 20th along with the attack, damage and DC bonuses.', ['Studied target']),
    ('Greater Feint helps the whole party', 'A greater-feinted foe loses its Dex bonus against all melee attacks by anyone until the start of '
     'your next turn, so a flanking ally gets sneak attacks too.', ['Greater Feint']),
    ('Manyshot locks in a full attack', 'Once you fire two arrows you can\'t cancel the full attack to move; precision damage such as sneak '
     'attack applies once.', ['Manyshot']),
    ('Vital Strike needs the attack action', 'It works neither on a charge nor with Spring Attack.', ['Vital Strike']),
    ('Weapon Finesse and combat maneuvers', 'Dex replaces Str on CMB only for disarm, sunder and trip with a finesse weapon.', ['Weapon Finesse']),
    ('Slashing Grace and your other hand', 'It works with a buckler, but not with most shields, two-weapon fighting or thrown attacks.',
     ['Slashing Grace']),
    ('Power Attack with a two-handed weapon in one hand', 'Wielded in one hand, a two-handed weapon counts as one-handed for Strength and '
     'Power Attack, unless a rule says otherwise (a lance while mounted still gets the two-handed bonus).', ['Power Attack']),
]

TRAPS = [
    ['Sneak attack works through concealment', 'A slayer\'s sneak attack fails against any concealment: dim light, fog, blur, displacement. '
     '[[Shadow Strike]] fixes it; [[Sniper\'s Eye]] does for ranged attacks within 30 ft.'],
    ['Ranged sneak attack works at any range', 'Only within 30 ft. [[Deadly Range]] adds 10 ft. a pick, and the sniper\'s first shot on an '
     'unaware foe ignores the limit.'],
    ['Studied target needs a move action every time', 'After any sneak attack you may study that foe as an immediate action, and from 7th '
     'studying is a swift action.'],
    ['Assassinate works in a fight', 'You must study the foe for a full round with a standard action, the foe must be denied Dex, and the '
     'attempt fails if the foe knows you are an enemy. It is an opening move from hiding, not a combat tactic.'],
    ['Stack two sneak attack talents on one hit', 'Only one talent marked * (bleeding attack, slowing strike, slow reactions) applies to each '
     'attack; pick before you roll.'],
    ['A critical hit multiplies sneak attack', 'Precision damage is not multiplied on a critical hit.'],
    ['Take the ranger combat style for feats you could take anyway', 'The style\'s value is skipping prerequisites (Dex 17 for Manyshot, Int 13 '
     'and Combat Expertise for Improved Feint). A two-hander gains little from it.'],
    ['Evasion works in any armor', 'Only light or no armor. Medium armor (a breastplate that isn\'t mithral) turns it off.'],
    ['Grappling a foe gives sneak attacks', 'Grappled doesn\'t deny Dex; pinned does. The bounty hunter\'s submission hold adds sneak attack '
     'to grapple damage instead.'],
]

GAMBIT = [
    ['The best slayer favored class bonus (R0002)', 'With any race\'s bonus allowed, the human\'s 1/6 talent and the catfolk\'s +1/3 sneak '
     'attack damage are the strongest; the halfling\'s dodge AC against your studied target suits a front-liner (see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The slayer has no Unchained version. The rogue talents a slayer may take are the Core list named '
     'in the slayer text; a rogue dip may be an Unchained rogue.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. Power '
     'Attack and Deadly Aim are gone (Risky Strike instead), the archery and two-weapon style lists change, and feints and trips go through '
     'Deft Maneuvers.'],
    weapon_talents('A slayer has full BAB, so weapon talents grow as fast for it as for a fighter.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) rewrites the combat feat tree. It has no slayer errata: '
              'studied target, sneak attack, slayer talents and archetypes do not depend on it. It changes the feats a slayer takes, the '
              'ranger combat style lists (EitR\'s ranger errata rewrites archery and two-weapon combat), and the talents that grant a removed '
              'feat (finesse rogue, unbalancing trick, sticks and stones).')

EITR_ROWS = [
    ['Power Attack and Deadly Aim', 'Removed; Risky Strike is a free option at BAB +1.', 'Every two-handed and archer path gains a feat. '
     'Furious Focus and Dreadful Carnage still name Power Attack: agree they work with Risky Strike. ASK YOUR GM.', 'App. I; App. II'],
    ['Weapon Finesse', 'Removed; finesse and agile weapons use Dex to hit by default.', 'The finesse rogue talent does nothing; Fencing Grace '
     'and Slashing Grace name Weapon Finesse and need a ruling. ASK YOUR GM.', 'App. IV'],
    ['Combat Expertise, Improved Feint, Improved Trip', 'Removed; Deft Maneuvers (Dex 13) covers feint, trip and disarm.', 'The deceptive style '
     'and unbalancing trick should grant Deft Maneuvers instead. Greater Feint and Greater Trip need Deft Maneuvers, Dex 13, BAB +6.',
     'App. I'],
    ['Ranger combat styles', 'Archery: Far Shot, Point-Blank Shot, Precise Shot, Rapid Reload, Rapid Shot; at 6th Improved Precise Shot, '
     'Manyshot, Parting Shot, Point-Blank Master; at 10th Pinpoint Targeting, Shot on the Run. Two-weapon: Double Slice, Improved Shield '
     'Bash, Quick Draw, Shield Focus, Two-Weapon Fighting; at 6th Greater Two-Weapon Fighting, Two-Weapon Defense; at 10th Shield Slam, '
     'Two-Weapon Rend.', 'The archer and two-weapon paths pick from these lists. The errata also turns style feats off in heavy armor for a '
     'ranger; whether that applies to a slayer\'s talent is a table call.', 'Class Errata: Ranger'],
    ['Improved and Greater Two-Weapon Fighting', 'Greater Two-Weapon Fighting gives both extra off-hand attacks, Dex 15, BAB +6.', 'The '
     'two-weapon style pick at 6th gives both attacks; the 10th-level pick goes to Two-Weapon Rend.', 'Table 2-2'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot comes first; Point-Blank Shot and Rapid Shot need it.', 'Archers take the same feats in '
     'another order.', 'Table 1-1'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Combat Patrol and the shadowdancer cost a feat less.', 'App. I'],
    ['Nonlethal damage', 'No –4 for nonlethal damage with a lethal weapon, but no critical hits when you do it.', 'Jaguar\'s grace only adds '
     'nonlethal sneak attack; a bounty hunter\'s critical feats do nothing on nonlethal hits.', 'Combat Errata'],
    ['Weapon Focus, Improved Critical', 'Each applies to a fighter weapon group.', 'One weapon training talent covers a whole group.', 'App. I'],
]
