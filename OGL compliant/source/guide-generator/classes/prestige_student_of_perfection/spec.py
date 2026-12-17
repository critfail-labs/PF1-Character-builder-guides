"""Student of Perfection: content. Rules from builder-ref text (Adventurer's Guide pg. 102)."""

NAME, PACKAGE, VERSION, MOTIF = 'Student of Perfection', 'prestige_student_of_perfection', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: Improved Initiative replaces Furious Focus at 7th, which needs a two-handed weapon)'
TAGLINE = 'a short guide to the Student of Perfection prestige class, the martial artist of the Houses of Perfection, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Student of Perfection is a d10, full BAB martial artist with good Fortitude and Reflex and 4 + Int skills, and no spellcasting. '
        'Its levels stack with monk or brawler levels for flurry, unarmed damage, fast movement and stunning fist, and with any class ki pool; '
        'without them it grants flurry and unarmed strike as a monk of its level. It adds a dodge bonus to AC and CMD (+1 to +3), ki strike, '
        'a ki power every even level (unchained monk powers and house powers such as genie\'s blade, iron chain strike or ki missile), two house '
        'feats ignoring prerequisites, and +2 to an ability at 10th. Entry needs a lawful member of a House of Perfection with Improved Unarmed '
        'Strike, Perfect Style and 5 ranks in one physical and one mental skill.')

GLANCE = [
    ('Role', 'Unchained monk or brawler who wants house ki powers and feats while keeping unarmed progression.'),
    ('Best way in', 'Unchained monk 5 (enter at 6th): Improved Unarmed Strike is free, BAB +5 meets Perfect Style, and flurry, unarmed damage and ki keep rising.'),
    ('Strengths', 'Full BAB and d10; unarmed damage, flurry, fast movement, stunning fist and ki pool stack with monk levels; a ki power every two levels; two house feats ignoring prerequisites; +2 ability at 10th.'),
    ('Weaknesses', 'No good Will save; a monk\'s AC bonus, style strikes, evasion line and other features stall; membership of a House of Perfection is required.'),
]
BOTTOM = ('A strong pick for an unchained monk: [[Martial Artist]] keeps flurry and unarmed damage rising, [[Ki Powers]] keep coming, and '
          'the [[Bonus Feat|house feats]] skip long prerequisite chains. The weaker Will save and stalled monk features are the price.')

HOW = {
    'Alignment': 'Any lawful.',
    'Feats': 'Improved Unarmed Strike (free for a monk or brawler) and Perfect Style (Wis 13, BAB +5 or monk 5): one or two feats.',
    'Skills': '5 ranks in Acrobatics, Climb, Escape Artist, Stealth or Swim, and 5 in Craft, a Knowledge, Perception, Perform or Sense Motive: 5th level at the earliest.',
    'Special': 'Member of one of the Houses of Perfection: a story goal to agree with your GM.',
}
ENTRY = dict(ranks={'Acrobatics': 5, 'Perception': 5}, feats=['Improved Unarmed Strike', 'Perfect Style'],
             other=['any lawful alignment', 'member of a House of Perfection'])

ROUTES = [
    dict(name='Unchained monk 5', how='Improved Unarmed Strike is free; flurry, unarmed damage, fast movement, stunning fist and ki stack; full BAB continues.', sequence=[['Monk (Unchained)', 5]], free_feats=1),
    dict(name='Monk 5', how='Improved Unarmed Strike is free and monk 5 meets Perfect Style; flurry and unarmed damage stack.', sequence=[['Monk', 5]], free_feats=1),
    dict(name='Brawler 5', how='Improved Unarmed Strike is free; brawler\'s flurry and unarmed damage stack; Perception is a class skill.', sequence=[['Brawler', 5]], free_feats=1),
    dict(name='Fighter 5', how='Bonus feats pay for both entry feats; the class grants flurry and unarmed strike as a monk of its level.', sequence=[['Fighter', 5]]),
]

FEATURES_INTRO = ('Proficient with monk weapons; no spellcasting. A ki pool from Perfect Style adds your Wisdom modifier. Houses: Unblinking Flame, '
                  'Unfolding Wind, Untwisting Iron; each opens its own ki powers. d10, full BAB, good Fortitude and Reflex, 4 + Int skills.')
FEATURES = '''
5 | Martial Artist | Levels stack with brawler's flurry, fast movement, flurry of blows, stunning fist and unarmed strike from earlier classes; otherwise flurry and unarmed strike as a monk of your level; counts as monk levels for feats. | db=Martial Artist (Ex)
4 | Ki Powers | At 2nd, 4th, 6th, 8th and 10th, an unchained monk or house ki power: genie's blade, elemental fury, iron chain strike, ki missile, punish mistake, still air and others. | db=Ki Powers (Su)
4 | Ki Pool | Levels stack with any class ki pool; ki strike as a monk of your level, stacking with monk. | db=Ki Pool (Su)
3 | Bonus Feat | At 3rd and 7th, a house feat ignoring prerequisites (Untwisting Iron Strength, then Skin, and the other houses' pairs), or a bonus feat from your class at stacked level. | db=Bonus Feat
3 | AC Bonus | +1 dodge bonus to AC and CMD in light or no armor (+2 at 5th, +3 at 9th). | db=AC Bonus (Ex)
'''

