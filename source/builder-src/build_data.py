"""Build data.json for the character builder.

    python3 -I build_data.py <builder-ref folder> data.json <guide output folder> [<guide output folder> ...]

    e.g. python3 -I build_data.py builder-ref/folder data.json class-guides/output class-guides/prestige/output

Classes are not listed by hand. Every guide found in the guide folders (newest version in each sub-folder)
is sorted by the kind of class it covers:
  base class guide     -> its classes go in the class picker; PDF in "Class Guides"
  prestige class guide -> its class is a level option; PDF in "Prestige Guides"
  mythic path guide    -> listed for links (mythic tiers themselves come from builder-ref: D.mythic_*); PDF in "Mythic Guides"
Classes used by any guide's builds (multiclass dips) are added as level options too. Spellcasting (ability, list, spontaneous, first casting
level), prestige spellcasting and extra class-table columns are read from builder-ref, so a new guide
only needs a rebuild. Class-specific rules (domains, bloodlines, weapon training...) live in src/6x-*.js.
"""
import json, re, sys, collections, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python3 -I leaves the script's folder out
from flat_bonuses import Flat, named_armor, armor_names
from class_skills import SkillReader
from archetype_features import gained, lost, picks_lost
from familiars import clean as familiar_name, familiars
from forms import forms as wild_forms
from race_moves import class_skills as race_class_skills, speeds
from bonus_spells import BonusSpells, GROUPS as SPELL_GROUPS, SPELL_LEVEL
from paladin_oaths import oaths
from variant_multiclass import vmc
from deities import deities
import unnamed
from drakes import drake_powers
from third_party import ThirdParty

REF, OUT, GDIRS = sys.argv[1], sys.argv[2], sys.argv[3:]
assert GDIRS and OUT.endswith(".json"), __doc__
L = lambda p: json.load(open(f"{REF}/{p}", encoding="utf-8"))
core = L("core.json"); leg = core["legend"]
THIRD = ThirdParty(os.path.join(os.path.dirname(os.path.abspath(__file__)), "third-party"), leg["books"])  # classes from other publishers
core["classes"] += THIRD.classes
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

D = {"books": leg["books"], "url_prefix": leg["url_prefix"], "third_party": THIRD.products}
ctext = L("text/classes.json") + THIRD.class_texts; ccite = L("cite/classes.json") + THIRD.class_cites
m = collections.defaultdict(collections.Counter)
for x in ctext:
    for a, b in re.findall(r'([A-Z][A-Za-z ]+?(?: \([a-z ]+\))?) \((Str|Dex|Con|Int|Wis|Cha)\)', x["t"]):
        m[a.strip()][b] += 1
skills = [{"n": s, "a": m[s].most_common(1)[0][0]} for s in core["skills"]]
rules = L("data/rules.json"); rtext = L("text/rules.json"); rcite = L("cite/rules.json")
bg = re.findall(r"^\| ([^|]+?) \|$", rtext[664]["t"].split("| Background Skills |")[1], re.M)
D["background_skills"] = bg
skills += [{"n": "Artistry", "a": "Int", "bgonly": 1}, {"n": "Lore", "a": "Int", "bgonly": 1}]
D["skills"] = skills; SKILLS_IN = SkillReader([s["n"] for s in skills])  # class skills in rules text (classes, archetypes, class choices)
FLAT = Flat([s["n"] for s in skills])  # flat bonuses in rules text (racial traits, skill feats, items)

# ---------- classes ----------
pick, extra = [], []
for g in _gl:
    for c in g["classes"]:
        if KIND.get(c) == "base" and c not in pick: pick.append(c)
for g in _gl:
    for c in g["classes"]:
        if KIND.get(c) == "prestige" and c not in extra: extra.append(c)
pick += [c["n"] for c in THIRD.classes if c["n"] not in pick]  # these have no guide of their own
NPC_CLASSES = ["Adept", "Aristocrat", "Commoner", "Expert", "Warrior"]  # Core Rulebook, for cohorts, followers and "start as a commoner" games
pick += NPC_CLASSES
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
def adv_entry(v):
    """One "Spells Per Day" cell of a prestige class: which casting class gains a level. None, "any", "arcane", "divine",
       "both" (one arcane and one divine), or the classes named: "class:witch", "class:cleric|paladin"."""
    a = re.findall(r"\+1 level of (?:existing )?(arcane|divine)? ?(?:spellcasting class|spellcasting|class)\b", v)
    if a: return "both" if len(a) > 1 else (a[0] or "any")
    m = re.search(r"\+1 level of ([a-z][a-z ()]*?)(?: class)?\s*$", v)
    return "class:" + "|".join(re.split(r",? or |, ", m.group(1))) if m else None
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
def feats_granted(t):
    """Features that grant a named feat outright ("At 1st level, a monk gains Improved Unarmed Strike as a bonus feat"):
       [{"feat", "from", "feature"}]. Conditional grants ("If the warpriest worships ...") and choices ("a bonus feat of
       his choice", "Weapon Focus ... any weapon") are left out: the class module or a feat slot handles those."""
    out = []
    for feat, lvl, p in feature_paras(t):
        for s in re.split(r"(?<=\.)\s+", p):
            if re.match(r"\s*(If|When|Whenever|Unless)\b", s) or re.search(r"\bchoose|choice|selects?\b|any weapon", s): continue
            for m in re.finditer(r"(?:(?:At|Starting at) (\d+)(?:st|nd|rd|th) level, )?(?:an? |the )?[\w ]{0,30}?\b(?:gains?|receives?) ([A-Z][\w'’-]+(?: [A-Z][\w'’-]+){0,3}) as a bonus feat", s):
                out.append({"feat": m.group(2).replace("’", "'"), "from": int(m.group(1)) if m.group(1) else lvl, "feature": feat})
    return out
def feats_counted(t):
    """Features that count as having a feat for prerequisites ("counts as having the Weapon Finesse feat for the purpose of
       meeting feat prerequisites"): [{"feat", "from", "feature"}]."""
    out = []
    for feat, lvl, p in feature_paras(t):
        for m in re.finditer(r"(?:counts? as having|treated as having|considered to have)(?: the)? ([A-Z][\w' -]+?) feats? for (?:the )?(?:purposes? of )?(?:meeting|qualifying|feat prereq|prereq)", p):
            for f in re.split(r",? and |, ", m.group(1)): out.append({"feat": f.strip(), "from": lvl, "feature": feat})
    return out
def known_table(c, t):
    """Makes c["known"][class level] a list that starts at 0-level spells, whatever the printed table starts at."""
    known, width = c.get("known"), max(len(r) for r in c["spd"].values())
    if known and max(len(r) for r in known.values()) == width and c.get("spd_from") == 1:  # bloodrager: no 0-level column
        c["known"] = {k: [None] + r for k, r in known.items()}
    if not known and re.search(r"can cast any spell (?:he|she|they) knows? without preparing it", t):
        # occultist: no table. One spell of each level he can cast, and one knack, per implement school learned.
        schools = 0; c["known"] = {}
        for i, row in enumerate(c["prog"]):
            m = re.search(r"\bimplements (\d+)", str(row[5]), re.I); schools = int(m.group(1)) if m else schools
            c["known"][str(i + 1)] = [schools] + [None if x is None else schools for x in c["spd"][str(i + 1)]]
