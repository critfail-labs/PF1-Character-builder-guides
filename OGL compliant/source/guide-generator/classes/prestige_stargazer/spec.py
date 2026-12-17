"""Stargazer: content. Rules from builder-ref text (Paths of the Righteous pg. 30)."""

NAME, PACKAGE, VERSION, MOTIF = 'Stargazer', 'prestige_stargazer', '1.0', 'book'
TAGLINE = 'a short guide to the Stargazer prestige class, the caster who draws power from the constellations, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Stargazer is a d6, 1/2 BAB caster with good Reflex and Will and 4 + Int skills that keeps spellcasting at all ten levels. It adds a '
        'familiar, two witch hexes (stargazer levels stack with witch levels for hex effects, and heavens shaman hexes join the witch list), the '
        'Stars subdomain at 3rd (stacking with cleric levels), the heavens oracle\'s coat of many stars and star chart revelations at 5th and 7th, '
        'and five sidereal arcana, constellation boons from cold resistance and darkvision to +2 initiative, healing, speed or a starlight steed. '
        'Entry needs a worshipper of Pulura who casts 3rd-level spells, with Knowledge (geography) 5, Knowledge (planes) 5 and Survival 3.')

GLANCE = [
    ('Role', 'Witch, wizard, cleric or oracle who worships Pulura and wants extra hexes, revelations and constellation boons without losing casting.'),
    ('Best way in', 'Witch 5 or wizard 5 (enter at 6th): 3rd-level spells at 5th and the skill ranks fit by then.'),
    ('Strengths', 'Casting at all 10 levels; hexes that stack with witch levels; a subdomain and two revelations; five sidereal arcana of your choice; stars\' dance lets you swap them at 10th.'),
    ('Weaknesses', 'd6 and 1/2 BAB; the base class\'s own features (hexes, arcane school, domains, revelations) stop rising; many arcana only work against demons.'),
]
BOTTOM = ('A strong pick for a witch who worships Pulura: casting never slows, [[Mystery Magic]] hexes stack with witch levels, and '
          '[[Sidereal Arcana]] gives five useful boons. Wizards and clerics gain a little less but lose nothing in casting.')

HOW = {
    'Alignment': 'Neutral good, chaotic good or chaotic neutral.',
    'Deity': 'Worship Pulura.',
    'Skills': 'Knowledge (geography) 5, Knowledge (planes) 5 and Survival 3 ranks: 5th level at the earliest.',
    'Spells': 'Cast 3rd-level spells: witch, wizard or cleric 5, oracle 6.',
}
ENTRY = dict(ranks={'Knowledge (geography)': 5, 'Knowledge (planes)': 5, 'Survival': 3}, spell={'any': 3},
             other=['neutral good, chaotic good or chaotic neutral', 'worship Pulura'])

ROUTES = [
    dict(name='Witch 5', how='Hexes from the stargazer stack with your witch levels; Knowledge (planes) is a class skill, Knowledge (geography) and Survival cross-class.', sequence=[['Witch', 5]]),
    dict(name='Wizard 5', how='All Knowledge skills are class skills; hexes count from stargazer levels alone.', sequence=[['Wizard', 5]]),
    dict(name='Cleric 5', how='The Stars subdomain stacks with your cleric levels; Knowledge (geography) and Survival are cross-class.', sequence=[['Cleric', 5]]),
    dict(name='Oracle 6', how='3rd-level spells only at 6th; your oracle levels stack for the coat of many stars and star chart revelations.', sequence=[['Oracle', 6]]),
]

FEATURES_INTRO = ('No new proficiencies. +1 level of existing spellcasting at all ten levels. Subdomain spells join your class list if needed; '
                  'if you are not a cleric, each can be cast only once a day unless you use the subdomain\'s stars are right ability. '
                  'd6, 1/2 BAB, good Reflex and Will, 4 + Int skills.')
FEATURES = '''
4 | Mystery Magic | A witch hex at 1st and 9th (levels stack with witch for hex effects; heavens shaman hexes join the witch list); the Stars subdomain at 3rd (stacks with cleric levels); coat of many stars at 5th and star chart at 7th (stack with oracle and cleric levels). | db=Mystery Magic (Ex)
4 | Sidereal Arcana | At 2nd, 4th, 6th, 8th and 10th, one constellation boon: The Stargazer (+2 initiative, never flat-footed before acting), The Wagon (+10 ft. speed), The Mother (more healing), The Rider (starlight steed with sanctuary), The Bridge (cold resistance 5, darkvision 30 ft.) and more. | db=Sidereal Arcana (Su or Sp)
2 | Guiding Light | A familiar, with your stargazer level as your wizard level. | db=Guiding Light (Su)
2 | Stars' Dance | At 10th, once a day, swap one sidereal arcana for another. | db=Stars’ Dance (Ex)
'''

