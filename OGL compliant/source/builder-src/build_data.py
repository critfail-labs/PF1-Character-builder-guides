"""Build data.json for the character builder.

    python3 -I build_data.py <builder-ref folder> data.json <guide output folder> [<guide output folder> ...]

    e.g. python3 -I build_data.py builder-ref/folder data.json class-guides/output class-guides/prestige/output

Classes are not listed by hand. Every guide found in the guide folders (newest version in each sub-folder)
is sorted by the kind of class it covers:
  base class guide     -> its classes go in the class picker; PDF in "Class Guides"
  prestige class guide -> its class is a level option; PDF in "Prestige Guides"
  mythic path guide    -> listed for links only (the builder has no mythic tiers yet); PDF in "Mythic Guides"
Classes used by any guide's builds (multiclass dips) are added as level options too. Spellcasting (ability, list, spontaneous, first casting
level), prestige spellcasting and extra class-table columns are read from builder-ref, so a new guide
only needs a rebuild. Class-specific rules (domains, bloodlines, weapon training...) live in src/6x-*.js.
"""
import json, re, sys, collections, os, glob

REF, OUT, GDIRS = sys.argv[1], sys.argv[2], sys.argv[3:]
assert GDIRS and OUT.endswith(".json"), __doc__
L = lambda p: json.load(open(f"{REF}/{p}", encoding="utf-8"))
core = L("core.json"); leg = core["legend"]
def grouped(groups): return [(g, r) for g, f, rs in groups for r in rs]

# ---------- class guides: newest version in each sub-folder ----------
def version_key(path):
    m = re.search(r" v(\d+(?:\.\d+)*)\.json$", path)
    return tuple(int(x) for x in m.group(1).split(".")) if m else (0,)
KIND = {c["n"]: c.get("kind") for c in core["classes"]}
FOLDER = {"base": "Class Guides", "prestige": "Prestige Guides", "mythic-path": "Mythic Guides"}
_gl, _mythic = [], []
for GDIR in GDIRS:
    for sub in sorted(os.listdir(GDIR)):
        files = [f for f in glob.glob(os.path.join(GDIR, sub, "*.json")) if version_key(f) != (0,)]
        if not files: continue
        g = json.load(open(max(files, key=version_key), encoding="utf-8"))
        kinds = [KIND.get(c) for c in g.get("classes", [])]
        kind = next((k for k in ("base", "prestige", "mythic-path") if k in kinds), None)
        if kind is None: print("skipped (classes not in builder-ref):", g.get("title"), g.get("classes")); continue
        g["kind"], g["folder"] = kind, FOLDER[kind]
        (_mythic if kind == "mythic-path" else _gl).append(g)
print(len(_gl), "class and prestige guides;", len(_mythic), "mythic guides (links only)")

def rated(prefixes, minr=1):
    s = set()
    for g in _gl:
        for k, v in g["ratings"].items():
            if k.split(":")[0] in prefixes and (v.get("rating") or 0) >= minr:
                s.add(k.split(":", 1)[1])
                if v.get("db"): s.add(v["db"])
    return s

D = {"books": leg["books"], "url_prefix": leg["url_prefix"]}
ctext = L("text/classes.json"); ccite = L("cite/classes.json")
m = collections.defaultdict(collections.Counter)
for x in ctext:
    for a, b in re.findall(r'([A-Z][A-Za-z ]+?(?: \([a-z ]+\))?) \((Str|Dex|Con|Int|Wis|Cha)\)', x["t"]):
        m[a.strip()][b] += 1
skills = [{"n": s, "a": m[s].most_common(1)[0][0]} for s in core["skills"]]
rules = L("data/rules.json"); rtext = L("text/rules.json"); rcite = L("cite/rules.json")
bg = re.findall(r"^\| ([^|]+?) \|$", rtext[664]["t"].split("| Background Skills |")[1], re.M)
D["background_skills"] = bg
skills += [{"n": "Artistry", "a": "Int", "bgonly": 1}, {"n": "Lore", "a": "Int", "bgonly": 1}]
D["skills"] = skills

# ---------- classes ----------
pick, extra = [], []
for g in _gl:
    for c in g["classes"]:
        if KIND.get(c) == "base" and c not in pick: pick.append(c)
for g in _gl:
    for c in g["classes"]:
        if KIND.get(c) == "prestige" and c not in extra: extra.append(c)
def _note(n):
    if KIND.get(n) in ("base", "prestige") and n not in pick and n not in extra: extra.append(n)
