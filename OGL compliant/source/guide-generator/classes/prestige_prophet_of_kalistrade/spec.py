"""Prophet of Hidden Prophet of Wealth: content. Rules from builder-ref text (Paths of Prestige pg. 42)."""

NAME, PACKAGE, VERSION, MOTIF = 'Prophet of Hidden Prophet of Wealth', 'prestige_prophet_of_kalistrade', '1.0', 'book'
TAGLINE = 'a short guide to the Prophet of Hidden Prophet of Wealth prestige class, the merchant mystic who pays for his spells in gold, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 2

LEAD = ('The Prophet of Hidden Prophet of Wealth is a d8, 3/4 BAB merchant-mystic with good Will and 4 + Int skills. It does not advance your old '
        'spellcasting: instead it has its own small list of spontaneous arcane divination and enchantment spells (Charisma, 1st to 4th level). '
        'Its real features spend money: wear costly jewelry for a dodge and morale bonus, burn gold to cast extra spells, buy spellcasting '
        'and planar allies at half price, and shop as if every town were bigger. Entry needs a lawful neutral alignment, 5 ranks in '
        'Knowledge (local) and Profession (merchant), 2 in Sense Motive, and the Prophecies of Hidden Prophet of Wealth.')

GLANCE = [
    ('Role', 'A lawful neutral face or rogue who wants a little enchantment and divination magic and a lot of shopping power.'),
    ('Best way in', 'Rogue 5 or bard 5 (enter at 6th): all three skills are class skills.'),
    ('Strengths', 'Auspicious display (+1 to +4 dodge AC and saves); spells bought with gold; half-price spellcasting services and planar allies; bigger purchase limits in every town.'),
    ('Weaknesses', 'Your old class stops for ten levels; its own casting tops out at 4th-level spells; the jewelry and purchased spells eat your wealth; strict vows.'),
]
BOTTOM = ('A flavour pick for a lawful neutral merchant in a campaign with lots of shopping. Its own casting is small, so a full '
          'caster loses too much; a rogue or investigator who wants [[Auspicious Display]] and a few charms loses less.')

SPELLCASTING = ('Its own: spontaneous arcane divination and enchantment spells from the sorcerer/wizard list (Charisma), 1st to 4th level, '
                'plus a few added spells. It does not advance another class\'s casting.')

HOW = {
    'Alignment': 'Lawful neutral only.',
    'Skills': 'Knowledge (local) 5 ranks, Profession (merchant) 5 ranks and Sense Motive 2 ranks: 12 ranks, 5th level at the earliest.',
    'Special': 'Follow the Prophecies of Hidden Prophet of Wealth, including their dietary and sexual rules ({{label:ask}} #{vows}).',
}
ENTRY = dict(ranks={'Knowledge (local)': 5, 'Profession (merchant)': 5, 'Sense Motive': 2},
             other=['lawful neutral alignment', 'follow the Prophecies of Hidden Prophet of Wealth'])

