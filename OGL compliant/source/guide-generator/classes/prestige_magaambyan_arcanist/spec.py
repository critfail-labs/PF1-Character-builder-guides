"""Hidden Jungle Academy Arcanist: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Jungle Academy Arcanist', 'prestige_magaambyan_arcanist', '1.0', 'book'
TAGLINE = 'a short guide to the Hidden Jungle Academy Arcanist prestige class, the good-hearted wizard who borrows druid magic, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Hidden Jungle Academy Arcanist is a full-casting wizard prestige class: every level adds arcane spellcasting, and every level also adds a '
        'druid spell to your arcane list. It builds on Spell Mastery: you can swap mastered spells, cast them spontaneously in place of '
        'prepared spells, and once a day cast one without preparing it. It adds constant protection from evil, longer and stronger good '
        'spells, the Good domain spells, and an altruistic shield for allies. Entry needs a good alignment, Scholar, Spell Mastery, three '
        'skills and 3rd-level arcane spells you prepare.')

GLANCE = [
    ('Role', 'Prepared arcane caster who adds druid healing and nature spells and flexes mastered spells.'),
    ('Best way in', 'Wizard 5 (enter at 6th): 3rd-level spells and Spell Mastery as the 5th-level bonus feat.'),
    ('Strengths', 'No caster level lost; a free druid spell every level (cure spells, for example); spontaneous and immediate use of mastered spells; constant protection from evil at 5th.'),
    ('Weaknesses', 'Spell Mastery needs a wizard level; school and arcane bond powers stall; evil spells cost two slots; many features need good-descriptor spells.'),
]
BOTTOM = ('A strong pick for a good-aligned wizard: enter at 6th, lose no caster levels, and use [[Halcyon Magic]] to add a druid spell '
          'every level while [[Spontaneous Spell Mastery]] and [[Immediate Spell Mastery]] turn your mastered spells into flexible answers.')

HOW = {
    'Alignment': 'Any good.',
    'Feats': 'Scholar and Spell Mastery (wizard 1): two feats. A wizard can take Spell Mastery as the 5th-level bonus feat.',
    'Skills': 'Spellcraft, Knowledge (arcana) and Knowledge (nature) 5 ranks each: 5th level at the earliest.',
    'Spells': 'Prepare 3rd-level arcane spells: wizard 5, or witch 5 with a wizard level for Spell Mastery.',
}
ENTRY = dict(ranks={'Spellcraft': 5, 'Knowledge (arcana)': 5, 'Knowledge (nature)': 5}, feats=['Scholar', 'Spell Mastery'], spell={'arcane': 3},
             features=[('A wizard level (Spell Mastery)', {'Wizard': 1})], other=['any good alignment'])

ROUTES = [
    dict(name='Wizard 5', how='3rd-level spells at 5th, Spell Mastery as the bonus feat, and every skill is a class skill.', sequence=[['Wizard', 5]]),
    dict(name='Wizard 1 / witch 5', how='The wizard level opens Spell Mastery; the witch prepares 3rd-level spells at 5th; hexes stall.', sequence=[['Wizard', 1], ['Witch', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. Spells: +1 level of an arcane spellcasting class at every level. d6, 1/2 BAB, good Will, 2 + Int skills.')
FEATURES = '''
5 | Halcyon Magic | Each level, add a druid spell at least 2 levels below your highest to an arcane class list; you learn it at once. | db=Halcyon Magic (Su)
4 | Spontaneous Spell Mastery | At 4th, lose a prepared spell to cast a mastered spell of the same or lower level; 1/day, 2/day at 8th. | db=Spontaneous Spell Mastery (Ex)
4 | Immediate Spell Mastery | At 6th, once a day, cast any mastered spell without preparing it (no metamagic). | db=Immediate Spell Mastery (Sp)
4 | Intoned Recollection | At 3rd, fill an empty slot with a spell in 1 minute; a full round at 9th, Int modifier times a day. | db=Intoned Recollection (Ex)
3 | Blessed Warding | At 5th, constant protection from evil; renew it as a swift action if dispelled. | db=Blessed Warding (Sp)
3 | Holy Arcana | At 9th, add the Good domain spells to an arcane class list. | db=Holy Arcana (Ex)
3 | Altruistic Guardian | At 10th, once a day, take a spell or effect meant for up to Int modifier allies within 30 ft. | db=Altruistic Guardian (Su)
2 | Superior Spell Mastery | At 2nd, retrain your Spell Mastery spells with 24 hours of study. | db=Superior Spell Mastery (Ex)
2 | Virtuous Spells | At 2nd, +1 caster level on good spells; evil spells take two slots. | db=Virtuous Spells (Su)
2 | Lasting Goodness | At 3rd, good spells last + class level rounds. | db=Lasting Goodness (Su)
2 | Righteous Contravention | At 7th, +2 to beat the SR of evil creatures and to dispel evil magic. | db=Righteous Contravention (Su)
1 | Aura of Good | An aura of good as a cleric of your class level. | db=Aura of Good (Ex)
1 | Timeless Body | At 10th, no aging penalties, as the druid\'s. | db=Timeless Body (Ex)
'''

FEEDERS = '''
5 | Wizard | Spell Mastery, every skill and full casting; school powers and arcane bond stall.
3 | Witch | Needs a wizard level for Spell Mastery; patron spells continue, hexes stall.
1 | Arcanist | Prepares arcane spells, but needs a wizard level for Spell Mastery and loses exploits.
'''

PATH_ROUTE = 'Wizard 5'
PATH = dict(
    name='Druid-touched scholar', rating=4, tags=['casting', 'support'],
    pitch='A human wizard 5 who enters at 6th, keeps every caster level, picks up druid healing and summons, and finishes as a wizard.',
    online='Online at 6th (first druid spell); intoned recollection at 8th; spontaneous spell mastery at 9th; protection from evil at 10th; immediate spell mastery at 11th.',
    round='Cast your prepared spells; swap one for a mastered spell when the fight needs it; cast a druid spell such as a cure for allies.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 16, Int 18 (16 + 2), Wis 12, Cha 10.'),
           ('Classes', 'Wizard 5, Hidden Jungle Academy Arcanist 10, wizard 5.'),
           ('Alignment', 'Any good.')],
    sequence=[['Wizard', 5], ['Hidden Jungle Academy Arcanist', 10], ['Wizard', 5]],
    multiclass='Wizard to 5, all ten arcanist levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Scholar (Knowledge (arcana) and (nature)), Improved Initiative (human).'),
        (3, 'Wizard 3: Spell Focus (conjuration).'),
        (5, 'Wizard 5: Augment Summoning; Spell Mastery (bonus). 3rd-level spells; 5 ranks each in Spellcraft and both Knowledges.'),
        (6, 'Hidden Jungle Academy Arcanist 1: halcyon magic, aura of good.'),
        (7, 'Hidden Jungle Academy Arcanist 2: Extend Spell. Virtuous spells, superior spell mastery.'),
        (8, 'Hidden Jungle Academy Arcanist 3: intoned recollection, lasting goodness.'),
        (9, 'Hidden Jungle Academy Arcanist 4: Spell Penetration. Spontaneous spell mastery.'),
        (10, 'Hidden Jungle Academy Arcanist 5: blessed warding.'),
        (11, 'Hidden Jungle Academy Arcanist 6: Quicken Spell. Immediate spell mastery.'),
        (13, 'Hidden Jungle Academy Arcanist 8: Greater Spell Penetration.'),
        (14, 'Hidden Jungle Academy Arcanist 9: holy arcana.'),
        (15, 'Hidden Jungle Academy Arcanist 10: Iron Will. Altruistic guardian, timeless body.'),
        (17, 'Wizard 7: Toughness.'),
        (19, 'Wizard 9: Combat Casting.'),
        (20, 'Wizard 10: Maximize Spell (bonus). Wizard caster level 20; 9th-level spells.'),
    ],
    items=[('Headband of vast intelligence', 'Spells, Spell Mastery count and intoned recollection uses.'),
           ('Pearl of power', 'Recover a used slot.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Arcane school powers and arcane bond stall for ten levels.',
          'Spell Mastery picks are limited to your Int modifier.',
          'Evil-descriptor spells cost two slots.'],
    eitr='',
    ask=[1],
)

EITR_INTRO = ('EitR does not change Scholar or Spell Mastery, so entry does not change. Nothing in the sample build depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('halcyon', 'Which druid spells to add',
     'Halcyon magic adds any druid spell at least 2 levels below your highest. Agree with your GM whether druid-only spells that rely on druid features (such as wild shape) work for an arcane caster.'),
]
TRAPS = [
    ['Halcyon magic adds a spell of your top level', 'The spell must be at least 2 levels below the highest you can cast.'],
    ['Immediate spell mastery takes metamagic', 'It cannot be modified by metamagic.'],
    ['Intoned recollection fills any slot', 'Only a slot you left empty when you prepared spells that day.'],
    ['Any arcane caster can take Spell Mastery', 'It needs a wizard level.'],
]
