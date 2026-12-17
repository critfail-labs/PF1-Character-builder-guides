"""Death Slayer: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide)."""

NAME, PACKAGE, VERSION, MOTIF = 'Death Slayer', 'prestige_death_slayer', '1.0', 'sword'
TAGLINE = 'a short guide to the Death Slayer prestige class, the sawtooth-sabre undead hunter, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Death Slayer is a divine caster who hunts undead with a sawtooth sabre. It keeps eight of ten levels of casting, adds its own channel '
        'energy that stacks with a cleric\'s against undead, and channel smites the sabre many times a day without spending channel uses. Favored enemy, '
        'a bane sabre and a positive-energy aura with fast healing follow. Against undead it is excellent; elsewhere it gives up two caster levels for little.')

GLANCE = [
    ('Role', 'Melee divine caster built to destroy undead.'),
    ('Best way in', 'Cleric 5 (enter at 6th): 3rd-level spells at 5th, three feats by 5th, and 5 ranks in three skills. Inquisitors and warpriests enter at 8th.'),
    ('Strengths', 'Channel dice against undead stack with cleric levels; swift smite gives class-level free channel smites a day, decided after the attack roll; favored enemy (undead) +4; sabre bane and +50% channel damage; aura of life with fast healing 10.'),
    ('Weaknesses', 'Two caster levels lost; almost everything works only on undead; three feats to enter, two touched by EitR; the class channel never heals.'),
]
BOTTOM = ('A strong pick for a cleric or inquisitor in an undead-heavy campaign, and a weak one elsewhere. Enter at 6th as a cleric 5, '
          'use [[Swift Smite]] to channel through the sabre on hits, and [[Infuse Sabre]] before big channels.')

HOW = {
    'Feats': 'Exotic Weapon Proficiency (sawtooth sabre) and Weapon Focus (sawtooth sabre), each needing BAB +1, and Great Fortitude: three feats.',
    'Skills': 'Knowledge (religion), Perception and Stealth, 5 ranks each: 5th level at the earliest.',
    'Spells': 'Cast 3rd-level divine spells: cleric or druid 5th, oracle 6th, inquisitor or warpriest 7th.',
}
ENTRY = dict(ranks={'Knowledge (religion)': 5, 'Perception': 5, 'Stealth': 5},
             feats=['Exotic Weapon Proficiency', 'Great Fortitude', 'Weapon Focus'], spell={'divine': 3})

ROUTES = [
    dict(name='Cleric 5', how='3rd-level spells and the third feat at 5th; cleric channel stacks with the class\'s against undead. The standard route.', sequence=[['Cleric', 5]]),
    dict(name='Oracle 6', how='3rd-level spells at 6th; the life mystery\'s channel stacks.', sequence=[['Oracle', 6]]),
    dict(name='Inquisitor 7', how='3rd-level spells at 7th; Knowledge (religion), Perception and Stealth are class skills.', sequence=[['Inquisitor', 7]]),
    dict(name='Warpriest 7', how='3rd-level spells at 7th; bonus feats cover the combat feats.', sequence=[['Warpriest', 7]], bonus_feats={3: 1, 6: 1}),
]

FEATURES_INTRO = ('No new proficiencies. Spells per day: +1 level of a spellcasting class at 2nd to 5th and 7th to 10th; none at 1st or 6th. '
                  'd8, 3/4 BAB, good Fortitude and Will, 4 + Int skills.')
FEATURES = '''
5 | Swift Smite | At 3rd, class-level extra Channel Smites a day without spending channel uses, and you can decide after the attack roll. | db=Swift Smite (Su)
4 | Channel Energy | Positive channel that only harms undead: 1d6 at 1st, +1d6 every 2 levels, 3 + Cha times a day; dice stack with other channel classes against undead. | db=Channel Energy (Su)
4 | Infuse Sabre | At 4th, a swift action for 3 rounds: +50% channel damage, and undead take -2 on saves against your channels and spells; 2/day at 7th, 3/day at 10th. | db=Infuse Sabre (Su)
4 | Aura of Life | At 10th, up to 10 rounds a day, a 10-ft aura deals 4d6 to undead each turn and gives you fast healing 10. | db=Aura of Life (Su)
3 | Favored Enemy | Undead as a favored enemy at 2nd (+2), +4 at 6th; stacks with other favored enemy bonuses. | db=Favored Enemy (Ex
3 | Channel Smite | Channel Smite free at 1st (another bonus feat if you have it). | db=Channel Smite
3 | Bonus Feats | At 2nd, 5th and 8th: Extra Channel, Improved Channel, Quick Channel, Greater Channel Smite, Turn Undead and other channel feats. | db=Bonus Feats
3 | Undead Bane | At 8th, a sawtooth sabre you wield is a bane weapon against undead. | db=Undead Bane
3 | Deadly Conviction | At 6th, +4 morale on saves against undead effects, and ignore 1 negative level once a day. | db=Deadly Conviction (Su)
2 | Gravegaze | Deathwatch at all times. | db=Gravegaze (Su)
'''

