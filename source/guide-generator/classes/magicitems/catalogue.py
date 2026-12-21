"""Magic Item Guide, Part II: the complete catalogue.

Every official magic item in builder-ref (magic-items.json), plus alchemical items, poisons and drugs (equipment.json), in
alphabetical tables by type and slot. Each row is built from the reference record: its price, slot and caster level, and a
one-line summary taken from the item's own rules text (summary() picks the first sentence that says what the item does,
skipping descriptive flavor). Items rated in Part I show their rating and link to their rated entry; the rest link to
Archives of Nethys. Nothing here is typed by hand, so a reference-data update refreshes the catalogue on the next build.
"""
import re
from guidegen.ref import norm
from .data import LOOKUP, ABILITY_PRICE

# ------------------------------------------------------------------ sections: (title, subtitle, key, [(heading, groups, filter)])
# filter: 'quality' keeps only special abilities (slot "... quality"), 'specific' keeps the rest, None keeps all.
W = ('weapons-a-e', 'weapons-f-o', 'weapons-p-t', 'weapons-u-z')
A = ('armor-and-shields-a-l', 'armor-and-shields-m-z')
SLOTTED = [('Belts', 'wondrous-belts'), ('Body', 'wondrous-body'), ('Chest', 'wondrous-chest'), ('Eyes', 'wondrous-eyes'),
           ('Feet', 'wondrous-feet'), ('Hands', 'wondrous-hands'), ('Head', 'wondrous-head'), ('Headband', 'wondrous-headband'),
           ('Neck', 'wondrous-neck'), ('Shoulders', 'wondrous-shoulders'), ('Wrists', 'wondrous-wrist')]
OTHER_TYPES = [('Potions and elixirs', 'potions-and-elixirs'), ('Construct modifications', 'other-constructmods'),
               ('Demonic implants', 'other-demonicimplants'), ('Devil talismans', 'other-deviltalismans'),
               ('Elemental augmentations', 'other-elementalaugmentations'), ('Fleshcrafting', 'other-fleshcrafting'),
               ('Genie seals', 'other-genieseals'), ('Infused poisons', 'other-infusedpoisons'), ('Juju fetishes', 'other-jujufetishes'),
               ('Necrografts', 'other-necrografts'), ('Necrotoxins', 'other-necrotoxins'), ('Magic plants', 'other-plants'),
               ('Relics', 'other-relics'), ('Scaling items', 'other-scaling'), ('Item sets', 'other-sets'),
               ('Shadow piercings', 'other-shadowpiercings'), ('Magic tattoos', 'other-tattoos'), ('Hidden Sin Empire runes', 'other-thassilonianrunes')]

MAGIC_SECTIONS = [
    ('Catalogue: Weapons', 'Every weapon special ability and specific magic weapon', 'cat-weapons',
     [('Weapon special abilities', W, 'quality'), ('Specific magic weapons', W, 'specific')]),
    ('Catalogue: Armor and Shields', 'Every armor and shield special ability and specific suit or shield', 'cat-armor',
     [('Armor and shield special abilities', A, 'quality'), ('Specific magic armor and shields', A, 'specific')]),
    ('Catalogue: Rings, Rods and Staves', 'Every ring, rod and staff', 'cat-rings-rods-staves',
     [('Rings', ('rings',), None), ('Rods', ('rods',), None), ('Staves', ('staves',), None)]),
    ('Catalogue: Wondrous Items by Slot', 'Every slotted wondrous item, slot by slot', 'cat-wondrous',
     [(t, (grp,), None) for t, grp in SLOTTED]),
    ('Catalogue: Slotless Wondrous Items and Ioun Stones', 'Every wondrous item that takes no body slot', 'cat-slotless',
     [('Ioun stones', ('wondrous-ioun',), None),
      ('Slotless wondrous items', ('wondrous-other-a-c', 'wondrous-other-d-g', 'wondrous-other-h-m', 'wondrous-other-n-s', 'wondrous-other-t-z'), None)]),
    ('Catalogue: Potions, Elixirs and Special Item Types', 'Elixirs, implants, tattoos, fetishes, item sets and the other special kinds', 'cat-special',
     [(t, (grp,), None) for t, grp in OTHER_TYPES]),
    ('Catalogue: Intelligent Items, Cursed Items and Artifacts', 'The items you find rather than buy', 'cat-unusual',
     [('Intelligent items', ('intelligent-items',), None), ('Cursed items', ('cursed-items',), None),
      ('Artifacts', ('artifacts-a-r', 'artifacts-s-z'), None)]),
]
ALCHEMY = [('Alchemical weapons', 'gear-alchemical-weapons'), ('Alchemical remedies', 'gear-alchemical-remedies'),
           ('Alchemical tools', 'gear-alchemical-tools'), ('Concoctions', 'gear-concoction'), ('Tinctures', 'gear-tincture'),
           ('Herbs', 'gear-herbs')]
