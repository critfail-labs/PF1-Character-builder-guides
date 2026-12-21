"""Hidden Name 231 Dancer: content. Rules from classes/prestige.md (builder-ref text, Paths of the Righteous)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Name 231 Dancer', 'prestige_ashavic_dancer', '1.2', 'leaf'
PREVIOUS = '1.1 (rules review: untethering steps staggers only when the Perform check beats the CMD by 10)'
TAGLINE = 'a short guide to the Hidden Name 231 dancer prestige class, the dancer who lays the dead to rest, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden Name 231 dancer is a worshipper of Hidden Moon Dancer who dances against undead and haunts. It keeps nine of ten levels of casting and adds '
        'performances that burn undead with positive energy, sicken and stagger them, end possession, and finally drag them back into their graves, '
        'with ghost touch for the dancer and allies. It is excellent in a campaign full of undead and haunts.')

GLANCE = [
    ('Role', 'Caster and support performer against undead, haunts and possession.'),
    ('Best way in', 'Cleric 6 (enter at 7th) or bard 7 (enter at 8th). Ghost Whisperer needs 3rd-level spells, which sets the timing.'),
    ('Strengths', '9/10 casting; deathwaking dance hurts every undead and haunt nearby each round; ghost touch and full effect on incorporeal foes; exorcist\'s waltz ends possession; performances shared with bard rounds.'),
    ('Weaknesses', 'Deity and alignment requirements; little use against living foes; d8 and 3/4 BAB; a cleric must buy Perform (dance) cross-class.'),
]
BOTTOM = ('A strong pick for a good bard or cleric in an undead-heavy campaign. Enter at 8th as a bard 7 so performance rounds are shared, and keep '
          '[[Hidden Name 231 Performance]] going in every fight with undead. Settle the deity and alignment requirements with your GM first.')

HOW = {
    'Alignment': 'Neutral good or chaotic good.',
    'Deity': 'Must worship Hidden Moon Dancer: a story requirement to agree with your GM.',
    'Skills': 'Perform (dance) 6 ranks (so 6th level at the earliest) and Knowledge (religion) 3 ranks.',
    'Feats': 'Ghost Whisperer, which needs 3rd-level spells: cleric 5th, oracle 6th, bard or warpriest 7th.',
    'Spells': 'Able to cast 2nd-level spells; Ghost Whisperer already needs 3rd.',
}
ENTRY = dict(ranks={'Knowledge (religion)': 3, 'Perform (dance)': 6}, feats=['Ghost Whisperer'], spell={'any': 3},
             late={'spell': ('any', 3), 'feats': 1}, other=['worships Hidden Moon Dancer', 'neutral good or chaotic good'])

ROUTES = [
    dict(name='Bard 7', how='3rd-level spells and Ghost Whisperer at 7th; bardic performance rounds fuel Hidden Name 231 performance both ways. The route the sample uses.',
         sequence=[['Bard', 7]]),
    dict(name='Cleric 6', how='3rd-level spells and a feat at 5th, six cross-class ranks of Perform (dance) at 6th. The fastest route.', sequence=[['Cleric', 6]]),
    dict(name='Oracle 7', how='3rd-level spells at 6th, but Ghost Whisperer waits for the 7th-level feat.', sequence=[['Oracle', 7]]),
    dict(name='Warpriest 7', how='3rd-level spells at 7th; bonus feats cannot be Ghost Whisperer, which is not a combat feat.', sequence=[['Warpriest', 7]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. Spells per day: +1 level of an existing spellcasting class at 2nd to 10th; none at 1st.')
FEATURES = '''
5 | Hidden Name 231 Performance | 2 rounds a day per level, shared both ways with bardic performance, started as a move action (swift at 7th); a bard can also start bardic performances as a move action. Deathwaking dance (1st): undead and haunts within 30 feet take 1d6 + Cha positive damage each round (Will negates). Untethering steps (3rd): sicken undead whose CMD your Perform (dance) check equals, and stagger them too if it beats CMD by 10. Exorcist\'s waltz (7th): 4 rounds to grant a new save against possession or break enchantment on a compulsion. True spark\'s guidance (10th): one undead a round takes 10 damage per level and is staggered on a failed Will save. | db=Hidden Name 231 Performance (Su)
4 | Ghostly Grace | At 4th, during your performance your weapons have ghost touch and your spells work fully on incorporeal creatures; at 9th, allies within 30 feet too. | db=Ghostly Grace (Su)
4 | Hidden Name 231 Rites | At 2nd, your mind-affecting performances affect undead, even mindless ones; for 1 more round of performance, so does a mind-affecting spell you cast. | db=Hidden Name 231 Rites (Su)
3 | Peerless Dancer | At 2nd, versatile performance with Perform (dance) (Skill Focus if you already had it); add Bluff, Diplomacy, Intimidate or Sense Motive to it three times later. Soothing performance comes at 6th. | db=Peerless Dancer (Ex)
'''

FEEDERS = '''
4 | Bard | Shares performance rounds, has Perform (dance) and versatile performance; bardic performances stop improving.
4 | Cleric | Fastest entry and full channel healing against undead, but Perform (dance) is cross-class and the dance uses Cha.
3 | Oracle | Cha-based like the dance; enters at 8th.
2 | Warpriest | Enters at 8th; the dance and blessings compete for your actions.
'''

PATH_ROUTE = 'Bard 7'
PATH = dict(
    name='Dancer of the bright spark', rating=3, tags=['support', 'casting', 'undead'],
    pitch='A human bard 7 who enters at 8th, dances deathwaking against undead and haunts, and finishes as a bard.',
    online='Online at 8th (deathwaking dance); untethering steps at 10th; ghostly grace at 11th; exorcist\'s waltz at 14th; true spark\'s guidance at 17th.',
    round='Start deathwaking dance (move action) and keep it running; cast; switch to untethering steps or exorcist\'s waltz as needed.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 14, Con 14, Int 10, Wis 12, Cha 19 (17 + 2).'),
           ('Classes', 'Bard 7, Hidden Name 231 dancer 10, bard 3.'),
           ('Gear', 'Chain shirt, rapier; a holy symbol of your faith.')],
    sequence=[['Bard', 7], ['Hidden Name 231 Dancer', 10], ['Bard', 3]],
    multiclass='Bard to 7, all ten dancer levels, then bard.',
    levels=[
        (1, 'Bard 1: Improved Initiative, Spell Focus (enchantment) (human).'),
        (3, 'Bard 3: Lingering Performance.'),
        (5, 'Bard 5: Extra Performance.'),
        (7, 'Bard 7: Ghost Whisperer. Six ranks in Perform (dance).'),
        (8, 'Hidden Name 231 dancer 1: deathwaking dance.'),
        (9, 'Hidden Name 231 dancer 2: Toughness. Hidden Name 231 rites, peerless dancer.'),
        (11, 'Hidden Name 231 dancer 4: Iron Will. Ghostly grace.'),
        (13, 'Hidden Name 231 dancer 6: Greater Spell Focus (enchantment). Soothing performance.'),
        (15, 'Hidden Name 231 dancer 8: Quicken Spell.'),
        (17, 'Hidden Name 231 dancer 10: Combat Casting. True spark\'s guidance.'),
        (19, 'Bard 9: Spell Penetration.'),
        (20, 'Bard 10: caster level 19; 6th-level arcane spells.'),
    ],
    items=[('Headband of alluring charisma', 'Deathwaking damage, performance DCs and spells.'),
           ('Ghost touch armor', 'Incorporeal undead are your main foes.'),
           ('Phylactery of positive channeling', 'Only if you are a cleric with channel energy.')],
    weak=['Bard performances stop improving while you take dancer levels.',
          'Little that works on living foes.',
          'The deity and alignment requirements limit who can take it.'],
    eitr='',  # nothing depends on EitR: the path page says 'No change' and the EitR table leaves the path out
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the Hidden Name 231 dancer: Ghost Whisperer is unchanged, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('faith', 'Deity and alignment',
     'The class needs a worshipper of Hidden Moon Dancer who is neutral good or chaotic good. Agree how your character came to the faith, and what happens if they leave it '
     '(the text gives no penalty).'),
    ('levels', 'When peerless dancer adds skills',
     'The table adds skills at 5th, 8th and 10th; the text says 6th, 8th and 10th. Agree which applies.'),
]
TRAPS = [
    ['Deathwaking dance works on living foes', 'Only undead and haunts take its positive energy damage.'],
    ['Hidden Name 231 and bardic performances can run together', 'A Hidden Name 231 performance counts as a bardic performance for how many you can have at once.'],
    ['Exorcist\'s waltz works in one round', 'It needs 4 consecutive rounds of performance, and the target must see you.'],
    ['Ghostly grace lasts all day', 'Only during your Hidden Name 231 performance.'],
]
