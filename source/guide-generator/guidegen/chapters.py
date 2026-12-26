"""Chapters every class tome shares. A class package passes in only what differs.

Keys used here are referenced by the renderer's footer and by the exporter, so keep them:
sec-contents, sec-how-to-use, sec-build-paths, sec-samples, sec-faqs, sec-gambit,
sec-the-elephant-in-the-room, sec-ask-your-gm, sec-sources, sec-index.
"""
import json

from .dsl import Table, PACKAGE_TOKEN

STANDARD_ASK = {
    'race': ('Custom races and the level-12 standard',
             'The sample builds use a 25 RP custom race with the Advanced ability score quality, which needs the advanced or monstrous '
             'power level. Confirm custom races at any other table.'),
    'hp': ('Hit points',
           'RAW hit points are rolled. The samples show the average rounded down (RAW) and the Gambit HOUSE RULE value '
           '(average rounded up after 1st). Confirm which your table uses.'),
    'crafting': ('Crafting time and discounts',
                 'The level-12 standard ignores crafting time. In a normal campaign crafting takes 1 day per 1,000 gp of price; agree how much '
                 'downtime you get and whether crafted items cost half price.'),
}


def article(word):
    """'a' or 'an' before a class name ('an antipaladin', 'an oracle', 'a cavalier')."""
    return 'an' if word[:1].lower() in 'aeiou' else 'a'


def contents(g):
    """The Contents page: must be the first chapter after the cover."""
    g.chapter('Contents', '', key='contents', numbered=False, in_json=False)


def progression_table(ref, cls, casting=True):
    """Class table straight from builder-ref: BAB, saves, special and (for casters) spells per day."""
    k = ref.klass(cls)['rec']
    rows = []
    for lvl, bab, f, r, w, special in k['prog']:
        row = [str(lvl), f'+{bab}', f'+{f}', f'+{r}', f'+{w}']
        if casting:
            spd = (k.get('spd') or {}).get(str(lvl), [])
            row.append('/'.join(str(x) for x in spd if x is not None) or '—')
        rows.append(row + [special.replace('—', '')])
    if casting:
        first = k.get('spd_from', 0)       # 0 for classes with cantrips or orisons, 1 for the bard, ranger, paladin, sorcerer table
        ords = ['0', '1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th']
        return Table(['Lvl', 'BAB', 'Fort', 'Ref', 'Will', 'Spells/day: ' + '/'.join(ords[first:first + 3]) + '/…', 'Special'], rows,
                     [0.05, 0.08, 0.06, 0.06, 0.06, 0.25, 0.44])
    return Table(['Lvl', 'BAB', 'Fort', 'Ref', 'Will', 'Special'], rows, [0.05, 0.12, 0.06, 0.06, 0.06, 0.65])


def ratings_and_labels(c, noun, doc='tome', faq=True):
    """The rating scale and label key tables. noun: who the ratings are for, plural ('wizards', 'mythic champions').
    doc: what the document calls itself ('tome', or 'guide' for the general guides). faq=False for a guide with no official FAQs chapter."""
    c.table(['Rating', 'What it means'], [
        ['{{rating:5}}', 'Build-defining. Plan around it.'],
        ['{{rating:4}}', f'Excellent for most {noun} who can use it.'],
        ['{{rating:3}}', 'Solid; worth a slot in the right build.'],
        ['{{rating:2}}', 'For a narrow build or campaign.'],
        ['{{rating:1}}', 'Better options exist, or it does not work the way it looks. The note says why.'],
    ], [0.22, 0.78], small=False)
    c.table(['Label', 'What it means'], [
        ['{{label:eitr}}',
         '**The Elephant in the Room** (Mammoth Island, 2021) is a third-party feat overhaul. It is **off by default**: every main rating '
         'assumes official rules only. A teal line under an entry gives its rating with EitR on. '
         '[[ch:the-elephant-in-the-room|The Elephant in the Room chapter]] lists everything in this ' + doc + ' that depends on it.'],
        *([['{{label:faq}}', f'An official FAQ answer changes or clarifies the entry. [[ch:faqs|The official FAQs chapter]] summarizes the ones {noun} need.']] if faq else []),
        ['{{label:house}}', 'A Gambit table rule ([[ch:gambit]]). Shown beside the rules-as-written number, never in place of it.'],
        ['{{label:ask}}', 'Tables disagree or the rules are unclear. Each one is numbered and explained in [[ch:ask-your-gm]].'],
        ['[3.5e-era, reprinted]', 'D&D 3.5-era material that MathFinder reprinted (shown in grey under the name).'],
    ], [0.24, 0.76], small=False)


