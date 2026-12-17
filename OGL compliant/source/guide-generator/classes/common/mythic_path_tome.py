"""One builder for every mythic path tome (Archmage, Champion, Guardian, Hierophant, Marshal, Trickster).

A path package keeps only its content in a spec module (see classes/mythic_archmage/spec.py for the fields) and its guide.py calls
make(spec, ref). Chapter order, shared rules text, tier groups and completeness checks live here, so every path tome reads the same.
"""
import re

from guidegen.dsl import Guide
from guidegen import chapters
from guidegen.extra import mythic
from . import mythic_rules as R, mythic_tiers, mythic_universal, mythic_feat_rows, mythic_eitr


def mythic_links(row, rated):
    """Mythic feats a tome doesn't rate link through the mythic lookup ([[mythic:Name|Name]]) so shared rows still resolve."""
    def fix(m):
        n = m.group(1)
        return m.group(0) if n in rated else f'[[mythic:{n}|{n}]]'
    return [re.sub(r'\[\[(Mythic [^\]|:]+|Titan Strike)\]\]', fix, x) for x in row]


def lookup(path):
    """LOOKUP for a path tome: its own abilities, universal abilities, mythic feats, and every other path by name for [[kind:Name]] links."""
    lk = {p.lower(): mythic.path_ability(p) for p in ('Archmage', 'Champion', 'Guardian', 'Hierophant', 'Marshal', 'Trickster', 'Universal', 'Godling')}
    lk['ability'] = mythic.path_ability(path)
    lk['starstone'] = mythic.path_ability('Hierophant (Hidden Ascension Stone)')
    lk['mythic'] = mythic.find_feat
    return lk


def plan(c, path, name, rating, tags, base, pitch, online, rnd, build, levels, items, weak, eitr='', ask=()):
    """One Build Path for a single-path tome: 20 levels of the base class, 10 tiers of the path. ask lists Ask Your GM numbers."""
    c.path(name=name, rating=rating, tags=tags, classes=[[base, 20], [path, 10]], pitch=pitch, online=online, round=rnd,
           build=build, levels=levels, items=items, weak=weak, eitr=eitr, ask=list(ask))


