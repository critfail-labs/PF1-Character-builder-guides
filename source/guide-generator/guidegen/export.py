"""Write the builder .json companion. The shape matches the v1/v1.1 guides so the builder keeps working:
guide, version, title, classes, covers, rating_scale, sections, ratings, builds, feat_plans, ask_your_gm, eitr, meta.
New in v2 (additive): build_paths, plus each build path listed in builds as a summary_only entry.
"""
import json, re

from .dsl import RATING_LABELS, Rated, SpellLevel


TAG_TAIL = re.compile(r'(?:\s*\*\*([a-z]+)\*\*)+\s*$')
LABEL_WORDS = {'eitr': 'THIRD-PARTY', 'faq': 'OFFICIAL FAQ', 'house': 'HOUSE RULE', 'ask': 'ASK YOUR GM'}


def _clean(s, guide=None):
    """Guide markup -> plain text for the builder."""
    def link(m):
        target, label = m.group(1).strip(), m.group(2)
        if label: return label
        obj = (getattr(guide, '_names', None) or {}).get(target.lower())
        if target.startswith('ch:') and obj is not None: return f'chapter {obj.num}' if obj.num else obj.title
        if target.startswith('bp:') and obj is not None: return f'Build Path {obj.num}'
        return target.split(':', 1)[1] if re.match(r'[a-z-]+:', target) else target   # [[kind:Name]] shows Name, as in the PDF
    s = re.sub(r'\{\{rating:(\d)\}\}', lambda m: f'{m.group(1)} · {RATING_LABELS[int(m.group(1))]}', s or '')
    s = re.sub(r'\{\{label:(\w+)\}\}', lambda m: LABEL_WORDS.get(m.group(1), m.group(1)), s)
    s = re.sub(r'\[\[([^\]|]+?)(?:\|([^\]]+))?\]\]', link, s)
    return re.sub(r'\*\*?(.+?)\*\*?', r'\1', s)


def _note_and_tags(note, guide):
    """Trailing **tag** words (Build Path roles such as **ctrl**) become a tags list."""
    m = TAG_TAIL.search(note or '')
    if not m: return _clean(note, guide), []
    return _clean(note[:m.start()], guide).rstrip(), re.findall(r'\*\*([a-z]+)\*\*', m.group(0))