POISONS = ('poisons-a-g', 'poisons-h-s', 'poisons-t-w')

# ------------------------------------------------------------------ one-line summaries from the rules text
MECHANICS = re.compile(r'\+\d|\bbonus|\bpenalt|\bDC\b|once per|/day|\bper day|\bcast|\bgrants?\b|\bgains?\b|\ballows?\b|\bdamage|'
                       r'\bcan\b|\bwearer|\bwielder|\bfunctions?\b|\bacts? as\b|\bresist|\bimmun|\bsav(e|ing)|\bspell|\bhit points?|'
                       r'\baction\b|\btreated as\b|\bcounts? as\b|\buser\b|\bholder\b|\bwhen\b|\bAC\b|\bcheck', re.I)
STRONG = re.compile(r'\+\d|\bbonus\b|\bDC \d|per day|/day|\bcasts?\b|\bas (?:the|if|though)\b|\bmay replace\b|\bfunctions? as\b|\bgrants?\b|'
                    r'\bdamage\b|\bimmun|\bresistance\b|\bsaving throws?\b|\bcheck|\bpenalty|\b\d+d\d+', re.I)
ABBREV = re.compile(r'(\bft|\blbs?|\bpg|\be\.g|\bi\.e|\bvs|\bmin|\brd|\bNo|\bSt|\bcu|\bin|\boz|\bgp|\bsp|\bcp|\bpp|\bDr|\bMr)\.$')
CUT = re.compile(r'\b(Creation Requirements|Requirements|Construction Requirements|Construction|Destruction|Source URLs|Alchemical Recipe|Statistics)\b')
MAX_CHARS = 190
CRAFT_TRAILER = re.compile(r'\s*\bCraft \(Alchemy\) DC \d+\b(?! check)')   # the recipe line closing an alchemical item
CRAFTING_SENTENCE = re.compile(r'^(Crafting\b|This item can be crafted\b|[^.]{0,40}\bcan be crafted with a successful\b)')
CONNECTIVE = re.compile(r'^(\(|Penalty:|Furthermore|In addition|Additionally|For example|However|Also|Moreover|Otherwise)')


HEAD_LINE = re.compile(r'^(?:\[D&D|Introduced In|Suitable For|3\.5 note|Source |Path: |Aura |Slot |Price |Weight |Category |Type |Saving Throw|Alignment|Ego |'
                       r'Senses|Communication|Languages|Powers|Int \d|CL \d|Requirements|Construction|Cost |CR Increase|Fleshwarper|Elixir|\|)')


def _body(text, name=''):
    """The item's description: its lines after the Source/Aura/Slot/Price/Weight header (and, for construct
    modifications, the Requirements and CR lines), up to Requirements, Construction or Destruction."""
    lines = [l.strip() for l in text.replace('\r', '').split('\n')]
    k = 0
    while k < len(lines) and (not lines[k] or HEAD_LINE.match(lines[k])):
        k += 1
    body = re.sub(r'\s+', ' ', ' '.join(lines[k:])).strip()
    if body.startswith('Gather DC'):           # herbs: Gather / Terrain / Preparation lines, then what the herb does
        m = re.search(r'\bUse (?=[A-Z])', body)
        if m:
            body = body[m.end():]
    body = CRAFT_TRAILER.sub('', body).strip()
    m = CUT.search(body)
    return body[:m.start()].strip() if m else body


def _sentences(body):
    raw = re.split(r'(?<=[.!?])\s+(?=[A-Z0-9"“(])', body)
    out = []
    for s in raw:
        if out and ABBREV.search(out[-1]):
            out[-1] += ' ' + s
        else:
            out.append(s)
    return [s.strip() for s in out if s.strip()]


