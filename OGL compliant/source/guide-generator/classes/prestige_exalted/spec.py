"""Exalted: content. Rules from classes/prestige.md (builder-ref text, Hidden Middle Sea Gods)."""

NAME, PACKAGE, VERSION, MOTIF = 'Exalted', 'prestige_exalted', '1.1', 'book'
TAGLINE = 'a short guide to the Exalted prestige class, the divine caster marked by a god, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Exalted keeps full divine casting at all ten levels and adds the god\'s three obedience boons at 3rd, 6th and 9th instead '
        'of at 12, 16 and 20 Hit Dice. An extra domain at 5th, a permanent protection from evil (or another alignment) at 7th, and a daily '
        'miracle-like spell at 10th come on top. Entry costs two feats and two skills, and a cleric meets it at 5th.')

GLANCE = [
    ('Role', 'Full divine caster with the god\'s boons early and an extra domain.'),
    ('Best way in', 'Cleric 5 (enter at 6th): 3rd-level divine spells, two feats and both skills by 5th. Oracles enter at 7th.'),
    ('Strengths', 'No caster levels lost; three boons years early; an extra domain with its spells as spell-like abilities; permanent protection from an opposed alignment; a 6th-level cleric spell or 5th-level other spell once a day at 10th.'),
    ('Weaknesses', 'Channel energy and domain powers from your class stall; Skill Focus is a weak feat; boons depend on your god; the new domain\'s powers use your exalted level only.'),
]
BOTTOM = ('A strong pick for a cleric or oracle whose god has good boons. Enter at 6th as a cleric 5, take an extra domain with '
          '[[Expanded Portfolio]] at 10th, and let [[Divine Boon]] hand you all three boons by 14th. Classes with slower casting enter later.')

HOW = {
    'Alignment': 'The same as your god\'s. Agree your god\'s alignment with your GM; this guide does not list it.',
    'Deity': 'Worship a single, specific god.',
    'Feats': 'Deific Obedience (needs Knowledge (religion) 3 ranks) and Skill Focus (Knowledge (religion)): two feats.',
    'Skills': 'Diplomacy and Knowledge (religion), 5 ranks each: 5th level at the earliest.',
    'Spells': 'Cast 3rd-level divine spells: cleric, druid or shaman 5; oracle 6; inquisitor, warpriest or hunter 7.',
}
ENTRY = dict(ranks={'Diplomacy': 5, 'Knowledge (religion)': 5}, feats=['Deific Obedience', 'Skill Focus'], spell={'divine': 3},
             other=['worships one god', 'alignment the same as the god\'s'])

ROUTES = [
    dict(name='Cleric 5', how='Both skills are class skills; a human has both feats by 3rd.', sequence=[['Cleric', 5]]),
    dict(name='Oracle 6', how='Both skills are class skills; 3rd-level spells at 6th.', sequence=[['Oracle', 6]]),
    dict(name='Inquisitor 7', how='Both skills are class skills; 3rd-level spells at 7th. Judgments and bane stall.', sequence=[['Inquisitor', 7]]),
    dict(name='Warpriest 7', how='Both skills are class skills; 3rd-level spells at 7th. Blessings and sacred weapon stall.', sequence=[['Warpriest', 7]]),
]

FEATURES_INTRO = ('Proficient with your god\'s favored weapon. Spells per day: +1 level of a divine spellcasting class at every level, so no '
                  'caster levels are lost. Obedience: perform your god\'s daily obedience, or lose this class\'s abilities, including the '
                  'spellcasting it added. d8, 3/4 BAB, good Will, 2 + Int skills.')
FEATURES = '''
4 | Divine Boon | Your god\'s three Deific Obedience boons at 3rd, 6th and 9th; spell-like abilities use your character level. These are the exalted boons, which Deific Obedience gives by default. | db=Divine Boon
4 | Expanded Portfolio | At 5th, access to another of your god\'s domains, with your exalted level as your cleric level, and each of its domain spells once a day as a spell-like ability if you can cast divine spells of that level. | db=Expanded Portfolio (Su)
4 | Perform Miracle | At 10th, once a day: duplicate a cleric spell of 6th level or lower or another spell of 5th or lower (DCs as a 7th-level spell), undo effects that need miracle, or for 10,000 gp ask your god for more. | db=Perform Miracle (Su)
3 | Aspect of Divinity | At 7th, a physical sign of your faith and a permanent protection from chaos, evil, good or law (one opposed to you) at your character level. | db=Aspect of Divinity (Su)
2 | Vitality | At 2nd, +2 sacred or profane bonus on Fortitude saves and on Constitution checks to stabilize. | db=Vitality (Su)
1 | Ardent Vision | At 8th, detect chaos, evil, good or law (one opposed to you) at will. | db=Ardent Vision (Sp)
1 | Religious Speaker | At 4th, +2 on Bluff, Diplomacy and Perform (oratory) while your divine brand shows. | db=Religious Speaker (Ex)
1 | Scholar | At 1st, one Knowledge skill becomes a class skill. | db=Scholar (Ex)
1 | Divine Brand | At 1st, a mark of your god that works as a silver holy (or unholy) symbol. | db=Divine Brand (Su)
'''

