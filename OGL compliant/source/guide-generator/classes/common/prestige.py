"""Short prestige class guides (2 to 4 pages): the shared builder.

Each prestige package (classes/prestige_<name>/) is a spec module with the content, and a guide.py that calls
make(spec, ref). This module turns the spec into a compact Guide, and checks the claims that can be checked:

- every requirement in builder-ref ("reqs") has a "how to meet it" line, and nothing extra;
- every rated class feature is a feature of the class in builder-ref;
- every entry route meets the structured requirements (ENTRY) at the level it says, using guidegen's Timeline
  (BAB, spell levels and caster levels for the class sequence), skill ranks (at most one per character level)
  and feat slots; the earliest entry level printed is the one worked out here, never typed by hand;
- the sample Build Path enters at the same level as its route, and passes guidegen's own checks
  (feat prerequisites by level, point buy, spell-level claims);
- every prerequisite feat that The Elephant in the Room removes or changes gets an EitR row automatically
  (see prestige_eitr.py), so the THIRD-PARTY chapter can never leave one out.

Spec fields (module-level names in classes/prestige_<name>/spec.py):
  NAME, PACKAGE, VERSION, MOTIF, TAGLINE, TOPICS, VERDICT (1-5), LEAD, GLANCE [(label, text)], BOTTOM
  HOW {requirement label in builder-ref: how to meet it}
  ENTRY dict: bab, ranks {skill: n}, spell {'arcane'|'divine'|'any': level}, caster {'arcane'|'divine'|'any': n},
              feats [names, prerequisite feats as builder-ref names], granted [entry feats a class gives free],
              more_feats n (feats required as a choice, "any three metamagic feats", counted for feat slots only),
              features [(label, {class: level that has it})] (sneak attack +2d6: {'Rogue': 3, ...}),
              other [text checks the build cannot make],
              late {'from': level, 'feats': n} (n of the feats cannot be taken before that character level), or
              late {'spell': (kind, level), 'feats': n} (n feats need that spell level first, as Ghost Whisperer needs 3rd-level spells), or
              late {'bab': b, 'feats': n} (n feats need BAB +b first, as Vital Strike needs +6)
  ROUTES [dict(name, how, sequence=[[class, levels], ...] (base classes only, enough levels to qualify),
               bonus_feats={level: n} extra feat slots from race or class by character level,
               grants=[feature labels the route meets another way, said in how], extra_feats=n feats it spends on that,
               free_feats=n entry feats the route's class grants (Unchained rogue: Weapon Finesse),
               spell={kind: level} when this route's class gets the required spell at another spell level)]
  FEATURES rated rows (kind 'feature'); FEATURES_INTRO; FEEDERS rated rows (kind 'feeder': a base class)
  PATH dict of BuildPath fields (sequence must include the prestige class; eitr='' when nothing in it depends on EitR); PATH_ROUTE: name of its route
  EITR_INTRO, EITR_EXTRA [[change, what it does, effect, where]] (rows beyond the automatic feat rows)
  EITR_NOT [what does not depend on EitR]
  ASK [(key, title, text)]; TRAPS [[misreading, what the rules say]]
  SPELLCASTING: optional At a Glance text when the class advances casting some other way (Evangelist's aligned class)
  FAQS [(title, summary, [feature names it affects])]: summaries of the class's official FAQ text in builder-ref (text/classes.json 'faq')
"""
import re

from guidegen.dsl import Guide, Table
from guidegen import chapters
from guidegen.checks import Timeline, ClassData, ARCANE, DIVINE, FeatIndex
from guidegen.ref import norm, Hit
from . import prestige_eitr

RATING_KEY = ('**Ratings:** {{rating:5}} build-defining · {{rating:4}} excellent · {{rating:3}} solid · {{rating:2}} narrow · '
              '{{rating:1}} weak (the note says why). {{label:eitr}} lines are The Elephant in the Room (off by default). '
              '{{label:faq}}, {{label:house}} and {{label:ask}} are labelled where they apply.')


# ------------------------------------------------------------------ lookups
def feature_finder(class_name, faq_names=()):
    """LOOKUP rule for kind 'feature': the name must be one of the class's features in builder-ref.
    The class record's FAQ flag covers the whole class, so it is kept only on features a spec FAQ names (faq_names):
    the OFFICIAL FAQ tag then marks exactly the features a FAQ answer is about."""
    faq_norm = {norm(n) for n in faq_names}

    def find(ref, name):
        k = ref.klass(class_name)
        if not k: return None
        want = norm(name)
        for f in k['rec'].get('features', []):
            if norm(re.sub(r'\s*\((?:Ex|Su|Sp)\)', '', f)) == want:
                i = [r['n'] for r in ref.core['classes']].index(k['name'])
                rec = k['rec'] if want in faq_norm else {kk: v for kk, v in k['rec'].items() if kk != 'faq'}
                return Hit(name=f, url=k['url'], books=k['books'], cite=ref.cite('classes', i), tags=[], cat='classes',
                           idx=i, rec=rec)
        return None
    return find


