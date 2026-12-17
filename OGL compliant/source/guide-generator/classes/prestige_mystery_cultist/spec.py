"""Mystery Cultist: content. Rules from classes/prestige.md (builder-ref text, Chronicle of the Righteous)."""

NAME, PACKAGE, VERSION, MOTIF = 'Mystery Cultist', 'prestige_mystery_cultist', '1.0', 'sun'
TAGLINE = 'a short guide to the Mystery Cultist prestige class, the devotee of an empyreal lord, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Mystery Cultist is a d8, 3/4 BAB devotee of an empyreal lord with good Will and 2 + Int skills. It adds spellcasting at nine '
        'of ten levels, gives the Celestial Obedience boons early, and adds a frightening glorious aura, heal once a day, celestial '
        'summons (summon monster VI, then VIII), a fervor with DR 5/evil and +2 caster level, and a haven on the celestial planes. Entry '
        'needs a good alignment, Celestial Obedience, Celestial, 7 ranks of Knowledge (religion), and a celestial awakening.')

GLANCE = [
    ('Role', 'Divine caster who keeps casting and gains an empyreal lord\'s boons and summons.'),
    ('Best way in', 'Cleric 7 (enter at 8th): Knowledge (religion) 7 sets the timing, and both Knowledges are class skills.'),
    ('Strengths', 'Spells advance at levels 2 to 10; celestial boons at 3rd, 6th and 9th; heal 1/day at 4th; summon monster VI and VIII 1/day; fervor adds +2 caster level.'),
    ('Weaknesses', 'Entry not before 8th; loses one caster level; the boons\' text is outside the reference files; daily obedience; falls if no longer good.'),
]
BOTTOM = ('A fair pick for a good cleric or oracle devoted to an empyreal lord: enter at 8th, lose one caster level, and gain the '
          '[[Celestial Boon]] early along with [[Brand of Healing]] and [[Summon Celestial]].')

HOW = {
    'Alignment': 'Any good.',
    'Feats': 'Celestial Obedience (Knowledge (planes) 3 ranks, worship an empyreal lord): one feat.',
    'Language': 'Celestial: a bonus language for most divine casters, or a rank of Linguistics.',
    'Skills': 'Knowledge (religion) 7 ranks: 7th level at the earliest.',
    'Special': 'Worship an empyreal lord, and have been spiritually awakened by a celestial (rescued from death by a good outsider of CR 5+, or helped by a celestial of CR 10+): a story event.',
}
ENTRY = dict(ranks={'Knowledge (religion)': 7, 'Knowledge (planes)': 3}, feats=['Celestial Obedience'],
             other=['any good alignment', 'Celestial language', 'worships an empyreal lord', 'awakened by a celestial'])

ROUTES = [
    dict(name='Cleric 7', how='Both Knowledges are class skills; channel and domains stall; spells keep climbing.', sequence=[['Cleric', 7]]),
    dict(name='Oracle 7', how='Both Knowledges are class skills; Charisma suits glorious aura; revelations stall.', sequence=[['Oracle', 7]]),
    dict(name='Paladin 7', how='Knowledge (religion) is a class skill, (planes) is not; smite and lay on hands stall.', sequence=[['Paladin', 7]]),
    dict(name='Warpriest 7', how='Knowledge (religion) is a class skill, (planes) is not; blessings and fervor stall.', sequence=[['Warpriest', 7]]),
]

FEATURES_INTRO = ('Proficient with simple weapons and the patron\'s favored weapon. Spells: +1 level of an existing spellcasting class at levels 2 to 10 '
                  '(the Spells per Day/Spells Known feature). Language: none granted. d8, 3/4 BAB, good Will, 2 + Int skills.')
FEATURES = '''
4 | Celestial Boon | At 3rd, 6th and 9th, your empyreal lord\'s three boons from Celestial Obedience, early ({{label:ask}} #{boons}). | db=Celestial Boon
4 | Summon Celestial | At 4th, summon monster VI once a day (a lillend, bralanis or hound archons); at 8th, also summon monster VIII once a day. | db=Summon Celestial (Sp)
4 | Brand of Healing | At 4th, heal once a day as a spell-like ability. | db=Brand of Healing (Sp)
3 | Fervor | At 5th, class level rounds a day: +2 sacred on weapon attack and damage, DR 5/evil, +2 caster level for level-based effects, +10 ft. speed; -4 on Charisma checks after. | db=Fervor (Su)
3 | Glorious Aura | At 2nd, class level rounds a day: +4 Charisma and a 10-ft. aura that frightens (Will DC 10 + class level + Cha). | db=Glorious Aura (Su)
2 | Sacred Haven | At 10th, once a day, plane shift yourself and one ally per class level to your room at your patron\'s home. | db=Sacred Haven (Su)
2 | Incorruptible | At 7th, +2 on saves against disease and poison; your body does not decay and cannot be made undead. | db=Incorruptible (Su)
1 | Obedience | Perform your patron\'s daily obedience or lose the class\'s abilities. | db=Obedience (Ex)
1 | Blessed | Your soul goes to the good planes; if raised, one question as contact other plane. | db=Blessed (Ex)
'''

