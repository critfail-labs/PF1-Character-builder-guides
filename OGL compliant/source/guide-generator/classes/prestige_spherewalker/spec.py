"""Spherewalker: content. Rules from builder-ref text (MathFinder #2: The Hidden Murder Cult Murders pg. 73; D&D 3.5-era)."""

NAME, PACKAGE, VERSION, MOTIF = 'Spherewalker', 'prestige_spherewalker', '1.1', 'leaf'
PREVIOUS = '1.0 (rules review: under EitR Rapid Shot needs only Dex 13 and Precise Shot, and a ranger combat style feat ignores prerequisites, so Rapid Shot stays at 2nd; the EitR source is Table 1-1)'
TAGLINE = 'a short guide to the Spherewalker prestige class, the far-travelling explorer of Hidden Star Goddess, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('[3.5e-era] The Spherewalker is a short five-level d8, 3/4 BAB explorer with good Fortitude and Reflex and 4 + Int skills that keeps '
        'spellcasting at every level. Written for D&D 3.5, its class skill list names 3.5 skills (Balance, Concentration, Jump, Spot, Tumble) '
        'that need converting. It adds mental landmarks that point home and ease teleporting, longstrider once a day, 4 hours of sleep, '
        'returning starknives, a telepathic bond with one companion, a luck bonus equal to your level a few times a day, and at 5th a butterfly '
        'swarm form. A character with no spellcasting gains domain spell slots instead. Entry needs a worshipper of Hidden Star Goddess with BAB +5, two '
        'travel skills at 5 ranks, starknife proficiency, a save feat and an explorer feat.')

GLANCE = [
    ('Role', 'Ranger, cleric or other traveller who worships Hidden Star Goddess and wants a short, casting-friendly detour.'),
    ('Best way in', 'Ranger 5 (enter at 6th): BAB +5, starknife proficiency, Endurance and the skills all come with the class.'),
    ('Strengths', 'Casting at all five levels; good Fortitude and Reflex; divine luck adds your level to a roll after you see the die; swarm form at 5th; returning starknives.'),
    ('Weaknesses', '3.5-era class skills; ranger or cleric features stall for five levels; landmark, dream link and efficient sleep are mostly travel utility.'),
]
BOTTOM = ('A solid short detour for a ranger or cleric of Hidden Star Goddess: casting never slows, [[Divine Luck]] rescues key rolls, and '
          '[[Swarm Form]] is a strong escape and scouting tool. Outside a travel campaign the rest is flavour.')

HOW = {
    'Deity': 'Worship Hidden Star Goddess.',
    'Base Attack Bonus': '+5: 5th level for a ranger or fighter, 7th for a cleric.',
    'Skills': 'Two of Climb, Knowledge (geography), Knowledge (nature), Knowledge (religion), Perform, Ride, Survival or Swim at 5 ranks: 5th level at the earliest.',
    'Feats': 'Martial Weapon Proficiency (starknife), one of Great Fortitude, Iron Will or Lightning Reflexes, and one of Acrobatic, Athletic, Endurance, Run or Self-Sufficient (Agile is a 3.5 feat; {{label:ask}} #{convert}): up to three feats.',
    'Special': 'Visit two sites sacred to Hidden Star Goddess at least 200 miles apart: a story goal to agree with your GM.',
}
ENTRY = dict(bab=5, ranks={'Survival': 5, 'Knowledge (geography)': 5},
             feats=['Martial Weapon Proficiency', 'Iron Will', 'Endurance'],
             other=['worship Hidden Star Goddess', 'visited two sites sacred to Hidden Star Goddess at least 200 miles apart'])

ROUTES = [
    dict(name='Ranger 5', how='Martial weapon proficiency covers the starknife and Endurance comes free at 3rd; Survival and Knowledge (geography) are class skills.', sequence=[['Ranger', 5]], free_feats=2),
    dict(name='Fighter 5', how='Martial weapon proficiency covers the starknife; with no spellcasting, you gain domain spell slots instead; Knowledge (geography) is cross-class.', sequence=[['Fighter', 5]], free_feats=1),
    dict(name='Cleric 7', how='BAB +5 only at 7th; spends a feat on starknife proficiency; casting never slows.', sequence=[['Cleric', 7]]),
]

FEATURES_INTRO = ('No new proficiencies. +1 level of spellcasting at all five levels; a character with no spellcasting class instead gains one domain '
                  'spell slot of each level up to the class level, from the deity\'s domains, cast as a cleric with Wisdom at caster level twice the class level. '
                  'The class skill list uses 3.5 skills: read Balance, Jump and Tumble as Acrobatics, Spot as Perception, and Concentration as no skill ({{label:ask}} #{convert}). '
                  'd8, 3/4 BAB, good Fortitude and Reflex, 4 + Int skills.')
FEATURES = '''
4 | Spells per Day | +1 level of spellcasting at all five levels, or domain slots if you had none. | db=Spells per Day
3 | Divine Luck | At 4th, add a luck bonus equal to your class level to an attack, skill check or save after rolling, Cha modifier times a day. | db=Divine Luck (Su)
3 | Swarm Form | At 5th, become a flying swarm of butterflies (40 ft., good) that nauseates and is immune to weapon damage, for a minute per use, level times a day. | db=Swarm Form (Su)
2 | Star Slinger | At 2nd, any starknife you use counts as returning. | db=Star Slinger (Ex)
2 | Landmark | One landmark per level: sense its direction as a standard action, and it counts one step more familiar for teleport. | db=Landmark (Su)
2 | Dream Link | At 3rd, a permanent telepathic bond with one willing creature after 4 hours' sleep nearby. | db=Dream Link (Sp)
1 | Longstrider | Longstrider once a day. | db=Longstrider (Sp)
1 | Efficient Sleep | At 2nd, +4 against sleep effects and rested after 4 hours. | db=Efficient Sleep (Su)
'''

