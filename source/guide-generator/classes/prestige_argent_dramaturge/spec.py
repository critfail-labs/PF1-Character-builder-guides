"""Argent Dramaturge: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide pg. 172)."""

NAME, PACKAGE, VERSION, MOTIF = 'Argent Dramaturge', 'prestige_argent_dramaturge', '1.1', 'book'
PREVIOUS = '1.0 (rules review: righteous chord costs 2 rounds of performance; it does not last 2 rounds)'
TAGLINE = 'a short guide to the argent dramaturge prestige class, the singer against fiends, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The argent dramaturge sings against devils and other evil outsiders. It keeps full casting at every level and adds argent performances: '
        'the "Song of Silver" makes the party\'s weapons count as silver and shields allies from fear and charm, an aria blocks fiends\' '
        'teleportation, and a final chord banishes them. It shines in a campaign full of fiends and does little anywhere else.')

GLANCE = [
    ('Role', 'Singer and caster built to fight evil outsiders, especially devils.'),
    ('Best way in', 'Bard 6 (enter at 7th): Perform (sing) and Spellcraft are class skills, and sound burst is a 2nd-level sonic bard spell.'),
    ('Strengths', 'Full casting at all ten levels; silver weapons for the party; immunity to fear and +4 against charm; anti-teleport aria; banishment; five dramaturgical flourishes.'),
    ('Weaknesses', 'Narrow: most of it targets evil outsiders; a bard\'s own performances stop improving (inspire courage stays at +2); d6 and 1/2 BAB.'),
]
BOTTOM = ('A strong pick for a bard in a campaign against devils, and a poor one elsewhere. Enter at 7th as a bard 6, and run the [[Argent Performance]] '
          '"Song of Silver" in every fight with fiends. Check that your campaign will have them.')

HOW = {
    'Feat': 'Skill Focus (Perform): take it for Perform (sing).',
    'Skills': 'Perform (sing) 6 and Spellcraft 6 ranks (so 6th level at the earliest), plus Knowledge (arcana) 2 and Knowledge (history) 2.',
    'Spells': 'Any spellcaster with a 2nd-level language-dependent or sonic spell: sound burst for bards and clerics, shatter for sorcerers and wizards.',
}
ENTRY = dict(ranks={'Knowledge (arcana)': 2, 'Knowledge (history)': 2, 'Perform (sing)': 6, 'Spellcraft': 6}, feats=['Skill Focus'],
             spell={'any': 2}, other=['a 2nd-level language-dependent or sonic spell'])

