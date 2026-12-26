"""Classes and archetypes from other publishers, under the Open Game License. Read by build_data.py.

One JSON file per product in third-party/. builder-ref holds only the official rules (and is rebuilt from its own masters),
so this material lives next to the builder's source and is never written into builder-ref. Every record is tagged
"third-party", which gives it the THIRD-PARTY label everywhere in the page. File format:
  { "book": title as printed, "publisher", "url": rules page, "section15": copyright notice for OGL.txt,
    "class": left out by a book that only adds to official classes; a core.json class record (n, hd, skp, cskills, align,
             prog) with "text": rules text in the layout of
             builder-ref's text/classes.json ("Name (Ex): ..." paragraphs, class table as | rows |),
             "fcb": favored class bonuses open to every race (src/34-favored-class.js),
    "archetypes": [{ n, cls, abil, repl, mod, text, exact, stacks }]: cls: the class it belongs to, in lower case (only when
             the book has no class of its own); repl and mod use the names of the class table; exact: true says
             they were entered by hand, so nothing is read from the text again; gives_at: { feature: class level } where
             the text's own level is read wrong; stacks: archetypes it may be combined with
             although both change the same feature (archConflicts, src/30-calc.js),
    "options": [{ grp, n, min?, arch?, text }]: records of a class option group (CLASS_CHOICES, src/66-class-choices.js),
    "feats": [{ n, ft, pre, req, text }] }
A class listed here can be picked without a class guide: its lists then have no ratings. Class rules that need code go in a
module of their own in src/ (src/61-legendary-samurai.js, src/66-street-magician.js). The page offers all of this only while "Third-party
material" is on in the campaign settings (src/17-third-party.js). To add a product: its JSON, that module, a line in the README.
"""
import glob, json, os
TAGS = ["third-party"]


class ThirdParty:
    def __init__(self, folder, books):
        """books: the book list of builder-ref's legend; each product is added to its end."""
        self.classes, self.class_texts, self.class_cites = [], [], []
        self.archetypes, self.archetype_texts, self.archetype_cites = [], [], []
        self.options, self.feats, self.products = [], [], []  # products: the credits, shown when one of them is used
        for path in sorted(glob.glob(os.path.join(folder, "*.json"))):
            j = json.load(open(path, encoding="utf-8")); src = len(books); books.append(j["book"]); cls = j.get("class")
            common = {"src": src, "u": j["url"], "tags": TAGS}; own = [cls["n"]] if cls else []
            self.products.append({**{k: j[k] for k in ("book", "publisher", "url", "section15")}, "classes": own, "src": src})
            if cls: self._add_class(cls, j, common)
            for a in j.get("archetypes", []):
                self.archetypes.append({**common, "cls": own[0].lower() if own else "", **{k: v for k, v in a.items() if k != "text"}})
                self.archetype_texts.append({"t": a["text"]}); self.archetype_cites.append([[a.get("u", j["url"]), [j["book"]]]])
            self.options += [{**common, **o} for o in j.get("options", [])]
            self.feats += [{**common, **f} for f in j.get("feats", [])]

    def _add_class(self, cls, j, common):
        self.classes.append({**{k: v for k, v in cls.items() if k != "text"}, "kind": "base", **common})
        self.class_texts.append({"t": cls["text"]}); self.class_cites.append([j["url"], [j["book"]]])
