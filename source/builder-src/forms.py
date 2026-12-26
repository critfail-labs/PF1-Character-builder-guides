"""Wild shape forms for the page (src/37-wild-shape.js), read from the creature list. Used by build_data.py.
forms(creatures, texts) gives one record per animal, plant, vermin (Diminutive to Huge), ooze (Tiny to Large), humanoid giant
(Large, Huge) and per air, earth, fire and water elemental; druids and archetypes choose from the kinds they can take:
  n, k (kind: animal, plant, vermin, ooze, giant or the element), fam ("dinosaur" or "megafauna", as the Bestiaries file it),
  sub (aquatic, water or amphibious), size, land (feet), mv {climb, swim, fly, burrow}, man (maneuverability),
  atk [[count, name, dice, secondary, extra, crit]], sa (special attacks), sn (senses), weak, imm and res (a giant's elements), catch and regen (a giant's rock catching, what stops its regeneration), core (first Bestiary)
Swarms, named characters, giants with class levels (the Monster Codex and the like: the same body as the plain giant) and attacks made with weapons are left out. Dice raised by the creature's own Improved Natural Attack are put back:
a form doesn't give the creature's feats."""
import re
SIZES = {"Diminutive", "Tiny", "Small", "Medium", "Large", "Huge"}
PRIMARY = re.compile(r"^(bite|claw|gore|slam|sting|stinger|talon|vine|kick)s?$")
WEAPON = re.compile(r"\b(spear|shortspear|longspear|rapier|sword|longsword|club|bow|dagger|mace|scythe|sickle|staff|axe|weapon|touch of|melee touch)\b")
DOWN = {"1d4": "1d3", "1d6": "1d4", "1d8": "1d6", "2d6": "1d8", "3d6": "2d6", "4d6": "3d6", "2d8": "1d10", "3d8": "2d8", "4d8": "3d8"}
ATTACK = re.compile(r"(\d+ )?([a-z][a-z' -]*?)(?: melee)? ([+\u2013-]\d+)[^(,]*(?:\(([^)]*)\))?", re.I)
def attacks(line, feats):
    out = []
    for m in ATTACK.finditer(re.sub(r"\s+", " ", line or "")):
        name = re.sub(r"^(?:and|or) ", "", m[2]).strip().lower(); inside = m[4] or ""
        if WEAPON.search(name) or name == "swarm": continue
        dice = re.match(r"(\d+d\d+)", inside); crit = re.search(r"/(19[\u2013-]20|x\d|\u00d7\d)", inside); plus = re.search(r"plus (.+)$", inside)
        extra = plus[1] if plus else "" if dice else inside
        d = dice[1] if dice else ""
        kind = re.sub(r"s$", "", name).replace("hoove", "hoof")
        if re.search(r"Improved Natural Attack \([^)]*" + re.escape(kind), feats or "", re.I): d = DOWN.get(d, d)
        out.append([int(m[1] or 1), name, d, int(m[3].replace("\u2013", "-")), extra, crit[1].replace("\u2013", "-").replace("\u00d7", "x") if crit else ""])
    best = max([a[3] for a in out if not a[4].startswith("grab") or a[2]] or [0])
    kinds = {re.sub(r"s$", "", a[1]) for a in out if a[2]}
    for a in out: a[3] = 1 if len(kinds) > 1 and not PRIMARY.match(a[1]) and a[3] <= best - 2 else 0
    return out
def speeds(text):
    text = re.sub(r"\s+", " ", text or ""); land = re.match(r"(\d+) ft", text)
    mv = {m[1]: int(m[2]) for m in re.finditer(r"(climb|swim|fly|burrow) (\d+) ft", text)}
    man = re.search(r"fly \d+ ft\. \((\w+)\)", text)
    return int(land[1]) if land else 0, mv, man[1].lower() if man else ""
GIANT = re.compile(r"^humanoid \([^)]*\bgiant\b")
CLASSED = {"39", "62", "87"}  # books whose giants are plain giants with class levels
NATURAL = re.compile(r"^(bite|claw|slam|gore|tail slap|tentacle|hoof|sting)s?$")
ELEMENT = re.compile(r"\b(acid|cold|electricity|fire)\b(?: (\d+))?")
def family(text):
    m = re.search(r"^(?:AoN title|Family): (Dinosaur|Megafauna)\b", text or "", re.M); return m[1].lower() if m else ""
def forms(creatures, texts):
    out, seen = [], set()
    for c, text in sorted(zip(creatures, texts), key=lambda x: x[0]["n"]):
        if c.get("size") not in SIZES or "Swarm" in c["n"]: continue
        kind = re.split(r"[ ,;(]", c.get("ctype") or "")[0]
        el = re.fullmatch(r"(Small|Medium|Large|Huge) (Air|Earth|Fire|Water) Elemental", c["n"])
        if el: kind = el[2].lower()
        elif GIANT.match(c.get("ctype") or ""):
            if c["size"] not in ("Large", "Huge") or str(c.get("src")) in CLASSED or "," in c["n"]: continue
            kind = "giant"
        elif kind == "vermin" and re.search("augmented|extraplanar", c["ctype"]): continue
        elif kind == "ooze" and (c["size"] not in ("Tiny", "Small", "Medium", "Large") or "(" in c["n"]): continue
        elif kind not in ("animal", "plant", "vermin", "ooze"): continue
        land, mv, man = speeds(c.get("speed")); atk = attacks(c.get("melee"), c.get("feats"))
        if kind == "giant":  # its own weapons stay behind; the speed is the one without armor
            land = max([land] + [int(m[1] or m[2]) for m in re.finditer(r"\((?:(\d+) ft\. without armor|(\d+) ft\. base)\)", c.get("speed") or "")])
            best = {}
            for a in atk:
                if NATURAL.match(a[1]) and (a[1].rstrip("s") not in best or a[0] > best[a[1].rstrip("s")][0]): best[a[1].rstrip("s")] = a
            atk = [a for a in best.values() if a[2]]
        if c["n"] in seen: continue
        seen.add(c["n"]); r = {"n": c["n"], "k": kind, "size": c["size"], "land": land, "atk": atk}
        if mv: r["mv"] = mv
        if man: r["man"] = man
        if family(text): r["fam"] = family(text)
        sub = re.search(r"\b(aquatic|water)\b", c.get("ctype") or "") or re.search(r"\bamphibious\b", c.get("sq") or "")
        if sub: r["sub"] = sub[0]
        if kind == "giant":
            for key, line in (("imm", c.get("immune")), ("res", c.get("resist"))):
                el = [m[1] for m in ELEMENT.finditer(line or "")]
                if el: r[key] = el
            if re.search(r"\brock catching\b", text): r["catch"] = 1
            regen = re.search(r"\bregeneration \d+ \(([^)]*)\)", text)
            if regen: r["regen"] = regen[1]
        if c.get("sa"): r["sa"] = c["sa"]
        if c.get("senses"): r["sn"] = c["senses"]
        if c.get("weak"): r["weak"] = c["weak"]
        if c.get("src") == 3: r["core"] = 1  # the first Bestiary: the forms offered first
        out.append(r)
    return out
