"""Archetype powers that stand inside a longer entry, as powers of their own. Used by page_data.settle(), so by a full build and by splice.py.

The rules data names an archetype's main entries (abil). Under some of them stand further powers with a heading and a level of
their own: the performances under "Bardic Performance", the deeds under "Deeds", the oath powers of a paladin. split_powers(D)
adds those to `abil` and works out `gives` (the level of each) again, for these archetypes only. It is safe to run twice.

What counts as a power: a heading with its kind ("Gather Crowd (Ex):"), unless the player picks from the list it stands in
(PICKED: discoveries, talents, arcana...) or it belongs to somebody else or to one single power (NOT_POWERS). A heading without
a kind is mostly one of several effects of one power ("Turtle", "Swords"), so those that are powers are listed (ALSO).
A new archetype needs a row only where these rules get it wrong. Levels are read from the text; LEVELS has those the text
gives in a table or not at all. tests/archetype-powers.js checks the result."""
import re
import archetype_features as F

KIND = r"\((?:\w+, )?(?:Ex|Su|Sp|Ps)\b[^)\n]*\)"
NAME = r"[A-Z][^\n:.;()]{1,60}?"
# "Name (Ex): ..." and "Name (Ex) At 3rd level ..." at the start of a line, "... of the web. Heightened Senses (Ex): ..." inside one
HEADS = re.compile(rf"(?:^|\n)[ \t]*(?P<line>{NAME}) ?(?P<k1>{KIND})\*? ?(?::|(?=[A-Z][a-z]* ))|(?<=[.!?] )(?P<mid>{NAME}) (?P<k2>{KIND}) ?:|(?:^|\n)[ \t]*(?P<bare>[A-Z][^\n:.;]{{1,60}}?) ?:(?= )")

# Lists the player picks from: those are choices on the Class tab, not powers everyone with the archetype has
PICKED = re.compile(r"discover(y|ies)$|exploits?$|rage powers$|talents$|arcana$|hexes$|hunter’s tricks$|investigator talents$", re.I)
PICKED_IN = {  # archetype: entries that are such a list under another name
    "Naga Aspirant": ["Augmented Form"], "Lore Warden": ["Swords Secret"], "Opportunist": ["Cunning Edge"], "Skirmisher": ["Conditioning"], "Malice Binder": ["Fettering"],
    "Scarred Monk": ["Mortifications"], "Black Asp": ["Forbidden Powers"], "Mutation Mind": ["Bodily Mutations", "Improved Bodily Mutations"], "Psychic Duelist": ["Manifestation Amplifications"],
    "Winding Path Renegade": ["School Focus"], "Swordmaster": ["Trance"], "Wildsoul": ["Arachnid", "Falconine", "Ursine", "Feline"],
    "Cyclopean Seer": ["Revelations"], "Dual-Cursed Oracle": ["Revelations"], "Black-Blooded Oracle": ["Black Blood Revelations"]}  # revelations she may take; most archetypes must take theirs
LISTS_KEPT = {"Primal Warden": ["Hexes"]}  # looks like such a list, but each has its level
NOT_POWERS = {  # archetype: entries whose headings are no powers of the character
    "Promethean Alchemist": ["Special"], "Geist Channeler": ["Emotionless"], "Shadow Caller": ["Emotionless"],  # the homunculus's and the phantom's: on their own cards
    "Ward Speaker": ["Propitiation"], "Elementalist Shifter": ["Omnielementalist", "Major Form"],  # effects of one power
    "Oath of the Hidden Crusader Land Crusade": ["Mercy"]}  # one more mercy to pick
ALSO = {  # headings without a kind that are powers
    "Animal Speaker": ["Soothing Performance", "Attract Rats"], "Deep Bomber": ["Targeting Bomb"], "Triadic Priest": ["Bonded Ritual"], "Fiendish Vessel": ["Fiendish Summoning"],
    "Wyrm Sniper": ["Munitions Master", "Skeleton Crew", "Anti-Air Targeting"], "Umbral Stalker": ["Stalking"], "Immolator": ["Immolation"],
    "Bow Nomad": ["Deflecting Arrow", "Hampering Strike", "Pinning Strike", "Exploit the Gap"], "Haunted": ["Usurp Spell", "Teleplasmic Surge", "Ferocious Phantom"],
    "Eyebiter": ["Clouded Vision", "Cause or Cure Blindness", "Eyeless Horror", "Spellblight"], "Chronomancer": ["Forewarned", "Rewind", "Accelerate", "Complex Contingency", "Parallel Self"],
    "Cruoromancer": ["Focused Infusion", "Sickening Infusion", "Commanding Infusion", "Desecrating Infusion"]}