for g in _gl:
    for b in g.get("builds", []) + g.get("build_paths", []):
        for x in b.get("classes") or []:
            if isinstance(x, list) and x: _note(x[0])
        for lv in b.get("levels") or []:
            if isinstance(lv, dict) and lv.get("class"): _note(lv["class"])
_note("Arcane Trickster")
print(len(pick), "classes:", pick); print(len(extra), "level options")

ABL = {"Intelligence": "Int", "Wisdom": "Wis", "Charisma": "Cha"}
ORD = r"\d+(?:st|nd|rd|th)"
def table_rows(t): return [[c.strip() for c in r.strip("|").split("|")] for r in re.findall(r"^\|.*\|$", t, re.M)]
def main_table(t):
    """Header and level rows of the class table, plus small 'Level | Small | Large' damage tables."""
    head, body, side = None, [], []
    for r in table_rows(t):
        if head is None and r and r[0] == "Level": head = r; continue
        if head and re.fullmatch(ORD, r[0] or "") and len(r) == len(head): body.append(r); continue
        if head and len(r) == 3 and re.fullmatch(ORD + r"(\s*[-–]\s*" + ORD + ")?", r[0] or ""): side.append(r)
    return head, body, side
lvnum = lambda s: int(re.match(r"\d+", s).group(0))
SPELL_LISTS = set(leg["spell_class"])
def spell_list(cn):
    """The spell list a class casts from: its own name, or the base name of an Unchained version."""
    for n in (cn.lower(), re.sub(r" \(unchained\)$", "", cn.lower())):
        if n in SPELL_LISTS: return n
    return None
def prof_text(t):
    """The class's own proficiency wording: the "Weapon and Armor Proficiency" paragraph, else any "proficient with" sentence
       that is not an entry requirement ("Must be proficient ...")."""
    t = t.replace("\u2019", "'")
    m = re.search(r"^(?:Weapon and )?Armor Proficienc(?:y|ies): (?!Must be)(.+?)(?=\n[A-Z][\w' ()/-]{2,40}:|\n\|)", t + "\nEnd:", re.M | re.S)
    src = m.group(1) if m else t
    return " ".join(s for s in re.split(r"(?<=\.)\s+|\n", src) if re.search(r"proficient (?:with|in)|proficiency with", s) and not re.search(r"[Mm]ust be proficient|[Ss]tarting at|[Aa]t \d+(?:st|nd|rd|th) level", s) and "|" not in s)
def class_profs(t):
    """Weapon and armor proficiency from the class text (read by the page's profList):
       { simple, martial, list: [named weapons], armor: subset of light armor / medium armor / heavy armor / buckler / shield / tower shield }"""
    p = prof_text(t); t = t.replace("\u2019", "'")
    m = (re.search(r"proficient with all simple weapons,? plus the ([^.]+)\.", t) or re.search(r"proficient with the following weapons: ([^.]+)\.", t)
         or re.search(r"proficient with the ([^.]+?), but not", t))
    lst = [x.strip().lower() for x in re.sub(r", and |\band\b", ",", m.group(1)).split(",") if x.strip()] if m else []
    armor = []
    if not re.search(r"not proficient with any (?:type of )?armor|not with any (?:type of )?armor|no (?:additional )?proficiency with armor", p):
        allarm = re.search(r"all (?:types of |forms of )?armor|\(heavy", p)
        if allarm or "heavy armor" in p: armor += ["light armor", "medium armor", "heavy armor"]
        elif re.search(r"medium armor|light and medium", p): armor += ["light armor", "medium armor"]
        elif re.search(r"light armors?\b", p): armor += ["light armor"]
        if re.search(r"shields", p) and not re.search(r"not (?:with )?(?:any )?shields|but not shields|not proficient with shields", p): armor += ["buckler", "shield"] + (["tower shield"] if re.search(r"including tower shields", p) else [])
        elif "buckler" in p: armor += ["buckler"]
    return {"simple": bool(re.search(r"(?:proficient with|proficiency with) (?:all )?simple|simple and martial weapons", p or t)), "martial": bool(re.search(r"all simple and martial weapons|martial weapons", p)) and "light martial" not in p,
            "list": lst, "armor": armor}