def find_feeder(ref, name):
    """LOOKUP rule for kind 'feeder': a base class. The class record's FAQ flag is dropped, because a base class's own FAQs
    say nothing about this prestige class (the OFFICIAL FAQ tag would mislead)."""
    h = ref.klass(name)
    if not h or h['rec'].get('kind') != 'base': return None
    h = Hit(h); h['rec'] = {k: v for k, v in h['rec'].items() if k != 'faq'}
    return h


def lookup(spec):
    faq_names = [n for _, _, ents in getattr(spec, 'FAQS', []) for n in ents]
    return {'feature': feature_finder(spec.NAME, faq_names), 'feeder': find_feeder}


ASK_REF = re.compile(r'(?<!\{)\{(\w+)\}(?!\})')


def formatter(ask):
    """Fill {key} with Ask Your GM numbers; leaves {{rating:5}} and {{label:ask}} markup alone."""
    def fmt(s):
        return ASK_REF.sub(lambda m: str(ask[m.group(1)]), s or '')
    return fmt


# ------------------------------------------------------------------ entry checks
def feat_slots(sequence, upto, bonus):
    """Feat slots by character level `upto`: one at 1st and every odd level, fighter bonus feats (1st, 2nd and every
    even fighter level), plus route bonus feats {character level: n} (human, class bonus feats the route names)."""
    n = (upto + 1) // 2
    lvl, ftr = 0, 0
    for cls, k in sequence:
        for _ in range(int(k)):
            lvl += 1
            if lvl > upto: break
            if cls.lower() == 'fighter':
                ftr += 1
                if ftr == 1 or ftr % 2 == 0: n += 1
    return n + sum(v for L, v in (bonus or {}).items() if int(L) <= upto)


def _best(per_class, kind):
    vals = [v for c, v in per_class.items() if v is not None and
            (kind == 'any' or (c in ARCANE if kind == 'arcane' else c in DIVINE))]
    return max(vals) if vals else 0


def meets(entry, st, L, slots, route=None):
    """What the character at level L (Timeline row st) still lacks for ENTRY, as a list of strings."""
    route = route or {}
    why = []
    for label, by_class in entry.get('features') or []:
        if label in route.get('grants', ()): continue
        if not any(st['counts'].get(c.lower(), 0) >= n for c, n in by_class.items()):
            why.append(label)
    if entry.get('bab', 0) > st['bab']:
        why.append(f'BAB +{entry["bab"]} (has +{st["bab"]})')
    for sk, r in (entry.get('ranks') or {}).items():
        if r > L: why.append(f'{sk} {r} ranks (at most {L})')
    for kind, lv in {**(entry.get('spell') or {}), **(route.get('spell') or {})}.items():   # a route can need a higher level (animate dead: cleric 3rd, wizard 4th)
        if _best(st['spell'], kind) < lv: why.append(f'{kind} spells of level {lv} (has {_best(st["spell"], kind)})')
    for kind, n in (entry.get('caster') or {}).items():
        if _best(st['cl'], kind) < n: why.append(f'{kind} caster level {n} (has {_best(st["cl"], kind)})')
    need = (len(entry.get('feats') or []) + entry.get('more_feats', 0) - len(entry.get('granted') or [])
            + route.get('extra_feats', 0) - route.get('free_feats', 0))
    if need > slots: why.append(f'{need} feats (has {slots} slots)')
    late = entry.get('late')            # feats whose own prerequisites (caster level, ranks) rule out slots before a level
    if late and route.get('sequence'):
        seq, bonus = route['sequence'], route.get('bonus_feats')
        frm = route.get('_late_from', late.get('from', 1))
        have = slots - feat_slots(seq, frm - 1, bonus)
        if late['feats'] > have:
            why.append(f'{late["feats"]} feats taken at level {frm} or later (has {have} slots)')
    return why


