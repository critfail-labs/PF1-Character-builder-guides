"""Familiars for the page (src/75-familiar-calc.js): the animal's own numbers and what it gives its master. Used by build_data.py.
familiars(options, creatures) gives one record per familiar on the wizard's list, plus the leaf leshy (leshy warden):
  n, st (the creature its numbers come from, when the name differs), size, type, al, abil [Str..Cha, null = none], bab, hd,
  ac [AC, touch, flat-footed], base [Fort, Ref, Will before abilities and feats], saves (as printed), init, cmb, cmd,
  sp (speed), atk [[text before the bonus, bonus, text after]], sk { skill: [printed total, ranks in it] }, feats, sn (senses), def, sa, sq,
  min (arcane caster level: an improved familiar), align (the alignment it asks for),
  gift (what the master gains, as printed), fx (the same as an effect text; '' when it only counts in some situations),
  rng (ranged attacks, like atk), sla (spell-like abilities, one line), lang, psn (its poison, one line), fh (fast healing),
  tpl (Celestial, Fiendish... : the template it has), only (the archetype that alone may have it; not on the list for others)."""
import re
KINDS = "dinosaur|daemon|angel|azata|archon|agathion|aeon|kami|div|kyton|asura|rakshasa|protean|qlippoth|gremlin|oni|sahkil|inevitable"
STAND_IN = {"arctic fox": "Fox", "ermine": "Weasel", "marine iguana": "Dwarf Caiman", "mongoose": "Weasel", "osprey": "Hawk", "parrot": "Raven", "sea krait": "Viper", "snail kite": "Hawk", "snowy owl": "Owl",
    "toucan": "Raven", "celestial hawk": "Hawk", "resolute owl": "Owl", "entropic monkey": "Monkey", "fiendish viper": "Viper", "fey-touched toad": "Toad", "elemental, small (any type)": "Small Air Elemental",
    **{f"elemental, small ({e})": f"Small {e.title()} Elemental" for e in ("air", "earth", "fire", "water")}}
PLANAR = {"celestial hawk": "Celestial", "resolute owl": "Resolute", "entropic monkey": "Entropic", "fiendish viper": "Fiendish"}
TEMPLATE = {"fey-touched toad": "fey-touched template",
    "arctic fox": "+4 Stealth to blend into snow", "ermine": "+4 Stealth to blend into snow", "snowy owl": "+4 Stealth to blend into snow", "elemental, small (any type)": "numbers of an air elemental; the other elements differ"}
ABILITY = {"Acrobatics": 1, "Climb": 0, "Fly": 1, "Stealth": 1, "Swim": 0, "Escape Artist": 1, "Perception": 4, "Sense Motive": 4, "Survival": 4, "Heal": 4, "Bluff": 5, "Diplomacy": 5, "Intimidate": 5, "Disguise": 5, "Use Magic Device": 5, "Sleight of Hand": 1, "Disable Device": 1, "Ride": 1, "Handle Animal": 5}
SIZE_STEALTH = {"Fine": 16, "Diminutive": 12, "Tiny": 8, "Small": 4, "Medium": 0, "Large": -4}
SIZE_FLY = {"Fine": 8, "Diminutive": 6, "Tiny": 4, "Small": 2, "Medium": 0, "Large": -2}
FLY = {"clumsy": -8, "poor": -4, "average": 0, "good": 4, "perfect": 8}
def num(s): return int(re.search(r"[+-]?\d+", str(s or "0").replace("\u2013", "-").replace("\u2212", "-"))[0]) if re.search(r"\d", str(s or "")) else 0
def mod(v): return (v - 10) // 2 if v is not None else 0
def clean(n): return re.sub(r"\\?\*$", "", n).strip()
def creature(name, index):
    n = clean(name)
    for x in (STAND_IN.get(n.lower()), n, re.sub(r" \(.*\)", "", n), re.sub(r"^(.*?), (.*)$", r"\2 \1", n), re.sub(rf" (?:{KINDS})$", "", n)):
        if x and x.lower() in index: return index[x.lower()]
    return None
def skills(c, text):
    """{ skill: [printed total, ranks] }. Ranks are what is left of the printed bonus after ability, size, racial and feat bonuses (never more than Hit Dice)."""
    out, hd = {}, hit_dice(c); feats = c.get("feats") or ""; racial = re.search(r"Racial Modifiers?:? ([^\n]*)", text or "")
    man = re.search(r"fly \d+ ft\.? \((\w+)\)", c.get("speed") or "")
    for m in re.finditer(r"([A-Z][A-Za-z ]+?(?: \([a-z ,]+\))?) ([+\u2013-]\d+)", c.get("skills") or ""):
        n, v = m[1].strip(), num(m[2]); a = c["abil"][ABILITY.get(n, 3)]
        if n in ("Climb", "Swim") and re.search(r"Dex(?:terity)? to modify|uses? (?:its|their) Dex", text or "", re.I): a = max(a or 0, c["abil"][1] or 0)
        r = re.search(rf"([+\u2013-]\d+) {re.escape(n)}\b", racial[1]) if racial else None
        left = v - mod(a) - (num(r[1]) if r else 8 if n in ("Climb", "Swim") and re.search(rf"\b{n.lower()} \d+", c.get("speed") or "") else 0)
        left -= SIZE_STEALTH.get(c["size"], 0) if n == "Stealth" else SIZE_FLY.get(c["size"], 0) + FLY.get(man[1] if man else "", 0) if n == "Fly" else 0
        if re.search(rf"Skill Focus \([^)]*{re.escape(n)}", feats): left -= 3
        out[n] = [v, max(0, min(hd, left - 3 if left > 3 else left))]
    return out
