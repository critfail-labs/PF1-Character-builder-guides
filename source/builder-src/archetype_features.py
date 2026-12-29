"""What an archetype takes away and what it gives, read from its rules text. Used by build_data.py.
data/archetypes.json already lists most replaced features (repl) and the archetype's own feature names (abil). Three
things are missing from it, and are read here:
- lost(): features the text says are replaced or not gained, where repl has them wrong or not at all. The list misses
  "This alters bombs and replaces brew potion" and "does not gain the bardic performance ability", and cuts the class
  name off "hunter's bond" (bond) and "cavalier's charge" (charge).
- gained(): the class level each of the archetype's own features is gained at: [[name, level], ...]."""
import re
# Names in a class table that are too general to be "the" replaced feature
GENERAL = {"", "\u2014", "feat", "bonus feat", "cantrip", "orison", "spell", "extract", "discovery", "rage power", "talent", "ninja trick", "magus arcana", "arcanist exploit", "investigator talent", "revelation", "hex", "slayer talent", "rogue talent"}
# "does not gain the bardic performance ability or any of its performance types"
PERFORMANCES = ["countersong", "distraction", "fascinate", "inspire courage", "inspire competence", "suggestion", "dirge of doom", "inspire greatness", "soothing performance", "frightening tune", "inspire heroics", "mass suggestion", "deadly performance"]
SONGS = ["inspired rage", "song of marching", "song of strength", "dirge of doom", "song of the fallen"]
PARTS = {"bardic performance": PERFORMANCES, "raging song": SONGS}
# Headings that aren't features of their own: proficiencies, skills, lists of fitting options
NOT_FEATURES = re.compile(r"(class )?skills?\b|.*\bproficienc|alignment|code of conduct|ex-|languages?$|bonus languages|favored class|role$|(bonus )?feats?$|hit d|recommended|associated|parent class|deity|race$|requirements?$|starting statistics|\d+th-level advancement", re.I)
LISTED = re.compile(r"(?:the )?following .{0,90}\b(?:complement|compl[ei]ment|fit|suit|are)\b|.{0,80}\bcomplement", re.I)
HEADING = r"(?:^|\n)[ \t]*%s(?: ?\((?:Ex|Su|Sp|Ps)[^)\n]*\))? ?:"
KIND = r"\((?:\w+, )?(?:Ex|Su|Sp|Ps)\b[^)\n]*\)"
HEADING_LOOSE = r"(?:(?:^|\n)[ \t]*|(?<=[.!?] ))%s(?:\*? ?" + KIND + r"\*? ?:?(?=\s)|\*:)"  # "Umbral Shroud (Su) When ...", "Opening Shot (Ex)*: ...", or in the middle of a line
FOLLOWS = r"\n(?:Code of Conduct|Oath Spells|Deities|Mercy \(Su\)|Recommended [A-Z][a-z]+|Phantom Weapon Ability Descriptions|Table[^\n]*):?(?=\s|$)"
LEVEL = re.compile(r"\b(?:at|starting at|beginning at|upon reaching|by|when \w+ reaches) (\d+)(?:st|nd|rd|th)[ -]level", re.I)
GROWS = re.compile(r"\b(?:increases?|improves?|additional|further|thereafter)\b", re.I)
def key(s):
    s = re.sub(r"\([^)]*\)", "", s.lower().replace("\u2019", "'"))
    s = re.sub(r"\b(?:the|his|her|their|all|any|an?|normal|standard|class|features?|abilit(?:y|ies))\b", " ", re.sub(r"\s*[+-]?\d.*$", "", re.sub(r"^\d+(?:st|nd|rd|th) ", "", s)))
    return re.sub(r"s$", "", re.sub(r"\s+", " ", s).strip(" .*"))
def class_features(rec):
    """{ key: (name as the class writes it, first class level) } for a class record of data.json."""
    out = {}
    for lvl, row in enumerate(rec.get("prog") or [], 1):
        for x in re.split(r",\s*(?![^(]*\))", str(row[5]) if len(row) > 5 else ""): out.setdefault(key(x), (re.sub(r"\s*\([^)]*\)|\s+[+-]?\d.*$|^\d+(?:st|nd|rd|th) ", "", x.lower()).strip(), lvl))
    for x in rec.get("features") or []: out.setdefault(key(x), (re.sub(r"\s*\([^)]*\)", "", x.lower()).strip(), 1))
    return out
