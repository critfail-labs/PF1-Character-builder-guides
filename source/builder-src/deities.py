"""Every deity of the official books, without its name: domains, favored weapon, obedience and boons (paizo-extra/deities.json).

builder-ref has only the twenty core deities. The file is made by tools/import_deities.py, which describes its records; to
add a deity, add a record by hand (key: fingerprint of its name). Used by src/66-deities.js and src/66-obedience.js.
No deity is named: n describes it ("LN god: Earth, Law, Nobility, Protection, Travel (light crossbow)"), and key holds the
fingerprint of its name, which is enough to recognise a name in an older character or in a feat's requirement.
Deities that would read the same are one entry with all their fingerprints, and with all their obediences.
"""
import json, os

ALIGN = ["LG", "NG", "CG", "LN", "N", "CN", "LE", "NE", "CE", "Unaligned"]
NEXT = "\n=== \n"  # between the obediences of deities that read the same


def fingerprint(name):
    """FNV-1a (32 bits) of the name in lower case, in hex; godKey() in src/66-deities.js is the same function."""
    h = 0x811C9DC5
    for ch in name.strip().lower():
        h = (h ^ ord(ch)) * 0x01000193 & 0xFFFFFFFF
    return format(h, "x")


def label(align, dom, weapon):
    return f"{align} god: {', '.join(dom)}" + (f" ({weapon})" if weapon else "")


def nameless(gods):
    """Turns records with a name ({ n, align, dom, sub, more, weapon, text, core }) into entries without one: by alignment,
    the core deities first."""
    out, core = {}, set()
    for g in gods:
        n = label(g["align"], g["dom"], g["weapon"])
        e = out.setdefault(n, {"n": n, "key": [], "align": g["align"], "dom": g["dom"], "sub": [], "more": [], "weapon": g["weapon"], "text": ""})
        e["key"] = list(dict.fromkeys(e["key"] + [fingerprint(g["n"])]))
        for k in ("sub", "more"): e[k] = sorted(set(e[k]) | set(g[k]))
        if g["text"]: e["text"] += (NEXT if e["text"] else "") + g["text"]
        if g["core"]: core.add(n)
    for e in out.values():
        for k in ("more", "weapon", "text"):
            if not e[k]: del e[k]
    return sorted(out.values(), key=lambda e: (ALIGN.index(e["align"]), e["n"] not in core, e["n"]))


def deities(folder):
    return json.load(open(os.path.join(folder, "deities.json"), encoding="utf-8"))
