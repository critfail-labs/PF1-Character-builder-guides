#!/usr/bin/env python3
"""Companion guides: companion-guides/*.txt (and the number table beside each, *.json) -> companion-guides.json for the page.

Usage: python3 -I tools/companion_guides.py          (in the source folder; then splice)
One text file = one guide with one or more ready builds. It is written like a build guide (FORMAT.md of the build guides: cls, pitch,
how, setup, parts "@from-to | title" with take, why, play, math, items, weak, eitr, house, ask, simNote) with these fields besides:
  = key|Title        key: "companion" for animals, the kind for others ("eidolon|The Claw Storm")
  kind:              animal (left out), or another creature that has a row in GUIDE_KINDS (75-companion-guides.js)
  for:               classes it is written for, "Ranger, Hunter" (left out: every class that has such a creature)
  role:              the heading it stands under in the drop-down: "Damage", "Holding and tripping"...
  profile:           id in gambit-characters.json: only shown while that character is picked
  cast: from-to | when | spells       what the card says to cast; the levels are those of the class in "for", without it the creature's
                     before the first "build:" for all builds, after one for that build only
  build: name | creature | one line   starts a build; the lines below belong to it until the next "build:" or part. Levels: the creature's
    feat: level | name [| name with The Elephant in the Room]        raise: level | ability        tricks: ...
    arch: name, name                   its archetypes
    pick: level | field | value        anything else its kind understands (evolutions, bloodline...), kept as [level, field, value]
  companion: name    short for a guide with one build: its creature; feat, raise and tricks then stand on their own
The table: { groups: [[title, columns]], head: [column], rows: [[...]], foe: { level: [armor class, hit points] } }; foe may be left out,
then companion-guides/foe.json counts, the usual monster of every level."""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAIRS, LISTS, ONE = {'setup', 'math', 'items'}, {'weak', 'ask', 'how'}, {'cls', 'pitch', 'house', 'eitr', 'simNote', 'companion', 'profile', 'kind', 'role'}
levels = lambda span: [int(x) for x in (span.split('-') * 2)[:2]] if '-' in span else [int(span)] * 2
def new_build(name='', on='', say=''): return {'n': name, 'on': on, **({'say': say} if say else {}), 'feats': [], 'raises': {}, 'tricks': ''}
def covers(cast): return [x for a, b, w, _ in cast if not w.startswith('In the') for x in range(a, b + 1)] == list(range(1, 21))
def read(path):
    g = part = build = None; bad = []
    for no, line in enumerate(open(path, encoding='utf-8'), 1):
        line = line.rstrip()
        if not line or line.startswith('#'): continue
        if line.startswith('= '): g = {'key': line[2:].strip(), 'parts': [], 'styles': [], 'builds': [], 'cast': []}; continue
        if line.startswith('@'):
            span, title = [x.strip() for x in line[1:].split('|', 1)]; a, b = levels(span); part = {'from': a, 'to': b, 't': title}; g['parts'].append(part); build = None; continue
        k, _, v = line.partition(':'); v = v.strip(); cells = [x.strip() for x in v.split('|')]
        if k in ('feat', 'raise', 'tricks', 'arch', 'pick') and not build: build = new_build(); g['builds'].append(build)   # the short form
        try:
            if k == 'take': part.setdefault('take', []).append([int(cells[0]), v.split('|', 1)[1].strip()])
            elif k in ('why', 'play'): part[k] = v
            elif k == 'build': build = new_build(*cells); g['builds'].append(build)
            elif k == 'feat': build['feats'].append([int(cells[0]), *cells[1:3]])
            elif k == 'raise': build['raises'][str(int(cells[0]))] = cells[1]
            elif k == 'tricks': build['tricks'] = v
            elif k == 'arch': build['arch'] = [x.strip() for x in v.split(',')]
            elif k == 'pick': build.setdefault('picks', []).append([int(cells[0]), cells[1], cells[2]])
            elif k == 'cast': (build.setdefault('cast', []) if build and build['n'] else g['cast']).append([*levels(cells[0]), cells[1], cells[2]])
            elif k == 'for': g['for'] = [x.strip() for x in v.split(',')]
            elif k in PAIRS: g.setdefault(k, []).append(([x.strip() for x in re.split(r'\|(?![^\[]*\]\])', v, maxsplit=1)] + [''])[:2])
            elif k in LISTS: g.setdefault(k, []).append(v)
            elif k in ONE: g[k] = v
            else: bad.append(f'{path}:{no}: unknown field {k!r}')
        except (IndexError, ValueError, TypeError) as e: bad.append(f'{path}:{no}: {e}: {line[:80]}')
    table = path[:-4] + '.json'
    if os.path.exists(table): g['table'] = json.load(open(table, encoding='utf-8'))
    on = g.pop('companion', '')
    for b in g['builds']: b['n'] = b['n'] or g['key'].split('|')[1]; b['on'] = b['on'] or on
    if not g['builds'] or any(not b['on'] for b in g['builds']): bad.append(path + ': a build needs a creature')
    for need in ('how', 'math', 'eitr', 'simNote', 'table'): bad += [] if g.get(need) else [f'{path}: no {need}']
    if [x for p in g['parts'] for x in range(p['from'], p['to'] + 1)] != list(range(1, 21)): bad.append(path + ': the parts must cover 1 to 20 once')
    for b in g['builds']:
        if not covers(b.get('cast') or g['cast']): bad.append(f"{path}: cast of {b['n']} must cover 1 to 20 once")
    return g, bad
def main():
    done = [read(p) for p in sorted(glob.glob(os.path.join(ROOT, 'companion-guides', '*.txt')))]; bad = [x for _, b in done for x in b]
    if bad: sys.exit('\n'.join(bad))
    foe = json.load(open(os.path.join(ROOT, 'companion-guides', 'foe.json')))
    with open(os.path.join(ROOT, 'companion-guides.json'), 'w', encoding='utf-8') as f: json.dump({'foe': foe, 'guides': [g for g, _ in done]}, f, ensure_ascii=False, separators=(',', ':'))
    print(len(done), 'companion guides,', sum(len(g['builds']) for g, _ in done), 'builds')
if __name__ == '__main__': main()
