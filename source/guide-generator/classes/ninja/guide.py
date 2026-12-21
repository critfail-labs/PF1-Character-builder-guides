"""Ninja tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier ninja guide).

The ninja is the Ultimate Combat alternate class for the rogue. Class text: bq.py class Ninja --text. Ninja tricks are the
class-options group ninja-tricks; rogue talents a ninja can take come from the Rogue Talent and Advanced Talent tricks.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, tricks, options, feats, more, paths, back
from .tricks import find_trick, find_rogue_talent

# Ninja-only entry kinds. Class features and capstones link to the Ninja class entry (db=Ninja).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'trick': find_trick,
    'talent': find_rogue_talent,
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['master'] = g.ask_gm('Which tricks are master tricks',
        'The class text says master tricks come at 10th, but the reference files don\'t mark the list. This tome treats as master tricks the ones '
        'other texts call master tricks (assassinate, deadly shuriken, evasion, ghost step, invisible blade, master disguise, see the unseen, shadow '
        'split) and the others printed beside them on Ultimate Combat pg. 16 to 17 (advanced talent, blinding bomb, feat, unarmed combat mastery, '
        'unbound steps). Check the book. The six Chronicle of Legends tricks give no level at all: acceleration of form at 2nd would be far ahead '
        'of the curve, so agree a level first.')
    a['talents'] = g.ask_gm('Which rogue talents a ninja can take',
        'The rogue talent trick says "a rogue talent" and advanced talent says "the list of Advanced Talents". The reference files don\'t flag most '
        'advanced talents, and don\'t say whether the Unchained rewrites count or whether a talent that counts "rogue levels" counts ninja '
        'levels. This tome rates the Core versions, lists as advanced the ones the Core Rulebook prints with them, and reads rogue level as '
        'ninja level. Confirm all three.')
    a['fcb'] = g.ask_gm('Favored class bonuses for a ninja',
        'No race record in the reference files lists a ninja bonus; the class text lists only the kitsune Magical Tail option, which any kitsune '
        'can take. Take +1 hit point or +1 skill rank unless your GM lets you use your race\'s rogue entry.')
    a['rogue_arch'] = g.ask_gm('Rogue archetypes on a ninja',
        'Nothing in the reference files lets a ninja take a rogue archetype. Most rogue archetypes replace trapfinding, trap sense or evasion, '
        'which a ninja doesn\'t have. Treat them as unavailable unless your GM rules otherwise.')
    a['asterisk'] = g.ask_gm('Tricks marked with an asterisk',
        'Four tricks carry an asterisk (bleeding attack, ki block, pressure points, slow reactions). The ninja text in the reference files doesn\'t '
        'explain it; the slayer, investigator and pirate texts use the same mark for "only one per attack". Agree that before you take two.')
    a['races'] = g.ask_gm('Uncommon races and race-locked options',
        'Kitsune, catfolk, fetchlings, vishkanya, ratfolk, ghorans and other races outside the Core Rulebook need GM approval at many tables, and '
        'so do options locked to them (the petal ninja is ghoran only; swarming attack needs the ratfolk\'s swarming trait).')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone) is banned or limited at many tables. Ask first.')
    a['eitr'] = g.ask_gm('Ninja tricks under The Elephant in the Room',
        'EitR has no ninja errata. Unarmed combat training grants Improved Unarmed Strike and the rogue talent finesse rogue grants Weapon Finesse, '
        'both removed by EitR; deflect arrows and snatch arrows name Improved Unarmed Strike. A sensible default is the EitR swap table (Unarmed '
        'Combatant for Improved Unarmed Strike), and a different talent in place of finesse rogue.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('ninja'))
    n_tricks = len(ref.options('ninja-tricks'))
    g = Guide(
        cls='Ninja', title='Ninja',
        tagline='a tome for the shadow, the poisoner and the vanishing blade in MathFinder 1st Edition',
        version='1.1', date='December 2026',
        previous_version='MathFinder 1e Ninja Guide v1.0.pdf (v1.1 says which ki powers are swift actions and which take a standard action)',
        file_stem='MathFinder 1e Ninja Guide',
        classes=['Ninja'],
        covers=['Every class feature, the ki pool and the Chronicle of Legends capstones', 'How to get sneak attack as a ninja',
                f'All {n_tricks} ninja tricks and master tricks', 'The rogue talents a ninja can take', f'All {n_arch} ninja archetypes',
                'Feats by role and feat plans to 20th', 'Multiclassing and prestige classes', 'Gear and poisons',
                'Fourteen Build Paths, from the vanishing blade to the shuriken storm', 'The Elephant in the Room (THIRD-PARTY)',
                'Gambit house rules'],
        arch_cls='ninja', cover_motif='sword', has_samples=False,
        cover_topics='Sneak Attack · Ki Pool · Ninja Tricks · Invisibility · Archetypes · Build Paths',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Most ninja tricks', 'Archetypes', 'Races and traits', 'Gear and poisons'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    front.ki_and_sneak(g, ask)
    front.tactics(g, ask)
    tricks.tricks(g, ref, ask)
    tricks.talents(g, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community ninja guide.',
                         ideas='Ideas for the paths came from the ninja trick, archetype, feat and prestige class texts and from the Rogue tome; the '
                               'rules are from the reference files.')
    return g