def feature_paras(t):
    """Class or archetype text split at feature headings ("Name (Ex):", "Bonus Feats:") -> [(feature name, first level named, paragraph)]."""
    out = []
    for p in re.split(r"\n(?=[A-Z][\w'’ -]{2,40}(?: ?\((?:Ex|Su|Sp)\))?: )", t):
        fm = re.match(r"([A-Z][\w'’ -]{2,40})(?: ?\((?:Ex|Su|Sp)\))?: ", p); fr = re.search(r"(?:Starting at|At) (\d+)(?:st|nd|rd|th) level", p[:300])
        out.append((fm.group(1).strip() if fm else "", int(fr.group(1)) if fr else 1, p))
    return out
def counts_as(t):
    """Levels that count as another class's levels for feat prerequisites, read from the class text:
       { target class (lower case): {"frac": 1 or 0.5, "from": class level, "feature": feature name} }"""
    out = {}
    for feat, lvl, p in feature_paras(t):
        for s in re.split(r"(?<=\.)\s+", p):
            if not re.search(r"prerequisite|qualifying for", s) or not re.search(r"\blevels?\b", s) or re.search(r"these (bonus )?feats", s): continue
            tg = re.findall(r"as (?:both |his |her )?(fighter|monk|druid|ranger|rogue|wizard|sorcerer|cleric|paladin|barbarian) levels?(?: and (fighter|monk|druid|ranger|rogue) levels?)?", s)
            tg = [x for pair in tg for x in pair if x] + re.findall(r"adds (?:her|his) level to any levels of (fighter|monk|rogue)", s) + re.findall(r"as (?:his|her) (fighter) level\b", s)
            tg += re.findall(r"levels are considered (fighter|monk|rogue) levels", s) + re.findall(r"levels stack with (fighter|monk|rogue) levels", s)
            if not tg: continue
            for x in tg: out[x] = {"frac": 0.5 if "1/2" in s else 1, "from": lvl, "feature": feat}
    return out
def feats_counted(t):
    """Features that count as having a feat for prerequisites ("counts as having the Weapon Finesse feat for the purpose of
       meeting feat prerequisites"): [{"feat", "from", "feature"}]."""
    out = []
    for feat, lvl, p in feature_paras(t):
        for m in re.finditer(r"(?:counts? as having|treated as having|considered to have)(?: the)? ([A-Z][\w' -]+?) feats? for (?:the )?(?:purposes? of )?(?:meeting|qualifying|feat prereq|prereq)", p):
            for f in re.split(r",? and |, ", m.group(1)): out.append({"feat": f.strip(), "from": lvl, "feature": feat})
    return out
D["classes"] = {}
for cn in pick + extra:
    ci = [i for i, x in enumerate(core["classes"]) if x["n"] == cn][0]
    c = dict(core["classes"][ci]); t = ctext[ci]["t"]; c["text"] = t; c["cite"] = ccite[ci]; c["pick"] = cn in pick
    if c.get("spd"):
        mm = re.search(r"(Intelligence|Wisdom|Charisma) score equal to (?:at least )?10 \+ the (?:spell|extract|formula)", t)
        lst = spell_list(cn)
        if mm and lst:
            c["cast"] = ABL[mm.group(1)]; c["list"] = lst; c["spont"] = bool(c.get("known"))
            first = min(int(k) for k, v in c["spd"].items() if any(x is not None for x in v))
            c["cl_off"] = first - 1  # ranger, paladin: caster level = class level - 3
        else: print("  no spellcasting read for", cn, "(ability found:", bool(mm), "| list:", lst, ")")
    head, body, side = main_table(t)
    if head and body:
        cols = {}
        for j, h in enumerate(head):
            if j > 5 and h and not re.fullmatch(r"\d+|" + ORD, h): cols[h] = [r[j] for r in body]
        spl = cols.pop("Spells Per Day", None)
        if spl and c.get("kind") == "prestige":
            adv = []
            for v in spl:
                a = re.findall(r"\+1 level of (?:existing )?(arcane|divine)? ?(?:spellcasting )?class", v)
                adv.append(("both" if len(a) > 1 else (a[0] or "any")) if a else None)
            c["adv"] = adv
        if cols: c["cols"] = cols
        if side: c["size_dmg"] = [[lvnum(r[0]), lvnum(re.split(r"[-–]", r[0])[-1]), r[1], r[2]] for r in side]
    c["prof"] = class_profs(t)
    fc = feats_counted(t)
    if fc: c["counts_feats"] = fc
    ca = counts_as(t)
    if ca: c["counts_as"] = ca
    D["classes"][cn] = c