ROUTES = [
    dict(name='Bard 6', how='All the skills are class skills, sound burst is a bard spell, and bardic performance rounds can fuel argent performance. The standard route.',
         sequence=[['Bard', 6]]),
    dict(name='Skald 6', how='Perform and Spellcraft are class skills; raging song rounds are not bardic performance rounds, so ask how they mix.', sequence=[['Skald', 6]]),
    dict(name='Sorcerer 6', how='Shatter is a 2nd-level sonic spell; Perform (sing) is cross-class, but 6 ranks by 6th is enough.', sequence=[['Sorcerer', 6]]),
    dict(name='Cleric 6', how='Sound burst is a 2nd-level cleric spell; Perform (sing) is cross-class, and channel energy and domain powers stall.', sequence=[['Cleric', 6]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. Spells per day: +1 level of an existing spellcasting class at every level, so no casting is lost.')
FEATURES = '''
5 | Argent Performance | 2 rounds a day per level, shared both ways with bardic performance; DC 10 + class level + Cha. "Song of Silver" (1st): weapons within 30 feet count as silver, and Cha-modifier allies become immune to fear and get +4 against charm and compulsion; at 5th, 60 feet and a daily breath of life. Anchoring aria (3rd): evil outsiders need a caster level check to teleport near you, and those arriving may be staggered. Righteous chord (9th): banishment on one evil outsider within 60 feet, as a standard action costing 2 rounds of performance. | db=Argent Performance
4 | Dramaturgical Flourish | Five, at 2nd, 4th, 6th, 8th and 10th: ultimate courage (double inspire courage\'s save bonus against fear and charm), sudden competence (immediate-action inspire competence, even after a failed check), reactive performance (immediate countersong or distraction), heartening song (wider countersong), and free bardic masterpieces. | db=Dramaturgical Flourish (Su)
'''

FEEDERS = '''
4 | Bard | Shares performance rounds, and has inspire courage, countersong and the rest for the flourishes; bardic performances stop improving.
3 | Skald | Same skills and casting, but most flourishes need bard performances.
2 | Sorcerer | Full casting kept, but no bard performances for the flourishes.
2 | Cleric | Full casting kept; good against fiends; Perform and the flourishes are a stretch.
'''

PATH_ROUTE = 'Bard 6'
PATH = dict(
    name='Silver-voiced bard', rating=3, tags=['support', 'casting'],
    pitch='A human bard 6 who enters at 7th, sings the "Song of Silver" against devils, and finishes as a bard.',
    online='Online at 7th (Song of Silver); anchoring aria at 9th; breath of life at 11th; righteous chord at 15th.',
    round='Start the Song of Silver (move action), cast or fight; switch to anchoring aria when fiends teleport; banish the worst one with righteous chord.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 10, Cha 19 (17 + 2).'),
           ('Classes', 'Bard 6, argent dramaturge 10, bard 4.'),
           ('Gear', 'Silvered rapier and a chain shirt.')],
    sequence=[['Bard', 6], ['Argent Dramaturge', 10], ['Bard', 4]],
    multiclass='Bard to 6, all ten dramaturge levels, then bard.',
    levels=[
        (1, 'Bard 1: Skill Focus (Perform (sing)), Spell Focus (enchantment) (human).'),
        (3, 'Bard 3: Lingering Performance.'),
        (5, 'Bard 5: Extra Performance.'),
        (6, 'Bard 6: six ranks each in Perform (sing) and Spellcraft.'),
        (7, 'Argent dramaturge 1: Improved Initiative. Song of Silver.'),
        (8, 'Argent dramaturge 2: flourish (ultimate courage).'),
        (9, 'Argent dramaturge 3: Toughness. Anchoring aria.'),
        (11, 'Argent dramaturge 5: Spell Penetration. Breath of life.'),
        (13, 'Argent dramaturge 7: Greater Spell Focus (enchantment).'),
        (15, 'Argent dramaturge 9: Quicken Spell. Righteous chord.'),
        (17, 'Bard 7: Iron Will.'),
        (19, 'Bard 9: Combat Casting.'),
        (20, 'Bard 10: caster level 20; 6th-level arcane spells.'),
    ],
    items=[('Headband of alluring charisma', 'Performance DCs, spells and Song of Silver targets.'),
           ('Silvered and cold iron weapons', 'For non-devil fiends the song does not cover.'),
           ('Masterwork instrument', 'A bonus on Perform checks, including righteous chord\'s.')],
    weak=['Bard performances stop improving: inspire courage stays at +2 and inspire greatness waits until 19th.',
          'Most features only affect evil outsiders.',
          'A support caster with d6 hit points.'],
    eitr='Nothing in the dramaturge or this build depends on EitR.',
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the argent dramaturge: Skill Focus is unchanged, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('fiends', 'Will the campaign have fiends',
     'The class is built for a campaign against devils and other evil outsiders. Check with your GM that they will appear often enough to pay for ten levels.'),
    ('swift', 'When argent performance becomes a swift action',
     'The class table lists it at 7th level, but the text says "at 13th level". Agree which applies (7th class level is the likelier reading).'),
]
TRAPS = [
    ['Argent and bardic performances can run together', 'An argent performance counts as a bardic performance for how many you can have at once.'],
    ['Song of Silver protects everyone from fear', 'Only a number of targets equal to your Cha modifier (minimum 1); the silver-weapon effect covers everyone in the area.'],
    ['Righteous chord ends your current song', 'It does not; it costs 2 rounds of performance and a standard action.'],
    ['Breath of life can be used any time', 'Once a day, on an ally getting the song\'s save bonus, and it ends the song for 3 rounds.'],
]