FEEDERS = '''
4 | Cleric | Enters at 6th; spells keep coming and the third domain from expanded portfolio fits. Channel energy and domain powers stall.
4 | Oracle | Enters at 7th; spells known keep coming; revelations stall.
3 | Inquisitor | Enters at 8th; judgments and bane stall, so less for a front-liner.
2 | Warpriest | Enters at 8th; blessings, sacred weapon and bonus feats stall.
'''

PATH_ROUTE = 'Cleric 5'
PATH = dict(
    name='Chosen of the god', rating=4, tags=['casting', 'boons'],
    pitch='A human cleric 5 who enters at 6th, keeps every caster level, and gains the god\'s boons at 8th, 11th and 14th.',
    online='Online at 6th; first boon at 8th; third domain at 10th; second boon at 11th; protection aura at 12th; third boon at 14th; miracle at 15th.',
    round='Cast your best spell; use the third domain\'s spell-like abilities as free extra casts.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 13, Con 14, Int 12, Wis 18 (16 + 2), Cha 14.'),
           ('Classes', 'Cleric 5, Exalted 10, cleric 5.'),
           ('Faith', 'A god whose boons and domains suit you; agree it with your GM.')],
    sequence=[['Cleric', 5], ['Exalted', 10], ['Cleric', 5]],
    multiclass='Cleric to 5, all ten exalted levels, then cleric.',
    levels=[
        (1, 'Cleric 1: Skill Focus (Knowledge (religion)), Improved Initiative (human).'),
        (3, 'Cleric 3: Deific Obedience.'),
        (5, 'Cleric 5: Extend Spell. 5 ranks each in Diplomacy and Knowledge (religion).'),
        (6, 'Exalted 1: divine brand, scholar (Knowledge (local)).'),
        (7, 'Exalted 2: Quicken Spell. Vitality.'),
        (8, 'Exalted 3: divine boon 1.'),
        (9, 'Exalted 4: Spell Penetration. Religious speaker.'),
        (10, 'Exalted 5: expanded portfolio (a third domain from your god).'),
        (11, 'Exalted 6: Greater Spell Penetration. Divine boon 2.'),
        (12, 'Exalted 7: aspect of divinity.'),
        (13, 'Exalted 8: Persistent Spell. Ardent vision.'),
        (14, 'Exalted 9: divine boon 3.'),
        (15, 'Exalted 10: Heighten Spell. Perform miracle.'),
        (17, 'Cleric 7: Maximize Spell.'),
        (19, 'Cleric 9: Toughness.'),
        (20, 'Cleric 10: caster level 20; 9th-level divine spells.'),
    ],
    items=[('Headband of inspired wisdom', 'Spells and DCs.'),
           ('Metamagic rod of extend', 'Longer buffs without higher slots.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Channel energy and your first two domains\' powers stay at 5th-level strength until 16th.',
          'The third domain\'s powers use only your exalted level.',
          'Skill Focus (Knowledge (religion)) is a feat spent only for entry.'],
    eitr='',
    ask=[1],
)

EITR_INTRO = ('EitR does not change Deific Obedience or Skill Focus, so entry stays at 6th. Nothing in the sample build depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('god', 'Your god, alignment, domains and boons',
     'Entry needs exactly your god\'s alignment, and the boons, obedience and domains come from your god\'s entry. Agree them with your GM from your campaign\'s sources; this guide does not list them.'),
]
TRAPS = [
    ['Expanded portfolio domain powers use your cleric level', 'They use your exalted level only.'],
    ['The spell-like abilities work at any level', 'Each needs you to be able to cast divine spells of that level.'],
    ['Perform miracle DCs use the copied spell\'s level', 'Saves are as for a 7th-level spell.'],
    ['The boons stack with the Hit Dice boons', 'The class grants them earlier; it never grants extra uses when you reach the Hit Dice.'],
]
