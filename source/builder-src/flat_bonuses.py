"""Flat, always-on bonuses read from rules text, written in the page's effect mini-format ("skill:Stealth racial +4").
Used by build_data.py for racial traits, skill feats and magic items. A bonus that depends on something ("against
traps", "while raging", "once per day") is left out: it stays a note in the rules text. Item texts are read more loosely
than trait texts, because their other sentences are full of activation words; ITEM_NOT holds the ones read wrongly
(reviewed by hand, 2026-12-22) and ITEM_FX the ones whose wording the reader can't handle."""
import re
TYPES = "racial|competence|insight|luck|morale|enhancement|resistance|deflection|dodge|natural armor|natural|armor|shield|sacred|profane|circumstance|trait|inherent|alchemical|untyped"
# words that make a bonus depend on something: such a sentence stays a note
COND = re.compile(r"\b(when|whenever|while|if|unless|until|against|versus|vs\.|made (?:to|by|with|when|against)|as long as|so long as|during|for (?:\d+|one|an?|the next) (?:round|minute|hour|day|turn)|for the (?:next|duration)|per day|/day|once|can|may|chooses?|chosen|choice|choose|each time|every|command|activat\w+|after|before|attempts?|instead|allies|ally|opponents?|target|companion|familiar|mount|steed|any one|one (?:skill|other)|single|specific|except|only|at night|dim light|darkness|underground|forests?|marsh\w*|swimming|using|used|with the (?:sword|weapon|bow)|to (?:avoid|resist|escape|identify|overcome|notice|appear|determine|influence|locate|find|break|confirm|hide|conceal|pick|open|move|negate|remove|stabilize|craft|create|hear|see|spot|gather|convince|climb|feint|demoralize|jump|disguise|concentrate|cast|cover|follow|track|treat|recall|perform|make|handle|calm|control|intimidate|sleight|steal|detect|disable|balance|learn|understand|decipher|interpret|swim|fly|ride|heal|know|act)|in combat|on the ground|also (?:gain|grant)s? .* \d+ (?:round|minute)|from the|of that type|with (?:reptiles|rodents|animals|undead|creatures|members)|related to|involving|dealing with|regarding|concerning|relating|checks (?:in|of|for|to|with|by|made|about)|class features?|other (?:than|creatures?)|next|temporary|slotted|resonant)\b", re.I)
LEAD = re.compile(r"\b(when|whenever|while|if|unless|until|as long as|so long as|during|once|twice|per day|/day|activat\w+|command|allies|ally|companion|familiar|mount|steed|each time|every|for \d+ (?:round|minute|hour)s?|temporar\w+|charge|transform\w*|slotted|resonant|creatures? (?:hit|struck|within|affected)|target|sacrific\w+|expend\w*|spend\w*|attuned|anytime|any time|in its|in this|functions as|duration|rounds?|minutes?|bearing the mark|master|form of|assum\w+)\b", re.I)
WORN = re.compile(r"\b(?:when|while|if|as long as (?:it is|they are)?|so long as) ?(?:it is |they are )?(?:worn|wearing|wrapped|fastened|the wearer has|carried|held|holding|clad)[^,]*,?", re.I)
ITEM_NOT = {"Adamantine Battleaxe", "Adamantine Dagger", "Cold Iron Masterwork Longsword", "Bloatstrike Tail", "Mace of Terror", "Runeforged", "Wavecutter", "Hidden Name 287 Edge",
            "Penitent's Robes", "Ring of the Beast", "Ioun Gauntlet", "Talons of Leng", "Mask of Giants (Greater)", "Mask of Giants (Lesser)", "Veil of Fleeting Glances",
            "Amulet of the Blooded", "Choker of the Rough Beast", "Cloak of Flash and Shadow", "Cloak of the Manta Ray", "Halo of Inner Calm", "Flowing Fortress Armor", "Bloody Mantis", "Boots of Striding and Springing"}
ITEM_FX = {"Stone of Good Luck (Luckstone)": "saves luck +1; skills luck +1", "Robe of the Archmagi": "AC armor +5; saves resistance +4",
           "Ring of Climbing (improved)": "skill:Climb competence +10", "Ring of Swimming (improved)": "skill:Swim competence +10",
           "Orange Prism (Normal) Ioun Stone": "cl +1", "Orange Prism (Flawed) Ioun Stone": "cl +1",
           "Cloak of Elvenkind": "skill:Stealth competence +5", "Goggles of Minute Seeing": "skill:Disable Device competence +5",
           "Mossy Disk (Flawed) Ioun Stone": "Con -2",
           "Pale Green Prism (Normal) Ioun Stone": "attack competence +1; saves competence +1; skills competence +1",
           "Pale Green Prism (Flawed) Ioun Stone": "attack morale +1; saves morale +1; skills morale +1"}
