"""Hidden Middle Sea Pirate: content. Rules from classes/prestige.md (builder-ref text, Pirates of the Hidden Middle Sea)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Middle Sea Pirate', 'prestige_inner_sea_pirate', '1.0', 'sword'
TAGLINE = 'a short guide to the Hidden Middle Sea Pirate prestige class, the sneak-attacking swashbuckler of the open sea, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden Middle Sea Pirate is a d8, 3/4 BAB skirmisher with good Reflex and 6 + Int skills. It adds +4d6 sneak attack over ten levels '
        '(stacking with a rogue\'s), proficiency with the cutlass, hook hand, rapier and short sword, and a run of pirate tricks: a few '
        'help in a fight (+1 to hit with a rapier, a free trip or demoralize after a sneak attack), most help at sea. Entry needs only '
        'a nonlawful alignment and 5 ranks in Appraise, Profession (sailor) and Swim.')

GLANCE = [
    ('Role', 'Sneak-attacking skirmisher with shipboard tricks.'),
    ('Best way in', 'Rogue 5 (enter at 6th): all three skills are class skills, and sneak attack stacks.'),
    ('Strengths', 'Easy entry at 6th for any class; sneak attack stacks with a rogue\'s (9d6 at 20 in the sample); foot sweep and fearsome advance add a trip or demoralize after a sneak attack; 6 + Int skills.'),
    ('Weaknesses', 'Many tricks only matter at sea; only six class skills; the table and the text disagree on when tricks come; rogue talents stall ten levels.'),
]
BOTTOM = ('A fair pick for a rogue in a sea campaign: enter at 6th, keep sneak attack climbing, and take [[Advanced Tricks]] such as foot sweep '
          'and fearsome advance to add a trip or demoralize to every sneak attack. On land, a plain rogue gives up less.')

HOW = {
    'Alignment': 'Any nonlawful.',
    'Skills': 'Appraise, Profession (sailor) and Swim 5 ranks each: 5th level at the earliest, 15 ranks in all.',
}
ENTRY = dict(ranks={'Appraise': 5, 'Profession (sailor)': 5, 'Swim': 5}, other=['any nonlawful alignment'])

ROUTES = [
    dict(name='Rogue 5', how='All three skills are class skills; sneak attack stacks; rogue talents stall.', sequence=[['Rogue', 5]]),
    dict(name='Swashbuckler 5', how='Swim and Profession are class skills, Appraise is not; deeds and panache stall.', sequence=[['Swashbuckler', 5]]),
    dict(name='Slayer 5', how='Swim and Profession are class skills, Appraise is not; sneak attack stacks with the slayer\'s.', sequence=[['Slayer', 5]]),
    dict(name='Fighter 5', how='Swim and Profession are class skills, Appraise is not; 2 + Int skills make 15 ranks hard without Int.', sequence=[['Fighter', 5]]),
]

FEATURES_INTRO = ('Proficient with the cutlass, hook hand, rapier and short sword; no armor. No spellcasting. '
                  'd8, 3/4 BAB, good Reflex, 6 + Int skills.')
FEATURES = '''
4 | Sneak Attack | As the rogue\'s: +1d6 at 1st, 4th, 7th and 10th; stacks with sneak attack from another source. | db=Sneak Attack (Ex)
3 | Advanced Tricks | At 6th, 8th and 9th, an advanced trick may replace a pirate trick: foot sweep (trip after a sneak attack), fearsome advance (demoralize after a sneak attack), defensive climber, shipboard authority (+1 morale bonus to allies), burst of speed. Only one sneak attack trick applies per attack. | db=Advanced Tricks
3 | Pirate Talent | A pirate trick at 2nd, 3rd, 5th, 6th, 8th and 9th by the table (the text says 4th, 7th and 10th; {{label:ask}} #{tricks}): classic duelist (+1 to hit with cutlass, rapier or short sword), hand stab, rigging monkey, storm sailor, deep breath, farseer, quick appraise, windrigger, drink for free. | db=Pirate Talent
'''

FEEDERS = '''
4 | Rogue | All three skills fit and sneak attack stacks; talents and the rogue\'s capstone wait.
3 | Slayer | Sneak attack stacks; studied target and slayer talents stall.
2 | Swashbuckler | Fits the theme, but deeds stop rising and Appraise is cross-class.
2 | Fighter | Fits the theme, but 2 + Int skills and bonus feats stall.
'''

PATH_ROUTE = 'Rogue 5'
PATH = dict(
    name='Rapier corsair', rating=3, tags=['melee', 'skirmisher'],
    pitch='A human rogue 5 with a rapier who enters at 6th, takes all ten pirate levels for sneak attack and the trip and demoralize tricks, and finishes as a rogue.',
    online='Online at 6th (sneak attack 4d6); classic duelist at 7th; Spring Attack at 9th; fearsome advance at 11th; foot sweep at 13th.',
    round='Flank or Spring Attack for sneak attack, then trip with foot sweep or demoralize with fearsome advance.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 14, Wis 12, Cha 13.'),
           ('Classes', 'Rogue 5, Hidden Middle Sea Pirate 10, rogue 5.'),
           ('Alignment', 'Any nonlawful.')],
    sequence=[['Rogue', 5], ['Hidden Middle Sea Pirate', 10], ['Rogue', 5]],
    multiclass='Rogue to 5, all ten pirate levels, then rogue.',
    levels=[
        (1, 'Rogue 1: Improved Initiative, Toughness (human). Sneak attack 1d6.'),
        (2, 'Rogue 2: Weapon Finesse (bonus) from the finesse rogue talent.'),
        (3, 'Rogue 3: Weapon Focus (rapier).'),
        (5, 'Rogue 5: Dodge. 5 ranks each in Appraise, Profession (sailor) and Swim.'),
        (6, 'Pirate 1: sneak attack 4d6 in all.'),
        (7, 'Pirate 2: Mobility; classic duelist (trick).'),
        (8, 'Pirate 3: hand stab (trick).'),
        (9, 'Pirate 4: Spring Attack. Sneak attack 5d6.'),
        (10, 'Pirate 5: storm sailor (trick).'),
        (11, 'Pirate 6: Dazzling Display; fearsome advance (trick).'),
        (12, 'Pirate 7: sneak attack 6d6.'),
        (13, 'Pirate 8: Shatter Defenses; foot sweep (trick).'),
        (14, 'Pirate 9: shipboard authority (trick).'),
        (15, 'Pirate 10: Improved Critical (rapier). Sneak attack 7d6.'),
        (17, 'Rogue 7: Critical Focus. Sneak attack 8d6.'),
        (19, 'Rogue 9: Lightning Reflexes. Sneak attack 9d6.'),
    ],
    items=[('+1 agile rapier', 'Dex to damage.'),
           ('Belt of incredible dexterity', 'Attack, AC and Reflex.'),
           ('Mithral chain shirt', 'Light armor keeps you agile.')],
    weak=['Many tricks only matter at sea.',
          'Rogue talents stall for ten levels.',
          'Only six class skills; the rogue\'s keep you skilled.'],
    eitr='Under EitR, Weapon Finesse is removed (the rapier uses Dex to hit anyway) and Mobility merges into Dodge, so the finesse rogue talent and the 7th-level feat go to other choices; Spring Attack then needs only Dodge.',
    ask=[1],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry, and no class feature names a changed feat. In the sample build, '
              'Weapon Finesse, Mobility, Spring Attack, Weapon Focus and Improved Critical change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('tricks', 'When pirate tricks arrive',
     'The class table gives a pirate trick at 2nd, 3rd, 5th, 6th, 8th and 9th (six tricks), but the text says 4th and every three levels after. This guide follows the table; agree which applies.'),
]
TRAPS = [
    ['Two sneak attack tricks on one hit', 'Only one trick marked as a sneak attack trick applies to each attack, chosen before the roll.'],
    ['Pirate sneak attack replaces a rogue\'s', 'The dice stack.'],
    ['Advanced tricks are extra tricks', 'They replace a pirate trick at 6th, 8th or 9th.'],
    ['A trick can be taken twice', 'Each trick only once.'],
]
