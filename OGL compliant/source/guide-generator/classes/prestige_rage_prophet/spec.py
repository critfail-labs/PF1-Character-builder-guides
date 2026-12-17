"""Rage Prophet: content. Rules from classes/prestige.md (builder-ref text, APG pg. 275) and its official FAQ text."""

NAME, PACKAGE, VERSION, MOTIF = 'Rage Prophet', 'prestige_rage_prophet', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: moment of clarity is in the reference data; dropped the unverified note)'
TAGLINE = 'a short guide to the rage prophet prestige class, the spirit-guided barbarian oracle, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The rage prophet joins a barbarian\'s rage to an oracle\'s casting: d10, seven of ten levels of divine spells, rage powers and revelations '
        'that keep scaling, a spirit guide that grants guidance in every rage, and ways to cast while raging. It can only be a barbarian/oracle, and '
        'its BAB slows to 3/4, but it fixes the worst problem of that multiclass: rage and spells working against each other.')

GLANCE = [
    ('Role', 'Raging melee warrior who also casts divine spells, heals himself mid-rage and buffs with personal spells.'),
    ('Best way in', 'Barbarian 4 / oracle 2 (enter at 7th): BAB +5 at 6th, moment of clarity, an oracle\'s curse and 1st-level spells.'),
    ('Strengths', 'd10; 7/10 oracle casting; rage power and revelation effects scale with prophet levels; cure and personal spells while raging; barbarian level added to caster level in moment of clarity.'),
    ('Weaknesses', '3/4 BAB; no new rage powers or revelations; Str and Cha both needed; greater rage assumes the core barbarian\'s rage.'),
]
BOTTOM = ('The right finish for a barbarian/oracle, and not useful for anyone else. Enter at 7th as a barbarian 4 / oracle 2, keep self-buffs and '
          'cure spells for [[Raging Spellstrength]] and [[Raging Healer]], and agree with your GM how [[Greater Rage]] works for an Unchained barbarian.')

HOW = {
    'Base Attack Bonus': '+5: barbarian 4 / oracle 2 or barbarian 5 / oracle 1, both at 6th.',
    'Skills': 'Knowledge (religion) 5 ranks: an oracle class skill once you take the oracle level.',
    'Spells': 'Able to cast 1st-level divine spells: oracle 1st.',
    'Special': 'An oracle\'s curse (oracle 1st) and the moment of clarity rage power (barbarian 2nd). Moment of clarity (swift action, once per rage) lets you act '
               'as if not raging for a round; that round still counts against your rage.',
}
ENTRY = dict(bab=5, ranks={'Knowledge (religion)': 5}, spell={'divine': 1},
             features=[("Oracle's curse", {'Oracle': 1}), ('Moment of clarity', {'Barbarian': 2, 'Barbarian (Unchained)': 2})])

