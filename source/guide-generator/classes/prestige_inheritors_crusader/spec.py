"""Inheritor's Crusader: content. Rules from classes/prestige.md (builder-ref text, MathFinder #26: The Sixfold Trial)."""

NAME, PACKAGE, VERSION, MOTIF = 'Inheritor\'s Crusader', 'prestige_inheritors_crusader', '1.0', 'sword'
TAGLINE = 'a short guide to the Inheritor\'s Crusader prestige class, Hidden Valor Goddess\'s three-level holy judge, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Inheritor\'s Crusader is a three-level, full-BAB, d10 detour for a paladin or cleric of Hidden Valor Goddess. It keeps paladin or cleric '
        'spells climbing, counts its levels as paladin levels for smite evil, widens an aura of courage to 20 feet, turns channel energy and '
        'lay on hands into fresh saves against charm and compulsion, and adds a once-a-day judgment strike that always hits the guilty. '
        'Entry needs channel positive energy, Iron Will, longsword proficiency and 5 ranks in two skills.')

GLANCE = [
    ('Role', 'Paladin of Hidden Valor Goddess who breaks enemy charms and smites as if never multiclassed.'),
    ('Best way in', 'Paladin 5 (enter at 6th): channel positive energy at 4th, and both skills are class skills.'),
    ('Strengths', 'Only three levels; full BAB, d10, good Fortitude and Will; smite evil keeps its full level; spells keep climbing; free saves against charm and compulsion.'),
    ('Weaknesses', 'Lay on hands, mercies and channel dice stall three levels; a paladin\'s code applies to every member; sword against injustice is once a day.'),
]
BOTTOM = ('A fair short detour for a paladin of Hidden Valor Goddess: enter at 6th, take all three levels, and lose only lay on hands and mercy '
          'progress while [[Champion of Honor]] keeps smite evil at full strength and [[Destroyer of Tyranny]] frees allies from charm.')

HOW = {
    'Alignment': 'Lawful good.',
    'Deity': 'Hidden Valor Goddess.',
    'Feats': 'Iron Will: one feat.',
    'Skills': 'Knowledge (religion) 5 ranks and Sense Motive 5 ranks: 5th level at the earliest.',
    'Special': 'Proficient with the longsword, and able to channel positive energy: paladin 4 (through lay on hands) or cleric 1.',
}
ENTRY = dict(ranks={'Knowledge (religion)': 5, 'Sense Motive': 5}, feats=['Iron Will'],
             features=[('channel positive energy', {'paladin': 4, 'cleric': 1})],
             other=['lawful good', 'worships Hidden Valor Goddess', 'longsword proficiency'])