ABLE = re.compile(STRONG.pattern + r'|\b(?:can|gains?|may)\b', re.I)
BACKREF = re.compile(r'^(?:Treat )?(?:These|This) ((?:[\w’\'-]+ ){0,2}[\w’\'-]+)', re.I)


def _backref(s, name):
    """True when the sentence opens by pointing back at something other than the item ("These vibrations reduce…")."""
    m = BACKREF.match(s)
    if not m or re.search(r'\+\d', s) or (s.split()[0].lower() == 'this' and m.group(1).split()[0].endswith('s')):
        return False      # "This +1 rapier…" is the item itself; "This grants…" is the item's effect
    words = {w.lower().rstrip('s') for w in re.findall(r"[\w']+", name)} | {'item', 'ring', 'armor', 'weapon', 'shield', 'staff', 'rod', 'wand', 'potion', 'cloak', 'mask', 'helm', 'belt', 'boot', 'glove', 'amulet', 'elixir', 'coin'}
    return not any(w.lower().rstrip('s') in words for w in re.findall(r"[\w']+", m.group(1)))


def summary(text, name=''):
    ss = _sentences(_body(text, name))
    if not ss:
        return ''
    ss = [s for s in ss if not CRAFTING_SENTENCE.match(s)] or ss
    ok = [i for i, s in enumerate(ss[:5]) if not CONNECTIVE.match(s)] or [0]
    pick = next((i for i in ok if STRONG.search(ss[i])), None)
    if pick is None:
        pick = next((i for i in ok if MECHANICS.search(ss[i])), ok[0])
    if (pick > 0 and pick - 1 in ok and _backref(ss[pick], name) and ABLE.search(ss[pick - 1])
            and len(ss[pick - 1]) < 1.5 * MAX_CHARS):
        pick -= 1     # "These vibrations…", "Treat these attacks…": start one sentence earlier, where the thing is named
    out = ss[pick]
    if len(out) < 80 and pick + 1 < len(ss):
        out += ' ' + ss[pick + 1]
    out = out.replace('*', '').replace('[[', '[').replace(']]', ']').replace('\\', '/').replace('|', '/')
    out = re.sub(r'\{\{', '{', out)
    if len(out) > MAX_CHARS:
        out = out[:MAX_CHARS].rsplit(' ', 1)[0].rstrip(',;:') + '…'
    return out


# ------------------------------------------------------------------ prices
GP = re.compile(r'([\d,]+(?:\.\d+)?) ?gp')


def short_price(p):
    p = (p or '').strip()
    if not p or p.lower() == 'none':
        return '—'
    m = re.match(r'^\+(\d+) bonus', p)
    if m:
        return '+' + m.group(1)
    nums = GP.findall(p)
    grades = [int(x) for x in re.findall(r'\+(\d+) bonus', p)]
    if not nums and len(grades) > 1:            # fortification, spell resistance: several grades
        return f'+{min(grades)} to +{max(grades)}'
    if len(nums) > 1:
        vals = sorted({float(x.replace(',', '')) for x in nums})
        f = lambda v: f'{v:,.0f}' if v == int(v) else f'{v:,.1f}'
        return f'{f(vals[0])} to {f(vals[-1])} gp' if len(vals) > 1 else f'{f(vals[0])} gp'
    if len(p) > 28:
        return p[:26].rsplit(' ', 1)[0] + '…'
    return p


# ------------------------------------------------------------------ rows
def _text_price(text):
    """The Price line of the rules text, for the few records whose price field is empty (feather tokens)."""
    m = re.search(r'\bPrice ([^;\n]*?\d gp[^;\n]*)', text)
    return m.group(1).strip() if m else ''


def _rated_map(g, ref):
    """id(reference record) -> rated entry, for the entries rated in Part I."""
    out = {}
    for e in g.entries():
        how = LOOKUP.get(e.kind)
        if callable(how):
            h = how(ref, e.opts.get('db') or e.name)
            if h:
                out[id(h['rec'])] = e
    return out


def _records(ref, cat, groups):
    for r in ref.records(cat):
        if r['grp'] in groups and 'third-party' not in (r.get('tags') or []):
            yield r


def _name_cell(r, rated, link_kind):
    e = rated.get(id(r))
    if e:
        return f'[[{e.kind}:{e.name}|{r["n"]}]] {{{{rating:{e.rating}}}}}' if e.rating else f'[[{e.kind}:{e.name}|{r["n"]}]]'
    return f'[[{link_kind}:{r["n"]}|{r["n"]}]]'


