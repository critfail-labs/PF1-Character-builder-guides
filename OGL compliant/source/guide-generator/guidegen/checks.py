"""Build-time rules checks, run by resolve() before anything is rendered.

Each check reads only builder-ref and the guide's own content, and reports through the Problems object:
an error stops the build, a warning is printed.

- Point buy: every array table row ("Array (25-point buy)" header, or "Name (20-point buy)" first cell) and every
  Build Path "Scores" line must cost what it says (Build Paths: Guide.point_buy, 25 unless the line names
  another "N-point" buy). Build Path scores are read as the 1st-level scores, with racial changes written
  "Str 18 (16 + 2)"; a line may instead give the base array as "(8, 14, 14, 10, 10, 18 before race)".
- Build Path levels: along each path, every feat named in a level line must meet its builder-ref prerequisites
  at that level (BAB, fighter level, caster level, skill ranks, prerequisite feats taken earlier, and an ability
  score that the scores line plus every increase so far could reach). Spells on the guide's own list must be of
  a level the class can cast by then. "Caster level N" and "Nth-level spells" claims must match the class
  sequence. Multiclass paths give their order in BuildPath.sequence.
- Feat rows: a feat row's lvl= may not be earlier than its prerequisites allow for this class; a feat row with
  no lvl= gets the earliest level filled in, so the PDF and the .json both show it.

Markers in a Build Path level line (per comma or semicolon part):
  (bonus), (free), (archetype), "bonus feat:", "style:"  -> granted by a class feature: prerequisites not checked
  flurry                                                -> a two-weapon feat the flurry grants (brawler)
  (B)                                                   -> a class bonus feat: checked, but with
                                                           Guide.bonus_feat_bab == 'level' it counts class level as
                                                           BAB and fighter level (warpriest)
  (T)                                                   -> a talent, not a feat
"""
import re

COST = {7: -4, 8: -2, 9: -1, 10: 0, 11: 1, 12: 2, 13: 3, 14: 5, 15: 7, 16: 10, 17: 13, 18: 17}
ABILS = ('Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha')
# Levels that count as fighter levels for feat prerequisites. Swashbuckler: combat feats only, per its class text; almost every
# feat that names a fighter level is a combat feat, so it is listed here.
FIGHTER_FOR_FEATS = {'fighter', 'brawler', 'eldritch knight', 'esoteric knight', 'heritor knight', 'swashbuckler'}
# heritor knight: skill and heart as one stacks its levels with fighter levels for feat prerequisites.
# Classes whose levels count as fighter levels only for feats that select the one weapon a class feature picked (samurai weapon
# expertise from 3rd level: the katana, longbow, naginata or wakizashi). A Build Path names the pick on a level line,
# "weapon expertise (katana)", and a feat line names the weapon, "Weapon Specialization (katana)". Feat rows name no weapon,
# so for rows the class counts as a fighter for the feats below, read as taken with the chosen weapon.
FIGHTER_FOR_WEAPON = {'samurai': 3}
EXPERTISE_RE = re.compile(r'weapon expertise \(([a-z ]+)\)', re.I)
WEAPON_CHOICE_FEATS = {'Weapon Specialization', 'Greater Weapon Focus', 'Greater Weapon Specialization'}
# Archetype features that make a class's levels count as fighter levels for every feat prerequisite, named on the Build Path
# level line where the feature is gained: feature name (lower case) -> class key. Ironbound sword (samurai), merciful combatant.
FIGHTER_BY_FEATURE = {'merciful combatant': 'samurai'}
ARCANE = {'wizard', 'sorcerer', 'bard', 'arcanist', 'magus', 'witch', 'summoner', 'skald', 'bloodrager'}
DIVINE = {'cleric', 'druid', 'oracle', 'warpriest', 'inquisitor', 'paladin', 'ranger', 'shaman', 'hunter', 'antipaladin'}
PSYCHIC = {'psychic', 'mesmerist', 'medium', 'occultist', 'spiritualist'}
# A level-line part holding one of these markers names a class option (a hex, deed, talent...), not a feat or spell: the
# feat and spell checks skip it. (T) is the original marker (a ranger trap, a rogue talent).
NOT_RULE_RE = re.compile(r'\((?:T|hex|deed|talent|trick|power|feature)\)', re.I)
GRANT_RE = re.compile(r'\((?:bonus|free|archetype)\b[^)]*\)|\bbonus feat\b|^\s*style\b|\bflurry\b', re.I)
ORD = {'1st': 1, '2nd': 2, '3rd': 3}


