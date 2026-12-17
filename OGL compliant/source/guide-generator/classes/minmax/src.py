"""Bonus-source tables for the Min-Max Tome.

A source row is one line:   type | Source | bonus | note | key=value; ...
  type    bonus type key (see TYPES), or '-' to continue the type of the row above
  Source  a [[link]] (spell, feat, item or trait: the build checks it against builder-ref) or plain text (class features, rules)
  bonus   the number as printed: '+4', '+1 to +5', '+1/3 lvls (max +3)'
  keys    get=  how you get it (overrides the automatic spell levels / item price)
          lasts= duration and action (overrides the automatic spell duration)
          eitr= a THIRD-PARTY note shown in teal under the row (Elephant in the Room)
          ask=  an Ask Your GM item number

For a spell the 'Get it' column shows the lowest spell levels from builder-ref and 'Lasts' shows its duration, casting time and range;
for a magic item, its price and slot. Every row is also written to the builder .json (meta.bonus_sources), so the builder can offer
"what raises this number" by bonus type.
"""
import re

TYPES = {
    'alchemical': 'Alchemical', 'armor': 'Armor', 'circumstance': 'Circumstance', 'competence': 'Competence',
    'deflection': 'Deflection', 'dodge': 'Dodge', 'enhancement': 'Enhancement', 'inherent': 'Inherent', 'insight': 'Insight',
    'luck': 'Luck', 'morale': 'Morale', 'natural': 'Natural armor', 'na-enh': 'Enhancement (natural armor)', 'profane': 'Profane',
    'racial': 'Racial', 'resistance': 'Resistance', 'sacred': 'Sacred', 'shield': 'Shield', 'size': 'Size', 'trait': 'Trait',
    'untyped': 'Untyped', 'base': 'Base', 'ability': 'Ability', 'feat': 'Untyped (feat)', 'class': 'Class feature',
    'penalty': 'Penalty', 'option': 'Option', 'dice': 'Extra dice', 'mult': 'Multiplier', 'other': 'Other',
    'miss': 'Miss chance', 'dr': 'Damage reduction', 'resist': 'Energy resistance', 'sr': 'Spell resistance', 'immunity': 'Immunity',
    'speed': 'Speed', 'heal': 'Healing', 'slots': 'Spell slots',
}
STACKS = {'dodge', 'untyped', 'racial', 'circumstance', 'feat', 'base', 'dice'}

# spell list order for the Get it column, and short names
SPELL_ABBR = [('wizard', 'Wiz'), ('cleric', 'Clr'), ('druid', 'Drd'), ('bard', 'Brd'), ('alchemist', 'Alc'), ('inquisitor', 'Inq'),
              ('magus', 'Mag'), ('witch', 'Wit'), ('paladin', 'Pal'), ('ranger', 'Rgr'), ('psychic', 'Psy'), ('shaman', 'Sha'),
              ('skald', 'Skd'), ('summoner', 'Sum'), ('bloodrager', 'Bld'), ('warpriest', 'Wpr'), ('hunter', 'Hun'),
              ('antipaladin', 'Apl'), ('occultist', 'Occ'), ('mesmerist', 'Mes'), ('spiritualist', 'Spi'), ('medium', 'Med'),
              ('investigator', 'Inv')]
SAME_AS = {'sorcerer': 'wizard', 'arcanist': 'wizard', 'oracle': 'cleric'}


def _short_dur(d):
    d = (d or '').strip()
    d = d.replace('min./level', 'min/lvl').replace('minute/level', 'min/lvl').replace('minutes/level', 'min/lvl')
    d = d.replace('hours/level', 'hr/lvl').replace('hour/level', 'hr/lvl').replace('round/level', 'rd/lvl').replace('rounds/level', 'rd/lvl')
    d = d.replace('day/level', 'day/lvl').replace('days/level', 'day/lvl').replace(' (D)', '').replace('instantaneous', 'instant')
    return d


