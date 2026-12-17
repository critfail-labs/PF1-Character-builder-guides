"""MathFinder Chronicler: content. Rules from classes/prestige.md (builder-ref text, CRB pg. 386)."""

NAME, PACKAGE, VERSION, MOTIF = 'MathFinder Chronicler', 'prestige_pathfinder_chronicler', '1.1', 'book'
PREVIOUS = '1.0 (rules review: inspire action misreading row, skald raging song as a GM call, Ask Your GM layout)'
TAGLINE = 'a short guide to the MathFinder chronicler prestige class, the storyteller-explorer, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 2

LEAD = ('The MathFinder chronicler is a skill-heavy explorer with bardic knowledge, bardic performance (from 3rd, two levels behind), a better aid another, '
        'extra actions for allies, and summoned barbarian heroes once a week. It has no spellcasting, so a bard who enters gives up spell progress; '
        'it suits a skill character who wants a support role.')

GLANCE = [
    ('Role', 'Support and skills: aid another at +4, an extra move or standard action for an ally, bardic performance, and 8 + Int skill ranks.'),
    ('Best way in', 'Any class with the ranks at 5th (enter at 6th): bard 5, or a rogue or investigator with Perform (oratory) and Profession (scribe).'),
    ('Strengths', '8 + Int skill ranks; inspire action (an ally\'s extra action); live to tell the tale (new saves against lasting conditions); bardic knowledge stacks.'),
    ('Weaknesses', 'No spellcasting advance; bardic performance runs two levels behind; d8, 3/4 BAB; ranks in two narrow skills (Perform (oratory), Profession (scribe)).'),
]
BOTTOM = ('Mostly a flavour choice. A bard gives up too much casting to make it worth it unless your table values skills and support over spells; a rogue, '
          'investigator or vigilante loses less. [[Inspire Action]] is the reason to stay to 6th and 9th.')

HOW = {
    'Skills': 'Linguistics 3, Perform (oratory) 5 and Profession (scribe) 5 ranks: character level 5, and 13 ranks, so a high-skill class.',
    'Special': 'You must have written or copied something (not a scroll or other magic item) that someone other than a PC paid at least 50 gp for ({{label:ask}} #{story}).',
}
ENTRY = dict(ranks={'Linguistics': 3, 'Perform (oratory)': 5, 'Profession (scribe)': 5}, other=['a paid piece of writing'])

ROUTES = [
    dict(name='Bard 5', how='Perform is a class skill and bardic performance stacks with the chronicler\'s. Spells stop at 2nd level for ten levels.', sequence=[['Bard', 5]]),
    dict(name='Rogue (Unchained) 5', how='8 + Int ranks cover all three skills; sneak attack stalls.', sequence=[['Rogue (Unchained)', 5]]),
    dict(name='Investigator 5', how='6 + Int ranks and inspiration; alchemy stalls.', sequence=[['Investigator', 5]]),
]

FEATURES_INTRO = ('No weapon or armor proficiencies are listed. Also: deep pockets (1st, retrieve unspecified gear worth up to 100 gp per level; +4 Str for light '
                  'load), master scribe (1st, class level on Linguistics, Profession (scribe) and Use Magic Device with scrolls), pathfinding (2nd, +5 against '
                  'getting lost, road speed in trackless terrain). Greater epic tales (8th) is rated with epic tales.')
FEATURES = '''
4 | Inspire Action | At 6th, a bardic performance that gives one ally an immediate extra move action; at 9th, a standard action. | db=Inspire Action (Su)
3 | Bardic Performance | At 3rd, as the bard\'s, with an effective bard level 2 lower than your chronicler level; it stacks with levels in other classes with the ability. | db=Bardic Performance (Su)
3 | Live to Tell the Tale | At 2nd, once a day per two levels, a new save against an ongoing condition you failed to save against in an earlier round, even a permanent one. | db=Live to Tell the Tale (Ex)
3 | Improved Aid | At 3rd, aid another grants +4 instead of +2. | db=Improved Aid (Ex)
3 | Bardic Knowledge | As the bard\'s, stacking with other classes that have it. | db=Bardic Knowledge (Ex)
3 | Lay of the Exalted Dead | At 10th, once a week, 1d4+1 incorporeal 5th-level barbarian heroes (as an iron horn of Valhalla) whose sight can shake foes. | db=Lay of the Exalted Dead (Su)
2 | Call Down the Legends | At 7th, once a week, 2d4 4th-level barbarians as a bronze horn of Valhalla. | db=Call Down the Legends (Su)
2 | Whispering Campaign | At 5th, a bardic performance: doom on one creature, or enthrall that shifts listeners\' attitude toward a target. | db=Whispering Campaign (Ex)
2 | Epic Tales | At 4th, write a bardic performance that one reader gains later (costs twice the rounds); greater epic tales at 8th lets the reader perform it aloud. | db=Epic Tales (Su)
'''

