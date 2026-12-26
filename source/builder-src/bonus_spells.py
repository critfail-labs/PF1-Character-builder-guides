"""Bonus spells read from rules text: an oracle's mystery, a bloodrager's bloodline, a psychic's discipline, a witch's
patron, a shaman's spirit, and the archetypes that swap them. Used by build_data.py. The page (BONUS_SPELLS in
src/66-class-choices.js) knows the class level that gives each one."""
import re
ROMAN = {n: i for i, n in enumerate("I II III IV V VI VII VIII IX".split(), 1)}
RENAMED = {"wail of the banshees": "Wail of the Banshee", "repel metal and stone": "Repel Metal or Stone", "bless water/curse water": "Bless Water", "globe of invulnerability, greater": "Globe of Invulnerability",
           "horrid withering": "Horrid Wilting", "speak with stone": "Stone Tell", "ki shout": "Ki Shout", "control wind": "Control Winds", "sow thoughts": "Sow Thought", "undead to death": "Undeath to Death", "touch of sea": "Touch of the Sea"}
# which class level gives which spell level, per class
SPELL_LEVEL = {"oracle": lambda k: k // 2, "witch": lambda k: k // 2, "psychic": lambda k: 1 if k == 1 else k // 2, "bloodrager": lambda k: (k - 4) // 3, "shaman": lambda k: k}
GROUPS = {"oracle-mysteries": "oracle", "witch-patrons": "witch", "psychic-disciplines": "psychic", "bloodrager-bloodlines": "bloodrager", "shaman-spirits": "shaman"}
class BonusSpells:
    def __init__(self, spells):
        self.names = {}
        for n in spells:
            self.names[n.lower()] = n
            for alias in re.findall(r"^(?:.*)\((.*)\)$", n): self.names[alias.lower()] = n
    def name(self, n):
        """The page's name of a spell as the text writes it, with its limits kept in brackets: "Resist Energy (cold only)"."""
        n = re.sub(r"^\W*(?:and )?|[\s.*\\]+$", "", n.replace("\u2019", "'"))
        n = re.sub(r"\*(?= )", "", n)
        n = re.sub(r"\s*[\[(](?:\d\w\w|[A-Z][A-Za-z:& ]{1,5}|[ivx]+|see below)[\])]", "", n).replace("\\", "").strip(" *")
        limit = re.search(r"\s*\(([^()]*)\)$", n); base = n[:limit.start()] if limit else n
        if limit and re.fullmatch("mass|greater|lesser", limit[1]): base, limit = f"{base}, {limit[1]}", None
        k = base.lower(); k = RENAMED.get(k, k).lower()
        turned = re.sub(r"^(lesser|greater|mass|communal|improved) (.+)$", r"\2, \1", k)
        hit = self.names.get(k) or self.names.get(turned)
        return ((hit or base[:1].upper() + base[1:]) + (f" ({limit[1]})" if limit else "")), bool(hit)
    def read(self, cls, text):
        """{spell level: name} for a class's bonus spells in this text; {} when it lists none."""
        out, themes = {}, 0  # themes: a witch archetype with several lists to choose from gets none here
        for line in text.replace("\u2014", "-").replace("\u2013", "-").split("\n"):
            m = re.search(r"(?:.*(?:bonus spells|using spirit magic):|Bonus Spells:|Spirit Magic Spells:)\**\s*(.+)", line)
            if m and re.search(r"\(\d+(?:st|nd|rd|th)", m[1]):
                part = re.split(r"(?<=\))\.\s", m[1])[0]
                found = [(int(l), n) for n, l in re.findall(r"\s*((?:[^,;()]|\((?!\d+(?:st|nd|rd|th))[^()]*\)|,(?= (?:mass|greater|lesser|communal|improved)\b))+?)\s*\((\d+)(?:st|nd|rd|th)[^()]*\)", part)]
            elif cls == "witch" and "|" not in line: found = [(int(l), n) for l, n in re.findall(r"\b(\d+)(?:st|nd|rd|th)\s*-\s*(?!level)((?:[^,;().]|, (?:lesser|greater|mass)\b|\([^()]*\))+)", line)]
            else: continue
            themes += len(found) > 4
            for level, n in found:
                if re.match(r"\s*(?:and )?\d", n): continue  # "2nd- and 10th-level hexes"
                s = SPELL_LEVEL[cls](level)
                if 1 <= s <= 9 and s not in out:
                    out[s], known = self.name(n)
                    if not known: print("  bonus spell not in the spell list:", cls, level, n)
        return {} if cls == "witch" and themes > 1 else out
