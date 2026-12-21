"""Halfling Opportunist: content. Rules from classes/prestige.md (builder-ref text, Halflings of MathFinder World)."""

NAME, PACKAGE, VERSION, MOTIF = 'Halfling Opportunist', 'prestige_halfling_opportunist', '1.0', 'sword'
TAGLINE = 'a short guide to the Halfling Opportunist prestige class, the lucky halfling who turns foes\' moves against them, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Halfling Opportunist is a five-level halfling-only class for rogues and other skirmishers. It adds +2d6 sneak attack, '
        'raises the halfling luck bonus on saves to +3, lets you turn an enemy\'s own action into an aid another bonus for you, and at '
        '5th level adds sneak attack to every attack of opportunity. Entry is easy: two skills and Defensive Combat Training.')

GLANCE = [
    ('Role', 'Halfling skirmisher who adds sneak attack to attacks of opportunity.'),
    ('Best way in', 'Rogue 5 (enter at 6th): Perception and Stealth 5 ranks and Defensive Combat Training by 5th.'),
    ('Strengths', 'Sneak attack keeps growing (+2d6); +3 halfling luck on all saves; sneak attack on every attack of opportunity at 5th; 6 + Int skills; only five levels.'),
    ('Weaknesses', 'Halflings only; exploitive maneuver depends heavily on GM rulings; rogue talents stall; no weapon or armor proficiencies.'),
]
BOTTOM = ('A good five-level stop for a halfling rogue: enter at 6th, take Combat Reflexes, and let [[Opportunity Attacker]] turn every '
          'attack of opportunity into a sneak attack. [[Exploitive Maneuver]] is fun but rests on your GM\'s rulings.')

HOW = {
    'Race': 'Halfling.',
    'Skills': 'Perception and Stealth, 5 ranks each: 5th level at the earliest.',
    'Feats': 'Defensive Combat Training: one feat, no prerequisites.',
}
ENTRY = dict(ranks={'Perception': 5, 'Stealth': 5}, feats=['Defensive Combat Training'], other=['halfling'])

ROUTES = [
    dict(name='Rogue 5', how='Both skills are class skills; sneak attack stacks.', sequence=[['Rogue', 5]]),
    dict(name='Slayer 5', how='Both skills are class skills; sneak attack stacks; studied target stalls.', sequence=[['Slayer', 5]]),
    dict(name='Ranger 5', how='Both skills are class skills; gains sneak attack from nothing.', sequence=[['Ranger', 5]]),
    dict(name='Bard 5', how='Both skills are class skills; spells and performances stall.', sequence=[['Bard', 5]]),
]

FEATURES_INTRO = 'No weapon or armor proficiencies. d8, 3/4 BAB, good Reflex and Will, 6 + Int skills, five levels, no spellcasting.'
FEATURES = '''
4 | Opportunity Attacker | At 5th, your attacks of opportunity deal sneak attack damage even if the target is not flat-footed or denied its Dexterity bonus. | db=Opportunity Attacker (Ex)
3 | Exceptionally Lucky | Your halfling racial bonus on saves rises to +2 at 2nd and +3 at 4th. | db=Exceptionally Lucky (Ex)
3 | Sneak Attack | +1d6 at 2nd and +2d6 at 4th; stacks with other sneak attack. | db=Sneak Attack (Ex)
3 | Exploitive Maneuver | As an immediate action when a foe that can reach you acts, a combat maneuver check against its CMD gives you an aid another bonus on your next skill check, attack or AC, and a penalty on the foe\'s roll. The GM decides what uses fit, and may allow Dex or Cha instead of Str. | db=Exploitive Maneuver (Ex)
2 | Fit In | At 3rd, use Disguise instead of Diplomacy to improve the attitudes of NPCs. | db=Fit In (Ex)
1 | Excellent Aid | +1 (+2 at 3rd, +3 at 5th) to the aid another bonus others give you. | db=Excellent Aid (Ex)
1 | Trap Spotter | The rogue talent: an automatic Perception check for traps within 10 feet. | db=Trap Spotter (Ex)
1 | Improved Trap Spotter | At 2nd, trap spotter works within 20 feet. | db=Improved Trap Spotter (Ex)
'''

