"""Daivrat: content. Rules from classes/prestige.md (builder-ref text, Hidden Desert Satrapy, Gateway to the East)."""

NAME, PACKAGE, VERSION, MOTIF = 'Daivrat', 'prestige_daivrat', '1.2', 'book'
PREVIOUS = '1.1 (rules review: the zhyen, now in the reference files, is described)'
TAGLINE = 'a short guide to the Daivrat prestige class, the genie-friend who borrows any spell, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Daivrat is an arcane caster who befriends genies. It keeps nine of ten levels of arcane casting, counts as having Spell Focus and later '
        'Greater Spell Focus for one element\'s spells, and each day sends a minor genie to fetch a spell from any list, even another class\'s, '
        'to prepare or cast at a higher level. At 10th it becomes a native outsider with energy resistance and DR 5/-. It is a strong, '
        'flexible caster class once the late skill requirements are met.')

GLANCE = [
    ('Role', 'Arcane caster with one borrowed spell a day from any list, and stronger elemental spells.'),
    ('Best way in', 'Wizard 7 (enter at 8th): 7 ranks each in Knowledge (arcana) and (planes) set the timing for every route. Sorcerers, arcanists and witches also enter at 8th.'),
    ('Strengths', 'Only one caster level lost; spell-fetch reaches any spell list up to 8th level; free Spell Focus and Greater Spell Focus for one element; DR 5/- and four energy resistances at 10th.'),
    ('Weaknesses', 'Entry not before 8th; fetched spells cost a slot 1 or 2 levels higher; school powers and bonus feats stall; needs peaceful contact with a true genie and an elemental language.'),
]
BOTTOM = ('A strong pick for a wizard or sorcerer who wants answers from every spell list. Enter at 8th as a wizard 7, '
          'use [[Spell-Fetch]] for the one spell the day needs, and blast with your chosen element through [[Elemental Focus]].')

HOW = {
    'Feats': 'Spell Focus (conjuration): one feat, easy for any caster.',
    'Languages': 'Aquan, Auran, Ignan or Terran: an Int bonus language or Linguistics.',
    'Skills': 'Knowledge (arcana) 7, Knowledge (planes) 7 and Spellcraft 5 ranks: 7th level at the earliest.',
    'Spellcasting': 'Cast 3rd-level spells. Only arcane casting advances, so a divine caster gains nothing there.',
    'Special': 'Peaceful contact with a true genie (djinni, efreeti, marid or shaitan): a story event your GM sets up.',
}
ENTRY = dict(ranks={'Knowledge (arcana)': 7, 'Knowledge (planes)': 7, 'Spellcraft': 5}, feats=['Spell Focus'], spell={'arcane': 3},
             other=['an elemental language', 'peaceful contact with a true genie'])

ROUTES = [
    dict(name='Wizard 7', how='All three skills are class skills and Int fuels the ranks. The standard route.', sequence=[['Wizard', 7]], bonus_feats={1: 1}),
    dict(name='Sorcerer 7', how='Spell-fetch gives a spontaneous caster one extra spell known each day; Knowledge (planes) is cross-class.', sequence=[['Sorcerer', 7]]),
    dict(name='Arcanist 7', how='All three skills are class skills; exploits stall but casting does not.', sequence=[['Arcanist', 7]]),
    dict(name='Witch 7', how='All three skills are class skills; hexes stall.', sequence=[['Witch', 7]]),
]

FEATURES_INTRO = ('No new proficiencies. Spells per day: +1 level of an arcane spellcasting class at 2nd to 10th, none at 1st. d6, 1/2 BAB, good Will, '
                  '2 + Int skills. Genie-tongue: +2 on Charisma checks to influence genies and their allies, +4 on Knowledge about genies.')
FEATURES = '''
5 | Spell-Fetch | At 2nd, once a day while preparing, a minor genie fetches one spell you don\'t know, from any list: up to 3rd level, 6th at 5th, 8th at 8th. Prepare or cast it for 24 hours as 1 level higher (2 if not on your list). | db=Spell-Fetch (Su)
4 | Elemental Focus | Choose acid, air, cold, earth, electricity, fire or water: you count as having Spell Focus for spells of that descriptor (not stacking with another Spell Focus). | db=Elemental Focus (Su)
4 | Genie-kin | At 10th, you become a native outsider with acid, cold, electricity and fire resistance 5 (10 for your attuned energy) and DR 5/-. | db=Genie-kin (Ex)
3 | Greater Elemental Focus | At 7th, Greater Spell Focus for the same descriptor. | db=Greater Elemental Focus (Su)
2 | Zhyen Familiar | At 6th, a zhyen familiar as if you had Improved Familiar: a Tiny minor genie (outsider, CR 1/2) with fly 30 ft (perfect), darkvision, resistance 5 to acid, cold, electricity and fire, and mage hand and mending at will. | db=Zhyen Familiar
2 | Genie\'s Friend | +2 caster level when conjuring genies at 3rd, +4 at 9th. | db=Genie’s Friend (Su)
2 | Elemental Attunement | At 4th, resistance 5 to acid, cold, electricity or fire. | db=Elemental Attunement (Ex)
1 | Genie-Tongue | +2 to influence genies and their allies; +4 on Knowledge about genies. | db=Genie-Tongue
'''

