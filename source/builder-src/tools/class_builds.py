"""Writes src/53-class-builds-data.js from the class threads' lists.
Usage: python3 class_builds.py <class-builds folder with group-*/> <src folder>
Reads group-*/final.json (format: FORMAT.md there) and group-*/plan-fixes.json ({guide file: {plan: {levels, build, say}}}).
leave-out.json in the folder ({name: why}): builds the builder can't make as planned yet; they stay off the lists."""
import glob, json, os, sys
folder, src = sys.argv[1:3]
lists, fixes, LEVELS = {}, {}, ('5', '8', '12', '16', '20')  # RANK_LEVELS in 52-play-styles.js
leave = os.path.join(folder, 'leave-out.json'); LEAVE = json.load(open(leave, encoding='utf-8')) if os.path.exists(leave) else {}
for f in sorted(glob.glob(os.path.join(folder, 'group-*', 'final.json'))):
    for cls, rows in json.load(open(f, encoding='utf-8')).items():
        out = []
        for r in sorted((r for r in rows if r['name'] not in LEAVE), key=lambda r: (r['mix'] != 'strong', -(r.get('score') or 0))):
            b = {'n': r['name'], 'from': r['from'], 'mix': r['mix'], 'why': r.get('why') or '', 'score': r['score'], 'ranks': [r['ranks'][k] for k in LEVELS]}
            if r.get('race'): b['race'] = r['race']
            for t in filter(None, (r.get('tune') or '').split(';')):
                if t == 'sharp': b['sharp'] = True
                elif t.startswith('w='): b['w'] = t[2:]
            out.append(b)
        lists[cls] = out
for f in sorted(glob.glob(os.path.join(folder, 'group-*', 'plan-fixes.json'))):
    for guide, plans in json.load(open(f, encoding='utf-8')).items(): fixes.setdefault(guide, {}).update(plans)
js = lambda x: json.dumps(x, ensure_ascii=False)
with open(os.path.join(src, '53-class-builds-data.js'), 'w', encoding='utf-8') as o:
    o.write('/* Written by tools/class_builds.py; the format is explained in 53-class-builds.js. */\nconst CLASS_BUILDS = {\n')
    for cls in sorted(lists): o.write(f'  {js(cls)}: [\n' + ''.join(f'    {js(b)},\n' for b in lists[cls]) + '  ],\n')
    o.write('};\nconst PLAN_FIXES = {\n')
    for g in sorted(fixes): o.write(f'  {js(g)}: {{\n' + ''.join(f'    {js(n)}: {js(p)},\n' for n, p in fixes[g].items()) + '  },\n')
    o.write('};\n')
print(len(lists), 'classes,', sum(map(len, lists.values())), 'builds,', sum(map(len, fixes.values())), 'plans corrected')
