"""Cyphermage: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide, Hidden Middle Sea Magic)."""

NAME, PACKAGE, VERSION, MOTIF = 'Cyphermage', 'prestige_cyphermage', '1.1', 'book'
PREVIOUS = '1.0 (rules review: the sample build lists its cypher lore picks at cyphermage 7 and 9)'
TAGLINE = 'a short guide to the Cyphermage prestige class, the rune-scholar of scrolls and glyphs, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Cyphermage keeps full arcane casting at all ten levels and spends its features on written magic: nine picks of cypher lore that cast '
        'scrolls at your own caster level and save DC, extend them, scribe two a day, and find or dodge glyphs. It is a near-free prestige class '
        'for a wizard who lives on scrolls, if you can give up ten levels of school powers and two wizard bonus feats. Its entry feat, Cypher Magic, '
        'is [3.5e-era, reprinted]: first printed for 3.5 and reprinted in the Adventurer\'s Guide and Hidden Middle Sea World Guide.')

GLANCE = [
    ('Role', 'Arcane caster who turns scrolls into full-power spells.'),
    ('Best way in', 'Wizard 5 (enter at 6th): Scribe Scroll free at 1st, Cypher Magic at 1st or 3rd; 5 ranks in three Int skills set the timing.'),
    ('Strengths', 'No lost caster levels; scrolls at your caster level and save DC; extended and focused scrolls; two scrolls scribed a day; +5 against glyphs and symbols at 10th.'),
    ('Weaknesses', 'Most picks only help scrolls; wizard school powers, arcane bond level and two bonus feats stall; Hidden Sin Empire-flavored entry languages and setting ties.'),
]
BOTTOM = ('A good pick for a wizard who buys or scribes many scrolls. Enter at 6th as a wizard 5, take [[Cypher Lore]] picks such as enhance scroll '
          'and insightful scroll early, and treat cheap low-level scrolls as extra spells at full power.')

HOW = {
    'Feats': 'Cypher Magic [3.5e-era, reprinted] (Int 15) and Scribe Scroll: a wizard gets Scribe Scroll free at 1st.',
    'Languages': 'Two languages tied to Hidden Sin Empire or Hidden Frontier, such as Hidden Sin Empire, Hidden Frontier, Hidden Plateau Clans, Aklo, Draconic or Giant: Int bonus languages or Linguistics.',
    'Skills': 'Knowledge (arcana), Knowledge (history) and Linguistics, 5 ranks each: 5th level at the earliest.',
    'Spells': 'Cast arcane spells: any arcane caster from 1st level.',
}
ENTRY = dict(ranks={'Knowledge (arcana)': 5, 'Knowledge (history)': 5, 'Linguistics': 5}, feats=['Cypher Magic', 'Scribe Scroll'], spell={'arcane': 1},
             other=['two Hidden Sin Empire or Hidden Frontier languages'])

