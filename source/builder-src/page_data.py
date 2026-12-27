"""data.json -> the rules data as the page carries it, and back.

  pack(D)      splits D into what the start needs and packed blocks: returns (D, blocks).
  recover(h)   the rules data of a built page (v0.19 on) in one piece again, for splice.py and for tools.
  settle(D)    small facts the page used to work out from long texts at every start; safe to run twice.
"""
import json, re
import pack_lib as P

GUIDE_CHUNK = 256 * 1024  # raw bytes per packed block of guides
TEXT_CHUNK = 256 * 1024  # and of texts
OFTEN = {'items': 96 * 1024, 'equipment': 96 * 1024, 'feats': 96 * 1024}  # smaller blocks pack worse, but a character sheet reads a few of these here and there
PLACES = 10000  # a packed text is a number: PLACES * (which of its field's blocks) + its place in that block (installLazy in 00-core.js)

# Big text fields: (where the records are, field, what they are sorted by, so that like texts share a block; "*": as they come). The
# page installs a getter that unpacks the block the first time the field is read.
LAZY = [('archetypes', 'text', 'cls'), ('classes', 'text', 'n'), ('class_opts', 'text', 'grp'), ('items', 'text', 'g'), ('equipment', 'text', 'g'), ('feats', 'text', 'tg'),
        ('racial_traits', 'text', 'race'), ('traits', 'text', 'cat'), ('deities', 'text', 'align'), ('mythic_abilities', 'text', 'path'), ('mythic_feats', 'text', 'kind'), ('mythic_spells', 'text', 'kind'),
        ('spells', 'text', 'sch'), ('domains', 'text', 'grp'), ('companions', 'text', '*'), ('comp_archetypes', 'text', '*'), ('fam_archetypes', 'text', '*'), ('eitr.feats', 'text', '*')]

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

def pack(D):
    D = settle(D); raws = []
    def emit(part): raws.append((len(raws), b'[' + b','.join(raw for _, raw in part) + b']')); return len(raws) - 1, len(raws[-1][1])
    # guides: a block is a JSON array of guide details (the parsed "src"); the guide keeps its block (z), its place in it
    # (zi) and the block's unpacked size (zlen)
    for part in chunked([(g, P.compact(json.loads(g.pop('src')))) for g in D.get('guide_list', []) if g.get('src') is not None], GUIDE_CHUNK):
        n, size = emit(part)
        for i, (g, _) in enumerate(part): g['z'], g['zi'], g['zlen'] = n, i, size
    D['lazy'] = []; small = []
    def lay(items, most=TEXT_CHUNK):  # items: ((spec, record), raw)
        for part in chunked(items, most):
            block = list(emit(part))
            for i, ((spec, r), _) in enumerate(part):
                if block not in spec['blocks']: spec['blocks'].append(block)
                r[spec['field']] = (len(spec['blocks']) - 1) * PLACES + i
    for path, field, by in lazy_fields(D):
        rs = [r for r in at(D, path) if isinstance(r.get(field), str)]
        if not rs: continue
        first = {}; [first.setdefault(group(r, by), len(first)) for r in rs]; rs.sort(key=lambda r: first[group(r, by)])
        spec = {'path': path, 'field': field, 'blocks': []}; D['lazy'].append(spec)
        items = [((spec, r), P.compact(r[field])) for r in rs]
        if path.startswith('options.'): small += items  # the short lists share blocks
        else: lay(items, OFTEN.get(path, TEXT_CHUNK))
    lay(small)
    return D, P.blocks(raws)

def recover(h):
    S = {m[1]: (m[2], m[3]) for m in P.SCRIPT_RE.finditer(h)}; D = json.loads(P.unpack(*S['data'])); kept = {}
    def block(n):
        if n not in kept: kept[n] = json.loads(P.unpack(*S[f'pack-{n}']))
        return kept[n]
    for g in D.get('guide_list', []):
        if 'z' in g: g['src'] = P.compact(block(g.pop('z'))[g.pop('zi')]).decode('utf-8'); del g['zlen']
    for L in D.pop('lazy', []):
        for r in at(D, L['path']):
            v = r.get(L['field'])
            if not isinstance(v, int): continue
            k, i = (group(r, L['by']), v) if 'by' in L else divmod(v, PLACES)  # by: pages up to v0.51 had a block per group
            r[L['field']] = block(L['blocks'][k][0])[i]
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

def settle(D):
    feat_names(D)
    k = D['classes'].get('Esoteric Knight')
    if k and k['text'].endswith('defending, frost'): k['text'] = k['text'][:-len('frost')] + ESOTERIC_KNIGHT
    # masterful tricks come with mesmerist level 12, major amplifications with psychic level 11: only their text says which they are
    for grp, kind, least in [('mesmerist-tricks', 'This is a masterful trick', 12), ('psychic-phrenic-amplifications', 'This is a major amplification', 11)]:
        for r in D['class_opts']:
            if r['grp'] == grp and not r.get('min') and re.search(rf'\b{kind}\b', r.get('text') or ''): r['min'] = least
    return D