FEEDERS = '''
4 | Cleric | Full casting climbs, both Knowledges fit, and Celestial is a bonus language.
4 | Oracle | Full casting climbs and Charisma powers glorious aura.
2 | Paladin | Spells climb slowly; smite and lay on hands stall.
2 | Warpriest | Spells climb; blessings and fervor stall.
'''

PATH_ROUTE = 'Cleric 7'
PATH = dict(
    name='Herald of the empyreal', rating=3, tags=['casting', 'support'],
    pitch='A human cleric 7 of an empyreal lord who enters at 8th, takes all ten levels for the boons, heal and summons, and finishes as a cleric.',
    online='Online at 8th; glorious aura at 9th; first boon at 10th; heal and summon monster VI at 11th; fervor at 12th; summon monster VIII at 15th.',
    round='Cast your best spell; enter fervor for +2 caster level on key spells; summon celestials once a day; heal 1/day in an emergency.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 14, Con 14, Int 10, Wis 18 (16 + 2), Cha 14.'),
           ('Classes', 'Cleric 7, Mystery Cultist 10, cleric 3.'),
           ('Faith', 'An empyreal lord; any good.')],
    sequence=[['Cleric', 7], ['Mystery Cultist', 10], ['Cleric', 3]],
    multiclass='Cleric to 7, all ten cultist levels, then cleric.',
    levels=[
        (1, 'Cleric 1: Selective Channeling, Improved Initiative (human). Celestial as a bonus language.'),
        (3, 'Cleric 3: Celestial Obedience. 3 ranks in Knowledge (planes).'),
        (5, 'Cleric 5: Spell Focus (conjuration).'),
        (7, 'Cleric 7: Augment Summoning. 7 ranks in Knowledge (religion).'),
        (8, 'Mystery Cultist 1: blessed, obedience.'),
        (9, 'Mystery Cultist 2: Extend Spell. Glorious aura.'),
        (10, 'Mystery Cultist 3: celestial boon 1.'),
        (11, 'Mystery Cultist 4: Quicken Spell. Brand of healing, summon celestial.'),
        (12, 'Mystery Cultist 5: fervor.'),
        (13, 'Mystery Cultist 6: Iron Will. Celestial boon 2.'),
        (14, 'Mystery Cultist 7: incorruptible.'),
        (15, 'Mystery Cultist 8: Toughness. Summon monster VIII.'),
        (16, 'Mystery Cultist 9: celestial boon 3.'),
        (17, 'Mystery Cultist 10: Lightning Reflexes. Sacred haven.'),
        (19, 'Cleric 9: Great Fortitude.'),
        (20, 'Cleric 10: cleric caster level 19; 9th-level cleric spells.'),
    ],
    items=[('Headband of inspired wisdom', 'Spells and DCs.'),
           ('Pearl of power', 'Recover a used spell slot.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['One caster level is lost, at 1st.',
          'Channel energy and domain powers stall for ten levels.',
          'A daily obedience and a good alignment are required.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not change Celestial Obedience, so entry does not change. Nothing in the sample build depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('boons', 'Your empyreal lord\'s boons',
     'Celestial boon and the obedience depend on your empyreal lord, and their text is in Chronicle of the Righteous, not the reference files. Read them with your GM.'),
    ('awaken', 'The celestial awakening',
     'Entry needs a spiritual awakening by a celestial. Agree with your GM how and when that happens in your campaign.'),
]
TRAPS = [
    ['Celestial boon adds extra boon uses', 'It gives the boons early; it adds no uses once you reach the normal Hit Dice.'],
    ['Spells advance at every level', 'Levels 2 to 10 only; 1st adds none.'],
    ['Glorious aura can frighten the same foe each round', 'A creature is affected only once in 24 hours, whether or not it saves.'],
    ['Losing good alignment costs only this class', 'It also costs all spellcasting this class enhanced, until atonement.'],
]
