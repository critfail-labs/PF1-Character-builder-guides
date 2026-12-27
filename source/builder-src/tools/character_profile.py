"""Changes what belongs to one character of the Gambit table (gambit-characters.json; how it works: src/58-character-profiles.js).

python3 -I tools/character_profile.py                              lists the profiles and what is in them
python3 -I tools/character_profile.py add Adrian powers.json       puts in what the file has; what is there already is updated
python3 -I tools/character_profile.py drop Adrian "Ember Veil"     takes something back: it goes off saved characters too
python3 -I tools/character_profile.py rename Xorak Xoric           another spelling; saved characters stay linked
python3 -I tools/character_profile.py new Vessa                    one more character
Then build the page (splice.py). The file to add is one of:
  - a powers file: in the builder, "Add a power", then "Make a file for players" (with several characters in it, the one of that name)
  - a homebrew pack from the pack maker on the Homebrew tab (boons, items, feats, traits)
  - one power by hand: { "n": "Ember Veil", "text": "...", "uses": 1, "plus": "Cha", "cost": 0, "on": "always",
      "bonuses": [{ "t": "ac", "v": 2, "type": "luck", "when": "" }] }; only n is needed. Or a list of them."""
import json, os, re, sys
PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "gambit-characters.json")
F = json.load(open(PATH, encoding="utf-8")); CHARS = F["characters"]
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def find(name):
    c = next((c for c in CHARS if name.lower() in (c["name"].lower(), c["id"])), None)
    return c or sys.exit(f"There is no {name}. Profiles: {', '.join(c['name'] for c in CHARS)}")

def put(c, kind, x):
    """Adds a power or an entry, or replaces the one with its id or name. A power that changed gets a higher at."""
    if not str(x.get("n", "")).strip(): sys.exit("Something in the file has no name (n).")
    held = c[kind]; old = next((o for o in held if x.get("id") == o["id"] or o["n"].lower() == x["n"].lower()), None)
    x = {"id": old["id"] if old else x.get("id") or f"{c['id']}-{slug(x['n'])}"[:60], **{k: v for k, v in x.items() if k not in ("id", "at")}}
    if not re.fullmatch(r"[A-Za-z0-9][\w-]{0,59}", x["id"]): sys.exit(f"{x['n']}: its id can only have letters, digits and dashes.")
    if kind == "powers": x["at"] = old["at"] if old and dict(old, at=0) == dict(x, at=0) else old["at"] + 1 if old else 1
    if x["id"] in c["removed"]: sys.exit(f"{x['n']} was taken back before. Give it another id, so that characters who lost it get it again.")
    if old == x: return print("  as before:", x["n"])
    if old: held[held.index(old)] = x
    else: held.append(x)
    print("  changed:" if old else "  new:", x["n"])

def add(c, j):
    if isinstance(j, dict) and j.get("schema") == "pf1-powers/1":
        recs = j["characters"]; rec = recs[0] if len(recs) == 1 else next((r for r in recs if r["name"].lower() == c["name"].lower()), None)
        if not rec: sys.exit(f"The file has {', '.join(r['name'] for r in recs)}, but no {c['name']}.")
        for p in rec.get("powers", []): put(c, "powers", p)
        for e in rec.get("entries", []): put(c, "entries", {k: v for k, v in e.items() if k != "typeDef"})
        own = {e["id"] for e in c["entries"]}
        for k, v in rec.get("picks", {}).items():
            if k not in own: c["picks"][k] = v; print("  picks:", k)
    elif isinstance(j, dict) and j.get("schema") == "pf1-homebrew/1":
        for e in j["entries"]: put(c, "entries", e)
    else:
        for p in j if isinstance(j, list) else [j]: put(c, "powers", p)

def drop(c, what):
    hit = [(k, x) for k in ("powers", "entries") for x in c[k] if what.lower() in (x["id"].lower(), x["n"].lower())]
    if what in c["picks"]: del c["picks"][what]; c["removed"].append(what); print("  taken back:", what)
    elif not hit: sys.exit(f"{c['name']} has no {what}.")
    for k, x in hit:
        c[k].remove(x); print("  taken back:", x["n"])
        if x["id"] not in c["removed"]: c["removed"].append(x["id"])

a = sys.argv[1:]
if a and (a[0] not in ("add", "drop", "rename", "new") or len(a) != (2 if a[0] == "new" else 3)): sys.exit(__doc__)
if a:
    if a[0] == "new":
        if any(slug(a[1]) == x["id"] or a[1].lower() == x["name"].lower() for x in CHARS): sys.exit(f"There already is a {a[1]}.")
        CHARS.append({"id": slug(a[1]), "name": a[1], "powers": [], "entries": [], "picks": {}, "removed": []})
    else:
        c = find(a[1])
        if a[0] == "add": add(c, json.load(open(a[2], encoding="utf-8")))
        elif a[0] == "drop": drop(c, a[2])
        else: c["name"] = a[2]
    with open(PATH, "w", encoding="utf-8", newline="\n") as f: json.dump(F, f, ensure_ascii=False, indent=2); f.write("\n")
for c in CHARS: print(f"{c['name']}: " + (", ".join([x["n"] for x in c["powers"] + c["entries"]] + list(c["picks"])) or "nothing yet"))
