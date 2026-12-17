"""Hidden Tarot Reader: content. Rules from classes/prestige.md (builder-ref text, Hidden Middle Sea World Guide)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Tarot Reader', 'prestige_harrower', '1.2', 'book'
PREVIOUS = '1.1 (fourth rules pass: bottom line gives the sorcerer entry level (7th))'
TAGLINE = 'a short guide to the Hidden Tarot Reader prestige class, the caster who reads fate in the Hidden Tarot deck, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden Tarot Reader keeps full spellcasting at all ten levels and draws three Hidden Tarot cards as it casts, class level times a day: each '
        'card of the right suit adds +1 to the save DC, +1 damage per die, +1 caster level, spell penetration, healing or AC. A daily '
        'group reading gives the party a +1 insight bonus for 24 hours, and a spirit deck of force cards hits foes. Entry needs 3rd-level '
        'spells, three divination spells, the Harrowed feat, two skills and a Hidden Tarot deck, so a bard enters at 8th.')

GLANCE = [
    ('Role', 'Full caster whose spells gain random boosts from Hidden Tarot cards.'),
    ('Best way in', 'Bard 7 (enter at 8th): 3rd-level spells at 7th; Perform and Knowledge (arcana) are class skills, and casting keeps going.'),
    ('Strengths', 'Every level adds spells per day; harrow casting can add +1 DC, +1 damage per die or +1 caster level per matching card; a daily party bonus; divination 1/day.'),
    ('Weaknesses', 'Boosts are random; harrow casting cannot be combined with metamagic; a [3.5e-era, reprinted] feat for entry; true neutral characters cannot enter.'),
]
BOTTOM = ('A solid pick for a bard or sorcerer with a strong alignment: enter at 8th as a bard or 7th as a sorcerer, keep every caster level, and add [[Hidden Tarot Casting]] '
          'to your best spells for extra DCs and damage. Its gains are random, so it suits players who enjoy the draw.')

HOW = {
    'Alignment': 'Not true neutral: chaotic, evil, good or lawful on at least one axis. Strong alignments match more cards.',
    'Feats': 'Harrowed [3.5e-era, reprinted]: one feat.',
    'Skills': 'Knowledge (arcana or religion) 5 ranks and Perform (any) 5 ranks: 5th level at the earliest.',
    'Special': 'Cast 3rd-level spells (bard 7, sorcerer or oracle 6, wizard 5) and know or prepare at least three divination spells; own a Hidden Tarot deck.',
}
ENTRY = dict(ranks={'Knowledge (arcana)': 5, 'Perform': 5}, feats=['Harrowed'],
             spell={'any': 3}, other=['not true neutral', 'three divination spells', 'owns a Hidden Tarot deck'])

ROUTES = [
    dict(name='Bard 7', how='3rd-level spells at 7th; Perform and both Knowledges are class skills; spells and performances keep going.', sequence=[['Bard', 7]]),
    dict(name='Sorcerer 6', how='3rd-level spells at 6th; Knowledge (arcana) is a class skill, Perform is not; Charisma suits spirit deck.', sequence=[['Sorcerer', 6]]),
    dict(name='Wizard 5', how='3rd-level spells at 5th; Knowledge (arcana) is a class skill, Perform is not; arcane school powers stall.', sequence=[['Wizard', 5]]),
    dict(name='Oracle 6', how='3rd-level spells at 6th; Knowledge (religion) is a class skill, Perform is not; revelations stall.', sequence=[['Oracle', 6]]),
]

FEATURES_INTRO = ('No new proficiencies. Spells: +1 level of a spellcasting class at every level, and harrowing joins all your spell lists '
                  'as a 3rd-level spell. d6, 1/2 BAB, good Will, 2 + Int skills.')
FEATURES = '''
4 | Hidden Tarot Casting | From 2nd, class level times a day, draw three Hidden Tarot cards as you cast a spell (adds a somatic and a focus component, not casting time). Cards of the suits you have towers for boost it; a card matching your alignment exactly counts twice. Cannot be combined with metamagic. | db=Hidden Tarot Casting (Su)
4 | Tower of Charisma | At 4th, +1 to the spell\'s save DC per Charisma card drawn. | db=Tower of Charisma (Su)
3 | Tower of Wisdom | At 9th, +1 caster level per Wisdom card drawn. | db=Tower of Wisdom (Su)
3 | Tower of Strength | At 3rd, a damaging spell deals +1 damage per die per Strength card drawn. | db=Tower of Strength (Su)
3 | Blessing of the Hidden Tarot | Once a day, a 10-minute reading for you and allies within 20 feet: +1 insight bonus for 24 hours by the most-drawn suit (attacks, AC, damage, skills, saves, or caster level and concentration checks). | db=Blessing of the Hidden Tarot (Su)
2 | Spirit Deck | At 5th, 1 + Cha times a day, a standard action: draw class level cards; each exact match deals 5 damage, partial 3, other 1, opposite 0, to one target within 30 feet. | db=Spirit Deck (Su)
2 | Divination | At 6th, divination once a day at your character level. | db=Divination (Sp)
2 | Reading the Signs | At 10th, draw an extra card and ignore one when harrow casting or using spirit deck or a magic deck (not a harrowing); every 1d4 rounds. | db=Reading the Signs (Ex)
2 | Tower of Intelligence | At 2nd, +1 on caster level checks against spell resistance per Intelligence card. | db=Tower of Intelligence (Su)
2 | Tower of Constitution | At 7th, heal 1d6 per Constitution card. | db=Tower of Constitution (Ex)
2 | Tower of Dexterity | At 8th, +1 on Reflex saves and to AC until your next turn per Dexterity card. | db=Tower of Dexterity (Su)
'''

FEEDERS = '''
4 | Bard | Perform and Knowledge are class skills; Charisma suits spirit deck; spells keep coming.
3 | Sorcerer | Charisma suits spirit deck; bloodline powers stall; Perform is cross-class.
3 | Wizard | Full casting; arcane school powers stall; Perform is cross-class.
3 | Oracle | Full casting; revelations stall; Perform is cross-class.
'''

PATH_ROUTE = 'Bard 7'
PATH = dict(
    name='Card-reading bard', rating=3, tags=['casting', 'support'],
    pitch='A human chaotic good bard 7 who enters at 8th, keeps every caster level, and adds Hidden Tarot cards to enchantments for higher DCs.',
    online='Online at 8th (blessing); harrow casting at 9th; tower of Charisma at 11th; spirit deck at 12th; divination at 13th; tower of Wisdom at 16th.',
    round='Start inspire courage; then cast your best enchantment with harrow casting for a chance at +1 to +3 DC.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 14, Wis 12, Cha 18 (16 + 2).'),
           ('Classes', 'Bard 7, Hidden Tarot Reader 10, bard 3.'),
           ('Alignment', 'Chaotic good (more exact matches than a partial alignment).')],
    sequence=[['Bard', 7], ['Hidden Tarot Reader', 10], ['Bard', 3]],
    multiclass='Bard to 7, all ten harrower levels, then bard.',
    levels=[
        (1, 'Bard 1: Harrowed, Spell Focus (enchantment) (human).'),
        (3, 'Bard 3: Improved Initiative.'),
        (5, 'Bard 5: Greater Spell Focus (enchantment). 5 ranks each in Knowledge (arcana) and Perform.'),
        (7, 'Bard 7: Spell Penetration. 3rd-level spells, including three divinations.'),
        (8, 'Hidden Tarot Reader 1: blessing of the Hidden Tarot.'),
        (9, 'Hidden Tarot Reader 2: Toughness. Hidden Tarot casting, tower of Intelligence.'),
        (10, 'Hidden Tarot Reader 3: tower of Strength.'),
        (11, 'Hidden Tarot Reader 4: Iron Will. Tower of Charisma.'),
        (12, 'Hidden Tarot Reader 5: spirit deck.'),
        (13, 'Hidden Tarot Reader 6: Greater Spell Penetration. Divination.'),
        (14, 'Hidden Tarot Reader 7: tower of Constitution.'),
        (15, 'Hidden Tarot Reader 8: Combat Casting. Tower of Dexterity.'),
        (16, 'Hidden Tarot Reader 9: tower of Wisdom.'),
        (17, 'Hidden Tarot Reader 10: Lightning Reflexes. Reading the signs.'),
        (19, 'Bard 9: Great Fortitude.'),
        (20, 'Bard 10: bard caster level 20; 6th-level bard spells.'),
    ],
    items=[('Headband of alluring charisma', 'Spells, DCs and spirit deck uses.'),
           ('Hidden Tarot deck', 'Required for entry and for every card feature.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Bardic performance stalls for ten levels.',
          'Every boost depends on the draw.',
          'No metamagic on harrow-cast spells.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not change the Harrowed feat or the spell requirement, so entry stays at 8th. Nothing in the sample build depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('deck', 'Hidden Tarot decks and how to draw',
     'The class needs a physical or simulated Hidden Tarot deck. Agree with your GM how draws are made at the table, so harrow casting does not slow play.'),
    ('known', 'Spells known for spontaneous casters',
     'The harrower\'s spells text grants new spells per day but, unlike most prestige classes, does not mention spells known. Agree with your GM whether a bard or sorcerer also gains spells known.'),
]
TRAPS = [
    ['Hidden Tarot casting uses every tower at once', 'Only towers you have reached; cards of other suits give nothing.'],
    ['Hidden Tarot casting works with metamagic', 'A spell cannot be affected by both.'],
    ['A neutral character counts every card as a match', 'True neutral cannot enter; neutral on one axis gets partial matches.'],
    ['Blessing of the Hidden Tarot stacks with itself', 'One reading a day; the bonus is an insight bonus by the most-drawn suit.'],
]