# Prestige classes with a spell table of their own: sorcerer/wizard spells of some schools, cast with Charisma from spells
# known, plus the spells the text adds at class levels ("At 2nd level, she adds obscuring mist and true strike ...").
OWN_CASTING = {"Hidden Mantis Order Assassin": ["illusion", "transmutation"], "Prophet of Hidden Prophet of Wealth": ["divination", "enchantment"]}
def own_casting(c, t, schools):
    rows = re.findall(r"^\| (\d+)(?:st|nd|rd|th) \| ([\d-]+) \| ([\d-]+) \| ([\d-]+) \| ([\d-]+) \|$", t.split("Spells Known", 1)[1], re.M)
    assert len(rows) == 10, c["n"]
    added = {}
    for level, names_ in re.findall(r"At (\d+)\w\w level, (?:he|she) adds ([^.]+?) to (?:his|her) spell list", t):
        for n in re.split(r",? and |, ", names_.replace("/ ", "/")): added[n] = {"2": 1, "4": 2, "6": 2, "8": 3, "10": 4}[level]
    assert len(added) == 10, added
    c.update(cast="Cha", list="wizard", spont=True, cl_off=0, schools=schools, added=added, known={r[0]: [None] + [None if x == "-" else int(x) for x in r[1:]] for r in rows})
D["classes"] = {}
for cn in pick + extra:
    ci = [i for i, x in enumerate(core["classes"]) if x["n"] == cn][0]
    c = dict(core["classes"][ci]); t = ctext[ci]["t"]; c["text"] = t; c["cite"] = ccite[ci]; c["pick"] = cn in pick
    if cn in NPC_CLASSES: c["npc"] = 1; t = c["text"] = re.sub(r"\nFrom Hidden Magic God: [^\n]*", "", t); c["features"] = [f for f in c.get("features") or [] if f != "From Hidden Magic God"]
    if c.get("spd"):
        if cn in OWN_CASTING: own_casting(c, t, OWN_CASTING[cn])
        mm = re.search(r"(Intelligence|Wisdom|Charisma) score equal to (?:at least )?10 \+ the (?:spell|extract|formula)", t)
        lst = spell_list(cn)
        if mm and lst:
            known_table(c, t)
            c["cast"] = ABL[mm.group(1)]; c["list"] = lst; c["spont"] = bool(c.get("known"))
            off = re.search(r"caster level is equal to (?:his|her|their) [\w ]+? level\s*[–−-]\s*(\d)", t)
            c["cl_off"] = int(off.group(1)) if off else 0  # paladin, antipaladin, ranger: 3. Bloodrager and medium have no such line
        elif not c.get("cast"): print("  no spellcasting read for", cn, "(ability found:", bool(mm), "| list:", lst, ")")
    head, body, side = main_table(t)
    if head and body:
        cols = {}
        for j, h in enumerate(head):
            if j > 5 and h and not re.fullmatch(r"\d+|" + ORD, h): cols[h] = [r[j] for r in body]
        spl = cols.pop("Spells Per Day", None)
        if spl and c.get("kind") == "prestige":
            c["adv"] = [adv_entry(v) for v in spl]
        if cols: c["cols"] = cols
        if side: c["size_dmg"] = [[lvnum(r[0]), lvnum(re.split(r"[-–]", r[0])[-1]), r[1], r[2]] for r in side]
    c["cskills"] = SKILLS_IN.class_list(t) or c.get("cskills") or []
    c["prof"] = class_profs(t)
    if cn in ("Adept", "Expert"): c["prof"]["simple"] = True  # "skilled with all simple weapons", "proficient in the use of all simple weapons"
    if cn == "Expert": c["cskills"] = []  # "any 10 skills": picked on the Class tab
    fc = feats_counted(t)
    if fc: c["counts_feats"] = fc
    fg = feats_granted(t)
    if fg: c["grants_feats"] = fg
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
RULES_FLAT = [r for g in rules for r in (g[2] if isinstance(g, list) else [g])]
D["vmc"] = vmc(RULES_FLAT, [t["t"] for t in rtext])  # variant multiclassing
D["deities"] = deities(os.path.join(os.path.dirname(os.path.abspath(__file__)), "paizo-extra"))
# What a picker shows instead of a god's name: {name: "LN god, light crossbow"} for the core pantheon.
GODS = {}
for r, t in zip(RULES_FLAT, rtext):
    m = re.search(r"\n([LNC][GNE]|N) (?:god|goddess|[^\n]{0,20}) ?of [^\n]+[\s\S]*?^Favored Weapon ([^\n]+)$", t["t"], re.M) if "Reading a Deity Stat Block > " in t["t"] else None
    if m: GODS[r["n"]] = f"{m.group(1)} god, {m.group(2).strip()}"
assert len(GODS) == len(set(GODS.values())) == 20, GODS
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
D["spells"] = spells; BONUS_SPELLS = BonusSpells([s["n"] for s in spells])  # mystery, patron, spirit... spells in rules text

# ---------- feats: every feat keeps its rules text. "tg" is the group page_data.py packs it in: 0 for feats most characters
# look at (rated or named in a build path), otherwise the first letter of the name ----------
ft = L("data/feats.json"); ftext = L("text/feats.json"); fcite = L("cite/feats.json")
rf = rated({"feat", "companion-feat", "companion_feat", "cfeat"}, 3) | {"Lingering Performance", "Spell Focus", "Greater Spell Focus", "Improved Initiative", "Toughness", "Craft Wondrous Item", "Discordant Voice", "Natural Spell", "Augment Summoning", "Superior Summoning"}
path_text = " ".join(lv.get("text", "") for g in _gl for bp in g.get("build_paths", []) for lv in bp.get("levels", []) if isinstance(lv, dict))
# "fx": what a feat always adds, and "up": the higher bonus with 10 ranks in the skill ("... the bonus increases to +4").
# FEAT_FX: feats whose wording differs from "You gain a +2 bonus on X checks", or that aren't plain ("": one bonus of several).
FEAT_FX = {"Totem Spirit": ("", 0), "Tribal Scars": ("", 0), "Advanced Defensive Combat Training": ("cmd +4", 0), "Armor of the Pit": ("AC natural +2", 0), "Ironhide": ("AC natural +1", 0),
           "Snake Style": ("skill:Sense Motive +2", 0), "Master Alchemist": ("skill:Craft (alchemy) +2", 0), "Noble Scion": ("skill:Knowledge (nobility) +2", 0),
           "Explorer": ("skill:Knowledge (geography) +2", 0), "Forward from Beneath": ("skill:Disguise +2", 4), "Never Conquered, Forever Feared": ("skill:Intimidate +2", 4), "Lone Wolf": ("fort +1", 0)}
def feat_fx(name, text):
    if name in FEAT_FX: return FEAT_FX[name]
    m = re.search(r"\bYou (?:get|gain|receive) (?:a |an )?\+\d[^.]*\.", text); fx = FLAT.of(m.group(0)) if m else ""
    if "skill:" not in fx: return "", 0
    up = re.search(r"10 or more ranks[^.]*?(?:increases? to|is) \+(\d+)", text)
    return fx, int(up.group(1)) if up else 0
feats = []
for i, f in enumerate(ft):
    e = {k: f[k] for k in ("n", "src", "ft", "pre", "req", "req_text", "u", "tags", "faq") if k in f}
    j = json.dumps(f.get("req", {})).lower()
    if f["n"] in rf or "bardic performance" in j or "wild shape" in j or (len(f["n"]) > 6 and f["n"] in path_text): e["tg"] = "0"
    else: e["tg"] = f["n"][0].upper()
    e["text"] = ftext[i]["t"]
    e["cite"] = fcite[i][0] if fcite[i] else None
    fx, up = feat_fx(f["n"], ftext[i]["t"])
    if fx: e["fx"] = fx
    if up: e["up"] = up
    feats.append(e)
