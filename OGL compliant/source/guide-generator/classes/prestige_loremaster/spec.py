"""Loremaster: content. Rules from classes/prestige.md (builder-ref text, CRB pg. 385)."""

NAME, PACKAGE, VERSION, MOTIF = 'Loremaster', 'prestige_loremaster', '1.2', 'book'
PREVIOUS = '1.1 (third rules pass: sample level table listed 19th before 18th)'
TAGLINE = 'a short guide to the loremaster prestige class, the scholar-caster, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The loremaster is a caster who keeps full spellcasting at every level and trades the base class\'s later features for secrets (small save, attack, '
        'AC or feat bonuses), a big Knowledge bonus and, at 10th, legend lore or analyze dweomer once a day. Entry is slow: 7 ranks in two Knowledge skills '
        'means 8th level at the earliest, and four feats are spoken for.')

GLANCE = [
    ('Role', 'Knowledge expert and full caster: the party\'s answer to "what is that?", with no loss of spell levels.'),
    ('Best way in', 'Wizard 7 (enter at 8th). A cleric or witch 7 also qualifies; spontaneous casters need seven divination spells known.'),
    ('Strengths', 'Ten of ten caster levels; lore adds half your level to Knowledge checks and lets you make them untrained; secrets add saves, a feat or Toughness.'),
    ('Weaknesses', 'You give up the base class\'s features after 7th (wizard bonus feats and school powers, cleric domains); the secrets are small; d6 and half BAB.'),
]
BOTTOM = ('A fair choice for a wizard who wants to be the party\'s scholar without losing a caster level. Enter at 8th as a wizard 7: you already have the item creation '
          'and metamagic feats. The cost is the wizard\'s later bonus feats and school powers.')

HOW = {
    'Skills': 'Seven ranks in each of two Knowledge skills: character level 7. Wizards have both as class skills and the Int to spare.',
    'Feats': 'Three metamagic or item creation feats (a wizard\'s Scribe Scroll counts) plus Skill Focus in one Knowledge skill.',
    'Spells': 'Seven different divination spells you can cast, one of 3rd level or higher: a prepared caster with a full list has them by 5th; a spontaneous caster must choose them as spells known.',
}
ENTRY = dict(ranks={'Knowledge (arcana)': 7, 'Knowledge (history)': 7}, feats=['Skill Focus'], more_feats=3, spell={'any': 3},
             other=['seven divination spells, one of 3rd level or higher'])

ROUTES = [
    dict(name='Wizard 7', how='Scribe Scroll at 1st and a bonus feat at 5th cover two of the three metamagic or item creation feats.',
         sequence=[['Wizard', 7]], bonus_feats={1: 1, 5: 1}),
    dict(name='Cleric 7', how='The cleric list has the divinations; the four feats take all four general slots by 7th.', sequence=[['Cleric', 7]]),
    dict(name='Witch 7', how='As the wizard, without the bonus feats.', sequence=[['Witch', 7]]),
    dict(name='Sorcerer 7', how='Seven divinations must be among your spells known: a heavy cost.', sequence=[['Sorcerer', 7]]),
]

FEATURES_INTRO = 'No new weapon or armor proficiencies. Every level adds +1 level of spellcasting to a spellcasting class you had before.'
FEATURES = '''
5 | Spells per Day/Spells Known | +1 level of spellcasting at all ten levels. | db=Spells per Day/Spells Known
4 | Lore | At 2nd, add half your loremaster level to all Knowledge checks and make them untrained. Stacks with bardic knowledge. |
3 | Secret | At 1st, 3rd, 5th, 7th and 9th, one secret your loremaster level plus Int modifier allows: 4 ranks in a skill you lack, Toughness, +2 on one save, +1 attack, +1 dodge AC, any one feat (at 8+), or a bonus 1st- or 2nd-level spell. No secret twice. |
3 | True Lore | At 10th, once a day, legend lore (casting time 1 minute) or analyze dweomer. | db=True Lore (Ex)
2 | Greater Lore | At 6th, +10 on Spellcraft checks to identify a magic item's properties. | db=Greater Lore (Ex)
1 | Bonus Languages | Learn any new language at 4th and 8th. |
'''

