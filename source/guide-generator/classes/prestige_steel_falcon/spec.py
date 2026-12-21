"""Hidden Republic Agent: content. Rules from builder-ref text (Adventurer's Guide pg. 70; Hidden Republic, Spirit of Liberty pg. 22)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Republic Agent', 'prestige_steel_falcon', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: Furious Focus needs a two-handed weapon, so the longsword is wielded in two hands)'
TAGLINE = 'a short guide to the Hidden Republic Agent prestige class, the Hidden Eagle Order knight diplomat who hunts slavers, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden Republic Agent is a d10, full BAB Hidden Eagle Order knight of Hidden Republic with good Fortitude and 4 + Int skills, and no spellcasting. It adds a '
        'favored-enemy bonus against slavers (+2 to +6 on attacks, damage and key skills), +4 against charm, compulsion and possession, rerolls '
        '(once to three times a day), inspire courage that stacks with bard levels, three ranger traps, a +4 aid another, a share of your slaver bonus '
        'for allies, Diplomacy and Sense Motive tricks, constant feather fall with jump and Perception bonuses, chain-breaking, and a fear aura. '
        'Entry needs a good character with Iron Will, Diplomacy 5, Sense Motive 5, Knowledge (history) 2 and Knowledge (local) 2, and an invitation.')

GLANCE = [
    ('Role', 'Bard, paladin or cavalier in a Hidden Republic or anti-slavery campaign who wants full BAB and party support.'),
    ('Best way in', 'Bard 5 (enter at 6th): every skill is a class skill, and heroic speech stacks with your inspire courage.'),
    ('Strengths', 'd10 and full BAB; strong bonuses against slavers; heroic speech stacks with bard levels; rerolls; +4 to Will saves against mind control; superior aid.'),
    ('Weaknesses', 'No spellcasting; many features only work against slavers; an invitation from a senior Hidden Eagle Order knight is required; the base class\'s own features stall.'),
]
BOTTOM = ('A good pick in a Hidden Republic or slaver-hunting campaign: a bard gains full BAB and d10 while [[Heroic Speech]] keeps inspire courage rising, '
          'and [[Enemy of Slavers]] is a real favored enemy. Against other foes it is a decent support martial.')

HOW = {
    'Alignment': 'Any good.',
    'Feat': 'Iron Will: one feat.',
    'Skills': 'Diplomacy 5, Sense Motive 5, Knowledge (history) 2 and Knowledge (local) 2 ranks: 5th level at the earliest.',
    'Special': 'Invited by a senior Hidden Eagle Order knight: a story goal to agree with your GM.',
}
ENTRY = dict(ranks={'Diplomacy': 5, 'Sense Motive': 5, 'Knowledge (history)': 2, 'Knowledge (local)': 2},
             feats=['Iron Will'],
             other=['any good alignment', 'invited into the Hidden Eagle Order by a senior Hidden Eagle Order knight'])

ROUTES = [
    dict(name='Bard 5', how='All four skills are class skills; heroic speech stacks with your inspire courage.', sequence=[['Bard', 5]]),
    dict(name='Paladin 5', how='Diplomacy and Sense Motive are class skills; the two Knowledge skills are cross-class (2 ranks each is fine).', sequence=[['Paladin', 5]]),
    dict(name='Cavalier 5', how='Diplomacy and Sense Motive are class skills; the two Knowledge skills are cross-class.', sequence=[['Cavalier', 5]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. Hidden Unicorn Lord\'s fury is at 8th on the class table but 7th in the text ({{label:ask}} #{fury}). '
                  'd10, full BAB, good Fortitude, 4 + Int skills.')
FEATURES = '''
4 | Enemy of Slavers | +2 (+4 at 5th, +6 at 9th) on weapon attacks and damage and on Bluff, Knowledge, Perception, Sense Motive and Survival against slavers and slave owners; a favored enemy bonus that does not stack with others. | db=Enemy of Slavers (Ex)
4 | Heroic Speech | At 3rd, inspire courage as a bard of your class level, stacking with bard levels, for level + Cha rounds a day. | db=Heroic Speech (Su)
3 | Heart of Freedom | +4 morale bonus on saves against charm, compulsion and possession. | db=Heart of Freedom (Ex)
3 | Luck of the Eagle | At 2nd, reroll a d20 before the result is known, once a day (twice at 6th, three times at 10th). | db=Luck of the Eagle (Ex)
3 | Superior Aid | At 4th, aid another gives +4 instead of +2. | db=Superior Aid (Ex)
3 | Hidden Unicorn Lord's Fury | Once a day, a 30-ft. fear aura (CL 10th, Will DC 15 + Cha) that also lets allies resave against charm, compulsion and possession. | db=Hidden Unicorn Lord’s Fury (Su)
2 | Comrade's Bond | At 4th, allies within 30 ft. gain half your slaver bonus for Cha rounds; move action once a day, swift twice a day at 7th, free three times at 10th. | db=Comrade’s Bond (Ex)
2 | Natural Traps | At 3rd, Learn Ranger Trap as a bonus feat (no Survival needed); a second trap at 6th, a third at 9th. | db=Natural Traps (Ex)
2 | Hidden Unicorn Lord's Blessing | At 5th, constant feather fall, +4 Perception and +10 on jumps. | db=Hidden Unicorn Lord’s Blessing (Su)
1 | Subtle Manipulator | At 5th, study a foe for a round and win a Sense Motive check for +5 on Diplomacy with it for days. | db=Subtle Manipulator (Ex)
1 | Chainbreaker | At 6th, ignore 10 hardness on chains and bindings; +10 to escape manacles or ropes. | db=Chainbreaker (Ex)
1 | Sailor and Survivalist | Add your class level to Profession (sailor) and to Survival to navigate. | db=Sailor and Survivalist (Ex)
'''

FEEDERS = '''
3 | Bard | Gains d10 and full BAB, and heroic speech keeps inspire courage rising; spellcasting stops.
3 | Paladin | Skills fit and Will saves are high; smite, spells and mercies stall.
2 | Cavalier | Skills fit; challenge and order abilities stall.
'''

PATH_ROUTE = 'Bard 5'
PATH = dict(
    name='Voice of liberty', rating=3, tags=['melee', 'buff'],
    pitch='A human bard 5 with a two-handed longsword (no shield) who enters at 6th, takes all ten steel falcon levels for full BAB and stacking inspire courage, and finishes as a bard.',
    online='Online at 6th (enemy of slavers); luck of the eagle at 7th; heroic speech and traps at 8th; superior aid at 9th; blessing at 10th; fear aura at 13th.',
    round='Start inspire courage, Power Attack with the longsword in two hands (Furious Focus), and spend luck of the eagle on a missed key roll; share your slaver bonus with comrade\'s bond against slavers.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 17 (15 + 2), Dex 14, Con 14, Int 10, Wis 13, Cha 14.'),
           ('Classes', 'Bard 5, Hidden Republic Agent 10, bard 5.'),
           ('Alignment', 'Any good.')],
    sequence=[['Bard', 5], ['Hidden Republic Agent', 10], ['Bard', 5]],
    multiclass='Bard to 5, all ten steel falcon levels, then bard.',
    levels=[
        (1, 'Bard 1: Iron Will, Toughness (human).'),
        (3, 'Bard 3: Power Attack.'),
        (5, 'Bard 5: Weapon Focus (longsword). 5 ranks in Diplomacy and Sense Motive, 2 in Knowledge (history) and Knowledge (local).'),
        (6, 'Hidden Republic Agent 1: enemy of slavers, heart of freedom.'),
        (7, 'Hidden Republic Agent 2: Furious Focus. Luck of the eagle.'),
        (8, 'Hidden Republic Agent 3: Learn Ranger Trap (bonus) from steel falcon. Heroic speech.'),
        (9, 'Hidden Republic Agent 4: Improved Initiative. Comrade\'s bond, superior aid.'),
        (10, 'Hidden Republic Agent 5: Hidden Unicorn Lord\'s blessing, subtle manipulator.'),
        (11, 'Hidden Republic Agent 6: Vital Strike. Chainbreaker.'),
        (13, 'Hidden Republic Agent 8: Improved Critical (longsword). Hidden Unicorn Lord\'s fury.'),
        (15, 'Hidden Republic Agent 10: Improved Vital Strike.'),
        (17, 'Bard 7: Lightning Reflexes.'),
        (19, 'Bard 9: Greater Vital Strike.'),
    ],
    items=[('+1 longsword', 'Your main weapon, wielded in two hands.'),
           ('Belt of giant strength', 'Attack and damage.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['No spellcasting for ten levels.',
          'The best features only work against slavers.',
          'Needs an invitation from a senior Hidden Eagle Order knight.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), so the 3rd and 7th-level picks change; Weapon Focus and Improved Critical cover the heavy blades group.',
    ask=[1],
)

EITR_INTRO = ('Iron Will, the only entry feat, is unchanged in EitR, so entry does not change. The sample build\'s Power Attack picks do.')
EITR_EXTRA = [
    ['Power Attack and Furious Focus (sample 3rd, 7th)', 'Power Attack is removed; Furious Focus needs it.', 'Use Risky Strike, and take two other feats in those slots.', 'App. II'],
]
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('fury', 'Hidden Unicorn Lord\'s fury: 7th or 8th level',
     'The class table lists Hidden Unicorn Lord\'s fury at 8th; the feature text says 7th. Agree which applies; this guide uses the table (8th).'),
]
TRAPS = [
    ['Enemy of slavers stacks with favored enemy', 'No: against a slaver who is also a favored enemy, use the higher bonus.'],
    ['Heroic speech uses your bardic performance rounds', 'It has its own rounds: class level + Cha a day.'],
    ['Luck of the eagle lets you keep the better roll', 'You must take the reroll, even if it is lower.'],
    ['Natural traps need Survival 5', 'Learn Ranger Trap comes without its Survival requirement.'],
]
