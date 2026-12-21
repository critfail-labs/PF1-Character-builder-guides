"""Devoted Muse: content. Rules from classes/prestige.md (builder-ref text, Paths of the Righteous)."""

NAME, PACKAGE, VERSION, MOTIF = 'Devoted Muse', 'prestige_devoted_muse', '1.1', 'sword'
TAGLINE = 'a short guide to the Devoted Muse prestige class, the dancing duelist of feints, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Devoted Muse is a full-BAB duelist who fights with feints and grace. Charisma adds to AC level by level, panache and swashbuckler deeds '
        'stack with a swashbuckler\'s, and a successful feint can distract, stagger, confuse or daze the target instead. Spending panache on a hit adds '
        'precision damage, repositions you, or gives the whole party a bonus. It is a natural next step for a swashbuckler, but its three entry feats '
        'are all removed by EitR.')

GLANCE = [
    ('Role', 'Charisma duelist who feints to debuff foes and inspire allies.'),
    ('Best way in', 'Swashbuckler 5 (enter at 6th): BAB +5, Perform (dance) 5 ranks, and the bonus feat at 4th for the third feat. A fighter 5 also enters at 6th.'),
    ('Strengths', 'Full BAB and d10; Cha to AC as a dodge bonus (1 per level); panache and deeds stack with a swashbuckler\'s; feints that distract (20% miss), stagger, confuse or daze; party-wide attack and damage bonus at 6th; extra panache.'),
    ('Weaknesses', 'Three feats to enter, all removed by EitR; deeds run 3 levels behind on their own; good-aligned and one god only; light or no armor and no shield for the AC bonus.'),
]
BOTTOM = ('A strong pick for a good-aligned swashbuckler. Enter at 6th as a swashbuckler 5, feint each round to apply [[Artistic Flourish]], '
          'and spend panache on [[Harmonious Strike]] for damage or to buff the party.')

HOW = {
    'Alignment': 'Lawful good, neutral good or chaotic good.',
    'Deity': 'Must worship Hidden Beauty Goddess.',
    'Base Attack Bonus': '+5: 5th level for a full-BAB class.',
    'Feats': 'Combat Expertise (Int 13), Improved Feint and Weapon Finesse: three feats.',
    'Skills': 'Bluff 3, Knowledge (history) 3 and Perform (dance) 5 ranks.',
}
ENTRY = dict(bab=5, ranks={'Bluff': 3, 'Knowledge (history)': 3, 'Perform (dance)': 5},
             feats=['Combat Expertise', 'Improved Feint', 'Weapon Finesse'], other=['good alignment', 'worships Hidden Beauty Goddess'])