CLAUSE = re.compile(r"\b(?:replaces|(?:do|does) not (?:gain|have|receive|get)|(?:do|does)n['\u2019]t (?:gain|receive|get)|never gains?) (.*?)(?:[.;*]| but | and instead|, and it |$)")
def lost(rec, text, repl):
    """repl with the features the text names added, and cut-off names ("bond") put right ("hunter's bond")."""
    feats, out = class_features(rec), []
    whose = {re.sub(r"^.*?'s ", "", k): v[0] for k, v in feats.items() if "'s " in k}  # bond -> hunter's bond
    def whole_name(x):
        k = key(x)
        return x if k in feats else whose.get(k) or whose.get(k.replace(rec["n"].lower() + " ", "")) or x
    repl = list(dict.fromkeys(whole_name(x) for x in repl)); have = {key(x) for x in repl}
    for p in re.split(r"\n+", text):
        head = re.match(r"([A-Z][\w'\u2019 -]{2,40}?) ?(?:\((?:Ex|Su|Sp)\) ?)?: ", p)
        for s in re.split(r"(?<=[.;])\s+", p):
            if re.search(r"\bif\b|\bwhen\b|\bwhile\b|\buntil\b", s, re.I) and "replaces" not in s: continue
            if re.search(r"takes this option|n.t gain normal ", s): continue  # the player's choice; a different version of the same feature
            for m in CLAUSE.finditer(s):
                for x in re.split(r",\s*(?:or |and |nor )?| or | and ", m[1]):
                    at = re.fullmatch(r"(.+?) at (\d+)\w\w level", x.strip())  # "doesn't gain Scribe Scroll at 1st level"
                    if at and at[1].strip().lower() not in PICKS and feats.get(key(at[1]), ("", 0))[1] == int(at[2]): x = at[1]
                    k = key(x)
                    if k == "" and head and re.fullmatch(r"(?:this|the) (?:class )?(?:ability|feature)", x.strip()): k = key(head[1])
                    elif re.search(r"\d", x): continue  # one step of a feature ("2nd favored enemy"): repl has those
                    if k in GENERAL or k in have or k not in feats: continue
                    have.add(k); out.append(feats[k][0])
    out = repl + out
    for whole, parts in PARTS.items():
        if any(key(x) == whole for x in out): out += [x for x in parts if x not in out]
    return out
def entries(a, text):
    """[(name, text)] of the archetype's features (abil) in the order of its text. archSpots() in src/36-archetype-features.js cuts the same way."""
    spots = []
    for n in dict.fromkeys(re.sub(r"\s*\([^)]*\)\s*$", "", n) for n in a.get("abil") or []):
        m = next(filter(None, (re.search(h % re.escape(n), text) for h in (HEADING, HEADING_LOOSE))), None)
        if m: spots.append((m.start(), m.end(), n))
    spots.sort()
    return [(n, after(text[at:spots[i + 1][0] if i + 1 < len(spots) else len(text)])) for i, (_, at, n) in enumerate(spots)]
def after(body):
    """The text of one feature without what follows it: the oath's spells and code, and "At 5th level she gains the following ..." before the next."""
    return re.sub(r"\n[^\n]*\b(?:gains?|learns|use) the following [^\n.]*\.$", "", re.split(FOLLOWS, body, maxsplit=1)[0].strip()).strip()
def gained(rec, a, text):
    feats, out = class_features(rec), []
    for n, body in entries(a, text):
        if NOT_FEATURES.match(n) or len(body) < 10 or LISTED.match(body): continue
        if re.match(r"[^.]*\b(?:do|does) not (?:gain|have|receive|get)\b[^.]*\.?\s*$", body.split("\n")[0]) and "\n" not in body: continue
        first = LEVEL.match(re.sub(r"^A (?=\d)", "At ", body)); lvl = int(first[1]) if first else 0  # "At 9th level, ..."
        for s in [] if lvl else re.split(r"(?<=[.!?])\s+", body)[:4]:
            m = LEVEL.search(s)
            if m: lvl = 0 if GROWS.search(s[:m.start()]) or (GROWS.search(s) and not re.search(r"\bgains?\b|\bcan\b|\bmay\b|\blearns?\b|\bmust\b|\bbecomes?\b", s)) else int(m[1]); break
        if not lvl:
            at_ = [feats[key(x)][1] for m in re.finditer(r"\b(?:replaces|alters|modifies) (.*?)(?:[.;]|$)", body) for x in re.split(r",\s*(?:and )?| and (?:replaces )?", m[1]) if key(x) in feats and key(x) not in GENERAL]
            lvl = min(at_) if at_ else 1
        out.append([n, lvl])
    return out