def ordinal(n):
    return ORD.get(n) or int(re.match(r'\d+', n).group(0))


# ------------------------------------------------------------------ classes
class ClassData:
    """BAB, spells and prestige spellcasting for one class, read from builder-ref (core.json and text/classes.json)."""

    def __init__(self, ref, name):
        self.name = name
        self.key = name.lower()
        self.rec, self.text = None, ''
        core = ref.core['classes']
        for i, r in enumerate(core):
            if r['n'].lower() == self.key:
                self.rec = r
                t = ref.text('classes', i)
                self.text = t.get('t', '') if isinstance(t, dict) else str(t or '')
                break
        prog = (self.rec or {}).get('prog') or []
        self.bab = {row[0]: row[1] for row in prog if isinstance(row[1], int)}
        if not self.bab:
            self.bab = self._bab_from_text()
        spd = (self.rec or {}).get('spd') or {}
        start = (self.rec or {}).get('spd_from', 0)
        self.max_spell = {}
        for lv, row in spd.items():
            got = [i for i, v in enumerate(row) if v is not None]
            self.max_spell[int(lv)] = start + got[-1] if got else None
        top = self.max_spell.get(20)
        self.late_caster = top is not None and top <= 4          # ranger, paladin: caster level = class level - 3
        self.advances = self._advances_from_text() if (self.rec or {}).get('kind') == 'prestige' else set()

    def _bab_from_text(self):
        out = {}
        for m in re.finditer(r'^\|\s*(\d+)(?:st|nd|rd|th)\s*\|\s*\+(\d+)', self.text, re.M):
            out.setdefault(int(m.group(1)), int(m.group(2)))
        return out

    def _advances_from_text(self):
        """Prestige class levels whose Spells Per Day column adds a level of spellcasting."""
        out = set()
        for m in re.finditer(r'^\|\s*(\d+)(?:st|nd|rd|th)\s*\|(.*)$', self.text, re.M):
            if re.search(r'\+1 level', m.group(2)):
                out.add(int(m.group(1)))
        return out

    def caster_level(self, n):
        if self.max_spell.get(n) is None:
            return 0
        return max(0, n - 3) if self.late_caster else n


class Timeline:
    """Character level -> BAB, fighter level for feats, class levels and effective caster levels, for a class sequence."""

    def __init__(self, ref, sequence, cache):
        self.rows = {}
        counts, eff = {}, {}          # eff: base casting class -> effective level (class levels + prestige advances)
        lvl = 0
        for name, k in sequence:
            cd = cache.get(name.lower()) or cache.setdefault(name.lower(), ClassData(ref, name))
            for _ in range(int(k)):
                lvl += 1
                counts[cd.key] = counts.get(cd.key, 0) + 1
                n = counts[cd.key]
                if cd.max_spell:
                    eff[cd.key] = eff.get(cd.key, 0) + 1
                elif n in cd.advances:
                    for target in self._targets(cd.key, eff, cache):
                        eff[target] += 1
                bab = sum(cache[c].bab.get(m, 0) for c, m in counts.items())
                ftr = sum(m for c, m in counts.items() if c in FIGHTER_FOR_FEATS)
                cls_cl = {c: cache[c].caster_level(e) for c, e in eff.items()}
                spell = {c: cache[c].max_spell.get(e) for c, e in eff.items()}
                self.rows[lvl] = dict(bab=bab, ftr=ftr, counts=dict(counts), cl=cls_cl, spell=spell)

    @staticmethod
    def _targets(prc, eff, cache):
        arc = [c for c in eff if c in ARCANE]
        div = [c for c in eff if c in DIVINE]
        if prc == 'mystic theurge':
            return arc[:1] + div[:1]
        if prc in ('holy vindicator', 'nature warden', 'rage prophet'):
            return div[:1]
        if prc == 'master chymist':
            return [c for c in eff if c == 'alchemist'][:1]
        if prc in ('arcane trickster',):
            return (arc or div)[:1]
        psy = [c for c in eff if c in PSYCHIC]
        return arc[:1] or div[:1] or psy[:1]

    def at(self, lvl):
        return self.rows.get(lvl) or self.rows[max(self.rows)]


# ------------------------------------------------------------------ point buy
def base_scores(text):
    """Base (point-buy) scores from a Build Path scores line, or None when it names no full array."""
    m = re.search(r'\(([^()]*?)(\d+), (\d+), (\d+), (\d+), (\d+), (\d+)[^()]*\)', text)
    if m:
        return dict(zip(ABILS, map(int, m.groups()[1:])))
    out = {}
    for a, v, alt in re.findall(r'\b(Str|Dex|Con|Int|Wis|Cha) (\d+)(?: \((\d+) ?[+–-] ?\d+(?: \w+)?\))?', text):
        if a not in out:
            out[a] = int(alt or v)
    return out if len(out) == 6 else None


