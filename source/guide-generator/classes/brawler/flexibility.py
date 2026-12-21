"""Brawler tome: martial flexibility (rules and ready-made packages) and combat maneuvers."""


def flexibility(g, ask):
    c = g.chapter('Martial Flexibility', 'The brawler\'s toolbox: how it works, and what to borrow', key='flexibility')
    c.bottom('Own the feats you use every fight (Power Attack, your style chain). Borrow the ones you need once a day: grapple against a caster, '
             'trip against a brute, Deflect Arrows against archers, Blind-Fight in darkness. Uses are 3 + 1/2 your brawler level a day, and every '
             'feat you pick costs one use.')
    c.table(['Level', 'Feats at once', 'Action'], [
        ['1st', '1', 'Move action. Lasts 1 minute. You must meet every prerequisite.'],
        ['6th', '2', 'One feat as a swift action, or two as a move action. One borrowed feat can meet the other\'s prerequisite.'],
        ['10th', '3', 'One as a free action, two as a swift action, or three as a move action. The first can feed the second, the second the third.'],
        ['12th', '3', 'One as an immediate action, or three as a swift action.'],
        ['20th', 'Any number', 'Any number as a swift action.'],
    ], [0.1, 0.16, 0.74], small=False, title='Martial flexibility by level (from the class text)')
    c.bullets([
        'Using it again before the minute ends replaces the old feat. If a borrowed feat is a prerequisite for another, you can\'t drop it without dropping both.',
        'Daily-use feats such as [[Stunning Fist]] count against that feat\'s own daily limit (class text).',
        'Owning the first feats of a chain makes every borrow of the rest cheaper: own [[Combat Expertise]] and a trip borrow costs one use, not two.',
        '[[Barroom Brawler]] gives one more use a day; [[Extra Martial Flexibility]] gives three. Neither is a combat feat, so they need a character-level slot.',
    ])
    c.h('Packages to memorise')
    c.p('Ready answers to common problems. "Uses" is the daily cost; the action is the fastest way to get the whole package at the level shown.', 'small')
    c.table(['Problem', 'Borrow', 'Uses and action', 'Why'], [
        ['A caster you can reach', '[[Improved Grapple]] + [[Greater Grapple]] (+ [[Chokehold]] at 10th)', '2 uses · move (6th) · swift (10th); 3 swift at 12th',
         'Grapple, then pin; a pinned foe under Chokehold can\'t speak, so no verbal spells. Needs Dex 13.'],
        ['A big melee brute', '[[Combat Expertise]] + [[Improved Trip]] (+ [[Greater Trip]])', '2 uses · swift (10th); 3 swift at 12th',
         'Trips replace flurry attacks. Large size and maneuver training make them land.'],
        ['A crowd of weak foes', '[[Dazing Assault]] (BAB +11)', '1 use · free at 10th', '–5 on every attack to daze each foe you hit. Combine with reach.'],
        ['Archers or a sniper', '[[Deflect Arrows]]', '1 use · free at 10th', 'Stops one ranged weapon attack a round while you close in. Needs a free hand.'],
        ['Invisible foes or darkness', '[[Blind-Fight]]', '1 use · free at 10th', 'Reroll the miss chance.'],
        ['Blinding the boss', '[[Combat Expertise]] + [[Improved Dirty Trick]] + [[Quick Dirty Trick]]', '3 uses · swift at 12th',
         'Blind it with your first flurry attack, then keep hitting a foe that can\'t see you.'],
        ['A big hitter that keeps hitting you', '[[Crane Style]] + [[Crane Wing]]', '2 uses · move (6th) · swift (10th); Crane Wing needs Dodge',
         '+4 dodge AC against melee while fighting defensively with a hand free.'],
        ['Stunning a solo foe', '[[Stunning Fist]] (+ [[Medusa\'s Wrath]] chain)', '1 use (more for the chain)',
         'Stun, then two extra unarmed strikes on the stunned foe. Stunning Fist uses still count against its own daily limit.'],
        ['Foes who 5-ft. step away', '[[Step Up]]', '1 use · immediate at 12th', 'Follow them, so the next round is still a full flurry.'],
        ['A caster casting defensively', '[[Disruptive]] (+ [[Spellbreaker]])', '1 to 2 uses', '+4 to its concentration DC; a failed cast provokes from you.'],
    ], [0.19, 0.27, 0.17, 0.37], title='Martial flexibility packages')


def maneuvers(g, ask):
    c = g.chapter('Combat Maneuvers', 'Which maneuvers to train, and which to flex into', key='maneuvers', new_page=False)
    c.bottom('Brawler\'s flurry lets trip, disarm and sunder replace attacks, so those three cost you nothing but an attack. Pick maneuver training for '
             'the maneuvers you will use most: trip and grapple first for most brawlers. Your CMB uses Strength and full BAB, plus size.')
    c.rated('maneuver', f'''
4 | Trip | Replaces a flurry attack. [[Greater Trip]] and [[Vicious Stomp]] add two free attacks each time a foe falls (official FAQ). Large size and reach make it brutal. Useless against flyers, oozes and many-legged foes. | ref=no
4 | Grapple | Shuts down casters: a grappled foe must make concentration checks, and [[Chokehold]] stops speech. [[Greater Grapple]] makes maintaining a move action, so you can damage twice a round. Brawling armor adds +2. | ref=no
3 | Dirty trick | Blind or entangle almost anything. [[Quick Dirty Trick]] folds it into your flurry. | ref=no
2 | Disarm | Replaces a flurry attack. Good against one-weapon bosses; most monsters carry no weapon. | ref=no
2 | Reposition | Pull a foe into a flank. [[Pummeling Bully]] makes it free. | ref=no
2 | Bull rush and overrun | For the Living Avalanche and charge builds; a Large brawler pushes well. | ref=no
1 | Sunder | Replaces a flurry attack, but destroys the loot. | ref=no
1 | Steal and drag | Rarely worth an action. | ref=no
''')
    c.p(f'Ask your GM #{ask["maneuver"]}: whether the amulet of mighty fists, brawling armor and Weapon Focus add to a maneuver that replaces a flurry attack.', 'small')