NOT_LISTED = {"Bladebound": ["Black Blade Ability Descriptions"], "Mirror Witch": ["Hardness", "Hit Points", "Intelligence", "Special"], "Wildsoul": ["Arachnid", "Falconine", "Ursine", "Feline"]}  # a bare heading; columns of a table; four choices of which one is taken
LEVELS = {
    "Mirror Witch": {"Cryptic Omens": 1, "Seek Guidance": 1, "Greater Omens": 3, "Specialized Knowledge": 5, "Clairvoyance/Clairaudience": 7, "Scrying": 11, "Mirror Casting": 13},
    "Bladebound": {"Black Blade Basics": 3, "Alertness": 3, "Black Blade Strike": 3, "Telepathy": 3, "Unbreakable": 3}, "Phantom Blade": {"Alertness": 1, "Phantom Touch": 1, "Telepathy": 1, "Weapon of the Mind": 1},
    "Verdivant": {"Shieldvines": 2, "Floatflower": 2, "Innervating Pollen": 5, "Bolsterbloom": 5, "Charged Blossoms": 9, "Slipstrands": 9, "Ambrosia": 14, "Luckleaf": 14},
    "Supernaturalist": {"Totem Transformation": 4, "Pack Leader": 9, "Wildstrike": 14, "Wild Heart": 20},  # a medium's spirit powers, 3 levels later
    # the first level named in the text is one where the power gets better, or the level stands in the entry above it
    "Black Powder Vaulter": {"Mobile Reload": 1}, "Immolator": {"Immolation": 1}, "Inerrant Voice": {"Vigilant Protector": 3}, "Possessed Oracle": {"Two Minds": 1}, "Enlightened Philosopher": {"Mental Acuity": 7},
    "Chronomancer": {"Forewarned": 1}, "Wildstrider": {"Subterfuge": 1}, "Triadic Priest": {"Bonded Ritual": 1}, "Sleuth": {"Make It Count": 4}}

bare = lambda n: re.sub(r"\s*\([^)]*\)\s*$", "", n)
plain = lambda n: n.replace("’", "'").strip(" *")

def inner_powers(a):
    """[(name, kind, entry it stands in, where)] of an archetype's powers that are not in abil yet, in text order."""
    known, entry, out, n = {plain(bare(x)) for x in a.get("abil") or []}, "", [], a["n"]
    listed = lambda table: entry in table.get(n, ())
    for m in HEADS.finditer(a.get("text") or ""):
        name, kind = (m["line"] or m["mid"] or m["bare"]).strip(), m["k1"] or m["k2"] or ""
        if plain(bare(name)) in known: entry = bare(name).strip(); continue
        if not kind and plain(name) not in ALSO.get(n, ()): # "(Ex)*:" and the like come here with their kind in the name
            k = re.search(KIND, name)
            if not k: continue
            name, kind = name[:k.start()].strip(), k[0]
        if listed(NOT_POWERS) or name in NOT_POWERS.get(n, ()) or listed(PICKED_IN) or (PICKED.search(entry) and not listed(LISTS_KEPT)) or F.NOT_FEATURES.match(name): continue
        out.append((name.strip(" *"), re.sub(r"\w+, (?=Su|Ex)", "", kind) if n == "Supernaturalist" else kind, entry, m.start()))
    return out

TAKEN = re.compile(r"You must take this revelation at (\d+)")
FIRST = re.compile(r"(?:(?:At|Starting at|Beginning at|Upon reaching) |An? |When [^.,]{3,40}? reach(?:es)? )(\d+)(?:st|nd|rd|th)[- ]level|(?:As an? [a-z -]+, )?an? [^.,]{3,60}? of (\d+)(?:st|nd|rd|th) level or higher|[^.]{0,120}\bimproves at (\d+)(?:st|nd|rd|th) level", re.I)
def level_of(a, name, body, given, entry):
    """The class level of an inner power: from LEVELS, its text, or what F.gained() made of it; else that of its entry."""
    row = LEVELS.get(a["n"], {}).get(plain(name))
    if row: return row
    m = TAKEN.search(body)
    if m: return int(m[1])
    m = FIRST.match(re.sub(r"^A (?=8th level)", "At ", body))
    if m: return int(m[1] or m[2] or m[3])
    return max(given, entry)

# "A celebrity gains the following type of bardic performance.": what is left of such an entry says nothing
INTRO = re.compile(r"[^.\n]{0,170}\b(?:following|below|these)\b[^.\n]{0,120}[.:]?")
def split_powers(D):
    """Adds the inner powers to abil and gives; `split` keeps their names, so that a later run starts from the original entries."""
    classes = {n.lower(): rec for n, rec in D["classes"].items()}
    for a in D["archetypes"]:
        hidden, rec = NOT_LISTED.get(a["n"], ()), classes.get(a["cls"])
        if hidden and a.get("gives"): a["gives"] = [g for g in a["gives"] if g[0] not in hidden]
        if not rec: continue
        if a.get("split"): a["abil"] = [x for x in a["abil"] if bare(x) not in a["split"]]
        new = inner_powers(a)
        if not new: continue
        inner = {}; at = {x: next((m.start() for m in [re.search(F.HEADING % re.escape(bare(x)), a["text"])] if m), len(a["text"])) for x in a.get("abil") or []}
        for name, kind, entry, where in new:
            if name not in inner: inner[name] = entry; at[f"{name} {kind}".strip()] = where
        a["abil"], a["split"] = sorted(at, key=at.get), list(inner)
        a["gives"] = [[n, l] for n, l in levels(rec, a, inner) if n not in hidden]

def levels(rec, a, inner):
    given, feats, out = dict(F.gained(rec, a, a["text"])), F.class_features(rec), {}
    for name, body in F.entries(a, a["text"]):
        if name in inner: out[name] = level_of(a, name, body, given.get(name, 1), out.get(inner[name], 1))
        elif name in given and not (name in inner.values() and F.key(name) in feats and INTRO.fullmatch(body)): out[name] = LEVELS.get(a["n"], {}).get(plain(name), given[name])
    return list(out.items())
