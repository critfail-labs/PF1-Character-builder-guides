"""Shackles Pirate: content. Rules from builder-ref text (MathFinder Campaign Setting; D&D 3.5-era)."""

NAME, PACKAGE, VERSION, MOTIF = 'Shackles Pirate', 'prestige_shackles_pirate', '1.0', 'sword'
TAGLINE = 'a short guide to the Shackles Pirate prestige class, the swamp-wise raider of the Shackles coast, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 1

LEAD = ('[3.5e-era] The Shackles Pirate is a d8, 3/4 BAB swamp-and-sea raider with good Reflex and 8 + Int skills. Written for D&D 3.5, '
        'it names 3.5 skills (Use Rope, Move Silently, Tumble) that need converting. It adds slow sneak attack (+1d6 at 3rd, 6th and 9th), '
        'stealth and movement in bogs, long breath-holding, quick appraisal, and from 4th sailing magic: storms count as milder, a grappling '
        'hook stops a ship, you can steer a ship with your mind, and at 10th you can shape a ship out of fog, though only in the Shackles. Entry '
        'needs a nonlawful character with BAB +3, sneak attack +2d6, and 8 ranks in Appraise, Profession (sailor), Swim and Use Rope.')

GLANCE = [
    ('Role', 'Rogue in a pirate campaign set in the Shackles who wants ship tricks.'),
    ('Best way in', 'Rogue 8 (enter at 9th): sneak attack, the skills and the BAB all come by 8th.'),
    ('Strengths', '8 + Int skills; storms and the Eye of Hidden Eye of Storms are easier to sail; shipmind and fogcraft are unique ship powers.'),
    ('Weaknesses', '3.5-era skills need conversion; sneak attack falls behind a rogue\'s (+3d6 in ten levels); most features only matter at sea or in swamps, and fogcraft only in the Shackles; entry at 9th.'),
]
BOTTOM = ('A weak pick outside a Shackles pirate campaign: a rogue gives up two sneak attack dice and every talent for ship tricks. '
          'Take it only if your campaign lives on the water there, for [[Shipmind]] and [[Fogcraft]].')

HOW = {
    'Alignment': 'Any nonlawful.',
    'Base Attack': '+3: 4th level for a rogue.',
    'Skills': 'Appraise, Profession (sailor or boater), Swim and Use Rope, 8 ranks each: 8th level. Use Rope is a 3.5 skill; this guide uses Climb ({{label:ask}} #{convert}).',
    'Special': 'Sneak attack +2d6: rogue 3 or slayer 6.',
}
ENTRY = dict(bab=3, ranks={'Appraise': 8, 'Profession (sailor)': 8, 'Swim': 8, 'Climb': 8},
             features=[('Sneak attack +2d6', {'Rogue': 3, 'Rogue (Unchained)': 3, 'Slayer': 6})],
             other=['any nonlawful alignment'])

