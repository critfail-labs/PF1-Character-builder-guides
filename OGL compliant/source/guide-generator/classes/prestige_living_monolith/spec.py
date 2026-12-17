"""Living Monolith: content. Rules from classes/prestige.md (builder-ref text, People of the Sands; Hidden Pharaoh Land, Land of the Pharaohs)."""

NAME, PACKAGE, VERSION, MOTIF = 'Living Monolith', 'prestige_living_monolith', '1.1', 'tower'
PREVIOUS = '1.0 (fourth rules pass: EitR Cleave needs no ruling (it no longer needs Power Attack))'
TAGLINE = 'a short guide to the Living Monolith prestige class, Hidden Pharaoh Land\'s stone-skinned tomb guardian, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4
SPELLCASTING = 'Ib stone only (for a character who was already a caster): +1 level of spellcasting at levels 2 to 10. Ka stone: none.'

LEAD = ('The Living Monolith is a d8 guardian with good Fortitude and 2 + Int skills whose stone scarab lets it grow: enlarge person 3/day '
        'as a swift action, and righteous might from 5th with a ka stone. A ka stone also gives Toughness and makes its class levels '
        'count as full BAB while enlarged; an ib stone instead keeps a caster\'s spells rising. It adds DR, fortification, immunity to '
        'disease, bleed and petrification, meld into stone, sphinx allies, and agelessness at 10th. Entry needs BAB +5, Endurance, '
        'Iron Will, three Knowledge skills, two old languages and a 1,000 gp scarab.')

GLANCE = [
    ('Role', 'Melee bruiser who grows huge on demand and shrugs off crits, poison of the mind and death.'),
    ('Best way in', 'Fighter 5 (enter at 6th): BAB +5 and both feats by 5th; the Knowledge ranks fit in at 2 + Int.'),
    ('Strengths', 'Righteous might 3/day as a swift action from 5th; full BAB while enlarged with a ka stone; DR 3/- and 30% fortification; +2 on saves against death and mind effects; immune to death effects and energy drain at 10th.'),
    ('Weaknesses', '3/4 BAB on the table when not enlarged; two rare languages and a 1,000 gp ritual scarab; 2 + Int skills; many features are utility.'),
]
BOTTOM = ('A strong pick for a fighter in a Hidden Pharaoh Land or tomb-raiding campaign: enter at 6th with a ka stone, and from 10th grow into '
          '[[Greater Ka Stone]] righteous might three times a day while [[Fortified Flesh]] blunts crits.')

HOW = {
    'Base Attack Bonus': '+5: 5th level for a full-BAB class.',
    'Feats': 'Endurance and Iron Will: two feats.',
    'Languages': 'Ancient Hidden Pharaoh Land and Sphinx: bonus languages from Intelligence or ranks in Linguistics ({{label:ask}} #{lang}).',
    'Skills': 'Knowledge (engineering) 4, Knowledge (history) 4 and Knowledge (religion) 2 ranks: 4th level at the earliest.',
    'Special': 'A handcrafted stone scarab worth at least 1,000 gp, bound to your forehead in a ritual with a sphinx or living monolith present: a story event.',
}
ENTRY = dict(bab=5, ranks={'Knowledge (engineering)': 4, 'Knowledge (history)': 4, 'Knowledge (religion)': 2}, feats=['Endurance', 'Iron Will'],
             other=['Ancient Hidden Pharaoh Land and Sphinx languages', 'a 1,000 gp scarab and its ritual'])

ROUTES = [
    dict(name='Fighter 5', how='BAB +5 and bonus feats; Knowledge (engineering) is a class skill, history and religion are not.', sequence=[['Fighter', 5]]),
    dict(name='Paladin 5', how='Knowledge (religion) is a class skill; smite and lay on hands stall; a ka stone suits it.', sequence=[['Paladin', 5]]),
    dict(name='Warpriest 7', how='BAB +5 at 7th; an ib stone keeps spells rising, but blessings and fervor stall.', sequence=[['Warpriest', 7]]),
    dict(name='Cleric 7', how='BAB +5 at 7th; Knowledge (engineering) is cross-class; an ib stone keeps spells rising.', sequence=[['Cleric', 7]]),
]

FEATURES_INTRO = ('No new proficiencies. A spellcaster may choose an ib stone: +1 level of spellcasting at levels 2 to 10 (not in the reference '
                  'feature list, so not rated here). A ka stone (for everyone else) gives Toughness, and while you are enlarged your class levels '
                  'count as full BAB. d8, 3/4 BAB, good Fortitude, 2 + Int skills.')
FEATURES = '''
5 | Soul Stone | +2 on saves against death, mind-affecting and negative-level effects; 3/day as a swift action, enlarge person (even if not humanoid). Choose an ib stone (spells) or a ka stone (Toughness and full BAB while enlarged). | db=Soul Stone (Su)
5 | Greater Ka Stone | At 5th, a ka stone\'s growth uses righteous might instead of enlarge person. | db=Greater Ka Stone (Su)
4 | Fortified Flesh | At 3rd, DR 1/- and 10% fortification; DR 2/- and 20% at 5th, DR 3/- and 30% at 8th; +1 and +10% more while enlarged; immune to disease at 5th. | db=Fortified Flesh (Ex)
4 | Ageless Stone | At 10th, stop aging, and immunity to energy drain and death effects. | db=Ageless Stone (Ex)
3 | Master Ka Stone | At 10th, growing with a ka stone heals you as a night\'s rest. | db=Master Ka Stone (Su)
3 | Stone Blood | At 2nd, stabilize automatically, and immune to bleed and blood drain. | db=Stone Blood (Ex)
3 | Summon Sphinx | At 7th, 1/day call a sphinx as planar ally (greater planar ally at 9th); +4 Diplomacy with sphinxes. | db=Summon Sphinx (Sp)
2 | Communion with Stone | At 8th, tremorsense 30 ft., stone tell 1/day, and Terran. | db=Communion with Stone (Su)
2 | Assumption of Stone | At 9th, statue (personal) at will, and immune to petrification. | db=Assumption of Stone (Sp)
2 | Attunement to Stone | At 6th, meld into stone at will. | db=Attunement to Stone (Sp)
2 | Stability | At 4th, +4 CMD against bull rush and trip while on the ground. | db=Stability (Ex)
2 | Tombsight | At 4th, deathwatch and detect undead at will. | db=Tombsight (Su)
2 | Judgment of the Monolith | At 10th, 1/day speak with dead, mark of justice against lies, or contact other plane. | db=Judgment of the Monolith (Sp)
'''

