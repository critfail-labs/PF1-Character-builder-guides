"""Sanguine Angel: content. Rules from builder-ref text (Adventurer's Guide pg. 80)."""

NAME, PACKAGE, VERSION, MOTIF = 'Sanguine Angel', 'prestige_sanguine_angel', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: entry allows only lawful evil, lawful neutral or neutral evil, not any lawful or evil alignment)'
TAGLINE = 'a short guide to the Sanguine Angel prestige class, the Erinyes Company\'s winged sword-and-shield warrior, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Sanguine Angel is a full-BAB, d10 sword-and-shield warrior with good Fortitude and Will and 2 + Int skills. Maiden\'s shield counts '
        'as Two-Weapon Fighting with a longsword and shield, ignoring Dexterity, so the two-weapon and shield-bash chains open to a Strength '
        'fighter. Tyrant\'s disciplines every other level add tactics; armored angel gives armor training in Hidden Maiden Guard plate; and the later '
        'levels add true seeing, dominate person, immunity to fear and, at 10th, an outsider body with wings (fly 50 ft.), fire resistance 30 '
        'and telepathy. Entry needs a lawful evil, lawful neutral or neutral evil woman with heavy armor, BAB +5, Improved Shield Bash, Iron Will, Weapon Focus (longsword) '
        'and Infernal.')

GLANCE = [
    ('Role', 'LE, LN or NE armored woman who fights with longsword and shield and ends with wings.'),
    ('Best way in', 'Fighter 5 (enter at 6th): bonus feats pay for the three entry feats.'),
    ('Strengths', 'Full BAB and d10; the two-weapon and shield-bash chains without Dexterity; a discipline every other level; true seeing, dominate person and fear immunity; flight and outsider type at 10th.'),
    ('Weaknesses', 'Women only, lawful neutral, lawful evil or neutral evil only; armored angel needs Hidden Maiden Guard plate; fighter weapon training and bonus feats stall.'),
]
BOTTOM = ('A strong pick for a female sword-and-board fighter who is LE, LN or NE: enter at 6th, let maiden\'s shield open the shield-bash '
          'chain without Dexterity, and fly from 15th with [[Angel of Hidden Night Queen]].')

HOW = {
    'Alignment': 'Lawful evil, lawful neutral or neutral evil.',
    'Armor Proficiency': 'Heavy armor: fighter, cavalier, samurai and warpriest have it.',
    'Base Attack Bonus': '+5: 5th level for a full-BAB class.',
    'Feats': 'Improved Shield Bash, Iron Will and Weapon Focus (longsword): three feats.',
    'Gender': 'Female.',
    'Language': 'Infernal: an Intelligence bonus language or 1 rank of Linguistics.',
}
ENTRY = dict(bab=5, feats=['Improved Shield Bash', 'Iron Will', 'Weapon Focus'],
             features=[('Heavy armor proficiency', {'Fighter': 1, 'Cavalier': 1, 'Samurai': 1, 'Warpriest': 1})],
             other=['lawful evil, lawful neutral or neutral evil', 'female', 'speak Infernal'])