ABIL = "strength|dexterity|constitution|intelligence|wisdom|charisma"
class Flat:
    def __init__(self, skills): self.skills = {s.lower(): s for s in skills}
    def item(self, name, slot, group, text):
        """The effect string of a magic item, '' when it has no flat bonus or isn't worn (rods, dusts, qualities...)."""
        if name in ITEM_FX: return ITEM_FX[name]
        if name in ITEM_NOT or "quality" in (slot or "") or (slot in (None, "none") and not re.search("ioun|weapons", group or "")): return ""
        text = re.sub(r"\s+", " ", text); text = re.split(r" Requirements | Construction | \(?Resonan", text)[0]
        text = re.sub(r"^Source.*?Weight\s+(?:\u2014|[^ .]+(?: lbs?\.)?)\s", "", text)
        return self.of(text, True)
    def skill_list(self, text):
        text = re.sub(r"\b(all|skill|checks?|any|both|her|his|their|the wearer'?s?)\b", " ", text); out = []
        for p in re.split(r",\s*(?:and\s+)?|\s+and\s+", text):
            p = re.sub(r"\s+", " ", p).strip().lower()
            if not p: continue
            m = re.fullmatch(r"(craft|perform|profession|knowledge) \(([a-z ]+)\)", p)
            if p in self.skills: out.append(self.skills[p])
            elif p == "knowledge": out.append("Knowledge")
            elif m: out.append(m[1].capitalize() + " (" + m[2] + ")")
            else: return None
        return out
    def of(self, text, item=False):
        out, scores = [], {"strength": "Str", "dexterity": "Dex", "constitution": "Con", "intelligence": "Int", "wisdom": "Wis", "charisma": "Cha"}
        for s in re.split(r"(?<=[.;])\s+|\n", re.sub(r"[\u2013\u2212]", "-", text.replace("\u2019", "'"))):
            if not re.search(r"[+-]\d", s): continue
            if not item and COND.search(s): continue
            if item and LEAD.search(WORN.sub("", s)): continue
            for m in re.finditer(r"([+-]\d+) (?:(%s) )?(?:(saving throw) )?(?:bonus|penalty) (?:on|to) (.+?)(?=,? (?:and|but|plus) (?:an? )?[+-]\d|, (?:an? )?[+-]\d|,? (?:and|but) (?:is|has|have|takes?|gains?|grants?|it|she|he|the|always|allows?|provides?|treats?|they|learn)\b| because| due to|, (?:which|as|allowing|granting|making)|[.;:]|$)" % TYPES, s, re.I):
                what0 = re.split(r", and (?!(?:%s)\b)" % "|".join([ABIL] + [x.split(" (")[0].lower() for x in self.skills]), m[4], flags=re.I)
                if len(what0) > 1: m = {1: m[1], 2: m[2], 4: what0[0]}
                if item and COND.search(m[4]): continue
                v, ty, what = m[1], (m[2] or "").lower().replace("natural armor", "natural"), m[4].strip().lower()
                e = lambda t: out.append("%s %s%s" % (t, ty + " " if ty and ty != "untyped" else "", v))
                w = re.sub(r"\b(all|her|his|their|your|its|the wearer's|the)\b", " ", what); w = re.sub(r"\s+", " ", w).strip()
                if re.fullmatch(r"(?:saving throws|saves)", w): e("saves")
                elif re.fullmatch(r"(fortitude|reflex|will)(?: (?:and|,) (fortitude|reflex|will))?(?: (?:saving throws?|saves?))", w):
                    for x in re.findall(r"fortitude|reflex|will", w): e({"fortitude": "fort", "reflex": "ref", "will": "will"}[x])
                elif re.fullmatch(r"initiative(?: checks?| rolls?)?", w): e("init")
                elif re.fullmatch(r"(?:ac|armor class)", w) and ty: e("AC")
                elif re.fullmatch(r"(?:cmb|combat maneuver bonus)", w): e("cmb")
                elif re.fullmatch(r"(?:cmd|combat maneuver defense)", w): e("cmd")
                elif re.fullmatch(r"attack rolls", w): e("attack")
                elif re.fullmatch(r"attack(?: rolls)? and (?:weapon )?damage rolls", w): e("attack"); e("damage")
                elif re.fullmatch(r"(?:skill|ability) checks(?: and (?:skill|ability) checks)?", w):
                    if "skill" in w: e("skills")
                elif re.fullmatch(r"(?:%s)(?:(?:,| and|, and) (?:%s))*(?: scores?)?" % (("|".join(scores),) * 2), w) and (ty == "enhancement" or v[0] == "-"):
                    for x in re.findall("|".join(scores), w): e(scores[x])
                elif re.fullmatch(r"(?:base )?land speed|base speed", w): e("speed")
                elif "check" in w:
                    parts = re.split(r" and (?=initiative)", w); sk = self.skill_list(re.sub(r"initiative", "", w)) if "initiative" in w else self.skill_list(w)
                    if sk is not None:
                        if "initiative" in w: e("init")
                        for x in sk: e("skill:" + x)
            m = re.search(r"(?:\+(\d+)) (?:racial )?natural armor(?: bonus)?(?: to (?:its |their )?(?:ac|armor class))?(?=[ .,;]|$)", s, re.I)
            if m and not any(x.startswith("AC natural") for x in out): out.append("AC natural +" + m[1])
        seen = []; [seen.append(x) for x in out if x not in seen]
        return "; ".join(seen)


