"""Crimson Templar: content. Rules from classes/prestige.md (builder-ref text, Paths of the Righteous)."""

NAME, PACKAGE, VERSION, MOTIF = 'Crimson Templar', 'prestige_crimson_templar', '1.3', 'sword'
PREVIOUS = '1.2 (rules review: warpriest row no longer calls its 6th-level casting full casting); 1.1 (second rules pass: Furious Focus needs the bastard sword in both hands)'
TAGLINE = 'a short guide to the Crimson Templar prestige class, the holy assassin of devils, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Crimson Templar is a bastard-sword warrior who hunts evil outsiders. It keeps full BAB and d10, studies a fiend for bonuses like a '
        'slayer, adds sneak attack that sets studied foes on fire and later disintegrates evil victims, grows fire resistance into immunity, '
        'and flies on burning wings. In a campaign full of devils and demons it is excellent; against anything else it is a plain fighter with sneak attack.')

GLANCE = [
    ('Role', 'Two-handed striker who hunts evil outsiders, with flight and fire immunity.'),
    ('Best way in', 'Fighter 6 (enter at 7th): the bonus feat at 6th takes Vital Strike as soon as BAB reaches +6. A paladin waits for 7th to take Vital Strike, so enters at 8th.'),
    ('Strengths', 'Full BAB and d10; fiendish studies up to +6 attack and damage against evil outsiders; sneak attack +3d6 plus heavenly fire; fire immunity at 9th; 40 ft flight for minutes a day; three bonus combat feats.'),
    ('Weaknesses', 'Studies and heavenly fire work only on evil outsiders; lawful good and one god only; three feats to enter, two removed by EitR; 2 + Int skills; killing a good creature costs all features.'),
]
BOTTOM = ('A strong pick in a campaign against devils or demons, and an average one elsewhere. Enter at 7th as a fighter 6, '
          'study the biggest fiend with [[Fiendish Studies]], flank for [[Heavenly Fire]], and use [[Shield of Wings]] to reach flying foes.')

HOW = {
    'Alignment': 'Lawful good.',
    'Deity': 'Must worship Hidden Vengeance Angel.',
    'Base Attack Bonus': '+6: 6th level for a full-BAB class.',
    'Feats': 'Exotic Weapon Proficiency (bastard sword), Power Attack and Vital Strike (BAB +6): three feats, the last at 6th or later.',
}
ENTRY = dict(bab=6, feats=['Exotic Weapon Proficiency', 'Power Attack', 'Vital Strike'], late={'bab': 6, 'feats': 1},
             other=['lawful good', 'worships Hidden Vengeance Angel'])

ROUTES = [
    dict(name='Fighter 6', how='BAB +6 and a bonus feat at 6th for Vital Strike. The fastest route.', sequence=[['Fighter', 6]], bonus_feats={1: 1, 2: 1, 4: 1, 6: 1}),
    dict(name='Paladin 7', how='Vital Strike waits for the 7th-level feat; smite evil stacks well with fiendish studies.', sequence=[['Paladin', 7]]),
    dict(name='Warpriest 9', how='BAB +6 at 8th, but no feat slot until 9th for Vital Strike; casting and blessings stall.', sequence=[['Warpriest', 9]], bonus_feats={3: 1, 6: 1, 9: 1}),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. d10, full BAB, 2 + Int skills. A templar who stops being lawful good or kills a good creature '
                  'loses all class features until atonement.')
FEATURES = '''
4 | Fiendish Studies | A move action (swift from 2nd) on an evil outsider: +2 on attack, damage, many skills and your class DCs against it, +4 at 5th and +6 at 10th, on more targets at 5th and 10th. Stacks with studied target and favored enemy. | db=Fiendish Studies (Ex)
4 | Sneak Attack | +1d6 at 2nd, +2d6 at 5th, +3d6 at 8th; stacks with other sneak attack. A sneak attack on an evil outsider lets you study it as an immediate action. | db=Sneak Attack (Ex)
4 | Heavenly Fire | At 4th, a sneak attack on a studied foe forces a Fortitude save (DC 10 + class level + Cha) or 1d6 per class level more damage, half of it divine. | db=Heavenly Fire (Su)
4 | Shield of Wings | Fire resistance 5, rising to immunity at 9th; as a swift action, burning wings give a 40 ft fly speed for your class level in minutes, but no fire protection while you use them and for as long afterward. | db=Shield of Wings (Su)
3 | Bonus Feat | A bonus combat feat at 3rd, 6th and 9th; you must meet prerequisites. | db=Bonus Feat
3 | Immolate | At 7th, an evil creature you drop below 0 hp with a sneak attack or coup de grace must save or be disintegrated; no save if heavenly fire dropped it. | db=Immolate (Su)
3 | Obedience | Deific Obedience free at 1st, or a combat feat if you already have it. | db=Obedience
2 | Divine Boon | The god\'s obedience boons at 4th, 7th and 10th, earlier than the feat alone gives them. Their text is outside the reference files (unverified). | db=Divine Boon
2 | Ruthlessness | At 2nd, a coup de grace with a bastard sword as a standard action. | db=Ruthlessness (Ex)
'''

