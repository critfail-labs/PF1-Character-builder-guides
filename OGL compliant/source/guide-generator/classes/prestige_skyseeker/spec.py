"""Skyseeker: content. Rules from builder-ref text (Paths of Prestige pg. 50)."""

NAME, PACKAGE, VERSION, MOTIF = 'Skyseeker', 'prestige_skyseeker', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: Pushing Assault is now the ranger 2 style feat and Furious Focus the ranger 6 one)'
TAGLINE = 'a short guide to the Skyseeker prestige class, the dwarven ranger who reclaims the Sky Citadels, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Skyseeker is a full-BAB, d10 dwarven ranger-warrior with good Fortitude and Will and 4 + Int skills. It keeps divine spellcasting '
        'at seven of ten levels, and adds an ancestral weapon that deals +1d6 to +4d6 against giants, goblins and orcs, armor that turns into '
        'touch AC against spells, heavy armor (keeping your combat style), spell resistance for a few rounds a day, darkvision, a weekly '
        'commune, a mettle-like stalwart against Fortitude and Will effects, and at 10th a band of 2 to 5 ghostly dwarf allies. Entry needs '
        'a dwarf (or adopted) ranger with a giant, goblin or orc favored enemy, 2nd-level divine spells and 5 ranks in Knowledge (dungeoneering) '
        'and (history).')

GLANCE = [
    ('Role', 'Dwarf ranger who hunts giants, goblins and orcs in heavy armor.'),
    ('Best way in', 'Ranger 7 (enter at 8th): favored enemy at 1st, 2nd-level spells at 7th.'),
    ('Strengths', 'Full BAB and d10; casting at 7 of 10 levels; +4d6 against the three favored races; heavy armor without losing combat style; spell resistance on demand; stalwart; call to arms.'),
    ('Weaknesses', 'Entry at 8th; animal companion, favored enemy and terrain growth stall; ancestral weapon hits only giants, goblins and orcs.'),
]
BOTTOM = ('A solid pick for a dwarf ranger in a campaign full of giants, goblins or orcs: enter at 8th, keep most of your spells, and add '
          '[[Ancestral Weapon]], [[Runes of Resistance]] and [[Call to Arms]].')

HOW = {
    'Skills': 'Knowledge (dungeoneering) 5 ranks and Knowledge (history) 5 ranks: 5th level at the earliest; (history) is cross-class for a ranger.',
    'Special': 'The favored enemy class feature for giants, goblins or orcs: a ranger\'s 1st-level pick.',
    'Spellcasting': '2nd-level divine spells: ranger 7.',
    'Traits': 'Any dwarf racial trait (so, a dwarf) or the adopted social trait.',
}
ENTRY = dict(ranks={'Knowledge (dungeoneering)': 5, 'Knowledge (history)': 5}, spell={'divine': 2},
             features=[('Favored enemy (giant, goblin or orc)', {'Ranger': 1})],
             other=['a dwarf racial trait or the adopted trait'])

ROUTES = [
    dict(name='Dwarf ranger 7', how='Favored enemy (giant or orc) at 1st; 2nd-level spells at 7th; dwarf traits meet the trait requirement.', sequence=[['Ranger', 7]]),
    dict(name='Adopted ranger 7', how='Any race raised by dwarves, with the adopted trait; otherwise as the dwarf.', sequence=[['Ranger', 7]]),
]

FEATURES_INTRO = ('Proficient with simple and martial weapons, light and medium armor and all shields (tower shields too). +1 level of divine '
                  'spellcasting at levels 2, 3, 4, 6, 7, 8 and 10. Dwarven armor training (at 4th, heavy armor proficiency, and your ranger combat '
                  'style works in heavy armor) is not in the reference feature list, so it is not rated here. d10, full BAB, good Fortitude and Will, '
                  '4 + Int skills.')
FEATURES = '''
4 | Ancestral Weapon | One rune-carved weapon deals +1d6 against giants, goblins and orcs (+2d6 at 4th, +3d6 at 7th, +4d6 at 10th), and adds half level to Intimidate against them. | db=Ancestral Weapon (Su)
4 | Runes of Resistance | At 6th, a move action gives spell resistance 5 + HD in light armor or 10 + HD in medium or heavy, for rounds a day equal to level. | db=Runes of Resistance (Su)
3 | Stalwart | At 9th, a successful Fortitude or Will save against a partial effect negates it, in light, medium or no armor. | db=Stalwart (Ex)
3 | Call to Arms | At 10th, once a day, summon 1d4+1 ghostly dwarves as spiritual ally, sharing your favored enemy and terrain bonuses. | db=Call to Arms (Sp)
3 | Rune-Carved Armor | At 2nd, your armor bonus (up to class level) also counts as deflection to touch AC against spells and spell-like abilities. | db=Rune-Carved Armor (Su)
2 | Commune | At 3rd, commune once a week. | db=Commune (Sp)
2 | Darkvision | At 5th, darkvision 60 ft. (or +30 ft. if you have it); +30 ft. more at 7th. | db=Darkvision (Ex)
1 | Paths of the Ancients | At 8th, immune to maze and never lost underground. | db=Paths of the Ancients (Ex)
1 | Citadel Keeper | Know the direction to the nearest known Sky Citadel at will. | db=Citadel Keeper (Sp)
'''

