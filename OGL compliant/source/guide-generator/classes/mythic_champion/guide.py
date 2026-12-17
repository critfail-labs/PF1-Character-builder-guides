"""Mythic Champion tome v1.1. Content is in spec.py (abilities, feats, classes) and paths.py (Build Paths);
the shared builder is classes/common/mythic_path_tome.py. v1.0 was built from rules.py, abilities.py, feats.py and back.py, now retired."""
from classes.common import mythic_path_tome
from . import spec

LOOKUP = mythic_path_tome.lookup('Champion')


def build(ref):
    return mythic_path_tome.make(spec, ref)
