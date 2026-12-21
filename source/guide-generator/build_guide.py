#!/usr/bin/env python3
"""Build one class guide: check names, render the PDF, write the builder .json.

    python3 -I build_guide.py wizard --ref "<path to builder-ref>" --out "<output folder>"

The class package is classes/<name>/guide.py and must define build(ref) -> Guide.
Stops with a list of problems if any rated name is missing from builder-ref.
"""
import argparse, datetime, importlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from guidegen.ref import Ref
from guidegen.resolve import resolve
from guidegen import pdf, export, community


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cls')
    ap.add_argument('--ref', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--allow-errors', action='store_true')
    a = ap.parse_args()
    ref = Ref(a.ref)
    mod = importlib.import_module(f'classes.{a.cls}.guide')
    g = mod.build(ref)
    if g.package and g.package != a.cls:
        sys.exit(f'guide.py says package={g.package!r} but was built as {a.cls!r}')
    g.package = a.cls
    probs = resolve(g, ref, getattr(mod, 'LOOKUP', None))
    n_comm = community.apply(g)
    for w in probs.warnings: print('warning:', w)
    for e in probs.errors: print('ERROR:', e)
    if probs.errors and not a.allow_errors:
        sys.exit(f'{len(probs.errors)} errors; nothing written')
    os.makedirs(a.out, exist_ok=True)
    pdf_path = os.path.join(a.out, g.pdf_name)
    pages = pdf.render(g, ref, pdf_path)
    today = datetime.date.today().isoformat()
    out = export.export(g, ref, os.path.join(a.out, g.json_name), today)
    n = sum(1 for _ in g.entries())
    report = {'guide': g.pdf_name, 'entries': n, 'build_paths': len(out['build_paths']), 'errors': probs.errors,
              'warnings': probs.warnings, 'community_ratings': n_comm, 'sections': out['sections']}
    with open(os.path.join(a.out, 'build-report.json'), 'w', encoding='utf-8') as fh:
        json.dump(report, fh, indent=1, ensure_ascii=False)
    print(f'{g.pdf_name}: {n} rated entries, {len(out["build_paths"])} build paths, {max(pages.values()) if pages else 0}+ pages')


if __name__ == '__main__':
    main()
