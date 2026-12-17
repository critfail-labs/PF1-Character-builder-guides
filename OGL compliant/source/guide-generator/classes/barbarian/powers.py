"""Barbarian tome: every rage power, rated, with the list that prints it (Core, Unchained or both) and its earliest level.

The list tags and levels are read from builder-ref at build time (mark_lists, the rogue talents.mark_lists pattern), so they stay right when the
reference data changes. Ratings and summaries are in power_data.py.
"""
import re

from .power_data import GROUPS

CORE, UNCH = 'barbarian-rage-powers', 'barbarian-unchained-rage-powers'
MIN_LVL = re.compile(r'at least (\d+)(?:st|nd|rd|th) level', re.I)


def _text(ref, hit):
    t = ref.text(hit['cat'], hit['idx']) if isinstance(hit, dict) else ref.text(hit.cat, hit.idx)
    return t.get('t', '') if isinstance(t, dict) else str(t or '')


def _rec(hit):
    return hit['rec'] if isinstance(hit, dict) else hit.rec


def mark_lists(ref, entries):
    """Fill opts['lists'] (which rage power list prints the power) and lvl= from the power's own text ("must be at least Nth
    level"). Powers with no level in the data open at 2nd, the first rage power."""
    for e in entries:
        name = e.opts.get('db') or e.name
        core = ref.find('option', name, group=CORE)
        rewritten = ref.find('option', name + ' (Unchained)', group=UNCH)
        unch = rewritten or ref.find('option', name, group=UNCH)
        if core and rewritten:
            e.opts['lists'] = 'Both (Unchained rewritten)'
        elif core and unch:
            e.opts['lists'] = 'Both lists'
        elif unch:
            e.opts['lists'] = 'Unchained only'
        elif core:
            e.opts['lists'] = 'Core only'
        hit = unch or core
        if hit and 'lvl' not in e.opts:
            # The record's min field picks up any level the text mentions (renewed vigor's says 20), so read the rule sentence instead.
            m = MIN_LVL.search(_text(ref, hit))
            lv = m.group(1) if m else None
            e.opts['lvl'] = str(max(2, int(lv))) if lv else '2'


