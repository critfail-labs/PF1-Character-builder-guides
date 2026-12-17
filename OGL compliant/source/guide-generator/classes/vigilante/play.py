"""Vigilante tome: playing the class. Identities, the unaware problem, action economy, the numbers by level, skills, level-by-level advice.

Facts are from the vigilante class text and the talent texts in builder-ref. The damage column is worked out under the assumptions printed
with it; it is a guide, not a rule.
"""

# level, avenger BAB, stalker BAB, avenger hit, stalker hit on an unaware foe, stalker hit when flanking (assumptions in play())
NUMBERS = [
    ('1', '+1', '+0', '16', '8', '6'),
    ('3', '+3', '+2', '16', '13.5', '9.5'),
    ('5', '+5', '+3', '20', '20', '14'),
    ('7', '+7/+2', '+5', '22', '26.5', '18.5'),
    ('9', '+9/+4', '+6/+1', '30', '33', '23'),
    ('11', '+11/+6/+1', '+8/+3', '31', '38.5', '26.5'),
    ('13', '+13/+8/+3', '+9/+4', '35', '45', '31'),
    ('15', '+15/+10/+5', '+11/+6/+1', '38', '51.5', '35.5'),
    ('17', '+17/+12/+7/+2', '+12/+7/+2', '42', '57', '39'),
    ('19', '+19/+14/+9/+4', '+14/+9/+4', '42', '62.5', '42.5'),
]


