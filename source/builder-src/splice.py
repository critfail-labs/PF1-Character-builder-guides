"""Rebuild a page when only the code changed (src/, template.html, homebrew.json, gambit-characters.json, build-guides.json, companion-guides.json): takes the rules data out of an
existing page (any from v0.19 on) and builds the new page with it, as assemble.py does.
Usage: python3 splice.py <old.html> <source dir> <new.html> [--light] [--plain]    (the old page may be of either edition)
--data <file>: only write that page's rules data (data.json)."""
import json, os, sys
args = [a for a in sys.argv[1:] if not a.startswith('--')]
old, src, out = args if len(args) == 3 else (args[0], os.path.dirname(os.path.abspath(__file__)), args[1])
sys.path.insert(0, os.path.abspath(src))
import assemble, page_data, pack_lib as P
D = page_data.recover(P.open_page(old))
if '--data' in sys.argv: json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
else: assemble.build(D, os.path.abspath(src), out, '--plain' in sys.argv, '--light' in sys.argv)
