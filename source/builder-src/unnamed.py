"""Names of the setting are not in this edition: the data and the source were made without them. paizo-extra/renamed.json has
{ fingerprint of an old option name: its name here }, so characters saved before still open."""
import json, os
_renamed = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "paizo-extra", "renamed.json"), encoding="utf-8"))
def rename(rec, new): rec["n"] = new
def data(D): return dict(D, renamed=_renamed)
def text(s): return s
def left(s): return []
