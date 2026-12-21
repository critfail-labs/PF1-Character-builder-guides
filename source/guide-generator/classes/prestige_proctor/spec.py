"""Proctor: content. Rules from builder-ref text (Concordance of Rivals pg. 44)."""

NAME, PACKAGE, VERSION, MOTIF = 'Proctor', 'prestige_proctor', '1.0', 'book'
TAGLINE = 'a short guide to the Proctor prestige class, the monitor demigod\'s judge and mediator, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Proctor is a d8, 3/4 BAB devotee of a monitor demigod with good Fortitude and 2 + Int skills. It keeps spellcasting at nine of '
        'ten levels, gives an outsider familiar (arbiter, nosoi, paracletus or voidworm) that stacks with any familiar you already have, and '
        'hands out your monitor demigod\'s three boons at proctor levels 3, 6 and 9 instead of at 12, 16 and 20 Hit Dice. An expression '
        'chosen at 2nd adds defenses, a daily summon monster VI (and VIII at 8th) calls monitors, and 10th brings expression immunities. '
        'Entry needs Alertness, Monitor Obedience, 7 ranks in Knowledge (planes) and (religion), abjuration spells of two levels and a '
        'story requirement.')

GLANCE = [
    ('Role', 'Neutral divine or arcane caster who wants obedience boons years early, a familiar and free summons.'),
    ('Best way in', 'Cleric 7 (enter at 8th): both Knowledges are class skills and abjuration spells come at every level.'),
    ('Strengths', 'Casting at 9 of 10 levels; boons 2 to 4 levels early; an outsider familiar that stacks with a wizard or witch familiar; summon monster VI and VIII once a day each; +2 Will.'),
    ('Weaknesses', '1st level adds no casting; 7 ranks in two Knowledges forces entry at 8th; daily obedience or lose everything; hard to raise from the dead.'),
]
BOTTOM = ('A strong pick for a neutral cleric or wizard who worships a monitor demigod: casting barely slows, [[Monitor Boon]] arrives '
          'well ahead of Hit Dice, and [[Summon Monitor]] is two free high-level summons a day.')

HOW = {
    'Alignment': 'Any neutral (neutral on at least one axis).',
    'Feats': 'Alertness and Monitor Obedience (Knowledge (planes) 3 ranks, worship a monitor demigod): two feats.',
    'Skills': 'Knowledge (planes) 7 ranks and Knowledge (religion) 7 ranks: 7th level at the earliest.',
    'Spells': 'Cast abjuration spells of two different levels: 2nd-level spells, which any full caster has long before 7th.',
    'Special': 'Worship a monitor demigod, meet a monitor of CR 5 or more, and decline an offer from a celestial or fiend of CR 10 or more: story events ({{label:ask}} #{story}).',
}
ENTRY = dict(ranks={'Knowledge (planes)': 7, 'Knowledge (religion)': 7}, spell={'any': 2},
             feats=['Alertness', 'Monitor Obedience'],
             other=['any neutral alignment', 'worship a monitor demigod', 'meet a monitor and decline a celestial or fiend'])

ROUTES = [
    dict(name='Cleric 7', how='Both Knowledges are class skills; abjuration spells at every level; casting loses one level.', sequence=[['Cleric', 7]]),
    dict(name='Wizard 7', how='Both Knowledges are class skills; the monitor familiar stacks with your wizard familiar.', sequence=[['Wizard', 7]]),
    dict(name='Oracle 7', how='Both Knowledges are class skills; spells known keep rising.', sequence=[['Oracle', 7]]),
    dict(name='Inquisitor 7', how='Both Knowledges are class skills; judgments and bane stall.', sequence=[['Inquisitor', 7]]),
]

FEATURES_INTRO = ('Proficient with your monitor demigod\'s favored weapon. +1 level of spellcasting at proctor levels 2 to 10. '
                  'Monitor familiar (at 1st, an arbiter, nosoi, paracletus or voidworm familiar, as the wizard\'s arcane bond with Improved Familiar; '
                  'levels in another familiar class stack) is not in the reference feature list, so it is not rated here, but it is a large part '
                  'of the class\'s value for a wizard or witch. d8, 3/4 BAB, good Fortitude, 2 + Int skills.')
