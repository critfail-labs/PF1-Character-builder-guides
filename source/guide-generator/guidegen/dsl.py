"""The content format for a class guide.

A class package builds one Guide object out of chapters, and each chapter is a list of blocks.
Nothing here knows about pages or fonts; the PDF renderer and the JSON exporter both read the
same objects.

Rated rows are written one per line:

    rating | Name | note | key=value; key=value

    keys:  lvl=5            earliest class level (single-classed)
           db=Exact Name    reference name when it differs from the guide name
           eitr=3:note      rating with The Elephant in the Room on (X = removed under EitR)
           ask=2            depends on Ask Your GM item 2 (comma list allowed)
           community=...    a community guide's rating, shown in grey
           for=...          who it is for
           ref=no           a guide-only entry with no reference record (roles, tactics)
           show=Label       the label printed in the rated table when it differs from the (unique) entry name
           any other key is kept in the .json as is

Lines starting with # are comments. Inline text markup: **bold**, *italic*, [[Name]] links to the
rated entry of that name (or [[kind:Name]] / [[Name|label]]).
"""
import re
from dataclasses import dataclass, field
from typing import Any, Optional

RATING_LABELS = {5: 'Essential', 4: 'Great', 3: 'Good', 2: 'Situational', 1: 'Weak'}


# ---------------------------------------------------------------- entries
@dataclass
class Entry:
    kind: str
    name: str
    rating: Optional[int]
    note: str = ''
    opts: dict = field(default_factory=dict)
    chapter: str = ''
    # filled in by the build
    hit: Any = None
    page: Optional[int] = None

    @property
    def key(self):
        return f'{self.kind}:{self.name}'

    @property
    def anchor(self):
        return 'e-' + re.sub(r'[^a-z0-9]+', '-', self.key.lower()).strip('-')

    @property
    def lvl(self):
        v = self.opts.get('lvl')
        return int(v) if v not in (None, '') else None

    @property
    def eitr(self):
        v = self.opts.get('eitr')
        if not v: return None
        r, _, note = v.partition(':')
        r = r.strip()
        removed = r.upper() == 'X'
        note = note.strip()
        if removed:   # the label already says "removed": drop a leading "Removed (by/under EitR)" so it doesn't print twice
            note = REMOVED_LEAD.sub('', note)
            note = note[:1].upper() + note[1:]
        return {'rating': None if removed else int(r), 'removed': removed, 'note': note}

    @property
    def asks(self):
        v = self.opts.get('ask')
        return [int(x) for x in str(v).split(',')] if v else []


REMOVED_LEAD = re.compile(r'^(?:removed(?:\s+(?:by|under|in)\s+(?:EitR|The Elephant in the Room))?\s*[.:,;]?\s*)+', re.I)

# Column separator: a '|' that is not inside a [[link|label]].
COL_SPLIT = re.compile(r'\|(?![^\[]*\]\])')


def parse_rows(kind, text):
    out = []
    for raw in text.strip().splitlines():
        line = raw.strip()
        if not line or line.startswith('#'): continue
        if '\\' in line:   # rows are raw text: a backslash (e.g. "\\'" in an f-string) would print literally
            raise ValueError(f'bad {kind} row (stray backslash; write apostrophes as plain \'): {line}')
        parts = [p.strip() for p in COL_SPLIT.split(line)]
        if len(parts) < 3:
            raise ValueError(f'bad {kind} row (need rating | name | note): {line}')
        r = parts[0]
        rating = None if r in ('-', '') else int(r)
        opts = {}
        if len(parts) > 3 and parts[3]:
            for kv in parts[3].split(';'):
                if not kv.strip(): continue
                k, eq, v = kv.partition('=')
                if not eq:   # a stray ';' inside a value (notes must use ',' or '.')
                    raise ValueError(f'bad {kind} row option "{kv.strip()}" (no "="): {line}')
                opts[k.strip()] = v.strip()
        out.append(Entry(kind, parts[1], rating, parts[2], opts))
    return out


# ---------------------------------------------------------------- blocks
@dataclass
class Block:
    pass


@dataclass
class Para(Block):
    text: str
    style: str = 'body'          # body | small | lead


# Stands for the class package name (classes/<package>/) in text written before build_guide.py sets Guide.package;
# the renderer swaps it in. Use it only in prose that names the package.
PACKAGE_TOKEN = '{{package}}'