def listed_scores(text):
    out = {}
    for a, v in re.findall(r'\b(Str|Dex|Con|Int|Wis|Cha) (\d+)', text):
        out.setdefault(a, int(v))
    return out


def cost(scores):
    if any(v not in COST for v in scores.values()):
        return None
    return sum(COST[v] for v in scores.values())


def check_point_buy(guide, P):
    from .dsl import Table
    for c in guide.chapters:
        for b in c.blocks:
            if not isinstance(b, Table) or not b.headers:
                continue
            heads = [re.sub(r'<[^>]+>', '', str(h)).strip() for h in b.headers]
            if not all(a in heads for a in ABILS):
                continue
            m0 = re.search(r'(\d+)-point buy', heads[0])
            for row in b.rows:
                first = re.sub(r'<[^>]+>', '', str(row[0]))
                m = re.search(r'(\d+)-point buy', first) or m0
                if not m:
                    continue
                try:
                    sc = {a: int(str(row[heads.index(a)]).strip()) for a in ABILS}
                except ValueError:
                    continue
                got, want = cost(sc), int(m.group(1))
                if got != want:
                    P.err(f'{c.title}: array "{first}" costs {got} points, not {want}')
    for bp in guide.paths():
        for label, text in bp.build:
            if not label.lower().startswith('scores'):
                continue
            sc = base_scores(text)
            if not sc:
                continue
            m = re.search(r'(\d+)-point', text)
            want = int(m.group(1)) if m else guide.point_buy
            got = cost(sc)
            if got is None:
                P.err(f'Build Path "{bp.name}": scores line has a score outside 7 to 18 before race; write racial changes '
                      f'as "Str 18 (16 + 2)": {text}')
            elif got != want:
                P.err(f'Build Path "{bp.name}": scores cost {got} points, not {want} (write racial changes as '
                      f'"Str 18 (16 + 2)"): {text}')


# ------------------------------------------------------------------ feats
class FeatIndex:
    def __init__(self, ref):
        self.by_name = {r['n']: r for r in ref.records('feats')}
        names = sorted(self.by_name, key=len, reverse=True)
        self.rx = re.compile(r'(?<![A-Za-z])(' + '|'.join(map(re.escape, names)) + r')(?![A-Za-z])')

    def req(self, name):
        return (self.by_name.get(name) or {}).get('req') or {}

    def find_all(self, seg):
        """[(name, choice)] for every feat named in a level-line part, in order."""
        out = []
        for m in self.rx.finditer(seg):
            if re.match(r' [A-Z][a-z]', seg[m.end():]):
                continue          # part of a longer name: "Second Chance Strike" is a trick, not Second Chance
            ch = re.match(r'\s*\(([^)]*)\)', seg[m.end():])
            choice = ch.group(1) if ch and not self.rx.search(ch.group(1)) else None
            out.append((m.group(1), choice))
        return out

    def find(self, seg):
        """(name, choice) for the first feat named in a level-line part, else None."""
        hits = self.find_all(seg)
        return hits[0] if hits else None


def _base(name):
    return re.sub(r'\s*\(.*\)$', '', name).strip()


def earliest_level(feats, cd, name, fighter_ok, bonus_bab_level=False, granted=(), _seen=None):
    """Earliest class level (single-classed) at which the BAB, fighter level, caster level, skill ranks and
    prerequisite feats of a feat can all be met. 99 = not reachable by this class alone.
    granted: feats every member of the class has from 1st (Guide.granted_feats)."""
    _seen = set() if _seen is None else _seen
    if name in _seen or name in granted:
        return 1
    _seen.add(name)
    req = feats.req(name)
    best = 1
    b = req.get('bab')
    if b:
        if bonus_bab_level and 'Combat' in (feats.by_name.get(name) or {}).get('ft', []):
            best = max(best, b)
        else:
            lv = next((L for L in range(1, 21) if cd.bab.get(L, 0) >= b), 99)
            best = max(best, lv)
    for sk, r in (req.get('skills') or {}).items():
        best = max(best, int(r))
    for c, lv in (req.get('class') or {}).items():
        if c == 'fighter':
            best = max(best, lv if (fighter_ok or bonus_bab_level) else 99)
        elif c == cd.key:      # "kineticist level 6th", "gunslinger level 11th"
            best = max(best, lv)
    if req.get('caster'):
        lv = next((L for L in range(1, 21) if cd.caster_level(L) >= req['caster']), 99)
        best = max(best, lv)
    for pf in req.get('feats') or []:
        base = _base(pf)
        if base in feats.by_name and not base.endswith('Proficiency'):
            best = max(best, earliest_level(feats, cd, base, fighter_ok, bonus_bab_level, granted, _seen))
    return best


