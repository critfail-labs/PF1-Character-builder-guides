"""Sacred Sentinel: content. Rules from builder-ref text (Paths of the Righteous pg. 24)."""

NAME, PACKAGE, VERSION, MOTIF = 'Sacred Sentinel', 'prestige_sacred_sentinel', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: renewed bonds gives a paladin both the divine bond stacking and half level to smite evil)'
TAGLINE = 'a short guide to the Sacred Sentinel prestige class, Hidden Forge God\'s armored guardian of allies, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 2

LEAD = ('The Sacred Sentinel is a full-BAB, d10 guardian with good Fortitude and Will and 2 + Int skills. It protects allies more than it '
        'fights: a move-action aura gives chosen allies +3 to +6 CMD and on checks to stabilize, a healing touch (3d8 to 5d8, counting as lay '
        'on hands) can reach any ally in the aura, healed allies get deflection and save bonuses while fighting defensively, and it adds uncanny '
        'dodge, a quickened shield other, and at 10th a round of life after death. Renewed bonds keeps a companion, bond or paladin smite '
        'rising. Entry needs a lawful good worshipper of Hidden Forge God with BAB +6, Endurance, Toughness and heavy armor and shield proficiency.')

GLANCE = [
    ('Role', 'Lawful good armored guardian who heals and shields allies.'),
    ('Best way in', 'Paladin 6 (enter at 7th): armor and code fit, and renewed bonds keeps smite evil rising at half speed.'),
    ('Strengths', 'Full BAB and d10; healing touch at range inside the aura; swift shield other; uncanny dodge; renewed bonds keeps a companion or bond at full level.'),
    ('Weaknesses', 'Strategic protection only raises CMD; tempering touch needs allies to fight defensively; a paladin loses spells, mercies and aura growth; Hidden Forge God\'s paladin code binds every sentinel.'),
]
BOTTOM = ('A narrow pick: a lawful good paladin or cavalier of Hidden Forge God can enter at 7th and keep [[Renewed Bonds|smite or a mount]] rising, '
          'but staying a paladin usually protects the party better. Take it for the theme and [[Swift Shield Other]].')

HOW = {
    'Base Attack Bonus': '+6: 6th level for a full-BAB class.',
    'Alignment': 'Lawful good only.',
    'Deity': 'Worship Hidden Forge God ({{label:ask}} #{code}).',
    'Feats': 'Endurance and Toughness: two feats.',
    'Special': 'Proficiency with light, medium and heavy armor and with shields: fighter, paladin, cavalier, samurai and warpriest have it.',
}
ENTRY = dict(bab=6, feats=['Endurance', 'Toughness'],
             features=[('Heavy armor and shield proficiency', {'Fighter': 1, 'Paladin': 1, 'Cavalier': 1, 'Samurai': 1, 'Warpriest': 1})],
             other=['lawful good alignment', 'worship Hidden Forge God'])

