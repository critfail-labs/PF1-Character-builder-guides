"""Mythic lookups.

- Mythic feats are not in builder-ref. data/mythic-feats.json is built from the reference feat Markdown
  by tools/tools_mythic_feats.py; this module resolves guide entries against it.
- Mythic path abilities are in builder-ref's class-options as "Name (Ex) [Path]".
"""
import json, os

from ..ref import Hit, norm

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'data', 'mythic-feats.json')
_FEATS = None


def feats():
    global _FEATS
    if _FEATS is None:
        with open(DATA, encoding='utf-8') as fh:
            _FEATS = json.load(fh)
    return _FEATS


def find_feat(ref, name):
    """'Mythic Power Attack' or 'Power Attack (Mythic)' or a mythic-only feat name."""
    q = norm(name.replace('(Mythic)', '').strip())
    for r in feats():
        if norm(r['n']) in (q, 'mythic ' + q) or norm(r['n'].replace('Mythic ', '', 1)) == q and r['kind'] == 'version':
            return Hit(name=r['n'], url=r['url'], books=[r['src'].split(' pg')[0]] if r['src'] else [], cite=r['cite'],
                       tags=['mythic'], cat='mythic-feats', idx=None, rec=dict(r, faq=None))
    return None


def path_ability(path):
    """LOOKUP rule for one path's abilities, e.g. path_ability('Champion')."""
    groups = ('mythic-path-abilities-archmage-guardian', 'mythic-path-abilities-hierophant-trickster',
              'mythic-path-abilities-universal-godling')

    def find(ref, name):
        for g in groups:
            h = ref.find('option', f'{name} [{path}]', group=g)
            if h: return h
        return None
    return find
