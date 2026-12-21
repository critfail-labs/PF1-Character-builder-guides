"""Hidden Dueling School Swordlord prestige guide. Content is in spec.py; the shared builder is classes/common/prestige.py."""
from classes.common import prestige
from . import spec

LOOKUP = prestige.lookup(spec)


def build(ref):
    return prestige.make(spec, ref)