# ---------- magic armor with a name of its own ----------
# Celestial Armor is "+3 chainmail" with its own Dexterity limit, check penalty and spell failure. ARMOR_IS holds the
# ones whose text the reader can't handle ("" = no armor bonus of a known kind).
ARMOR_IS = {"Breastplate of the Planes": "+1 breastplate", "Crag Linnorm Plate": "+4 dragonhide full plate", "Dragonhide Plate": "dragonhide full plate",
            "Dwarven Plate": "adamantine full plate", "Elven Chain": "mithral chainmail", "Mithral Shirt": "mithral chain shirt", "Guard of Man": "+2 tower",
            "Spell Ward Tower Shield": "+2 tower", "Living Steel Heavy Shield": "masterwork heavy steel", "Winged Shield": "+3 heavy wooden", "Darkwood Buckler": "darkwood light wooden",
            "Darkwood Shield": "darkwood heavy wooden", "Mithral Heavy Shield": "mithral heavy steel", "Bulette Bulwark": "+3 heavy wooden", "Lens of the Dark Tapestry": "+1 heavy steel",
            "Armor of the Hidden Purity Legion": "+1 lamellar (steel)", "Skyplate Armor": "+1 lamellar (steel)", "Adamantine Breastplate": "adamantine breastplate",
            "Hide of the Dragonrider": "", "Collapsible Tower": "+2 heavy steel", "Elven Vengeance": "+2 mithral chainmail"}
def armor_names(equipment):
    out = {}
    for e in equipment:
        if re.match(r"armor-(light|medium|heavy|shield)$|shield", e.get("g") or ""):
            n = re.sub(r"\s*\(armor.*\)$", "", e["n"].lower())
            for k in (n, " ".join(reversed(n.split(", ")))): out[k] = n
    return out
def named_armor(name, text, names):
    """{"b": "+3 chainmail", and what its text sets itself: "maxdex", "acp", "asf", "cat" (counts as light/medium)} or None."""
    t = re.sub(r"\s+", " ", text); t = re.split(r" Requirements | Construction ", t)[0]
    if name in ARMOR_IS: b = ARMOR_IS[name]
    else:
        m = re.search(r"\+(\d)\*? ((?:[\w'\u2019/-]+(?: \([^)]{1,12}\))? ){0,5}?)(" + "|".join(map(re.escape, sorted(names, key=len, reverse=True))) + r")s?\b", t[:700], re.I)
        b = m and " ".join(["+" + m[1], *[w for w in ("mithral", "adamantine", "darkwood") if w in m[2].lower()], names[m[3].lower()]])
    if not b: return None
    out = {"b": b}; num = r"(?: of| is)? [\u2013\u2212-]?\+?(\d+)"
    for k, rx in (("maxdex", r"maximum Dex(?:terity)? bonus" + num), ("acp", r"armor check penalty" + num + r"|[\u2013\u2212-](\d) armor check penalty|(no) armor check penalty(?! on)"),
                  ("asf", r"spell failure(?: chance)?" + num + r"%|(\d+)% (?:chance of )?arcane spell failure|(no) (?:armor check penalty or )?arcane spell failure")):
        x = re.search(rx, t)
        if x: out[k] = int(next(g for g in x.groups() if g).replace("no", "0"))
    if name == "Catskin Leather": out["maxdex"] = 99
    x = re.search(r"(?:considered|treated)[^.]{0,30} (light|medium) armor", t)
    if x: out["cat"] = x[1]
    return out
