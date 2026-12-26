"""Read-only access to builder-ref (the compact MF1 reference data the builder uses).

Every rated entry in a guide is resolved here: exact reference name, Archives of Nethys link,
book and page, and the file:lines citation in the Markdown masters. Anything that does not
resolve is reported by the build and never silently kept.
"""
import json, os, re
from urllib.parse import quote

# Guide entry kind -> (category, class-option group or None)
KIND_CAT = {
    'feat': ('feats', None), 'spell': ('spells', None), 'trait': ('traits', None),
    'archetype': ('archetypes', None), 'item': ('magic-items', None), 'gear': ('equipment', None),
}


_MD_LINK = re.compile(r'^\[(.*)\]\([^)]*\)?.*$')


def book_title(b):
    """Plain title for a builder-ref book name, without Markdown link or bold marks."""
    if not isinstance(b, str): return b
    m = _MD_LINK.match(b.strip())
    if m: b = m.group(1)
    return b.replace('**', '').strip()


def norm(s):
    s = s.lower().replace('’', "'")
    s = re.sub(r'\s*\((combat|teamwork|style|critical|metamagic|ex|su|sp|grit|panache|item creation)\)', '', s)
    s = re.sub(r'\s*\((?:ex|su|sp)(?:,\s*(?:ex|su|sp))+\)', '', s)
    m = re.match(r'(.+?),\s*(greater|lesser|mass|communal|improved|major|minor)$', s)
    if m: s = f"{m.group(2)} {m.group(1)}"
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


class Hit(dict):
    """name, url, books, cite, tags, cat, idx, rec"""


class Ref:
    def __init__(self, root):
        self.root = root
        self._c = {}
        self.core = self._load('core.json')
        self.L = self.core['legend']
        # A few builder-ref book names are Markdown links ("[**Healer's Handbook**](http://...)"): keep the title only.
        self.L['books'] = [book_title(b) for b in self.L['books']]
        self._index = {}

    def _load(self, p):
        if p not in self._c:
            with open(os.path.join(self.root, p), encoding='utf-8') as fh:
                self._c[p] = json.load(fh)
        return self._c[p]

    def records(self, cat):
        key = 'rec:' + cat
        if key not in self._c:
            d = self._load(f'data/{cat}.json')
            out = []
            if d and isinstance(d[0], list):
                for g, st, recs in d:
                    for r in recs:
                        r = dict(r); r['grp'] = g; out.append(r)
            else:
                out = [dict(r) for r in d]
            for i, r in enumerate(out): r['_i'] = i
            self._c[key] = out
        return self._c[key]

    def by_name(self, cat):
        if cat not in self._index:
            ix = {}
            for r in self.records(cat):
                ix.setdefault(norm(r['n']), []).append(r)
            self._index[cat] = ix
        return self._index[cat]

    def url(self, r):
        u = r.get('u')
        if u is None: return ''
        P = self.L['url_prefix']
        if isinstance(u, int): return P[u] + quote(r['n'])
        if isinstance(u, list): return P[u[0]] + u[1]
        return u

    def books(self, r):
        b = r.get('src')
        if b is None: return []
        B = self.L['books']
        return [B[x] for x in (b if isinstance(b, list) else [b])]

    def cite(self, cat, i):
        try:
            c = self._load(f'cite/{cat}.json')[i]
            return c[0] if c else ''
        except (IndexError, KeyError, FileNotFoundError):
            return ''

    def text(self, cat, i):
        try:
            return self._load(f'text/{cat}.json')[i]
        except (IndexError, FileNotFoundError):
            return {}

    def extend(self, cat, rows):
        """Add records that builder-ref doesn't hold (see thirdparty.py). rows: [(record, rules text)]."""
        recs = self.core['classes'] if cat == 'classes' else self.records(cat)
        texts = self._load(f'text/{cat}.json')
        texts += [{} for _ in range(len(recs) - len(texts))]     # record number and text number stay the same
        for rec, text in rows:
            if cat != 'classes': rec = {**rec, '_i': len(recs)}
            recs.append(rec); texts.append({'t': text})
        self._index.pop(cat, None)

    def _hit(self, cat, r):
        return Hit(name=r['n'], url=self.url(r), books=self.books(r), cite=self.cite(cat, r['_i']),
                   tags=r.get('tags', []), cat=cat, idx=r['_i'], rec=r)

    # ---- public lookups -------------------------------------------------
    def find(self, kind, name, cls=None, group=None):
        """Resolve a guide entry. kind: feat spell trait archetype item gear option race class."""
        q = norm(name)
        if kind == 'race':
            for r in self.core['races']:
                if norm(r.get('n') or '') == q or norm(r.get('file') or '') == q:
                    # A few race records carry only 'file' (no display name): fall back to the name that was asked for.
                    return Hit(name=r.get('n') or name, url=self.url(r), books=self.books(r), cite='', tags=r.get('tags', []),
                               cat='races', idx=None, rec=r)
            return None
        if kind == 'class':
            for r in self.core['classes']:
                if norm(r['n']) == q:
                    return Hit(name=r['n'], url=self.url(r), books=self.books(r), cite='', tags=[], cat='classes',
                               idx=None, rec=r)
            return None
        if kind == 'option':
            hits = [r for r in self.by_name('class-options').get(q, []) if group is None or r['grp'] == group]
            return self._hit('class-options', hits[0]) if hits else None
        if kind == 'item':
            for cat in ('magic-items', 'equipment'):
                hits = self.by_name(cat).get(q)
                if hits: return self._hit(cat, hits[0])
            return None
        cat = KIND_CAT[kind][0]
        hits = self.by_name(cat).get(q, [])
        if kind == 'archetype' and cls:
            hits = [r for r in hits if r.get('cls') == cls]
        return self._hit(cat, hits[0]) if hits else None

    def spell_class_index(self, cls):
        return str(self.L['spell_class'].index(cls))

    def class_spells(self, cls):
        """All spells on a class list: [(level, record)]."""
        k = self.spell_class_index(cls)
        return [(r['lv'][k], r) for r in self.records('spells') if k in r.get('lv', {})]

    def archetypes(self, cls):
        return [r for r in self.records('archetypes') if r.get('cls') == cls]

    def options(self, group):
        return [r for r in self.records('class-options') if r['grp'] == group]

    def klass(self, name):
        return self.find('class', name)
