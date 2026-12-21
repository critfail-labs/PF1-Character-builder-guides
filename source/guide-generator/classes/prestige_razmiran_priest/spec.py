"""Hidden False God Priest: content. Rules from builder-ref text (Paths of Prestige pg. 44)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden False God Priest', 'prestige_razmiran_priest', '1.2', 'book'
PREVIOUS = '1.1 (self-check: arcane casting rises at 7 of 10 levels, not 9; none at 1st, 5th or 9th)'
TAGLINE = 'a short guide to the Hidden False God Priest prestige class, the arcane caster who poses as a cleric of the Living God, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden False God Priest is a d8, 3/4 BAB arcane caster posing as a cleric, with good Will and 4 + Int skills. It keeps arcane '
        'spellcasting at seven of ten levels (none at 1st, 5th or 9th) and adds cleric-flavoured tricks: the granted powers of two domains (Charm, Evil, Law or Trickery) '
        'using your arcane caster level, bless, cure spells, spiritual weapon and prayer on your arcane list, a false channel that heals with '
        'temporary hit points, your class level on Bluff checks to lie, and at 10th the whole cleric list for using wands and scrolls. Entry needs '
        'a nongood alignment, False Casting, 5 ranks each in Bluff and Use Magic Device, 3rd-level arcane spells and a ritual at Thronestep.')

GLANCE = [
    ('Role', 'Sorcerer or bard who wants to fake a cleric: domain powers, cures, a channel and cleric wands.'),
    ('Best way in', 'Sorcerer 6 (enter at 7th): Bluff and Use Magic Device are class skills, and 3rd-level spells come at 6th.'),
    ('Strengths', 'Arcane casting at 7 of 10 levels; two domains\' granted powers at full arcane caster level; cure spells and bless on an arcane list; Bluff + class level on lies; cleric wands and scrolls without Use Magic Device at 10th.'),
    ('Weaknesses', 'Three levels (1st, 5th, 9th) add no casting; ritual spells use higher slots than a cleric\'s; the cures and channel give temporary hit points that do not stack; False Casting and Magical Aptitude are weak feats.'),
]
BOTTOM = ('A good pick for a sorcerer or bard who wants a little healing and two domains\' powers, at the cost of three caster levels. '
          'Enter at 7th from sorcerer, take Charm or Trickery first, and lean on [[Master of Lies]] and [[True Pretender]].')

HOW = {
    'Alignment': 'Any nongood.',
    'Feat': 'False Casting (Magical Aptitude, Bluff 1 rank, Sleight of Hand 1 rank): two feats in all.',
    'Skills': 'Bluff 5 ranks and Use Magic Device 5 ranks: 5th level at the earliest.',
    'Spells': '3rd-level arcane spells: wizard 5, sorcerer or arcanist 6, bard or magus 7.',
    'Special': 'Travel to Thronestep and pass the ritual that tests your faith in Hidden False God: a story event ({{label:ask}} #{ritual}).',
}
ENTRY = dict(ranks={'Bluff': 5, 'Use Magic Device': 5, 'Sleight of Hand': 1}, spell={'arcane': 3},
             feats=['False Casting', 'Magical Aptitude'],
             other=['any nongood alignment', 'the Thronestep ritual'])

ROUTES = [
    dict(name='Sorcerer 6', how='Bluff and Use Magic Device are class skills; Sleight of Hand is cross-class (1 rank).', sequence=[['Sorcerer', 6]]),
    dict(name='Wizard 5', how='3rd-level spells first, but Bluff, Use Magic Device and Sleight of Hand are all cross-class.', sequence=[['Wizard', 5]]),
    dict(name='Bard 7', how='All three skills are class skills; bardic performance stalls.', sequence=[['Bard', 7]]),
    dict(name='Arcanist 6', how='Use Magic Device is a class skill; arcane exploits stall.', sequence=[['Arcanist', 6]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. +1 level of arcane spellcasting at 2nd to 4th, 6th to 8th and 10th (none at 1st, 5th or 9th). d8, 3/4 BAB, good Will, 4 + Int skills.')
FEATURES = '''
4 | Domain of Hidden False God | The granted powers (no domain spells) of Charm, Evil, Law or Trickery, using your arcane caster level as cleric level and Int or Cha for Wis; a second domain at 5th. | db=Domain of Hidden False God
4 | True Pretender | At 10th, use cleric wands and scrolls as if every cleric spell were on your list; two uses of false channel heal real damage to all. | db=True Pretender (Su)
3 | Master of Lies | At 3rd, add class level to Bluff checks to lie or deceive, and know when magic tests your truthfulness. | db=Master of Lies (Ex)
3 | First Ritual | Bless and cure light wounds on your arcane list as 2nd-level spells (cures give temporary hit points); +10 Bluff to false-cast 0- and 1st-level cleric spells. | db=First Ritual (Su)
3 | Second Ritual | At 5th, cure moderate wounds and spiritual weapon as 3rd-level spells; +10 Bluff to false-cast 2nd- and 3rd-level cleric spells. | db=Second Ritual (Su)
2 | Third Ritual | At 9th, cure serious wounds and prayer as 4th-level spells; +10 Bluff to false-cast 4th- and 5th-level cleric spells. | db=Third Ritual (Su)
2 | False Channel | From 2nd, channel positive energy for 1d6 (5d6 at 10th) temporary hit points, 3 + Int or Cha times a day; it never counts as channel energy. | db=False Channel (Su)
1 | Conversion | At 7th, false channel heals real damage, but only on you. | db=Conversion (Su)
'''

FEEDERS = '''
4 | Sorcerer | Bluff and Use Magic Device fit; Charisma powers the domains and false channel; casting rises at 7 of 10 levels.
4 | Bard | All the skills fit and bards like Charisma; entry at 8th; bardic performance stalls.
3 | Wizard | Earliest entry, but every skill is cross-class; Int powers the domains.
3 | Arcanist | Use Magic Device fits; Int or Cha both work; exploits stall.
'''

PATH_ROUTE = 'Sorcerer 6'
PATH = dict(
    name='Mask of the Living God', rating=3, tags=['casting', 'face', 'support'],
    pitch='A human sorcerer 6 who enters at 7th with the Charm and Trickery domains, takes all ten priest levels, and finishes as a sorcerer.',
    online='Online at 7th (Charm domain powers, bless and cure light wounds); false channel at 8th; master of lies at 9th; second domain at 11th; true pretender at 16th.',
    round='Cast as a sorcerer; between fights, false channel and cures for temporary hit points; in talks, lie with master of lies.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 14, Wis 12, Cha 18 (16 + 2).'),
           ('Classes', 'Sorcerer 6, Hidden False God Priest 10, sorcerer 4.'),
           ('Alignment', 'Lawful neutral or another nongood alignment.')],
    sequence=[['Sorcerer', 6], ['Hidden False God Priest', 10], ['Sorcerer', 4]],
    multiclass='Sorcerer to 6, all ten priest levels, then sorcerer.',
    levels=[
        (1, 'Sorcerer 1: Magical Aptitude, Spell Focus (enchantment) (human).'),
        (3, 'Sorcerer 3: False Casting. At least 1 rank each in Bluff and Sleight of Hand.'),
        (5, 'Sorcerer 5: Improved Initiative.'),
        (6, 'Sorcerer 6: 5 ranks each in Bluff and Use Magic Device.'),
        (7, 'Priest 1: Greater Spell Focus (enchantment). Charm domain, first ritual.'),
        (8, 'Priest 2: false channel 1d6.'),
        (9, 'Priest 3: Extend Spell. Master of lies.'),
        (11, 'Priest 5: Iron Will. Trickery domain, second ritual.'),
        (13, 'Priest 7: Spell Penetration. Conversion.'),
        (15, 'Priest 9: Quicken Spell. Third ritual.'),
        (16, 'Priest 10: true pretender.'),
        (17, 'Sorcerer 7: Greater Spell Penetration.'),
        (19, 'Sorcerer 9: Heighten Spell.'),
    ],
    items=[('Headband of alluring charisma', 'Spell DCs, domain powers and false channel uses.'),
           ('Wand of cure light wounds', 'Real healing; at 16th no Use Magic Device check.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Priest 1st, 5th and 9th levels add no casting (caster level 17 at 20th).',
          'Ritual cures take higher-level slots and give only temporary hit points.',
          'Two feats go to False Casting and Magical Aptitude.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('Neither entry feat, False Casting nor Magical Aptitude, is removed or changed by EitR, so entry is the same. The sample build\'s '
              'caster feats read the same in EitR.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build']

ASK = [
    ('ritual', 'The Thronestep ritual',
     'Entry needs a journey to Thronestep and a ritual that tests your faith in Hidden False God. Agree with your GM how and when this happens in your campaign, and what the church expects of you afterwards.'),
    ('domains', 'Domain powers at arcane caster level',
     'Domain of Hidden False God uses your arcane caster level as your cleric level for granted powers. Agree with your GM how powers that name a cleric level threshold (8th-level powers) work, and which ability modifier you use.'),
]
TRAPS = [
    ['False channel counts as channel energy', 'It never meets a prerequisite that calls for channel energy, and it cannot harm undead.'],
    ['Ritual cures heal real damage', 'They give temporary hit points that last 10 minutes per priest level; only conversion and true pretender heal real damage.'],
    ['Domain of Hidden False God gives domain spells', 'Only the granted powers, not the domain spells.'],
    ['True pretender lets me cast cleric spells', 'Only to use spell trigger and spell completion items (wands and scrolls) without Use Magic Device.'],
]
