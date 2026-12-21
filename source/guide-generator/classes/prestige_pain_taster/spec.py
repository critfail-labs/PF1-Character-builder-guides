"""Pain Taster: content. Rules from classes/prestige.md (builder-ref text, Occult Mysteries; MathFinder #15: The Armageddon Echo)."""

NAME, PACKAGE, VERSION, MOTIF = 'Pain Taster', 'prestige_pain_taster', '1.0', 'whip'
TAGLINE = 'a short guide to the Pain Taster prestige class, the whip-wielding ascetic of self-inflicted pain, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Pain Taster is a full-BAB, d10 whip fighter with good Fortitude and 2 + Int skills. A daily self-harm routine gives a +2 '
        'enhancement bonus to one ability score (two from 5th), and masochism trades a few hit points for +1 to hit and +2 damage '
        'each round. It adds whip feats, cruelty (sneak attack +5d6 with a whip), DR up to 5/-, temporary hit points, and resistance '
        'to bleed and poison. Entry needs Diehard, Endurance, Great Fortitude, 5 ranks of Heal and Intimidate, and a ritual.')

GLANCE = [
    ('Role', 'Whip fighter who hurts herself for bonuses and stacks sneak attack dice with a whip.'),
    ('Best way in', 'Fighter 5 (enter at 6th): the three feats fit early; Heal is cross-class.'),
    ('Strengths', 'Full BAB and d10; a +2 enhancement bonus to one or two ability scores without a belt or headband; cruelty +5d6 with a whip; DR 5/- at 10th; Whip Mastery and Improved Whip Mastery free.'),
    ('Weaknesses', 'Cruelty needs flanking or a flat-footed foe and a whip; masochism costs hit points every round; each routine costs 2,000 gp to start; nongood only.'),
]
BOTTOM = ('A fair pick for an evil or neutral whip fighter: enter at 6th, use [[Disciple of Pain]] in place of a stat item, and '
          '[[Masochism]] each round for extra hits and damage, while cruelty and DR climb.')

HOW = {
    'Feats': 'Diehard (Endurance), Endurance and Great Fortitude: three feats.',
    'Skills': 'Heal 5 ranks and Intimidate 5 ranks: 5th level at the earliest.',
    'Alignment': 'Any nongood.',
    'Special': 'Survive a ritual that inures you to pain: a story event.',
}
ENTRY = dict(ranks={'Heal': 5, 'Intimidate': 5}, feats=['Diehard', 'Endurance', 'Great Fortitude'],
             other=['any nongood alignment', 'survives the pain ritual'])

ROUTES = [
    dict(name='Fighter 5', how='Bonus feats cover the three feats and whip feats; Heal is cross-class.', sequence=[['Fighter', 5]]),
    dict(name='Barbarian 5', how='Intimidate is a class skill, Heal is not; rage and DR stack with the class\'s DR.', sequence=[['Barbarian', 5]]),
    dict(name='Slayer 5', how='Heal and Intimidate are class skills; cruelty stacks with sneak attack.', sequence=[['Slayer', 5]]),
    dict(name='Rogue 5', how='Intimidate is a class skill; cruelty stacks with sneak attack, but feats are tight.', sequence=[['Rogue', 5]]),
]

FEATURES_INTRO = ('Proficient with simple and martial weapons and whips. No spellcasting. Not in the reference feature list, so not rated here: '
                  'scourge (Weapon Focus (whip), or Whip Mastery if you have it, at 1st), cruelty (sneak attack with a whip only, +1d6 at 2nd and every '
                  '2 levels to +5d6), damage reduction (1/- at 2nd, +1 every 2 levels), blood control (3rd: less bleed and Con damage, delay poison), '
                  'torturer\'s mettle (3rd: class level temporary hp 1-3/day), pain mastery (5th: two routines at once), exquisite lash (7th: Whip '
                  'Mastery or Improved Whip Mastery) and sadism (9th: half masochism cost after cruelty damage). d10, full BAB, good Fortitude, 2 + Int skills.')
FEATURES = '''
4 | Disciple of Pain | A daily hour of self-harm gives a +2 enhancement bonus to one ability score for 24 hours; starting or changing a routine costs 2,000 gp. | db=Disciple of Pain (Su)
4 | Masochism | +4 on saves against pain; as a swift action, take 2 damage (more at 4th, 7th and 10th) for +1 morale on attacks and +2 damage for 1 round. | db=Masochism (Ex)
'''

