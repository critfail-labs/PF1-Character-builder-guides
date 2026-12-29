"""data.json -> the rules data as the page carries it, and back.

  pack(D, blocks)  splits D into what the start needs (returned) and packed blocks (added to `blocks`, a pack_lib.Blocks).
  recover(h)   the rules data of a built page (v0.19 on) in one piece again, for splice.py and for tools.
  settle(D)    small facts the page used to work out from long texts at every start; safe to run twice.
"""
import json, re, zlib
import pack_lib as P
from archetype_powers import split_powers

# Raw bytes per packed block. Thanks to the phrase books small blocks cost little, and the page then unpacks only little more than it shows.
GUIDE_CHUNK = 32 * 1024  # guides: most have a block of their own
TEXT_CHUNK = 128 * 1024
OFTEN = dict.fromkeys(['items', 'equipment', 'feats', 'traits', 'class_opts', 'spells'], 48 * 1024)  # a character needs a few of these here and there
PLACES = 10000  # a packed text is a number: PLACES * (which of its field's blocks) + its place in that block (installLazy in 00-core.js)

# Big text fields: (where the records are, field, what they are sorted by, so that like texts share a block; "*": as they come). The
# page installs a getter that unpacks the block the first time the field is read.
LAZY = [('archetypes', 'text', 'cls'), ('classes', 'text', 'n'), ('class_opts', 'text', 'grp'), ('items', 'text', 'g'), ('equipment', 'text', 'g'), ('feats', 'text', 'tg'),
        ('racial_traits', 'text', 'race'), ('traits', 'text', 'cat'), ('deities', 'text', 'align'), ('mythic_abilities', 'text', 'path'), ('mythic_feats', 'text', 'kind'), ('mythic_spells', 'text', 'kind'),
        ('spells', 'text', 'sch'), ('domains', 'text', 'grp'), ('companions', 'text', '*'), ('comp_archetypes', 'text', '*'), ('fam_archetypes', 'text', '*'), ('eitr.feats', 'text', '*')]

# The phrase book of a field's blocks: like texts share one. The page reads a book (up to 768 KB) before the first of its blocks.
BOOK = {'archetypes': 'classes', 'classes': 'classes', 'class_opts': 'classes', 'items': 'gear', 'equipment': 'gear', 'feats': 'feats', 'traits': 'feats', 'racial_traits': 'feats', 'mythic_feats': 'feats',
        'spells': 'spells', 'mythic_spells': 'spells'}

# What the sample character (Bard, first guide) needs stays unpacked, so that a first visit doesn't have to wait for the blocks
# (template.html). tests/start.js says when something is missing here.
START = {'guide': 'MathFinder 1e Bard Guide', 'classes': ['Bard'], 'feats': ['Craft Wondrous Item', 'Discordant Voice', 'Greater Spell Focus', 'Improved Initiative', 'Lingering Performance', 'Spell Focus', 'Toughness'],
         'traits': ['Reactionary', 'Focused Mind']}

# Tables only a few characters need (druid shapes, mythic, the rules texts behind links): packed whole, and unpacked when D.<name> is first read.
WAITING = ['forms', 'rules', 'mythic_paths']

def at(D, path):
    """The records at "eitr.feats", as a list."""
    for k in path.split('.'): D = D.get(k) if isinstance(D, dict) else None
    return [] if D is None else list(D.values()) if isinstance(D, dict) else D
def lazy_fields(D): return LAZY + [(f'options.{k}', 'text', '*') for k in D.get('options', {}) if k != 'wgroup']  # the start reads the weapon groups
group = lambda r, by: '*' if by == '*' else str(r[by])

def chunked(items, most):
    """items: [(key, raw bytes)]. Yields them in lists of about `most` bytes."""
    cur, size = [], 0
    for key, raw in items:
        cur.append((key, raw)); size += len(raw)
        if size >= most: yield cur; cur, size = [], 0
    if cur: yield cur

