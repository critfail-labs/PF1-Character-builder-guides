"""Brother of the Seal: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Brother of the Seal', 'prestige_brother_of_the_seal', '1.1', 'sword'
TAGLINE = 'a short guide to the Brother of the Seal prestige class, the monk who smashes foes and wards, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Brother of the Seal is a monk\'s prestige class: its levels stack with monk levels for unarmed damage, flurry of blows and stunning fist, '
        'and it adds Awesome Blow, which hurls foes across the battlefield and into each other. Stunning fist uses also break magical wards and, at 10th, '
        'even walls of force. The cost is everything else a monk gains with level: ki pool, AC bonus, fast movement and monk bonus feats stall.')

GLANCE = [
    ('Role', 'Unarmed striker and battlefield controller who knocks foes back, plus a ward-breaker.'),
    ('Best way in', 'Monk 5 or Monk (Unchained) 5 (enter at 6th): both feats come free at 1st; the 5 ranks of Knowledge (arcana) set the timing.'),
    ('Strengths', 'No loss of unarmed damage, flurry or stunning fist; Awesome Blow at 4th with Wisdom on the check, in a flurry from 8th; unsealing dispels wards with a stunning fist use; one size larger unarmed damage at 7th.'),
    ('Weaknesses', 'Ki pool, monk AC bonus, fast movement and monk bonus feats stall for ten levels; an Unchained monk drops to 3/4 BAB; lawful only; Awesome Blow only on smaller foes until 8th without spending ki.'),
]
BOTTOM = ('A fun pick for a monk who wants to bounce foes around the battlefield and crack magical locks. Enter at 6th as a Monk (Unchained) 5, '
          'lean on [[Awesome Blow]] and [[Rapid Slam]] in fights, and spend stunning fist uses on [[Unsealing]] when a ward blocks the way.')

HOW = {
    'Alignment': 'Any lawful, as a monk already is.',
    'Feats': 'Improved Unarmed Strike and Stunning Fist: a monk gets both free at 1st.',
    'Skills': 'Knowledge (arcana) 5 ranks: cross-class for a monk, and the reason entry waits for 6th.',
    'Special': 'Flurry of blows: monk or Unchained monk 1st level.',
}
ENTRY = dict(ranks={'Knowledge (arcana)': 5}, feats=['Improved Unarmed Strike', 'Stunning Fist'],
             features=[('Flurry of blows', {'Monk': 1, 'Monk (Unchained)': 1})], other=['any lawful alignment'])

ROUTES = [
    dict(name='Monk (Unchained) 5', how='Both feats and flurry at 1st; ki pool at 3rd. Full BAB drops to 3/4 in the class. The usual route.', sequence=[['Monk (Unchained)', 5]], bonus_feats={1: 2}),
    dict(name='Monk 5', how='Both feats and flurry at 1st; the class keeps the core monk\'s 3/4 BAB, so nothing is lost there.', sequence=[['Monk', 5]], bonus_feats={1: 2}),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies and no spellcasting. d8, 3/4 BAB, and saves that rise evenly to +5. '
                  'Your monk features other than unarmed strike, flurry of blows and stunning fist do not advance.')
FEATURES = '''
5 | Unarmed Combat | Class levels stack with monk levels for flurry of blows, stunning fist and unarmed strike damage, so the core of the monk never stalls. | db=Unarmed Combat (Ex)
4 | Awesome Blow | At 4th, the feat free with no prerequisites: Wisdom adds to the check, damage equals your unarmed strike. A ki point or stunning fist use lets it hit your size (two for one size larger); from 8th, your size is free and each larger size costs one. | db=Awesome Blow (Ex)
4 | Rapid Slam | At 8th, one awesome blow per round as part of a flurry, a charge, or a standard action such as Vital Strike. | db=Rapid Slam (Ex)
4 | Unsealing | At 5th, touch a ward, glyph or abjuration (with an unarmed strike or a touch attack) and spend a stunning fist use to dispel it at your character level; you take no harm if it works. | db=Unsealing (Su)
3 | Hands of Stone | At 7th, unarmed strike damage as if you were one size larger. | db=Hands of Stone (Su)
3 | Unraveling | At 10th, unsealing destroys force effects and stationary barriers such as wall of ice or prismatic sphere, even ones dispel magic cannot touch. | db=Unraveling (Su)
2 | Cascading Strike | At 9th, a foe knocked into another creature its size or smaller lets you try another awesome blow at -2 on it, in a line. | db=Cascading Strike (Ex)
2 | Domino Strike | At 6th, a foe your awesome blow knocks into an obstacle or creature takes your class level more damage, and so does the obstacle. | db=Domino Strike (Ex)
2 | Trapfinding | At 2nd, half your class level on Perception and Disable Device for traps, and you can disarm magical traps. | db=Trapfinding (Ex)
2 | Runefinding | At 3rd, the trap bonus equals your level against magical writings, with trap spotter for them. | db=Runefinding (Ex)
2 | Water Splitting Stone | Ignore 1 point of hardness per class level when attacking objects. | db=Water Splitting Stone (Ex)
1 | Gatekeeper | At 2nd, hold portal or arcane lock once a day, twice at 6th, three times at 10th. | db=Gatekeeper (Sp)
'''

FEEDERS = '''
4 | Monk (Unchained) | Enters at 6th with ki powers and style strikes; loses full BAB, ki pool growth and the AC bonus.
4 | Monk | Enters at 6th; the BAB matches, and only ki, the AC bonus and fast movement stall.
1 | Brawler | Its brawler\'s flurry is not flurry of blows as written ({{label:ask}} #{flurry}).
'''

PATH_ROUTE = 'Monk (Unchained) 5'
PATH = dict(
    name='Seal-breaker', rating=3, tags=['melee', 'control'],
    pitch='A human Unchained monk 5 who enters at 6th, flurries with awesome blows from 13th, breaks wards with stunning fist, and finishes as a monk.',
    online='Online at 6th (unarmed combat); awesome blow at 9th; unsealing at 10th; hands of stone at 12th; rapid slam at 13th; unraveling at 15th.',
    round='Flurry, folding an awesome blow into it to throw one foe into another; stun anything that stays close.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 16, Dex 14, Con 14, Int 10, Wis 16 (14 + 2), Cha 10.'),
           ('Classes', 'Monk (Unchained) 5, Brother of the Seal 10, Monk (Unchained) 5.'),
           ('Alignment', 'Any lawful.')],
    sequence=[['Monk (Unchained)', 5], ['Brother of the Seal', 10], ['Monk (Unchained)', 5]],
    multiclass='Monk (Unchained) to 5, all ten levels of the class, then monk.',
    levels=[
        (1, 'Monk (Unchained) 1: Improved Initiative, Combat Reflexes (human); Improved Unarmed Strike, Stunning Fist and Dodge (bonus).'),
        (2, 'Monk (Unchained) 2: Deflect Arrows (bonus). Evasion.'),
        (3, 'Monk (Unchained) 3: Toughness. Ki pool.'),
        (5, 'Monk (Unchained) 5: Iron Will. Five ranks of Knowledge (arcana).'),
        (6, 'Brother of the Seal 1: unarmed combat, water splitting stone.'),
        (7, 'Brother of the Seal 2: Vital Strike. Trapfinding, gatekeeper.'),
        (9, 'Brother of the Seal 4: Lightning Reflexes. Awesome Blow (bonus).'),
        (10, 'Brother of the Seal 5: unsealing.'),
        (11, 'Brother of the Seal 6: Great Fortitude. Domino strike.'),
        (12, 'Brother of the Seal 7: hands of stone.'),
        (13, 'Brother of the Seal 8: Improved Vital Strike. Rapid slam.'),
        (15, 'Brother of the Seal 10: Step Up. Unraveling.'),
        (16, 'Monk (Unchained) 6: a monk bonus feat.'),
        (17, 'Monk (Unchained) 7: Lunge.'),
        (19, 'Monk (Unchained) 9: Greater Vital Strike.'),
        (20, 'Monk (Unchained) 10: a monk bonus feat; unarmed strike as a 20th-level monk, one size larger.'),
    ],
    items=[('Amulet of mighty fists', 'Enhancement for unarmed strikes.'),
           ('Headband of inspired wisdom', 'Awesome blow checks, stunning fist DCs and AC.'),
           ('Bracers of armor', 'The monk AC bonus stalls for ten levels.')],
    weak=['Ki pool and the monk AC bonus stay at monk 5 levels until 16th.',
          'Unchained monk BAB drops to 3/4 for ten levels.',
          'Awesome blow on bigger foes costs ki or stunning fist uses.'],
    eitr='Under EitR, the monk\'s 1st-level feat is Unarmed Combatant instead of Improved Unarmed Strike ({{label:ask}} #{eitrius}); Stunning Fist is still a free monk feat. Dodge now includes Mobility.',
    ask=[1, 2],
)

EITR_INTRO = ('EitR changes both required feats. Improved Unarmed Strike is merged into Unarmed Combatant, and Stunning Fist needs Unarmed Combatant and BAB +8, '
              'though a monk still gets it free at 1st. A monk qualifies either way once the GM treats Unarmed Combatant as Improved Unarmed Strike.')
EITR_EXTRA = []
EITR_NOT = ['Class features', 'The entry level for a monk']

ASK = [
    ('eitrius', 'Unarmed Combatant for Improved Unarmed Strike',
     'With EitR on, no one has Improved Unarmed Strike. Agree that Unarmed Combatant meets the requirement; EitR\'s own swap tables treat it as the replacement.'),
    ('flurry', 'Flurry of blows from other classes',
     'The class needs the flurry of blows class feature. Agree whether a brawler\'s flurry or an archetype\'s flurry counts, and how unarmed combat stacks with it.'),
    ('unchained', 'Unchained monk features',
     'Unarmed combat names monk levels. Agree that Unchained monk levels count, and that Unchained flurry stacks the same way.'),
]
TRAPS = [
    ['Monk features keep growing', 'Only unarmed damage, flurry of blows and stunning fist stack; ki pool, AC bonus, fast movement and bonus feats stall.'],
    ['Awesome blow works on anything', 'Only smaller foes for free until 8th; your size or larger costs ki or stunning fist uses.'],
    ['Unsealing is free', 'Each attempt spends a stunning fist use, and a failure triggers the ward on you.'],
    ['Rapid slam allows many awesome blows', 'Still one awesome blow a round.'],
]
