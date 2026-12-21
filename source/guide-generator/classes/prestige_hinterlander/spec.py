"""Hinterlander: content. Rules from classes/prestige.md (builder-ref text, Paths of the Righteous)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hinterlander', 'prestige_hinterlander', '1.1', 'bow'
PREVIOUS = '1.0 (rules review: ranger 6 takes Far Shot; Focused Shot is not on the archery combat style list)'
TAGLINE = 'a short guide to the Hinterlander prestige class, Hidden Hunt God\'s longbow guardian of farms and villages, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Hinterlander is a d10 divine archer that keeps spellcasting at nine of its ten levels. It hands out three archery bonus feats '
        'that ignore prerequisites, a favored enemy with an extra trick (ghost touch arrows against undead, good arrows against evil '
        'outsiders), a bonus to initiative and skills near small settlements, and imbue arrow at 7th. Entry needs 1st-level divine or '
        'arcane spells, Endurance, Weapon Focus (longbow), a worshipper of Hidden Hunt God, and 5 ranks in two skills.')

GLANCE = [
    ('Role', 'Archer of Hidden Hunt God who guards rural settlements and keeps casting.'),
    ('Best way in', 'Ranger 5 (enter at 6th): Endurance is free at 3rd, spells come at 4th, and both skills are class skills.'),
    ('Strengths', 'Spells advance at levels 2 to 10; master archer feats ignore prerequisites (Manyshot at 3rd); favored enemy with an extra power; +2 then +4 initiative near small settlements; imbue arrow.'),
    ('Weaknesses', 'Many features only work near settlements of 2,000 or fewer; master archer feats need light, medium or no armor; 3/4 BAB; tied to one god.'),
]
BOTTOM = ('A strong pick for a ranger of Hidden Hunt God who fights with a longbow: enter at 6th, take [[Master Archer]] feats without '
          'their prerequisites, keep ranger spells climbing, and shine in rural campaigns where [[Favored Terrain (Hinterland)]] is always on.')

HOW = {
    'Alignment': 'Lawful good or neutral good.',
    'Deity': 'Worship Hidden Hunt God.',
    'Skills': 'Knowledge (nature) 5 ranks and Survival 5 ranks: 5th level at the earliest.',
    'Feats': 'Endurance and Weapon Focus (longbow): two feats. A ranger gets Endurance free at 3rd.',
    'Spellcasting': 'Cast 1st-level spells: ranger 4, or a full caster from 1st.',
}
ENTRY = dict(ranks={'Knowledge (nature)': 5, 'Survival': 5}, feats=['Endurance', 'Weapon Focus'], spell={'any': 1},
             other=['lawful good or neutral good', 'worships Hidden Hunt God'])

ROUTES = [
    dict(name='Ranger 5', how='Endurance free at 3rd, spells at 4th; both skills are class skills; combat style feats suit the bow.', sequence=[['Ranger', 5]]),
    dict(name='Druid 5', how='Both skills are class skills and spells keep climbing; druid is not proficient with the longbow, so a feat or race must cover it.', sequence=[['Druid', 5]]),
    dict(name='Inquisitor 5', how='Both skills are class skills; judgments and bane stall; longbow proficiency is built in.', sequence=[['Inquisitor', 5]]),
    dict(name='Cleric 5', how='Full casting and channel; Knowledge (nature) and Survival are cross-class.', sequence=[['Cleric', 5]]),
]

FEATURES_INTRO = ('Proficient with simple weapons, longbows, light and medium armor and shields. Spells: +1 level of an existing spellcasting '
                  'class at levels 2 to 10. d10, 3/4 BAB, good Will, 4 + Int skills.')
FEATURES = '''
5 | Master Archer | At 1st, 3rd and 5th, a bonus feat that ignores prerequisites: Hidden Hunt God\'s Blessing, Far Shot, Focused Shot, Point-Blank Shot or Rapid Shot; from 3rd also Improved Precise Shot, Parting Shot, Point-Blank Master or Manyshot; from 5th also Pinpoint Targeting or Shot on the Run. Only in light, medium or no armor. | db=Master Archer (Ex)
4 | Favored Enemy | As the ranger\'s, from a short list (aberrations, constructs, evil outsiders, magical beasts, monstrous humanoids, undead), each with an extra power such as ghost touch arrows against undead; a second enemy and +2 more at 8th. | db=Favored Enemy (Ex)
4 | Favored Terrain (Hinterland) | At 2nd, within 10 miles of a settlement of 2,000 or fewer: +2 on initiative and Knowledge (geography), Perception, Stealth and Survival, and leaves no trail; +4 and 20 miles at 9th. | db=Favored Terrain (Hinterland) (Ex)
3 | Imbue Arrow | At 7th, place an area spell on an arrow, as the arcane archer ability. | db=Imbue Arrow (Su)
3 | Chosen Kin | At 4th, a standard action gives up to 3 + Wis allies within 30 feet (60 at 7th) half your favored terrain and defended hearth bonuses. | db=Chosen Kin (Su)
2 | Defended Hearth | At 6th, after 24 hours\' study, sense unnatural creatures within 5 miles of a small settlement and add +2 (+4 at 10th) favored terrain there; Wis bonus settlements. | db=Defended Hearth (Su)
2 | Fast Movement | At 2nd, +10 feet base land speed. | db=Fast Movement (Ex)
2 | Waymarker Travel | At 10th, up to five waymarkers in your defended hearths, and word of recall to one 1/day as a move action. | db=Waymarker Travel (Sp)
1 | Hinterland Stride | At 3rd, woodland stride that also covers nonmagical difficult terrain in farms and villages. | db=Hinterland Stride (Ex)
'''

FEEDERS = '''
5 | Ranger | Endurance free, both skills class skills, archery combat style, and ranger spells keep climbing.
3 | Inquisitor | Both skills are class skills and casting climbs; judgments and bane stall.
3 | Druid | Spells climb and both skills fit; needs longbow proficiency; wild shape stalls.
2 | Cleric | Full casting climbs, but both skills are cross-class and domains stall.
'''

PATH_ROUTE = 'Ranger 5'
PATH = dict(
    name='Wise-eyed warden', rating=4, tags=['ranged', 'casting'],
    pitch='A human ranger 5 of Hidden Hunt God who shoots with Wisdom through Hidden Hunt God\'s Blessing, enters at 6th, and fills in Manyshot and Improved Precise Shot through master archer.',
    online='Online at 6th (Rapid Shot); Manyshot at 8th; chosen kin at 9th; Improved Precise Shot at 10th; defended hearth at 11th; imbue arrow at 12th.',
    round='Full attack with Rapid Shot and Manyshot; open with initiative boosted by favored terrain near home; imbue an area spell when foes cluster.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 14, Dex 14, Con 14, Int 12, Wis 18 (16 + 2), Cha 8.'),
           ('Classes', 'Ranger 5, Hinterlander 10, ranger 5.'),
           ('Faith', 'Hidden Hunt God; lawful good or neutral good.')],
    sequence=[['Ranger', 5], ['Hinterlander', 10], ['Ranger', 5]],
    multiclass='Ranger to 5, all ten hinterlander levels, then ranger.',
    levels=[
        (1, 'Ranger 1: Weapon Focus (longbow), Hidden Hunt God\'s Blessing (human): Wisdom to ranged attack rolls with a bow.'),
        (2, 'Ranger 2: Precise Shot (bonus) from combat style.'),
        (3, 'Ranger 3: Point-Blank Shot. Endurance (bonus).'),
        (4, 'Ranger 4: hunter\'s bond; 1st-level ranger spells.'),
        (5, 'Ranger 5: Deadly Aim. 5 ranks each in Knowledge (nature) and Survival.'),
        (6, 'Hinterlander 1: Rapid Shot (bonus) from master archer. Favored enemy.'),
        (7, 'Hinterlander 2: Clustered Shots. Fast movement, favored terrain (hinterland).'),
        (8, 'Hinterlander 3: Manyshot (bonus) from master archer. Hinterland stride.'),
        (9, 'Hinterlander 4: Improved Initiative. Chosen kin.'),
        (10, 'Hinterlander 5: Improved Precise Shot (bonus) from master archer.'),
        (11, 'Hinterlander 6: Improved Critical (longbow). Defended hearth.'),
        (12, 'Hinterlander 7: imbue arrow.'),
        (13, 'Hinterlander 8: Iron Will. Second favored enemy.'),
        (14, 'Hinterlander 9: favored terrain +4.'),
        (15, 'Hinterlander 10: Toughness. Waymarker travel.'),
        (16, 'Ranger 6: Far Shot (bonus) from combat style.'),
        (17, 'Ranger 7: Lightning Reflexes.'),
        (19, 'Ranger 9: Great Fortitude.'),
        (20, 'Ranger 10: Pinpoint Targeting (bonus) from combat style.'),
    ],
    items=[('Headband of inspired wisdom', 'Attack rolls through Hidden Hunt God\'s Blessing, spells and chosen kin.'),
           ('+1 adaptive composite longbow', 'Adds Strength to damage.'),
           ('Mithral breastplate', 'Medium armor keeps master archer feats working.')],
    weak=['Favored terrain and defended hearth only work near settlements of 2,000 or fewer.',
          'Master archer feats switch off in heavy armor.',
          'Ranger features such as the third favored enemy wait ten levels.'],
    eitr='Under EitR, Deadly Aim is removed (Risky Strike covers ranged attacks), Point-Blank Shot needs Precise Shot (already taken first), and Weapon Focus and Improved Critical cover all bows; take Far Shot or Toughness for the 5th-level feat.',
    ask=[1, 2],
)

EITR_INTRO = ('Under EitR, Weapon Focus covers a whole weapon group that includes the longbow, so it still meets the requirement; Endurance is '
              'unchanged. In the sample build, Deadly Aim, Point-Blank Shot, Rapid Shot and Improved Critical change.')
EITR_EXTRA = []
EITR_NOT = ['The skill, spell and faith requirements', 'Class features']

ASK = [
    ('faith', 'Hidden Hunt God and the alignment list',
     'Entry needs you to worship Hidden Hunt God and be lawful good or neutral good. Agree with your GM how the faith shows in play, and what happens if it lapses, since the reference text gives no ex-member rule.'),
    ('imbue', 'Imbue arrow with divine spells',
     'Imbue arrow works "exactly like" the arcane archer ability, which is written for arcane spells. Agree with your GM whether a ranger\'s or cleric\'s divine area spells can be imbued.'),
]
TRAPS = [
    ['Master archer feats work in any armor', 'Only in light, medium or no armor.'],
    ['Favored terrain works everywhere', 'Only within 10 miles (20 at 9th) of a settlement of 2,000 or fewer.'],
    ['Favored enemy rises at 5th and 10th', 'It rises at 8th, with a second enemy, instead.'],
    ['Spells advance at every level', 'Levels 2 to 10 only; 1st adds none.'],
]
