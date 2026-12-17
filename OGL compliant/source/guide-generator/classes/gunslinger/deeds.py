"""Gunslinger tome: grit, all 21 gunslinger deeds and the 4 dares.

Deed and dare texts are from builder-ref (text/class-options.json, groups gunslinger-deeds and gunslinger-dares). The grit text is from the
Gunslinger class record (text/classes.json); the grit-and-panache rule is from the Swashbuckler class record. Which archetypes replace each
deed comes from arch_data.REPLACES, read by hand from each archetype's text.
"""
from .arch_data import replaced_by

# (rating, name, level, cost note, note, extra opts)
DEEDS = [
    # 1st level
    (4, 'Deadeye', 1, '1 grit per extra increment',
     'Resolve a shot beyond your first range increment against touch AC. You still take the -2 per increment. With a musket (40 ft.), '
     'touch AC out to 80 or 120 ft. for 1 or 2 grit; advanced guns already hit touch AC in their first five increments. The [[Deadshot Vest]] cuts the cost by 1 (minimum 1).', ''),
    (3, "Gunslinger's Dodge", 1, '1 grit',
     'When a ranged attack is made against you, an immediate-action 5-ft. move for +2 AC against it, or drop prone for +4. The move provokes. '
     'Light or medium armor and a light load only. [[Musketeer\'s Dodge]] makes it +4 and stops the attack of opportunity.', ''),
    (4, 'Quick Clear', 1, '0 (standard action) or 1 grit (move action)',
     'Remove the broken condition a misfire gave a gun you are wielding. Without it, one misfire takes your gun out of the fight until you rest '
     '(Gunsmithing). With 1 grit in the pool it is free in grit, just slow.', ''),
    (2, 'Thundering Shot', 1, '1 grit',
     'Chronicle of Legends. A standard-action shot that also deafens everything in a 15-ft. cone for 1 minute (Fortitude DC 10 + 1/2 level + '
     'Wis). Replaces gunslinger\'s dodge AND one other 1st-level deed, so it costs deadeye or quick clear too. Deafness is a weak payoff.', ''),
    # 3rd level
    (4, 'Gunslinger Initiative', 3, 'needs 1 grit, costs none',
     '+2 initiative, and with [[Quick Draw]] you draw one visible firearm as part of the initiative check. Acting first matters for a class that '
     'kills in one full attack.', ''),
    (2, 'Pistol-Whip', 3, '1 grit',
     'A standard-action melee attack with the gun\'s butt (1d6 one-handed, 1d10 two-handed, x2) that adds the gun\'s enhancement bonus and can '
     'knock the target prone as a free action. Gate to the Stock-Striker feats; otherwise a poor use of a standard action.', ''),
    (2, 'Utility Shot', 3, 'needs 1 grit, costs none',
     'Blast a lock, scoot a Tiny object 15 ft., or end a bleed by pressing the hot barrel to the wound. Rarely matters, and many archetypes trade '
     'it away for something better.', ''),
    # 7th level
    (3, 'Dead Shot', 7, '1 grit',
     'A full-round action: roll one attack per BAB attack (two at 7th, three at 11th, four at 16th) and add a weapon die for each hit after the '
     'first. The official FAQ: Rapid Shot and haste add no rolls. It misfires only if every roll misfires and beats hardness and DR better than a '
     'full attack. A fallback, not your main attack.', ''),
    (3, 'Startling Shot', 7, 'needs 1 grit, costs none',
     'A standard action: miss on purpose and leave the target flat-footed until its next turn. Sets up a rogue\'s sneak attack or an ally\'s '
     'big hit. Free in grit.', ''),
    (5, 'Targeting', 7, '1 grit',
     'A full-round single shot at a body part: arms (drop an item, even a two-handed weapon), head (confused 1 round), legs (prone), torso '
     '(threat on 19-20) or wings (Fly DC 20 or fall). No save, and disarming a caster\'s focus or a fighter\'s sword can end a fight. Creatures '
     'immune to sneak attacks are immune.', ''),
    (2, 'Gruesome Parry', 7, '1 grit',
     'Chronicle of Legends. Ready a shot against a foe who declares a melee attack on you: no attack of opportunity, +4 dodge AC if it hits, and '
     'a slashing or piercing melee attack that counts as a critical threat. Replaces dead shot AND one other 7th-level deed. For a sword and '
     'pistol gunslinger only.', ''),
    # 11th level
    (3, 'Bleeding Wound', 11, '1 or 2 grit',
     'On a hit, add bleed equal to your Dex modifier (1 grit), or 1 Str, Dex or Con bleed (2 grit). Creatures immune to sneak attacks are '
     'immune. Good against big brutes; spend grit on targeting first.', ''),
    (3, 'Expert Loading', 11, '1 grit',
     'When a broken gun misfires, spend 1 grit to stop it exploding (it stays broken). Insurance for a gunslinger who keeps firing a broken gun.', ''),
    (4, 'Lightning Reload', 11, 'needs 1 grit, costs none',
     'Reload one barrel as a swift action once a round; with [[Rapid Reload]] or an alchemical cartridge, a free action. Reloading with it does '
     'not provoke. For a pistol user this is the end of reload attacks of opportunity; for a musket user it is one shot more a round.', ''),
    # 15th level
    (4, 'Evasive', 15, 'needs 1 grit, costs none',
     'Evasion, uncanny dodge and improved uncanny dodge (gunslinger level as rogue level) while you have 1 grit. A big defensive jump for free.', ''),
    (3, 'Menacing Shot', 15, '1 grit',
     'Fire into the air: every living creature within a 30-ft. burst saves against [[Fear]] (DC 10 + 1/2 level + Wis). It does not spare '
     'allies, so place yourself well.', ''),
    (3, "Slinger's Luck", 15, '1 grit (skill) or 2 grit (save)',
     'Reroll a save or a skill check and take the second roll. The cost can never be reduced (true grit and Signature Deed don\'t work).', ''),
    (2, 'Lethal Patience', 15, '1 grit',
     'Chronicle of Legends. A full round to line up, then next turn a standard-action shot that is a critical threat if it hits. Two turns for '
     'one critical; replaces slinger\'s luck AND one other 15th-level deed.', ''),
    # 19th level
    (4, 'Cheat Death', 19, 'all your grit (minimum 1)',
     'When you drop to 0 or fewer hit points, spend all your grit to stay at 1 instead. Keep a point for it at 19th and 20th.', ''),
    (3, "Death's Shot", 19, '1 grit',
     'On a critical hit, the target must save (Fortitude DC 10 + 1/2 level + Dex) or die. A death attack. You regain no grit from that '
     'critical or kill.', ''),
    (3, 'Stunning Shot', 19, '2 grit',
     'On a hit, Fortitude (DC 10 + 1/2 level + Wis) or stunned for 1 round. Creatures immune to critical hits are immune.', ''),
]

