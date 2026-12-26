"""Makes paizo-extra/technology.json from saved EquipmentTech...Display pages (see nethys_page.py): the Technology Guide's gear.
Result: { "equipment": [records shaped like D.equipment], "items": [records shaped like D.items: cybertech and artifacts] }.
A page that covers several marks, colors or grades is saved once for each; every one becomes an entry with its own price.
Run: python3 -I tools/import_technology.py <folder of saved pages> <list: file name, tab, page address> <output.json>"""
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nethys_page import lines

GROUP = {"Light": "armor-light", "Medium": "armor-medium", "Heavy": "armor-heavy", "Shield": "armor-shield"}
ENERGY = {"E": "electricity", "F": "fire", "C": "cold", "B and E (special)": "B and electricity", "B and F": "B and fire", "E and F": "electricity and fire", "Force": "force", "Sonic": "sonic", "Special": "—", "Varies": "—"}
FX = {  # what an item always adds (src/20-effects.js); the conditional ones end in their condition
    "Biofilter": "saves competence +4 vs disease and poison", "Cybernetic Arm": "cmd +5 vs disarm", "Cybernetic Ears": "skill:Perception circumstance +2; saves resistance +4 vs sonic effects",
    "Cybernetic Eyes": "skill:Perception circumstance +2; saves resistance +4 vs blindness and visual effects", "Cybernetic Legs": "speed +10; cmd +5 vs trip; skill:Acrobatics circumstance +5",
    **{f"{n} (Mark {'I' * k})": f"{a} enhancement +{2 * k}" for n, a in (("Cyberfiber Muscles", "Str"), ("Wirejack Tendons", "Dex"), ("Thoracic Nanite Chamber", "Con")) for k in (1, 2, 3)},
    **{f"Dermal Plating (Mark {m})": f"ac natural +{k + 1}" for k, m in enumerate(("I", "II", "III", "IV", "V"))},
    "Veemod (black)": "skill:Perception competence +2", "Veemod (white)": "skill:Perception competence +5", "Veemod (green)": "skill:Perception competence +10",
    "Veemod (brown)": "saves circumstance +1 vs bright light that dazzles or blinds",
    "Veemod (red)": "sense:darkvision =60", "Filter mask": "saves resistance +3 vs airborne toxins and diseases", "Magboots": "skill:Climb circumstance +10 on metal surfaces",
    "Inertial dampening belt": "cmd +4 vs bull rush, reposition and trip", "Proximity helmet": "skill:Perception competence +5 to notice moving targets within 60 feet",
    "Chameleon suit": "skill:Stealth competence +10", "Neraplast armor": "skill:Stealth competence +3", "Inssuit": "resist:acid =5; resist:cold =5; resist:electricity =5",
    "Powered Armor": "AC armor +10; maxdex =4; acp =-2; speed enhancement +10; Str enhancement +6; Dex enhancement +6",
}
AC = {"Gravity suit": "+5"}  # "varies": its bonus while powered


def variant(value, which):
    """'2 (Mark I), 4 (Mark II)' for 'Mark II' -> '4'; a value without variants stays as it is."""
    for v, w in re.findall(r"([^()]+?) \(([^)]*)\)", value) if which else []:
        if w.lower() == which.lower(): return v.lstrip(", ")
    return value


def record(path, page):
    L = lines(path); kind = re.match(r"EquipmentTech(\w+?)Display", page).group(1); name = urllib.parse.unquote(page.split("=", 1)[1])
    m = re.match(r"^(.*?) \((.*)\)$", name); which = m.group(2) if m else ""
    if kind == "Artifacts": which = ""
    head = " ; ".join(L[1:next((i for i, l in enumerate(L) if l == "Description"), len(L))])
    get = lambda key: (lambda m: variant(m.group(1).strip(), which) if m else "")(re.search(rf"(?:^|; ?){key} (.*?)(?=\s*;\s*|$)", head))
    body = [l.rstrip(" |") if l.endswith("|") and l.count("|") == 1 else l for l in L[1:]]
    r = {"n": name, "u": "https://www.aonprd.com/" + page.replace(" ", "%20"), "tags": ["technology"], "text": "\n".join(body).replace("\nDescription\n", "\n\n").replace("\nConstruction\n", "\n\nConstruction: ").replace("\nStatistics\n", "\n")}
    price = get("Cost") or get("Price"); wt = get("Weight")
    if re.match(r"[\d,]+ gp", price): r["gp"], r["cost"] = float(re.match(r"[\d,]+", price).group(0).replace(",", "")), price
    if wt and wt != "—": r["wt"] = wt
    if kind == "Weapons":
        use, hand = re.match(r"(light|one-handed|two-handed) (melee|ranged)", get("Type")).groups()[::-1]; prof = get("Proficiency")
        r["cat"] = {"light": "Light", "one-handed": "One-Handed", "two-handed": "Two-Handed"}[hand]
        r["prof"] = prof.split(" ")[0].capitalize()
        r["g"] = "weapons-firearm" if "firearms" in prof else "weapons-heavy" if "heavy" in prof else "weapons-" + prof.split(" ")[0]
        dmg = re.search(r"Damage (.*?); Damage Type (.*?); Critical (\S+)", head); r["dmg"], r["crit"] = dmg.group(1), dmg.group(3)
        r["type"] = ENERGY.get(dmg.group(2), dmg.group(2)); rng = get("Range")
        if rng not in ("—", ""): r["rng"] = rng
        spec = (re.search(r"Special ([^;]*?)$", head) or [0, ""])[1].strip().rstrip(" |")
        if spec and spec != "—": r["spec"] = spec
    elif kind == "Armor":
        r["g"] = GROUP[get("Type")] if name != "Heavy weapon harness" else "armor-mod"
        r["ac"] = AC.get(name) or ("+1" if name.startswith("Scatterlight") else re.match(r"[+\d]+", get("Armor Bonus")).group(0))  # the suits' color only raises touch AC against rays
        r["maxdex"], r["acp"], r["asf"] = get("Max Dex Bonus"), get("Armor Check Penalty"), get("Arcane Spell Failure Chance")
    elif kind in ("Cybertech", "Artifacts"):
        r["g"] = "cybertech" if kind == "Cybertech" else "artifacts-" + ("a-r" if name[0] <= "R" else "s-z")
        r["slot"] = ("cybertech " if kind == "Cybertech" else "") + (get("Slot") or "none")
        if kind == "Cybertech":
            imp = re.search(r"\d+", get("Implantation") or (re.search(r"Implantation (\d+)", head) or [""])[0]); r["imp"] = int(imp.group(0)) if imp else 0
        else: r["kind"] = "artifact"
        if "cost" in r: r["price"] = r.pop("cost")
    else:
        r["g"] = "gear-pharmaceuticals" if kind.startswith("Pharma") else "gear-technology"
        slot = get("Slot")
        if slot and slot != "none": r["slot"] = slot
    if name in FX: r["fx"] = FX[name]
    return r


if __name__ == "__main__":
    out = {"equipment": [], "items": []}
    for row in open(sys.argv[2], encoding="utf-8"):
        f, page = row.rstrip("\n").split("\t"); r = record(os.path.join(sys.argv[1], f), page)
        out["items" if r["g"].startswith(("cyber", "artifacts")) else "equipment"].append(r)
    for k in out: out[k].sort(key=lambda r: r["n"].lower())
    json.dump(out, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print({k: len(v) for k, v in out.items()})
