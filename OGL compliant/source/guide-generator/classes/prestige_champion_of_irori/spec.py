"""Champion of Hidden Perfection God: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Champion of Hidden Perfection God', 'prestige_champion_of_irori', '1.1', 'sword'
TAGLINE = 'a short guide to the Champion of Hidden Perfection God prestige class, the paladin-monk of perfection, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Champion of Hidden Perfection God joins paladin and monk. It has full BAB, its levels stack with monk levels for AC bonus, flurry of blows, stunning fist '
        'and unarmed strike, its ki pool stacks with a monk\'s, and it adds smite uses that can target chaos, sweeping smites that spread across '
        'adjacent foes, and at 10th a whirlwind of smiting strikes. The price is a short multiclass dip to enter, a strict code, and no cohorts or companions.')

GLANCE = [
    ('Role', 'Unarmed striker who smites evil or chaos and hits every foe around you.'),
    ('Best way in', 'Paladin 1 / Monk (Unchained) 4 (enter at 6th): smite evil at paladin 1st, still mind at Unchained monk 4th; the 10 Knowledge ranks also need 5th. Paladin 1 / Monk 4 also enters at 6th.'),
    ('Strengths', 'Full BAB; monk AC bonus, flurry, stunning fist and unarmed damage keep growing; stacking ki pool; extra smites, smite chaos, and ki to fuel smites; sweeping and whirlwind smites.'),
    ('Weaknesses', 'Needs Str, Dex, Wis and Cha; paladin features after 1st stall; lawful good and a specific god only; may never keep a cohort, follower, companion or mount; loses all features for a willing evil act.'),
]
BOTTOM = ('A strong pick for a lawful good unarmed fighter willing to dip one paladin level. Enter at 6th as a paladin 1 / Unchained monk 4, '
          'open fights with smite, spread it with [[Sweeping Smite]], and save [[Whirlwind Smite]] for when you are surrounded.')

HOW = {
    'Alignment': 'Lawful good: both feeder classes already ask for lawful.',
    'Deity': 'Must worship Hidden Perfection God.',
    'Skills': 'Knowledge (religion) 5 ranks, and 5 ranks total in Linguistics or other Knowledge skills: 5th level at the earliest.',
    'Special': 'Smite evil (paladin 1st) and still mind (monk 3rd, or Unchained monk 4th).',
}
ENTRY = dict(ranks={'Knowledge (religion)': 5, 'Knowledge (history)': 5},
             features=[('Smite evil', {'Paladin': 1}), ('Still mind', {'Monk': 3, 'Monk (Unchained)': 4})],
             other=['lawful good', 'worships the class\'s god'])

ROUTES = [
    dict(name='Paladin 1 / Monk (Unchained) 4', how='Smite evil at 1st, then still mind at Unchained monk 4th. Full BAB all the way. The usual route.',
         sequence=[['Paladin', 1], ['Monk (Unchained)', 4]]),
    dict(name='Paladin 1 / Monk 4', how='Still mind at core monk 3rd; the skill ranks still wait for 5th, so a fourth monk level costs nothing.',
         sequence=[['Paladin', 1], ['Monk', 4]]),
    dict(name='Paladin 2 / Monk 3', how='Divine grace at paladin 2nd adds Cha to saves; still mind at core monk 3rd.',
         sequence=[['Paladin', 2], ['Monk', 3]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies and no spellcasting. d8, full BAB, saves that rise evenly to +5. Detect chaos works like detect evil. '
                  'Paladin features other than smite, and lay on hands where ki fuels it, do not advance.')
FEATURES = '''
5 | Martial Artist | Class levels stack with monk levels for AC bonus, flurry of blows, stunning fist and unarmed strike damage. | db=Martial Artist (Ex)
4 | Smite Chaos | At 1st, one more smite evil a day (another at 8th), which can smite chaos instead; class levels add to smite damage, doubled on chaotic outsiders, aberrations and fey. | db=Smite Chaos (Su)
4 | Ki Pool | At 2nd, ki equal to half your class level + Wis, stacking with a monk\'s; 2 ki can trigger smite evil or lay on hands, at your combined levels. | db=Ki Pool (Su)
4 | Sweeping Smite | At 3rd, a standard-action unarmed strike while smiting: on a hit, attack an adjacent evil or chaotic foe and smite it too; at 6th, a chain of adjacent foes. No extra smite use. | db=Sweeping Smite (Ex)
4 | Whirlwind Smite | At 10th, a full-round unarmed strike against every foe you threaten, and smite them all for Wis rounds. | db=Whirlwind Smite (Ex)
3 | Valiant Stand | At 4th, a sacred bonus on attacks and AC of half your class level when adjacent to two or more foes and no ally. | db=Valiant Stand (Su)
3 | Perfect Strike | At 9th, 1 ki as a swift action: roll attack and damage twice on your next unarmed attack and keep the better. | db=Perfect Strike (Su)
3 | One Finger | At 8th, a standard-action unarmed attack resolved as a touch attack. | db=One Finger (Su)
3 | Shield the Weak | At 5th, an immediate action: give up your Reflex save to give Wis-modifier adjacent allies +4 and improved evasion against an area. | db=Shield the Weak (Su)
2 | Pursuit of Knowledge | At 2nd, half your class level on Knowledge checks, and all Knowledge untrained. | db=Pursuit of Knowledge (Ex)
2 | Skill Mastery | At 6th, as the rogue\'s advanced talent: take 10 on chosen skills under pressure. | db=Skill Mastery
2 | Perfect Opening | At 7th, an attack of opportunity on a foe that confirms a crit on you or an ally, as an automatic threat. | db=Perfect Opening (Ex)
1 | Detect Chaos | Detect chaos at will, like a paladin\'s detect evil. | db=Detect Chaos (Sp)
1 | Code of Conduct | A paladin\'s code, no debts or loans, and no cohort, follower, animal companion, familiar or mount. A willing evil act costs all class features. | db=Code of Conduct
'''

FEEDERS = '''
5 | Monk (Unchained) | Four levels for still mind, with full BAB to match the champion.
4 | Monk | Still mind at 3rd; the champion\'s full BAB is a step up from the monk\'s.
4 | Paladin | One level for smite evil is enough; more levels add smite damage but delay the monk side.
'''

PATH_ROUTE = 'Paladin 1 / Monk (Unchained) 4'
PATH = dict(
    name='Iron palm', rating=4, tags=['melee', 'smiting'],
    pitch='A human paladin 1 / Unchained monk 4 who enters at 6th, smites evil and chaos through a flurry, and finishes as an Unchained monk.',
    online='Online at 6th (martial artist); ki-fuelled smites at 7th; sweeping smite at 8th; chain sweeping smite at 11th; whirlwind smite at 15th.',
    round='Smite the strongest evil foe, sweep the smite to its neighbors, then flurry; spend ki on more smites.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 16, Dex 14, Con 13, Int 10, Wis 16 (14 + 2), Cha 12.'),
           ('Classes', 'Paladin 1, Monk (Unchained) 4, Champion of Hidden Perfection God 10, Monk (Unchained) 5.'),
           ('Alignment', 'Lawful good, and the class\'s god.')],
    sequence=[['Paladin', 1], ['Monk (Unchained)', 4], ['Champion of Hidden Perfection God', 10], ['Monk (Unchained)', 5]],
    multiclass='Paladin 1, Unchained monk to 4, all ten champion levels, then monk.',
    levels=[
        (1, 'Paladin 1: Improved Initiative, Combat Reflexes (human). Smite evil.'),
        (2, 'Monk (Unchained) 1: Improved Unarmed Strike, Stunning Fist and Dodge (bonus). Flurry of blows.'),
        (3, 'Monk (Unchained) 2: Toughness; Deflect Arrows (bonus).'),
        (4, 'Monk (Unchained) 3: ki pool.'),
        (5, 'Monk (Unchained) 4: Iron Will. Still mind; 5 ranks each in Knowledge (religion) and Knowledge (history).'),
        (6, 'Champion of Hidden Perfection God 1: martial artist, smite chaos.'),
        (7, 'Champion of Hidden Perfection God 2: Vital Strike. Ki pool stacks; ki for smites.'),
        (8, 'Champion of Hidden Perfection God 3: sweeping smite.'),
        (9, 'Champion of Hidden Perfection God 4: Lightning Reflexes. Valiant stand.'),
        (11, 'Champion of Hidden Perfection God 6: Great Fortitude. Sweeping smite on a chain of foes.'),
        (13, 'Champion of Hidden Perfection God 8: Step Up. One finger; one more smite a day.'),
        (15, 'Champion of Hidden Perfection God 10: Lunge. Whirlwind smite.'),
        (17, 'Monk (Unchained) 6: Improved Vital Strike; a monk bonus feat.'),
        (19, 'Monk (Unchained) 8: Greater Vital Strike.'),
        (20, 'Monk (Unchained) 9: unarmed strike, flurry and AC bonus as a 19th-level monk.'),
    ],
    items=[('Amulet of mighty fists', 'Enhancement for unarmed strikes.'),
           ('Headband of inspired wisdom', 'AC, ki and stunning fist DCs.'),
           ('Belt of physical might', 'Str and Dex or Con for a build that needs four scores.')],
    weak=['Four ability scores to feed: Str, Dex, Wis and Cha.',
          'No cohort, companion or mount, ever.',
          'Paladin spells, mercies and auras never come.'],
    eitr='Under EitR, the monk\'s 1st-level feat is Unarmed Combatant instead of Improved Unarmed Strike, and Dodge now includes Mobility; Stunning Fist is still a free monk feat. None of this changes entry.',
    ask=[1, 2],
)

EITR_INTRO = ('The Champion of Hidden Perfection God has no feat requirements, so EitR does not change entry, and no class feature names a changed feat. Only the sample\'s monk feats change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('code', 'The code and companions',
     'You must discharge any cohort, follower, animal companion, familiar or mount, and may not lend or borrow. Agree how strictly this applies to party loans and hirelings.'),
    ('unchained', 'Unchained monk and the champion',
     'Martial artist and ki pool name monk features. Agree that Unchained monk levels stack the same way, and how its flurry stacks with champion levels.'),
    ('deity', 'Worship and conduct',
     'The class needs a specific god. Agree with your GM what that worship asks of you in play.'),
]
TRAPS = [
    ['Paladin features keep growing', 'Only smite damage, and lay on hands when triggered with ki, use champion levels; mercies, spells and aura stall.'],
    ['Sweeping smite uses a smite', 'It costs no extra smite use, but needs a standard action and adjacent targets.'],
    ['Valiant stand always works', 'Only next to two or more foes and no ally.'],
    ['Shield the weak protects you too', 'You give up your own Reflex save to protect your allies.'],
]
