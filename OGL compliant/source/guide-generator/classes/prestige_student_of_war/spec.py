"""Student of War: content. Rules from builder-ref text (Adventurer's Guide pg. 142; Seekers of Secrets pg. 62)."""

NAME, PACKAGE, VERSION, MOTIF = 'Student of War', 'prestige_student_of_war', '1.2', 'sword'
PREVIOUS = '1.1 (rules review: the fighter route said only Knowledge (dungeoneering) is a fighter class skill; Knowledge (engineering) is one too). 1.0 (rules review: the sample wields the longsword two-handed with no shield, for Furious Focus)'
TAGLINE = 'a short guide to the Student of War prestige class, the scholar-warrior who studies every foe, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Student of War is a d10, full BAB scholar-warrior with good Will and 6 + Int skills, and no spellcasting. Its core is know your '
        'enemy: a move-action (later swift) Knowledge check against a foe for an insight bonus (+1 to +3) on AC and saves, on attacks and damage, '
        'or on combat maneuvers, with extra stance benefits at 4th, 6th and 8th. It adds a new class skill every odd level, three bonus combat feats, '
        'Intelligence to AC in armor, saves that ignore partial effects, DR-piercing blows, a bane weapon at 9th, and at 10th a way past '
        'immunity to critical hits and sneak attacks. Entry needs BAB +5, Combat Expertise, Dodge, Skill Focus (Knowledge), two Knowledge '
        'skills at 4 ranks, two martial weapon proficiencies, and five foes identified before you defeated them.')

GLANCE = [
    ('Role', 'Intelligence-based fighter or other martial who wants skills, Knowledge and a flexible bonus against one foe.'),
    ('Best way in', 'Fighter 5 (enter at 6th): bonus feats pay for the three entry feats, and martial weapons are built in.'),
    ('Strengths', 'Full BAB and d10; 6 + Int skills and new class skills; know your enemy works on any foe you can identify; three bonus combat feats; Int to AC; anticipate negates partial save effects.'),
    ('Weaknesses', 'Needs a good Knowledge check on each foe; a move action to study until 7th; fighter features (armor and weapon training) stall; Combat Expertise is removed under EitR.'),
]
BOTTOM = ('A good pick for a clever fighter: [[Know Your Enemy]] turns Knowledge checks into attack, defense or maneuver bonuses, [[Combat Feat|bonus feats]] '
          'keep coming, and [[Mind Over Metal]] lets Intelligence carry AC. Invest in many Knowledge skills or the core feature fails.')

HOW = {
    'Base Attack Bonus': '+5: 5th level for a full-BAB class.',
    'Feats': 'Combat Expertise (Int 13), Dodge (Dex 13) and Skill Focus in a Knowledge skill: three feats ({{label:ask}} #{eitr} under EitR).',
    'Proficiency': 'Two martial weapons: free for fighters, rangers, paladins and other martial classes.',
    'Skills': 'Two Knowledge skills at 4 ranks each: 4th level at the earliest.',
    'Special': 'Succeed at Knowledge checks against five different creatures before defeating them: track it in play with your GM.',
}
ENTRY = dict(bab=5, ranks={'Knowledge (dungeoneering)': 4, 'Knowledge (local)': 4},
             feats=['Combat Expertise', 'Dodge', 'Skill Focus'],
             other=['proficient with two martial weapons', 'identified five creatures with Knowledge before defeating them'])

