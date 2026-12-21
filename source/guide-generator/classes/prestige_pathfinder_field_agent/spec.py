"""MathFinder Field Agent: content. Rules from classes/prestige.md (builder-ref text, MathFinder Society Primer)."""

NAME, PACKAGE, VERSION, MOTIF = 'MathFinder Field Agent', 'prestige_pathfinder_field_agent', '1.0', 'compass'
TAGLINE = 'a short guide to the MathFinder Field Agent prestige class, the Society\'s all-round explorer, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 2

LEAD = ('The MathFinder Field Agent is a d8, 3/4 BAB generalist with good Reflex and Will and 6 + Int skills. It offers four picks of '
        '"MathFinder training" (a rogue talent, +1d6 sneak attack, one caster level, half level on Knowledge, a new class skill and more), '
        'three Skill Focus or teamwork bonus feats, four magical upgrades to its wayfinder, and legend lore once a day at 10th. Entry '
        'needs Skill Focus, three skills, Society membership and a wayfinder.')

GLANCE = [
    ('Role', 'Flexible skill character who patches gaps with training picks.'),
    ('Best way in', 'Rogue 5 (enter at 6th): every listed skill fits, and training adds a talent and sneak attack.'),
    ('Strengths', 'Easy entry at 6th; 6 + Int skills and good Reflex and Will; flexible training picks; free Skill Focus or teamwork feats; wayfinder shielding and spell upgrades.'),
    ('Weaknesses', 'Each training pick only once (one caster level, one sneak attack die); little combat power; base class features stall ten levels.'),
]
BOTTOM = ('A niche pick for a MathFinder Society character who wants flavor and skills: enter at 6th and choose [[MathFinder Training]] '
          'to fill gaps. For raw power, staying in the base class is usually better.')

HOW = {
    'Feats': 'Skill Focus (any): one feat.',
    'Skills': 'Knowledge (any) 5, Linguistics 1 and Perception 1 rank (the reference data cuts off the Perception rank): 5th level at the earliest.',
    'Special': 'An active member of the MathFinder Society who owns a wayfinder: a story choice and a 500 gp item.',
}
ENTRY = dict(ranks={'Knowledge (history)': 5, 'Linguistics': 1, 'Perception': 1}, feats=['Skill Focus'],
             other=['MathFinder Society member', 'owns a wayfinder'])

