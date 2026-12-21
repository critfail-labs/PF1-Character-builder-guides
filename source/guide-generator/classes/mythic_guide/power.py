"""Mythic Player's Guide: mythic power, how it resets, surge, the base mythic abilities and mythic boons."""
from classes.common import mythic_rules as R

BOONS = [
    ('Assassinate', 'Defeat a mythic creature at full hit points with one attack.'),
    ('Behind Me', 'The group defeats four or more foes while at most one PC takes damage.'),
    ('Bloodless Victory', 'Defeat a mythic foe with nonlethal damage only.'),
    ('Calm Down', 'End or prevent a fight with a mythic foe with one skill check.'),
    ('Cling to Life', 'Survive one attack of massive damage and beat the Fortitude save by 5 or more.'),
    ('Close Call', 'Defeat a creature that has you entangled, grappled or swallowed whole.'),
    ('Counter Caster', 'Counterspell three or more spells from one enemy caster.'),
    ('Critical Chain', 'Three critical hits in a row without a miss.'),
    ('Deadly Dance', 'Provoke four or more attacks of opportunity in a round and take no hits.'),
    ('Death\'s Door', 'Confirm a critical hit on a mythic foe while at 0 or fewer hit points.'),
    ('Deep Breath', 'Defeat a mythic foe underwater without magical breathing.'),
    ('Desperate Measures', 'Start a fight with a mythic foe with no mythic power left.'),
    ('Distant Crit', 'A ranged critical hit at the weapon\'s maximum range increment.'),
    ('Final Gift', 'At 0 hit points, heal an ally instead of yourself and fall dying.'),
    ('First to Fall', 'Defeat a mythic foe before any other creature acts.'),
    ('Indestructible', 'Survive three critical hits in one encounter.'),
    ('Maneuver Display', 'Succeed at four different combat maneuvers.'),
    ('Mass Obliteration', 'Defeat six or more creatures with one spell, ending the encounter.'),
    ('Massive Attack', 'One attack deals half a mythic creature\'s total hit points (minimum 50).'),
    ('Massive Swing', 'Damage five or more creatures with attacks in one round.'),
    ('Master Healer', 'Heal a dying creature to full with one spell, item or ability.'),
    ('Mythic Challenge', 'In one day, defeat mythic foes whose tiers total 3 × the party\'s highest tier.'),
    ('Outrageous Lie', 'Convince a creature of a nearly impossible lie (-20 on the check).'),
    ('Overkill', 'A siege engine deals massive damage to a mythic creature.'),
    ('Performance Victory', 'Keep a bardic performance going for 8 or more rounds.'),
    ('Pinpoint', 'Three hits on a creature with total concealment from you.'),
    ('Push On', 'The group overcomes six or more encounters without resting.'),
    ('Resilient Caster', 'Take a critical hit while casting, make the concentration check and defeat a foe with the spell.'),
    ('Return to Sender', 'Catch a projectile and hit the attacker with it within a round.'),
    ('Savant', 'Succeed at a DC 20+ skill check after rolling a natural 5 or less.'),
    ('School Display', 'Cast a spell from every school (counting only high-level spells).'),
    ('Shield Ally', 'Use path abilities to save an ally from all damage three times.'),
    ('Skill Supremacy', 'Beat a skill DC by 20 or more.'),
    ('Solo Warrior', 'Defeat a mythic creature with no help.'),
    ('Swift Doom', 'Defeat a mythic creature with one spell before it acts.'),
    ('Swift Victory', 'The group wins an encounter in one round.'),
    ('Tumbler', 'Use Acrobatics to pass five foes\' threatened areas in a round without provoking.'),
    ('Undead Bane', 'One channel defeats eight undead or four mythic undead.'),
    ('Unstoppable', 'Suffer three of the listed crippling conditions at once while fighting a mythic foe.'),
    ('Wild Warrior', 'Defeat a mythic foe while polymorphed.'),
    ('Wrestler', 'Reverse a grapple and pin that foe the next turn.'),
]