def how_to_use(g, intro, lvl_note, extra_assumptions=()):
    """Ratings, labels and standard assumptions. intro is the class's lead paragraph."""
    cls = g.cls.lower()
    c = g.chapter('How to Use This Tome', 'Ratings, labels and the assumptions behind them', key='how-to-use', numbered=False)
    c.p(intro, 'lead')
    c.callout('tip', 'Quick start',
              f'New to the {cls}? Read the {g.cls} at a Glance ([[ch:glance]]), pick a Build Path from the table there, and follow its level table. '
              'Every name in that table links to its rating, and every rating links to its rules' + (' online.' if g.third_party else ' on Archives of Nethys.'))
    ratings_and_labels(c, g.cls_plural, g.noun)
    c.callout('note', 'Standard assumptions',
              '**Ability scores:** 25-point buy (the level-12 standard), every score 8 to 18 before race. Other arrays are in [[ch:abilities]].',
              ('**Race:** official races, or a custom race of 25 RP for the sample builds.' if g.has_samples else '**Race:** official races.'),
              '**Wealth:** 108,000 gp at 12th level and 880,000 gp at 20th (the wealth-by-level figures this project uses; the table itself is not in the reference files).',
              _source_note(g),
              f'**Lvl** {lvl_note}',
              (f'{g.community_note} They sit under the entry name in small type. They are opinions, not rules; the squares are this {g.noun}\'s own ratings.'
               if g.community_note else f'**Ratings** are this {g.noun}\'s own; no community ratings appear.'),
              *extra_assumptions,
              'Rules text comes from the reference files. The Index gives the file and lines of every rated entry so you can check it.')
    return c


def _source_note(g):
    if g.third_party:
        return (f'**Sources:** the {g.cls.lower()}, its options and its own feats are THIRD-PARTY material from {g.third_party["book"]}. Everything '
                'else behind a main rating is official material. The Elephant in the Room is a separate third-party option and appears only in teal.')
    return '**Sources:** official material only for every main rating. Third-party material appears only in teal, labelled THIRD-PARTY.'


def path_list_intro(g, c):
    n = len(list(g.paths())) or 'Several'
    c.p(f'{n} ways to play {article(g.cls)} {g.cls.lower()}, each a half to a full page in [[ch:build-paths]] with the race, scores, choices, feats, spells, items '
        'and level-by-level picks. Click a name to jump to it.', 'small')
    c.auto('path_index')


def samples(g, builds_json, intro, tactics, ask=None, subtitle=None):
    """Sample builds in builder format, loaded from one json file (or a list of them) kept in the class package.
    tactics: one list of bullet lines per build, in file order."""
    c = g.chapter('Sample Builds', subtitle or f'A finished {g.cls.lower()} at 12th and 20th level, as the builder shows it', key='samples')
    builds = []
    for path in ([builds_json] if isinstance(builds_json, str) else builds_json):
        with open(path, encoding='utf-8') as fh:
            builds += json.load(fh)
    which = 'either build' if len(builds) == 2 else 'any of these builds'
    c.p(f'{intro} Load {which} in the character builder from its Start tab. For other builds, start from a Build Path.', 'small')
    assert len(tactics) == len(builds), f'samples: {len(builds)} builds but {len(tactics)} tactics lists'
    g.builds = builds
    for b, t in zip(builds, tactics):
        c.sample(b, t)
    return c


def faqs(g, items):
    """items: [(title, summary, [entry names])]. Every summary must come from the reference files' FAQ text."""
    c = g.chapter(f'Official FAQs Every {g.cls} Needs', 'Official answers that change how the class plays', key='faqs')
    c.p('Short summaries. Every rated entry with a FAQ carries the salmon OFFICIAL FAQ tag; the full answer is on Archives of Nethys through the entry\'s link.', 'small')
    g.faqs = list(items)
    c.auto('faq_list')
    return c


def traps(g, rows):
    c = g.chapter('Traps and Common Misreadings', f'Rules that {g.cls_plural} often get wrong', key='traps')
    c.table(['The misreading', 'What the rules say'], rows, [0.36, 0.64], small=False)
    return c


GAMBIT_COMMON = [
    ['Hero points, background skills, race points capped at 25', 'The level-12 standard already uses 25 RP. Background skills give extra ranks for Knowledge, Craft, Perform and similar skills.'],
    ['**The Elephant in the Room is in use**', 'At the Gambit table, read every teal EitR line as the live rating. The Elephant in the Room chapter lists what changes.'],
    ['Third-party material is banned until asked', 'EitR is the exception (it is listed as in use).'],
    ['Firearms are simple weapons and cost a tenth', 'Any character can use firearms up to advanced without a feat, and guns are cheap.'],
    ['Any favored class bonus, regardless of race, "within reason"', 'Pick the best favored class bonus for your build.'],
    ['HP on level-up: average rounded up after 1st', 'The sample builds show this as the HOUSE RULE value beside the RAW number.'],
]


