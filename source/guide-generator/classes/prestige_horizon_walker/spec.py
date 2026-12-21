"""Horizon Walker: content. Rules from classes/prestige.md (builder-ref text, APG pg. 265) and its official FAQ text."""

NAME, PACKAGE, VERSION, MOTIF = 'Horizon Walker', 'prestige_horizon_walker', '1.2', 'leaf'
PREVIOUS = '1.1 (fourth rules pass: cloak note no longer calls Reflex a poor save for the ranger build)'
TAGLINE = 'a short guide to the horizon walker prestige class, the master of terrain, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The horizon walker collects favored terrains: seven of them, plus masteries that give lasting gifts (resistances, Blind-Fight, '
        'immunity to exhaustion) and dominances that add spell-like abilities and a favored-enemy bonus. It keeps full BAB, a d10 and 6 + Int '
        'skills, and its entry is easy for anyone. How good it is depends almost entirely on where your campaign goes.')

GLANCE = [
    ('Role', 'Martial scout and guide: full BAB, many skills, terrain bonuses for you and your allies, and a toolbox of gifts.'),
    ('Best way in', 'Ranger 6 (enter at 7th): Knowledge (geography) is a class skill, Endurance is a free ranger feat, and ranger terrain abilities work in walker terrains.'),
    ('Strengths', 'Easy entry for any class; full BAB and d10; seven favored terrains; mastery gifts apply everywhere; fly, dimension door or charm as spell-like abilities.'),
    ('Weaknesses', 'Terrain bonuses only help where you are; dominance and mastery picks are campaign guesses; nothing improves a class\'s spells or core features.'),
]
BOTTOM = ('A sound pick for a ranger, slayer or fighter in a travelling or planar campaign; weak in a single city or one dungeon. Talk to '
          'your GM about which terrains the campaign will visit before you choose your [[Terrain Mastery]] gifts.')

HOW = {
    'Skills': 'Knowledge (geography) 6 ranks: 6th level at the earliest. It is a ranger, slayer, druid and bard class skill; anyone else can buy cross-class ranks.',
    'Feats': 'Endurance: a ranger gets it free at 3rd; anyone else spends a general feat.',
}
ENTRY = dict(ranks={'Knowledge (geography)': 6}, feats=['Endurance'])

ROUTES = [
    dict(name='Ranger 6', how='Endurance free at 3rd, a class skill for the ranks, and ranger terrain abilities work in walker terrains. The standard route.',
         sequence=[['Ranger', 6]], free_feats=1),
    dict(name='Slayer 6', how='Knowledge (geography) is a class skill; studied target and sneak attack stall.', sequence=[['Slayer', 6]]),
    dict(name='Fighter 6', how='Cross-class ranks are enough for 6 ranks; Endurance takes a general feat.', sequence=[['Fighter', 6]]),
    dict(name='Barbarian (Unchained) 6', how='Cross-class ranks; rage and rage powers stall.', sequence=[['Barbarian (Unchained)', 6]]),
]

FEATURES_INTRO = 'No new weapon or armor proficiencies, and no spellcasting advance.'
FEATURES = '''
5 | Favored Terrain | At 1st, 2nd, 4th, 5th, 7th, 8th and 10th, as the ranger's: +2 initiative, Knowledge (geography), Perception, Stealth and Survival in that terrain, and you can raise an existing terrain by +2 instead. Ranger abilities tied to favored terrain (camouflage, hide in plain sight) work in these too. | db=Favored Terrain
4 | Terrain Mastery | At 2nd, 4th, 6th and 8th, master one favored terrain: a lasting gift that works everywhere (cold or fire resistance 10, Blind-Fight underground, immunity to exhaustion in the desert, +4 Stealth in forests), and a move action that gives allies within 30 feet +2 on Climb, Stealth, Perception and Survival in that terrain. | db=Terrain Mastery
4 | Terrain Dominance | At 3rd, 6th and 9th, dominate a mastered terrain: your terrain bonus works as a favored-enemy bonus against its natives (it does not stack with favored enemy), plus a gift such as fly or dimension door as spell-like abilities (3 + Wis a day), DR 2/adamantine or +10 feet speed. You can take another mastery instead. | db=Terrain Dominance
4 | Master of All Lands | At 10th, +2 in all favored terrains and every other terrain counts as favored (+2); you pass every natural temperature or weather check; allies within 60 feet get +2 on them (+4 in a mastered terrain). | db=Master of All Lands (Su)
'''

FEEDERS = '''
4 | Ranger | Endurance free, a class skill, and terrain bonuses stack with the ranger's own; spells and companion stall.
3 | Slayer | Full BAB and the skills; studied target and talents stall for ten levels.
3 | Fighter | Nothing to lose but bonus feats; buys the ranks cross-class.
2 | Barbarian (Unchained) | Full BAB and d12; rage powers stall.
2 | Rogue (Unchained) | Terrain bonuses to Stealth and Perception suit a scout, but sneak attack and rogue talents stall for ten levels.
1 | Druid | Knowledge (geography) is a class skill, but losing ten levels of spells is a heavy cost.
'''