FEEDERS = '''
4 | Rogue | Sneak attack stacks; only rogue talents stall for five levels.
3 | Slayer | Sneak attack stacks; studied target and slayer talents stall.
2 | Ranger | Gains sneak attack; spells, favored enemy and the companion stall.
2 | Bard | Gains sneak attack; casting and performances stall.
'''

PATH_ROUTE = 'Rogue 5'
PATH = dict(
    name='Lucky sticker', rating=3, tags=['skirmisher', 'sneak attack'],
    pitch='A halfling rogue 5 who enters at 6th, adds +2d6 sneak attack, and turns every attack of opportunity into a sneak attack from 10th.',
    online='Online at 6th; +1d6 sneak attack and +2 luck at 7th; fit in at 8th; +2d6 and +3 luck at 9th; opportunity attacker at 10th.',
    round='Flank for sneak attack; with Combat Reflexes, punish every foe who provokes with a full sneak attack.',
    build=[('Race', 'Halfling: +2 Dex, +2 Cha, -2 Str; luck on all saves.'),
           ('Scores', 'Str 8 (10 - 2), Dex 19 (17 + 2), Con 14, Int 13, Wis 12, Cha 14 (12 + 2).'),
           ('Classes', 'Rogue 5, Halfling Opportunist 5, rogue 10.'),
           ('Weapon', 'Short sword, with a buckler.')],
    sequence=[['Rogue', 5], ['Halfling Opportunist', 5], ['Rogue', 10]],
    multiclass='Rogue to 5, all five opportunist levels, then rogue.',
    levels=[
        (1, 'Rogue 1: Weapon Finesse.'),
        (3, 'Rogue 3: Defensive Combat Training.'),
        (5, 'Rogue 5: Combat Reflexes. 5 ranks each in Perception and Stealth.'),
        (6, 'Halfling Opportunist 1: exploitive maneuver, trap spotter, excellent aid +1.'),
        (7, 'Halfling Opportunist 2: Weapon Focus (short sword). Sneak attack +1d6, exceptionally lucky +2.'),
        (8, 'Halfling Opportunist 3: fit in, excellent aid +2.'),
        (9, 'Halfling Opportunist 4: Improved Initiative. Sneak attack +2d6, exceptionally lucky +3.'),
        (10, 'Halfling Opportunist 5: opportunity attacker, excellent aid +3.'),
        (11, 'Rogue 6: Dodge.'),
        (13, 'Rogue 8: Improved Critical (short sword).'),
        (15, 'Rogue 10: Iron Will.'),
        (17, 'Rogue 12: Toughness.'),
        (19, 'Rogue 14: Lightning Reflexes.'),
        (20, 'Rogue 15: sneak attack +10d6 in all.'),
    ],
    items=[('+1 short sword', 'Hits for the sneak attack.'),
           ('Belt of incredible dexterity', 'Attack, AC and Reflex.'),
           ('Cloak of resistance', 'Saves, stacking with the luck bonus.')],
    weak=['Rogue talents stall for five levels.',
          'Exploitive maneuver needs a combat maneuver check and a GM ruling every time.',
          'Small size and Str 8: low damage per hit beyond sneak attack.'],
    eitr='Under EitR, Weapon Finesse is removed (Dexterity to hit is free), Dodge includes Mobility, and Weapon Focus and Improved Critical cover all light blades.',
    ask=[1],
)

EITR_INTRO = ('EitR does not change Defensive Combat Training, so entry stays at 6th. In the sample build, Weapon Finesse, Dodge and '
              'the weapon feats change.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'Routes and entry levels']

ASK = [
    ('exploit', 'What exploitive maneuver can do',
     'Exploitive maneuver lets the GM decide whether a foe\'s action can help you, and which ability score replaces Strength on the check. Agree with your GM, before play, a few uses that work (a jump off a swinging club, a feint off a missed swing).'),
]
TRAPS = [
    ['Exploitive maneuver needs the foe to hit you', 'Once the maneuver check succeeds, the foe\'s roll does not matter.'],
    ['Excellent aid boosts the aid you give', 'Only aid others give you.'],
    ['Opportunity attacker works on every attack', 'Only on attacks of opportunity; take Combat Reflexes to get more of them.'],
    ['Exceptionally lucky adds to the +1', 'The racial bonus becomes +2, then +3; it does not stack with itself.'],
]
