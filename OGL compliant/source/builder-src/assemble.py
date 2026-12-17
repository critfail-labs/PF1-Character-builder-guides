"""Build the single-file page: template.html + data.json + homebrew.json + src/*.js (in file-name order).

Usage: python3 assemble.py "<output.html>" [--plain]

How the data is packed (default), to keep the file small and the page fast to open:
  - Each guide's details (its "src" string, see build_data.py) are DEFLATE-compressed on their own and stored in their
    own <script id="pack-N"> block. The page unpacks a guide only when that class is used (fullGuide in 00-core.js).
  - The same for big text fields (archetype text and class text, one block per class): see LAZY below.
  - Everything else (rules data and the guide index) is gzip-compressed into <script id="data">, unpacked once at start-up
    by the boot script at the end of template.html.
  --plain stores data.json as it is (no compression, guides inline): bigger and slower, but readable for debugging.
"""
import sys, glob, os, gzip, base64, json, zlib
here = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(here, 'template.html'), encoding='utf-8').read()
d = open(os.path.join(here, 'data.json'), encoding='utf-8').read()
# app code: third-party code in vendor/ first (unchanged copies, each with its license), then src/ in file-name order
parts = sorted(glob.glob(os.path.join(here, 'vendor', '*.js'))) + sorted(glob.glob(os.path.join(here, 'src', '*.js')))
a = '"use strict";\n' + '\n'.join(f'/* ==== {os.path.relpath(p, here)} ==== */\n' + open(p, encoding='utf-8').read() for p in parts)
plain = '--plain' in sys.argv
b64 = lambda b: base64.b64encode(b).decode('ascii')
guides = ''
if plain:
    d, dtype = d.replace('</', '<\\/').replace('�', '\\ufffd'), 'application/json'
else:
    D = json.loads(d); blocks = []
    for i, g in enumerate(D.get('guide_list', [])):
        src = g.pop('src', None)
        if src is None: continue
        raw = src.encode('utf-8'); c = zlib.compressobj(9, zlib.DEFLATED, -15)  # raw DEFLATE, as inflateRaw expects
        g['z'], g['zlen'] = len(blocks), len(raw)
        blocks.append(f'<script id="pack-{len(blocks)}" type="application/deflate-base64">{b64(c.compress(raw) + c.flush())}</script>')
    # Big text fields, packed per class: each record keeps its index in its block; the page installs a getter that
    # unpacks the block the first time the field is read (installLazy in 00-core.js).
    LAZY = [('archetypes', 'text', 'cls'), ('classes', 'text', 'n'), ('class_opts', 'text', 'grp'), ('items', 'text', 'g'), ('racial_traits', 'text', 'race')]
    D['lazy'] = []
    for path, field, by in LAZY:
        recs = list(D[path].values()) if isinstance(D[path], dict) else D[path]
        groups = {}
        for r in recs:
            if isinstance(r.get(field), str):
                lst = groups.setdefault(r[by], []); lst.append(r[field]); r[field] = len(lst) - 1
        spec = {'path': path, 'field': field, 'by': by, 'blocks': {}}
        for key, texts in groups.items():
            n = len(blocks); raw = json.dumps(texts, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
            c = zlib.compressobj(9, zlib.DEFLATED, -15)
            blocks.append(f'<script id="pack-{n}" type="application/deflate-base64">{b64(c.compress(raw) + c.flush())}</script>')
            spec['blocks'][key] = [n, len(raw)]
        D['lazy'].append(spec)
    guides = '\n'.join(blocks)
    d = json.dumps(D, ensure_ascii=False, separators=(',', ':'))
    d, dtype = b64(gzip.compress(d.encode('utf-8'), 9, mtime=0)), 'application/gzip-base64'
a = a.replace('</script', '<\\/script')
hb = open(os.path.join(here, 'homebrew.json'), encoding='utf-8').read().replace('</', '<\\/')
out = (t.replace('/*__DATA_TYPE__*/', dtype, 1).replace('/*__DATA__*/', d, 1).replace('<!--__GUIDES__-->', guides, 1)
       .replace('/*__HOMEBREW__*/', hb, 1).replace('/*__APP__*/', a, 1))
open(next(x for x in sys.argv[1:] if not x.startswith('--')), 'w', encoding='utf-8').write(out)
print(len(out), 'bytes;', len(parts), 'source files;', guides.count('<script'), 'packed blocks')
