"""Asavir: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide pg. 10)."""

NAME, PACKAGE, VERSION, MOTIF = 'Asavir', 'prestige_asavir', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: cavalier 6th-level bonus feat)'
TAGLINE = 'a short guide to the asavir prestige class, the genie-blessed horse warrior, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The asavir is a horse warrior whose mount is blessed by genies: full BAB, d10, a horse companion that stacks with a cavalier\'s or ranger\'s, '
        'charges that knock foes prone, a trampling gallop, and team support from better aid another to a morale-boosting shout. The entry is cheap '
        '(one feat and two skills), and it makes a strong mounted build in any campaign with room to ride.')

GLANCE = [
    ('Role', 'Mounted charger and team leader on a horse that keeps getting stronger.'),
    ('Best way in', 'Cavalier 5 (enter at 6th): Mounted Combat is easy, Handle Animal and Ride are class skills, and the cavalier\'s horse stacks with equine bond.'),
    ('Strengths', 'Full BAB and d10; easy entry; mount levels stack; +4 on mounted charges with no AC penalty; thunderous charge knocks foes prone; aura of courage; Janni\'s blessing rerolls.'),
    ('Weaknesses', 'The mount must be a horse or pony; mounted builds struggle in dungeons and tight spaces; cavalier or ranger class features stall.'),
]
BOTTOM = ('One of the better prestige classes for a mounted warrior. Enter at 6th as a cavalier 5, and charge with a lance from horseback. '
          '[[Controlled Charge]] and [[Equine Bond]] carry the class; make sure your campaign has room to ride.')

HOW = {
    'Base Attack Bonus': '+4: full-BAB classes at 4th, but the skills make 5th the earliest.',
    'Feats': 'Mounted Combat (Ride 1 rank).',
    'Skills': 'Handle Animal and Ride, 5 ranks each (so 5th level). Both are cavalier, paladin and ranger class skills.',
}
ENTRY = dict(bab=4, ranks={'Handle Animal': 5, 'Ride': 5}, feats=['Mounted Combat'])

ROUTES = [
    dict(name='Cavalier 5', how='A horse mount that stacks with equine bond, tactician and banner. The standard route.', sequence=[['Cavalier', 5]]),
    dict(name='Fighter 5', how='Bonus feats for the mounted feat chain; equine bond gives a horse from asavir 1st.', sequence=[['Fighter', 5]]),
    dict(name='Ranger 5', how='A horse companion that stacks, from 4th; spells and favored enemy stall.', sequence=[['Ranger', 5]]),
    dict(name='Samurai 5', how='As the cavalier; the samurai\'s mount stacks only if your GM counts it as a similar ability ({{label:ask}} #{mount}).', sequence=[['Samurai', 5]]),
]

FEATURES_INTRO = ('Proficient with simple and martial weapons, all armor and shields (not tower shields). Minor features, not rated: shaitan\'s blessing '
                  '(2nd, the mount gets +2 on saves against mind-affecting and fear effects, +4 at 9th), djinni\'s blessing (4th, +10 feet speed, +20 at 8th, '
                  'no barding penalty, carries a second rider), marid\'s blessing (6th, no concentration checks for the mount\'s movement, +2 Reflex), '
                  'efreeti\'s blessing (8th, fire resistance 5 and +1d6 fire on hooves) and flank breaker (3rd, a swift-action maneuver stops a foe flanking for a round).')
FEATURES = '''
5 | Equine Bond | A horse companion at your level + 2; levels stack with one other class that gives a horse (cavalier, druid, ranger), up to your character level. No armor check penalty on Ride, and the horse is combat trained. | db=Equine Bond (Ex)
5 | Controlled Charge | At 4th, +4 on mounted charge attacks (not +2) and no AC penalty after a mounted charge. | db=Controlled Charge (Ex)
4 | Thunderous Charge | From 2nd, level times a day: a charge (the mount moves only its speed) that knocks creatures near its end prone (Reflex DC 10 + level + mount\'s Str); 10 feet at 6th, 20 at 10th; you can exclude allies. | db=Thunderous Charge (Su)
4 | All Eyes on Me | At 7th, 3/day swift action: foes within 30 feet that fail a Will save are flat-footed and -2 AC against your allies until your next turn. | db=All Eyes on Me (Su)
4 | Janni's Blessing | At 10th, once a day each, you and your mount roll a d20 twice and take the better; both get +1 luck on saves. | db=Janni’s Blessing (Su)
3 | Inspiring Leader | At 9th, 3/day move action: allies within 60 feet add your Cha bonus as morale to weapon attack and damage for a round. | db=Inspiring Leader (Su)
3 | Trampling Gallop | At 6th, the mount can trample as a full-round action, with hoof damage plus 1-1/2 times its Str. | db=Trampling Gallop (Ex)
3 | Aura of Courage | At 3rd, as a 3rd-level paladin\'s. | db=Aura of Courage (Su)
3 | Camaraderie | Aid another gives allies within 30 feet +1 more (+2 at 5th, +3 at 9th); does not stack with other aid another boosts. | db=Camaraderie (Ex)
'''

