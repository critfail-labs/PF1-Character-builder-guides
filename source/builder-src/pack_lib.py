"""Packing helpers shared by assemble.py and splice.py: how the texts and the code are put into the page.

Text encoding ("t125"): compressed bytes stand in the page as plain ASCII. 125 characters can be used inside a <script> block: 1 to
127 without CR, which the HTML parser rewrites, and '<', which could end the block. The next 6 bits are read; when they are 0, 1 or
2 they are written as one of the first three characters, else a 7th bit is added and the other 122 characters hold the result. That
makes 6.95 bits per character: 14% smaller than base64. It is ASCII on purpose: a page with other characters in every line, as before
v0.52, takes the browser twice as long to read. The page's decoder is unpackText() in template.html; keep the two in step.

Two kinds of compression:
  - gzip for what the start needs (rules data, built-in homebrew, app code): the browser unpacks it by itself, fastest.
  - LZMA for the packed blocks (<script id="pack-N">), unpacked one at a time when something in them is first used
    (unlzma in 00-unlzma.js, unpackBlock in 00-core.js): much smaller, a few ms per block.
"""
import glob, gzip, json, lzma, os, re, subprocess, sys, zlib
from concurrent.futures import ThreadPoolExecutor

CHARS = [chr(c) for c in range(1, 128) if c not in (13, 60)]

def t125(data: bytes) -> str:
    bits = ''.join(map(BYTE_BITS.__getitem__, data)) + '0' * 6; out = []; i = 0; end = len(data) * 8
    while i < end:
        c = SIX.get(bits[i:i + 6])
        if c: out.append(c); i += 6
        else: out.append(SEVEN[bits[i:i + 7]]); i += 7
    return ''.join(out)
BYTE_BITS = [f'{b:08b}' for b in range(256)]
SIX = {f'{v:06b}': CHARS[v] for v in range(3)}
SEVEN = {f'{v:07b}': CHARS[v - 3] for v in range(6, 128)}

def un125(s: str) -> bytes:
    bits = ''.join(map(UNBITS.__getitem__, s)); n = len(bits) // 8
    return int(bits[:n * 8], 2).to_bytes(n, 'big') if n else b''
UNBITS = {c: b for t in (SIX, SEVEN) for b, c in t.items()}

def unb7(s: str) -> bytes:
    """The text encoding of v0.19 to v0.51, so splice.py can still read those pages."""
    out = bytearray(); acc = bits = 0; bad = (0, 13, 60)
    def put(g):
        nonlocal acc, bits
        acc = (acc << 7) | g; bits += 7
        if bits >= 8: bits -= 8; out.append((acc >> bits) & 255); acc &= (1 << bits) - 1
    for ch in s:
        c = ord(ch)
        if c < 128: put(c)
        else:
            k, h = divmod(c - 128, 128)
            if k < 3: put(bad[k]); put(h)
            else: put(bad[k - 3])
    return bytes(out)

GZ_TYPE = 'application/gzip-t125'     # unpacked by the boot script (data, built-in homebrew, app code)
PACK_TYPE = 'application/lzma-t125'   # <script id="pack-N">, unpacked on demand by unpackBlock()
_LZMA = [{'id': lzma.FILTER_LZMA1, 'preset': 9 | lzma.PRESET_EXTREME, 'dict_size': 1 << 23, 'lc': 4, 'lp': 0, 'pb': 0}]  # unlzma() knows only these

def gz(text: str) -> str: return t125(gzip.compress(text.encode('utf-8'), 9, mtime=0))
def lzma_raw(data: bytes) -> bytes: return lzma.compress(data, lzma.FORMAT_RAW, filters=_LZMA)
def script(id_, type_, body): return f'<script id="{id_}" type="{type_}">{body}</script>'
def compact(x) -> bytes: return json.dumps(x, ensure_ascii=False, separators=(',', ':')).encode('utf-8')

def blocks(raws):
    """[(name, raw bytes)] as <script id="pack-name"> blocks, packed side by side (lzma lets other threads run)."""
    with ThreadPoolExecutor(os.cpu_count() or 2) as pool:
        return [script(f'pack-{n}', PACK_TYPE, t125(z)) for (n, _), z in zip(raws, pool.map(lambda r: lzma_raw(r[1]), raws))]

SCRIPT_RE = re.compile(r'<script id="([\w-]+)" type="(application/[\w-]+)">(.*?)</script>', re.S)
def unpack(type_, body):
    """The text behind one <script> block of a built page, old pages included."""
    how, _, text = type_.removeprefix('application/').partition('-')
    if not text: return body
    data = un125(body) if text == 't125' else unb7(body)
    return (gzip.decompress(data) if how == 'gzip' else zlib.decompress(data, -15) if how == 'deflate' else lzma.decompress(data, lzma.FORMAT_RAW, filters=_LZMA)).decode('utf-8')

# ---------- the app code ----------
# Large tables the app only needs now and then: each const in these files becomes a packed block, and the code gets a
# stand-in that unpacks it on first use (packedConsts in 00-core.js). The files may hold plain data only.
DATA_MODULES = ['52-play-style-data.js', '53-class-builds-data.js', '53-legacy-data.js', '53-workshop-data.js', '54-plan-picks-data.js',
                '75-servants-data.js', '85-share-data.js']