ROUTES = [
    dict(name='Rogue 5', how='Every skill fits; rogue talent and sneak attack training stack with the rogue\'s.', sequence=[['Rogue', 5]]),
    dict(name='Bard 5', how='Every skill fits; greater casting returns one caster level.', sequence=[['Bard', 5]]),
    dict(name='Investigator 5', how='Every skill fits; inspiration and studied combat stall.', sequence=[['Investigator', 5]]),
    dict(name='Wizard 5', how='Knowledge fits; Perception is cross-class; greater casting returns one caster level of five.', sequence=[['Wizard', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. No spellcasting except through the greater casting training (+1 level of spellcasting, once). '
                  'd8, 3/4 BAB, good Reflex and Will, 6 + Int skills.')
FEATURES = '''
3 | MathFinder Training | At 1st, 3rd, 6th and 9th, one training, each once unless noted: animal magnetism (wild empathy), deft defender, eidetic memory (+ half level on Knowledge), greater casting (+1 spellcasting level), know thy enemy, a rogue talent, skill specialization, sneak attack +1d6 (from 3rd) or trapfinding. | db=MathFinder Training
2 | Bonus Feat | At 2nd, 5th and 8th, Skill Focus or a teamwork feat; prerequisites apply. | db=Bonus Feat
2 | Wayfinder Upgrade | At 1st, 4th, 7th and 10th, a wayfinder upgrade: daylight, silence, +2 deflection shielding, a hidden flask, message, stabilize and more. | db=Wayfinder Upgrade
2 | Legends Uncovered | At 10th, legend lore once a day when researching something ancient. | db=Legends Uncovered (Su)
'''

FEEDERS = '''
3 | Rogue | Training adds a rogue talent and stacks sneak attack; skills fit.
2 | Bard | Greater casting returns one caster level; skills fit.
2 | Investigator | Skills fit; inspiration and studied combat stall.
1 | Wizard | Only one caster level returns across ten levels.
'''

PATH_ROUTE = 'Rogue 5'
PATH = dict(
    name='Society agent', rating=2, tags=['skills', 'skirmisher'],
    pitch='A human rogue 5 who enters at 6th, takes all ten agent levels for training, teamwork feats and wayfinder tricks, and finishes as a rogue.',
    online='Online at 6th (a rogue talent, shielding wayfinder); sneak attack at 8th; Outflank at 10th; eidetic memory at 11th; legend lore at 15th.',
    round='Flank with an ally who shares your teamwork feats for sneak attack; use the wayfinder for silence or shielding.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 14, Wis 13, Cha 12.'),
           ('Classes', 'Rogue 5, MathFinder Field Agent 10, rogue 5.'),
           ('Membership', 'MathFinder Society, with a wayfinder.')],
    sequence=[['Rogue', 5], ['MathFinder Field Agent', 10], ['Rogue', 5]],
    multiclass='Rogue to 5, all ten field agent levels, then rogue.',
    levels=[
        (1, 'Rogue 1: Skill Focus (Perception), Weapon Finesse (human).'),
        (3, 'Rogue 3: Weapon Focus (rapier).'),
        (5, 'Rogue 5: Dodge. 5 ranks in Knowledge (history), 1 each in Linguistics and Perception.'),
        (6, 'Field Agent 1: MathFinder training (a rogue talent); wayfinder upgrade (shielding).'),
        (7, 'Field Agent 2: Mobility; Skill Focus (Stealth) (bonus).'),
        (8, 'Field Agent 3: MathFinder training (sneak attack +1d6).'),
        (9, 'Field Agent 4: Combat Reflexes. Wayfinder upgrade (silence).'),
        (10, 'Field Agent 5: Outflank (bonus).'),
        (11, 'Field Agent 6: Iron Will. MathFinder training (eidetic memory).'),
        (12, 'Field Agent 7: wayfinder upgrade (message).'),
        (13, 'Field Agent 8: Improved Critical (rapier); Precise Strike (bonus).'),
        (14, 'Field Agent 9: MathFinder training (skill specialization).'),
        (15, 'Field Agent 10: Toughness. Legends uncovered; wayfinder upgrade (daylight).'),
        (17, 'Rogue 7: Lightning Reflexes.'),
        (19, 'Rogue 9: Great Fortitude.'),
    ],
    items=[('Wayfinder', 'Required, and the base for every upgrade.'),
           ('+1 agile rapier', 'Dex to damage.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Rogue sneak attack and talents stall; training returns only one die and one talent.',
          'Teamwork feats need an ally who shares them.',
          'Little combat power of its own.'],
    eitr='Under EitR, Weapon Finesse is removed (the rapier uses Dex to hit anyway) and Mobility merges into Dodge, so the 1st- and 7th-level picks go to other feats.',
    ask=[1, 2],
)

EITR_INTRO = ('Skill Focus is unchanged by EitR, so entry does not change. In the sample build, Weapon Finesse, Mobility, Weapon Focus and '
              'Improved Critical change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('society', 'Society membership',
     'Entry needs active MathFinder Society membership and a wayfinder. Agree with your GM how your character joined and what the Society asks in return.'),
    ('team', 'Teamwork feats without a partner',
     'The bonus feats must be Skill Focus or teamwork feats, and teamwork feats need an ally who shares them. Agree with your GM whether a party member or cohort will take them.'),
]
TRAPS = [
    ['Training can be taken twice', 'Only know thy enemy and skill specialization are repeatable; greater casting and sneak attack are once.'],
    ['Bonus feats can be any feat', 'Only Skill Focus or teamwork feats.'],
    ['Sneak attack training is open at 1st', 'It needs 3rd level in the class.'],
    ['Any wayfinder takes upgrades', 'Only a standard wayfinder, not a variant.'],
]
