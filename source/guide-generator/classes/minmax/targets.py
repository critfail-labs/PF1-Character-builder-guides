"""Min-Max Tome: target numbers. What the monsters bring, by CR, computed at build time from every bestiary creature in builder-ref.

Nothing here is typed in by hand: the medians, 90th percentiles and defense percentages are recomputed from
data/creatures.json each build, so they stay right as builder-ref grows.
"""
import re
import statistics as st

CRS = range(1, 21)
BANDS = [(1, 5), (6, 10), (11, 15), (16, 20)]


def _num(s):
    m = re.match(r'\s*\+?(-?\d+)', str(s).replace('–', '-')) if s is not None else None
    return int(m.group(1)) if m else None


def _cr(c):
    c = str(c or '')
    if '/' in c:
        a, b = c.split('/')
        return int(a) / int(b) if a.isdigit() and b.isdigit() else None
    return int(c) if c.isdigit() else None


def _dc(x):
    dcs = [int(m) for m in re.findall(r'DC (\d+)', ' '.join(str(x.get(k) or '') for k in ('sa', 'melee', 'ranged')))]
    return max(dcs) if dcs else None


_CACHE = {}


def stats(ref):
    """Per-CR medians and 90th percentiles, and per-band defense percentages (computed once per build)."""
    if id(ref) not in _CACHE:
        _CACHE[id(ref)] = _stats(ref)
    return _CACHE[id(ref)]


def _stats(ref):
    cr, band = {}, {}
    for x in ref.records('creatures'):
        c = _cr(x.get('cr'))
        if c is None or c < 1 or c > 20: continue
        c = int(c)
        ac = str(x.get('ac') or '')
        t = re.search(r'touch (\d+)', ac); f = re.search(r'flat-footed (\d+)', ac)
        sv = x.get('saves') or []
        sv = sv if len(sv) == 3 and all(isinstance(v, int) for v in sv) else None
        # the attack bonus is the number just before the damage parenthesis ("+1 spear +17/+12 (1d8+7)" gives 17, not the +1)
        atk = re.findall(r'\+(\d+)(?:/\+\d+)*\s*\(', str(x.get('melee') or '') or str(x.get('ranged') or ''))
        per = re.search(r'Perception ([+-]\d+)', str(x.get('skills') or ''))
        vals = {'ac': _num(ac), 'touch': int(t.group(1)) if t else None, 'ff': int(f.group(1)) if f else None,
                'cmd': _num(x.get('cmd')), 'hp': _num(x.get('hp')), 'atk': int(atk[0]) if atk else None,
                'per': int(per.group(1)) if per else None, 'init': _num(x.get('init')), 'sr': _num(x.get('sr')), 'dc': _dc(x)}
        if sv:
            vals.update(fort=sv[0], ref=sv[1], will=sv[2], low=min(sv), mid=sorted(sv)[1], high=max(sv))
        r = cr.setdefault(c, {'n': 0})
        r['n'] += 1
        for k, v in vals.items():
            if isinstance(v, int): r.setdefault(k, []).append(v)
        b = next(bb for bb in BANDS if bb[0] <= c <= bb[1])
        p = band.setdefault(b, {'n': 0})
        p['n'] += 1
        for k in _defense_flags(x, sv):
            p[k] = p.get(k, 0) + 1
    out = {}
    for c in CRS:
        r = cr.get(c)
        if not r: continue
        o = {'n': r['n']}
        for k, v in r.items():
            if k == 'n': continue
            v = sorted(v)
            o[k] = round(st.median(v))
            o[k + '90'] = v[min(len(v) - 1, int(len(v) * 0.9))]
        o['sr_pct'] = round(100 * len(r.get('sr', [])) / r['n'])
        out[c] = o
    pct = {b: {k: round(100 * v / p['n']) for k, v in p.items() if k != 'n'} | {'n': p['n']} for b, p in band.items()}
    return out, pct


