"""MathFinder Delver: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide; Seekers of Secrets)."""

NAME, PACKAGE, VERSION, MOTIF = 'MathFinder Delver', 'prestige_pathfinder_delver', '1.1', 'key'
PREVIOUS = '1.0 (rules review: Knowledge (history) is not a rogue class skill, so not every entry skill fits a rogue)'
TAGLINE = 'a short guide to the MathFinder Delver prestige class, the trap-beating tomb explorer, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The MathFinder Delver is a d8, 3/4 BAB explorer with good Reflex and 8 + Int skills, built to beat traps and tomb guardians. '
        'It adds bardic knowledge (stacking), + half level on Disable Device, Perception and initiative, taking 10 on Disable Device and '
        'Stealth at any time, trap sense, a favored-enemy bonus against constructs, oozes and undead, delaying traps you trigger, '
        'cheating death once a day, save rerolls, true seeing, and an immediate-action standard action at 10th. Entry needs four skills '
        'and a significant historical find.')

GLANCE = [
    ('Role', 'Trap expert and tomb raider with strong skills and survival tricks.'),
    ('Best way in', 'Rogue 5 (enter at 6th): every entry skill but Knowledge (history) is a class skill; trapfinding and trap sense stack.'),
    ('Strengths', '8 + Int skills; master explorer and vigilant combatant add half level to key checks; left for dead once a day; fortunate soul rerolls; true seeing at 9th.'),
    ('Weaknesses', 'No sneak attack or talents for ten levels; little added combat power; guardbreaker scales slowly; much of the class only matters in dungeons.'),
]
BOTTOM = ('A fair pick for a dungeon-heavy campaign: enter at 6th as a rogue, and lean on [[Master Explorer]], [[Left for Dead]] and '
          '[[Fortunate Soul]]. In a game with few traps, a straight rogue keeps more damage.')

HOW = {
    'Skills': 'Acrobatics 5, Disable Device 4, Knowledge (history) 4 and Perception 5 ranks: 5th level at the earliest.',
    'Special': 'Recover an object of historical significance from an ancient site and have it verified at a MathFinder Lodge: a story event.',
}
ENTRY = dict(ranks={'Acrobatics': 5, 'Disable Device': 4, 'Knowledge (history)': 4, 'Perception': 5},
             other=['a verified historical find'])