def check_feat_rows(guide, ref, P, feats, cache):
    if guide.lvl_label != 'Lvl' or not guide.classes:
        return 0
    cd = cache.setdefault(guide.classes[0].lower(), ClassData(ref, guide.classes[0]))
    filled = 0
    for e in guide.entries():
        if not e.hit or e.hit.get('cat') != 'feats' or e.kind != 'feat':
            continue
        name = e.hit['name']
        if e.opts.get('bonus'):
            continue      # bonus=: lvl= is when a class bonus feat (combat style, fighter list) grants it, prerequisites waived
        fighter_ok = cd.key in FIGHTER_FOR_FEATS or (cd.key in FIGHTER_FOR_WEAPON and name in WEAPON_CHOICE_FEATS)
        lv = earliest_level(feats, cd, name, fighter_ok, guide.bonus_feat_bab == 'level', set(guide.granted_feats))
        if lv > 20:
            if e.lvl:
                P.err(f'feat row {name}: lvl={e.lvl}, but a single-classed {guide.cls.lower()} never meets its prerequisites; '
                      f'drop lvl= and say what it takes')
            continue
        if e.lvl is None:
            if lv > 1:
                e.opts['lvl'] = str(lv)
                filled += 1
        elif e.lvl < lv:
            P.err(f'feat row {name}: lvl={e.lvl}, but its prerequisites need level {lv} for a {guide.cls.lower()}')
    return filled


# ------------------------------------------------------------------ build paths
def _sequence(guide, bp, P):
    if guide.lvl_label != 'Lvl':
        return None
    if bp.sequence:
        return bp.sequence
    cls = bp.classes or [[guide.classes[0], 20]]
    if len(cls) == 1:
        return [[cls[0][0], 20]]
    P.err(f'Build Path "{bp.name}" is multiclass: give sequence=[[class, levels], ...] in the order taken')
    return None


def _check_path_feat(guide, feats, P, where, L, seg, name, choice, st, sc, increases, have, waived):
    """One feat on a Build Path level line: report unmet prerequisites, then add it to the feats the path has."""
    label = name + (f' ({choice})' if choice else '')
    if GRANT_RE.search(seg) or name in waived:
        have.add(name)
        return
    req = feats.req(name)
    bab, ftr = st['bab'], st['ftr']
    if choice and st.get('expertise') == choice.lower():
        for c, from_lv in FIGHTER_FOR_WEAPON.items():
            n = st['counts'].get(c, 0)
            if n >= from_lv:
                ftr += n
    for c in st.get('fighter_by', ()):
        ftr += st['counts'].get(c, 0)
    if '(B)' in seg and guide.bonus_feat_bab == 'level':
        bab, ftr = max(bab, L), max(ftr, L)
    why = []
    if req.get('bab', 0) > bab:
        why.append(f'BAB +{req["bab"]} (has +{bab})')
    for c, lv in (req.get('class') or {}).items():
        if c == 'fighter' and ftr < lv:
            why.append(f'fighter level {lv} (has {ftr})')
        elif c != 'fighter' and c in st['counts'] and st['counts'][c] < lv:
            why.append(f'{c} level {lv} (has {st["counts"][c]})')
    if req.get('caster', 0) > max(st['cl'].values() or [0]):
        why.append(f'caster level {req["caster"]} (has {max(st["cl"].values() or [0])})')
    for sk, r in (req.get('skills') or {}).items():
        if int(r) > L:
            why.append(f'{sk} {r} ranks (at most {L})')
    combat = 'Combat' in (feats.by_name.get(name) or {}).get('ft', [])
    for a, v in (req.get('abil') or {}).items():
        floor = guide.feat_ability_floor.get(a, 0) if combat else 0
        if a in sc and max(sc[a] + increases, floor) < v:
            why.append(f'{a} {v} (scores line has {a} {sc[a]})')
    for pf in req.get('feats') or []:
        base = _base(pf)
        if base.endswith('Proficiency') or base not in feats.by_name:
            continue
        if base not in have:
            why.append(f'{pf} first')
    if why:
        P.err(f'{where}, level {L}: {label} needs ' + '; '.join(why))
    have.add(name)