def power(g, ask):
    c = g.chapter('Mythic Power, Surge and the Base Abilities', 'How much power you have, what spends it, and when it comes back', key='power')
    c.p('Mythic power is the fuel of almost everything mythic. Every mythic choice you make competes for the same daily pool, so the pool decides how '
        'many fights a day you can be truly mythic in.', 'body')
    c.h('Mythic power, question by question')
    R.power_economy(c, ask)
    c.h('Uses per day by tier')
    rows = [[str(t), str(3 + 2 * t), str(5 + 2 * t), str(9 + 2 * t), '1 an hour' if t == 10 else '—'] for t in range(1, 11)]
    c.table(['Tier', 'Base', 'With 1 Extra Mythic Power', 'With all four (+8)', 'Hourly regain'], rows, [0.1, 0.14, 0.28, 0.26, 0.22])
    c.p('"All four" is the [[universal:Extra Mythic Power|Extra Mythic Power]] path ability three times (+6) and the [[mythic:Extra Mythic Power|Extra Mythic Power feat]] (+2). '
        'Path abilities cost one path ability slot each, so most heroes take one or two.', 'small')
    c.h('Surge in detail')
    c.bullets([
        '**When:** an immediate action, after you see the d20 result (attack, save, skill or ability check, caster level check, initiative, anything rolled on a d20) '
        'and before the outcome stands. It can change the outcome.',
        '**Cost:** 1 use of mythic power. **Die:** 1d6 at tiers 1 to 3, 1d8 at 4 to 6, 1d10 at 7 to 9, 1d12 at 10.',
        '**One a round:** it uses your immediate action, so you can\'t surge and use force of will (or a swift-action power) in the same round, and a surge on '
        'someone else\'s turn uses up your next swift action.',
        '**Best uses:** the save against the spell that ends the fight, the attack that drops the villain, the check that saves the party. Don\'t surge an '
        'attack that only adds a little damage.',
        '**Make it stronger:** [[Potent Surge]] (+1), [[Lucky Surge]] (roll twice, take the higher), [[Maximize Surge]] (once a day, treat the die as its maximum '
        'for 2 uses). Some path abilities add to surge too.',
    ])
    c.h('The base mythic abilities')
    R.base_abilities(c, ask)
    c.callout('tip', 'Spending your pool well',
              '**Tier 1 to 3 (5 to 9 uses):** your path\'s tier-1 ability and surge on saves that matter. Expect one big fight a day to empty you.',
              '**Tier 4 to 6 (11 to 15 uses):** add amazing initiative in the decisive fight. One Extra Mythic Power makes a big difference here.',
              '**Tier 7 to 10 (17 to 23 uses):** force of will and unstoppable join the list; at tier 10, legendary hero gives back a use every hour.',
              'At any tier, keep 1 or 2 uses back for a surge on a save, and ask for boons: they refill you mid-day.')
    c.h('Mythic boons: getting power back mid-day')
    c.p('When you pull off an astounding feat of bravery, cunning or luck, the GM can grant a **boon**: you regain 1 use of mythic power (never above your '
        'maximum). Every PC involved in the moment should share it, and no character should get more than one an encounter, though the GM can waive that. '
        'Boons aren\'t automatic: a build designed to crit gets one only when it does so in extreme circumstances. Most need a mythic foe, or a suitably '
        'tough normal one. These are the book\'s examples; any extraordinary moment can earn one.', 'small')
    half = (len(BOONS) + 1) // 2
    rows = [[f'**{a[0]}**', a[1], f'**{b[0]}**' if b else '', b[1] if b else ''] for a, b in
            zip(BOONS[:half], BOONS[half:] + [None] * (half - len(BOONS[half:])))]
    c.table(['Boon', 'Moment', 'Boon', 'Moment'], rows, [0.14, 0.36, 0.14, 0.36])
    c.bottom('You have 3 + double your tier uses a day, back to full once a day; only boons, legendary hero and a few abilities give power back before '
             'then, and recuperation never does. Spend it where a roll decides the fight, and take one [[universal:Extra Mythic Power|Extra Mythic Power]] if your path '
             'spends power every round.')