FEEDERS = '''
3 | Rogue (Unchained) | Skill ranks for the three skills and little lost while you are a chronicler.
3 | Investigator | Skills and inspiration; extracts and alchemy stall.
2 | Bard | Bardic performance and knowledge stack, but you lose ten levels of spellcasting.
2 | Vigilante | Skills and social talents; the vigilante\'s own progression stalls.
1 | Skald | Raging song may or may not stack with bardic performance (GM call), and spells stall.
'''

PATH_ROUTE = 'Rogue (Unchained) 5'
PATH = dict(
    name='Explorer chronicler', rating=2, tags=['skills', 'support'],
    pitch='A human Unchained rogue 5 who enters at 6th and becomes the party\'s scout, scholar and action-granting support.',
    online='Enters at 6th; bardic performance at 8th; inspire action at 11th (move) and 14th (standard); exalted dead at 15th.',
    round='Flank and aid another (+4) early; from 11th, spend performance rounds on inspire action to give your best ally an extra action.',
    build=[('Race', 'Human: a bonus feat and +2 Cha.'),
           ('Scores', 'Str 10, Dex 16, Con 14, Int 14, Wis 12, Cha 15 (13 + 2).'),
           ('Classes', 'Rogue (Unchained) 5, MathFinder chronicler 10, rogue (Unchained) 5. Sneak attack +5d6 at 20th.'),
           ('Skills', 'Linguistics 3, Perform (oratory) 5 and Profession (scribe) 5 by 5th.')],
    sequence=[['Rogue (Unchained)', 5], ['MathFinder Chronicler', 10], ['Rogue (Unchained)', 5]],
    multiclass='Unchained rogue to 5, all ten chronicler levels, then rogue.',
    levels=[
        (1, 'Rogue 1: Improved Initiative, Skill Focus (Perform (oratory)) (human).'),
        (3, 'Rogue 3: Weapon Focus (rapier).'),
        (5, 'Rogue 5: Dodge.'),
        (7, 'Chronicler 2: Iron Will. Live to tell the tale.'),
        (8, 'Chronicler 3: bardic performance, improved aid.'),
        (9, 'Chronicler 4: Extra Performance.'),
        (11, 'Chronicler 6: Lingering Performance. Inspire action (move).'),
        (13, 'Chronicler 8: Toughness.'),
        (14, 'Chronicler 9: inspire action (standard).'),
        (15, 'Chronicler 10: Great Fortitude. Lay of the exalted dead.'),
        (17, 'Rogue 7: Improved Critical (rapier).'),
        (19, 'Rogue 9: Lightning Reflexes.'),
    ],
    items=[('Headband of alluring charisma', 'Bardic performance and the exalted dead\'s shaken DC.'),
           ('Circlet of persuasion', 'Social skills.'),
           ('Efficient quiver or handy haversack', 'Deep pockets covers small gear; carry the rest.')],
    weak=['No spells and no sneak attack progress for ten levels.',
          'Bardic performance starts at 3rd at an effective bard level of 1: few rounds a day.',
          'The two required skills (oratory, scribe) do little else.'],
)

EITR_INTRO = 'The MathFinder chronicler has no feat requirement and no feat-based feature, so EitR changes nothing about it.'
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Every class feature', 'The sample build']

ASK = [
    ('story', 'The paid piece of writing',
     'Agree with your GM what you wrote and who paid 50 gp or more for it (not a PC). It can be part of your backstory.'),
    ('perf', 'Bardic performance level when you also have bard levels',
     'The chronicler\'s effective bard level is 2 lower than its class level, and "levels in this class stack" with other classes with the ability. Agree how '
     'the 2 are subtracted for a bard: from the chronicler levels only (bard 5 / chronicler 10 = bard 13) is the usual reading.'),
]
TRAPS = [
    ['Bardic performance arrives at 1st', 'At 3rd, at an effective bard level of 1.'],
    ['The ally\'s extra action costs it part of its own turn', 'Starting the performance costs your action (standard; move at effective bard level 7, swift at 13), but the ally\'s extra action is in addition to its normal actions.'],
    ['Call down the legends is daily', 'Once a week (and lay of the exalted dead too).'],
    ['The chronicler advances spells', 'It has no spellcasting advance at all.'],
]
