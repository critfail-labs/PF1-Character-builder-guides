"""Envoy of Balance: content. Rules from classes/prestige.md (builder-ref text, Champions of Balance)."""

NAME, PACKAGE, VERSION, MOTIF = 'Envoy of Balance', 'prestige_envoy_of_balance', '1.0', 'book'
TAGLINE = 'a short guide to the Envoy of Balance prestige class, the neutral caster who keeps the cosmic scales level, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Envoy of Balance keeps full spellcasting at all ten levels and adds tools against aligned foes: better spell penetration '
        'against outsiders with an alignment subtype, four endowments, immunity to alignment-based magic from 5th, and a once-a-day '
        'power word kill touch at 10th. A neutral cleric gets the most from it, because one endowment makes envoy levels count for '
        'channel energy. Entry is easy for any neutral caster of 3rd-level spells.')

GLANCE = [
    ('Role', 'Full caster for a neutral character; best as a neutral cleric who channels both energies.'),
    ('Best way in', 'Wizard 5 or Cleric 5 (enter at 6th): 3rd-level spells and 5 ranks in two skills arrive together.'),
    ('Strengths', 'No caster levels lost; channel energy keeps growing for a cleric; immune to alignment-keyed spells and traps from 5th; mind blank as an endowment; power word kill 1/day at 10th.'),
    ('Weaknesses', 'Neutral only, and a god-granted caster needs a neutral god who grants both channels; several endowments need a specific feat; incisive spells is a small bonus.'),
]
BOTTOM = ('A good pick for a neutral cleric: enter at 6th as a cleric 5 with Versatile Channeler, take [[Endowment]] for spiritual '
          'equilibrium and twinned channeling, and keep both casting and channel energy at full strength. Wizards and sorcerers '
          'get full casting and the defensive features, but less from the endowments.')

HOW = {
    'Alignment': 'Neutral (true neutral).',
    'Feats': 'One of Augment Summoning (needs Spell Focus (conjuration)), Improved Counterspell, or Versatile Channeler (needs channel energy, and a neutral cleric or a necromancer): one or two feats.',
    'Skills': 'Knowledge (planes) and Spellcraft, 5 ranks each: 5th level at the earliest.',
    'Spells': 'Cast 3rd-level spells: wizard, cleric, druid or witch 5; sorcerer, oracle or arcanist 6.',
    'Special': 'If your spells come from a god, that god must be neutral and able to grant both positive and negative channeling. Agree the god with your GM; this guide does not list gods\' alignments.',
}
ENTRY = dict(ranks={'Knowledge (planes)': 5, 'Spellcraft': 5}, spell={'any': 3}, more_feats=1,
             other=['neutral alignment', 'one of Augment Summoning, Improved Counterspell or Versatile Channeler',
                    'a god who grants spells must be neutral and grant both channels'])

ROUTES = [
    dict(name='Cleric 5', how='Both skills are class skills; take Versatile Channeler at 1st. Needs a neutral god (or none, if your GM allows it).', sequence=[['Cleric', 5]]),
    dict(name='Wizard 5', how='Both skills are class skills; Improved Counterspell, or Spell Focus (conjuration) and Augment Summoning.', sequence=[['Wizard', 5]]),
    dict(name='Druid 5', how='Augment Summoning for summon nature\'s ally; Knowledge (planes) is not a class skill.', sequence=[['Druid', 5]]),
    dict(name='Sorcerer 6', how='3rd-level spells come at 6th; Knowledge (planes) is not a class skill.', sequence=[['Sorcerer', 6]], spell={'any': 3}),
]

FEATURES_INTRO = ('No new proficiencies. Spells per day: +1 level of a spellcasting class at every level, so no caster levels are lost. '
                  'd6, 1/2 BAB, good Will, 2 + Int skills. Ex-envoys of balance: an envoy who stops being neutral loses every class feature '
                  'until an atonement.')
FEATURES = '''
4 | Endowment | At 2nd, 4th, 6th and 8th, pick one: spiritual equilibrium (envoy levels count as cleric levels for channel energy, choose cure or inflict each time you convert, and Versatile Channeler uses your full level), twinned channeling (heal and harm the same targets with one channel), aligned counter and aligned annulment (counter or dispel an aligned spell with its opposite), planar parity (summons ignore protection from evil and similar wards), or utterly inscrutable (constant mind blank). | db=Endowment (Su)
4 | Ethical Paradox | At 5th, spells and effects keyed to alignment or faith (holy word, blasphemy, glyphs, alignment-keyed traps) treat you as the most favorable alignment. | db=Ethical Paradox (Su)
3 | Scales of Mortality | At 10th, once a day, a melee touch subjects a living, non-neutral target to power word kill; if it dies, you may true resurrect a dead creature of opposite alignment. | db=Scales of Mortality (Su)
2 | Retributive Symmetry | At 7th, once a day as an immediate action, a spell that targets you also hits its caster, as spell turning. | db=Retributive Symmetry (Su)
2 | Incisive Spells | +1 (+2 at 9th) on caster level checks against the spell resistance of creatures with an alignment subtype. | db=Incisive Spells (Su)
1 | Contravening Armament | At 3rd, your weapons bypass alignment-based DR, or an ally\'s for 1 minute (1/2 class level times a day). Useful for a melee ally; you rarely swing. | db=Contravening Armament (Su)
'''

