"""Mammoth Rider: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Mammoth Rider', 'prestige_mammoth_rider', '1.1', 'lance'
PREVIOUS = '1.0 (fourth rules pass: sample build names the tactician and greater tactician teamwork feats and adds the 14th- and 20th-level rows)'
TAGLINE = 'a short guide to the Mammoth Rider prestige class, the giant-steed charger of the frozen north, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Mammoth Rider is a full-BAB, d12 mounted warrior with good Fortitude and 4 + Int skills. Its levels stack with your animal '
        'companion levels, and its steed grows to Huge with up to +10 Strength and +6 Constitution, more natural armor and 15-foot reach. '
        'The rider gains wild empathy that can intimidate beasts, two save feats, bonuses against big foes, the ranger\'s quarry, and '
        'charges that add the steed\'s Strength, stagger and stun. Entry needs BAB +6, a companion or mount of 6 HD, and 9 ranks in '
        'Handle Animal and Ride, so most riders enter at 10th.')

GLANCE = [
    ('Role', 'Charging lancer on a Huge beast that keeps growing.'),
    ('Best way in', 'Cavalier 9 (enter at 10th): mount, Ride and Handle Animal fit; 9 ranks set the timing ({{label:ask}} #{mount}).'),
    ('Strengths', 'Full BAB and d12; companion levels keep stacking; a Huge steed with +10 Str and reach 15 ft.; combined might and pulverizing assault on charges; immune to stun, daze and fatigue at 10th.'),
    ('Weaknesses', 'Entry at 10th at the earliest; a Huge steed fits few dungeons; 4 + Int skills on a short skill list; base class features stall.'),
]
BOTTOM = ('A strong pick for a mounted campaign in open country: enter at 10th, and let [[Gigantic Steed]] and [[Combined Might]] turn every '
          'charge into a crushing blow. In tight dungeons, the Huge steed is a problem.')

HOW = {
    'Base Attack Bonus': '+6: 6th level for a full-BAB class, 8th for a 3/4 BAB class.',
    'Skills': 'Handle Animal 9, Ride 9 and Survival 5 ranks: 9th level at the earliest.',
    'Special': 'An animal companion, or a mount that progresses as one, with at least 6 Hit Dice.',
}
ENTRY = dict(bab=6, ranks={'Handle Animal': 9, 'Ride': 9, 'Survival': 5},
             features=[('Animal companion or mount', {'Cavalier': 1, 'Druid': 1, 'Hunter': 1, 'Ranger': 4, 'Paladin': 5})],
             other=['companion or mount with 6+ HD'])

ROUTES = [
    dict(name='Cavalier 9', how='Mount, Ride and Handle Animal are class features and skills; Survival is cross-class; order and challenge stall.', sequence=[['Cavalier', 9]]),
    dict(name='Hunter 9', how='A full companion and every skill fits; spells and hunter tactics stall.', sequence=[['Hunter', 9]]),
    dict(name='Druid 9', how='A full companion and every skill fits; spells and wild shape stall.', sequence=[['Druid', 9]]),
    dict(name='Ranger 9', how='Companion at ranger level - 3; check it has 6 HD; spells and combat style stall.', sequence=[['Ranger', 9]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. d12, full BAB, good Fortitude, 4 + Int skills.')
FEATURES = '''
5 | Gigantic Steed | Your steed becomes Huge (-1 attack and AC, -2 Dex, bigger damage, reach 10 ft.) with +2 Str and Con; +2 Str more at 3rd, 5th, 7th and 9th, and +2 Con more at 5th and 9th. | db=Gigantic Steed (Ex)
5 | Steed | Pick a steed from a list (mastodon, woolly rhinoceros, triceratops and more); it works as an animal companion, and class levels stack with other companion levels. | db=Steed (Ex)
4 | Combined Might | At 8th, once a round on a mounted charge, add half the steed\'s Str bonus to your damage. | db=Combined Might (Ex)
4 | Mammoth Lord | At 10th, immune to dazed, fatigued, shaken, sickened, staggered and stunned; evasion-like protection on Fort and Will; you and the steed both hitting can stun. | db=Mammoth Lord (Ex)
3 | Pulverizing Assault | At 9th, the steed\'s first damage on a charge, trample or similar attack can stagger for 1d4 rounds. | db=Pulverizing Assault (Ex)
3 | Steed’s Reach | At 7th, the steed\'s reach becomes 15 ft. | db=Steed’s Reach (Ex)
3 | Hunter’s Instinct | At 6th, the ranger\'s quarry on any creature, or improved quarry if you have quarry. | db=Hunter’s Instinct (Ex)
3 | Born Survivor | At 2nd and 6th, a save feat (Great Fortitude, Iron Will, Lightning Reflexes or the improved versions); prerequisites apply. | db=Born Survivor (Ex)
2 | Colossus Hunter | At 2nd, +1 attack and damage against Large and Huge foes, +2 against Gargantuan and Colossal. | db=Colossus Hunter (Ex)
2 | Rugged Steed | At 3rd, 5th, 7th and 9th, +1 natural armor for the steed. | db=Rugged Steed (Ex)
2 | Mistrust of Magic | At 4th, +2 morale on saves against each kind of spell (arcane, divine, psychic) you cannot cast. | db=Mistrust of Magic (Ex)
2 | Wild Coercion | Wild empathy (stacking with other classes), which can also demoralize or intimidate animals, adding Strength. | db=Wild Coercion (Ex)
1 | Valiant Devotion | At 5th, the steed gets +4 morale against charm, compulsion and fear. | db=Valiant Devotion (Ex)
1 | Undaunted | At 4th, add Strength to the DC to intimidate you, and larger foes get no bonus to do so. | db=Undaunted (Ex)
1 | Rapid Straddle | At 3rd, fast mount or dismount even on a much larger steed. | db=Rapid Straddle (Ex)
'''

FEEDERS = '''
4 | Cavalier | Mounted feats and skills fit; order and challenge stall ({{label:ask}} #{mount}).
4 | Hunter | Full companion and skills; spells stall, but mistrust of magic loses the divine bonus.
3 | Druid | Full companion and skills; strong spells and wild shape stall.
2 | Ranger | The companion lags three levels; check its Hit Dice before entry.
'''

PATH_ROUTE = 'Cavalier 9'
PATH = dict(
    name='Mastodon lancer', rating=4, tags=['melee', 'mounted'],
    pitch='A human cavalier 9 with a lance who enters at 10th, trades the horse for a woolly mammoth, and charges for huge damage.',
    online='Online at 10th (Huge steed); colossus hunter at 11th; reach 15 ft. at 16th; combined might at 17th; pulverizing assault at 18th; mammoth lord at 19th.',
    round='Charge on the mammoth with Spirited Charge and the lance; let the steed trample or gore; use quarry on the main target.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 14.'),
           ('Classes', 'Cavalier 9, Mammoth Rider 10, cavalier 1.'),
           ('Steed', 'Woolly mammoth (mastodon statistics).')],
    sequence=[['Cavalier', 9], ['Mammoth Rider', 10], ['Cavalier', 1]],
    multiclass='Cavalier to 9, all ten mammoth rider levels, then cavalier.',
    levels=[
        (1, 'Cavalier 1: Mounted Combat, Power Attack (human); Precise Strike (bonus) from tactician.'),
        (3, 'Cavalier 3: Ride-By Attack.'),
        (5, 'Cavalier 5: Spirited Charge.'),
        (6, 'Cavalier 6: Weapon Focus (lance) (bonus).'),
        (7, 'Cavalier 7: Toughness.'),
        (9, 'Cavalier 9: Improved Critical (lance); Outflank (bonus) from greater tactician. 9 ranks each in Handle Animal and Ride, 5 in Survival.'),
        (10, 'Mammoth Rider 1: gigantic steed, steed, wild coercion.'),
        (11, 'Mammoth Rider 2: Critical Focus; Iron Will (bonus) from born survivor; colossus hunter.'),
        (12, 'Mammoth Rider 3: rapid straddle, rugged steed.'),
        (13, 'Mammoth Rider 4: Trample. Mistrust of magic, undaunted.'),
        (14, 'Mammoth Rider 5: gigantic steed (+6 Str, +4 Con), rugged steed +2, valiant devotion.'),
        (15, 'Mammoth Rider 6: Staggering Critical; Improved Iron Will (bonus) from born survivor; hunter\'s instinct.'),
        (16, 'Mammoth Rider 7: steed\'s reach.'),
        (17, 'Mammoth Rider 8: Lightning Reflexes. Combined might.'),
        (18, 'Mammoth Rider 9: pulverizing assault.'),
        (19, 'Mammoth Rider 10: Great Fortitude. Mammoth lord.'),
        (20, 'Cavalier 10: challenge 4/day.'),
    ],
    items=[('+1 lance', 'Charges and crits.'),
           ('Barding for the mammoth', 'Its AC drops with size.'),
           ('Belt of giant strength', 'Attack and damage.')],
    weak=['Order and challenge stall for ten levels.',
          'A Huge steed cannot follow you into tight spaces.',
          'Entry waits until 10th.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), and Weapon Focus and Improved Critical cover a whole weapon group; take Iron Will at 1st instead.',
    ask=[1, 2],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry. In the sample build, Power Attack, Weapon Focus and Improved Critical change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('mount', 'A cavalier\'s mount as the steed',
     'Entry allows a mount that progresses as an animal companion, and the steed\'s levels stack with classes that grant an animal companion. Agree with your GM that cavalier levels stack, and that a Medium rider can ride the Huge steed.'),
    ('space', 'Room for a Huge steed',
     'A Huge steed needs a 15-foot space. Agree with your GM how often the campaign allows it, and what happens indoors.'),
]
TRAPS = [
    ['The steed is a second companion', 'It replaces any companion or mount you had.'],
    ['Combined might works on every attack', 'Once a round, on a hit while charging mounted.'],
    ['Mistrust of magic always applies', 'Only against kinds of spells you have no class levels to cast.'],
    ['Born survivor ignores prerequisites', 'You must meet them; Improved Iron Will needs Iron Will.'],
]