ROUTES = [
    dict(name='Paladin 5', how='Channel at 4th; both skills are class skills; smite evil keeps rising through the class.', sequence=[['Paladin', 5]]),
    dict(name='Cleric 5', how='Channel from 1st; Knowledge (religion) and Sense Motive are class skills; check longsword proficiency.', sequence=[['Cleric', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. Spells: +1 level of cleric or paladin spellcasting at every level. '
                  'd10, full BAB, good Fortitude and Will, 2 + Int skills; three levels only.')
FEATURES = '''
4 | Champion of Honor | A paladin\'s code of conduct, with the same penalties; class levels stack with paladin levels for smite evil. | db=Champion of Honor
4 | Destroyer of Tyranny | At 2nd, a creature you target with channel positive energy or lay on hands gets a new save against ongoing charm or compulsion; you can spend a use as a swift action to resave yourself. | db=Destroyer of Tyranny (Su)
3 | Sword Against Injustice | At 3rd, once a day as a standard action, a sword attack against an accused creature that hits automatically if guilty and stops short if innocent; extra uses fatigue you unless you spend channel or lay on hands. | db=Sword Against Injustice (Su)
3 | Aura of Great Courage | At 1st, aura of courage as a 3rd-level paladin; if you have it already, its range becomes 20 feet. | db=Aura of Great Courage (Su)
'''

FEEDERS = '''
4 | Paladin | Smite evil keeps full strength and spells climb; only lay on hands and mercies stall.
3 | Cleric | Spells climb and channel feeds destroyer of tyranny; domains and channel dice stall; no smite to stack.
1 | Warpriest | Can channel through fervor, but the class advances only cleric or paladin spells, so warpriest casting stalls.
'''

PATH_ROUTE = 'Paladin 5'
PATH = dict(
    name='Judge of the Inheritor', rating=3, tags=['melee', 'support'],
    pitch='A human paladin 5 with longsword and shield who enters at 6th, takes all three levels, and finishes as a paladin with smite evil at full level.',
    online='Online at 6th (aura of great courage); destroyer of tyranny at 7th; sword against injustice at 8th.',
    round='Smite the evil foe and full attack; lay hands on a charmed ally to free them; use sword against injustice once a day.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 10, Con 14, Int 10, Wis 10, Cha 16.'),
           ('Classes', 'Paladin 5, Inheritor\'s Crusader 3, paladin 12.'),
           ('Faith', 'Hidden Valor Goddess; lawful good.')],
    sequence=[['Paladin', 5], ['Inheritor\'s Crusader', 3], ['Paladin', 12]],
    multiclass='Paladin to 5, all three crusader levels, then paladin.',
    levels=[
        (1, 'Paladin 1: Power Attack, Weapon Focus (longsword) (human).'),
        (3, 'Paladin 3: Iron Will.'),
        (5, 'Paladin 5: Shield Focus. 5 ranks each in Knowledge (religion) and Sense Motive.'),
        (6, 'Crusader 1: champion of honor, aura of great courage.'),
        (7, 'Crusader 2: Extra Lay On Hands. Destroyer of tyranny.'),
        (8, 'Crusader 3: sword against injustice.'),
        (9, 'Paladin 6: Improved Critical (longsword).'),
        (11, 'Paladin 8: Toughness.'),
        (13, 'Paladin 10: Critical Focus.'),
        (15, 'Paladin 12: Great Fortitude.'),
        (17, 'Paladin 14: Lightning Reflexes.'),
        (19, 'Paladin 16: Staggering Critical.'),
        (20, 'Paladin 17: smite evil works as a 20th-level paladin\'s.'),
    ],
    items=[('Belt of giant strength', 'Attack and damage.'),
           ('Headband of alluring charisma', 'Smite, lay on hands and saves.'),
           ('+1 longsword', 'Sword against injustice needs a sword.')],
    weak=['Lay on hands, mercies and channel dice stay three levels behind.',
          'Holy champion at paladin 20 is out of reach.',
          'Sword against injustice is once a day without spending resources.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option) and Weapon Focus and Improved Critical cover all heavy blades; take Toughness at 1st instead of Power Attack.',
    ask=[1],
)

EITR_INTRO = ('No entry requirement is a feat EitR changes (Iron Will is unchanged), so EitR does not change entry. In the sample build, Power Attack, '
              'Weapon Focus and Improved Critical change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('faith', 'Hidden Valor Goddess and the code',
     'Entry needs you to worship Hidden Valor Goddess and be lawful good, and every crusader follows a paladin\'s code with the same penalties. Agree with your GM how a cleric crusader\'s code works and what happens if it is broken.'),
]
TRAPS = [
    ['Champion of honor adds to all paladin features', 'Only smite evil; lay on hands, mercies and auras stay at your paladin level.'],
    ['Aura of great courage gives a second aura', 'It gives the aura if you lack it; if you have it, the range becomes 20 feet.'],
    ['Sword against injustice can be used freely', 'Once a day; each extra use fatigues you unless you spend channel or lay on hands.'],
    ['Spells advance any class', 'Only cleric or paladin spellcasting.'],
]