FEEDERS = '''
4 | Cleric | Enters at 6th; channel dice stack against undead and domains wait.
4 | Inquisitor | Enters at 8th with all three skills; bane and judgments stall.
3 | Oracle | Enters at 7th; best with the life mystery\'s channel.
3 | Warpriest | Enters at 8th; bonus feats pay for entry; fervor stalls.
'''

PATH_ROUTE = 'Cleric 5'
PATH = dict(
    name='Grave warden', rating=3, tags=['melee', 'undead-hunter'],
    pitch='A human cleric 5 who enters at 6th, smites undead with a sawtooth sabre on every hit, and finishes as a cleric.',
    online='Online at 6th (channel, Channel Smite); swift smite at 8th; infuse sabre at 9th; undead bane at 13th; aura of life at 15th.',
    round='Infuse the sabre, attack, and spend a swift smite after a good roll; channel on crowds of undead.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 16, Dex 10, Con 14, Int 10, Wis 16 (14 + 2), Cha 14.'),
           ('Classes', 'Cleric 5, Death Slayer 10, cleric 5.'),
           ('Channel', 'Positive energy; Knowledge (religion), Perception and Stealth to 5 by 5th.')],
    sequence=[['Cleric', 5], ['Death Slayer', 10], ['Cleric', 5]],
    multiclass='Cleric to 5, all ten death slayer levels, then cleric.',
    levels=[
        (1, 'Cleric 1: Great Fortitude, Improved Initiative (human).'),
        (3, 'Cleric 3: Exotic Weapon Proficiency (sawtooth sabre).'),
        (5, 'Cleric 5: Weapon Focus (sawtooth sabre). 3rd-level spells.'),
        (6, 'Death Slayer 1: Channel Smite (bonus). Channel energy, gravegaze.'),
        (7, 'Death Slayer 2: Toughness; Quick Channel (bonus). Favored enemy (undead).'),
        (8, 'Death Slayer 3: swift smite.'),
        (9, 'Death Slayer 4: Extra Channel. Infuse sabre.'),
        (10, 'Death Slayer 5: Improved Channel (bonus).'),
        (11, 'Death Slayer 6: Iron Will. Deadly conviction.'),
        (13, 'Death Slayer 8: Quicken Spell; Turn Undead (bonus). Undead bane.'),
        (15, 'Death Slayer 10: Persistent Spell. Aura of life.'),
        (17, 'Cleric 7: Extend Spell.'),
        (19, 'Cleric 9: Spell Penetration.'),
        (20, 'Cleric 10: caster level 18; 9th-level divine spells.'),
    ],
    items=[('Holy sawtooth sabre', 'Good-aligned damage against undead.'),
           ('Phylactery of positive channeling', 'More channel dice.'),
           ('Headband of inspired wisdom', 'Spells and DCs.')],
    weak=['Two caster levels lost.',
          'Most features only work against undead.',
          'Three feats spent on entry.'],
    eitr='Under EitR, Exotic Weapon Proficiency is removed (Weapon Proficiency covers a group; the sabre is in both blade groups) and Weapon Focus covers a weapon group, so the 3rd and 5th-level feats change.',
    ask=[1],
)

EITR_INTRO = ('EitR changes two of the three required feats: Exotic Weapon Proficiency is replaced by Weapon Proficiency in a group (the sawtooth sabre is in '
              'both the heavy and light blades groups), and Weapon Focus covers a whole group. Great Fortitude is unchanged.')
EITR_EXTRA = []
EITR_NOT = ['Class features', 'The skill and spell requirements']

ASK = [
    ('undead', 'How many undead?',
     'Almost every feature works only on undead. Agree with your GM how often the campaign will face them.'),
    ('sabre', 'The sawtooth sabre',
     'Infuse sabre and undead bane need a sawtooth sabre. Agree whether it is available where you play.'),
]
TRAPS = [
    ['The class channel heals', 'It only harms undead.'],
    ['Swift smite spends channel uses', 'Its extra smites are free, but they can only be used for Channel Smite.'],
    ['Infuse sabre lasts all fight', 'Three rounds, 1 to 3 times a day.'],
    ['Casting advances every level', 'Not at 1st or 6th: two caster levels lost.'],
]
