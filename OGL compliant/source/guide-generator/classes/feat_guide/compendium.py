"""Every Feat A to Z: the feats the build chapters do not rate, so that the guide covers every feat in builder-ref.

Each feat gets a rating and a one-line note:
- the rating is 2 (Situational) unless data/az-ratings.txt says otherwise ("R Name", one per line), raised to 4 or 3 when a
  class tome rates the feat Essential or Great for its class (data/class-tome-feats.json);
- the note is the start of the feat's Benefit text from builder-ref, plus what the class tomes say about it.
A feat name that several records share (Battle Cry, Inner Light, ...) is shown with its race or book in brackets and looked
up by record index ('#123', see prereq.find_feat).

Each letter opens with the feats of that letter that the build chapters rate, linked, so the A to Z is a complete lookup.
Chapters cover letter ranges so the Contents page jumps close to any name.
"""
import json, os, re
from collections import defaultdict

from guidegen.dsl import Entry
from .prereq import BOOK_CODE, full_pre

HERE = os.path.dirname(os.path.abspath(__file__))

# (first letter, last letter) per chapter: about 320-550 feats each
RANGES = [('A', 'B'), ('C', 'D'), ('E', 'G'), ('H', 'L'), ('M', 'R'), ('S', 'S'), ('T', 'Z')]   # 7 keeps the Contents on one page

RATING_WORD = {5: 'Essential', 4: 'Great'}

# Book codes printed after rules terms in the source text ("repositionAPG", "utility shotUC")
CLEAN = [
    (r'\s*\((?:see )?(?:the )?(?:MathFinder RPG |MathFinder Roleplaying Game )?[A-Z][^()]{2,60}? \d+(?:[–-]\d+)?\)', ''),  # (Ultimate Magic 17)
    (r'\s*\(see page \d+\)', ''), (r'\s*\(page \d+\)', ''),
    (r'\s+', ' '),
]


def benefit(ref, idx, limit=150):
    """The start of a feat's Benefit text, at most about `limit` characters, ending on a full sentence where possible."""
    t = ref.text('feats', idx)
    t = (t.get('t') if isinstance(t, dict) else str(t or '')) or ''
    t = re.split(r'\n(?:Combat Trick|Mythic|Normal|Special|Goal|Completion Benefit)\b|\n\|', t)[0]   # also stop at a table
    pre = re.search(r'Prerequisites?:\s*(.*)', t)
    b = None
    for m in re.finditer(r'\bBenefits?\s*(?:\([^)]*\))?\s*:\s*', t):
        b = t[m.end():]
        # skip a Benefit line that only repeats the Prerequisites line (Vampiric Animal Companion)
        if not (pre and b.split('\n')[0].strip() == pre.group(1).strip()): break
    if b is not None:
        pass
    else:   # no Benefit line: the flavour sentence under the source line
        lines = [x for x in t.split('\n') if x.strip() and not x.startswith('Source ') and not x.startswith('Prerequisite')]
        b = lines[0] if lines else ''
    b = BOOK_CODE.sub('', b)
    for a, r in CLEAN:
        b = re.sub(a, r, b)
    b = b.strip().replace('[[', '[').replace(']]', ']').replace('**', '*')
    b = re.sub(r'\s*\((?:see )?[^()]*\bbelow\b[^()]*\)', '', b)          # "(see below)": the list is not quoted here
    b = shorten(b, limit)
    if re.search(r'\bbelow\b(?!\s+(?:\d|half|zero))|\bthe following\b[^.:]*[.:]$|:$', b):
        b = b.rstrip(':') + (' ' if b.endswith(('.', '…')) else '. ') + '(Details in the full text.)'
    return b


def shorten(b, limit):
    if len(b) <= limit: return b
    sents = re.split(r'(?<=[.!?])\s+(?=[A-Z])', b)
    out = ''
    for s in sents:
        if len(out) + len(s) + 1 > limit: break
        out = (out + ' ' + s).strip()
    if len(out) >= 60: return out
    cut = b[:limit].rsplit(' ', 1)[0].rstrip(',;:')
    return cut + '…'


_RACE_RX = {}