def export(guide, ref, path, generated):
    pages = guide._pages
    clean = lambda t: _clean(t, guide)
    ratings = {}
    for e in guide.entries():
        note, tags = _note_and_tags(e.note, guide)
        d = {'rating': e.rating, 'note': note, 'page': e.page}
        if tags: d['tags'] = tags
        if e.lvl: d['min_level'] = e.lvl
        elif e.kind == 'feat': d['min_level'] = 1
        if e.hit:
            d['db'] = e.hit['name']
            if e.hit.get('cite'): d['ref'] = e.hit['cite']
            if e.hit.get('books'): d['source'] = ', '.join(e.hit['books'][:3])
            if e.hit.get('url'): d['aon'] = e.hit['url']
        if e.kind == 'spell' and e.opts.get('lvl_spell'): d['spell_level'] = int(e.opts['lvl_spell'])
        ei = e.eitr
        if ei:
            d['eitr'] = {'rating': ei['rating'], 'removed': ei['removed'], 'note': clean(ei['note']), 'page': pages.get('sec-the-elephant-in-the-room')}
        if e.asks: d['ask_your_gm'] = e.asks
        for k, v in e.opts.items():
            if k in ('lvl', 'db', 'eitr', 'ask', 'ref', 'lvl_spell'): continue
            d[k] = v
        ratings[e.key] = d
    sections = {c.title: pages.get(c.key) for c in guide.chapters if c.in_json and pages.get(c.key)}
    paths = []
    for i, bp in enumerate(guide.paths(), 1):
        paths.append({'n': i, 'name': bp.name, 'rating': bp.rating, 'pitch': clean(bp.pitch), 'online': clean(bp.online),
                      'round': clean(bp.round), 'tags': bp.tags,
                      'build': [{'what': k, 'text': clean(v)} for k, v in bp.build],
                      'multiclass': clean(bp.multiclass) or None,
                      'levels': [{'lvl': l, 'text': clean(t)} for l, t in bp.levels],
                      'items': [{'item': clean(it), 'why': clean(w)} for it, w in bp.items],
                      'weak_points': [clean(w) for w in bp.weak], 'eitr': clean(bp.eitr) or None,
                      'ask_your_gm': bp.ask, 'page': pages.get(bp.anchor), **({'classes': bp.classes} if bp.classes else {})})
    builds = []
    for b in guide.builds:
        bb = dict(b)
        anchor = 'b-' + re.sub(r'[^a-z0-9]+', '-', b['name'].lower()).strip('-')
        bb['page'] = pages.get(anchor, b.get('page'))
        builds.append(bb)
    for p, bp in zip(paths, guide.paths()):
        cl = bp.classes or [[guide.classes[0], 20]]
        builds.append({'name': f'Build path {p["n"]}: {p["name"]}', 'level': 20, 'summary_only': True, 'page': p['page'],
                       'classes': cl, 'summary': p['pitch']})
    eitr_dep = {}
    dep_keys = []
    for e in guide.entries():
        if e.eitr:
            ei = e.eitr
            eitr_dep[e.name] = ('Removed' if ei['removed'] else f'Rating {ei["rating"]}') + f' under The Elephant in the Room: {clean(ei["note"])}'
            dep_keys.append(e.key)
    eitr_page = pages.get('sec-the-elephant-in-the-room')
    eitr = {'label': 'THIRD-PARTY', 'source': guide.eitr_source, 'page': eitr_page, 'depends_page': eitr_page,
            'depends_on_eitr': eitr_dep, 'dependent_keys': dep_keys,
            'dependent': [f'{k}' for k in dep_keys] + [f'Build path: {bp.name}' for bp in guide.paths() if bp.eitr] +
                         [clean(w) for w, _, _ in guide.eitr_extra],
            'not_dependent': [clean(x) for x in guide.eitr_not_dependent]}
    uses = {}
    for e in guide.entries():
        for n in e.asks: uses.setdefault(n, []).append(e.name)
    for bp in guide.paths():
        for n in bp.ask: uses.setdefault(n, []).append(bp.name)
    out = {
        'guide': guide.pdf_name, 'version': guide.version, 'title': f'{guide.title} Guide (MF1)',
        'classes': guide.classes, 'covers': guide.covers,
        'rating_scale': {'max': 5, 'labels': {str(k): v for k, v in RATING_LABELS.items()}},
        'sections': sections, 'ratings': ratings, 'builds': builds, 'build_paths': paths,
        'feat_plans': guide.feat_plans,
        'ask_your_gm': [{'n': a.n, 'title': a.title, 'text': clean(a.text), 'entries': uses.get(a.n, []),
                         'page': pages.get(f'ask-{a.n}')} for a in guide.ask],
        'eitr': eitr, 'elephant_in_the_room': eitr,
        'meta': dict(guide.meta, generated=generated, generated_by=f'guidegen (shared class guide generator), from classes/{guide.package}/',
                     names_checked_against='builder-ref (data/*.json, built from the MF1 reference Markdown masters)',
                     db_field='"db" is the exact reference-data entry name; "ref" is file:lines in the Markdown masters; "aon" is the Archives of Nethys link',
                     page_field='"page" is the PDF page, for file.pdf#page=N',
                     eitr_field='"eitr" on a rating: {rating (null if removed), removed, note, page}; present only when EitR changes the option',
                     labels='THIRD-PARTY marks The Elephant in the Room content; HOUSE RULE and ASK YOUR GM mark build rulings',
                     build_paths='New in v2: build_paths lists every Build Path concept; each also appears in builds with summary_only true',
                     tags_field='"tags" on a rating: the Build Path roles it serves (ctrl, buff, snipe ...)',
                     privacy=('No RPGBOT text or ratings. ' + guide.community_note).strip(),
                     previous_version=guide.previous_version,
                     **({'lvl_label': f'min_level and build path levels count {guide.lvl_label.lower()}s, not class levels'} if guide.lvl_label != 'Lvl' else {})),
    }
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    return out
