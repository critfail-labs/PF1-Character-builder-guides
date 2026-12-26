"""Render a resolved Guide to PDF (reportlab).

Two passes or more: each pass records the page of every chapter, entry and build path; the next
pass prints those numbers in the Contents, Index, EitR table and cross references. It stops when
the page map no longer changes.
"""
import math, re, sys
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, NextPageTemplate, Paragraph, Spacer, Table,
                                TableStyle, Flowable, KeepTogether, PageBreak as RLPageBreak, CondPageBreak)
from reportlab.platypus.flowables import PageBreakIfNotEmpty

from .style import *
from .dsl import (Chapter, Para, Bullets, Head, Callout, Table as TBlock, Rated, SpellLevel, BuildPath, SampleBuild, FeatPlans,
                  Auto, PageBreak, RATING_LABELS, PACKAGE_TOKEN)
from .resolve import LINK_RE
from .ref import norm

W, Hh = letter
M = 0.62 * inch
FW = W - 2 * M
FRAME_H = Hh - 2 * M - 0.15 * inch     # height of the body frame
TIGHT = [False]                        # set while a chapter marked tight is turned into flowables
SCHOOL_ABBR = {'abjuration': 'abj', 'conjuration': 'conj', 'divination': 'div', 'enchantment': 'ench', 'evocation': 'evoc',
               'illusion': 'illus', 'necromancy': 'necro', 'transmutation': 'trans', 'universal': 'univ', 'multiple': 'multi'}


# ------------------------------------------------------------------ text helpers
LABEL_TEXT = {'eitr': 'THIRD-PARTY · EitR', 'faq': 'OFFICIAL FAQ', 'house': 'HOUSE RULE', 'ask': 'ASK YOUR GM'}
TOKEN_RE = re.compile(r'\{\{(rating|label):(\w+)\}\}')


def _token(m):
    """{{rating:5}} -> coloured '5 · Essential'; {{label:eitr}} -> the coloured label word."""
    kind, v = m.groups()
    if kind == 'rating':
        n = int(v)
        return f'<font face="SS-B" color="{RC[n].hexval().replace("0x", "#")}">{n} · {RLABEL[n]}</font>'
    return f'<font face="SS-B" color="{TAG_HEX[v]}">{LABEL_TEXT[v]}</font>'


class Ctx:
    def __init__(self, guide, ref, pages):
        self.g, self.ref, self.pages = guide, ref, pages
        self.rec = {}
        self.tight = set()     # chapter keys laid out with tighter tables (see ChapterEnd)
        self.ends = {}         # chapter key -> (page, fraction of the frame used on its last page)
        self.starts = {}       # chapter key -> first page

    def page(self, anchor):
        return self.pages.get(anchor)

    def md(self, text):
        """**bold**, *italic*, [[links]] -> reportlab markup."""
        if not text: return ''
        links = []

        def hold(m):
            links.append(self.link(m.group(1).strip(), m.group(2)))
            return f'\x00{len(links) - 1}\x00'
        t = self._inline(LINK_RE.sub(hold, text))      # bold/italic may span links
        return re.sub('\x00(\\d+)\x00', lambda m: links[int(m.group(1))], t)

    def _inline(self, t):
        t = escape(t)
        t = TOKEN_RE.sub(_token, t)
        t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
        t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', t)
        return t

    def link(self, target, label=None):
        obj = self.g._names.get(target.lower())
        if isinstance(obj, Chapter):
            shown = escape(label or (f'chapter {obj.num}' if obj.num else obj.title))
            return f'<a href="#{obj.key}" color="{LINK}">{shown}</a>'
        if isinstance(obj, BuildPath) and target.lower().startswith('bp:'):
            return f'<a href="#{obj.anchor}" color="{LINK}">{escape(label or f"Build Path {obj.num}")}</a>'
        shown = escape(label or (target.split(':', 1)[1] if re.match(r'[a-z-]+:', target) else target))   # [[kind:Name]] shows Name
        if obj is None: return shown
        anchor = getattr(obj, 'anchor', None)
        if anchor and isinstance(anchor, str) and not isinstance(obj, dict):
            return f'<a href="#{anchor}" color="{LINK}">{shown}</a>'
        u = obj.get('url') if isinstance(obj, dict) else ''
        return f'<a href="{escape(u)}" color="{LINK}">{shown}</a>' if u else shown

    def P(self, text, st=BODY):
        return Paragraph(self.md(text), st)




def tag(txt, kind):
    txt = escape(txt).replace(' ', '&nbsp;')
    return f'<font backColor="{TAG_HEX[kind]}" color="white" face="SS-B" size="6.4">&nbsp;{txt}&nbsp;</font>'


# ------------------------------------------------------------------ flowables
class Anchor(Flowable):
    """Zero-height marker: records its page and adds a PDF destination (and optional outline entry)."""
    def __init__(self, ctx, key, outline=None, level=0):
        Flowable.__init__(self); self.ctx, self.key, self.outline, self.level = ctx, key, outline, level
        self.width = self.height = 0

    def wrap(self, aw, ah): return 0, 0

    def draw(self):
        c = self.canv
        c.bookmarkPage(self.key)
        self.ctx.rec.setdefault(self.key, c.getPageNumber())
        if self.outline:
            c.addOutlineEntry(self.outline, self.key, self.level, closed=self.level > 0)


class ChapterEnd(Flowable):
    """Zero-height marker at a chapter's start (start=True) or after its last block: records the page, and for the end
    how far down that page it sits, so render() can spot a chapter whose last lines spill onto a page of their own and
    lay it out again tighter."""
    def __init__(self, ctx, key, start=False):
        Flowable.__init__(self); self.ctx, self.key, self.start = ctx, key, start
        self.width = self.height = 0

    def wrap(self, aw, ah): return 0, 0

    def drawOn(self, canvas, x, y, _sW=0):
        if self.start:
            self.ctx.starts[self.key] = canvas.getPageNumber()
        else:
            self.ctx.ends[self.key] = (canvas.getPageNumber(), (M + 0.05 * inch + FRAME_H - y) / FRAME_H)

    def draw(self): pass


class Banner(Flowable):
    def __init__(self, ctx, chapter):
        Flowable.__init__(self); self.ctx, self.ch = ctx, chapter

    def wrap(self, aw, ah):
        self.W = aw; return aw, (30 if self.ctx.g.compact else 64)

    def draw(self):
        c = self.canv; ch = self.ch
        c.bookmarkPage(ch.key)
        self.ctx.rec.setdefault(ch.key, c.getPageNumber())
        c.addOutlineEntry(f'{ch.num}  {ch.title}' if ch.num else ch.title, ch.key, 0, closed=True)
        c._cg_section = ch.title
        if self.ctx.g.compact:
            self._slim(c, ch); return
        c.setFillColor(NAVY); c.roundRect(0, 6, self.W, 56, 7, stroke=0, fill=1)
        x = 16
        if ch.num:
            c.setFillColor(GOLD); c.circle(32, 34, 17, stroke=0, fill=1)
            c.setFillColor(NAVY); c.setFont('Lora-B', 15 if len(ch.num) < 2 else 13); c.drawCentredString(32, 29, ch.num)
            x = 60
        c.setFillColor(colors.white); c.setFont('Lora-B', 19); c.drawString(x, 38, ch.title)
        # Shrink a long subtitle to fit the banner; below 7.5 pt it is a content problem, so say so.
        room, size = self.W - x - 12, 9.6
        while size > 7.5 and stringWidth(ch.subtitle, 'Lora-I', size) > room:
            size -= 0.2
        if stringWidth(ch.subtitle, 'Lora-I', size) > room:
            print(f'WARNING: chapter subtitle too long for the banner, shorten it: {ch.title!r}', file=sys.stderr)
        c.setFillColor(GOLD); c.setFont('Lora-I', size); c.drawString(x, 21, ch.subtitle)


    def _slim(self, c, ch):
        """Compact guides: one navy bar, 'N  Title' and the subtitle beside it (shrunk to fit)."""
        c.setFillColor(NAVY); c.roundRect(0, 3, self.W, 24, 5, stroke=0, fill=1)
        label = f'{ch.num}  {ch.title}' if ch.num else ch.title
        c.setFillColor(colors.white); c.setFont('Lora-B', 12.5); c.drawString(10, 10.5, label)
        x = 10 + stringWidth(label, 'Lora-B', 12.5) + 12
        room, size = self.W - x - 10, 8.6
        while size > 6.8 and stringWidth(ch.subtitle, 'Lora-I', size) > room:
            size -= 0.2
        if stringWidth(ch.subtitle, 'Lora-I', size) > room:
            print(f'WARNING: chapter subtitle too long for the banner, shorten it: {ch.title!r}', file=sys.stderr)
        c.setFillColor(GOLD); c.setFont('Lora-I', size); c.drawString(x, 11, ch.subtitle)