def check_paths(guide, ref, P, feats, cache):
    spell_rx, spell_lv = None, {}
    if guide.spell_list:
        k = ref.spell_class_index(guide.spell_list)
        for lv, r in ref.class_spells(guide.spell_list):
            spell_lv[r['n']] = lv
        # Reference names put the modifier last ("Evolution Surge, Lesser"); guides write it first. Add that spelling, so
        # "Lesser Evolution Surge" is read as one name and not as the shorter spell inside it.
        for n, lv in list(spell_lv.items()):
            base, sep, mod = n.rpartition(', ')
            if sep and mod in ('Lesser', 'Greater', 'Mass', 'Communal', 'Improved', 'Quickened'):
                spell_lv.setdefault(f'{mod} {base}', lv)
        names = sorted(spell_lv, key=len, reverse=True)
        spell_rx = re.compile(r'(?<![A-Za-z])(' + '|'.join(map(re.escape, names)) + r')(?![A-Za-z])')
    granted_all = set(guide.granted_feats)
    for bp in guide.paths():
        seq = _sequence(guide, bp, P)
        if not seq:
            continue
        tl = Timeline(ref, seq, cache)
        single = len(seq) == 1
        sc = {}
        for label, text in bp.build:
            if label.lower().startswith('scores'):
                sc = listed_scores(text)
        have = (set(granted_all) - set(bp.lost)) | set(bp.granted)
        where = f'Build Path "{bp.name}"'
        expertise, fighter_by = None, set()
        for L, text in bp.levels:
            m = EXPERTISE_RE.search(text)
            if m:
                expertise = m.group(1).strip().lower()
            fighter_by |= {c for f, c in FIGHTER_BY_FEATURE.items() if f in text.lower()}
            st = dict(tl.at(L), expertise=expertise, fighter_by=fighter_by)
            increases = L // 4
            for seg in re.split(r'[;,]', text):
                if NOT_RULE_RE.search(seg):
                    continue
                for name, choice in feats.find_all(seg):
                    _check_path_feat(guide, feats, P, where, L, seg, name, choice, st, sc, increases, have, bp.waived)
            if spell_rx and single:
                bare = feats.rx.sub(' ', ','.join(s for s in re.split(r'[;,]', text) if not NOT_RULE_RE.search(s)))
                mx = st['spell'].get(seq[0][0].lower())
                for m in spell_rx.finditer(bare):
                    if re.match(r' [A-Z][a-z]', bare[m.end():]):
                        continue      # part of a longer name: "Snare Trap" is a ranger trap, not the spell
                    lv = spell_lv[m.group(1)]
                    if mx is None or lv > mx:
                        P.err(f'{where}, level {L}: {m.group(1)} is a level {lv} {guide.spell_list} spell; '
                              f'the class casts up to level {mx if mx is not None else "none"} by then')
            for m in re.finditer(r'\b(\d+(?:st|nd|rd|th))-level (arcane |divine )?spells', text):
                claim = ordinal(m.group(1))
                kind = (m.group(2) or '').strip()
                got = _best(st['spell'], kind)
                if got is not None and claim != got:
                    P.err(f'{where}, level {L}: says {m.group(0)}, but the class sequence casts level {got} spells by then')
        st20 = tl.at(20)
        texts = [bp.multiclass] + [t for lbl, t in bp.build if lbl.lower().startswith('class')] + [t for L, t in bp.levels if L == 20]
        for t in texts:
            for m in re.finditer(r'\b(?:(arcane|divine) )?caster level (?:at 20th:? )?(\d+)(?:,? divine (\d+))?', t or '', re.I):
                kind, n, div = (m.group(1) or '').lower(), int(m.group(2)), m.group(3)
                got = _best(st20['cl'], kind)
                if got and n != got:
                    P.err(f'{where}: says caster level {n} at 20th, but the class sequence gives {got}')
                if div and _best(st20['cl'], 'divine') != int(div):
                    P.err(f'{where}: says divine caster level {div} at 20th, but the class sequence gives '
                          f'{_best(st20["cl"], "divine")}')


def _best(per_class, kind):
    vals = [v for c, v in per_class.items() if v is not None and (not kind or (c in ARCANE if kind == 'arcane' else c in DIVINE))]
    return max(vals) if vals else None


# ------------------------------------------------------------------ entry point
def run(guide, ref, P):
    cache = {}
    feats = FeatIndex(ref)
    check_point_buy(guide, P)
    filled = check_feat_rows(guide, ref, P, feats, cache)
    check_paths(guide, ref, P, feats, cache)
    return filled