def races(ref, rec):
    """The races a feat needs: builder-ref's req.race, plus the ones its 'req' misses: a choice of races ("half-orc or orc",
    "Dwarf, elf, or gnome"), an ethnicity or regional subgroup ("human (Hidden Far East)", "frostkin half-orc", "Hidden Name 245 dwarf"), a cut-off
    'pre'. A frostkin half-orc counts as half-orc, a human (Hidden Far East) as human."""
    if 'rx' not in _RACE_RX:
        known = {x for r in ref.records('feats') for x in (r.get('req') or {}).get('race', [])} | EXTRA_RACES
        race = '|'.join(re.escape(x) for x in sorted(known, key=len, reverse=True))
        one = rf'(?:(?:\w+(?:kin|born)|Hidden Name 245)\s+)?({race})(?:\s*\([^)]*\))?'
        _RACE_RX['rx'] = (re.compile(rf'{one}(?:\s+or\s+{one})*(?:\s+or\s+vampire)?|human of [\w’]+ ethnicity', re.I), re.compile(one, re.I))
    whole, one = _RACE_RX['rx']
    out = list((rec.get('req') or {}).get('race', []))
    line, _ = full_pre(ref, rec)
    for seg in re.split(r'[;,]\s*', line):
        seg = re.sub(r'^(?:or|and)\s+|\s*\(see Special\)$', '', seg.strip())
        if whole.fullmatch(seg):
            for m in one.finditer(seg):
                x = m.group(1).lower()
                if x not in out: out.append(x)
    return out


EXTRA_RACES = {'centaur', 'kasatha', 'lashunta', 'triaxian', 'troll'}   # races named in prerequisites but in no req.race


def role(ref, rec):
    ft = rec.get('ft') or []
    if races(ref, rec): return 'racial'
    for k, v in (('Metamagic', 'metamagic'), ('Teamwork', 'teamwork'), ('Item Creation', 'crafting'), ('Style', 'unarmed'),
                 ('Critical', 'critical'), ('Story', 'story'), ('Achievement', 'achievement'), ('Combat', 'combat')):
        if k in ft: return v
    return 'general'


def load_ratings():
    out = {}
    with open(os.path.join(HERE, 'data', 'az-ratings.txt'), encoding='utf-8') as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith('#'): continue
            r, name = line.split(' ', 1)
            out[name] = int(r)
    return out


def load_notes():
    out = {}
    with open(os.path.join(HERE, 'data', 'az-notes.txt'), encoding='utf-8') as fh:
        for line in fh:
            if line.strip() and not line.startswith('#'):
                name, note = line.split('|', 1)
                out[name.strip()] = note.strip()
    return out


def tome_views(path):
    """feat name -> {'five': [classes], 'four': [classes]} from the class tomes."""
    out = defaultdict(lambda: {'five': [], 'four': []})
    for t in json.load(open(path, encoding='utf-8')):
        cl = '/'.join(c.lower() for c in t['classes'])
        for k in ('five', 'four'):
            for n in t[k]: out[n][k].append(cl)
    return out


GENERIC_BOOKS = ('MathFinder Campaign Setting', 'MathFinder Player Companion')


def qualifier(ref, rec):
    """What tells apart feats that share a name: the race they need, else the book (or, for a series-wide book name, the
    feat's own type tag such as 'Hidden Devil Empire')."""
    race = (rec.get('req') or {}).get('race')
    if race: return race[0]
    b = ref.books(rec)
    book = re.sub(r'\s*p\d+$', '', b[0]) if b else ''
    if book in GENERIC_BOOKS and rec.get('ft'): return rec['ft'][0]
    return book or f'#{rec["_i"]}'


def eitr_opts(rec, removed, altered):
    """(eitr option, removed feats it needs) for one feat. A feat EitR removes or alters gets its own THIRD-PARTY line; a feat that
    only needs a removed feat gets a labelled line in its note and is listed, by the feat it needs, in the EitR chapter (eitr_table)."""
    n = rec['n']
    if n in removed:
        into = removed[n]
        return 'X:Removed' + (f', folded into {into}.' if into else '.'), []
    gone = [x for x in (rec.get('req') or {}).get('feats', []) if x in removed]
    if n in altered:
        return f'@:Kept, with new prerequisites: {altered[n].rstrip(".")}.', gone
    return None, gone


