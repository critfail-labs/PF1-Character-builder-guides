"""Mythic path ability tier groups (1st, 3rd or 6th tier), shared by every mythic guide.

Builder-ref has no tier groups. data/mythic-tiers.json holds them as read from the Archives of Nethys path ability pages
(see its "source" field); every name there matches a builder-ref path ability exactly. Guides never type a tier by hand:
ability_rows() adds lvl= from this data, and coverage() checks that a chapter rates every ability of a path once.
"""
import json, os, re

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'data', 'mythic-tiers.json')
_D = None

PATHS = ('Archmage', 'Champion', 'Guardian', 'Hierophant', 'Marshal', 'Trickster', 'Universal', 'Godling')
SOURCE_NOTE = ('Tier groups (1st, 3rd and 6th) come from the Archives of Nethys path ability pages, because the reference files do not '
               'record them; every ability name there matched the reference files exactly.')


def data():
    global _D
    if _D is None:
        with open(DATA, encoding='utf-8') as fh:
            _D = json.load(fh)
    return _D


def tier(path, name):
    """Minimum tier of a path ability: 1, 3 or 6. Hidden Ascension Stone hierophant: Divine Patron 1, the rest 3."""
    if path == 'Hierophant (Hidden Ascension Stone)':
        return 1 if name == 'Divine Patron' else 3
    return data()['groups'][path][name]


def names(path):
    if path == 'Hierophant (Hidden Ascension Stone)':
        raise ValueError('use builder-ref for Hidden Ascension Stone names')
    return list(data()['groups'][path])


def ability_rows(path, text):
    """Rows text with lvl=<tier> added to every row (a row may not set lvl itself)."""
    out = []
    for raw in text.strip().splitlines():
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        parts = line.split('|')
        name = parts[1].strip()
        t = tier(path, name)
        if len(parts) < 4:
            parts.append('')
        if 'lvl=' in parts[3]:
            raise ValueError(f'{path} row sets lvl itself: {line}')
        opts = parts[3].strip()
        parts[3] = f' lvl={t}' + (f'; {opts}' if opts else '')
        out.append('|'.join(parts))
    return '\n'.join(out)


def coverage(path, entries):
    """(missing, extra) names: a full-list chapter must rate every ability of the path exactly once."""
    rated = [re.sub(r'\s*\[.*?\]$', '', e.name) for e in entries]
    want = set(names(path))
    return sorted(want - set(rated)), sorted(set(rated) - want)


def check_paths(levels, path=''):
    """Build Path tier tables: [(tier, text)] -> problems where a link names a path ability before its tier group.
    [[kind:Name]] links are checked against that kind's path (champion: -> Champion); plain [[Name]] against path and Universal."""
    probs = []
    groups = data()['groups']
    for t, text in levels:
        for m in re.finditer(r'\[\[([^\]|]+)', text):
            target = m.group(1).strip()
            kind, _, n = target.partition(':')
            if n:
                cands = [kind.capitalize()]
            else:
                n, cands = target, [path, 'Universal']
            for p in cands:
                if n in groups.get(p, {}) and groups[p][n] > t:
                    probs.append(f'{n} ({p}, tier {groups[p][n]}) placed at tier {t}')
    return probs


def check_feat_prereqs(bp):
    """One Build Path -> problems with its mythic feats: the base feat (or another prerequisite feat) must be named somewhere in the
    plan's build lines (Normal feats, or whatever grants it), a prerequisite mythic feat must come at an earlier tier, and a
    'Nth mythic tier' prerequisite must be met. Ability scores and class features in prerequisites are not checked."""
    from guidegen.extra import mythic
    feats = {r['n']: r for r in mythic.feats()}
    build_text = ' '.join(str(b) for _, b in bp.build) + ' ' + str(getattr(bp, 'pitch', ''))
    seen, probs = {}, []
    for t, text in bp.levels:
        for m in re.finditer(r'\[\[(?:mythic:)?([^\]|:]+)(?:\|[^\]]*)?\]\]', text):
            n = m.group(1).strip()
            r = feats.get(n)
            if not r or n in seen and seen[n] < t:
                continue
            seen.setdefault(n, t)
            for item in (x.strip().rstrip('.') for x in r['pre'].split(',')):
                tm = re.match(r'(\d+)(st|nd|rd|th) mythic tier', item)
                if tm:
                    if int(tm.group(1)) > t: probs.append(f'{n} at tier {t} needs {item}')
                elif item in feats:
                    if not (item in seen and seen[item] < t): probs.append(f'{n} at tier {t} needs {item} at an earlier tier')
                elif item and item == r.get('base') and item.lower() not in build_text.lower():
                    probs.append(f'{n} at tier {t} needs {item}, which the plan never takes')
    return probs