# The features a player picks from a list, as the class tables name them (bonus feats included)
PICKS = ["discovery", "cruelty", "mercy", "arcanist exploit", "rage power", "investigator talent", "magus arcana", "mesmerist trick", "bold stare", "ninja trick", "rogue talent", "slayer talent", "major hex", "grand hex", "hex",
         "revelation", "utility wild talent", "infusion", "vigilante talent", "social talent", "vigilante specialization", "ki power", "style strike", "phrenic amplification", "focus power", "implement", "expanded element",
         "divine bond", "fiendish boon", "domain", "order", "oracle's curse", "psychic discipline", "shifter aspect", "phantom", "spirit", "bloodline", "versatile performance", "favored enemy", "favored terrain",
         "combat style feat", "teamwork feat", "bloodline feat", "bonus feat"]
# Picks an archetype can take away as a whole ("This replaces mercy"), by class; "domain" is a cleric's choice of two, so only the inquisitor's
WHOLE = {"antipaladin": {"cruelty", "fiendish boon"}, "bloodrager": {"bloodline"}, "cavalier": {"order", "bonus feat"}, "inquisitor": {"domain", "teamwork feat"}, "magus": {"bonus feat"}, "wizard": {"bonus feat"}, "kineticist": {"expanded element", "infusion"}, "mesmerist": {"bold stare"},
         "occultist": {"implement"}, "oracle": {"oracle's curse"}, "paladin": {"mercy", "divine bond"}, "psychic": {"psychic discipline"}, "ranger": {"combat style feat"}, "shaman": {"spirit"}, "shifter": {"shifter aspect"},
         "spiritualist": {"phantom"}, "vigilante": {"vigilante specialization"}, "witch": {"hex", "major hex", "grand hex"}}
WORDS = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "eighth": 8, "tenth": 10}
NTH = r"(?:\d+ ?(?:st|nd|rd|th)|" + "|".join(WORDS) + ")"
# also "2nd-, 8th-, and 14th-level", "at 1st level and at 6th level"
NTHS = NTH + r"(?:[- ]?level)?(?:-?(?:, | and |, and | or )(?:at )?" + NTH + r"(?:[- ]?level)?)*"
STEP = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6}
def plural(n): return "(?:fighter|bonus (?:fighter )?(?:combat )?)(?: |(?<= ))feats?" if n == "bonus feat" else "bloodline (?:bonus )?feats?" if n == "bloodline feat" else "magus arcanas?" if n == "magus arcana" else n[:-1] + "(?:y|ies)" if n.endswith("y") else n + "(?:es)?" if n.endswith("x") else n + "s?"
PICK_NAME = "|".join(plural(n) for n in sorted(PICKS, key=len, reverse=True))
COUNTED = {"favored enemy": [1, 5, 10, 15, 20], "favored terrain": [3, 8, 13, 18]}  # "second favored enemy" names the pick, not a level
# "4th-level discovery", "discoveries gained at 6th and 10th levels", "hex that she would normally gain at 2nd level"
PICK_AT = (r"(?:\b(?P<before>" + NTHS + r") )?(?P<other>wandering |mystery |bonus spell )?(?:CLASS )?\b(?P<name>" + PICK_NAME + r")\b(?: class features?)?,? ?(?:(?:that|which) [^,.;]{0,45}? (?=normally|would|gain|receive)|(?:an? |the |to )?[\w' -]{3,25} (?=normally|would|gain|receive))?(?:would )?(?:(?:normally|otherwise|ordinarily) )?"
                     r"(?:gain(?:s|ed)?|granted|receiv(?:es|ed|e)|selected|chosen|earned|acquired)?(?: to \w+)?(?: normally)? ?(?:(?:at|for reaching) (?:the )?(?P<at>" + NTHS + r")(?: levels?)?)?")