class TitleBlock(Flowable):
    """Compact guides: the title at the top of page 1 in place of a cover. Also the 'contents' destination."""
    def __init__(self, ctx):
        Flowable.__init__(self); self.ctx = ctx

    def wrap(self, aw, ah):
        self.W = aw; return aw, 74

    def draw(self):
        c, g = self.canv, self.ctx.g
        c.bookmarkPage('contents')
        self.ctx.rec.setdefault('contents', c.getPageNumber())
        c.addOutlineEntry(g.title, 'contents', 0)
        c.setFillColor(NAVY); c.roundRect(0, 4, self.W, 70, 8, stroke=0, fill=1)
        c.setStrokeColor(GOLD); c.setLineWidth(0.8); c.roundRect(4, 8, self.W - 8, 62, 6, stroke=1, fill=0)
        c.setFillColor(colors.white); c.setFont('Lora-B', 22); c.drawString(16, 44, g.title)
        size = 10
        while size > 7.5 and stringWidth(g.tagline, 'Lora-I', size) > self.W - 32: size -= 0.2
        c.setFillColor(H('#d8d2c4')); c.setFont('Lora-I', size); c.drawString(16, 28, g.tagline)
        c.setFillColor(GOLD); c.setFont('SS-SB', 7); c.drawString(16, 15, f'Version {g.version} · {g.date} · MathFinder 1st Edition only · Unofficial · OGL 1.0a, see the license pages')
        if g.cover_topics:
            c.drawRightString(self.W - 16, 15, g.cover_topics)


class PathHeader(Flowable):
    def __init__(self, ctx, bp, num):
        Flowable.__init__(self); self.ctx, self.bp, self.num = ctx, bp, num

    def wrap(self, aw, ah):
        self.W = aw; return aw, 34

    def draw(self):
        c = self.canv; bp = self.bp
        c.bookmarkPage(bp.anchor)
        self.ctx.rec.setdefault(bp.anchor, c.getPageNumber())
        c.addOutlineEntry(f'{self.num}. {bp.name}', bp.anchor, 1)
        c.setFillColor(NAVY2); c.roundRect(0, 2, self.W, 30, 5, stroke=0, fill=1)
        c.setFillColor(RC[bp.rating]); c.roundRect(self.W - 74, 6, 68, 22, 4, stroke=0, fill=1)
        c.setFillColor(colors.white); c.setFont('SS-B', 12); c.drawString(self.W - 68, 12.5, str(bp.rating))
        c.setFont('SS-B', 6.6); c.drawString(self.W - 56, 13.5, RLABEL[bp.rating].upper())
        c.setFillColor(GOLD); c.setFont('Lora-B', 10.5); c.drawString(10, 12.5, f'{self.num}')
        c.setFillColor(colors.white); c.setFont('Lora-B', 12.5); c.drawString(30, 12, bp.name)


