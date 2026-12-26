"""Class skills read from rules text: a class's own list, and what an archetype adds and drops. Used by build_data.py.
Names come out as the page knows them: "Knowledge (local)", or just "Knowledge", "Craft", "Perform", "Profession" when
every kind counts. 3.5-era skills become their MathFinder successors (Hide -> Stealth); ones without a successor go."""
import re
OLD = {"Balance": "Acrobatics", "Tumble": "Acrobatics", "Jump": "Acrobatics", "Hide": "Stealth", "Move Silently": "Stealth", "Listen": "Perception", "Spot": "Perception", "Search": "Perception",
       "Open Lock": "Disable Device", "Gather Information": "Diplomacy", "Speak Language": "Linguistics", "Concentration": None, "Use Rope": None, "Handle Animals": "Handle Animal"}
KINDS = "Knowledge|Craft|Perform|Profession"
EVERY = re.compile(r"^(all|any|each|every)\b|taken individually", re.I)
class SkillReader:
    def __init__(self, skills):
        names = sorted({s.split(" (")[0] for s in skills} | set(OLD), key=len, reverse=True)
        self.know = {re.search(r"\((.*)\)", s)[1] for s in skills if s.startswith("Knowledge (")}
        self.rx = re.compile(r"\b(?:(all|any) )?(" + "|".join(map(re.escape, names)) + r")\b(?: skills?)?(?: \(([^)]*)\))?")
    def found(self, text):
        """[(position, name)] of every skill named in the text."""
        out = []
        for m in self.rx.finditer(text):
            n, kinds = OLD.get(m[2], m[2]), m[3] or ""
            if n is None: continue
            if not re.fullmatch(KINDS, n) or not kinds or re.fullmatch(r"Str|Dex|Con|Int|Wis|Cha", kinds) or EVERY.search(kinds): out.append((m.start(), n)); continue
            for k in re.split(r",\s*(?:and\s+|or\s+)?|\s+and\s+", kinds):
                k = re.sub(r"^the ", "", k.strip().lower())
                if k == "royalty" or (n == "Knowledge" and k not in self.know): continue
                out.append((m.start(), f"{n} ({k})"))
        return out
    def class_list(self, text):
        """The class's own list ("The bard's class skills are ..."), in order; [] when the text has none."""
        m = re.search(r"class skills are (.+)", re.sub(r"\n+(?!Skill Points|Class Features|Hit Di)", " ", text))
        if not m: return []
        return list(dict.fromkeys(n for _, n in self.found(re.split(r"\.\.? (?=[A-Z])|\. In addition", m[1])[0])))
    # what a word before a skill's name says about it
    SAYS = re.compile(r"(?P<drop>\bbut not\b|instead of|in place of|rather than|\bremoves?\b|\b(?:do|does|did)(?: not|n[\u2019']t) (?:gain|receive|have|get)|\bloses?\b|[Ee]liminate|replacements? for|(?:These|this|that|which) replaces?|\breplacing\b)"
                      r"|(?P<skip>bonus (?:on|to|equal)|checks? (?:with|to)|\bskills? checks?|skill ranks?|\bfeat\b|\b[Cc]hoose)|(?P<add>\badds?\b|\bgains?\b|\breceives?\b|\btreats?\b|\bhas\b|\bhave\b|\bconsiders?\b|\binstead,|; instead)")
    OTHERS = re.compile(r"homunculus|companion|familiar|eidolon|phantom(?! thief)|\bmount\b|if she already|bloodline\b|(?<!as )\bif (?!any)|chooses? (?:one|two|any)|of (?:his|her) choice|instead of the (?:normal|standard)", re.I)
    def archetype(self, text):
        """{"add": [...], "drop": [...], "set": [...], "lvl": n} from an archetype's text; None when its class skills stay."""
        add, drop, own, lvl = [], [], None, 0
        text = re.sub(r"\n(?=to (?:his|her|the) )", " ", re.sub(r"(?<=[a-z])\.(?=[A-Z])", ". ", text))
        text = text.replace("All Intelligence-based skills are class", "Appraise, Craft, Knowledge, Linguistics, and Spellcraft are class")
        for line in text.split("\n"):
            if not re.search(r"class skill", line): continue
            m = re.search(r"class skills are (?!as\b)(.+)", line)
            if m and re.match(r"(?:Class )?Skills?: (?:The|An?) [^.]*class skills are", line): own = self.class_list(line); continue
            for s in re.split(r"(?<=[.])\s+(?=[A-Z])", line):
                if not re.search(r"class skill", s) and not (re.match(r"(?:Class )?Skills?:", line) and re.search(r"[Rr]eplace|remove|not gain", s)): continue
                if self.OTHERS.search(s): continue
                says = [(m.start(), m.lastgroup) for m in self.SAYS.finditer(s)]
                none = re.search(r"\b(?:is|are) not class skills?", s); got = False
                for at, n in self.found(re.sub(r"^((?:Class )?Skills?):", lambda m: " " * len(m[0]), s)):
                    if none and at < none.start(): kind = "drop"
                    else: kind = next((k for p, k in reversed(says) if p < at), "add")
                    if kind == "add" and not re.search(r"class skill", s): continue
                    if kind == "skip": continue
                    got = True; L = add if kind == "add" else drop
                    if n not in L: L.append(n)
                x = re.search(r"\b[Aa]t (\d+)(?:st|nd|rd|th) level", s)
                if got and x: lvl = max(lvl, int(x[1]))
        out = {k: v for k, v in (("set", own), ("add", [x for x in add if x not in drop]), ("drop", [x for x in drop if x not in add])) if v}
        if out and lvl > 1: out["lvl"] = lvl
        return out or None
