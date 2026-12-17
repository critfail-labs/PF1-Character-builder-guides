"""Soul Warden: content. Rules from builder-ref text (Undead Slayer's Handbook pg. 30)."""

NAME, PACKAGE, VERSION, MOTIF = 'Soul Warden', 'prestige_soul_warden', '1.0', 'book'
TAGLINE = 'a short guide to the Soul Warden prestige class, the caster who hunts and commands the undead, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Soul Warden is a d8, 1/2 BAB undead hunter with good Will and 2 + Int skills that keeps spellcasting at all ten levels. It adds '
        'a positive-energy channel that only harms undead (3 + Cha a day, stacking dice with cleric channel), spends those channels to cast '
        'anti-undead spells (up to heal, breath of life and undeath to death at 10th) and adds them to your class list, regains channels by '
        'destroying undead, seizes control of an undead, wards an area, resists drain, and at 10th raises an anti-undead life shell. Bonus '
        'channel feats come every three levels. Entry needs a nonevil caster with Knowledge (religion) 5 and command undead or consecrate.')

GLANCE = [
    ('Role', 'Cleric, oracle or wizard in an undead-heavy campaign.'),
    ('Best way in', 'Cleric 5 (enter at 6th): consecrate is a cleric spell and Knowledge (religion) a class skill.'),
    ('Strengths', 'Casting at all 10 levels; extra harmful channels and spells cast from them; heal, breath of life and other cleric anti-undead spells join a wizard\'s list; three bonus channel feats; life shell.'),
    ('Weaknesses', 'Almost every feature only works against undead; d8 and 1/2 BAB; a cleric\'s domain powers and healing channel stop rising.'),
]
BOTTOM = ('A strong pick in an undead campaign: casting never slows, [[Channel Casting]] turns channels into anti-undead spells, and a wizard '
          'gains heal and breath of life. Outside such a campaign, most features sit idle.')

HOW = {
    'Alignment': 'Any nonevil.',
    'Skills': 'Knowledge (religion) 5 ranks: 5th level at the earliest.',
    'Spells': 'Cast command undead (sorcerer/wizard 2nd) or consecrate (cleric 2nd): 2nd-level spells, long before 5th for a full caster.',
}
ENTRY = dict(ranks={'Knowledge (religion)': 5}, spell={'any': 2},
             other=['any nonevil alignment', 'command undead or consecrate on your list'])

