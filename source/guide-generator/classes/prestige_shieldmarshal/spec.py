"""Shieldmarshal: content. Rules from builder-ref text (Paths of Prestige pg. 48)."""

NAME, PACKAGE, VERSION, MOTIF = 'Shieldmarshal', 'prestige_shieldmarshal', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: the gunslinger bonus feat now comes at gunslinger 8, not 6)'
TAGLINE = 'a short guide to the Shieldmarshal prestige class, Hidden Gun City\'s gun-carrying lawman, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Shieldmarshal is a full-BAB, d10 gunslinger-lawman with good Reflex and Will and 4 + Int skills. Its legal judgments work like an '
        'inquisitor\'s judgments for a gun: attack or damage with firearms or light blades, damage reduction against ranged attacks, a dodge '
        'bonus, fast healing, evasion and uncanny dodge, ignoring cover or concealment; from 8th, two at once. It also keeps gunslinger deeds '
        'rising at half its level (stacking with gunslinger levels), adds Int to Perception and Sense Motive, initiative, urban favored terrain, '
        'hiding in cities, and a ranger\'s quarry at 9th. Entry needs Gunsmithing, Quick Draw, grit, two firearm proficiencies and 5 ranks in '
        'Diplomacy, Intimidate, Knowledge (local), Perception and Sense Motive.')

GLANCE = [
    ('Role', 'Gunslinger who wants judgments, a detective\'s senses and an urban edge.'),
    ('Best way in', 'Gunslinger 5 (enter at 6th): grit, firearms and Gunsmithing come with the class.'),
    ('Strengths', 'Full BAB and d10; legal judgments as a swift action, two at once from 8th; deeds keep rising at half speed; danger sense initiative; quarry at 9th.'),
    ('Weaknesses', 'Further gun trainings, nimble and the gunslinger capstone are lost or delayed; judgments are few a day (1 to 4); 25 skill ranks, some cross-class for a gunslinger.'),
]
BOTTOM = ('A strong pick for a gunslinger in a city campaign: enter at 6th, keep deeds through [[Gunmarshal]], and run [[Legal Judgment|justice '
          'and destruction]] together from 8th with [[Double Jeopardy]].')

HOW = {
    'Feats': 'Gunsmithing (a gunslinger gets it free at 1st) and Quick Draw (BAB +1): two feats.',
    'Skills': 'Diplomacy, Intimidate, Knowledge (local), Perception and Sense Motive, 5 ranks each: 25 ranks, 5th level at the earliest.',
    'Special': 'Grit (1 point or more) and proficiency with two firearms: a gunslinger has both; others need Amateur Gunslinger and firearm proficiency.',
}
ENTRY = dict(ranks={'Diplomacy': 5, 'Intimidate': 5, 'Knowledge (local)': 5, 'Perception': 5, 'Sense Motive': 5},
             feats=['Gunsmithing', 'Quick Draw'],
             features=[('Grit and two firearm proficiencies', {'Gunslinger': 1})])

ROUTES = [
    dict(name='Gunslinger 5', how='Grit, firearms and Gunsmithing at 1st; Intimidate, Knowledge (local) and Perception are class skills, Diplomacy and Sense Motive cross-class.', sequence=[['Gunslinger', 5]], free_feats=1),
    dict(name='Fighter 5', how='Amateur Gunslinger and Exotic Weapon Proficiency (firearms) cost two more feats; four of the five skills are cross-class.', sequence=[['Fighter', 5]],
         grants=['Grit and two firearm proficiencies'], extra_feats=2),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. Legal judgment: 1 a day, +1 every three levels (4 at 10th), a swift action, lasting the combat. '
                  'd10, full BAB, good Reflex and Will, 4 + Int skills.')
FEATURES = '''
5 | Legal Judgment | Swift action, until the combat ends: +1 to +3 attack (doubled to confirm crits), damage + half level, DR vs ranged, dodge AC, fast healing, evasion and uncanny dodge, ignore cover, or less miss chance. | db=Legal Judgment (Ex)
4 | Double Jeopardy | At 8th, each judgment gives two effects for one use. | db=Double Jeopardy (Ex)
4 | Gunmarshal | At 2nd, gunslinger deeds as a gunslinger of half your level, stacking with gunslinger levels; bonus to Charisma skills in Hidden Gun City with your badge. | db=Gunmarshal (Ex)
3 | Danger Sense | At 2nd, + half level on initiative, and you always act in a surprise round. | db=Danger Sense (Ex)
3 | Quarry | At 9th, a ranger\'s quarry on one target. | db=Quarry (Ex)
3 | Gunhunter | At 6th, move through urban crowds and difficult terrain freely, and hide in cities without cover. | db=Gunhunter (Ex)
2 | Eye for Detail | Add Int as well as Wis to Perception and Sense Motive; + half level against Disguise and Sleight of Hand. | db=Eye for Detail (Ex)
2 | Urban Commando | At 5th, urban favored terrain (+2, +4 at 10th), stacking with an existing urban bonus. | db=Urban Commando (Ex)
2 | High Shieldmarshal | At 10th, spend a judgment for discern lies or to take 20 on initiative or a Charisma skill. | db=High Shieldmarshal (Ex)
1 | Labyrinthine Cunning | At 3rd, never lost in cities, no movement penalty for poor visibility there; open doors as a swift action. | db=Labyrinthine Cunning (Ex)
'''

