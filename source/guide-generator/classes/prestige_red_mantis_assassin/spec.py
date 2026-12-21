"""Hidden Mantis Order Assassin: content. Rules from builder-ref text (Adventurer's Guide; Hidden Middle Sea World Guide; first printed in MathFinder #9)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Mantis Order Assassin', 'prestige_red_mantis_assassin', '1.0', 'sword'
TAGLINE = 'a short guide to the Hidden Mantis Order Assassin prestige class, the sawtooth-sabre killer of Hidden Assassin Isle, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('[3.5e-era, reprinted] The Hidden Mantis Order Assassin is a d8, 3/4 BAB two-sabre killer with good Reflex and Will and 6 + Int skills. '
        'It adds sneak attack (+1d6 to +4d6), free Weapon Specialization, Greater Weapon Focus and Greater Weapon Specialization with the '
        'sawtooth sabre (which counts as a light weapon), its own small list of arcane illusion and transmutation spells, a red mist that gives '
        'fast healing, a daily mantis summon, a giant mantis form, a 50% chance to avoid attacks, and creeping doom three times a day. Entry '
        'needs a lawful evil alignment, Alertness, Two-Weapon Fighting, proficiency and Weapon Focus with the sawtooth sabre, and 5 ranks '
        'in Intimidate, Perception and Stealth.')

GLANCE = [
    ('Role', 'Lawful evil two-weapon skirmisher with sneak attack, self-healing and a few spells.'),
    ('Best way in', 'Fighter 5 (enter at 6th): bonus feats pay for the four entry feats and the two-weapon chain.'),
    ('Strengths', 'Weapon Specialization, Greater Weapon Focus and Greater Weapon Specialization free with no fighter levels; sabres as light weapons; fast healing from red shroud; fading; creeping doom 3/day.'),
    ('Weaknesses', '3/4 BAB; tied to one exotic weapon; its own casting stops at 4th-level spells and does not advance another class; prayer attack is slow; lawful evil only.'),
]
BOTTOM = ('A strong pick for a lawful evil two-sabre fighter or ranger: enter at 6th, let [[Sabre Fighting]] hand over the fighter-only '
          'weapon feats, and add [[Sneak Attack]], [[Red Shroud]] and [[Fading]]. Agree the exotic weapon and Weapon Focus under EitR first.')

SPELLCASTING = ('Its own: spontaneous arcane illusion and transmutation spells from the sorcerer/wizard list (Charisma), 1st to 4th level, '
                'castable in light armor; a few spells are added at even levels. It does not advance another class\'s casting.')

HOW = {
    'Alignment': 'Lawful evil only.',
    'Feats': 'Alertness, Exotic Weapon Proficiency (sawtooth sabre), Two-Weapon Fighting (Dex 15) and Weapon Focus (sawtooth sabre): four feats.',
    'Skills': 'Intimidate, Perception and Stealth 5 ranks each: 15 ranks, 5th level at the earliest.',
}
ENTRY = dict(ranks={'Intimidate': 5, 'Perception': 5, 'Stealth': 5},
             feats=['Alertness', 'Exotic Weapon Proficiency', 'Two-Weapon Fighting', 'Weapon Focus'],
             other=['lawful evil alignment'])

ROUTES = [
    dict(name='Fighter 5', how='Bonus feats cover the entry feats; Intimidate is a class skill, Perception and Stealth cross-class.', sequence=[['Fighter', 5]]),
    dict(name='Ranger 5', how='All three skills are class skills; the two-weapon combat style gives Two-Weapon Fighting at 2nd.', sequence=[['Ranger', 5]],
         bonus_feats={2: 1}),
    dict(name='Slayer 5', how='All three skills are class skills; two slayer talents can take two-weapon combat style feats.', sequence=[['Slayer', 5]],
         bonus_feats={2: 1, 4: 1}),
    dict(name='Human rogue 5', how='All three skills are class skills; the human bonus feat makes four feats by 5th.', sequence=[['Rogue', 5]],
         bonus_feats={1: 1}),
]

FEATURES_INTRO = ('Proficient with simple weapons, light martial weapons and light armor (no shields); its spells have no arcane spell '
                  'failure in light armor. Spells: its own list (see At a Glance). Mantis form improves at 8th (blood mantis: 1d6 bleed on claws, '
                  'DR 5/good) and 10th (death mantis: bites give negative levels and temporary hit points, DR 10/good). d8, 3/4 BAB, good Reflex '
                  'and Will, 6 + Int skills.')
FEATURES = '''
5 | Sabre Fighting | Weapon Specialization (sawtooth sabre) at 1st, Greater Weapon Focus at 5th and Greater Weapon Specialization at 7th as bonus feats with no fighter levels needed; the sabre counts as a light weapon. | db=Sabre Fighting (Ex)
4 | Sneak Attack | +1d6 at 1st, +2d6 at 4th, +3d6 at 7th, +4d6 at 10th; stacks with sneak attack from other classes. | db=Sneak Attack (Ex)
4 | Fading | At 8th, Con modifier times a day, an immediate action gives a 50% chance to avoid an attack or a Reflex-save effect. | db=Fading (Su)
4 | Mantis Doom | At 9th, creeping doom three times a day at your character level. | db=Mantis Doom (Sp)
3 | Red Shroud | At 3rd, Con modifier times a day, a move action gives +1 dodge AC and fast healing equal to your Con modifier for 1 round per level. | db=Red Shroud (Su)
3 | Mantis Form | At 6th, once a day, become a giant mantis as vermin shape II with grab, lunge, mandibles and sudden strike; your sabres\' enhancements go on the claws. | db=Mantis Form (Su)
2 | Summon Mantis | At 4th, once a day, summon mantises as summon monster V. | db=Summon Mantis (Sp)
2 | Prayer Attack | At 2nd, a standard action fascinates one foe within 30 ft. (Will DC 10 + level + Cha, +2 with two sabres); after 3 rounds, coup de grace. | db=Prayer Attack (Su)
1 | Resurrection Sense | At 5th, you know if someone you killed in the last year is raised. | db=Resurrection Sense (Su)
'''

FEEDERS = '''
4 | Fighter | Bonus feats pay for the four entry feats and the two-weapon chain; weapon training stalls.
4 | Ranger | All three skills fit; the two-weapon style gives the chain free; spells and companion stall.
3 | Slayer | All three skills fit; sneak attack stacks with the class\'s; studied target stalls.
3 | Rogue | Sneak attack stacks and skills fit, but four feats by 5th needs a human, and 3/4 BAB stays.
'''

PATH_ROUTE = 'Fighter 5'
PATH = dict(
    name='Twin sabres', rating=4, tags=['melee', 'striker'],
    pitch='A human Dexterity fighter 5 with two sawtooth sabres who enters at 6th, takes all ten assassin levels, and finishes as a fighter.',
    online='Online at 6th (sneak attack, Weapon Specialization); red shroud at 8th; Greater Weapon Focus at 10th; mantis form at 11th; Greater Weapon Specialization at 12th; fading at 13th; mantis doom at 14th.',
    round='Flank and full attack with both sabres for sneak attack; red shroud when hurt; fading against the big hit or a Reflex save.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 14, Dex 18 (16 + 2), Con 14, Int 12, Wis 8, Cha 14.'),
           ('Classes', 'Fighter 5, Hidden Mantis Order Assassin 10, fighter 5.'),
           ('Alignment', 'Lawful evil.')],
    sequence=[['Fighter', 5], ['Hidden Mantis Order Assassin', 10], ['Fighter', 5]],
    multiclass='Fighter to 5, all ten assassin levels, then fighter.',
    levels=[
        (1, 'Fighter 1: Exotic Weapon Proficiency (sawtooth sabre), Two-Weapon Fighting (human); Weapon Focus (sawtooth sabre) (bonus) from fighter.'),
        (2, 'Fighter 2: Weapon Finesse (bonus) from fighter.'),
        (3, 'Fighter 3: Alertness.'),
        (4, 'Fighter 4: Double Slice (bonus) from fighter.'),
        (5, 'Fighter 5: Dodge. 5 ranks each in Intimidate, Perception and Stealth.'),
        (6, 'Assassin 1: sneak attack +1d6; Weapon Specialization (sawtooth sabre) (bonus) from sabre fighting.'),
        (7, 'Assassin 2: Improved Two-Weapon Fighting. Prayer attack.'),
        (8, 'Assassin 3: red shroud.'),
        (9, 'Assassin 4: Improved Critical (sawtooth sabre). Summon mantis, sneak attack +2d6.'),
        (10, 'Assassin 5: Greater Weapon Focus (sawtooth sabre) (bonus) from sabre fighting; resurrection sense.'),
        (11, 'Assassin 6: Iron Will. Mantis form.'),
        (12, 'Assassin 7: Greater Weapon Specialization (sawtooth sabre) (bonus) from sabre fighting; sneak attack +3d6.'),
        (13, 'Assassin 8: Greater Two-Weapon Fighting. Blood mantis form, fading.'),
        (14, 'Assassin 9: mantis doom.'),
        (15, 'Assassin 10: Toughness. Death mantis form, sneak attack +4d6.'),
        (16, 'Fighter 6: Two-Weapon Rend (bonus) from fighter.'),
        (17, 'Fighter 7: Lightning Reflexes.'),
        (18, 'Fighter 8: Critical Focus (bonus) from fighter.'),
        (19, 'Fighter 9: Great Fortitude.'),
        (20, 'Fighter 10: Bleeding Critical (bonus) from fighter.'),
    ],
    items=[('Two +1 sawtooth sabres', 'Both hands; the enhancements carry into mantis form.'),
           ('Belt of incredible dexterity', 'Attack, AC and two-weapon feats.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['3/4 BAB for ten levels.',
          'Weapon training stalls for ten levels.',
          'Everything hangs on one exotic weapon.'],
    eitr='Under EitR, Exotic Weapon Proficiency becomes Weapon Proficiency for one fighter weapon group, Weapon Finesse is removed (Dex to hit with light weapons is free), Improved Two-Weapon Fighting is removed (Greater Two-Weapon Fighting gives every off-hand attack), Dodge includes Mobility, and the weapon feats cover a whole group.',
    ask=[1, 2],
)

EITR_INTRO = ('EitR removes Exotic Weapon Proficiency, one of the four entry feats, and makes Weapon Focus cover a whole fighter weapon group. '
              'Sabre fighting\'s bonus feats then name a group, not one weapon. In the sample build, the two-weapon feats change too.')
EITR_EXTRA = [
    ['Weapon Finesse (sample 2nd)', 'Removed; Dex to hit with light weapons is free.', 'The sabre counts as light, so Dex to hit is free; the 2nd-level pick goes elsewhere.', 'App. I'],
    ['Improved Two-Weapon Fighting (sample 7th)', 'Removed; Greater Two-Weapon Fighting (Dex 15, BAB +6) gives every off-hand attack.', 'Take Greater Two-Weapon Fighting at 7th instead.', 'App. I'],
]
EITR_NOT = ['Skill and alignment requirements', 'Most class features']

ASK = [
    ('eitr', 'Sawtooth sabre proficiency under EitR',
     'EitR removes Exotic Weapon Proficiency but never mentions prestige classes. Agree with your GM what meets the requirement (Weapon Proficiency for the sabre\'s group is the closest), and which group sabre fighting\'s bonus feats then cover.'),
    ('order', 'Joining the Hidden Mantis Order',
     'The class is the order\'s own assassins and is lawful evil only. Agree with your GM how a character joins, and how the order fits your party and campaign.'),
]
TRAPS = [
    ['Sabre fighting gives Weapon Focus', 'No: you need Weapon Focus (sawtooth sabre) to enter; it gives Weapon Specialization, Greater Weapon Focus and Greater Weapon Specialization.'],
    ['Hidden Mantis Order levels advance my old spellcasting', 'No: the class has its own small spell list and does not advance another class.'],
    ['Prayer attack kills at once', 'It fascinates first; you can deliver the coup de grace only after 3 rounds, while the target is still fascinated.'],
    ['Fading works after the hit is rolled', 'You must choose it before the attack roll or the effect is decided.'],
]
