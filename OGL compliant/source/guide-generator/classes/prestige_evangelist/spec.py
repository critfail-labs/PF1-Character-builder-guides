"""Evangelist: content. Rules from classes/prestige.md (builder-ref text, Hidden Middle Sea Gods)."""

NAME, PACKAGE, VERSION, MOTIF = 'Evangelist', 'prestige_evangelist', '1.0', 'book'
TAGLINE = 'a short guide to the Evangelist prestige class, the faithful follower of any class, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Evangelist is the prestige class for any worshipper. From 2nd level, aligned class adds every evangelist level after the '
        'first to one class you already have, for all its class features; you keep the evangelist\'s d8, 3/4 BAB, good Reflex and '
        '6 + Int skills. On top come a dodge bonus, two languages, +4 on untrained skills, and your god\'s three obedience boons at 3rd, '
        '6th and 9th instead of at 12, 16 and 20 Hit Dice. The cost is one dead level and a daily obedience.')

GLANCE = [
    ('Role', 'A faithful version of the class you already have, with your god\'s boons early.'),
    ('Best way in', 'Any class at 5th (enter at 6th): Deific Obedience and 5 ranks in a skill.'),
    ('Strengths', 'Only one level of your class is lost; your god\'s boons six or more levels early; 6 + Int skills and two new class skills; +1 then +2 dodge AC; a spirit form with wings at 10th.'),
    ('Weaknesses', 'Poor Will and Fortitude, a loss for casters; the 1st level adds nothing to your class; the boons depend entirely on your god; skip the obedience and you lose aligned class too.'),
]
SPELLCASTING = ('None directly. From 2nd, aligned class counts every evangelist level after the first as a level of one earlier class '
                'for its class features, spellcasting included (Ask Your GM #2).')
BOTTOM = ('A strong pick for almost any class whose god has good boons. Enter at 6th, choose your main class with [[Aligned Class]], and '
          'gain the [[Divine Boon]] boons at 8th, 11th and 14th. A bard or rogue loses least; a wizard or cleric gives up its good Will save.')

HOW = {
    'Alignment': 'Within one step of your god\'s. Agree your god\'s alignment with your GM; this guide does not list it.',
    'Deity': 'Worship a single, specific god. The book lists suggested classes for each major faith; any class can enter.',
    'Feat': 'Deific Obedience (needs Knowledge (religion) 3 ranks and a god): 3rd level at the earliest.',
    'Special': 'One of: BAB +5, 5 ranks in any skill but Knowledge (religion), or 3rd-level spells. Each arrives at 5th at the earliest.',
}
ENTRY = dict(ranks={'Knowledge (religion)': 3, 'Perception': 5}, feats=['Deific Obedience'],
             other=['worships one god', 'alignment within one step of the god\'s',
                    '5 ranks in a skill other than Knowledge (religion) (Perception here), BAB +5, or 3rd-level spells'])

ROUTES = [
    dict(name='Bard 5', how='Knowledge (religion) and Perception are class skills; bardic performance and spells keep growing.', sequence=[['Bard', 5]]),
    dict(name='Rogue 5', how='Plenty of skill ranks; sneak attack and talents keep growing.', sequence=[['Rogue', 5]]),
    dict(name='Fighter 5', how='BAB +5 meets the special requirement; Knowledge (religion) is not a class skill.', sequence=[['Fighter', 5]]),
    dict(name='Wizard 5', how='3rd-level spells meet the special requirement; losing the good Will save hurts.', sequence=[['Wizard', 5]]),
]

FEATURES_INTRO = ('Proficient with simple weapons, light armor and your god\'s favored weapon. No direct spellcasting advance. Obedience: '
                  'perform your god\'s daily obedience, or lose this class\'s abilities, aligned class included. d8, 3/4 BAB, good Reflex, '
                  '6 + Int skills.')
FEATURES = '''
5 | Aligned Class | At 2nd, pick one class you had before entering: every evangelist level after the first counts as a level of it for its class features. You keep the evangelist\'s Hit Dice, BAB, saves and skill ranks. | db=Aligned Class (Ex)
4 | Divine Boon | Your god\'s three Deific Obedience boons at 3rd, 6th and 9th; spell-like abilities use your character level. The boons depend on your god. | db=Divine Boon
3 | Protective Grace | +1 dodge bonus to AC at 2nd, +2 at 7th, lost when you are denied your Dexterity bonus. | db=Protective Grace (Su)
3 | Spiritual Form | At 10th, for 1 minute per character level a day: telepathy 100 ft., +4 to one ability score, and wings (fly 40 ft., good), gills, or a natural attack. | db=Spiritual Form (Su)
2 | Skilled | At 1st, two skills of your choice become class skills. | db=Skilled
2 | Multitude of Talents | At 5th, +4 sacred or profane bonus on untrained checks with skills in which you have no ranks. | db=Multitude of Talents (Ex)
1 | Gift of Tongues | A new language at 4th and another at 8th. | db=Gift of Tongues
'''

