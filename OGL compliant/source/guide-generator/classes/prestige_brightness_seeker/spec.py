"""Brightness Seeker: content. Rules from classes/prestige.md (builder-ref text, Elves of MathFinder World; D&D 3.5-era)."""

NAME, PACKAGE, VERSION, MOTIF = 'Brightness Seeker', 'prestige_brightness_seeker', '1.1', 'leaf'
TAGLINE = 'a short guide to the Brightness Seeker prestige class, the elven seer of past lives, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 2

LEAD = ('[3.5e-era] The Brightness Seeker is a five-level elf-only class of seers who read omens, call on the traits of past animal lives, '
        'and learn to wild shape. It ends with an aura that protects allies from fear and the power to come back from death as an animal. '
        'It was written before the MathFinder RPG and uses 3.5 skills (Spot, Listen, Hide, Concentration), so your GM must convert it '
        '({{label:ask}} #{convert}). It has no spellcasting advance, so casters pay five caster levels for it.')

GLANCE = [
    ('Role', 'Elven seer and shapechanger: omens for the party, a past-life trait each day, extra wild shape, and protection from fear.'),
    ('Best way in', 'Druid 8 (enter at 9th): 8 ranks of Knowledge (religion) set the timing for every route. Inquisitor 8 also has all four skills as class skills.'),
    ('Strengths', 'Wings, +3 natural armor or darkvision for a whole day from 2nd; wild shape uses and forms stack with a druid\'s; allies within 10 ft get +10 against fear; rebirth as an animal.'),
    ('Weaknesses', '3.5-era rules that need conversion; elves only; no spellcasting advance, so five caster levels lost; omens take an hour each; entry not before 9th.'),
]
BOTTOM = ('A flavorful but costly detour for an elf druid in a nature or reincarnation story. Enter at 9th as a druid 8, use '
          '[[Channel Past Incarnation]] for wings or thick hide each day, and expect to finish one spell level behind a single-classed druid.')

HOW = {
    'Feat': 'Iron Will: a cheap feat any character can take at 1st.',
    'Race': 'Elf.',
    'Skills': 'Spot 4, Survival 4, and Knowledge (nature) and Knowledge (religion) at 4 and 8 ranks (either way round). Spot is not a MathFinder skill; the usual conversion is Perception ({{label:ask}} #{convert}).',
}
ENTRY = dict(ranks={'Perception': 4, 'Survival': 4, 'Knowledge (nature)': 4, 'Knowledge (religion)': 8}, feats=['Iron Will'], other=['elf'])

