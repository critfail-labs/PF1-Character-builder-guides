"""Paladin oaths (Ultimate Magic, Hidden Middle Sea Combat, Divine Anthology) as archetype records. Used by build_data.py.
An oath changes the class the way an archetype does ("because they both replace the aura of courage class feature"), and a
paladin may hold several as long as they don't touch the same feature. As archetypes they get the builder's checks on
clashing features, the crossed-out class features and the rules window without code of their own. Their spells are rows of
ARCH_SPELLS (src/14-archetype-spells.js), their numbers rows of ARCH_BONUS (src/33-archetype-bonuses.js)."""
import re
# Features the "Replaces" column names that the oath's own text says are only altered
ALTERS = {"Oath of the Hidden Crusader Land Crusade": ["divine bond"], "Oath of the Skyseeker": ["smite evil", "divine bond"], "Oath of the People's Council": ["class skills", "holy champion"], "Oath against the Wyrm": ["divine bond"],
          "Oath of Charity": ["lay on hands"], "Oath against Chaos": ["smite evil"]}  # "otherwise works like": the uses per day stay
# "This oath is identical to the oath against ... except as noted here"
SAME_AS = {"Oath against the Hidden Whispering Cult": "Oath against Undeath", "Oath of the Hidden Crusader Land Crusade": "Oath against Fiends"}
MERCY = re.compile(r"(\d+)\w\w-level mercy")
def oaths(records, overview):
    """records: the paladin-oaths class options [{n, src, u, text}]; overview: the text of the "Paladin Oaths" entry with the Replaces table."""
    table = {n: [x.strip().lower() for x in re.split(r"[;,]", repl)] for n, repl in re.findall(r"^\| (Oath [^|]+?) \| ([^|]+?) \|", overview, re.M)}
    text = {r["n"]: r["text"] for r in records}
    out = []
    for r in records:
        n, alters = r["n"], ALTERS.get(r["n"], [])
        lost = [x for x in table[n] if x not in alters and not MERCY.match(x)]
        less = [int(m.group(1)) for m in map(MERCY.match, table[n]) if m]
        body = r["text"]
        if n in SAME_AS: body += f"\n\n{SAME_AS[n]} (for everything not noted above)\n" + text[SAME_AS[n]]
        a = {"n": n, "cls": "paladin", "src": r.get("src"), "u": r.get("u"), "repl": lost, "oath": 1}
        if alters: a["mod"] = alters
        if less: a["less"] = {"mercy": less}
        out.append((a, body))
    assert set(table) == set(text), set(table) ^ set(text)
    return out