ROUTES = [
    dict(name='Rogue 8', how='All four skills are class skills; sneak attack +4d6 by then; talents stall.', sequence=[['Rogue', 8]]),
    dict(name='Unchained rogue 8', how='All four skills are class skills; debilitating injury and talents stall.', sequence=[['Rogue (Unchained)', 8]]),
    dict(name='Slayer 8', how='Sneak attack +2d6 at 6th; Appraise is cross-class; studied target stalls.', sequence=[['Slayer', 8]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting (grappling hooks only, at 7th). The text uses 3.5 skills: read Move Silently and Hide as '
                  'Stealth, Tumble and Balance as Acrobatics, Use Rope as Climb, Spot and Search as Perception ({{label:ask}} #{convert}). '
                  'd8, 3/4 BAB, good Reflex, 8 + Int skills.')
FEATURES = '''
3 | Sneak Attack | +1d6 at 3rd, +2d6 at 6th, +3d6 at 9th; stacks with other sneak attack. | db=Sneak Attack (Ex)
2 | Shipmind | At 8th, once a day, control and sense your ship with a thought for 1 round per level; your body is helpless meanwhile. | db=Shipmind (Su)
2 | Fogcraft | At 10th, once a day and only in the Shackles, shape a ship of fog that sails over water or land for 2 to 10 hours. | db=Fogcraft (Su)
2 | Navigate Maelstrom | At 4th, storms count as one category milder for sailing, and the Eye of Hidden Eye of Storms as mere bad weather. | db=Navigate Maelstrom (Su)
1 | Grapple Ship | At 7th, a grappling hook and an opposed Strength check stop a ship for a few rounds. | db=Grapple Ship (Su)
1 | Sodden Stealth | +2 (later +4, +6) on stealth checks in marshes, bogs and swamps. | db=Sodden Stealth (Ex)
1 | Bogstep | At 2nd, move through bogs with little penalty. | db=Bogstep (Ex)
1 | Deep Breath | At 2nd, hold your breath for three times your Constitution score in rounds. | db=Deep Breath (Ex)
1 | Quick Appraise | Appraise an item in 1 round. | db=Quick Appraise (Ex)
'''

FEEDERS = '''
2 | Rogue | All four skills fit and sneak attack is ready by 3rd; talents and two sneak attack dice are lost.
2 | Rogue (Unchained) | As rogue; debilitating injury stops rising.
1 | Slayer | Sneak attack comes at 6th; full BAB and studied target stall; Appraise is cross-class.
'''

PATH_ROUTE = 'Rogue 8'
PATH = dict(
    name='Eye-runner', rating=1, tags=['skills', 'utility'],
    pitch='A human rogue 8 with a rapier who enters at 9th, takes all ten pirate levels for the ship powers, and finishes as a rogue.',
    online='Online at 9th (quick appraise); bogstep at 10th; navigate maelstrom at 12th; grapple ship at 15th; shipmind at 16th; fogcraft at 18th.',
    round='Flank for sneak attack with a rapier; at sea, steer with shipmind and stop a fleeing ship with grapple ship.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 14, Wis 13, Cha 12.'),
           ('Classes', 'Rogue 8, Shackles Pirate 10, rogue 2.'),
           ('Alignment', 'Any nonlawful.')],
    sequence=[['Rogue', 8], ['Shackles Pirate', 10], ['Rogue', 2]],
    multiclass='Rogue to 8, all ten pirate levels, then rogue.',
    levels=[
        (1, 'Rogue 1: Weapon Finesse, Toughness (human).'),
        (2, 'Rogue 2: fast stealth (talent).'),
        (3, 'Rogue 3: Weapon Focus (rapier).'),
        (4, 'Rogue 4: trap spotter (talent).'),
        (5, 'Rogue 5: Dodge.'),
        (6, 'Rogue 6: surprise attack (talent).'),
        (7, 'Rogue 7: Mobility.'),
        (8, 'Rogue 8: ledge walker (talent). 8 ranks each in Appraise, Profession (sailor), Swim and Climb.'),
        (9, 'Pirate 1: Combat Reflexes. Quick appraise, sodden stealth.'),
        (11, 'Pirate 3: Improved Critical (rapier). Sneak attack +1d6.'),
        (13, 'Pirate 5: Spring Attack. Sodden stealth +4.'),
        (15, 'Pirate 7: Critical Focus. Grapple ship.'),
        (17, 'Pirate 9: Lightning Reflexes. Sneak attack +3d6.'),
        (18, 'Pirate 10: fogcraft.'),
        (19, 'Rogue 9: Great Fortitude.'),
    ],
    items=[('+1 rapier', 'Sneak attack and the critical feats.'),
           ('Cloak of the manta ray', 'Underwater movement and breathing at sea.'),
           ('Belt of incredible dexterity', 'Attack, AC, Reflex and Stealth.')],
    weak=['Sneak attack falls two dice behind a rogue.',
          'Most features only matter at sea or in swamps.',
          'Fogcraft works only in the Shackles.'],
    eitr='Under EitR, Weapon Finesse is removed (Dex to hit with light weapons is free), so the 1st-level pick goes elsewhere; Dodge includes Mobility, so the 7th-level pick is free; Spring Attack needs only Dex 13, Dodge and BAB +4; Weapon Focus and Improved Critical cover the light blades group.',
    ask=[1],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry. In the sample build, the finesse and mobility feats change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('convert', 'Converting a 3.5-era class',
     'The class uses 3.5 skills (Use Rope, Move Silently, Hide, Tumble, Balance, Jump, Spot, Search, Gather Information). Agree a conversion before play; this guide uses Climb for Use Rope, Stealth for Move Silently and Hide, Acrobatics for Tumble, Balance and Jump, Perception for Spot and Search, and Diplomacy for Gather Information.'),
]
TRAPS = [
    ['Sneak attack keeps pace with a rogue', 'Only +3d6 over ten levels, against +5d6 for ten rogue levels.'],
    ['Fogcraft works anywhere', 'Only in the Shackles, once a day.'],
    ['Shipmind lets you fight while steering', 'Your body is helpless while it lasts.'],
    ['Grapple ship needs no roll', 'You must hit the ship and win an opposed Strength check.'],
]
