"""Knight of Hidden Watch: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Knight of Hidden Watch', 'prestige_knight_of_ozem', '1.0', 'shield'
TAGLINE = 'a short guide to the Knight of Hidden Watch prestige class, Hidden Valor Goddess\'s sword-and-shield undead hunter, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Knight of Hidden Watch is a full-BAB, d10 sword-and-shield knight with good Fortitude and 4 + Int skills, built to fight undead. It '
        'gives three teamwork feats and three shield feats (counting its levels as fighter levels for the shield feats), favored enemy '
        '(undead), Disruptive and Spellbreaker against undead casters, +4 on saves against undead effects, a dispel on hit, and a 1/day '
        'holy transformation of sword, shield, armor and cloak at 10th. Entry needs heavy armor, shield and longsword proficiency, a '
        'worshipper of Hidden Valor Goddess, and 5 ranks of Knowledge (religion).')

GLANCE = [
    ('Role', 'Shield-bearing front-liner of Hidden Valor Goddess who shuts down undead and their casters.'),
    ('Best way in', 'Paladin 5 (enter at 6th): every proficiency, and Knowledge (religion) is a class skill.'),
    ('Strengths', 'Full BAB, d10; six bonus feats; shield feats with class levels as fighter levels; favored enemy (undead); Disruptive and Spellbreaker against undead casters; raiment of righteousness at 10th.'),
    ('Weaknesses', 'Most features only work against undead; teamwork feats need allies who share them; paladin or fighter features stall ten levels; tied to one god.'),
]
BOTTOM = ('A good pick for a sword-and-shield paladin or fighter in an undead-heavy campaign: enter at 6th, collect [[Aegis Feat]] shield feats '
          'and [[Teamwork Feat]] picks, and end with [[Raiment of Righteousness]]. Against living foes, a straight class gives up less.')

HOW = {
    'Armor Proficiency': 'Heavy armor and shields (not tower shields): fighter, paladin, cavalier or warpriest from 1st.',
    'Deity': 'Worship Hidden Valor Goddess.',
    'Skills': 'Knowledge (religion) 5 ranks: 5th level at the earliest.',
    'Weapon Proficiency': 'Longsword: any class with martial weapons.',
}
ENTRY = dict(ranks={'Knowledge (religion)': 5}, other=['worships Hidden Valor Goddess', 'heavy armor and shield proficiency', 'longsword proficiency'])

ROUTES = [
    dict(name='Paladin 5', how='Every proficiency; Knowledge (religion) is a class skill; smite and lay on hands stall.', sequence=[['Paladin', 5]]),
    dict(name='Fighter 5', how='Every proficiency and bonus feats early; Knowledge (religion) is cross-class.', sequence=[['Fighter', 5]]),
    dict(name='Warpriest 5', how='Every proficiency; Knowledge (religion) is a class skill; blessings, fervor and spells stall.', sequence=[['Warpriest', 5]]),
    dict(name='Cavalier 5', how='Every proficiency; order and mount stall; Knowledge (religion) is cross-class.', sequence=[['Cavalier', 5]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. d10, full BAB, good Fortitude, 4 + Int skills.')
FEATURES = '''
4 | Aegis Feat | At 3rd, 6th and 9th, a bonus shield feat (Shield Focus, Shield Specialization, Greater Shield Focus, Saving Shield, Missile Shield, Shield Slam and others); you must meet prerequisites, but class levels count as fighter levels for them. | db=Aegis Feat (Ex)
4 | Thwart Foul Magic | At 4th, Disruptive and Spellbreaker against undead casters you threaten; against any caster, +2 to the concentration DC for necromancy, death or evil spells. | db=Thwart Foul Magic (Ex)
3 | Favored Enemy | At 3rd, favored enemy (undead) +2, or +2 more if you already have it. | db=Favored Enemy (Ex)
3 | Raiment of Righteousness | At 10th, once a day for 1 minute: adamantine armor, a blinding shield, a +5 cloak of resistance and a holy sword. | db=Raiment of Righteousness (Su)
3 | Purge Malevolence | At 7th, once a round, a melee hit can dispel necromancy, death or evil effects on the target at your character level. | db=Purge Malevolence (Su)
3 | Teamwork Feat | At 2nd, 5th and 8th, a bonus teamwork feat (prerequisites apply), and you may swap one old teamwork feat. | db=Teamwork Feat (Ex)
3 | Blessed Conviction | At 6th, +4 morale bonus on saves against undead spells and effects. | db=Blessed Conviction (Su)
2 | Sentinel Against Undeath | +1/3 class level (minimum +1) on Perception and Sense Motive against undead, and as a dodge bonus to AC and CMD against their attacks. | db=Sentinel Against Undeath (Ex)
1 | Foil Deathcaster | At 9th, once a day, an undead caster you threaten rerolls a defensive concentration check and takes the lower. | db=Foil Deathcaster (Ex)
'''

FEEDERS = '''
4 | Paladin | Every proficiency, Knowledge (religion) and smite fit the theme; lay on hands and mercies stall.
4 | Fighter | Every proficiency; shield feats fit; bonus feats and weapon training stall.
3 | Warpriest | Every proficiency and a class skill; spells and blessings stall ten levels.
2 | Cavalier | Teamwork feats suit a tactician, but order and mount stall.
'''

PATH_ROUTE = 'Paladin 5'
PATH = dict(
    name='Shield of Hidden Watch Kingdom', rating=3, tags=['melee', 'defense'],
    pitch='A human paladin 5 with longsword and heavy shield who enters at 6th, takes all ten knight levels for shield feats and anti-undead tools, and finishes as a paladin.',
    online='Online at 6th; Outflank at 7th; Shield Focus at 8th; thwart foul magic at 9th; Shield Specialization at 11th; purge malevolence at 12th; raiment at 15th.',
    round='Hold the line beside an ally who shares your teamwork feats; Vital Strike when you move, full attack when you stand; purge malevolence on buffed undead.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 14.'),
           ('Classes', 'Paladin 5, Knight of Hidden Watch 10, paladin 5.'),
           ('Faith', 'Hidden Valor Goddess; lawful good as a paladin.')],
    sequence=[['Paladin', 5], ['Knight of Hidden Watch', 10], ['Paladin', 5]],
    multiclass='Paladin to 5, all ten knight levels, then paladin.',
    levels=[
        (1, 'Paladin 1: Power Attack, Weapon Focus (longsword) (human).'),
        (3, 'Paladin 3: Toughness.'),
        (5, 'Paladin 5: Improved Initiative. 5 ranks in Knowledge (religion).'),
        (6, 'Knight 1: sentinel against undeath.'),
        (7, 'Knight 2: Vital Strike; Outflank (bonus) from teamwork feat.'),
        (8, 'Knight 3: Shield Focus (bonus) from aegis feat; favored enemy (undead).'),
        (9, 'Knight 4: Improved Critical (longsword). Thwart foul magic.'),
        (10, 'Knight 5: Shield Wall (bonus) from teamwork feat.'),
        (11, 'Knight 6: Improved Vital Strike; Shield Specialization (heavy shield) (bonus) from aegis feat; blessed conviction.'),
        (12, 'Knight 7: purge malevolence.'),
        (13, 'Knight 8: Critical Focus; Coordinated Defense (bonus) from teamwork feat.'),
        (14, 'Knight 9: Greater Shield Focus (bonus) from aegis feat; foil deathcaster.'),
        (15, 'Knight 10: Staggering Critical. Raiment of righteousness.'),
        (17, 'Paladin 7: Lightning Reflexes.'),
        (19, 'Paladin 9: Greater Vital Strike.'),
    ],
    items=[('Belt of giant strength', 'Attack and damage.'),
           ('+1 heavy steel shield', 'Shield feats and the blinding raiment.'),
           ('Full plate', 'Adamantine under the raiment.')],
    weak=['Teamwork feats do nothing unless an ally shares them.',
          'Smite, lay on hands and mercies stay ten levels behind.',
          'Most features only work against undead.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), Shield Focus also gives +4 AC against ranged weapons, and Weapon Focus and Improved Critical cover all heavy blades; take Iron Will at 1st instead of Power Attack.',
    ask=[1, 2],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry. Shield Focus, an aegis feat, also gives +4 AC against ranged weapons under EitR. '
              'In the sample build, Power Attack, Weapon Focus and Improved Critical change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features other than the shield feats']

ASK = [
    ('faith', 'Hidden Valor Goddess',
     'Entry needs you to worship Hidden Valor Goddess. Agree with your GM how the faith shows in play, and what happens if it lapses, since the reference text gives no ex-member rule.'),
    ('team', 'Teamwork feats without a partner',
     'Teamwork feats only work with allies who have them, and the class gives no way to share them. Agree with your GM whether a party member, cohort or hireling will take them.'),
]
TRAPS = [
    ['Aegis feats ignore prerequisites', 'You must meet them; only your class levels count as fighter levels.'],
    ['Thwart foul magic works on every caster', 'Disruptive and Spellbreaker apply only against undead casters; others only face +2 DC on necromancy, death or evil spells.'],
    ['Purge malevolence costs an action', 'It rides on a melee attack, once a round; a miss wastes it.'],
    ['Raiment of righteousness lasts all day', '1 minute, once a day, and only while you wield or wear the items.'],
]