# versatile performance: the skills each Perform type stands in for (from the bard text)
_vp = re.search(r"The types of Perform and their associated skills are: ([^.]+)\.", D["classes"].get("Bard", {}).get("text", ""))
D["perform_skills"] = {x[0].strip().lower(): re.split(r",\s*", x[1]) for x in re.findall(r"(?:and )?([A-Z][a-z ]+?) \(([^)]+)\)", _vp.group(1))} if _vp else {}
# ranger favored enemy and favored terrain tables (one-column tables in the class text)
if "Ranger" in D["classes"]:
    rows = [r[0] for r in table_rows(D["classes"]["Ranger"]["text"]) if len(r) == 1]
    i = rows.index("Type (Subtype)"); j = next(k for k in range(i, len(rows)) if rows[k].startswith("Cold"))
    D["classes"]["Ranger"]["enemies"] = rows[i + 1:j]
    terr = []
    for r in rows[j:]:
        if r.startswith("Type"): break
        terr.append(r)
    D["classes"]["Ranger"]["terrains"] = terr

# companion table
ci = [i for i, x in enumerate(core["classes"]) if x["n"] == "Companion"][0]
rows = re.findall(r"^\| (\d+)\w\w \| (\d+) \| \+(\d+) \| \+(\d+) \| \+(\d+) \| \+(\d+) \| (\d+) \| (\d+) \| \+(\d+) \| \+(\d+) \| (\d+) \| ([^|]*) \|$", ctext[ci]["t"], re.M)
D["companion_table"] = [[int(r[i]) for i in range(11)] + [r[11].strip()] for r in rows]
assert len(D["companion_table"]) == 20, len(D["companion_table"])
D["companion_text"] = ctext[ci]["t"]
want = {}
for i, r in enumerate(rules):
    if r["n"] in ("Favored Class", "Archetype Stacking and Altering", "Bonus Spells from a High Ability Score",
                  "Generating Ability Scores", "Background Skills", "Skill Changes", "Gaining Background Skills",
                  "Class Skills", "Hero Points", "Using Hero Points", "Do ability modifiers from the same ability stack?",
                  "Artistry (Int)", "Lore (Int; Trained Only)"):
        if r["n"] == "Class Skills" and "Unchained" not in rtext[i]["t"][:200]: continue
        want[r["n"]] = {"n": r["n"], "u": r.get("u"), "t": rtext[i]["t"], "cite": rcite[i]}
for i, r in enumerate(rules):
    if re.search(r"polymorph|wild shape|animal companion|share spells", r["n"], re.I) and r["n"] not in want:
        want[r["n"]] = {"n": r["n"], "u": r.get("u"), "t": rtext[i]["t"], "cite": rcite[i]}
D["rules"] = want
t63 = want["Generating Ability Scores"]["t"]
D["pb_costs"] = {int(a): int(b) for a, b in re.findall(r"^\| (\d+) \| (-?\d+) \|$", t63.split("Table 1-1")[1].split("Table 1-2")[0], re.M)}

# ---------- spells: every list a builder class casts from ----------
lists = sorted({c["list"] for c in D["classes"].values() if c.get("list")})
li = {n: leg["spell_class"].index(n) for n in lists}
sp = L("data/spells.json"); stext = L("text/spells.json"); scite = L("cite/spells.json")
rs = rated({"spell"}, 4)
for g in _gl:
    for b in g.get("builds", []):
        for lst in list((b.get("spells_prepared") or {}).values()) + list((b.get("spells_known") or {}).values()):
            rs |= {x.split(" (")[0] for x in lst}
rs_l = {x.lower() for x in rs}
spells = []
for i, s in enumerate(sp):
    lv = {n: s["lv"][str(k)] for n, k in li.items() if str(k) in s.get("lv", {})}
    if not lv: continue
    e = {k: s[k] for k in ("n", "sch", "sub", "desc", "ct", "rng", "tgt", "area", "eff", "dur", "save", "sr", "u", "tags", "faq", "src", "comp") if k in s}
    e["lv"] = lv
    if s["n"].lower() in rs_l: e["text"] = stext[i]["t"]; e["cite"] = scite[i]
    spells.append(e)
D["spells"] = spells

