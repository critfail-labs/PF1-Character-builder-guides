"""Rated rows with the item's price shown under its name (read from builder-ref, so it never drifts from the data)."""
from guidegen.dsl import parse_rows
from .data import price_label


def rated(c, ref, kind, text, title='', sort=True):
    es = parse_rows(kind, text)
    for e in es:
        if 'price' not in e.opts:
            p = price_label(ref, kind, e.name, e.opts.get('db'))
            if p:
                e.opts['price'] = p
        if e.opts.get('price'):
            e.opts['shown_price'] = 'Price ' + e.opts['price']
    return c.rated(kind, es, title=title, extra='shown_price', sort=sort)
