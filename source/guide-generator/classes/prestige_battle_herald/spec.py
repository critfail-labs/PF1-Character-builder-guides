"""Battle Herald: content. Rules from classes/prestige.md (builder-ref text, APG pg. 260)."""

NAME, PACKAGE, VERSION, MOTIF = 'Battle Herald', 'prestige_battle_herald', '1.3', 'sword'
PREVIOUS = '1.2 (rules review: key item is a headband of alluring charisma; a circlet of persuasion adds to Charisma-based checks, not to Charisma, so it gives no command rounds); 1.1 (complex commands misreading row restored to the class text); 1.0 (rules review: two misreading rows, Ask Your GM banner layout)'
TAGLINE = 'a short guide to the battle herald prestige class, the commander on the battlefield, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The battle herald is a full-BAB, d10 warlord: it keeps raising inspire courage, adds a second layer of buffs called inspiring commands, '
        'and borrows the cavalier\'s banner, tactician and demanding challenge. It needs both a cavalier\'s challenge and a bard\'s inspire courage, '
        'so it is always a multiclass, but one bard level is enough.')

GLANCE = [
    ('Role', 'Front-line leader: fights well and buffs the whole party every round with inspire courage and a command.'),
    ('Best way in', 'Cavalier 4 / bard 1 (enter at 6th): BAB +4 at 5th, challenge, tactician and inspire courage. Samurai 4 / bard 1 works the same way.'),
    ('Strengths', 'Full BAB and d10; bard and herald levels stack for inspire courage; competence bonuses to the whole party on saves, AC against maneuvers, CMD or attacks; inspire greatness from 4th.'),
    ('Weaknesses', 'Many skill ranks (17 by 5th); no proficiencies; the mount and cavalier order stall; commands share the competence type with inspire courage.'),
]
BOTTOM = ('One of the strongest prestige classes for a martial support character. Enter at 6th as a cavalier 4 / bard 1, and pick commands '
          'that add new kinds of bonus instead of more attack bonus. [[Inspiring Command]] and [[Inspire Greatness]] carry the class.')

HOW = {
    'Base Attack Bonus': '+4: cavalier 4 / bard 1 or bard 4 / cavalier 1, both at 5th level.',
    'Skills': 'Diplomacy 5, Intimidate 5, Perform (oratory) 5 and Profession (soldier) 2 ranks: 17 ranks by 5th. A human cavalier with Int 13 has enough; '
              'Perform is a class skill once you take the bard level.',
    'Special': 'Challenge (cavalier or samurai 1st) and inspire courage (bard 1st). Check that your bard or cavalier archetype keeps both.',
}
ENTRY = dict(bab=4, ranks={'Diplomacy': 5, 'Intimidate': 5, 'Perform (oratory)': 5, 'Profession (soldier)': 2},
             features=[('Challenge', {'Cavalier': 1, 'Samurai': 1}), ('Inspire courage', {'Bard': 1})])

ROUTES = [
    dict(name='Cavalier 4 / Bard 1', how='BAB +4 at 5th; tactician and a cavalier order, and one bard level for inspire courage. The standard route.',
         sequence=[['Cavalier', 4], ['Bard', 1]]),
    dict(name='Bard 4 / Cavalier 1', how='BAB +4 at 5th; 2nd-level bard spells and more performance rounds, but a weaker fighter.',
         sequence=[['Bard', 4], ['Cavalier', 1]]),
    dict(name='Samurai 4 / Bard 1', how='As the cavalier route, with resolve in place of tactician.', sequence=[['Samurai', 4], ['Bard', 1]]),
]

FEATURES_INTRO = 'No new weapon or armor proficiencies, and no spellcasting advance.'
FEATURES = '''
5 | Inspiring Command | Inspire courage (bard and herald levels stack), plus one command at 1st and every odd level: a competence bonus of +1 to +4 for you and allies within 60 feet. Best: stand firm (CMD and Fortitude), keep your heads (Will and concentration), inspired tactics (crit confirmation and maneuvers), inspire hardiness (DR/—), rally and shake it off. Move action, swift at 5th, immediate at 10th; 4 + Cha rounds a day, +2 a level. | db=Inspiring Command (Ex)
5 | Inspire Greatness | At 4th, the 9th-level bard performance through inspiring command: one ally at 4th, two at 7th, three at 10th. | db=Inspire Greatness (Ex)
4 | Complex Commands | At 10th, several commands at once, and a bardic performance as well. | db=Complex Commands (Ex)
4 | Banner | At 5th, the cavalier\'s banner; cavalier levels stack. | db=Banner (Ex)
3 | Demanding Challenge | At 7th, the cavalier\'s 12th-level ability: your challenged foe takes -2 AC against everyone else while you threaten it. | db=Demanding Challenge (Ex)
3 | Inspire Last Stand | At 9th, Diehard for you and allies within 30 feet, and inspire courage at negative hit points. | db=Inspire Last Stand (Ex)
3 | Persistent Commands | At 8th, commands last Cha rounds after you are dazed, stunned or killed. | db=Persistent Commands (Ex)
3 | Voice of Authority | +2 Diplomacy and Intimidate; levels stack with cavalier for tactician. | db=Voice of Authority (Ex)
3 | Teamwork Feat | At 6th, a bonus teamwork feat you can share with tactician. | db=Teamwork Feat
2 | Improved Leadership | Adds your command bonus to your Leadership score, if you have the feat. | db=Improved Leadership (Ex)
1 | Easy March | At 2nd, allies hustle or force march without ill effects for a few hours a day. | db=Easy March (Ex)
'''