FEATURES = '''
4 | Monitor Boon | Your monitor demigod\'s three boons at proctor 3rd, 6th and 9th instead of at 12, 16 and 20 Hit Dice; spell-like boons use your character level. | db=Monitor Boon
3 | Summon Monitor | At 4th, summon monster VI once a day for monitors of your expression; at 8th, summon monster VIII once a day as well. | db=Summon Monitor (Sp)
3 | Monitor Expression | At 2nd, choose one: +4 on saves against disease, paralysis, poison, sleep and stunning; spiritsense; semitangible with +2 deflection AC; or freedom of movement once a day. Improves at 5th. | db=Monitor Expression (Su)
3 | Expression Immunities | At 10th, by expression: ability damage, drain and energy drain; death, disease and poison; critical hits; or transmutation. | db=Expression Immunities (Su)
2 | Soultended | +2 on Will saves; anyone raising you must pass a caster level check (DC 10 + character level), which cuts both ways. | db=Soultended (Ex)
2 | Solemn Voice | At 7th, by expression: tongues, speak with dead at will, or 30-ft. telepathy. | db=Solemn Voice (Su)
1 | Obedience | A cost, not a benefit: skip the daily obedience and you lose the class\'s features, casting from it included. | db=Obedience (Ex)
'''

FEEDERS = '''
4 | Cleric | Both Knowledges are class skills; casting rises at 9 of 10 levels; boons and summons on top.
4 | Wizard | Both Knowledges are class skills; the monitor familiar stacks with your wizard familiar.
3 | Oracle | Both Knowledges are class skills; spells known keep rising.
3 | Witch | The familiar stacks with your patron familiar; Knowledge (religion) is cross-class and hexes stall.
2 | Inquisitor | Both Knowledges fit; judgments, bane and teamwork feats stall for ten levels.
'''

PATH_ROUTE = 'Cleric 7'
PATH = dict(
    name='Monitor\'s judge', rating=4, tags=['casting', 'support'],
    pitch='A human cleric 7 who enters at 8th, takes all ten proctor levels for early boons and summons, and finishes as a cleric.',
    online='Online at 8th (familiar, +2 Will); expression at 9th; first boon at 10th; summon monitor at 11th; second boon at 13th; third boon at 16th; immunities at 17th.',
    round='Cast as a cleric; open hard fights with summon monitor; use your expression\'s swift-action defense when threatened.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 18 (16 + 2), Cha 13.'),
           ('Classes', 'Cleric 7, Proctor 10, cleric 3.'),
           ('Alignment', 'Any neutral.')],
    sequence=[['Cleric', 7], ['Proctor', 10], ['Cleric', 3]],
    multiclass='Cleric to 7, all ten proctor levels, then cleric.',
    levels=[
        (1, 'Cleric 1: Alertness, Toughness (human).'),
        (3, 'Cleric 3: Monitor Obedience.'),
        (5, 'Cleric 5: Spell Focus (conjuration).'),
        (7, 'Cleric 7: Augment Summoning. 7 ranks each in Knowledge (planes) and (religion).'),
        (8, 'Proctor 1: monitor familiar, obedience, soultended.'),
        (9, 'Proctor 2: Improved Initiative. Monitor expression.'),
        (10, 'Proctor 3: first monitor boon.'),
        (11, 'Proctor 4: Iron Will. Summon monitor (summon monster VI).'),
        (13, 'Proctor 6: Quicken Spell. Second monitor boon.'),
        (15, 'Proctor 8: Spell Penetration. Summon monster VIII.'),
        (16, 'Proctor 9: third monitor boon.'),
        (17, 'Proctor 10: Greater Spell Penetration. Expression immunities.'),
        (19, 'Cleric 9: Extend Spell.'),
    ],
    items=[('Headband of inspired wisdom', 'Spell DCs and bonus spells.'),
           ('Cloak of resistance', 'Saves.'),
           ('Phylactery of positive channeling', 'Channeling, if you heal (headband slot, so pick one).')],
    weak=['Proctor 1st level adds no casting.',
          'Miss a daily obedience and the class\'s features stop.',
          'Allies find you hard to raise.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('Neither entry feat, Alertness nor Monitor Obedience, is removed or changed by EitR, so entry is the same. The sample build\'s '
              'caster feats read the same in EitR.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build']

ASK = [
    ('story', 'The demigod and the special requirement',
     'Entry needs worship of a monitor demigod, a meeting with a monitor of CR 5 or more, and a declined offer from a celestial or fiend of CR 10 or more. '
     'The reference files hold no demigod descriptions: agree with your GM which demigod you follow, its obedience, its three boons and its favored weapon, and how the meeting happens.'),
    ('cleric', 'A cleric of a monitor demigod',
     'This guide does not say which domains or alignments a monitor demigod allows its clerics. Agree them with your GM before you build the cleric levels.'),
]
TRAPS = [
    ['Monitor boon gives extra uses at 12, 16 and 20 Hit Dice', 'It only gives the boons earlier; it never grants extra uses once your Hit Dice would grant them anyway.'],
    ['The monitor familiar replaces your wizard familiar', 'It works like Improved Familiar, and levels in another familiar class stack with proctor levels.'],
    ['Summon monitor can call any outsider', 'Only the listed monitors for your expression, unless your GM allows others of equal power.'],
    ['Proctor levels add casting at every level', 'Only at 2nd to 10th: 1st level adds none.'],
]