PATH_ROUTE = 'Ranger 6'
PATH = dict(
    name='Wayfinder archer', rating=3, tags=['ranged', 'skills'],
    pitch='A human archery ranger 6 who enters at 7th, collects desert, underground, mountain and Plane of Air gifts, and finishes as a ranger.',
    online='Online at 3rd (first favored terrain); enters at 7th; desert dominance at 9th; fly at 15th; master of all lands at 16th.',
    round='Full attack with the longbow; in a mastered terrain, spend a move action to give allies the terrain bonus first. Use your gifts to choose the ground.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 14, Dex 18 (16 + 2), Con 14, Int 12, Wis 14, Cha 8.'),
           ('Classes', 'Ranger 6, horizon walker 10, ranger 4.'),
           ('Weapon', 'Composite longbow (Str +2); chain shirt or another light armor.')],
    sequence=[['Ranger', 6], ['Horizon Walker', 10], ['Ranger', 4]],
    multiclass='Ranger to 6, all ten horizon walker levels, then ranger.',
    levels=[
        (1, 'Ranger 1: Point-Blank Shot, Precise Shot (human).'),
        (2, 'Ranger 2: Rapid Shot (bonus). Archery style.'),
        (3, 'Ranger 3: Weapon Focus (longbow). Endurance (bonus). Favored terrain: desert.'),
        (5, 'Ranger 5: Improved Initiative.'),
        (6, 'Ranger 6: Manyshot (bonus). Six ranks in Knowledge (geography).'),
        (7, 'Horizon walker 1: Clustered Shots. Favored terrain: underground.'),
        (8, 'Horizon walker 2: favored terrain (mountain); mastery: desert.'),
        (9, 'Horizon walker 3: Lightning Reflexes. Dominance: desert.'),
        (11, 'Horizon walker 5: Improved Critical (longbow). Favored terrain (Plane of Air); mastery: underground (Blind-Fight) at 10th.'),
        (13, 'Horizon walker 7: Iron Will. Mastery: mountain at 12th.'),
        (15, 'Horizon walker 9: Toughness. Mastery: Plane of Air at 14th; dominance: Plane of Air (fly).'),
        (16, 'Horizon walker 10: master of all lands.'),
        (17, 'Ranger 7: Great Fortitude.'),
        (19, 'Ranger 9: Critical Focus.'),
        (20, 'Ranger 10: Improved Precise Shot (bonus).'),
    ],
    items=[('Composite longbow', 'Adaptive or matched to your Str.'),
           ('Boots of the winterlands or similar', 'Most climate items are made redundant by master of all lands at 16th.'),
           ('Cloak of resistance', 'Your Will save is poor.')],
    weak=['Ranger spells stop at 1st level until 17th, and the companion stalls.',
          'Gifts are chosen in advance; a campaign that never leaves one terrain wastes most of them.',
          'The archery feats arrive slower than a straight ranger\'s.'],
    eitr='Under EitR, take Precise Shot before Point-Blank Shot (Point-Blank Shot needs it), and Weapon Focus and Improved Critical cover all bows. '
         'The ranger archery list still has Manyshot and Improved Precise Shot at 6th.',
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the horizon walker itself: Endurance is unchanged. It does change the ranger, and the archery feats in the sample.')
EITR_EXTRA = [
    ['Ranger combat style', 'New archery list: Far Shot, Point-Blank Shot, Precise Shot, Rapid Reload, Rapid Shot; Manyshot and Improved Precise Shot at 6th; style feats work only in light, medium or no armor.',
     'The sample\'s bonus feats are all still on the list.', 'App. III'],
    ['Point-Blank Shot and Precise Shot', 'The order swaps: Precise Shot has no prerequisite, and Point-Blank Shot and Rapid Shot need it.',
     'Same feats at 1st, in the other order.', 'Table 1-1'],
]
EITR_NOT = ['Entry requirements', 'Class features']

FAQS = [
    ('How long terrain mastery\'s ally bonus lasts',
     'Official\'s FAQ: it works like the ranger\'s hunter\'s bond for companions and lasts rounds equal to your Wisdom modifier (minimum 1). The FAQ calls it lending your terrain bonus; the class text gives allies a flat +2.', ['Terrain Mastery']),
]

ASK = [
    ('terrains', 'Which terrains the campaign will visit',
     'Mastery and dominance gifts are picked ahead of time, and the planar ones only matter if you travel the planes. Agree with your GM which '
     'terrains are likely before you choose, and whether a retrain is allowed if the campaign moves.'),
    ('native', 'Which creatures are "native" to a terrain',
     'Terrain dominance works against creatures native to that terrain. Agree a rule of thumb (the creature\'s listed environment) so it is not argued in play.'),
]
TRAPS = [
    ['Terrain mastery only works in that terrain', 'The listed gift works everywhere; only the move-action ally bonus needs the terrain.'],
    ['Dominance stacks with favored enemy', 'It overlaps: use the higher bonus.'],
    ['Any terrain can be dominated', 'Only one you have mastered, and some need a minimum level (Ethereal Plane 7th, Plane of Earth and swamp 5th).'],
    ['Master of all lands makes you immune to weather', 'You pass natural temperature and weather checks and saves; magical weather is not covered.'],
]
