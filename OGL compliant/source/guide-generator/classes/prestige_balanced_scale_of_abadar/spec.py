"""Balanced Scale of Hidden Coin God: content. Rules from classes/prestige.md (builder-ref text, Dark Markets: A Guide to Hidden Trade City; D&D 3.5-era)."""

NAME, PACKAGE, VERSION, MOTIF = 'Balanced Scale of Hidden Coin God', 'prestige_balanced_scale_of_abadar', '1.1', 'book'
TAGLINE = 'a short guide to the balanced scale of Hidden Coin God prestige class, the treasure-hunting priest, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 2

LEAD = ('[3.5e-era] The balanced scale of Hidden Coin God is a six-level class for divine casters of Hidden Coin God who hunt treasure in ruins: it opens magically '
        'locked doors, appraises fast, turns a sack into a bag of holding, borrows perfect items from the First Vault, and escapes through it. It was '
        'written before the MathFinder RPG and uses 3.5 skills (Open Lock, Search, Concentration, Gather Information), so your GM must convert it '
        '({{label:ask}} #{convert}).')

GLANCE = [
    ('Role', 'Divine caster and treasure hunter: locks, wards, hauling loot and a daily escape.'),
    ('Best way in', 'Cleric 5 (enter at 6th): 3rd-level divine spells at 5th, with Appraise and the lock skill bought as needed.'),
    ('Strengths', 'Only six levels, with five of them advancing casting; a free bag of holding every day; borrow any non-magical item (magic items from 5th) once a week; dimension door or word of recall once a day.'),
    ('Weaknesses', '3.5-era rules that need conversion; spells per day skip 1st, but caster level rises at all six levels; d6 and 1/2 BAB; most features are utility, not combat.'),
]
BOTTOM = ('A fun short detour for a cleric of Hidden Coin God in a ruin-delving campaign, once your GM converts the skills. Enter at 6th as a cleric 5; '
          '[[Access the Vault]] and [[Vault Jump]] are the reasons to take it.')

HOW = {
    'Deity': 'Hidden Coin God: a story requirement to agree with your GM.',
    'Skills': 'Appraise 4 and Open Lock 4 ranks. Open Lock is not a MathFinder skill; the usual conversion is Disable Device ({{label:ask}} #{convert}).',
    'Spellcasting': 'Able to cast 3rd-level divine spells: cleric 5th, oracle 6th, warpriest or inquisitor 7th.',
}
ENTRY = dict(ranks={'Appraise': 4, 'Disable Device': 4}, spell={'divine': 3}, other=['worships Hidden Coin God'])

