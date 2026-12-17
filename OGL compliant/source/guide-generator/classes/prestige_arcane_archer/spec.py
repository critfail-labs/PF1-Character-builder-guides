"""Arcane Archer: content. Rules from classes/prestige.md (builder-ref text, CRB pg. 374)."""

NAME, PACKAGE, VERSION, MOTIF = 'Arcane Archer', 'prestige_arcane_archer', '1.2', 'sword'
PREVIOUS = '1.1 (rules review: the sample build now takes its bloodrager bloodline feats at bloodrager 6 and 9)'
TAGLINE = 'a short guide to the arcane archer prestige class, the bow-and-spell specialist, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The arcane archer is a full-BAB archer whose arrows become magic on their own and who can deliver area spells down the length of a bow shot. '
        'It keeps seven of ten caster levels, so it suits an archer who wants some spells far more than a caster who wants a bow.')

GLANCE = [
    ('Role', 'Archer first: free magic arrows (+1, then elemental, distance, burst and aligned qualities), arrows that ignore cover, and once a day an arrow at every foe in range.'),
    ('Best way in', 'Bloodrager 6 (enter at 7th): full BAB, arcane spells from 4th and three feat slots. A fighter 6 / wizard 1 or a magus or bard 8 works one or two levels later.'),
    ('Strengths', 'Full BAB, d10, light and medium armor and all martial weapons; Enhance Arrows saves a great deal of gold; Imbue Arrow puts a fireball 1,000 feet away.'),
    ('Weaknesses', 'Three dead casting levels (1st, 5th, 9th); seeker and phase arrows are standard actions, so they cost your full attack; few new feats.'),
]
BOTTOM = ('A solid choice for an archer with a few arcane spells, best from the bloodrager. Do not take it to make a wizard shoot arrows: the casting loss is too large. '
          'Count the gold you save on arrow qualities ([[Enhance Arrows]]): that is the class\'s real value.')

HOW = {
    'Base Attack Bonus': 'Full-BAB classes reach +6 at 6th; a 3/4-BAB class (magus, bard) at 8th.',
    'Feats': 'Three feats: Point-Blank Shot, then Precise Shot, and Weapon Focus with a longbow or shortbow. Any archer has them by 5th.',
    'Spells': 'Any arcane 1st-level spell: wizard, sorcerer, witch, arcanist, magus or bard 1, or bloodrager 4.',
}
ENTRY = dict(bab=6, feats=['Point-Blank Shot', 'Precise Shot', 'Weapon Focus'], spell={'arcane': 1})

ROUTES = [
    dict(name='Bloodrager 6', how='Full BAB and arcane spells from 4th, with no dip at all. Bloodrager spells (to 4th level) advance with the class.',
         sequence=[['Bloodrager', 6]]),
    dict(name='Fighter 6 / Wizard 1', how='Six fighter levels for feats and Weapon Training, one wizard level for 1st-level spells. Casting stays tiny.',
         sequence=[['Fighter', 6], ['Wizard', 1]]),
    dict(name='Fighter 5 / Sorcerer 2', how='The same timing with a spontaneous caster: BAB +6 at 7th, so enter at 8th.',
         sequence=[['Fighter', 5], ['Sorcerer', 2]]),
    dict(name='Magus 8', how='BAB +6 at 8th. Keeps magus casting (to 6th level) advancing, but loses magus arcana and spell combat progress.',
         sequence=[['Magus', 8]]),
    dict(name='Bard 8', how='As the magus: 3/4 BAB, so +6 at 8th. Bardic performance stops improving.',
         sequence=[['Bard', 8]]),
]

FEATURES_INTRO = ('Proficient with all simple and martial weapons, light and medium armor, and shields. Spellcasting advances at 2nd to 4th, 6th to 8th and 10th '
                  '(seven of ten levels).')
FEATURES = '''
5 | Enhance Arrows | Nonmagical arrows you fire become +1 at 1st; at 3rd they gain flaming, frost or shock; distance at 5th; flaming burst, icy burst or shocking burst at 7th (replacing the 3rd-level quality); anarchic, axiomatic, holy or unholy at 9th (not opposed to your alignment). Choose daily. A magic bow's bonuses still apply, but only the larger enhancement bonus counts. | db=Enhance Arrows (Su)
4 | Imbue Arrow | At 2nd, place an area spell on an arrow: the area centers where the arrow lands, at the bow's range. Normal casting time; if the arrow misses, the spell is wasted. Fireball at bow range is the classic use. | db=Imbue Arrow (Su)
3 | Hail of Arrows | At 8th, once a day in place of your attacks, one arrow at every target in range, up to one per arcane archer level, each at your full attack bonus. | db=Hail of Arrows (Su)
2 | Seeker Arrow | At 4th, a standard action shot that travels around corners to a known target, ignoring cover and concealment. 1/day, up to 4/day at 10th. A standard action, so no full attack. | db=Seeker Arrow (Su)
2 | Phase Arrow | At 6th, a standard action shot through nonmagical walls; ignores cover, concealment, armor and shield bonuses. 1/day, up to 3/day at 10th. | db=Phase Arrow (Su)
3 | Arrow of Death | At 10th, a slaying arrow made in a day: if it damages, Fortitude save (DC 20 + Cha modifier) or die. One at a time, lasts a year, works only for you. | db=Arrow of Death (Su)
'''

