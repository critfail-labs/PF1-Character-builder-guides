"""Magic Item Guide: lookups and price arithmetic shared by every chapter.

Every gold figure printed by a table in this guide is computed here from the Core Rulebook formulas and from
the base item costs in builder-ref (equipment.json), so a change to a formula changes every table at once.
"""
import re
from guidegen.ref import norm

# ---------------------------------------------------------------- formulas (Core Rulebook pg. 461, 468, 549)
WEAPON_K = 2000          # weapon enhancement: bonus squared x 2,000 gp (Table 15-29)
ARMOR_K = 1000           # armor or shield enhancement: bonus squared x 1,000 gp
MW_WEAPON = 300          # masterwork weapon (Core Rulebook pg. 149); double weapons pay it twice
MW_AMMO = 6              # masterwork ammunition, per piece
MW_ARMOR = 150           # masterwork armor or shield (Core Rulebook pg. 153)

WBL = [(2, 1000), (3, 3000), (4, 6000), (5, 10500), (6, 16000), (7, 23500), (8, 33000), (9, 46000), (10, 62000), (11, 82000),
       (12, 108000), (13, 140000), (14, 185000), (15, 240000), (16, 315000), (17, 410000), (18, 530000), (19, 685000), (20, 880000)]
WBL_AT = dict(WBL)


def gp(x):
    """12345 -> '12,345 gp'; 2302.5 -> '2,302.5 gp'."""
    if abs(x - round(x)) < 1e-9:
        return f'{int(round(x)):,} gp'
    return f'{x:,.1f} gp'


def n(x):
    """A number with thousands separators and no unit."""
    return gp(x)[:-3]


def weapon_bonus_price(total):
    return WEAPON_K * total * total


def armor_bonus_price(total):
    return ARMOR_K * total * total


# ---------------------------------------------------------------- builder-ref lookups
def base_cost(ref, name):
    """Cost in gp of a mundane weapon, armor or shield from builder-ref equipment.json (exact name)."""
    for r in ref.records('equipment'):
        if r['n'].lower() == name.lower():
            return r.get('gp') or 0.0
    raise KeyError(f'equipment "{name}" is not in builder-ref')


def _find_grp(ref, name, prefixes, cat='magic-items'):
    q = norm(name)
    for r in ref.by_name(cat).get(q, []):
        if r['grp'].startswith(prefixes) and 'third-party' not in (r.get('tags') or []):
            return ref._hit(cat, r)
    return None


def find_weapon_ability(ref, name):
    return _find_grp(ref, name, ('weapons-',))


def find_armor_ability(ref, name):
    return _find_grp(ref, name, ('armor-and-shields',))


def find_material(ref, name):
    return _find_grp(ref, name, ('special-materials',), cat='equipment')


def find_item(ref, name):
    """Any official magic item (rings, rods, staves, wondrous items, specific arms and armor)."""
    return _find_grp(ref, name, ('',))


LOOKUP = {
    'wability': find_weapon_ability,      # weapon special ability
    'aability': find_armor_ability,       # armor or shield special ability
    'material': find_material,            # special material
    'item': find_item,                    # any magic item
    'arms': find_item,                    # specific weapon, armor or shield
    'consumable': ('spell', None),        # potion, scroll or wand: rated by its spell
    # catalogue links (Part II): unrated names, looked up in the right part of builder-ref
    'cat-item': find_item,
    'cat-arms-w': find_weapon_ability,    # the weapons groups hold specific weapons too
    'cat-arms-a': find_armor_ability,
    'cat-eq': lambda ref, name: _find_grp(ref, name, ('',), cat='equipment'),
}

ABILITY_PRICE = re.compile(r'^\+(\d+) bonus$|^\+([\d,]+) ?gp$')


def abilities(ref, prefix):
    """Every official special ability record in the weapon ('weapons-') or armor ('armor-and-shields') groups:
    [(name, price text, bonus or None, gp or None, record)]. Third-party entries are left out; 3.5e-only ones are kept and marked."""
    out = []
    for r in ref.records('magic-items'):
        if not r['grp'].startswith(prefix) or 'third-party' in (r.get('tags') or []):
            continue
        p = str(r.get('price') or '')
        m = ABILITY_PRICE.match(p.strip())
        if m:
            out.append((r['n'], p, int(m.group(1)) if m.group(1) else None, int(m.group(2).replace(',', '')) if m.group(2) else None, r))
        elif 'bonus)' in p:                                      # fortification, spell resistance: several grades
            first = int(re.search(r'\+(\d+) bonus', p).group(1))
            out.append((r['n'], p, first, None, r))
    return out


def price_label(ref, kind, name, db=None):
    """Short price text for a rated row: '+1 bonus', '+3,750 gp', '4,000 gp (+2)...'."""
    h = LOOKUP[kind](ref, db or name) if callable(LOOKUP.get(kind)) else None
    if not h:
        return ''
    p = str(h['rec'].get('price') or '').strip()
    p = re.sub(r'\(\s+', '(', p)
    p = p.replace(' bonus', '').replace('light (', 'light (').strip()
    if len(p) > 60:
        p = p[:57].rsplit(',', 1)[0] + ', …'
    return p
