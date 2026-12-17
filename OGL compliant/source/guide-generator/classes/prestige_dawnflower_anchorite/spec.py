"""Hidden Sun Goddess Anchorite: content. Rules from classes/prestige.md (builder-ref text, Paths of the Righteous)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Sun Goddess Anchorite', 'prestige_dawnflower_anchorite', '1.0', 'leaf'
TAGLINE = 'a short guide to the Hidden Sun Goddess Anchorite prestige class, the sun-blessed hermit who empowers allies, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Hidden Sun Goddess Anchorite is a divine caster who calls on the sun. It keeps nine of ten levels of casting, and its solar invocation gives '
        'you, and from 3rd level every ally within 30 feet, up to +3 on attacks and damage against evil creatures, and +1 to spell DCs against them. '
        'Credences add AC and Reflex, flaming weapons, or keep channel energy, domains, wild shape or blessings growing. It is a strong party buffer '
        'for a good-aligned cleric, druid or warpriest who adventures in daylight.')

GLANCE = [
    ('Role', 'Divine caster and party buffer against evil foes.'),
    ('Best way in', 'Cleric 5 (enter at 6th): 2nd-level spells at 3rd; the 5 Knowledge ranks set the timing. Druids, warpriests and inquisitors also enter at 6th.'),
    ('Strengths', 'Only one caster level lost; +1 to +3 attack and damage against evil for the whole party within 30 ft; +1 spell DC against evil; focused class feature keeps channel, domains or wild shape growing; sunbeam at 7th.'),
    ('Weaknesses', 'Only against evil foes, outdoors or in light, with a holy symbol or scimitar shown; limited rounds a day until later; neutral good and one god only.'),
]
BOTTOM = ('A strong pick for a neutral good cleric or druid whose party fights evil. Enter at 6th as a cleric 5, take focused class feature '
          'for channel energy early, and open fights with [[Solar Invocation]] so [[Bask in Radiance]] covers the whole party.')

HOW = {
    'Alignment': 'Neutral good.',
    'Deity': 'Must be a worshiper of Hidden Sun Goddess.',
    'Skills': 'Knowledge (nature) or Knowledge (religion), 5 ranks: 5th level at the earliest.',
    'Spells': 'Cast 2nd-level spells: cleric or druid 3rd, warpriest or inquisitor 4th.',
}
ENTRY = dict(ranks={'Knowledge (religion)': 5}, spell={'any': 2}, other=['neutral good', 'worships Hidden Sun Goddess'])

ROUTES = [
    dict(name='Cleric 5', how='Knowledge (religion) is a class skill; focused class feature keeps channel energy or domains growing. The standard route.', sequence=[['Cleric', 5]]),
    dict(name='Druid 5', how='Knowledge (nature) is a class skill; the companion shares the invocation bonus, and focused class feature keeps it growing.', sequence=[['Druid', 5]]),
    dict(name='Warpriest 5', how='Knowledge (religion) is a class skill; focused class feature keeps blessings and sacred weapon growing. Bonus feats stall.', sequence=[['Warpriest', 5]]),
    dict(name='Inquisitor 5', how='Both Knowledge skills are class skills; focused class feature keeps bane growing. Judgments stall.', sequence=[['Inquisitor', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. Spells per day: +1 level of a spellcasting class at 2nd to 10th, none at 1st. d8, 3/4 BAB, good Reflex and Will, '
                  '4 + Int skills.')
FEATURES = '''
5 | Bask in Radiance | At 3rd, any number of allies within 30 ft share your solar invocation bonuses while it lasts. | db=Bask in Radiance (Su)
4 | Solar Invocation | A standard action (move at 5th, swift at 10th) for 2 rounds per level + Cha a day: +1 attack and damage against evil (+2 at 5th, +3 at 9th) and +1 on spell and domain DCs against evil. Only in light outdoors, with a holy symbol or scimitar shown. | db=Solar Invocation (Su)
4 | Credence | At 2nd and every 2 levels: focused class feature (your levels count for channel, domain, wild shape, companion, blessings, bane and others), solar defense (bonus to AC and Reflex), solar weapons (flaming), divine light (indoors), extra rounds, Dervish Dance or Sunlight Summons. | db=Credence
3 | Sunbeam | At 7th, sunbeam once a day at your Hit Dice as caster level, twice at 10th. | db=Sunbeam (Sp)
3 | Hidden Sun Goddess Invocation | At 10th, once a day, a minute of invocation anywhere, with every bonus 1 higher and no rounds spent. | db=Hidden Sun Goddess Invocation (Su)
'''

FEEDERS = '''
4 | Cleric | Enters at 6th; focused class feature keeps channel energy or domains at full strength.
4 | Druid | Enters at 6th; companion and wild shape keep growing with two credences, and the companion shares the bonus.
4 | Warpriest | Enters at 6th; blessings and sacred weapon keep growing; fervor and bonus feats stall.
3 | Inquisitor | Enters at 6th; bane keeps growing; judgments stall.
2 | Oracle | Enters at 6th; revelations and mystery stall.
'''

PATH_ROUTE = 'Cleric 5'
PATH = dict(
    name='Sunlit healer', rating=4, tags=['support', 'casting'],
    pitch='A human cleric 5 who enters at 6th, lights up the whole party against evil, keeps channel energy at full strength, and finishes as a cleric.',
    online='Online at 6th (solar invocation); channel stays full at 7th; whole party at 8th; solar defense at 9th; sunbeam at 12th; swift invocation at 15th.',
    round='Invoke the sun (a move action from 10th), then cast or channel; every ally within 30 ft hits evil foes harder.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 12, Dex 13, Con 14, Int 10, Wis 18 (16 + 2), Cha 14.'),
           ('Classes', 'Cleric 5, Hidden Sun Goddess Anchorite 10, cleric 5.'),
           ('Alignment', 'Neutral good; worships Hidden Sun Goddess.')],
    sequence=[['Cleric', 5], ['Hidden Sun Goddess Anchorite', 10], ['Cleric', 5]],
    multiclass='Cleric to 5, all ten anchorite levels, then cleric.',
    levels=[
        (1, 'Cleric 1: Selective Channeling, Improved Initiative (human).'),
        (3, 'Cleric 3: Extra Channel.'),
        (5, 'Cleric 5: Quick Channel. 5 ranks of Knowledge (religion).'),
        (6, 'Hidden Sun Goddess Anchorite 1: solar invocation.'),
        (7, 'Hidden Sun Goddess Anchorite 2: Toughness. Credence: focused class feature (channel energy).'),
        (8, 'Hidden Sun Goddess Anchorite 3: bask in radiance.'),
        (9, 'Hidden Sun Goddess Anchorite 4: Extend Spell. Credence: solar defense.'),
        (11, 'Hidden Sun Goddess Anchorite 6: Quicken Spell. Credence: focused class feature (domain).'),
        (12, 'Hidden Sun Goddess Anchorite 7: sunbeam.'),
        (13, 'Hidden Sun Goddess Anchorite 8: Improved Channel. Credence: extra invocations.'),
        (15, 'Hidden Sun Goddess Anchorite 10: Persistent Spell. Credence: solar defense (allies); Hidden Sun Goddess invocation.'),
        (17, 'Cleric 7: Spell Penetration.'),
        (19, 'Cleric 9: Greater Spell Penetration.'),
        (20, 'Cleric 10: caster level 19; 9th-level divine spells.'),
    ],
    items=[('Headband of inspired wisdom', 'Spells and DCs.'),
           ('Cloak of resistance', 'Saves while you keep the party lit.'),
           ('Phylactery of positive channeling', 'Stronger channel energy.')],
    weak=['Only against evil foes, and only in light.',
          'Invocation rounds are limited until extra invocations.',
          'One caster level lost.'],
    eitr='',  # nothing depends on EitR: the path page says 'No change' and the EitR table leaves the path out
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the Hidden Sun Goddess Anchorite: no entry requirement is a feat. No class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('light', 'Where solar invocation works',
     'It works outdoors in dim, normal or bright light, with a holy symbol or any scimitar shown; divine light extends it indoors. Agree how often your campaign is outdoors or lit.'),
    ('focused', 'Focused class feature',
     'Focused class feature adds your levels to "one class of his choice" for one listed feature. Agree which features count, such as channel energy from two classes.'),
]
TRAPS = [
    ['Solar invocation works anywhere', 'Only outdoors in light, with a holy symbol or scimitar shown, until you take divine light.'],
    ['The bonus applies against all foes', 'Only against evil creatures.'],
    ['Allies share it from 1st', 'Bask in radiance comes at 3rd.'],
    ['Focused class feature covers everything', 'One chosen feature each time, at most twice.'],
]