FEEDERS = '''
4 | Cavalier | Challenge, tactician and full BAB; banner and tactician stack with herald levels.
3 | Samurai | Challenge and full BAB; resolve in place of tactician.
3 | Bard | One level for inspire courage, which stacks; more bard levels slow entry and the fighting.
'''

PATH_ROUTE = 'Cavalier 4 / Bard 1'
PATH = dict(
    name='Warlord captain', rating=4, tags=['melee', 'support'],
    pitch='A human cavalier 4 / bard 1 who enters at 6th, leads with commands and inspire courage, and finishes as a cavalier.',
    online='Online at 5th (inspire courage); enters at 6th; inspire greatness at 9th; swift-action commands at 10th; complex commands at 15th.',
    round='Swift action: issue or keep a command (from 10th); keep inspire courage going; challenge the biggest foe and full attack it.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 15, Dex 13, Con 14, Int 13, Wis 10, Cha 17 (15 + 2).'),
           ('Classes', 'Cavalier 4, bard 1, battle herald 10, cavalier 5.'),
           ('Gear', 'Longsword and heavy shield; banner from 5th herald level; full plate.')],
    sequence=[['Cavalier', 4], ['Bard', 1], ['Battle Herald', 10], ['Cavalier', 5]],
    multiclass='Cavalier to 4, one bard level, all ten herald levels, then cavalier.',
    levels=[
        (1, 'Cavalier 1: Weapon Focus (longsword), Iron Will (human), Precise Strike (bonus). Challenge, tactician.'),
        (3, 'Cavalier 3: Dodge.'),
        (5, 'Bard 1: Lingering Performance. Inspire courage; 17 skill ranks in place.'),
        (6, 'Battle herald 1: inspiring command (keep your heads).'),
        (7, 'Battle herald 2: Leadership.'),
        (9, 'Battle herald 4: Outflank. Inspire greatness.'),
        (11, 'Battle herald 6: Extra Performance, Paired Opportunists (bonus).'),
        (13, 'Battle herald 8: Toughness.'),
        (15, 'Battle herald 10: Great Fortitude. Complex commands.'),
        (16, 'Cavalier 5: banner (cavalier and herald levels stack).'),
        (17, 'Cavalier 6: Vital Strike, Improved Critical (longsword) (bonus).'),
        (19, 'Cavalier 8: Improved Vital Strike.'),
    ],
    items=[('Headband of alluring charisma', 'More Cha: more command rounds (4 + Cha a day).'),
           ('A magic banner', 'From 5th herald level your banner matters, so it is worth enchanting.'),
           ('Cloak of resistance', 'Commands help everyone else\'s saves; mind yours.')],
    weak=['Your mount and cavalier order abilities stall for ten levels.',
          'Commands and inspire courage are both competence bonuses: avoid commands that only add more attack.',
          'Leadership is often banned; improved leadership is then dead.'],
    eitr='Nothing in the herald\'s entry changes. Weapon Focus and Improved Critical cover the whole blades group; Dodge now includes Mobility.',
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the battle herald: its entry has no feats, and no class feature names a removed or changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('lead', 'Leadership',
     'Improved leadership and the sample\'s 7th-level feat need the Leadership feat, which many tables ban or limit. Ask first; if it is out, '
     'take Shake It Off or another teamwork feat.'),
    ('arch', 'Archetypes and the entry features',
     'Many bard and cavalier archetypes replace inspire courage or challenge. Agree that your archetype still has the feature the class names.'),
]
TRAPS = [
    ['Sound the charge stacks with inspire courage', 'Both are competence bonuses to attack and damage; only the higher applies.'],
    ['Command rounds can pay for bardic performance', 'No: bardic performance rounds can pay for commands, but not the other way.'],
    ['You can maintain a command and a bardic performance together', 'Not until complex commands at 10th, which allows several commands and one bardic performance, each begun and maintained separately. Before that, persistent commands and Lingering Performance can only keep one going after you stop.'],
    ['Herald levels raise your bard spells', 'No: they stack only for inspire courage, tactician and banner.'],
]