FEEDERS = '''
5 | Wizard | Enters at 8th; fetched spells fill the gaps in any spellbook, from prohibited schools to cleric healing.
4 | Sorcerer | Enters at 8th; a fetched spell is a daily extra spell known.
4 | Arcanist | Enters at 8th; flexible slots make the higher-level cost easy to pay.
3 | Witch | Enters at 8th; hexes stall, but fetched spells widen a small list.
1 | Cleric | Can qualify, but its casting never advances.
'''

PATH_ROUTE = 'Wizard 7'
PATH = dict(
    name='Genie-friend evoker', rating=4, tags=['casting', 'blasting'],
    pitch='A human fire-focused wizard 7 who enters at 8th, borrows the day\'s missing spell from a genie, and finishes as a wizard.',
    online='Online at 8th (elemental focus); spell-fetch at 9th; zhyen familiar at 13th; greater elemental focus at 14th; genie-kin at 17th.',
    round='Blast with fire spells (+1 DC from 8th, +2 from 14th), or cast the fetched spell the day called for.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 19 (17 + 2), Wis 12, Cha 12.'),
           ('Classes', 'Wizard 7, Daivrat 10, wizard 3.'),
           ('Languages', 'Ignan from Intelligence; fire as the element.')],
    sequence=[['Wizard', 7], ['Daivrat', 10], ['Wizard', 3]],
    multiclass='Wizard to 7, all ten daivrat levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Scribe Scroll (bonus); Spell Focus (conjuration), Improved Initiative (human).'),
        (3, 'Wizard 3: Toughness.'),
        (5, 'Wizard 5: Craft Wondrous Item; Extend Spell (bonus).'),
        (7, 'Wizard 7: Spell Penetration. 7 ranks each in Knowledge (arcana) and (planes).'),
        (8, 'Daivrat 1: elemental focus (fire), genie-tongue.'),
        (9, 'Daivrat 2: Quicken Spell. Spell-fetch (3rd).'),
        (11, 'Daivrat 4: Greater Spell Penetration. Elemental attunement (fire).'),
        (12, 'Daivrat 5: spell-fetch (6th).'),
        (13, 'Daivrat 6: Maximize Spell. Zhyen familiar.'),
        (14, 'Daivrat 7: greater elemental focus (fire).'),
        (15, 'Daivrat 8: Empower Spell. Spell-fetch (8th).'),
        (17, 'Daivrat 10: Persistent Spell. Genie-kin.'),
        (19, 'Wizard 9: Iron Will.'),
        (20, 'Wizard 10: Craft Rod (bonus). Caster level 19; 9th-level arcane spells.'),
    ],
    items=[('Headband of vast intelligence', 'Spell DCs and bonus spells.'),
           ('Pearls of power', 'Recover the higher slots that fetched spells cost.'),
           ('Metamagic rods', 'Extra flexibility on top of spell-fetch.')],
    weak=['Entry waits until 8th for the skill ranks.',
          'One caster level lost.',
          'Wizard school powers stay at 7th-level strength until 18th.'],
    eitr='',  # nothing depends on EitR: the path page says 'No change' and the EitR table leaves the path out
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not touch the Daivrat: Spell Focus is unchanged, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('genie', 'Meeting a true genie',
     'Entry needs peaceful contact with a djinni, efreeti, marid or shaitan. Agree with your GM how and when that happens. The class text also says daivrat are never evil; agree whether that binds you.'),
    ('fetch', 'What spell-fetch can reach',
     'The genie fetches "one spell he does not know", even from another class\'s list. Agree how spells that exist on several lists at different levels are counted, and which lists are available.'),
]
TRAPS = [
    ['Fetched spells cost a normal slot', 'They use a slot 1 level higher, or 2 if the spell is not on your class list.'],
    ['Elemental focus stacks with Spell Focus', 'Only one Spell Focus or Greater Spell Focus applies to a spell.'],
    ['Divine casters advance too', 'Only arcane spellcasting advances.'],
    ['The fetching genie can scout', 'It has no other powers and vanishes once it delivers the spell.'],
]
