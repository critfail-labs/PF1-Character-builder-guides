"""Shadowdancer: content. Rules from classes/prestige.md (builder-ref text, CRB pg. 388)."""

NAME, PACKAGE, VERSION, MOTIF = 'Shadowdancer', 'prestige_shadowdancer', '1.0', 'leaf'
TAGLINE = 'a short guide to the shadowdancer prestige class, the shadow-walking skirmisher, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The shadowdancer hides in plain sight from its first level, then gains evasion, uncanny dodge, a shadow companion, short teleports between shadows '
        'and shadow magic. It suits a stealthy rogue-type who wants mobility and defenses, at the cost of three feats (Combat Reflexes, Dodge, Mobility) '
        'and some of the base class\'s progress.')

GLANCE = [
    ('Role', 'Stealth scout and skirmisher: hide in the open near dim light, jump between shadows, and send a shadow to fight beside you.'),
    ('Best way in', 'Any class with Stealth at 5th (enter at 6th). Rogue (Unchained) 5 is the usual route; a ninja, slayer or bard works the same.'),
    ('Strengths', 'Hide in plain sight at 1st; evasion, uncanny dodge and improved evasion; rogue talents; shadow jump; 6 + Int skill ranks.'),
    ('Weaknesses', 'No sneak attack progress; three feat requirements; d8 and 3/4 BAB; many features need dim light; losing the shadow risks a negative level.'),
]
BOTTOM = ('Worth it for a stealth character who will often fight in dim light, or as a short dip for [[Hide in Plain Sight]]. Enter at 6th, and weigh the lost sneak '
          'attack dice against shadow jump, evasion and the shadow companion.')

HOW = {
    'Skills': 'Five ranks in Stealth (character level 5) and two in Perform (dance).',
    'Feats': 'Combat Reflexes, Dodge (Dex 13) and Mobility (Dodge): three feats by 5th, or fewer with class bonus feats.',
}
ENTRY = dict(ranks={'Stealth': 5, 'Perform (dance)': 2}, feats=['Combat Reflexes', 'Dodge', 'Mobility'])

ROUTES = [
    dict(name='Rogue (Unchained) 5', how='Stealth and Perform are class skills; feats at 1st, 3rd and 5th cover the three requirements.', sequence=[['Rogue (Unchained)', 5]]),
    dict(name='Fighter 5', how='Bonus feats make the feats easy; Stealth is cross-class but needs only one rank a level.', sequence=[['Fighter', 5]]),
    dict(name='Ninja 5', how='As the rogue; ninja tricks stall.', sequence=[['Ninja', 5]]),
    dict(name='Bard 5', how='Perform is a class skill; bardic performance and spells stall.', sequence=[['Bard', 5]]),
]

FEATURES_INTRO = ('Proficient with club, crossbows, daggers, dart, mace, morningstar, quarterstaff, rapier, sap, shortbows and short sword, and light armor (no shields). '
                  'No spellcasting or sneak attack advance. Darkvision 60 ft. at 2nd (+30 ft. if you have it). Improved uncanny dodge (5th) and '
                  'improved evasion (10th) are rated with uncanny dodge and evasion.')
FEATURES = '''
5 | Hide in Plain Sight | Use Stealth while observed, within 10 ft. of dim light, with nothing to hide behind (not in your own shadow). The reason to dip one level. | db=Hide in Plain Sight (Su)
4 | Shadow Jump | From 4th, teleport between areas of dim light as dimension door: 40 ft. a day at 4th, doubling every two levels to 320 ft. at 10th, in 10-ft. increments. | db=Shadow Jump (Su)
4 | Evasion | At 2nd, no damage on a successful Reflex save for half, in light or no armor. Improved evasion at 10th. | db=Evasion (Ex)
3 | Summon Shadow | At 3rd, a shadow companion with half your hit points, your BAB and base saves. If it is destroyed or dismissed, DC 15 Fortitude or a permanent negative level, and no new one for 30 days. | db=Summon Shadow (Su)
3 | Rogue Talent | At 3rd, 6th and 9th, a rogue talent (advanced talents if you have that rogue feature). |
3 | Uncanny Dodge | At 2nd, not caught flat-footed; improved uncanny dodge at 5th (not flanked). If you already have it, you get the improved version. | db=Uncanny Dodge (Ex)
3 | Shadow Call | From 4th, shadow conjuration at your shadowdancer level, 1/day plus 1 per two levels; greater shadow conjuration at 10th. Cha-based DC. | db=Shadow Call (Sp)
3 | Shadow Master | At 10th, in dim light: DR 10/-, +2 luck on saves, and critical hits blind foes in dim light for 1d6 rounds. | db=Shadow Master (Su)
2 | Defensive Roll | At 5th, once a day, try to avoid a lethal blow (as the rogue advanced talent). | db=Defensive Roll (Ex)
2 | Slippery Mind | At 7th, as the rogue advanced talent: a second save against enchantments. | db=Slippery Mind (Ex)
2 | Shadow Power | At 8th, shadow evocation at your shadowdancer level, 1/day (2/day at 10th). | db=Shadow Power (Sp)
1 | Shadow Illusion | At 3rd, silent image once a day per two levels. | db=Shadow Illusion (Sp)
'''

