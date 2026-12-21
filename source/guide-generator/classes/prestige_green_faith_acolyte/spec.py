"""Green Faith Acolyte: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Green Faith Acolyte', 'prestige_green_faith_acolyte', '1.2', 'book'
PREVIOUS = '1.1 (fourth rules pass: 15th-level row names companion bond +6 and wild link +6)'
TAGLINE = 'a short guide to the Green Faith Acolyte prestige class, the druid who rises through the Green Faith, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Green Faith Acolyte keeps full divine casting at all ten levels and keeps a druid\'s animal companion and wild shape '
        'growing at six of ten levels. It adds extra healing and damage against animals, fey and plants, free Empower Spell against '
        'undead and Sickening Spell against aberrations, poison immunity, and at 10th ten extra spell levels a day. The catch: '
        'reaching 9th and 10th needs the titles of Archdruid and Great Druid, won in contests your GM sets.')

GLANCE = [
    ('Role', 'Druid who keeps casting at full speed and climbs the Green Faith\'s ranks.'),
    ('Best way in', 'Druid 5 (enter at 6th): 3rd-level divine spells and all three skills by 5th.'),
    ('Strengths', 'No caster levels lost; companion and wild shape keep most of their growth; spells against undead are empowered free from 7th; poison immunity at 6th; +10 spell levels a day at 10th.'),
    ('Weaknesses', 'Companion and wild shape fall four levels behind a straight druid; levels 9 and 10 need contested titles; a [3.5e-era, reprinted] regional feat for entry; neutral only.'),
]
BOTTOM = ('A good pick for a druid in a campaign that touches the Green Faith: enter at 6th, keep full casting, and from 7th turn every '
          'damaging spell against undead into an empowered one with [[Blighter of Abominations]]. Agree early how your GM handles '
          'the Archdruid and Great Druid contests.')

HOW = {
    'Alignment': 'Any neutral (neutral on at least one axis).',
    'Feats': 'Green Faith Acolyte [3.5e-era, reprinted] (needs to be a follower of the Green Faith): one feat.',
    'Skills': 'Handle Animal, Knowledge (nature) and Survival, 5 ranks each: 5th level at the earliest.',
    'Spells': 'Cast 3rd-level divine spells: druid, cleric or shaman 5; hunter 7.',
}
ENTRY = dict(ranks={'Handle Animal': 5, 'Knowledge (nature)': 5, 'Survival': 5}, feats=['Green Faith Acolyte'], spell={'divine': 3},
             other=['any neutral alignment', 'a follower of the Green Faith'])

ROUTES = [
    dict(name='Druid 5', how='All three skills are class skills; companion and wild shape keep growing.', sequence=[['Druid', 5]]),
    dict(name='Shaman 5', how='All three skills are class skills; spirit and hexes stall; this class grants a companion at half its level.', sequence=[['Shaman', 5]]),
    dict(name='Hunter 7', how='All three skills are class skills; the companion keeps growing; 3rd-level spells at 7th.', sequence=[['Hunter', 7]]),
]

FEATURES_INTRO = ('No new proficiencies. Spells per day: +1 level of a divine spellcasting class at every level, so no caster levels '
                  'are lost. Archdruid (8th) and Great Druid (9th): titles won or lost in formal contests; you must hold Archdruid to take '
                  '9th level and Great Druid to take 10th. Longevity and timeless body at 10th: maximum age +20% and no aging penalties. '
                  'd8, 3/4 BAB, good Will, 4 + Int skills.')
FEATURES = '''
4 | Blighter of Abominations | At 7th, your divine spells that harm undead are empowered, and those that affect aberrations are sickening, with no change in casting time or level. | db=Blighter of Abominations (Su)
4 | Grand Druid | At 10th, holding the title, prepare (or cast) 10 extra spell levels of divine spells a day. | db=Grand Druid (Su)
3 | Companion Bond | +1 effective druid level for your animal companion at 1st, 3rd, 5th, 7th, 9th and 10th (+6 by 10th); with no companion you gain one at half class level. | db=Companion Bond (Ex)
3 | Wild Link | +1 effective druid level for wild shape at 2nd, 4th, 6th, 8th, 9th and 10th; with no wild shape you gain a 4th-level druid\'s at +4. | db=Wild Link (Su)
2 | Venom Immunity | At 6th, immune to all poisons. | db=Venom Immunity (Ex)
2 | Power over Nature | At 4th, your divine spells that damage or heal animals, fey or plants deal or heal extra hit points equal to the spell\'s level. | db=Power over Nature (Su)
2 | Hibernate | At 3rd, suspended animation for up to a week per class level; a week or more heals you as heal and restoration. | db=Hibernate (Su)
1 | Animal Covenant | At 5th, exclude a few animals (Wis or Cha modifier) from your area spells. | db=Animal Covenant (Su)
1 | Wild Empathy | As the druid\'s; class levels stack. | db=Wild Empathy (Ex)
'''

FEEDERS = '''
4 | Druid | All three skills; companion and wild shape keep most of their growth; spells at full speed.
3 | Hunter | The companion keeps growing; enters at 8th, and animal focus stalls.
2 | Shaman | Enters at 6th; gains a companion; spirit and hexes stall.
'''

PATH_ROUTE = 'Druid 5'
PATH = dict(
    name='Green Faith warden', rating=3, tags=['casting', 'companion'],
    pitch='A human neutral druid 5 who enters at 6th, keeps every caster level, and empowers spells against undead from 12th.',
    online='Online at 6th; power over nature at 9th; poison immunity at 11th; blighter of abominations at 12th; Archdruid at 13th; Grand Druid at 15th.',
    round='Summon or cast your best spell; against undead, your damaging spells are empowered for free.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 13, Dex 14, Con 14, Int 10, Wis 18 (16 + 2), Cha 12.'),
           ('Classes', 'Druid 5, Green Faith Acolyte 10, druid 5.'),
           ('Alignment', 'Neutral (any neutral); a follower of the Green Faith.')],
    sequence=[['Druid', 5], ['Green Faith Acolyte', 10], ['Druid', 5]],
    multiclass='Druid to 5, all ten acolyte levels, then druid.',
    levels=[
        (1, 'Druid 1: Green Faith Acolyte, Spell Focus (conjuration) (human).'),
        (3, 'Druid 3: Augment Summoning.'),
        (5, 'Druid 5: Natural Spell. 5 ranks each in Handle Animal, Knowledge (nature) and Survival.'),
        (6, 'Green Faith Acolyte 1: companion bond +1, wild empathy.'),
        (7, 'Green Faith Acolyte 2: Superior Summoning. Wild link +1.'),
        (8, 'Green Faith Acolyte 3: companion bond +2, hibernate.'),
        (9, 'Green Faith Acolyte 4: Extend Spell. Power over nature, wild link +2.'),
        (10, 'Green Faith Acolyte 5: animal covenant, companion bond +3.'),
        (11, 'Green Faith Acolyte 6: Quicken Spell. Venom immunity, wild link +3.'),
        (12, 'Green Faith Acolyte 7: blighter of abominations, companion bond +4.'),
        (13, 'Green Faith Acolyte 8: Spell Penetration. Archdruid (Ask Your GM #1), wild link +4.'),
        (14, 'Green Faith Acolyte 9: Great Druid (Ask Your GM #1), companion bond +5, wild link +5.'),
        (15, 'Green Faith Acolyte 10: Greater Spell Penetration. Grand Druid, longevity, timeless body, companion bond +6, wild link +6.'),
        (17, 'Druid 7: Persistent Spell.'),
        (19, 'Druid 9: Toughness.'),
        (20, 'Druid 10: caster level 20; 9th-level divine spells.'),
    ],
    items=[('Headband of inspired wisdom', 'Spells and DCs.'),
           ('Metamagic rod of extend', 'Longer buffs without higher slots.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Companion and wild shape trail a straight druid by four levels.',
          'Losing a title contest can stop your progress at 8th or 9th.',
          'The entry feat only helps spells that harm or help plants.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not change the Green Faith Acolyte feat, so entry stays at 6th. The sample build\'s summoning feats are '
              'unchanged too; nothing in it depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('titles', 'Winning Archdruid and Great Druid',
     'You must hold the title of Archdruid to take 9th level and Great Druid to take 10th, won by a vacancy or by besting the holder in a formal contest. Agree with your GM how these contests work in your campaign, or whether a vacancy is likely.'),
    ('faith', 'Following the Green Faith',
     'The entry feat needs you to be a follower of the Green Faith, a regional faith in the Hidden Middle Sea setting. Agree with your GM what that means for your character.'),
]
TRAPS = [
    ['Companion link at 7th is a different feature', 'It is companion bond +4; the table misnames it. Companion bond and wild link each reach +6 by 10th.'],
    ['Blighter of abominations empowers every spell', 'Only divine spells that harm undead (empowered) or affect aberrations (sickening).'],
    ['You can take 9th level without the Archdruid title', 'You must hold Archdruid to take 9th, and Great Druid to take 10th.'],
    ['Grand Druid gives ten extra spells', 'Ten extra spell levels a day, from levels you can already cast.'],
]
