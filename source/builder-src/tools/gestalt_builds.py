#!/usr/bin/env python3
"""Writes src/53-gestalt-data.js, the gestalt builds the builder suggests.
Usage: python3 tools/gestalt_builds.py <folder> <src>
  <folder>/group-*/new-builds.js   the plans, one array per group (the fields: 53-gestalt.js)
  <folder>/final.json              { build name: { mix, why, score, ranks, race } }, what is suggested, made by sim/gestalt_cut.py
Plans that are on no list go in only when --keep <old 53-gestalt-data.js> had them: characters made from them must still open."""
import glob, json, os, subprocess, sys
READ = "const s=require('fs').readFileSync(process.argv[1],'utf8');const v=process.argv[2]?require('vm').runInNewContext(s+';('+process.argv[2]+')'):require('vm').runInNewContext('('+s.slice(s.search(/^\\[/m),s.lastIndexOf(']')+1)+')');console.log(JSON.stringify(v))"
def read(path, name=''): return json.loads(subprocess.run(['node', '-e', READ, path] + ([name] if name else []), capture_output=True, text=True, check=True).stdout)
def main(folder, src, keep=None):
    rows, lst = {}, json.load(open(f'{folder}/final.json', encoding='utf-8'))
    old = read(keep, 'GESTALT_PLANS') if keep else []
    for path in sorted(glob.glob(f'{folder}/group-*/new-builds.js')):
        for w in read(path):
            if w['n'] in rows: sys.exit(f"two builds are called {w['n']}")
            rows[w['n']] = w
    own = {w['n'] for w in read(f'{src}/53-workshop-data.js', 'WORKSHOP')}
    if own & set(rows): sys.exit('names taken by a build of one class: ' + ', '.join(sorted(own & set(rows))))
    missing = [n for n in lst if n not in rows]
    if missing: sys.exit('on the list without a plan: ' + ', '.join(missing))
    plans = [rows[n] for n in sorted(lst)] + [rows.get(w['n'], w) for w in old if w['n'] not in lst]
    listed = [dict(n=n, **{k: v for k, v in b.items() if v not in (None, '')}) for n, b in sorted(lst.items(), key=lambda x: (x[1]['mix'] != 'strong', -x[1]['score']))]
    j = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
    with open(f'{src}/53-gestalt-data.js', 'w', encoding='utf-8') as f:
        f.write('/* Written by tools/gestalt_builds.py; what the fields mean: 53-gestalt.js. */\nconst GESTALT_PLANS = [\n' + ',\n'.join(map(j, plans)) + '\n];\nconst GESTALT_LIST = [\n' + ',\n'.join(map(j, listed)) + '\n];\n')
    print(len(plans), 'plans,', len(listed), 'suggested')
if __name__ == '__main__': main(sys.argv[1], sys.argv[2], sys.argv[sys.argv.index('--keep') + 1] if '--keep' in sys.argv else None)