@dataclass
class Bullets(Block):
    items: list
    style: str = 'body'


@dataclass
class Head(Block):
    text: str
    anchor: str = ''


@dataclass
class Callout(Block):
    kind: str                    # bottom | tip | eitr | faq | house | ask | warn | note
    title: str
    body: list                   # list of strings (paragraphs) or ('bullets', [..])


@dataclass
class Table(Block):
    headers: list
    rows: list
    widths: list                 # fractions of the frame width
    small: bool = True
    title: str = ''


@dataclass
class Rated(Block):
    kind: str
    entries: list
    title: str = ''
    columns: str = 'std'         # std | compact (dense table in small type, for long lists)
    extra: str = ''              # name of an opts key shown under the name (e.g. 'replaces')


@dataclass
class SpellLevel(Block):
    level: int
    entries: list                # rated spells
    rest: list = field(default_factory=list)   # filled at build: unrated names on the list
    intro: str = ''


@dataclass
class BuildPath(Block):
    name: str
    pitch: str
    rating: int
    online: str                  # "Comes online at 7th; peaks at 11th"
    round: str                   # how a typical round plays
    build: list                  # [(label, text)] race, abilities, archetype, school, feats, spells, traits
    levels: list                 # [(lvl, text)]
    items: list                  # [(item, why)]
    weak: list                   # strings
    eitr: str = ''               # '' = no change
    ask: list = field(default_factory=list)
    tags: list = field(default_factory=list)   # short role tags for the path index
    multiclass: str = ''
    classes: list = field(default_factory=list)  # builder classes for the .json summary, e.g. [['Fighter', 20], ['Champion', 10]]
    sequence: list = field(default_factory=list)  # multiclass only: class levels in the order taken, e.g. [['Fighter', 1], ['Wizard', 5], ['Eldritch Knight', 10], ['Wizard', 4]]
    granted: list = field(default_factory=list)   # feats this path gets free (archetype or race), for the prerequisite check
    lost: list = field(default_factory=list)      # class feats (Guide.granted_feats) this path's archetype replaces
    waived: list = field(default_factory=list)    # feats whose prerequisites this path's archetype changes (weapon master: Advanced Weapon Training at 4th)

    @property
    def anchor(self):
        return 'bp-' + re.sub(r'[^a-z0-9]+', '-', self.name.lower()).strip('-')


@dataclass
class SampleBuild(Block):
    build: dict                  # builder-format build (same shape as the .json "builds" entries)
    tactics: list = field(default_factory=list)
    notes: list = field(default_factory=list)


@dataclass
class FeatPlans(Block):
    columns: list
    rows: list                   # [(lvl, [plan per column])]
    note: str = ''


@dataclass
class Auto(Block):
    what: str                    # eitr_table | ask_list | index | path_index | contents | faq_list


@dataclass
class PageBreak(Block):
    pass


# ---------------------------------------------------------------- chapters and guide
@dataclass
class Chapter:
    title: str
    subtitle: str
    key: str
    blocks: list = field(default_factory=list)
    num: str = ''
    in_json: bool = True         # listed in the .json "sections"
    new_page: bool = True
    room: float = 0              # inches the chapter needs left on a page to start there (0 = the default for run-on chapters)

    # authoring helpers -------------------------------------------------
    def p(self, text, style='body'): self.blocks.append(Para(text, style)); return self
    def bullets(self, items, style='body'): self.blocks.append(Bullets(items, style)); return self
    def h(self, text, anchor=''): self.blocks.append(Head(text, anchor)); return self
    def callout(self, kind, title, *body): self.blocks.append(Callout(kind, title, list(body))); return self
    def bottom(self, text): return self.callout('bottom', 'Bottom line', text)
    def table(self, headers, rows, widths, title='', small=True):
        self.blocks.append(Table(headers, rows, widths, small, title)); return self
    def rated(self, kind, rows, title='', columns='std', extra='', sort=False):
        es = parse_rows(kind, rows) if isinstance(rows, str) else rows
        if sort: es.sort(key=lambda e: -(e.rating or 0))   # stable: authored order kept within a rating
        for e in es: e.chapter = self.title
        self.blocks.append(Rated(kind, es, title, columns, extra)); return es
    def spells(self, level, rows, intro=''):
        es = parse_rows('spell', rows)
        for e in es: e.chapter = self.title; e.opts.setdefault('lvl_spell', str(level))
        self.blocks.append(SpellLevel(level, es, intro=intro)); return es
    def path(self, **kw): b = BuildPath(**kw); self.blocks.append(b); return b
    def sample(self, build, tactics=(), notes=()): self.blocks.append(SampleBuild(build, list(tactics), list(notes))); return self
    def plans(self, columns, rows, note=''): self.blocks.append(FeatPlans(columns, rows, note)); return self
    def auto(self, what): self.blocks.append(Auto(what)); return self
    def page_break(self): self.blocks.append(PageBreak()); return self


