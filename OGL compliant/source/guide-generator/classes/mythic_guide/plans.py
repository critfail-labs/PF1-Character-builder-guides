"""Mythic Player's Guide: one starter Build Path per path, plus two Dual Path builds. Path tomes plan many more.

The six single-path starters are taken from the path tomes themselves (each tome's first Build Path tagged 'default'), so the guide and the
tomes can never disagree. Their links are rewritten for this guide, which rates no path abilities: [[Name]] becomes [[path:Name|Name]],
[[universal:Name|Name]], [[call:...|Name]] or [[mythic:Name|Name]]."""
import re
from collections import Counter

from guidegen.extra import mythic
from classes.common import mythic_tiers, mythic_rules as R
from classes.mythic_archmage import spec as archmage
from classes.mythic_champion import spec as champion
from classes.mythic_guardian import spec as guardian
from classes.mythic_hierophant import spec as hierophant
from classes.mythic_marshal import spec as marshal
from classes.mythic_trickster import spec as trickster

TOMES = [archmage, champion, guardian, hierophant, marshal, trickster]
LINK = re.compile(r'\[\[([^\]|:]+)\]\]')
# Tier-1 choices shared by two paths; the guide rates them as "Name (path)".
DUP_CALLS = {n for n, k in Counter(o for p in R.PATHS.values() for o in p['call_opts']).items() if k > 1}


def build_paths(g, ask):
    c = g.chapter('Starter Build Paths', 'One proven plan for every path, tier by tier', key='build-paths')
    c.p('Each plan names the base class and character, then every tier: the path ability, the mythic feat (odd tiers) or +2 ability score (even tiers). '
        'Tier is about half your character level. Every path ability is placed at or after its tier group. The first six come from the path tomes, '
        'which have more plans; the last two show the Dual Path feat.', 'small')
    c.auto('path_index')
    for spec in TOMES:
        _starter(c, spec, ask)
    _dual(c, ask['eitr'])
    probs = [f'{b.name}: {p}' for b in g.paths() for p in mythic_tiers.check_paths(b.levels) + mythic_tiers.check_feat_prereqs(b)]
    assert not probs, probs


class _Capture:
    """Stands in for a chapter while a tome's build_paths runs, and keeps each c.path(...) call."""
    def __init__(self):
        self.paths = []

    def path(self, **kw):
        self.paths.append(kw)


def _starter(c, spec, ask):
    cap = _Capture()
    spec.build_paths(cap, ask)
    kw = dict(next((p for p in cap.paths if 'default' in p['tags']), cap.paths[0]))
    path = spec.PATH
    fix = lambda t: relink(t, path)
    for k in ('pitch', 'online', 'round', 'eitr'):
        kw[k] = fix(kw.get(k, ''))
    kw['build'] = [(a, fix(b)) for a, b in kw['build']]
    kw['items'] = [(fix(a), fix(b)) for a, b in kw['items']]
    kw['weak'] = [fix(w) for w in kw['weak']]
    kw['levels'] = [(t, _relink_level(x, path)) for t, x in kw['levels']]
    kw['tags'] = [path.lower()] + [t for t in kw['tags'] if t != 'default']
    c.path(**kw)


def _relink_level(text, path):
    """'ability; feat' -> the part before ';' prefers path abilities, the rest prefers mythic feats (Extra Mythic Power is both)."""
    head, sep, rest = text.partition(';')
    return relink(head, path) + sep + relink(rest, path, feat=True)


def relink(text, path, feat=False):
    """Rewrite plain [[Name]] links from a path tome so they resolve in this guide. Other links are left alone."""
    groups = mythic_tiers.data()['groups']
    feats = {r['n'] for r in mythic.feats()}

    def target(n):
        for k in (['mythic', 'path', 'call', 'universal'] if feat else ['path', 'call', 'universal', 'mythic']):
            if k == 'path' and n in groups.get(path, {}):
                return f'[[{path.lower()}:{n}|{n}]]'
            if k == 'call' and n in R.PATHS[path]['call_opts']:
                return f'[[call:{n} ({path.lower()})|{n}]]' if n in DUP_CALLS else f'[[call:{n}|{n}]]'
            if k == 'universal' and n in groups['Universal']:
                return f'[[universal:{n}|{n}]]'
            if k == 'mythic' and n in feats:
                return f'[[mythic:{n}|{n}]]'
        return None

    return LINK.sub(lambda m: target(m.group(1).strip()) or m.group(0), text)


