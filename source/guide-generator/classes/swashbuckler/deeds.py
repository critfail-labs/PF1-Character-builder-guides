"""Swashbuckler tome: the deeds chapter (all entries of data group swashbuckler-deeds) and the dares (data group gunslinger-dares).

Every note is written from the deed's text in builder-ref (text/class-options.json). The count printed is read from the data.
"""

BASE = {1: ['Derring-Do', 'Dodging Panache', 'Opportune Parry and Riposte'],
        3: ['Kip-Up', 'Menacing Swordplay', 'Precise Strike', 'Swashbuckler Initiative'],
        7: ['Superior Feint', "Swashbuckler's Grace", 'Targeted Strike'],
        11: ['Bleeding Wound', 'Evasive', 'Subtle Blade'],
        15: ['Dizzying Defense', 'Perfect Thrust', "Swashbuckler's Edge"],
        19: ['Cheat Death', 'Deadly Stab', 'Stunning Stab']}


def deeds(g, ref, ask):
    n = len(ref.options('swashbuckler-deeds'))
    nd = len(ref.options('gunslinger-dares'))
    c = g.chapter('Deeds and Dares', f'All {n} swashbuckler deeds, the renowned deeds, and the {nd} dares', key='deeds')
    c.bottom('Every swashbuckler gets every base deed of her level; there is nothing to choose unless an archetype or a renowned deed swaps one. '
             'The deeds that win fights are precise strike (3rd), opportune parry and riposte (1st), evasive (11th), and the 15th- and '
             '19th-level finishers. Plan your panache around them: keep 1 point for the "while you have 1 panache" deeds, and spend the rest '
             'on parries and doubled precise strikes.')
    c.p(f'The reference files list {n} deeds: 19 base deeds from the Advanced Class Guide and 4 renowned deeds from Chronicle of Legends. Lvl is '
        'the level the deed comes online. A deed whose cost says it can\'t be reduced ignores [[Signature Deed]].', 'small')
    c.table(['Level', 'Base deeds gained'], [[str(lv), ', '.join(names)] for lv, names in BASE.items()], [0.12, 0.88], small=False)
    c.h('Base deeds')
    c.rated('deed', f'''
5 | Precise Strike | While you hold 1 panache: add your swashbuckler level to damage with a light or one-handed piercing melee weapon (thrown within 30 ft.). Swift action and 1 panache: double it on the next attack this turn. No off-hand weapon attack and no shield but a buckler. Precision damage: creatures immune to sneak attacks are immune, and it isn\'t multiplied on a crit. | lvl=3
5 | Opportune Parry and Riposte | When a foe attacks you in melee, spend 1 panache and an attack of opportunity to make an attack roll (–2 per size the foe is larger). Beat its roll and the attack misses; then, with 1 panache left, attack it as an immediate action. Declare it after the attack is announced, before the roll. Its cost can\'t be reduced. | lvl=1
5 | Evasive | While you hold 1 panache: evasion, uncanny dodge and improved uncanny dodge, as the rogue features (swashbuckler level as rogue level). | lvl=11
4 | Swashbuckler Initiative | While you hold 1 panache: +2 initiative, and with [[Quick Draw]] you draw a light or one-handed piercing weapon as part of the check. | lvl=3
4 | Menacing Swordplay | While you hold 1 panache: when you hit with a light or one-handed piercing weapon, demoralize that foe as a swift action. Shaken foes are easier to hit and to parry. | lvl=3
4 | Targeted Strike | Full-round action and 1 panache: one attack that also disarms (arms, no damage), confuses for 1 round (head), knocks prone (legs, not 4+ legs) or staggers for 1 round (torso or wings). Creatures immune to sneak attacks are immune. | lvl=7
4 | Dizzying Defense | 1 panache: fight defensively as a swift action with a +4 dodge bonus and only –2 on attacks, wielding a light or one-handed piercing weapon in one hand. Full attack and still get the AC. | lvl=15
4 | Perfect Thrust | While you hold 1 panache: a full-round action for one attack against touch AC that ignores all damage reduction. Add a doubled precise strike for a huge single hit. | lvl=15
4 | Stunning Stab | 2 panache on a hit: Fortitude save (DC 10 + 1/2 level + Dex) or stunned 1 round. Creatures immune to crits are immune. | lvl=19
4 | Deadly Stab | 1 panache on a confirmed critical: Fortitude save (DC 10 + 1/2 level + Dex) or die. A death attack. Doesn't regain panache. | lvl=19
4 | Cheat Death | When reduced to 0 hit points or fewer, spend all your remaining panache (at least 1) to drop to 1 hit point instead. Doesn\'t stop deaths that deal no hit point damage. | lvl=19
3 | Bleeding Wound | 1 panache on a hit (free action): bleed equal to your Dex modifier, or 2 panache for 1 point of Str, Dex or Con bleed. Creatures immune to sneak attacks are immune. | lvl=11
3 | Derring-Do | 1 panache after an Acrobatics, Climb, Escape Artist, Fly, Ride or Swim check: add 1d6, exploding on a 6 up to your Dex modifier times. | lvl=1
3 | Dodging Panache | Immediate action and 1 panache when attacked in melee: move 5 ft. and add your Cha modifier as a dodge bonus against that attack. Provokes from others; light or no armor and a light load only. Opportune parry is usually better. | lvl=1
3 | Kip-Up | While you hold 1 panache: stand from prone as a move action without provoking; 1 panache to do it as a swift action. | lvl=3
3 | Subtle Blade | While you hold 1 panache: immune to disarm, steal and sunder against your light or one-handed piercing weapon. | lvl=11
3 | Swashbuckler's Grace | While you hold 1 panache: no penalty for moving at full speed while using Acrobatics to move through threatened squares or an enemy's space. | lvl=7
2 | Superior Feint | While you hold 1 panache: a standard action to miss on purpose; the foe is denied its Dex bonus until your next turn. A standard action is a high price; it helps allies with sneak attack more than you. | lvl=7
2 | Swashbuckler's Edge | While you hold 1 panache: take 10 on the derring-do skills even when distracted or in danger. | lvl=15
''', sort=True)
    c.h('Renowned deeds (Chronicle of Legends)')
    c.p('Each renowned deed replaces the named deed and one other deed of the same level. They are optional swaps, not extra deeds, and an '
        f'archetype that already replaced the named deed can\'t take them (Ask Your GM #{ask["renowned"]} for combinations).', 'small')
    c.rated('deed', f'''
3 | Hilt Hammer | Before an attack that benefits from precise strike: deal half the precise strike damage, but not as precision damage, so it hurts oozes, elementals and undead. Alters precise strike and replaces one other 3rd-level deed (kip-up is the usual choice). | lvl=3; ask={ask["renowned"]}
3 | Dodging Dance | 1 panache: move up to half speed as a move action; an attack of opportunity against you can be beaten with Acrobatics against the attacker\'s CMD, and you get an attack of opportunity back. Replaces swashbuckler\'s grace and one other 7th-level deed. | lvl=7; ask={ask["renowned"]}
2 | Vengeful Heart | The samurai\'s resolve, at swashbuckler level; every use also costs 1 panache or a charmed life use. Replaces derring-do and one other 1st-level deed. | lvl=1; ask={ask["renowned"]}
2 | Vengeful Soul | Greater resolve at 11th and true resolve at 19th. Needs vengeful heart; replaces subtle blade, cheat death and another 11th-level deed. | lvl=11; ask={ask["renowned"]}
''')
    c.callout('tip', 'Which renowned deed to take',
              'Hilt Hammer is the one most swashbucklers want: it is your only answer to a foe immune to precision damage, and kip-up is the deed '
              'you miss least. The vengeful deeds cost a lot of deeds for the samurai\'s resolve; take them only for the story.')
    c.h('Dares')
    c.p(f'The {nd} dares are in the reference files under the gunslinger, but each one names grit or panache and the swashbucklers\' light or '
        f'one-handed piercing weapons, so they are rated here too. The reference text gives only what each dare does while it is active; how a '
        f'character gains and activates a dare is not in the reference files (Ask Your GM #{ask["dares"]}). [[Daring Exploit]] (a feat) works with '
        'them.', 'small')
    c.rated('dare', f'''
3 | Desperate Evasion | Evasion while active (roll twice on Reflex saves if you already have it). Regain 1 panache after two successful Reflex saves. Covers the gap before evasive at 11th. | ask={ask["dares"]}
3 | Frantically Nimble | +2 dodge AC while active. Regain 1 panache when attacks against you miss three times in a row. | ask={ask["dares"]}
2 | Run Like Hell | +10 ft. speed and keep your Dex bonus to AC while running; regain 1 panache the first time you are over 100 ft. from the nearest enemy. An escape tool. | ask={ask["dares"]}
1 | Out for Blood | +1 critical threat range with light or one-handed piercing melee weapons. It doesn\'t stack with other threat-range effects, and weapon training gives Improved Critical at 5th, so it does nothing after 4th. | ask={ask["dares"]}
''')