FEEDERS = '''
4 | Fighter | Bonus feats cover entry and the whip chain; full BAB carries on.
3 | Slayer | Both skills fit and cruelty stacks with sneak attack.
3 | Barbarian | Intimidate fits and DR stacks; rage powers stall.
2 | Rogue | Cruelty stacks with sneak attack, but the three feats are hard to fit.
'''

PATH_ROUTE = 'Fighter 5'
PATH = dict(
    name='Scourge of the pit', rating=3, tags=['melee', 'reach'],
    pitch='A human fighter 5 with a whip who enters at 6th, takes all ten levels for whip mastery, cruelty and DR, and finishes as a fighter.',
    online='Online at 6th (routine, masochism, Whip Mastery); cruelty and DR at 7th; Improved Whip Mastery at 12th; cruelty 5d6 and DR 5/- at 15th.',
    round='Flank from 15 ft. with the whip for cruelty; masochism each round you attack; trip or disarm with the whip when it helps.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 13, Con 16, Int 12, Wis 10, Cha 10.'),
           ('Classes', 'Fighter 5, Pain Taster 10, fighter 5.'),
           ('Alignment', 'Any nongood.')],
    sequence=[['Fighter', 5], ['Pain Taster', 10], ['Fighter', 5]],
    multiclass='Fighter to 5, all ten pain taster levels, then fighter.',
    levels=[
        (1, 'Fighter 1: Endurance, Diehard (human); Weapon Focus (whip) (bonus).'),
        (2, 'Fighter 2: Combat Reflexes (bonus).'),
        (3, 'Fighter 3: Great Fortitude.'),
        (4, 'Fighter 4: Weapon Specialization (whip) (bonus).'),
        (5, 'Fighter 5: Power Attack. 5 ranks each in Heal and Intimidate.'),
        (6, 'Pain Taster 1: Whip Mastery (bonus) from scourge; disciple of pain (Strength), masochism.'),
        (7, 'Pain Taster 2: Improved Initiative. Cruelty 1d6, DR 1/-.'),
        (8, 'Pain Taster 3: blood control, torturer\'s mettle.'),
        (9, 'Pain Taster 4: Improved Critical (whip). Cruelty 2d6, DR 2/-.'),
        (10, 'Pain Taster 5: pain mastery (Strength and Constitution).'),
        (11, 'Pain Taster 6: Critical Focus. Cruelty 3d6, DR 3/-.'),
        (12, 'Pain Taster 7: Improved Whip Mastery (bonus) from exquisite lash.'),
        (13, 'Pain Taster 8: Toughness. Cruelty 4d6, DR 4/-.'),
        (14, 'Pain Taster 9: sadism.'),
        (15, 'Pain Taster 10: Staggering Critical. Cruelty 5d6, DR 5/-.'),
        (16, 'Fighter 6: Greater Whip Mastery (bonus).'),
        (17, 'Fighter 7: Iron Will.'),
        (18, 'Fighter 8: Greater Weapon Focus (whip) (bonus).'),
        (19, 'Fighter 9: Lightning Reflexes.'),
        (20, 'Fighter 10: Dazzling Display (bonus).'),
    ],
    items=[('+1 whip', 'Every whip feature needs one.'),
           ('Cloak of resistance', 'Saves.'),
           ('Ring of protection', 'AC, since the class adds none.')],
    weak=['Cruelty works only with a whip and needs flanking or a flat-footed foe.',
          'Masochism costs hit points every round you use it.',
          'Fighter bonus feats and weapon training stall for ten levels.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), and Weapon Focus and Improved Critical cover the flails group; take Toughness at 5th instead.',
    ask=[1, 2],
)

EITR_INTRO = ('Diehard, Endurance and Great Fortitude are unchanged by EitR, so entry does not change. In the sample build, Power Attack, Weapon Focus '
              'and Improved Critical change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('ritual', 'The ritual and the routines',
     'Entry needs a ritual of pain, and each routine needs an hour of self-harm and 2,000 gp to start. Agree with your GM how much of this is shown at the table.'),
    ('whip', 'Whip groups and the class feats',
     'Cruelty, scourge and exquisite lash all need a whip. Agree with your GM whether whip-like weapons (such as a scorpion whip) count.'),
]
TRAPS = [
    ['Cruelty works with any weapon', 'Only with a whip.'],
    ['Disciple of pain stacks with a belt or headband', 'It is an enhancement bonus, so it does not stack with an item for the same score.'],
    ['Masochism damage is stopped by DR', 'It bypasses your damage reduction.'],
    ['A routine can be swapped for free', 'Each change costs 2,000 gp, even back to an old routine.'],
]