def full_reqs(reqs, text):
    """builder-ref's reqs keep one paragraph per label; the class text can have two with the same label (Hidden Arcane Lord of Hidden Wizard Nation has
    two Special lines). Join every "Label: ..." paragraph of the requirements block so the rules cell is complete."""
    block = text.split('Class Skills')[0]
    m = re.search(r'(?im)^.*(criteria|fulfill).*$', block)       # the requirements list starts after "...must fulfill all the following criteria."
    block = block[m.end():] if m else block
    out = {}
    for lbl, txt in reqs.items():
        paras = [m.strip() for m in re.findall(r'(?m)^' + re.escape(lbl) + r':\s*(.+)$', block)]
        out[lbl] = ' '.join(paras) if len(paras) > 1 else txt
    return out


def entry_level(ref, entry, route, cache):
    """First character level at which the route's base-class sequence meets ENTRY; the prestige class starts at the next."""
    seq = route['sequence']
    total = sum(int(k) for _, k in seq)
    tl = Timeline(ref, seq, cache)
    late = entry.get('late') or {}
    if late.get('spell'):                # a feat that needs Nth-level spells: its slot comes once this route can cast them
        kind, lv = late['spell']
        route = {**route, '_late_from': next((L for L in range(1, total + 1) if _best(tl.at(L)['spell'], kind) >= lv), total + 1)}
    elif late.get('bab'):                # a feat that needs a BAB (Vital Strike: +6): its slot comes once this route reaches it
        route = {**route, '_late_from': next((L for L in range(1, total + 1) if tl.at(L)['bab'] >= late['bab']), total + 1)}
    for L in range(1, total + 1):
        if not meets(entry, tl.at(L), L, feat_slots(seq, L, route.get('bonus_feats')), route):
            return L
    raise ValueError(f'route "{route["name"]}" never qualifies within {total} levels: '
                     + '; '.join(meets(entry, tl.at(total), total, feat_slots(seq, total, route.get('bonus_feats')), route)))


NOT_FEATURES = {'weapon proficiency', 'weapon and armor proficiency', 'skills', 'spells', 'special', 'feats', 'race', 'languages',
                'spellcasting', 'base attack bonus', 'alignment', 'spells per day', 'spells per day spells known'}


def check_coverage(spec, rec):
    """Every class feature in builder-ref is either rated or named in FEATURES_INTRO, so none is silently left out."""
    from guidegen.dsl import parse_rows
    rated = {norm(e.opts.get('db') or e.name) for e in parse_rows('feature', spec.FEATURES)} | \
            {norm(e.name) for e in parse_rows('feature', spec.FEATURES)}
    intro = norm(getattr(spec, 'FEATURES_INTRO', ''))
    reqs = {norm(k) for k in (rec.get('reqs') or {})}
    missing = [f for f in rec.get('features', []) if norm(f) not in rated | NOT_FEATURES | reqs and norm(f) not in intro]
    assert not missing, f'{spec.NAME}: features neither rated nor named in FEATURES_INTRO: {missing}'


def check_path(spec, ref, cache, levels):
    """The Build Path's sequence must reach the prestige class exactly when its route says it can, and its level
    table must name every ENTRY feat before then."""
    bp = spec.PATH
    seq = bp['sequence']
    names = [c.lower() for c, _ in seq]
    assert spec.NAME.lower() in names, f'PATH sequence must include {spec.NAME}'
    before = 0
    for c, k in seq:
        if c.lower() == spec.NAME.lower(): break
        before += int(k)
    want = levels[spec.PATH_ROUTE]
    assert before == want, f'PATH enters {spec.NAME} at {before + 1}, but route "{spec.PATH_ROUTE}" qualifies at {want} (enters at {want + 1})'
    text = ' '.join(t for L, t in bp['levels'] if L <= before) + ' ' + ' '.join(bp.get('granted', []))
    for f in spec.ENTRY.get('feats', []):
        if f not in text and f not in spec.ENTRY.get('granted', []):
            raise AssertionError(f'PATH: entry feat {f} is not on a level line by {before}')