def hit_dice(c): m = re.search(r"\((\d+)d\d+", c.get("hp") or ""); return int(m[1]) if m else 1
def gift_fx(gift):
    """The master's bonus as an effect text, when it always applies."""
    g = re.sub(r"\s*\((?:if familiar|use |witch).*?\)$|\s*\((?:use|if)[^)]*(?:\[[^\]]*\])?\)", "", gift).strip()
    m = re.fullmatch(r"Master gains (?:a )?\+?(\d+) hit points", g)
    if m: return f"hp +{m[1]}"
    m = re.fullmatch(r"Master gains a \+(\d+) natural armor bonus to AC", g)
    if m: return f"AC natural +{m[1]}"
    m = re.fullmatch(r"Master gains a \+(\d+) bonus on (Fortitude|Reflex|Will) saves", g)
    if m: return {"Fortitude": "fort", "Reflex": "ref", "Will": "will"}[m[2]] + f" +{m[1]}"
    m = re.fullmatch(r"Master gains a \+(\d+) bonus on initiative checks", g)
    if m: return f"init +{m[1]}"
    m = re.fullmatch(r"Master gains a \+(\d+) bonus (?:on|to) ([A-Z][\w ]+?(?: \([a-z ]+\))?) checks", g)
    return f"skill:{m[2]} +{m[1]}" if m else ""
def attacks(line):
    out = []
    for part in re.split(r",\s*(?![^(]*\))|\s+or\s+", re.sub(r"\s+", " ", line or "").replace(" melee ", " ").strip()):
        m = re.match(r"(.+?) ([+\u2013-]\d+)(?:/[+\u2013-]?\d+)*\s*(.*)$", part)
        if m: out.append([m[1].strip(), num(m[2]), m[3].strip().replace("\u2013", "-")])
    return out
def line(text, label):
    """The one-line entry after a bold label of a stat block; '' without one."""
    m = re.search(rf"^{label}:? ([^\n]+)", text or "", re.M); return re.sub(r"\s+", " ", m[1]).strip().replace("\u2013", "-") if m else ""
def spell_likes(text):
    """"CL 6th: constant detect good; at will invisibility (self only); 1/day suggestion (DC 15)"."""
    out = []
    for m in re.finditer(r"^(?:[\w' -]+ )?(?:Spell-Like Abilities|Spells Known|Psychic Magic)\b[^\n(]*\(?(?:CL|caster level) (\d+\w\w)?[^\n]*\n+((?:[^\n]*\u2014[^\n]+\n+)+)", text or "", re.M | re.I):
        rows = [re.sub(r"\s+", " ", r).strip() for r in m[2].split("\n") if r.strip()]
        out.append(f"CL {m[1]}: " + "; ".join(re.sub(r"^([^\u2014]+)\u2014\s*", lambda x: x[1].strip().lower() + " ", r) for r in rows))
    return " | ".join(out)
def poison(text):
    m = re.search(r"^[^\n]*Poison[^\n]*?\((?:Ex|Su)\):? ([^\n]*?save Fort[^\n]*?cure \d+(?: consecutive)? saves?)", text or "", re.M | re.I)
    return re.sub(r"\s+", " ", m[1]) if m else ""
# "an impundulu familiar appears as a birdlike imp or quasit, has the normal statistics of an imp or quasit, and loses all of its own abilities except its subtypes, alignment, and damage reduction"
SERVES_AS = {"impundulu": "Imp"}
def in_service(own, body):
    """A creature that serves with the statistics of a lesser one and keeps only its type, alignment and damage reduction."""
    dr = re.match(r"DR [^;]+", own.get("def", "")); rest = re.sub(r"^DR [^;]+(; )?", "", body.get("def", ""))
    return {**body, "n": own["n"], "st": body["n"], "type": own["type"], "al": own["al"], "def": "; ".join(x for x in (dr[0] if dr else "", rest) if x), "note": f"numbers of an {body['n'].lower()}"}
def whole(c, text):
    """A record whose lines were cut where the page broke them ("2 tendrils +9 (1d3+2", "Improved Initiative, Weapon"), made whole from the text."""
    more = {k: re.sub(r";? ?Racial Modifiers?.*", "", line(text, label)) for k, label in (("melee", "Melee"), ("feats", "Feats"), ("skills", "Skills"))}
    return dict(c, **{k: v for k, v in more.items() if c.get(k) and len(v) > len(c[k]) and v.startswith(c[k].replace("\u2013", "-"))})