D["feats"] = feats + [dict(f, tg="0") for f in THIRD.feats]
# Leadership table (Core Rulebook): score -> cohort level and followers of levels 1-6, for the cohort maker
# (src/77-cohort.js). Rows 1..25: [score, cohort level or 0, followers 1st..6th].
def _leadership():
    t = next(ftext[i]["t"] for i, f in enumerate(ft) if f["n"] == "Leadership")
    num = lambda x: 0 if x.strip() in ("—", "") else int(re.sub(r"\D", "", x))
    rows = []
    for m in re.finditer(r"^\| (\d+)(?: or (?:lower|higher))? \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", t, re.M):
        rows.append([int(m[1])] + [num(m[k]) for k in range(2, 9)])
    assert [r[0] for r in rows] == list(range(1, 26)), rows
    return rows
D["leadership"] = _leadership()
# ---------- The Elephant in the Room (THIRD-PARTY house rules used at our table, not official rules) ----------
# feats: its own version of every feat it keeps, alters or adds (prerequisites rewritten for its feat tree), with text;
# removed: feat name -> the feat that took it over ("" if none). The page uses these only while EitR is on (71-feat-eitr.js).
et = L("data/eitr.json"); etext = L("text/eitr.json")
D["eitr"] = {
    "feats": [dict({k: e[k] for k in ("n", "src", "ft", "pre", "req", "req_text", "status") if k in e}, text=etext[i]["t"], tags=["third-party"])
              for i, e in enumerate(et) if e.get("kind") == "feat"],
    "removed": {e["n"]: e.get("into", "") for e in et if e.get("kind") == "removed"},
}
for e in D["eitr"]["feats"]:  # two of its feats have a curly apostrophe; the published feats and the guides don't
    for k in ("n", "pre", "req"):
        if k in e: e[k] = json.loads(json.dumps(e[k], ensure_ascii=False).replace("\u2019", "'"))
for e in D["eitr"]["feats"]:  # the plain bonuses of its versions, as for the feats above
    fx, up = feat_fx(e["n"], e["text"])
    if fx: e["fx"] = fx
    if up: e["up"] = up
# ---------- traits (Traits tab, src/73-traits.js) ----------
# Every trait keeps its whole rule text (page_data.py packs it per category, unpacked on first read), its requirement
# line, and what its text plainly does to skills: cs (class skills), pick / pickCs / pickBonus (choose one skill: it
# becomes a class skill / gets a trait bonus) and swap (TRAIT_SWAPS: the skill uses another ability score).
ABIL_WORD = {'Strength': 'Str', 'Dexterity': 'Dex', 'Constitution': 'Con', 'Intelligence': 'Int', 'Wisdom': 'Wis', 'Charisma': 'Cha'}
def trait_body(text):
    """Rule text without the reprint note and the Source/Category/Requirement(s) header lines."""
    lines = text.split('\n'); out = []; head = True
    for ln in lines:
        if head and (ln.startswith(('[D&D 3.5', '3.5 note:', 'Source ', 'Category ', 'Requirement(s) ')) or not ln.strip()): continue
        head = False; out.append(ln)
    return '\n'.join(out).strip()
def trait_skills(body, skills, keep_pick=False):
    """What a trait's text does with skills: cs = skills it makes class skills; pick = the skills to choose one from
    ([] = any skill) when it says choose/select one, pickCs = the chosen one becomes a class skill, pickBonus = trait
    bonus on the chosen one. Plain wordings only; anything else stays for the player to read."""
    names = sorted(skills, key=len, reverse=True)
    t = re.sub(r'\s+', ' ', body.replace('\u2019', "'"))
    sents = re.split(r'(?<=[.;])\s+', t)
    def found(s):
        hits = []; rest = s
        for n in names:
            base = n.split(' (')[0]
            if n in ('Craft', 'Perform', 'Profession', 'Knowledge'):
                for m in re.finditer(re.escape(n) + r'( \([a-z ,]+\))?', rest):
                    sub = m.group(1)
                    if sub and ',' not in sub and ' or ' not in sub and sub.strip(' ()') not in ('any', 'all'): hits.append(n + sub)
                    else: hits.append(n)
                rest = re.sub(re.escape(n) + r'( \([a-z ,]+\))?', '#', rest)
            elif n in rest: hits.append(n); rest = rest.replace(n, '#')
            elif n.startswith('Knowledge (') and re.search(r'Knowledge \([^)]*\b' + re.escape(n[11:-1]) + r'\b', rest): hits.append(n)
        return list(dict.fromkeys(h for h in hits if h != 'Knowledge'))
    CHOICE = re.compile(r'your choice|\bchoose\b|\bchosen\b|\bselect\b|\bselected\b|one of (?:these|the following|those)|\beither\b|\ba single\b|\bany one\b|\bpick\b', re.I)
    REF = re.compile(r'\b(?:that|this|the chosen|the selected) skill\b|\bit (?:is|becomes)\b|\bone of these\b|\bthat skill\b', re.I)
    out = {'cs': [], 'pick': None, 'pickCs': False, 'pickBonus': 0}
    choice_i = next((i for i, s in enumerate(sents) if CHOICE.search(s) and (found(s) or re.search(r'\bskill', s))), None)
    if choice_i is not None:
        s = sents[choice_i]; opts = found(s)
        grp = [ABIL_WORD[w] for w in re.findall(r'(Strength|Dexterity|Constitution|Intelligence|Wisdom|Charisma)(?=-)', s)] if '-based' in s else []
        if grp: opts = [n for n, a in skills.items() if a in grp]
        if not opts and choice_i > 0 and re.search(r'one of (?:these|those)|either', s, re.I): opts = found(sents[choice_i - 1])
        if len(opts) != 1 or opts[0] in ('Craft', 'Perform', 'Profession'): out['pick'] = opts  # "one Craft skill": type which
        else: choice_i = None  # one skill named: nothing to choose
    for i, s in enumerate(sents):
        if not re.search(r'class skill', s, re.I) or re.search(r'\bnot\b|\bif\b|already', s): continue
        if out['pick'] is not None and i >= choice_i and REF.search(s): out['pickCs'] = True; continue
        if out['pick'] is not None and i == choice_i: out['pickCs'] = True; continue
        m = re.search(r"(.*?)\b(?:is|are|becomes?|be) (?:always )?(?:considered )?(?:an? )?(?:class skills?|a class skill)", s)
        subj = m.group(1) if m else s
        subj = re.split(r',? and (?=[^,]*$)|; ', subj)[-1] if m and ' and ' in subj and not re.search(r'\band\b[^,]* (?:is|are)', s) else subj
        hit = found(subj) or (found(s) if re.search(r'\b(?:gain|treat|count)\b', s) else [])
        if not hit and REF.search(s) and i > 0: hit = found(sents[i - 1])[-1:] or found(s)
        if not hit and REF.search(s): hit = found(s)[-1:]
        out['cs'] += [h for h in hit if h not in out['cs']]
    if out['pick'] is not None:
        m = re.search(r'\+(\d+) trait bonus on (?:all )?(?:checks (?:with|using|made with) )?(?:that|this|the chosen|the selected) skill|\+(\d+) trait bonus (?:on|to) (?:that|the chosen|the selected) skill', t)
        m2 = m or re.search(r'\+(\d+) trait bonus on [^.;]*\b(?:that|this|the chosen|the selected) skill', t)
        if m2: out['pickBonus'] = int(next(g for g in m2.groups() if g))
    if not (out['pickCs'] or out['pickBonus'] or keep_pick): out['pick'] = None  # a choice that changes no skill number (once per day...)
    return {k: v for k, v in out.items() if v not in ([], False, 0, None) or (k == 'pick' and v == [])}