# ------------------------------------------------------------------ guide
def make(spec, ref):
    k = ref.klass(spec.NAME)
    assert k and k['rec']['kind'] == 'prestige', f'{spec.NAME} is not a prestige class in builder-ref'
    rec = k['rec']
    cache = {}
    feats = FeatIndex(ref)
    for f in spec.ENTRY.get('feats', []):
        assert f in feats.by_name, f'ENTRY feat not in builder-ref: {f}'
    reqs = rec.get('reqs') or {}
    missing = set(reqs) - set(spec.HOW)
    extra = set(spec.HOW) - set(reqs)
    assert not missing and not extra, f'HOW must cover exactly the builder-ref requirements: missing {missing}, extra {extra}'
    i = [r['n'] for r in ref.core['classes']].index(k['name'])
    reqs = full_reqs(reqs, (ref.text('classes', i) or {}).get('t') or '')
    if (ref.text('classes', i) or {}).get('faq'):
        assert getattr(spec, 'FAQS', None), f'{spec.NAME} has official FAQ text in builder-ref: summarize it in FAQS'
    check_coverage(spec, rec)
    levels = {r['name']: entry_level(ref, spec.ENTRY, r, cache) for r in spec.ROUTES}
    earliest = min(levels.values())
    check_path(spec, ref, cache, levels)
    n_lv = len(rec['prog'])

    g = Guide(cls=spec.NAME, title=spec.NAME, tagline=spec.TAGLINE, version=spec.VERSION, date='December 2026',
              file_stem=f'MathFinder 1e {spec.NAME} Guide', classes=[spec.NAME], package=spec.PACKAGE,
              covers=['Entry requirements and the earliest entry', 'Routes in from common classes', 'Class features rated',
                      'Best base classes', 'A sample entry build', 'The Elephant in the Room (THIRD-PARTY)'],
              cover_motif=spec.MOTIF, cover_topics=spec.TOPICS, compact=True, has_samples=False,
              eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
              eitr_not_dependent=list(spec.EITR_NOT), plural=getattr(spec, 'PLURAL', ''),
              previous_version=getattr(spec, 'PREVIOUS', ''))
    g.meta['prestige'] = {'earliest_entry_level': earliest + 1, 'qualifies_at': earliest, 'levels': n_lv,
                          'routes': {r['name']: levels[r['name']] + 1 for r in spec.ROUTES}}
    ask = {key: g.ask_gm(title, text) for key, title, text in spec.ASK}
    fmt = formatter(ask)

    # 1. At a glance
    c = g.chapter('At a Glance', f'What the {spec.NAME.lower()} is for, and whether to take it', key='glance')
    c.p(RATING_KEY, 'small')
    c.p(fmt(spec.LEAD), 'lead')
    books = ', '.join(k['books'][:2])
    spells = sorted({lv for lv, *_ in rec['prog']} & _advancing(ref, spec.NAME, cache))
    sp = getattr(spec, 'SPELLCASTING', '') or (f'+1 level of spellcasting at {len(spells)} of {n_lv} levels' if spells
                                               else 'None (no spellcasting advance)')
    rows = [['**Verdict**', '{{rating:%d}}' % spec.VERDICT],
            ['**Chassis**', f'd{rec["hd"]} HD, {rec["skp"]} + Int skill ranks, {n_lv} levels, BAB {_bab_word(rec)}; '
                            f'good saves: {_good_saves(rec)}. Source: {books}.'],
            ['**Spellcasting**', sp],
            ['**Earliest entry**', f'Character level **{earliest + 1}** (qualify at {earliest}); see [[ch:getting-in]].']]
    rows += [[f'**{a}**', fmt(b)] for a, b in spec.GLANCE]
    c.table(['', ''], rows, [0.17, 0.83], small=False)
    c.bottom(fmt(spec.BOTTOM))

    # 2. Getting in
    c = g.chapter('Getting In', 'Requirements, the fastest legal entry and routes from common classes', key='getting-in')
    c.table(['Requirement', 'Rules text', 'How to meet it'],
            [[f'**{lbl}**', txt, fmt(spec.HOW[lbl])] for lbl, txt in reqs.items()], [0.15, 0.4, 0.45])
    rrows = [[f'**{r["name"]}**', fmt(r['how']), str(levels[r['name']] + 1)] for r in spec.ROUTES]
    c.table(['Route', 'How it gets there', 'Enters at'], rrows, [0.2, 0.68, 0.12])
    c.p('"Enters at" is worked out by the build from the class tables in the reference files (BAB, spell levels, skill ranks '
        'of at most one per level, and feat slots) and is the first level the route can take the prestige class.', 'small')

    # 3. The class
    c = g.chapter('Class Features', f'The {n_lv}-level table and every feature, rated', key='features')
    c.room = 1.0 + 0.22 * n_lv          # banner plus the whole class table: never split it
    c.blocks.append(chapters.progression_table(ref, spec.NAME, casting=False))
    if getattr(spec, 'FEATURES_INTRO', ''): c.p(fmt(spec.FEATURES_INTRO), 'small')
    c.rated('feature', fmt(spec.FEATURES))

    # 4. Who should take it
    c = g.chapter('Who Should Take It', 'Base classes rated as a way in, and the builds that fit', key='feeders')
    c.rated('feeder', fmt(spec.FEEDERS), sort=True)
    if getattr(spec, 'FEEDERS_NOTE', ''): c.p(fmt(spec.FEEDERS_NOTE), 'small')

    # 5. Sample entry build
    c = g.chapter('Sample Entry Build', 'One checked route from 1st level to 20th', key='build-paths')
    c.room = 3.2                         # banner, path header, pitch and build table together
    bp = dict(spec.PATH)
    bp['eitr'] = fmt(bp.get('eitr', ''))
    bp['classes'] = bp.get('classes') or _summary(bp['sequence'])
    c.path(**bp)

    # 6. EitR
    eitr_chapter(g, spec, fmt)

    # 7. Rulings and misreadings
    c = g.chapter('Ask Your GM', 'Rulings to settle first, official FAQs and common misreadings', key='ask-your-gm')
    c.room = 2.0                         # banner plus the first rows of the misreadings table, never the banner alone
    if spec.TRAPS:
        c.table(['The misreading', 'What the rules say'], [[a, fmt(b)] for a, b in spec.TRAPS], [0.36, 0.64])
    if getattr(spec, 'FAQS', None):
        g.faqs = [(t, fmt(x), list(e)) for t, x, e in spec.FAQS]
        c.h('Official FAQ')
        c.auto('faq_list')
    if g.ask:
        c.h('Ask your GM')
    c.auto('ask_list')
    c.p('**Sources.** Rules text, requirements and the class table come from the reference files (builder-ref); every rated name '
        'was checked against them by the build. Ratings are this guide\'s own; no RPGBOT text or ratings appear. EitR content comes '
        'from the EitR PDF in Reference files and is labelled THIRD-PARTY. Made by the shared class guide generator from classes\\'
        + spec.PACKAGE + '\\.', 'small')
    return g


