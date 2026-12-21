"""Vigilante tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier vigilante guide).

Rules text is from builder-ref: the Vigilante class record (text/classes.json, Ultimate Intrigue pg. 9 and the Chronicle of Legends alternate
capstones), the vigilante-talents option group (social and vigilante talents, text/class-options.json), the vigilante archetypes
(text/archetypes.json), the feats, the equipment records and the magic items.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, talents, play, options, spells, feats, more, paths, back

# Vigilante-only entry kinds. Class features and capstones link to the Vigilante class entry (db=Vigilante).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'specialization': ('class', None),
    'talent': ('option', 'vigilante-talents'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['lists'] = g.ask_gm('Which list a talent belongs to',
        'The reference files keep every social and vigilante talent in one group and do not mark which list each belongs to. For the Ultimate '
        'Intrigue talents the page order settles it (social talents pages 10 to 13, vigilante talents pages 13 to 17). For talents from other '
        'books (Spymaster\'s Handbook, Antihero\'s Handbook, Heroes of MathFinder World, Disciple\'s Doctrine, Chronicle of Legends and others) this tome '
        'gives its best reading from the wording and the minimum level (social talents come at odd levels, vigilante talents at even ones). '
        'Check those against your book before you plan around one.')
    a['races'] = g.ask_gm('Uncommon races',
        'Kitsune, duskwalker, tengu, catfolk, fetchling, changeling and other races printed in bestiaries or regional books need GM approval at '
        'many tables, and so do archetypes locked to a race or region (Darklantern, Ferocious Hunter, Half-Elf Double Scion).')
    a['ap'] = g.ask_gm('Regional, faction and Adventure Path archetypes',
        'Agathiel, Hidden Name 178 Thought-Killer, Hidden Halfling Railroad Harvester, Chu Ye Enforcer, Darklantern, Dragonscale Loyalist, Faceless Enforcer, Hidden '
        'Current, Imperial Agent and Masked Maiden are tied to a nation, faith, order or Adventure Path. Ask whether they fit the campaign.')
    a['exposure'] = g.ask_gm('How often onlookers notice',
        'Using a vigilante talent in your social identity calls for a Disguise check against every onlooker\'s Perception, without seamless '
        'guise. How many onlookers there are, and what happens when one sees through you, is the GM\'s call. Agree how much the secret '
        'identity matters in your campaign before you spend social talents on protecting it.')
    a['unaware'] = g.ask_gm('When is a foe "unaware of your presence"',
        'Startling, frightening and stunning appearance, many stalker talents and vengeance strike need a foe that is unaware of you, usually '
        'through Stealth or invisibility. Whether a foe that saw you a round ago and lost you is unaware again, and whether invisibility alone '
        'counts in a fight already under way, is a ruling. Settle it early: a stalker\'s damage depends on it.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone) is banned or limited at many tables. Ask first.')
    a['spells'] = g.ask_gm('Spellcasting archetypes and caster level',
        'The warlock and cabalist cast "as a magus", the zealot "as an inquisitor", the magical child "as an unchained summoner" and the avenging '
        'beast "as a hunter". The texts do not say in so many words that the caster level equals vigilante level, nor how they interact with '
        'prestige classes that add a level of spellcasting. The usual reading is caster level = vigilante level; confirm it.')
    a['deity'] = g.ask_gm('The zealot\'s deity',
        'A zealot is proficient with his deity\'s favored weapon and picks an inquisition tied to the deity. The reference files give favored '
        'weapons and alignments for the 20 core deities only, and each inquisition lists its deities; for any other deity, pick the weapon and inquisition with your GM.')
    a['mount'] = g.ask_gm('Mounts in the campaign',
        'A mounted fury needs room to ride: dungeons and city streets limit a horse. A Small vigilante can ride a wolf, boar or riding dog. '
        'Other mounts are GM approval.')
    a['capstone'] = g.ask_gm('Past Your Limits and archetype-only talents',
        'Past Your Limits lets the bonus vigilante talent ignore specialization, and at the GM\'s discretion it can be an archetype-only talent '
        'such as the cabalist\'s living shadow.')
    a['brute'] = g.ask_gm('The brute in a party',
        'A brute in vigilante form may attack allies or bystanders when no enemies are left (Will save each round), and the change can be forced '
        'on him in mortal peril. Agree with the table how this plays before you pick the archetype.')
    a['eitr'] = g.ask_gm('The Elephant in the Room and talents that grant removed feats',
        'EitR removes Power Attack, Combat Expertise, Weapon Finesse, Improved Unarmed Strike and Improved Feint, but the shield of blades, '
        'combat expertise, lethal grace, fist of the avenger and cunning feint talents grant or name them. Agree what each talent gives under '
        'EitR before you take it.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('vigilante'))
    n_tal = len(ref.options('vigilante-talents'))
    g = Guide(
        cls='Vigilante', title='Vigilante',
        tagline='a tome for the masked avenger and the hidden stalker in MathFinder 1st Edition',
        version='1.3', date='December 2026',
        previous_version='MathFinder 1e Vigilante Guide v1.2.pdf (v1.3 updates the zealot deity note: the reference files give the core deities\' favored weapons and each inquisition\'s deities; v1.2 removes a once-a-day limit that frightening appearance doesn\'t have; v1.1 swapped Furious Focus, which needs a two-handed weapon, for Weapon Focus in the unarmed Brute path)',
        file_stem='MathFinder 1e Vigilante Guide',
        classes=['Vigilante'],
        covers=['Every class feature and capstone', 'Avenger or stalker: the specialization choice, hidden strike',
                f'All {n_tal} social and vigilante talents, rated by specialization', 'Dual identity and how to keep it',
                'Startling, frightening and stunning appearance', f'All {n_arch} vigilante archetypes',
                'Spells for the warlock, zealot, cabalist and the other casting archetypes', 'Feats by role, plans to 20th',
                'Multiclassing and prestige classes', 'Gear', 'Fourteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        arch_cls='vigilante', cover_motif='sword', has_samples=False, bonus_feat_bab='level',
        cover_topics='Dual Identity · Talents · Avenger and Stalker · Archetypes · Build Paths',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Dual identity and social talents', 'Archetypes', 'Spells', 'Races and traits',
                            'Prestige classes', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ref, ask)
    front.class_features(g, ref, ask)
    talents.social(g, ref, ask)
    talents.vigilante(g, ref, ask)
    play.play(g, ask)
    options.archetypes(g, ref, ask)
    spells.spells(g, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ref, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community vigilante guide.',
                         ideas='Ideas for the paths came from the talent, archetype, feat and prestige class texts; the rules are from the reference files.')
    return g
