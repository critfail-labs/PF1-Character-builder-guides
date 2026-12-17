"""Storm Kindler: content. Rules from builder-ref text (Adventurer's Guide pg. 180; Paths of Prestige pg. 54)."""

NAME, PACKAGE, VERSION, MOTIF = 'Storm Kindler', 'prestige_storm_kindler', '1.1', 'leaf'
PREVIOUS = '1.0 (rules review: Storm-Lashed is in the reference data; its benefits are now summarized)'
TAGLINE = 'a short guide to the Storm Kindler prestige class, the caster who becomes a living whirlwind, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Storm Kindler is a d8, 3/4 BAB storm caster with good Fortitude and Will and 4 + Int skills that keeps spellcasting at 7 of 10 '
        'levels (none at 1st, 5th or 9th). It adds bonuses on Fly and Swim checks, electricity and sonic resistance (5, then 10, then 20), '
        'sight through fog, a whirlwind (or underwater vortex) form for minutes a day that grows to 60 ft. and catches Huge foes, with electricity '
        'or cold damage from 6th, an aura that protects allies from wind and air or water effects, a swim speed and water breathing, '
        'fickle winds, a way to throw resisted damage back, and at 10th an at-will storm shape and a fly speed. Entry needs a neutral worshipper '
        'of Hidden Storm God who casts 2nd-level spells, with Storm-Lashed, Knowledge (history) 6, Knowledge (nature) 6, Fly 3 and Swim 3.')

GLANCE = [
    ('Role', 'Druid, shaman or cleric who worships Hidden Storm God and wants to fight as a whirlwind at sea or in the sky.'),
    ('Best way in', 'Druid 6 (enter at 7th): Fly, Swim and Knowledge (nature) are class skills; Knowledge (history) 6 ranks sets the level.'),
    ('Strengths', 'Casting at 7 of 10 levels; strong energy resistances; whirlwind form traps and damages foes up to Huge; swim and fly speeds; at-will storm shape at 10th.'),
    ('Weaknesses', 'Three caster levels lost; whirlwind damage uses your unarmed strike and Strength, which casters rarely have; Knowledge (history) is cross-class for druids; base class features stall.'),
]
BOTTOM = ('A fair pick for a druid in a sea or storm campaign: [[Storm Shape]] and [[Oceanic Spirit]] give real mobility and protection, '
          'and [[Weather\'s Fury|weather\'s fury]] adds damage. The three lost caster levels are the price.')

HOW = {
    'Alignment': 'Any neutral.',
    'Deity': 'Worship Hidden Storm God.',
    'Feat': 'Storm-Lashed: no prerequisites; you ignore many effects of severe weather, count as one size larger against wind, and get +2 on saves against electricity.',
    'Skills': 'Fly 3, Knowledge (history) 6, Knowledge (nature) 6 and Swim 3 ranks: 6th level at the earliest.',
    'Spells': 'Cast 2nd-level spells: druid, shaman or cleric 3.',
}
ENTRY = dict(ranks={'Fly': 3, 'Knowledge (history)': 6, 'Knowledge (nature)': 6, 'Swim': 3}, spell={'any': 2},
             feats=['Storm-Lashed'],
             other=['any neutral alignment', 'worship Hidden Storm God'])

ROUTES = [
    dict(name='Druid 6', how='Fly, Swim and Knowledge (nature) are class skills; Knowledge (history) is cross-class (6 ranks is fine).', sequence=[['Druid', 6]]),
    dict(name='Shaman 6', how='Fly and Knowledge (nature) are class skills; Knowledge (history) and Swim are cross-class.', sequence=[['Shaman', 6]]),
    dict(name='Cleric 6', how='Knowledge (history) is a class skill; Fly, Swim and Knowledge (nature) are cross-class.', sequence=[['Cleric', 6]]),
]

FEATURES_INTRO = ('No new proficiencies. +1 level of existing spellcasting at 2nd to 4th, 6th to 8th and 10th (none at 1st, 5th or 9th). '
                  'Storm-Lashed, the entry feat, eases rain and wind penalties, treats you as one size larger for wind effects and gives +2 on saves against electricity; aura of calm stacks with it for wind effects. '
                  'd8, 3/4 BAB, good Fortitude and Will, 4 + Int skills.')
