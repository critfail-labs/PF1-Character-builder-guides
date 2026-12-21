"""Community ratings: fan-guide opinions shown in small grey text beside a tome's own rating.

A class package lists its sources on the Guide (community_sources = [(label, json path)]); each json is made by
tools/tools_community.py from a guide in the reference library. apply() fills e.opts['community'] for every entry that
has no hand-written community= option, joining the sources that rate it ("Iluzry 4/5 · Treantmonk 3 stars").
"""
import json
import re


def key(name):
    """Matching key: lower case, straight quotes, no trailing '(Su)', '(+1)' or '(Oratory, Sing)'."""
    k = name.lower().replace('’', "'").replace('‘', "'")
    k = re.sub(r'\s*\([^)]*\)\s*$', '', k)
    return re.sub(r'\s+', ' ', k).strip()


def load(sources):
    out = []
    for label, path in sources:
        with open(path, encoding='utf-8') as fh:
            raw = json.load(fh)
        table = {}
        for name, val in raw.items():
            table.setdefault(key(name), val)
        out.append((label, table))
    return out


def apply(guide):
    """Returns the number of entries that got a community rating."""
    if not guide.community_sources:
        return 0
    tables = load(guide.community_sources)
    n = 0
    for e in guide.entries():
        if e.opts.get('community') or e.kind in ('role',):
            continue
        # Also try '<name> <kind>': fan guides often write 'Air Domain' where the tome row is 'Air'.
        names = [e.name] + ([e.opts['db']] if e.opts.get('db') else []) + [f'{e.name} {e.kind}']
        bits = []
        for label, table in tables:
            for nm in names:
                v = table.get(key(nm))
                if v:
                    bits.append(f'{label} {v}')
                    break
        if bits:
            e.opts['community'] = ' · '.join(bits)
            n += 1
    return n
