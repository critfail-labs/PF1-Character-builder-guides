"""Build the single-file page: template.html + data.json + homebrew.json + gambit-characters.json + src/*.js (in file-name order).

Usage: python3 assemble.py "<output.html>" [--plain]     (needs node, for esbuild)

How the page is packed, to keep the file small and quick to open:
  - What the start needs (rules data and the guide index, the built-in homebrew packs, the app code) is gzip-compressed into
    <script id="data">, <script id="homebrew"> and <script id="app">, unpacked by the boot script at the end of template.html.
  - Everything else is packed in blocks that are unpacked when something in them is first used, with LZMA: the details of each
    guide, the long texts (page_data.py), the build guides, and the app's own large tables (DATA_MODULES in pack_lib.py).
  - The app code is shortened with esbuild: no comments or spare spaces. The source here stays as it is.
  - Compressed bytes are stored as "t125" text, 7 bits per character (pack_lib.py; decoder unpackText in template.html).
  --plain stores data.json, homebrew and the app as they are: bigger and slower, but readable for debugging.
"""
import json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import pack_lib as P, page_data

def build(D, src, out, plain=False):
    """Writes the page. D: the rules data (data.json); src: the folder with the source."""
    import unnamed  # no god of the setting may be named in the page; merged work that still does goes through tools/unname_source.py
    read = lambda f: open(os.path.join(src, f), encoding='utf-8').read()
    t, hb = read('template.html'), P.homebrew(src); code, _, _ = P.app_code(src, plain=True)
    named = [f"{what}: {', '.join(n)}" for what, n in [('template.html', unnamed.left(t)), ('src', unnamed.left(re.sub(r'(?m)^\s*(//|/?\*).*$', '', code))), ('homebrew.json', unnamed.left(hb)),
             ('data.json', unnamed.left(re.sub(r'"(?:u|guide)":(?:"[^"]*"|\[[^\]]*\])', '', P.compact(D).decode('utf-8'))))] if n]
    if named: sys.exit('Names of gods are left (run tools/unname_source.py, then build_data.py):\n' + '\n'.join(named))
    if plain:
        code, tables, n = P.app_code(src, plain=True); blocks = []; D = page_data.settle(D)
        v = {'DATA_TYPE': 'application/json', 'DATA': P.compact(D).decode('utf-8').replace('</', '<\\/').replace('\ufffd', '\\ufffd'), 'HOMEBREW_TYPE': 'application/json', 'HOMEBREW': hb.replace('</', '<\\/'),
             'APP_TYPE': 'text/plain', 'APP': '\n' + code.replace('</script', '<\\/script') + '\n'}
    else:
        code, tables, n = P.app_code(src); D, blocks = page_data.pack(D)
        v = {'DATA_TYPE': P.GZ_TYPE, 'DATA': P.gz(P.compact(D).decode('utf-8')), 'HOMEBREW_TYPE': P.GZ_TYPE, 'HOMEBREW': P.gz(json.dumps(json.loads(hb), ensure_ascii=False, separators=(',', ':'))), 'APP_TYPE': P.GZ_TYPE, 'APP': P.gz(code)}
    page = P.fill(t, {**v, 'BLOCKS': '\n'.join([*blocks, tables, P.build_guides(src)])})
    open(out, 'w', encoding='utf-8', newline='\n').write(page)
    print(len(page.encode('utf-8')), 'bytes;', n, 'source files;', page.count(P.PACK_TYPE), 'packed blocks')

if __name__ == '__main__':
    build(json.load(open(os.path.join(here, 'data.json'), encoding='utf-8')), here, next(x for x in sys.argv[1:] if not x.startswith('--')), '--plain' in sys.argv)