FEEDERS = '''
4 | Cavalier | A horse mount that stacks, tactician and the mounted feats; challenge and order abilities stall.
3 | Fighter | Bonus feats for the mounted feat chain; equine bond supplies the horse.
3 | Ranger | A horse companion that stacks; spells, favored enemy and favored terrain stall.
2 | Samurai | Like the cavalier, but whether its mount stacks is a GM call.
2 | Paladin | Full BAB and a mount, but whether the divine bond mount stacks is a GM call, and smite stalls.
'''

PATH_ROUTE = 'Cavalier 5'
PATH = dict(
    name='Lancer of the dunes', rating=4, tags=['mounted', 'melee'],
    pitch='A human cavalier 5 who enters at 6th on a heavy horse, charges with a lance, and finishes as a cavalier.',
    online='Online at 5th (Spirited Charge); enters at 6th; controlled charge at 9th; trampling gallop at 11th; all eyes on me at 12th.',
    round='Charge with the lance for double or triple damage; use thunderous charge to knock the crowd prone; all eyes on me before allies attack.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 14.'),
           ('Classes', 'Cavalier 5, asavir 10, cavalier 5.'),
           ('Gear', 'Lance and longsword, heavy shield, full plate; barding for the horse.')],
    sequence=[['Cavalier', 5], ['Asavir', 10], ['Cavalier', 5]],
    multiclass='Cavalier to 5, all ten asavir levels, then cavalier.',
    levels=[
        (1, 'Cavalier 1: Mounted Combat, Weapon Focus (lance) (human), Precise Strike (bonus). Challenge, mount.'),
        (3, 'Cavalier 3: Ride-By Attack.'),
        (5, 'Cavalier 5: Spirited Charge. Five ranks each in Handle Animal and Ride.'),
        (6, 'Asavir 1: camaraderie, equine bond.'),
        (7, 'Asavir 2: Trample. Thunderous charge.'),
        (9, 'Asavir 4: Improved Critical (lance). Controlled charge.'),
        (11, 'Asavir 6: Iron Will. Trampling gallop.'),
        (13, 'Asavir 8: Critical Focus.'),
        (15, 'Asavir 10: Toughness. Janni\'s blessing.'),
        (16, 'Cavalier 6: Staggering Critical (bonus).'),
        (17, 'Cavalier 7: Lightning Reflexes.'),
        (19, 'Cavalier 9: Great Fortitude.'),
    ],
    items=[('Mithral barding', 'Keeps the horse fast and armored.'),
           ('Lance (keen later)', 'Spirited Charge triples its damage on a charge.'),
           ('Amulet of mighty fists for the horse', 'Its hooves and trample hit harder.')],
    weak=['Indoors and in dungeons the horse often cannot follow.',
          'Cavalier challenge and order abilities stall for ten levels.',
          'Most features need the horse alive and present.'],
    eitr='Nothing in the asavir\'s entry changes. Weapon Focus and Improved Critical cover the whole spears group; the horse picks feats from EitR\'s revised companion list.',
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the asavir: Mounted Combat is unchanged, and no class feature names a changed feat.')
EITR_EXTRA = [
    ['Animal companion feats (druid errata)', 'A revised list of feats a companion can take.', 'Changes your horse\'s feats, not the asavir.', 'App. III'],
]
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('mount', 'Which mounts stack with equine bond',
     'Equine bond stacks with "a horse companion from another class that grants a similar ability (such as cavalier, druid, or ranger)". Agree whether a samurai\'s '
     'or paladin\'s mount counts, and whether the +2 applies on top of stacked levels (the total can never exceed your character level).'),
    ('terrain', 'Room to ride',
     'Mounted builds lose most of their power where a horse cannot go. Ask how much of the campaign will be indoors or underground.'),
]
TRAPS = [
    ['Thunderous charge doubles the mount\'s speed', 'The mount moves only up to its speed, not double.'],
    ['Camaraderie stacks with other aid another boosts', 'It does not stack with other abilities that enhance aid another.'],
    ['Any mount works', 'It must be a horse or pony unless your GM approves another equine.'],
    ['All eyes on me uses your class level for the DC', 'The DC is 10 + your character level + Cha bonus.'],
]