# ------------------------------------------------------------------ tables
def base_style(header=True):
    st = [('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 4), ('RIGHTPADDING', (0, 0), (-1, -1), 4),
          ('TOPPADDING', (0, 0), (-1, -1), 1.4 if TIGHT[0] else 2.4), ('BOTTOMPADDING', (0, 0), (-1, -1), 1.8 if TIGHT[0] else 3),
          ('LINEBELOW', (0, 0), (-1, -1), 0.35, RULE)]
    if header: st.append(('BACKGROUND', (0, 0), (-1, 0), NAVY))
    return st


def heading(markup, style, room=1.0):
    """A heading that never sits alone at the foot of a page."""
    return [CondPageBreak(room * inch), Paragraph(markup, style)]


class CondBreakForTable(CondPageBreak):
    """CondPageBreak sized to keep a table title with the rows keep_ends holds together at a table's top (the header and
    the first two body rows), however tall they are. A smaller count let a title sit alone at a page foot."""

    def __init__(self, head, table, room=1.0 * inch, rows=3):
        CondPageBreak.__init__(self, room)
        self.head, self.table, self.room, self.rows = head, table, room, rows

    def wrap(self, availWidth, availHeight):
        _, hh = self.head.wrap(availWidth, availHeight)
        self.table.wrap(availWidth, 10 ** 6)
        rows = getattr(self.table, '_rowHeights', None) or []
        self.height = max(self.room, hh + self.head.getSpaceBefore() + self.head.getSpaceAfter() + sum(rows[:self.rows]) + 2)
        return CondPageBreak.wrap(self, availWidth, availHeight)


def titled_table(markup, style, table):
    """A table title (H3) that is never left at a page foot without the table's first row."""
    head = Paragraph(markup, style)
    return [CondBreakForTable(head, table), head, table]


def keep_ends(st, nrows, header=True, head=2, tail=3):
    """Table-style commands that stop a split from stranding a table's first or last rows: the header stays with the
    first `head` rows, and the last `tail` rows stay together (so a chapter never spills 1 to 3 rows onto a page alone).
    nrows counts every row, header included. Short tables are left alone (they rarely split, and must stay splittable)."""
    body = nrows - (1 if header else 0)
    if body < 4: return st
    tail = min(tail, body - 2)
    st.append(('NOSPLIT', (0, 0), (-1, min(head, body - tail) - (0 if header else 1))))
    st.append(('NOSPLIT', (0, nrows - tail), (-1, nrows - 1)))
    return st


def add_foot(data, st, foot):
    """Append a chapter's closing note to the table above it as an unruled full-width row, so keep_ends holds the note
    together with the table's last rows instead of letting it spill onto a page of its own. Returns the tail to keep."""
    if foot is None: return 3
    n = len(data[0])
    data.append([foot] + [''] * (n - 1))
    r = len(data) - 1
    st += [('SPAN', (0, r), (-1, r)), ('BACKGROUND', (0, r), (-1, r), colors.white), ('LINEBELOW', (0, r), (-1, r), 0, colors.white),
           ('LEFTPADDING', (0, r), (-1, r), 0), ('RIGHTPADDING', (0, r), (-1, r), 0), ('TOPPADDING', (0, r), (-1, r), 6)]
    return 4


def ptable(ctx, headers, rows, widths, small=True, zebra=True, extra=None, header_bg=None, foot=None):
    """Cells are reportlab markup (or flowables). Callers run authored text through ctx.md first."""
    fs = TCS if small == 'tiny' else TC
    data = []
    if headers: data.append([Paragraph(h, TH) for h in headers])
    for row in rows:
        data.append([c if isinstance(c, Flowable) else Paragraph(str(c), fs) for c in row])
    st = base_style(bool(headers))
    if header_bg and headers: st.append(('BACKGROUND', (0, 0), (-1, 0), header_bg))
    if zebra:
        for i in range(1 if headers else 0, len(data)):
            if (i - (1 if headers else 0)) % 2 == 1: st.append(('BACKGROUND', (0, i), (-1, i), ROWALT))
    if extra: st += extra
    tail = add_foot(data, st, foot)
    keep_ends(st, len(data), bool(headers), tail=tail)
    t = Table(data, colWidths=[w * FW if w <= 1 else w for w in widths], repeatRows=1 if headers else 0, splitByRow=1)
    t.setStyle(TableStyle(st))
    return t


def callout(ctx, kind, title, body):
    strip, bg = LABEL.get(kind, LABEL['note'])
    rows = [[Paragraph(f'<font face="SS-B" color="white" size="8.4">{escape(title).upper()}</font>', S('ct', leading=10.5, spaceAfter=0))]]
    for x in body:
        if isinstance(x, str):
            rows.append([ctx.P(x, SMALL)])
        else:
            rows.append([[Paragraph(ctx.md(i), BULS, bulletText='•') for i in x[1]]])
    t = Table(rows, colWidths=[FW], splitByRow=1)
    st = [('BACKGROUND', (0, 0), (-1, 0), strip), ('BACKGROUND', (0, 1), (-1, -1), bg),
          ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 8),
          ('TOPPADDING', (0, 0), (-1, -1), 2.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
          ('TOPPADDING', (0, 0), (-1, 0), 3.5), ('BOTTOMPADDING', (0, 0), (-1, 0), 3.5),
          ('BOTTOMPADDING', (0, -1), (-1, -1), 6), ('LINEBEFORE', (0, 0), (0, -1), 3, strip),
          ('NOSPLIT', (0, 0), (-1, min(1, len(rows) - 1)))]   # never strand the title at a page foot
    t.setStyle(TableStyle(st))
    return [t, Spacer(1, 6)]


def rating_cell(r, big=True):
    if r is None:
        return Paragraph('<font face="SS-B" size="8" color="white">—</font>', S('rc0', alignment=1, spaceAfter=0))
    if not big:
        return Paragraph(f'<font face="SS-B" size="9.5" color="white">{r}</font>', S('rcs', alignment=1, leading=10.5, spaceAfter=0))
    return [Paragraph(str(r), RNUM), Paragraph(RLABEL[r].upper(), RLAB)]


def entry_name(ctx, e, extra='', st=None):
    h = e.hit or {}
    nm = escape(e.opts.get('show') or e.name)   # show=: a shorter label where the heading already says it (racial traits under their race)
    url = h.get('url')
    t = f'<a name="{e.anchor}"/><onDraw name="cg_rec" label="{e.anchor}"/><font face="SS-B">' + \
        (f'<a href="{escape(url)}" color="{LINK}">{nm}</a>' if url else nm) + '</font>'
    bits = []
    if h.get('books'):
        b = [re.sub(r' p\d+$', '', x) for x in h['books']]
        b = list(dict.fromkeys(b))
        bits.append(escape(', '.join(b[:2])))
    if e.lvl: bits.append(f'{ctx.g.lvl_label} {e.lvl}')
    if 'tags' in h and ('3.5e' in h['tags'] or '3.5e-reprint' in h['tags']): bits.append('[3.5e-era, reprinted]' if '3.5e-reprint' in h['tags'] else '[3.5e-era]')
    if extra and e.opts.get(extra): bits.append(escape(e.opts[extra]))
    if bits: t += f'<br/><font size="6.8" color="{GREY_HEX}">{" · ".join(bits)}</font>'
    if e.opts.get('community'):
        t += f'<br/><font size="6.6" color="#8a8e98">{escape(e.opts["community"])}</font>'
    return Paragraph(t, st or TC)


def entry_note(ctx, e, st=TC):
    t = ctx.md(e.note)
    flags = []
    if has_faq(ctx, e): flags.append(tag('OFFICIAL FAQ', 'faq'))
    for n in e.asks:
        flags.append(f'<a href="#ask-{n}">{tag(f"ASK YOUR GM #{n}", "ask")}</a>')
    if flags: t += ' ' + ' '.join(flags)
    ei = e.eitr
    if ei:
        lab = 'removed' if ei['removed'] else f'{ei["rating"]} ({RLABEL[ei["rating"]]})'
        t += f'<br/><font color="#2f8f8a"><font face="SS-B">THIRD-PARTY · EitR: {lab}.</font> {ctx.md(ei["note"])}</font>'
    return Paragraph(t, st)


def rated_table(ctx, block, foot=None):
    data = [[Paragraph('Rating', TH), Paragraph('Option · source', TH), Paragraph('Why', TH)]]
    st = base_style()
    for i, e in enumerate(block.entries, start=1):
        data.append([rating_cell(e.rating), entry_name(ctx, e, block.extra), entry_note(ctx, e)])
        st += [('BACKGROUND', (0, i), (0, i), RC[e.rating]), ('VALIGN', (0, i), (0, i), 'MIDDLE')]
        if i % 2 == 0: st.append(('BACKGROUND', (1, i), (-1, i), ROWALT))
    tail = add_foot(data, st, foot)
    keep_ends(st, len(data), tail=tail)
    t = Table(data, colWidths=[0.62 * inch, 2.05 * inch, FW - 2.67 * inch], repeatRows=1, splitByRow=1)
    t.setStyle(TableStyle(st))
    return t


def rated_table_compact(ctx, block, foot=None):
    """A dense rated table (small type, narrow rating cell) for long lists such as every racial trait of a race."""
    data = [[Paragraph('', TH), Paragraph('Option · source', TH), Paragraph('Why', TH)]]
    st = base_style()
    for i, e in enumerate(block.entries, start=1):
        data.append([rating_cell(e.rating, big=False), entry_name(ctx, e, block.extra, TCS), entry_note(ctx, e, TCS)])
        st += [('BACKGROUND', (0, i), (0, i), RC[e.rating]), ('VALIGN', (0, i), (0, i), 'MIDDLE')]
        if i % 2 == 0: st.append(('BACKGROUND', (1, i), (-1, i), ROWALT))
    st += [('TOPPADDING', (0, 0), (-1, -1), 1.6), ('BOTTOMPADDING', (0, 0), (-1, -1), 2)]
    tail = add_foot(data, st, foot)
    keep_ends(st, len(data), tail=tail)
    t = Table(data, colWidths=[0.3 * inch, 2.05 * inch, FW - 2.35 * inch], repeatRows=1, splitByRow=1)
    t.setStyle(TableStyle(st))
    return t


def spell_meta(rec):
    bits = [SCHOOL_ABBR.get(rec.get('sch', ''), rec.get('sch', ''))]
    sv = (rec.get('save') or '').strip()
    if sv and sv.lower() not in ('none', 'no'): bits.append(sv.split(';')[0].replace(' (harmless)', ' (h)')[:26])
    sr = (rec.get('sr') or '').strip().lower()
    if sr.startswith('no'): bits.append('no SR')
    return ' · '.join(bits)


def spell_table(ctx, block):
    data = [[Paragraph('', TH), Paragraph(f'Level {block.level}', TH), Paragraph('Why', TH)]]
    st = base_style()
    for i, e in enumerate(block.entries, start=1):
        h = e.hit or {}
        nm = escape(e.name)
        url = h.get('url')
        name = f'<a name="{e.anchor}"/><onDraw name="cg_rec" label="{e.anchor}"/><font face="SS-B">' + \
               (f'<a href="{escape(url)}" color="{LINK}">{nm}</a>' if url else nm) + '</font>'
        if h: name += f'<br/><font size="6.6" color="{GREY_HEX}">{escape(spell_meta(h["rec"]))}</font>'
        if e.opts.get('community'):
            name += f'<br/><font size="6.4" color="#8a8e98">{escape(e.opts["community"])}</font>'
        data.append([rating_cell(e.rating, big=False), Paragraph(name, TCS), entry_note(ctx, e, TCS)])
        st += [('BACKGROUND', (0, i), (0, i), RC[e.rating]), ('VALIGN', (0, i), (0, i), 'MIDDLE')]
        if i % 2 == 0: st.append(('BACKGROUND', (1, i), (-1, i), ROWALT))
    st += [('TOPPADDING', (0, 0), (-1, -1), 1.6), ('BOTTOMPADDING', (0, 0), (-1, -1), 2)]
    keep_ends(st, len(data))
    t = Table(data, colWidths=[0.3 * inch, 1.95 * inch, FW - 2.25 * inch], repeatRows=1, splitByRow=1)
    t.setStyle(TableStyle(st))
    return t


def rest_list(ctx, block):
    if not block.rest: return []
    items = []
    for r in block.rest:
        u = ctx.ref.url(r)
        nm = escape(r['n'])
        items.append((f'<a href="{escape(u)}" color="{LINK}">{nm}</a>' if u else nm) +
                     f' <font color="#9a9ea8" size="6">{SCHOOL_ABBR.get(r.get("sch", ""), "")}</font>')
    ncol = 3
    per = math.ceil(len(items) / ncol)
    cols = [items[i * per:(i + 1) * per] for i in range(ncol)]
    st = S('rest', fontSize=7.3, leading=8.9, spaceAfter=0)
    rows = []
    for j in range(per):
        rows.append([Paragraph(cols[i][j], st) if j < len(cols[i]) else '' for i in range(ncol)])
    t = Table(rows, colWidths=[FW / ncol] * ncol, splitByRow=1)
    t.setStyle(TableStyle(keep_ends([('LEFTPADDING', (0, 0), (-1, -1), 3), ('RIGHTPADDING', (0, 0), (-1, -1), 3),
                                     ('TOPPADDING', (0, 0), (-1, -1), 0.6), ('BOTTOMPADDING', (0, 0), (-1, -1), 0.6)],
                                    len(rows), header=False)))
    head = Paragraph(f'<font face="SS-B" color="#1f2433">Also on the level-{block.level} list ({len(block.rest)} spells, not rated)</font>'
                     f'<font color="{GREY_HEX}">: narrow, campaign-specific or outclassed by a rated spell of the same level. '
                     'Each name links to its rules.</font>', SMALL)
    return [Spacer(1, 3), head, t, Spacer(1, 8)]


# ------------------------------------------------------------------ build paths
def build_path(ctx, bp, num):
    fl = [Spacer(1, 4), CondPageBreak(2.4 * inch), PathHeader(ctx, bp, num), Spacer(1, 3)]
    fl.append(Paragraph(f'<font face="Lora-I" size="10" color="#2a3043">{ctx.md(bp.pitch)}</font>', S('pitch', leading=13.2, spaceAfter=3)))
    meta = f'<font face="SS-B">Comes online:</font> {ctx.md(bp.online)}'
    if bp.tags: meta += f' &nbsp;<font color="{GREY_HEX}">· {escape(" · ".join(bp.tags))}</font>'
    fl.append(Paragraph(meta, SMALL))
    fl.append(Paragraph(f'<font face="SS-B">In play.</font> {ctx.md(bp.round)}', SMALL))
    rows = [[f'<font face="SS-B">{escape(k)}</font>', ctx.md(v)] for k, v in bp.build]
    if bp.multiclass: rows.append(['<font face="SS-B">Multiclass</font>', ctx.md(bp.multiclass)])
    fl.append(ptable(ctx, None, rows, [1.05 * inch, FW - 1.05 * inch], zebra=True, small='tiny'))
    fl.append(Spacer(1, 3))
    lv = [[f'<font face="SS-B">{escape(str(l))}</font>', ctx.md(t)] for l, t in bp.levels]
    half = math.ceil(len(lv) / 2)
    left, right = lv[:half], lv[half:]
    rows = []
    for i in range(half):
        a = left[i]; b = right[i] if i < len(right) else ['', '']
        rows.append([a[0], a[1], b[0], b[1]])
    head_part = fl[2:]                 # header, pitch and build table; kept on one page with the level table below
    fl = [ptable(ctx, [ctx.g.lvl_label, 'Key pick', ctx.g.lvl_label, 'Key pick'], rows,
                 [0.34 * inch, FW / 2 - 0.34 * inch, 0.34 * inch, FW / 2 - 0.34 * inch], small='tiny', header_bg=NAVY2),
          Spacer(1, 3)]
    if bp.items:
        its = '; '.join(f'{ctx.md(i)} <font color="{GREY_HEX}">({ctx.md(w)})</font>' if w else ctx.md(i) for i, w in bp.items)
        fl.append(Paragraph(f'<font face="SS-B">Key items:</font> {its}.', SMALL))
    if bp.weak:
        fl.append(Paragraph('<font face="SS-B">Weak points:</font> ' + ' '.join(ctx.md(w) for w in bp.weak), SMALL))
    e = bp.eitr or 'No change: this path works the same with EitR on.'
    fl.append(Paragraph(f'{tag("THIRD-PARTY · EitR", "eitr")} <font color="#2f8f8a">{ctx.md(e)}</font>', SMALL))
    if bp.ask:
        fl.append(Paragraph(' '.join(f'<a href="#ask-{n}">{tag(f"ASK YOUR GM #{n}", "ask")}</a> {escape(ctx.g.ask[n - 1].title)}' for n in bp.ask), SMALL))
    # One block: a path that doesn't fit the rest of the page starts on the next one, so its header is never split from its level
    # table. A path longer than a page starts on a fresh page and splits there.
    return [Spacer(1, 4), KeepTogether(head_part + fl), Spacer(1, 8)]


# ------------------------------------------------------------------ sample build
def has_faq(ctx, e):
    """OFFICIAL FAQ tag. A class record's FAQ flag covers the whole class, so an entry that resolves to a class is
    tagged when it is that class (a prestige class or dip) or when the FAQ chapter names it; a class feature or
    performance that merely lives in the class record is not."""
    if not (e.hit and e.hit['rec'].get('faq')): return False
    if e.hit['cat'] != 'classes': return True
    if norm(e.hit['name']) == norm(e.name): return True
    return any(e.name in ents for _, _, ents in ctx.g.faqs)


def class_key(g):
    """The key a sample build uses for its class choices ('wizard', 'bard'): the guide's archetype class key."""
    return (g.arch_cls or g.cls).lower()


def fmt_choice(v):
    """A class-choice value from a sample build: list, {level: choice} dict, or plain value."""
    if isinstance(v, list): return ', '.join(map(str, v))
    if isinstance(v, dict): return ', '.join(f'{str(k).replace("_", " ")}: {fmt_choice(x)}' for k, x in v.items())
    return '—' if v is None else str(v)


def fmt_gp(x):
    if x is None: return ''
    return f'{x:,.0f}' if float(x).is_integer() else f'{x:,.1f}'


def sample_build(ctx, sb):
    b = sb.build
    fl = []
    anchor = 'b-' + re.sub(r'[^a-z0-9]+', '-', b['name'].lower()).strip('-')
    fl.append(Anchor(ctx, anchor, b['name'], 1))
    fl += heading(escape(b['name']), H2, room=2.2)   # keep the name, class line and stat block together
    sm = b.get('summary', {})
    cls = ' / '.join(f'{c[0]} {c[1]}' + (f' ({c[2]})' if len(c) > 2 else '') for c in b['classes'])
    fl.append(Paragraph(f'<font face="SS-B">{escape(cls)}</font> · {escape(b.get("alignment", ""))} · '
                        f'{escape(b.get("size", ""))} · {escape(b.get("standard", ""))}', SMALL))
    if sm:
        keys = [('hp_raw', 'HP (RAW)'), ('hp_house_rule', 'HP (HOUSE RULE)'), ('ac', 'AC'), ('touch', 'Touch'), ('flat_footed', 'Flat'),
                ('init', 'Init'), ('fort', 'Fort'), ('ref', 'Ref'), ('will', 'Will'), ('bab', 'BAB'), ('cmb', 'CMB'), ('cmd', 'CMD'),
                ('caster_level', 'CL'), ('concentration', 'Conc.')]
        cells = [(lab, sm[k]) for k, lab in keys if k in sm]
        hdr = [Paragraph(l, TH) for l, _ in cells]
        val = [Paragraph(f'<font face="SS-B">{escape(str(v))}</font>', S('sv', fontSize=9, alignment=1, spaceAfter=0)) for _, v in cells]
        t = Table([hdr, val], colWidths=[FW / len(cells)] * len(cells))
        t.setStyle(TableStyle(base_style() + [('ALIGN', (0, 0), (-1, -1), 'CENTER')]))
        fl += [t, Spacer(1, 5)]
        extra = {k: v for k, v in sm.items() if k not in dict(keys) and not isinstance(v, dict)}
        if extra:
            fl.append(Paragraph(' · '.join(f'{escape(k.replace("_", " "))}: <b>{escape(str(v))}</b>' for k, v in extra.items()), TINY))
        final = sm.get('final_scores') or sm.get('final_abilities')   # older build files use final_abilities
        if isinstance(final, dict):
            fl.append(Paragraph('Final scores: ' + ', '.join(f'{k} {v}' for k, v in final.items()), TINY))
    # ability scores and race
    pb = b.get('point_buy', {})
    rows = [['Point buy', ', '.join(f'{k} {v}' for k, v in pb.items())]]
    if b.get('ability_increases'): rows.append(['Level increases', ', '.join(f'{k}: {v}' for k, v in b['ability_increases'].items())])
    if b.get('inherent_bonuses'): rows.append(['Inherent', ', '.join(f'{k} +{v}' for k, v in b['inherent_bonuses'].items())])
    r = b.get('race', {})
    if isinstance(r, dict) and r:
        rows.append(['Race', f'{r.get("name", "")}' + (f' (custom, {r.get("rp")} RP, {r.get("power", "")})' if r.get('custom') else '')])
    if b.get('traits'): rows.append(['Traits', ', '.join(b['traits'])])
    if b.get('favored_class_bonus'): rows.append(['Favored class', b['favored_class_bonus']])
    for k, v in (b.get(class_key(ctx.g)) or {}).items():
        rows.append([k.replace('_', ' ').capitalize(), fmt_choice(v)])
    for k, label in ctx.g.sample_choices:
        if b.get(k): rows.append([label, fmt_choice(b[k])])
    fl += [ptable(ctx, None, [[f'<b>{escape(a)}</b>', escape(c)] for a, c in rows], [1.3 * inch, FW - 1.3 * inch], small='tiny'), Spacer(1, 5)]
    if isinstance(r, dict) and r.get('traits'):
        fl += heading('Race traits', H3)
        fl.append(ptable(ctx, ['Category', 'Choice', 'RP', 'Effect'],
                         [[escape(t['category']), escape(t['choice']), str(t['rp']), escape(t.get('effect', ''))] for t in r['traits']],
                         [1.4 * inch, 1.7 * inch, 0.35 * inch, FW - 3.45 * inch], small='tiny'))
    fl += heading('Level by level', H3)
    lrows = []
    for L in b.get('levels', []):
        bits = ', '.join(L.get('feats', [])) or '—'
        if L.get('ability_increase'): bits += f' · +1 {L["ability_increase"]}'
        if L.get('note'): bits += f' · {L["note"]}'
        lrows.append([str(L['lvl']), escape(L.get('class', '')), escape(bits)])
    fl.append(ptable(ctx, ['Lvl', 'Class', 'Feats and choices'], lrows, [0.4 * inch, 1.1 * inch, FW - 1.5 * inch], small='tiny'))
    if b.get('skills'):
        fl.append(Paragraph('Skills: ' + ', '.join(f'{k} {v}' for k, v in b['skills'].items()) +
                            (f'. Headband skills: {", ".join(b["headband_skills"])}.' if b.get('headband_skills') else '.'), TINY))
    if b.get('gear'):
        fl += heading('Gear', H3)
        g = [[escape(x['item']), fmt_gp(x.get('market')), fmt_gp(x.get('paid')), escape(x.get('how', '')), escape(x.get('note', ''))] for x in b['gear']]
        tt = b.get('gear_totals', {})
        g.append(['<b>Total</b>', f'<b>{fmt_gp(tt.get("market"))}</b>', f'<b>{fmt_gp(tt.get("paid"))}</b>', '',
                  f'Unspent {fmt_gp(tt.get("unspent"))} gp' + (f' of {fmt_gp(tt["budget"])} gp' if tt.get('budget') else '')])
        fl.append(ptable(ctx, ['Item', 'Market', 'Paid', 'How', 'Note'], g,
                         [2.0 * inch, 0.65 * inch, 0.65 * inch, 0.6 * inch, FW - 3.9 * inch], small='tiny'))
    for key, title in (('spells_prepared', 'Spells prepared'), ('spells_known', 'Spells known')):
        if not b.get(key): continue
        fl += heading(title, H3)
        per_day = b.get('spells_per_day') or {}
        fl.append(ptable(ctx, ['Lvl', 'Spells'] + (['Per day'] if per_day else []),
                         [[k, escape(', '.join(v))] + ([str(per_day.get(k, '—'))] if per_day else []) for k, v in b[key].items()],
                         [0.4 * inch, FW - 0.4 * inch - (0.6 * inch if per_day else 0)] + ([0.6 * inch] if per_day else []), small='tiny'))
    if sb.tactics:
        fl += heading('Tactics', H3)
        fl += [Paragraph(ctx.md(t), BULS, bulletText='•') for t in sb.tactics]
    if b.get('rulings'):
        fl += heading('Rulings', H3)
        out = []
        for t in b['rulings']:
            t2 = escape(t)
            # the coloured label stands for "HOUSE RULE:" / "ASK YOUR GM:", so its colon is dropped
            t2 = re.sub(r'(HOUSE RULE|ASK YOUR GM) ?:?', lambda m: tag(m.group(1), 'house' if m.group(1) == 'HOUSE RULE' else 'ask'), t2)
            out.append(Paragraph(t2, BULS, bulletText='•'))
        fl += out
    for n in sb.notes: fl.append(ctx.P(n, SMALL))
    return fl


# ------------------------------------------------------------------ auto blocks
def contents(ctx):
    g = ctx.g
    fl = [Paragraph('<a name="contents"/>Contents', S('ctt', fontName='Lora-B', fontSize=22, leading=26, textColor=NAVY, spaceAfter=10))]
    rows = []
    for c in g.chapters:
        if not c.in_json and not c.num: continue
        p = ctx.page(c.key) or ''
        rows.append([f'<font face="SS-B" color="{GOLD_HEX}">{c.num}</font>',
                     f'<a href="#{c.key}" color="#1f2433"><font face="SS-SB">{escape(c.title)}</font></a> '
                     f'<font color="{GREY_HEX}" size="7.4">{escape(c.subtitle)}</font>', f'<a href="#{c.key}">{p}</a>'])
    fl.append(ptable(ctx, None, rows, [0.4 * inch, FW - 0.9 * inch, 0.5 * inch], zebra=True))
    paths = list(g.paths())
    if paths:
        fl += heading('Build Paths', H3)
        rows = []
        for i, bp in enumerate(paths, 1):
            rows.append([str(i), f'<a href="#{bp.anchor}" color="#1f2433">{escape(bp.name)}</a>', f'{ctx.page(bp.anchor) or ""}'])
        half = math.ceil(len(rows) / 2)
        L, R = rows[:half], rows[half:]
        rr = [L[i] + (R[i] if i < len(R) else ['', '', '']) for i in range(half)]
        fl.append(ptable(ctx, None, rr, [0.25 * inch, FW / 2 - 0.65 * inch, 0.4 * inch] * 2, small='tiny'))
    return fl


def path_index(ctx):
    rows = []
    for i, bp in enumerate(ctx.g.paths(), 1):
        rows.append([rating_cell(bp.rating, big=False), f'<a href="#{bp.anchor}" color="{LINK}"><b>{i}. {escape(bp.name)}</b></a>',
                     ctx.md(re.split(r'(?<=[a-z\)\]])\. (?=[A-Z])', bp.pitch)[0].rstrip('.') + '.'), escape(', '.join(bp.tags)), str(ctx.page(bp.anchor) or '')])
    st = []
    for i, bp in enumerate(ctx.g.paths(), 1):
        st += [('BACKGROUND', (0, i), (0, i), RC[bp.rating]), ('VALIGN', (0, i), (0, i), 'MIDDLE')]
    fl = []
    if any(lbl.lower().startswith('scores') for bp in ctx.g.paths() for lbl, _ in bp.build):
        fl += [Paragraph(f'<b>Ability scores</b> are a {ctx.g.point_buy}-point buy unless a path says otherwise. A racial change is written '
                         f'Str 18 (16 + 2); a plain number is the score before racial modifiers.', SMALL), Spacer(1, 4)]
    return fl + [ptable(ctx, ['', 'Path', 'The idea', 'Role', 'Page'], rows,
                        [0.3 * inch, 1.9 * inch, FW - 3.6 * inch, 1.0 * inch, 0.4 * inch], small='tiny', extra=st, zebra=False), Spacer(1, 6)]


def eitr_table(ctx):
    g = ctx.g
    rows = []
    for e in g.entries():
        ei = e.eitr
        if not ei: continue
        was = f'{e.rating}' if e.rating else '—'
        now = 'removed' if ei['removed'] else str(ei['rating'])
        rows.append([f'<a href="#{e.anchor}" color="{LINK}">{escape(e.name)}</a> <font color="{GREY_HEX}" size="6.4">{e.kind}</font>',
                     f'{was} → {now}', ctx.md(ei['note']), str(ctx.page(e.anchor) or '')])
    for bp in g.paths():
        if bp.eitr:
            rows.append([f'<a href="#{bp.anchor}" color="{LINK}">{escape(bp.name)}</a> <font color="{GREY_HEX}" size="6.4">build path</font>',
                         'changes', ctx.md(bp.eitr), str(ctx.page(bp.anchor) or '')])
    for what, how, where in g.eitr_extra:
        rows.append([ctx.md(what), 'changes', ctx.md(how), escape(where)])
    fl = []
    if g.eitr_not_dependent:  # short scope line first, so it never spills alone onto a new page
        fl += [Paragraph('<b>Does not depend on EitR:</b> ' + ctx.md('; '.join(g.eitr_not_dependent)) + '.', SMALL), Spacer(1, 4)]
    fl.append(ptable(ctx, ['Depends on EitR', 'Rating', 'What changes', 'Page'], rows,
                     [1.9 * inch, 0.6 * inch, FW - 2.95 * inch, 0.45 * inch], small='tiny', header_bg=LABEL['eitr'][0]))
    return fl


def ask_list(ctx):
    g = ctx.g
    uses = {}
    for e in g.entries():
        for n in e.asks: uses.setdefault(n, []).append((e.name, e.anchor))
    for bp in g.paths():
        for n in bp.ask: uses.setdefault(n, []).append((bp.name, bp.anchor))
    fl = []
    # In a tight chapter (its last item spilled onto a page of its own) the item titles drop to a compact heading.
    title_style = ParagraphStyle('h3-ask-t', parent=H3, fontSize=9.4, leading=11.5, spaceBefore=2, spaceAfter=1) if TIGHT[0] else H3
    for a in g.ask:
        item = [Paragraph(f'<a name="ask-{a.n}"/><onDraw name="cg_rec" label="ask-{a.n}"/>{a.n}. {escape(a.title)}', title_style),
                ctx.P(a.text, SMALL)]
        if uses.get(a.n):
            item.append(Paragraph('Entries: ' + ', '.join(f'<a href="#{an}" color="{LINK}">{escape(nm)}</a>' for nm, an in uses[a.n]), TINY))
        fl.append(KeepTogether(item))     # a title never sits at a page foot without its text
    return fl


def faq_list(ctx):
    fl = []
    for title, text, ents in ctx.g.faqs:
        fl += callout(ctx, 'faq', title, [text] + ([f'Affects: ' + ', '.join(f'[[{x}]]' for x in ents)] if ents else []))
    return fl


def index(ctx):
    g = ctx.g
    ents = sorted(g.entries(), key=lambda e: (e.name.lower(), e.kind))
    rows = []
    for e in ents:
        p = ctx.page(e.anchor) or ''
        rows.append([f'<a href="#{e.anchor}" color="{LINK}">{escape(e.name)}</a>', e.kind.replace('-', ' '), str(e.rating or '—'),
                     f'<a href="#{e.anchor}">{p}</a>'])
    # Two entries per table row keeps the index short. The reference file and lines for each entry are in the JSON ("ref").
    half = math.ceil(len(rows) / 2)
    pair = [a + [''] + (rows[half + i] if half + i < len(rows) else ['', '', '', '']) for i, a in enumerate(rows[:half])]
    w = (FW - 0.15 * inch) / 2
    return [Paragraph('Every rated entry, its kind, rating and page. The JSON file lists the reference file and lines each was checked against.', SMALL),
            ptable(ctx, ['Entry', 'Kind', 'R', 'Page', '', 'Entry', 'Kind', 'R', 'Page'], pair,
                   [w - 1.45 * inch, 0.8 * inch, 0.23 * inch, 0.42 * inch, 0.15 * inch, w - 1.45 * inch, 0.8 * inch, 0.23 * inch, 0.42 * inch],
                   small='tiny')]


def feat_plans(ctx, fp):
    n = len(fp.columns)
    rows = [[str(l)] + [ctx.md(p) for p in plans] for l, plans in fp.rows]
    fl = [ptable(ctx, [ctx.g.lvl_label] + fp.columns, rows, [0.4 * inch] + [(FW - 0.4 * inch) / n] * n, small='tiny')]
    if fp.note: fl.append(ctx.P(fp.note, TINY))
    return fl


# ------------------------------------------------------------------ cover and page furniture
def _motif_book(c, cx, cy):
    """Open book with stars: casters."""
    c.setFillColor(H('#efe6d2'))
    p = c.beginPath(); p.moveTo(cx - 95, cy - 40); p.curveTo(cx - 60, cy - 25, cx - 25, cy - 25, cx, cy - 45)
    p.lineTo(cx, cy + 25); p.curveTo(cx - 25, cy + 45, cx - 60, cy + 45, cx - 95, cy + 30); p.close(); c.drawPath(p, stroke=0, fill=1)
    p = c.beginPath(); p.moveTo(cx + 95, cy - 40); p.curveTo(cx + 60, cy - 25, cx + 25, cy - 25, cx, cy - 45)
    p.lineTo(cx, cy + 25); p.curveTo(cx + 25, cy + 45, cx + 60, cy + 45, cx + 95, cy + 30); p.close(); c.drawPath(p, stroke=0, fill=1)
    c.setStrokeColor(H('#c9b99a')); c.setLineWidth(0.6)
    for i in range(5):
        y = cy + 18 - i * 9
        c.line(cx - 80, y - 4, cx - 18, y - 9); c.line(cx + 18, y - 9, cx + 80, y - 4)
    _stars(c, cx, cy, [(0, 85, 14), (-110, 70, 6), (115, 60, 7), (-70, 120, 4), (85, 115, 5), (-125, -40, 5), (120, -60, 6), (0, -120, 5)])


def _motif_sword(c, cx, cy):
    """Upright sword over a laurel, with stars: martial and mythic guides."""
    c.setFillColor(H('#efe6d2'))
    c.setStrokeColor(H('#c9b99a')); c.setLineWidth(1.2)
    c.arc(cx - 92, cy - 102, cx + 92, cy + 82, 190, 160)                   # laurel stem below the hilt
    for deg in range(196, 345, 11):                                       # leaves alternate outside and inside the stem
        a = math.radians(deg)
        for off in (-1, 1):
            r = 92 + off * 6
            x, y = cx + r * math.cos(a), cy - 10 + r * math.sin(a)
            c.saveState(); c.translate(x, y); c.rotate(deg + 90 + off * 28 * (1 if deg < 270 else -1))
            c.ellipse(-7.5, -2.8, 7.5, 2.8, stroke=0, fill=1); c.restoreState()
    c.setFillColor(H('#efe6d2'))
    p = c.beginPath(); p.moveTo(cx, cy + 112); p.lineTo(cx + 11, cy + 88); p.lineTo(cx + 11, cy - 30)
    p.lineTo(cx - 11, cy - 30); p.lineTo(cx - 11, cy + 88); p.close(); c.drawPath(p, stroke=0, fill=1)   # blade
    c.setStrokeColor(H('#c9b99a')); c.setLineWidth(0.8); c.line(cx, cy + 100, cx, cy - 26)               # fuller
    c.setFillColor(GOLD); c.roundRect(cx - 46, cy - 40, 92, 11, 4, stroke=0, fill=1)                   # crossguard
    c.setFillColor(H('#7a5a3a')); c.rect(cx - 6, cy - 78, 12, 38, stroke=0, fill=1)                     # grip
    c.setFillColor(GOLD); c.circle(cx, cy - 84, 9, stroke=0, fill=1)                                    # pommel
    _stars(c, cx, cy, [(-110, 70, 6), (115, 60, 7), (-70, 120, 4), (85, 115, 5), (-125, -40, 5), (120, -60, 6)])


def _motif_leaf(c, cx, cy):
    """A leaf under a crescent moon, with stars: nature classes (druid, ranger, hunter, shifter)."""
    c.setFillColor(H('#efe6d2'))
    p = c.beginPath(); p.moveTo(cx, cy - 95)                                   # leaf outline: two curves tip to stem
    p.curveTo(cx + 95, cy - 40, cx + 70, cy + 60, cx, cy + 105)
    p.curveTo(cx - 70, cy + 60, cx - 95, cy - 40, cx, cy - 95); p.close(); c.drawPath(p, stroke=0, fill=1)
    c.setStrokeColor(H('#c9b99a')); c.setLineWidth(1.4); c.line(cx, cy - 112, cx, cy + 92)     # stem and midrib
    c.setLineWidth(0.8)
    for i in range(5):                                                          # side veins
        y = cy - 62 + i * 30
        w = 46 - abs(i - 1.5) * 9
        c.line(cx, y, cx - w, y + 22); c.line(cx, y, cx + w, y + 22)
    c.setFillColor(GOLD); c.circle(cx + 88, cy + 92, 17, stroke=0, fill=1)        # crescent moon
    c.setFillColor(NAVY); c.circle(cx + 95, cy + 97, 15, stroke=0, fill=1)
    _stars(c, cx, cy, [(-110, 70, 6), (120, 10, 5), (-70, 120, 4), (-125, -40, 5), (115, -65, 6), (0, -125, 4)])


def _stars(c, cx, cy, spots):
    def star(x, y, r):
        c.setFillColor(H('#f3e3b5'))
        q = c.beginPath(); q.moveTo(x, y + r); q.lineTo(x + r * .25, y + r * .25); q.lineTo(x + r, y); q.lineTo(x + r * .25, y - r * .25)
        q.lineTo(x, y - r); q.lineTo(x - r * .25, y - r * .25); q.lineTo(x - r, y); q.lineTo(x - r * .25, y + r * .25); q.close()
        c.drawPath(q, stroke=0, fill=1)
    for (dx, dy, r) in spots:
        star(cx + dx, cy + dy, r)


MOTIFS = {'book': _motif_book, 'sword': _motif_sword, 'leaf': _motif_leaf}


def running_title(g):
    """Page-header title: 'WIZARD GUIDE'; a title that already names its kind ('Magic Item Guide', 'Min-Max Tome') is not given a second one."""
    t = g.title.upper()
    return t if re.search(r'\b(GUIDE|TOME)$', t) else t + ' GUIDE'


def draw_cover(c, g):
    c.saveState()
    c.setFillColor(NAVY); c.rect(0, 0, W, Hh, stroke=0, fill=1)
    cx, cy = W / 2, Hh * 0.62
    c.setStrokeColor(GOLD); c.setLineWidth(1.2); c.circle(cx, cy, 150, stroke=1, fill=0)
    c.setLineWidth(0.5); c.circle(cx, cy, 138, stroke=1, fill=0)
    MOTIFS.get(g.cover_motif, _motif_book)(c, cx, cy)
    c.setFillColor(colors.white); c.setFont('Lora', 48); c.drawCentredString(cx, Hh * 0.30, g.title)
    # The tagline shrinks (down to 9 pt) to keep a 36 pt margin each side, so a long one never runs off the page.
    size = 13
    while size > 9 and stringWidth(g.tagline, 'Lora-I', size) > W - 72: size -= 0.25
    c.setFillColor(H('#d8d2c4')); c.setFont('Lora-I', size); c.drawCentredString(cx, Hh * 0.30 - 26, g.tagline)
    c.setFillColor(GOLD); c.setFont('SS-SB', 7.6); c.drawCentredString(cx, Hh * 0.30 - 48, g.cover_topics)
    x0 = cx - 5 * 34 / 2 - 8
    for i, r in enumerate((5, 4, 3, 2, 1)):
        x = x0 + i * 40
        c.setFillColor(RC[r]); c.roundRect(x, Hh * 0.30 - 98, 32, 32, 3, stroke=0, fill=1)
        c.setFillColor(colors.white); c.setFont('SS-B', 15); c.drawCentredString(x + 16, Hh * 0.30 - 82, str(r))
        c.setFont('SS-B', 4.6); c.drawCentredString(x + 16, Hh * 0.30 - 93, RLABEL[r].upper())
    c.setFillColor(H('#b9bccb')); c.setFont('SS', 7.6)
    c.drawCentredString(cx, 54, f'Version {g.version} · {g.date} · MathFinder 1st Edition only · Unofficial · OGL 1.0a, see the license pages')
    c.restoreState()


class Doc(BaseDocTemplate):
    def __init__(self, path, ctx):
        BaseDocTemplate.__init__(self, path, pagesize=letter, leftMargin=M, rightMargin=M, topMargin=M + 0.1 * inch,
                                 bottomMargin=M + 0.05 * inch, title=f'{ctx.g.title} Guide (MF1) v{ctx.g.version}',
                                 author='Critical Fail Labs', subject='MathFinder 1e class guide')
        self.ctx = ctx
        fr = Frame(M, M + 0.05 * inch, FW, FRAME_H, id='f', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        body = PageTemplate('body', [fr], onPage=self._start, onPageEnd=self._furniture)
        if ctx.g.compact:      # no cover: page 1 is a body page that opens with the TitleBlock
            self.addPageTemplates([body])
        else:
            self.addPageTemplates([PageTemplate('cover', [Frame(M, M, FW, Hh - 2 * M, id='c')], onPage=self._cover), body])

    def _cover(self, c, d):
        c.setNamedCB('cg_rec', self._rec)
        draw_cover(c, self.ctx.g)

    def _start(self, c, d):
        c.setNamedCB('cg_rec', self._rec)

    def _rec(self, canvas, kind, label):
        self.ctx.rec.setdefault(label, canvas.getPageNumber())

    def _furniture(self, c, d):
        g = self.ctx.g
        c.saveState()
        c.setFillColor(H('#7a2430')); c.circle(M + 2, Hh - M + 6, 2.4, stroke=0, fill=1)
        c.setFillColor(GREY); c.setFont('SS-SB', 7); c.drawString(M + 9, Hh - M + 3.5, f'{running_title(g)} · MF1')
        sec = getattr(c, '_cg_section', '')
        c.drawRightString(W - M, Hh - M + 3.5, sec.upper())
        c.setStrokeColor(RULE); c.setLineWidth(0.5); c.line(M, Hh - M - 1, W - M, Hh - M - 1)
        y = M - 18
        c.setFont('SS', 7.4); c.setFillColor(H(LINK))
        c.drawString(M, y, 'Top' if g.compact else 'Contents'); c.linkRect('', 'contents', (M, y - 2, M + 34, y + 8), relative=0)
        has = {ch.key for ch in g.chapters}     # link only to chapters this guide has (compact guides leave some out)
        if 'sec-index' in has:
            c.drawString(M + 48, y, 'Index'); c.linkRect('', 'sec-index', (M + 48, y - 2, M + 70, y + 8), relative=0)
        if any(True for _ in g.paths()) and 'sec-build-paths' in has:
            label = 'Sample Build' if g.compact else 'Build Paths'     # compact guides have one sample build in that chapter
            c.drawString(M + 84, y, label); c.linkRect('', 'sec-build-paths', (M + 84, y - 2, M + (84 + stringWidth(label, 'SS', 7.4) if g.compact else 126), y + 8), relative=0)
        if 'sec-ask-your-gm' in has:
            c.drawRightString(W - M, y, 'Ask your GM'); c.linkRect('', 'sec-ask-your-gm', (W - M - 44, y - 2, W - M, y + 8), relative=0)
        c.setFillColor(NAVY); c.roundRect(W / 2 - 13, y - 4, 26, 13, 3, stroke=0, fill=1)
        c.setFillColor(colors.white); c.setFont('SS-B', 7.6); c.drawCentredString(W / 2, y, str(c.getPageNumber()))
        c.restoreState()


# ------------------------------------------------------------------ story
def story(ctx):
    g = ctx.g
    st = [TitleBlock(ctx), Spacer(1, 6)] if g.compact else [NextPageTemplate('body'), RLPageBreak()]
    path_num = 0
    for ch in g.chapters:
        if ch.key == 'sec-contents':
            st += [Anchor(ctx, 'contents', 'Contents')] + contents(ctx) + [RLPageBreak()]
            continue
        new_page = ch.new_page and not g.compact      # compact guides run every chapter on (a PageBreak block still forces one)
        if new_page and st and not isinstance(st[-1], RLPageBreak):
            # Drop trailing gaps and conditional breaks first: one that fires at a page foot plus this break left a blank page.
            keep = []
            while st and isinstance(st[-1], (CondPageBreak, Spacer, Anchor, ChapterEnd)):
                f = st.pop()
                if isinstance(f, (Anchor, ChapterEnd)): keep.insert(0, f)
            st += keep + [PageBreakIfNotEmpty()]
        if not new_page: st.append(CondPageBreak((ch.room or (1.0 if g.compact else 1.6)) * inch))    # never leave a banner alone at a page foot
        TIGHT[0] = ch.key in ctx.tight
        ch_start = len(st)
        st += [Banner(ctx, ch), ChapterEnd(ctx, ch.key, start=True), Spacer(1, 4)]
        blocks = list(ch.blocks)
        # A short closing note right after the chapter's last table rides in that table (see add_foot).
        foot_of = foot = None
        if len(blocks) >= 2 and isinstance(blocks[-1], Para) and isinstance(blocks[-2], (TBlock, Rated)) and len(blocks[-1].text) < 600:
            foot_of = blocks[-2]
            last = blocks.pop()
            foot = ctx.P(last.text, {'body': BODY, 'small': SMALL, 'lead': LEAD}[last.style])
        elif len(blocks) >= 2 and isinstance(blocks[-1], Callout) and isinstance(blocks[-2], (TBlock, Rated)) \
                and sum(len(x) if isinstance(x, str) else sum(map(len, x[1])) for x in blocks[-1].body) < 900:
            foot_of = blocks[-2]                      # a short closing callout (a chapter's bottom line) rides in the table too
            last = blocks.pop()
            foot = callout(ctx, last.kind, last.title, last.body)[0]
        for i, b in enumerate(blocks):
            if isinstance(b, Para):
                st.append(ctx.P(b.text, {'body': BODY, 'small': SMALL, 'lead': LEAD}[b.style]))
            elif isinstance(b, Bullets):
                sty = BULS if b.style == 'small' else BUL
                st += [Paragraph(ctx.md(i.replace(PACKAGE_TOKEN, g.package)), sty, bulletText='•') for i in b.items]
                st.append(Spacer(1, 3))
            elif isinstance(b, Head):
                # Room for the heading plus what follows: a table (after an optional intro) needs its header and first rows too.
                nxt = blocks[i + 1:i + 3]
                table_next = bool(nxt) and (isinstance(nxt[0], (TBlock, Rated, Auto)) or
                                            (isinstance(nxt[0], Para) and len(nxt) > 1 and isinstance(nxt[1], (TBlock, Rated))))
                hd = heading(escape(b.text), H2, 1.8 if table_next else 1.3)
                st.append(hd[0])                      # the break comes first, so the anchor lands on the heading's page
                if b.anchor: st.append(Anchor(ctx, b.anchor, b.text, 1))
                st += hd[1:]
            elif isinstance(b, Callout):
                st += callout(ctx, b.kind, b.title, b.body)
            elif isinstance(b, TBlock):
                t = ptable(ctx, [ctx.md(h) for h in b.headers], [[ctx.md(str(c)) for c in r] for r in b.rows], b.widths, small='tiny' if b.small else True,
                           foot=foot if b is foot_of else None)
                st += (titled_table(escape(b.title), H3, t) if b.title else [t]) + [Spacer(1, 6)]
            elif isinstance(b, Rated):
                t = (rated_table_compact if b.columns == 'compact' else rated_table)(ctx, b, foot=foot if b is foot_of else None)
                st += (titled_table(escape(b.title), H3, t) if b.title else [t]) + [Spacer(1, 7)]
            elif isinstance(b, SpellLevel):
                if b.level > 0 or True: st += [CondPageBreak(1.4 * inch)]
                st.append(Anchor(ctx, f'spells-{b.level}', f'Level {b.level} spells', 1))
                st += heading(f'Level {b.level} spells', H2, 1.1)
                if b.intro: st.append(ctx.P(b.intro, SMALL))
                st += [spell_table(ctx, b)] + rest_list(ctx, b)
            elif isinstance(b, BuildPath):
                path_num += 1
                st += build_path(ctx, b, path_num)
            elif isinstance(b, SampleBuild):
                st += sample_build(ctx, b)
            elif isinstance(b, FeatPlans):
                st += feat_plans(ctx, b)
            elif isinstance(b, Auto):
                st += {'eitr_table': eitr_table, 'ask_list': ask_list, 'index': index, 'path_index': path_index,
                       'faq_list': faq_list}[b.what](ctx)
            elif isinstance(b, PageBreak):
                st.append(RLPageBreak())
        if TIGHT[0]: tighten(st, ch_start)
        st.append(ChapterEnd(ctx, ch.key))
    TIGHT[0] = False
    return st


def tighten(st, start):
    """Halve the vertical gaps (spacers, paragraph spaceBefore and spaceAfter) in st[start:], for a chapter marked tight.
    Goes inside KeepTogether groups too: the Ask Your GM items are kept whole that way, and their gaps add up."""
    for f in st[start:]:
        _tighten(f)


def _tighten(f):
    if isinstance(f, Spacer):
        f.height *= 0.5
    elif isinstance(f, KeepTogether):
        for x in f._content:
            _tighten(x)
    elif isinstance(f, Paragraph) and (f.style.spaceAfter > 1 or f.style.spaceBefore > 1):
        f.style = ParagraphStyle(f.style.name + '-t', parent=f.style, spaceAfter=f.style.spaceAfter * 0.5,
                                 spaceBefore=f.style.spaceBefore * 0.5)


def spilled(ctx, limit=0.26):
    """Chapters whose last page holds only a sliver (under `limit` of the frame) of a chapter that began earlier."""
    return {k for k, (pg, used) in ctx.ends.items() if used < limit and ctx.starts.get(k, pg) < pg}


def render(guide, ref, path, max_passes=7):
    """Lay the guide out until page numbers settle. A chapter that spills a sliver onto a page of its own is laid out
    again with tighter table padding (once marked, it stays tight, so the loop converges)."""
    pages, tight = {}, set()
    for i in range(max_passes):
        ctx = Ctx(guide, ref, pages)
        ctx.tight = set(tight)
        doc = Doc(path, ctx)
        doc.build(story(ctx))
        new_tight = tight | spilled(ctx)
        if ctx.rec == pages and new_tight == tight:
            break
        pages, tight = dict(ctx.rec), new_tight
    for e in guide.entries():
        e.page = pages.get(e.anchor)
    guide._pages = pages
    return pages