# Traits that make a whole skill use another ability score. Listed by hand: the many traits that swap only for one use
# (Student of Philosophy "to persuade", The Flexing Arm "to free yourself", Disciplined Body "once per day") stay out.
# to: the ability ("Int|Wis" = the better of the two); skill: the skill, or None = the skill the player picks.
TRAIT_SWAPS = {
    "Bruising Intellect": ("Int", "Intimidate"), "Clever Wordplay": ("Int", None), "Cunning Liar": ("Int|Wis", "Bluff"),
    "Empathic Diplomat": ("Wis", "Diplomacy"), "Planar Savant": ("Cha", "Knowledge (planes)"),
    "Pragmatic Activator": ("Int", "Use Magic Device"), "Precise Treatment": ("Int", "Heal"),
    "Voices of Solid Things": ("Cha", None), "Wisdom in the Flesh": ("Wis", None),
}
tr = L("data/traits.json"); ttext = L("text/traits.json"); tcite = L("cite/traits.json")
skill_abil = {x["n"]: x["a"] for x in D["skills"]}
traits = []
for i, t in enumerate(tr):
    e = {k: t[k] for k in ("n", "src", "cat", "u", "tags", "faq") if k in t}
    text = ttext[i]["t"]; e["text"] = text
    if tcite[i]: e["cite"] = tcite[i][0]
    m = re.search(r"^Requirement\(s\) (.+)$", text, re.M)
    if m: e["req"] = m.group(1).strip()
    sw = TRAIT_SWAPS.get(t["n"])
    e.update(trait_skills(trait_body(text), skill_abil, keep_pick=bool(sw and sw[1] is None)))
    if sw: e["swap"] = {"to": sw[0], "skill": sw[1]}
    traits.append(e)
assert all(n in {t["n"] for t in traits} for n in TRAIT_SWAPS), "a TRAIT_SWAPS name is not in traits.json"
D["traits"] = traits
ar = L("data/archetypes.json") + THIRD.archetypes; atext = L("text/archetypes.json") + THIRD.archetype_texts; acite = L("cite/archetypes.json") + THIRD.archetype_cites
_more = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "paizo-extra", "archetypes.json"), encoding="utf-8"))  # tools/import_archetypes.py
def extra_record(r):
    """A record of paizo-extra/archetypes.json with its book as a number of the book list."""
    if r["book"] not in D["books"]: D["books"].append(r["book"])
    return dict({k: v for k, v in r.items() if k not in ("book", "text")}, src=D["books"].index(r["book"]))
for a in _more["archetypes"]: ar.append(extra_record(a)); atext.append({"t": a["text"]}); acite.append([[a["u"], [a["book"]]]])
_co, _cot, _coc = L("data/class-options.json"), L("text/class-options.json"), L("cite/class-options.json")
_oaths = [(dict(r, text=_cot[i]["t"].split("\nSource URLs")[0]), _coc[i]) for i, (g, r) in enumerate(grouped(_co)) if g == "paladin-oaths"]
_about = next(r["text"] for r, _ in _oaths if r["n"] == "Paladin Oaths"); _oaths = [x for x in _oaths if x[0]["n"] != "Paladin Oaths"]
for (a, text), (_, cite) in zip(oaths([r for r, _ in _oaths], _about), _oaths): ar.append(a); atext.append({"t": text}); acite.append(cite)
ARCH_CLS = {c.lower() for c in D["classes"]}
# repl_f and mod_f (the same names as repl and mod, in their book capitals) are not used by the builder: left out
D["archetypes"] = [dict({k: v for k, v in a.items() if k not in ("repl_f", "mod_f")}, text=atext[i]["t"], cite=acite[i][0] if acite[i] else None) for i, a in enumerate(ar) if a["cls"] in ARCH_CLS]
ARCH_REC = {c.lower(): r for c, r in D["classes"].items()}
# "functions as the alter self spell, except..." was read as something the archetype alters
for a in D["archetypes"]:
    spell = " ".join(s for s in re.split(r"(?<=[.;])\s", a["text"]) if re.search(r"\balter (?:self|shape|summon)", s) and not re.search(r"\balters\b", s))
    if spell and a.get("mod"): a["mod"] = [m for m in a["mod"] if m not in spell]
# A qinggong monk gives up only the abilities the player trades for ki powers: the picks (src/66-more-choices.js) cross them out
_qing = next(a for a in D["archetypes"] if a["n"] == "Qinggong Monk"); _qing["repl"] = []; _qing["exact"] = 1
for a in D["archetypes"]:
    exact = a.get("exact") or a.get("oath")  # entered by hand (third_party.py) or from a table (paladin_oaths.py): nothing to correct
    rl = None if exact else lost(ARCH_REC[a["cls"]], a["text"] or "", a.get("repl") or [])  # archetype_features.py
    if rl: a["repl"] = rl
    af = gained(ARCH_REC[a["cls"]], a, a["text"] or "")
    for x in af or []: x[1] = a.get("gives_at", {}).get(x[0], x[1])
    a.pop("gives_at", None)
    pl = None if exact else picks_lost(ARCH_REC[a["cls"]], a["text"] or "")
    if pl: a["less"] = pl  # { pick: 0 or [class levels] } it takes away
    if af: a["gives"] = af  # [[feature name, class level], ...]
    fc = feats_counted(a["text"] or "")
    if fc: a["counts_feats"] = fc
    ca = counts_as(a["text"] or "")  # archetype features that count as fighter levels (myrmidarch, ...)
    if ca: a["counts_as"] = ca
    cs = SKILLS_IN.archetype(a["text"] or "")
    if cs: a["cs"] = cs
    sp = BONUS_SPELLS.read(a["cls"], a["text"] or "") if a["cls"] in SPELL_LEVEL else None
    if sp: a["sp"] = sp
    if a["cls"].endswith(" (unchained)"): a["uc"] = a["cls"]; a["cls"] = a["cls"][:-len(" (unchained)")]  # listed with its class, only for the unchained version (archFits, src/12-classes.js)
# Companion archetypes (Ultimate Wilderness, Animal Archive...): picked on the Companion tab for an animal companion
# or mount. The page's COMP_ARCH_RULES (src/75-companion-archetypes.js) says what each one changes in the numbers.
D["comp_archetypes"] = [dict({k: a[k] for k in ("n", "src", "u", "abil", "repl") if k in a}, text=atext[i]["t"])
                        for i, a in enumerate(ar) if a["cls"] == "companion"]
assert len(D["comp_archetypes"]) >= 21, len(D["comp_archetypes"])

# Familiar archetypes (Familiar Folio, Ultimate Wilderness...): picked on the familiar's card, rules in src/75-familiar-archetypes.js
D["fam_archetypes"] = [dict({k: a[k] for k in ("n", "src", "u", "abil") if k in a}, text=atext[i]["t"]) for i, a in enumerate(ar) if a["cls"] == "familiar"]
assert len(D["fam_archetypes"]) >= 22, len(D["fam_archetypes"])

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
        doms.append(dict(r, text=re.sub(r"^(?:Associated )?Deities: ?[^\n]*\n?", "", cot[i]["t"], flags=re.M), grp=g, parent=parent))  # gods carry no names here
    if g == "companion-druid-companions":
        comps.append(dict(r, text=cot[i]["t"].split("Source URLs")[0]))
    if g in OPT_GROUPS:
        opts.setdefault(OPT_GROUPS[g], []).append(dict(r, text=cot[i]["t"].split("\nSource URLs")[0]))
