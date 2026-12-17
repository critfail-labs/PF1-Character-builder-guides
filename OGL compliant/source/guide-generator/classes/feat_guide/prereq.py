"""Prerequisite helpers for the feat guide: the short "needs" line under each feat name, the metamagic slot cost, and the
earliest character level from builder-ref's parsed prerequisites (assuming full BAB and full caster level; a class-level
prerequisite counts as that many character levels).
"""
import re

from guidegen.ref import Hit

WORDS = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5}
SHORT = [(r'You (may|can) only (select|take) this feat at 1st level', '1st level only'), (r'must be taken at 1st level', '1st level only'),(r'base attack bonus', 'BAB'), (r'caster level', 'CL'), (r'character level', 'char. level'),
         (r'ability to cast ', 'casts '), (r'\s*\bclass features?\b(?=\s*(?:[,;.]|$))', ''), (r'class feature(?!s)', ''), (r'proficiency with (the )?(selected|chosen) weapon,? ?', ''),
         (r'proficient with (the )?(selected |chosen )?weapon,? ?', ''), (r'Proficiency with selected weapon,? ?', ''),
         (r'\s+,', ','), (r'\s{2,}', ' ')]


# Book codes glued to rules terms in the source text ("BaneAPG", "repositionAPG")
BOOK_CODE = re.compile(r'(?<=[a-z\)])(?:APG|ACG|ARG|UC|UM|UI|UW|OA|UE|MA|HA|PU|ISWG|AG|B[1-6]|CRB|UCa)\b')


LINK = re.compile(r'\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\(https?://[^)]*\)')   # [Skill Focus (Knowledge [any])](https://...)
BOOK_REF = [r'\s*\((?i:see) (?:the )?(?:page \d+|(?:Guide to )?(?:the )?MathFinder[^()]*|(?i:special)|below|above)\)',    # (see page 10), (see the MathFinder RPG ...)
            r'\s*\((?:MathFinder [^()]*?|[A-Z][^()]{2,60}?) \d+(?:[–-]\d+)?\)']            # (Ranged Tactics Toolbox 8)


def short_pre(pre, limit=95):
    s = LINK.sub(r'\1', (pre or '').strip().rstrip('.'))
    s = BOOK_CODE.sub('', s).replace('†', '')
    for a in BOOK_REF:
        s = re.sub(a, '', s)
    for a, b in SHORT:
        s = re.sub(a, b, s, flags=re.I)
    s = re.sub(r'\s+([;,])', r'\1', s)
    s = re.sub(r',?\s+and$', '', s.strip(' ,;'))    # "Weapon Focus, and proficiency with the selected weapon" lost its tail
    s = s.strip(' ,;')
    s = re.sub(r'(\d), (\d{3})\b', r'\1,\2', s)          # "5, 000 gp" in the source text
    if len(s) > limit:
        head, depth, cands = s[:limit], 0, []
        for i, ch in enumerate(head):          # cut at a comma or semicolon outside brackets, not inside "1,000"
            if ch == '(': depth += 1
            elif ch == ')': depth = max(0, depth - 1)
            elif ch in ',;' and depth == 0 and not s[i + 1:i + 2].isdigit(): cands.append(i)
        if cands and cands[-1] > limit // 3:
            cut = head[:cands[-1]]
        else:
            cut = head.rsplit(' ', 1)[0].rstrip(' ,;')
            if cut.count('(') > cut.count(')'): cut += '…)'     # "Knowledge (arcana, dungeoneering, …)", not "(spiked, …"
        s = re.sub(r'\s+(?:and|or)$', '', cut.rstrip(' ,;.')) + ', …'
    return s


def find_feat(ref, name):
    """ref.find('feat', name), plus '#123' for record 123 of data/feats.json."""
    if name.startswith('#'):
        i = int(name[1:])
        r = ref.records('feats')[i]
        return Hit(name=r['n'], url=ref.url(r), books=ref.books(r), cite=ref.cite('feats', i), tags=r.get('tags', []),
                   cat='feats', idx=i, rec=r)
    return ref.find('feat', name)


# Spell level -> class level for the classes that do not cast at a full caster's pace
SIX = {'alchemist', 'bard', 'hunter', 'inquisitor', 'investigator', 'magus', 'mesmerist', 'occultist', 'skald', 'spiritualist',
       'summoner', 'warpriest'}
FOUR = {'antipaladin', 'bloodrager', 'medium', 'paladin', 'ranger'}


def save_level(n):
    """Earliest level with a base save of +n at the good-save rate (+2 at 1st, +1 per two levels)."""
    return max(1, 2 * (int(n) - 2))


def cast_level(text):
    """Earliest class level for "ability to cast Nth-level [class] spells": full caster unless the text names a slower class."""
    m = re.match(r'(\d)(?:st|nd|rd|th)-level (?:(\w+) )?(?:spells|extracts)', str(text))
    if not m: return 1
    n, cls = int(m.group(1)), (m.group(2) or '').lower()
    if cls in FOUR: return 3 * n + 1
    if cls in SIX: return max(1, 3 * n - 2)
    return max(1, 2 * n - 1)


def text_pre(ref, r):
    """The feat's own Prerequisites paragraph, joined across line breaks ('' if none)."""
    t = ref.text('feats', r['_i'])
    t = ((t.get('t') if isinstance(t, dict) else str(t or '')) or '').split('\nMythic ')[0]
    m = re.search(r'Prerequisites?:\s*(.*?)(?:\n\s*\n|\nBenefit|$)', t, re.S)
    return re.sub(r'\s+', ' ', m.group(1)).strip().rstrip('.') if m else ''


