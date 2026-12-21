"""Scar Seeker: content. Rules from builder-ref text (Paths of the Righteous pg. 26)."""

NAME, PACKAGE, VERSION, MOTIF = 'Scar Seeker', 'prestige_scar_seeker', '1.1', 'sword'
PREVIOUS = '1.0 (self-check: +1 level of spellcasting at 2nd, 4th, 6th, 8th and 10th, not none)'
TAGLINE = 'a short guide to the Scar Seeker prestige class, Hidden Martyr Angel\'s self-sacrificing crusader, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Scar Seeker is a full-BAB, d10 crusader with good Fortitude and Will and 2 + Int skills, built for a paladin, adding spellcasting at every even level. Its levels stack '
        'with paladin levels for lay on hands and smite evil, so a paladin\'s healing and smiting keep rising. On top come enduring scars, chosen '
        'every odd level and used half level + Cha times a day: a vicious weapon at will, doubled lay on hands, a paladin mercy, sharing an ally\'s '
        'damage, damage reduction, and a dying burst of holy healing. Painful purification pays for extra scars in hit points, and at 10th you can '
        'take half the damage of one effect for every ally near you. Entry needs a good worshipper of Hidden Martyr Angel with BAB +5, Toughness, and 3 ranks '
        'in Heal, Intimidate and Knowledge (religion).')

GLANCE = [
    ('Role', 'Good paladin or fighter who heals by suffering and smites evil.'),
    ('Best way in', 'Paladin 5 (enter at 6th): lay on hands and smite evil keep rising through scar seeker levels.'),
    ('Strengths', 'Full BAB and d10; lay on hands stacks with paladin levels; enduring scars give a vicious weapon, doubled healing and mercies; painful purification and sanguine sacrifice give morale bonuses to everything.'),
    ('Weaknesses', 'Spellcasting rises only at even levels; paladin auras and divine bond stall; scars cost hit points; smite evil uses class level minus 3; lawful or neutral good worshippers of Hidden Martyr Angel only.'),
]
BOTTOM = ('A strong pick for a paladin of Hidden Martyr Angel: enter at 6th, keep [[Lay on Hands]] and [[Smite Evil]] rising, and spend your own blood '
          'on [[Enduring Scar|enduring scars]]. Plan healing for the hit points painful purification costs.')

HOW = {
    'Base Attack Bonus': '+5: 5th level for a full-BAB class.',
    'Alignment': 'Lawful good or neutral good.',
    'Deity': 'Worship Hidden Martyr Angel ({{label:ask}} #{faith}).',
    'Skills': 'Heal 3 ranks, Intimidate 3 ranks and Knowledge (religion) 3 ranks: 9 ranks, 3rd level at the earliest.',
    'Feats': 'Toughness: one feat.',
}
ENTRY = dict(bab=5, ranks={'Heal': 3, 'Intimidate': 3, 'Knowledge (religion)': 3}, feats=['Toughness'],
             other=['lawful good or neutral good alignment', 'worship Hidden Martyr Angel'])

