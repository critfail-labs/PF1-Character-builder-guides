"""Packing helpers shared by assemble.py and splice.py: how the texts and the code are put into the page, and out of it again.

Text encoding ("t245"): compressed bytes stand in the page as text. A page in ISO 8859-15 (its <meta charset>) has 245 characters
that can be used inside a <script> block and that the browser keeps in one byte: all but 0, CR, which the HTML parser rewrites,
'<', which could end the block, and the eight that are other characters than their number, such as the euro sign. The next 7 bits
are read; below 11 they are written as one of the first 11 characters, else an 8th bit is added and the other 234 characters hold
the result. That makes 7.9 bits per character. The page's decoder is unpackText() in template.html; keep the two in step. Everything else in the page is plain ASCII.

Two kinds of compression:
  - DEFLATE for what the start needs (rules data, built-in homebrew, app code): the fastest to unpack (inflate in template.html).
  - PPM, a text model, for the packed blocks (<script id="pack-N" ... data-size="bytes unpacked">), unpacked one at a time when
    something in them is first used (textModel in src/00-unpack.js, unpackBlock in 00-core.js; packed by pack_texts.js): a third
    smaller, a few ms per block. Blocks of like texts share a phrase book (phrase_book.py): data-book="feats" means
    <script id="book-feats">, which the model reads first. All of them share <script id="words">, the list of common words.

Two editions from the same source: the normal one is as small as it can be, the light one (--light) spares a slow computer. It has the
data, homebrew and app code as they are and the packed blocks in DEFLATE: a file twice as big, but nothing has to be read beforehand.
Both have the same blocks with the same numbers, so what one keeps in the browser serves the other too.
"""
import collections, functools, glob, gzip, json, lzma, os, re, subprocess, sys, zlib
from concurrent.futures import ThreadPoolExecutor
import phrase_book

HERE = os.path.dirname(os.path.abspath(__file__))
def table(chars, few):
    """{bits: character}: the first `few` values of the next bits get a character of their own, the others one more bit. And back."""
    n = len(chars).bit_length() - 1; use = {f'{v:0{n}b}': chars[v] for v in range(few)} | {f'{v:0{n + 1}b}': chars[v - few] for v in range(2 * few, 2 << n)}
    return n, use, {c: b for b, c in use.items()}
ASCII = [chr(c) for c in range(1, 128) if c not in (13, 60)]
T245 = table(ASCII + [chr(c) for c in range(128, 256) if c not in (0xa4, 0xa6, 0xa8, 0xb4, 0xb8, 0xbc, 0xbd, 0xbe)], 11)
T125 = table(ASCII, 3)  # v0.52 and v0.53

BYTE_BITS = [f'{b:08b}' for b in range(256)]
def to_text(data: bytes) -> str:
    n, use, _ = T245; bits = ''.join(map(BYTE_BITS.__getitem__, data)) + '0' * n; out = []; i = 0; end = len(data) * 8
    while i < end:
        c = use.get(bits[i:i + n])
        if c: out.append(c); i += n
        else: out.append(use[bits[i:i + n + 1]]); i += n + 1
    return ''.join(out)
def from_text(s: str, how) -> bytes:
    bits = ''.join(map(how[2].__getitem__, s)); n = len(bits) // 8
    return int(bits[:n * 8], 2).to_bytes(n, 'big') if n else b''

def unb7(s: str) -> bytes:
    """The text encoding of v0.19 to v0.51."""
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

DECODE = {'t245': lambda s: from_text(s, T245), 't125': lambda s: from_text(s, T125), 'b7': unb7}

START_TYPE = 'application/deflate-t245'  # unpacked by the start in template.html (data, built-in homebrew, app code); all packed blocks of the light edition
PACK_TYPE = 'application/ppm-t245'   # <script id="pack-N">, unpacked on demand by unpackBlock()

def plain_ascii(text: str) -> str:
    r"""JSON or shortened code with \u2019 for a character like that. One such character in a long text makes the browser use two bytes for
    every letter of it, and read it more slowly."""
    return re.sub('[^\x00-\x7f]', lambda m: ''.join(f'\\u{int.from_bytes(m[0].encode("utf-16-be")[i:i + 2], "big"):04x}' for i in range(0, len(m[0].encode('utf-16-be')), 2)), text)
def deflate(raw: bytes) -> bytes:
    """DEFLATE, squeezed with zopfli (pip install zopfli; 5% smaller, a few seconds) where that is installed."""
    try: import zopfli.zlib
    except ImportError: print('zopfli is not installed: the page gets 0.1 MB bigger'); c = zlib.compressobj(9, zlib.DEFLATED, -15); return c.compress(raw) + c.flush()
    return zopfli.zlib.compress(raw, numiterations=5)[2:-4]
