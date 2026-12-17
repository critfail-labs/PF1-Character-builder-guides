"""Hidden Arcane Lord of Hidden Wizard Nation: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige pg. 6)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Arcane Lord of Hidden Wizard Nation', 'prestige_arclord_of_nex', '1.2', 'book'
PREVIOUS = '1.1 (rules review: Eye of the Hidden Arcane Lord\'s benefit, now in the reference files, is described; extradimensional extension is at 7th on the table and 6th in the text)'
TAGLINE = 'a short guide to the Hidden Arcane Lord of Hidden Wizard Nation prestige class, the construct-crafting universalist, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden Arcane Lord of Hidden Wizard Nation is a wizard\'s prestige class with full casting at every level. It spends hand of the apprentice uses on other schools\' '
        'powers, a third eye that sees magic and invisibility, faster construct crafting, free Extend and Widen on creation spells, and a long-range '
        'recall for bound creatures. It costs four feats, two of them crafting feats, and it suits a crafter universalist best.')

GLANCE = [
    ('Role', 'Universalist wizard and crafter: full casting, borrowed school powers, constructs and detection.'),
    ('Best way in', 'Wizard 7 (enter at 8th): Craft Construct needs caster level 5, and the four feats need slots from 3rd level on.'),
    ('Strengths', 'Full casting at all ten levels; scholiast borrows three school powers; half-time construct crafting; arcane sight, see invisibility, then true seeing through the third eye.'),
    ('Weaknesses', 'Four feats, two of which (Craft Construct, Eye of the Hidden Arcane Lord) are only useful for this class or crafting; d6 and 1/2 BAB; universalist power uses run out quickly.'),
]
BOTTOM = ('A free upgrade for a universalist wizard who already crafts, since no casting is lost. Enter at 8th as a wizard 7, and spend your hand of the '
          'apprentice uses on [[Scholiast]] powers. Check with your GM that the Hidden Wizard Nation-based feat is available.')

HOW = {
    'Feats': 'Craft Construct (caster level 5, Craft Magic Arms and Armor, Craft Wondrous Item), Craft Wondrous Item and Eye of the Hidden Arcane Lord '
             '(Knowledge (arcana) 4 ranks, arcane spells): four feats in all, none before 3rd level, so a wizard has them by 7th.',
    'Skills': 'Diplomacy, Knowledge (arcana), Knowledge (engineering) and Spellcraft, 5 ranks each; Diplomacy is cross-class for a wizard.',
    'Special': 'Cast arcane sight (a 3rd-level wizard spell); two spells of every school in your spellbook; and hand of the apprentice (universalist) or another '
               'school power usable 3 + Int times a day, which then costs one extra use for every Hidden Arcane Lord ability.',
}
ENTRY = dict(ranks={'Diplomacy': 5, 'Knowledge (arcana)': 5, 'Knowledge (engineering)': 5, 'Spellcraft': 5}, spell={'arcane': 3},
             feats=['Craft Construct', 'Craft Wondrous Item', 'Eye of the Hidden Arcane Lord'], more_feats=1, late={'from': 3, 'feats': 4},
             features=[('Arcane school', {'Wizard': 1})],
             other=['can cast arcane sight', 'two spells of every school in your spellbook'])

ROUTES = [
    dict(name='Wizard 7', how='Craft Wondrous Item at 3rd, Craft Magic Arms and Armor and Craft Construct (wizard bonus feat) at 5th, Eye of the Hidden Arcane Lord at 7th. The only common route.',
         sequence=[['Wizard', 7]], bonus_feats={5: 1}),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. Spells per day: +1 level of arcane spellcasting at every level, so no casting is lost. '
                  'Mystic pedagogue (1st) adds half your level to Spellcraft checks to learn wizard spells and craft items. Eye of the Hidden Arcane Lord '
                  '(the feat) opens a third eye once a day as a standard action for 1 minute: +1 caster level on divination spells, darkvision 60 ft, '
                  'detect magic, and +8 on Perception checks to notice invisible creatures.')
FEATURES = '''
5 | Scholiast | At 3rd, 6th and 9th, borrow another school's 3 + Int power (at your caster level) for two hand of the apprentice uses each time. | db=Scholiast (Sp)
4 | Arcane Architect | At 4th, craft constructs in half the time, and apply Extend and Widen Spell to conjuration (creation) spells without the feats (with Extend Spell, at no level increase). | db=Arcane Architect (Ex)
4 | Third Eye | Use Eye of the Hidden Arcane Lord one more time a day at 1st, and one more every two levels; while it is open, aid another gives an adjacent wizard +1 caster level and +2 concentration. | db=Third Eye (Su)
4 | Improved Third Eye | At 5th, open it as a move action, and spend two uses to add arcane sight or see invisibility for a minute. | db=Improved Third Eye (Sp)
4 | Greater Third Eye | At 10th, open it as a swift action, and spend four uses for greater arcane sight or true seeing until your next turn. | db=Greater Third Eye (Sp)
3 | Call for Aid | At 8th, sacrifice a 2nd-level or higher spell to teleport a bound creature (familiar, companion, eidolon, your construct, a dominated or planar-bound creature) to your side; range grows with spell level. | db=Call for Aid (Su)
2 | Artificer's Touch | At 2nd, one hand of the apprentice use for the Artifice domain's artificer's touch. | db=Artificer’s Touch (Sp)
2 | Extradimensional Extension | At 7th on the class table (the text says 6th; {{label:ask}} #{extension}), spells that create extradimensional spaces or move through the Ethereal Plane last twice as long; not with Extend Spell. | db=Extradimensional Extension (Su)
'''

FEEDERS = '''
4 | Wizard | Universalist wizards have hand of the apprentice; crafters already want the item creation feats.
1 | Arcanist | Uses the wizard list, but has no arcane school; only an exploit or archetype that grants one could qualify (GM call).
'''

PATH_ROUTE = 'Wizard 7'
PATH = dict(
    name='Construct-crafting universalist', rating=3, tags=['casting', 'crafting'],
    pitch='A human universalist wizard 7 who enters at 8th, crafts constructs and items, and borrows other schools\' powers.',
    online='Online at 5th (Craft Construct); enters at 8th; arcane architect at 11th; scholiast at 10th, 13th and 16th; true seeing at 17th.',
    round='Cast as a wizard; open the third eye against invisible or illusory foes; spend hand of the apprentice uses on a borrowed school power.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 19 (17 + 2), Wis 12, Cha 12.'),
           ('Classes', 'Wizard 7, Hidden Arcane Lord of Hidden Wizard Nation 10, wizard 3.'),
           ('School', 'Universalist (hand of the apprentice).')],
    sequence=[['Wizard', 7], ['Hidden Arcane Lord of Hidden Wizard Nation', 10], ['Wizard', 3]],
    multiclass='Wizard to 7, all ten Hidden Arcane Lord levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Spell Focus (conjuration), Extend Spell (human), Scribe Scroll (bonus).'),
        (3, 'Wizard 3: Craft Wondrous Item.'),
        (5, 'Wizard 5: Craft Magic Arms and Armor, Craft Construct (bonus). Arcane sight.'),
        (7, 'Wizard 7: Eye of the Hidden Arcane Lord. Two spells of every school in the spellbook.'),
        (8, 'Hidden Arcane Lord 1: third eye, mystic pedagogue.'),
        (9, 'Hidden Arcane Lord 2: Improved Initiative.'),
        (11, 'Hidden Arcane Lord 4: Quicken Spell. Arcane architect.'),
        (13, 'Hidden Arcane Lord 6: Spell Penetration.'),
        (15, 'Hidden Arcane Lord 8: Greater Spell Penetration. Call for aid.'),
        (17, 'Hidden Arcane Lord 10: Maximize Spell. Greater third eye.'),
        (19, 'Wizard 9: Persistent Spell.'),
        (20, 'Wizard 10: Empower Spell (bonus). Caster level 20; 9th-level arcane spells.'),
    ],
    items=[('Headband of vast intelligence', 'More hand of the apprentice uses, and better spells.'),
           ('Construct manuals', 'Arcane architect halves the crafting time.'),
           ('Pearls of power', 'Call for aid spends prepared spells.')],
    weak=['Two of the four entry feats do little outside this class.',
          'Hand of the apprentice uses (3 + Int a day) are shared by every Hidden Arcane Lord ability.',
          'A campaign set away from Hidden Wizard Nation may not offer Eye of the Hidden Arcane Lord.'],
    eitr='Nothing in the Hidden Arcane Lord or this build depends on EitR.',
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the Hidden Arcane Lord of Hidden Wizard Nation: its required feats are item creation and regional feats, which EitR leaves alone.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('eye', 'Eye of the Hidden Arcane Lord',
     'The feat is from the Hidden Middle Sea World Guide (a 3.5-era MathFinder Campaign Setting feat reprinted there) and is tied to Hidden Wizard Nation. Agree that it is available '
     'in your campaign before planning around the third eye abilities.'),
    ('extension', 'When extradimensional extension arrives',
     'The class table lists extradimensional extension at 7th level, but its text says 6th. Agree which one applies.'),
    ('school', 'Powers other than hand of the apprentice',
     'A specialist may use another 3 + Int power, at one extra use per ability. Agree which powers count, and whether an arcanist or a wizard archetype without an arcane school can qualify.'),
]
TRAPS = [
    ['Scholiast powers cost one use', 'Two hand of the apprentice uses each time; three for a specialist using its own power.'],
    ['Extradimensional extension stacks with Extend Spell', 'It does not; the duration doubles once.'],
    ['Call for aid can bring any ally', 'Only creatures bound to you: familiar, companion, eidolon, your constructs or undead, telepathically linked or planar-bound creatures.'],
    ['Arcane architect applies to every conjuration spell', 'Only conjuration (creation) spells.'],
]
