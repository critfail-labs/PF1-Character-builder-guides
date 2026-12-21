"""Feysworn: content. Rules from classes/prestige.md (builder-ref text, The First World, Realm of the Fey)."""

NAME, PACKAGE, VERSION, MOTIF = 'Feysworn', 'prestige_feysworn', '1.1', 'book'
PREVIOUS = '1.0 (third rules pass: feat name Superior Summoning, as in the reference)'
TAGLINE = 'a short guide to the Feysworn prestige class, the sworn servant of one of the Eldest, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Feysworn serves one of the Eldest, the rulers of the First World. It keeps spellcasting at nine of ten levels and, from '
        '1st, comes back to life in the First World when it dies, as long as its Eldest stays pleased. It also shrugs off spells that '
        'only target humanoids, hardens its skin to DR 10/cold iron, gains its Eldest\'s three boons early, summons fey, and shifts '
        'between the First World and the Material Plane. Entry needs no spells at all.')

GLANCE = [
    ('Role', 'Caster (or anyone) bound to a fey patron, for its resurrection, defenses and boons.'),
    ('Best way in', 'Wizard or witch 5 (enter at 6th): Knowledge (planes) 5 ranks and Fey Obedience.'),
    ('Strengths', 'Comes back from death at once; immune to charm person, dominate person, hold person and other humanoid-only spells; DR 10/cold iron, constant from 7th; three boons early; plane shift to and from the First World.'),
    ('Weaknesses', 'One caster level lost; your life depends on your Eldest\'s favor, and a displeased patron can destroy you for good; the boons depend on your Eldest; tear reality picks its spell at random.'),
]
BOTTOM = ('A strong pick for a wizard or witch in a campaign that touches the First World. Enter at 6th, lose one caster level, and '
          'gain [[Feymarked]]: death sends you home to your patron instead of ending your story. Agree with your GM how demanding your '
          'Eldest is before you sign.')

HOW = {
    'Feat': 'Fey Obedience (needs Knowledge (planes) 3 ranks and worship of one of the Eldest): 3rd level at the earliest.',
    'Languages': 'Speak Aklo, First Speech or Sylvan: a bonus language at 1st, Linguistics, or a race that knows one.',
    'Skills': 'Knowledge (planes) 5 ranks: 5th level at the earliest.',
    'Special': 'Worship one of the Eldest. Agree your patron with your GM; this guide does not describe them.',
}
ENTRY = dict(ranks={'Knowledge (planes)': 5}, feats=['Fey Obedience'],
             other=['speaks Aklo, First Speech or Sylvan', 'worships one of the Eldest'])

ROUTES = [
    dict(name='Wizard 5', how='Knowledge (planes) is a class skill; Sylvan or Aklo from Intelligence. Loses one caster level.', sequence=[['Wizard', 5]]),
    dict(name='Witch 5', how='Knowledge (planes) is a class skill; hexes and the patron stall.', sequence=[['Witch', 5]]),
    dict(name='Druid 5', how='Knowledge (planes) is not a class skill; wild shape and the companion stall.', sequence=[['Druid', 5]]),
    dict(name='Sorcerer 5', how='Knowledge (planes) is not a class skill; bloodline powers stall.', sequence=[['Sorcerer', 5]]),
]

FEATURES_INTRO = ('Proficient with simple weapons and your Eldest\'s favored weapon. Spells per day or spells known: +1 level of a '
                  'spellcasting class at 2nd to 10th (nine of ten). Obedience: perform your Eldest\'s daily obedience, or lose this '
                  'class\'s abilities, including the spellcasting it added. d8, 3/4 BAB, good Will, 2 + Int skills.')
FEATURES = '''
5 | Feymarked | At 1st, when you die you are at once brought back to life in the First World (or reincarnated, if the GM chooses), kept alive by your Eldest\'s will; if it revokes that, you are destroyed for good. You are also immune to spells that cannot target fey, such as charm person, dominate person and hold person. | db=Feymarked (Ex)
4 | Fey Boon | Your Eldest\'s three Fey Obedience boons at 3rd, 6th and 9th instead of at 12, 16 and 20 Hit Dice; spell-like abilities use your character level. | db=Fey Boon
3 | Feyskinned | At 2nd, DR 10/cold iron for 1 minute per feysworn level a day; constant from 7th. If you already have DR 10/cold iron or better, it rises by 5. | db=Feyskinned (Ex)
3 | Plane Swap | At 5th, once a day, plane shift yourself and one willing creature per feysworn level between the Material Plane and the First World. | db=Plane Swap (Sp)
2 | Alien Mind | At 5th, for feysworn level rounds a day, +4 sacred bonus to one mental ability score and on saves against mind-affecting effects. | db=Alien Mind (Ex)
2 | Summon Fey | Summon monster IV once a day at 4th (satyr, nuglub gremlins, fauns and similar), and summon monster VIII once a day at 8th, for fey only. | db=Summon Fey (Sp)
2 | Tear Reality | At 10th, once a day, a random effect centered on you (incendiary cloud, sunburst, earthquake, fire storm, storm of vengeance or reverse gravity) that spares you but not your allies, and opens a breach for 3d6 days. | db=Tear Reality (Sp)
1 | Breacher | At 2nd, you sense the direction of the nearest breach between the First World and the Material Plane. | db=Breacher (Ex)
'''

