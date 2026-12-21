"""Esoteric Knight: content. Rules from classes/prestige.md (builder-ref text, Chronicle of Legends)."""

NAME, PACKAGE, VERSION, MOTIF = 'Esoteric Knight', 'prestige_esoteric_knight', '1.1', 'sword'
TAGLINE = 'a short guide to the Esoteric Knight prestige class, the psychic warrior, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Esoteric Knight is a full-BAB, d10 warrior who keeps half of a psychic caster\'s or kineticist\'s progression. Five bonus '
        'combat feats (and its levels count as fighter levels for feats) make it a fighter in all but name, and five psychic esoterica '
        'spend spell slots (or burn) for flanking, weapon properties, metamagic or an armor bonus from Intelligence. Entry needs BAB +5 '
        'and a psychic spell or kinetic blast, so it fits a fighter who dips a psychic class.')

GLANCE = [
    ('Role', 'Melee fighter powered by a small psychic or kineticist dip.'),
    ('Best way in', 'Fighter 4 and occultist 2 (enter at 7th): BAB +5 and 1st-level psychic spells.'),
    ('Strengths', 'Full BAB and d10; five combat feats that count as fighter levels (Weapon Specialization and its follow-ups); eldritch armor adds up to +5 enhancement to armor or shield from Int or Cha.'),
    ('Weaknesses', 'Only half the casting or kineticist levels; most esoterica cost a 1st-level slot each use; the reference text of the esoterica list is cut off after eldritch weapon.'),
]
BOTTOM = ('A strong fit for a fighter who wants a little psychic magic: fighter 4, occultist 2, then ten knight levels keep fighter-level '
          'feats coming while [[Psychic Esoterica]] turns spare 1st-level slots into flanking and weapon properties. A kineticist gets less, '
          'since half its kineticist levels stop.')

HOW = {
    'Base Attack Bonus': '+5: fighter 5, or fighter 4 plus two levels of a 3/4-BAB psychic class.',
    'Special': 'Kinetic blast (kineticist 1) or 1st-level psychic spells (occultist, mesmerist, spiritualist or psychic 1).',
}
ENTRY = dict(bab=5, features=[('Kinetic blast or 1st-level psychic spells',
                               {'Kineticist': 1, 'Occultist': 1, 'Mesmerist': 1, 'Spiritualist': 1, 'Psychic': 1})])

ROUTES = [
    dict(name='Fighter 4 / Occultist 2', how='BAB +5 at 6th; occultist casts Intelligence-based psychic spells from 1st.', sequence=[['Fighter', 4], ['Occultist', 2]]),
    dict(name='Fighter 5 / Psychic 1', how='BAB +5 at 5th; one psychic level for spells.', sequence=[['Fighter', 5], ['Psychic', 1]]),
    dict(name='Kineticist 7', how='BAB +5 at 7th; burn pays for esoterica instead of slots.', sequence=[['Kineticist', 7]]),
    dict(name='Occultist 7', how='BAB +5 at 7th; more casting, later entry.', sequence=[['Occultist', 7]]),
]

FEATURES_INTRO = ('Proficient with simple and martial weapons, light and medium armor, and shields. Spells per day: +1 level of a psychic '
                  'casting class at 2nd, 4th, 6th, 8th and 10th; a kineticist may add these levels to kineticist level instead, for wild talents, '
                  'blast and defense spell level and burn. d10, full BAB, good Fort and Will, 4 + Int skills.')
FEATURES = '''
4 | Martial Esoterica | At 1st, 3rd, 5th, 7th and 9th, a bonus combat feat; knight levels count as fighter levels for feat prerequisites. You can swap the most recent one for another by spending a 1st-level slot (or 1 burn). | db=Martial Esoterica
3 | Psychic Esoterica | At 2nd, 4th, 6th, 8th and 10th, one esoterica, each once. Those in the reference text: battle mind (spend a 1st-level slot to add Intuitive and Logical Spell to a spell, or Point-Blank and Precise Shot to a blast), confounding projection (a slot for flanking against one foe for 1 round), eldritch armor (Int or Cha bonus, 1 per knight level, as armor or shield enhancement, max +5) and eldritch weapon (a slot for a weapon special ability for 1 minute). | db=Psychic Esoterica
'''