FEATURES = '''
4 | Storm Shape | At 2nd, become a whirlwind (or an underwater vortex) for level minutes a day; damage and lift foes up to Small, rising to Huge at 8th (Reflex DC 10 + level + Str); fly or swim at land speed. | db=Storm Shape (Su)
4 | Oceanic Spirit | + class level on Fly and Swim; no concentration checks for weather; electricity and sonic resistance 5 (10 at 5th, 20 at 9th). | db=Oceanic Spirit (Su)
3 | Weather's Fury | At 6th, storm shape adds 3d6 electricity (whirlwind) or cold (vortex) damage, rising to 5d6 at 10th. | db=Weather’s Fury (Su)
3 | Storm Mastery | At 10th, storm shape at will, fly speed double your land speed, aquatic and amphibious. | db=Storm Mastery (Su)
3 | Fickle Winds | At 8th, fickle winds on yourself as a swift action, level rounds a day. | db=Fickle Winds (Sp)
2 | Echoing Thunder | At 9th, as an immediate action, send electricity or sonic damage you resisted at a creature within 30 ft. (Reflex DC 10 + level + Wis). | db=Echoing Thunder (Su)
2 | Wave Breaker | At 4th, swim speed double your land speed; breathe water for level hours a day. | db=Wave Breaker (Su)
2 | Aura of Calm | At 3rd, allies within 5 ft. (up to 20 ft.) count as larger against wind and gain +2 (+4 at 7th) on saves against air and water effects. | db=Aura of Calm (Su)
2 | Eye of the Storm | At 7th, immune to nonmagical wind and waves; +4 on saves and AC against air and water effects. | db=Eye of the Storm (Su)
1 | Seasight | At 2nd, see through fog, smoke and silt. | db=Seasight (Su)
1 | Thunderstruck | At 5th, immune to deafness. | db=Thunderstruck (Su)
'''

FEEDERS = '''
3 | Druid | Skills fit best and casting rises at 7 of 10 levels; wild shape and nature bond stall.
3 | Shaman | Fly and Knowledge (nature) fit; spirit and hexes stall.
2 | Cleric | Knowledge (history) fits but three other skills are cross-class; channel and domains stall.
'''

PATH_ROUTE = 'Druid 6'
PATH = dict(
    name='Living tempest', rating=3, tags=['casting', 'mobility'],
    pitch='A human druid 6 who enters at 7th, takes all ten storm kindler levels, and finishes as a druid at caster level 17.',
    online='Online at 7th (resistances); storm shape at 8th; swim speed at 10th; weather\'s fury at 12th; eye of the storm at 13th; fickle winds at 14th; echoing thunder at 15th; storm mastery at 16th.',
    round='Summon and cast control spells; when foes cluster, turn into a whirlwind to trap them; keep fickle winds up against archers.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 14, Con 16, Int 10, Wis 18 (16 + 2), Cha 10.'),
           ('Classes', 'Druid 6, Storm Kindler 10, druid 4.'),
           ('Alignment', 'Any neutral.')],
    sequence=[['Druid', 6], ['Storm Kindler', 10], ['Druid', 4]],
    multiclass='Druid to 6, all ten storm kindler levels, then druid.',
    levels=[
        (1, 'Druid 1: Storm-Lashed, Spell Focus (conjuration) (human).'),
        (3, 'Druid 3: Augment Summoning.'),
        (5, 'Druid 5: Natural Spell.'),
        (6, 'Druid 6: 6 ranks in Knowledge (history) and Knowledge (nature), 3 in Fly and Swim.'),
        (7, 'Storm Kindler 1: Toughness. Oceanic spirit.'),
        (8, 'Storm Kindler 2: storm shape, seasight.'),
        (9, 'Storm Kindler 3: Extend Spell. Aura of calm.'),
        (10, 'Storm Kindler 4: wave breaker.'),
        (11, 'Storm Kindler 5: Improved Initiative. Thunderstruck.'),
        (12, 'Storm Kindler 6: weather\'s fury.'),
        (13, 'Storm Kindler 7: Quicken Spell. Eye of the storm.'),
        (14, 'Storm Kindler 8: fickle winds.'),
        (15, 'Storm Kindler 9: Iron Will. Echoing thunder.'),
        (16, 'Storm Kindler 10: storm mastery.'),
        (17, 'Druid 7: Lightning Reflexes.'),
        (19, 'Druid 9: Great Fortitude.'),
    ],
    items=[('Amulet of mighty fists', 'Your whirlwind deals unarmed strike damage.'),
           ('Headband of inspired wisdom', 'Spell DCs and echoing thunder.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Three caster levels lost (caster level 17 at 20th).',
          'Whirlwind damage needs unarmed strike damage and Strength.',
          'Wild shape and nature bond stall for ten levels.'],
    eitr='',
    ask=[1],
)

EITR_INTRO = ('Storm-Lashed, the only entry feat, is not changed by EitR, so entry is the same. The sample build\'s summoning and caster feats read the same in EitR.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build']

ASK = [
    ('lashed', 'Storm-Lashed and storm shape damage',
     'Storm-Lashed says you ignore "many of the effects of severe weather"; agree which effects that covers. Also agree how storm shape damage '
     'works for a caster: it uses your unarmed strike damage (1d3 nonlethal for most characters) dealt as lethal, plus weather\'s fury from 6th.'),
]
TRAPS = [
    ['Storm shape lasts all day', 'Only level minutes a day, in 1-minute pieces, until storm mastery at 10th.'],
    ['Whirlwinds catch anything', 'Small or smaller at 2nd, one size larger every two levels, Huge at 8th.'],
    ['Storm kindler levels keep full casting', 'Casting rises at 7 of 10 levels; none at 1st, 5th or 9th.'],
    ['Echoing thunder works on any damage', 'Only electricity or sonic damage your oceanic spirit resisted.'],
]
