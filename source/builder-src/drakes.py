"""Drake companions (Legacy of Dragons pg. 20-23): the drake powers, read from the rules text of the "Drake" class entry.

drake_powers(text) -> class option records of the group "drake-powers" ([{ grp, n, text }]). What each power asks for
and does is in src/75-drake.js.
"""
import re

POWER = re.compile(r"^([A-Z][A-Za-z ,]+?) ?: (.+)$")


def drake_powers(text):
    body = text.split("Drake companions can select from the following drake powers.")[1]
    out = []
    for line in body.split("\n"):
        m = POWER.match(line.strip())
        if m:
            out.append({"grp": "drake-powers", "n": m.group(1).strip(), "text": m.group(2).strip()})
    return out