FEEDERS = '''
4 | Bard | Loses one bard level; gains good Reflex, d8 and more skills. Spells and performances keep going.
4 | Rogue | Loses one rogue level of sneak attack and talents; d8 and the same BAB.
3 | Fighter | Loses one level of bonus feats and BAB; good Reflex and many more skills.
3 | Wizard | Loses one caster level and the good Will save; gains d8, 3/4 BAB and skills.
'''

PATH_ROUTE = 'Bard 5'
PATH = dict(
    name='Faithful bard', rating=4, tags=['support', 'skills'],
    pitch='A human bard 5 who enters at 6th, keeps every bard feature but one level, and gains the god\'s boons at 8th, 11th and 14th.',
    online='Online at 7th (aligned class); first boon at 8th; second at 11th; third at 14th; spiritual form at 15th.',
    round='Start inspire courage, then cast your best enchantment or buff; use boon spell-like abilities when they fit.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 14, Con 14, Int 14, Wis 10, Cha 18 (16 + 2).'),
           ('Classes', 'Bard 5, Evangelist 10, bard 5.'),
           ('Faith', 'A god whose boons suit a bard; agree it with your GM.')],
    sequence=[['Bard', 5], ['Evangelist', 10], ['Bard', 5]],
    multiclass='Bard to 5, all ten evangelist levels, then bard.',
    levels=[
        (1, 'Bard 1: Spell Focus (enchantment), Improved Initiative (human).'),
        (3, 'Bard 3: Deific Obedience. 3 ranks in Knowledge (religion).'),
        (5, 'Bard 5: Greater Spell Focus (enchantment). 5 ranks in Perception.'),
        (6, 'Evangelist 1: skilled (Ride and Survival).'),
        (7, 'Evangelist 2: Spell Penetration. Aligned class: bard. Protective grace +1.'),
        (8, 'Evangelist 3: divine boon 1.'),
        (9, 'Evangelist 4: Iron Will. Gift of tongues.'),
        (10, 'Evangelist 5: multitude of talents.'),
        (11, 'Evangelist 6: Toughness. Divine boon 2.'),
        (12, 'Evangelist 7: protective grace +2.'),
        (13, 'Evangelist 8: Greater Spell Penetration. Gift of tongues.'),
        (14, 'Evangelist 9: divine boon 3.'),
        (15, 'Evangelist 10: Quicken Spell. Spiritual form (+4 Charisma, wings).'),
        (17, 'Bard 7: Combat Casting.'),
        (19, 'Bard 9: Extend Spell.'),
        (20, 'Bard 10: bard features as a 19th-level bard.'),
    ],
    items=[('Headband of alluring charisma', 'Spells, DCs and performances.'),
           ('Cloak of resistance', 'Saves, since Will is poor.'),
           ('Mithral chain shirt', 'Light armor you can cast in.')],
    weak=['Will save drops from good to poor for ten levels.',
          'The boons and their value depend entirely on your god.',
          'Miss the daily obedience and you lose aligned class, so bard features and spells too.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not change Deific Obedience, and the skill or BAB requirement is unchanged, so entry stays at 6th. '
              'Nothing in the sample build depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('god', 'Your god, alignment and boons',
     'Entry needs an alignment within one step of your god\'s, and the boons and obedience come from your god\'s entry. Agree the god, its alignment and its boons with your GM from your campaign\'s sources; this guide does not list them.'),
    ('aligned', 'Does aligned class include spellcasting?',
     'Aligned class gives "all other class features" of the chosen class, and spellcasting is listed among a class\'s features, so the usual reading advances spells too. Confirm with your GM, since the evangelist table has no spells column.'),
]
TRAPS = [
    ['Aligned class starts at 1st', 'It starts at 2nd and counts levels after the first: evangelist 10 adds nine levels.'],
    ['Aligned class also gives its BAB and saves', 'You keep the evangelist\'s Hit Dice, BAB, saves and skill ranks.'],
    ['The boons stack with the Hit Dice boons', 'The class grants them earlier; it never grants extra uses when you reach the Hit Dice.'],
    ['Multitude of talents helps skills you trained', 'Only untrained checks with skills in which you have no ranks.'],
]
