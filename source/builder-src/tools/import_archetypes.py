"""Makes paizo-extra/archetypes.json from saved ArchetypeDisplay pages (see nethys_page.py): the archetypes builder-ref lacks.

python3 -I tools/import_archetypes.py <folder of saved pages> paizo-extra/archetypes.json
{ archetypes: [{ n, cls, abil, repl, mod, u, book, text }], options: [{ n, grp, u, book, text }] }. repl and mod name the class
features as the class table does; TAKES gives them where the page's wording isn't enough."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nethys_page import lines

CLS = "Summoner (Unchained)"
SM = ["summon monster %s" % r for r in "i ii iii iv v vi vii viii ix".split()]
TAKES = {
    "Construct Caller": (SM, ["eidolon"]),
    "Devil Binder": (SM + ["bond senses", "shield ally", "maker's call", "transposition", "greater shield ally", "merge forms", "twin eidolon"], ["alignment", "eidolon"]),
    "Devil Impostor": (["bond senses", "shield ally", "greater shield ally", "transposition"], ["class skills", "eidolon", "summon monster"]),
    "Fey Caller": ([], ["class skills", "eidolon", "summon monster"]),
    "Soulbound Summoner": (SM + ["gate"], ["eidolon", "life link"]),
}


def archetype(path):
    L = lines(path); at = next(i for i, l in enumerate(L) if l.startswith("Source ")); n = L[at - 1]
    body = [l.strip(" |") for l in L[at:] if l.strip(" |")]
    sub = body.index("Fey") if n == "Fey Caller" else len(body)  # its subtype is an option of its own
    ability = re.compile(r"^([A-Z][\w\u2019' ]{2,40}?)(?: \((?:Ex|Su|Sp|,| |or)+\))?: ")
    rec = {"n": n, "cls": CLS.lower(), "abil": [re.match(r"[^:]+", l)[0] for l in body[:sub] if ability.match(l) and not l.startswith("Alignment")], "repl": TAKES[n][0], "mod": TAKES[n][1],
           "u": "https://www.aonprd.com/ArchetypeDisplay.aspx?FixedName=Summoner%20(Unchained)%20" + n.replace(" ", "%20"), "book": re.sub(r"^Source | pg\. .*$", "", body[0]), "exact": 1, "text": "\n\n".join([body[0] + "\n" + body[1]] + body[2:sub])}
    option = {"n": "Fey", "grp": "eidolon-unchained-subtypes", "u": rec["u"], "book": rec["book"], "holds": True,
              "text": "\n\n".join([body[0] + "\n" + " ".join(body[sub + 1:sub + 3])] + [re.sub(r"^(Alignment|Base Form|Base Evolutions) ?", r"\1: ", l) for l in body[sub + 3:]])} if sub < len(body) else None
    return rec, option


if __name__ == "__main__":
    got = [archetype(os.path.join(sys.argv[1], f"ArchetypeDisplay_aspx_FixedName_Summoner__Unchained__{n.replace(' ', '_')}.html")) for n in TAKES]
    json.dump({"archetypes": [a for a, _ in got], "options": [o for _, o in got if o]}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(len(got), "archetypes")