FEEDERS = '''
5 | Fighter | Feats and full BAB before entry; the ka stone covers the BAB gap while enlarged.
4 | Paladin | Knowledge (religion) and a strong Fortitude fit; smite and lay on hands stall.
3 | Warpriest | An ib stone keeps spells rising; blessings and fervor stall.
3 | Cleric | An ib stone keeps full casting rising; entry waits until 8th.
'''

PATH_ROUTE = 'Fighter 5'
PATH = dict(
    name='Colossus of the sands', rating=4, tags=['melee', 'two-handed'],
    pitch='A human two-handed fighter 5 who enters at 6th with a ka stone, takes all ten levels to grow with righteous might, and finishes as a fighter.',
    online='Online at 6th (enlarge 3/day, Toughness); DR 1/- at 8th; righteous might at 10th; DR 3/- at 13th; ageless at 15th.',
    round='Swift-action growth, then full attack with Power Attack and the extra reach; Vital Strike when you must move.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 12, Con 16, Int 12, Wis 11, Cha 10.'),
           ('Classes', 'Fighter 5, Living Monolith 10, fighter 5.'),
           ('Languages', 'Ancient Hidden Pharaoh Land from Int, Sphinx from a rank in Linguistics.')],
    sequence=[['Fighter', 5], ['Living Monolith', 10], ['Fighter', 5]],
    multiclass='Fighter to 5, all ten monolith levels, then fighter.',
    levels=[
        (1, 'Fighter 1: Power Attack, Endurance (human); Weapon Focus (greatsword) (bonus).'),
        (2, 'Fighter 2: Furious Focus (bonus).'),
        (3, 'Fighter 3: Iron Will.'),
        (4, 'Fighter 4: Weapon Specialization (greatsword) (bonus). 4 ranks each in Knowledge (engineering) and (history), 2 in (religion).'),
        (5, 'Fighter 5: Diehard.'),
        (6, 'Living Monolith 1: soul stone (ka stone); Toughness (bonus).'),
        (7, 'Living Monolith 2: Vital Strike. Stone blood.'),
        (8, 'Living Monolith 3: fortified flesh.'),
        (9, 'Living Monolith 4: Improved Critical (greatsword). Stability, tombsight.'),
        (10, 'Living Monolith 5: greater ka stone; immune to disease.'),
        (11, 'Living Monolith 6: Great Fortitude. Attunement to stone.'),
        (12, 'Living Monolith 7: summon sphinx.'),
        (13, 'Living Monolith 8: Critical Focus. Communion with stone.'),
        (14, 'Living Monolith 9: assumption of stone.'),
        (15, 'Living Monolith 10: Lightning Reflexes. Ageless stone, judgment, master ka stone.'),
        (16, 'Fighter 6: Cleave (bonus).'),
        (17, 'Fighter 7: Improved Vital Strike.'),
        (18, 'Fighter 8: Greater Weapon Focus (greatsword) (bonus).'),
        (19, 'Fighter 9: Staggering Critical.'),
        (20, 'Fighter 10: Great Cleave (bonus).'),
    ],
    items=[('Stone scarab (1,000 gp)', 'Required for entry; takes no slot.'),
           ('Belt of physical might (Str, Con)', 'Attack, damage and hit points.'),
           ('+1 greatsword', 'Grows with you.')],
    weak=['Without growing, the class has 3/4 BAB.',
          'Fighter bonus feats and weapon training stall for ten levels.',
          'Entry needs two rare languages and a ritual.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), so Furious Focus needs a ruling (Cleave no longer needs Power Attack), and Weapon Focus and Improved Critical cover all heavy blades ({{label:ask}} #{eitr}).',
    ask=[1, 2, 3],
)

EITR_INTRO = ('Endurance and Iron Will are unchanged by EitR, so entry does not change. In the sample build, Power Attack and its follow-ups, '
              'Weapon Focus and Improved Critical change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('lang', 'Ancient Hidden Pharaoh Land and Sphinx',
     'Both languages are rare. Agree with your GM whether your character can take them as bonus languages or through Linguistics, and who teaches them.'),
    ('ritual', 'The scarab ritual',
     'Entry needs a 1,000 gp scarab bound in a ritual with a sphinx or living monolith present. Agree with your GM where and when that happens.'),
    ('eitr', 'Power Attack feats under EitR',
     'With EitR on, Power Attack is gone. Agree whether Furious Focus keys off Risky Strike or must be swapped (EitR Cleave needs only Str 13 and BAB +1).'),
]
TRAPS = [
    ['A ka stone gives full BAB all the time', 'Only while enlarged by the soul stone; otherwise the class has 3/4 BAB.'],
    ['Anyone can pick an ib stone', 'Only a character who was a spellcaster before entering.'],
    ['Righteous might replaces enlarge from 1st', 'Greater ka stone comes at 5th, and only with a ka stone.'],
    ['Ageless stone makes you unkillable', 'It stops aging and blocks energy drain and death effects; other damage still kills.'],
]
