"""Sleepless Detective: content. Rules from builder-ref text (Paths of Prestige pg. 52)."""

NAME, PACKAGE, VERSION, MOTIF = 'Sleepless Detective', 'prestige_sleepless_detective', '1.0', 'book'
TAGLINE = 'a short guide to the Sleepless Detective prestige class, the magical sleuth who never stops investigating, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Sleepless Detective is a d8, 3/4 BAB investigator with good Reflex and Will and 4 + Int skills. It adds Intelligence to '
        'Perception, Sense Motive and gathering information, detect magic at will that reads old auras, slow sneak attack (+1d6 at 1st, '
        'rising to +4d6), tracking with Perception, residual tracking and blood biography three times a day, automatic checks for traps and '
        'hidden doors, discern lies and true seeing for rounds a day, a riposte against one foe at 8th, and at 10th a vision of the last '
        '24 hours of a place or item. Entry needs Alertness and 5 ranks in Craft (alchemy), Perception and Sense Motive, plus 2 in Knowledge (local).')

GLANCE = [
    ('Role', 'Investigator or rogue who solves mysteries with magic senses.'),
    ('Best way in', 'Investigator 5 (enter at 6th): all four skills are class skills.'),
    ('Strengths', 'Int to Perception and Sense Motive; detect magic at will; discern lies and true seeing; residual tracking and blood biography; reconstruction at 10th; sneak attack to +4d6.'),
    ('Weaknesses', 'Combat power is low: 3/4 BAB and slow sneak attack; your old class\'s talents, extracts or spells stall; most features matter only in investigations.'),
]
BOTTOM = ('A fair pick for an investigation-heavy campaign: an investigator enters at 6th and becomes the best sleuth in the party, with '
          '[[Pierce Deception]] and [[Reconstruction]] on top. In a combat-heavy game, stay an investigator.')

HOW = {
    'Feats': 'Alertness: one feat.',
    'Skills': 'Craft (alchemy) 5 ranks, Knowledge (local) 2 ranks, Perception 5 ranks and Sense Motive 5 ranks: 5th level at the earliest.',
}
ENTRY = dict(ranks={'Craft (alchemy)': 5, 'Knowledge (local)': 2, 'Perception': 5, 'Sense Motive': 5}, feats=['Alertness'])

