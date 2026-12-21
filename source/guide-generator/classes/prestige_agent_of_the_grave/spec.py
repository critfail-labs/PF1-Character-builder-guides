"""Agent of the Grave: content. Rules from classes/prestige.md (builder-ref text, MathFinder #45: Broken Moon pg. 67)."""

NAME, PACKAGE, VERSION, MOTIF = 'Agent of the Grave', 'prestige_agent_of_the_grave', '1.0', 'book'
TAGLINE = 'a short guide to the agent of the grave prestige class, the Hidden Whispering Cult\'s necromancer, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The agent of the grave is a five-level class for evil necromancers of the Hidden Whispering Cult, a cult seeking undeath. It keeps four of five '
        'levels of casting, doubles its levels for controlling undead, adds a negative-energy touch, and slowly makes the caster react to energy '
        'like an undead. It is a villain\'s class first: evil only, and a year in a secret society before entry.')

GLANCE = [
    ('Role', 'Necromancer caster (cleric or wizard) who controls more undead and is preparing to become one.'),
    ('Best way in', 'Cleric 5 (enter at 6th): animate dead is a 3rd-level cleric spell. A wizard needs 4th-level spells, so wizard 7 enters at 8th.'),
    ('Strengths', 'Only five levels, with 4/5 casting; more undead under control; lich\'s touch damages foes and heals undead (and you, from 4th); nondetection or undetectable alignment daily.'),
    ('Weaknesses', 'Evil only, with a year of membership in the Hidden Whispering Cult; one caster level lost; positive energy harms you from 4th, so allies\' cures and channels hurt.'),
]
BOTTOM = ('A good short detour for an evil necromancer cleric in an evil or villain campaign; in most campaigns it is for NPCs. Enter at 6th as a '
          'cleric 5, take all five levels, and plan your healing before [[Negative Energy Affinity]] arrives.')

HOW = {
    'Alignment': 'Any evil. Many campaigns do not allow evil characters; ask first ({{label:ask}} #{camp}).',
    'Skills': 'Knowledge (arcana) and Knowledge (religion), 5 ranks each: both cleric and wizard class skills.',
    'Spells': 'Able to cast animate dead: a 3rd-level cleric or oracle spell (cleric 5th, oracle 6th if it is a spell known), 4th-level for wizards and sorcerers (wizard 7th, sorcerer 8th).',
    'Special': 'A member of the Hidden Whispering Cult for a year: a story requirement only your GM can grant.',
}
ENTRY = dict(ranks={'Knowledge (arcana)': 5, 'Knowledge (religion)': 5}, spell={'any': 3},
             other=['any evil alignment', 'can cast animate dead', 'a year in the Hidden Whispering Cult'])

ROUTES = [
    dict(name='Cleric 5', how='Animate dead at 5th and channel negative energy for Command Undead. The standard route.', sequence=[['Cleric', 5]]),
    dict(name='Oracle 6', how='3rd-level spells at 6th; animate dead must be a spell known (the bones mystery grants it).', sequence=[['Oracle', 6]]),
    dict(name='Wizard 7', how='4th-level spells at 7th; a necromancer wizard has the best spell list for the class\'s secrets.',
         sequence=[['Wizard', 7]], spell={'arcane': 4}),
    dict(name='Sorcerer 8', how='4th-level spells at 8th; animate dead must be a spell known.', sequence=[['Sorcerer', 8]], spell={'arcane': 4}),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. Spells per day: +1 level of an existing spellcasting class at 2nd to 5th; none at 1st. '
                  'Undeath initiate (5th): +5 on checks and saves to become undead, and if a spawn-creating undead kills you, you keep your Intelligence and free will (but usually lose your class levels). Negative energy conduit (3rd): a desecrate aura once a day for 10 minutes per level, and undead you create count as made in desecrate.')
FEATURES = '''
4 | Inspired Necromancy | Agent levels count twice for the Hit Dice of undead you can control with animate dead and similar spells; it does not raise how many you create per casting. | db=Inspired Necromancy (Ex)
4 | Lich's Touch | A melee touch for 1d6 negative energy damage per agent level, 3 + Cha times a day; heals undead minions, and you from 4th. | db=Lich’s Touch (Su)
3 | Secrets of Death | At 5th, add Int-modifier necromancy spells from other lists to your class list (inflict and slay living spells for a wizard, vampiric touch or magic jar for a cleric). | db=Secrets of Death (Ex)
3 | Unholy Fortitude | From your first agent level on, add your Con or Cha bonus to each level's new hit points. | db=Unholy Fortitude (Su)
3 | Death's Shroud | At 4th, nondetection or undetectable alignment once a day at your highest caster level. | db=Death’s Shroud (Su)
2 | Undead Manipulator | At 2nd, your mind-affecting spells treat undead as their original type: charm person works on a human zombie. | db=Undead Manipulator (Ex)
1 | Negative Energy Affinity | At 4th, positive energy harms you and negative energy heals you, as if you were undead. Powerful with lich's touch, dangerous with a healer in the party. | db=Negative Energy Affinity (Ex)
'''