FEEDERS = '''
4 | Rogue (Unchained) | Stealth, Perform and skills; finesse training. Gives up sneak attack progress while a shadowdancer.
3 | Ninja | Same timing; ki and tricks stall.
3 | Slayer | Full BAB and Stealth; studied target and sneak attack stall.
3 | Fighter | Feats are easy, but you lose fighter features; good for a one-level dip into hide in plain sight later.
2 | Bard | Has Perform; spells and performance stall.
2 | Monk | Monk bonus feats can include Dodge, Combat Reflexes and (from 6th) Mobility, but flurry and ki stall.
'''

PATH_ROUTE = 'Rogue (Unchained) 5'
PATH = dict(
    name='Shadow skirmisher', rating=3, tags=['stealth', 'melee'],
    pitch='A human Unchained rogue 5 who enters at 6th, fights from hiding with a rapier, jumps between shadows, and returns to rogue at 16th.',
    online='Enters at 6th (hide in plain sight); evasion at 7th; shadow companion at 8th; shadow jump at 9th; shadow master at 15th.',
    round='Hide in plain sight, then sneak attack from stealth or with a flank set up by your shadow; shadow jump out when cornered.',
    build=[('Race', 'Human: a bonus feat and +2 Dex.'),
           ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 13, Wis 12, Cha 14.'),
           ('Classes', 'Rogue (Unchained) 5, shadowdancer 10, rogue (Unchained) 5. Sneak attack +5d6 at 20th.'),
           ('Weapon', 'Rapier with finesse training (Dex to damage from rogue 3).')],
    sequence=[['Rogue (Unchained)', 5], ['Shadowdancer', 10], ['Rogue (Unchained)', 5]],
    multiclass='Unchained rogue to 5, all ten shadowdancer levels, then rogue.',
    levels=[
        (1, 'Rogue 1: Dodge, Combat Reflexes (human).'),
        (2, 'Rogue 2: (T) Fast Stealth.'),
        (3, 'Rogue 3: Mobility.'),
        (5, 'Rogue 5: Weapon Focus (rapier). Stealth 5 ranks, Perform (dance) 2 ranks.'),
        (6, 'Shadowdancer 1: hide in plain sight.'),
        (7, 'Shadowdancer 2: Spring Attack. Evasion, uncanny dodge.'),
        (8, 'Shadowdancer 3: summon shadow; (T) Combat Trick.'),
        (9, 'Shadowdancer 4: Improved Initiative. Shadow jump.'),
        (11, 'Shadowdancer 6: Iron Will.'),
        (13, 'Shadowdancer 8: Improved Critical (rapier).'),
        (15, 'Shadowdancer 10: Critical Focus. Shadow master.'),
        (17, 'Rogue 7: Great Fortitude.'),
        (19, 'Rogue 9: Toughness.'),
    ],
    items=[('Cloak of elvenkind or shadow armor', 'More Stealth.'),
           ('Agile rapier', 'Dex to damage if finesse training covers another weapon.'),
           ('Sunrod or darkness tools', 'Control where the dim light is: most features need it.')],
    weak=['Sneak attack stays at +3d6 for ten levels.',
          'Hide in plain sight, shadow jump and shadow master need dim light: plan for brightly lit fights.',
          'A destroyed shadow costs a save against a permanent negative level.'],
    eitr='Mobility is removed (Dodge now includes it), so this path needs the entry ruling ({{label:ask}} #{eitr}); Spring Attack then needs only Dex 13, Dodge and BAB +4.',
    ask=[1],
)

EITR_INTRO = 'EitR removes one of the shadowdancer\'s three required feats (Mobility) and changes another (Dodge).'
EITR_EXTRA = []
EITR_NOT = ['Class features', 'Skill requirements', 'Combat Reflexes']

ASK = [
    ('eitr', 'Shadowdancer entry under EitR',
     'EitR merges Mobility into Dodge but never mentions prestige classes. Agree what meets "Mobility": the lightest ruling is that Dodge (which now '
     'includes it) does; EitR\'s own swap table gives Spring Attack.'),
]
TRAPS = [
    ['Hide in plain sight works anywhere', 'Only within 10 ft. of dim light, and never in your own shadow.'],
    ['Shadow jump is a set number of jumps a day', 'It is a total distance a day, split into 10-ft. increments: even a short jump uses at least 10 ft.'],
    ['The shadow companion is free to lose', 'If it is destroyed or dismissed, save (DC 15 Fortitude) or gain a permanent negative level, and no new shadow for 30 days.'],
    ['Shadowdancer levels add sneak attack', 'They do not; take rogue talents instead.'],
]
