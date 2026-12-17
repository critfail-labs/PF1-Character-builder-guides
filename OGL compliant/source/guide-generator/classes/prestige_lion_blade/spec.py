"""Hidden Lion Spy: content. Rules from classes/prestige.md (builder-ref text, Hidden Middle Sea Intrigue; Hidden Old Empire, Echoes of Glory)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Lion Spy', 'prestige_lion_blade', '1.1', 'mask'
PREVIOUS = '1.0 (fourth rules pass: sample build adds the 14th-level row (narrow miss))'
TAGLINE = 'a short guide to the Hidden Lion Spy prestige class, Hidden Old Empire\'s performing spy and assassin, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Hidden Lion Spy is a d8, 3/4 BAB spy with good Reflex and Will and 6 + Int skills, built from a bard and a rogue. Its levels '
        'stack with bard levels for the effects of bardic performance, it adds +3d6 sneak attack, crowd tricks for Stealth and flanking, '
        'a once-a-day suggestion on a flat-footed target, a Spring Attack or charge sneak attack that knocks foes unconscious, and '
        'performances that force rerolls. Entry needs inspire competence, sneak attack +2d6, three feats, four skills and service to Hidden Old Empire.')

GLANCE = [
    ('Role', 'Disguised spy who supports with bardic performance and strikes from the crowd.'),
    ('Best way in', 'Bard 3 / rogue 3 (enter at 7th): inspire competence at bard 3 and sneak attack +2d6 at rogue 3.'),
    ('Strengths', 'Bardic performance effects keep rising; +3d6 sneak attack stacks; dirge of misfortune forces rerolls; perfect surprise knocks foes unconscious; 6 + Int skills.'),
    ('Weaknesses', 'Needs two classes before entry; bard spells stall ten levels; perfect surprise needs Spring Attack or a charge; tied to Hidden Old Empire\'s service.'),
]
BOTTOM = ('A strong pick for an intrigue campaign: enter at 7th as bard 3 / rogue 3, keep inspire courage climbing through '
          '[[Bardic Performance]], and add [[Perfect Surprise]] and [[Unexpected Suggestion]] for spy work.')

HOW = {
    'Alignment': 'Any neutral (neutral on at least one axis).',
    'Feats': 'Deceitful, Improved Initiative and Skill Focus (Perform): three feats.',
    'Skills': 'Bluff 3, Disguise 5, Stealth 5, and Perform (sing or act) 3 ranks: 5th level at the earliest.',
    'Special': 'Inspire competence (bard 3), sneak attack +2d6 (rogue 3), and the Servant of Hidden Old Empire or Sovereign Court affiliation: a story choice.',
}
ENTRY = dict(ranks={'Bluff': 3, 'Disguise': 5, 'Stealth': 5, 'Perform': 3}, feats=['Deceitful', 'Improved Initiative', 'Skill Focus'],
             features=[('Inspire competence', {'Bard': 3}), ('Sneak attack +2d6', {'Rogue': 3, 'Rogue (Unchained)': 3, 'Ninja': 3, 'Slayer': 6})],
             other=['any neutral alignment', 'servant of Hidden Old Empire or Sovereign Court affiliation'])

ROUTES = [
    dict(name='Bard 3 / rogue 3', how='Inspire competence at bard 3, sneak attack +2d6 at rogue 3; every skill is a class skill for both.', sequence=[['Bard', 3], ['Rogue', 3]]),
    dict(name='Bard 3 / ninja 3', how='As the rogue route, with ki instead of talents.', sequence=[['Bard', 3], ['Ninja', 3]]),
    dict(name='Bard 3 / slayer 6', how='Slayer sneak attack +2d6 waits until slayer 6, so entry slips to 10th.', sequence=[['Bard', 3], ['Slayer', 6]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. d8, 3/4 BAB, good Reflex and Will, 6 + Int skills.')
FEATURES = '''
5 | Bardic Performance | Class levels stack with bard levels for the effects of bardic performance (not for new performances); adds inspiring poise and dirge of misfortune. | db=Bardic Performance
4 | Perfect Surprise | At 4th, a sneak attack at the end of a charge or during Spring Attack can force a Fort save (DC 10 + class level + Int) or fall unconscious for 1 round per class level; once per target per day. | db=Perfect Surprise (Ex)
4 | Sneak Attack | +1d6 at 2nd, 6th and 10th; stacks with other sneak attack. | db=Sneak Attack (Ex)
3 | Unexpected Suggestion | At 3rd, once a day, suggestion on a flat-footed target (DC 10 + half Bluff ranks + Int). | db=Unexpected Suggestion (Su)
3 | Crowd Strike | At 6th, crowd squares count as allies for flanking, and you can snipe with Stealth in melee from inside a crowd. | db=Crowd Strike (Ex)
3 | Cloud the Mind | At 7th, a Bluff check makes observers ignore that they spotted you; SR 10 + class level against divinations. | db=Cloud the Mind (Su)
3 | Silent Soul | At 10th, +10 on Stealth and SR 20 against mind-affecting effects, which you can pretend to obey. | db=Silent Soul (Ex)
2 | Hide in the Crowd | At 3rd, use Stealth with only other creatures as cover. | db=Hide in the Crowd (Su)
2 | Narrow Miss | At 8th, a swift action gives 20% concealment until your next turn; once a day per 2 class levels. | db=Narrow Miss (Su)
2 | Slowing Strike | At 2nd, trade one sneak attack die to cut a target\'s speed by 5 ft. | db=Slowing Strike (Su)
2 | Move with the Crowd | Crowds are not difficult terrain, and +5 on Acrobatics to move past foes. | db=Move with the Crowd (Ex)
2 | Expeditious Advance | At 4th, +10 ft. land speed in light or no armor. | db=Expeditious Advance (Ex)
1 | Master of Disguise | No penalties to disguise gender, race or age. | db=Master of Disguise (Ex)
1 | Grandmaster of Disguise | At 9th, improvised disguises work like a kit, and +2 on Disguise. | db=Grandmaster of Disguise (Ex)
1 | Secret Step | At 7th, crowds cost half movement, and move with the crowd rises to +10. | db=Secret Step (Ex)
'''

FEEDERS = '''
5 | Bard | Needed for inspire competence; performance keeps rising through the class.
4 | Rogue | The quickest sneak attack +2d6; skills and talents fit a spy.
3 | Ninja | Sneak attack +2d6 at 3rd like a rogue; ki adds mobility.
2 | Slayer | Sneak attack +2d6 waits until slayer 6.
'''

PATH_ROUTE = 'Bard 3 / rogue 3'
PATH = dict(
    name='Hidden Old Empire shadow', rating=4, tags=['support', 'skirmisher'],
    pitch='A human bard 3 / rogue 3 who enters at 7th, takes all ten Hidden Lion Spy levels for performance and sneak attack, and finishes as a bard.',
    online='Online at 7th (performance rising); sneak attack 3d6 at 8th; suggestion at 9th; Spring Attack and perfect surprise at 11th; crowd strike at 12th.',
    round='Start inspire courage; Spring Attack from a crowd for sneak attack and perfect surprise; dirge of misfortune on the enemy\'s key save.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 16 (14 + 2), Con 14, Int 14, Wis 10, Cha 16.'),
           ('Classes', 'Bard 3, rogue 3, Hidden Lion Spy 10, bard 4.'),
           ('Alignment', 'Any neutral.')],
    sequence=[['Bard', 3], ['Rogue', 3], ['Hidden Lion Spy', 10], ['Bard', 4]],
    multiclass='Bard to 3, rogue to 3, all ten Hidden Lion Spy levels, then bard.',
    levels=[
        (1, 'Bard 1: Deceitful, Improved Initiative (human).'),
        (3, 'Bard 3: Skill Focus (Perform (act)). Inspire competence.'),
        (4, 'Rogue 1: sneak attack 1d6.'),
        (5, 'Rogue 2: Weapon Finesse. 5 ranks each in Disguise and Stealth.'),
        (6, 'Rogue 3: sneak attack 2d6.'),
        (7, 'Hidden Lion Spy 1: Dodge. Bardic performance, inspiring poise, move with the crowd.'),
        (8, 'Hidden Lion Spy 2: slowing strike, sneak attack 3d6.'),
        (9, 'Hidden Lion Spy 3: Mobility. Unexpected suggestion, hide in the crowd.'),
        (10, 'Hidden Lion Spy 4: perfect surprise, expeditious advance.'),
        (11, 'Hidden Lion Spy 5: Spring Attack. Dirge of misfortune.'),
        (12, 'Hidden Lion Spy 6: crowd strike, sneak attack 4d6.'),
        (13, 'Hidden Lion Spy 7: Weapon Focus (rapier). Cloud the mind.'),
        (14, 'Hidden Lion Spy 8: narrow miss.'),
        (15, 'Hidden Lion Spy 9: Combat Reflexes. Grandmaster of disguise.'),
        (16, 'Hidden Lion Spy 10: silent soul, sneak attack 5d6.'),
        (17, 'Bard 4: Iron Will.'),
        (19, 'Bard 6: Lightning Reflexes.'),
    ],
    items=[('Hat of disguise', 'Instant disguises.'),
           ('+1 agile rapier', 'Dex to damage.'),
           ('Headband of alluring charisma', 'Performance, Bluff and Disguise.')],
    weak=['Bard spells stall for ten levels.',
          'Perfect surprise needs Spring Attack or a charge, and works once a day per target.',
          'Two classes before entry slow early power.'],
    eitr='Under EitR, Weapon Finesse is removed (the rapier uses Dex to hit anyway) and Mobility merges into Dodge, so the 5th- and 9th-level feats go to other choices; Spring Attack then needs only Dodge.',
    ask=[1],
)

EITR_INTRO = ('Deceitful, Improved Initiative and Skill Focus are unchanged by EitR, so entry does not change. In the sample build, Weapon Finesse, '
              'Mobility and Spring Attack change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('affil', 'The Hidden Old Empire affiliation',
     'Entry needs the Servant of Hidden Old Empire or Sovereign Court affiliation, which the reference files do not define. Agree with your GM how your character joins and what serving Hidden Old Empire means in your campaign.'),
]
TRAPS = [
    ['Hidden Lion Spy levels grant new performances', 'They add to the effects only; new bard performances still come from bard levels.'],
    ['Perfect surprise works on any sneak attack', 'Only at the end of a charge or during Spring Attack, as an immediate action.'],
    ['Slowing strike is free', 'It costs one die of sneak attack damage.'],
    ['Dirge of misfortune works on anyone', 'It is mind-affecting and needs the target to see and hear you.'],
]
