"""Writes src/26-feat-ranks-data.js, the ranking of every feat, from the data of the Ultimate Feat Guide.
Usage: python3 -I tools/feat_ranks.py <feat-ranks.json> <source dir> <feats of the page, JSON: {"f": [[name, rules text], ...]}>

FEAT_RANKS = { feats, mythic, eitr: tables; eitrStars: { name: stars with The Elephant in the Room, 0 removed }; notes: { name: why } }
A table is { names: best first, one a line; stars: a digit each; cls: { class: a digit each, 0 = a class that can't normally take it } }.
notes: only what the guide says itself. Where it just repeats the rules text, the page has that already.
FEAT_WORDS = keywords for the search, a line for each name of feats.
The third argument is what the page calls its feats and their texts: in the browser console of a builder page,
JSON.stringify({ f: D.feats.map(f => [f.n, f.text]) })."""
import json, re, sys
ranks, out, page = sys.argv[1:4]
d = json.load(open(ranks, encoding='utf-8')); texts = {n.lower(): t or '' for n, t in json.load(open(page, encoding='utf-8'))['f']}
classes = sorted({c for f in d['feats'].values() for c in f['cls']})

def table(feats):
    rows = sorted(feats.items(), key=lambda x: x[1]['rank'])
    return {'names': '\n'.join(n for n, _ in rows), 'stars': ''.join(str(f['stars']) for _, f in rows),
            'cls': {c: ''.join(str(f['cls'].get(c, 0)) for _, f in rows) for c in classes}}

plain = lambda s: re.sub('[^a-z0-9]', '', s.lower())
notes = {n: f['note'] for n, f in d['feats'].items() if f['note'] and plain(f['note'])[:30] not in plain(texts.get(n.lower(), ''))}
eitr = {n: 0 if e.get('removed') else e['stars'] for n, f in d['feats'].items() if (e := f.get('eitr')) and ('stars' in e or e.get('removed'))}
# the stars, the styles' names and the feat's own name are searched anyway
words = lambda n, f: ', '.join(k for k in f['kw'] if not re.fullmatch(r'\d star', k) and k not in n.lower())
by_rank = sorted(d['feats'].items(), key=lambda x: x[1]['rank'])
out_file = out + '/src/26-feat-ranks-data.js'
js = lambda v: json.dumps(v, ensure_ascii=True, separators=(',', ':'))
with open(out_file, 'w', encoding='ascii', newline='\n') as f:
    f.write("/* The ranks of 26-feat-ranks.js. Written by tools/feat_ranks.py, which explains the fields; don't edit by hand. Plain data only (DATA_MODULES in pack_lib.py). */\n")
    f.write('const FEAT_RANKS = ' + js({'feats': table(d['feats']), 'mythic': table(d['mythic']), 'eitr': table(d['eitrOnly']), 'eitrStars': eitr, 'notes': notes}) + ';\n')
    f.write('const FEAT_WORDS = ' + js('\n'.join(words(n, f) for n, f in by_rank)) + ';\n')
print(len(d['feats']), 'feats,', len(d['mythic']), 'mythic,', len(d['eitrOnly']), 'only with EitR,', len(eitr), 'other stars there,', len(notes), 'notes')
