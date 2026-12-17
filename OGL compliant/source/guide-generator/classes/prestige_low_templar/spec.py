"""Low Templar: content. Rules from classes/prestige.md (builder-ref text, Hidden Middle Sea World Guide)."""

NAME, PACKAGE, VERSION, MOTIF = 'Low Templar', 'prestige_low_templar', '1.2', 'lance'
PREVIOUS = '1.1 (fourth rules pass: sample build names the tactician and greater tactician teamwork feats)'
TAGLINE = 'a short guide to the Low Templar prestige class, the opportunist knight of the Hidden Demon Rift crusade, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Low Templar is a full-BAB, d10 mounted warrior with good Fortitude and 2 + Int skills, proficient with every armor and '
        'martial weapon. It adds a bonus against chaotic evil outsiders, +2 on Bluff and Disguise, +2 on combat maneuvers and crit '
        'effects that stagger or blind, +2d6 sneak attack, a free swift-action attack whenever a melee hit drops a foe, easier '
        'withdrawals, and a planar cohort at 10th. Entry needs Mounted Combat, Weapon Focus and three skills, so most martial '
        'characters enter at 6th.')

GLANCE = [
    ('Role', 'Mounted bruiser who keeps swinging after every kill and fights demons.'),
    ('Best way in', 'Cavalier 5 (enter at 6th): Bluff and Ride are class skills, and the feats fit a lancer; the 2 Knowledge ranks are cross-class.'),
    ('Strengths', 'Full BAB and d10; ruthless gives a swift-action attack (+ character level damage) after each drop; +2 on all combat maneuvers; sneak attack +2d6; a planar cohort at 10th.'),
    ('Weaknesses', 'Crusader only works against chaotic evil outsiders; 2 + Int skills; cavalier mount and challenge stall ten levels; many features are social.'),
]
BOTTOM = ('A fair pick for a mounted warrior in a demon-fighting campaign: enter at 6th, take all ten levels for [[Ruthless]] and '
          '[[Crusader]], and gain a planar cohort at 10th. Outside the Hidden Demon Rift, the crusader bonus rarely applies.')

HOW = {
    'Feats': 'Mounted Combat (Ride 1 rank) and Weapon Focus (a martial weapon, BAB +1): two feats.',
    'Skills': 'Bluff 5, Knowledge (nobility or planes) 2 and Ride 5 ranks: 5th level at the earliest.',
}
ENTRY = dict(ranks={'Bluff': 5, 'Knowledge (nobility)': 2, 'Ride': 5}, feats=['Mounted Combat', 'Weapon Focus'])

ROUTES = [
    dict(name='Cavalier 5', how='Bluff and Ride are class skills, Knowledge (nobility or planes) is not; challenge, order and mount stall.', sequence=[['Cavalier', 5]]),
    dict(name='Fighter 5', how='Bonus feats; Ride is a class skill, Bluff and Knowledge are cross-class.', sequence=[['Fighter', 5]]),
    dict(name='Rogue 5', how='Bluff is a class skill, Ride and Knowledge (nobility or planes) are not; full BAB from here on; sneak attack stacks.', sequence=[['Rogue', 5]]),
    dict(name='Paladin 5', how='Ride and Knowledge (nobility) are class skills; Bluff is cross-class; smite and spells stall.', sequence=[['Paladin', 5]]),
]

FEATURES_INTRO = ('Proficient with all simple and martial weapons, all armor and shields. No spellcasting. d10, full BAB, good Fortitude, 2 + Int skills.')
FEATURES = '''
5 | Ruthless | At 6th, when a melee attack kills or drops a foe, make another attack with the same weapon as a swift action, at the same bonus, adding your character level to damage. | db=Ruthless (Ex)
4 | Dirty Fighting | At 2nd, +2 on combat maneuver checks, no penalty with improvised weapons, and a crit can trade extra damage for a d6 effect (staggered, nauseated, blinded and others). | db=Dirty Fighting (Ex)
3 | Crusader | +1 on weapon attacks, weapon damage and Will saves against chaotic evil outsiders; +2 at 4th, +3 at 7th, +4 at 10th. | db=Crusader (Ex)
3 | Sneak Attack | +1d6 at 3rd and +2d6 at 8th; stacks with other sneak attack. | db=Sneak Attack (Ex)
3 | Damnation/Redemption | At 10th, mask a second alignment trait, and a planar cohort of your actual alignment, as if from Leadership. | db=Damnation/Redemption (Su)
2 | Flag of Convenience | +2 on Bluff, Disguise and forgeries; no Leadership penalties for moving on or losing cohorts. | db=Flag of Convenience (Ex)
2 | Path of Darkness/Path of Light | At 5th, ignore one alignment trait for alignment-based effects, and +2 Diplomacy with lawful or good (or chaotic or evil) creatures. | db=Path of Darkness/Path of Light (Su)
2 | Parting Shot | At 9th, withdraw as a move action (moving only your speed). | db=Parting Shot (Ex)
1 | Live to Fight Another Day | At 5th by the table (6th in the text), withdraw as a standard action (moving only your speed). | db=Live to Fight Another Day (Ex)
'''

