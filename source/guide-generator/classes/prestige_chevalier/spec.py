"""Chevalier: content. Rules from classes/prestige.md (builder-ref text, MathFinder #14: Children of the Void; D&D 3.5-era)."""

NAME, PACKAGE, VERSION, MOTIF = 'Chevalier', 'prestige_chevalier', '1.2', 'sword'
PREVIOUS = '1.1 (rules review: under EitR, Cleave needs only Str 13 and BAB +1, so only Furious Focus needs a ruling)'
TAGLINE = 'a short guide to the Chevalier prestige class, the cheerful knight-errant who hunts evil, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('[3.5e-era] The Chevalier is a three-level detour for good-hearted warriors: full BAB and d10, an aura of courage, a big bonus in the first '
        'round of each fight, immunity to poison, a second chance against enchantments, and a daily smite evil at your full character level. '
        'It was written before the MathFinder RPG and uses 3.5 skills (Gather Information, Balance, Tumble), so your GM must convert it '
        '({{label:ask}} #{convert}).')

GLANCE = [
    ('Role', 'Front-line warrior who opens fights hard and shrugs off fear, poison and charm.'),
    ('Best way in', 'Fighter 6 (enter at 7th): BAB +6 at 6th sets the timing. Any full-BAB class enters at 7th.'),
    ('Strengths', 'Only three levels, all full BAB and d10; recklessness adds class level to attack and damage in the first round; poison immunity at 3rd; smite evil as a paladin of your character level.'),
    ('Weaknesses', '3.5-era rules that need conversion; good alignment and a heroic deed to enter; three levels of your main class\'s features delayed; recklessness only once a day per foe.'),
]
BOTTOM = ('A good short dip for a good-aligned fighter, barbarian or ranger. Enter at 7th as a fighter 6, take all three levels for '
          '[[Poison Immunity]] and [[Smite Evil]], and open every fight with [[Recklessness]].')

HOW = {
    'Alignment': 'Any good.',
    'Base Attack Bonus': '+6: 6th level for a full-BAB class, 8th for a 3/4 BAB class.',
    'Skills': 'Gather Information 4 and Knowledge (local) 4 ranks. Gather Information is not a MathFinder skill; the usual conversion is Diplomacy ({{label:ask}} #{convert}).',
    'Special': 'Succeed at a challenge of great heroism, such as an encounter 3 or more levels above you: a story event your GM sets up.',
}
ENTRY = dict(bab=6, ranks={'Diplomacy': 4, 'Knowledge (local)': 4}, other=['any good alignment', 'a heroic deed'])

