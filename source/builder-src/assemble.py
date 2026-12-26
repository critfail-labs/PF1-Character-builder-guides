"""Build the single-file page: template.html + data.json + homebrew.json + src/*.js (in file-name order).

Usage: python3 assemble.py "<output.html>" [--plain]

How the data is packed (default), to keep the file small and the page fast to open (helpers in pack_lib.py):
  - Each guide's details (its "src" string, see build_data.py) are DEFLATE-compressed, several guides to a block of about
    CHUNK bytes, each block in its own <script id="pack-N">. The page unpacks a block only when one of its guides is
    used (fullGuide in 00-core.js).
  - The same for big text fields (archetype text and class text by class, trait text by category, ...): see LAZY below.
    Small groups share a block, because bigger blocks compress better.
  - Everything else (rules data and the guide index), the built-in homebrew packs and the app code are gzip-compressed
    into <script id="data">, <script id="homebrew"> and <script id="app">, unpacked once at start-up by the boot script
    at the end of template.html.
  - Compressed bytes are stored as "b7" text, 7 bits per character (pack_lib.py; decoder unpackText in template.html).
  - Build guides (build-guides.json) are packed apart, after the homebrew packs, so splice.py can replace them too
    (build_guides in pack_lib.py).
  --plain stores data.json, homebrew and the app as they are (no compression, guides inline): bigger and slower, but
  readable for debugging.
"""
import sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import pack_lib as P
CHUNK = 256 * 1024  # raw bytes of text per packed block (a block unpacks in a few ms)
t = open(os.path.join(here, 'template.html'), encoding='utf-8').read()
d = open(os.path.join(here, 'data.json'), encoding='utf-8').read()
hb = open(os.path.join(here, 'homebrew.json'), encoding='utf-8').read()
a, nparts = P.app_code(here)
plain = '--plain' in sys.argv
import re, unnamed  # no god of the setting may be named in the page; merged work that still does goes through tools/unname_source.py
_named = [f"{what}: {', '.join(n)}" for what, n in [("template.html", unnamed.left(t)), ("src", unnamed.left(re.sub(r"(?m)^\s*(//|/?\*).*$", "", a))), ("homebrew.json", unnamed.left(hb)),
          ("data.json", unnamed.left(re.sub(r'"(?:u|guide)":(?:"[^"]*"|\[[^\]]*\])', "", d)))] if n]
if _named: sys.exit("Names of gods are left (run tools/unname_source.py, then build_data.py):\n" + "\n".join(_named))
guides = ''

def chunked(items, add):
    """items: (key, raw bytes) in order. Starts a new block whenever the current one reaches CHUNK bytes; add(n, key,
    position in block) is called for each item. Returns the blocks as lists of raw bytes."""
    out, cur, size = [], [], 0
    for key, raw in items:
        if cur and size >= CHUNK: out.append(cur); cur, size = [], 0
        add(len(out), key, len(cur)); cur.append(raw); size += len(raw)
    if cur: out.append(cur)
    return out

if plain:
    d, dtype = d.replace('</', '<\\/').replace('\ufffd', '\\ufffd'), 'application/json'
    hb, hbtype = hb.replace('</', '<\\/'), 'application/json'
    a, atype = '\n' + a.replace('</script', '<\\/script') + '\n', 'text/plain'
else:
    D = json.loads(d); blocks = []
    def emit(raw_parts):
        raw = b'[' + b','.join(raw_parts) + b']'; n = len(blocks)
        blocks.append(P.script(f'pack-{n}', P.PACK_TYPE, P.b7(P.deflate_raw(raw)))); return n, len(raw)
    # guides: a block is a JSON array of guide details (the parsed "src"); the guide keeps its block (z), its place in it
    # (zi) and the block's unpacked size (zlen)
    gl = [g for g in D.get('guide_list', []) if g.get('src') is not None]; where = {}
    parts = chunked(((i, json.dumps(json.loads(g.pop('src')), ensure_ascii=False, separators=(',', ':')).encode('utf-8')) for i, g in enumerate(gl)),
                    lambda b, i, k: where.__setitem__(i, (b, k)))
    made = [emit(p) for p in parts]
    for i, g in enumerate(gl): b, k = where[i]; g['z'], g['zi'], g['zlen'] = made[b][0], k, made[b][1]
    # Big text fields, packed by group: each record keeps its index in its block; the page installs a getter that
    # unpacks the block the first time the field is read (installLazy in 00-core.js). Groups that share a block number
    # their texts on from each other.
    LAZY = [('archetypes', 'text', 'cls'), ('classes', 'text', 'n'), ('class_opts', 'text', 'grp'), ('items', 'text', 'g'), ('equipment', 'text', 'g'), ('feats', 'text', 'tg'), ('racial_traits', 'text', 'race'), ('traits', 'text', 'cat'), ('deities', 'text', 'align'), ('mythic_abilities', 'text', 'path'), ('mythic_feats', 'text', 'kind'), ('mythic_spells', 'text', 'kind')]
    D['lazy'] = []
    for path, field, by in LAZY:
        recs = list(D[path].values()) if isinstance(D[path], dict) else D[path]
        groups = {}
        for r in recs:
            if isinstance(r.get(field), str): groups.setdefault(r[by], []).append(r)
        items = [(key, [json.dumps(r[field], ensure_ascii=False).encode('utf-8') for r in rs]) for key, rs in groups.items()]
        place = {}; parts = chunked(((key, b','.join(x)) for key, x in items), lambda b, key, k: place.__setitem__(key, b))
        spec = {'path': path, 'field': field, 'by': by, 'blocks': {}}
        made = [emit(p) for p in parts]; count = {}
        for key, rs in groups.items():
            b = place[key]; start = count.get(b, 0); count[b] = start + len(rs)
            for j, r in enumerate(rs): r[field] = start + j
            spec['blocks'][key] = list(made[b])
        D['lazy'].append(spec)
    guides = '\n'.join(blocks)
    d, dtype = P.gz_b7(json.dumps(D, ensure_ascii=False, separators=(',', ':'))), P.GZ_TYPE
    hb, hbtype = P.gz_b7(hb), P.GZ_TYPE
    a, atype = P.gz_b7(a), P.GZ_TYPE
out = P.fill(t, {'DATA_TYPE': dtype, 'DATA': d, 'GUIDES': guides, 'HOMEBREW_TYPE': hbtype, 'HOMEBREW': hb, 'BUILDGUIDES': P.build_guides(here), 'APP_TYPE': atype, 'APP': a})
open(next(x for x in sys.argv[1:] if not x.startswith('--')), 'w', encoding='utf-8', newline='\n').write(out)
print(len(out.encode('utf-8')), 'bytes;', nparts, 'source files;', guides.count('<script'), 'packed blocks')
