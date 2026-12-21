"""Nature Warden: content. Rules from classes/prestige.md (builder-ref text, APG pg. 272)."""

NAME, PACKAGE, VERSION, MOTIF = 'Nature Warden', 'prestige_nature_warden', '1.2', 'leaf'
PREVIOUS = '1.1 (fourth rules pass: EitR note says Natural Spell is altered (it also works with change shape))'
TAGLINE = 'a short guide to the nature warden prestige class, the beastmaster of the wilds, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The nature warden is a companion-and-terrain class for druids and rangers: its levels stack fully for the animal companion, it adds favored '
        'terrains, gives the companion and your summons damage reduction, and keeps seven of ten levels of divine casting. It needs features from '
        'both the druid and the ranger, so it is a multiclass, and it pays off most in the wilderness.')

GLANCE = [
    ('Role', 'Divine caster and summoner with a strong animal companion, at home in the wilderness.'),
    ('Best way in', 'Druid 3 / ranger 3 (enter at 7th) or druid 4 / ranger 3 (enter at 8th with wild shape). A straight ranger 7 enters at 8th.'),
    ('Strengths', 'Warden levels stack fully for the companion; 7/10 divine casting; DR/silver or cold iron and special-material natural weapons for the companion and summons; extra favored terrains.'),
    ('Weaknesses', 'Needs three features from two classes; 3/4 BAB and d8; most other features need your favored terrain; wild shape and domain or ranger features stall.'),
]
BOTTOM = ('A good pick for a druid built around the companion and summon nature\'s ally, in a wilderness campaign. Enter at 8th as a druid 4 / ranger 3 '
          'to keep wild shape, and lean on [[Companion Bond]] and [[Silverclaw]].')

HOW = {
    'Base Attack Bonus': '+4: druid 3 / ranger 3 has +5 at 6th; a ranger has +4 at 4th but needs 2nd-level spells (7th).',
    'Skills': 'Handle Animal, Knowledge (geography), Knowledge (nature) and Survival, 5 ranks each: 20 ranks by 5th. All are druid and ranger class skills.',
    'Spells': 'Able to cast 2nd-level divine spells: druid 3rd, ranger 7th.',
    'Special': 'Animal companion (druid 1st, ranger 4th, hunter 1st; an oracle of nature\'s bonded mount also counts), favored terrain (ranger 3rd) '
               'and wild empathy (druid, ranger or hunter 1st).',
}
ENTRY = dict(bab=4, ranks={'Handle Animal': 5, 'Knowledge (geography)': 5, 'Knowledge (nature)': 5, 'Survival': 5}, spell={'divine': 2},
             features=[('Animal companion', {'Druid': 1, 'Ranger': 4, 'Hunter': 1}), ('Favored terrain', {'Ranger': 3}),
                       ('Wild empathy', {'Druid': 1, 'Ranger': 1, 'Hunter': 1})])