def _short_ct(c):
    c = (c or '').lower()
    for a, b in (('1 standard action', 'std'), ('1 swift action', 'swift'), ('1 immediate action', 'immediate'), ('1 move action', 'move'),
                 ('1 full-round action', 'full-round'), ('1 round', '1 round'), ('1 minute', '1 min'), ('10 minutes', '10 min'),
                 ('1 hour', '1 hr')):
        if c.startswith(a): return b
    return c[:14]


def spell_get(ref, rec):
    sc = ref.L['spell_class']
    lv = {sc[int(k)]: v for k, v in rec.get('lv', {}).items()}
    for k, v in SAME_AS.items():
        if k in lv and v not in lv: lv[v] = lv[k]
    seen = [(lv[c], ab) for c, ab in SPELL_ABBR if c in lv]
    seen.sort(key=lambda x: x[0])
    shown = seen[:4]
    more = len(seen) - len(shown)
    return ', '.join(f'{ab} {l}' for l, ab in shown) + (f' +{more}' if more > 0 else '')


def spell_lasts(rec):
    rng = (rec.get('rng') or '').lower()
    who = 'self' if rng.startswith('personal') else ('touch' if rng.startswith('touch') else ('area' if rec.get('area') or 'burst' in (rec.get('tgt') or '') or 'allies' in (rec.get('tgt') or '') else 'range'))
    return f"{_short_dur(rec.get('dur'))} · {_short_ct(rec.get('ct'))} · {who}"


def _k(n):
    """1500 -> '1.5k', 27500 -> '27.5k', 800 -> '800 gp'."""
    return f'{n / 1000:g}k' if n >= 1000 else f'{n} gp'


def _gp(p):
    """Shorten a builder-ref price: every number of 1,000 or more becomes 'k'; a lone number under 1,000 keeps 'gp'."""
    p = re.sub(r'\s*gp\b', '', str(p or '')).strip()
    p = re.sub(r'\(\s*\+', '(+', p)
    p = re.sub(r'\(\s+', '(', p)
    p = re.sub(r'\d{1,3}(?:,\d{3})+|\d{4,}', lambda m: _k(int(m.group(0).replace(',', ''))).replace(' gp', ''), p)
    if re.fullmatch(r'\d+', p): p += ' gp'
    return p


def item_get(rec):
    p = rec.get('price') or rec.get('cost') or ''
    m = re.match(r'^\+(\d+) bonus$', str(p).strip())
    if m:                                   # a weapon or armor property priced as a bonus equivalent
        return f'+{m.group(1)} equivalent · ' + str(rec.get('slot') or 'property').replace(' quality', ' property')
    out = _gp(p)
    slot = str(rec.get('slot') or '')
    if 'quality' in slot: out += ' · ' + slot.replace(' quality', ' property')
    elif slot not in ('', 'none', '—', '-', 'None'): out += f' · {slot}'
    else: out += ' · slotless'
    return out


def item_lasts(name, slot):
    n = name.lower()
    if n.startswith(('manual of', 'tome of')): return 'permanent (read it)'
    if 'ioun stone' in n: return 'orbits your head'
    if n.startswith(('elixir', 'potion', 'oil of')): return 'one dose'
    if 'quality' in slot: return 'on the item'
    return 'worn' if slot not in ('', 'none', '—', 'None') else 'carried'


class Src:
    def __init__(self, typ, source, bonus, note, opts):
        self.typ, self.source, self.bonus, self.note, self.opts = typ, source, bonus, note, opts


LINK = re.compile(r'^\[\[([^\]|]+?)(?:\|([^\]]+))?\]\]')


