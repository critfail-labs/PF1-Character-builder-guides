"""Master Spy: content. Rules from classes/prestige.md (builder-ref text, APG pg. 270)."""

NAME, PACKAGE, VERSION, MOTIF = 'Master Spy', 'prestige_master_spy', '1.2', 'book'
PREVIOUS = '1.1 (fourth rules pass: key items no longer pair a hat of disguise with a circlet of persuasion (both head slot))'
TAGLINE = 'a short guide to the master spy prestige class, the infiltrator and impostor, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The master spy is the infiltrator\'s prestige class: huge Bluff, Disguise and Sense Motive, sneak attack that keeps growing, and '
        'a ladder of defenses against the magic that catches liars, from fooling truth-detection to a constant mind blank. It is superb in an '
        'intrigue campaign and quiet in a dungeon, and it costs a rogue its talents and a bard its spells.')

GLANCE = [
    ('Role', 'Face, infiltrator and skirmisher: lie, disguise and read people better than anyone, with sneak attack for the fights.'),
    ('Best way in', 'Rogue (Unchained) 7 (enter at 8th): every requirement is a class skill, and sneak attack stacks. Bard, investigator and vigilante enter at 8th too.'),
    ('Strengths', 'Class level added to Bluff, Disguise and Sense Motive; +4d6 sneak attack; beats truth-detection, alignment detection, scrying and mind-reading; death attack at 8th.'),
    ('Weaknesses', 'Entry at 8th; 3/4 BAB and d8; no rogue talents or spells while in it; most features matter only when you are hiding who you are.'),
]
BOTTOM = ('Excellent for a spy or impostor in an intrigue campaign; a weak pick for a dungeon crawl. Enter at 8th as a rogue 7, and make sure '
          'your GM\'s game will use [[Art of Deception]], [[Mask Alignment]] and [[Hidden Mind]].')

HOW = {
    'Skills': 'Bluff 7 and Disguise 7 ranks (so 7th level at the earliest), Perception 5 and Sense Motive 5: 24 ranks by 7th. A rogue, bard, '
              'investigator or vigilante has all four as class skills.',
    'Feats': 'Deceitful and Iron Will: two general feats, no prerequisites.',
}
ENTRY = dict(ranks={'Bluff': 7, 'Disguise': 7, 'Perception': 5, 'Sense Motive': 5}, feats=['Deceitful', 'Iron Will'])