FEEDERS = '''
4 | Fighter | Enters at 7th with all three feats from bonus feats; weapon training waits.
4 | Paladin | Enters at 8th; smite evil and fiendish studies stack on fiends, but paladin spells and auras stall.
3 | Slayer | Enters at 8th (Vital Strike at 7th); studied target and sneak attack stack with the templar\'s.
2 | Warpriest | Enters at 10th; spells and blessings stall for ten levels.
'''

PATH_ROUTE = 'Fighter 6'
PATH = dict(
    name='Hellbane blade', rating=3, tags=['melee', 'outsider-hunter'],
    pitch='A human bastard-sword fighter 6 who enters at 7th, hunts devils with studies and heavenly fire, and finishes as a fighter.',
    online='Online at 7th (fiendish studies, wings); sneak attack at 8th; heavenly fire at 10th; immolate at 13th; fire immunity at 15th.',
    round='Study the fiend as a swift action, flank with an ally, and Vital Strike or full attack for sneak attack and heavenly fire. Wield the bastard sword two-handed: Furious Focus works only then.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 14.'),
           ('Classes', 'Fighter 6, Crimson Templar 10, fighter 4.'),
           ('Alignment', 'Lawful good; Knowledge (religion) 3 ranks by 7th for Deific Obedience.')],
    sequence=[['Fighter', 6], ['Crimson Templar', 10], ['Fighter', 4]],
    multiclass='Fighter to 6, all ten templar levels, then fighter.',
    levels=[
        (1, 'Fighter 1: Power Attack, Exotic Weapon Proficiency (bastard sword) (human); Weapon Focus (bastard sword) (bonus).'),
        (2, 'Fighter 2: Furious Focus (bonus).'),
        (3, 'Fighter 3: Iron Will.'),
        (4, 'Fighter 4: Weapon Specialization (bastard sword) (bonus).'),
        (5, 'Fighter 5: Toughness.'),
        (6, 'Fighter 6: Vital Strike (bonus). BAB +6.'),
        (7, 'Crimson Templar 1: Improved Initiative; Deific Obedience (bonus). Fiendish studies, shield of wings.'),
        (8, 'Crimson Templar 2: sneak attack +1d6, ruthlessness.'),
        (9, 'Crimson Templar 3: Lightning Reflexes; Cleave (bonus).'),
        (10, 'Crimson Templar 4: heavenly fire, first boon.'),
        (11, 'Crimson Templar 5: Great Fortitude. Studies +4.'),
        (12, 'Crimson Templar 6: Improved Vital Strike (bonus).'),
        (13, 'Crimson Templar 7: Improved Critical (bastard sword). Immolate.'),
        (15, 'Crimson Templar 9: Critical Focus; Great Cleave (bonus). Fire immunity.'),
        (17, 'Fighter 7: Staggering Critical.'),
        (18, 'Fighter 8: Greater Weapon Focus (bastard sword) (bonus).'),
        (19, 'Fighter 9: Greater Vital Strike.'),
        (20, 'Fighter 10: Bleeding Critical (bonus).'),
    ],
    items=[('Holy bastard sword', 'Extra damage against evil outsiders and good-aligned to bypass their DR.'),
           ('Belt of giant strength', 'Attack and damage.'),
           ('Headband of alluring charisma', 'Heavenly fire and immolate DCs.')],
    weak=['Most features only work against evil outsiders.',
          'Sneak attack needs flanking or an unaware foe.',
          'Weapon training and fighter bonus feats wait ten levels.'],
    eitr='Under EitR, Exotic Weapon Proficiency and Power Attack are removed, so the 1st-level picks change to Weapon Proficiency (heavy blades) and a free Risky Strike; Furious Focus needs a ruling, and Cleave no longer needs Power Attack ({{label:ask}} #{eitr}).',
    ask=[1, 3],
)

EITR_INTRO = ('Two of the three required feats are removed by EitR, so entry needs a ruling: Weapon Proficiency in the heavy blades group for the bastard sword, '
              'and Risky Strike, which anyone has, for Power Attack. Vital Strike is unchanged.')
EITR_EXTRA = []
EITR_NOT = ['Class features', 'The base attack bonus requirement']

ASK = [
    ('fiends', 'How many evil outsiders?',
     'Fiendish studies, heavenly fire and much of the class only work on evil outsiders. Agree with your GM how often the campaign will face them.'),
    ('boons', 'The god\'s boons',
     'Divine boon gives the obedience boons early, but their text is in Chronicle of the Righteous, not the reference files. Read them with your GM.'),
    ('eitr', 'Entry under EitR',
     'With EitR on, agree that Weapon Proficiency (heavy blades) meets Exotic Weapon Proficiency (bastard sword), and that Risky Strike meets Power Attack.'),
]
TRAPS = [
    ['Fiendish studies works on any foe', 'Only on outsiders with the evil subtype.'],
    ['Wings and fire immunity together', 'While the wings are out, and for as long afterward, you lose the fire resistance or immunity.'],
    ['Heavenly fire on every sneak attack', 'Only against a foe you have studied, which must be an evil outsider.'],
    ['Bonus feats ignore prerequisites', 'You must meet them.'],
]
