"""Sphere Singer: content. Rules from builder-ref text (Paths of the Righteous pg. 28)."""

NAME, PACKAGE, VERSION, MOTIF = 'Sphere Singer', 'prestige_sphere_singer', '1.1', 'leaf'
PREVIOUS = '1.0 (rules review: spellcasting rises at 8 of 10 levels, not none; verdict, ratings and text updated)'
TAGLINE = 'a short guide to the Sphere Singer prestige class, the wandering singer of Hidden Star Goddess, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Sphere Singer is a d8, 3/4 BAB travelling performer with good Reflex and Will and 6 + Int skills that keeps spellcasting at 8 of 10 levels (none at 1st or 9th). '
        'It adds starsong, a performance pool (twice your level in rounds a day, shared with bardic performance) that gives +30 ft. speed, '
        'protects sleepers, grants fly and overland flight, find the path and at 9th a roll-twice luck song; performances start as a move '
        'action, and as a swift action from 7th. It also gives Starry Grace and Lucid Dreamer as bonus feats, two versatile performances, '
        'dream messages, and at 10th turns you into a winged fey. Entry needs a worshipper of Hidden Star Goddess who casts 2nd-level spells, with Perform (sing) 6, '
        'Knowledge (geography) 3, Weapon Finesse and starknife proficiency.')

GLANCE = [
    ('Role', 'Bard or skald who worships Hidden Star Goddess and wants to travel, fly and sing.'),
    ('Best way in', 'Bard 6 (enter at 7th): Perform (sing) 6 needs 6th level, and the starsong rounds share the bardic performance pool.'),
    ('Strengths', 'Casting at 8 of 10 levels; 6 + Int skills; fast move-action (later swift) performances; fly at 5th, find the path at 7th and roll-twice luck at 9th; fey type and wings at 10th.'),
    ('Weaknesses', 'Two caster levels lost (1st and 9th); bardic performance and inspire courage stop rising; two removed feats under EitR; starsong rounds are few (twice your level).'),
]
BOTTOM = ('A good pick for a bard who worships Hidden Star Goddess: only two caster levels are lost, and [[Starsong]] adds flight, find the path and '
          'roll-twice luck, with faster performances and the [[Tapestry Traveler|fey capstone]]. Bardic performance itself stops rising.')

HOW = {
    'Alignment': 'Neutral good, chaotic good or chaotic neutral.',
    'Deity': 'Worship Hidden Star Goddess.',
    'Skills': 'Perform (sing) 6 ranks and Knowledge (geography) 3 ranks: 6th level at the earliest.',
    'Feats': 'Weapon Finesse: one feat ({{label:ask}} #{eitr} under EitR).',
    'Spells': 'Cast 2nd-level spells: bard or skald 4.',
    'Special': 'Proficient with the starknife: Martial Weapon Proficiency (starknife) for a bard; a skald is already proficient with martial weapons.',
}
ENTRY = dict(ranks={'Perform (sing)': 6, 'Knowledge (geography)': 3}, spell={'any': 2},
             feats=['Weapon Finesse', 'Martial Weapon Proficiency'],
             other=['neutral good, chaotic good or chaotic neutral', 'worship Hidden Star Goddess'])

ROUTES = [
    dict(name='Bard 6', how='Perform and Knowledge (geography) are class skills; starsong rounds share your bardic performance pool; needs Martial Weapon Proficiency (starknife).', sequence=[['Bard', 6]]),
    dict(name='Skald 6', how='Perform and Knowledge (geography) are class skills and martial weapon proficiency covers the starknife; raging song is not bardic performance, so the pools stay separate.', sequence=[['Skald', 6]], free_feats=1),
]

FEATURES_INTRO = ('No new proficiencies. +1 level of existing spellcasting at 2nd to 8th and 10th (none at 1st or 9th). Starsong performances, all in the starsong row: '
                  'wanderer\'s hymn (1st), sweet dreams (3rd), butterfly (5th), guide my steps (7th) and fortune\'s favor (9th). '
                  'd8, 3/4 BAB, good Reflex and Will, 6 + Int skills.')
FEATURES = '''
4 | Starsong | Perform (sing) performances for twice your level in rounds a day, shared with bardic performance; start as a move action (swift at 7th), cannot be disrupted. Wanderer's hymn: +30 ft. land speed. Sweet dreams (3rd): sleepers within 30 ft. are safe from dream attacks. Butterfly (5th): fly, or overland flight for 5 minutes and 10 rounds. Guide my steps (7th): find the path. Fortune's favor (9th): roll a d20 twice once a round. | db=Starsong (Su)
3 | Tapestry Traveler | At 10th, your type becomes fey; butterfly wings give fly 50 ft. (good); immunity to cold and no breath. | db=Tapestry Traveler (Ex, Sp)
2 | Graceful Hand | Starry Grace as a bonus feat, ignoring its prerequisites. | db=Graceful Hand (Ex)
2 | Wandering Dream | At 4th, Lucid Dreamer as a bonus feat and a nightly dream message to someone you know well; dream council at 6th; demand through a dream at 8th. | db=Wandering Dream (Su)
1 | Versatile Performance | At 2nd and 6th, as the bard feature: Perform (sing) or Perform (dance) first, and free retraining of the matching skill ranks. | db=Versatile Performance (Ex)
'''