# Pages that only introduce a list are no options of their own.
INDEX_PAGES = {"school": {"Elemental Arcane Schools"}, "bloodline": {"Sorcerer Bloodlines"}, "wildblooded": {"Wildblooded"}}
for g, ns in INDEX_PAGES.items():
    assert ns <= {r["n"] for r in opts[g]}, (g, ns)
    opts[g] = [r for r in opts[g] if r["n"] not in ns]
# "Faithful (<god>)" combat styles go by their first two feats instead of the god's name.
for r in opts["style"]:
    m = re.match(r"Faithful \((.+)\)$", r["n"])
    if m:
        first = re.search(r"combat style feat: ([^.]+)", r["text"]).group(1).split(", ")[:2]
        r["text"] = r["text"].replace(f"faithful ({m[1].lower()})", "faithful"); unnamed.rename(r, f"Faithful ({', '.join(first)})")
assert len({r["n"] for r in opts["style"]}) == len(opts["style"])
# A school's page also holds its focused schools ("Teleportation School ... Associated School: Conjuration."). Each is an
# option of its own (parent: the school whose powers it keeps in part); an elemental one belongs to two elements, so its name says which.
def split_schools(recs):
    out = []
    for r in recs:
        parts = re.split(r"\n\n(?=[^\n]{3,60} School\n(?:\n?Source [^\n]+\n))", r["text"])
        out.append(dict(r, text=parts[0]))
        for t in parts[1:]:
            name, body = t.split("\n", 1)
            assert "Associated School:" in body, name
            element = re.match(r"(\w+) \(Elemental School\)", r["n"])
            out.append(dict(r, n=f"{name.strip()} ({element.group(1)})" if element else name.strip(), text=body.strip(), parent=r["n"]))
    return out
opts["school"] = split_schools(opts["school"])
assert sum("parent" in r for r in opts["school"]) == 30, [r["n"] for r in opts["school"] if "parent" in r]
for d in doms:
    cs = SKILLS_IN.archetype(d["text"])
    if cs: d["cs"] = cs
# Domain variants filed under a god's name go by their domain, like the gods themselves (deities.py): no names in the pickers.
for r in doms:
    if r["n"] in GODS: unnamed.rename(r, f"{re.search(r'Associated Domain.s.: ([A-Z][a-z]+)', r['text']).group(1)} (possession variant)")
D["domains"] = doms; D["companions"] = comps; D["options"] = opts
# Choice lists for classes without a class module (ninja tricks, rage powers, hexes, psychic disciplines...): one flat
# list, each record tagged with its group (grp). page_data.py packs their text per group, unpacked on first read.
# The page's CLASS_CHOICES (src/66-class-choices.js) says which class feature picks from which group.
SKIP_GROUPS = set(OPT_GROUPS) | {"druid-domains", "cleric-domains", "companion-druid-companions", "paladin-oaths"}  # oaths are archetypes here
GROUP_ALIAS = {"kineticist-talents-a-s": "kineticist-talents", "kineticist-talents-t-w": "kineticist-talents", "witch-unique-patrons": "witch-patrons"}
# "min", the class level an option asks for, is read from the sentence that asks for it. builder-ref's own "min" is the
# first level the text mentions, often the level where an option gets better ("+4 at 8th level"), so it is not used.
_PICK = r"(?=.*\b(?:to|before)\b.{0,16}\b(?:select|tak|choos|learn|pick))"
_ASKS = [re.compile(p) for p in (
    r"\b(?:must|has to|needs to)\b.*?\b(?P<l>\d+)(?:st|nd|rd|th)[ -]level" + _PICK,
    r"\b[Oo]nly an? .*?\bof at least (?P<l>\d+)(?:st|nd|rd|th) level can",
    r"^(?:Prerequisites?|Requirements?):.*?\blevel (?P<l>\d+)(?:st|nd|rd|th)",
    r"^(?:Prerequisites?|Requirements?):.*?\b(?P<l>\d+)(?:st|nd|rd|th)[ -]level")]
def asks_level(text):
    for sentence in re.split(r"(?<=\.)\s+|\n", text):
        for p in _ASKS:
            m = p.search(sentence)
            if m: return int(m.group("l"))
    return None
# Options that hold others (a mystery's revelations, a bloodline's powers): the levels in their text belong to those.
HOLDERS = {"bloodrager-bloodlines", "cavalier-orders", "cavalier-banners", "eidolon-base-forms", "eidolon-unchained-base-forms", "eidolon-unchained-subtypes",
           "hunter-animal-focus", "hunter-ward-aspects", "inquisitor-inquisitions", "kineticist-elements", "medium-spirits", "occultist-implements", "oracle-curses",
           "oracle-mysteries", "paladin-divine-bonds", "paladin-oaths", "phantom-focus", "prestige-hellknight-orders", "psychic-disciplines", "shaman-spirits",
           "shifter-aspects", "witch-patrons", "bloodline", "wildblooded", "school", "blessing", "style", "edge", "wgroup"}