FEEDERS = '''
4 | Cleric | Animate dead at 5th, channel negative energy and Command Undead; loses one caster level.
3 | Wizard | A necromancer gets the most from secrets of death; enters at 8th.
3 | Oracle | Bones mystery grants animate dead; enters at 7th; Cha-based lich\'s touch suits it.
2 | Sorcerer | Enters at 9th; animate dead uses a precious spell known.
'''

PATH_ROUTE = 'Cleric 5'
PATH = dict(
    name='Whispering priest', rating=3, tags=['casting', 'undead'],
    pitch='A human cleric 5 who enters at 6th, takes all five agent levels, and returns to cleric with a large undead retinue.',
    online='Online at 5th (animate dead); enters at 6th; desecrate aura at 8th; secrets of death at 10th.',
    round='Animate and command undead before the fight; buff and control with spells; use lich\'s touch on living foes and to heal your minions.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 12, Dex 10, Con 14, Int 14, Wis 18 (16 + 2), Cha 13.'),
           ('Classes', 'Cleric 5, agent of the grave 5, cleric 10.'),
           ('Gear', 'Onyx for animate dead; a breastplate and a heavy shield.')],
    sequence=[['Cleric', 5], ['Agent of the Grave', 5], ['Cleric', 10]],
    multiclass='Cleric to 5, all five agent levels, then cleric.',
    levels=[
        (1, 'Cleric 1: Command Undead, Spell Focus (necromancy) (human). Channel negative energy.'),
        (3, 'Cleric 3: Extra Channel.'),
        (5, 'Cleric 5: Toughness. Animate dead; five ranks in each Knowledge.'),
        (6, 'Agent of the grave 1: inspired necromancy, lich\'s touch.'),
        (7, 'Agent of the grave 2: Improved Channel.'),
        (9, 'Agent of the grave 4: Greater Spell Focus (necromancy). Negative energy affinity.'),
        (10, 'Agent of the grave 5: secrets of death.'),
        (11, 'Cleric 6: Iron Will.'),
        (13, 'Cleric 8: Quicken Spell.'),
        (15, 'Cleric 10: Spell Penetration.'),
        (17, 'Cleric 12: Greater Spell Penetration.'),
        (19, 'Cleric 14: Improved Initiative.'),
        (20, 'Cleric 15: caster level 19; 9th-level divine spells.'),
    ],
    items=[('Phylactery of negative channeling', 'More channel dice for commanding and healing undead.'),
           ('Pearl of power (3rd level)', 'Another animate dead each day.'),
           ('Rod of extend metamagic', 'Longer-lasting command spells.')],
    weak=['Evil and a secret society: most campaigns will not allow it.',
          'One caster level lost, so 9th-level spells come a level later.',
          'From 4th, cure spells and positive channels hurt you.'],
    eitr='Nothing in the agent of the grave or this build depends on EitR.',
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the agent of the grave: it has no feat requirements, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('camp', 'An evil character and the Hidden Whispering Cult',
     'The class needs an evil alignment and a year in a cult seeking undeath. Agree with your GM whether evil characters are allowed, and how the year '
     'of membership happens in play.'),
    ('heal', 'Healing after negative energy affinity',
     'From 4th, positive energy harms you and negative energy heals you. Agree how party healing works (inflict spells, negative channeling, your lich\'s touch) '
     'before you take the 4th level.'),
]
TRAPS = [
    ['Inspired necromancy lets one casting animate more undead', 'It raises only the total Hit Dice you can control.'],
    ['Lich\'s touch heals you from 1st', 'Only from 4th, with negative energy affinity; before that it heals your undead minions.'],
    ['Unholy fortitude adds hit points for earlier levels', 'Only from your first agent level onward.'],
    ['Undeath initiate keeps your class levels as a spawn', 'You keep Intelligence and free will, but lose your class levels unless the spawn ability says otherwise.'],
]