ROUTES = [
    dict(name='Druid 3 / Ranger 3', how='2nd-level spells at druid 3, favored terrain at ranger 3, BAB +5 at 6th. The fastest route.',
         sequence=[['Druid', 3], ['Ranger', 3]]),
    dict(name='Druid 4 / Ranger 3', how='One level later, but with wild shape. The route the sample uses.', sequence=[['Druid', 4], ['Ranger', 3]]),
    dict(name='Ranger 7', how='Everything from one class, but 2nd-level spells only at 7th, and ranger casting is weaker than a druid\'s.',
         sequence=[['Ranger', 7]]),
    dict(name='Hunter 4 / Ranger 3', how='A hunter\'s companion and 2nd-level spells at 4th, favored terrain from ranger 3; BAB +6 at 7th.',
         sequence=[['Hunter', 4], ['Ranger', 3]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. Spells per day: +1 level of divine spellcasting at 2nd, 3rd, 4th, 6th, 7th, 8th and 10th; none at '
                  '1st, 5th or 9th. Minor features, not rated: natural empathy (1st, wild empathy stacks and can demoralize; magical beasts, vermin and '
                  'plants later), wild stride (2nd, ignore natural hazards of your favored terrain), animal speech (3rd) and plant speech (7th) '
                  '(at will in your favored terrain), survivalist (5th, no penalty for improvised weapons and tools) and woodforging (6th, wood shape '
                  'items that work as ironwood in your hands).')
FEATURES = '''
5 | Companion Bond | Warden levels stack with every class that grants an animal companion, and you share an empathic link; at 5th, the companion gets your favored terrain benefits. | db=Companion Bond (Ex)
4 | Silverclaw | At 4th, your companion and summon nature's ally creatures get DR/silver equal to your warden level, and their natural weapons count as silver. | db=Silverclaw (Su)
4 | Ironpaw | At 8th, the same with cold iron in place of silver; choose per summon, and for the companion with an hour of meditation. | db=Ironpaw (Su)
3 | Mystic Harmony | At 2nd, in your favored terrain, an insight bonus to AC of half your terrain bonus. | db=Mystic Harmony (Su)
3 | Favored Terrain | At 5th and 10th, a new favored terrain that stacks with the ranger's. | db=Favored Terrain (Ex)
3 | Companion Walk | At 7th, your companion shares your druid and ranger travel and polymorph spells, such as tree stride. | db=Companion Walk (Su)
3 | Guarded Lands | At 9th, after 24 hours of study, a square mile counts as favored terrain (+2) and you gain +2 against one creature type there. | db=Guarded Lands (Ex)
3 | Companion Soul | At 10th, +8 on the companion's devotion saves, a daily scrying through it, and an 8-hour ritual that raises it. | db=Companion Soul (Su)
'''

FEEDERS = '''
4 | Druid | Companion, wild empathy and fast casting; needs three ranger levels for favored terrain.
3 | Ranger | Has every requirement alone, but enters at 8th with weaker casting.
3 | Hunter | Companion and casting; still needs ranger 3 for favored terrain, and teamwork features stall.
2 | Oracle | A nature oracle\'s bonded mount counts, but you still need wild empathy and favored terrain from other classes.
'''

PATH_ROUTE = 'Druid 4 / Ranger 3'
PATH = dict(
    name='Warden of the wood', rating=3, tags=['casting', 'companion', 'summoning'],
    pitch='A human druid 4 / ranger 3 who enters at 8th with a big cat companion, summons silver-clawed allies, and finishes as a druid.',
    online='Online at 4th (wild shape); enters at 8th; silverclaw at 11th; ironpaw at 15th; companion soul at 17th.',
    round='Send the companion in, cast or summon nature\'s ally, then fight in wild shape with Natural Spell. Choose silverclaw or ironpaw for each summon.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 14, Dex 14, Con 14, Int 10, Wis 18 (16 + 2), Cha 10.'),
           ('Classes', 'Druid 4, ranger 3, nature warden 10, druid 3.'),
           ('Companion', 'A big cat or wolf; it advances as if every druid and warden level were druid levels.')],
    sequence=[['Druid', 4], ['Ranger', 3], ['Nature Warden', 10], ['Druid', 3]],
    multiclass='Druid to 4, ranger 3, all ten warden levels, then druid.',
    levels=[
        (1, 'Druid 1: Spell Focus (conjuration), Augment Summoning (human). Nature bond: animal companion.'),
        (3, 'Druid 3: Boon Companion.'),
        (4, 'Druid 4: wild shape.'),
        (5, 'Ranger 1: Natural Spell.'),
        (6, 'Ranger 2: Precise Shot (bonus).'),
        (7, 'Ranger 3: Superior Summoning, Endurance (bonus). Favored terrain: forest.'),
        (8, 'Nature warden 1: companion bond.'),
        (9, 'Nature warden 2: Toughness. Mystic harmony.'),
        (11, 'Nature warden 4: Improved Initiative. Silverclaw.'),
        (13, 'Nature warden 6: Lightning Reflexes.'),
        (15, 'Nature warden 8: Quicken Spell. Ironpaw.'),
        (17, 'Nature warden 10: Great Fortitude. Companion soul.'),
        (19, 'Druid 6: Combat Casting.'),
        (20, 'Druid 7: caster level 14; 7th-level divine spells.'),
    ],
    items=[('Collar or barding for the companion', 'Its AC and hit points are your front line.'),
           ('Headband of inspired wisdom', 'Spells, save DCs and favored terrain checks.'),
           ('Wilding clasp', 'Keep your gear in wild shape.')],
    weak=['Caster level 14 at 20th: druid 9th-level spells are lost.',
          'The ranger levels add little after favored terrain.',
          'Half the features need your favored terrain.'],
    eitr='Nothing in the warden\'s entry changes. EitR revises the druid\'s animal companion feat list; Boon Companion is unchanged, and Natural Spell now also works with change shape.',
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the nature warden: it has no feat requirements, and no class feature names a changed feat.')
EITR_EXTRA = [
    ['Druid animal companion feats', 'A revised list of feats a companion can take (including Dodge, Toughness and Powerful Maneuvers); a companion with Int 3 or more can take any feat it can use.',
     'Changes your companion\'s feats, not the warden.', 'App. III'],
]
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('stack', 'Companion levels from several classes',
     'Companion bond stacks warden levels with "all classes that grant an animal companion". Agree whether druid and ranger companion levels also add '
     'together (the ranger\'s effective level is its level -3), or whether you keep one companion advanced by one class plus the warden.'),
    ('wood', 'Woodforging and magic items',
     'Woodforged weapons and armor can be enchanted as if you had Craft Magic Arms and Armor, but are plain wood in others\' hands. Agree how resale and '
     'loaning them work.'),
]
TRAPS = [
    ['Silverclaw and ironpaw stack', 'No: each creature gets one; choose per summon, and for the companion with an hour of meditation.'],
    ['Mystic harmony works everywhere', 'Only in your favored terrain, and it is lost when you are immobilized or helpless.'],
    ['Warden levels advance wild shape or domains', 'Only spells per day, spells known and caster level.'],
    ['Companion walk works with any spell', 'Only travel and polymorph spells you cast from the druid or ranger list.'],
]