def for_start(id_, text: str, plain=False) -> str:
    """<script id="data"> and the others that the start reads. plain: as it is, readable."""
    if plain: return script(id_, 'text/plain' if id_ == 'app' else 'application/json', plain_ascii(text.replace('</script', '<\\/script')))
    raw = plain_ascii(text).encode('ascii'); return script(id_, START_TYPE, to_text(deflate(raw)), size=len(raw))
def script(id_, type_, body, **more): return f'<script id="{id_}" type="{type_}"' + ''.join(f' data-{k}="{v}"' for k, v in more.items()) + f'>{body}</script>'
def compact(x) -> bytes: return json.dumps(x, ensure_ascii=False, separators=(',', ':')).encode('utf-8')

# ---------- the packed blocks ----------
def _texts(mode, words, blocks, sizes):
    """Runs pack_texts.js, which has the page's own text model."""
    r = subprocess.run(['node', os.path.join(HERE, 'pack_texts.js'), mode], input=json.dumps({'words': words, 'sizes': sizes}).encode('ascii') + b'\n' + b''.join(blocks), capture_output=True)
    if r.returncode: sys.exit(f'pack_texts.js ({mode}):\n' + r.stderr.decode()[-1500:])
    line, _, rest = r.stdout.partition(b'\n'); out = []; at = 0
    for n in json.loads(line)['sizes']: out.append(rest[at:at + n]); at += n
    return out

def choose_words(texts):
    """The words that are worth a code of one byte (the first 64) or two, one a line; every character beyond ASCII is among them.
    "Fire" counts as "fire": the code before it says that it has a capital (wordReader in src/00-unpack.js)."""
    n = collections.Counter()
    for t in texts:
        for w, c in collections.Counter(re.findall(r'[A-Za-z]+|[^\x00-\x7f]', t)).items(): n[w[0].lower() + w[1:] if re.fullmatch('[A-Z][a-z]+', w) else w] += c
    beyond = lambda w: ord(w[0]) > 127; worth = lambda w, code: ((len(w.encode('utf-8')) - code) * n[w], w); some = [w for w in n if beyond(w) or len(w) > 1 and n[w] > 3]
    one = sorted(some, key=lambda w: worth(w, 1), reverse=True)[:64]; rest = [w for w in some if w not in set(one)]
    two = sorted(rest, key=lambda w: (beyond(w), worth(w, 2)), reverse=True)[:64 * 128 if len(rest) > 48 * 128 else None]
    return '\n'.join(one + sorted(w for w in two if beyond(w) or worth(w, 2)[0] > 12))

class Blocks:
    """Collects the blocks of a page: add(raws, book, size), then html()."""
    def __init__(self, light=False): self.groups = []; self.light = light  # light: DEFLATE, without phrase books
    def add(self, raws, book='', size=0):
        """raws: [(name, JSON bytes)], for <script id="pack-name">. book: the name of a phrase book of about `size` bytes, made for them."""
        if raws: self.groups.append((book, size, raws))
    def html(self):
        if self.light:
            one = lambda b: script(f'pack-{b[0]}', START_TYPE, to_text(deflate(b[1])), size=len(b[1]))
            with ThreadPoolExecutor(os.cpu_count() or 2) as pool: return '\n'.join(pool.map(one, [b for _, _, raws in self.groups for b in raws]))
        words = choose_words([r.decode('utf-8') for _, _, raws in self.groups for _, r in raws]); listed = plain_ascii(json.dumps(words, ensure_ascii=False)).encode('ascii')
        def one(group):
            book, size, raws = group; texts = [r for _, r in raws]; phrases = phrase_book.make(texts, size) if book else b''
            packed = _texts('pack', words, [phrases, *texts], [len(phrases), *map(len, texts)]); use = {'book': book} if book else {}
            return ([script(f'book-{book}', PACK_TYPE, to_text(packed[0]), size=len(phrases))] if book else []) + [script(f'pack-{n}', PACK_TYPE, to_text(z), size=len(r), **use) for (n, r), z in zip(raws, packed[1:])]
        with ThreadPoolExecutor(os.cpu_count() or 2) as pool: done = list(pool.map(one, self.groups))
        return '\n'.join([script('words', PACK_TYPE, to_text(_texts('pack', '', [listed], [len(listed)])[0]), size=len(listed))] + [b for d in done for b in d])