def play(g, ask):
    c = g.chapter('Playing a Vigilante', 'Two identities, the unaware problem, the numbers by level, skills and tactics', key='play')
    c.bottom('Spend your adventuring days in your vigilante identity and your town days in your social one. A stalker\'s whole game is making '
             'foes unaware or denied their Dex: plan it with the party. An avenger plays like a fighter with more skills. Buy quick change at '
             '7th so a surprise attack never catches you in the wrong clothes.')

    c.h('Two identities at the table')
    c.table(['Question', 'What the rules say'], [
        ['How long does a change take?', '1 minute out of sight. Quick change (7th): a full-round action. Immediate change (13th): a move '
                                         'action. Magic that changes appearance (a hat of disguise) doesn\'t shorten it.'],
        ['What works in which identity?', 'Most social talents need your social identity. Vigilante talents work in either, but using one in '
                                          'your social identity needs a Disguise check against every onlooker\'s Perception, without '
                                          'seamless guise.'],
        ['Two alignments?', 'Yes, at most one step apart on each axis. Spells and items use the current one; a feat, class or ability you '
                            'qualify for by alignment needs both to qualify.'],
        ['Can I be found by magic?', 'Scrying and locating magic find you only in the identity they look for, unless the caster knows the two '
                                     'are one person.'],
        ['What if someone suspects?', 'Seamless guise: a Disguise check at +20 to pass as your current identity.'],
    ], [0.3, 0.7], small=True)
    c.callout('note', 'The secret is a story engine',
              f'How hard the GM pushes on your secret decides how many social talents you spend on hiding it (Ask Your GM #{ask["exposure"]}). '
              'Talk about it at session zero: a vigilante whose identity never matters should take the social talents that work anywhere.')

    c.h('The unaware problem')
    c.p(f'Startling, frightening and stunning appearance, the stalker\'s full hidden strike dice and the asterisk talents all need a foe that '
        f'is unaware of you. Once a fight starts, foes are aware unless you make them unaware again (Ask Your GM #{ask["unaware"]}).', 'small')
    c.table(['How', 'When it works'], [
        ['Stealth before the fight', 'The opener. Sure-footed (full speed while sneaking) and a high Dex make it routine.'],
        ['Hide in plain sight (8th, stalker)', 'Hide again during the fight within 10 ft. of dim light, then strike an unaware foe.'],
        ['Invisibility', '[[Invisibility]] from a wand or an ally, [[Greater Invisibility]] later. The cabalist\'s shadowy appearance gives it once a day.'],
        ['Darkness and darkvision', 'Shadow\'s sight gives darkvision; a foe without it in magical darkness may lose track of you.'],
        ['Allies who think you an ally', 'Hidden strike works on a foe that thinks you an ally: the social infiltrator\'s ambush.'],
        ['Flanking or denied Dex', 'Not unaware, but hidden strike still applies in d4s. Cunning feint (8th), Greater Feint, a blinded or '
                                   'stunned foe, or flanking with the party\'s melee.'],
        ['Up close and personal (4th, stalker)', 'Tumble through the foe\'s space: full dice on a successful Acrobatics check, every round.'],
    ], [0.32, 0.68], small=True)

    c.h('The numbers by level')
    c.p('Average damage per hit, before Power Attack\'s attack penalty and crits. Avenger: greatsword (2d6), Str 18 at 1st rising to 28 with '
        'increases and a belt, Power Attack two-handed, signature weapon\'s Weapon Specialization from 8th and a +1 to +5 weapon. Stalker: rapier (1d6), '
        'Str 10, lethal grace from 2nd (half level to damage), a +1 to +5 weapon, hidden strike in d8s (unaware) or d4s (flanking).', 'small')
    c.table(['Lvl', 'Avenger BAB', 'Stalker BAB', 'Avenger hit', 'Stalker unaware', 'Stalker flanking'],
            [list(r) for r in NUMBERS], [0.08, 0.2, 0.18, 0.16, 0.19, 0.19], small=True)
    c.p('Per hit the stalker keeps up, even when only flanking, because lethal grace adds half her level. The avenger wins on everything '
        'else: up to +5 more to hit (more with Weapon Focus free), his second attack two levels earlier, no setup, and nothing that is immune to it '
        '(hidden strike is precision damage, which some creatures ignore). That is the class in one line.', 'small')

    c.h('Skills')
    c.table(['Skill', 'Why'], [
        ['Stealth', 'The stalker\'s main skill: every unaware foe starts here. An avenger wants some too.'],
        ['Perception, Sense Motive', 'Notice ambushes and the people trying to unmask you.'],
        ['Disguise', 'Seamless guise and the social talents run on it; changing in front of onlookers calls for it.'],
        ['Intimidate', 'Frightening appearance, renown\'s +4 to +8, Mockery and shatter-defenses builds.'],
        ['Bluff, Diplomacy', 'The face skills; social grace adds +4 in your social identity.'],
        ['Acrobatics', 'Up close and personal, tumbling past foes, and the jumping talents.'],
        ['Disable Device', 'A stalker is often the party\'s trap expert (not a class skill for the warlock, cabalist or zealot).'],
        ['Knowledge (local), (nobility)', 'Court intrigue and city work.'],
        ['Use Magic Device', 'Wands of [[Invisibility]] and [[Cure Light Wounds]].'],
    ], [0.3, 0.7], small=True)

    c.h('Level by level')
    c.table(['Levels', 'What changes and what to do'], [
        ['1 to 4', 'Pick avenger or stalker, a weapon and one social talent. Signature weapon (avenger) or stalker sense (stalker) at 2nd. A '
                   'stalker fights next to an ally to flank; an avenger front-lines.'],
        ['5 to 8', 'Startling appearance at 5th makes the opener reliable. Quick change at 7th. Avenger: Weapon Specialization free at 8th '
                   'and a second attack at 6th. Stalker: hide in plain sight at 8th.'],
        ['9 to 12', 'Frightening appearance at 11th demoralizes groups. Mad rush (avenger) and mighty ambush (stalker) arrive. Casting '
                    'archetypes get 4th-level spells at 10th.'],
        ['13 to 16', 'Immediate change at 13th. Improved evasion and improved uncanny dodge for the stalker from 12th.'],
        ['17 to 20', 'Stunning appearance at 17th. Take Perfect Body, Flawless Mind or Past Your Limits at 20th.'],
    ], [0.14, 0.86], small=True)
    c.callout('tip', 'Tactics in one box',
              'Avenger: charge or close and full attack; Power Attack always. Stalker: open from Stealth with startling appearance, then flank or '
              'feint; re-hide with hide in plain sight. Warlock: mystic bolts from 30 ft. against touch AC from 5th, buff spells first. '
              'Zealot: judgment, smite, then weapon. Everyone: change identities before the fight, never during it.')
