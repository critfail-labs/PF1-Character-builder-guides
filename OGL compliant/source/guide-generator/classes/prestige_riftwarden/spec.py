"""Riftwarden: content. Rules from builder-ref text (Paths of Prestige pg. 46)."""

NAME, PACKAGE, VERSION, MOTIF = 'Riftwarden', 'prestige_riftwarden', '1.0', 'book'
TAGLINE = 'a short guide to the Riftwarden prestige class, the caster who seals planar rifts and banishes outsiders, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Riftwarden is a d8, 3/4 BAB anti-outsider caster with good Fortitude and Will and 4 + Int skills. It keeps spellcasting at '
        'seven of ten levels and turns it against summoners and travellers: summon monster spells become swift-action counterspells against '
        'conjuration (summoning), you can counter teleports near you and later yank teleporters back, and a planar channel harms extraplanar '
        'creatures, then panics or staggers them, and at 8th banishes them outright if they fail the save. Entry needs Spell Focus (abjuration), '
        'Spell Penetration, 5 ranks of Knowledge (planes), Abyssal and Infernal, and magic circle against evil.')

GLANCE = [
    ('Role', 'Cleric or wizard who fights demons, devils and other outsiders, and shuts down summoners and teleporters.'),
    ('Best way in', 'Wizard 5 or cleric 5 (enter at 6th): magic circle against evil is a 3rd-level spell for both.'),
    ('Strengths', 'Casting at 7 of 10 levels; planar channel banishes on a failed save from 8th; +1 to +3 DC and caster level against outsiders; counters summons and teleports.'),
    ('Weaknesses', 'Loses three caster levels; narrow outside a planar campaign; counterport needs readied actions until 10th; planar channel cannot heal or take channel feats.'),
]
BOTTOM = ('A solid pick in a campaign full of outsiders and summoners (a demon-war or planar campaign), and a poor one elsewhere: '
          'three lost caster levels buy [[Planar Purge]] and the counterspell tricks.')

HOW = {
    'Alignment': 'Any nonevil.',
    'Feats': 'Spell Focus (abjuration) and Spell Penetration: two caster feats.',
    'Skills': 'Knowledge (planes) 5 ranks: 5th level at the earliest.',
    'Special': 'Speak Abyssal and Infernal: bonus languages from Intelligence or ranks in Linguistics.',
    'Spells': 'Cast magic circle against evil (a 3rd-level spell for clerics and wizards), or have it as a spell-like ability.',
}
ENTRY = dict(ranks={'Knowledge (planes)': 5}, spell={'any': 3}, feats=['Spell Focus', 'Spell Penetration'],
             other=['any nonevil alignment', 'speak Abyssal and Infernal', 'magic circle against evil on your list'])