def build(g, ref, P, curated, ask):
    """Add the A to Z chapters. curated: {record index: (shown name, rating)} for feats the build chapters rate."""
    rated, notes = load_ratings(), load_notes()
    tomes = tome_views(os.path.join(HERE, 'data', 'class-tome-feats.json'))
    E = ref.records('eitr')
    removed = {r['n']: r.get('into') for r in E if r.get('kind') == 'removed'}
    altered = {r['n']: r.get('pre', '') for r in E if r.get('status') == 'altered'}
    recs = ref.records('feats')
    count = defaultdict(int)
    for r in recs: count[r['n']] += 1

    entries, shown = [], {}
    needs_removed = defaultdict(list)    # removed feat -> A to Z feats that list it as a prerequisite
    for r in recs:
        i = r['_i']
        if i in curated: continue
        name = r['n']
        opts = {}
        if count[name] > 1:
            name = f'{r["n"]} ({qualifier(ref, r)})'
            opts['db'] = f'#{i}'
        rating = rated.get(r['n'], 2)
        tv = tomes.get(r['n'])
        note = notes.get(r['n']) or benefit(ref, i)
        if tv:
            if tv['five']: rating = max(rating, 4)
            elif tv['four']: rating = max(rating, 3)
            said = [f'{RATING_WORD[5 if k == "five" else 4]} for {", ".join(v)}' for k, v in tv.items() if v]
            note += ' **Class tomes:** ' + '; '.join(said) + '.'
        x, gone = eitr_opts(r, removed, altered)
        if x: opts['eitr'] = x.replace('@', str(rating))
        if gone:   # a label and a link, not an Ask tag: 400+ tags would swamp the Ask Your GM list
            note += f' **THIRD-PARTY · EitR:** needs {" and ".join(gone)}, which EitR removes ([[ch:the-elephant-in-the-room]]).'
            opts['eitr_needs'] = ', '.join(gone)
            for f in gone: needs_removed[f].append(name)
        opts['role'] = role(ref, r)
        opts['az'] = 'yes'
        e = Entry('feat', name, rating, note, opts)
        entries.append(e)
        shown[i] = name

    by_letter = defaultdict(list)
    for e in entries: by_letter[e.name[0].upper()].append(e)
    cur_letter = defaultdict(list)
    for i, (nm, rt) in curated.items():
        cur_letter[nm[0].upper()].append((nm, rt))

    total = len(entries) + len(curated)
    for n, (a, b) in enumerate(RANGES):
        title = f'Every Feat: {a}' if a == b else f'Every Feat: {a} to {b}'
        c = g.chapter(title, f'Feats {a}–{b}: every feat not rated in a build chapter' if a != b else
                      f'Feats starting with {a}: every feat not rated in a build chapter', key=f'az-{a.lower()}{b.lower()}')
        c.room = 2.8
        if n == 0:
            c.p(f'The rest of MathFinder\'s feats, A to Z. Together with the build chapters, these chapters cover all {total:,} feats in '
                'the reference files. Each letter opens with the feats rated in a build chapter, linked; the table below them rates '
                'everything else. The note is the start of the feat\'s Benefit text; read the full rules on Archives of Nethys '
                '(click the name) before you take it. Most of these feats are rated 2 (Situational): they are narrow (one race, '
                'one deity, one weapon, one class feature) or small. A 3 or 4 is worth a look for the build it serves.', 'small')
        for L in [chr(x) for x in range(ord(a), ord(b) + 1)]:
            es = sorted(by_letter.get(L, []), key=lambda e: e.name.lower())
            cur = sorted(cur_letter.get(L, []), key=lambda x: x[0].lower())
            if not es and not cur: continue
            c.h(f'{L}', anchor=f'az-letter-{L.lower()}')
            if cur:
                c.p('**In the build chapters:** ' + ' · '.join(f'[[{nm}]] {rt}' for nm, rt in cur), 'small')
            if es:
                c.rated('feat', es, sort=False, extra='need')
                for e in es: P.annotate(e, limit=70)
    g._az_needs_removed = (needs_removed, removed)
    return shown


def eitr_table(c, g, ask):
    """In the EitR chapter: the A to Z feats that need a feat EitR removes, grouped by that feat."""
    needs, removed = g._az_needs_removed
    rows = []
    for f in sorted(needs, key=lambda x: (len(needs[x]), x)):   # short rows first: the long ones then start on fresh pages
        into = removed.get(f)
        rows.append([f'**{f}** ({len(needs[f])})' + (f', now {into}' if into else ''),
                     ', '.join(f'[[{n}]]' for n in sorted(needs[f], key=str.lower))])
    c.h('A to Z feats built on a feat EitR removes')
    c.p(f'These feats keep their official rating, but each lists a feat that EitR removes as a prerequisite. With EitR on they need a ruling '
        f'(Ask Your GM #{ask["eitr"]}); the usual one maps the old feat to its replacement, shown under its name. In the A to Z each '
        'note ends with a THIRD-PARTY · EitR line naming the removed feat and linking here.', 'small')
    c.table(['Removed feat', 'Feats that need it'], rows, [0.2, 0.8])


def racial_table(c, ref, names):
    """Every racial feat, grouped by race. names: record index -> name shown in this guide."""
    by = defaultdict(list)
    for r in ref.records('feats'):
        race = races(ref, r)
        if not race or r['_i'] not in names: continue
        for x in race:
            by[x].append(names[r['_i']])
    rows = []
    for race in sorted(by, key=str.lower):
        fs = sorted(set(by[race]), key=str.lower)
        rows.append([f'**{race[:1].upper() + race[1:]}** ({len(fs)})', ', '.join(f'[[{n}]]' for n in fs)])
    c.p('Every feat in the reference files that needs a particular race, by race. A feat open to several races ("half-orc or orc") is '
        'listed under each, and one for an ethnic or regional group (human (Hidden Far East), frostkin half-orc) under its race. Names link to '
        'their rating in this guide.', 'small')
    c.table(['Race', 'Feats'], rows, [0.17, 0.83], title='Every racial feat, by race')
