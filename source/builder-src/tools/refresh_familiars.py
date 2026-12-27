"""Only the familiars again, in a data.json that exists: for a new version of familiars.py without a full build_data.py run.
Usage: python3 -I tools/refresh_familiars.py <data.json> <builder-ref folder>   (then: splice.py or assemble.build with that data.json)
A full build does the same by itself."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from familiars import clean, familiars
data, ref = sys.argv[1:3]; L = lambda p: json.load(open(os.path.join(ref, p), encoding="utf-8"))
D = json.load(open(data, encoding="utf-8")); rows = [(g, r) for g, f, rs in L("data/class-options.json") for r in rs]
fam = [(dict(r, n=clean(r["n"])), t["t"]) for (g, r), t in zip(rows, L("text/class-options.json")) if g == "familiar-wizard-familiars" and r["n"] != "Small and Vermin Familiars"]
was = {r["n"] for r in D["familiars"]}
D["familiars"], none = familiars([r for r, _ in fam], [t for _, t in fam], L("data/creatures.json"), [c["t"] for c in L("text/creatures.json")])
gone = was - {r["n"] for r in D["familiars"]}; assert not gone, f"familiars that would be missing: {gone}"
json.dump(D, open(data, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":")); print(len(D["familiars"]), "familiars; without a creature entry:", none)
