"""Extract a community guide's ratings into a small json the class package can load.

Community guides are fan opinions; the tomes show them in small grey text beside their own ratings
(Guide.community_sources). Nothing here is rules text.

Formats:
  slash   "(4/5) Name" or "(5/5) [Lv1] Name": Iluzry-style.            -> "4/5"
  stars   "Name (\\*\\*\\*)" or "Name: \\*\\*\\*": N. Jolly / Treantmonk.  -> "3/5" with a max, else "3 stars"
  colour  "Name **[Blue]**:" or "Name: **[Blue]**": colour legends.     -> "Blue" (an N. Jolly "[\\*\\*]" prefix is dropped)
Run: python3 -I tools_community.py <format> <guide.md> <out.json> [stars max, when the guide's legend gives one]
The first rating of a name wins (later ones are usually sub-options in archetype sections).
"""
import json, re, sys

fmt, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
STARS_MAX = sys.argv[4] if len(sys.argv) > 4 else ''
LINK = re.compile(r'\[([^\]]+)\]\([^)]*\)')


def clean(name):
    name = LINK.sub(r'\1', name)
    name = re.sub(r'\*\*\[[A-Za-z ]+\]\*\*', '', name)
    name = re.sub(r'[✰*_`]', '', name).strip(' -:–—\\')
    name = re.sub(r'\s+', ' ', name)
    name = re.sub(r'\s*\[[^\]]*$', '', name.lstrip('['))   # "[Death Druid [Caster/Combat]" -> "Death Druid"
    return name


ratings = {}
for line in open(src, encoding='utf-8'):
    line = LINK.sub(r'\1', line.strip().lstrip('-|').strip())
    line = re.sub(r'^\[(?:\\\*)+\]\s*', '', line)   # Nightbringer: "[\*\*\*] Name **[Green]**" (N. Jolly star prefix)
    m = None
    if fmt == 'slash':
        m = re.match(r'\((\d(?:\.\d)?)/5\)\s*(?:\[Lv ?\d+\]\s*)?(.+?)(?:\s*\[[^\]]*\](?!\()|:|\s\*\*\[|$)', line)
        if m: val, name = m.group(1), m.group(2)
    elif fmt == 'stars':
        m = re.match(r'([A-Z][^:(*]{1,60}?)\s*(?::\s*|\()((?:\\\*){1,5})\)?', line)
        if m: name, val = m.group(1), str(m.group(2).count('*'))
        if m and re.match(r'^\d+(st|nd|rd|th) ', name): m = None
    elif fmt == 'colour':
        m = re.match(r'([A-Z][^:*]{1,60}?):?\s*\*\*\[(Red|Orange|Green|Blue|Purple|Pink)\]\*\*', line)
        if m: name, val = m.group(1), m.group(2)
    if not m: continue
    name = clean(name)
    if not name or len(name) > 60: continue
    if fmt == 'slash': val = ('5' if val.startswith('5.9') else val) + '/5'
    elif fmt == 'stars': val += f'/{STARS_MAX}' if STARS_MAX else (' star' if val == '1' else ' stars')
    ratings.setdefault(name.lower(), val)
json.dump(ratings, open(out, 'w', encoding='utf-8'), indent=0, ensure_ascii=False, sort_keys=True)
print(len(ratings), 'ratings ->', out)