ROUTES = [
    dict(name='Wizard 5', how='Knowledge (planes) is a class skill and both languages are easy bonus languages; arcane school powers stall.', sequence=[['Wizard', 5]]),
    dict(name='Cleric 5', how='Knowledge (planes) is a class skill; planar channel stacks well with a cleric\'s own channel uses.', sequence=[['Cleric', 5]]),
    dict(name='Sorcerer 6', how='Magic circle against evil must be one of your spells known; Knowledge (planes) is cross-class.', sequence=[['Sorcerer', 6]]),
    dict(name='Oracle 6', how='Knowledge (planes) is a class skill; magic circle against evil must be a spell known.', sequence=[['Oracle', 6]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. +1 level of spellcasting at levels 2, 3, 4, 6, 7, 8 and 10 (not 1st, 5th or 9th). '
                  'd8, 3/4 BAB, good Fortitude and Will, 4 + Int skills.')
FEATURES = '''
4 | Planar Purge | At 8th, an extraplanar creature that fails its save against planar channel is banished to its home plane (no further save), unless its HD exceed twice your class level. | db=Planar Purge (Su)
3 | Planar Channel | At 2nd, channel energy that harms only extraplanar creatures, as a cleric of your highest caster level; 3 + casting modifier times a day; no channel feats. | db=Planar Channel (Su)
3 | Eradication | At 3rd, +1 sacred on saves against outsiders, and +1 DC and caster level on effects against outsiders or that stop planar travel and teleports; +2 at 6th, +3 at 9th. | db=Eradication (Su)
3 | Planar Scourge | At 5th, a failed save against planar channel also panics, sickens or staggers for 1d4 rounds. | db=Planar Scourge (Su)
2 | Counter-Summons | Ready a summon monster spell as a quickened counterspell against conjuration (summoning) of its level or lower; an immediate action from 5th. | db=Counter-Summons (Su)
2 | Counterport | At 4th, ready an action to counter a teleport into or out of 30 ft., with the same spell or any conjuration spell a level higher. | db=Counterport (Su)
2 | Improved Counterport | At 7th, redirect a teleporting creature within 30 ft. for 1d6 damage per class level (Fort halves and negates); summoned creatures in your reach provoke. | db=Improved Counterport (Su)
2 | Greater Counterport | At 10th, counterport as an immediate action; spend two planar channels to pull back a creature that just teleported away. | db=Greater Counterport (Su)
2 | Planar Guide | At 1st, 4th, 7th and 10th, an outsider favored enemy, a planar favored terrain, or terrain mastery for a plane; the bonuses do not escalate. | db=Planar Guide (Ex)
'''

FEEDERS = '''
4 | Wizard | Earliest entry; Knowledge (planes) and languages come easily; the summon monster list feeds counter-summons.
4 | Cleric | Earliest entry; planar channel adds harmful channels; summon monster on the list.
3 | Oracle | Knowledge (planes) fits; summon monster and magic circle must be spells known.
2 | Sorcerer | Enters a level later; few spells known to spare for counters.
'''

PATH_ROUTE = 'Wizard 5'
PATH = dict(
    name='Rift sealer', rating=3, tags=['casting', 'control'],
    pitch='A human wizard 5 who enters at 6th, takes all ten riftwarden levels to fight outsiders and summoners, and finishes as a wizard.',
    online='Online at 7th (planar channel); eradication at 8th; counterport at 9th; planar scourge at 10th; planar purge at 13th; greater counterport at 15th.',
    round='Planar channel against a crowd of outsiders, which panics them and later banishes the ones that fail; keep a summon monster spell ready to counter an enemy summoner.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 18 (16 + 2), Wis 12, Cha 14.'),
           ('Classes', 'Wizard 5, Riftwarden 10, wizard 5.'),
           ('Alignment', 'Any nonevil.')],
    sequence=[['Wizard', 5], ['Riftwarden', 10], ['Wizard', 5]],
    multiclass='Wizard to 5, all ten riftwarden levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Spell Focus (abjuration), Spell Penetration (human); Scribe Scroll (bonus) from wizard. Abyssal and Infernal as bonus languages.'),
        (3, 'Wizard 3: Improved Initiative.'),
        (5, 'Wizard 5: Toughness; Extend Spell (bonus) from wizard. 5 ranks in Knowledge (planes).'),
        (6, 'Riftwarden 1: counter-summons, planar guide (favored enemy).'),
        (7, 'Riftwarden 2: Greater Spell Penetration. Planar channel.'),
        (8, 'Riftwarden 3: eradication +1.'),
        (9, 'Riftwarden 4: Spell Focus (conjuration). Counterport, planar guide.'),
        (10, 'Riftwarden 5: planar scourge.'),
        (11, 'Riftwarden 6: Augment Summoning. Eradication +2.'),
        (13, 'Riftwarden 8: Quicken Spell. Planar purge.'),
        (15, 'Riftwarden 10: Iron Will. Greater counterport, planar guide.'),
        (17, 'Wizard 7: Heighten Spell.'),
        (19, 'Wizard 9: Lightning Reflexes.'),
        (20, 'Wizard 10: Maximize Spell (bonus) from wizard.'),
    ],
    items=[('Headband of vast intelligence', 'Spell DCs and planar channel uses.'),
           ('Metamagic rod of extend', 'Longer magic circles and protections.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Three caster levels lost.',
          'Narrow away from outsiders and summoners.',
          'Counter-summons and counterport need readied actions early on.'],
    eitr='',
    ask=[1],
)

EITR_INTRO = ('Neither entry feat, Spell Focus nor Spell Penetration, is removed or changed by EitR, so entry is the same. The sample build\'s '
              'caster feats read the same in EitR.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build']

ASK = [
    ('counter', 'Counterspelling with summon monster and teleports',
     'Counter-summons and counterport use the counterspell rules in unusual ways. Agree with your GM how you identify the incoming spell (Spellcraft), which summon monster level counters which spell, and how many readied actions you need before 5th and 10th.'),
    ('purge', 'Planar purge and planar channel saves',
     'Planar purge banishes on a failed save against planar channel. Agree with your GM the planar channel save DC (as a cleric\'s channel: 10 + half the level used + your casting modifier is the usual reading) and which creatures count as extraplanar on their home plane.'),
]
TRAPS = [
    ['Planar channel harms every outsider', 'Only creatures with the extraplanar subtype, that is, away from their home plane.'],
    ['Planar channel can heal or take Selective Channeling', 'It only harms, and no channel feat or item can modify it.'],
    ['Riftwarden levels add casting at every level', 'Only at 2nd to 4th, 6th to 8th and 10th: seven of ten.'],
    ['Planar guide bonuses rise like a ranger\'s', 'They do not escalate when you pick new enemies or terrains.'],
]