ROUTES = [
    dict(name='Rogue (Unchained) 7', how='All four skills are class skills, and the spy\'s sneak attack stacks with the rogue\'s. The standard route.',
         sequence=[['Rogue (Unchained)', 7]]),
    dict(name='Bard 7', how='All four are class skills, and versatile performance can cover Bluff or Disguise; spells stop at 3rd level.',
         sequence=[['Bard', 7]]),
    dict(name='Investigator 7', how='Inspiration helps skills, and studied combat works with sneak attack; extracts stall.', sequence=[['Investigator', 7]]),
    dict(name='Vigilante 7', how='A double life already: social talents fit the spy, and vigilante specializations stall.', sequence=[['Vigilante', 7]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies, and no spellcasting advance. Minor features, not rated: master of disguise (1st, half the '
                  'time to disguise and smaller penalties), nonmagical aura (3rd, magic aura twice a day to hide an item\'s magic), concealed thoughts '
                  '(4th, you choose the surface thoughts detect thoughts reads), quick change (4th, disguise in 2d4 rounds at -10, -5 at 8th), '
                  'fool casting (8th, pretend to be charmed or dominated after a successful save) and assumption (10th, take on a helpless creature\'s aura against divinations).')
FEATURES = '''
5 | Art of Deception | Add your class level to all Bluff, Disguise and Sense Motive checks: +10 at 10th. | db=Art of Deception (Ex)
4 | Sneak Attack | +1d6 at 1st, 4th, 7th and 10th, stacking with sneak attack from other classes. | db=Sneak Attack (Ex)
4 | Hidden Mind | At 9th, a constant mind blank at your character level; you can suppress or resume it as a standard action. | db=Hidden Mind (Sp)
4 | Elude Detection | At 5th, constant nondetection at your character level, suppressible. | db=Elude Detection (Sp)
4 | Glib Lie | At 2nd, truth-detecting magic needs a caster level check against DC 15 + class level, as glibness (without its Bluff bonus). | db=Glib Lie (Su)
3 | Mask Alignment | At 2nd, detect as any alignment or none; standard action. It does not protect against harmful alignment effects. | db=Mask Alignment (Su)
3 | Shift Alignment | At 6th, spells and magic items treat you as your assumed alignment, for good and ill. | db=Shift Alignment (Su)
3 | Slippery Mind | At 5th, as the rogue advanced talent: a second save each round against enchantments that control you. | db=Slippery Mind (Su)
3 | Death Attack | At 8th, as the assassin's; assassin levels stack for the save DC. | db=Death Attack (Ex)
2 | Superficial Knowledge | At 3rd, untrained Knowledge and Profession checks about your cover identity, at +half your level. | db=Superficial Knowledge (Ex)
'''

FEEDERS = '''
4 | Rogue (Unchained) | Every skill is a class skill and sneak attack stacks; finesse training and debilitating injury keep working.
3 | Vigilante | Social identity and the spy are a natural fit; enters at 8th.
3 | Investigator | Inspiration and studied combat suit the spy; extracts stall at 3rd level.
3 | Ninja | Sneak attack stacks and ki tricks help infiltration; ninja tricks stall.
2 | Bard | All four skills, but spells stop at 3rd level, which hurts.
2 | Slayer | Studied target and sneak attack, and all four skills are class skills; slayer talents stall.
'''

PATH_ROUTE = 'Rogue (Unchained) 7'
PATH = dict(
    name='Court infiltrator', rating=3, tags=['skills', 'face', 'melee'],
    pitch='A human Unchained rogue 7 with a rapier who enters at 8th, lives behind a false identity, and returns to rogue for the last three levels.',
    online='Online at 8th (art of deception); glib lie at 9th; nondetection at 12th; mind blank at 16th; assumption at 17th.',
    round='Out of combat: talk, disguise and read people. In combat: flank or attack flat-footed foes for sneak attack, and death attack an unaware target after 3 rounds of study.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 18 (16 + 2), Con 12, Int 14, Wis 13, Cha 14.'),
           ('Classes', 'Rogue (Unchained) 7, master spy 10, rogue 3.'),
           ('Weapon', 'Rapier with finesse training; a hat of disguise for quick identities.')],
    sequence=[['Rogue (Unchained)', 7], ['Master Spy', 10], ['Rogue (Unchained)', 3]],
    multiclass='Rogue to 7, all ten master spy levels, then rogue.',
    levels=[
        (1, 'Rogue 1: Deceitful, Iron Will (human). Sneak attack +1d6, finesse training.'),
        (3, 'Rogue 3: Skill Focus (Bluff). Finesse training (rapier).'),
        (5, 'Rogue 5: Improved Initiative.'),
        (7, 'Rogue 7: Dodge. Seven ranks each in Bluff and Disguise by now.'),
        (8, 'Master spy 1: art of deception, sneak attack +5d6.'),
        (9, 'Master spy 2: Toughness. Glib lie, mask alignment.'),
        (11, 'Master spy 4: Improved Iron Will.'),
        (13, 'Master spy 6: Combat Reflexes. Shift alignment.'),
        (15, 'Master spy 8: Weapon Focus (rapier). Death attack.'),
        (16, 'Master spy 9: hidden mind.'),
        (17, 'Master spy 10: Great Fortitude. Assumption.'),
        (19, 'Rogue 9: Improved Critical (rapier).'),
        (20, 'Rogue 10: advanced talent (or another rogue talent).'),
    ],
    items=[('Hat of disguise', 'Disguise self at will; quick change matters less.'),
           ('Agile rapier', 'Dex to damage without spending finesse training, if you prefer another weapon group.'),
           ('Headband of alluring charisma', 'Charisma for Bluff and Disguise; the hat of disguise already uses the head slot.')],
    weak=['No rogue talents from 8th to 17th.',
          'Most features do nothing in a plain dungeon fight.',
          '3/4 BAB and d8 hit points: stay out of the front line.'],
    eitr='Nothing in the master spy\'s entry changes. The Unchained rogue\'s finesse training changes under EitR: Deft Maneuvers at 1st in place of Weapon Finesse, '
         'and Dex to damage with finesse or agile weapons from one fighter weapon group. Under EitR the rapier is an agile weapon, so the build works either way.',
    ask=[],
)

EITR_INTRO = ('EitR does not touch the master spy: Deceitful and Iron Will are unchanged, and no class feature names a changed feat.')
EITR_EXTRA = [
    ['Rogue (Unchained) finesse training', 'Deft Maneuvers at 1st in place of Weapon Finesse; Dex to damage with finesse or agile weapons from one fighter weapon group.',
     'EitR makes the rapier an agile weapon, so the sample still works.', 'App. III'],
]
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('shift', 'Shift alignment and alignment-restricted items',
     'Shift alignment makes "all spells and magic items" treat you as the assumed alignment. Agree whether that lets you use an item that '
     'punishes the wrong alignment (a holy avenger, a book of exalted deeds) without penalty, and how it interacts with class codes.'),
    ('cover', 'What superficial knowledge covers',
     'Untrained checks work only for knowledge "pertaining to her cover or assumed identity". Agree what each cover reasonably knows before play.'),
]
TRAPS = [
    ['Art of deception adds to Perception', 'Only Bluff, Disguise and Sense Motive.'],
    ['Glib lie gives glibness\'s Bluff bonus', 'No: only the protection against truth-detecting magic.'],
    ['Mask alignment protects against holy smite', 'No: masking only fools detection. Shift alignment (6th) changes how effects treat you, for good and ill.'],
    ['Hidden mind cannot be turned off', 'You can suppress or resume it as a standard action, for spells you want to receive.'],
    ['Master spy levels do nothing for an assassin\'s death attack before 8th', 'They stack with assassin levels for the death attack DC even before master spy 8th.'],
]