FEEDERS = '''
4 | Witch | Hexes stack with witch levels and casting never slows; witch hexes from levels stall.
3 | Wizard | Casting never slows; the arcane school stalls; hexes and a subdomain are new tools.
3 | Cleric | The subdomain stacks and casting never slows; channel energy stops rising.
3 | Oracle | Revelations stack with oracle levels; 3rd-level spells delay entry to 7th.
'''

PATH_ROUTE = 'Witch 5'
PATH = dict(
    name='Witch of the Cosmic Caravan', rating=4, tags=['casting', 'debuff'],
    pitch='A human witch 5 who enters at 6th, takes all ten stargazer levels without losing a caster level, and finishes as a witch.',
    online='Online at 6th (familiar, hex); first arcana at 7th; Stars subdomain at 8th; coat of many stars at 10th; star chart at 12th; second hex at 14th; stars\' dance at 15th.',
    round='Open with slumber or evil eye (hex DCs as a witch of full level), cast control spells, and lean on The Stargazer arcana to act first.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 15, Int 18 (16 + 2), Wis 14, Cha 10.'),
           ('Classes', 'Witch 5, Stargazer 10, witch 5.'),
           ('Alignment', 'Neutral good, chaotic good or chaotic neutral.')],
    sequence=[['Witch', 5], ['Stargazer', 10], ['Witch', 5]],
    multiclass='Witch to 5, all ten stargazer levels, then witch.',
    levels=[
        (1, 'Witch 1: Extra Hex, Improved Initiative (human). Slumber, evil eye (hexes).'),
        (2, 'Witch 2: misfortune (hex).'),
        (3, 'Witch 3: Spell Focus (enchantment).'),
        (4, 'Witch 4: cackle (hex).'),
        (5, 'Witch 5: Toughness. 5 ranks in Knowledge (geography) and Knowledge (planes), 3 in Survival.'),
        (6, 'Stargazer 1: guiding light, fortune (hex).'),
        (7, 'Stargazer 2: Spell Penetration. The Stargazer (arcana).'),
        (8, 'Stargazer 3: Stars subdomain.'),
        (9, 'Stargazer 4: Extend Spell. The Wagon (arcana).'),
        (10, 'Stargazer 5: coat of many stars.'),
        (11, 'Stargazer 6: Greater Spell Focus (enchantment). The Bridge (arcana).'),
        (12, 'Stargazer 7: star chart.'),
        (13, 'Stargazer 8: Quicken Spell. The Follower (arcana).'),
        (14, 'Stargazer 9: flight (hex).'),
        (15, 'Stargazer 10: Greater Spell Penetration. The Daughter (arcana), stars\' dance.'),
        (16, 'Witch 6: tongues (hex).'),
        (17, 'Witch 7: Iron Will.'),
        (19, 'Witch 9: Lightning Reflexes.'),
    ],
    items=[('Headband of vast intelligence', 'Spell and hex DCs.'),
           ('Cloak of resistance', 'Saves.'),
           ('Pearl of power', 'Extra slots.')],
    weak=['d6 and 1/2 BAB.',
          'Witch hexes from levels stall for ten levels.',
          'Some arcana only work against demons.'],
    eitr='',
    ask=[1],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry. The sample build\'s caster feats read the same in EitR.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build']

ASK = [
    ('familiar', 'Guiding light with a witch\'s familiar',
     'Guiding light grants a familiar with your stargazer level as your wizard level, but does not say it stacks with a witch\'s or wizard\'s familiar levels. '
     'Agree whether a witch keeps one familiar with stacked levels (as this guide assumes) or gains a second one.'),
]
TRAPS = [
    ['Stargazer levels stack for every witch feature', 'Only for hex effects; they do not grant new hexes beyond the two at 1st and 9th.'],
    ['Subdomain spells are free extra slots', 'If you are not a cleric, each can be cast only once a day unless you use stars are right.'],
    ['Sidereal arcana choices are permanent forever', 'At 10th, stars\' dance lets you swap one each day.'],
    ['Stargazer levels lose casting', 'No: casting rises at all ten levels.'],
]