def _consts(path):
    """{ name: value } of a file of plain data constants, read with node."""
    js = '''const s=require('fs').readFileSync(process.argv[1],'utf8'),n=[...s.matchAll(/^(?:const|let|var) (\\w+) *=/gm)].map(m=>m[1]);
const v=require('vm').runInNewContext(s+';({'+n+'})');const bad=(x,p)=>{if(typeof x==='function'||x===undefined||x&&typeof x==='object'&&!Array.isArray(x)&&Object.prototype.toString.call(x)!=='[object Object]')throw new Error(p+' is not plain data');if(x&&typeof x==='object')for(const k in x)bad(x[k],p+'.'+k)};
for(const k of n)bad(v[k],k);process.stdout.write(JSON.stringify(v))'''
    r = subprocess.run(['node', '-e', js, path], capture_output=True)
    if r.returncode: sys.exit(f'{path}: {r.stderr.decode()[-600:]}')
    return json.loads(r.stdout)

ESBUILD = 'esbuild@0.28.2'
def minify(code: str) -> str:
    """The app without comments and spare spaces, names inside functions shortened: smaller, and quicker to start. Names at the top level
    stay as they are, because tests, the virtual table and the phone app use them."""
    here = os.path.dirname(os.path.abspath(__file__)); own = os.environ.get('ESBUILD')
    cmd = ([own] if own else ['npx', '--yes', ESBUILD]) + ['--minify', '--charset=utf8', '--target=es2022', '--loader=js', '--log-level=error']
    r = subprocess.run(cmd, input=code.encode('utf-8'), capture_output=True, cwd=here)
    if r.returncode or not r.stdout: sys.exit('esbuild could not shorten the code (needs node; set ESBUILD to its path when there is no internet):\n' + r.stderr.decode()[-1500:])
    return r.stdout.decode('utf-8')

def app_code(src_dir: str, plain=False):
    """(code, its packed tables as script blocks, number of files). The code: third-party code in vendor/ first (unchanged copies, each with
    its license), then src/ in file-name order."""
    parts = sorted(glob.glob(os.path.join(src_dir, 'vendor', '*.js'))) + sorted(glob.glob(os.path.join(src_dir, 'src', '*.js')))
    out, raws = ['"use strict";'], []
    for p in parts:
        text = open(p, encoding='utf-8').read()
        if not plain and os.path.basename(p) in DATA_MODULES:
            at = {}
            for name, value in _consts(p).items(): raw = compact(value); raws.append((name, raw)); at[name] = len(raw)
            text = f'packedConsts({json.dumps(at)});'
        out.append(f'/* ==== {os.path.relpath(p, src_dir)} ==== */\n{text}')
    code = '\n'.join(out)
    return (code if plain else minify(code)), '\n'.join(blocks(raws)), len(parts)

# ---------- homebrew ----------
def homebrew(src_dir):
    """The homebrew block: homebrew.json, and with it the character profiles of gambit-characters.json as "characters". That file may be
    missing (an edition without them): then the page has no character menu."""
    read = lambda n: json.load(open(os.path.join(src_dir, n), encoding='utf-8'))
    hb = read('homebrew.json')
    if os.path.exists(os.path.join(src_dir, 'gambit-characters.json')): hb['characters'] = read('gambit-characters.json')
    return compact(hb).decode('utf-8')

# ---------- build guides ----------
GUIDE_CHUNK = 512 * 1024  # raw bytes of build guides per block

def build_guides(src_dir: str) -> str:
    """build-guides.json (made by build-guides/compile.py; may be missing) as blocks <script id="pack-bgN"> of about
    GUIDE_CHUNK bytes, before them their index: { size: [bytes of each block], at: { key: [block, place] }, comp: the companion guides of companion-guides.json,
    each with what its card on the Companion tab needs, foe: the usual monster of every level }. The page
    unpacks a block when one of its guides is opened (53-build-guides.js)."""
    import unnamed
    path = os.path.join(src_dir, 'build-guides.json')
    if not os.path.exists(path): return ''
    raw = open(path, encoding='utf-8').read(); named = unnamed.left(raw)
    if named: raise SystemExit('Names of gods are left in build-guides.json: ' + ', '.join(named))
    done, cur, size, at, comp = [], [], 0, {}, {}
    extra = os.path.join(src_dir, 'companion-guides.json')          # made by tools/companion_guides.py; may be missing
    creatures = json.load(open(extra, encoding='utf-8')) if os.path.exists(extra) else {}; pets = creatures.get('guides', [])
    named = unnamed.left(json.dumps(pets, ensure_ascii=False))
    if named: raise SystemExit('Names of gods are left in companion-guides.json: ' + ', '.join(named))
    for g in json.loads(raw) + pets:
        r = compact(g)
        if cur and size + len(r) > GUIDE_CHUNK: done.append(cur); cur, size = [], 0
        if g['key'] in at or g['key'] in comp: raise SystemExit('Two build guides for ' + g['key'])
        place = [len(done), len(cur)]; cur.append(r); size += len(r)
        if 'builds' in g: comp[g['key']] = {'at': place, **{k: g[k] for k in ('kind', 'for', 'role', 'profile', 'builds', 'cast') if g.get(k)}, **({'foe': g['table']['foe']} if 'foe' in g['table'] else {})}
        else: at[g['key']] = place
    if cur: done.append(cur)
    done = [b'[' + b','.join(b) + b']' for b in done]
    index = compact({'size': [len(b) for b in done], 'at': at, **({'comp': comp, 'foe': creatures['foe']} if comp else {})}).decode('utf-8').replace('</', '<\\/')
    return '\n'.join([script('buildguides', 'application/json', index)] + blocks([(f'bg{i}', b) for i, b in enumerate(done)]))

def fill(template: str, values: dict) -> str:
    """Put each value in place of its placeholder (/*__NAME__*/ or <!--__NAME__-->), in one pass over the template, so
    text that is put in is never searched again."""
    return re.sub(r'/\*__([A-Z_]+)__\*/|<!--__([A-Z_]+)__-->', lambda m: values[m.group(1) or m.group(2)], template)