ROUTES = [
    dict(name='Investigator 5', how='All four skills are class skills; inspiration and extracts stall.', sequence=[['Investigator', 5]]),
    dict(name='Rogue 5', how='All four skills are class skills; sneak attack stacks; talents stall.', sequence=[['Rogue', 5]]),
    dict(name='Alchemist 5', how='Craft and Perception are class skills, Knowledge (local) and Sense Motive cross-class; bombs and extracts stall.', sequence=[['Alchemist', 5]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. d8, 3/4 BAB, good Reflex and Will, 4 + Int skills.')
FEATURES = '''
4 | Canny Sleuth | Add Int to Perception, Sense Motive and Diplomacy to gather information, on top of the usual modifier. | db=Canny Sleuth (Ex)
4 | Pierce Deception | At 9th, true seeing for rounds a day equal to class level, as a free action. | db=Pierce Deception (Sp)
4 | Reconstruction | At 10th, once a day, after 10 minutes, see the last 24 hours around a place or item as if scrying, with arcane sight. | db=Reconstruction (Su)
3 | Discern Lies | At 7th, discern lies for rounds a day equal to class level, as an immediate action. | db=Discern Lies (Sp)
3 | Forensic Thaumaturgy | Detect magic at will; old auras last longer for you, and you can tell how old an aura is. | db=Forensic Thaumaturgy (Su)
3 | Sneak Attack | +1d6 at 1st, +2d6 at 4th, +3d6 at 7th, +4d6 at 10th; stacks with other sneak attack. | db=Sneak Attack (Ex)
3 | Eye for Detail | At 4th, an automatic Perception check for traps, hidden doors and clues within 10 ft. | db=Eye for Detail (Ex)
3 | Predictive Riposte | At 8th, a standard action gives +4 insight AC against one foe within 30 ft.; when it misses you in melee, an immediate-action attack with sneak attack. | db=Predictive Riposte (Ex)
2 | Hematomancy | At 5th, blood biography three times a day, from any body fluid or part. | db=Hematomancy (Sp)
2 | Deductive Examination | At 3rd, residual tracking three times a day. | db=Deductive Examination (Sp)
2 | Follow Clues | At 2nd, track with Perception; with it already, track at full speed without penalty. | db=Follow Clues (Ex)
2 | Thoughtful Reexamining | At 6th, the thoughtful reexamining advanced rogue talent; one more use a day if you already have it. | db=Thoughtful Reexamining (Ex)
'''

FEEDERS = '''
4 | Investigator | All skills fit, Int powers canny sleuth; inspiration and extracts stall.
3 | Rogue | Sneak attack stacks and all four skills fit; talents stall.
2 | Alchemist | Craft (alchemy) fits; bombs, extracts and discoveries stall.
'''

PATH_ROUTE = 'Investigator 5'
PATH = dict(
    name='The sleuth', rating=3, tags=['skills', 'utility'],
    pitch='A human investigator 5 with a rapier who enters at 6th, takes all ten detective levels, and finishes as an investigator.',
    online='Online at 6th (canny sleuth, detect magic at will); residual tracking at 8th; blood biography at 10th; discern lies at 12th; riposte at 13th; true seeing at 14th; reconstruction at 15th.',
    round='Out of combat, read the scene with canny sleuth, detect magic and reconstruction; in combat, predictive riposte on the strongest foe and flank for sneak attack.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 16, Con 14, Int 18 (16 + 2), Wis 12, Cha 8.'),
           ('Classes', 'Investigator 5, Sleepless Detective 10, investigator 5.'),
           ('Alignment', 'Any.')],
    sequence=[['Investigator', 5], ['Sleepless Detective', 10], ['Investigator', 5]],
    multiclass='Investigator to 5, all ten detective levels, then investigator.',
    levels=[
        (1, 'Investigator 1: Alertness, Weapon Finesse (human).'),
        (3, 'Investigator 3: Weapon Focus (rapier).'),
        (5, 'Investigator 5: Dodge. 5 ranks each in Craft (alchemy), Perception and Sense Motive, 2 in Knowledge (local).'),
        (6, 'Detective 1: canny sleuth, forensic thaumaturgy, sneak attack +1d6.'),
        (7, 'Detective 2: Improved Initiative. Follow clues.'),
        (8, 'Detective 3: deductive examination.'),
        (9, 'Detective 4: Mobility. Eye for detail, sneak attack +2d6.'),
        (10, 'Detective 5: hematomancy.'),
        (11, 'Detective 6: Toughness. Thoughtful reexamining.'),
        (12, 'Detective 7: discern lies, sneak attack +3d6.'),
        (13, 'Detective 8: Improved Critical (rapier). Predictive riposte.'),
        (14, 'Detective 9: pierce deception.'),
        (15, 'Detective 10: Critical Focus. Reconstruction, sneak attack +4d6.'),
        (17, 'Investigator 7: Lightning Reflexes.'),
        (19, 'Investigator 9: Great Fortitude.'),
    ],
    items=[('Headband of vast intelligence', 'Canny sleuth, skills and investigator features.'),
           ('+1 rapier', 'Sneak attack and riposte.'),
           ('Eyes of the eagle', 'Perception.')],
    weak=['Low combat power: 3/4 BAB and slow sneak attack.',
          'Investigator inspiration and extracts stall for ten levels.',
          'Most features only matter in investigations.'],
    eitr='Under EitR, Weapon Finesse is removed (Dex to hit with light and agile weapons is free), so the 1st-level pick goes elsewhere; Dodge includes Mobility, so the 9th-level pick is free; Weapon Focus and Improved Critical cover the light blades group.',
    ask=[1],
)

EITR_INTRO = ('The one entry feat, Alertness, is unchanged by EitR, so entry is the same. In the sample build, the finesse and mobility feats change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('reconstruct', 'Reconstruction and old auras',
     'Reconstruction and forensic thaumaturgy reveal a lot about past events. Agree with your GM how much detail a 24-hour vision gives, and how mysteries in your campaign handle it.'),
]
TRAPS = [
    ['Sneak attack keeps pace with a rogue', 'Only +4d6 over ten levels, against +5d6 for ten rogue levels.'],
    ['Canny sleuth replaces Wisdom', 'It adds Int on top of the usual modifier.'],
    ['Predictive riposte works on several foes', 'One designated foe at a time, and it uses your attack of opportunity.'],
    ['Reconstruction can be used every scene', 'Once a day, after 10 minutes of study.'],
]
