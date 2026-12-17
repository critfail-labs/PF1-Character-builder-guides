"""Mythic Hierophant tome v1.0. Content is in spec.py; the shared builder is classes/common/mythic_path_tome.py."""
from classes.common import mythic_path_tome
from . import spec

LOOKUP = mythic_path_tome.lookup('Hierophant')


def build(ref):
    return mythic_path_tome.make(spec, ref)
