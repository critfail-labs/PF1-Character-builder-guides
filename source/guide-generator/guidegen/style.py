"""House style shared by every guide: fonts, colours, paragraph styles. Change it here, never per class."""
import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfbase.ttfonts import TTFont

FONT_DIR = os.environ.get('GUIDEGEN_FONTS') or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fonts')
_FONTS = [('Lora', 'Lora-Regular'), ('Lora-I', 'Lora-Italic'), ('Lora-B', 'Lora-Bold'), ('Lora-BI', 'Lora-BoldItalic'),
          ('Lora-SB', 'Lora-SemiBold'), ('SS', 'SourceSans3-Regular'), ('SS-I', 'SourceSans3-It'),
          ('SS-SB', 'SourceSans3-Semibold'), ('SS-B', 'SourceSans3-Bold'), ('SS-BI', 'SourceSans3-BoldIt')]
for _n, _f in _FONTS:
    pdfmetrics.registerFont(TTFont(_n, os.path.join(FONT_DIR, _f + '.ttf')))
registerFontFamily('Lora', normal='Lora', italic='Lora-I', bold='Lora-B', boldItalic='Lora-BI')
registerFontFamily('SS', normal='SS', italic='SS-I', bold='SS-B', boldItalic='SS-BI')

H = colors.HexColor
INK = H('#22252e'); NAVY = H('#1f2433'); NAVY2 = H('#2a3043'); GOLD = H('#c9a45c'); GOLD_HEX = '#c9a45c'
GREY = H('#5b6070'); GREY_HEX = '#6b6f7b'; LIGHT = H('#f4f1ea'); ROWALT = H('#f7f6f2'); RULE = H('#d9d4c7')
LINK = '#2a62a8'
RC = {5: H('#6b4fa0'), 4: H('#3c6e9e'), 3: H('#4b8a4a'), 2: H('#c9832e'), 1: H('#b04a3e'), None: H('#8a8a8a')}
RLABEL = {5: 'Essential', 4: 'Great', 3: 'Good', 2: 'Situational', 1: 'Weak'}

# label colours: (strip, background)
LABEL = {
    'eitr': (H('#2f8f8a'), H('#e3f2f1')), 'faq': (H('#c0614a'), H('#fbeee9')), 'house': (H('#8a5a9e'), H('#f3ecf6')),
    'ask': (H('#b8860b'), H('#fbf5e3')), 'bottom': (H('#7a2430'), H('#f6eeee')), 'tip': (NAVY2, LIGHT),
    'warn': (H('#b04a3e'), H('#fbeeee')), 'note': (GREY, H('#f3f3f5')),
}
TAG_HEX = {'eitr': '#2f8f8a', 'faq': '#c0614a', 'house': '#8a5a9e', 'ask': '#b8860b', '35': '#7b6f5a'}


def S(name, **kw):
    # allowWidows/allowOrphans=0: never leave one line of a paragraph alone at a page top or foot
    base = dict(fontName='SS', fontSize=9.6, leading=12.6, textColor=INK, spaceAfter=5, allowWidows=0, allowOrphans=0)
    base.update(kw)
    return ParagraphStyle(name, **base)


BODY = S('body')
LEAD = S('lead', fontName='Lora-I', fontSize=10.5, leading=14, textColor=NAVY2, spaceAfter=7)
SMALL = S('small', fontSize=8.2, leading=10.4, spaceAfter=2.5)
TINY = S('tiny', fontSize=7.2, leading=9, spaceAfter=1.5, textColor=GREY)
TC = S('tc', fontSize=8.2, leading=10.1, spaceAfter=0)
TCS = S('tcs', fontSize=7.6, leading=9.2, spaceAfter=0)
TH = S('th', fontName='SS-B', fontSize=8.2, leading=10, textColor=colors.white, spaceAfter=0)
H2 = S('h2', fontName='Lora-B', fontSize=13.5, leading=17, spaceBefore=9, spaceAfter=4, textColor=NAVY)
H3 = S('h3', fontName='SS-B', fontSize=10.4, leading=13, spaceBefore=6, spaceAfter=3, textColor=NAVY)
BUL = S('bul', leftIndent=11, bulletIndent=2, spaceAfter=2.5)
BULS = S('buls', parent=SMALL, leftIndent=10, bulletIndent=2, spaceAfter=1.5)
CENT = S('cent', alignment=TA_CENTER)
RNUM = S('rnum', fontName='SS-B', fontSize=12, leading=13, textColor=colors.white, alignment=TA_CENTER, spaceAfter=0)
RLAB = S('rlab', fontName='SS-B', fontSize=5.2, leading=6, textColor=colors.white, alignment=TA_CENTER, spaceAfter=0)
