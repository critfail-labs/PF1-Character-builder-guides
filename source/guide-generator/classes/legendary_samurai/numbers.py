"""Legendary Samurai tome: the worked numbers (damage a round, save DCs against typical saves).

Everything is computed at build time from the rules in the class text and the monsters in the reference files, so no figure in the
tables is typed by hand. The assumptions are the constants below and are printed under each table.
"""
import re
from statistics import median

LEVELS = (1, 5, 8, 11, 16, 20)
WEAPON = {1: 0, 5: 1, 8: 2, 11: 3, 16: 4, 20: 5}          # enhancement bonus at each level
BELT = {1: 0, 5: 2, 8: 2, 11: 4, 16: 6, 20: 6}            # enhancement to Strength
HEADBAND = {1: 0, 5: 0, 8: 2, 11: 2, 16: 4, 20: 6}        # enhancement to Charisma
STR, CHA = 18, 16                                         # at 1st level, race included
KATANA = 4.5                                              # 1d8


def _mod(score): return (score - 10) // 2


def _monsters(ref, cr):
    return [m for m in ref.records('creatures') if m.get('cr') == str(cr)]


def monster_ac(ref, cr):
    acs = [int(m.group(1)) for m in (re.match(r'(\d+)', str(x.get('ac') or '')) for x in _monsters(ref, cr)) if m]
    return round(median(acs))


def monster_saves(ref, cr):
    """Median Fortitude, Reflex and Will of the monsters of that CR."""
    rows = [x['saves'] for x in _monsters(ref, cr) if x.get('saves') and all(isinstance(v, int) for v in x['saves'])]
    return [round(median(r[i] for r in rows)) for i in range(3)]


def strength_bonus(lvl): return _mod(STR + lvl // 4 + BELT[lvl])


def save_dc(lvl): return 10 + lvl // 2 + _mod(CHA + HEADBAND[lvl])


def _swing(attack, ac, once, flat, twice=False, threat=3):
    """Average damage of one swing. once: extra dice a critical hit doesn't multiply (Vital Strike); flat: the rest."""
    hit = min(0.95, max(0.05, (21 + attack - ac) / 20))
    crit = min(threat / 20, hit)
    if twice:                                              # 1 spirit: roll the attack twice and keep the better roll
        hit, crit_threat = 1 - (1 - hit) ** 2, 1 - (1 - crit) ** 2
    else:
        crit_threat = crit
    confirm = min(0.95, max(0.05, (21 + attack - ac) / 20))
    return hit * (flat + once) + crit_threat * confirm * flat


def damage_rows(ref):
    out = []
    for lvl in LEVELS:
        bab, st, wp, ac = lvl, strength_bonus(lvl), WEAPON[lvl], monster_ac(ref, lvl)
        pa = 1 + bab // 4                                  # Power Attack: -1 per step, +3 damage per step in two hands
        flat = KATANA + int(st * 1.5) + wp + 3 * pa + lvl  # challenge adds the level
        extra = KATANA * (0 if lvl < 6 else 1 if lvl < 11 else 2 if lvl < 16 else 3)
        atk = bab + st + wp - pa
        threat = 6 if lvl >= 9 else 3                      # Improved Critical at 9th
        plain = _swing(atk, ac, extra, flat, threat=threat)
        rolled = _swing(atk, ac, extra, flat, twice=True, threat=threat)
        full = sum(_swing(atk - 5 * i, ac, 0, flat, threat=threat) for i in range((bab - 1) // 5 + 1))
        out.append([str(lvl), str(ac), f'+{atk}', f'{flat + extra:.0f}', f'{plain:.0f}', f'**{rolled:.0f}**', f'{full:.0f}'])
    return out


def save_rows(ref):
    out = []
    for lvl in LEVELS:
        dc, sv = save_dc(lvl), monster_saves(ref, lvl)
        fail = [f'+{s} ({min(95, max(5, (dc - s - 1) * 5))}%)' for s in sv]
        out.append([str(lvl), str(dc), *fail])
    return out
