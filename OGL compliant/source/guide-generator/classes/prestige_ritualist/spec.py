"""Ritualist: content. Rules from builder-ref text (Chronicle of Legends pg. 12)."""

NAME, PACKAGE, VERSION, MOTIF = 'Ritualist', 'prestige_ritualist', '1.1', 'book'
PREVIOUS = '1.0 (rules review: the level table now lists ritualist 2, 4, 6 and 8 too)'
TAGLINE = 'a short guide to the Ritualist prestige class, the caster who masters occult rituals, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Ritualist is a d6, 1/2 BAB caster with good Will and 2 + Int skills that keeps spellcasting at all ten levels. Everything '
        'else it does is about occult rituals: take 10 on chosen ritual skills, bonuses to learn rituals and to use occult skill unlocks, '
        'and once-a-day ways to cast a ritual cautiously (failure may do nothing), quickly, alone, without its secondary casters, or in '
        'rounds instead of minutes. Entry needs 8 ranks in Knowledge (arcana or history), 3rd-level spells, membership in an occult group '
        'and one occult ritual already cast as primary caster.')

GLANCE = [
    ('Role', 'Full caster in a campaign that uses occult rituals, who wants to cast them safely, fast and alone.'),
    ('Best way in', 'Wizard 8 (enter at 9th): Knowledge (arcana) is a class skill and casting never stops.'),
    ('Strengths', 'Casting at all 10 levels; independent rituals need no helpers; cautious rituals can ignore failure; master of mysteries casts a ritual in rounds.'),
    ('Weaknesses', 'Every feature needs the occult ritual rules (Occult Adventures, outside the reference files); d6 and 1/2 BAB; your old class\'s other features stop for ten levels.'),
]
BOTTOM = ('A fair pick only if your GM uses occult rituals: casting never slows, so a wizard loses only school powers and bonus feats, '
          'and [[Independent Rituals]] and [[Master of Mysteries]] make rituals practical. Without rituals, skip it.')

HOW = {
    'Skills': 'Knowledge (arcana) or Knowledge (history) 8 ranks: 8th level at the earliest.',
    'Spells': '3rd-level spells of any kind: long before 8th for a full caster.',
    'Special': 'Join a group that deals with the occult and cast one occult ritual as primary caster: story events ({{label:ask}} #{rituals}).',
}
ENTRY = dict(ranks={'Knowledge (arcana)': 8}, spell={'any': 3},
             other=['membership in an occult group', 'one occult ritual cast as primary caster'])

