"""Hidden Order Knight Signifer: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Order Knight Signifer', 'prestige_hellknight_signifer', '1.1', 'book'
PREVIOUS = '1.0 (third rules pass: veracity (true seeing) can be chosen from signifer 7th, not 10th)'
TAGLINE = 'a short guide to the Hidden Order Knight Signifer prestige class, the masked spellcaster of the Hidden Order Knight orders, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden Order Knight Signifer keeps full spellcasting at all ten levels and lets a caster fight in heavy armor. For a divine caster '
        'with Warrior Priest, catechesis makes signifer levels count for domain powers, inquisitions, mysteries and channel energy, so '
        'little is lost. An arcane caster with Arcane Armor Training gets Arcane Armor Mastery and less spell failure in Hidden Order Knight '
        'plate. A mask adds Sense Motive and sight-based saves, then true seeing, DR 5/chaotic and telepathy.')

GLANCE = [
    ('Role', 'Armored full caster of a Hidden Order Knight order.'),
    ('Best way in', 'Cleric 5 (enter at 6th): 3rd-level spells, medium armor and Warrior Priest by 5th; the devil decides the real timing.'),
    ('Strengths', 'No caster levels lost; a cleric\'s domain powers and channel energy keep growing (catechesis); heavy armor proficiency; true seeing by gaze from signifer 7th; DR 5/chaotic and poison immunity at 9th.'),
    ('Weaknesses', 'Entry needs a devil slain with more Hit Dice than you; arcane casters still face spell failure; assiduous gaze lasts only half class level rounds a day; lawful only.'),
]
BOTTOM = ('A strong pick for a lawful cleric: enter at 6th with Warrior Priest, and [[Catechesis]] keeps your domains and channel energy '
          'growing while you cast in heavy armor. Arcane casters gain less. Agree early with your GM how the devil-slaying happens.')

HOW = {
    'Alignment': 'Any lawful.',
    'Armor Proficiency': 'Proficient with medium armor: cleric, oracle, inquisitor, warpriest, or magus 7.',
    'Feats': 'Arcane Armor Training (needs light armor proficiency and caster level 3rd) or Warrior Priest (needs divine spells and a domain or mystery): one feat.',
    'Skills': 'Intimidate 2, Knowledge (planes) 5 and Spellcraft 5 ranks: 5th level at the earliest.',
    'Spells': 'Cast 3rd-level spells: cleric 5; oracle 6; inquisitor or magus 7.',
    'Special': 'Slay a devil with more Hit Dice than your character level, witnessed by a Hidden Order Knight ({{label:ask}} #{devil}).',
}
ENTRY = dict(ranks={'Intimidate': 2, 'Knowledge (planes)': 5, 'Spellcraft': 5}, spell={'any': 3}, more_feats=1,
             features=[('Medium armor proficiency', {'Cleric': 1, 'Oracle': 1, 'Inquisitor': 1, 'Warpriest': 1, 'Magus': 7})],
             other=['lawful alignment', 'Arcane Armor Training or Warrior Priest',
                    'slew a devil with more Hit Dice than your level, before a Hidden Order Knight'])

ROUTES = [
    dict(name='Cleric 5', how='Knowledge (planes) and Spellcraft are class skills; take Warrior Priest for catechesis.', sequence=[['Cleric', 5]]),
    dict(name='Oracle 6', how='Warrior Priest via the mystery; catechesis keeps revelations growing.', sequence=[['Oracle', 6]]),
    dict(name='Inquisitor 7', how='Warrior Priest via the inquisitor domain; inquisitions and the domain keep growing.', sequence=[['Inquisitor', 7]]),
    dict(name='Magus 7', how='Medium armor at 7th; Arcane Armor Training leads to Arcane Armor Mastery.', sequence=[['Magus', 7]]),
]

FEATURES_INTRO = ('Proficient with heavy armor and one of your order\'s favored weapons. Spells per day: +1 level of a spellcasting class '
                  'at every level, so no caster levels are lost. Aura of law: as a cleric of your character level. Order: join one at '
                  '1st (Chain, Gate, Hidden Five-Claw Order, Nail, Pyre, Rack or Scourge). d8, 3/4 BAB, good Will, 2 + Int skills.')
FEATURES = '''
5 | Catechesis | With Warrior Priest: class levels stack with your divine class for domain powers, inquisitions and mysteries, and count as cleric levels for channel energy; you gain Alignment Channel (chaos). | db=Catechesis (Ex)
3 | Assiduous Gaze | At 4th and 7th, one gaze (swift action, half class level rounds a day, with the mask): elucidation (see active spells), morality (alignment auras), scrutiny (spellcasting), veracity (true seeing; 7th only) or vigilance (see through 5 ft. of stone or wood). | db=Assiduous Gaze
3 | Infernal Resilience | At 9th, DR 5/chaotic and immunity to poison. | db=Infernal Resilience (Ex)
3 | Arcane Armor Expertise | At 2nd, with Arcane Armor Training, Arcane Armor Mastery as a bonus feat; a free action from 5th. | db=Arcane Armor Expertise (Ex)
2 | Signifer Mask | +2 on Sense Motive and on saves against visual effects; can become an arcane bonded object. | db=Signifer Mask (Su)
2 | Signifer Armor Training | In Hidden Order Knight armor, -1 armor check penalty and -5% arcane spell failure at 3rd; -2 and -10% at 8th, and 5 ft. less speed loss. | db=Signifer Armor Training (Ex)
2 | Diabolic Harbinger | At 10th, with the mask: telepathy 100 ft., sight through magical darkness, immunity to blindness and dazzle, and +2 (+4 vs. lawful outsiders) on Cha checks with lawful creatures. | db=Diabolic Harbinger (Su)
2 | Discern Lies | At 6th, discern lies 3 + Cha times a day at your character level. | db=Discern Lies (Sp)
'''

FEEDERS = '''
4 | Cleric | Enters at 6th; catechesis keeps domains and channel growing; heavy armor for free.
4 | Oracle | Enters at 7th; catechesis keeps mysteries growing.
3 | Inquisitor | Enters at 8th; catechesis covers the domain and inquisitions; judgments and bane stall.
2 | Magus | Enters at 8th with Arcane Armor Training; arcana and spell combat stall.
'''

PATH_ROUTE = 'Cleric 5'
PATH = dict(
    name='Signifer priest', rating=4, tags=['casting', 'armor'],
    pitch='A human lawful cleric 5 with Warrior Priest who enters at 6th and loses nothing: casting, domains and channel energy all keep growing.',
    online='Online at 6th (catechesis); signifer armor training at 8th; first gaze at 9th; discern lies at 11th; veracity at 12th; DR and poison immunity at 14th.',
    round='Cast your best spell in Hidden Order Knight plate; use veracity (true seeing) as a swift action when illusions appear.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 14, Dex 12, Con 14, Int 10, Wis 18 (16 + 2), Cha 13.'),
           ('Classes', 'Cleric 5, Hidden Order Knight Signifer 10, cleric 5.'),
           ('Order', 'Any; agree it with your GM.')],
    sequence=[['Cleric', 5], ['Hidden Order Knight Signifer', 10], ['Cleric', 5]],
    multiclass='Cleric to 5, all ten signifer levels, then cleric.',
    levels=[
        (1, 'Cleric 1: Warrior Priest, Selective Channeling (human).'),
        (3, 'Cleric 3: Extra Channel.'),
        (5, 'Cleric 5: Extend Spell. Ranks: Knowledge (planes) and Spellcraft 5, Intimidate 2.'),
        (6, 'Hidden Order Knight Signifer 1: catechesis, Alignment Channel (chaos) (bonus); signifer mask, order.'),
        (7, 'Hidden Order Knight Signifer 2: Quicken Spell.'),
        (8, 'Hidden Order Knight Signifer 3: signifer armor training.'),
        (9, 'Hidden Order Knight Signifer 4: Spell Penetration. Assiduous gaze (elucidation).'),
        (11, 'Hidden Order Knight Signifer 6: Improved Channel. Discern lies.'),
        (12, 'Hidden Order Knight Signifer 7: assiduous gaze (veracity).'),
        (13, 'Hidden Order Knight Signifer 8: Persistent Spell. Signifer armor training 2.'),
        (14, 'Hidden Order Knight Signifer 9: infernal resilience.'),
        (15, 'Hidden Order Knight Signifer 10: Heighten Spell. Diabolic harbinger.'),
        (17, 'Cleric 7: Maximize Spell.'),
        (19, 'Cleric 9: Toughness.'),
        (20, 'Cleric 10: caster level 20; 9th-level divine spells.'),
    ],
    items=[('Hidden Order Knight plate', 'Signifer armor training needs it.'),
           ('Headband of inspired wisdom', 'Spells and DCs.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Entry depends on slaying a devil stronger than you.',
          'Gaze abilities last only half class level rounds a day.',
          'Low Dexterity and heavy armor: poor Reflex and initiative.'],
    eitr='',
    ask=[1],
)

EITR_INTRO = ('EitR does not change Warrior Priest or Arcane Armor Training, so entry stays at 6th. Nothing in the sample build depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('devil', 'Slaying the devil',
     'Entry needs you to slay a devil with more Hit Dice than your character level, witnessed by a Hidden Order Knight. Agree with your GM when and how this happens, since it sets your real entry level.'),
]
TRAPS = [
    ['Catechesis works for any caster', 'Only with the Warrior Priest feat, and only for divine classes\' domains, inquisitions, mysteries and channel energy.'],
    ['Arcane armor expertise works without the feat', 'You need Arcane Armor Training to gain Arcane Armor Mastery.'],
    ['Assiduous gaze works without the mask', 'You must wear the signifer mask.'],
    ['Veracity can be picked at 4th', 'Only from 7th.'],
]
