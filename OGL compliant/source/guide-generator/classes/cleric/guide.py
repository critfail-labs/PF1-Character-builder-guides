"""Cleric tome v1.1: assembles the chapters into one Guide. v1.1 removes stray backslashes that v1.0 printed before apostrophes."""
import os

from guidegen.dsl import Guide
from guidegen import chapters
from . import front, domains, channel, options, spells, feats, more, paths, back

HERE = os.path.dirname(os.path.abspath(__file__))
# Community ratings, extracted with tools/tools_community.py (slash format) from Iluzry's "Blessed Be the Faithful"
# (Reference files/guides/community/classes/cleric).
COMMUNITY = [('Iluzry', os.path.join(HERE, 'data', 'community-iluzry.json'))]

# Cleric-only entry kinds. Class features and capstones link to the Cleric class entry (db=Cleric).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'domain': ('option', 'cleric-domains'),
    'variant': ('option', 'cleric-variant-channeling'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['races'] = g.ask_gm('Uncommon races and race-locked options',
        'Aasimar, oreads, kobolds and other uncommon races, and options locked to them (Channel Force for aasimars, the Forgemaster for dwarves), '
        'need your GM\'s approval at many tables.')
    a['deity'] = g.ask_gm('Your deity\'s favored weapon and portfolio',
        'The reference files give a full entry (alignment, areas of concern, favored weapon) only for the 20 core deities; for other deities '
        'they list domains only. Look a non-core deity up for your setting before you choose a weapon, a variant channel or a feat that names '
        'your deity\'s weapon.')
    a['variant'] = g.ask_gm('Variant channeling',
        'Variant channeling (Ultimate Magic pg. 28) is not in the reference files: how big the "channel bonus" is, how much the healing or damage is '
        'reduced, and which deities qualify. Read the rule with your GM before choosing a variant or Channeling Variance.')
    a['obedience'] = g.ask_gm('Deific Obedience',
        'Not every deity has obedience and boon entries, and the obedience needs an hour of ritual each day. Check your deity before planning around '
        'the boons (Divine Paragon, Evangelist, Exalted and Sentinel depend on them).')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from the Nobility domain or The Boss capstone) is banned or limited at many tables. Ask first.')
    a['old'] = g.ask_gm('3.5e-era material',
        'Some options were first printed for D&D 3.5 (marked [3.5e-era, reprinted]). Confirm your GM allows them.')
    a['pfs'] = g.ask_gm('MathFinder Society-only options',
        'A few traits and options come from MathFinder Society books. Home games usually allow them, but ask.')
    a['undead'] = g.ask_gm('How many undead',
        'Animate dead and Command Undead can build a large band, which slows play. Agree a practical limit, and whether evil spells fit the campaign.')
    a['summons'] = g.ask_gm('Herald caller summons',
        'The Herald Caller can summon only creatures tied to its deity: the deity\'s summon list (Monster Summoner\'s Handbook), matching alignments and '
        'matching elemental subtypes. Agree the list for your deity before play.')
    a['vow'] = g.ask_gm('The ecclesitheurge\'s vow and armor-like items',
        'The vow forbids armor and shields. Bracers of armor and spells like mage armor aren\'t armor, but confirm your GM agrees before you rely on them.')
    a['hexes'] = g.ask_gm('Divine Scourge hexes',
        'Some of the scourge\'s hexes come from smaller books (cursed wound from Blood of the Moon). Confirm which are available.')
    return a


def build(ref):
    g = Guide(
        cls='Cleric', title='Cleric',
        tagline='a tome for the faithful caster, healer and battle priest in MathFinder 1st Edition',
        version='1.4', date='December 2026',
        file_stem='MathFinder 1e Cleric Guide',
        classes=['Cleric'],
        covers=['Every class feature, the faith rules and the Chronicle of Legends capstones', 'All 35 domains, 136 subdomains and six deity powers, '
                'with the deities that grant them', 'Channel energy: channel feats, deity channel feats and all 52 variant channels',
                'All 35 archetypes', 'Spells 0 to 9th', 'Feats by role and feat plans to 20th', 'Multiclassing and prestige classes',
                'Twelve Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='cleric', arch_cls='cleric', cover_motif='book', has_samples=False,
        cover_topics='Domains · Channel Energy · Spells · Archetypes · Deities · Build Paths',
        previous_version='MathFinder 1e Cleric Guide v1.3.pdf (v1.4 fixes the Shadow, Kyton, Demodand and Dragon subdomain summaries, the Replaces entries of Hidden Priest and Hidden Frontier Pilgrim, Furious Focus in the shield-using Holy Vindicator path, the deity notes (the reference files hold the core deities\' favored weapons) and tags the Chronicle of Legends capstones; v1.3 fixes three domain summaries: Glory adds +2 to the DC of a positive channel that harms undead (not Turn Undead, no extra die), Community grants no Diplomacy bonus, and Scalykind\'s venomous stare deals nonlethal damage and fascinates; v1.2 showed racial changes in Build Path scores, fixed the Holy Vindicator level order and two feat levels; v1.1 removed stray backslashes from v1.0)',
        community_sources=COMMUNITY,
        community_note='Grey community ratings are from Iluzry\'s cleric guide, "Blessed Be the Faithful" (out of 5; 6/5 means "beyond the scale").',
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Domains and subdomains', 'Channel energy and the channel feats', 'Spells', 'Archetypes',
                            'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    domains.domains(g, ref, ask)
    channel.channel(g, ref, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='Grey community ratings come from Iluzry\'s cleric guide, "Blessed Be the Faithful", in the reference library.',
                         ideas='Ideas for the paths came from the archetype, domain and feat texts; the rules are from the reference files.')
    return g
