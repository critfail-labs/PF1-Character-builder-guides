"""Mortal Usher: content. Rules from classes/prestige.md (builder-ref text, MathFinder #144: Midwives to Death)."""

NAME, PACKAGE, VERSION, MOTIF = 'Mortal Usher', 'prestige_mortal_usher', '1.1', 'scythe'
PREVIOUS = '1.0 (fourth rules pass: sample build names the inquisitor teamwork feats from mortal talents and the later inquisitor levels)'
TAGLINE = 'a short guide to the Mortal Usher prestige class, the psychopomp\'s ally who guards the cycle of souls, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Mortal Usher is a d8, 3/4 BAB guardian of life and death with good Fortitude and Will and 4 + Int skills. Every other level '
        '(mortal talents) it grants all the class features of one more level of your old class, so you keep half your progress. On top it '
        'adds reaping strike (+1d6 to +5d6 positive or negative energy on attack actions and single-target spells), free Vital Strike and '
        'Improved Vital Strike, a fascinating or invisible plague mask, a calm emotions aura, a whip-cloak, wings, and immunity to death '
        'effects. Entry needs a neutral alignment, 6 ranks in two Knowledges, and a psychopomp friend or a great deed.')

GLANCE = [
    ('Role', 'Any class that wants extra energy damage on single attacks and spells, plus flight and death immunity.'),
    ('Best way in', 'Inquisitor 6 (enter at 7th): both Knowledges are class skills, and mortal talents keep inquisitor features rising.'),
    ('Strengths', 'Mortal talents keep half your class progress; reaping strike to +5d6 on every attack action; free Vital Strike and Improved Vital Strike; fly 60 ft. at 9th; immune to death effects at 10th.'),
    ('Weaknesses', 'Half your class progress is lost; 3/4 BAB; reaping strike does nothing to constructs; plague mask and calm aura can work against your allies.'),
]
BOTTOM = ('A strong pick for a Vital Strike build or a single-target caster: enter at 7th, add [[Reaping Strike]] to every attack action, '
          'and keep half your class rising through [[Mortal Talents]].')

HOW = {
    'Alignment': 'Any neutral (neutral on at least one axis).',
    'Skills': 'Knowledge (planes) 6 ranks and Knowledge (religion) 6 ranks: 6th level at the earliest.',
    'Special': 'Befriend a psychopomp, or perform a great deed in defense of the natural order of life and death: a story event. Undead cannot enter.',
}
ENTRY = dict(ranks={'Knowledge (planes)': 6, 'Knowledge (religion)': 6}, other=['any neutral alignment', 'a psychopomp friend or a great deed'])

ROUTES = [
    dict(name='Inquisitor 6', how='Both Knowledges are class skills; mortal talents keep judgments and spells rising at half speed.', sequence=[['Inquisitor', 6]]),
    dict(name='Cleric 6', how='Both Knowledges are class skills; reaping strike adds to single-target spells.', sequence=[['Cleric', 6]]),
    dict(name='Wizard 6', how='Both Knowledges are class skills; mortal talents keep spells rising at half speed.', sequence=[['Wizard', 6]]),
    dict(name='Fighter 6', how='Both Knowledges are cross-class; mortal talents keep bonus feats and weapon training coming.', sequence=[['Fighter', 6]]),
]

FEATURES_INTRO = ('Proficient with whips and scythes. No spellcasting of its own: mortal talents give spells with the rest of your class\'s features. '
                  'Catrina\'s calm (at 5th, a 30-ft. calm emotions aura, DC 16 + class level, which you can suppress as a swift action) is not in the reference '
                  'feature list, so it is not rated here. d8, 3/4 BAB, good Fortitude and Will, 4 + Int skills.')
FEATURES = '''
5 | Mortal Talents | At 2nd, 4th, 6th, 8th and 10th, gain every class feature (spells included) of one more level of a class you had before entering. | db=Mortal Talents
4 | Reaping Strike | +1d6 energy damage (negative to the living, positive to undead) when you deal damage with the attack action, a single-target spell or a thrown alchemical item; +1d6 every 2 levels to +5d6. | db=Reaping Strike (Su)
4 | Vital Strike | Vital Strike at 1st and Improved Vital Strike at 6th as bonus feats; class level counts as BAB for Vital Strike feats. | db=Vital Strike
3 | Vanth Wings | At 9th, fly 60 ft. (good), cold resistance 10 + class level, +5 on Acrobatics and concentration. | db=Vanth Wings (Ex)
3 | Yamaraj-Feather Cloak | At 10th, immune to electricity and death effects, and electricity heals you. | db=Yamaraj-Feather Cloak (Su)
3 | Nosoi Plague Mask | At 3rd, a mask that gives invisibility at will, or fascinates everyone within 60 ft. (Will DC 15 + class level). | db=Nosoi Plague Mask (Su)
2 | Morrigna Wrappings | At 7th, a garment gives natural armor of half your class level and works as a whip with + class level enhancement. | db=Morrigna Wrappings (Su)
'''

