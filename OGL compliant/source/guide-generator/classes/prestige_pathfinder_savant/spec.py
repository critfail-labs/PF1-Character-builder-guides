"""MathFinder Savant: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide; Seekers of Secrets)."""

NAME, PACKAGE, VERSION, MOTIF = 'MathFinder Savant', 'prestige_pathfinder_savant', '1.0', 'book'
TAGLINE = 'a short guide to the MathFinder Savant prestige class, the scholar of magic items and spells, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The MathFinder Savant is a d6, 1/2 BAB caster with good Will that keeps spellcasting at nine of ten levels. Every level after '
        'the first adds a spell from any class\'s list to your own, and it adds item tricks: taking 10 on Use Magic Device, using your '
        'caster level for scrolls and wands, swift identify, analyze dweomer, silent item use and spells, converting prepared spells '
        'into dispel magic, and an attuned item that uses your caster level. Entry needs Magical Aptitude, an item creation feat, three '
        'skills and 2nd-level spells.')

GLANCE = [
    ('Role', 'Full caster who borrows spells from other lists and masters magic items.'),
    ('Best way in', 'Wizard 5 (enter at 6th): Scribe Scroll at 1st meets the item creation feat; Use Magic Device is cross-class.'),
    ('Strengths', 'Spells at levels 2 to 10; esoteric magic adds nine spells from any list; scroll master uses your caster level; dispelling master turns prepared spells into dispel magic.'),
    ('Weaknesses', 'Loses one caster level; Magical Aptitude is a weak feat spent for entry; school powers stall; many features are utility.'),
]
BOTTOM = ('A solid pick for a wizard who loves magic items: enter at 6th, lose one caster level, and use [[Esoteric Magic]] to borrow '
          'key spells from other lists while [[Scroll Master]] and [[Dispelling Master]] add flexibility.')

HOW = {
    'Feats': 'Magical Aptitude and any item creation feat: two feats. A wizard\'s free Scribe Scroll counts.',
    'Skills': 'Knowledge (arcana) 5, Spellcraft 5 and Use Magic Device 5 ranks: 5th level at the earliest.',
    'Special': 'Cast 2nd-level spells: wizard or cleric 3, sorcerer or bard 4.',
}
ENTRY = dict(ranks={'Knowledge (arcana)': 5, 'Spellcraft': 5, 'Use Magic Device': 5}, feats=['Magical Aptitude', 'Scribe Scroll'],
             spell={'any': 2})

