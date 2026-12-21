"""Gray Corsair: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide)."""

NAME, PACKAGE, VERSION, MOTIF = 'Gray Corsair', 'prestige_gray_corsair', '1.1', 'sword'
TAGLINE = 'a short guide to the Gray Corsair prestige class, the seagoing slave-liberator, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Gray Corsair hunts slavers at sea. Its gray boon gives five levels\' worth of one earlier class: five caster levels for a '
        'caster, five combat feats for a fighter, or +5d6 sneak attack for a rogue. Around that come favored ports (+2 on social skills, '
        'initiative and Will saves there and on their ships), up to +6 to hit and damage and auto-confirmed criticals against slavers, '
        'immunity to fear, freedom of movement and wind walk. Best in a seafaring campaign against slavers.')

GLANCE = [
    ('Role', 'Sea-going skirmisher or caster built around one focus class.'),
    ('Best way in', 'Rogue 5 (enter at 6th): Acrobatics, Stealth and Profession (sailor) are class skills, and Sea Legs comes at 5th.'),
    ('Strengths', 'Half of a chosen class kept (sneak attack, combat feats or caster levels); +6 and automatic critical confirmation against slavers; immune to fear at 5th; constant freedom of movement at 9th; 4 + Int skills.'),
    ('Weaknesses', 'Many features need ships, ports or slavers; casters lose half their caster levels; an invitation from a senior Hidden Eagle Order knight; nonevil only.'),
]
SPELLCASTING = ('None directly. With a caster as gray focus, gray boon adds +1 caster level at 2nd, 4th, 6th, 8th and 10th '
                '(five of ten); other focus classes get combat feats, sneak attack or studied strike instead.')
BOTTOM = ('A fine pick for a rogue in a pirate or anti-slavery campaign: enter at 6th, take rogue as [[Gray Focus]], and add +5d6 sneak '
          'attack while [[Slaver Slayer]] confirms every critical threat against a slaver automatically. Casters lose too much.')

HOW = {
    'Alignment': 'Any nonevil.',
    'Feat': 'Sea Legs (needs Profession (sailor) 5 ranks): 5th level at the earliest.',
    'Skills': 'Acrobatics, Profession (sailor) and Stealth, 5 ranks each: 5th level at the earliest.',
    'Special': 'A senior Hidden Eagle Order knight must invite you into the organization ({{label:ask}} #{invite}).',
}
ENTRY = dict(ranks={'Acrobatics': 5, 'Profession (sailor)': 5, 'Stealth': 5}, feats=['Sea Legs'],
             other=['nonevil alignment', 'invited by a senior Hidden Eagle Order knight'])