# ---------- feats: text for rated feats and feats named in build paths ----------
ft = L("data/feats.json"); ftext = L("text/feats.json"); fcite = L("cite/feats.json")
rf = rated({"feat", "companion-feat", "companion_feat", "cfeat"}, 3) | {"Lingering Performance", "Spell Focus", "Greater Spell Focus", "Improved Initiative", "Toughness", "Craft Wondrous Item", "Discordant Voice", "Natural Spell", "Augment Summoning", "Superior Summoning"}
path_text = " ".join(lv.get("text", "") for g in _gl for bp in g.get("build_paths", []) for lv in bp.get("levels", []) if isinstance(lv, dict))
feats = []
for i, f in enumerate(ft):
    e = {k: f[k] for k in ("n", "src", "ft", "pre", "req", "req_text", "u", "tags", "faq") if k in f}
    j = json.dumps(f.get("req", {})).lower()
    if f["n"] in rf or "bardic performance" in j or "wild shape" in j or (len(f["n"]) > 6 and f["n"] in path_text): e["text"] = ftext[i]["t"]
    e["cite"] = fcite[i][0] if fcite[i] else None
    feats.append(e)
D["feats"] = feats
tr = L("data/traits.json"); ttext = L("text/traits.json"); tcite = L("cite/traits.json")
rt = rated({"trait"}) | {"Reactionary", "Focused Mind", "Indomitable Faith", "Arcane Temper"}
traits = []
for i, t in enumerate(tr):
    e = {k: t[k] for k in ("n", "src", "cat", "u", "tags", "faq", "req") if k in t}
    if t["n"] in rt: e["text"] = ttext[i]["t"]; e["cite"] = tcite[i][0] if tcite[i] else None
    traits.append(e)
D["traits"] = traits
ar = L("data/archetypes.json"); atext = L("text/archetypes.json"); acite = L("cite/archetypes.json")
ARCH_CLS = {c.lower() for c in D["classes"]}
D["archetypes"] = [dict(a, text=atext[i]["t"], cite=acite[i][0] if acite[i] else None) for i, a in enumerate(ar) if a["cls"] in ARCH_CLS]
for a in D["archetypes"]:
    fc = feats_counted(a["text"] or "")
    if fc: a["counts_feats"] = fc

# ---------- class options: option key -> [{n, src, u, text}] ----------
co = L("data/class-options.json"); cot = L("text/class-options.json")
OPT_GROUPS = {"rogue-talents": "talent:Rogue", "rogue-unchained-talents": "talent:Rogue (Unchained)", "rogue-unchained-skill-unlocks": "edge",
              "wizard-schools": "school", "wizard-arcane-discoveries": "discovery",
              "sorcerer-bloodlines": "bloodline", "sorcerer-wildblooded": "wildblooded", "warpriest-blessings": "blessing",
              "ranger-combat-styles": "style", "fighter-adv-weapon-training": "awt", "fighter-adv-armor-training": "aat",
              "fighter-weapons": "wgroup"}
opts, doms, comps = {}, [], []
for i, (g, r) in enumerate(grouped(co)):
    if g in ("druid-domains", "cleric-domains"):
        parent = r["u"][1] if isinstance(r.get("u"), list) and "Subdomain" in r["n"] else None
        doms.append(dict(r, text=cot[i]["t"], grp=g, parent=parent))
    if g == "companion-druid-companions":
        comps.append(dict(r, text=cot[i]["t"].split("Source URLs")[0]))
    if g in OPT_GROUPS:
        opts.setdefault(OPT_GROUPS[g], []).append(dict(r, text=cot[i]["t"].split("\nSource URLs")[0]))
D["domains"] = doms; D["companions"] = comps; D["options"] = opts
# Choice lists for classes without a class module (ninja tricks, rage powers, hexes, psychic disciplines...): one flat
# list, each record tagged with its group (grp). assemble.py packs their text per group, unpacked on first read.
# The page's CLASS_CHOICES (src/66-class-choices.js) says which class feature picks from which group.
SKIP_GROUPS = set(OPT_GROUPS) | {"druid-domains", "cleric-domains", "companion-druid-companions"}
GROUP_ALIAS = {"kineticist-talents-a-s": "kineticist-talents", "kineticist-talents-t-w": "kineticist-talents"}
D["class_opts"] = [dict({k: r[k] for k in ("n", "src", "u", "min", "pre", "faq") if k in r}, grp=GROUP_ALIAS.get(g, g), text=cot[i]["t"].split("\nSource URLs")[0])
                   for i, (g, r) in enumerate(grouped(co)) if g not in SKIP_GROUPS and not g.startswith("mythic-")]