def record(name, c, text):
    text = re.sub(r"(?<=,)\n(?=\S)|(?<=\w)\n(?=[a-z(+]|Finesse\b)", " ", text or ""); c = whole(c, text)
    ab, feats = c["abil"], c.get("feats") or ""; ac = [num(x) for x in re.findall(r"(?:^|touch |flat-footed )(\d+)", c["ac"])][:3]
    up = [2 if f in feats else 0 for f in ("Great Fortitude", "Lightning Reflexes", "Iron Will")]
    body = 5 if ab[2] is None and "undead" in c.get("ctype", "") else 2
    r = {"n": name, "size": c["size"], "type": c.get("ctype", ""), "al": c.get("align", ""), "abil": ab, "bab": c.get("bab") or 0, "hd": hit_dice(c), "ac": ac, "saves": c["saves"],
        "base": [c["saves"][i] - mod(ab[a]) - up[i] for i, a in enumerate((body, 1, 4))], "init": num(c.get("init")), "cmb": num(c.get("cmb")), "cmd": num(c.get("cmd")),
        "sp": re.sub(r"\s+", " ", c.get("speed") or ""), "atk": attacks(c.get("melee")), "sk": skills(c, text), "feats": re.sub(r"\s*\(B\)|B\b(?=,|$)", "", feats)}
    if c["n"].lower() != name.lower(): r["st"] = c["n"]
    if c.get("senses"): r["sn"] = c["senses"]
    d = [f"{k} {c[f]}" for f, k in (("dr", "DR"), ("immune", "immune to"), ("resist", "resist"), ("sr", "SR"), ("weak", "weakness:")) if c.get(f)]
    if d: r["def"] = "; ".join(d)
    for k, label in (("sa", "Special Attacks"), ("sq", "SQ")):
        if c.get(k): r[k] = line(text, label) or c[k]  # the text has the whole line; the short record is cut at some brackets
    heal = re.search(r"\b(?:fast healing|regeneration) \d+[^\n;,]*", (re.search(r"^hp [^\n]*", text or "", re.M) or [""])[0])
    for k, v in (("rng", attacks(c.get("ranged"))), ("sla", spell_likes(text)), ("lang", line(text, "Languages")), ("psn", poison(text)), ("fh", heal[0] if heal else ""), ("tpl", PLANAR.get(name.lower()))):
        if v: r[k] = v
    return r
def familiars(options, texts, creatures, creature_texts):
    index = {}
    for i, c in enumerate(creatures): index.setdefault(c["n"].lower(), i)
    out, missing = [], []
    for o, text in zip(options, texts):
        name = clean(o["n"]); i = creature(name, index)
        if i is None: missing.append(name); continue
        gift = re.search(r"Special Ability: ([^\n]+)", text); cl = re.search(r"Arcane Spellcaster Level: (\d+)", text); al = re.search(r"Alignment: ([^\n]+)", text)
        # "Elemental, Small (any type)" stays, so that older characters open, with a record for each element beside it
        kinds = [name] if name.lower() != "elemental, small (any type)" else [name] + [f"Elemental, Small ({e})" for e in ("air", "earth", "fire", "water")]
        for n in kinds:
            r = record(n, creatures[creature(n, index)], creature_texts[creature(n, index)])
            if n.lower() in SERVES_AS: i = creature(SERVES_AS[n.lower()], index); r = in_service(r, record(creatures[i]["n"], creatures[i], creature_texts[i]))
            if gift: r["gift"] = gift[1].strip(); r["fx"] = gift_fx(r["gift"])
            if cl: r["min"] = int(cl[1])
            if al: r["align"] = al[1].strip()
            if n.lower() in TEMPLATE: r["note"] = TEMPLATE[n.lower()]
            out.append(r)
    for n, only in (("Leaf leshy", "Leshy Warden"), ("Clockwork Spy", "Tinkerer")):
        i = index[n.lower()]; out.append(dict(record(n, creatures[i], creature_texts[i]), only=only))
    out.append(dict(EYEBALL))
    # the feat Wasp Familiar: "the statistics for a greensting scorpion, but base speed 10 feet, fly 40 feet (average), no Climb bonus, and Fly +7"
    scorpion = next(r for r in out if r["n"] == "Scorpion, greensting")
    out.append(dict(scorpion, n="Wasp", sp="10 ft., fly 40 ft. (average)", sk={**{k: v for k, v in scorpion["sk"].items() if k != "Climb"}, "Fly": [7, 0]}, only="Wasp Familiar"))
    return out, missing
# The eyebiter's eye has no stat block, only what the archetype says: Str 1, Dex 12, Con 10, Fine, flies, no attacks.
EYEBALL = {"n": "Eyeball familiar", "size": "Fine", "type": "aberration", "al": "N", "abil": [1, 12, 10, 2, 10, 2], "bab": 0, "hd": 1, "ac": [19, 19, 18], "saves": [0, 1, 0], "base": [0, 0, 0], "init": 1, "cmb": -7, "cmd": -2,
    "sp": "fly 20 ft. (perfect)", "atk": [], "sk": {"Fly": [17, 0], "Stealth": [17, 0]}, "feats": "", "only": "Eyebiter"}