SCRIPT_RE = re.compile(r'<script id="([\w-]+)" type="(application/[\w-]+)"(?: data-size="(\d+)")?(?: data-book="(\w+)")?>(.*?)</script>', re.S)
class Page:
    """The <script> blocks of a built page, old pages included: Page(open_page(file)).text('data'), .text('pack-3'); list(page) for their ids."""
    def __init__(self, html): self.blocks = {m[1]: m.groups()[1:] for m in SCRIPT_RE.finditer(html)}
    def __iter__(self): return iter(self.blocks)
    def text(self, id_): return self.raw(id_).decode('utf-8')
    def raw(self, id_):
        type_, _, _, body = self.blocks[id_]; how, _, text = type_.removeprefix('application/').partition('-')
        if not text: return body.encode('utf-8')
        if how == 'ppm': return self.unpacked[id_]
        data = DECODE[text](body)
        return gzip.decompress(data) if how == 'gzip' else zlib.decompress(data, -15) if how == 'deflate' else lzma.decompress(data, lzma.FORMAT_RAW, filters=[{'id': lzma.FILTER_LZMA1, 'lc': 4, 'lp': 0, 'pb': 0, 'dict_size': 1 << 23}])
    @functools.cached_property
    def unpacked(self):
        """All PPM blocks at once, one run of node per phrase book."""
        by = collections.defaultdict(list)
        for id_, (type_, size, book, body) in self.blocks.items():
            if 'ppm' in type_: by['words' if id_ == 'words' else id_[5:] if id_.startswith('book-') else book or ''].append((id_, int(size), body))
        def group(book, words):
            l = by[book]; none = [] if l[0][0].startswith('book-') else [('', 0, '')]; l = none + l; z = [DECODE['t245'](b) for _, _, b in l]
            return dict(zip([i for i, _, _ in l], _texts('unpack', words, z, [[len(d), n] for d, (_, n, _) in zip(z, l)])))
        out = group('words', ''); words = json.loads(out['words'])
        with ThreadPoolExecutor(os.cpu_count() or 2) as pool:
            for d in pool.map(lambda b: group(b, words), [b for b in by if b != 'words']): out |= d
        return out

def open_page(path) -> str:
    """The text of a page file: ISO 8859-15 since v0.54, UTF-8 before."""
    data = open(path, 'rb').read(); return data.decode('latin-1' if b'<meta charset="iso-8859-15">' in data[:2000] else 'utf-8')
def save_page(path, html): open(path, 'wb').write(html.encode('latin-1'))

# ---------- the app code ----------
# Large tables the app only needs now and then: each const in these files becomes a packed block, and the code gets a
# stand-in that unpacks it on first use (packedConsts in 00-core.js). The files may hold plain data only.
DATA_MODULES = ['26-feat-ranks-data.js', '52-play-style-data.js', '53-class-builds-data.js', '53-workshop-data.js', '53-gestalt-data.js', '54-plan-picks-data.js',
                '71-feat-stones-data.js', '71-stone-tints-data.js', '75-servants-data.js', '85-share-data.js', '67-kits-data.js']

AT_START = {'PLAN_FIXES', 'KIT_EXTRA_ITEMS'}  # every guide that is opened reads the first; the second joins the equipment list

def _consts(path):
    """{ name: value } of a file of plain data constants, read with node."""
    js = '''const s=require('fs').readFileSync(process.argv[1],'utf8'),n=[...s.matchAll(/^(?:const|let|var) (\\w+) *=/gm)].map(m=>m[1]);
const v=require('vm').runInNewContext(s+';({'+n+'})');const bad=(x,p)=>{if(typeof x==='function'||x===undefined||x&&typeof x==='object'&&!Array.isArray(x)&&Object.prototype.toString.call(x)!=='[object Object]')throw new Error(p+' is not plain data');if(x&&typeof x==='object')for(const k in x)bad(x[k],p+'.'+k)};
for(const k of n)bad(v[k],k);process.stdout.write(JSON.stringify(v))'''
    r = subprocess.run(['node', '-e', js, path], capture_output=True)
    if r.returncode: sys.exit(f'{path}: {r.stderr.decode()[-600:]}')
    return json.loads(r.stdout)

