"""Vigilante tome: the social talents chapter and the vigilante talents chapter (all entries of data group vigilante-talents).

Ratings and notes are in talent_data.py. Counts printed are read from the data; the build stops if a talent in the data group has no row.
"""
from guidegen.ref import norm
from .talent_data import TALENTS, SOCIAL_GROUPS, VIG_GROUPS


def _check(ref):
    have = {norm(t[0]) for t in TALENTS}
    missing = [o['n'] for o in ref.options('vigilante-talents') if norm(o['n']) not in have]
    if missing:
        raise SystemExit('vigilante talents without a row: ' + ', '.join(missing))


def _rows(items, ask):
    out = []
    for name, lst, spec, grp, lvl, rating, note, read in sorted(items, key=lambda t: -t[5]):
        extra = f'; ask={ask["lists"]}' if read else ''
        tail = ' (List: this tome\'s reading.)' if read else ''
        out.append(f'{rating} | {name} | {note}{tail} | lvl={lvl}{extra}')
    return '\n'.join(out)


def social(g, ref, ask):
    _check(ref)
    soc = [t for t in TALENTS if t[1] == 'social']
    n_ui = sum(1 for t in soc if not t[7])
    c = g.chapter('Social Talents', f'All {len(soc)} social talents, rated, with the level each needs', key='social-talents')
    c.bottom('[[Quick Change]] at 7th and [[Immediate Change]] at 13th are the best social talents for an adventurer: they let you fight in '
             'your vigilante identity without the 1-minute change. [[Social Grace]] (+4 on a social skill) and [[Always Prepared]] are strong '
             'anywhere. [[Renown]] opens a chain of town-based talents; take it when the campaign has a home base. Take one or two identity '
             'protections ([[Many Guises]], [[Safe House]]) if your secret matters.')
    c.p(f'One social talent at 1st and every odd level (10 by 19th). Most work only in your social identity. The reference files hold '
        f'{len(soc)} talents this tome reads as social talents: {n_ui} from Ultimate Intrigue, where the book\'s page order settles the list, and '
        f'{len(soc) - n_ui} from other books, marked "this tome\'s reading" (Ask Your GM #{ask["lists"]}). Lvl is the earliest level you can take '
        'it. A talent can be taken once unless it says otherwise.', 'small')
    for key, title in SOCIAL_GROUPS:
        items = [t for t in soc if t[3] == key]
        c.h(title)
        c.rated('talent', _rows(items, ask))
    c.callout('tip', 'Social talents for a dungeon campaign',
              'If the party rarely sees a town, skip the renown chain. Take [[Always Prepared]] or [[Social Grace]] (Diplomacy or Sense Motive) '
              'at 1st, [[Case the Joint]] or [[Intrigue Feats]] at 3rd and 5th, [[Quick Change]] at 7th, [[Ancestral Enlightenment]] or '
              '[[Hidden Magic]] at 9th and 11th, and [[Immediate Change]] at 13th.')


def vigilante(g, ref, ask):
    vig = [t for t in TALENTS if t[1] == 'vigilante']
    n_av = sum(1 for t in vig if t[2] == 'avenger')
    n_st = sum(1 for t in vig if t[2] == 'stalker')
    n_both = sum(1 for t in vig if t[2] == 'both')
    c = g.chapter('Vigilante Talents', f'All {len(vig)} vigilante talents in the data, by specialization: {n_av} avenger, {n_st} stalker, '
                  f'{n_both} for both', key='vigilante-talents')
    c.bottom('Avenger: [[Signature Weapon]] at 2nd, [[Shield of Blades]] (free Power Attack) or [[Combat Skill]], then [[Combat Skill]] again '
             'and [[Mad Rush]] at 12th. Stalker: [[Stalker Sense]], [[Evasive]], [[Up Close and Personal]] or [[Cunning Feint]] for hidden '
             'strike every round, [[Hide in Plain Sight]] at 8th and [[Mighty Ambush]] at 10th; [[Sniper]] for an archer. Both: [[Lethal '
             'Grace]] for a Dex fighter, [[Shield of Fury]] for sword and board.')
    c.p(f'One vigilante talent at 2nd and every even level (10 by 20th). Talents marked for one specialization are closed to the other; '
        f'archetypes that replace specialization (warlock, zealot and others) take only talents open to both unless their text says otherwise '
        f'(the mounted fury may take avenger talents; the bellflower harvester counts as a stalker). Using a vigilante talent in your social '
        f'identity risks exposure (Ask Your GM #{ask["exposure"]}). Talent save DCs are 10 + 1/2 vigilante level + Cha unless the talent says '
        f'otherwise. A stalker may add only one talent marked with an asterisk in the book to a hidden strike, and only against a foe unaware of '
        f'him; the reference text drops the asterisks, so the notes say which talents modify a hidden strike. Talents from outside Ultimate '
        f'Intrigue are marked "this tome\'s reading" for the list (Ask Your GM #{ask["lists"]}). Archetype talents printed in an archetype\'s own '
        f'text (warlock, cabalist, zealot, brute, gunmaster and others) are rated with the archetype in [[ch:archetypes]].', 'small')
    for key, title in VIG_GROUPS:
        items = [t for t in vig if t[3] == key]
        if not items:
            continue
        c.h(title)
        c.rated('talent', _rows(items, ask))
    c.h('Talent picks by level')
    c.table(['Level', 'Avenger (two-hander)', 'Stalker (melee)', 'Stalker (archer)'], [
        ['2', 'signature weapon', 'stalker sense', 'stalker sense'],
        ['4', 'shield of blades', 'up close and personal', 'rogue talent'],
        ['6', 'combat skill', 'evasive', 'sniper'],
        ['8', 'combat skill', 'hide in plain sight', 'hide in plain sight'],
        ['10', 'vigilante\'s reflexes', 'mighty ambush', 'evasive'],
        ['12', 'mad rush', 'throat jab', 'mighty ambush'],
        ['14', 'combat skill', 'strike the unseen', 'strike the unseen'],
        ['16', 'unkillable', 'rogue talent', 'shadow\'s sight'],
        ['18', 'shadow\'s speed', 'leave an opening', 'shadow\'s speed'],
        ['20', 'sweeping strike', 'sure-footed', 'surprise strike'],
    ], [0.1, 0.3, 0.3, 0.3], small=True)