def article(name):
    """'a' or 'an' before a class name (an eldritch knight, a duelist)."""
    return 'an' if name[:1].lower() in 'aeiou' else 'a'


def eitr_chapter(g, spec, fmt):
    a = article(spec.NAME)
    c = g.chapter('The Elephant in the Room', f'THIRD-PARTY · what changes for {a} {spec.NAME.lower()}, and what depends on it',
                  key='the-elephant-in-the-room')
    auto = prestige_eitr.rows_for(spec.ENTRY.get('feats', []))
    body = ('**The Elephant in the Room: Feat Taxes in MathFinder** (Mammoth Island, 2021) is a third-party rework of the feat tree. '
            'It is not official content and is OFF unless your GM uses it (it is ON at the Gambit table). EitR never mentions prestige classes, '
            'so a requirement that names a feat EitR removes needs a ruling; EitR\'s own swap tables (sorcerer bloodline feats, '
            'Appendix III, and monster feats, Table 2-3) are the closest guide. ' + fmt(spec.EITR_INTRO))
    c.callout('eitr', 'THIRD-PARTY · off by default', body)
    rows = [[a, b, fmt(cc), d] for a, b, cc, d in auto + list(spec.EITR_EXTRA)]
    if rows:
        c.table(['EitR change', 'What it does', f'Effect on {a} {spec.NAME.lower()}', 'Where in EitR'], rows, [0.2, 0.27, 0.38, 0.15])
    else:
        c.p(f'**No EitR change touches the {spec.NAME.lower()}\'s requirements or features.** None of its prerequisites is a feat '
            'EitR removes, merges or changes.', 'small')
    if any(e.eitr for e in g.entries()) or any(bp.eitr for bp in g.paths()) or g.eitr_extra:
        c.h('What depends on EitR in this guide')
        c.auto('eitr_table')
    else:
        c.p('**Nothing in this guide depends on EitR:** every rating, route and the sample build read the same with it on or off.', 'small')


# ------------------------------------------------------------------ helpers
def _advancing(ref, name, cache):
    cd = cache.get(name.lower()) or cache.setdefault(name.lower(), ClassData(ref, name))
    return set(cd.advances)


def _bab_word(rec):
    n = len(rec['prog'])
    top = rec['prog'][-1][1]
    if top >= n: return 'full'
    if top >= (3 * n) // 4: return 'three-quarters'
    return 'half'


def _good_saves(rec):
    n = len(rec['prog'])
    last = rec['prog'][-1]
    names = [s for s, v in zip(('Fort', 'Ref', 'Will'), last[2:5]) if v >= (n + 1) // 2]
    return ', '.join(names) or 'none'


def _summary(seq):
    out = {}
    for c, k in seq: out[c] = out.get(c, 0) + int(k)
    return [[c, n] for c, n in out.items()]