ROUTES = [
    dict(name='Rogue 5', how='All three skills are class skills; sneak attack keeps growing through gray boon.', sequence=[['Rogue', 5]]),
    dict(name='Swashbuckler 5', how='Acrobatics and Profession are class skills, Stealth is not; combat feats from gray boon.', sequence=[['Swashbuckler', 5]]),
    dict(name='Bard 5', how='Acrobatics, Stealth and Profession are class skills; half the caster levels through gray boon.', sequence=[['Bard', 5]]),
    dict(name='Fighter 5', how='Only Profession is a class skill; combat feats from gray boon.', sequence=[['Fighter', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. Favored port: pick a coastal settlement (another at 3rd, 5th, 7th and 9th); there, and aboard '
                  'ships based there, +2 on Bluff, Diplomacy, Intimidate, Knowledge (local), initiative and Will saves, and free room and '
                  'board. d8, 3/4 BAB, good Will, 4 + Int skills.')
FEATURES = '''
4 | Gray Boon | At 2nd, 4th, 6th, 8th and 10th, by your gray focus: +1 caster level (bard, cleric, inquisitor, magus, mesmerist, psychic, sorcerer, wizard), a bonus combat feat (fighter, gunslinger, swashbuckler), +1d6 sneak attack (rogue) or +1d6 studied strike (investigator). | db=Gray Boon
4 | Slaver Slayer | At 3rd, +2 (+4 at 6th, +6 at 9th) on weapon attack and damage against known slavers and slave owners, and you confirm critical hits against them automatically. | db=Slaver Slayer (Ex)
3 | Grim Resolve | At 5th, immune to fear, and add Wisdom to stabilize checks. | db=Grim Resolve (Ex)
3 | Grant Freedom | At 9th, constant freedom of movement; you can lend it by touch for 1 minute per level, then get it back 24 hours later. | db=Grant Freedom (Sp)
3 | Whisk to Freedom | At 10th, wind walk and word of recall (to a Gray Corsair ship) once a day each. | db=Whisk to Freedom (Sp)
2 | Gray Focus | At 1st, choose bard, cleric, fighter, gunslinger, inquisitor, investigator, magus, mesmerist, psychic, rogue, swashbuckler, sorcerer or wizard. Casters auto-succeed on concentration from ship or swimming motion; others move through threatened squares on ships or swimming without provoking. | db=Gray Focus
2 | Breathe Easy | Water breathing as a move or immediate action, 1/day at 4th, 2/day at 7th, 3/day at 10th. | db=Breathe Easy (Sp)
1 | Know the Ropes | At 2nd, +4 on Climb in rigging, one hand free, and no Dexterity loss or fall checks there. | db=Know the Ropes (Ex)
'''

FEEDERS = '''
4 | Rogue | +5d6 sneak attack keeps it close to a full rogue; talents stall.
3 | Swashbuckler | Five combat feats; deeds and panache stall; Stealth is cross-class.
3 | Fighter | Five combat feats, though armor and weapon training stall.
2 | Bard | Only half the caster levels; inspire courage stalls.
'''

PATH_ROUTE = 'Rogue 5'
PATH = dict(
    name='Slaver\'s bane', rating=3, tags=['skirmisher', 'sneak attack'],
    pitch='A human rogue 5 who enters at 6th, keeps sneak attack climbing, and confirms every critical threat against a slaver automatically.',
    online='Online at 6th; slaver slayer at 8th; fear immunity at 10th; slaver slayer +4 at 11th; freedom of movement at 14th; wind walk at 15th.',
    round='Flank or catch foes flat-footed for sneak attack; against slavers, every critical threat confirms.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 14, Wis 14, Cha 10.'),
           ('Classes', 'Rogue 5, Gray Corsair 10, rogue 5.'),
           ('Weapon', 'Rapier, with a buckler or a free hand for the rigging.')],
    sequence=[['Rogue', 5], ['Gray Corsair', 10], ['Rogue', 5]],
    multiclass='Rogue to 5, all ten corsair levels, then rogue.',
    levels=[
        (1, 'Rogue 1: Weapon Finesse, Improved Initiative (human).'),
        (3, 'Rogue 3: Weapon Focus (rapier).'),
        (5, 'Rogue 5: Sea Legs. 5 ranks each in Acrobatics, Stealth and Profession (sailor).'),
        (6, 'Gray Corsair 1: gray focus (rogue), favored port.'),
        (7, 'Gray Corsair 2: Dodge. Gray boon (+1d6 sneak attack), know the ropes.'),
        (8, 'Gray Corsair 3: slaver slayer +2.'),
        (9, 'Gray Corsair 4: Iron Will. Gray boon, breathe easy.'),
        (10, 'Gray Corsair 5: grim resolve.'),
        (11, 'Gray Corsair 6: Toughness. Gray boon, slaver slayer +4.'),
        (13, 'Gray Corsair 8: Improved Critical (rapier). Gray boon.'),
        (14, 'Gray Corsair 9: grant freedom, slaver slayer +6.'),
        (15, 'Gray Corsair 10: Lightning Reflexes. Gray boon (+5d6 in all), whisk to freedom.'),
        (17, 'Rogue 7: Great Fortitude.'),
        (19, 'Rogue 9: Critical Focus.'),
        (20, 'Rogue 10: sneak attack +10d6.'),
    ],
    items=[('+1 rapier', 'Hits for the sneak attack.'),
           ('Belt of incredible dexterity', 'Attack, AC and Reflex.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Rogue talents stall for ten levels.',
          'Slaver slayer and favored ports do nothing away from the sea and slavers.',
          'Only 3/4 BAB, like the rogue.'],
    eitr='Under EitR, Weapon Finesse is removed (Dexterity to hit is free), Dodge includes Mobility, and Weapon Focus and Improved Critical cover all light blades.',
    ask=[1],
)

EITR_INTRO = ('EitR does not change Sea Legs, so entry stays at 6th. It does change the sample build\'s feats: Weapon Finesse is gone, '
              'and Weapon Focus and Improved Critical cover a weapon group.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'Routes and entry levels']

ASK = [
    ('invite', 'Joining the Gray Corsairs',
     'Entry needs an invitation from a senior Hidden Eagle Order knight. Agree with your GM how your character earns it, and how often the campaign will put you at sea or against slavers, since many features need one or the other.'),
]
TRAPS = [
    ['Gray boon works with any class', 'Only the thirteen listed classes, and only once you have a level in the one you chose.'],
    ['A caster keeps full casting', 'Gray boon adds a caster level at even levels only: five of ten.'],
    ['Slaver slayer works on anyone evil', 'Only on targets you know to be slavers or slave owners.'],
    ['Breathe easy works like the spell', 'As a move action it reaches one creature at 120 feet; as an immediate action, one at 60 feet for 1 minute per level.'],
]