def rage_powers(g, ref, ask):
    c = g.chapter('Rage Powers', 'Every rage power, rated, with the list that prints it and its earliest level', key='rage-powers')
    c.bottom('Default picks for an Unchained barbarian: [[Powerful Stance]] at 2nd, then [[Superstition]], [[Intimidating Glare]] or the '
             'beast totem line ([[Beast Totem, Lesser]] at 2nd or 4th, [[Beast Totem]] at 6th, [[Beast Totem, Greater]] for pounce at 10th). '
             'Add [[Knockback]] or [[Knockdown Stance]] for maneuvers, [[Witch Hunter]] against casters, and [[Increased Damage Reduction]] '
             'or [[Internal Fortitude]] at 8th. A Core barbarian takes the same totem and superstition line, with [[Reckless Abandon]] and '
             '[[Elemental Rage]] in place of the stances.')
    c.p(f'You gain a rage power at 2nd level and every even level after, and use it only while raging unless the power says otherwise. Each '
        f'row says which list prints the power: "Both (Unchained rewritten)" means MathFinder Unchained reprinted it with new rules, and this tome '
        f'summarises and rates that version, with the Core change noted. "Core only" powers are rated for a Core barbarian; whether an '
        f'Unchained barbarian may take them is Ask Your GM #{ask["unchained"]}. Lvl is the earliest level from the power\'s own text; a '
        f'power that needs another power also needs that one first. A power you can take only once per rage under Core rules often works '
        f'all rage, or once a day, under Unchained.', 'small')
    c.h('Quick picks by level')
    c.p('Rage powers for four common Unchained barbarians, in the order the Build Paths take them. Each pick meets its level and power '
        'prerequisites by then. Swap freely: the ratings below are the guide.', 'small')
    c.table(['Lvl', 'Two-hander', 'Pouncing beast', 'Spell-breaker', 'Maneuvers'], [
        ['2', 'Powerful stance', 'Beast totem, lesser', 'Superstition', 'Strength stance'],
        ['4', 'Superstition', 'Superstition', 'Witch hunter', 'Knockback'],
        ['6', 'Knockback', 'Beast totem', 'Powerful stance', 'Superstition'],
        ['8', 'Bleeding blow', 'Internal fortitude', 'Disruptive', 'Internal fortitude'],
        ['10', 'Increased damage reduction', 'Beast totem, greater', 'Eater of magic', 'Increased damage reduction'],
        ['12', 'Mighty swing', 'Increased damage reduction', 'Increased damage reduction', 'Mighty swing'],
        ['14', 'Internal fortitude', 'Fearless rage', 'Internal fortitude', 'Fearless rage'],
        ['16', 'Fearless rage', 'Clear mind', 'Fearless rage', 'Witch hunter'],
        ['18', 'Witch hunter', 'Increased damage reduction', 'Clear mind', 'Increased damage reduction'],
        ['20', 'Increased damage reduction', 'Witch hunter', 'Increased damage reduction', 'Clear mind'],
    ], [0.07, 0.235, 0.235, 0.23, 0.23], small=True)
    c.h('What Unchained changed')
    c.p('MathFinder Unchained reprinted most of the popular rage powers with new rules. The main differences, from the two texts of each power:',
        'small')
    c.table(['Power', 'Unchained (this tome\'s default)', 'Core'], [
        ['**Superstition**', '+2 competence bonus on saves against spells and spell-like abilities (+1 every 4 levels), so it stacks with '
                             'morale bonuses.', '+2 morale bonus that also covers supernatural abilities. It doesn\'t stack with other morale bonuses.'],
        ['**Intimidating glare**', 'Str in place of Cha to demoralize, a move action, and the adjacent foe stays shaken for the rest of the rage.',
         'A move action to demoralize an adjacent foe, shaken for 1d4 rounds (+1 per 5 over the DC).'],
        ['**Knockback**', 'A bull rush in place of a melee attack, at your full CMB whichever attack it replaces.', 'The same, without the '
                                                                                                                'full-CMB clause.'],
        ['**Witch hunter**', 'Damage against casters, and a critical hit suppresses one of the foe\'s buffs for a round.', 'Damage only.'],
        ['**Increased damage reduction**', '+2 DR/— each time (up to three times).', '+1 DR/— each time.'],
        ['**Clear mind**', 'A failed Will save gets a second save at the end of your next turn.', 'Once per rage, reroll a failed Will save at once.'],
        ['**Flesh wound**', 'Once a day: on a success take no damage, on a failure half as nonlethal.', 'Once per rage: on a success take half, '
                                                                                                         'as nonlethal.'],
        ['**Mighty swing**', 'Confirm a critical automatically once a day.', 'Once per rage.'],
        ['**Unexpected strike**', 'Any number of times, but only when no other foe is in your reach.', 'Once per rage.'],
        ['**Guarded stance**', 'A stance: +1 dodge AC (+1 every 4 levels) for the whole rage.', 'A move action for Con-modifier rounds, +1 dodge '
                                                                                               'AC per 6 levels against melee.'],
        ['**Stances**', 'Ten stances. One active at a time, a move action to take.', 'Powerful blow, surprise accuracy, reckless abandon, '
                                                                                     'knockdown and come and get me do similar jobs, mostly once per rage.'],
    ], [0.2, 0.42, 0.38], small=True)
    for key, title, intro, rows in GROUPS:
        c.h(title)
        c.p(intro.replace('{ASK_BLOOD}', str(ask['blood'])), 'small')
        es = c.rated('power', rows, extra='lists', sort=True)
        mark_lists(ref, es)
    c.callout('tip', 'One totem only',
              'Official\'s FAQ on the totem warrior says a barbarian cannot take rage powers from more than one totem group. The blood rage powers '
              f'and elemental lord powers are not totems, so they mix freely (but see Ask Your GM #{ask["blood"]} on the blood powers\' order).')
