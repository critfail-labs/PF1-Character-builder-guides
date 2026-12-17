"""Stalwart Defender: content. Rules from classes/prestige.md (builder-ref text, APG pg. 277)."""

NAME, PACKAGE, VERSION, MOTIF = 'Stalwart Defender', 'prestige_stalwart_defender', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: warpriest entry level)'
TAGLINE = 'a short guide to the stalwart defender prestige class, the immovable guardian, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The stalwart defender plants his feet and refuses to fall: a d12, full-BAB tank whose defensive stance trades movement for AC, '
        'Strength, Constitution and a set of defensive powers, with damage reduction on top. It is very hard to kill, but it holds one square, '
        'and enemies that can go around it will.')

GLANCE = [
    ('Role', 'Front-line defender: high AC, hit points and DR, holding a doorway or guarding the party\'s casters.'),
    ('Best way in', 'Fighter 7 (enter at 8th): BAB +7, armor proficiency, and general feats for Endurance and Toughness, with Dodge as a bonus feat.'),
    ('Strengths', 'd12 and full BAB; dodge AC bonus always on; up to DR 5/— (more with adamantine armor); uncanny dodge; five defensive powers.'),
    ('Weaknesses', 'You cannot move in your stance (until a 5-foot step at 9th); limited rounds per day and fatigue after; no damage features; '
                   'enemies can ignore you.'),
]
BOTTOM = ('Take it for a fighter who wants to be the wall. Enter at 8th as a fighter 7, choose defensive powers that stop the hits you fear '
          'most, and plan for fights where foes have to come to you. [[Defensive Stance]] is the class.')

HOW = {
    'Base Attack Bonus': '+7: full-BAB classes at 7th, 3/4-BAB classes at 10th (so they enter at 11th).',
    'Feats': 'Dodge (Dex 13), Endurance and Toughness. Only Dodge is a combat feat, so a fighter still spends two general feats.',
    'Special': 'Proficiency with light and medium armor: fighter, paladin, cavalier, ranger, barbarian and most martial classes have it; '
               'a brawler or monk needs a feat.',
}
ENTRY = dict(bab=7, feats=['Dodge', 'Endurance', 'Toughness'], other=['proficient with light and medium armor'])

ROUTES = [
    dict(name='Fighter 7', how='BAB +7 at 7th; Dodge as a bonus feat, Endurance and Toughness in general slots. The standard route.',
         sequence=[['Fighter', 7]]),
    dict(name='Paladin 7', how='BAB +7 at 7th; divine grace and lay on hands make an even sturdier defender, though spells and mercies stall.',
         sequence=[['Paladin', 7]]),
    dict(name='Barbarian (Unchained) 7', how='BAB +7 at 7th, but you cannot be in a defensive stance while raging, so rage and the stance compete.',
         sequence=[['Barbarian (Unchained)', 7]]),
    dict(name='Cavalier 7', how='BAB +7 at 7th; challenge and the mount stall, and a mount fits badly with a class that stands still.',
         sequence=[['Cavalier', 7]]),
]

FEATURES_INTRO = ('Proficient with all simple and martial weapons, all armor and all shields, tower shields included.')
FEATURES = '''
5 | Defensive Stance | Free action to enter, 4 + Con modifier rounds a day, +2 a level after 1st: +2 dodge AC, +4 morale Str and Con, +2 morale on Will saves. You cannot move from your square by any means while in it, cannot use it while raging, and are fatigued for twice the rounds afterward. | db=Defensive Stance (Ex)
4 | Defensive Powers | Five, at 2nd, 4th, 6th, 8th and 10th, working only in the stance. Best picks: intercept (take an adjacent ally's hit), increased damage reduction (twice, from 6th), mighty resilience (negate one critical or sneak attack, from 6th), clear mind (reroll a Will save) and internal fortitude (immune to sickened and nauseated). Avoid roused defense: you are exhausted for 10 minutes per round in the stance. | db=Defensive Powers (Ex)
4 | Damage Reduction | DR 1/— at 5th, 3/— at 7th, 5/— at 10th. DR from armor (but no other source) adds to it: adamantine full plate makes DR 6/— at 7th. | db=Damage Reduction (Ex)
4 | AC Bonus | A dodge bonus to AC, always on: +1 at 1st, +2 at 4th, +3 at 7th, +4 at 10th. | db=AC Bonus (Ex)
3 | Uncanny Dodge | At 3rd, never flat-footed; a second source gives improved uncanny dodge. | db=Uncanny Dodge (Ex)
3 | Improved Uncanny Dodge | At 7th, cannot be flanked except by a rogue four or more levels higher. | db=Improved Uncanny Dodge (Ex)
3 | Mobile Defense | At 9th, one 5-foot step a round without losing the stance. | db=Mobile Defense (Ex)
2 | Last Word | At 10th, once a day in the stance, a melee attack in response to a blow that would drop or kill you, rolling the weapon dice twice. | db=Last Word (Ex)
'''

FEEDERS = '''
4 | Fighter | Bonus feats pay for Dodge and the armor and shield feats; enters at 8th, and returns to fighter for Weapon Training after.
3 | Paladin | Divine grace plus the stance makes huge saves; lay on hands heals you in place. Spells and mercies stall.
2 | Cavalier | Same timing; the mount and charges fit poorly with a class that stands still.
2 | Barbarian (Unchained) | d12 and full BAB, but the stance cannot be used while raging, so the two features compete.
2 | Brawler | Full BAB, but needs a feat for medium armor proficiency.
2 | Warpriest | Enters at 11th; blessings and fervor heal and buff you in place, but casting stalls.
'''

