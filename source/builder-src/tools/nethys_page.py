"""Reads a saved Archives of Nethys page as plain text: one line per block, menus and images left out.
Shared by the tools that make the files in paizo-extra/. Run with python3 -I <tool> <folder of saved pages> <output.json>."""
import html, re


def lines(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    i = t.find("MainContent_"); t = t[t.rfind("<", 0, i):]
    end = t.find("<footer"); end = end if end > 0 else t.find("Site Owner")
    t = t[:end] if end > 0 else t
    t = re.sub(r"<script.*?</script>|<style.*?</style>|<img[^>]*>|<sup>.*?</sup>", "", t, flags=re.S)
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"<br ?/?>|</h\d>|</tr>|</p>|</li>|<h\d[^>]*>|<hr ?/?>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</t[dh]>", " | ", t)))
    return [re.sub(r"  +", " ", x).strip() for x in t.split("\n") if x.strip(" |")]
