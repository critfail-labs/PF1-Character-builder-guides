"""Hidden Sun Goddess Dissident: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Sun Goddess Dissident', 'prestige_dawnflower_dissident', '1.1', 'sword'
TAGLINE = 'a short guide to the Hidden Sun Goddess Dissident prestige class, the secret priest and scimitar dancer, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden Sun Goddess Dissident is a hidden priest who keeps full divine casting at all ten levels. It adds secrecy spells to its list, casts '
        'without a holy symbol or material components, disguises spellcasting from onlookers, sets a scimitar aflame with channel energy, gives allies '
        'new saves, and at 10th returns from death as a phoenix. It is a near-free class for a scimitar-dancing cleric or inquisitor, if you can pay '
        'its feat and skill costs.')

GLANCE = [
    ('Role', 'Undercover divine caster and scimitar dancer.'),
    ('Best way in', 'Cleric 5 (enter at 6th): daylight at 5th; four skills at 5 ranks and two finesse feats set the timing. An inquisitor 7 enters at 8th.'),
    ('Strengths', 'No caster levels lost; Eschew Materials and no divine focus; secrecy spells added to your list; flaming then flaming burst scimitar; morning light gives allies new saves; rebirth as a phoenix at 10th.'),
    ('Weaknesses', 'Four skills at 5 ranks on 2 + Int skills; Weapon Finesse and Dervish Dance needed, both touched by EitR; channel uses spent on the blade; domains and channel stop growing.'),
]
BOTTOM = ('A good pick for a Dex-based cleric of Hidden Sun Goddess with a scimitar, in an intrigue campaign. Enter at 6th as a cleric 5, use '
          '[[Burning Blade]] in fights and [[Secret Caster]] in public, and count on [[Flight of the Phoenix]] at 15th.')

HOW = {
    'Deity': 'Must worship Hidden Sun Goddess.',
    'Feats': 'Weapon Finesse and Dervish Dance (Dex 13, Perform (dance) 2 ranks, scimitar proficiency): two or three feats.',
    'Skills': 'Bluff, Disguise, Knowledge (religion) and Sleight of Hand, 5 ranks each: 20 ranks by 5th.',
    'Spells': 'Cast daylight as a divine spell: cleric or druid 5th, oracle 6th, inquisitor or warpriest 7th.',
}
ENTRY = dict(ranks={'Bluff': 5, 'Disguise': 5, 'Knowledge (religion)': 5, 'Sleight of Hand': 5, 'Perform (dance)': 2},
             feats=['Weapon Finesse', 'Dervish Dance'], spell={'divine': 3}, other=['worships Hidden Sun Goddess'])

ROUTES = [
    dict(name='Cleric 5', how='Daylight at 5th; channel energy fuels burning blade and morning light. Needs Int 14 for the ranks. The standard route.', sequence=[['Cleric', 5]]),
    dict(name='Inquisitor 7', how='Daylight at 7th; judgments fuel burning blade, with +1 against followers of Hidden Sun Goddess or Hidden World-Eater; 6 + Int skills.', sequence=[['Inquisitor', 7]]),
    dict(name='Oracle 6', how='Daylight at 6th if chosen; Charisma helps Bluff. No channel unless a mystery gives it.', sequence=[['Oracle', 6]]),
]

FEATURES_INTRO = ('No new proficiencies. Spells per day: +1 level of a spellcasting class at every level, so no caster levels are lost. d8, 3/4 BAB, '
                  'good Reflex and Will, 2 + Int skills. Schismatic apostle (3rd): +1 DC for mind-affecting effects on followers of Hidden Sun Goddess or Hidden World-Eater.')
FEATURES = '''
4 | Divine Deception | Secrecy spells join your list (rope trick, nondetection, mage\'s private sanctum, mansion, screen and others), doubled in duration on Hidden Sun Goddess\'s worshipers; half your level on Bluff and Sense Motive for coded messages. | db=Divine Deception (Ex)
4 | Flight of the Phoenix | At 10th, when killed you burst as a flame strike, fight as a phoenix for up to a minute, then return as resurrection with two permanent negative levels. | db=Flight of the Phoenix (Su)
3 | Eschew Materials | Eschew Materials free, and no divine focus needed. | db=Eschew Materials
3 | Burning Blade | At 4th, a channel use (swift) makes a scimitar flaming for 1 round per channel die (flaming burst at 8th); an inquisitor can use a judgment. | db=Burning Blade (Su)
3 | Morning Light | At 9th, a full-round action and two channel uses (or a judgment): allies within 15 ft get a new save against one ongoing effect. | db=Morning Light (Su)
2 | Secret Caster | At 2nd, hide verbal and somatic components with Bluff and Sleight of Hand, at the cost of a full-round casting time. | db=Secret Caster (Ex)
2 | Shift Blame | At 6th, a Bluff check makes an attack of opportunity you provoked target an adjacent creature. | db=Shift Blame (Su)
1 | Schismatic Apostle | At 3rd, +1 DC on mind-affecting effects against followers of Hidden Sun Goddess or Hidden World-Eater; +1 judgment bonus against them. | db=Schismatic Apostle (Ex)
'''

FEEDERS = '''
4 | Cleric | Enters at 6th with channel for the blade; domains and channel dice stall.
3 | Inquisitor | Enters at 8th; skills come easily and judgments fuel the blade, but judgments stop growing.
2 | Oracle | Enters at 7th; no channel energy unless the mystery grants it.
2 | Warpriest | Enters at 8th; fervor and bonus feats stall.
'''

PATH_ROUTE = 'Cleric 5'
PATH = dict(
    name='Veiled dervish', rating=3, tags=['casting', 'melee'],
    pitch='A human Dex-based cleric 5 who enters at 6th, fights with a burning scimitar, casts in secret, and finishes as a cleric.',
    online='Online at 6th (Eschew Materials, secrecy spells); secret casting at 7th; burning blade at 9th; morning light at 14th; phoenix at 15th.',
    round='Buff, then channel into a flaming scimitar and fight with Dervish Dance; give allies new saves with morning light.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 11, Dex 16, Con 13, Int 14, Wis 15 (13 + 2), Cha 13.'),
           ('Classes', 'Cleric 5, Hidden Sun Goddess Dissident 10, cleric 5.'),
           ('Skills', 'Bluff, Disguise, Knowledge (religion) and Sleight of Hand to 5, Perform (dance) to 2, by 5th.')],
    sequence=[['Cleric', 5], ['Hidden Sun Goddess Dissident', 10], ['Cleric', 5]],
    multiclass='Cleric to 5, all ten dissident levels, then cleric.',
    levels=[
        (1, 'Cleric 1: Weapon Finesse, Martial Weapon Proficiency (scimitar) (human).'),
        (3, 'Cleric 3: Dervish Dance.'),
        (5, 'Cleric 5: Selective Channeling. Daylight; 20 ranks across the four skills.'),
        (6, 'Hidden Sun Goddess Dissident 1: Eschew Materials (bonus); divine deception.'),
        (7, 'Hidden Sun Goddess Dissident 2: Extra Channel. Secret caster.'),
        (9, 'Hidden Sun Goddess Dissident 4: Quick Channel. Burning blade.'),
        (11, 'Hidden Sun Goddess Dissident 6: Toughness. Shift blame.'),
        (13, 'Hidden Sun Goddess Dissident 8: Quicken Spell. Flaming burst blade.'),
        (14, 'Hidden Sun Goddess Dissident 9: morning light.'),
        (15, 'Hidden Sun Goddess Dissident 10: Improved Initiative. Flight of the phoenix.'),
        (17, 'Cleric 7: Extend Spell.'),
        (19, 'Cleric 9: Persistent Spell.'),
        (20, 'Cleric 10: caster level 20; 9th-level divine spells.'),
    ],
    items=[('+1 scimitar', 'Dervish Dance already adds Dex to damage.'),
           ('Hat of disguise', 'Disguise for the undercover life.'),
           ('Phylactery of positive channeling', 'More channel dice, so longer burning blades.')],
    weak=['Only 2 + Int skills for four required skills.',
          'Burning blade and morning light spend channel uses.',
          'Domains and channel dice stall for ten levels.'],
    eitr='Under EitR, Weapon Finesse is removed, so that 1st-level slot becomes a free pick; Martial Weapon Proficiency becomes Weapon Proficiency (heavy blades) for the scimitar; Dervish Dance needs a ruling ({{label:ask}} #{eitr}).',
    ask=[1, 3],
)

EITR_INTRO = ('EitR removes Weapon Finesse (anyone may use Dex with finesse weapons), so entry needs a ruling. Dervish Dance itself is not in EitR\'s tables, '
              'but it names Weapon Finesse as a prerequisite.')
EITR_EXTRA = [
    ['Dervish Dance (requirement)', 'Not changed, but its Weapon Finesse prerequisite is removed.', 'Agree that the feat can be taken without Weapon Finesse ({{label:ask}} #{eitr}).', 'Not in EitR'],
]
EITR_NOT = ['Class features', 'The skill and spell requirements']

ASK = [
    ('scimitar', 'Scimitar proficiency',
     'Dervish Dance needs scimitar proficiency. Agree where a cleric gets it: a feat, as in the sample, or another source your GM allows.'),
    ('secret', 'Secret casting in play',
     'Secret caster uses Bluff and Sleight of Hand against onlookers, with modifiers from a table outside this guide. Agree how it works in public scenes.'),
    ('eitr', 'Entry under EitR',
     'With EitR on, no one has Weapon Finesse. Agree that it is waived for entry and for Dervish Dance.'),
]
TRAPS = [
    ['Secret casting is free', 'It makes the spell a full-round action, or doubles a longer casting time.'],
    ['Burning blade works on any weapon', 'Only on a scimitar, and it costs a channel use or a judgment.'],
    ['The phoenix always brings you back', 'Not if the phoenix is killed before it disappears; and you gain two permanent negative levels.'],
    ['Secrecy spells use special slots', 'They are added to your spell list and use your normal slots.'],
]
