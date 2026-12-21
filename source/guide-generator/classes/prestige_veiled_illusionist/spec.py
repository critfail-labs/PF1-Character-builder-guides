"""Veiled Illusionist: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Veiled Illusionist', 'prestige_veiled_illusionist', '1.0', 'book'
TAGLINE = 'a short guide to the Veiled Illusionist prestige class, the master of disguise who loses no spellcasting, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Veiled Illusionist is a full-casting illusion prestige class: every level adds spellcasting. A veil pool fuels disguise self as '
        'a spell-like ability that later fools sound, touch and even blindsight. Each veil adds a power: a free illusion spell every level, '
        'disguised casting, an SR reroll, swift-action concentration on figments and glamers, brief true seeing, and doubled illusions. At '
        '10th the disguise becomes real, as alter self or a cyclops or naga form. Entry needs Spell Focus (illusion), three skills and '
        'three illusion spells, one of 2nd level or higher.')

GLANCE = [
    ('Role', 'Illusionist and infiltrator who keeps full casting and gains a free, ever-better disguise.'),
    ('Best way in', 'Wizard 5 (enter at 6th): illusion spells early; the 5 ranks in Bluff and Disguise set the pace.'),
    ('Strengths', 'No caster level lost; a free illusion spell added to your list or book every level; gnome veil makes concentration a swift action; cyclops veil gives true seeing on demand.'),
    ('Weaknesses', 'Bluff and Disguise are cross-class for a wizard; the veil pool is small (class level + a mental modifier); many powers matter only in intrigue.'),
]
BOTTOM = ('A strong pick for an illusionist: enter at 6th, lose nothing, and use [[Hidden Illusion Goddess\'s Veils]] for free spells, swift concentration '
          'and true seeing while the [[Veil Pool]] keeps a disguise up all day.')

HOW = {
    'Feats': 'Spell Focus (illusion): one feat, open at 1st.',
    'Skills': 'Bluff and Disguise 5 ranks, Knowledge (arcana) 2 ranks: 5th level at the earliest. Bluff and Disguise are cross-class for wizards.',
    'Spells': 'Cast three different illusion spells, one of 2nd level or higher: wizard 3, sorcerer or bard 4.',
}
ENTRY = dict(ranks={'Bluff': 5, 'Disguise': 5, 'Knowledge (arcana)': 2}, feats=['Spell Focus'], spell={'arcane': 2},
             other=['three illusion spells, one of 2nd level or higher'])

ROUTES = [
    dict(name='Wizard 5', how='An illusion school fits; Bluff and Disguise are cross-class; school powers and bonus feats stall.', sequence=[['Wizard', 5]]),
    dict(name='Bard 5', how='Bluff and Disguise are class skills and bards cast many illusions; performances stall.', sequence=[['Bard', 5]]),
    dict(name='Sorcerer 5', how='Bluff is a class skill; three illusion spells known by 5th costs choices; bloodline powers stall.', sequence=[['Sorcerer', 5]]),
    dict(name='Arcanist 5', how='Prepares from a spellbook, so the human veil\'s spells go straight in; exploits stall.', sequence=[['Arcanist', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. Spells: +1 level of a spellcasting class at every level. d6, 1/2 BAB, good Will, 2 + Int skills.')
FEATURES = '''
4 | Hidden Illusion Goddess\'s Veils | A veil at 1st and every even level, each with a power: a free illusion spell each level (human), disguised casting (halfling), SR reroll (elf), swift concentration (gnome), true seeing (cyclops), doubled illusions (naga). | db=Hidden Illusion Goddess’s Veils
4 | Veil Pool | Class level + Wis, Int or Cha points a day; 1 point for disguise self as a spell-like ability lasting hours; fools sound at 3rd, touch at 5th, blindsight and scent at 9th. | db=Veil Pool (Sp)
4 | True Veil | At 10th, the disguise becomes a polymorph: alter self, or a cyclops or naga form with bonuses and movement. | db=True Veil
2 | Quick Veil | At 5th, assume or change the disguise as a move action; a swift action at 7th. | db=Quick Veil
'''

FEEDERS = '''
5 | Wizard | Full casting, illusion school, and the human veil adds spells to the book; Bluff and Disguise are cross-class.
4 | Bard | Bluff and Disguise fit and bards love illusions; performances stall.
3 | Arcanist | Like a wizard, from a spellbook; exploits stall.
3 | Sorcerer | Bluff fits; the human veil adds spells known; bloodline powers stall.
2 | Mesmerist | Social skills fit, but its psychic spell list is thin on illusions and tricks stall.
'''

PATH_ROUTE = 'Wizard 5'
PATH = dict(
    name='Thousand faces', rating=4, tags=['casting', 'skills'],
    pitch='A human illusionist wizard 5 who enters at 6th, keeps every caster level, takes all ten veils, and finishes as a wizard.',
    online='Online at 6th (veil pool, a free illusion spell each level); disguised casting at 7th; swift concentration at 11th; true seeing at 13th; true veil at 15th.',
    round='Cast a major illusion or a control spell; keep figments up with a swift action; use true seeing on demand against invisible foes.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 18 (16 + 2), Wis 12, Cha 14.'),
           ('Classes', 'Wizard (illusion school) 5, Veiled Illusionist 10, wizard 5.'),
           ('Alignment', 'Any.')],
    sequence=[['Wizard', 5], ['Veiled Illusionist', 10], ['Wizard', 5]],
    multiclass='Wizard to 5, all ten veiled illusionist levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Spell Focus (illusion), Improved Initiative (human); Scribe Scroll (bonus).'),
        (3, 'Wizard 3: Greater Spell Focus (illusion). 2nd-level spells.'),
        (5, 'Wizard 5: Spell Penetration; Extend Spell (bonus). 5 ranks in Bluff and Disguise, 2 in Knowledge (arcana).'),
        (6, 'Veiled Illusionist 1: veil pool, human veil.'),
        (7, 'Veiled Illusionist 2: Persistent Spell. Halfling veil.'),
        (8, 'Veiled Illusionist 3: veil pool (auditory).'),
        (9, 'Veiled Illusionist 4: Quicken Spell. Elf veil.'),
        (10, 'Veiled Illusionist 5: quick veil (move), veil pool (tactile).'),
        (11, 'Veiled Illusionist 6: Greater Spell Penetration. Gnome veil.'),
        (12, 'Veiled Illusionist 7: quick veil (swift).'),
        (13, 'Veiled Illusionist 8: Toughness. Cyclops veil.'),
        (15, 'Veiled Illusionist 10: Iron Will. Naga veil, true veil.'),
        (17, 'Wizard 7: Combat Casting.'),
        (19, 'Wizard 9: Maximize Spell.'),
        (20, 'Wizard 10: Heighten Spell (bonus). Wizard caster level 20; 9th-level spells.'),
    ],
    items=[('Headband of vast intelligence', 'Spells, DCs and the veil pool if you pick Int.'),
           ('Hat of disguise', 'A backup disguise when the pool runs dry.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Arcane school powers and bonus feats stall for ten levels.',
          'The veil pool is small for all the powers that share it.',
          'Bluff and Disguise are cross-class.'],
    eitr='',
    ask=[1],
)

EITR_INTRO = ('EitR does not change Spell Focus (it names "an arcane school of magic", so a divine caster should ask), and entry does not change. '
              'Nothing in the sample build depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('veil', 'True veil forms and the cyclops and naga veils',
     'True veil gives a cyclops or naga form some abilities "possessed by the creature whose form she has taken", from a fixed list. Agree with your GM which cyclops and naga stat blocks set those abilities.'),
]
TRAPS = [
    ['Hidden Illusion Goddess\'s veils use extra points to change race', 'Switching veils while already disguised is free and costs no more points.'],
    ['The human veil learns the spell automatically', 'It adds an illusion spell to your class list at its level; only if it is already on your list does it go into your book, familiar or spells known.'],
    ['Quick veil speeds up spellcasting', 'It speeds only the veil pool disguise.'],
    ['The disbelief DC is fixed', 'It is 15 + the points still left in your veil pool, so spending points lowers it.'],
]
