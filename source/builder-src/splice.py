"""Rebuild a page from an existing built page: swap in the app code (vendor/ + src/ as assemble.py does), the
template's head/header and its end (boot script), the built-in homebrew packs (homebrew.json) and the build guides (build-guides.json); keep the page's
packed data (rules data and pack-N blocks). Usage: splice.py <old.html> <source dir> <new.html>
The old page must use the same packing as this source (b7, from assemble.py of v0.19 on); for an older page, rebuild
with assemble.py instead (recover data.json from it first if needed)."""
import sys, os
old, src, out = sys.argv[1:4]
sys.path.insert(0, os.path.abspath(src)); import pack_lib as P
h = open(old, encoding='utf-8').read()
t = open(os.path.join(src, 'template.html'), encoding='utf-8').read()
if f'<script id="data" type="{P.GZ_TYPE}">' not in h and '<script id="data" type="application/json">' not in h:
    sys.exit('This page uses an older packing: rebuild it with assemble.py instead.')
plain = '<script id="data" type="application/json">' in h
a, nparts = P.app_code(src); hb = open(os.path.join(src, 'homebrew.json'), encoding='utf-8').read()
if plain: hb, hbtype, a, atype = hb.replace('</', '<\\/'), 'application/json', '\n' + a.replace('</script', '<\\/script') + '\n', 'text/plain'
else: hb, hbtype, a, atype = P.gz_b7(hb), P.GZ_TYPE, P.gz_b7(a), P.GZ_TYPE
# head + header: everything in the template before the data block replaces the same span in the page;
# end: everything from the homebrew block on (homebrew, app, boot script) comes from the template
k = t.index('<script id="data"'); kk = h.index('<script id="data"')
e = t.index('<script id="homebrew"'); ee = h.index('<script id="homebrew"')
tail = P.fill(t[e:], {'HOMEBREW_TYPE': hbtype, 'HOMEBREW': hb, 'BUILDGUIDES': P.build_guides(src), 'APP_TYPE': atype, 'APP': a})
h = t[:k] + h[kk:ee] + tail
open(out, 'w', encoding='utf-8', newline='\n').write(h); print(len(h.encode('utf-8')), 'bytes', nparts, 'files')