ROUTES = [
    dict(name='Barbarian 4 / Oracle 2', how='BAB +5 at 6th; two rage powers, uncanny dodge, and two oracle levels. The standard route.',
         sequence=[['Barbarian', 4], ['Oracle', 2]]),
    dict(name='Barbarian 5 / Oracle 1', how='BAB +5 at 6th; improved uncanny dodge, but only one oracle level and its 1st-level spells.',
         sequence=[['Barbarian', 5], ['Oracle', 1]]),
    dict(name='Barbarian (Unchained) 4 / Oracle 2', how='As the first route with the Unchained barbarian; greater rage needs a ruling ({{label:ask}} #{greater}).',
         sequence=[['Barbarian (Unchained)', 4], ['Oracle', 2]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. Spells per day: +1 level of divine spellcasting at 2nd, 3rd, 4th, 6th, 7th, 9th and 10th; none '
                  'at 1st, 5th or 8th. Indomitable caster (3rd) adds your Con bonus to concentration checks.')
FEATURES = '''
5 | Savage Seer | Prophet levels stack with barbarian levels for rage power effects, and with oracle levels for revelations and your curse. They do not give new powers or revelations. | db=Savage Seer
4 | Raging Spellstrength | At 8th, cast personal-range spells on yourself while raging, without moment of clarity. | db=Raging Spellstrength (Su)
4 | Raging Healer | At 2nd, cast cure spells on yourself while raging. | db=Raging Healer (Su)
4 | Ragecaster | At 4th, add your barbarian level to caster level during moment of clarity; at 7th, add your Con bonus to the DC of spells cast while raging. | db=Ragecaster (Su)
3 | Spirit Guide | A guidance spell every rage, plus dancing lights, ghost sound and mage hand once a day each. | db=Spirit Guide (Sp)
3 | Rage Prophet Mystery | At every even level, an extra oracle spell known from a short list (augury, spiritual weapon, speak with dead, divination, find the path and more). | db=Rage Prophet Mystery
3 | Greater Rage | At 10th, rage morale bonuses rise to +6 Str and Con and +3 Will. | db=Greater Rage (Ex)
3 | Enduring Rage | At 6th, sacrifice a spell slot to extend your rage by rounds equal to its level. | db=Enduring Rage (Su)
2 | Spirit Guardian | At 5th, guidance rises against fey, outsiders, undead and incorporeal foes, and a swift action gives your gear ghost touch for a round (1 round of rage). | db=Spirit Guardian (Sp)
2 | Spirit Warrior | At 9th, the guidance bonus equals your prophet level against those foes, and ghost touch becomes an immediate action. | db=Spirit Warrior (Su)
'''

FEEDERS = '''
4 | Barbarian | Rage and moment of clarity; rage power effects keep scaling through savage seer.
3 | Barbarian (Unchained) | Works the same, but greater rage is written for the core rage ({{label:ask}} #{greater}).
4 | Oracle | The casting, curse and revelations; take one or two levels before entry, the rest after.
'''

PATH_ROUTE = 'Barbarian 4 / Oracle 2'
PATH = dict(
    name='Battle seer', rating=3, tags=['melee', 'casting'],
    pitch='A human barbarian 4 / oracle 2 of the battle mystery with a greatsword who enters at 7th and finishes as an oracle.',
    online='Online at 7th (spirit guide); raging healer at 8th; ragecaster at 10th; raging spellstrength at 14th; greater rage at 16th.',
    round='Cast personal buffs, then rage and full attack; heal yourself without leaving the rage; use moment of clarity for a big spell.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 16, Dex 13, Con 14, Int 10, Wis 10, Cha 17 (15 + 2).'),
           ('Classes', 'Barbarian 4, oracle 2, rage prophet 10, oracle 4.'),
           ('Weapon', 'Greatsword; a breastplate or other medium armor.')],
    sequence=[['Barbarian', 4], ['Oracle', 2], ['Rage Prophet', 10], ['Oracle', 4]],
    multiclass='Barbarian to 4, oracle 2, all ten prophet levels, then oracle.',
    levels=[
        (1, 'Barbarian 1: Improved Initiative, Toughness (human). Rage.'),
        (2, 'Barbarian 2: rage power: moment of clarity.'),
        (3, 'Barbarian 3: Weapon Focus (greatsword).'),
        (5, 'Oracle 1: Iron Will. Battle mystery; curse.'),
        (6, 'Oracle 2: five ranks in Knowledge (religion) by now.'),
        (7, 'Rage prophet 1: Extra Rage. Spirit guide.'),
        (9, 'Rage prophet 3: Combat Casting.'),
        (11, 'Rage prophet 5: Improved Critical (greatsword).'),
        (13, 'Rage prophet 7: Lightning Reflexes.'),
        (15, 'Rage prophet 9: Critical Focus.'),
        (17, 'Oracle 3: Extra Revelation.'),
        (19, 'Oracle 5: Quicken Spell.'),
        (20, 'Oracle 6: caster level 13; 6th-level divine spells.'),
    ],
    items=[('Belt of physical might (Str and Con)', 'Rage rounds, damage and ragecaster DCs.'),
           ('Headband of alluring charisma', 'Your spells and revelations.'),
           ('Wand of shield of faith or another personal buff', 'Use it before you rage.')],
    weak=['Caster level 13 at 20th: no 7th-level oracle spells.',
          'No new rage powers or revelations for ten levels.',
          'Needs Str, Con and Cha.'],
    eitr='Nothing in the prophet\'s entry changes. EitR gives no errata for the core barbarian and suggests the Unchained one; Weapon Focus and Improved Critical cover the whole heavy blades group.',
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the rage prophet: it has no feat requirements, and no class feature names a changed feat.')
EITR_EXTRA = [
    ['Barbarian', 'No errata for the core barbarian; EitR suggests the Unchained barbarian.', 'If your table follows that, greater rage needs a ruling ({{label:ask}} #{greater}).', 'App. III'],
]
EITR_NOT = ['Entry requirements', 'Class features']

FAQS = [
    ('Savage seer and qualifying for powers', 'No: prophet levels do not stack with barbarian or oracle levels to qualify for rage powers or revelations.', ['Savage Seer']),
]

ASK = [
    ('greater', 'Greater rage with the Unchained barbarian',
     'Greater rage raises "morale bonus to Strength and Constitution" to +6 and Will to +3, which is how the core barbarian\'s rage works. The Unchained '
     'rage gives attack, damage and temporary hit points instead. Agree on an equivalent (for example the Unchained greater rage\'s +3 and 3 temporary hit points per Hit Die).'),
    ('curse', 'Curses and raging',
     'Some oracle curses (clouded vision, tongues) affect a melee character heavily. Agree how your curse plays with rage before you pick it.'),
]
TRAPS = [
    ['Savage seer gives new rage powers', 'It only raises the effects of the powers and revelations you have.'],
    ['You can cast any spell while raging', 'Only cure spells on yourself (2nd) and personal spells on yourself (8th); others still need moment of clarity.'],
    ['Ragecaster adds your barbarian level to every spell', 'Only during moment of clarity; the Con bonus to DC (7th) applies to spells cast while raging.'],
    ['Prophet levels advance oracle revelations', 'Only their effects, through savage seer; new revelations come from oracle levels.'],
]