ROUTES = [
    dict(name='Wizard 5', how='Scribe Scroll free at 1st; all three skills are class skills. The standard route.', sequence=[['Wizard', 5]], bonus_feats={1: 1}),
    dict(name='Arcanist 5', how='All three skills are class skills; exploits stall, but casting does not.', sequence=[['Arcanist', 5]]),
    dict(name='Witch 5', how='Int-based, so Cypher Magic comes easily; hexes stall.', sequence=[['Witch', 5]]),
    dict(name='Sorcerer 5', how='Needs Int 15 for Cypher Magic, and the Knowledge skills are cross-class but for arcana.', sequence=[['Sorcerer', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. Spells per day: +1 level of an arcane spellcasting class at every level, so no caster levels are lost. '
                  'd6, 1/2 BAB, good Will, 4 + Int skills. The entry feat casts every scroll at +1 caster level.')
FEATURES = '''
4 | Cypher Lore | One pick at each level from 1st to 9th. The best: enhance scroll (your caster level) and insightful scroll (your save DC and feats), extended scroll and focused scroll (each a third of your level times a day), swift scrivener (two scrolls a day), analyze scroll, and swift scroll. Others find or delay glyphs, harden rune traps, or need 6th or 8th. | db=Cypher Lore
3 | Cypherlord | At 10th, +5 insight on saves against symbols, glyphs and written traps, and one swift-action lore becomes a free action. | db=Cypherlord (Su)
'''

FEEDERS = '''
4 | Wizard | Enters at 6th; Int drives the scroll DCs, but school powers and two bonus feats stall.
4 | Arcanist | Enters at 6th; more scrolls stretch a small number of slots; exploits stall.
3 | Witch | Enters at 6th; Int-based scroll DCs, but hexes stall.
2 | Sorcerer | Enters at 6th with Int 15; insightful scroll needs your casting stat, Charisma.
2 | Magus | Enters at 6th; the arcane pool and magus arcana stall.
'''

PATH_ROUTE = 'Wizard 5'
PATH = dict(
    name='Scroll sage', rating=3, tags=['casting', 'utility'],
    pitch='A human universalist wizard 5 who enters at 6th, keeps every caster level, and turns cheap scrolls into full-power spells.',
    online='Online at 6th (enhance scroll); insightful scroll at 7th; swift scrivener at 8th; cypherlord at 15th.',
    round='Cast your best prepared spell, or read a cheap scroll at your own caster level and DC with a swift action.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 19 (17 + 2), Wis 12, Cha 12.'),
           ('Classes', 'Wizard 5, Cyphermage 10, wizard 5.'),
           ('Languages', 'Hidden Frontier and Hidden Sin Empire from Intelligence.')],
    sequence=[['Wizard', 5], ['Cyphermage', 10], ['Wizard', 5]],
    multiclass='Wizard to 5, all ten cyphermage levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Scribe Scroll (bonus); Cypher Magic, Improved Initiative (human).'),
        (3, 'Wizard 3: Toughness.'),
        (5, 'Wizard 5: Craft Wondrous Item; Extend Spell (bonus). 5 ranks each in Knowledge (arcana), Knowledge (history) and Linguistics.'),
        (6, 'Cyphermage 1: cypher lore (enhance scroll).'),
        (7, 'Cyphermage 2: Spell Penetration. Cypher lore (insightful scroll).'),
        (8, 'Cyphermage 3: cypher lore (swift scrivener).'),
        (9, 'Cyphermage 4: Quicken Spell. Cypher lore (extended scroll).'),
        (10, 'Cyphermage 5: cypher lore (focused scroll).'),
        (11, 'Cyphermage 6: Greater Spell Penetration. Cypher lore (swift scroll).'),
        (12, 'Cyphermage 7: cypher lore (analyze scroll).'),
        (13, 'Cyphermage 8: Persistent Spell. Cypher lore (bypass symbol).'),
        (14, 'Cyphermage 9: cypher lore (defensive scrollcaster).'),
        (15, 'Cyphermage 10: Maximize Spell. Cypherlord: insightful scroll as a free action.'),
        (17, 'Wizard 7: Empower Spell.'),
        (19, 'Wizard 9: Iron Will.'),
        (20, 'Wizard 10: Craft Rod (bonus). Caster level 20; 9th-level arcane spells.'),
    ],
    items=[('Scrolls, many of them', 'Cheap low caster level scrolls become full-power spells.'),
           ('Headband of vast intelligence', 'Spell and insightful scroll DCs.'),
           ('Scroll box or handy haversack', 'Swift scroll makes retrieval free; keep them close.')],
    weak=['Most picks only help scrolls.',
          'Wizard school powers stay at 5th-level strength until 16th.',
          'Scrolls cost gold.'],
    eitr='',  # nothing depends on EitR: the path page says 'No change' and the EitR table leaves the path out
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the Cyphermage: Cypher Magic and Scribe Scroll are unchanged, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('lang', 'Hidden Sin Empire and Hidden Frontier languages',
     'Entry needs two languages tied to Hidden Sin Empire or Hidden Frontier. Agree which count in your campaign, and whether Hidden Sin Empire is available.'),
    ('focus', 'Hidden Sin Empire focus and specialists',
     'Hidden Sin Empire focus and Hidden Sin Empire specialists are defined in Hidden Middle Sea Magic, outside the reference files. Read them with your GM before picking that lore.'),
]
TRAPS = [
    ['The lores help all spells', 'Almost all of them work only on spells cast from scrolls.'],
    ['Enhance scroll works on every scroll', 'A third of your class level times a day (minimum 1), as a swift action.'],
    ['Cypherlord makes every lore free', 'It makes one swift-action lore a free action.'],
    ['Swift scrivener means unlimited scrolls', 'Two scrolls a day, worth 1,000 gp in total at most.'],
]