FEEDERS = '''
4 | Inquisitor | Both skills fit; judgments, bane and spells keep rising at half speed; Vital Strike suits a bow or a two-handed weapon.
4 | Cleric | Reaping strike adds to every single-target damage spell; channel keeps rising at half speed.
3 | Wizard | Single-target damage spells gain reaping strike; spells rise at half speed.
3 | Fighter | Vital Strike and reaping strike stack on one big hit; bonus feats keep coming.
'''

PATH_ROUTE = 'Inquisitor 6'
PATH = dict(
    name='Psychopomp\'s archer', rating=4, tags=['ranged', 'casting'],
    pitch='A human inquisitor 6 with a longbow who enters at 7th, adds reaping strike to Vital Strike shots, and keeps inquisitor features rising through mortal talents.',
    online='Online at 7th (Vital Strike, reaping strike 1d6); plague mask at 9th; Improved Vital Strike at 12th; wings at 15th; death immunity at 16th.',
    round='Move and Vital Strike with the bow for reaping strike damage; stand and full attack when you can; turn invisible with the mask to reposition.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 16 (14 + 2), Dex 14, Con 14, Int 10, Wis 16, Cha 10.'),
           ('Classes', 'Inquisitor 6, Mortal Usher 10, inquisitor 4.'),
           ('Alignment', 'Any neutral.')],
    sequence=[['Inquisitor', 6], ['Mortal Usher', 10], ['Inquisitor', 4]],
    multiclass='Inquisitor to 6, all ten usher levels, then inquisitor.',
    levels=[
        (1, 'Inquisitor 1: Point-Blank Shot, Precise Shot (human).'),
        (3, 'Inquisitor 3: Weapon Focus (longbow); Coordinated Shot (bonus) from teamwork feat.'),
        (5, 'Inquisitor 5: Deadly Aim.'),
        (6, 'Inquisitor 6: Paired Opportunists (bonus) from teamwork feat. 6 ranks each in Knowledge (planes) and (religion).'),
        (7, 'Mortal Usher 1: Improved Initiative; Vital Strike (bonus); reaping strike 1d6.'),
        (8, 'Mortal Usher 2: mortal talents (inquisitor 7 features).'),
        (9, 'Mortal Usher 3: Toughness. Nosoi plague mask, reaping strike 2d6.'),
        (11, 'Mortal Usher 5: Iron Will. Reaping strike 3d6.'),
        (12, 'Mortal Usher 6: Improved Vital Strike (bonus); Target of Opportunity (bonus) from teamwork feat; mortal talents (inquisitor 9 features).'),
        (13, 'Mortal Usher 7: Improved Critical (longbow). Morrigna wrappings, reaping strike 4d6.'),
        (15, 'Mortal Usher 9: Clustered Shots. Vanth wings, reaping strike 5d6.'),
        (16, 'Mortal Usher 10: mortal talents (inquisitor 11 features), yamaraj-feather cloak.'),
        (17, 'Inquisitor 7: Lightning Reflexes; Enfilading Fire (bonus) from teamwork feat (inquisitor 12 features).'),
        (19, 'Inquisitor 9: Great Fortitude.'),
        (20, 'Inquisitor 10: Shake It Off (bonus) from teamwork feat (inquisitor 15 features).'),
    ],
    items=[('+1 composite longbow (Str 16)', 'Vital Strike dice and Strength damage.'),
           ('Headband of inspired wisdom', 'Spells and judgments.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Half your class progress is lost across ten levels.',
          'Reaping strike does nothing to constructs.',
          'The plague mask and calm aura can catch allies.'],
    eitr='Under EitR, Deadly Aim is removed (Risky Strike covers ranged attacks), Point-Blank Shot needs Precise Shot (both are taken at 1st), and Weapon Focus and Improved Critical cover all bows.',
    ask=[1, 2],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry. Vital Strike, which the class grants, is unchanged. In the sample build, '
              'the archery feats change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('pomp', 'The psychopomp or the deed',
     'Entry needs a psychopomp friend or a great deed for the natural order of life and death. Agree with your GM what qualifies in your campaign.'),
    ('talents', 'Mortal talents and the levels after',
     'Mortal talents give the features of extra class levels. Agree with your GM how later levels of the same class count; this guide assumes the sample\'s inquisitor 7 to 10 give the features of inquisitor 12 to 15.'),
]
TRAPS = [
    ['Mortal talents give hit dice and BAB too', 'Only class features; HD, BAB, saves and skills come from the mortal usher.'],
    ['Reaping strike works on full attacks', 'Only with the attack action (a single attack), a single-target spell, or a thrown alchemical item as a standard action.'],
    ['Reaping strike hurts constructs', 'Creatures neither living nor undead are unaffected.'],
    ['The plague mask lets you fascinate while invisible', 'You cannot use invisibility while fascinating.'],
]