def _dual(c, A):
    c.path(name='The Iron Juggernaut', rating=4, tags=['dual path', 'champion', 'guardian'], classes=[['Fighter', 20], ['Champion', 10]],
           pitch='A champion who takes Dual Path (guardian) at tier 1: champion offence, plus guardian armor, damage reduction and Sudden Block.',
           online='Tier 1 ([[call:Sudden Attack|Sudden Attack]] and, through Dual Path, [[call:Sudden Block|Sudden Block]]); peaks at tier 6.',
           round='Full attack and a swift [[call:Sudden Attack|Sudden Attack]]. On the enemy\'s turn, [[call:Sudden Block|Sudden Block]] the biggest '
                 'melee attack on you or an adjacent ally. When you must hold a doorway, [[guardian:Invincible Stand|Invincible Stand]].',
           build=[('Base class', '[[class:Fighter]], two-handed weapon and heavy armor.'), ('Race', 'Human.'),
                  ('Scores', 'Str 18, Dex 13, Con 14, Int 10, Wis 12, Cha 8.'),
                  ('Tier-1 choices', 'Champion\'s strike: Sudden Attack. Dual Path: guardian, gaining Sudden Block.'),
                  ('Mythic scores', 'Str at tiers 2, 4 and 8; Con at 6 and 10.'),
                  ('Normal feats', '[[Power Attack]], [[Weapon Focus]], [[Toughness]], [[Furious Focus]].')],
           levels=[(1, '[[champion:Impossible Speed|Impossible Speed]]; [[mythic:Dual Path|Dual Path]] (guardian)'),
                   (2, '[[guardian:Armored Might|Armored Might]]; +2 Str'),
                   (3, '[[champion:Fleet Warrior|Fleet Warrior]]; [[mythic:Mythic Power Attack|Mythic Power Attack]]'),
                   (4, '[[guardian:Impervious Body|Impervious Body]]; +2 Str'),
                   (5, '[[champion:Precision|Precision]]; [[mythic:Extra Mythic Power|Extra Mythic Power]]'),
                   (6, '[[guardian:Invincible Stand|Invincible Stand]]; +2 Con'),
                   (7, '[[champion:Perfect Strike|Perfect Strike]]; [[mythic:Mythic Toughness|Mythic Toughness]]'),
                   (8, '[[guardian:Mythic Resolve|Mythic Resolve]]; +2 Str'),
                   (9, '[[champion:Critical Master|Critical Master]]; [[mythic:Mythic Weapon Focus|Mythic Weapon Focus]]'),
                   (10, 'Legendary champion; [[guardian:Impervious Body|Impervious Body]] again (DR 10/epic); +2 Con')],
           items=[('[[Belt of Physical Might]]', 'Str and Con'), ('[[Cloak of Resistance]]', '')],
           weak=['Dual Path costs your tier-1 mythic feat.', 'Invincible Stand ends when you move, so it fights Fleet Warrior: pick one per fight.'],
           eitr=f'Power Attack changes under EitR (Ask Your GM #{A}).', ask=[A])

    c.path(name='The Unseen Archmage', rating=4, tags=['dual path', 'archmage', 'trickster'], classes=[['Wizard', 20], ['Archmage', 10]],
           pitch='An illusionist archmage who takes Dual Path (trickster): spells no one sees you cast, greater invisibility on demand and lies no magic can catch.',
           online='Tier 1 ([[call:Arcane Surge|Arcane Surge]] and [[trickster:Subtle Magic|Subtle Magic]]); peaks at tier 6.',
           round='Turn invisible with [[trickster:Vanishing Move|Vanishing Move]], cast a control spell, and a second with '
                 '[[call:Arcane Surge|Arcane Surge]]. Foes who fail a Sense Motive check never know who cast it.',
           build=[('Base class', '[[class:Wizard]], illusion school.'), ('Race', 'Human or gnome.'),
                  ('Scores', 'Str 7, Dex 14, Con 14, Int 18, Wis 12, Cha 10.'),
                  ('Tier-1 choices', 'Archmage arcana: Arcane Surge. Dual Path: trickster, gaining a trickster attack you will rarely use.'),
                  ('Mythic scores', 'Int at tiers 2, 4, 6 and 10; Con at 8.'),
                  ('Normal feats', '[[Spell Focus]] (illusion), [[Greater Spell Focus]], [[Quicken Spell]], [[Spell Penetration]].')],
           levels=[(1, '[[trickster:Subtle Magic|Subtle Magic]]; [[mythic:Dual Path|Dual Path]] (trickster)'),
                   (2, '[[archmage:Abundant Casting|Abundant Casting]]; +2 Int'),
                   (3, '[[archmage:Arcane Metamastery|Arcane Metamastery]]; [[mythic:Mythic Spell Lore|Mythic Spell Lore]]'),
                   (4, '[[trickster:Vanishing Move|Vanishing Move]]; +2 Int'),
                   (5, '[[trickster:Perfect Lie|Perfect Lie]]; [[mythic:Mythic Spell Focus|Mythic Spell Focus]]'),
                   (6, '[[archmage:Channel Power|Channel Power]]; +2 Int'),
                   (7, '[[trickster:Transfer Magic|Transfer Magic]]; [[mythic:Extra Mythic Power|Extra Mythic Power]]'),
                   (8, '[[archmage:Mirror Dodge|Mirror Dodge]]; +2 Con'),
                   (9, '[[trickster:Class Mimic|Class Mimic]]; [[mythic:Mythic Spell Penetration|Mythic Spell Penetration]]'),
                   (10, 'True archmage; [[universal:Pure Destiny|Pure Destiny]]; +2 Int')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Cloak of Resistance]]', '')],
           weak=['Dual Path costs your tier-1 mythic feat, so Mythic Spell Lore waits until tier 3.',
                 'Vanishing Move\'s free invisibility ends if you do anything but move; spend 1 use for greater invisibility.'],
           eitr='', ask=[])