ROUTES = [
    dict(name='Paladin 5', how='Lay on hands and smite evil keep rising; paladin spells rise at every even level; Intimidate is cross-class; divine bond stalls.', sequence=[['Paladin', 5]]),
    dict(name='Fighter 5', how='Bonus feats spare a slot; lay on hands and smite evil start from scratch.', sequence=[['Fighter', 5]]),
    dict(name='Warpriest 7', how='Heal, Intimidate and Knowledge (religion) are class skills; 3/4 BAB delays entry.', sequence=[['Warpriest', 7]]),
    dict(name='Cavalier 5', how='Intimidate is a class skill; mount and challenge stall.', sequence=[['Cavalier', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. +1 level of existing spellcasting at 2nd, 4th, 6th, 8th and 10th. d10, full BAB, good Fortitude and Will, 2 + Int skills.')
FEATURES = '''
5 | Lay on Hands | At 2nd, lay on hands as a paladin; levels stack with paladin levels. | db=Lay on Hands (Su)
4 | Enduring Scar | One scar at 1st and every odd level, used half level + Cha times a day: blood (swift-action vicious weapon), healing (double lay on hands, you take half), martyr, mercy, sacrifice, suffering (DR) or tenacity. | db=Enduring Scar (Su)
4 | Smite Evil | At 4th, smite evil once a day (twice at 8th) as a paladin of class level minus 3; stacks with paladin levels. | db=Smite Evil (Su)
3 | Painful Purification | Use a scar with no daily uses left by taking 1 damage per Hit Die, healed only by a night\'s rest. | db=Painful Purification (Su)
3 | Sanguine Sacrifice | At 6th, each painful purification gives +1 morale on attacks, skills, ability checks and saves for 1 hour, stacking to one-third class level. | db=Sanguine Sacrifice (Su)
2 | True Martyr | At 10th, once a week, take half the damage one effect deals to every ally within 60 ft.; if it kills you, a monadic deva fights for 1 minute. | db=True Martyr (Su)
'''

FEEDERS = '''
5 | Paladin | Lay on hands and smite evil stack; spells rise at even levels; the mercy scar adds mercies; auras stall.
3 | Fighter | Bonus feats help, but lay on hands and smite start late and low.
3 | Cavalier | Intimidate fits and full BAB continues; mount and challenge stall.
2 | Warpriest | All three skills fit and spells rise at even levels, but entry is at 8th and blessings stall.
'''

PATH_ROUTE = 'Paladin 5'
PATH = dict(
    name='Bleeding saint', rating=4, tags=['melee', 'healing'],
    pitch='A human paladin 5 with a greatsword who enters at 6th, takes all ten scar seeker levels, and finishes as a paladin.',
    online='Online at 6th (blood scar: vicious weapon); lay on hands keeps rising at 7th; mercy scar at 8th; smite stacks from 9th; sanguine sacrifice at 11th; true martyr at 15th.',
    round='Swift action: blood scar for a vicious greatsword; smite the evil leader; lay on hands (doubled with the healing scar) on a falling ally.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 10, Con 14, Int 10, Wis 10, Cha 16.'),
           ('Classes', 'Paladin 5, Scar Seeker 10, paladin 5.'),
           ('Alignment', 'Lawful good, worshipping Hidden Martyr Angel.')],
    sequence=[['Paladin', 5], ['Scar Seeker', 10], ['Paladin', 5]],
    multiclass='Paladin to 5, all ten scar seeker levels, then paladin.',
    levels=[
        (1, 'Paladin 1: Toughness, Power Attack (human).'),
        (3, 'Paladin 3: Weapon Focus (greatsword).'),
        (5, 'Paladin 5: Extra Lay On Hands. 3 ranks each in Heal, Intimidate and Knowledge (religion).'),
        (6, 'Scar Seeker 1: enduring scar (blood), painful purification.'),
        (7, 'Scar Seeker 2: Improved Initiative. Lay on hands.'),
        (8, 'Scar Seeker 3: enduring scar (mercy).'),
        (9, 'Scar Seeker 4: Improved Critical (greatsword). Smite evil 1/day.'),
        (10, 'Scar Seeker 5: enduring scar (healing).'),
        (11, 'Scar Seeker 6: Critical Focus. Sanguine sacrifice.'),
        (12, 'Scar Seeker 7: enduring scar (sacrifice).'),
        (13, 'Scar Seeker 8: Iron Will. Smite evil 2/day.'),
        (14, 'Scar Seeker 9: enduring scar (martyr).'),
        (15, 'Scar Seeker 10: Staggering Critical. True martyr.'),
        (17, 'Paladin 7: Lightning Reflexes.'),
        (19, 'Paladin 9: Extra Lay On Hands.'),
    ],
    items=[('+1 greatsword', 'Blood scar makes it vicious.'),
           ('Headband of alluring charisma', 'Scar uses, lay on hands and smite.'),
           ('Belt of mighty constitution', 'Hit points to pay for painful purification and vicious damage.')],
    weak=['Paladin spells rise at only five of ten levels; auras and divine bond stall.',
          'Painful purification and the blood scar cost your own hit points.',
          'True martyr is once a week.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), so the 1st-level pick goes elsewhere; Weapon Focus and Improved Critical cover the heavy blades group.',
    ask=[1, 2],
)

EITR_INTRO = ('The one entry feat, Toughness, is unchanged by EitR, so entry is the same. In the sample build, Power Attack and the weapon feats change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('faith', 'Worshipping Hidden Martyr Angel',
     'Entry needs a good worshipper of Hidden Martyr Angel. This guide does not describe Hidden Martyr Angel; agree with your GM what the faith expects of you.'),
    ('smite', 'Smite evil level with paladin levels',
     'Scar seeker smite evil uses class level minus 3 as paladin level, and its levels stack with other smite evil classes. Agree with your GM whether a paladin 5 / scar seeker 4 smites as paladin 6 (5 + 4 - 3) or as paladin 9; this guide assumes 6.'),
]
TRAPS = [
    ['Painful purification damage heals normally', 'Only a full night\'s rest removes it; it cannot be healed, reduced or redirected.'],
    ['Every scar can be taken at 1st', 'Martyr needs 5th level, mercy and sacrifice 3rd, and the second blood or suffering scar later.'],
    ['Lay on hands starts over for a paladin', 'Scar seeker levels stack with paladin levels for lay on hands.'],
    ['True martyr works every fight', 'Once a week.'],
]
