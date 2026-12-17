"""Assassin: content. Rules from classes/prestige.md (builder-ref text, CRB pg. 378)."""

NAME, PACKAGE, VERSION, MOTIF = 'Assassin', 'prestige_assassin', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: the slayer row names the assassinate advanced slayer talent; there is no slayer assassin archetype)'
TAGLINE = 'a short guide to the assassin prestige class, the death-attack killer, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 2

LEAD = ('The assassin adds sneak attack at every odd level and the death attack: study a target for 3 rounds, then a melee sneak attack that kills or paralyzes on '
        'a failed Fortitude save. It is easy to enter (skills and an evil act) and strong outside combat, but three rounds of study rarely happen in a fight.')

GLANCE = [
    ('Role', 'Infiltrator and killer of unaware targets; a rogue with more sneak attack and a save-or-die ambush.'),
    ('Best way in', 'Any class with Stealth at 5th (enter at 6th): Unchained rogue 5 is the natural route. Must be evil.'),
    ('Strengths', 'Sneak attack +5d6 over ten levels (stacking); death attack with an Int-based DC; uncanny dodge; hide in plain sight at 8th.'),
    ('Weaknesses', 'Death attack needs 3 rounds of study unnoticed; evil only; d8, 3/4 BAB, no talents; 4 + Int skill ranks, less than a rogue.'),
]
BOTTOM = ('Take it for an evil campaign built around ambushes and infiltration. In open combat an Unchained rogue or a slayer does as well or better. '
          'Enter at 6th and plan your Int: it sets the death attack DC.')

HOW = {
    'Alignment': 'Any evil.',
    'Skills': 'Disguise 2 ranks and Stealth 5 ranks (character level 5).',
    'Special': 'Kill someone for no other reason than to become an assassin: a roleplaying step to agree with your GM ({{label:ask}} #{kill}).',
}
ENTRY = dict(ranks={'Disguise': 2, 'Stealth': 5}, other=['evil', 'the kill'])

ROUTES = [
    dict(name='Rogue (Unchained) 5', how='Stealth and Disguise are class skills; sneak attack +3d6 to start.', sequence=[['Rogue (Unchained)', 5]]),
    dict(name='Slayer 5', how='Full BAB and studied target; sneak attack +1d6 by 5th.', sequence=[['Slayer', 5]]),
    dict(name='Ninja 5', how='As the rogue; ki and tricks stall.', sequence=[['Ninja', 5]]),
    dict(name='Fighter 5', how='No sneak attack before you enter, so the assassin\'s own +5d6 is all you get.', sequence=[['Fighter', 5]]),
]

FEATURES_INTRO = ('Proficient with hand, light and heavy crossbows, daggers, dart, rapier, sap, shortbows and short sword, and light armor (no shields). '
                  'Also: poison use at 1st, save bonus against poison (+1 at 2nd, rising to +5 at 10th), hidden weapons at 4th (class level on Sleight of Hand to hide weapons). Improved uncanny dodge (5th) is rated with uncanny dodge.')
FEATURES = '''
5 | Sneak Attack | +1d6 at 1st, 3rd, 5th, 7th and 9th, stacking with sneak attack from other classes. |
4 | Death Attack | Study a target for 3 rounds (standard actions), then within 3 rounds a melee sneak attack that deals damage: Fortitude save (DC 10 + assassin level + Int modifier) or die, or be paralyzed for 1d6 rounds + 1 per level (your choice). Fails if the target notices you or knows you as an enemy. | db=Death Attack (Ex)
3 | Swift Death | At 9th, once a day, a death attack without study (still a melee sneak attack that deals damage). | db=Swift Death (Ex)
3 | Hide in Plain Sight | At 8th, Stealth while observed within 10 ft. of dim light. | db=Hide in Plain Sight (Su)
3 | Uncanny Dodge | At 2nd; improved uncanny dodge at 5th. If you already have it, you get the improved version. | db=Uncanny Dodge (Ex)
2 | Angel of Death | At 10th, once a day, a successful death attack crumbles the body to dust: no raise dead or resurrection (true resurrection works). Declare before the attack. | db=Angel of Death (Su)
2 | True Death | At 4th, victims of your death attack are harder to raise (caster level check DC 15 + assassin level, unless remove curse first). | db=True Death (Su)
1 | Quiet Death | At 6th, after a death attack kills in a surprise round, a Stealth check to avoid being identified. | db=Quiet Death (Ex)
'''

