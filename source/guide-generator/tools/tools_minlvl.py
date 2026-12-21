"""Dev helper: earliest level a full-BAB fighter can take each feat, from its prerequisite text in builder-ref (BAB +N, fighter
level N, and prerequisite feats, recursively). Ability scores and skill ranks are printed, not counted, so check those by hand.
For a 3/4 or 1/2 BAB class add --bab 3/4 or --bab 1/2: a second column then gives the class level at which that class reaches the
BAB (fighter-level prerequisites are not converted). Run: python3 -I tools/tools_minlvl.py [--bab 3/4] 'Power Attack' 'Manyshot' ...
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from guidegen.ref import Ref
r = Ref('/mnt/project-files/builder-ref/folder')
CACHE = {}


def prereq(name):
    h = r.find('feat', name)
    if not h:
        return None, None
    t = r.text(h['cat'], h['idx'])
    body = re.sub(r'\s+', ' ', t.get('t', '') if isinstance(t, dict) else str(t))
    m = re.search(r'Prerequisites?:? (.*?)(?: Benefits?:| Benefit\(s\):)', body)
    return h['name'], (m.group(1) if m else '')


def lvl(name, depth=0):
    if name in CACHE:
        return CACHE[name]
    CACHE[name] = 0
    nm, pre = prereq(name)
    if nm is None:
        return None
    best, why = 0, []   # 0: no BAB or level requirement found
    for m in re.finditer(r'base attack bonus \+(\d+)', pre, re.I):
        best = max(best, int(m.group(1))); why.append(f'BAB+{m.group(1)}')
    for m in re.finditer(r'fighter level (\d+)|(\d+)(?:st|nd|rd|th)[- ]level fighter', pre, re.I):
        n = int(m.group(1) or m.group(2))
        best = max(best, n); why.append(f'ftr{n}')
    for part in re.split(r'[,;]| or ', pre):
        p = part.strip().rstrip('.')
        p = re.sub(r'^and ', '', p)
        p = re.sub(r'\s*\(.*?\)$', '', p)
        p = re.sub(r' with (the )?selected( ranged| melee)? (weapon|shield)$', '', p)
        if 2 < len(p) < 40 and p[0].isupper() and not re.match(r'(Str|Dex|Con|Int|Wis|Cha|Base|Character|Caster|Proficiency|Fighter)', p):
            sub = lvl(p, depth + 1)
            if sub:
                if sub > best:
                    why.append(f'{p}={sub}')
                best = max(best, sub)
    CACHE[name] = best
    return best


def class_level(bab, prog):
    """Lowest class level whose BAB reaches bab: full = L, 3/4 = floor(3L/4), 1/2 = floor(L/2)."""
    if prog == 'full' or bab <= 0:
        return max(bab, 1)
    num, den = {'3/4': (3, 4), '1/2': (1, 2)}[prog]
    level = 1
    while level * num // den < bab:
        level += 1
    return level


args = sys.argv[1:]
prog = 'full'
if args[:1] == ['--bab']:
    prog, args = args[1], args[2:]
    if prog not in ('3/4', '1/2'):
        sys.exit('--bab takes 3/4 or 1/2')
for name in args:
    CACHE.clear()
    nm, pre = prereq(name)
    if nm is None:
        print(f'MISSING {name}')
        continue
    n = lvl(name)
    extra = '' if prog == 'full' else f' -> {prog} BAB class level {class_level(n, prog):>2}'
    print(f'{max(n, 1):>2}{extra} {nm} | {pre[:160]}')