ROUTES = [
    dict(name='Rogue 5', how='All three skills are class skills; sneak attack and talents stall.', sequence=[['Rogue', 5]]),
    dict(name='Bard 5', how='All three skills are class skills; Charisma suits the prophet\'s spells, but bard casting stalls.', sequence=[['Bard', 5]]),
    dict(name='Investigator 5', how='All three skills are class skills; inspiration and extracts stall.', sequence=[['Investigator', 5]]),
    dict(name='Sorcerer 5', how='Profession is a class skill, the other two cross-class; sorcerer casting stalls.', sequence=[['Sorcerer', 5]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. Spells: its own spontaneous arcane divination and enchantment spells (see At a Glance); '
                  'at 2nd, 4th, 6th, 8th and 10th it adds two named spells to its list (divine favor and floating disk first, discern lies and '
                  'divination last). d8, 3/4 BAB, good Will, 4 + Int skills.')
FEATURES = '''
3 | Auspicious Display | Wear 1,000 gp of decorative jewelry for +1 dodge AC and +1 morale on saves; +2 for 4,000 gp at 4th, +3 for 9,000 gp at 7th, +4 for 16,000 gp at 10th. | db=Auspicious Display (Ex)
2 | Purchase Spells | From 2nd, cast a known spell after your slots are gone by burning gold on your person: 500 gp for 1st level, up to 5,000 gp for 4th at 10th. | db=Purchase Spells (Su)
2 | Mystical Contacts | At 6th, once a week, buy a spellcasting service at half price (costly components at full price). | db=Mystical Contacts (Ex)
2 | Planar Contacts | At 9th, half-price outsider services for your or an ally\'s planar ally, and +4 on Charisma checks against planar binding. | db=Planar Contacts (Su)
2 | Business Acumen | At 4th, treat settlements as one size larger for base value and purchase limit; two at 7th, four at 10th. | db=Business Acumen (Ex)
2 | Prophet\'s Chest | At 8th, a secret chest on the Ethereal Plane (any chest will do), called back up to three times a day. | db=Prophet’s Chest (Sp)
'''

FEEDERS = '''
3 | Rogue | All three skills fit; Charisma rogues use the prophet\'s spells; sneak attack and talents stall.
3 | Investigator | All three skills fit; Int investigators get little from Charisma spells.
2 | Bard | All three skills fit and Charisma suits, but bard casting, performance and versatile performance stall for ten levels.
1 | Sorcerer | Sorcerer casting stalls for ten levels for a 4th-level list: a poor trade.
'''

PATH_ROUTE = 'Rogue 5'
PATH = dict(
    name='Merchant prince', rating=2, tags=['face', 'utility'],
    pitch='A human Charisma rogue 5 who enters at 6th, takes all ten prophet levels for auspicious display, gold-bought spells and contacts, and finishes as a rogue.',
    online='Online at 6th (auspicious display +1); purchase spells at 7th; display +2 and business acumen at 9th; mystical contacts at 11th; prophet\'s chest at 13th; display +4 at 15th.',
    round='Talk first: charms and divinations from the prophet list; in a fight, flank for sneak attack and keep auspicious display up.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 16, Con 14, Int 12, Wis 10, Cha 18 (16 + 2).'),
           ('Classes', 'Rogue 5, Prophet of Hidden Prophet of Wealth 10, rogue 5.'),
           ('Alignment', 'Lawful neutral.')],
    sequence=[['Rogue', 5], ['Prophet of Hidden Prophet of Wealth', 10], ['Rogue', 5]],
    multiclass='Rogue to 5, all ten prophet levels, then rogue.',
    levels=[
        (1, 'Rogue 1: Persuasive, Skill Focus (Diplomacy) (human).'),
        (3, 'Rogue 3: Improved Initiative.'),
        (5, 'Rogue 5: Spell Focus (enchantment). 5 ranks each in Knowledge (local) and Profession (merchant), 2 in Sense Motive.'),
        (6, 'Prophet 1: auspicious display +1.'),
        (7, 'Prophet 2: Toughness. Purchase spells.'),
        (9, 'Prophet 4: Iron Will. Auspicious display +2, business acumen.'),
        (11, 'Prophet 6: Greater Spell Focus (enchantment). Mystical contacts.'),
        (13, 'Prophet 8: Lightning Reflexes. Prophet\'s chest.'),
        (14, 'Prophet 9: planar contacts.'),
        (15, 'Prophet 10: Great Fortitude. Auspicious display +4.'),
        (17, 'Rogue 7: Extend Spell.'),
        (19, 'Rogue 9: Combat Casting.'),
    ],
    items=[('Decorative jewelry (16,000 gp by 15th)', 'Auspicious display; it is not a magic item.'),
           ('Headband of alluring charisma', 'Spell DCs, bonus spells and social skills.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Rogue features stall for ten levels.',
          'Jewelry and purchased spells cost a large share of your wealth.',
          'Breaking the vows ends your class features until you atone.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry. The sample build\'s feats read the same in EitR.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build']

ASK = [
    ('vows', 'The Prophecies of Hidden Prophet of Wealth',
     'Entry needs you to follow the Prophecies of Hidden Prophet of Wealth, and breaking their dietary and sexual rules ends your class features until you atone. '
     'The reference files do not give those rules in detail: agree with your GM what they forbid.'),
    ('wealth', 'Jewelry and wealth by level',
     'Auspicious display needs up to 16,000 gp of jewelry that does nothing else, and purchase spells destroys gold. Agree with your GM how this sits with wealth by level, and whether a magic item can count as decorative.'),
]
TRAPS = [
    ['Prophet levels add to my old class\'s spells', 'No: the prophet has its own small spell list and does not advance another class.'],
    ['Purchase spells lets me cast any spell for gold', 'Only spells you know, and only up to the level the class allows (1st at 2nd, 4th at 10th).'],
    ['Any wealth on my person powers auspicious display', 'Only purely decorative jewelry, clothing or adornments worth the listed amount.'],
    ['Purchased spell gold can be recovered', 'No: the money is gone forever.'],
]