FEEDERS = '''
4 | Rogue (Unchained) | Sneak attack stacks, skills and talents; the assassin trades talents for the death attack.
3 | Slayer | Full BAB and studied target; good at killing, but the slayer\'s own assassinate advanced talent (from slayer 10th) may suit you better.
3 | Ninja | Same timing as the rogue; ki stalls.
2 | Fighter | Enters easily but has no sneak attack to stack.
2 | Bard | Disguise and Stealth are easy, but spells and performance stall.
'''

PATH_ROUTE = 'Rogue (Unchained) 5'
PATH = dict(
    name='Rapier assassin', rating=2, tags=['stealth', 'melee'],
    pitch='A human Unchained rogue 5 who enters at 6th, stacks sneak attack to +10d6, and ends rogue 10 / assassin 10.',
    online='Enters at 6th (death attack); hide in plain sight at 13th; swift death at 14th.',
    round='Before a fight: study the target unseen for 3 rounds, then strike. In a fight: flank and sneak attack, using swift death once a day.',
    build=[('Race', 'Human: a bonus feat and +2 Dex.'),
           ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 15, Wis 12, Cha 11.'),
           ('Classes', 'Rogue (Unchained) 5, assassin 10, rogue (Unchained) 5. Sneak attack +10d6 at 20th.'),
           ('Alignment', 'Any evil.')],
    sequence=[['Rogue (Unchained)', 5], ['Assassin', 10], ['Rogue (Unchained)', 5]],
    multiclass='Unchained rogue to 5, all ten assassin levels, then rogue.',
    levels=[
        (1, 'Rogue 1: Dodge, Improved Initiative (human).'),
        (3, 'Rogue 3: Weapon Focus (rapier).'),
        (5, 'Rogue 5: Mobility. Stealth 5 ranks, Disguise 2 ranks.'),
        (6, 'Assassin 1: Death attack, sneak attack +4d6.'),
        (7, 'Assassin 2: Combat Reflexes.'),
        (9, 'Assassin 4: Spring Attack.'),
        (11, 'Assassin 6: Iron Will.'),
        (13, 'Assassin 8: Improved Critical (rapier). Hide in plain sight.'),
        (14, 'Assassin 9: swift death.'),
        (15, 'Assassin 10: Critical Focus. Angel of death.'),
        (17, 'Rogue 7: Toughness.'),
        (19, 'Rogue 9: Great Fortitude.'),
    ],
    items=[('Headband of vast intelligence', 'Raises the death attack DC.'),
           ('Hat of disguise', 'Get close enough to study a target.'),
           ('Agile or keen rapier', 'Dex to damage, or more criticals.')],
    weak=['Death attack needs 3 rounds unnoticed: rare once initiative is rolled.',
          'Fewer skill ranks and no talents while an assassin.',
          'Evil only: talk to your GM about the campaign.'],
    eitr='Mobility is removed under EitR (Dodge now includes it): spend that feat elsewhere. Spring Attack then needs only Dex 13, Dodge and BAB +4.',
)

EITR_INTRO = 'The assassin has no feat requirement and no feat-based feature, so EitR changes neither entry nor the class.'
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Every class feature']

ASK = [
    ('kill', 'The assassin\'s kill',
     'The requirement is a roleplaying act (killing someone only to become an assassin). Agree with your GM how it happens and what it means for the party.'),
]
TRAPS = [
    ['Death attack works in any sneak attack', 'Only after 3 rounds of study, unnoticed, with a melee sneak attack that deals damage, within the next 3 rounds.'],
    ['Studying is a free action', 'Each round of study is a standard action.'],
    ['A failed death attack can be retried at once', 'A save or 3 rounds without attacking means 3 new rounds of study.'],
    ['Angel of death prevents all raising', 'True resurrection still works.'],
]