def pack(D, blocks):
    D = settle(D); raws = []
    def emit(part): raws.append((len(raws), b'[' + b','.join(raw for _, raw in part) + b']')); return len(raws) - 1
    # guides: a block is a JSON array of guide details (the parsed "src"); the guide keeps its block (z) and its
    # place in it (zi)
    for part in chunked([(g, P.compact(json.loads(g.pop('src')))) for g in D.get('guide_list', []) if g.get('src') is not None and not str(g.get('guide')).startswith(START['guide'])], GUIDE_CHUNK):
        n = emit(part)
        for i, (g, _) in enumerate(part): g['z'], g['zi'] = n, i
    guides = len(raws)
    D['lazy'] = []; small = []; books = {}  # books: { phrase book: its blocks }
    def lay(items, most=TEXT_CHUNK, book='rest'):  # items: ((spec, record), raw)
        for part in chunked(items, most):
            block = emit(part); books.setdefault(book, []).append(raws[block])
            for i, ((spec, r), _) in enumerate(part):
                if block not in spec['blocks']: spec['blocks'].append(block)
                r[spec['field']] = (len(spec['blocks']) - 1) * PLACES + i
    for path, field, by in lazy_fields(D):
        rs = [r for r in at(D, path) if isinstance(r.get(field), str) and r.get('n') not in START.get(path, [])]
        if not rs: continue
        first = {}; [first.setdefault(group(r, by), len(first)) for r in rs]; rs.sort(key=lambda r: first[group(r, by)])
        spec = {'path': path, 'field': field, 'blocks': []}; D['lazy'].append(spec)
        items = [((spec, r), P.compact(r[field])) for r in rs]
        if path.startswith('options.'): small += items  # the short lists share blocks
        else: lay(items, OFTEN.get(path, TEXT_CHUNK), BOOK.get(path, 'rest'))
    lay(small)
    whole = [(name, P.compact(D.pop(name))) for name in WAITING if name in D]; D['waiting'] = [name for name, _ in whole]
    to_columns(D); blocks.add(whole)
    blocks.add(raws[:guides], 'guides', 256 * 1024)
    for book, its in books.items(): blocks.add(its, book, 768 * 1024)
    return D

def to_columns(D):
    """A list of records becomes { keys, columns }, where that makes the page smaller: one list per key, null where a record doesn't have it.
    A row that must keep null itself can't be told apart, so such a table stays. The page: fromColumns() in 00-blocks.js."""
    D['tables'] = []
    for name, rows in list(D.items()):
        if not isinstance(rows, list) or len(rows) < 20 or not all(isinstance(r, dict) and 'n' in r and None not in r.values() for r in rows): continue
        keys = []  # in an order that fits every record: a new key goes right after the one before it
        for r in rows:
            for i, k in enumerate(l := list(r)):
                if k not in keys: keys.insert(keys.index(l[i - 1]) + 1 if i else 0, k)
        cut = {'keys': keys, 'columns': [thin([r.get(k) for r in rows]) for k in keys]}
        if len(zlib.compress(P.compact(cut), 9)) < len(zlib.compress(P.compact(rows), 9)): D[name] = cut; D['tables'].append(name)
def thin(column):
    """The shortest of: the list as it is; { of, at }: its different texts, and which of them stands in each row; { skip, v }: its values, and how
    many rows without one stand before each. The start unpacks a quarter less this way."""
    ways = [column]; there = [v for v in column if v is not None]
    if all(isinstance(v, str) for v in there): of = {v: i for i, v in enumerate(dict.fromkeys(column))}; ways.append({'of': list(of), 'at': [of[v] for v in column]})
    if len(there) < len(column):
        at = [i for i, v in enumerate(column) if v is not None]; ways.append({'skip': [b - a - 1 for a, b in zip([-1] + at, at)], 'v': there})
    return min(ways, key=lambda w: len(P.compact(w)))
def full(column, rows):
    if isinstance(column, list): return column
    if 'of' in column: return [column['of'][i] for i in column['at']]
    out = [None] * rows; i = -1
    for skip, v in zip(column['skip'], column['v']): i += skip + 1; out[i] = v
    return out
def from_columns(t):
    rows = max(len(c if isinstance(c, list) else c.get('at', [])) for c in t['columns'])  # 'n' is in every row
    return [{k: v for k, v in zip(t['keys'], row) if v is not None} for row in zip(*(full(c, rows) for c in t['columns']))]