FEEDERS = '''
4 | Bloodrager | The fastest entry (7th), full BAB, d10, and spells that the arcane archer keeps advancing. Rage and archery share Str on a composite bow.
3 | Fighter | Six levels of bonus feats and Weapon Training before you enter; pair with one wizard or sorcerer level. Strong archer, tiny casting.
3 | Magus | Keeps 6th-level casting moving but trades away magus arcana; enters at 9th.
3 | Ranger | Ranger 6 plus one arcane level works like the fighter route, with combat style feats free of prerequisites.
2 | Wizard | Only as the one-level casting dip. A wizard who wants to shoot should stay a wizard.
2 | Sorcerer | As the wizard: a one- or two-level dip at most.
2 | Bard | Enters at 9th; inspire courage stops improving, which costs the party more than you gain.
'''

PATH_ROUTE = 'Bloodrager 6'
PATH = dict(
    name='Bloodrager arcane archer', rating=3, tags=['ranged'],
    pitch='A human bloodrager 6 who enters at 7th and spends the rest of the career raining enchanted arrows, with bloodrager spells for buffs.',
    online='Online at 5th (Rapid Shot); enters at 7th; Enhance Arrows bursts at 13th; hail of arrows at 14th.',
    round='Full attack with Rapid Shot and Manyshot. A standard-action seeker or phase arrow only when a foe hides behind cover or a wall. '
          'An imbued area spell when a group is out of reach.',
    build=[('Race', 'Human: a bonus feat and +2 Dex.'),
           ('Scores', 'Str 14, Dex 18 (16 + 2), Con 14, Int 10, Wis 10, Cha 14.'),
           ('Classes', 'Bloodrager 6, arcane archer 10, bloodrager 4. Arcane caster level 14 at 20th.'),
           ('Bloodline', 'Arcane or draconic for useful bloodline spells; pick by your table\'s foes.'),
           ('Bow', 'A composite longbow with a Strength rating equal to your Str modifier.')],
    sequence=[['Bloodrager', 6], ['Arcane Archer', 10], ['Bloodrager', 4]],
    multiclass='Bloodrager to 6, all ten arcane archer levels, then bloodrager again.',
    levels=[
        (1, 'Bloodrager 1: Point-Blank Shot, Precise Shot (human).'),
        (3, 'Bloodrager 3: Weapon Focus (longbow).'),
        (5, 'Bloodrager 5: Rapid Shot.'),
        (6, 'Bloodrager 6: Improved Initiative (bonus) from bloodline.'),
        (7, 'Arcane archer 1: Deadly Aim. Arrows become +1.'),
        (8, 'Arcane archer 2: imbue arrow.'),
        (9, 'Arcane archer 3: Manyshot. Flaming, frost or shock arrows.'),
        (11, 'Arcane archer 5: Clustered Shots. Distance arrows.'),
        (13, 'Arcane archer 7: Improved Precise Shot. Burst arrows.'),
        (14, 'Arcane archer 8: hail of arrows.'),
        (15, 'Arcane archer 9: Improved Critical (longbow). Aligned arrows.'),
        (16, 'Arcane archer 10: arrow of death.'),
        (17, 'Bloodrager 7: Iron Will.'),
        (19, 'Bloodrager 9: Pinpoint Targeting; Blind-Fight (bonus) from bloodline.'),
    ],
    items=[('Adaptive composite longbow', 'Its Strength rating matches you as your Str changes.'),
           ('Efficient quiver', 'Holds many arrows, including your one arrow of death.'),
           ('Belt of incredible dexterity', 'Attack, damage with Deadly Aim, AC and Reflex.')],
    weak=['Bloodrager spells stop at 4th level, and the arcane archer adds only seven caster levels.',
          'Few feats: the bloodrager has no bonus combat feats, and the arcane archer none at all.',
          'Seeker and phase arrows replace your full attack: use them only when a normal shot cannot hit.'],
    eitr='Deadly Aim is removed (Risky Strike is free and works with bows): spend that feat elsewhere. Precise Shot has no prerequisite and Point-Blank Shot '
         'needs it, so take them in that order. Weapon Focus covers every bow.',
)

EITR_INTRO = ('EitR changes the order of the archery feats, not whether you qualify: all three requirements still exist, and Weapon Focus now covers '
              'the whole bows group, so it meets "longbow or shortbow" for both.')
EITR_EXTRA = [
    ['Deadly Aim', 'Removed; Risky Strike is free at BAB +1 and applies to ranged attacks.', 'The sample build gets a free feat at 7th.', 'App. I, II'],
]
EITR_NOT = ['Enhance Arrows, Imbue Arrow and the other class features', 'Spellcasting advance']

ASK = []
TRAPS = [
    ['Enhance Arrows stacks with a magic bow', 'Only the larger enhancement bonus applies; the bow\'s special qualities still work, and duplicate qualities do not stack.'],
    ['Seeker and phase arrows work in a full attack', 'Each is a standard action: one arrow that turn.'],
    ['Imbue Arrow casts the spell for free', 'You still cast the spell with its normal casting time and slot; the arrow carries it. A miss wastes the spell.'],
    ['Every level adds a caster level', '1st, 5th and 9th do not: seven of ten.'],
    ['Arrow of death is an attack you use daily', 'It takes a day to make one arrow, and you can have only one at a time.'],
]
