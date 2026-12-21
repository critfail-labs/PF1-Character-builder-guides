"""Darechaser: content. Rules from classes/prestige.md (builder-ref text, Paths of the Righteous)."""

NAME, PACKAGE, VERSION, MOTIF = 'Darechaser', 'prestige_darechaser', '1.0', 'sword'
TAGLINE = 'a short guide to the Darechaser prestige class, the daredevil athlete, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 2

LEAD = ('The Darechaser is a full-BAB athlete who runs on adrenaline: rounds of a rush that add up to +5 on physical checks, dares that add a die to '
        'one roll, and deeds such as extra speed, a dodge bonus, climb and swim speeds or temporary hit points. It is fun and mobile, but the rush helps '
        'checks, not attacks or damage, so it adds less to a fight than the levels it replaces.')

GLANCE = [
    ('Role', 'Mobile athlete and stunt fighter: climbing, leaping, swimming and daring rolls.'),
    ('Best way in', 'Barbarian 5 (enter at 6th): BAB +5 and the three skills as class skills at 5th. Fighters, rangers and slayers also enter at 6th.'),
    ('Strengths', 'Full BAB and d10; up to +5 on Str, Dex and Con checks and athletic skills; +1d6 to +1d10 on a dared roll, attacks and saves included; +30 ft speed, +3 dodge AC or climb and swim speeds.'),
    ('Weaknesses', 'Rush rounds are few and leave you fatigued; no bonus to attack or damage; good-aligned and one god only; rage powers, weapon training or spells stall.'),
]
BOTTOM = ('A flavorful pick for a good-aligned barbarian or fighter in a chase-and-climb campaign, and a weak one for raw damage. Enter at 6th as a '
          'barbarian 5, take [[Untouchable]] and impossible speed as deeds, and save [[Dare]] dice for saves and key attacks.')

HOW = {
    'Alignment': 'Lawful good, neutral good or chaotic good.',
    'Deity': 'Must worship Hidden Strongman God.',
    'Base Attack Bonus': '+5: 5th level for a full-BAB class.',
    'Feats': 'Athletic: one feat.',
    'Skills': 'Acrobatics, Climb and Swim, 5 ranks each.',
}
ENTRY = dict(bab=5, feats=['Athletic'], ranks={'Acrobatics': 5, 'Climb': 5, 'Swim': 5}, other=['good alignment', 'worships Hidden Strongman God'])

