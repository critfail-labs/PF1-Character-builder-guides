"""Puts lists of plan picks into src/54-plan-picks-data.js (format: src/54-plan-picks.js).
Usage: python3 plan_picks.py <src folder> <picks.json>...
A file: {"sets": {"wizard control": {"1": "Grease; Shield"}}, "workshop": {"The Pit Boss": {...}}, "<guide file>": {"<plan>": {...}}}.
A plan's entry takes the place of the one it had; {} takes it out. The rest stays as it is."""
import json, os, re, sys
src, files = sys.argv[1], sys.argv[2:]
target = os.path.join(src, '54-plan-picks-data.js')
js = lambda x: json.dumps(x, ensure_ascii=False)
def table(text, name):
    rows = re.search(r'const ' + name + r' = \{\n(.*?)^\};', text, re.S | re.M).group(1)
    return json.loads('{' + re.sub(r',\s*(?=[}\]])', '', rows.rstrip().rstrip(',')) + '}')
text = open(target, encoding='utf-8').read()
sets, picks = table(text, 'SPELL_SETS'), table(text, 'PLAN_PICKS')
owner, twice = {}, []
for f in files:
    for source, rows in json.load(open(f, encoding='utf-8')).items():
        for name, entry in rows.items():
            if (source, name) in owner and owner[source, name][1] != entry: twice.append(f'{name} ({source}): {owner[source, name][0]} and {f}')
            owner[source, name] = (f, entry); (sets if source == 'sets' else picks.setdefault(source, {}))[name] = entry
if twice: sys.exit('Two lists say different things:\n' + '\n'.join(twice))
with open(target, 'w', encoding='utf-8', newline='\n') as o:
    o.write('/* Written by tools/plan_picks.py; the format is explained in 54-plan-picks.js. */\nconst SPELL_SETS = {\n')
    for n in sorted(sets):
        if sets[n]: o.write(f'  {js(n)}: {js(sets[n])},\n')
    o.write('};\nconst PLAN_PICKS = {\n')
    for source in sorted(picks, key=lambda s: (s != 'workshop', s)):
        rows = {n: e for n, e in picks[source].items() if e}
        if rows: o.write(f'  {js(source)}: {{\n' + ''.join(f'    {js(n)}: {js(e)},\n' for n, e in sorted(rows.items())) + '  },\n')
    o.write('};\n')
print(sum(1 for r in picks.values() for e in r.values() if e), 'plans,', sum(1 for s in sets.values() if s), 'spell sets')