FEEDERS = '''
4 | Wizard | Enters at 6th; Knowledge (planes) is a class skill and one caster level is lost.
4 | Witch | Enters at 6th; Knowledge (planes) is a class skill; hexes and the patron stall.
3 | Druid | Enters at 6th; a natural fit, but wild shape and the companion stall.
3 | Sorcerer | Enters at 6th; bloodline powers stall.
'''

PATH_ROUTE = 'Wizard 5'
PATH = dict(
    name='Fey-bound conjurer', rating=4, tags=['casting', 'summoning'],
    pitch='A human wizard 5 who enters at 6th, loses one caster level, and gains resurrection, DR and fey summons.',
    online='Online at 6th (feymarked); DR at 7th; first boon at 8th; plane swap at 10th; boons at 11th and 14th; constant DR at 12th; tear reality at 15th.',
    round='Cast as a wizard; when outnumbered, add summoned fey; in a bad fight, plane swap the party out.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level; Sylvan as a bonus language.'),
           ('Scores', 'Str 8, Dex 14, Con 16, Int 18 (16 + 2), Wis 12, Cha 10.'),
           ('Classes', 'Wizard 5, Feysworn 10, wizard 5.'),
           ('Patron', 'One of the Eldest whose boons suit you; agree it with your GM.')],
    sequence=[['Wizard', 5], ['Feysworn', 10], ['Wizard', 5]],
    multiclass='Wizard to 5, all ten feysworn levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Spell Focus (conjuration), Improved Initiative (human). Sylvan.'),
        (3, 'Wizard 3: Fey Obedience. 3 ranks in Knowledge (planes).'),
        (5, 'Wizard 5: Augment Summoning; Extend Spell (wizard bonus). 5 ranks in Knowledge (planes).'),
        (6, 'Feysworn 1: feymarked.'),
        (7, 'Feysworn 2: Superior Summoning. Breacher, feyskinned.'),
        (8, 'Feysworn 3: fey boon 1.'),
        (9, 'Feysworn 4: Spell Penetration. Summon fey (summon monster IV).'),
        (10, 'Feysworn 5: alien mind, plane swap.'),
        (11, 'Feysworn 6: Quicken Spell. Fey boon 2.'),
        (12, 'Feysworn 7: feyskinned (constant DR 10/cold iron).'),
        (13, 'Feysworn 8: Greater Spell Penetration. Summon fey (summon monster VIII).'),
        (14, 'Feysworn 9: fey boon 3.'),
        (15, 'Feysworn 10: Persistent Spell. Tear reality.'),
        (17, 'Wizard 7: Maximize Spell.'),
        (19, 'Wizard 9: Toughness.'),
        (20, 'Wizard 10: Heighten Spell (wizard bonus). Caster level 19; 9th-level arcane spells.'),
    ],
    items=[('Headband of vast intelligence', 'Spells and DCs.'),
           ('Metamagic rod of extend', 'Longer buffs without higher slots.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['One caster level behind a straight wizard.',
          'Your Eldest can end your life for good if displeased.',
          'Tear reality can hurt your allies and you cannot pick its spell.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not change Fey Obedience, so entry stays at 6th. The sample build\'s Spell Focus and Augment Summoning are '
              'unchanged too; nothing in it depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('eldest', 'Your Eldest, obedience and boons',
     'Your patron, its obedience, its boons and how much service it demands come from The First World, Realm of the Fey. Agree them with your GM; this guide does not describe the Eldest.'),
    ('summon', 'Summon fey options',
     'Summon fey names specific creatures for each spell, and the GM may allow your Eldest to grant other fey of equal power. Agree the list with your GM.'),
]
TRAPS = [
    ['Feymarked brings you back where you died', 'You return in the First World, at a place sacred to your Eldest.'],
    ['Feymarked immunity blocks all enchantments', 'Only spells that cannot target fey, such as spells limited to humanoids.'],
    ['The boons stack with the Hit Dice boons', 'The class grants them earlier; it never grants extra uses when you reach the Hit Dice.'],
    ['Feysworn 1st level adds a caster level', 'Spellcasting advances at 2nd to 10th only.'],
]
