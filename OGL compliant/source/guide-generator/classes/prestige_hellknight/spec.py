"""Hidden Order Knight: content. Rules from classes/prestige.md (builder-ref text, Hidden Middle Sea World Guide)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Order Knight', 'prestige_hellknight', '1.1', 'shield'
PREVIOUS = '1.0 (fourth rules pass: EitR note says Cleave no longer needs Power Attack)'
TAGLINE = 'a short guide to the Hidden Order Knight prestige class, the armored enforcer of absolute law, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden Order Knight is a full-BAB, d10 warrior who smites chaos the way a paladin smites evil: four times a day by 10th, doubled '
        'against chaotic outsiders, aberrations and fey. It adds discern lies, rising Will bonuses against illusions and enchantments, '
        'three order disciplines, better Hidden Order Knight plate, and fire resistance 30 then immunity. Entry needs a lawful character with '
        'BAB +5, heavy armor, and a devil slain with more Hit Dice than you, before a Hidden Order Knight witness.')

GLANCE = [
    ('Role', 'Heavily armored front-liner who hunts chaotic foes.'),
    ('Best way in', 'Fighter 5 (enter at 6th): BAB +5, heavy armor and Intimidate by 5th; the devil decides the real timing.'),
    ('Strengths', 'Full BAB and d10; smite chaos up to 4/day; +6/+4/+2 on Will saves against three kinds of mind-affecting and illusion spells; Hidden Order Knight plate without the speed loss; fire resistance 30 at 9th and immunity at 10th.'),
    ('Weaknesses', 'Only 2 + Int skills; smite does nothing against non-chaotic foes; entry hinges on slaying a powerful devil; disciplines depend on your order and come from a book not in the reference files.'),
]
BOTTOM = ('A solid front-liner in a campaign full of chaotic foes (demons, fey, chaotic cultists): enter at 6th as a fighter 5, then '
          '[[Smite Chaos]] the biggest threat each fight. Agree with your GM early how and when your devil-slaying happens.')

HOW = {
    'Alignment': 'Any lawful.',
    'Armor Proficiency': 'Proficient with heavy armor: fighter, paladin, cavalier, samurai or warpriest 1, or the feat.',
    'Base Attack Bonus': '+5: a full-BAB class at 5th.',
    'Skills': 'Intimidate 5 ranks and Knowledge (planes) 2 ranks: 5th level at the earliest.',
    'Special': 'Slay a devil with more Hit Dice than your character level, witnessed by a Hidden Order Knight ({{label:ask}} #{devil}).',
}
ENTRY = dict(bab=5, ranks={'Intimidate': 5, 'Knowledge (planes)': 2},
             features=[('Heavy armor proficiency', {'Fighter': 1, 'Paladin': 1, 'Cavalier': 1, 'Samurai': 1, 'Warpriest': 1})],
             other=['lawful alignment', 'slew a devil with more Hit Dice than your level, before a Hidden Order Knight'])

ROUTES = [
    dict(name='Fighter 5', how='Intimidate is a class skill; three bonus feats by 5th. Knowledge (planes) is cross-class.', sequence=[['Fighter', 5]]),
    dict(name='Cavalier 5', how='Intimidate is a class skill; challenge and mount stall.', sequence=[['Cavalier', 5]]),
    dict(name='Paladin 5', how='Lawful good; smite evil and smite chaos both available; Intimidate is cross-class; spells stall.', sequence=[['Paladin', 5]]),
    dict(name='Samurai 5', how='Intimidate is a class skill; as the cavalier.', sequence=[['Samurai', 5]]),
]

FEATURES_INTRO = ('No new proficiencies listed. Aura of law: a lawful aura as a cleric of your character level. Detect chaos: as a '
                  'paladin\'s detect evil, for chaos. Order: join one Hidden Order Knight order at 1st; it sets your first discipline. d10, full BAB, '
                  'good Fortitude, 2 + Int skills.')
FEATURES = '''
4 | Smite Chaos | As the paladin\'s smite evil, against chaotic creatures: 1/day at 1st, 2 at 4th, 3 at 7th, 4 at 10th; twice as effective against chaotic outsiders, chaotic aberrations and fey. | db=Smite Chaos (Su)
3 | Force of Will | +2 on Will saves against one of charm, compulsion, glamer, fear, figment, pattern or phantasm at 3rd; +4/+2 at 6th; +6/+4/+2 at 9th. | db=Force of Will (Ex)
3 | Disciplines | One at 3rd (from your order), 6th (any order) and 9th (any but pentamic faith); each usable as many times a day as you have disciplines. DC 10 + level + Cha. | db=Disciplines
3 | Infernal Armor | At 9th, in Hidden Order Knight armor: darkvision through any darkness, fire resistance 30, acid and cold resistance 10, and +2 on Charisma checks with lawful nongood creatures. | db=Infernal Armor (Su)
3 | Hell’s Knight | At 10th, give a weapon axiomatic, flaming burst or unholy while within 100 feet; immune to fire in Hidden Order Knight plate. | db=Hell’s Knight (Su)
2 | Hidden Order Knight Armor | At 2nd, wear Hidden Order Knight plate with no speed loss; its armor check penalty falls and max Dex rises by 1 (2 at 5th, 3 at 8th). | db=Hidden Order Knight Armor (Ex)
2 | Discern Lies | At 2nd, discern lies 3 + Cha times a day at your character level. | db=Discern Lies (Sp)
1 | Lawbringer | At 7th, your attacks count as lawful against DR. | db=Lawbringer (Ex)
'''

FEEDERS = '''
4 | Fighter | Three bonus feats by 5th set up a weapon line; armor and weapon training stall.
3 | Paladin | Smite chaos on top of smite evil; spells, lay on hands and mercies stall.
3 | Cavalier | Intimidate as a class skill; order and challenge stall.
3 | Samurai | As the cavalier.
'''

PATH_ROUTE = 'Fighter 5'
PATH = dict(
    name='Order\'s hammer', rating=3, tags=['melee', 'smite'],
    pitch='A human lawful fighter 5 with a halberd who enters at 6th and smites chaotic foes four times a day by 15th.',
    online='Online at 6th (smite chaos); discern lies at 7th; first discipline at 8th; lawbringer at 12th; infernal armor at 14th; Hell\'s knight at 15th.',
    round='Smite the biggest chaotic foe, then Power Attack full attacks; use reach to hold the line.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 14.'),
           ('Classes', 'Fighter 5, Hidden Order Knight 10, fighter 5.'),
           ('Weapon', 'Halberd, in Hidden Order Knight plate.')],
    sequence=[['Fighter', 5], ['Hidden Order Knight', 10], ['Fighter', 5]],
    multiclass='Fighter to 5, all ten Hidden Order Knight levels, then fighter.',
    levels=[
        (1, 'Fighter 1: Power Attack, Weapon Focus (halberd) (human), Furious Focus (bonus).'),
        (2, 'Fighter 2: Combat Reflexes (bonus).'),
        (3, 'Fighter 3: Cleave.'),
        (4, 'Fighter 4: Weapon Specialization (halberd) (bonus).'),
        (5, 'Fighter 5: Iron Will. 5 ranks in Intimidate, 2 in Knowledge (planes).'),
        (6, 'Hidden Order Knight 1: order, smite chaos 1/day, detect chaos.'),
        (7, 'Hidden Order Knight 2: Vital Strike. Discern lies, Hidden Order Knight armor 1.'),
        (8, 'Hidden Order Knight 3: first discipline, force of will.'),
        (9, 'Hidden Order Knight 4: Improved Critical (halberd). Smite chaos 2/day.'),
        (11, 'Hidden Order Knight 6: Great Cleave. Second discipline.'),
        (12, 'Hidden Order Knight 7: lawbringer, smite chaos 3/day.'),
        (13, 'Hidden Order Knight 8: Improved Vital Strike.'),
        (14, 'Hidden Order Knight 9: third discipline, infernal armor.'),
        (15, 'Hidden Order Knight 10: Critical Focus. Hell\'s knight, smite chaos 4/day.'),
        (16, 'Fighter 6: Lunge (bonus).'),
        (17, 'Fighter 7: Dazzling Display.'),
        (18, 'Fighter 8: Greater Weapon Focus (halberd) (bonus).'),
        (19, 'Fighter 9: Staggering Critical.'),
        (20, 'Fighter 10: Bleeding Critical (bonus).'),
    ],
    items=[('Hidden Order Knight plate', 'The class\'s armor; most features need it.'),
           ('Belt of giant strength', 'Attack and damage.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Fighter weapon and armor training stall for ten levels.',
          'Smite chaos is wasted against lawful or neutral foes.',
          'Few skill ranks; Knowledge (planes) is cross-class.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike replaces it), so Furious Focus changes (Cleave no longer needs Power Attack); Weapon Focus and Improved Critical cover all polearms.',
    ask=[1, 2],
)

EITR_INTRO = ('Entry needs no feats, so EitR never changes when you can enter. In the sample build, Power Attack and its follow-ups and the '
              'weapon feats change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'Routes and entry levels']

ASK = [
    ('devil', 'Slaying the devil',
     'Entry needs you to slay a devil with more Hit Dice than your character level, witnessed by a Hidden Order Knight. That is a hard fight at 5th or 6th; agree with your GM when and how it happens, since it sets your real entry level.'),
    ('discipline', 'Orders and disciplines',
     'The reference text names the order rule but not the orders\' disciplines. Agree your order and its disciplines with your GM from the source book before you plan levels 8, 11 and 14.'),
]
TRAPS = [
    ['Smite chaos works on any foe', 'Only chaotic creatures; doubled against chaotic outsiders, chaotic aberrations and fey.'],
    ['Hidden Order Knight armor works in any heavy armor', 'Its bonuses, infernal armor and fire immunity need Hidden Order Knight plate.'],
    ['Disciplines each have their own uses', 'Each discipline is usable as many times a day as the number of disciplines you have.'],
    ['Force of will covers all mind-affecting spells', 'Only the subschools and descriptors you pick, one at 3rd, 6th and 9th.'],
]
