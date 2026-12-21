"""Witch tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier witch guide)."""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, hexes, patrons, familiar, options, feats, spells, more, paths, back

SUFFIX = ('', ' (Su)', ' (Ex)', ' (Sp)')


def find_hex(ref, name):
    """Witch hexes are stored as "Name (Su)" and the like, some with a curly apostrophe."""
    for nm in (name, name.replace("'", '’')):
        for s in SUFFIX:
            h = ref.find('option', nm + s, group='witch-hexes')
            if h:
                return h
    return None


def find_patron(ref, name):
    """Patron themes first, then the unique patrons of Blood of the Coven."""
    return ref.find('option', name, group='witch-patrons') or ref.find('option', name, group='witch-unique-patrons')


# Witch-only entry kinds. Class features and capstones link to the Witch class entry (db=Witch).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'hex': find_hex,
    'patron': find_patron,
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['races'] = g.ask_gm('Uncommon races and race-locked options',
        'Tieflings, samsarans, aphorites, ratfolk, sylphs, wayangs, changelings, kitsune, tengu, goblins, wyrwoods and kobolds need your GM\'s '
        'approval at many tables, and so do options locked to them (the steal voice hex for tieflings; the Dreamweaver, Jinx Witch and Bonded '
        'Witch archetypes).')
    a['old'] = g.ask_gm('Traits reprinted from 3.5e-era books',
        'Reactionary, Magical Lineage, Focused Mind, Indomitable Faith and Hedge Magician are marked [3.5e-era, reprinted] in the reference files. '
        'Most tables allow them; confirm yours does.')
    a['capstone'] = g.ask_gm('Chronicle of Legends capstones for a witch',
        'The witch has no named capstone: her 20th level is a hex. Whether a witch trades that hex for a Chronicle of Legends capstone, and '
        'whether Witch\'s Dance counts as her grand hex or as the capstone, is not stated. Agree it before 20th.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone) is banned or limited at many tables. Ask first.')
    a['hextier'] = g.ask_gm('Hexes with no stated tier',
        'The reference files carry no hex / major hex / grand hex tag. This tome lists a hex as major or grand only where a rules text says so. '
        'Animal servant, abominate, withering, major ameliorating, regenerative sinew, lay to rest and curse of nonviolence have no stated tier: '
        'agree the level with your GM before you plan on one.')
    a['regional'] = g.ask_gm('Regional archetypes and prestige classes',
        'Options tied to a place or order (the Ashiftah of Hidden Desert Satrapy, the Winter Witch of Hidden Winter Realm, the Hidden Order Knight Signifer, the Fey Hex and '
        'Witch-Tongued traits) may need a background reason or GM approval.')
    a['deity'] = g.ask_gm('Archetypes tied to a deity or gender',
        'The Hag of Hidden Hag Goddess is written for female witches of one faith, and the Emissary familiar needs a master who serves one deity. This tome '
        'does not state deity details; read the archetype text with your GM.')
    a['familiar'] = g.ask_gm('Familiar items and familiar safety',
        'Which magic items a familiar can wear (amulets, collars, barding), and whether it can hide in a backpack or haversack during a fight, '
        'depend on its body and your GM. Agree them before you rely on them.')
    a['eitr'] = g.ask_gm('Witch options under The Elephant in the Room',
        'EitR has no witch errata (its Appendix III covers only Core Rulebook classes). Hex Strike needs Improved Unarmed Strike and the '
        'White-Haired Witch leans on Weapon Finesse and Improved Grapple, all removed by EitR. A sensible default is the EitR swap table: '
        'Improved Unarmed Strike and Improved Grapple to Unarmed Combatant, Weapon Finesse to Agile Combatant.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('witch'))
    n_hex = len(ref.options('witch-hexes'))
    n_pat = len(ref.options('witch-patrons'))
    n_uni = len([r for r in ref.options('witch-unique-patrons') if r['n'] != 'Unique Witch Patrons'])
    g = Guide(
        cls='Witch', title='Witch',
        tagline='a tome for the hexer, curse-caster and familiar-bound sage in MathFinder 1st Edition',
        version='1.2', date='December 2026',
        file_stem='MathFinder 1e Witch Guide',
        classes=['Witch'],
        covers=['Every class feature and the Chronicle of Legends capstones', f'All {n_hex} hexes, major hexes and grand hexes',
                f'All {n_pat} patron themes and {n_uni} unique patrons, with their spells', 'The witch\'s familiar and every familiar archetype',
                f'All {n_arch} archetypes, with what each one replaces', 'Witch spells 0 to 9th, rated by level',
                'Feats by role and feat plans to 20th', 'Multiclassing and prestige classes', 'Fourteen Build Paths',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='witch', arch_cls='witch', cover_motif='book', has_samples=False,
        cover_topics='Hexes · Patrons · Familiar · Archetypes · Curses · Build Paths',
        community_sources=[],
        previous_version='MathFinder 1e Witch Guide v1.1.pdf (v1.2 notes that agony, ice tomb and baleful polymorph need a Fortitude save, which undead and constructs ignore; v1.1 corrects the traps row that said evil eye works on mind-immune foes: it is mind-affecting)',
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Hexes, major hexes and grand hexes', 'Patrons and patron spells',
                            'The familiar (Improved Familiar is unchanged)', 'Archetypes', 'Spells', 'Metamagic and item creation feats',
                            'Races and traits', 'Gear'],
    )
    g.meta['counts'] = dict(archetypes=n_arch, hexes=n_hex, patrons=n_pat, unique_patrons=n_uni)
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    hexes.hexes(g, ref, ask)
    patrons.patrons(g, ref, ask)
    familiar.familiar(g, ask, ref)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community witch guide.',
                         ideas='Ideas for the paths came from the hex, patron, archetype, spell and prestige class texts; the rules are from the reference files.')
    return g
