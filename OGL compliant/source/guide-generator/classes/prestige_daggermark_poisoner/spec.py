"""Hidden Poisoners Guild Poisoner: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Poisoners Guild Poisoner', 'prestige_daggermark_poisoner', '1.0', 'sword'
TAGLINE = 'a short guide to the Hidden Poisoners Guild Poisoner prestige class, the guild master of toxins, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden Poisoners Guild Poisoner makes poison a main weapon. It applies poison as a move and later a swift action, changes a poison\'s type, brews '
        'many doses at once and, at 8th, mixes cheap unstable doses in a round. Toxic tricks add smoke and poison bombs, higher DCs against chosen '
        'creature types and poison spell-like abilities, and sneak attack damage can be traded for a higher save DC. It needs a campaign where poison '
        'is common and works against your foes.')

GLANCE = [
    ('Role', 'Skirmisher and trapper whose weapons carry a fresh poison every round.'),
    ('Best way in', 'Ninja 5 (enter at 6th): poison use at 1st; four skills at 5 ranks set the timing. An alchemist 5 also enters at 6th.'),
    ('Strengths', 'Swift-action poisoning at 6th; unstable toxins at a tenth of the price at 8th; Int-based trick DCs; tailored toxin raises DCs by 2; poison immunity at 9th; sneak attack stacks.'),
    ('Weaknesses', 'Many foes are immune to poison (undead, constructs, many outsiders); only +2d6 sneak attack; 3/4 BAB; ninja tricks or alchemist bombs stall; entry costs 1,000 gp of donated poison.'),
]
BOTTOM = ('A good pick for a ninja or alchemist in a campaign of living foes, and a weak one against undead or constructs. Enter at 6th as a ninja 5, '
          'poison your blade every round with [[Swift Poisoning]], and make poison cheap with [[Instantaneous Toxicology]].')

HOW = {
    'Skills': 'Craft (alchemy), Craft (traps), Heal and Sleight of Hand, 5 ranks each: 5th level at the earliest.',
    'Special': 'Poison use (ninja 1st, alchemist 2nd), and craft 1,000 gp of poisons to donate to the guild.',
}
ENTRY = dict(ranks={'Craft (alchemy)': 5, 'Craft (traps)': 5, 'Heal': 5, 'Sleight of Hand': 5},
             features=[('Poison use', {'Ninja': 1, 'Alchemist': 2})], other=['1,000 gp of poisons donated to the guild'])

ROUTES = [
    dict(name='Ninja 5', how='Poison use at 1st; 8 + Int skills cover the four skills easily; sneak attack stacks. The standard route.', sequence=[['Ninja', 5]]),
    dict(name='Alchemist 5', how='Poison use at 2nd; Craft, Heal and Sleight of Hand are class skills; poison resistance stacks.', sequence=[['Alchemist', 5]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. d8, 3/4 BAB, good Fortitude, 4 + Int skills.')
FEATURES = '''
4 | Swift Poisoning | At 6th, draw and apply poison as a swift action, without provoking if a hand is free. | db=Swift Poisoning (Ex)
4 | Instantaneous Toxicology | At 8th, craft a poison as a full-round action (it lasts 10 minutes per level), or an unstable toxin at 1/10 the price that must be used by your next turn. | db=Instantaneous Toxicology (Ex)
3 | Toxic Trick | At 2nd and every 2 levels, a trick usable Int + half your level times a day, DC 10 + class level + Int: smoke and poison bombs, tailored toxin (+2 DC against a type), combine poisons, concentrate poison, poison spell-like abilities and traps. | db=Toxic Trick
3 | Quick Poisoning | Poison a weapon as a move action, and craft poisons in half the time. | db=Quick Poisoning (Ex)
3 | Master Poisoner | Half your level on Craft (alchemy) for poison, and an hour\'s work changes a poison to contact, ingested, inhaled or injury. | db=Master Poisoner (Ex)
3 | Treacherous Toxin | At 5th, give up 1d6 sneak attack damage for +1 on the poison\'s save DC. | db=Treacherous Toxin (Ex)
3 | Sneak Attack | +1d6 at 5th, +2d6 at 10th; stacks with other sneak attack. | db=Sneak Attack (Ex)
2 | Poison Resistance | +2 on saves against poison, +4 at 4th, +6 at 7th, immunity at 9th; alchemist levels stack. | db=Poison Resistance (Ex)
2 | Toxic Manufactory | At 3rd, craft Int-modifier doses of poison at once, measuring progress in gp. | db=Toxic Manufactory (Ex)
2 | Trapster | At 3rd, class level on Perception for traps and on poison-trap checks; +1 to +3 on your poisoned traps. | db=Trapster (Ex)
1 | Toxic Apothecary | At 2nd, detect poison at will as a swift action, and half your level on Heal against poison. | db=Toxic Apothecary (Ex and Sp)
'''

FEEDERS = '''
4 | Ninja | Enters at 6th; sneak attack and ki stack with poison; ninja tricks stall.
3 | Alchemist | Enters at 6th; Int drives tricks and crafting; bombs, extracts and discoveries stall.
'''

PATH_ROUTE = 'Ninja 5'
PATH = dict(
    name='Venom blade', rating=3, tags=['melee', 'poison'],
    pitch='A human two-weapon ninja 5 who enters at 6th, poisons both blades every round, and finishes as a ninja.',
    online='Online at 6th (quick poisoning); first trick at 7th; treacherous toxin at 10th; swift poisoning at 11th; unstable toxins at 13th.',
    round='Swift-action poison on a blade, flank, then full attack; trade sneak attack dice for a higher DC on tough foes.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 14, Wis 12, Cha 13.'),
           ('Classes', 'Ninja 5, Hidden Poisoners Guild Poisoner 10, ninja 5.'),
           ('Skills', 'Craft (alchemy), Craft (traps), Heal and Sleight of Hand to 5 by 5th.')],
    sequence=[['Ninja', 5], ['Hidden Poisoners Guild Poisoner', 10], ['Ninja', 5]],
    multiclass='Ninja to 5, all ten poisoner levels, then ninja.',
    levels=[
        (1, 'Ninja 1: Weapon Finesse, Two-Weapon Fighting (human). Poison use, sneak attack.'),
        (3, 'Ninja 3: Improved Initiative.'),
        (5, 'Ninja 5: Weapon Focus (short sword). Four skills at 5 ranks; 1,000 gp of poison donated.'),
        (6, 'Hidden Poisoners Guild Poisoner 1: master poisoner, quick poisoning.'),
        (7, 'Hidden Poisoners Guild Poisoner 2: Iron Will. Toxic trick (tailored toxin: humanoid (human)).'),
        (9, 'Hidden Poisoners Guild Poisoner 4: Double Slice. Toxic trick (smoke bomb).'),
        (11, 'Hidden Poisoners Guild Poisoner 6: Improved Two-Weapon Fighting. Swift poisoning; toxic trick (poison bomb).'),
        (13, 'Hidden Poisoners Guild Poisoner 8: Great Fortitude. Instantaneous toxicology; toxic trick (combine poison).'),
        (14, 'Hidden Poisoners Guild Poisoner 9: poison immunity.'),
        (15, 'Hidden Poisoners Guild Poisoner 10: Combat Reflexes. Toxic trick (concentrate poison).'),
        (17, 'Ninja 7: Lightning Reflexes.'),
        (19, 'Ninja 9: Two-Weapon Rend.'),
        (20, 'Ninja 10: sneak attack +5d6 from ninja, +2d6 from the poisoner.'),
    ],
    items=[('+1 short swords', 'Two blades to carry two doses of poison.'),
           ('An alchemist\'s lab', 'For changing poison types and crafting.'),
           ('Belt of incredible dexterity', 'Attacks, AC and Sleight of Hand.')],
    weak=['Useless against poison-immune foes.',
          'Only +2d6 sneak attack from ten levels.',
          'Poisons and the entry donation cost gold.'],
    eitr='Under EitR, Weapon Finesse is removed (Dex to hit with light weapons is free) and Improved Two-Weapon Fighting is replaced by Greater Two-Weapon Fighting (Dex 15, BAB +6), so the 1st and 11th-level picks change.',
    ask=[1, 2],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry, and no class feature names a changed feat. Only the sample\'s two-weapon feats change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('guild', 'The guild and its donation',
     'Entry needs 1,000 gp of crafted poisons donated to the Hidden Poisoners Guild Poisoners\' Guild. Agree how the guild fits your campaign, and whether the donation can be made on the road.'),
    ('poison', 'Poison in play',
     'Poison legality, prices and how many foes are immune decide how good the class is. Agree with your GM how often poison will matter, and whether using it is an evil act at your table.'),
]
TRAPS = [
    ['Poison works on everything', 'Undead, constructs, oozes and many outsiders are immune.'],
    ['Unstable toxins keep', 'They are ruined if not used by the end of your next turn.'],
    ['Toxic tricks are at will', 'Int modifier + half your class level uses a day in total.'],
    ['Treacherous toxin is free', 'Each +1 DC costs 1d6 of sneak attack damage.'],
]