FEEDERS = '''
5 | Monk (Unchained) | Everything that matters stacks and full BAB continues; style strikes, AC bonus and the evasion line stall.
4 | Monk | Flurry and unarmed damage stack and BAB improves; AC bonus and other monk features stall.
4 | Brawler | Brawler's flurry and unarmed damage stack; martial flexibility and maneuver training stall.
3 | Fighter | Bonus feats pay for entry; flurry and unarmed damage start from scratch.
'''

PATH_ROUTE = 'Unchained monk 5'
PATH = dict(
    name='Iron of the Untwisting House', rating=4, tags=['melee', 'control'],
    pitch='A human unchained monk 5 of the Untwisting Iron house who enters at 6th, grapples with iron chain strike, takes all ten levels, and finishes as a monk.',
    online='Online at 6th (flurry, unarmed damage and ki keep rising); iron chain strike at 7th; Untwisting Iron Strength at 8th; Untwisting Iron Skin at 12th; +2 Strength at 15th.',
    round='Flurry; grab a caster and spend ki on iron chain strike, then iron chain choke to stop verbal spells.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 14, Con 15, Int 10, Wis 14, Cha 8.'),
           ('Classes', 'Monk (unchained) 5, Student of Perfection 10, monk (unchained) 5.'),
           ('Alignment', 'Any lawful.')],
    sequence=[['Monk (Unchained)', 5], ['Student of Perfection', 10], ['Monk (Unchained)', 5]],
    multiclass='Unchained monk to 5, all ten student levels, then unchained monk.',
    levels=[
        (1, 'Monk 1: Power Attack, Weapon Focus (unarmed strike) (human); Improved Unarmed Strike (bonus) from monk; Stunning Fist (bonus) from monk; Improved Grapple (bonus) from monk.'),
        (2, 'Monk 2: Dodge (bonus) from monk.'),
        (3, 'Monk 3: Toughness.'),
        (5, 'Monk 5: Perfect Style. 5 ranks in Acrobatics and Perception.'),
        (6, 'Student 1: AC bonus +1, ki pool, martial artist.'),
        (7, 'Student 2: Improved Initiative. Iron chain strike (ki power).'),
        (8, 'Student 3: Untwisting Iron Strength (bonus) from student of perfection.'),
        (9, 'Student 4: Improved Critical (unarmed strike). Elemental fury (ki power).'),
        (11, 'Student 6: Greater Grapple. Iron chain choke (ki power).'),
        (12, 'Student 7: Untwisting Iron Skin (bonus) from student of perfection.'),
        (13, 'Student 8: Iron Will. Diamond resilience (ki power).'),
        (15, 'Student 10: Critical Focus. Diamond soul (ki power); perfection (+2 Str).'),
        (16, 'Monk 6: Improved Bull Rush (bonus) from monk.'),
        (17, 'Monk 7: Lightning Reflexes.'),
        (19, 'Monk 9: Great Fortitude.'),
    ],
    items=[('Amulet of mighty fists', 'Enhancement for unarmed strikes.'),
           ('Belt of physical might', 'Strength and Constitution.'),
           ('Bracers of armor', 'AC with no armor.')],
    weak=['Poor Will save on student levels.',
          'Monk AC bonus, style strikes and the evasion line stall.',
          'Ki powers must come from your house list.'],
    eitr='Under EitR, Improved Unarmed Strike and Improved Grapple merge into Unarmed Combatant and Power Attack is removed, so the 1st-level picks change ({{label:ask}} #{eitr}); Weapon Focus and Improved Critical cover the close weapons group.',
    ask=[1],
)

EITR_INTRO = ('EitR merges Improved Unarmed Strike, an entry feat, into Unarmed Combatant. A monk gets it from the class either way. Perfect Style is unchanged.')
EITR_EXTRA = [
    ['Power Attack (sample 1st)', 'Removed.', 'Take Powerful Maneuvers instead.', 'App. II'],
]
EITR_NOT = ['Skill requirements', 'Class features']

ASK = [
    ('eitr', 'Student of perfection entry under EitR',
     'EitR folds Improved Unarmed Strike into Unarmed Combatant but never mentions prestige classes. Agree that Unarmed Combatant meets the Improved Unarmed Strike '
     'requirement, and that a house feat granted "ignoring prerequisites" still ignores feats EitR removed (Combat Expertise for Unblinking Flame Feint).'),
]
TRAPS = [
    ['Student levels stack with every monk feature', 'Only flurry, fast movement, stunning fist, unarmed strike and ki pool; AC bonus, evasion and style strikes do not.'],
    ['Any ki power is open', 'Only the any-house powers and your own house\'s list, with all other prerequisites met.'],
    ['House feats need their prerequisites', 'Not when granted by the class at 3rd and 7th.'],
    ['Perfection raises a score by +1', 'By +2, to an ability of your choice.'],
]
