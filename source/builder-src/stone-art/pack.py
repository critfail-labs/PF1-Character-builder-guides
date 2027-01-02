"""Packs the 3D renders into art.json, and writes ../src/71-stone-tints-data.js. Usage: python3 pack.py <folder with the renders> <slate.png>     (needs pillow, numpy; renders: render/rune.py)
The page carries only the purple stones (5 stars). The same render in another colour is the same picture with each colour changed into another, so the page paints
the other six itself (71-stone-paint.js), from a formula per colour that is fitted here to the real renders: 84 + 7 pictures become 12 + 1.
<folder>/stone1-<stars>-<kind>.png; stone<stars>.png without a rune (small, for the tally); stoneE.png: the empty ring."""
import base64, glob, io, json, os, re, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); BIG, SMALL, QUALITY = 212, 84, 84
def webp(a, q): b = io.BytesIO(); Image.fromarray(a).save(b, 'WEBP', quality=q, method=6); return b.getvalue()
def url(raw): return 'url(data:image/webp;base64,%s)' % base64.b64encode(raw).decode()
def load(p, h): im = Image.open(p).convert('RGBA'); return np.asarray(im.resize((round(im.width * h / im.height), h), Image.LANCZOS))
def terms(rgb):
    """The 20 terms of a cubic in red, green and blue (0 to 1); the same order in tint() of 71-stone-paint.js."""
    r, g, b = rgb.T.astype(float) / 255; one = np.ones_like(r)
    return np.stack([one, r, g, b, r*r, g*g, b*b, r*g, r*b, g*b, r*r*r, g*g*g, b*b*b, r*r*g, r*r*b, g*g*r, g*g*b, b*b*r, b*b*g, r*g*b], 1)
F = {m.groups(): p for p in glob.glob(f'{sys.argv[1]}/stone*.png') for m in [re.fullmatch(r'stone(?:1-)?([0-5FE])(?:-(\w+))?', os.path.basename(p)[:-4])] if m}
pics = {k: load(p, SMALL if k[1] is None and k[0] != 'E' else BIG) for k, p in F.items()}
raw = {k: webp(a, QUALITY) for k, a in pics.items() if k[0] in '5E'}; art = {'stones': {'g' + s + ('-' + kind if kind else ''): url(raw[s, kind]) for s, kind in sorted(raw, key=str)}}
seen = {kind: np.asarray(Image.open(io.BytesIO(raw['5', kind])).convert('RGBA')) for s, kind in raw if s == '5' and kind}; tints = {}
for s in '43210F':
    pairs = [(a[m][:, :3], pics[s, kind][m][:, :3]) for kind, a in seen.items() if (s, kind) in pics for m in [(a[..., 3] > 128) & (pics[s, kind][..., 3] > 128)]]
    X, Y = np.concatenate([x for x, _ in pairs]), np.concatenate([y for _, y in pairs]); c = np.linalg.lstsq(terms(X), Y, rcond=None)[0]; off = np.abs((terms(X) @ c).clip(0, 255) - Y).max(1)
    tints[s] = [int(round(v)) for v in c.T.ravel()]; print(s, 'off by %.1f of 255, 1%% by more than %d' % (off.mean(), np.percentile(off, 99)))
a = np.asarray(Image.open(sys.argv[2]).convert('RGB')).astype(float) * 1.1; k = 160  # the wall, made to repeat without a seam
for ax in (0, 1):
    a = np.moveaxis(a, ax, 0); w = np.linspace(0, 1, k)[:, None, None]; w = w * w * (3 - 2 * w); a = np.moveaxis(np.concatenate([a[:k] * w + a[-k:] * (1 - w), a[k:-k]]), 0, ax)
art['slate'] = url(webp(np.asarray(Image.fromarray(a.clip(0, 255).astype('uint8')).resize((640, 640), Image.LANCZOS)), 55))
json.dump(art, open(os.path.join(HERE, 'art.json'), 'w'))
open(os.path.join(HERE, '..', 'src', '71-stone-tints-data.js'), 'w').write('/* How the purple stones are turned into the other colours (71-stone-paint.js): 3 x 20 numbers per colour, for red, green and blue. Written by stone-art/pack.py; don\'t edit. Plain data only (DATA_MODULES in pack_lib.py). */\nconst STONE_TINTS = ' + json.dumps(tints, separators=(',', ':')) + ';\n')
print({k: len(v) for k, v in art.items()}, os.path.getsize(os.path.join(HERE, 'art.json')), 'bytes')