FEEDERS = '''
3 | Ranger | Proficiency, Endurance and the skills come free; ranger casting keeps rising; favored enemy, favored terrain and combat style stall for five levels.
3 | Cleric | Casting never slows; BAB +5 delays entry to 8th; channel and domain powers stall.
2 | Fighter | Fastest BAB; domain slots give some casting; bonus feats stall.
'''

PATH_ROUTE = 'Ranger 5'
PATH = dict(
    name='Wandering starknife', rating=3, tags=['ranged', 'mobility'],
    pitch='A human ranger 5 who throws starknives, enters at 6th, takes all five spherewalker levels, and finishes as a ranger.',
    online='Online at 6th (landmark, longstrider); returning starknives at 7th; dream link at 8th; divine luck at 9th; swarm form at 10th.',
    round='Throw returning starknives with Rapid Shot, save divine luck for a missed attack or a failed save, and turn into a swarm to scout or escape.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 13, Dex 18 (16 + 2), Con 14, Int 10, Wis 14, Cha 12.'),
           ('Classes', 'Ranger 5, Spherewalker 5, ranger 10.'),
           ('Alignment', 'Any; agree with your GM what your faith needs.')],
    sequence=[['Ranger', 5], ['Spherewalker', 5], ['Ranger', 10]],
    multiclass='Ranger to 5, all five spherewalker levels, then ranger.',
    levels=[
        (1, 'Ranger 1: Point-Blank Shot, Iron Will (human).'),
        (2, 'Ranger 2: Rapid Shot (bonus) from combat style.'),
        (3, 'Ranger 3: Precise Shot; Endurance (bonus) from ranger.'),
        (5, 'Ranger 5: Weapon Focus (starknife). 5 ranks in Survival and Knowledge (geography).'),
        (6, 'Spherewalker 1: landmark, longstrider.'),
        (7, 'Spherewalker 2: Quick Draw. Efficient sleep, star slinger.'),
        (8, 'Spherewalker 3: dream link.'),
        (9, 'Spherewalker 4: Improved Critical (starknife). Divine luck.'),
        (10, 'Spherewalker 5: swarm form.'),
        (11, 'Ranger 6: Deadly Aim; Far Shot (bonus) from combat style.'),
        (13, 'Ranger 8: Toughness.'),
        (15, 'Ranger 10: Lightning Reflexes; Improved Precise Shot (bonus) from combat style.'),
        (17, 'Ranger 12: Great Fortitude.'),
        (19, 'Ranger 14: Dodge; Pinpoint Targeting (bonus) from combat style.'),
    ],
    items=[('Several +1 starknives', 'Returning from star slinger; Quick Draw lets you throw more than one a round.'),
           ('Belt of incredible dexterity', 'Attack, AC and Reflex.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Favored enemy, favored terrain and hunter\'s bond stall for five levels.',
          'Divine luck uses Charisma, a secondary score here.',
          'Starknives return only at the start of your next turn.'],
    eitr='Under EitR, Martial Weapon Proficiency is removed and Point-Blank Shot needs Precise Shot, so the 1st and 3rd-level picks swap; Weapon Focus and Improved Critical cover the starknife\'s group; Deadly Aim is removed.',
    ask=[1, 2],
    granted=['Martial Weapon Proficiency (starknife), from ranger weapon proficiencies'],
)

EITR_INTRO = ('EitR removes Martial Weapon Proficiency (an entry feat) and replaces it with Weapon Proficiency for a weapon group. Iron Will and Endurance '
              'stay. The sample build\'s ranged feats change as shown.')
EITR_EXTRA = [
    ['Point-Blank Shot and Precise Shot (sample 1st, 3rd)', 'Point-Blank Shot needs Precise Shot under EitR.', 'Take Precise Shot at 1st and Point-Blank Shot at 3rd ({{label:ask}} #{eitr}); Rapid Shot stays at 2nd (it needs Precise Shot, and a combat style feat ignores prerequisites anyway).', 'Table 1-1'],
    ['Deadly Aim (sample 11th)', 'Removed.', 'Take another feat, such as Clustered Shots.', 'App. II'],
]
EITR_NOT = ['Skill and BAB requirements', 'Class features']

ASK = [
    ('convert', 'Converting a 3.5-era class',
     'The class skill list uses 3.5 skills (Balance, Concentration, Jump, Spot, Tumble), and the explorer feat list names Agile, a 3.5 feat. Agree a conversion before play; '
     'this guide reads Balance, Jump and Tumble as Acrobatics and Spot as Perception, drops Concentration, and suggests Agile Maneuvers or no replacement for Agile.'),
    ('eitr', 'Spherewalker entry under EitR',
     'EitR removes Martial Weapon Proficiency but never mentions prestige classes. Agree whether Weapon Proficiency with the starknife\'s group meets starknife proficiency, '
     'and how a ranger orders Precise Shot and Point-Blank Shot.'),
]
TRAPS = [
    ['Swarm form lets you attack', 'A swarm cannot attack, though you can cast spells and nauseate creatures in your space.'],
    ['Divine luck is decided before the roll', 'You add it after rolling but before knowing if you succeeded.'],
    ['Star slinger makes starknives magic', 'Only returning; no enhancement or other properties.'],
    ['Domain slots for everyone', 'Only for a character with no spellcasting class; casters gain +1 level of spellcasting instead.'],
]