# Lists the rules split by level or kind while the texts don't say so (Archives of Nethys: WitchHexes, NinjaTricks,
# SlayerTalents, RogueTalents, RogueUnchainedTalents, ArcanistExploits, PaladinMercies and VigilanteTalents pages, read 2026-12-22). (group, lowest class level, names)
LATE = [
    ("witch-hexes", 10, "Agony; Animal Skin; Beast Eye; Beast's Gift; Cook People; Delicious Fright; Drugged; False Hospitality; Hag's Eye; Harrowing Curse; Hidden Home; Hoarfrost; Ice Tomb; "
     "Infected Wounds; Major Ameliorating; Major Healing; Nightmares; Pariah; Prophecy; Regenerative Sinew; Restless Slumber; Retribution; Speak in Dreams; Steal Voice; Vision; "
     "Waxen Image; Weather Control; Witch's Bounty; Witch's Brew; Witch's Charge; Withering"),
    ("witch-hexes", 18, "Abominate; Animal Servant; Curse of Nonviolence; Death Curse; Death Interrupted; Dire Prophecy; Eternal Slumber; Forced Reincarnation; Lay to Rest; Life Giver; "
     "Natural Disaster; Summon Spirit; Witch's Hut"),
    ("alchemist-discoveries", 20, "Awakened Intellect; Eternal Youth; Fast Healing; Philosopher's Stone; Poison Touch; True Mutagen"),
    ("ninja-tricks", 10, "Assassinate; Acceleration of Form; Advanced Talent; All the Stars in the Sky; Blinding Bomb; Deadly Shuriken; Deep Cover; Evasion; False Face; Feat; Fractured Mirror; "
     "Ghost Step; Greater Ki Venom; Invisible Blade; Kami Warden; Hidden Name 859; Many Guises; Master Disguise; Occulted Soul; See the Unseen; Shadow Split; Spiritual Companion; "
     "Unarmed Combat Mastery; Unbound Steps"),
    ("slayer-talents", 10, "Armored Marauder; Armored Swiftness; Assassinate; Marksman's Shot; Reaping Stalker; Rogue and Ninja Advanced Talents; Slayer Camouflage; Swallow Reversal; Woodland Stride"),
    ("arcanist-exploits", 11, "Alter Enhancements; Burning Flame; Consume Primal Magic; Convert Wand; Counter Drain; Counterspell Primal Magic; Create Primal Event; Dancing Electricity; "
     "Energy Absorption; Greater Counterspell; Greater Metamagic Knowledge; Greater Spell Disruption; Greater Spell Resistance; Hellfire Ray; Icy Tomb; Lingering Acid; Maelstrom Jump; "
     "Redirect Spell; Resistance Drain; Siphon Spell; Spell Thief; Suffering Knowledge"),
    ("paladin-mercies", 6, "Dazed; Diseased; Enfeebled; Haunted; Staggered; Targeted"),
    ("paladin-mercies", 9, "Confused; Cursed; Exhausted; Frightened; Injured; Nauseated; Poisoned; Restorative"),
    ("paladin-mercies", 12, "Amputated; Blinded; Deafened; Ensorcelled; Paralyzed; Petrified; Stunned"),
    ("talent:Rogue", 10, "Confounding Blades; Crippling Strike; Deadly Sneak; Dispelling Attack; Improved Shadow's Chill; Petrifying Strike; Resonating Rumbles; Against the Wall; "
     "Aligned Disguise; Another Day; Blinding Strike; Dance of Disorienting Shadows; Deadly Cocktail; Defensive Roll; Familiar; Fast Tumble; Feat; Founders' Blessing; "
     "Frugal Trapsmith; Getaway Master; Glib Facade; Grazing Shot; Hidden Mind; Hide in Plain Sight; Hunter's Surprise; Improved Evasion; Knock-Out Blow; "
     "Master of Disguise; Opportunist; Pierce the Darkness; Redirect Attack; Reflexive Shadow Shield; Rumormonger; See in Darkness; Shrinewalk; Skill Mastery; "
     "Slippery Mind; Stalker Talent; Stealthy Sniper; Stony Skin; Unlock Ki; Unwitting Ally; Weapon Snatcher; Entanglement of Blades; Hamstring Strike; Hidden Tarot Strike; "
     "Hard Minded; Master Tricks; Thoughtful Reexamining"),
    ("talent:Rogue (Unchained)", 10, "Confounding Blades; Crippling Strike; Deadly Sneak; Dispelling Attack; Double Debilitation; Improved Shadow's Chill; Petrifying Strike; Resonating Rumbles; "
     "Against the Wall; Aligned Disguise; Another Day; Blinding Strike; Cutting Edge; Dance of Disorienting Shadows; Deadly Cocktail; Defensive Roll; Familiar; "
     "Fast Tumble; Feat; Founders' Blessing; Frugal Trapsmith; Getaway Master; Glib Facade; Grazing Shot; Hidden Mind; Hide in Plain Sight; Hunter's Surprise; "
     "Improved Evasion; Knock-Out Blow; Light Walker; Master of Disguise; Multitalented, Greater; Opportunist; Pierce the Darkness; Quick Shot; Redirect Attack; "
     "Reflexive Shadow Shield; Rumormonger; See in Darkness; Shrinewalk; Skill Mastery; Slippery Mind; Stalker Talent; Stealthy Sniper; Stony Skin; "
     "Terrain Mastery, Greater; Unlock Ki; Unwitting Ally; Weapon Snatcher")]
SOCIAL = ("Always Prepared; Ancestral Enlightenment; Any Guise; Beast Friend; Beast Speech; Beginner's Luck; Hidden Halfling Railroad Innuendo; Case the Joint; Celebrity Discount; Celebrity Perks; "
          "Companion to the Lonely; Conflicted Identity; Discreet Inquiries; Double Time; Entrepreneur; Everyman; Feign Innocence; Gossip Collector; Great Renown; Guise of Life; "
          "Guise of Unlife; Hidden Magic; Immediate Change; In Vogue; Incredible Renown; Instant Recognition; Intrigue Feats; Hidden Merchant Councilor's Acumen; Loyal Aid; Many Guises; Mockingbird; "
          "Morphic Mask; Notorious Fool; Obscurity; Owl's Sight; Quick Change; Renown; Safe House; Seemless Shapechanger; Skill Familiarity; Social Grace; Songbird; Subjective Truth; "
          "Transformation Sequence; Triumphant Return; Well-Known Expert")
opt_name = lambda n: re.sub(r"(\s*\([^)]*\))+$", "", n).replace("\u2019", "'").rstrip("* ").lower()
names = lambda text: {x.strip().lower() for x in text.split(";")}
_late = {(g, n): k for g, k, text in LATE for n in names(text)}
_social, _unseen = names(SOCIAL), set(_late) | {("vigilante-talents", n) for n in names(SOCIAL)}
def option(g, r, text):
    o = dict({k: r[k] for k in ("n", "src", "u", "pre", "faq") if k in r}, grp=g)
    key = (g, opt_name(r["n"])); _unseen.discard(key)
    level = max(_late.get(key, 0), 0 if g in HOLDERS else asks_level(text) or 0)
    if g == "vigilante-talents": o["social"] = key[1] in _social
    if g == "kineticist-talents":  # "Element earth, fire; Type composite blast (Sp); Level 3; Burn 2"
        m = re.search(r"Elements?:? ([^;\n]+); *Type ([^;(\n]+?)(?: \(\w+\))?; *Level ([^;\n]+)", text)
        if not m: print("kineticist talent without a type line:", r["n"])
        else:
            o["el"] = re.split(r",\s*", m.group(1).strip().lower()); o["ty"] = m.group(2).strip().lower()
            pre = re.search(r"\nPrerequisites? ([^\n]+)", text); blasts = re.search(r"\nAssociated Blasts? ([^\n]+)", text)
            if pre: o["pre"] = pre.group(1).strip()
            if blasts: o["bl"] = blasts.group(1).strip().lower()  # an infusion works with these blasts ("any", "earth, magma, metal")
            spell_level = int(m.group(3)) if m.group(3).strip().isdigit() else 0
            if spell_level > 1: level = max(level, 2 * spell_level)  # kineticist level at least double the talent's level
    if level > 1: o["min"] = level
    if g in HOLDERS: o["holds"] = True
    cs = None if g.startswith(("eidolon-", "phantom-")) else SKILLS_IN.archetype(text)
    if cs: o["cs"] = cs
    sp = BONUS_SPELLS.read(SPELL_GROUPS[g], text) if g in SPELL_GROUPS else None
    if sp: o["sp"] = sp
    return dict(o, text=text)
# The gunslinger's and swashbuckler's table says only "deeds": name the deeds each level gives, and put their rules in the
# class text after the "Deeds" entry. Deeds from Chronicle of Legends are swaps a player may take, so they stay out.
DEEDS = {"gunslinger-deeds": "Gunslinger", "swashbuckler-deeds": "Swashbuckler"}
for g, cn in DEEDS.items():
    c, by, rules = D["classes"][cn], collections.defaultdict(list), []
    for i, (grp, r) in enumerate(grouped(co)):
        text = cot[i]["t"]
        if grp != g or "Chronicle of Legends" in text[:60]: continue
        body = re.sub(r"^Source: [^\n]*\n+", "", text).strip(); level = int(re.search(r"At (\d+)\w\w level", body)[1])
        by[level].append(re.sub(r" \(\w+\)$", "", r["n"])); rules.append((level, f'{r["n"]}: {re.sub(chr(10) + "+", " ", body)}'))
    for level, names_ in by.items():
        row = c["prog"][level - 1]; assert re.match(r"Deeds\b", row[5]), (cn, level, row[5])
        row[5] = row[5].replace("Deeds", "Deeds, " + ", ".join(n.lower() for n in names_), 1)
    c["text"] = re.sub(r"(\nDeeds: [^\n]*\n+[^\n]*(?:deeds can be found here|full list of Deeds)[^\n]*)", lambda m: m[1] + "\n\n" + "\n\n".join(t for _, t in sorted(rules, key=lambda x: x[0])), c["text"], count=1)