FEEDERS = '''
4 | Cleric | Enters at 6th with Versatile Channeler; spiritual equilibrium keeps channel energy growing. Needs a neutral god who grants both channels.
3 | Wizard | Enters at 6th; full casting, mind blank and the anti-alignment defenses. Endowments do less.
3 | Druid | Enters at 6th with Augment Summoning; planar parity helps summons. Wild shape and the companion stall.
2 | Sorcerer | Enters at 7th; bloodline powers stall, and the endowments do little.
'''

PATH_ROUTE = 'Cleric 5'
PATH = dict(
    name='Twin-channel cleric', rating=3, tags=['casting', 'channel energy'],
    pitch='A human neutral cleric 5 with Versatile Channeler who enters at 6th and keeps both casting and channel energy at full strength.',
    online='Online at 6th; spiritual equilibrium at 7th; twinned channeling at 9th; ethical paradox at 10th; mind blank at 13th; scales of mortality at 15th.',
    round='Cast your best spell; when the party is hurt in a fight with undead, a twinned channel heals the living and harms the undead.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 13, Dex 12, Con 14, Int 12, Wis 18 (16 + 2), Cha 13.'),
           ('Classes', 'Cleric 5, Envoy of Balance 10, cleric 5.'),
           ('Alignment', 'Neutral; a neutral god who grants both channels (or none, if your GM allows it).')],
    sequence=[['Cleric', 5], ['Envoy of Balance', 10], ['Cleric', 5]],
    multiclass='Cleric to 5, all ten envoy levels, then cleric.',
    levels=[
        (1, 'Cleric 1: Versatile Channeler, Selective Channeling (human).'),
        (3, 'Cleric 3: Extra Channel.'),
        (5, 'Cleric 5: Extend Spell. 5 ranks each in Knowledge (planes) and Spellcraft.'),
        (6, 'Envoy of Balance 1: incisive spells +1.'),
        (7, 'Envoy of Balance 2: Quicken Spell. Endowment: spiritual equilibrium.'),
        (8, 'Envoy of Balance 3: contravening armament.'),
        (9, 'Envoy of Balance 4: Spell Penetration. Endowment: twinned channeling.'),
        (10, 'Envoy of Balance 5: ethical paradox.'),
        (11, 'Envoy of Balance 6: Greater Spell Penetration. Endowment: aligned counter.'),
        (12, 'Envoy of Balance 7: retributive symmetry.'),
        (13, 'Envoy of Balance 8: Persistent Spell. Endowment: utterly inscrutable (Ask Your GM #2).'),
        (15, 'Envoy of Balance 10: Heighten Spell. Scales of mortality.'),
        (17, 'Cleric 7: Maximize Spell.'),
        (19, 'Cleric 9: Toughness.'),
        (20, 'Cleric 10: caster level 20; 9th-level divine spells.'),
    ],
    items=[('Headband of inspired wisdom', 'Spells and DCs.'),
           ('Metamagic rod of extend', 'Longer buffs without higher slots.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Losing neutrality turns off every class feature.',
          'Twinned channeling uses an effective cleric level 2 lower for its amounts.',
          'Scales of mortality does nothing against neutral foes.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('EitR changes none of the three feat choices. If you take Augment Summoning, its prerequisite Spell Focus is unchanged too. '
              'The sample build takes Versatile Channeler, so nothing in it depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('god', 'A neutral god who grants both channels',
     'A god-granted caster needs a neutral god who can grant both positive and negative channeling. Agree the god with your GM from your campaign\'s sources, since this guide does not list gods\' alignments. Versatile Channeler also allows a neutral cleric with no god.'),
    ('inscrutable', '"Must be 8th level" for utterly inscrutable',
     'The text says an envoy "must be 8th level" to choose utterly inscrutable. The sample build reads that as 8th envoy level, the last endowment, which also meets any character-level reading.'),
]
TRAPS = [
    ['Scales of morality and scales of mortality are two features', 'They are the same 10th-level feature: the table says "morality", the text "Mortality".'],
    ['Spiritual equilibrium works for anyone with channel energy', 'It needs Versatile Channeler, and twinned channeling needs spiritual equilibrium first.'],
    ['Ethical paradox blocks all spells', 'Only effects keyed to alignment or faith; you still take normal damage and effects.'],
    ['Scales of mortality kills on a hit', 'Only a living target that is not neutral, and power word kill only kills a target with 100 hit points or fewer.'],
]