def _tag(r):
    tags = r.get('tags') or []
    return ' (3.5e)' if '3.5e' in tags else ''


def magic_rows(ref, g, groups, flt, rated):
    rows = []
    for r in _records(ref, 'magic-items', groups):
        slot = re.split(r'\s*Price\b', (r.get('slot') or ''))[0].strip(' ;')   # one record runs its Price line into the slot
        text = ref.text('magic-items', r['_i']).get('t', '')
        # A special ability is priced as "+N bonus" or "+N gp"; many (ACG, Hidden Middle Sea and later books) list their slot as "none" instead of "... quality".
        quality = slot.endswith('quality') or bool(ABILITY_PRICE.match(str(r.get('price') or '').strip()))
        if flt == 'quality' and not quality: continue
        if flt == 'specific' and quality: continue
        kind = 'wability' if r['grp'].startswith('weapons-') else 'aability' if r['grp'].startswith('armor-') else 'cat-item'
        if kind != 'cat-item' and not quality:
            kind = 'cat-arms-w' if r['grp'].startswith('weapons-') else 'cat-arms-a'
        cl = (r.get('cl') or '').strip()
        sl = '' if quality or slot in ('', 'none', '—') else slot
        price = r.get('price') or _text_price(text)
        if str(price).strip() == 'gp':           # fleshcrafts sold only as an elixir: "Price gp; Elixir Price 500 gp"
            m = re.search(r'Elixir Price ([\d,]+ gp)', text)
            price = f'elixir {m.group(1)}' if m else ''
        meta = ' · '.join(x for x in (sl, f'CL {cl}' if cl else '') if x)
        rows.append((r['n'].lower(), [_name_cell(r, rated, kind) + _tag(r), short_price(price), meta, summary(text, r['n'])]))
    rows.sort(key=lambda x: x[0])
    return [x[1] for x in rows]


def catalogue(g, ref, ask):
    rated = _rated_map(g, ref)
    total = 0
    for title, sub, key, parts in MAGIC_SECTIONS:
        c = g.chapter(title, sub, key=key)
        counts = []
        blocks = []
        for heading, groups, flt in parts:
            rows = magic_rows(ref, g, set(groups), flt, rated)
            counts.append((heading, len(rows)))
            blocks.append((heading, rows))
        n_all = sum(n for _, n in counts)
        total += n_all
        c.p(f'{n_all:,} items, A to Z in each table: ' + ', '.join(f'{h.lower()} ({n:,})' for h, n in counts) + '. '
            'A coloured rating after a name means Part I rates it; the name then links to that entry. Other names link to '
            'their full rules on Archives of Nethys. The summary is the item\'s own rules text, cut to one line.', 'small')
        abil = any(f == 'quality' for _, _, f in parts)
        for heading, rows in blocks:
            if not rows: continue
            c.h(heading)
            if abil and 'abilities' in heading:
                c.table(['Ability', 'Price', 'CL', 'What it does'], [[a, b, m.replace('CL ', ''), d] for a, b, m, d in rows],
                        [0.24, 0.1, 0.06, 0.6], title='')
            else:
                c.table(['Item', 'Price', 'Slot · CL', 'What it does'], rows, [0.25, 0.13, 0.12, 0.5], title='')
    alchemy(g, ref, rated)
    poisons(g, ref)
    g._catalogue_total = total


def alchemy(g, ref, rated):
    c = g.chapter('Catalogue: Alchemical Items', 'Splash weapons, remedies, tools, concoctions, tinctures and herbs', key='cat-alchemy')
    parts = []
    for heading, grp in ALCHEMY:
        rows = []
        for r in _records(ref, 'equipment', {grp}):
            wt = (r.get('wt') or '').strip()
            rows.append((r['n'].lower(), [f'[[cat-eq:{r["n"]}|{r["n"]}]]', short_price(r.get('cost')), wt or '—', summary(ref.text('equipment', r['_i']).get('t', ''), r['n'])]))
        rows.sort(key=lambda x: x[0])
        parts.append((heading, [x[1] for x in rows]))
    c.p(f'{sum(len(r) for _, r in parts):,} items. Anyone can use an alchemical item; most are thrown (splash weapons, a ranged touch '
        'attack) or drunk (a standard action). An alchemist crafts them with Craft (alchemy): the item\'s price in silver pieces of progress '
        'per check. Alchemical bonuses don\'t stack with each other.', 'small')
    for heading, rows in parts:
        c.h(heading)
        c.table(['Item', 'Price', 'Weight', 'What it does'], rows, [0.25, 0.1, 0.09, 0.56], title='')


