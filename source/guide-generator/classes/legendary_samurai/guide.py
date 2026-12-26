"""Legendary Samurai tome: assembles the chapters into one Guide. v1.0 is the first guide for the class.

The class is third-party material (Legendary Games, 2018, Open Game License). Its rules are in data/third-party/legendary-samurai.json,
a copy of the builder's file, and guidegen/thirdparty.py adds them to the reference data. The "Alternate feature: X" archetype records
are the class's alternative class features; they keep the builder's exact names so the builder can show their ratings.
"""
from guidegen.dsl import Guide
from guidegen import chapters, thirdparty
from . import front, options, feats, more, paths, back

LOOKUP = {
    'feature': ('class', None),
    'technique': ('option', 'legendary-samurai-techniques'),
    'kiai': ('option', 'legendary-samurai-kiai-arts'),
    'social': ('option', 'vigilante-talents'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    a['class'] = g.ask_gm('Third-party class',
        'The Legendary Samurai is not an official class. Ask before you build one, and agree which of its optional rules (alternate features, '
        'archetypes, its own feats) are open to you.')
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['grace'] = g.ask_gm('Warrior\'s grace levels',
        'The text gives a social talent at 2nd level and every four levels after (2, 6, 10, 14, 18). The class table lists 2, 6, 12, 18 and '
        '20. This tome and the character builder follow the text.')
    a['cap'] = g.ask_gm('The challenge-only spirit and your cap',
        'You gain 1 extra spirit at initiative that can only pay for a challenge. The text doesn\'t say if it counts against your maximum. '
        'This tome keeps it apart from the cap.')
    a['pa'] = g.ask_gm('Power Attack on an iaijutsu strike',
        'The strike is treated as if the weapon were wielded in two hands for how much damage it deals. This tome reads that as 1.5 × Str and '
        'Power Attack\'s two-handed bonus. A GM may allow only the Strength part.')
    a['vital'] = g.ask_gm('Vital Strike and iaijutsu',
        'An iaijutsu strike is an attack action, so Vital Strike applies. It is less clear for an area cut (Tornado, Long and Explosive Cut) '
        'and for strikes that aren\'t your attack action: Flowing River Cut (a full-round action), Opportune Slash (an attack of opportunity) '
        'and the second arrow of Split Shot. A strict reading gives those no Vital Strike dice.')
    a['typo'] = g.ask_gm('"Round" printed for "level"',
        'Hindering Slash says "at 12th round" and Lethargy Slash "at 14th round". Both sit in a list of class levels, so this tome reads them '
        'as 12th and 14th level.')
    a['talents'] = g.ask_gm('Social talents',
        'The class list names five talents whose text isn\'t in the reference files: Friend of a Friend, Gauge Talent, Gist of It, Keep \'Em '
        'Talking and Show Off. They are not rated here.')
    a['shifter'] = g.ask_gm('Shifter Aspects',
        'The feature makes an aspect permanent but doesn\'t say whether that is the minor form, the major form or both, or which shifter level '
        'to use. This tome assumes the minor form at your class level.')
    a['soul'] = g.ask_gm('Soul Blade\'s Bonded Mastery',
        'The published text of this 19th-level power stops in the middle of a sentence. Agree on an effect before 19th.')
    a['cane'] = g.ask_gm('Sword cane pistol',
        'An iaijutsu strike needs a one-handed slashing weapon, but this weapon\'s blade is piercing. The Gunblade Duelist is built around it, so '
        'assume it works, and confirm.')
    a['fist'] = g.ask_gm('Two-handed damage with a fist',
        'A Master Striker uses an unarmed strike in place of the blade. Confirm that it keeps the "as if in two hands" damage.')
    a['indoors'] = g.ask_gm('Mounts in the campaign',
        'A Large horse can\'t follow you through most dungeons. Ask how much of the campaign is indoors before you play a Steed Lord.')
    a['races'] = g.ask_gm('Uncommon races',
        'Races from bestiaries, regional books or campaign guides need your GM\'s approval at many tables.')
    a['cavalier'] = g.ask_gm('Items that name another class',
        'Valiant names the cavalier and the Headband of Deathless Devotion names the samurai. Agree whether they work with this class\'s '
        'challenge and resolve.')
    a['spheres'] = g.ask_gm('Spheres of Power and Spheres of Might',
        'The Samurai Spherelord and the Combat Training feature use a third system. The reference files don\'t hold its rules, so they are '
        'listed here without a rating.')
    a['eitr'] = g.ask_gm('Feats under The Elephant in the Room',
        'EitR removes Power Attack, Weapon Finesse, Combat Expertise and more. Feats and class features that name a removed feat need a ruling.')
    return a


def build(ref):
    product = thirdparty.add(ref, 'legendary-samurai')
    g = Guide(
        cls='Legendary Samurai', title='Legendary Samurai', plural='legendary samurai',
        tagline='a tome for the one perfect cut in MathFinder 1st Edition',
        version='1.0', date='December 2026',
        file_stem='MathFinder 1e Legendary Samurai Guide',
        classes=['Legendary Samurai'], third_party=product,
        covers=['Every class feature', 'The spirit economy', 'All 22 iaijutsu techniques', 'Kiai arts', 'Social talents',
                'All 10 archetypes', 'All 16 alternate features', 'Feats by role', 'Feat plans to 20th',
                'Multiclassing and prestige classes', 'Thirteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        arch_cls='legendary samurai', cover_motif='sword', has_samples=False,
        cover_topics='Third-party class · Iaijutsu · Spirit · Kiai Arts · Archetypes · Build Paths',
        previous_version='', community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and the spirit economy', 'Iaijutsu techniques and kiai arts', 'Social talents',
                            'Races and traits', 'Gear', 'Vital Strike and its line'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    front.spirit(g, ref, ask)
    options.techniques(g, ref, ask)
    options.kiai(g, ask)
    options.social(g, ask)
    options.archetypes(g, ask)
    options.alternates(g, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no guide to this class.',
                         ideas='Ideas for the paths came from the class, archetype and feat texts.')
    return g