ROUTES = [
    dict(name='Wizard 5', how='Scribe Scroll free at 1st; Use Magic Device is cross-class; school powers stall.', sequence=[['Wizard', 5]]),
    dict(name='Sorcerer 5', how='Use Magic Device is a class skill; dispelling master adds dispel magic to spells known.', sequence=[['Sorcerer', 5]]),
    dict(name='Bard 5', how='Every skill is a class skill; performance stalls.', sequence=[['Bard', 5]]),
    dict(name='Cleric 5', how='Spellcraft and Knowledge (arcana) fit; Use Magic Device is cross-class; channel stalls.', sequence=[['Cleric', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. Spells: +1 level of an existing spellcasting class at levels 2 to 10. d6, 1/2 BAB, good Will, 2 + Int skills.')
FEATURES = '''
5 | Esoteric Magic | From 2nd, each level, add a spell from any class\'s list to your main class list (1 level higher if your class could not cast it). | db=Esoteric Magic (Ex)
4 | Scroll Master | At 3rd, use your caster level, not the item\'s, for scrolls and other spell-completion items. | db=Scroll Master (Su)
4 | Dispelling Master | At 7th, convert prepared spells of 3rd+ into dispel magic and 6th+ into greater dispel magic; spontaneous casters learn both. | db=Dispelling Master (Su)
3 | Item Master | At 10th, attune one noncharged activated item so it uses your caster level. | db=Item Master (Su)
3 | Adept Activation | Always take 10 on Use Magic Device (not when activating blindly), and a natural 1 is not an automatic failure. | db=Adept Activation (Ex)
3 | Silence Master | At 6th, activate items silently; three times a day, cast a spell of 6th level or lower as if silent. | db=Silence Master (Su)
3 | Spellcasting Master | At 9th, three times a day as a swift action, your spells that round do not provoke, and concentration spells linger. | db=Spellcasting Master (Ex)
2 | Master Scholar | + half class level on Knowledge (arcana), Spellcraft and Use Magic Device; take 10 on the first two at any time. | db=Master Scholar (Ex)
2 | Quick Identification | At 4th, identify as a swift action once a day per 2 class levels. | db=Quick Identification (Sp)
2 | Analyze Dweomer | At 6th, analyze dweomer for class level rounds a day. | db=Analyze Dweomer (Sp)
1 | Glyph-Finding | At 2nd, find writing-based magical traps with Spellcraft. | db=Glyph-Finding (Ex)
1 | Sigil Master | At 5th, + class level on saves against writing-based traps, and a save avoids triggering them. | db=Sigil Master (Su)
1 | Symbol Master | At 8th, +2 to your symbol spells\' DCs, and once a day double sigil master against a symbol. | db=Symbol Master (Su)
'''

FEEDERS = '''
4 | Wizard | Scribe Scroll is free and dispelling master converts prepared spells; one caster level is lost.
4 | Sorcerer | Use Magic Device fits, and esoteric magic widens a small list of spells known.
3 | Bard | Every skill fits; performance stalls.
2 | Cleric | Spells climb, but Use Magic Device is cross-class and channel stalls.
'''

PATH_ROUTE = 'Wizard 5'
PATH = dict(
    name='Lodge scholar', rating=3, tags=['casting', 'utility'],
    pitch='A human wizard 5 who enters at 6th, borrows spells from other lists, masters scrolls and wands, and finishes as a wizard.',
    online='Online at 6th (adept activation); esoteric magic from 7th; scroll master at 8th; analyze dweomer at 11th; dispelling master at 12th.',
    round='Cast your prepared spells; use scrolls and wands at your own caster level; convert a spare slot into dispel magic when needed.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 16, Int 18 (16 + 2), Wis 12, Cha 10.'),
           ('Classes', 'Wizard 5, MathFinder Savant 10, wizard 5.'),
           ('Lodge', 'Any MathFinder lodge.')],
    sequence=[['Wizard', 5], ['MathFinder Savant', 10], ['Wizard', 5]],
    multiclass='Wizard to 5, all ten savant levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Magical Aptitude, Improved Initiative (human); Scribe Scroll (bonus).'),
        (3, 'Wizard 3: Spell Focus (conjuration).'),
        (5, 'Wizard 5: Augment Summoning; Craft Wondrous Item (bonus). 5 ranks each in Knowledge (arcana), Spellcraft and Use Magic Device.'),
        (6, 'MathFinder Savant 1: adept activation, master scholar.'),
        (7, 'MathFinder Savant 2: Extend Spell. Esoteric magic, glyph-finding.'),
        (8, 'MathFinder Savant 3: scroll master.'),
        (9, 'MathFinder Savant 4: Spell Penetration. Quick identification.'),
        (10, 'MathFinder Savant 5: sigil master.'),
        (11, 'MathFinder Savant 6: Quicken Spell. Analyze dweomer, silence master.'),
        (12, 'MathFinder Savant 7: dispelling master.'),
        (13, 'MathFinder Savant 8: Greater Spell Penetration. Symbol master.'),
        (14, 'MathFinder Savant 9: spellcasting master.'),
        (15, 'MathFinder Savant 10: Iron Will. Item master.'),
        (17, 'Wizard 7: Toughness.'),
        (19, 'Wizard 9: Combat Casting.'),
        (20, 'Wizard 10: Maximize Spell (bonus). Wizard caster level 19; 9th-level spells.'),
    ],
    items=[('Headband of vast intelligence', 'Spells and DCs.'),
           ('Wand and scroll collection', 'Scroll master and adept activation pay off.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['One caster level is lost, at 1st.',
          'Arcane school powers and arcane bond stall for ten levels.',
          'Magical Aptitude is spent only for entry.'],
    eitr='',
    ask=[1],
)

EITR_INTRO = ('EitR does not change Magical Aptitude or item creation feats, so entry does not change. Nothing in the sample build depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('esoteric', 'Which spells esoteric magic can add',
     'Esoteric magic adds a spell from any class\'s list. Agree with your GM on limits, such as spells tied to another class\'s features, before you plan around them.'),
]
TRAPS = [
    ['Esoteric magic starts at 1st', 'It starts at 2nd, one spell per level after the first.'],
    ['Adept activation lets you take 10 when activating blindly', 'Not when activating an item blindly.'],
    ['Dispelling master works for any caster', 'Prepared casters convert slots; spontaneous casters instead add dispel magic and greater dispel magic to spells known.'],
    ['Spells advance at every level', 'Levels 2 to 10 only; 1st adds none.'],
]