FEEDERS = '''
4 | Ranger | The only class with favored enemy and 2nd-level divine spells; spells keep rising at 7 of 10 levels; companion and favored enemy growth stall.
'''
FEEDERS_NOTE = 'Only the ranger (and ranger archetypes that keep favored enemy and spells) can enter; other classes would need an archetype or a dip.'

PATH_ROUTE = 'Dwarf ranger 7'
PATH = dict(
    name='Giant-hunter of the high halls', rating=3, tags=['melee', 'defense'],
    pitch='A dwarf ranger 7 with a greataxe who enters at 8th, takes all ten skyseeker levels, and finishes as a ranger.',
    online='Online at 8th (ancestral weapon +1d6); rune-carved armor at 9th; heavy armor at 11th; runes of resistance at 13th; stalwart at 16th; call to arms at 17th.',
    round='Against giants, goblins and orcs: Power Attack with the ancestral greataxe; runes of resistance against a caster; call to arms in a big fight.',
    build=[('Race', 'Dwarf: Con and Wis, darkvision, and the trait requirement.'),
           ('Scores', 'Str 16, Dex 14, Con 16 (14 + 2), Int 13, Wis 14 (12 + 2), Cha 8 (10 – 2).'),
           ('Classes', 'Ranger 7, Skyseeker 10, ranger 3.'),
           ('Alignment', 'Any.')],
    sequence=[['Ranger', 7], ['Skyseeker', 10], ['Ranger', 3]],
    multiclass='Ranger to 7, all ten skyseeker levels, then ranger.',
    levels=[
        (1, 'Ranger 1: Power Attack. Favored enemy (giants).'),
        (2, 'Ranger 2: Pushing Assault (bonus) from combat style.'),
        (3, 'Ranger 3: Weapon Focus (greataxe).'),
        (5, 'Ranger 5: Iron Will.'),
        (6, 'Ranger 6: Furious Focus (bonus) from combat style.'),
        (7, 'Ranger 7: Toughness. 5 ranks each in Knowledge (dungeoneering) and (history).'),
        (8, 'Skyseeker 1: ancestral weapon +1d6, citadel keeper.'),
        (9, 'Skyseeker 2: Improved Critical (greataxe). Rune-carved armor.'),
        (10, 'Skyseeker 3: commune.'),
        (11, 'Skyseeker 4: Critical Focus. Ancestral weapon +2d6, dwarven armor training.'),
        (13, 'Skyseeker 6: Vital Strike. Runes of resistance.'),
        (15, 'Skyseeker 8: Staggering Critical. Paths of the ancients.'),
        (16, 'Skyseeker 9: stalwart.'),
        (17, 'Skyseeker 10: Lightning Reflexes. Ancestral weapon +4d6, call to arms.'),
        (19, 'Ranger 9: Improved Vital Strike.'),
        (20, 'Ranger 10: Shield of Swings (bonus) from combat style.'),
    ],
    items=[('+1 greataxe', 'Your ancestral weapon.'),
           ('Mithral breastplate', 'Medium armor keeps stalwart and gives the full 10 + HD spell resistance.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Entry at 8th.',
          'Ancestral weapon only works on giants, goblins and orcs.',
          'Stalwart does not work in heavy armor.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), so the 1st-level pick and the Power Attack combat style picks change; Weapon Focus and Improved Critical cover the axes group.',
    ask=[1],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry. In the sample build, Power Attack and the feats built on it change.')
EITR_EXTRA = [
    ['Pushing Assault and Furious Focus (sample 2nd, 6th)', 'Both need Power Attack, which EitR removes.', 'Agree whether Risky Strike meets Power Attack for them, or pick other combat style feats.', 'App. I, II'],
]
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('citadels', 'Sky Citadels and dwarven allies',
     'Several features assume a campaign about the dwarven Sky Citadels and their ancient foes. Agree with your GM which citadels are known, and whether a non-dwarf with the adopted trait is welcome.'),
]
TRAPS = [
    ['Ancestral weapon works on every foe', 'Only giants, goblins and orcs (by subtype).'],
    ['Stalwart works in any armor', 'Only light, medium or no armor, and not while helpless.'],
    ['Rune-carved armor adds full armor bonus to touch AC always', 'Only against spells and spell-like abilities, capped at class level, and only in armor.'],
    ['Skyseeker levels add casting at every level', 'Only at 2nd to 4th, 6th to 8th and 10th: seven of ten.'],
]
