"""Pit Fighter: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Pit Fighter', 'prestige_pit_fighter', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: Intimidating Prowess replaces Furious Focus, which needs a two-handed weapon; the path keeps a hand free for weapon trick)'
TAGLINE = 'a short guide to the Pit Fighter prestige class, the arena brawler who plays to the crowd, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Pit Fighter is a full-BAB, d10 arena brawler with good Fortitude and 2 + Int skills. It turns ordinary fights into '
        'performance combat a few times a day, rages when the (real or imagined) crowd loves it, and builds on dirty tricks: Improved, '
        'Quick and Greater Dirty Trick as bonus feats, and damage with every dirty trick. It also adds damage and crit confirmation '
        'with performance weapons. Entry needs Dazzling Display, Intimidate 5, a Perform skill at 3, and rage or orc ferocity.')

GLANCE = [
    ('Role', 'Barbarian showman who blinds and entangles foes with dirty tricks.'),
    ('Best way in', 'Barbarian 5 (enter at 6th): rage and Intimidate are built in; Perform is cross-class.'),
    ('Strengths', 'Full BAB and d10; three dirty trick feats free, ignoring Int 13 and Combat Expertise; a dirty trick also deals weapon damage; rage from the crowd without spending rounds.'),
    ('Weaknesses', 'Showmanship needs the performance combat rules (Ultimate Combat, outside the reference files); performance weapons only for some features; rage powers stall.'),
]
BOTTOM = ('A fair pick for a barbarian who likes dirty tricks: enter at 6th, get the whole [[Weapon Trick]] chain free, and use '
          '[[Showmanship]] to rage from the crowd. Agree the performance combat rules with your GM first.')

HOW = {
    'Alignment': 'Any nonlawful.',
    'Feats': 'Dazzling Display (Weapon Focus): one feat, two with its prerequisite.',
    'Skills': 'Intimidate 5 ranks, and Perform (act, comedy or dance) 3 ranks: 5th level at the earliest.',
    'Special': 'The orc ferocity racial trait or the rage class feature.',
}
ENTRY = dict(ranks={'Intimidate': 5, 'Perform': 3}, feats=['Dazzling Display', 'Weapon Focus'],
             features=[('Rage or orc ferocity', {'Barbarian': 1, 'Barbarian (Unchained)': 1, 'Bloodrager': 1, 'Skald': 1})],
             other=['any nonlawful alignment'])

ROUTES = [
    dict(name='Barbarian 5', how='Rage at 1st, Intimidate a class skill; Perform is cross-class; rage powers stall.', sequence=[['Barbarian', 5]]),
    dict(name='Bloodrager 5', how='Bloodrage counts as rage ({{label:ask}} #{rage}); spells and bloodline powers stall.', sequence=[['Bloodrager', 5]]),
    dict(name='Skald 5', how='Raging song and Perform fit; casting stalls ({{label:ask}} #{rage}).', sequence=[['Skald', 5]]),
    dict(name='Half-orc fighter 5', how='Orc ferocity meets the special requirement; bonus feats come early.', sequence=[['Fighter', 5]], grants=['Rage or orc ferocity']),
]

FEATURES_INTRO = ('Proficient with simple and martial weapons with the performance quality, light and medium armor, and shields. No spellcasting. '
                  'd10, full BAB, good Fortitude, 2 + Int skills.')
FEATURES = '''
4 | Weapon Trick | At 3rd, Improved Dirty Trick as a bonus feat; dirty tricks with a performance weapon also deal its damage once a round. | db=Weapon Trick (Ex)
4 | Tricky Assault | At 6th, Quick Dirty Trick as a bonus feat: a dirty trick in place of your first attack. | db=Tricky Assault (Ex)
3 | Brutal Trick | At 9th, Greater Dirty Trick as a bonus feat; removing your trick\'s condition provokes from you. | db=Brutal Trick (Ex)
3 | Showmanship | 1/day (4/day at 10th), treat a fight as performance combat, with the crowd starting indifferent. | db=Showmanship (Ex)
3 | Roar of the Crowd | At 5th, rage (as a barbarian) in any performance-combat round when the crowd is helpful. | db=Roar of the Crowd (Ex)
3 | Greater Roar of the Crowd | At 10th, rage when the crowd is friendly or better; +6 Str and Con when it is helpful. | db=Greater Roar of the Crowd (Ex)
2 | Arena Weapon Expertise | At 2nd, +1 damage and crit confirmation with performance weapons; +2 at 5th, +3 at 8th. | db=Arena Weapon Expertise (Ex)
1 | Poor Equipment | A swift action ignores the broken condition on one weapon or armor piece for the encounter. | db=Poor Equipment (Ex)
'''

FEEDERS = '''
4 | Barbarian | Rage and Intimidate fit; the dirty trick feats come free; rage powers stall.
3 | Fighter | As a half-orc, orc ferocity qualifies; feats come early; weapon training stalls.
2 | Bloodrager | Fits if bloodrage counts as rage; casting stalls.
2 | Skald | Perform fits; casting and songs stall.
'''

PATH_ROUTE = 'Barbarian 5'
PATH = dict(
    name='Arena champion', rating=3, tags=['melee', 'control'],
    pitch='A human barbarian 5 with a gladius and a free hand who enters at 6th, takes all ten levels for the dirty trick chain, and finishes as a barbarian.',
    online='Online at 6th (showmanship); Improved Dirty Trick at 8th; roar of the crowd at 10th; Quick Dirty Trick at 11th; Greater Dirty Trick at 14th.',
    round='Rage; full attack, swapping the first attack for a dirty trick that blinds or entangles and also deals damage; Dazzling Display to demoralize.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 14.'),
           ('Classes', 'Barbarian 5, Pit Fighter 10, barbarian 5.'),
           ('Alignment', 'Any nonlawful.')],
    sequence=[['Barbarian', 5], ['Pit Fighter', 10], ['Barbarian', 5]],
    multiclass='Barbarian to 5, all ten pit fighter levels, then barbarian.',
    levels=[
        (1, 'Barbarian 1: Power Attack, Weapon Focus (gladius) (human).'),
        (3, 'Barbarian 3: Dazzling Display.'),
        (5, 'Barbarian 5: Intimidating Prowess. 5 ranks in Intimidate, 3 in Perform (act).'),
        (6, 'Pit Fighter 1: poor equipment, showmanship.'),
        (7, 'Pit Fighter 2: Shatter Defenses. Arena weapon expertise.'),
        (8, 'Pit Fighter 3: Improved Dirty Trick (bonus) from weapon trick.'),
        (9, 'Pit Fighter 4: Improved Critical (gladius).'),
        (10, 'Pit Fighter 5: roar of the crowd.'),
        (11, 'Pit Fighter 6: Critical Focus; Quick Dirty Trick (bonus) from tricky assault.'),
        (13, 'Pit Fighter 8: Iron Will.'),
        (14, 'Pit Fighter 9: Greater Dirty Trick (bonus) from brutal trick.'),
        (15, 'Pit Fighter 10: Staggering Critical. Greater roar of the crowd.'),
        (17, 'Barbarian 7: Toughness.'),
        (19, 'Barbarian 9: Lightning Reflexes.'),
    ],
    items=[('+1 gladius', 'A performance weapon for arena weapon expertise and weapon trick.'),
           ('Belt of giant strength', 'Attack, damage and maneuvers.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Rage powers and damage reduction stall for ten levels.',
          'Showmanship relies on rules outside the reference files.',
          'Many features need a performance weapon.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), so the 1st-level pick goes to Toughness; Weapon Focus and Improved Critical cover the light blades group.',
    ask=[1],
)

EITR_INTRO = ('Under EitR, Weapon Focus covers a whole weapon group, so Dazzling Display\'s prerequisite still works; Dazzling Display is unchanged. '
              'In the sample build, Power Attack, Weapon Focus and Improved Critical change.')
EITR_EXTRA = []
EITR_NOT = ['The skill and special requirements', 'Class features']

ASK = [
    ('perf', 'Performance combat',
     'Showmanship and both roar of the crowd features use the performance combat rules from Ultimate Combat, which are not in the reference files. Agree with your GM how crowd attitude and performance checks work at your table.'),
    ('rage', 'Does bloodrage or raging song count as rage?',
     'The special requirement names the rage class feature or orc ferocity. Agree with your GM whether a bloodrager\'s bloodrage or a skald\'s raging song qualifies.'),
]
TRAPS = [
    ['Weapon trick works with any weapon', 'Only a weapon with the performance quality, once a round.'],
    ['Showmanship affects the whole party', 'Only the pit fighter.'],
    ['Roar of the crowd works in every fight', 'Only in performance combat, and only while the crowd is helpful (friendly at 10th).'],
    ['Quick Dirty Trick replaces any attack', 'It must replace the attack with your highest base attack bonus.'],
]
