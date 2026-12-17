"""Build data/mythic-feats.json from the reference feat Markdown (feats/feats-*.md).

builder-ref has no mythic feats, so the mythic guides read this file instead.
Each record: n, base, kind (version|mythic-only), pre, benefit, src, url, cite (file:start-end).
Run: python3 -I tools_mythic_feats.py <Reference files folder> <out.json>
"""
import glob, json, os, re, sys

root, out = sys.argv[1], sys.argv[2]
recs = []
for path in sorted(glob.glob(os.path.join(root, 'feats', 'feats-*.md'))):
    lines = open(path, encoding='utf-8').read().split('\n')
    rel = 'feats/' + os.path.basename(path)
    heads = [(i, l) for i, l in enumerate(lines) if re.match(r'^#{2,3} ', l)]
    for k, (i, h) in enumerate(heads):
        end = heads[k + 1][0] if k + 1 < len(heads) else len(lines)
        body = '\n'.join(lines[i + 1:end])
        level = h.count('#', 0, 3)
        name = h.lstrip('#').strip()
        src = re.search(r'\*\*Source\*\* \[\*(.+?)\*\]', body)
        src = src.group(1) if src else ''
        if level == 3 and name.startswith('Mythic '):
            kind, base = 'version', None
            for j in range(k, -1, -1):
                if heads[j][1].startswith('## '):
                    base = re.sub(r'\s*\(.*\)$', '', heads[j][1][3:].strip()); break
        elif level == 2 and 'Mythic' in src:
            kind, base = 'mythic-only', None
        else:
            continue
        def field(lbl):
            m = re.search(r'\*\*' + lbl + r'\*\*:?\s*(.+?)(?:\n\s*\n|\nSource URL|$)', body, re.S)
            return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', m.group(1)).strip() if m else ''
        benefit = field('Benefit')
        m2 = re.search(r'\*\*Benefit\*\*:?\s*(.+?)(?:\nSource URL|\n---|$)', body, re.S)
        if m2:
            benefit = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', m2.group(1))
            benefit = re.sub(r'\s+', ' ', benefit).strip()
        url = re.search(r'Source URL: (\S+)', body)
        recs.append({'n': name, 'base': base, 'kind': kind, 'pre': field('Prerequisites?'),
                     'benefit': benefit, 'src': src, 'url': url.group(1) if url else '',
                     'cite': f'{rel}:{i + 1}-{end}'})
json.dump(recs, open(out, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(recs), sum(r['kind'] == 'version' for r in recs), sum(r['kind'] == 'mythic-only' for r in recs))