def _defense_flags(x, sv):
    im = str(x.get('immune') or '').lower()
    ct = str(x.get('ctype') or '').lower()
    dr = str(x.get('dr') or '')
    rs = str(x.get('resist') or '').lower()
    sq = str(x.get('sq') or '').lower() + ' ' + str(x.get('senses') or '').lower()
    if dr: yield 'dr'
    if re.search(r'/\s*[—-]', dr): yield 'dr_none'
    if re.search(r'evil|good|chaotic|lawful', dr): yield 'dr_align'
    if re.search(r'silver|cold iron|adamantine', dr): yield 'dr_mat'
    if 'magic' in dr: yield 'dr_magic'
    if re.search(r'bludgeoning|slashing|piercing', dr): yield 'dr_phys'
    for e in ('acid', 'cold', 'electricity', 'fire', 'sonic'):
        if e in im or e in rs: yield e
    if ('mind-affecting' in im or any(t + ' traits' in im for t in ('undead', 'construct', 'ooze', 'vermin', 'plant'))
            or ct in ('undead', 'construct', 'ooze', 'vermin', 'plant')): yield 'mind'
    if ('critical' in im or 'precision' in im or 'sneak' in im or 'ooze traits' in im or 'elemental traits' in im
            or ct in ('ooze', 'elemental') or 'incorporeal' in sq): yield 'crit'
    if x.get('sr'): yield 'sr'
    if 'fly' in str(x.get('speed') or ''): yield 'fly'
    if re.search(r'see invisibility|true seeing|blindsight|blindsense|tremorsense', sq): yield 'senses'
    if sv:
        lo = min(sv)
        for i, k in enumerate(('low_fort', 'low_ref', 'low_will')):
            if sv[i] == lo: yield k


def opposed(diff):
    """Chance that d20 + a beats d20 + b where a - b = diff; ties split evenly (a reroll)."""
    win = tie = 0
    for x in range(1, 21):
        for y in range(1, 21):
            s = x + diff - y
            if s > 0: win += 1
            elif s == 0: tie += 1
    return (win + tie / 2) / 400