ROUTES = [
    dict(name='Fighter 6', how='BAB +6 at 6th; bonus feats and weapon training wait three levels. The standard route.', sequence=[['Fighter', 6]]),
    dict(name='Barbarian 6', how='BAB +6 at 6th; rage powers and damage reduction wait three levels.', sequence=[['Barbarian', 6]]),
    dict(name='Ranger 6', how='BAB +6 at 6th; good Fortitude matches; spells and combat style wait.', sequence=[['Ranger', 6]]),
    dict(name='Bard 8', how='BAB +6 at 8th; Diplomacy and Knowledge (local) are class skills, but casting stalls three levels.', sequence=[['Bard', 8]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. d10, full BAB, good Fortitude and Will, 4 + Int skills; three levels only.')
FEATURES = '''
4 | Smite Evil | At 3rd, smite evil once a day as a paladin of your character level: Cha to attack, character level to damage (doubled on the first hit against evil outsiders, dragons and undead), and a deflection bonus to AC. | db=Smite Evil (Su)
4 | Recklessness | +class level morale bonus on attack and damage in the round you enter a battle, once a day against each foe or group of foes. | db=Recklessness (Ex)
4 | Poison Immunity | At 3rd, immunity to poison. | db=Poison Immunity (Ex)
3 | Aura of Courage | Immune to fear, and allies within 10 ft get +4 on saves against fear, as a 3rd-level paladin. | db=Aura of Courage (Su)
3 | Stubborn Mind | At 3rd (the class table lists it at 2nd; {{label:ask}} #{stubborn}), a second save 1 round later against an enchantment you failed. | db=Stubborn Mind (Ex)
2 | Controlled Charge | At 2nd, no -2 AC penalty when you charge. | db=Controlled Charge (Ex)
'''

FEEDERS = '''
4 | Fighter | Enters at 7th; only bonus feats and weapon training wait, and the smite and immunities fill gaps.
4 | Barbarian | Enters at 7th; fear immunity, enchantment resistance and the first-round bonus suit a charger.
3 | Ranger | Enters at 7th; a ranger's spells and combat style stall for three levels.
3 | Slayer | Enters at 7th; studied target and sneak attack stall for three levels.
2 | Bard | Enters at 9th; the skills fit, but three caster levels are lost.
'''

PATH_ROUTE = 'Fighter 6'
PATH = dict(
    name='Wandering champion', rating=3, tags=['melee', 'two-handed'],
    pitch='A human two-handed fighter 6 who enters at 7th, takes all three levels for the smite and immunities, and finishes as a fighter.',
    online='Online at 7th (recklessness, aura of courage); controlled charge at 8th; smite evil, poison immunity and stubborn mind at 9th.',
    round='Charge in the first round with recklessness; smite the evil leader; then full attack with Power Attack.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 10, Wis 14, Cha 12.'),
           ('Classes', 'Fighter 6, Chevalier 3, fighter 11.'),
           ('Alignment', 'Any good.')],
    sequence=[['Fighter', 6], ['Chevalier', 3], ['Fighter', 11]],
    multiclass='Fighter to 6, all three chevalier levels, then fighter.',
    levels=[
        (1, 'Fighter 1: Power Attack, Furious Focus (human); Weapon Focus (greatsword) (bonus).'),
        (2, 'Fighter 2: Cleave (bonus).'),
        (3, 'Fighter 3: Toughness.'),
        (4, 'Fighter 4: Weapon Specialization (greatsword) (bonus).'),
        (5, 'Fighter 5: Iron Will.'),
        (6, 'Fighter 6: Vital Strike (bonus). BAB +6; 4 ranks each in Diplomacy and Knowledge (local).'),
        (7, 'Chevalier 1: Improved Initiative. Aura of courage, recklessness.'),
        (9, 'Chevalier 3: Great Cleave. Smite evil, poison immunity, stubborn mind.'),
        (11, 'Fighter 8: Improved Vital Strike; Greater Weapon Focus (greatsword) (bonus).'),
        (13, 'Fighter 10: Improved Critical (greatsword); Critical Focus (bonus).'),
        (15, 'Fighter 12: Lightning Reflexes; Greater Weapon Specialization (greatsword) (bonus).'),
        (17, 'Fighter 14: Great Fortitude; Staggering Critical (bonus).'),
        (19, 'Fighter 16: Greater Vital Strike; Bleeding Critical (bonus).'),
        (20, 'Fighter 17: weapon training 4.'),
    ],
    items=[('Belt of giant strength', 'Attack and damage.'),
           ('Cloak of resistance', 'Reflex is the chevalier\'s weak save.'),
           ('Holy greatsword', 'Extra damage against the evil foes you smite.')],
    weak=['Three levels of fighter bonus feats and weapon training delayed.',
          'Smite evil only once a day.',
          'Needs a GM conversion and a heroic deed.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), so Furious Focus needs a ruling; Cleave now needs only Str 13 and BAB +1, and Great Cleave only Cleave and BAB +4. The 1st-level feats can go to Weapon Focus and Toughness instead.',
    ask=[1, 2],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry, and no class feature names a changed feat. Only the sample\'s Power Attack chain changes.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('convert', 'Converting a 3.5-era class',
     'The class uses 3.5 skills. Agree a conversion before play; the usual one is Gather Information to Diplomacy, and Balance and Tumble to Acrobatics.'),
    ('deed', 'The heroic deed',
     'Entry needs a challenge of great heroism, such as an encounter 3 or more levels above you. Agree what counts in your campaign.'),
    ('stubborn', 'When stubborn mind arrives',
     'The class table lists stubborn mind at 2nd level, but its text says 3rd. This guide uses 3rd; agree which one applies.'),
    ('eitr', 'Power Attack feats under EitR',
     'With EitR on, Power Attack is gone. Agree whether Furious Focus keys off Risky Strike or must be swapped. Cleave and Great Cleave no longer need Power Attack under EitR.'),
]
TRAPS = [
    ['Recklessness works every round', 'Only the round you enter a battle, and once a day against each foe.'],
    ['Smite uses chevalier levels', 'It uses your character level, as a paladin of that level.'],
    ['The aura is your own paladin level', 'It works as a 3rd-level paladin\'s aura, whatever your level.'],
    ['Stubborn mind breaks any effect', 'Only enchantments, and only one extra save.'],
]
