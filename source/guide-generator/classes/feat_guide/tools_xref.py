"""Make data/class-tome-feats.json from the class tome .json files (latest version of each base-class tome).

    python3 -I tools_xref.py /mnt/project-files/class-guides/output data/class-tome-feats.json

Keeps, per tome, the feats it rates 5 and 4 (in its own order) and the tome's title and version.
"""
import glob, json, os, re, sys

SKIP = re.compile(r'^(minmax|mythic|prestige|feat-guide|magic-item)')   # not class tomes (the Feat Guide itself, the Magic Item Guide)


def ver(p):
    m = re.search(r' v(\d+)\.(\d+)', p)
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


def main(src, out):
    res = []
    for d in sorted(os.listdir(src)):
        if SKIP.match(d): continue
        js = [j for j in glob.glob(os.path.join(src, d, '*.json')) if 'report' not in j]
        if not js: continue
        j = max(js, key=ver)
        with open(j, encoding='utf-8') as fh:
            data = json.load(fh)
        feats = {5: [], 4: []}
        for k, r in data.get('ratings', {}).items():
            if k.startswith('feat:') and r.get('rating') in feats:
                feats[r['rating']].append(k[5:])
        res.append({'tome': data.get('title', d), 'file': os.path.basename(j), 'classes': data.get('classes', []),
                    'five': feats[5], 'four': feats[4]})
    with open(out, 'w', encoding='utf-8') as fh:
        json.dump(res, fh, indent=1, ensure_ascii=False)
    print(len(res), 'tomes')


if __name__ == '__main__':
    main(*sys.argv[1:3])