def full_pre(ref, r):
    """(prerequisite line, True if builder-ref's parsed 'pre' was cut short). builder-ref's 'pre' stops at a line break in the
    source ("Combat Expertise, Improved" for "... Improved\nDirty Trick", "Knowledge (arcana) 9 ranks, ability to") and at a cut-off
    markdown link (Mixed Scales); the feat's own Prerequisites paragraph is then used instead."""
    pre = re.sub(r'\s+', ' ', r.get('pre', '') or '').strip().rstrip('.')
    full = text_pre(ref, r)
    if full and (pre.count('[') != pre.count(']') or (len(full) > len(pre) + 2 and full.startswith(pre))):
        return full, True
    return pre, False


# Level-based prerequisites in a prerequisite line, for the lines builder-ref's 'req' missed because its 'pre' was cut short
LEVEL_RX = [(r'base attack bonus \+(\d+)', int), (r'(\d+) ranks?\b', int), (r'character level (\d+)', int),
            (r'caster level (\d+)', int), (r'(\d+)(?:st|nd|rd|th)-level (?!spell|extract)\w+', int), (r'\b\w+ level (\d+)(?:st|nd|rd|th)', int),
            (r'cast (\d(?:st|nd|rd|th)-level (?:\w+ )?(?:spells|extracts))', cast_level)]


def text_level(line):
    """Earliest level for a prerequisite line: per comma/semicolon part, the lowest numbered route of its 'or' choices."""
    out = 1
    for seg in re.split(r'[;,]\s*', line):
        routes = []
        for alt in re.split(r'\s+or\s+', seg):
            ns = [f(m.group(1)) for rx, f in LEVEL_RX for m in re.finditer(rx, alt, re.I)]
            if ns: routes.append(max(ns))
        if routes: out = max(out, min(routes))
    return out


class Prereqs:
    def __init__(self, ref):
        self.ref = ref
        self._memo = {}

    def hit(self, name):
        """A feat by name, or by record index written '#123' (for the few names that more than one feat shares)."""
        return find_feat(self.ref, name)

    def rec(self, name):
        h = self.hit(name)
        return h['rec'] if h else None

    def level(self, name, _seen=()):
        if not name.startswith('#'): name = re.sub(r'\s*\(.*\)$', '', name).strip()
        if name in self._memo: return self._memo[name]
        if name in _seen: return 1
        r = self.rec(name)
        if not r: return 1
        q = r.get('req') or {}
        lv = [1, q.get('bab', 0), q.get('caster', 0), q.get('cl_char', 0), q.get('hd', 0)]
        lv += [save_level(n) for _, n in q.get('base_save', [])]
        lv += [cast_level(x) for x in q.get('casts', [])]
        lv += list((q.get('class') or {}).values())
        lv += list((q.get('skills') or {}).values())
        for f in q.get('feats', []):
            lv.append(self.level(f, _seen + (name,)))
        r_pre, cut = full_pre(self.ref, r)
        if cut: lv.append(text_level(r_pre))
        if q.get('any'):
            alts = []
            for group in q['any']:
                for kind, val in group:
                    if kind in ('bab', 'caster', 'cl_char'): alts.append(val)
                    elif kind == 'class': alts.append(val[1])
                    elif kind == 'base_save': alts.append(save_level(val[1]))
                    elif kind == 'casts' and cast_level(val) > 1: alts.append(cast_level(val))
            if alts: lv.append(min(alts))
        out = max(int(x) for x in lv if isinstance(x, (int, float)))
        self._memo[name] = out
        return out

    def meta_cost(self, name):
        h = self.hit(name)
        if not h or 'Metamagic' not in h['rec'].get('ft', []): return None
        t = self.ref.text('feats', h['idx'])
        t = (t.get('t') if isinstance(t, dict) else str(t)) or ''
        t = t.split('\nMythic ')[0]
        m = re.search(r'(?:spell slot|slot)\s+(\w+)\s+levels?\s+higher|(\w+) levels? higher than the spell', t)
        if not m:   # Merciful, Centered, Brisk, Murky...: "does not use up a higher-level spell slot", "a slot the same spell level"
            if re.search(r'does not use up a higher-level spell slot|slot equal to the spell.s normal spell level|'
                         r'slot the same spell level as the spell', t): return 0
            return None
        w = (m.group(1) or m.group(2)).lower()
        n = WORDS.get(w) or (int(w) if w.isdigit() else None)
        return n

    def annotate(self, e, limit=95):
        """Fill e.opts: need (shown under the name), lvl (earliest character level), slot (metamagic level cost)."""
        db = e.opts.get('db') or e.name
        r = self.rec(db)
        if not r: return
        bits = []
        n = self.meta_cost(db)
        if n is not None:
            e.opts['slot'] = str(n)
            bits.append(f'+{n} spell level')
        full, _ = full_pre(self.ref, r)
        pre = short_pre(full, limit)
        # "BAB +6 or uncanny dodge": Lvl counts the BAB route, so keep the class-feature route in sight when the line is cut
        seg = next((x for x in re.split(r'[;,]\s*', full) if re.search(r'base attack bonus|base \w+ save', x, re.I)
                    and re.search(r'\sor\s', x)), None)
        if seg and pre.endswith('…') and short_pre(seg) not in pre:
            alt = short_pre(seg)
            rest = re.sub(r'[,;]\s*(?=[,;])', '', full.replace(seg, '')).strip(' ,;')
            r = short_pre(rest, max(30, limit - len(alt) - 2))
            pre = (r[:-3] + ', …' if r.endswith(', …') else r) + '; ' + alt
        if pre: bits.append('Needs ' + pre)
        if bits: e.opts['need'] = ' · '.join(bits)
        lv = self.level(db)
        if lv > 1 and 'lvl' not in e.opts: e.opts['lvl'] = str(lv)