PATH_ROUTE = 'Fighter 7'
PATH = dict(
    name='Dwarven shield wall', rating=3, tags=['melee', 'defense'],
    pitch='A dwarf fighter 7 with a waraxe and heavy shield who enters at 8th and guards allies with Bodyguard, intercept and In Harm\'s Way.',
    online='Online at 8th (defensive stance); DR 3/— and improved uncanny dodge at 14th; last word at 17th.',
    round='Step in front of the casters, enter the stance and full attack; use Bodyguard or intercept when an ally is hit. Move before you stand.',
    build=[('Race', 'Dwarf: +2 Con and Wis, -2 Cha; weapon familiarity makes the dwarven waraxe a martial weapon.'),
           ('Scores', 'Str 17, Dex 13, Con 16 (14 + 2), Int 12, Wis 14 (12 + 2), Cha 8 (10 - 2).'),
           ('Classes', 'Fighter 7, stalwart defender 10, fighter 3.'),
           ('Gear', 'Dwarven waraxe, heavy steel shield, full plate (adamantine when you can afford it).')],
    sequence=[['Fighter', 7], ['Stalwart Defender', 10], ['Fighter', 3]],
    multiclass='Fighter to 7, all ten stalwart defender levels, then fighter.',
    levels=[
        (1, 'Fighter 1: Endurance, Dodge (bonus).'),
        (2, 'Fighter 2: Weapon Focus (dwarven waraxe) (bonus).'),
        (3, 'Fighter 3: Toughness.'),
        (4, 'Fighter 4: Weapon Specialization (dwarven waraxe) (bonus).'),
        (5, 'Fighter 5: Power Attack.'),
        (6, 'Fighter 6: Shield Focus (bonus).'),
        (7, 'Fighter 7: Combat Reflexes.'),
        (8, 'Stalwart Defender 1: defensive stance, AC bonus +1.'),
        (9, 'Stalwart Defender 2: Bodyguard. Power: clear mind.'),
        (11, 'Stalwart Defender 4: Iron Will. Power: internal fortitude.'),
        (13, 'Stalwart Defender 6: In Harm\'s Way. Power: mighty resilience.'),
        (15, 'Stalwart Defender 8: Improved Critical (dwarven waraxe). Power: increased damage reduction.'),
        (17, 'Stalwart Defender 10: Great Fortitude. Power: increased damage reduction. DR 5/—, last word.'),
        (18, 'Fighter 8: Greater Weapon Focus (dwarven waraxe) (bonus).'),
        (19, 'Fighter 9: Improved Iron Will.'),
        (20, 'Fighter 10: Critical Focus (bonus).'),
    ],
    items=[('Adamantine full plate', 'Its DR 3/— adds to the class DR from 5th.'),
           ('Belt of mighty constitution', 'More stance rounds a day (the stance\'s own +4 Con does not add rounds).'),
           ('Cloak of resistance', 'Saves are what get past a high AC.')],
    weak=['You hold one square: flying, ranged or mobile foes can ignore you.',
          'The stance runs out, and you are fatigued afterward.',
          'Little damage of its own; you rely on fighter feats.'],
    eitr='Dodge now includes Mobility, so the entry costs the same feat but gives more; Power Attack is removed (Risky Strike is free), which '
         'frees the 5th-level feat. EitR\'s Defensive Stance option is not this class\'s defensive stance ({{label:ask}} #{stance}).',
    ask=[1],
)

EITR_INTRO = ('EitR touches the stalwart defender lightly: one of its three feats changes, and a free combat option shares the name of its main feature.')
EITR_EXTRA = [
    ['Defensive Stance (combat option)', 'Free at BAB +1 in place of Combat Expertise and fighting defensively: -1 on melee attacks and maneuvers for +1 dodge AC, -2/+2 at BAB +4.',
     'Same name as the class feature, but a different rule ({{label:ask}} #{stance}).', 'App. II'],
    ['Power Attack', 'Removed; Risky Strike is free at BAB +1.', 'Frees the sample build\'s 5th-level feat.', 'App. II'],
]
EITR_NOT = ['Class features', 'Base attack bonus and armor requirements', 'Endurance and Toughness']

ASK = [
    ('stance', 'EitR Defensive Stance and the class defensive stance',
     'Under EitR, "Defensive Stance" is also a free combat option (-1 attack for +1 dodge AC, -2/+2 at BAB +4). The texts never connect them. '
     'Agree that they are separate, and whether the dodge bonuses stack (dodge bonuses normally do).'),
    ('move', 'What counts as moving in the stance',
     'You cannot willingly move from your square by any means, including teleportation or being carried, until mobile defense at 9th. Agree how '
     'forced movement by a foe (bull rush, reposition) interacts: the text ends the stance only when you move under your own power through Bluff or enchantment.'),
]
TRAPS = [
    ['Con from the stance adds stance rounds', 'No: temporary Con, from the stance or bear\'s endurance, never adds rounds per day.'],
    ['The stance works while raging', 'No: it needs emotional calm and cannot be maintained in any rage.'],
    ['Any DR stacks with class DR', 'Only DR from armor adds to it; DR from other sources does not stack.'],
    ['Defensive powers work all the time', 'Only in the stance, and some need an action.'],
    ['You can 5-foot step in the stance from 1st level', 'Only from 9th, with mobile defense.'],
]