def recover(h):
    page = P.Page(h); D = json.loads(page.text('data')); kept = {}
    for name in D.pop('tables', []): D[name] = from_columns(D[name])
    for name in D.pop('waiting', []): D[name] = json.loads(page.text(f'pack-{name}'))
    def block(n):
        if n not in kept: kept[n] = json.loads(page.text(f'pack-{n}'))
        return kept[n]
    for g in D.get('guide_list', []):
        if 'z' in g: g['src'] = P.compact(block(g.pop('z'))[g.pop('zi')]).decode('utf-8'); g.pop('zlen', 0)
    for L in D.pop('lazy', []):
        for r in at(D, L['path']):
            v = r.get(L['field'])
            if not isinstance(v, int): continue
            k, i = (group(r, L['by']), v) if 'by' in L else divmod(v, PLACES)  # by: pages up to v0.51 had a block per group
            b = L['blocks'][k]; r[L['field']] = block(b if isinstance(b, int) else b[0])[i]  # a list up to v0.52: with the block's size
    return D

# ---------- small facts read from long texts ----------
# A few feats of different books share a name. The first keeps it, so guides and saves still find it; each of the others gets its
# book after it, or the race it asks for when they share the book too: "Inner Light (Ultimate Wilderness)". FIRST_BOOK: which one
# the plain name means, where that isn't the first in the reference files.
FIRST_BOOK = {'strangler': r'Ultimate Combat|UCom', 'spell bluff': r'Ultimate Magic|UM'}
SOURCE = re.compile(r'\s*(?:\[[^\]]*\]\s*)?.{0,220}?Source (.+?) pg\.', re.S)

def feat_names(D):
    def book(f):
        m = SOURCE.match(f.get('text') or ''); src = f.get('src')
        return m[1] if m else ', '.join(D['books'][i] for i in (src if isinstance(src, list) else [] if src is None else [src]))
    by = {}
    for f in D['feats']: by.setdefault(f['n'].lower().strip(), []).append(f)
    for k, l in by.items():
        if len(l) < 2: continue
        main = next((f for f in l if k in FIRST_BOOK and re.match(FIRST_BOOK[k], book(f))), l[0])
        for f in l:
            if f is not main: f['n'] += f" ({re.sub(r'[.\s]+$', '', f.get('pre') or '') if not isinstance(f.get('src'), list) and f.get('src') == main.get('src') else book(f)})"

# The class data stops in the middle of the esoteric knight's Eldritch Weapon; the rest of the printed text (Chronicle of Legends, OGL)
ESOTERIC_KNIGHT = """flaming, frost, keen, merciful, or shock. This benefit stacks with (but cannot duplicate) any existing weapon enhancements. The esoteric knight can alternatively cause the weapon to be treated as cold iron or silver for the purpose of bypassing damage reduction for 1 minute.

Phantom’s Armory (Su): By expending a 2nd-level spell slot as a swift action, the esoteric knight can cause her attacks (whether weapon attacks or kinetic blasts) and her armor to be treated as ghost touch weapons and armor for 1 minute, regardless of weapon or armor type or any other abilities modifying the weapons and armor.

Shadow Projection (Su): By expending a 3rd-level spell slot as a standard action, the esoteric knight can summon a phantom ally resembling herself. This ability functions as the shadowdancer’s summon shadow ability except that the summoned creature remains for 1 minute per esoteric knight level, and there is no penalty for the creature’s death or dismissal.

Step through Reality (Sp): By expending a 3rd-level spell slot as a swift action, the esoteric knight can teleport to a space within 30 feet as if using dimension door. This movement does not provoke attacks of opportunity. The esoteric knight cannot bring other creatures with her."""

TEXT_WEIGHT = re.compile(r'^(?:Slot|Aura|Price)[^\n]*?\bWeight\s+([^\n;]+)', re.M)  # as itemWeight in 00-core.js reads it

def settle(D):
    for r in D['items'] + D['equipment']:
        if r.get('wt') is None and (m := TEXT_WEIGHT.search(r.get('text') or '')) and re.search(r'\d', m[1]): r['tw'] = m[1].strip()
    feat_names(D); split_powers(D)
    k = D['classes'].get('Esoteric Knight')
    if k and k['text'].endswith('defending, frost'): k['text'] = k['text'][:-len('frost')] + ESOTERIC_KNIGHT
    # masterful tricks come with mesmerist level 12, major amplifications with psychic level 11: only their text says which they are
    for grp, kind, least in [('mesmerist-tricks', 'This is a masterful trick', 12), ('psychic-phrenic-amplifications', 'This is a major amplification', 11)]:
        for r in D['class_opts']:
            if r['grp'] == grp and not r.get('min') and re.search(rf'\b{kind}\b', r.get('text') or ''): r['min'] = least
    return D