FAMILIARS = "familiar-wizard-familiars"
fam = [(dict(r, n=familiar_name(r["n"])), cot[i]["t"]) for i, (g, r) in enumerate(grouped(co)) if g == FAMILIARS and r["n"] != "Small and Vermin Familiars"]
D["familiars"], no_numbers = familiars([r for r, _ in fam], [t for _, t in fam], L("data/creatures.json"), [c["t"] for c in L("text/creatures.json")])  # src/75-familiar-calc.js
print("familiars without a creature entry:", no_numbers)
D["class_opts"] = []
for i, (g, r) in enumerate(grouped(co)):
    if g in SKIP_GROUPS or g.startswith("mythic-") or cot[i]["t"].startswith("Description Source"): continue  # the last: a heading of the rules page, not an option
    if g == FAMILIARS: r = dict(r, n=familiar_name(r["n"]))  # "Raven\\*": the star is a footnote
    if g == "ranger-traps":  # "Alarm Trap* (Ex or Su)": what kind it is goes into the text, so that the name reads as a name
        m = re.match(r"(.+?)\*? \((.+)\)$", r["n"]); r = dict(r, n=m[1]); cot[i] = {"t": f"({m[2]}) " + cot[i]["t"]}
    D["class_opts"].append(option(GROUP_ALIAS.get(g, g), r, cot[i]["t"].split("\nSource URLs")[0]))
for g, records in opts.items():
    for r in records:
        key = (g, opt_name(r["n"])); _unseen.discard(key); r.pop("min", None)
        level = max(_late.get(key, 0), 0 if g in HOLDERS else asks_level(r["text"]) or 0)
        if level > 1: r["min"] = level
D["class_opts"] += THIRD.options + [dict(extra_record(o), text=o["text"]) for o in _more["options"]]
D["class_opts"] += drake_powers(ctext[[c["n"] for c in core["classes"]].index("Drake")]["t"])
if _unseen: print("LATE/SOCIAL names not in the reference files:", sorted(_unseen))
rb = L("data/race-builder.json"); rbt = L("text/race-builder.json")
D["race_builder"] = [dict(r, grp=g, text=rbt[i]["t"]) for i, (g, r) in enumerate(grouped(rb))]
# Skill Training is printed on the end of Skill Bonus in the source, so builder-ref has neither its name nor its cost.
for r in D["race_builder"]:
    for m in re.finditer(r"(?<=[.)]) (([A-Z][\w' ]+) \((\d+) RP\)): (?=Prerequisites?: ([^;]+);)", r["text"]):
        i = next(i for i, o in enumerate(r["opts"]) if m.group(1) in (o.get("pre") or ""))
        r["opts"][i]["pre"] = r["opts"][i]["pre"].split(";")[0]
        r["opts"].insert(i + 1, {"n": m.group(2), "rp": int(m.group(3)), "pre": m.group(4)})
    r["text"] = re.sub(r"(?<=[.)]) (?=[A-Z][\w' ]+ \(\d+ RP\): Prerequisites?:)", "\n\n", r["text"])
# builder-ref lists only traits with a fixed cost ("Name (N RP)"). Add the ones whose cost is "Variable, see Special"
# (Spell-Like Ability, Lesser/Greater/At-Will) from each trait group's text: rp None, var True. The page works out
# their cost from the spell chosen (RB_REPEAT in src/15-race-rules.js).
for r in D["race_builder"]:
    if not re.match(r"(Standard|Advanced|Monstrous) .+ Traits$", r["n"]): continue
    have = {o["n"] for o in r.get("opts", [])}
    for m in re.finditer(r"(?:^|\n)([A-Z][^\n(]{1,60}?) \(Variable[^)]*\):?\s*(?:Prerequisites?: ([^;\n]+);)?", r["text"]):
        if m.group(1) not in have:
            r.setdefault("opts", []).append({"n": m.group(1), "rp": None, "var": True, "pre": (m.group(2) or "None").strip()})
# What builder-ref leaves out of a race: ability modifiers it couldn't read, and "choice", modifiers the player picks
# between ({ name: modifiers }; the page keeps the name in race.stdChoice).
RACE_FIX = {"Munavri": {"abil": {"Str": -2, "Dex": 4, "Con": 2, "Int": 2, "Wis": 2, "Cha": 2}}, "Rougarou": {"abil": {"Str": 2, "Wis": 2, "Int": -2}},
            "Primitive Human": {"abil": {}, "choice": {a: {a: 2} for a in ("Str", "Dex", "Con")}},
            "Lashunta": {"abil": {"Int": 2}, "choice": {"Male": {"Str": 2, "Wis": -2}, "Female": {"Cha": 2, "Con": -2}}}}
rtd = L("data/racial-traits.json"); rtt = L("text/racial-traits.json")
def trait_speed(race):  # "have a base speed of only 5 feet", "has a land speed of 20 feet"
    for i, t in enumerate(rtd):
        if t["race"] == race and t["kind"] == "standard":
            m = re.search(r"(?:base|land)(?: land)? speed (?:of|at|is) (?:only )?(\d+) feet", rtt[i]["t"])
            if m: return int(m.group(1))
races = []
for r in core["races"]:
    if not r.get("n"): continue
    speed = trait_speed(r["n"])
    if r.get("speed") and speed and speed != r["speed"]: print("race speed differs from its trait text:", r["n"], r["speed"], speed)
    small = next((t["n"] for t in rtd if t["race"] == r["n"] and t["kind"] == "standard" and t["n"] in ("Small", "Medium", "Large")), None)
    r = dict(r, size=r.get("size") or small or "Medium", speed=r.get("speed") or speed or 30, **RACE_FIX.get(r["n"], {}))
    races.append({**({"choice": r["choice"]} if "choice" in r else {}), "n": r["n"], "abil": r.get("abil"), "size": r.get("size"), "speed": r.get("speed"),
                  "traits": r.get("traits"), "alts": r.get("alts"), "fcb": [x for x in r.get("fcb", []) if x[0] in D["classes"]]})
D["races"] = races
# Racial traits of the standard races (standard and alternate), text packed per race (page_data.py)
# "fx": the trait's flat bonuses (flat_bonuses.py), which count for every character of the race.
race_names = {r["n"] for r in races}
TRAIT_FX = {("Nagaji", "Serpent\u2019s Sense"): "skill:Perception racial +2", ("Skinwalker", "Animal-Minded"): "skill:Handle Animal racial +2",
            ("Tengu", "Gifted Linguist"): "skill:Linguistics racial +4", ("Ghoran", "+2 Natural Armor"): "AC natural +2",
            ("Sylph", "Like the Wind"): "speed +5", ("Gathlain", "Tree-Born"): "Con racial +2"}
RACE_SKILLS = SkillReader([s["n"] for s in D["skills"]])
def trait_fx(t, text):
    if re.match(r"(?:Fine|Diminutive|Tiny|Small|Medium|Large|Huge)$", t["n"]): return ""  # size bonuses are counted by the page
    if t["n"].startswith("Variant "): return ""  # a table of abilities to roll or pick one from: the player types the one that applies
    return TRAIT_FX.get((t["race"], t["n"])) or FLAT.of(text)