ROUTES = [
    dict(name='Druid 8', how='Perception, Survival and Knowledge (nature) are class skills; religion is cross-class. Wild shape forms and uses stack.', sequence=[['Druid', 8]]),
    dict(name='Inquisitor 8', how='All four skills are class skills; judgments and spells stall.', sequence=[['Inquisitor', 8]]),
    dict(name='Ranger 8', how='Perception, Survival and Knowledge (nature) are class skills; full BAB stalls at 3/4.', sequence=[['Ranger', 8]]),
    dict(name='Cleric 8', how='Knowledge (religion) is a class skill, the other three cross-class; casting stalls.', sequence=[['Cleric', 8]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies and no spellcasting advance. d8, 3/4 BAB, good Fortitude and Will. '
                  'Favored pilgrim: elves who believe in the Brightness start one step friendlier to you.')
FEATURES = '''
4 | Channel Past Incarnation | At 2nd, once a day after 1 hour of meditation, gain one trait for a day: bite and claws (1d6), blindsense 30 ft, darkvision 60 ft, scent, endure elements, +3 natural armor, a 40 ft swim speed with water breathing, or 40 ft wings. | db=Channel Past Incarnation (Su)
4 | Tranquility Aura | At 4th, friendly creatures within 10 ft get +10 resistance on saves against fear. | db=Tranquility Aura (Ex)
3 | Discover Omen | Once a day per class level, an hour of meditation and a d20 + class level + Cha check (DC 20) gives a creature an omen: a one-time insight bonus equal to your class level on one roll or against one attack. | db=Discover Omen (Su)
3 | Wild Shape | At 3rd, wild shape as a druid once a day, twice at 5th. Uses stack with other wild shape, and class levels stack with druid levels for what you can become. | db=Wild Shape (Su)
3 | Rebirth | At 5th, if killed by violence (not a death effect or turned undead), return within a week as an adult animal of your size with a permanent negative level until you level up; a DC 20 Will save each level restores your elf form. | db=Rebirth (Su)
2 | Tranquility | At 2nd, +10 resistance on your own saves against fear. | db=Tranquility (Ex)
2 | One With Nature | At 4th, commune with nature at will, with its 10 minutes of concentration. | db=One With Nature (Sp)
1 | Common Ground | At 3rd, wild empathy using class level + Cha; stacks with other wild empathy levels. | db=Common Ground (Ex)
1 | Favored Pilgrim | Elves who believe in the Brightness start one attitude step friendlier. | db=Favored Pilgrim (Ex)
'''

FEEDERS = '''
3 | Druid | Enters at 9th; wild shape forms and uses stack, but five caster levels are lost.
3 | Inquisitor | Enters at 9th with all four skills as class skills; judgments and spells stall.
2 | Ranger | Enters at 9th; the traits and fear aura suit a skirmisher, but BAB and the combat style stall.
2 | Hunter | Enters at 9th; skills fit, but its companion and casting stall.
1 | Cleric | Enters at 9th; three cross-class skills and five lost caster levels.
'''

PATH_ROUTE = 'Druid 8'
PATH = dict(
    name='Many-lived druid', rating=2, tags=['shapechanging', 'support'],
    pitch='An elf druid 8 who enters at 9th, wears wings or thick hide from a past life, guards the party from fear, and finishes as a druid.',
    online='Online at 9th (omens); past-life trait at 10th; extra wild shape at 11th; fear aura at 12th; rebirth at 13th.',
    round='Wild shape and fight, or summon and cast; your allies within 10 ft ignore fear.',
    build=[('Race', 'Elf (required): +2 Dex, +2 Int, -2 Con.'),
           ('Scores', 'Str 14, Dex 14 (12 + 2), Con 12 (14 - 2), Int 12 (10 + 2), Wis 17, Cha 10.'),
           ('Classes', 'Druid 8, Brightness Seeker 5, druid 7.'),
           ('Skills', 'Perception, Survival and Knowledge (nature) to 4 or more; Knowledge (religion) to 8 by 8th.')],
    sequence=[['Druid', 8], ['Brightness Seeker', 5], ['Druid', 7]],
    multiclass='Druid to 8, all five seeker levels, then druid.',
    levels=[
        (1, 'Druid 1: Iron Will. Nature bond.'),
        (3, 'Druid 3: Improved Initiative.'),
        (5, 'Druid 5: Natural Spell.'),
        (7, 'Druid 7: Spell Focus (conjuration).'),
        (8, 'Druid 8: 4th-level spells; 8 ranks of Knowledge (religion).'),
        (9, 'Brightness Seeker 1: Augment Summoning. Discover omen.'),
        (10, 'Brightness Seeker 2: channel past incarnation, tranquility.'),
        (11, 'Brightness Seeker 3: Toughness. Wild shape +1/day.'),
        (12, 'Brightness Seeker 4: tranquility aura, one with nature.'),
        (13, 'Brightness Seeker 5: Combat Casting. Rebirth.'),
        (15, 'Druid 10: Superior Summoning.'),
        (17, 'Druid 12: Great Fortitude.'),
        (19, 'Druid 14: Quicken Spell.'),
        (20, 'Druid 15: 8th-level spells.'),
    ],
    items=[('Headband of inspired wisdom', 'Spell DCs and bonus spells.'),
           ('Amulet of mighty fists', 'Enhancement for natural attacks in wild shape.'),
           ('Cloak of resistance', 'Saves, since omens and rebirth are slow.')],
    weak=['Five caster levels lost: 8th-level spells at 20th, no 9th.',
          'Omens and past lives each take an hour of meditation.',
          'Needs a GM conversion before play.'],
    eitr='',  # nothing depends on EitR: the path page says 'No change' and the EitR table leaves the path out
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not touch the Brightness Seeker: Iron Will is unchanged, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('convert', 'Converting a 3.5-era class',
     'The class uses 3.5 skills. Agree a conversion before play; the usual one is Spot and Listen to Perception, Hide to Stealth, and Concentration '
     'dropped from the class skills. Agree too whether the Knowledge ranks can be 4 and 8 either way round, as written.'),
    ('wildshape', 'Wild shape without druid levels',
     'The class gives wild shape "as a druid" and stacks its levels with druid levels for forms. Agree what forms a character with no druid levels gets at 3rd and 5th.'),
    ('rebirth', 'Playing a reborn animal',
     'Rebirth returns you as an animal common where you died, with its movement and attacks but your ability scores. Agree how an animal PC casts, talks and uses items.'),
]
TRAPS = [
    ['The class advances spells', 'It has no spellcasting advance at all; casters lose five caster levels.'],
    ['Omens are quick', 'Each takes 1 hour of meditation and a DC 20 check.'],
    ['Rebirth works on any death', 'Not after a death effect or being turned into an undead, and a death in animal form cannot be reborn again.'],
    ['The past-life trait can change in a fight', 'It takes 1 hour of meditation, once a day.'],
]