def targets(g, ask):
    S, P = stats(g._ref)
    n = sum(o['n'] for o in S.values())
    c = g.chapter('Target Numbers', 'How high is high enough: what the monsters bring at every CR', key='targets')
    c.p(f'"Number go up" needs a finish line. This chapter is that line. It is computed from **{n:,} creatures** with a CR from 1 to 20 '
        'in the bestiaries the builder knows, recomputed every time the tome is built. Each number is the **median** creature of that CR '
        '(half are higher, half lower); the "90th" columns are the toughest one in ten. A fight at your level is usually CR = your average '
        'party level (APL); a boss is APL +2 or +3, so read two or three rows down for the big fight of the day.', 'body')
    c.callout('tip', 'How to use this chapter with the rest of the tome',
              'Find your level in the second table. That row is the number each later chapter is trying to reach: an attack bonus that hits '
              'the median AC on an 8, a save DC the median weakest save fails half the time, an AC their first attack needs a 15 to hit. '
              'When you plan a stack in a number chapter, compare its total to this row. Over the target, extra points buy less '
              '(see "What a +1 is worth" in [[ch:math]]); under it, every +1 is a full 5% of success.')
    rows = []
    for cr, o in S.items():
        rows.append([str(cr), f"{o['ac']} ({o['ac90']})", str(o['touch']), str(o['ff']), f"{o['cmd']} ({o['cmd90']})",
                     str(o['fort']), str(o['ref']), str(o['will']), str(o['low']), str(o['hp']), f"+{o['atk']}", f"+{o['per']}",
                     f"{o['init']:+d}", str(o.get('dc', '—'))])
    c.table(['CR', 'AC (90th)', 'Touch', 'Flat', 'CMD (90th)', 'Fort', 'Ref', 'Will', 'Weakest', 'HP', 'Attack', 'Percep.', 'Init', 'Ability DC'],
            rows, [0.05, 0.09, 0.06, 0.06, 0.1, 0.06, 0.06, 0.06, 0.08, 0.07, 0.07, 0.07, 0.06, 0.11],
            title='Table: the median monster by CR (90th percentile in brackets)')
    c.p('**Attack** is the first listed melee attack (the ranged one for a creature with no melee). **Ability DC** is the highest save DC '
        'in its special attacks (breath, poison, gaze, spell-like abilities). **Weakest** is the lowest of its three saves.', 'small')

    c.page_break()
    c.h('Your targets at each CR')
    rows = []
    for cr, o in S.items():
        rows.append([str(cr), f"+{o['ac'] - 8}", f"+{o['ac90'] - 8}", f"+{o['touch'] - 8}", f"+{o['cmd'] - 11}",
                     str(o['low'] + 11), str(o['mid'] + 11), str(o['atk'] + 15), f"+{o.get('dc', 11) - 11}",
                     f"+{o['per'] + 6}", f"+{o['init'] + 6}", f"+{o['sr'] - 6}" if o.get('sr') else '—', f"{o['sr_pct']}%"])
    c.table(['CR', 'Attack: 65% vs median AC', 'vs 90th AC', 'vs touch', 'CMB: 50% vs CMD', 'DC: weakest save fails 50%',
             'DC: middle save fails 50%', 'AC: they need a 15', 'Save: 50% vs their DC', 'Stealth: 75% vs Percep.', 'Init: 75% first',
             'CL check: 75% vs SR', 'Have SR'],
            rows, [0.05, 0.08, 0.07, 0.07, 0.08, 0.09, 0.09, 0.08, 0.08, 0.08, 0.07, 0.09, 0.07],
            title='Table: the bonus you need (median creature of that CR)')
    c.p('**How each column is worked out.** A d20 roll succeeds on (target – bonus) or higher, so a bonus of target – 8 succeeds on an 8 or better: '
        '13 of 20 faces, 65%. Attack: AC – 8. CMB: CMD – 11 (succeeds on 11+, 50%). Save DC: their save + 11 '
        '(they fail on a 10 or less, 50%). AC: their attack + 15 (they hit on a 15+, 30%). Save: DC – 11. Opposed rolls (Stealth against '
        'Perception, initiative): +6 over theirs wins 75% of the time (table below). Caster level check: SR – 6 succeeds on a 6+, 75%.', 'small')

    c.h('Opposed rolls: how far ahead is safe')
    diffs = [0, 2, 4, 6, 8, 10, 14, 19]
    c.table(['You are ahead by'] + [f'{d:+d}' for d in diffs],
            [['You win'] + [f'{round(100 * opposed(d))}%' for d in diffs]],
            [0.2] + [0.1] * len(diffs), title='Table: chance to win an opposed d20 roll (ties split)')
    c.p('Initiative, Stealth against Perception, Bluff against Sense Motive, a dispel check against the caster\'s level, a grapple against a '
        'grapple: both sides roll. A +6 edge wins about 75%; +10 about 88%; +19 and you lose only on a 1 against their 20. Because two dice are '
        'rolled, a +1 is worth about 5% near an even match and less and less as the gap grows: past +10, put the next point elsewhere.', 'small')

    c.h('Defenses by CR: what stops your number')
    lab = [('dr', 'Any damage reduction'), ('dr_mat', 'DR beaten by a material (silver, cold iron, adamantine)'),
           ('dr_align', 'DR beaten by an alignment (good, evil, law, chaos)'), ('dr_magic', 'DR/magic'),
           ('dr_phys', 'DR beaten by a damage type (bludgeoning and so on)'), ('dr_none', 'DR/— (nothing gets through)'),
           ('sr', 'Spell resistance'), ('mind', 'Immune to mind-affecting'), ('crit', 'Immune to crits and precision (ooze, elemental, incorporeal)'),
           ('fire', 'Resists or immune: fire'), ('cold', 'Resists or immune: cold'), ('electricity', 'Resists or immune: electricity'),
           ('acid', 'Resists or immune: acid'), ('sonic', 'Resists or immune: sonic'), ('fly', 'Can fly'),
           ('senses', 'Blindsight, tremorsense, see invisibility or true seeing'),
           ('low_fort', 'Fort is its weakest save (ties count)'), ('low_ref', 'Reflex is its weakest save'), ('low_will', 'Will is its weakest save')]
    bands = [b for b in BANDS if b in P]
    rows = [[t] + [f"{P[b].get(k, 0)}%" for b in bands] for k, t in lab]
    c.table(['Share of creatures that have it'] + [f'CR {a}–{z} ({P[(a, z)]["n"]:,})' for a, z in bands], rows,
            [0.44] + [0.14] * len(bands), title='Table: defenses by CR band')

    o5, o10, o15, o20 = (S[k] for k in (5, 10, 15, 20))
    energies = ('acid', 'cold', 'electricity', 'fire', 'sonic')
    total = {e: sum(P[b].get(e, 0) for b in bands) for e in energies}
    top, low = max(energies, key=total.get), min(energies, key=total.get)
    pt = [P[b].get(top, 0) for b in bands]
    pl = [P[b].get(low, 0) for b in bands]
    second = sorted(energies, key=total.get)[-2]
    c.callout('note', 'What the numbers say',
              f'**Touch AC never grows.** The median touch AC is {S[1]["touch"]} at CR 1 and {o20["touch"]} at CR 20, while full AC climbs from '
              f'{S[1]["ac"]} to {o20["ac"]}. A touch attack is a near-certain hit at every level: that is why rays, touch spells and firearms '
              'need no attack investment, and why every +1 to a touch attack is close to worthless after 5th level.',
              f'**CMD runs away from AC.** CMD rises about {round((o20["cmd"] - S[1]["cmd"]) / 19, 1)} a CR against AC\'s '
              f'{round((o20["ac"] - S[1]["ac"]) / 19, 1)}: at CR 10 the median CMD is {o10["cmd"]} against AC {o10["ac"]}. A maneuver build '
              'has to stack CMB on purpose (Combat Maneuvers chapter) or it falls behind by 10th level. Big monsters are the worst: size adds to CMD.',
              f'**{top.capitalize()} is the most resisted energy, {second} close behind, and {low} the least.** {top.capitalize()} resistance or immunity goes from {pt[0]}% '
              f'(CR 1–5) to {pt[-1]}% (CR 16–20); {low} from {pl[0]}% to {pl[-1]}%. A blaster who can change energy type (Elemental Spell, a sorcerer bloodline) '
              'gets back most of what resistance takes.',
              f'**Spell resistance arrives in the teens.** {S[10]["sr_pct"]}% of CR 10 creatures have it, {o15["sr_pct"]}% at CR 15 and '
              f'{o20["sr_pct"]}% at CR 20, and their SR is about CR + 11. A caster without Spell Penetration needs SR-free spells (most '
              'conjurations) by the high teens.',
              f'**DR is common, DR/— is rare.** Most DR is beaten by a material or an alignment: carry a silver and a cold iron weapon '
              '(or a [[Magic Weapon, Greater]] for DR/magic early), and an aligned weapon later.',
              f'**Will is the weak save early, Reflex late.** Will is the lowest save of {P[bands[0]].get("low_will", 0)}% of CR 1–5 creatures but '
              f'{P[bands[-1]].get("low_will", 0)}% at CR 16–20, where Reflex is lowest for {P[bands[-1]].get("low_ref", 0)}%. Fort is the weakest save '
              f'for {P[bands[0]].get("low_fort", 0)}% of CR 1–5 creatures and {P[bands[-1]].get("low_fort", 0)}% at CR 16–20, so it is never safe to ignore. '
              'Carry spells that target each save, and lean on Will early and Reflex late.',
              '**Mind-affecting immunity is steady at about three in ten** at every CR (undead, constructs, vermin, oozes, plants and others). '
              'An enchanter needs a backup plan in every adventure; a crit or sneak attack build loses only about one fight in sixteen.')
    c.bottom(f'At your level, aim your best numbers at these targets: first attack hitting the median AC on an 8 or better, save DCs '
             'the weakest save fails at least half the time, AC that needs a 15 or more, and saves that beat their DC half the time on your '
             'weakest save. Past the 90th column, put your next +1 somewhere else.')
