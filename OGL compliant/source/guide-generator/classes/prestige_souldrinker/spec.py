"""Souldrinker: content. Rules from builder-ref text (Book of the Damned pg. 212; Horsemen of the Apocalypse pg. 34)."""

NAME, PACKAGE, VERSION, MOTIF = 'Souldrinker', 'prestige_souldrinker', '1.0', 'book'
TAGLINE = 'a short guide to the Souldrinker prestige class, the necromancer sworn to a Horseman of the Apocalypse, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Souldrinker is a d6, 1/2 BAB necromancer with good Will and 2 + Int skills, sworn to one of the Four Horsemen or a daemon '
        'harbinger. It keeps spellcasting at eight of ten levels and adds a cacodaemon familiar, enervation as a spell-like ability (two, four '
        'and then six times a day at character level), a soul pool filled by every negative level you inflict and spent to regain spell slots, '
        'craft items or block negative levels, your patron\'s three boons at 3rd, 6th and 9th, and immunities and at-will spell-like abilities '
        'from your Horseman. Entry needs a neutral evil caster with Fiendish Obedience, Great Fortitude, 7 ranks in Knowledge (arcana), (planes) '
        'and Spellcraft, Abyssal or Infernal, necromancy spells of two levels, and a past death or soul journey.')

GLANCE = [
    ('Role', 'Evil necromancer or cleric who drains life and turns negative levels into spell slots.'),
    ('Best way in', 'Wizard 7 (enter at 8th): all three skills are class skills, and 7 ranks set the pace.'),
    ('Strengths', 'Casting at 8 of 10 levels; free enervation up to six times a day; soul pool regains spell slots; patron boons years early; at-will spell-like abilities fed by the pool.'),
    ('Weaknesses', 'Neutral evil only; entry at 8th; loses two caster levels; daily obedience or lose the class; hard to raise from the dead; a past death or magic jar is required.'),
]
BOTTOM = ('A strong pick for a neutral evil wizard or cleric in an evil campaign: [[Enervation]] feeds the [[Soul Pool]], which buys back spell '
          'slots, and [[Daemonic Boon|boons]] come years early. Agree the patron and the soul-leaving requirement with your GM first.')

HOW = {
    'Alignment': 'Neutral evil only.',
    'Feats': 'Fiendish Obedience (Knowledge (religion) 3 ranks, worship a fiendish entity) and Great Fortitude: two feats.',
    'Skills': 'Knowledge (arcana), Knowledge (planes) and Spellcraft, 7 ranks each: 7th level at the earliest.',
    'Language': 'Abyssal or Infernal: an Intelligence bonus language or a rank of Linguistics.',
    'Spells': 'Cast necromancy spells of two different levels: 2nd-level spells, long before 7th for a full caster.',
    'Special': 'Worship one of the Four Horsemen or a daemon harbinger, and have died or had your soul leave your body (magic jar counts) ({{label:ask}} #{patron}).',
}
ENTRY = dict(ranks={'Knowledge (arcana)': 7, 'Knowledge (planes)': 7, 'Spellcraft': 7, 'Knowledge (religion)': 3}, spell={'any': 2},
             feats=['Fiendish Obedience', 'Great Fortitude'],
             other=['neutral evil alignment', 'speak Abyssal or Infernal', 'worship a Horseman or harbinger', 'died or left your body'])

ROUTES = [
    dict(name='Wizard 7', how='All three skills are class skills; necromancy at every level; your familiar becomes a cacodaemon.', sequence=[['Wizard', 7]]),
    dict(name='Cleric 7', how='All three skills are class skills; necromancy is easy; channel and domains stall.', sequence=[['Cleric', 7]]),
    dict(name='Witch 7', how='All three skills are class skills; the patron familiar is replaced by the cacodaemon.', sequence=[['Witch', 7]]),
    dict(name='Sorcerer 7', how='Knowledge (arcana) and Spellcraft are class skills, Knowledge (planes) cross-class.', sequence=[['Sorcerer', 7]]),
]

FEATURES_INTRO = ('Proficient with your patron\'s favored weapon. +1 level of spellcasting at levels 2 to 5 and 7 to 10 (not 1st or 6th). '
                  'd6, 1/2 BAB, good Will, 2 + Int skills.')
