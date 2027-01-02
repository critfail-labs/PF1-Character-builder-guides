"""Writes the look of the feat slots (fonts, pictures, stone-look.css) into template.html as <script type="text/plain" id="gemCss">, in place of an older one.
Usage: python3 -I stone-art/build_css.py     (pictures: art.json, made by pack.py from the 3D renders)"""
import base64, json, os, re
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(H, '..', 'template.html'); A = json.load(open(os.path.join(H, 'art.json')))
b64 = lambda f: base64.b64encode(open(os.path.join(H, f), 'rb').read()).decode()
fonts = ''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b64(f)}) format('woff2')}}\n" for n, w, f in [('Cinzel', 600, 'cinzel-600.woff2'), ('Alegreya SC', 500, 'alegreya-sc-500.woff2'), ('Alegreya Sans', 400, 'alegreya-sans-400.woff2'), ('Alegreya Sans', 700, 'alegreya-sans-700.woff2')])
art = '.gemf{--slate:%s}\n' % A['slate'] + ''.join('.gemf i.%s{background-image:%s}\n' % (k, v) for k, v in A['stones'].items())
tag = '<script type="text/plain" id="gemCss">' + fonts + art + open(os.path.join(H, 'stone-look.css'), encoding='utf-8').read() + '</script>\n'
t = re.sub(r'<script type="text/plain" id="gemCss">.*?</script>\n', '', open(T, encoding='utf-8').read(), flags=re.S); assert t.count('</head>') == 1
open(T, 'w', encoding='utf-8').write(t.replace('</head>', tag + '</head>'))