FEEDERS = '''
5 | Gunslinger | Grit, firearms and Gunsmithing are built in; deeds keep rising through gunmarshal; the first gun training comes at 5th, the rest stall.
2 | Fighter | Full BAB carries on, but two extra feats buy grit and firearms, and most skills are cross-class.
'''

PATH_ROUTE = 'Gunslinger 5'
PATH = dict(
    name='Badge and pistol', rating=4, tags=['ranged', 'striker'],
    pitch='A human gunslinger 5 with a pistol who enters at 6th, takes all ten shieldmarshal levels, and finishes as a gunslinger.',
    online='Online at 6th (legal judgment); danger sense and gunmarshal at 7th; urban commando at 10th; gunhunter at 11th; double jeopardy at 13th; quarry at 14th.',
    round='Swift action: legal judgment (justice and destruction from 13th); full attack with the pistol against touch AC.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 12, Wis 14, Cha 13.'),
           ('Classes', 'Gunslinger 5, Shieldmarshal 10, gunslinger 5.'),
           ('Alignment', 'Any.')],
    sequence=[['Gunslinger', 5], ['Shieldmarshal', 10], ['Gunslinger', 5]],
    multiclass='Gunslinger to 5, all ten shieldmarshal levels, then gunslinger.',
    levels=[
        (1, 'gunslinger 1: Point-Blank Shot, Precise Shot (human); Gunsmithing (bonus) from gunslinger.'),
        (3, 'gunslinger 3: Quick Draw.'),
        (4, 'gunslinger 4: Rapid Reload (pistol) (bonus) from gunslinger.'),
        (5, 'gunslinger 5: Weapon Focus (pistol). Gun training (pistol). 5 ranks each in Diplomacy, Intimidate, Knowledge (local), Perception and Sense Motive.'),
        (6, 'Shieldmarshal 1: eye for detail, legal judgment 1/day.'),
        (7, 'Shieldmarshal 2: Deadly Aim. Danger sense, gunmarshal.'),
        (9, 'Shieldmarshal 4: Rapid Shot. Legal judgment 2/day.'),
        (11, 'Shieldmarshal 6: Improved Critical (pistol). Gunhunter.'),
        (13, 'Shieldmarshal 8: Clustered Shots. Double jeopardy.'),
        (14, 'Shieldmarshal 9: quarry.'),
        (15, 'Shieldmarshal 10: Critical Focus. High shieldmarshal, legal judgment 4/day.'),
        (17, 'gunslinger 7: Lightning Reflexes.'),
        (18, 'gunslinger 8: Improved Initiative (bonus) from gunslinger.'),
        (19, 'gunslinger 9: Great Fortitude.'),
    ],
    items=[('+1 pistol and alchemical cartridges', 'Fast reloads for full attacks.'),
           ('Belt of incredible dexterity', 'Attack and AC.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Second gun training and nimble stall for ten levels.',
          'Only 1 to 4 judgments a day.',
          'Diplomacy and Sense Motive are cross-class for a gunslinger.'],
    eitr='Under EitR, Deadly Aim is removed (Risky Strike covers ranged attacks), so the 7th-level pick goes elsewhere; Point-Blank Shot needs Precise Shot (both are taken at 1st); Rapid Shot needs Precise Shot; Weapon Focus and Improved Critical cover the firearms group.',
    ask=[1],
)

EITR_INTRO = ('Quick Draw is unchanged by EitR and Gunsmithing is not in it, so entry is the same for a gunslinger. A fighter route needs a ruling, '
              'because EitR removes Exotic Weapon Proficiency. In the sample build, the archery-style feats change.')
EITR_EXTRA = [
    ['Exotic Weapon Proficiency (fighter route)', 'Removed; Weapon Proficiency gives one fighter weapon group.', 'A fighter takes Weapon Proficiency (firearms) instead.', 'App. I; Table 2-1'],
]
EITR_NOT = ['Skill requirements', 'Class features']

ASK = [
    ('deeds', 'Gunmarshal deeds with gunslinger levels',
     'Gunmarshal gives deeds as a gunslinger of half your shieldmarshal level, stacking with gunslinger levels. Agree with your GM that a gunslinger 5 / shieldmarshal 6 has deeds as a gunslinger 8, as this guide reads it, and that the class grants no extra grit points.'),
]
TRAPS = [
    ['Legal judgment stacks with inquisitor judgment levels', 'It counts as judgment for feats and items, but the levels do not stack.'],
    ['Bulletproof works in any clothing', 'You must wear armor or use a shield.'],
    ['Judgments work with any weapon', 'Destruction and justice need firearms or light blades.'],
    ['Double jeopardy costs two uses', 'Two judgments for one use.'],
]