ROUTES = [
    dict(name='Cleric 5', how='3rd-level spells at 5th. The standard route.', sequence=[['Cleric', 5]]),
    dict(name='Oracle 6', how='3rd-level spells at 6th; Appraise and Disable Device are cross-class.', sequence=[['Oracle', 6]]),
    dict(name='Inquisitor 7', how='3rd-level spells at 7th; good skills, though Appraise and Disable Device are cross-class.', sequence=[['Inquisitor', 7]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. Spellcasting: +1 level of a divine spellcasting class at 2nd to 6th; none at 1st. Caster level adds your full class level, so it rises at all six levels. '
                  'Eloquent bargainer (4th): +2 on Diplomacy (and the old Gather Information) when you bribe, and +2 sacred on Charisma checks to compel planar-bound creatures.')
FEATURES = '''
4 | Access the Vault | At 3rd, once a week, borrow a perfect non-magical item worth up to 500 gp per divine caster level for a minute per level; magic items from 5th. Selling them is frowned on by your church. | db=Access the Vault (Su)
4 | Vault Jump | At 6th, once a day, dimension door to a place you have been, or word of recall to the nearest temple of Hidden Coin God; you arrive 1d4+1 rounds later and may be nauseated. | db=Vault Jump (Sp)
3 | Bottomless Bag | At 3rd, once a day, a sack becomes a bag of holding type II for an hour per level (type III, or two type II, at 6th). | db=Bottomless Bag (Su)
3 | Bypass Ward | +2 sacred on the lock skill; pick arcane-locked doors at +10 DC; disable a magical trap such as glyph of warding for a minute. | db=Bypass Ward (Ex)
2 | Appraising Eye | At 2nd, +2 sacred on Appraise, and appraise in a full-round action at -10. | db=Appraising Eye (Ex)
'''

FEEDERS = '''
3 | Cleric | Fastest entry; domains and channel stall for six levels.
2 | Inquisitor | Good skills, but enters at 8th.
2 | Oracle | Enters at 7th; lock and Appraise ranks are cross-class.
'''

PATH_ROUTE = 'Cleric 5'
PATH = dict(
    name='Vault-keeper', rating=2, tags=['casting', 'utility'],
    pitch='A human cleric 5 who enters at 6th, takes all six levels, and finishes as a cleric.',
    online='Online at 6th (bypass ward); bottomless bag and the Vault at 8th; magic items from the Vault at 10th; vault jump at 11th.',
    round='Cast as a cleric; out of combat, open sealed doors, borrow the tool you need from the Vault, and haul treasure in the bottomless bag.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 12, Dex 12, Con 14, Int 12, Wis 19 (17 + 2), Cha 11.'),
           ('Classes', 'Cleric 5, balanced scale of Hidden Coin God 6, cleric 9.'),
           ('Gear', 'Masterwork thieves\' tools, a breastplate and a crossbow.')],
    sequence=[['Cleric', 5], ['Balanced Scale of Hidden Coin God', 6], ['Cleric', 9]],
    multiclass='Cleric to 5, all six balanced scale levels, then cleric.',
    levels=[
        (1, 'Cleric 1: Improved Initiative, Toughness (human).'),
        (3, 'Cleric 3: Extra Channel.'),
        (5, 'Cleric 5: Spell Focus (conjuration). Four ranks each in Appraise and Disable Device.'),
        (6, 'Balanced scale 1: bypass ward.'),
        (7, 'Balanced scale 2: Augment Summoning.'),
        (9, 'Balanced scale 4: Iron Will.'),
        (11, 'Balanced scale 6: Quicken Spell. Vault jump.'),
        (13, 'Cleric 7: Spell Penetration.'),
        (15, 'Cleric 9: Greater Spell Penetration.'),
        (17, 'Cleric 11: Extend Spell.'),
        (19, 'Cleric 13: Persistent Spell.'),
    ],
    items=[('Masterwork thieves\' tools', 'For the lock and trap checks.'),
           ('Headband of inspired wisdom', 'Spells and save DCs.'),
           ('Handy haversack', 'For when the bottomless bag runs out.')],
    weak=['Needs a GM conversion before play.',
          'No new spells per day at 1st (caster level still rises).',
          'Little that helps in a fight.'],
    eitr='',  # nothing depends on EitR: the path page says 'No change' and the EitR table leaves the path out
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the balanced scale: it has no feat requirements, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('convert', 'Converting a 3.5-era class',
     'The class uses 3.5 skills. Agree a conversion before play; the usual one is Open Lock and its bonuses to Disable Device, Search to Perception, '
     'Gather Information to Diplomacy, and Concentration dropped from the class skills.'),
    ('vault', 'Borrowing from the First Vault',
     'Items from the Vault are obviously perfect and radiate magic, vanish after a minute per level, and selling them can cost you access until you atone. '
     'Agree how your GM will handle the 1% chance an item is already borrowed.'),
]
TRAPS = [
    ['Access the Vault works every day', 'Once a week.'],
    ['Vault items can be kept or sold', 'They return after a minute per class level; consumables vanish when used.'],
    ['Vault jump is instant', 'You arrive 1d4+1 rounds later and are nauseated for 1d4+1 rounds unless you make a DC 15 Fortitude save.'],
    ['The 1st level advances casting', 'Casting advances only at 2nd to 6th.'],
]
