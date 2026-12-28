#!/usr/bin/env python3
"""Guides of a character's builds: character-guides/*.txt + numbers.json -> records at the end of build-guides.json.

Usage: python3 -I tools/character_guides.py          (in the source folder; then splice)
The builds are those of "plan" in gambit-characters.json; one text file per build, named after the build's id. It is written like any
build guide (cls, pitch, how, setup, parts "@from-to | title" with take, why, play, math, items, weak, eitr, house, ask, simNote) and
starts with "= Character|Build name". Fields missing in a text come from _common.txt. Text placeholders: {{caught.12}} is the number of
this build at 12th level in numbers.json, {{gardener:caught.12}} that of another build; SHORT below has the short names.
The parts cover the levels from the plan's first one to 20. Running it again replaces the records."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DIR = os.path.join(ROOT, 'character-guides')
PAIRS, LISTS, ONE = {'setup', 'math', 'items'}, {'weak', 'ask', 'how'}, {'cls', 'pitch', 'house', 'eitr', 'simNote'}
SHORT = {'ca': 'caught', 'on': 'once', 'ch': 'charge', 'la': 'later', 'f': 'fourWin', 'h': 'fourHurt', 'r': 'fourRounds', 'dz': 'fourDazed', 'dpr': 'fourDamage',
         'b': 'bossWin', 'bh': 'bossHurt', 'p': 'pairWin', 'hpf': 'hp'}
GROUPS = [['', 1], ['You', 3], ['The cat', 2], ['Four monsters', 2], ['A strong one', 2]]
HEAD = ['Level', 'Entangle DC', 'Crowd caught', 'Stealth', 'Charge', 'Later rounds', 'Won', 'Cat loses', 'Won', 'Cat loses']
def read(path, num, me, bad):
    g, part = {}, None
    def fill(m):
        who, key, lv = m[1] or me, SHORT.get(m[2], m[2]), m[3]
        try: v = num[who][lv][key]
        except KeyError: bad.append(f'{path}: no number {m[0]}'); return '?'
        return f'+{v}' if key == 'ride' else str(v)
    for no, line in enumerate(open(path, encoding='utf-8'), 1):
        line = re.sub(r'\{\{(?:(\w+):)?(\w+)\.(\d+)\}\}', fill, line.rstrip())
        if not line or line.startswith('#'): continue
        if line.startswith('= '): g.update(key=line[2:].strip(), parts=[]); continue
        if line.startswith('@'):
            span, title = [x.strip() for x in line[1:].split('|', 1)]; a, _, b = span.partition('-'); part = {'from': int(a), 'to': int(b or a), 't': title}; g['parts'].append(part); continue
        k, _, v = line.partition(':'); v = v.strip()
        if k == 'take' and part: lv, text = v.split('|', 1); part.setdefault('take', []).append([int(lv), text.strip()])
        elif k in ('why', 'play') and part: part[k] = v
        elif k in PAIRS: g.setdefault(k, []).append([x.strip() for x in v.split('|', 1)])
        elif k in LISTS: g.setdefault(k, []).append(v)
        elif k in ONE: g[k] = v
        else: bad.append(f'{path}:{no}: unknown field {k!r}')
    return g
def table(levels):
    pct = lambda v: f'{v}%'
    return {'groups': GROUPS, 'head': HEAD, 'rows': [[int(L), n['dc'], pct(n['caught']), f"+{n['stealth']}", n['charge'], n['later'], pct(n['fourWin']), pct(n['fourHurt']), pct(n['bossWin']), pct(n['bossHurt'])] for L, n in levels.items()]}
def main():
    load = lambda p: json.load(open(p, encoding='utf-8'))
    num, bad, done = load(os.path.join(DIR, 'numbers.json')), [], []
    for who in load(os.path.join(ROOT, 'gambit-characters.json'))['characters']:
        for b in who.get('plan', {}).get('builds', []):
            path = os.path.join(DIR, b['id'] + '.txt')
            if not os.path.exists(path): bad.append(f"{who['name']}: no guide for {b['n']}"); continue
            g = {**read(os.path.join(DIR, '_common.txt'), num, b['id'], bad), **read(path, num, b['id'], bad), 'styles': [], 'table': table(num[b['id']])}
            if g['key'] != f"{who['name']}|{b['n']}": bad.append(f"{path}: the key must be {who['name']}|{b['n']}")
            if [x for p in g['parts'] for x in range(p['from'], p['to'] + 1)] != [int(x) for x in num[b['id']]]: bad.append(path + ': the parts must cover every level of the numbers once')
            bad += [f'{path}: no {need}' for need in ('cls', 'pitch', 'how', 'setup', 'math', 'items', 'weak', 'eitr', 'house', 'ask', 'simNote') if not g.get(need)]; done.append(g)
    if bad: sys.exit('\n'.join(bad))
    out = os.path.join(ROOT, 'build-guides.json'); old = load(out); mine = {g['key'].split('|')[0] + '|' for g in done}
    guides = [g for g in (old['guides'] if isinstance(old, dict) else old) if not g['key'].startswith(tuple(mine))] + done
    if isinstance(old, dict): old['guides'] = guides
    else: old = guides
    with open(out, 'w', encoding='utf-8') as f: json.dump(old, f, ensure_ascii=False, separators=(',', ':'))
    print(len(done), 'character guides')
if __name__ == '__main__': main()