ROUTES = [
    dict(name='Barbarian 5', how='All three skills are class skills, and rage rounds can fuel the adrenaline rush. The standard route.', sequence=[['Barbarian', 5]]),
    dict(name='Fighter 5', how='Climb and Swim are class skills; Acrobatics is cross-class. Weapon training stalls.', sequence=[['Fighter', 5]]),
    dict(name='Ranger 5', how='Climb and Swim are class skills; spells and favored enemies stall.', sequence=[['Ranger', 5]]),
    dict(name='Slayer 5', how='All three skills are class skills; studied target and talents stall.', sequence=[['Slayer', 5]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. d10, full BAB, good Fortitude and Reflex, 4 + Int skills. Adrenaline deeds: one at 2nd and '
                  'every 2 levels, each working only during an adrenaline rush; the best are rated below.')
FEATURES = '''
3 | Adrenaline Rush | A free action, 4 + Con rounds a day plus 2 per level after 1st (rage rounds can pay): +1 to +5 on Acrobatics, Climb, Escape Artist, Ride, Swim and Str, Dex and Con checks; fatigued afterward for twice the rounds used. | db=Adrenaline Rush (Ex)
3 | Dare | A swift action and a rush round: add 1d6 (1d8 at 5th, 1d10 at 10th) to one attack, save or check that fulfils a stated dare; if the die made the difference, gain temporary hit points, avoid fatigue or regain rush rounds. | db=Dare (Ex)
3 | Untouchable | A deed: +1 dodge AC during the rush, +2 at 6th, +3 at 10th. Other deeds give +10 to +30 ft speed, climb or swim speed, temporary hit points, or a share for your mount. | db=Untouchable
3 | Adrenaline Deed | At 2nd, 4th, 6th, 8th and 10th, one deed: untouchable, impossible speed, unstoppable (2 hp per level), powerful climber, leaper or swimmer, dare-driven, mounted adrenaline or diehard performer. | db=Adrenaline Deed (Ex)
2 | Record Breaker | At 10th, once a day, double the dare dice, or triple them on a check the rush already improves. | db=Record Breaker (Ex)
'''

FEEDERS = '''
3 | Barbarian | Enters at 6th; rage rounds fuel the rush and dares work while raging if spoken aloud. Rage powers stall.
3 | Slayer | Enters at 6th with all three skills; sneak attack and talents stall.
2 | Fighter | Enters at 6th; bonus feats and weapon training stall for a smaller gain.
2 | Ranger | Enters at 6th; spells, favored enemies and the companion stall.
'''

PATH_ROUTE = 'Barbarian 5'
PATH = dict(
    name='Daredevil raider', rating=2, tags=['melee', 'mobility'],
    pitch='A human barbarian 5 who enters at 6th, rages and rushes together, and dares through every fight.',
    online='Online at 6th (rush, dare); untouchable at 7th; impossible speed at 9th; unstoppable at 11th; record breaker at 15th.',
    round='Rage and start the rush; charge, and dare yourself on the key attack or save.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 14, Con 14, Int 10, Wis 12, Cha 13.'),
           ('Classes', 'Barbarian 5, Darechaser 10, barbarian 5.'),
           ('Alignment', 'Neutral good or chaotic good, and Hidden Strongman God.')],
    sequence=[['Barbarian', 5], ['Darechaser', 10], ['Barbarian', 5]],
    multiclass='Barbarian to 5, all ten darechaser levels, then barbarian.',
    levels=[
        (1, 'Barbarian 1: Athletic, Toughness (human). Rage.'),
        (3, 'Barbarian 3: Improved Initiative.'),
        (5, 'Barbarian 5: Combat Reflexes. 5 ranks each in Acrobatics, Climb and Swim.'),
        (6, 'Darechaser 1: adrenaline rush, dare.'),
        (7, 'Darechaser 2: Vital Strike. Deed: untouchable.'),
        (9, 'Darechaser 4: Dodge. Deed: impossible speed.'),
        (11, 'Darechaser 6: Improved Vital Strike. Deed: unstoppable.'),
        (13, 'Darechaser 8: Lunge. Deed: dare-driven.'),
        (15, 'Darechaser 10: Great Fortitude. Deed: powerful climber; record breaker.'),
        (17, 'Barbarian 7: Greater Vital Strike.'),
        (19, 'Barbarian 9: Step Up.'),
        (20, 'Barbarian 10: rage powers and damage reduction as a 10th-level barbarian.'),
    ],
    items=[('Belt of physical might (Str, Con)', 'Damage, and more rush rounds from Con.'),
           ('Cloak of resistance', 'Saves, with dares for the ones that matter.'),
           ('Boots of striding and springing', 'More speed and jumping on top of the deeds.')],
    weak=['No bonus to attack or damage from the class.',
          'Rush rounds are few and cost fatigue.',
          'Rage powers wait ten levels.'],
    eitr='Under EitR, Dodge also gives Mobility; nothing else in the build changes.',
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not touch the Darechaser\'s entry: Athletic is unchanged, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('dare', 'What counts as a dare?',
     'A dare must be a great deed, and the bonus only applies to a roll that directly helps fulfil it. Agree with your GM how bold a dare must be.'),
    ('rage', 'Rush and rage together',
     'Rage rounds can pay for the rush. Agree whether you can rage and rush at once, and how the fatigue from each combines.'),
]
TRAPS = [
    ['The rush adds to attacks', 'Only to checks: Str, Dex and Con checks and athletic skills. Dare dice are the only attack bonus.'],
    ['Dare benefits are automatic', 'Only if the die made the difference between failure and success.'],
    ['Deeds work all the time', 'Only during an adrenaline rush.'],
    ['You can rush again at once', 'You are fatigued for twice the rounds you used, and cannot rush while fatigued.'],
]
