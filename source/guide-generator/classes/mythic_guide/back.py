"""Mythic Player's Guide: Official FAQs, traps, Gambit, The Elephant in the Room, Ask Your GM, sources and index (shared chapters)."""
import re

from guidegen import chapters
from .more import POWER_FEATS
from classes.common import mythic_eitr, mythic_rules as R, mythic_tiers

TRAPS = R.TRAPS + [
    ['Mythic power comes back when you rest', 'It comes back once a day. Recuperation and other mid-day rests never restore it; only boons, legendary hero and abilities that say so do.'],
    ['Mythic spells are extra spells known', 'They are mythic versions of spells you already cast, each costing 1 use when cast. No new slots or spells known.'],
    ['You can upgrade a spell to augmented after casting it', 'You choose the version (normal, mythic or augmented) as you cast it.'],
    ['Godling abilities stack', 'Unless one says otherwise, a mythic character can take only one godling path ability.'],
    ['Dual Path doubles your path abilities', 'It adds a second path\'s tier-1 ability and lets you choose from its list; you still gain one path ability a tier.'],
    ['A legendary item\'s abilities all work at tier 1', 'You can use no more of its legendary abilities than your tier, persistent ones first.'],
    ['Path Dabbling ignores tier groups', 'You must still meet the borrowed ability\'s minimum tier and other requirements.'],
]

def _mythic_links(row):
    """Mythic feats this guide doesn't rate link through the mythic lookup ([[mythic:Name|Name]])."""
    return [re.sub(r'\[\[(Mythic [^\]|]+|Titan Strike)\]\]', lambda m: m.group(0) if m.group(1) in POWER_FEATS else f'[[mythic:{m.group(1)}|{m.group(1)}]]', x)
            for x in row]


EITR_ROWS = [_mythic_links(r) for r in mythic_eitr.ROWS] + [
    ['Mythic rules', 'Not mentioned anywhere in EitR.', 'Paths, path abilities, mythic power, surge and the base mythic abilities are unchanged.', '—'],
]


def back(g, ask):
    chapters.back_matter(
        g, R.FAQS, TRAPS, [[a, b.format(**ask)] for a, b in R.GAMBIT],
        'EitR never mentions mythic. Its only effect on a mythic hero is through the feats that mythic feats build on: several are removed or merged, '
        f'so the matching mythic feats need a ruling (Ask Your GM #{ask["eitr"]}). Paths, path abilities and the base mythic rules are untouched.',
        EITR_ROWS,
        'No community mythic guide was in the reference library used for this guide.',
        'Starter plans come from the path ability and feat texts in the reference files. ' + mythic_tiers.SOURCE_NOTE)
