"""Variant multiclassing (MathFinder Unchained pg. 88): what each secondary class gives, read from its rules text.

vmc(records, texts) -> { class: [[character level, feature name, rules text], ...] }
records: the flat list of rules records (n = name), texts: their texts in the same order. The numbers and picks behind
the features are in src/66-variant-multiclass.js.
"""
import re

PATH = "MathFinder Unchained > Variant Multiclassing > "
FEATURE = re.compile(r"^([A-Z][\w'’ ()\d-]+): ((?:At (\d+)(?:st|nd|rd|th) level).*)$")


def vmc(records, texts):
    out = {}
    for rec, text in zip(records, texts):
        if PATH not in text or "secondary class features" not in text or " Classes > " not in text:
            continue
        rows = []
        for line in re.sub(r"\n+", "\n", text).split("\n"):
            m = FEATURE.match(line.strip())
            if m:
                rows.append([int(m.group(3)), m.group(1).strip(), m.group(2).strip()])
            elif rows and line.strip():
                rows[-1][2] += "\n" + line.strip()  # an oracle's revelations by mystery
        out[rec["n"]] = rows
    return out