@dataclass
class AskItem:
    n: int
    title: str
    text: str


@dataclass
class Guide:
    cls: str                     # display class name
    title: str                   # "Wizard"
    tagline: str
    version: str
    date: str
    file_stem: str               # "MathFinder 1e Wizard Guide"
    classes: list                # builder class names
    covers: list
    spell_list: str = ''         # builder-ref spell list name ('wizard')
    arch_cls: str = ''           # builder-ref archetype class key
    cover_motif: str = 'book'
    lvl_label: str = 'Lvl'            # what an entry's lvl= means: class level, or 'Tier' for mythic
    plural: str = ''                  # plural of cls when not cls + 's' ('mythic heroes')
    package: str = ''                 # classes/<package>/ that builds this guide (set by build_guide.py)
    cover_topics: str = ''
    previous_version: str = ''
    community_note: str = ''
    community_sources: list = field(default_factory=list)   # [(label, json path)]: see guidegen/community.py
    eitr_source: str = ''
    eitr_not_dependent: list = field(default_factory=list)
    eitr_extra: list = field(default_factory=list)   # [(what, how it changes, where)]
    sample_choices: list = field(default_factory=list)   # [(build key, label)]: top-level class choices shown in sample builds
    point_buy: int = 25          # the Build Path standard; a scores line may name another "N-point" buy
    bonus_feat_bab: str = ''     # 'level': class bonus feats (B) count class level as BAB and fighter level (warpriest)
    granted_feats: list = field(default_factory=list)   # feats every member of the class has (brawler: Improved Unarmed Strike)
    feat_ability_floor: dict = field(default_factory=dict)  # a score that counts as at least N for combat feats (brawler's cunning: {'Int': 13})
    compact: bool = False        # True: a short guide (prestige classes): no cover or Contents page, a title block on page 1, slim chapter banners
    noun: str = 'tome'           # what the document calls itself in shared text ('guide' for the general guides)
    has_samples: bool = True     # False: the tome has no Sample Builds chapter, so shared text leaves out its sample-build lines
    third_party: dict = field(default_factory=dict)   # the credits of a class from another publisher (guidegen/thirdparty.py): book, publisher, url, section15
    chapters: list = field(default_factory=list)
    ask: list = field(default_factory=list)
    faqs: list = field(default_factory=list)          # [(title, text, entries)]
    builds: list = field(default_factory=list)        # builder-format sample builds (json)
    feat_plans: dict = field(default_factory=dict)
    meta: dict = field(default_factory=dict)

    @property
    def cls_plural(self): return self.plural or self.cls.lower() + 's'

    @property
    def pdf_name(self): return f'{self.file_stem} v{self.version}.pdf'

    @property
    def json_name(self): return f'{self.file_stem} v{self.version}.json'

    def chapter(self, title, subtitle, key=None, numbered=True, in_json=True, new_page=True):
        key = key or re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')
        c = Chapter(title, subtitle, 'sec-' + key, in_json=in_json, new_page=new_page)
        if numbered:
            c.num = str(sum(1 for x in self.chapters if x.num) + 1)
        self.chapters.append(c)
        return c

    def ask_gm(self, title, text):
        n = len(self.ask) + 1
        self.ask.append(AskItem(n, title, text))
        return n

    # ---- walking ---------------------------------------------------
    def entries(self):
        for c in self.chapters:
            for b in c.blocks:
                if isinstance(b, (Rated, SpellLevel)):
                    yield from b.entries

    def paths(self):
        for c in self.chapters:
            for b in c.blocks:
                if isinstance(b, BuildPath): yield b
