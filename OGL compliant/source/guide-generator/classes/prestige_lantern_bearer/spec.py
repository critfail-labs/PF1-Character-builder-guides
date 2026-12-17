"""Hidden Lantern Bearer: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Lantern Bearer', 'prestige_lantern_bearer', '1.1', 'bow'
PREVIOUS = '1.0 (fourth rules pass: superior discernment ignores prerequisites, so its feats need no elf or keen senses)'
TAGLINE = 'a short guide to the Hidden Lantern Bearer prestige class, the elven warden who hunts the darkness, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Hidden Lantern Bearer is a full-BAB, d10 warrior with good Fortitude and Reflex and 4 + Int skills, built for elven archers. '
        'It gives Intelligence-based spell-like abilities at your character level (faerie fire and see invisibility early, dispel magic '
        'at 5th, freedom of movement at 7th), a favored enemy that stacks with a ranger\'s, cold iron then good-aligned attacks, '
        'hide in plain sight, short teleports, and holy aura once a day at 10th. Entry needs BAB +5, a good alignment, three skills '
        'and proficiency with the longbow and a martial melee weapon.')

GLANCE = [
    ('Role', 'Full-BAB archer with a toolkit of light and anti-evil spell-like abilities.'),
    ('Best way in', 'Ranger 5 (enter at 6th): BAB +5, every skill is a class skill, and favored enemy stacks.'),
    ('Strengths', 'Full BAB and d10; lantern arcana at your character level, with no spellcasting needed; favored enemy stacks with ranger levels; cold iron and good-aligned attacks; fade from sight and dimension door at higher levels.'),
    ('Weaknesses', 'Lantern arcana needs Intelligence (14 for the 7th-level set); favored enemy list is short; superior discernment\'s feats are minor; ranger spells stall ten levels.'),
]
BOTTOM = ('A strong pick for an elven ranger archer: enter at 6th, keep full BAB, add [[Favored Enemy]] on top of the ranger\'s, and use '
          'lantern arcana for see invisibility, dispel magic and freedom of movement. Keep Intelligence at 14 for the top set.')

HOW = {
    'Alignment': 'Any good.',
    'Base Attack Bonus': '+5: 5th level for a full-BAB class, 7th for a 3/4 BAB class.',
    'Skills': 'Knowledge (dungeoneering) 5, Knowledge (nature) 2 and Survival 5 ranks: 5th level at the earliest. Also proficient with the longbow (or composite longbow) and one martial melee weapon.',
}
ENTRY = dict(bab=5, ranks={'Knowledge (dungeoneering)': 5, 'Knowledge (nature)': 2, 'Survival': 5},
             other=['any good alignment', 'longbow and martial melee proficiency'])

ROUTES = [
    dict(name='Ranger 5', how='BAB +5; all three skills are class skills; favored enemy stacks; spells stall.', sequence=[['Ranger', 5]]),
    dict(name='Slayer 5', how='BAB +5; Knowledge (dungeoneering) and Survival are class skills; studied target and sneak attack stall.', sequence=[['Slayer', 5]]),
    dict(name='Fighter 5', how='BAB +5 and bonus feats; Knowledge (nature) is cross-class.', sequence=[['Fighter', 5]]),
    dict(name='Hunter 7', how='BAB +5 at 7th; every skill is a class skill, but the animal companion and spells stall.', sequence=[['Hunter', 7]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. Lantern arcana (not in the reference feature list, so not rated here) gives '
                  'spell-like abilities at your character level, saves 10 + spell level + Int, needing Int 10 + spell level: dancing lights, '
                  'light and spark at will; then at 1st, 3rd, 5th and 7th a set of three, once a day and one more use every 2 levels. '
                  'd10, full BAB, good Fortitude and Reflex, 4 + Int skills.')
FEATURES = '''
4 | Favored Enemy | At 2nd, favored enemy from a short list (aberration, animal, fey, humanoid (elf), outsider (evil), plant); stacks with other classes\' favored enemy; a second one and +2 at 8th. | db=Favored Enemy (Ex)
4 | Fade from Sight | At 7th, class level rounds a day, a swift action lets you use Stealth while observed and with nothing to hide behind. | db=Fade from Sight (Su)
3 | Hidden Name 118 Alignment | At 9th, 1/day teleport to a studied elf gate (as word of recall, yourself and 50 lbs.), and dimension door 50 ft. twice a day as a swift action. | db=Hidden Name 118 Alignment (Su)
3 | Bringer of Brightness | At 10th, holy aura on yourself once a day. | db=Bringer of Brightness (Sp)
3 | Celestial Weaponry | At 6th, your attacks count as good-aligned against damage reduction. | db=Celestial Weaponry (Su)
3 | Bitter Armament | At 2nd, metal weapons and fired ammunition count as cold iron against damage reduction. | db=Bitter Armament (Su)
2 | Unbounded Stride | At 4th, class level rounds a day, a swift action makes you immune to effects that impede movement, magical ones included. | db=Unbounded Stride (Su)
2 | Proven Weapon Familiarity | At 5th, +1 attack and damage with longbows, shortbows, longswords, rapiers, short swords and elven weapons. | db=Proven Weapon Familiarity (Ex)
2 | Luminous Potency | + class level on caster level checks against spell resistance with any of your spells or lantern arcana. | db=Luminous Potency (Su)
1 | Superior Discernment | At 3rd, Eagle Eyes, Elven Accuracy or Sharp Senses as a bonus feat, ignoring prerequisites. | db=Superior Discernment (Ex)
'''

FEEDERS = '''
5 | Ranger | All three skills fit, favored enemy stacks, and an archery style suits the bow familiarity.
3 | Slayer | Full BAB and the skills fit; studied target and sneak attack stall.
3 | Fighter | Full BAB and bonus feats; Knowledge (nature) is cross-class; weapon training stalls.
2 | Hunter | Skills fit, but entry waits until 8th and the companion and spells stall.
'''

PATH_ROUTE = 'Ranger 5'
PATH = dict(
    name='Elven lamplighter', rating=4, tags=['ranged', 'utility'],
    pitch='An elf ranger 5 with a longbow who enters at 6th, takes all ten Hidden Lantern Bearer levels for favored enemy and lantern arcana, and finishes as a ranger.',
    online='Online at 6th (faerie fire); favored enemy at 7th; see invisibility at 8th; dispel magic at 10th; fade from sight and freedom of movement at 12th; holy aura at 15th.',
    round='Full attack with Rapid Shot and Manyshot against your favored enemy; faerie fire or see invisibility on hidden foes; dispel magic on enemy buffs.',
    build=[('Race', 'Elf: elven weapon familiarity and +2 Int for lantern arcana.'),
           ('Scores', 'Str 14, Dex 18 (16 + 2), Con 12 (14 - 2), Int 14 (12 + 2), Wis 14, Cha 8.'),
           ('Classes', 'Ranger 5, Hidden Lantern Bearer 10, ranger 5.'),
           ('Alignment', 'Any good.')],
    sequence=[['Ranger', 5], ['Hidden Lantern Bearer', 10], ['Ranger', 5]],
    multiclass='Ranger to 5, all ten Hidden Lantern Bearer levels, then ranger.',
    levels=[
        (1, 'Ranger 1: Point-Blank Shot. Favored enemy.'),
        (2, 'Ranger 2: Precise Shot (bonus) from combat style.'),
        (3, 'Ranger 3: Rapid Shot. Endurance (bonus).'),
        (5, 'Ranger 5: Deadly Aim. BAB +5; 5 ranks each in Knowledge (dungeoneering) and Survival, 2 in Knowledge (nature).'),
        (6, 'Hidden Lantern Bearer 1: lantern arcana, luminous potency.'),
        (7, 'Hidden Lantern Bearer 2: Manyshot. Favored enemy, bitter armament.'),
        (8, 'Hidden Lantern Bearer 3: Elven Accuracy (bonus) from superior discernment.'),
        (9, 'Hidden Lantern Bearer 4: Clustered Shots. Unbounded stride.'),
        (10, 'Hidden Lantern Bearer 5: proven weapon familiarity.'),
        (11, 'Hidden Lantern Bearer 6: Improved Critical (longbow). Celestial weaponry.'),
        (12, 'Hidden Lantern Bearer 7: fade from sight.'),
        (13, 'Hidden Lantern Bearer 8: Weapon Focus (longbow). Second favored enemy.'),
        (14, 'Hidden Lantern Bearer 9: aiudara alignment.'),
        (15, 'Hidden Lantern Bearer 10: Toughness. Bringer of brightness.'),
        (16, 'Ranger 6: Improved Precise Shot (bonus) from combat style.'),
        (17, 'Ranger 7: Iron Will.'),
        (19, 'Ranger 9: Lightning Reflexes.'),
        (20, 'Ranger 10: Pinpoint Targeting (bonus) from combat style.'),
    ],
    items=[('+1 composite longbow (Str 14)', 'Familiarity and Strength damage.'),
           ('Belt of incredible dexterity', 'Attack, AC and Reflex.'),
           ('Headband of vast intelligence', 'Lantern arcana DCs and the Int floor.')],
    weak=['Ranger spells and hunter\'s bond progress stall for ten levels.',
          'Lantern arcana DCs use Intelligence, a secondary score here.',
          'Favored enemy list is short.'],
    eitr='Under EitR, Deadly Aim is removed (Risky Strike covers ranged attacks), Point-Blank Shot needs Precise Shot (swap the 1st- and 2nd-level picks), and Weapon Focus and Improved Critical cover all bows.',
    ask=[1],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry, and no class feature names a changed feat. In the sample build, '
              'the archery feats change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('stack', 'How favored enemy stacks',
     'The class says its levels stack with other classes that grant favored enemy, but not how (bonus, extra picks, or both). Agree with your GM how a ranger\'s favored enemy and this one combine.'),
]
TRAPS = [
    ['Lantern arcana needs a spellcasting class', 'No; it is a spell-like ability at your character level, but you need Int 10 + the spell\'s level.'],
    ['Bitter armament works with any weapon', 'Only metal weapons and their fired ammunition.'],
    ['Fade from sight lasts all day', 'Class level rounds a day, each started with a swift action.'],
    ['Hidden Name 118 alignment takes allies along', 'Only yourself and 50 pounds of objects.'],
]