NEXT_SCRIPT = '\n//#\n'  # between the scripts of the app (split_app.js); the start in template.html looks for it
ESBUILD = 'esbuild@0.28.2'
def minify(code: str) -> str:
    """The app without comments and spare spaces, names inside functions shortened: smaller, and quicker to start. Names at the top level
    stay as they are, because tests, the virtual table and the phone app use them."""
    here = os.path.dirname(os.path.abspath(__file__)); own = os.environ.get('ESBUILD')
    cmd = ([own] if own else ['npx', '--yes', ESBUILD]) + ['--minify', '--charset=ascii', '--target=es2022', '--loader=js', '--log-level=error']
    r = subprocess.run(cmd, input=code.encode('utf-8'), capture_output=True, cwd=here)
    if r.returncode or not r.stdout: sys.exit('esbuild could not shorten the code (needs node; set ESBUILD to its path when there is no internet):\n' + r.stderr.decode()[-1500:])
    return r.stdout.decode('utf-8')

def app_code(src_dir: str, plain=False):
    """(code, its packed tables as [(name, JSON bytes)], number of files). The code: third-party code in vendor/ first (unchanged copies, each with
    its license), then src/ in file-name order."""
    parts = sorted(glob.glob(os.path.join(src_dir, 'vendor', '*.js'))) + sorted(glob.glob(os.path.join(src_dir, 'src', '*.js')))
    out, raws = [], []
    for p in parts:
        text = open(p, encoding='utf-8').read()
        if not plain and os.path.basename(p) in DATA_MODULES:
            own = _consts(p); tables = [(name, compact(value)) for name, value in own.items() if name not in AT_START]; raws += tables
            text = f'packedConsts({json.dumps([name for name, _ in tables])});' + ''.join(f'\nconst {n} = {compact(own[n]).decode("utf-8")};' for n in own if n in AT_START)
        out.append(f'/* ==== {os.path.relpath(p, src_dir)} ==== */\n{text}')
    if plain: return '\n'.join(['"use strict";'] + out), raws, len(parts)
    r = subprocess.run(['node', os.path.join(HERE, 'split_app.js')], input=json.dumps(out).encode('ascii'), capture_output=True)
    if r.returncode: sys.exit('split_app.js:\n' + r.stderr.decode()[-1500:])
    with ThreadPoolExecutor(os.cpu_count() or 2) as pool: return NEXT_SCRIPT.join(pool.map(minify, json.loads(r.stdout))), raws, len(parts)

# ---------- homebrew ----------
def homebrew(src_dir):
    """The homebrew block: homebrew.json, and with it the character profiles of gambit-characters.json as "characters". That file may be
    missing (an edition without them): then the page has no character menu."""
    read = lambda n: json.load(open(os.path.join(src_dir, n), encoding='utf-8'))
    hb = read('homebrew.json')
    if os.path.exists(os.path.join(src_dir, 'gambit-characters.json')): hb['characters'] = read('gambit-characters.json')
    return compact(hb).decode('utf-8')

# ---------- build guides ----------
GUIDE_CHUNK = 256 * 1024  # raw bytes of build guides per block

def build_guides(src_dir: str, blocks) -> str:
    """build-guides.json (made by build-guides/compile.py; may be missing) added to `blocks` as pack-bgN, about
    GUIDE_CHUNK bytes each. Returns their index, a block too: { at: { key: [block, place] }, comp: the companion guides of companion-guides.json,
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
    blocks.add([(f'bg{i}', b) for i, b in enumerate(done)], 'builds', 1024 * 1024)
    blocks.add([('buildguides', compact({'at': at, **({'comp': comp, 'foe': creatures['foe']} if comp else {})}))])

def ascii_page(template: str) -> str:
    """template.html without the comments in its styles, and with its few signs beyond ASCII written as styles (\25be), scripts (\u25be) and markup (&#x25be;) want them."""
    def part(m):
        if m[1] == 'script': return plain_ascii(m[0])
        if m[1]: m = [re.sub(r'\s*\n\s*', '\n', re.sub(r'/\*.*?\*/', '', m[0], flags=re.S)), m[1]]
        return re.sub('[^\x00-\x7f]', lambda c: f'\\{ord(c[0]):x} ' if m[1] else f'&#x{ord(c[0]):x};', m[0])
    return re.sub(r'<(style|script)\b.*?</\1>|(?:(?!<style\b|<script\b).)+', part, template, flags=re.S)

def fill(template: str, values: dict) -> str:
    """Put each value in place of its placeholder (/*__NAME__*/ or <!--__NAME__-->), in one pass over the template, so
    text that is put in is never searched again."""
    return re.sub(r'/\*__([A-Z_]+)__\*/|<!--__([A-Z_]+)__-->', lambda m: values[m.group(1) or m.group(2)], template)