ROUTES = [
    dict(name='Fighter 5', how='Bonus feats pay for the three feats; weapon training stalls.', sequence=[['Fighter', 5]]),
    dict(name='Cavalier 5', how='Heavy armor and full BAB; mount and challenge stall.', sequence=[['Cavalier', 5]]),
    dict(name='Samurai 5', how='Heavy armor and full BAB; resolve and challenge stall.', sequence=[['Samurai', 5]]),
    dict(name='Warpriest 7', how='Heavy armor, but 3/4 BAB delays entry; blessings and spells stall.', sequence=[['Warpriest', 7]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. Three features are not in the reference feature list, so they are not rated here: '
                  'maiden\'s shield (at 1st, with a longsword and shield you count as having Two-Weapon Fighting, and can take feats that need it '
                  'without its Dexterity prerequisites; they work only with longsword and shield), the core of the class; tyrant\'s discipline (at 2nd and '
                  'every 2 levels, one of castling, driving assault, Erinyes fury, furious huntress, kinslayer, merciless massacre, queen\'s sword or '
                  'unyielding); and hardened heart (Intimidate DCs against you rise by twice your level). d10, full BAB, good Fortitude and Will, 2 + Int skills.')
FEATURES = '''
4 | Angel of Hidden Night Queen | At 10th, you become an outsider (evil, extraplanar, lawful) with fly 50 ft. (good), fire resistance 30, telepathy 50 ft. and see in darkness. | db=Angel of Hidden Night Queen (Su)
3 | Eye of Hidden Illusion Queen | At 5th, Alertness and +4 on Will saves against illusions; once a day, 1d4 Cha damage for true seeing for rounds equal to level. | db=Eye of Hidden Illusion Queen (Su)
3 | Hollowness of Hidden Pain Prince | At 9th, Diehard, +4 on saves against emotion and pain effects, and immunity to fear. | db=Hollowness of Hidden Pain Prince (Ex)
3 | Mystique of Ardad Lili | At 7th, +4 Diplomacy and Intimidate against your own creature type, and dominate person once a day at character level. | db=Mystique of Ardad Lili (Ex and Sp)
2 | Armored Angel | At 3rd, armor training with class level as fighter level, but only in Hidden Maiden Guard plate (stacks with other armor training there). | db=Armored Angel (Ex)
'''

FEEDERS = '''
4 | Fighter | Bonus feats pay for entry; armor training stacks with armored angel in Hidden Maiden Guard plate; weapon training stalls.
3 | Samurai | Heavy armor and full BAB; resolve and challenge stall.
3 | Cavalier | Heavy armor and full BAB; mount and challenge stall.
2 | Warpriest | Enters at 8th; fervor, blessings and spells stall.
'''

PATH_ROUTE = 'Fighter 5'
PATH = dict(
    name='Maiden of the bashing shield', rating=4, tags=['melee', 'defense'],
    pitch='A human fighter 5 with a longsword and heavy shield who enters at 6th, takes all ten angel levels to run the shield-bash chain on Strength, and finishes as a fighter.',
    online='Online at 6th (maiden\'s shield); Shield Slam at 7th; Improved Two-Weapon Fighting at 9th; true seeing at 10th; Shield Master at 11th; flight at 15th.',
    round='Full attack with longsword and shield bash; Shield Slam bull rushes on each bash; dominate person once a day on a key foe.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 14, Con 14, Int 10, Wis 12, Cha 13.'),
           ('Classes', 'Fighter 5, Sanguine Angel 10, fighter 5.'),
           ('Alignment', 'Lawful neutral or another allowed alignment; female.')],
    sequence=[['Fighter', 5], ['Sanguine Angel', 10], ['Fighter', 5]],
    multiclass='Fighter to 5, all ten angel levels, then fighter.',
    granted=['Two-Weapon Fighting'],
    waived=['Improved Two-Weapon Fighting', 'Greater Two-Weapon Fighting'],
    levels=[
        (1, 'Fighter 1: Improved Shield Bash, Power Attack (human); Weapon Focus (longsword) (bonus) from fighter. Infernal as a bonus language.'),
        (2, 'Fighter 2: Shield Focus (bonus) from fighter.'),
        (3, 'Fighter 3: Iron Will.'),
        (4, 'Fighter 4: Weapon Specialization (longsword) (bonus) from fighter.'),
        (5, 'Fighter 5: Toughness.'),
        (6, 'Angel 1: hardened heart, maiden\'s shield.'),
        (7, 'Angel 2: Shield Slam. Tyrant\'s discipline (castling).'),
        (8, 'Angel 3: armored angel.'),
        (9, 'Angel 4: Improved Two-Weapon Fighting. Tyrant\'s discipline (driving assault).'),
        (10, 'Angel 5: eye of Hidden Illusion Queen.'),
        (11, 'Angel 6: Shield Master. Tyrant\'s discipline (merciless massacre).'),
        (12, 'Angel 7: mystique of Ardad Lili.'),
        (13, 'Angel 8: Greater Two-Weapon Fighting. Tyrant\'s discipline (unyielding).'),
        (14, 'Angel 9: hollowness of Hidden Pain Prince.'),
        (15, 'Angel 10: Improved Critical (longsword). Angel of Hidden Night Queen, tyrant\'s discipline (kinslayer).'),
        (16, 'Fighter 6: Bashing Finish (bonus) from fighter.'),
        (17, 'Fighter 7: Critical Focus.'),
        (18, 'Fighter 8: Greater Weapon Focus (longsword) (bonus) from fighter.'),
        (19, 'Fighter 9: Lightning Reflexes.'),
        (20, 'Fighter 10: Greater Shield Focus (bonus) from fighter.'),
    ],
    items=[('Hidden Maiden Guard plate', 'Armored angel works only in it; unyielding discipline too.'),
           ('+1 heavy steel shield and +1 longsword', 'Shield Master adds the shield\'s enhancement to bash attacks.'),
           ('Belt of giant strength', 'Attack and damage with both.')],
    weak=['Weapon training stalls for ten levels.',
          'Armored angel needs Hidden Maiden Guard plate.',
          'The two-weapon feats work only with longsword and shield.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), so the 1st-level pick goes elsewhere; Improved Two-Weapon Fighting is removed (Greater Two-Weapon Fighting gives every off-hand attack), so the 9th-level pick goes elsewhere; Weapon Focus, Weapon Specialization, Improved Critical and Greater Weapon Focus cover the heavy blades group; Shield Focus also gives +5 against ranged attacks.',
    ask=[1, 2],
)

EITR_INTRO = ('Iron Will and Improved Shield Bash are unchanged by EitR; Weapon Focus now covers a whole weapon group, so Weapon Focus (heavy blades) '
              'should meet the longsword requirement. In the sample build, Power Attack, Improved Two-Weapon Fighting and the weapon feats change.')
EITR_EXTRA = [
    ['Improved Two-Weapon Fighting (sample 9th)', 'Removed; Greater Two-Weapon Fighting (Dex 15, BAB +6) gives every off-hand attack.', 'Maiden\'s shield already waives the Dexterity; take Greater Two-Weapon Fighting at 9th.', 'App. I'],
]
EITR_NOT = ['Skill, alignment, gender and language requirements', 'Class features']

ASK = [
    ('company', 'Joining the Erinyes Company',
     'The class is the order of the Erinyes Company, women only, with a set alignment. Agree with your GM how a character joins, and whether Hidden Maiden Guard plate is available.'),
    ('maiden', 'Feats through maiden\'s shield',
     'Maiden\'s shield lets you take feats that need Two-Weapon Fighting without its Dexterity prerequisites. Agree with your GM that this covers the Dexterity prerequisites of Improved and Greater Two-Weapon Fighting too, as this guide assumes.'),
]
TRAPS = [
    ['Maiden\'s shield gives Two-Weapon Fighting with any weapons', 'Only with a longsword and a shield.'],
    ['Armored angel works in any heavy armor', 'Only in Hidden Maiden Guard plate.'],
    ['Angel of Hidden Night Queen makes you immune to fire', 'Fire resistance 30, not immunity.'],
    ['Eye of Hidden Illusion Queen gives true seeing for free', 'It costs 1d4 points of Charisma damage, once a day.'],
]
