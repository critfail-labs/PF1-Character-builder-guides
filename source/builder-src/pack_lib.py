"""Packing helpers shared by assemble.py and splice.py.

Text encoding ("b7"): compressed bytes are stored in the page as text holding 7 bits per character, which is denser
than base64 (6 bits per character). A character below 128 holds 7 bits. Three 7-bit values can't appear raw inside a
<script> block (NUL, CR, which the HTML parser rewrites, and '<', which could end the block), so each of those is written
as one character from 128 up (two bytes in UTF-8) that also carries the next 7 bits. The page's decoder is unpackText()
in the boot script at the end of template.html; keep the two in step.
"""
import gzip, zlib

ILLEGAL = (0, 13, 60)  # NUL, CR, '<'
_BAD = {g: k for k, g in enumerate(ILLEGAL)}

def b7(data: bytes) -> str:
    groups = bytearray(); acc = bits = 0
    for byte in data:
        acc = (acc << 8) | byte; bits += 8
        while bits >= 7:
            bits -= 7; groups.append((acc >> bits) & 127)
        acc &= (1 << bits) - 1
    if bits: groups.append((acc << (7 - bits)) & 127)
    out = []; i = 0; n = len(groups)
    while i < n:
        g = groups[i]; k = _BAD.get(g)
        if k is None: out.append(chr(g)); i += 1
        elif i + 1 < n: out.append(chr(128 + k * 128 + groups[i + 1])); i += 2
        else: out.append(chr(128 + (k + 3) * 128)); i += 1   # a bad value with nothing after it
    return ''.join(out)

def unb7(s: str) -> bytes:
    """Python twin of the page's unpackText(), for checks."""
    out = bytearray(); acc = bits = 0
    def put(g):
        nonlocal acc, bits
        acc = (acc << 7) | g; bits += 7
        if bits >= 8: bits -= 8; out.append((acc >> bits) & 255); acc &= (1 << bits) - 1
    for ch in s:
        c = ord(ch)
        if c < 128: put(c)
        else:
            k, h = divmod(c - 128, 128)
            if k < 3: put(ILLEGAL[k]); put(h)
            else: put(ILLEGAL[k - 3])
    return bytes(out)

def deflate_raw(data: bytes) -> bytes:
    c = zlib.compressobj(9, zlib.DEFLATED, -15)  # raw DEFLATE, as inflateRaw (vendor/tiny-inflate.js) expects
    return c.compress(data) + c.flush()

def gz_b7(text: str) -> str:
    return b7(gzip.compress(text.encode('utf-8'), 9, mtime=0))

GZ_TYPE = 'application/gzip-b7'      # gzip, then b7: unpacked by the boot script (data, built-in homebrew, app code)
PACK_TYPE = 'application/deflate-b7' # raw DEFLATE, then b7: <script id="pack-N">, unpacked on demand by unpackBlock()

def app_code(src_dir: str) -> str:
    """App code: third-party code in vendor/ first (unchanged copies, each with its license), then src/ in file-name order."""
    import glob, os
    parts = sorted(glob.glob(os.path.join(src_dir, 'vendor', '*.js'))) + sorted(glob.glob(os.path.join(src_dir, 'src', '*.js')))
    a = '"use strict";\n' + '\n'.join(f'/* ==== {os.path.relpath(p, src_dir)} ==== */\n' + open(p, encoding='utf-8').read() for p in parts)
    return a, len(parts)

def script(id_, type_, body):
    return f'<script id="{id_}" type="{type_}">{body}</script>'

def homebrew(src_dir: str) -> str:
    """The homebrew block: homebrew.json, and with it the character profiles of gambit-characters.json as "characters". That file may be
    missing (an edition without them): then the page has no character menu."""
    import json, os
    hb = open(os.path.join(src_dir, 'homebrew.json'), encoding='utf-8').read(); path = os.path.join(src_dir, 'gambit-characters.json')
    if not os.path.exists(path): return hb
    return json.dumps(dict(json.loads(hb), characters=json.load(open(path, encoding='utf-8'))), ensure_ascii=False)

GUIDE_CHUNK = 256 * 1024  # raw bytes of build guides per block

def build_guides(src_dir: str) -> str:
    """build-guides.json (made by build-guides/compile.py; may be missing) as blocks <script id="pack-bgN"> of about
    GUIDE_CHUNK bytes, before them their index: { size: [bytes of each block], at: { key: [block, place] } }. The page
    unpacks a block when one of its guides is opened (53-build-guides.js)."""
    import json, os, unnamed
    path = os.path.join(src_dir, 'build-guides.json')
    if not os.path.exists(path): return ''
    raw = open(path, encoding='utf-8').read(); named = unnamed.left(raw)
    if named: raise SystemExit('Names of gods are left in build-guides.json: ' + ', '.join(named))
    blocks, cur, size, at = [], [], 0, {}
    for g in json.loads(raw):
        r = json.dumps(g, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
        if cur and size + len(r) > GUIDE_CHUNK: blocks.append(cur); cur, size = [], 0
        if g['key'] in at: raise SystemExit('Two build guides for ' + g['key'])
        at[g['key']] = [len(blocks), len(cur)]; cur.append(r); size += len(r)
    if cur: blocks.append(cur)
    blocks = [b'[' + b','.join(b) + b']' for b in blocks]
    index = json.dumps({'size': [len(b) for b in blocks], 'at': at}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return '\n'.join([script('buildguides', 'application/json', index)] + [script(f'pack-bg{i}', PACK_TYPE, b7(deflate_raw(b))) for i, b in enumerate(blocks)])

def fill(template: str, values: dict) -> str:
    """Put each value in place of its placeholder (/*__NAME__*/ or <!--__NAME__-->), in one pass over the template, so
    text that is put in is never searched again."""
    import re
    return re.sub(r'/\*__([A-Z_]+)__\*/|<!--__([A-Z_]+)__-->', lambda m: values[m.group(1) or m.group(2)], template)