ROUTES = [
    dict(name='Paladin 6', how='Armor, alignment and code fit; renewed bonds keeps your divine bond rising and adds half your sentinel level to smite evil.', sequence=[['Paladin', 6]]),
    dict(name='Fighter 6', how='Bonus feats pay for Endurance and Toughness; weapon and armor training stall.', sequence=[['Fighter', 6]]),
    dict(name='Cavalier 6', how='Renewed bonds keeps the mount or challenge rising; your order edict is replaced by Hidden Forge God\'s code.', sequence=[['Cavalier', 6]]),
    dict(name='Warpriest 8', how='Heavy armor fits and renewed bonds adds half your level to blessings uses; 3/4 BAB delays entry.', sequence=[['Warpriest', 8]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. d10, full BAB, good Fortitude and Will, 2 + Int skills.')
FEATURES = '''
3 | Renewed Bonds | At 2nd, levels stack with one class\'s companion, familiar or bond; and a cavalier, paladin or warpriest also adds half sentinel level to challenge, smite evil or blessings uses. | db=Renewed Bonds (Ex)
3 | Healing Touch | At 3rd, 1 + half level times a day, heal 3d8 (4d8 at 6th, 5d8 at 9th), at range on any ally in your aura; counts as lay on hands for prerequisites and mercies. | db=Healing Touch (Su)
3 | Swift Shield Other | At 8th, shield other as a quickened spell-like ability, Cha bonus times a day. | db=Swift Shield Other (Sp)
2 | Strategic Protection | A move action gives up to Cha bonus allies +3 CMD and on stabilization checks within 30 ft.; +4 at 4th, +5 at 7th, +6 at 10th, with a wider aura. | db=Strategic Protection (Su)
2 | Uncanny Dodge | At 5th, uncanny dodge; improved uncanny dodge if you already have it. | db=Uncanny Dodge (Ex)
2 | Unyielding | At 10th, killed while your aura is up, you act until the start of your next turn. | db=Unyielding (Su)
1 | Tempering Touch | At 3rd, allies you heal get +1 deflection AC and +1 sacred on saves while fighting defensively or in total defense; +2 at 6th, +3 at 9th. | db=Tempering Touch (Su)
1 | Code of Hidden Forge God | A cost: break Hidden Forge God\'s paladin code and lose the class features for 24 hours. | db=Code of Hidden Forge God (Su)
'''

FEEDERS = '''
3 | Paladin | Armor and code fit; renewed bonds keeps smite or the divine bond rising; spells and mercies stall.
3 | Cavalier | Renewed bonds keeps the mount or challenge rising; the order edict changes to Hidden Forge God\'s code.
2 | Fighter | Bonus feats pay for entry; armor and weapon training stall and nothing keeps rising.
2 | Warpriest | Blessings uses keep rising, but entry is at 9th and fervor and spells stall.
'''

PATH_ROUTE = 'Paladin 6'
PATH = dict(
    name='Shield of the forge', rating=2, tags=['defense', 'support', 'healing'],
    pitch='A human paladin 6 with a longsword and heavy shield who enters at 7th, takes all ten sentinel levels, and finishes as a paladin.',
    online='Online at 7th (strategic protection); renewed bonds at 8th; healing touch at 9th; uncanny dodge at 11th; swift shield other at 14th; unyielding at 16th.',
    round='Move action: strategic protection; standard action: attack, or heal an ally in the aura at range; quickened shield other on the ally most at risk.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 10, Con 14, Int 10, Wis 10, Cha 16.'),
           ('Classes', 'Paladin 6, Sacred Sentinel 10, paladin 4.'),
           ('Alignment', 'Lawful good, worshipping Hidden Forge God.')],
    sequence=[['Paladin', 6], ['Sacred Sentinel', 10], ['Paladin', 4]],
    multiclass='Paladin to 6, all ten sentinel levels, then paladin.',
    levels=[
        (1, 'Paladin 1: Toughness, Power Attack (human).'),
        (3, 'Paladin 3: Endurance.'),
        (5, 'Paladin 5: Shield Focus.'),
        (7, 'Sentinel 1: Weapon Focus (longsword). Code of Hidden Forge God, strategic protection.'),
        (8, 'Sentinel 2: renewed bonds (divine bond and smite evil).'),
        (9, 'Sentinel 3: Extra Lay On Hands. Healing touch, tempering touch.'),
        (11, 'Sentinel 5: Improved Critical (longsword). Uncanny dodge.'),
        (13, 'Sentinel 7: Iron Will. Strategic protection +5.'),
        (14, 'Sentinel 8: swift shield other.'),
        (15, 'Sentinel 9: Critical Focus. Healing touch 5d8.'),
        (16, 'Sentinel 10: unyielding.'),
        (17, 'Paladin 7: Lightning Reflexes.'),
        (19, 'Paladin 9: Staggering Critical.'),
    ],
    items=[('Heavy steel shield and full plate', 'AC for a front-line guardian.'),
           ('Cloak of resistance', 'Saves.'),
           ('Headband of alluring charisma', 'Strategic protection targets, swift shield other, smite and lay on hands.')],
    weak=['Paladin spells, mercies and aura growth stall for ten levels.',
          'Strategic protection only raises CMD.',
          'Tempering touch rarely applies.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), so the 1st-level pick goes elsewhere; Shield Focus also gives a big bonus against ranged attacks; Weapon Focus and Improved Critical cover the heavy blades group.',
    ask=[1],
)

EITR_INTRO = ('Neither entry feat, Endurance nor Toughness, is removed or changed by EitR, so entry is the same. In the sample build, Power Attack, '
              'Shield Focus and the weapon feats change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('code', 'Hidden Forge God and his paladin code',
     'Entry needs a lawful good worshipper of Hidden Forge God, and every sentinel follows Hidden Forge God\'s paladin code (from Hidden Middle Sea Gods, outside the reference files). Agree with your GM what the code demands, and for a cavalier, how it replaces your order\'s edicts.'),
]
TRAPS = [
    ['Strategic protection gives AC or saves', 'Only CMD and checks to stabilize.'],
    ['Renewed bonds adds full levels to smite evil', 'Half your sentinel level, and only for one chosen class feature.'],
    ['Healing touch needs a touch', 'Not on an ally inside your strategic protection aura.'],
    ['Unyielding saves your life', 'It only delays death to the start of your next turn; only breath of life then helps.'],
]
