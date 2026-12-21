import re, json, sys
t = open(sys.argv[1], encoding='utf-8').read()
out = []
for rid in range(40, 53):
    m = re.search(r'R00%d\s+(?:status|DESIGNATED).*?Flags: [^\n]*\n(.*?)EVIDENCE / DISCORD SOURCE' % rid, t, re.S)
    if not m: print("miss", rid); continue
    body = m.group(1)
    lines = [l.strip() for l in body.split('\n')]
    lines = [l for l in lines if l and not l.startswith('The Gambit · Home Rules') and l != '---']
    title = lines[0]
    text = '\n'.join(lines[1:])
    # split sections
    text = re.sub(r'\n-{2,}', '\n', text)
    sec = re.split(r'\n(Ability|ability|Hero Points|Hero points|hero points|Typical magic appearance:|typical magic appearance:)(?:\n|(?<=:) )', '\n' + text)
    intro = sec[0].strip(); parts = {}
    for i in range(1, len(sec), 2): parts[sec[i].lower().rstrip(':')] = sec[i+1].strip()
    out.append(dict(rid='R00%d' % rid, n=title, intro=intro, **parts))
json.dump(out, open(sys.argv[2], 'w'), indent=1, ensure_ascii=False)
for o in out: print(o['rid'], o['n'], list(o.keys()))