ROUTES = [
    dict(name='Cleric 5', how='Consecrate is a cleric spell; channel damage dice stack with your cleric channel.', sequence=[['Cleric', 5]]),
    dict(name='Wizard 5', how='Command undead is a wizard spell; Knowledge (religion) is a class skill; channel casting adds cleric healing spells to your list.', sequence=[['Wizard', 5]]),
    dict(name='Oracle 5', how='Knowledge (religion) is a class skill; consecrate must be a spell known.', sequence=[['Oracle', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. +1 level of spellcasting at all ten levels. d8, 1/2 BAB, good Will, 2 + Int skills.')
FEATURES = '''
4 | Channel Casting | At 2nd, spend a channel to cast an anti-undead spell (detect undead up to heal, breath of life and undeath to death at 10th); from 3rd, those spells join your class list at half the level. | db=Channel Casting (Su)
3 | Channel Damage | Channel positive energy to harm undead only, as a cleric of class level, 3 + Cha times a day; dice stack with other channel classes. | db=Channel Damage (Su)
3 | Bonus Feats | At 3rd, 6th and 9th: Channel Smite, Ectoplasmic Spell, Greater Channel Smite, Quick Channel, Threnodic Spell, Turn Undead or Undead Master. | db=Bonus Feats
3 | Harvest | At 4th, destroying an undead with channel or an instantaneous spell gives back a channel (once a round, up to class level a day). | db=Harvest (Su)
3 | Undead Imposition | At 5th, spend a channel to control one undead within 30 ft. for rounds equal to level (Will negates). | db=Undead Imposition (Su)
3 | Life Shell | At 10th, antilife shell against undead only, with fast healing 1 for the living inside, 10 minutes a day. | db=Life Shell (Sp)
2 | Negative Energy Ward | At 7th, once a day, a 15-ft. ward that keeps out weaker undead and burns and staggers stronger ones that fail a save. | db=Negative Energy Ward (Su)
2 | Necrotic Resistance | At 8th, 1 fewer point of ability drain and 1 fewer negative level from each effect; 2 at 10th. | db=Necrotic Resistance (Su)
2 | Corpse Whisperer | At 2nd, + half level on Charisma checks and skills against undead, including to control them. | db=Corpse Whisperer (Ex)
1 | Focus Item | You must present a focus item to channel or cast divine-focus spells. | db=Focus Item
'''

FEEDERS = '''
4 | Cleric | Channel dice stack and casting never slows; domain powers and healing channel stop rising.
4 | Wizard | Casting never slows, and heal and breath of life join the wizard list through channel casting.
3 | Oracle | Casting never slows; consecrate must be a spell known; revelations stall.
'''

PATH_ROUTE = 'Cleric 5'
PATH = dict(
    name='Warden of the restless dead', rating=4, tags=['casting', 'control'],
    pitch='A human cleric 5 who enters at 6th, takes all ten soul warden levels without losing a caster level, and finishes as a cleric.',
    online='Online at 6th (channel damage); channel casting at 7th; bonus feat at 8th; harvest at 9th; undead imposition at 10th; life shell at 15th.',
    round='Channel against packs of undead (selective, so allies are spared); spend channels to cast searing light or halt undead; control the strongest with undead imposition.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 14, Con 14, Int 10, Wis 18 (16 + 2), Cha 14.'),
           ('Classes', 'Cleric 5, Soul Warden 10, cleric 5.'),
           ('Alignment', 'Any nonevil.')],
    sequence=[['Cleric', 5], ['Soul Warden', 10], ['Cleric', 5]],
    multiclass='Cleric to 5, all ten soul warden levels, then cleric.',
    levels=[
        (1, 'Cleric 1: Selective Channeling, Improved Initiative (human).'),
        (3, 'Cleric 3: Extra Channel.'),
        (5, 'Cleric 5: Toughness. 5 ranks in Knowledge (religion).'),
        (6, 'Soul Warden 1: channel damage, focus item.'),
        (7, 'Soul Warden 2: Quicken Spell. Channel casting, corpse whisperer.'),
        (8, 'Soul Warden 3: Channel Smite (bonus) from soul warden.'),
        (9, 'Soul Warden 4: Extend Spell. Harvest.'),
        (10, 'Soul Warden 5: undead imposition.'),
        (11, 'Soul Warden 6: Spell Penetration; Quick Channel (bonus) from soul warden.'),
        (12, 'Soul Warden 7: negative energy ward.'),
        (13, 'Soul Warden 8: Greater Spell Penetration. Necrotic resistance.'),
        (14, 'Soul Warden 9: Turn Undead (bonus) from soul warden.'),
        (15, 'Soul Warden 10: Iron Will. Life shell.'),
        (17, 'Cleric 7: Heighten Spell.'),
        (19, 'Cleric 9: Lightning Reflexes.'),
    ],
    items=[('Phylactery of positive channeling', 'More channel damage dice (headband slot).'),
           ('Holy symbol as focus item', 'Channel and divine-focus spells.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Most features need undead foes.',
          'Domain powers and the healing channel stop rising.',
          'd8 and 1/2 BAB.'],
    eitr='',
    ask=[1],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry. The sample build\'s channel and caster feats read the same in EitR.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build']

ASK = [
    ('dice', 'Channel damage dice with cleric levels',
     'Channel damage uses your soul warden level, and stacks with other channel classes for damage dice. Agree with your GM how a cleric 5 / soul warden 4 channels against undead (as cleric 9 is the usual reading) and that its uses (3 + Cha) are separate from your cleric channels.'),
]
TRAPS = [
    ['Channel damage heals the living', 'It only harms undead.'],
    ['Channel casting spells are on my list from 2nd', 'You cast them by spending a channel from 2nd; they join your class list (at half the warden level) from 3rd.'],
    ['Life shell keeps out every creature', 'Only undead.'],
    ['Soul warden levels lose casting', 'No: casting rises at all ten levels.'],
]