DARES = '''
3 | Frantically Nimble | +2 dodge AC while active. Regain 1 grit or panache when enemies miss you three times in a row. Simple and always useful. | ask={a}
3 | Desperate Evasion | Evasion while active (or roll Reflex twice if you already have it). Regain 1 grit or panache after two successful Reflex saves. Before evasive at 15th, this is your only evasion. | ask={a}
3 | Out for Blood | +1 critical threat range with firearms (19-20/x4 for most guns); doesn't stack with other threat-range increases. More criticals means more grit back. | ask={a}
2 | Run Like Hell | +10 ft. speed and keep your Dex bonus to AC while running. Regain 1 grit or panache the first time you are over 100 ft. from the nearest enemy. A sniper\'s escape. | ask={a}
'''


def grit_and_deeds(g, ask):
    c = g.chapter('Grit, Deeds and Dares', 'Your grit pool, all 21 gunslinger deeds, and the 4 dares', key='grit-and-deeds')
    c.bottom('Grit is small (Wisdom modifier, so 2 or 3 points), so think of deeds in two groups: the free ones that only need 1 grit in the '
             'pool (gunslinger initiative, utility shot, startling shot, lightning reload, evasive, quick clear as a standard action), and the paid '
             'ones. Spend on [[Targeting]] and [[Deadeye]], and keep 1 point back for the free deeds. [[Extra Grit]] is the grit feat most '
             'gunslingers take first.')
    c.h('How grit works')
    c.table(['', 'Rule (class text)'], [
        ['**Pool**', 'At the start of each day, grit equal to your Wisdom modifier (minimum 1); usually also your maximum. The Mysterious Stranger '
                     'and Buccaneer use Charisma, the Firebrand Charisma, the Siege Gunner Intelligence, the Bushwhacker Wisdom - 1.'],
        ['**Regain: critical hit**', '1 grit when you confirm a critical hit with a firearm in the heat of combat. Not against a helpless or unaware '
                                     'creature, or one with fewer Hit Dice than half your character level.'],
        ['**Regain: killing blow**', '1 grit when a firearm attack takes a creature to 0 or fewer hit points in the heat of combat, with the same '
                                     'exceptions (and destroying an unattended object doesn\'t count).'],
        ['**Regain: daring act**', f'Optional rule: the GM may give 1 grit for a risky, dramatic act with a low chance of success. Ask Your GM '
                                   f'#{ask["daring"]}.'],
        ['**Deeds**', 'You can perform deeds of your gunslinger level or lower. A deed can be repeated as often as you can pay for it. Some cost '
                      'grit; others work as long as you have at least 1 grit point.'],
        ['**Grit and panache**', 'From the swashbuckler text: grit and panache are one pool for a character with both; a panache user meets grit '
                                 'feat prerequisites and can spend panache in place of grit, and swashbuckler levels count toward Signature '
                                 'Deed\'s gunslinger level.'],
        ['**More grit**', '[[Extra Grit]] (+2, repeatable), human, half-elf, hobgoblin or fetchling favored class bonus (+1/4 a level), the '
                          '[[Gunman\'s Duster]] (+1 a day), a [[Lucky]] gun (its own grit for misfire rerolls), the [[Ring of Grit Mastery]] '
                          '(stores 2), and [[Fabulist]] (grit back from tall tales).'],
    ], [0.2, 0.8], small=False)
    c.h('The deeds')
    c.p('Rated for a typical single-classed gunslinger. "Replaced by" lists the archetypes whose text takes that deed away. Three Chronicle of '
        'Legends deeds (thundering shot, gruesome parry, lethal patience) are optional swaps that each cost two deeds.', 'small')
    rows = []
    for rating, name, lvl, cost, note, extra in DEEDS:
        arch = replaced_by(name.lower())
        tail = f' Replaced by: {", ".join(arch)}.' if arch else ''
        opts = f'lvl={lvl}; cost={cost}'
        if name == 'Dead Shot':
            opts += ''
        if extra:
            opts += '; ' + extra
        rows.append(f'{rating} | {name} | {note}{tail} | {opts}')
    c.rated('deed', '\n'.join(rows), title='Gunslinger deeds, by level', extra='cost')
    c.callout('tip', 'Which deeds to spend grit on',
              '7th to 10th: [[Targeting]] (legs or arms) on anything dangerous, [[Deadeye]] when you can\'t close in. 11th: [[Lightning Reload]] '
              'costs nothing and stops reload attacks of opportunity. 15th: [[Evasive]] is free too. 19th: keep one point for [[Cheat Death]]. '
              'At 20th, true grit makes two deeds 1 grit cheaper: targeting and deadeye for most, dead shot for a musket.')
    c.h('Dares')
    c.p(f'Four dares in Advanced Class Guide work for a gunslinger (grit) or a swashbuckler (panache): the same four are in the swashbuckler tome. '
        f'Their texts say what they do while active and how they refill grit, but not how you gain or activate one (Ask Your GM #{ask["dares"]}).',
        'small')
    c.rated('dare', DARES.format(a=ask['dares']), title='Dares')
