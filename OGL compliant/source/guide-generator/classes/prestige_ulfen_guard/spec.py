"""Hidden Viking Guard: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Viking Guard', 'prestige_ulfen_guard', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: the uncanny dodge dedication at guard 5th gives the chosen ally improved uncanny dodge, since a barbarian 5 already has both)'
TAGLINE = 'a short guide to the Hidden Viking Guard prestige class, the raging bodyguard of Hidden Old Empire\'s emperors, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Hidden Viking Guard is a full-BAB, d10 bodyguard prestige class with good Fortitude and Will and 4 + Int skills. It rages as a '
        'barbarian (its levels stack for rage rounds and rage powers) and picks a chosen ally to protect: trade AC for the ally\'s AC '
        'and Reflex, follow them as an immediate action, and strike foes that close on or attack them. Five guard dedications add rage '
        'powers, uncanny dodge, greater rage, rage on a surprise round, or fighter bonus feats. Entry needs BAB +5, three skills and '
        'Hidden Viking descent.')

GLANCE = [
    ('Role', 'Raging bodyguard who stays next to one ally and punishes anything that comes near them.'),
    ('Best way in', 'Barbarian 5 (enter at 6th): rage levels stack, and BAB +5 comes at 5th.'),
    ('Strengths', 'Full BAB, d10 and good Will; rage and rage powers keep growing; reactive strike gives extra attacks of opportunity; five flexible dedications, including fighter-level feat access.'),
    ('Weaknesses', 'Only humans of Hidden Viking descent; most features need the chosen ally next to you; Knowledge (nobility) and Sense Motive are cross-class for a barbarian.'),
]
BOTTOM = ('A strong pick for a Hidden Viking barbarian who wants to protect a caster: enter at 6th, lose little rage progress, and use '
          '[[Chosen Ally]], [[Tight Follower]] and [[Reactive Strike]] to stay beside them and punish attackers.')

HOW = {
    'Base Attack Bonus': '+5: 5th level for a full-BAB class.',
    'Skills': 'Knowledge (nobility) 2 ranks, Perception 5, Sense Motive 3: 5th level at the earliest.',
    'Special': 'Hidden Viking descent: a human of the Hidden Viking ethnicity ({{label:ask}} #{ulfen}).',
}
ENTRY = dict(bab=5, ranks={'Knowledge (nobility)': 2, 'Perception': 5, 'Sense Motive': 3}, other=['Hidden Viking descent'])

ROUTES = [
    dict(name='Barbarian 5', how='Rage rounds and rage powers stack with the guard\'s; Knowledge (nobility) and Sense Motive are cross-class.', sequence=[['Barbarian', 5]]),
    dict(name='Fighter 5', how='Formal training stacks with fighter levels for feats; gets rage from the class.', sequence=[['Fighter', 5]]),
    dict(name='Paladin 5', how='Both Knowledge (nobility) and Sense Motive are class skills; smite and spells stall.', sequence=[['Paladin', 5]]),
    dict(name='Bloodrager 5', how='Bloodrage and the guard\'s rage may not stack ({{label:ask}} #{rage}); casting stalls.', sequence=[['Bloodrager', 5]]),
]

FEATURES_INTRO = ('No new proficiencies (heavy armor through a dedication). No spellcasting. d10, full BAB, good Fort and Will, 4 + Int skills.')
FEATURES = '''
5 | Rage | Rage as a barbarian; class levels stack with other rage classes for rounds and rage powers. | db=Rage (Ex)
4 | Guard Dedications | At 1st and every 2 levels: rage powers, uncanny dodge (improved, then shared with your ally, if you already have it), greater rage, alert guardian (rage as an immediate action), formal training (fighter feats) and more. | db=Guard Dedications
4 | Reactive Strike | At 8th, an attack of opportunity on a foe that moves next to or attacks your chosen ally. | db=Reactive Strike (Ex)
3 | Chosen Ally | When you rage, pick an ally; next to them, take -1 AC to give them +1 dodge AC and Reflex (+2 at 5th, +3 at 10th). | db=Chosen Ally (Ex)
3 | Tight Follower | At 6th, when your ally moves away, move up to your speed as an immediate action to stay within 10 ft. | db=Tight Follower (Ex)
3 | Unbreakable Defender | At 10th, Diehard near your ally and no fatigue after rage. | db=Unbreakable Defender (Ex)
2 | Adaptable Guardian | At 4th, change your chosen ally as a move action (swift at 8th). | db=Adaptable Guardian (Ex)
2 | Guarded Thoughts | At 2nd, a second save at +5 against a charm or compulsion that would make you attack your ally. | db=Guarded Thoughts (Ex)
'''

FEEDERS = '''
5 | Barbarian | Rage and rage powers stack, so almost nothing stalls; Hidden Viking barbarians fit the story.
3 | Fighter | Formal training counts guard levels as fighter levels; bonus feats come early.
3 | Paladin | Both skills are class skills; smite and spells stall.
2 | Bloodrager | Full BAB and Perception, but bloodrage may not stack with rage.
2 | Skald | Raging song fits the theme, but BAB +5 comes only at 7th.
'''

PATH_ROUTE = 'Barbarian 5'
PATH = dict(
    name='Emperor\'s shield', rating=4, tags=['melee', 'defense'],
    pitch='A Hidden Viking human barbarian 5 with a greataxe who enters at 6th, takes all ten levels to guard the party\'s caster, and finishes as a barbarian.',
    online='Online at 6th (chosen ally, rage on a surprise round); formal training at 8th; tight follower at 11th; reactive strike at 13th; unbreakable defender at 15th.',
    round='Rage and choose the caster as your ally; stand next to them; take attacks of opportunity on anything that closes in, and Step Up after foes that try to slip away.',
    build=[('Race', 'Human (Hidden Viking): a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 14, Con 16, Int 10, Wis 12, Cha 8.'),
           ('Classes', 'Barbarian 5, Hidden Viking Guard 10, barbarian 5.'),
           ('Alignment', 'Any.')],
    sequence=[['Barbarian', 5], ['Hidden Viking Guard', 10], ['Barbarian', 5]],
    multiclass='Barbarian to 5, all ten guard levels, then barbarian.',
    levels=[
        (1, 'Barbarian 1: Power Attack, Combat Reflexes (human).'),
        (2, 'Barbarian 2: superstition (power).'),
        (3, 'Barbarian 3: Bodyguard.'),
        (4, 'Barbarian 4: witch hunter (power).'),
        (5, 'Barbarian 5: In Harm\'s Way. 2 ranks in Knowledge (nobility), 5 in Perception, 3 in Sense Motive.'),
        (6, 'Hidden Viking Guard 1: chosen ally, rage; guard dedication (alert guardian).'),
        (7, 'Hidden Viking Guard 2: Step Up. Guarded thoughts.'),
        (8, 'Hidden Viking Guard 3: Weapon Focus (greataxe) (bonus) from formal training.'),
        (9, 'Hidden Viking Guard 4: Following Step. Adaptable guardian.'),
        (10, 'Hidden Viking Guard 5: guard dedication (uncanny dodge: you already have improved uncanny dodge, so your adjacent chosen ally gains it).'),
        (11, 'Hidden Viking Guard 6: Step Up and Strike. Tight follower.'),
        (12, 'Hidden Viking Guard 7: guard dedication (greater rage).'),
        (13, 'Hidden Viking Guard 8: Iron Will. Reactive strike.'),
        (14, 'Hidden Viking Guard 9: guard dedication (rage power: come and get me).'),
        (15, 'Hidden Viking Guard 10: Toughness. Capstone: unbreakable defender.'),
        (17, 'Barbarian 7: Improved Iron Will.'),
        (19, 'Barbarian 9: Great Fortitude.'),
    ],
    items=[('+1 greataxe', 'Damage on every attack of opportunity.'),
           ('Belt of physical might', 'Str and Con.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Most features need your chosen ally next to you.',
          'Damage reduction and fast movement do not grow while you are a guard.',
          'Only for Hidden Viking characters.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), so the 1st-level pick goes to Toughness and the 15th-level pick to Lightning Reflexes; Step Up needs BAB +1; Weapon Focus covers the axes group.',
    ask=[1, 3],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry. In the sample build, Power Attack, Step Up and Weapon Focus change.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features']

ASK = [
    ('ulfen', 'Who counts as Hidden Viking?',
     'The class needs Hidden Viking descent: in practice a human of the Hidden Viking ethnicity. Agree with your GM whether a half-elf, half-orc or other part-human with Hidden Viking parents qualifies.'),
    ('rage', 'Does bloodrage stack with the guard\'s rage?',
     'Guard levels stack with any other class that grants rage. Agree with your GM whether a bloodrager\'s bloodrage counts as rage for this.'),
    ('ally', 'Chosen ally and party tactics',
     'Most features work only next to or near your chosen ally, chosen when you start raging. Agree with your party who you guard, and with your GM how tight follower movement interacts with readied actions.'),
]
TRAPS = [
    ['Chosen ally is free AC for your friend', 'You take -1 AC for each +1 you give, and only while adjacent.'],
    ['Formal training can be taken at 1st', 'Only from 3rd level; greater rage from 7th.'],
    ['Reactive strike is an extra attack each time', 'Not against a creature you already made an attack of opportunity against that round, and it uses your attacks of opportunity.'],
    ['Rage powers from dedications ignore prerequisites', 'You must qualify, adding guard levels to barbarian levels.'],
]
