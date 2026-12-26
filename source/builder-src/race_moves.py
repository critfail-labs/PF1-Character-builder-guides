"""Speeds and class skills read from a racial trait's rules text. Used by build_data.py.
speeds() gives {"swim": 30, "fly": 60, "man": "average", "land": 20, "lose": ["climb"]}: only what the trait states.
A standard trait's land speed is the race's own (races[].speed), so "land" is kept for alternate traits only."""
import re
MODES = r"(climb|swim|burrow|fly)"
MAN = r"(?:[ ,(]+(?:with )?(clumsy|poor|average|good|perfect)\b)?"
STATED = re.compile(MODES + r" speed (?:of|is|to) (?:only )?(\d+) feet" + MAN, re.I)
FOOT = re.compile(r"(\d+)-foot " + MODES + r" speed", re.I)
LOST = re.compile(r"(?:\blose their|\bhave no|\breplaces the [\w\u2019']+) " + MODES + r" speed", re.I)
LAND = re.compile(r"(?:base(?: land| move)?|land) speed (?:of|at) (?:only )?(\d+) feet|base speed of [\w -]+ is reduced to (\d+) feet", re.I)
def speeds(text, kind):
    text, out = re.sub(r"\s+", " ", text), {}
    for m in STATED.finditer(text):
        out[m[1].lower()] = int(m[2])
        if m[1].lower() == "fly": out["man"] = (m[3] or "average").lower()
    for m in FOOT.finditer(text): out[m[2].lower()] = int(m[1])
    lost = [m[1].lower() for m in LOST.finditer(text)]
    if lost: out["lose"] = lost
    m = LAND.search(text)
    if m and kind == "alternate": out["land"] = int(m[1] or m[2])
    return out
# Wordings the class-skill reader can't follow (the skill is named before "it is always a class skill").
SAID = {("Halfling", "Polyglot"): ["Linguistics"], ("Halfling", "Ingratiating"): ["Perform"], ("Halfling", "Shiftless"): ["Sleight of Hand"], ("Hobgoblin", "Authoritative"): ["Diplomacy", "Intimidate"],
        ("Human", "Piety"): ["Knowledge (religion)"], ("Human", "Aquatic Ancestry"): ["Swim"], ("Human", "Heart of the Sea"): ["Profession (sailor)", "Swim"],
        ("Human", "Practiced Hunter"): ["Stealth", "Survival"], ("Wyvaran", "Greed"): ["Appraise"], ("Wyvaran", "Vestigal Wings"): [],
        ("Catfolk", "Curiosity"): ["Knowledge (history)", "Knowledge (local)"], ("Dwarf", "Wanderer"): ["Climb", "Swim"], ("Dwarf", "Iron Citizen"): ["Diplomacy"],
        ("Elf", "Fey Wisdom"): ["Knowledge (nature)"], ("Strix", "Dayguard"): ["Perception"]}
CHOICE = re.compile(r"\bchoose|selected skills|with that skill|Those Knowledge skills|may choose", re.I)
def class_skills(race, name, text, reader):
    """Skills the trait always makes class skills; [] when the player chooses them."""
    if (race, name) in SAID: return SAID[race, name]
    if "class skill" not in text or CHOICE.search(text): return []
    return (reader.archetype(text) or {}).get("add", [])