FEEDERS = '''
3 | Bard | Starsong shares your performance pool and bardic performances start faster; casting rises at 8 of 10 levels; bardic performance stops rising.
2 | Skald | Starknife proficiency is built in and casting rises at 8 of 10 levels; raging song stops rising, and the pools stay separate.
'''

PATH_ROUTE = 'Bard 6'
PATH = dict(
    name='Singer of the open road', rating=3, tags=['mobility', 'buff'],
    pitch='A human bard 6 with a starknife who enters at 7th, takes all ten sphere singer levels for flight, luck and the fey capstone, and finishes as a bard at caster level 18, with 6th-level bard spells from 18th.',
    online='Online at 7th (starsong, Starry Grace); sweet dreams at 9th; Lucid Dreamer at 10th; butterfly at 11th; swift starsong and guide my steps at 13th; fortune\'s favor at 15th; fey at 16th.',
    round='Start inspire courage or a starsong as a move action (swift from 13th), fly with butterfly, and fight with the starknife; save fortune\'s favor for the hardest fights.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 16, Con 13, Int 12, Wis 10, Cha 18 (16 + 2).'),
           ('Classes', 'Bard 6, Sphere Singer 10, bard 4.'),
           ('Alignment', 'Chaotic good, neutral good or chaotic neutral.')],
    sequence=[['Bard', 6], ['Sphere Singer', 10], ['Bard', 4]],
    multiclass='Bard to 6, all ten sphere singer levels, then bard.',
    levels=[
        (1, 'Bard 1: Weapon Finesse, Martial Weapon Proficiency (starknife) (human).'),
        (3, 'Bard 3: Weapon Focus (starknife).'),
        (5, 'Bard 5: Extra Performance.'),
        (6, 'Bard 6: 6 ranks in Perform (sing), 3 in Knowledge (geography) and Knowledge (planes).'),
        (7, 'Sphere Singer 1: Dodge; Starry Grace (bonus) from sphere singer. Starsong, wanderer\'s hymn.'),
        (8, 'Sphere Singer 2: versatile performance.'),
        (9, 'Sphere Singer 3: Lingering Performance. Sweet dreams.'),
        (10, 'Sphere Singer 4: Lucid Dreamer (bonus) from sphere singer. Wandering dream.'),
        (11, 'Sphere Singer 5: Improved Initiative. Butterfly.'),
        (12, 'Sphere Singer 6: versatile performance, dream council.'),
        (13, 'Sphere Singer 7: Iron Will. Guide my steps, swift starsong.'),
        (14, 'Sphere Singer 8: demand through a dream.'),
        (15, 'Sphere Singer 9: Toughness. Fortune\'s favor.'),
        (16, 'Sphere Singer 10: tapestry traveler.'),
        (17, 'Bard 7: Skill Focus (Perform (sing)).'),
        (19, 'Bard 9: Lightning Reflexes.'),
    ],
    items=[('+1 starknife', 'Your main weapon, thrown or in melee.'),
           ('Cloak of resistance', 'Saves.'),
           ('Pearl of power', 'Extra spell slots.')],
    weak=['Two caster levels lost (sphere singer 1st and 9th).',
          'Bardic performance stops rising.',
          'Starsong rounds are only twice your level.'],
    eitr='Under EitR, Weapon Finesse and Martial Weapon Proficiency are removed, so the 1st-level feats and the entry need a ruling ({{label:ask}} #{eitr}); Weapon Focus covers the starknife\'s weapon group.',
    ask=[1],
)

EITR_INTRO = ('EitR removes both entry feats: Weapon Finesse (Dex to hit with finesse weapons is free) and Martial Weapon Proficiency (replaced by Weapon Proficiency for a weapon group). '
              'Graceful hand grants Starry Grace, whose prerequisites include Weapon Finesse, but it ignores them.')
EITR_EXTRA = [
    ['Starry Grace (graceful hand, 1st)', 'Its prerequisite Weapon Finesse is removed, but graceful hand ignores prerequisites.', 'Unchanged in play.', 'App. I'],
]
EITR_NOT = ['Skill and spell requirements', 'Class features']

ASK = [
    ('eitr', 'Sphere singer entry under EitR',
     'EitR removes Weapon Finesse and Martial Weapon Proficiency but never mentions prestige classes. Agree what meets the Weapon Finesse requirement '
     '(EitR\'s swap table gives Agile Combatant) and whether Weapon Proficiency with the starknife\'s group meets starknife proficiency.'),
]
TRAPS = [
    ['Sphere singer levels stop your casting', 'No: casting rises at 8 of 10 levels (all but 1st and 9th).'],
    ['Starsong has its own big pool', 'Twice your sphere singer level in rounds a day, shared with bardic performance.'],
    ['Guide my steps is a quick action', 'It takes 3 rounds of performance and 6 rounds of starsong.'],
    ['Fortune\'s favor works on every d20', 'Once a round, and only while you keep the starsong going.'],
]