def parse(text):
    out, last = [], None
    for raw in text.strip().splitlines():
        line = raw.strip()
        if not line or line.startswith('#'): continue
        parts = [p.strip() for p in re.split(r'\|(?![^\[]*\]\])', line)]
        if len(parts) < 4: raise ValueError('source row needs type | source | bonus | note: ' + line)
        typ = parts[0]
        if typ == '-': typ = last
        if typ not in TYPES: raise ValueError(f'unknown bonus type {typ!r}: {line}')
        last = typ
        opts = {}
        if len(parts) > 4 and parts[4]:
            for kv in parts[4].split(';'):
                if not kv.strip(): continue
                k, eq, v = kv.partition('=')
                if not eq: raise ValueError(f'bad option {kv!r}: {line}')
                opts[k.strip()] = v.strip()
        out.append(Src(typ, parts[1], parts[2], parts[3], opts))
    return out


def fill(ref, rows):
    """Fill get/lasts from builder-ref for linked spells and items."""
    for r in rows:
        m = LINK.match(r.source)
        r.db = None
        if not m: continue
        name = m.group(1)
        kind, _, nm = name.partition(':')
        if not _: nm = name
        h = None
        for k in ((kind,) if kind in ('spell', 'item', 'feat', 'trait') and _ else ('spell', 'item', 'feat', 'trait')):
            h = ref.find(k, nm)
            if h: break
        if not h: continue          # the link check reports it
        r.db = h['name']
        rec = h['rec']
        if h['cat'] == 'spells':
            r.opts.setdefault('get', spell_get(ref, rec))
            r.opts.setdefault('lasts', spell_lasts(rec))
        elif h['cat'] in ('magic-items', 'equipment'):
            r.opts.setdefault('get', item_get(rec))
            r.opts.setdefault('lasts', item_lasts(h['name'], str(rec.get('slot') or '')))
        elif h['cat'] == 'feats':
            ft = rec.get('ft') or []
            r.opts.setdefault('get', 'feat' + (f" ({', '.join(x.lower() for x in ft[:1])})" if ft else ''))
            r.opts.setdefault('lasts', 'always')
        elif h['cat'] == 'traits':
            r.opts.setdefault('get', 'trait' + (f" ({rec.get('type', '').lower()})" if rec.get('type') else ''))
            r.opts.setdefault('lasts', 'always')
    return rows


def table(ch, ref, rows_text, number, title='', g=None):
    """Add a bonus-source table to chapter ch. number: the stat these rows raise (for the .json)."""
    rows = fill(ref, parse(rows_text))
    body, last = [], None
    for r in rows:
        tname = TYPES[r.typ]
        stack = ' ·stacks' if r.typ in STACKS else ''
        tcell = f'**{tname}**' + (f' <stk>' if stack else '') if r.typ != last else ''
        last = r.typ
        note = r.note
        if r.opts.get('eitr'): note += ' {{label:eitr}} ' + r.opts['eitr']
        if r.opts.get('ask'): note += f" {{{{label:ask}}}} #{r.opts['ask']}"
        body.append([tcell.replace(' <stk>', ' (stacks)'), r.source, r.bonus, r.opts.get('get', ''), r.opts.get('lasts', ''), note])
        if g is not None:
            g.meta.setdefault('bonus_sources', []).append({
                'number': number, 'type': tname, 'stacks_with_itself': r.typ in STACKS, 'source': _plain(r.source), 'db': r.db,
                'bonus': r.bonus, 'get': r.opts.get('get', ''), 'lasts': r.opts.get('lasts', ''), 'note': _plain(r.note),
                **({'eitr': _plain(r.opts['eitr'])} if r.opts.get('eitr') else {}),
                **({'ask_your_gm': int(r.opts['ask'])} if r.opts.get('ask') else {})})
    ch.table(['Type', 'Source', 'Bonus', 'Get it', 'Lasts · action', 'Notes'], body, [0.12, 0.17, 0.09, 0.17, 0.15, 0.30], title=title)
    return rows


def _plain(s):
    s = re.sub(r'\[\[([^\]|]+?)(?:\|([^\]]+))?\]\]', lambda m: m.group(2) or m.group(1).split(':', 1)[-1], s or '')
    s = re.sub(r'\{\{label:(\w+)\}\}', '', s)
    return re.sub(r'\*\*?(.+?)\*\*?', r'\1', s).strip()
