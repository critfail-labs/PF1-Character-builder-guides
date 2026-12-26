"""Check a guide against builder-ref before anything is rendered.

- every rated entry must resolve to exactly one reference record (or carry ref=no)
- every [[link]] in text must name a rated entry or a resolvable reference entry
- spell levels in the guide must match the class list
- duplicate entries are errors
The build stops on errors; warnings are printed and written to the build report.
"""
import re
from . import checks
from .dsl import SpellLevel, Rated, Para, Bullets, Callout, Table, BuildPath, Head

LINK_RE = re.compile(r'\[\[([^\]|]+?)(?:\|([^\]]+))?\]\]')

# guide kind -> how to look it up
LOOKUP = {
    'feat': ('feat', None), 'spell': ('spell', None), 'trait': ('trait', None), 'item': ('item', None),
    'archetype': ('archetype', 'CLS'), 'race': ('race', None), 'prestige': ('class', None), 'class': ('class', None),
    'school': ('option', 'wizard-schools'), 'discovery': ('option', 'wizard-arcane-discoveries'),
    'familiar': ('option', 'familiar-wizard-familiars'), 'exploit': ('option', 'arcanist-exploits'),
    'hex': ('option', 'witch-hexes'), 'bloodline': ('option', 'sorcerer-bloodlines'),
    'familiar-archetype': ('archetype', 'familiar'),
}


def _find(ref, guide, typ, arg, name):
    """One lookup rule applied to one name. For archetypes, arg is a class key ('CLS' = the guide's own class).
    typ may also be a callable(ref, name) -> Hit or None, for sources outside builder-ref (see guidegen/extra)."""
    if callable(typ):
        return typ(ref, name)
    if typ == 'archetype':
        return ref.find('archetype', name, cls=guide.arch_cls if arg == 'CLS' else arg)
    if typ == 'option':
        return ref.find('option', name, group=arg)
    return ref.find(typ, name)


class Problems:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, m): self.errors.append(m)
    def warn(self, m): self.warnings.append(m)


def resolve(guide, ref, lookup_extra=None):
    P = Problems()
    look = dict(LOOKUP); look.update(lookup_extra or {})
    seen = {}
    for e in guide.entries():
        if e.key in seen:
            P.err(f'duplicate entry {e.key} (chapters "{seen[e.key]}" and "{e.chapter}")')
        seen[e.key] = e.chapter
        if e.opts.get('ref') == 'no' or e.kind in ('role', 'tactic', 'multiclass'):
            continue
        how = look.get(e.kind)
        if not how:
            P.warn(f'no lookup rule for kind "{e.kind}" ({e.name}); add ref=no or a LOOKUP rule')
            continue
        typ, arg = how if isinstance(how, tuple) else (how, None)
        name = e.opts.get('db') or e.name
        h = _find(ref, guide, typ, arg, name)
        if not h:
            P.err(f'not in builder-ref: {e.kind} "{name}"')
            continue
        e.hit = h
        if e.opts.get('src'):   # the record's book is not this option's (e.g. a Chronicle of Legends capstone looked up on its class)
            e.hit = type(h)({**h, 'books': [e.opts['src']]})
        if typ == 'archetype' and 'replaces' not in e.opts:
            rp = [x for x in h['rec'].get('repl', []) if len(x) < 60 and not x.startswith('but ')]
            md = [x for x in h['rec'].get('mod', []) if len(x) < 60]
            txt = ('replaces ' + ', '.join(rp)) if rp else ''
            if md: txt += ('; ' if txt else '') + 'changes ' + ', '.join(md)
            if txt: e.opts['replaces'] = txt
        if 'third-party' in h['tags'] and not e.eitr and not guide.third_party:
            P.warn(f'{e.key} is tagged third-party in the reference data')
    # spell levels and the rest of each list
    if guide.spell_list:
        k = ref.spell_class_index(guide.spell_list)
        on_list = {}
        for lvl, r in ref.class_spells(guide.spell_list):
            on_list.setdefault(lvl, []).append(r)
        rated = set()
        for c in guide.chapters:
            for b in c.blocks:
                if isinstance(b, SpellLevel):
                    for e in b.entries:
                        if e.hit:
                            rated.add(e.hit['name'])
                            lv = e.hit['rec'].get('lv', {}).get(k)
                            if lv is None:
                                P.err(f'spell "{e.name}" is not on the {guide.spell_list} list')
                            elif lv != b.level:
                                P.err(f'spell "{e.name}" is level {lv} on the {guide.spell_list} list, not {b.level}')
        for c in guide.chapters:
            for b in c.blocks:
                if isinstance(b, SpellLevel):
                    b.rest = sorted((r for r in on_list.get(b.level, []) if r['n'] not in rated), key=lambda r: r['n'].lower())
    # links
    names = {}
    for e in guide.entries():
        names.setdefault(e.name.lower(), e)
        names.setdefault(f'{e.kind}:{e.name}'.lower(), e)
        if e.hit: names.setdefault(e.hit['name'].lower(), e)
    for i, p in enumerate(guide.paths(), 1):
        p.num = i
        names.setdefault(p.name.lower(), p)
        names['bp:' + p.name.lower()] = p          # [[bp:Name]] -> "Build Path N"
    for c in guide.chapters:
        names['ch:' + c.key[4:]] = c                # [[ch:key]] -> "chapter N"
    guide._names = names
    guide._lvl_filled = checks.run(guide, ref, P)
    for txt in iter_text(guide):
        for m in LINK_RE.finditer(txt):
            target = m.group(1).strip()
            if target.lower() in names: continue
            kind, _, nm = target.partition(':')
            if kind in ('ch', 'bp'):
                P.err(f'link [[{target}]] names no chapter key or Build Path'); continue
            if nm and kind in look:
                how = look[kind]
                typ, arg = how if isinstance(how, tuple) else (how, None)
                h = _find(ref, guide, typ, arg, nm)
                if h:
                    names[target.lower()] = h; continue
            # unrated: try any reference category so the link can at least go to AoN
            h = None
            for typ in ('spell', 'feat', 'item', 'trait'):
                h = ref.find(typ, target)
                if h: break
            if h:
                names[target.lower()] = h
            else:
                P.err(f'link [[{target}]] matches no rated entry and no reference entry')
    return P


def iter_text(guide):
    for c in guide.chapters:
        for b in c.blocks:
            if isinstance(b, Para): yield b.text
            elif isinstance(b, (Bullets,)): yield from b.items
            elif isinstance(b, Callout):
                for x in b.body:
                    if isinstance(x, str): yield x
                    else: yield from x[1]
            elif isinstance(b, Table):
                for row in b.rows:
                    for cell in row:
                        if isinstance(cell, str): yield cell
            elif isinstance(b, (Rated, SpellLevel)):
                for e in b.entries: yield e.note
            elif isinstance(b, BuildPath):
                yield b.pitch; yield b.round; yield b.eitr; yield b.multiclass
                for _, t in b.build: yield t
                for _, t in b.levels: yield t
                for it, why in b.items: yield it; yield why
                yield from b.weak
    for a in guide.ask: yield a.text