FEEDERS = '''
4 | Fighter | Fighter 4 or 5 sets up Weapon Specialization; knight levels then stack for fighter-only feats. Needs a psychic dip.
3 | Occultist | Int casting suits eldritch armor; the dip or the main class. Implements stall.
3 | Kineticist | Enters at 8th; burn pays for esoterica; knight levels add kineticist level at even levels only.
2 | Mesmerist | Cha casting suits eldritch armor; hypnotic stare and tricks stall.
'''

PATH_ROUTE = 'Fighter 4 / Occultist 2'
PATH = dict(
    name='Psychic blade', rating=3, tags=['melee', 'feats'],
    pitch='A human fighter 4 / occultist 2 who enters at 7th and builds a Vital Strike and critical-hit fighter with occult tricks.',
    online='Online at 7th; eldritch armor at 8th; eldritch weapon at 10th; Greater Weapon Specialization at 15th.',
    round='Move and Vital Strike, or full attack; spend a 1st-level slot on confounding projection for flanking when alone.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 15, Wis 11, Cha 7.'),
           ('Classes', 'Fighter 4, occultist 2, Esoteric Knight 10, occultist 4.'),
           ('Weapon', 'Longsword and heavy shield, in medium or heavy armor (eldritch armor adds to either).')],
    sequence=[['Fighter', 4], ['Occultist', 2], ['Esoteric Knight', 10], ['Occultist', 4]],
    multiclass='Fighter to 4, occultist to 2, all ten knight levels, then occultist.',
    levels=[
        (1, 'Fighter 1: Power Attack, Weapon Focus (longsword) (human), Shield Focus (bonus).'),
        (2, 'Fighter 2: Dodge (bonus).'),
        (3, 'Fighter 3: Improved Initiative.'),
        (4, 'Fighter 4: Weapon Specialization (longsword) (bonus).'),
        (5, 'Occultist 1: Iron Will. 1st-level psychic spells.'),
        (7, 'Esoteric Knight 1: Cleave; martial esoterica: Vital Strike.'),
        (8, 'Esoteric Knight 2: psychic esoterica: eldritch armor.'),
        (9, 'Esoteric Knight 3: Lunge; martial esoterica: Great Cleave.'),
        (10, 'Esoteric Knight 4: psychic esoterica: eldritch weapon.'),
        (11, 'Esoteric Knight 5: Improved Critical (longsword); martial esoterica: Greater Weapon Focus (longsword).'),
        (12, 'Esoteric Knight 6: psychic esoterica: confounding projection.'),
        (13, 'Esoteric Knight 7: Improved Vital Strike; martial esoterica: Critical Focus.'),
        (14, 'Esoteric Knight 8: psychic esoterica: battle mind.'),
        (15, 'Esoteric Knight 9: Toughness; martial esoterica: Greater Weapon Specialization (longsword).'),
        (16, 'Esoteric Knight 10: a fifth psychic esoterica from the book (Ask Your GM #1).'),
        (17, 'Occultist 3: Greater Vital Strike.'),
        (19, 'Occultist 5: Staggering Critical.'),
    ],
    items=[('Belt of giant strength', 'Attack and damage.'),
           ('Headband of vast intelligence', 'Eldritch armor reaches +5 sooner, and more occultist spells.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Occultist casting stays low: 4th-level spells at 20th.',
          'Every esoterica use but eldritch armor costs a 1st-level slot, and you have few.',
          'Low Charisma; Will rests on Iron Will and the good knight Will save.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike replaces it), so Cleave changes; Dodge includes Mobility; Weapon Focus and Improved Critical cover all heavy blades.',
    ask=[1],
)

EITR_INTRO = ('Entry needs no feats, so EitR never changes when you can enter. It does change the sample build\'s combat feats: '
              'Power Attack is removed and Weapon Focus and Improved Critical cover a whole weapon group, which frees two or three feats.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'Routes and entry levels']

ASK = [
    ('esoterica', 'The rest of the psychic esoterica list',
     'The reference text for this class breaks off in the middle of eldritch weapon, so this guide names only four esoterica. Check the full list in Chronicle of Legends with your GM before choosing the fifth.'),
]
TRAPS = [
    ['Physic esoterica at 4th is a different feature', 'It is a typo for psychic esoterica in the class table.'],
    ['Every knight level adds casting', 'Only 2nd, 4th, 6th, 8th and 10th: five of ten.'],
    ['Martial esoterica feats can be anything', 'They must be combat feats whose prerequisites you meet; knight levels count as fighter levels for those.'],
    ['A kineticist gains all its features from the added levels', 'Only wild talent level, blast and defense spell level, burn limit, utility wild talents and infusions; not infusion specializations or other features.'],
]