FEEDERS = '''
4 | Wizard | Two Knowledge skills, Int for ranks and secrets, and bonus feats for the item creation and metamagic requirement.
3 | Cleric | Full divine list including divinations; domain powers stop after 7th.
3 | Witch | Wizard timing; hexes stall.
2 | Arcanist | Spellbook from the wizard list with no limit on spells in it; the limit is how many it can prepare each day. Exploits stall.
2 | Oracle | Spontaneous: seven divinations among few spells known.
1 | Sorcerer | As the oracle, and its bloodline stalls.
'''

PATH_ROUTE = 'Wizard 7'
PATH = dict(
    name='Wizard sage', rating=3, tags=['utility', 'knowledge'],
    pitch='A human wizard 7 who enters at 8th, takes all ten loremaster levels, and finishes with full 9th-level casting and the best Knowledge checks in the party.',
    online='Enters at 8th; lore at 9th; true lore at 17th; full casting throughout.',
    round='Cast as a wizard. Out of combat, identify monsters, items and history with Knowledge checks no one else can match.',
    build=[('Race', 'Human: a bonus feat and +2 Int.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 18 (16 + 2), Wis 14, Cha 12.'),
           ('Classes', 'Wizard 7, loremaster 10, wizard 3. Arcane caster level 20 at 20th.'),
           ('Skills', 'Knowledge (arcana) and Knowledge (history) to 7 ranks by 7th.'),
           ('Wizard', 'Divination school (or any school with seven divinations prepared from your book).')],
    sequence=[['Wizard', 7], ['Loremaster', 10], ['Wizard', 3]],
    multiclass='Wizard to 7, all ten loremaster levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Scribe Scroll (bonus), Extend Spell, Skill Focus (Knowledge (arcana)) (human).'),
        (3, 'Wizard 3: Craft Wondrous Item.'),
        (5, 'Wizard 5: Craft Wand (bonus), Spell Focus (conjuration). 3rd-level arcane spells (clairaudience/clairvoyance).'),
        (7, 'Wizard 7: Improved Initiative. Seven divinations in your spellbook.'),
        (8, 'Loremaster 1: secret (Toughness or a save).'),
        (9, 'Loremaster 2: Quicken Spell. Lore.'),
        (11, 'Loremaster 4: Spell Penetration.'),
        (13, 'Loremaster 6: Greater Spell Penetration.'),
        (15, 'Loremaster 8: Maximize Spell.'),
        (17, 'Loremaster 10: Iron Will. True lore.'),
        (18, 'Wizard 8: 8th-level school power.'),
        (19, 'Wizard 9: Persistent Spell.'),
        (20, 'Wizard 10: Empower Spell (bonus). Caster level 20; 9th-level arcane spells.'),
    ],
    items=[('Headband of vast intelligence', 'More ranks, higher secrets and save DCs.'),
           ('Pearls of power', 'More spells; you have no bonus feats left to spend.'),
           ('Blessed book', 'Cheap room for all the divinations.')],
    weak=['The wizard 15th- and 20th-level bonus feats are lost, and the 8th-level school power waits until 18th.',
          'The secrets are small next to what the base class would give.',
          'Entry at 8th is late for a class whose features are mostly about knowledge.'],
)

EITR_INTRO = ('EitR changes none of the loremaster\'s requirements: metamagic, item creation and Skill Focus feats are untouched by it.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Every class feature', 'The sample build']

ASK = [
    ('div', 'What counts as "seven different divination spells"',
     'Agree whether 0-level divinations (detect magic, read magic) count toward the seven, and, for a prepared caster, whether spells in your book or list '
     'count or only spells prepared that day.'),
]
TRAPS = [
    ['Any two Knowledge skills at 4 ranks', 'Seven ranks in each of two, so the earliest entry is 8th level.'],
    ['Any feats will do', 'Three must be metamagic or item creation feats, and the fourth Skill Focus in a Knowledge skill.'],
    ['Secrets can be picked from the whole table', 'Only secrets at or below your loremaster level plus Int modifier, and none twice.'],
    ['Loremaster levels advance the wizard\'s bonus feats', 'Only spellcasting advances: school powers and bonus feats stop.'],
]