FEEDERS = '''
4 | Cavalier | Bluff and Ride fit and Mounted Combat suits a lancer; challenge and mount stall.
3 | Fighter | Bonus feats and full BAB; Bluff is cross-class; weapon training stalls.
3 | Rogue | Sneak attack stacks and Bluff fits; the low templar adds full BAB and armor.
2 | Paladin | Ride fits, but smite, spells and the code sit poorly with flag of convenience.
'''

PATH_ROUTE = 'Cavalier 5'
PATH = dict(
    name='Hidden Demon Rift lancer', rating=3, tags=['melee', 'mounted'],
    pitch='A human cavalier 5 with a lance who enters at 6th, takes all ten levels for ruthless and the crusader bonus, and finishes as a cavalier.',
    online='Online at 6th (crusader); dirty fighting at 7th; sneak attack at 8th; ruthless at 11th; planar cohort at 15th.',
    round='Charge with Spirited Charge and the lance; when a foe drops, ruthless gives a swift-action follow-up; use dirty fighting crit effects on survivors.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 14.'),
           ('Classes', 'Cavalier 5, Low Templar 10, cavalier 5.'),
           ('Alignment', 'Any.')],
    sequence=[['Cavalier', 5], ['Low Templar', 10], ['Cavalier', 5]],
    multiclass='Cavalier to 5, all ten low templar levels, then cavalier.',
    levels=[
        (1, 'Cavalier 1: Mounted Combat, Power Attack (human); Precise Strike (bonus) from tactician.'),
        (3, 'Cavalier 3: Weapon Focus (lance).'),
        (5, 'Cavalier 5: Ride-By Attack. 5 ranks each in Bluff and Ride, 2 in Knowledge (nobility).'),
        (6, 'Low Templar 1: crusader +1, flag of convenience.'),
        (7, 'Low Templar 2: Spirited Charge. Dirty fighting.'),
        (8, 'Low Templar 3: sneak attack 1d6.'),
        (9, 'Low Templar 4: Improved Critical (lance). Crusader +2.'),
        (10, 'Low Templar 5: path of light, live to fight another day.'),
        (11, 'Low Templar 6: Toughness. Ruthless.'),
        (12, 'Low Templar 7: crusader +3.'),
        (13, 'Low Templar 8: Critical Focus. Sneak attack 2d6.'),
        (14, 'Low Templar 9: parting shot.'),
        (15, 'Low Templar 10: Staggering Critical. Crusader +4, redemption and a planar cohort.'),
        (16, 'Cavalier 6: Dodge (bonus).'),
        (17, 'Cavalier 7: Lightning Reflexes.'),
        (19, 'Cavalier 9: Great Fortitude; Outflank (bonus) from greater tactician.'),
    ],
    items=[('+1 lance', 'Charges and crits.'),
           ('Belt of giant strength', 'Attack and damage.'),
           ('Barding for your mount', 'The mount\'s progress stalls; protect it.')],
    weak=['Cavalier mount, challenge and order stall for ten levels.',
          'Crusader only works against chaotic evil outsiders.',
          'Few skill ranks for a class with many social features.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), and Weapon Focus and Improved Critical cover a whole weapon group; take Iron Will at 1st instead.',
    ask=[1, 2],
)

EITR_INTRO = ('Under EitR, Weapon Focus covers a whole weapon group, so it still meets the requirement; Mounted Combat is unchanged. In the sample build, '
              'Power Attack, Weapon Focus and Improved Critical change.')
EITR_EXTRA = []
EITR_NOT = ['The skill requirements', 'Class features']

ASK = [
    ('demons', 'How many chaotic evil outsiders?',
     'Crusader only works against chaotic evil outsiders, and the class is built for the Hidden Demon Rift crusade. Agree with your GM how often the campaign will face demons.'),
    ('cohort', 'The planar cohort',
     'At 10th you gain a planar cohort as if from Leadership. Agree with your GM which outsider, its level, and how it is run at the table.'),
]
TRAPS = [
    ['Ruthless works with ranged attacks', 'Only after a melee attack kills or drops a foe, and the extra attack uses the same weapon.'],
    ['Crusader works against any evil outsider', 'Only chaotic evil outsiders.'],
    ['Dirty fighting effects stack with crit damage', 'You choose: normal damage and an effect, or the extra crit damage.'],
    ['Parting shot is the Parting Shot feat', 'It is a class feature: withdraw as a move action, moving only your speed.'],
]
