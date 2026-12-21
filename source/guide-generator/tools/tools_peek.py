"""Dev helper: print compact rules text for options/archetypes/spells, to write guide notes from."""
import sys, re
sys.path.insert(0, '/home/user/cg')
from guidegen.ref import Ref
r = Ref('/mnt/project-files/builder-ref/folder')

def txt(h, n=330, start=None):
    t = r.text(h['cat'], h['idx'])
    t = t.get('t', '') if isinstance(t, dict) else str(t)
    t = re.sub(r'\s+', ' ', t)
    if start:
        i = t.find(start)
        if i > 0: t = t[i:]
    return t[:n]