ROUTES = [
    dict(name='Rogue 5', how='Every entry skill but Knowledge (history) is a class skill; trap sense stacks; sneak attack and talents stall.', sequence=[['Rogue', 5]]),
    dict(name='Bard 5', how='Bardic knowledge stacks; Disable Device is cross-class; spells stall.', sequence=[['Bard', 5]]),
    dict(name='Investigator 5', how='Every skill fits; inspiration and studied combat stall.', sequence=[['Investigator', 5]]),
    dict(name='Ranger 5', how='Perception fits, but Acrobatics, Disable Device and Knowledge (history) are cross-class; guardbreaker stacks with favored enemy.', sequence=[['Ranger', 5]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. d8, 3/4 BAB, good Reflex, 8 + Int skills.')
FEATURES = '''
4 | Master Explorer | + half class level on Disable Device and Perception; disarm complex traps in half the time; open locks as a standard action; take 10 on Disable Device and Stealth at any time; disarm magical traps. | db=Master Explorer (Ex)
4 | Left for Dead | At 5th, once a day, an attack or effect that would kill you leaves you at -1 hp, stable and seemingly dead. | db=Left for Dead (Su)
3 | Fortunate Soul | At 6th, reroll a save once a day (twice at 10th), before the result is known. | db=Fortunate Soul (Su)
3 | Vigilant Combatant | At 4th, + half class level on initiative. | db=Vigilant Combatant (Ex)
3 | Nick of Time | At 10th, once a day, take a standard action as an immediate action. | db=Nick of Time (Ex)
3 | True Seeing | At 9th, true seeing once a day. | db=True Seeing (Sp)
3 | Bardic Knowledge | As the bard\'s, stacking with other bardic knowledge levels. | db=Bardic Knowledge (Ex)
2 | Thrilling Escape | At 3rd, delay a trap you just triggered with a Disable Device check; 1/day, up to 3/day at 9th. | db=Thrilling Escape (Ex)
2 | Guardbreaker | At 3rd, your trap sense bonus works as a favored enemy bonus against constructs, oozes and undead. | db=Guardbreaker (Ex)
2 | Trap Sense | As the rogue\'s, stacking; +1 at 2nd, rising every 3 levels. | db=Trap Sense (Ex)
2 | Surefooted | At 2nd, move through nonmagical difficult terrain at normal speed. | db=Surefooted (Ex)
1 | Resourceful Disabler | At 4th, Disable Device without tools at no penalty. | db=Resourceful Disabler (Ex)
'''

FEEDERS = '''
4 | Rogue | Every entry skill but Knowledge (history) fits and trap features stack; sneak attack and talents stall.
3 | Investigator | Skills fit; inspiration and studied combat stall.
3 | Bard | Bardic knowledge stacks; casting stalls ten levels.
2 | Ranger | Guardbreaker stacks with favored enemy, but key skills are cross-class.
'''

PATH_ROUTE = 'Rogue 5'
PATH = dict(
    name='Tomb raider', rating=3, tags=['skills', 'skirmisher'],
    pitch='A human rogue 5 with a rapier who enters at 6th, takes all ten delver levels for trap mastery and survival, and finishes as a rogue.',
    online='Online at 6th (master explorer); thrilling escape at 8th; vigilant combatant at 9th; left for dead at 10th; fortunate soul at 11th; true seeing at 14th.',
    round='Scout and disarm traps; in combat, flank for the rogue\'s sneak attack; reroll a failed save with fortunate soul.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 14, Wis 13, Cha 12.'),
           ('Classes', 'Rogue 5, MathFinder Delver 10, rogue 5.'),
           ('Find', 'An ancient relic, such as an ioun stone, verified at a lodge.')],
    sequence=[['Rogue', 5], ['MathFinder Delver', 10], ['Rogue', 5]],
    multiclass='Rogue to 5, all ten delver levels, then rogue.',
    levels=[
        (1, 'Rogue 1: Weapon Finesse, Improved Initiative (human).'),
        (3, 'Rogue 3: Weapon Focus (rapier).'),
        (5, 'Rogue 5: Dodge. 5 ranks each in Acrobatics and Perception, 4 each in Disable Device and Knowledge (history).'),
        (6, 'MathFinder Delver 1: bardic knowledge, master explorer.'),
        (7, 'MathFinder Delver 2: Mobility. Surefooted, trap sense.'),
        (8, 'MathFinder Delver 3: thrilling escape, guardbreaker.'),
        (9, 'MathFinder Delver 4: Combat Reflexes. Resourceful disabler, vigilant combatant.'),
        (10, 'MathFinder Delver 5: left for dead.'),
        (11, 'MathFinder Delver 6: Iron Will. Fortunate soul.'),
        (13, 'MathFinder Delver 8: Improved Critical (rapier).'),
        (14, 'MathFinder Delver 9: true seeing.'),
        (15, 'MathFinder Delver 10: Toughness. Nick of time.'),
        (17, 'Rogue 7: Lightning Reflexes.'),
        (19, 'Rogue 9: Great Fortitude.'),
    ],
    items=[('Masterwork thieves\' tools', 'Disable Device.'),
           ('+1 agile rapier', 'Dex to damage.'),
           ('Cloak of resistance', 'Saves, with fortunate soul as a backup.')],
    weak=['Sneak attack and rogue talents stall for ten levels.',
          'Few combat features of its own.',
          'Most features need traps and tombs to shine.'],
    eitr='Under EitR, Weapon Finesse is removed (the rapier uses Dex to hit anyway) and Mobility merges into Dodge, so the 1st- and 7th-level picks go to other feats.',
    ask=[1],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry, and no class feature names a changed feat. In the sample build, '
              'Weapon Finesse, Mobility, Weapon Focus and Improved Critical change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('find', 'The historical find',
     'Entry needs a significant relic, verified at a MathFinder Lodge. Agree with your GM what counts and when your character can present it.'),
]
TRAPS = [
    ['Left for dead works against anything', 'Only against a melee attack, ranged attack, or effect with a saving throw, once a day.'],
    ['Fortunate soul is used after seeing the result', 'You must choose before the result is revealed, and take the new roll.'],
    ['Guardbreaker adds to all attacks', 'Only against constructs, oozes and undead, at your trap sense bonus.'],
    ['Surefooted ignores magical terrain', 'Magically altered ground still affects you.'],
]