ROUTES = [
    dict(name='Swashbuckler 5', how='BAB +5, panache and deeds that stack with the class; the bonus feat at 4th helps. The standard route.', sequence=[['Swashbuckler', 5]], bonus_feats={4: 1}),
    dict(name='Fighter 5', how='Bonus feats pay for all three feats; no panache of its own, so deeds start weak.', sequence=[['Fighter', 5]], bonus_feats={1: 1, 2: 1, 4: 1}),
    dict(name='Rogue (Unchained) 7', how='BAB +5 at 7th; finesse training and talents help, but sneak attack stalls.', sequence=[['Rogue (Unchained)', 7]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. d10, full BAB, good Reflex, 4 + Int skills. Panache works as the swashbuckler\'s, '
                  'and class levels stack with other panache classes.')
FEATURES = '''
5 | Artful Defense | In light or no armor and no shield, a dodge bonus to AC of 1 Charisma point per class level; lost when flat-footed. | db=Artful Defense (Ex)
4 | Artistic Flourish | At 2nd, with 1 panache, a successful feint can distract the target (20% miss chance for Cha rounds) instead of denying Dex; staggered or confused 1 round at 5th; dazed 1 round at 8th for 1 panache. Will DC 10 + class level + Cha. | db=Artistic Flourish (Su)
4 | Harmonious Strike | At 2nd, spend 1 panache on a hit against a flourished target: +1d4 precision damage per 2 levels (bigger dice with x3 and x4 weapons), a free 5-ft move, or at 6th a party-wide attack and damage bonus equal to your critical multiplier. At 10th, a free feint after the attack. | db=Harmonious Strike (Su)
4 | Deeds | Swashbuckler deeds as a swashbuckler 3 levels lower; opportune parry and riposte at 4th. Levels stack with other deeds classes. | db=Deeds (Ex)
4 | Panache | Panache as the swashbuckler\'s; levels stack with other panache classes. | db=Panache (Ex)
3 | Limitless Art | At 4th, +1 panache each day and +1 maximum; +2 at 7th, +3 at 10th. | db=Limitless Art (Ex)
3 | Feinting Feat | At 3rd, 6th and 9th: Greater Feint, Disengaging Feint, Twinned Feint, Feint Partner, Skill Focus (Bluff) or similar; you must meet prerequisites. | db=Feinting Feat
'''

FEEDERS = '''
5 | Swashbuckler | Enters at 6th; panache and deeds stack, and nimble and weapon training are the only losses.
3 | Fighter | Enters at 6th with feats to spare, but no panache pool to build on.
2 | Rogue (Unchained) | Enters at 8th; sneak attack stalls, though feints help it.
2 | Bard | Enters at 8th; Charisma and Perform fit, but casting stops.
'''

PATH_ROUTE = 'Swashbuckler 5'
PATH = dict(
    name='Dancing blade', rating=4, tags=['melee', 'control'],
    pitch='A human swashbuckler 5 who enters at 6th, adds Charisma to AC, debuffs with feints, and finishes as a swashbuckler.',
    online='Online at 6th (artful defense); flourishes and harmonious strikes at 7th; staggering feints at 10th; party buff at 11th; dazing feints at 13th.',
    round='Feint as a move action (Greater Feint), apply a flourish, then attack and spend panache on a harmonious strike.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 18 (16 + 2), Con 12, Int 13, Wis 10, Cha 16.'),
           ('Classes', 'Swashbuckler 5, Devoted Muse 10, swashbuckler 5.'),
           ('Alignment', 'Any good; worships Hidden Beauty Goddess.')],
    sequence=[['Swashbuckler', 5], ['Devoted Muse', 10], ['Swashbuckler', 5]],
    multiclass='Swashbuckler to 5, all ten muse levels, then swashbuckler.',
    levels=[
        (1, 'Swashbuckler 1: Combat Expertise, Weapon Finesse (human). Panache, deeds.'),
        (3, 'Swashbuckler 3: Improved Feint.'),
        (4, 'Swashbuckler 4: Weapon Focus (rapier) (bonus).'),
        (5, 'Swashbuckler 5: Dodge. Perform (dance) 5 ranks.'),
        (6, 'Devoted Muse 1: artful defense, deeds, panache.'),
        (7, 'Devoted Muse 2: Toughness. Artistic flourish (distracted), harmonious strike.'),
        (8, 'Devoted Muse 3: Greater Feint (bonus).'),
        (9, 'Devoted Muse 4: Improved Initiative. Opportune parry and riposte; limitless art.'),
        (11, 'Devoted Muse 6: Lunge; Twinned Feint (bonus). Inspirational strike.'),
        (13, 'Devoted Muse 8: Iron Will. Dazing flourish.'),
        (14, 'Devoted Muse 9: Disengaging Feint (bonus).'),
        (15, 'Devoted Muse 10: Great Fortitude. Masterful strike.'),
        (17, 'Swashbuckler 7: Vital Strike.'),
        (18, 'Swashbuckler 8: Critical Focus (bonus).'),
        (19, 'Swashbuckler 9: Combat Reflexes.'),
        (20, 'Swashbuckler 10: deeds and panache for 20 stacked levels, as your GM rules (Ask Your GM #1).'),
    ],
    items=[('Headband of alluring charisma', 'AC, panache and flourish DCs.'),
           ('Mithral chain shirt', 'Light armor keeps artful defense.'),
           ('+1 keen rapier', 'More critical hits for inspirational strike.')],
    weak=['Three feats spent on entry.',
          'Deeds lag 3 levels on their own.',
          'No shield, light armor only, for the AC bonus.'],
    eitr='Under EitR, Combat Expertise, Improved Feint and Weapon Finesse are all removed (Defensive Stance and finesse are free), so the 1st and 3rd-level feats become free picks, and Greater Feint and Disengaging Feint need a ruling ({{label:ask}} #{eitr}).',
    ask=[1, 2],
)

EITR_INTRO = ('All three required feats are removed by EitR: Combat Expertise becomes the free Defensive Stance, Weapon Finesse becomes a free rule, '
              'and Improved Feint is one of the removed maneuver feats. Entry needs a ruling.')
EITR_EXTRA = []
EITR_NOT = ['Class features', 'The skill and BAB requirements']

ASK = [
    ('deeds', 'Stacking deeds with a swashbuckler',
     'Deeds work as a swashbuckler 3 levels lower, but levels "otherwise stack" with other deeds classes. Agree whether a swashbuckler 5 / muse 10 has deeds as a 15th or 12th-level swashbuckler.'),
    ('finesse', 'Swashbuckler finesse and the feat requirement',
     'Swashbuckler finesse counts as Weapon Finesse for feat prerequisites, and lets Charisma replace Intelligence for combat feats. Agree whether it also meets this class\'s Weapon Finesse requirement.'),
    ('eitr', 'Entry under EitR',
     'With EitR on, no one has Combat Expertise, Improved Feint or Weapon Finesse. Agree that they are waived for entry, and how Greater Feint and Disengaging Feint are reached.'),
]
TRAPS = [
    ['Artful defense works in any armor', 'Light or no armor, and no shield.'],
    ['Each flourish works every round', 'Confused, staggered and dazed can only target a creature once a day.'],
    ['Inspirational strike lasts the fight', 'Until the end of your next turn, or Cha rounds after a critical hit.'],
    ['Deeds match your class level', 'They work as a swashbuckler 3 levels lower, before stacking.'],
]