def make(S, ref):
    path, low = S.PATH, S.PATH.lower()
    art = 'an' if low[0] in 'aeiou' else 'a'
    P = R.PATHS[path]
    n_abil = len(mythic_tiers.names(path))
    g = Guide(
        cls=f'Mythic {path}', title=f'Mythic {path}', plural=f'mythic {low}s',
        tagline=S.TAGLINE, version=S.VERSION, date='December 2026',
        file_stem=f'MathFinder 1e Mythic {path} Guide', classes=[path],
        covers=['The mythic rules for players', 'Building a mythic character, step by step', f'All 3 {P["call"]} choices',
                f'All {n_abil} {low} path abilities', 'All 50 universal path abilities', f'Mythic feats for {low}s',
                f'Base classes for {art} {low}', f'{S.N_PATHS} Build Paths by tier', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'] + list(getattr(S, 'COVERS_EXTRA', [])),
        cover_motif=S.MOTIF, lvl_label='Tier', package=S.PACKAGE,
        cover_topics=f'Mythic rules · {P["call"][0].upper() + P["call"][1:]} · Path abilities · Mythic feats · Build Paths',
        community_note='',
        previous_version=getattr(S, 'PREVIOUS', ''),
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['The mythic rules, tiers and base mythic abilities', f'The {P["call"]} and every path ability',
                            'Universal path abilities', 'Mythic feats whose base feat EitR keeps unchanged', 'Base class ratings'],
    )
    chapters.contents(g)
    ask = R.ask_items(g, getattr(S, 'EXTRA_ASK', []))

    # How to use ---------------------------------------------------------------
    c = g.chapter('How to Use This Tome', 'Ratings, labels and the assumptions behind them', key='how-to-use', numbered=False)
    c.p(S.LEAD, 'lead')
    c.callout('tip', 'Quick start',
              f'New to mythic? Read [[ch:glance]] and [[ch:rules]], then follow the steps in [[ch:building]]. Already know the rules? Pick a Build Path '
              'from [[ch:build-paths]] and follow its tier table. Every name links to its rating, and every rating links to its rules on Archives of Nethys.')
    chapters.ratings_and_labels(c, f'mythic {low}s')
    c.callout('note', 'Standard assumptions',
              '**Tiers, not levels.** **Tier** under a name is the earliest mythic tier at which you can take it, and Build Path tables run from tier 1 to tier 10. '
              'You gain tiers from trials, and class levels from experience as usual.',
              '**Level and tier together.** The rules suggest a pace that keeps your tier at about half your character level, so tier 5 is about level 10 '
              'and tier 10 about level 20. The Build Paths assume that pace.',
              '**Base character.** 25-point buy and official races, built as normal: the base character comes first, and mythic power is added on top.',
              '**Sources:** official material only for every main rating. Third-party material appears only in teal, labelled THIRD-PARTY.',
              f'**Tier groups.** {mythic_tiers.SOURCE_NOTE}',
              '**No community ratings.** No community mythic guide was in the reference library used for this tome; every rating is the tome\'s own.',
              'Rules text comes from the reference files. The Index gives the file and lines of every rated entry so you can check it.')

    # At a glance ---------------------------------------------------------------
    c = g.chapter('Mythic at a Glance', f'What mythic is, how you get it, and where the {low} fits', key='glance')
    c.p('Mythic rules are an optional layer from **Mythic Adventures**. A mythic character keeps every class level, feat and item it would '
        'normally have, then adds a **mythic tier** (1 to 10) in a **mythic path**. Tiers are not levels: they come from **trials**, big story '
        'moments the GM sets, and you keep earning experience and class levels as normal. Each tier gives a path ability; alternate tiers give a '
        'mythic feat or +2 to an ability score; and every mythic hero has a daily pool of **mythic power** (3 + double the tier) that fuels surge '
        'and most mythic abilities. The Mythic Player\'s Guide covers every path.', 'body')
    c.h('The six paths')
    R.six_paths_table(c, bold=path)
    c.h(f'The {low} at a glance')
    c.table(['', 'In short'], [[f'**{k}**', v] for k, v in S.GLANCE], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p(f'What a mythic {low} does well, strongest first. [[ch:build-paths]] builds each one.', 'small')
    c.rated('role', S.ROLES)
    c.bottom(S.GLANCE_BOTTOM.format(**ask))

    R.rules_chapter(g, ask, path, S.BUDGET, caster=S.CASTER)
    R.building(g, ask, path, S.BUILDING)

    # Path features and tier-1 choice -------------------------------------------
    c = g.chapter(f'The {path} Path', f'Bonus hit points, the {P["call"]} and {P["cap"].lower()}', key='path')
    R.path_features(c, path)
    c.bullets([
        f'**Bonus hit points:** +{P["hp"]} hit points each {low} tier ({P["hp"] * 10} at tier 10). They stack, and don\'t count as Hit Dice.',
        f'**Path ability:** one each tier, from the {low} list ([[ch:abilities]]) or the universal list ([[ch:universal]]). '
        'Each can be taken once unless it says otherwise, and can never be changed.',
        f'**{P["cap"]} (tier 10):** {S.CAPSTONE}',
    ] + list(getattr(S, 'PATH_BULLETS', [])))
    c.h(P['call'][0].upper() + P['call'][1:])
    c.p(S.CALL_INTRO, 'small')
    c.rated('call', S.CALL)
    c.bottom(S.CALL_BOTTOM)

    # Path abilities --------------------------------------------------------------
    c = g.chapter(f'{path} Path Abilities', f'All {n_abil} in the reference files, rated', key='abilities')
    c.p(S.ABIL_INTRO + ' Each ability shows its minimum **Tier** (1st, 3rd or 6th group) under its name, with any class feature or source it needs.', 'small')
    es = []
    for title, intro, rows in S.ABILITIES:
        if title:
            c.h(title)
        if intro:
            c.p(intro, 'small')
        es += c.rated('ability', mythic_tiers.ability_rows(path, rows.format(**ask)), extra='req', sort=True)
    missing, extra = mythic_tiers.coverage(path, es)
    assert not missing and not extra, f'{path} abilities: missing {missing}, unknown {extra}'
    c.bottom(S.ABIL_BOTTOM)

    # Universal -----------------------------------------------------------------
    c = g.chapter('Universal Path Abilities', f'All 50 in the reference files, rated for {art} {low}', key='universal')
    c.p(f'Any mythic character can take these in place of a path ability. Abilities marked "needs" depend on a place or source in your campaign '
        f'(Ask Your GM #{ask["realms"]}). Godling abilities, for children of gods, are in the Mythic Player\'s Guide.', 'small')
    c.rated('universal', mythic_universal.rows(S.UNIVERSAL, ask['realms'], getattr(S, 'UNIVERSAL_NOTES', {})), extra='req', sort=True)
    c.bottom(S.UNIVERSAL_BOTTOM)

    # Mythic feats ----------------------------------------------------------------
    A = ask['eitr']
    c = g.chapter(f'Mythic Feats for {art} {path}', S.FEATS_SUB, key='feats')
    c.p('You get a mythic feat at tiers 1, 3, 5, 7 and 9 (a normal feat is also allowed). Most mythic feats need the normal feat first: plan '
        f'your normal feats so each mythic slot has something to upgrade. Feats {art} {low} would rarely take are left out here; the Mythic Feat '
        f'Guide rates all {len(mythic.feats())} in the reference files. A teal line shows what changes with The Elephant in the Room on (Ask Your GM #{A}).', 'small')
    c.rated('mythic', mythic_feat_rows.lines(A, S.FEATS), sort=True)
    c.bottom(S.FEATS_BOTTOM)

    # Base classes ----------------------------------------------------------------
    c = g.chapter(f'Base Classes for {art} {path}', f'Which classes get the most from the {low} path', key='classes')
    c.p(S.CLASSES_INTRO, 'small')
    c.rated('class', S.CLASSES, sort=True)

    for hook in getattr(S, 'EXTRA_CHAPTERS', []):
        hook(g, ask)

    # Build Paths -------------------------------------------------------------------
    c = g.chapter('Build Paths', S.PATHS_SUB, key='build-paths')
    c.p('Each path names the base class and character, then plans every tier: the path ability, the mythic feat (odd tiers) or +2 ability score '
        '(even tiers). Tier ≈ half your character level is the pace the rules suggest. Every path ability is placed at or after its tier group.', 'small')
    c.auto('path_index')
    S.build_paths(c, ask)
    probs = [f'{b.name}: {p}' for b in g.paths() for p in mythic_tiers.check_paths(b.levels, path) + mythic_tiers.check_feat_prereqs(b)]
    assert not probs, probs
    assert len(list(g.paths())) == S.N_PATHS, (len(list(g.paths())), S.N_PATHS)

    # Back matter ---------------------------------------------------------------------
    eitr_rows = [mythic_links(r, set(S.FEATS)) for r in mythic_eitr.ROWS] + list(getattr(S, 'EITR_EXTRA', [])) + [
        ['Mythic rules', 'Not mentioned anywhere in EitR.', f'Path abilities, the {P["call"]} and the base mythic abilities are unchanged.', '—']]
    chapters.back_matter(
        g, R.FAQS + list(getattr(S, 'FAQS', [])), R.TRAPS + list(S.TRAPS),
        [[a, b.format(**ask)] for a, b in R.GAMBIT + list(getattr(S, 'GAMBIT', []))],
        f'EitR never mentions mythic. Its effect on {art} {low} is through the feats that mythic feats build on: several are removed or merged, '
        f'so the matching mythic feats need a ruling (Ask Your GM #{A}). Path abilities and the base mythic rules are untouched.',
        eitr_rows,
        'No community mythic guide was in the reference library used for this tome.',
        'Build ideas come from the path ability and feat texts in the reference files. ' + mythic_tiers.SOURCE_NOTE)
    return g