def gambit(g, rows):
    """rows: class-specific [rule, what it means] rows, added after the common ones."""
    c = g.chapter(f'Gambit House Rules for {article(g.cls)} {g.cls}', 'Only for the Gambit campaign; every line is a HOUSE RULE', key='gambit')
    c.callout('house', 'House rules (Gambit only)',
              'These come from the Gambit home rules (Discord). They apply only to Gambit characters, never to the main ratings.')
    common = [r if g.has_samples or 'sample builds' not in r[1] else [r[0], 'Add it to your own hit point total.'] for r in GAMBIT_COMMON]
    if g.third_party:     # the class itself needs the GM's yes
        common = [[r[0], f'The {g.cls.lower()} is third-party material, so ask before you play one. EitR is the exception (it is listed as in use).']
                  if r[0].startswith('Third-party') else r for r in common]
    c.table(['House rule', f'What it means for {article(g.cls)} {g.cls.lower()}'], common + list(rows), [0.36, 0.64], small=False)
    return c


def eitr(g, intro, rows):
    """rows: [EitR change, what it does, effect on this class, where in EitR]."""
    c = g.chapter('The Elephant in the Room',
                  f'THIRD-PARTY · what changes for {article(g.cls)} {g.cls.lower()}, and what depends on it',
                  key='the-elephant-in-the-room')
    c.callout('eitr', 'THIRD-PARTY · off by default',
              '**The Elephant in the Room: Feat Taxes in MathFinder** (Mammoth Island, 2021) is a third-party rework of the Core Rulebook feat tree. '
              'It is not official content and is OFF unless your GM uses it (it is ON at the Gambit table). ' + intro)
    c.table(['EitR change', 'What it does', f'Effect on {article(g.cls)} {g.cls.lower()}', 'Where in EitR'], rows, [0.2, 0.27, 0.38, 0.15])
    c.h(f'What in this {g.noun} depends on EitR')
    c.p(f'Every entry, Build Path and plan whose rating or advice changes with EitR on. Nothing else in the {g.noun} changes.', 'small')
    c.auto('eitr_table')
    return c


def ask_gm(g):
    c = g.chapter('Ask Your GM', 'Rulings to settle before the campaign starts', key='ask-your-gm')
    c.p('Each entry that depends on one of these carries an ASK YOUR GM tag that links here; the list under each item links back.', 'small')
    c.auto('ask_list')
    return c


def sources(g, community, ideas):
    c = g.chapter('Sources and Method', 'Where every rating and rule came from', key='sources')
    c.bullets([
        '**Rules text** comes from the reference files (builder-ref, generated from the Markdown masters in Reference files). Every rated name was checked '
        'against it by the build; the Index gives each entry\'s file and lines.',
        *([f'**The class** is from {g.third_party["book"]}, used under the Open Game License. Its rules text is from {g.third_party["url"]}. '
           f'Copyright notice: {g.third_party["section15"]}.'] if g.third_party else []),
        f'**Ratings** are this {g.noun}\'s own. {community} No RPGBOT text or ratings appear anywhere.',
        f'**Build Paths** were checked against the reference files for every feat, spell, item and archetype they name. {ideas}',
        '**The Elephant in the Room** content comes from the EitR PDF in Reference files and is labelled THIRD-PARTY wherever it appears.',
        '**Gambit house rules** come from Gambit-Home-Rules.pdf and are labelled HOUSE RULE.',
        '**Wealth by level** (108,000 gp at 12th, 880,000 gp at 20th) is the project standard; the table itself is not in the reference files.',
        '**Made by** the shared class guide generator (source\\class-guides\\), from classes\\' + PACKAGE_TOKEN + '\\. Rebuild with build_guide.py.',
    ])
    return c


def index(g):
    c = g.chapter('Index', 'Every rated entry, its rating and page', key='index')
    c.auto('index')
    return c


def back_matter(g, faq_items, trap_rows, gambit_rows, eitr_intro, eitr_rows, community, ideas):
    """The standard closing chapters, in order."""
    faqs(g, faq_items)
    traps(g, trap_rows)
    gambit(g, gambit_rows)
    eitr(g, eitr_intro, eitr_rows)
    ask_gm(g)
    sources(g, community, ideas)
    index(g)