def nums(s): return [int(re.match(r"\d+", w)[0]) if w[0].isdigit() else WORDS[w] for w in re.findall(NTH, s or "")]
def picks_lost(rec, text):
    """{ pick: 0 (all of them) or [class levels] }: the picks an archetype's text takes away. "Alters" takes nothing away."""
    out, whole = {}, WHOLE.get(rec["n"].lower(), ())
    pick_at = re.compile(PICK_AT.replace("CLASS", rec["n"].lower())); clean = text.lower().replace("\u2019", "'").replace("\u2013", "-").replace("thlevel", "th-level")
    for s in re.split(r"(?<=[.;])\s+|\n+", clean):
        for m in re.finditer(r"\breplac(?:es|ing|e(?= (?:the|mercy|merc|all)\b))\b (.*?)(?:[.;]|\balters\b|\bmodifies\b|$)", s):
            for p in pick_at.finditer(m[1]):
                name = next(n for n in PICKS if re.fullmatch(plural(n), p["name"])); at = nums(p["at"])
                if "level" in (p["before"] or ""): at += nums(p["before"])
                elif name in COUNTED: at += [COUNTED[name][i - 1] for i in nums(p["before"]) if i <= len(COUNTED[name])]
                if at and not p["other"] and out.get(name) != 0: out[name] = sorted(set(out.get(name) or []) | set(at))
                step = re.match(r"\s*and every (\w+) levels? thereafter", m[1][p.end():])  # "at 4th level and every four levels thereafter"
                if step and at and out.get(name) != 0: out[name] = sorted(set(out[name]) | set(range(at[0], 21, STEP.get(step[1]) or int(re.sub(r"\D", "", step[1]) or 20))))
                on = re.match(r"\s*from (\d+)\w\w level on", m[1][p.end():])  # "hexes from 2nd level on"
                if on and out.get(name) != 0: out[name] = sorted(set(out.get(name) or []) | set(range(int(on[1]), 21)))
            for x in re.split(r",\s*(?:and |or )?| and | or ", m[1]):
                x = re.sub(r"^(?:all )?(?:the |his |her |their |an? )?(?:standard |normal )?(?:" + rec["n"].lower() + "'s )?(?:standard |normal |bonus (?=teamwork))?|(?: class)?(?: abilit(?:y|ies)| features?)?$", "", x.strip())
                for name in whole:
                    if re.fullmatch(plural(name), x): out[name] = 0
        # "At 8th, 14th, and 20th levels, in place of a rage power she gains another favored enemy"
        for m in re.finditer(r"\bat (" + NTHS + r") levels?, in place of an? (" + PICK_NAME + r")\b,? (?!\w+ (?:can|may|could)\b)", s):
            name = next(n for n in PICKS if re.fullmatch(plural(n), m[2]))
            if out.get(name) != 0: out[name] = sorted(set(out.get(name) or []) | set(nums(m[1])))
        # "doesn't gain mercies at 6th, 12th, and 18th levels", "does not gain additional favored terrains"
        for m in re.finditer(r"(?<!companion )\b(?:doesn't|does not|don't|do not) (?:gain|receive|get) (.*?)(?:[.;]|, though|, and h?s?he |$)", s):
            for p in pick_at.finditer(m[1]):
                name = next(n for n in PICKS if re.fullmatch(plural(n), p["name"])); at = nums(p["at"])
                if name in COUNTED and re.search(r"\badditional " + p["name"], m[1]): at = at or COUNTED[name][1:]
                if at and not p["other"] and out.get(name) != 0: out[name] = sorted(set(out.get(name) or []) | set(at))
    for name in ("major hex", "grand hex"):  # not picks of their own: from 10th and 18th level a hex may be one
        if out.get(name): out["hex"] = sorted(set(out.get("hex") or []) | set(out.pop(name)))
    row = lambda at: str((rec.get("prog") or [])[at - 1][5]).lower().replace("\u2019", "'") if at <= len(rec.get("prog") or []) else ""
    for a, b in (("social talent", "vigilante talent"), ("vigilante talent", "social talent")):  # "the social talent gained at 2nd level": the talent of that level is the other kind
        for at in [x for x in out.get(a) or [] if not re.search(plural(a), row(x)) and re.search(plural(b), row(x))]:
            if out.get(b) != 0: out[b] = sorted(set(out.get(b) or []) | {at})
    for name in [k for k, at in out.items() if at]:  # a level where the class table has no such pick is a slip in the book
        out[name] = [at for at in out[name] if re.search(plural(name), row(at))]
        if not out[name]: del out[name]
    if out.get("shifter aspect") == 0: out.update({n + " aspect": 0 for n in ("second", "third", "fourth")})
    return out
