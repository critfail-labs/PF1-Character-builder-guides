"""Deity facts parsed from the cleric domain texts in builder-ref (shared: cleric, and any tome with domains or deities).

builder-ref has no deity records. Each cleric domain text has a "Deities:" line and each subdomain an "Associated Deities:"
line, so which deity grants which domain comes from data, never from memory. Favored weapons, alignments and portfolios are
not in these lines and are not stated anywhere in this tome.
"""
import re

GROUP = 'cleric-domains'


def _text(ref, name):
    h = ref.find('option', name, group=GROUP)
    if not h:
        return ''
    t = ref.text(h['cat'], h['idx'])
    return t.get('t', '') if isinstance(t, dict) else str(t)


def deities_of(ref, name):
    """Deity names listed for one domain or subdomain (main domains: "Deities:", subdomains: "Associated Deities:")."""
    m = re.search(r'^(?:Associated )?Deities: (.*)$', _text(ref, name), re.M)
    if not m:
        return []
    return [d.strip() for d in m.group(1).split(',') if d.strip()]


def granting_all(ref, names):
    """Deities whose lists include every named domain or subdomain, sorted."""
    sets = [set(deities_of(ref, n)) for n in names]
    return sorted(set.intersection(*sets)) if sets else []


def domains_of(ref, deity, names):
    """Which of the named domains list this deity."""
    return [n for n in names if deity in deities_of(ref, n)]