ROUTES = [
    dict(name='Fighter 5', how='Bonus feats pay for entry; Knowledge (dungeoneering) and Knowledge (engineering) are class skills, other Knowledges cross-class.', sequence=[['Fighter', 5]]),
    dict(name='Ranger 5', how='Knowledge (dungeoneering), geography and nature are class skills; favored enemy stacks in spirit with know your enemy.', sequence=[['Ranger', 5]]),
    dict(name='Slayer 5', how='Knowledge (dungeoneering), geography and local are class skills; studied target and know your enemy both reward focus on one foe.', sequence=[['Slayer', 5]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. Know your enemy stances: defensive (AC and saves; Mobility against that foe at 6th), '
                  'martial (attacks and damage; Critical Focus against it at 4th), tactical (maneuvers and CMD; no attacks of opportunity from it at 8th). '
                  'd10, full BAB, good Will, 6 + Int skills.')
FEATURES = '''
4 | Know Your Enemy | Move action (swift at 7th): a Knowledge check (DC 10 + HD) gives +1 (+2 at 4th, +3 at 7th) insight in one stance against that foe for 1 minute per level. | db=Know Your Enemy (Ex)
4 | Combat Feat | Bonus combat feats at 2nd, 5th and 8th. | db=Combat Feat
3 | Mind Over Metal | At 2nd, in armor or with a shield, use Int instead of Dex for AC (armor's max Dex still applies). | db=Mind Over Metal (Ex)
3 | Anticipate | At 3rd, once a day (more at 6th and 9th), ignore the remaining effect of a spell or ability you saved against. | db=Anticipate (Ex)
3 | Deadly Blow | At 10th, beat the Knowledge DC by 10 to ignore natural DR and immunity to critical hits and sneak attacks. | db=Deadly Blow (Su)
2 | Telling Blow | At 6th, ignore up to 5 typed DR against a studied foe; stacks with Penetrating Strike. | db=Telling Blow (Ex)
2 | Nemesis | At 9th, once a day, your weapon gains bane against the studied foe for 1 minute. | db=Nemesis (Su)
2 | Additional Skill | A new class skill at 1st, 3rd, 5th, 7th and 9th. | db=Additional Skill
'''

FEEDERS = '''
4 | Fighter | Bonus feats pay for entry and keep coming; armor and weapon training stall.
3 | Ranger | Knowledge skills fit; favored enemy and spells stall.
3 | Slayer | Skills fit; studied target and sneak attack stall.
'''

PATH_ROUTE = 'Fighter 5'
PATH = dict(
    name='Scholar of the blade', rating=3, tags=['melee', 'control'],
    pitch='A human fighter 5 who wields a longsword two-handed (no shield), with high Intelligence, who enters at 6th, trips studied foes, takes all ten levels, and finishes as a fighter.',
    online='Online at 6th (know your enemy); Int to AC and Improved Trip at 7th; anticipate at 8th; martial stance Critical Focus at 9th; telling blow at 11th; swift study at 12th; nemesis at 14th; deadly blow at 15th.',
    round='Fight two-handed with no shield; study the biggest threat (martial stance for damage, tactical for trips), Power Attack and trip it; use anticipate when a save still leaves an effect.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 17, Dex 13, Con 14, Int 16 (14 + 2), Wis 11, Cha 8.'),
           ('Classes', 'Fighter 5, Student of War 10, fighter 5.'),
           ('Alignment', 'Any.')],
    sequence=[['Fighter', 5], ['Student of War', 10], ['Fighter', 5]],
    multiclass='Fighter to 5, all ten student levels, then fighter.',
    levels=[
        (1, 'Fighter 1: Combat Expertise, Power Attack (human); Dodge (bonus) from fighter.'),
        (2, 'Fighter 2: Weapon Focus (longsword) (bonus) from fighter.'),
        (3, 'Fighter 3: Skill Focus (Knowledge (local)).'),
        (4, 'Fighter 4: Weapon Specialization (longsword) (bonus) from fighter. 4 ranks in Knowledge (dungeoneering) and Knowledge (local).'),
        (5, 'Fighter 5: Furious Focus.'),
        (6, 'Student 1: know your enemy, additional skill.'),
        (7, 'Student 2: Improved Initiative; Improved Trip (bonus) from student of war. Mind over metal.'),
        (8, 'Student 3: anticipate, additional skill.'),
        (9, 'Student 4: Improved Critical (longsword). Know your enemy +2.'),
        (10, 'Student 5: Greater Trip (bonus) from student of war.'),
        (11, 'Student 6: Critical Focus. Telling blow.'),
        (12, 'Student 7: swift know your enemy +3.'),
        (13, 'Student 8: Lightning Reflexes; Bleeding Critical (bonus) from student of war.'),
        (14, 'Student 9: nemesis.'),
        (15, 'Student 10: Iron Will. Deadly blow.'),
        (16, 'Fighter 6: Vital Strike (bonus) from fighter.'),
        (17, 'Fighter 7: Great Fortitude.'),
        (18, 'Fighter 8: Greater Weapon Focus (longsword) (bonus) from fighter.'),
        (19, 'Fighter 9: Improved Vital Strike.'),
        (20, 'Fighter 10: Dazzling Display (bonus) from fighter.'),
    ],
    items=[('Mithral breastplate', 'Higher max Dex, so more of your Intelligence counts for AC.'),
           ('Headband of vast intelligence', 'Know your enemy checks and AC through mind over metal.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Each foe needs a Knowledge check, and many types need different Knowledge skills.',
          'Armor and weapon training stall for ten levels.',
          'Mind over metal is capped by the armor\'s max Dex.'],
    eitr='Under EitR, Combat Expertise and Power Attack are removed, Improved Trip merges into Deft Maneuvers, and Dodge includes Mobility, so the entry and several picks change ({{label:ask}} #{eitr}); Weapon Focus and Improved Critical cover the heavy blades group.',
    ask=[1],
)

EITR_INTRO = ('EitR removes Combat Expertise, an entry feat (Defensive Stance replaces it), and folds Mobility into Dodge, another entry feat. '
              'Skill Focus is unchanged. With Dodge including Mobility, the defensive stance\'s 6th-level benefit becomes the +6 AC version.')
EITR_EXTRA = [
    ['Defensive stance at 6th', 'Dodge now includes Mobility.', 'You already have Mobility, so the AC bonus against attacks of opportunity from the studied foe is +6.', 'Table 2-2'],
    ['Power Attack, Furious Focus, Improved and Greater Trip (sample)', 'Power Attack is removed; Improved Trip merges into Deft Maneuvers.', 'Use Risky Strike and take Deft Maneuvers, then Greater Trip.', 'App. II, III'],
]
EITR_NOT = ['Skill and BAB requirements', 'Most class features']

ASK = [
    ('eitr', 'Student of war entry under EitR',
     'EitR removes Combat Expertise but never mentions prestige classes. Agree what meets that requirement (EitR replaces it with Defensive Stance, a free option at BAB +1) '
     'and whether you need a feat in its place.'),
]
TRAPS = [
    ['Know your enemy works without a check', 'You must succeed at the Knowledge check (DC 10 + HD) for the creature\'s type.'],
    ['Mind over metal works unarmored', 'Only while using armor or a shield, and up to the armor\'s max Dex bonus.'],
    ['Anticipate stops any spell', 'Only effects you saved against; not effects without a save.'],
    ['Telling blow beats DR/—', 'Only typed DR, up to 5 points, and not against creatures immune to critical hits.'],
]