FEATURES = '''
5 | Enervation | At 2nd, enervation twice a day at character level; four times at 5th, six at 8th. | db=Enervation (Sp)
4 | Soul Pool | At 2nd, gain 1 soul point (up to class level) per negative level you inflict; spend them for 500 gp of crafting each, to regain a spell slot (2 per spell level), or to block a negative level. | db=Soul Pool (Su)
4 | Daemonic Boon | Your patron\'s three boons at 3rd, 6th and 9th instead of at 12, 16 and 20 Hit Dice; you choose evangelist, exalted or sentinel boons at 1st. | db=Daemonic Boon (Ex, Sp, or Su)
3 | Greater Oblivion | At 10th, an at-will spell-like ability by Horseman (plague storm, wither limb, blade barrier or quickened feast of ashes) for 3 soul points a use. | db=Greater Oblivion (Sp)
3 | Cacodaemon Familiar | A cacodaemon familiar (as Improved Familiar), replacing any familiar you had. | db=Cacodaemon Familiar (Ex)
2 | Oblivion | At 7th, an at-will spell-like ability by Horseman (contagion, vampiric touch, rage or bestow curse) for 1 soul point a use. | db=Oblivion (Sp)
2 | Lesser Oblivion | At 4th, an immunity by Horseman: disease; aging and Con damage; bleed and Str damage; or ingested and inhaled poison. | db=Lesser Oblivion (Su)
2 | Apocalyptic Vow | +3 on saves against death effects and negative energy; your patron claims your soul, and raising you needs a caster level check. | db=Apocalyptic Vow (Ex)
1 | Obedience | A cost: skip the daily obedience and lose the class\'s abilities, casting from it included. | db=Obedience (Ex)
'''

FEEDERS = '''
4 | Wizard | All skills fit; necromancy school and a familiar suit; casting loses two levels.
4 | Cleric | All skills fit; enervation adds ranged offense; channel and domains stall.
3 | Witch | All skills fit, but the cacodaemon devours your patron familiar, which holds your spells.
2 | Sorcerer | Knowledge (planes) is cross-class and necromancy spells known are few.
'''

PATH_ROUTE = 'Wizard 7'
PATH = dict(
    name='Drinker of souls', rating=4, tags=['casting', 'debuff'],
    pitch='A human necromancer wizard 7 who enters at 8th, takes all ten souldrinker levels, and finishes as a wizard.',
    online='Online at 8th (cacodaemon familiar); enervation and soul pool at 9th; first boon at 10th; second boon at 13th; oblivion at 14th; third boon at 16th; greater oblivion at 17th.',
    round='Enervation from the spell-like ability to drain foes and fill the soul pool; spend soul points to regain your best spent slot; cast as a wizard.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 18 (16 + 2), Wis 14, Cha 12.'),
           ('Classes', 'Wizard 7, Souldrinker 10, wizard 3.'),
           ('Alignment', 'Neutral evil.')],
    sequence=[['Wizard', 7], ['Souldrinker', 10], ['Wizard', 3]],
    multiclass='Wizard to 7, all ten souldrinker levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Great Fortitude, Spell Focus (necromancy) (human); Scribe Scroll (bonus) from wizard. Abyssal as a bonus language.'),
        (3, 'Wizard 3: Fiendish Obedience. 3 ranks in Knowledge (religion).'),
        (5, 'Wizard 5: Toughness; Extend Spell (bonus) from wizard.'),
        (7, 'Wizard 7: Greater Spell Focus (necromancy). 7 ranks each in Knowledge (arcana), Knowledge (planes) and Spellcraft.'),
        (8, 'Souldrinker 1: apocalyptic vow, cacodaemon familiar, obedience.'),
        (9, 'Souldrinker 2: Improved Initiative. Enervation 2/day, soul pool.'),
        (10, 'Souldrinker 3: daemonic boon 1.'),
        (11, 'Souldrinker 4: Spell Penetration. Lesser oblivion.'),
        (12, 'Souldrinker 5: enervation 4/day.'),
        (13, 'Souldrinker 6: Greater Spell Penetration. Daemonic boon 2.'),
        (14, 'Souldrinker 7: oblivion.'),
        (15, 'Souldrinker 8: Quicken Spell. Enervation 6/day.'),
        (16, 'Souldrinker 9: daemonic boon 3.'),
        (17, 'Souldrinker 10: Iron Will. Greater oblivion.'),
        (19, 'Wizard 9: Maximize Spell.'),
        (20, 'Wizard 10: Persistent Spell (bonus) from wizard.'),
    ],
    items=[('Headband of vast intelligence', 'Spell DCs and bonus spells.'),
           ('Rod of extend metamagic', 'Longer buffs and necromancy.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Two caster levels lost.',
          'Miss the obedience and lose the class.',
          'Neutral evil only, with a patron and a past death required.'],
    eitr='',
    ask=[1],
)

EITR_INTRO = ('Neither entry feat, Fiendish Obedience nor Great Fortitude, is removed or changed by EitR, so entry is the same. The sample build\'s '
              'caster feats read the same in EitR.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build']

ASK = [
    ('patron', 'Your patron, its boons and the soul-leaving requirement',
     'Entry needs worship of one of the Four Horsemen or a daemon harbinger, and a past death or soul journey (magic jar counts). The patron\'s obedience, boons and favored weapon are in Book of the Damned, outside the reference files. Agree them with your GM, and how your character meets the death or soul requirement.'),
]
TRAPS = [
    ['The cacodaemon is an extra familiar', 'It replaces (devours) any familiar you had.'],
    ['Soul points come from any negative level', 'Only negative levels you inflict on others, up to your class level stored.'],
    ['Daemonic boons give extra uses at 12, 16 and 20 Hit Dice', 'They only come earlier; no extra uses.'],
    ['Souldrinker levels add casting at every level', 'Not at 1st or 6th: eight of ten.'],
]