ROUTES = [
    dict(name='Wizard 8', how='Knowledge (arcana) and (history) are class skills; school powers and bonus feats stall.', sequence=[['Wizard', 8]]),
    dict(name='Cleric 8', how='Knowledge (arcana) and (history) are class skills; domains and channel stall.', sequence=[['Cleric', 8]]),
    dict(name='Witch 8', how='Knowledge (arcana) and (history) are class skills; hexes and the familiar stall.', sequence=[['Witch', 8]]),
    dict(name='Bard 8', how='Every Knowledge is a class skill; bardic performance stalls.', sequence=[['Bard', 8]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. +1 level of spellcasting at all ten levels. Every feature below uses the occult ritual '
                  'rules, which are not in the reference files. d6, 1/2 BAB, good Will, 2 + Int skills.')
FEATURES = '''
4 | Independent Rituals | At 7th, once a day, cast a ritual with no help on the checks, at + half class level and taking 10 on your discovery skills. | db=Independent Rituals (Su)
3 | Master of Mysteries | At 10th, once a day, a ritual takes rounds instead of 10-minute steps, or minutes instead of hours. | db=Master of Mysteries (Su)
3 | Cautious Rituals | At 4th, once a day, raise a ritual\'s DCs for a 10% per level chance that failure has no effect; no backlash to helpers at 6th, no DC increase at 8th. | db=Cautious Rituals (Su)
3 | Esoteric Discovery | At 1st, 3rd, 6th and 9th, choose a skill: take 10 with it once in each ritual. | db=Esoteric Discovery (Ex)
2 | Expedited Rituals | At 5th, once a day, finish a ritual as soon as enough checks succeed (higher DCs until 9th). | db=Expedited Rituals (Su)
2 | Focused Rituals | At 8th, continue a ritual even if helpers fall or leave. | db=Focused Rituals (Su)
2 | Occult Expertise | At 3rd, + half class level on occult skill unlocks, and take 10 with discovery skills. | db=Occult Expertise (Ex)
1 | Stabilize Ritual | At 2nd, once a day, remove the DC increases from pausing a ritual. | db=Stabilize Ritual (Su)
1 | Student of Mysteries | + half class level on Intelligence checks to learn rituals. | db=Student of Mysteries (Ex)
'''

FEEDERS = '''
4 | Wizard | Knowledge (arcana) fits and Int suits ritual checks; only school powers and bonus feats stall.
3 | Cleric | Knowledge (arcana) fits; channel and domain powers stop rising.
3 | Witch | Knowledge fits and Int suits; hexes stall.
2 | Bard | Every Knowledge fits, but performance stalls and the bard spell list is short.
'''

PATH_ROUTE = 'Wizard 8'
PATH = dict(
    name='Ritual master', rating=3, tags=['casting', 'utility'],
    pitch='A human wizard 8 who enters at 9th, takes all ten ritualist levels without losing a caster level, and finishes as a wizard.',
    online='Online at 9th (esoteric discovery); occult expertise at 11th; cautious rituals at 12th; independent rituals at 15th; master of mysteries at 18th.',
    round='Cast as a wizard; between adventures, cast occult rituals alone and safely.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 18 (16 + 2), Wis 14, Cha 12.'),
           ('Classes', 'Wizard 8, Ritualist 10, wizard 2.'),
           ('Alignment', 'Any.')],
    sequence=[['Wizard', 8], ['Ritualist', 10], ['Wizard', 2]],
    multiclass='Wizard to 8, all ten ritualist levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Spell Focus (conjuration), Improved Initiative (human); Scribe Scroll (bonus) from wizard.'),
        (3, 'Wizard 3: Augment Summoning.'),
        (5, 'Wizard 5: Toughness; Extend Spell (bonus) from wizard.'),
        (7, 'Wizard 7: Spell Penetration.'),
        (8, 'Wizard 8: 8 ranks in Knowledge (arcana).'),
        (9, 'Ritualist 1: Greater Spell Penetration. Esoteric discovery, student of mysteries.'),
        (10, 'Ritualist 2: stabilize ritual.'),
        (11, 'Ritualist 3: Quicken Spell. Esoteric discovery, occult expertise.'),
        (12, 'Ritualist 4: cautious rituals.'),
        (13, 'Ritualist 5: Iron Will. Expedited rituals.'),
        (14, 'Ritualist 6: esoteric discovery; cautious rituals spare helpers.'),
        (15, 'Ritualist 7: Heighten Spell. Independent rituals.'),
        (16, 'Ritualist 8: focused rituals; cautious rituals without higher DCs.'),
        (17, 'Ritualist 9: Lightning Reflexes. Esoteric discovery.'),
        (18, 'Ritualist 10: master of mysteries.'),
        (19, 'Wizard 9: Empower Spell.'),
        (20, 'Wizard 10: Maximize Spell (bonus) from wizard.'),
    ],
    items=[('Headband of vast intelligence', 'Spell DCs and Knowledge checks for rituals.'),
           ('Metamagic rod of extend', 'Longer buffs.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Worthless without occult rituals.',
          'Wizard bonus feats and school powers stall.',
          'd6 and 1/2 BAB.'],
    eitr='',
    ask=[1],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry. The sample build\'s caster feats read the same in EitR.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build']

ASK = [
    ('rituals', 'Occult rituals and the occult group',
     'Every ritualist feature uses the occult ritual rules from Occult Adventures, which are not in the reference files, and entry needs an occult group and one ritual already cast. Agree with your GM whether rituals are used, how you learn them, and which group you join.'),
]
TRAPS = [
    ['Ritualist levels lose a caster level', 'No: it adds spellcasting at all ten levels.'],
    ['Independent rituals can still use helpers\' checks', 'Helpers can share the effect, but none of them can attempt the ritual\'s checks.'],
    ['Cautious rituals stop backlash on a success', 'A successful cautious ritual still causes backlash (to you; helpers are spared from 6th).'],
    ['Master of mysteries works on every ritual', 'Once a day only.'],
]