def _poison_effect(r, text):
    """Effect cell: the record's effect (or the rules text's Effect line, when the record cut it short), plus the secondary effect."""
    eff = (r.get('effect') or '').strip()
    m = re.search(r'(?:^|\n)(?:Initial )?Effect ([^;\n]+(?:\n(?![A-Z][a-z]+ )[^\n]+)?)', text)
    if m:
        line = re.sub(r'\s+', ' ', m.group(1)).strip()
        if len(line) > len(eff) and line.startswith(eff):
            eff = line
    if (r.get('effect2') or '').strip():
        eff = f'initial {eff}; secondary {r["effect2"].strip()}'
    return eff


def _poison_records(ref):
    """Poison records, one per poison: the Core Rulebook sample-poison copies (several priced N/A) of poisons that Ultimate Equipment
    reprints with a price are dropped, keeping the priced reprint."""
    best = {}
    for r in _records(ref, 'equipment', set(POISONS)):
        k = r['n'].lower().replace('othur', 'other')
        rank = (bool(GP.search(r.get('cost') or '')), r.get('src') != 10)
        if k not in best or rank > best[k][0]:
            best[k] = (rank, r)
    return [r for _, r in best.values()]


def poisons(g, ref):
    c = g.chapter('Catalogue: Poisons and Drugs', 'Every poison and drug: delivery, save, timing, effect and price', key='cat-poisons')
    rows = []
    for r in _poison_records(ref):
        text = ref.text('equipment', r['_i']).get('t', '')
        timing = ' · '.join(x for x in ((r.get('onset') or '').strip() and f'onset {r["onset"].strip()}', (r.get('freq') or '').strip()) if x)
        rows.append((r['n'].lower(), [f'[[cat-eq:{r["n"]}|{r["n"]}]]' + _tag(r), (r.get('type') or '—').strip(), (r.get('save') or '—').replace('Fortitude', 'Fort').strip(),
                                    timing or '—', _clip(_poison_effect(r, text), 120), (r.get('cure') or '—').replace('consecutive saves', 'saves in a row').strip(), short_price(r.get('cost'))]))
    rows.sort(key=lambda x: x[0])
    drugs = []
    for r in _records(ref, 'equipment', {'drugs'}):
        drugs.append((r['n'].lower(), [f'[[cat-eq:{r["n"]}|{r["n"]}]]' + _tag(r), (r.get('type') or '—').strip(), (r.get('addiction') or '—').replace('Fortitude', 'Fort').strip(),
                                     _clip((r.get('effect') or '').strip(), 150), (r.get('dmg') or '—').strip(), short_price(r.get('cost'))]))
    drugs.sort(key=lambda x: x[0])
    c.p(f'{len(rows)} poisons and {len(drugs)} drugs. **Using poison:** applying it to a weapon is a standard action, with a 5% chance to poison '
        'yourself unless you have poison use. **Injury** poisons go on weapons, **contact** poisons on objects, **ingested** poisons in food, '
        '**inhaled** poisons fill a 10-foot cube. A failed save applies the effect, and you save again at the listed frequency until its duration runs '
        'out or you make the saves listed under Cure; "initial … secondary" means the first failed save gives the first effect and later ones the second. '
        'A poison with no Cure entry needs magic such as neutralize poison. N/A means no price is given. Many settlements restrict poison; ask before you plan to buy it.', 'small')
    c.h('Poisons')
    c.table(['Poison', 'Type', 'Save', 'Onset · frequency', 'Effect', 'Cure', 'Price'], [x[1] for x in rows],
            [0.17, 0.08, 0.1, 0.17, 0.27, 0.09, 0.12], title='')
    c.h('Drugs')
    c.p('A drug gives its effect, then deals its damage, and each dose risks addiction (a disease with the save shown).', 'small')
    c.table(['Drug', 'Type', 'Addiction', 'Effect', 'Damage', 'Price'], [x[1] for x in drugs], [0.15, 0.08, 0.15, 0.38, 0.12, 0.12], title='')


def _clip(s, n):
    s = re.sub(r'\s+', ' ', s).replace('|', '/').replace('*', '')
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'