rb = L("data/race-builder.json"); rbt = L("text/race-builder.json")
D["race_builder"] = [dict(r, grp=g, text=rbt[i]["t"]) for i, (g, r) in enumerate(grouped(rb))]
races = []
for r in core["races"]:
    if not r.get("n"): continue
    races.append({"n": r["n"], "abil": r.get("abil"), "size": r.get("size"), "speed": r.get("speed"),
                  "traits": r.get("traits"), "alts": r.get("alts"), "fcb": [x for x in r.get("fcb", []) if x[0] in D["classes"]]})
D["races"] = races
# Racial traits of the standard races (standard and alternate), text packed per race (assemble.py)
rtd = L("data/racial-traits.json"); rtt = L("text/racial-traits.json"); race_names = {r["n"] for r in races}
D["racial_traits"] = [dict({k: t[k] for k in ("n", "race", "kind", "repl", "src") if k in t}, text=rtt[i]["t"]) for i, t in enumerate(rtd) if t["race"] in race_names]
equip = []
for g, r in grouped(L("data/equipment.json")):
    if g.startswith(("vehicles", "weapons-siege", "gear-transport", "gear-mounts", "gear-lodging", "gear-food", "gear-dungeon")): continue
    e = {k: r[k] for k in ("n", "gp", "cost", "u", "tags", "dmg", "crit", "rng", "type", "spec", "cat", "prof", "ac", "maxdex", "acp", "asf", "wt") if k in r}
    e["g"] = g; equip.append(e)
D["equipment"] = equip
items = []
itext = L("text/magic-items.json")
# An item sold in grades ("4,000 gp ( +2), 16,000 gp ( +4)...") becomes one entry per grade ("Belt of Mighty
# Constitution +4", 16,000 gp), so picking one fills its price and its effect. Text is packed per group (assemble.py).
GRADE = re.compile(r"([\d,]+(?:\.\d+)?) gp \(\s*\+(\d+)\s*\)")
for i, (g, r) in enumerate(grouped(L("data/magic-items.json"))):
    if g.startswith(("artifacts", "cursed", "other-")): continue
    craft = r.get("craft", "")
    cf = [c.strip() for c in craft.split(",") if c.strip().startswith(("Craft ", "Forge ", "Brew ", "Scribe "))]
    e = {"n": r["n"], "g": g, "u": r.get("u")}
    for k in ("slot", "gp", "price", "cl", "tags"):
        if k in r: e[k] = r[k]
    if cf: e["cf"] = cf
    e["text"] = itext[i]["t"] if i < len(itext) else ""
    grades = GRADE.findall(r.get("price", "")) if "gp" not in r else []
    if len(grades) > 1:
        for price, k in grades: items.append(dict(e, n=f'{r["n"]} +{k}', gp=float(price.replace(",", "")), grade=r["n"]))
    items.append(e)
D["items"] = items
# Guides. The page needs a small index of every guide at start-up (Start tab lists, class picker); the full guide
# (ratings, builds, build paths...) is only needed for the classes in use. So each guide is stored as its index
# fields plus "src": the rest as a JSON string, parsed by the page the first time the guide is used (fullGuide()).
# Parsing one big string is much faster than building thousands of objects nobody looks at.
KEEP_RATING = ("rating", "note", "page", "min_level", "db", "eitr", "tags")
BUILD_INDEX = ("name", "classes", "summary_only", "level", "page")
PATH_INDEX = ("n", "name", "rating", "pitch", "tags", "classes", "page")
def slim(g):
    g = {k: v for k, v in g.items() if k not in ("covers", "meta", "elephant_in_the_room")}
    g["ratings"] = {k: {f: v[f] for f in KEEP_RATING if f in v} for k, v in g["ratings"].items()}
    idx = {k: g.pop(k) for k in ("guide", "version", "title", "classes", "kind", "folder") if k in g}
    idx["builds"] = [{k: b[k] for k in BUILD_INDEX if k in b} for b in g.get("builds", [])]
    idx["build_paths"] = [{k: b[k] for k in PATH_INDEX if k in b} for b in g.get("build_paths", [])]
    idx["src"] = json.dumps(g, ensure_ascii=False, separators=(",", ":"))
    return idx
D["guide_list"] = [slim(g) for g in _gl]
D["mythic_guides"] = [{k: g[k] for k in ("guide", "version", "title", "classes", "folder")} for g in _mythic]
D["built"] = __import__("datetime").date.today().isoformat()
s = json.dumps(D, ensure_ascii=False, separators=(",", ":"))
open(OUT, "w", encoding="utf-8").write(s)
print(len(s), {k: len(json.dumps(v, ensure_ascii=False)) for k, v in D.items()})