D["racial_traits"] = [dict({k: t[k] for k in ("n", "race", "kind", "repl", "src") if k in t}, text=rtt[i]["t"]) for i, t in enumerate(rtd) if t["race"] in race_names]
for t in D["racial_traits"]:
    # fx: flat bonuses; mv: speeds other than walking; cs: class skills; noCon: a construct (all used by src/19-race-body.js)
    fx, table = trait_fx(t, t["text"]), t["n"].startswith("Variant ")
    mv, cs = ({}, []) if table else (speeds(t["text"], t["kind"]), race_class_skills(t["race"], t["n"], t["text"], RACE_SKILLS))
    if fx or table: t["fx"] = fx
    if mv: t["mv"] = mv
    if cs: t["cs"] = cs
    if t["n"] == "Construct" or "do not have a Constitution score" in t["text"]: t["noCon"] = 1
D["forms"] = wild_forms(L("data/creatures.json"), [c["t"] for c in L("text/creatures.json")])  # wild shape forms (src/37-wild-shape.js)
equip = []
eqtext = L("text/equipment.json")  # packed per group (page_data.py)
for i, (g, r) in enumerate(grouped(L("data/equipment.json"))):
    e = {k: r[k] for k in ("n", "gp", "cost", "u", "tags", "dmg", "crit", "rng", "type", "spec", "cat", "prof", "ac", "maxdex", "acp", "asf", "wt") if k in r}
    e["g"] = "gear-siege-engines" if g == "weapons-siege" else g  # crewed engines aren't weapons a character wields
    e["text"] = eqtext[i]["t"]; equip.append(e)
_extra = os.path.join(os.path.dirname(os.path.abspath(__file__)), "paizo-extra")  # official material builder-ref doesn't have
TECHNOLOGY = json.load(open(os.path.join(_extra, "technology.json"), encoding="utf-8"))  # the Technology Guide's gear (tools/import_technology.py)
equip += TECHNOLOGY["equipment"]
D["equipment"] = equip; ARMOR_NAMES = armor_names(equip)
items = []
itext = L("text/magic-items.json")
# An item sold in grades ("4,000 gp ( +2), 16,000 gp ( +4)...") becomes one entry per grade ("Belt of Mighty
# Constitution +4", 16,000 gp), so picking one fills its price and its effect. Text is packed per group (page_data.py).
GRADE = re.compile(r"([\d,]+(?:\.\d+)?) gp \(\s*\+(\d+)\s*\)")
for i, (g, r) in enumerate(grouped(L("data/magic-items.json"))):
    kind = "artifact" if g.startswith("artifacts") else "cursed" if g.startswith("cursed") else None
    craft = r.get("craft", "")
    cf = [c.strip() for c in craft.split(",") if c.strip().startswith(("Craft ", "Forge ", "Brew ", "Scribe "))]
    e = {"n": r["n"], "g": g, "u": r.get("u")}
    for k in ("slot", "gp", "price", "cl", "tags"):
        if k in r: e[k] = r[k]
    if cf: e["cf"] = cf
    e["text"] = itext[i]["t"] if i < len(itext) else ""
    grades = GRADE.findall(r.get("price", "")) if "gp" not in r else []
    if kind: e["kind"] = kind
    fx = FLAT.item(r["n"], r.get("slot"), g, e["text"]) if len(grades) < 2 and kind != "cursed" else ""  # graded items: GEAR_FX in src/50-templates.js
    if fx: e["fx"] = fx
    arm = named_armor(r["n"], e["text"], ARMOR_NAMES) if r.get("slot") in ("armor", "shield") else None
    if arm: e["arm"] = arm
    if len(grades) > 1:
        for price, k in grades: items.append(dict(e, n=f'{r["n"]} +{k}', gp=float(price.replace(",", "")), grade=r["n"]))
    items.append(e)
items += TECHNOLOGY["items"]
# an artifact or cursed item with the name of a common one ("Bag of Devouring" has none, "Mirror of Opposition" may)
_common = {x["n"].lower() for x in items if not x.get("kind")}
for x in items:
    if x.get("kind") and x["n"].lower() in _common: x["n"] += f' ({x["kind"]})'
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
# ---------- mythic (v0.19): paths, path abilities, mythic feats and spells ----------
# Paths: the six mythic path "classes" in core.json (kind mythic-path) with their text and bonus hit points per tier.
# Path abilities: class-options groups "mythic-path-abilities-*" (path, tier = lowest tier). Mythic feats/spells:
# builder-ref data/mythic-feats.json and mythic-spells.json (kind "version" = mythic version of base feat/spell "base").
_mp = {}
for i, c in enumerate(core["classes"]):
    if c.get("kind") != "mythic-path": continue
    t = ctext[i]["t"]; m = re.search(r"(\d+) bonus hit points", t)
    fl = [f.replace("’", "'") for f in (c.get("features") if isinstance(c.get("features"), list) else re.findall(r"'([^']+)'", str(c.get("features", ""))))]
    fl = [f for f in fl if f not in ("Classes", "Bonus Hit Points", "Path Ability")]
    _mp[c["n"]] = {"n": c["n"], "hp": int(m.group(1)) if m else 3, "first": fl[0] if fl else "", "last": fl[-1] if len(fl) > 1 else "", "text": t.split("\nSource URLs")[0], "src": c.get("src"), "u": c.get("u")}
_ma = []
for i, (g, r) in enumerate(grouped(co)):
    if not g.startswith("mythic-path-abilities"): continue
    m = re.match(r"(.+?)(?: \((Ex|Su|Sp)\))?(?: \[([^\]]+)\])?$", r["n"])
    _ma.append({k: v for k, v in {"n": m.group(1).strip(), "type": m.group(2), "path": r.get("path") or m.group(3), "tier": r.get("tier", 1), "pre": r.get("pre"),
                "src": r.get("src"), "text": cot[i]["t"].split("\nSource URLs")[0]}.items() if v is not None})
_mf = L("data/mythic-feats.json"); _mft = L("text/mythic-feats.json")
_ms = L("data/mythic-spells.json"); _mst = L("text/mythic-spells.json")
for r in _ma:  # "<god> (Hurling Vengeance)" -> "CN god, greatsword (Hurling Vengeance)"
    god, _, rest = r["n"].partition(" (")
    if god in GODS: unnamed.rename(r, f"{GODS[god]} ({rest}")
D["mythic_paths"] = _mp; D["mythic_abilities"] = _ma  # top-level so page_data.py can pack their text (LAZY)
D["mythic_feats"] = [dict({k: f[k] for k in ("n", "kind", "pre", "src") if k in f}, text=_mft[i]["t"]) for i, f in enumerate(_mf)]
D["mythic_spells"] = [dict({k: f[k] for k in ("n", "kind", "src") if k in f}, text=_mst[i]["t"]) for i, f in enumerate(_ms)]
print(len(_mp), "mythic paths;", len(_ma), "path abilities;", len(_mf), "mythic feats;", len(_ms), "mythic spells")
D["mythic_guides"] = [{k: g[k] for k in ("guide", "version", "title", "classes", "folder")} for g in _mythic]
D["built"] = __import__("datetime").date.today().isoformat()
D = unnamed.data(D)  # no god of the setting is named in the page
s = json.dumps(D, ensure_ascii=False, separators=(",", ":"))
open(OUT, "w", encoding="utf-8").write(s)
print(len(s), {k: len(json.dumps(v, ensure_ascii=False)) for k, v in D.items()})
