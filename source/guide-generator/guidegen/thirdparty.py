"""Add one third-party product (Open Game License) to the reference data for the guide being built.

builder-ref holds only the official rules. A guide for a class from another publisher calls this at the top of build():

    product = thirdparty.add(ref, 'legendary-samurai')

which reads data/third-party/<name>.json and adds its class, archetypes, class options and feats to the in-memory Ref, so names,
links, books and prerequisites are checked the same way as for an official class. Nothing is written back to builder-ref.

The JSON is a copy of the builder's own file (source/third-party/<name>.json; its format is described at the top of the builder's
third_party.py). The builder's file is the master: copy it here again when it changes.
"""
import json, os

FOLDER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'third-party')
TAGS = ['third-party']


def add(ref, name):
    """Merge data/third-party/<name>.json into ref. Returns the product's credits: book, publisher, url, section15."""
    with open(os.path.join(FOLDER, f'{name}.json'), encoding='utf-8') as fh:
        j = json.load(fh)
    ref.L['books'].append(j['book'])
    common = {'src': len(ref.L['books']) - 1, 'u': j['url'], 'tags': TAGS}
    cls = j['class']
    ref.extend('classes', [({**_rules(cls), 'kind': 'base', **common}, cls['text'])])
    ref.extend('archetypes', [({**common, **_rules(a), 'cls': cls['n'].lower()}, a['text']) for a in j.get('archetypes', [])])
    ref.extend('class-options', [({**common, **_rules(o)}, o['text']) for o in j.get('options', [])])
    ref.extend('feats', [({**common, **_rules(f)}, f['text']) for f in j.get('feats', [])])
    return {k: j[k] for k in ('book', 'publisher', 'url', 'section15')}


def _rules(record):
    return {k: v for k, v in record.items() if k != 'text'}
