"""Noble Scion: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Noble Scion', 'prestige_noble_scion', '1.1', 'crown'
PREVIOUS = '1.0 (third rules pass: Knowledge (nobility) is not a cavalier or rogue class skill)'
TAGLINE = 'a short guide to the Noble Scion prestige class, the wealthy aristocrat with followers and favors, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 2

LEAD = ('The Noble Scion is a d8, 3/4 BAB aristocrat with good Will and 6 + Int skills, proficient with martial weapons and most armor. '
        'It pays a stipend every level, grants Leadership with a stronger cohort, adds half its level to Diplomacy and two Knowledges, '
        'spends weekly influence on services, gives three regional bonus feats that ignore prerequisites, and two rounds of '
        '"dilettante studies" (a little spellcasting, performance, sneak attack or attack bonus). Entry needs Noble Scion or Skill '
        'Focus, four skills, and noble standing.')

GLANCE = [
    ('Role', 'Social leader with money, a cohort and favors.'),
    ('Best way in', 'Bard 5 (enter at 6th): every skill is a class skill, and dilettante studies can return two caster levels and four performance levels.'),
    ('Strengths', 'About 41,000 gp of stipends over ten levels; Leadership with a cohort one level lower (same level at 10th); +5 on Diplomacy and two Knowledges; peerless patrician rerolls and a daily natural 20.'),
    ('Weaknesses', 'Little combat power; a caster loses most caster levels (only two return); much of its value depends on the GM\'s campaign; noble standing is required.'),
]
BOTTOM = ('A niche pick for a court-intrigue campaign where wealth, a cohort and favors matter: enter at 6th, and take '
          '[[Greater Leadership]] and [[Peerless Patrician]]. In a dungeon-crawling game, almost any other class gives more.')

HOW = {
    'Feats': 'Noble Scion (Hidden Middle Sea World Guide) or Skill Focus in one of this class\'s class skills: one feat.',
    'Skills': 'Bluff 2, Diplomacy 2, Knowledge (nobility) 5 and Sense Motive 2 ranks: 5th level at the earliest.',
    'Special': 'Noble rights, aristocratic standing, or birth, marriage or adoption into a noble family: a story choice.',
}
ENTRY = dict(ranks={'Bluff': 2, 'Diplomacy': 2, 'Knowledge (nobility)': 5, 'Sense Motive': 2}, feats=['Skill Focus'],
             other=['noble standing'])

ROUTES = [
    dict(name='Bard 5', how='Every skill fits; dilettante studies can return two caster levels and four performance levels.', sequence=[['Bard', 5]]),
    dict(name='Rogue 5', how='Bluff, Diplomacy and Sense Motive fit, Knowledge (nobility) is cross-class; dilettante scoundrel adds sneak attack dice.', sequence=[['Rogue', 5]]),
    dict(name='Cavalier 5', how='Bluff, Diplomacy and Sense Motive fit, Knowledge (nobility) is cross-class; dilettante warrior adds +1 attack and damage.', sequence=[['Cavalier', 5]]),
    dict(name='Fighter 5', how='Bonus feats; most social skills are cross-class.', sequence=[['Fighter', 5]]),
]

FEATURES_INTRO = ('Proficient with simple and martial weapons, all armor and shields except tower shields. No spellcasting except through dilettante '
                  'studies. d8, 3/4 BAB, good Will, 6 + Int skills.')
FEATURES = '''
4 | Greater Leadership | At 2nd, Leadership as a bonus feat; a cohort up to one level lower, and of your level at 10th. | db=Greater Leadership (Ex)
3 | Affluent | Each level, a stipend of 750 gp times your class level (41,250 gp over ten levels). | db=Affluent (Ex)
3 | Peerless Patrician | At 10th, roll twice and take the better on Bluff, Diplomacy, Intimidate, Knowledge (nobility) and Sense Motive once a round; once a day, treat one as a natural 20. | db=Peerless Patrician (Ex)
3 | Dilettante Studies | At 5th and 9th, two studies: +2 bard level for performance, +1 spellcasting level, +1d6 sneak attack, or +1 attack and damage. | db=Dilettante Studies
3 | Regional Expertise | At 4th, 6th and 8th, a bonus feat from your home region\'s list (or the general list), ignoring prerequisites. | db=Regional Expertise (Ex)
3 | Aristocratic Erudition | At 3rd, + half class level on Diplomacy, Knowledge (local) and Knowledge (nobility). | db=Aristocratic Erudition (Ex)
2 | Prestigious Influence | At 4th, 150 gp + 10 gp per class level each week to spend on services and favors in large settlements. | db=Prestigious Influence (Ex)
1 | Servitor | At 7th, an NPC-class servant who runs errands at home. | db=Servitor (Ex)
'''

FEEDERS = '''
3 | Bard | Every skill fits and dilettante studies return some casting and performance.
3 | Rogue | The social skills fit (Knowledge (nobility) is cross-class) and dilettante scoundrel adds sneak attack.
2 | Cavalier | The social skills and martial proficiency fit; order and mount stall.
1 | Fighter | Martial skill, but the class adds little to combat.
'''

PATH_ROUTE = 'Bard 5'
PATH = dict(
    name='Hidden Old Empire courtier', rating=2, tags=['social', 'support'],
    pitch='A human bard 5 from Hidden Old Empire who enters at 6th, takes all ten levels for wealth, a cohort and social power, and finishes as a bard.',
    online='Online at 6th (stipend); Leadership at 7th; erudition at 8th; influence and first regional feat at 9th; dilettante studies at 10th; peerless patrician at 15th.',
    round='Win the fight before it starts with Diplomacy; in combat, inspire courage and let your cohort fight.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 14, Con 14, Int 13, Wis 12, Cha 18 (16 + 2).'),
           ('Classes', 'Bard 5, Noble Scion 10, bard 5.'),
           ('Region', 'Hidden Old Empire.')],
    sequence=[['Bard', 5], ['Noble Scion', 10], ['Bard', 5]],
    multiclass='Bard to 5, all ten noble scion levels, then bard.',
    levels=[
        (1, 'Bard 1: Skill Focus (Diplomacy), Improved Initiative (human).'),
        (3, 'Bard 3: Spell Focus (enchantment).'),
        (5, 'Bard 5: Extra Performance. 5 ranks in Knowledge (nobility), 2 each in Bluff, Diplomacy and Sense Motive.'),
        (6, 'Noble Scion 1: affluent.'),
        (7, 'Noble Scion 2: Toughness; Leadership (bonus) from greater leadership.'),
        (8, 'Noble Scion 3: aristocratic erudition.'),
        (9, 'Noble Scion 4: Greater Spell Focus (enchantment); Skill Focus (Bluff) (bonus) from regional expertise; prestigious influence.'),
        (10, 'Noble Scion 5: dilettante performer and dilettante scholar.'),
        (11, 'Noble Scion 6: Iron Will; Persuasive (bonus) from regional expertise.'),
        (12, 'Noble Scion 7: servitor.'),
        (13, 'Noble Scion 8: Combat Casting; Deceitful (bonus) from regional expertise.'),
        (14, 'Noble Scion 9: dilettante performer and dilettante scholar again.'),
        (15, 'Noble Scion 10: Spell Penetration. Peerless patrician; cohort of your level.'),
        (17, 'Bard 7: Lightning Reflexes.'),
        (19, 'Bard 9: Great Fortitude.'),
    ],
    items=[('Circlet of persuasion', 'Charisma-based checks.'),
           ('Headband of alluring charisma', 'Performance, spells and Leadership score.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Eight bard caster levels are lost.',
          'Little combat power of its own.',
          'Much of the value depends on the GM\'s campaign.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not change Skill Focus, so entry does not change. Nothing in the sample build depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('noble', 'Noble standing and the stipend',
     'Entry needs noble standing, and much of the class (stipend, influence, servitor) assumes a court campaign. Agree with your GM how your family, wealth and favors work.'),
    ('cohort', 'Leadership and the cohort',
     'Greater leadership gives Leadership and a strong cohort. Agree with your GM whether cohorts are allowed and who runs them.'),
]
TRAPS = [
    ['Dilettante scholar restores every caster level', 'Each pick gives one level of spellcasting; at most two in the sample.'],
    ['Regional feats can come from any list', 'All from one region\'s list, plus the general list.'],
    ['Prestigious influence buys items', 'Only services and nonmaterial goods; nothing is kept.'],
    ['The servitor fights for you', 'It runs errands at home; it does not follow you.'],
]
