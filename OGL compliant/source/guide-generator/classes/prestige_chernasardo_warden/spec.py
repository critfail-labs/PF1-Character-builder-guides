"""Hidden Name 195 Warden: content. Rules from classes/prestige.md (builder-ref text, MathFinder #116: Fangs of War)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Name 195 Warden', 'prestige_chernasardo_warden', '1.0', 'leaf'
TAGLINE = 'a short guide to the Hidden Name 195 Warden prestige class, the forest guerrilla of Hidden Forest Rebels, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Hidden Name 195 Warden is a forest guerrilla who keeps growing in her old class: every even level grants the class features of one more level '
        'of an aligned class, five in all. On top of that come forest spell-like abilities, hit-and-run tactics with some sneak attack, three bonus feats '
        'and, at 10th, a strike that makes unaware foes cower. Entry needs a witnessed victory over a much stronger evil foe, so it is a story reward first.')

GLANCE = [
    ('Role', 'Woodland skirmisher or archer who keeps half her old class\'s progression and adds tactics and spell-like abilities.'),
    ('Best way in', 'Ranger 5 (enter at 6th): BAB +5, and Stealth and Survival are class skills. A slayer 5 or fighter 5 also enters at 6th.'),
    ('Strengths', 'Five levels of your old class\'s features; 6 + Int skills; up to five spell-like abilities from entangle to freedom of movement; sneak attack +3d6, trick shots and two tactics at once; three bonus feats.'),
    ('Weaknesses', '3/4 BAB, so a ranger or fighter loses some attack bonus; entry needs a witnessed victory over an evil foe 5 CR above you; not lawful and not evil; some bonus feats need long prerequisite chains.'),
]
BOTTOM = ('A strong pick for a ranger or slayer in a forest or rebellion campaign, once the GM sets up the entry deed. Enter at 6th as a ranger 5, '
          'take [[Aligned Class]] as ranger, and use [[Guerrilla Tactics]] for sneak attack from cover.')

HOW = {
    'Alignment': 'Any nonevil and nonlawful.',
    'Base Attack Bonus': '+5: 5th level for a full-BAB class, 7th for a 3/4 BAB class.',
    'Skills': 'Stealth and Survival, 5 ranks each.',
    'Special': 'Defeat an evil foe of CR at least 5 above your character level, witnessed by a Hidden Name 195 Ranger: a story event your GM sets up ({{label:ask}} #{deed}).',
}
ENTRY = dict(bab=5, ranks={'Stealth': 5, 'Survival': 5},
             other=['nonevil, nonlawful alignment', 'a witnessed victory over an evil foe 5 CR higher'])

ROUTES = [
    dict(name='Ranger 5', how='BAB +5 at 5th; both skills are class skills; ranger is the natural aligned class. The standard route.', sequence=[['Ranger', 5]]),
    dict(name='Slayer 5', how='BAB +5 at 5th; both skills are class skills; studied target and talents keep growing through aligned class.', sequence=[['Slayer', 5]]),
    dict(name='Fighter 5', how='BAB +5 at 5th; Stealth is cross-class. Aligned class keeps bonus feats and weapon training coming.', sequence=[['Fighter', 5]]),
    dict(name='Rogue (Unchained) 7', how='BAB +5 at 7th; sneak attack and talents keep growing through aligned class.', sequence=[['Rogue (Unchained)', 7]]),
]

FEATURES_INTRO = ('Proficient with simple and martial weapons, light armor and bucklers. d8, 3/4 BAB, good Reflex and Will, 6 + Int skills. No spellcasting advance, '
                  'but aligned class may give one ({{label:ask}} #{aligned}).')
FEATURES = '''
5 | Aligned Class | At 2nd, 4th, 6th, 8th and 10th, the class features of one more level of a class you had before, but not its BAB, saves, hit dice or skill ranks. | db=Aligned Class (Ex)
4 | Guerrilla Tactics | At 3rd, one tactic at a time, switched as a swift action: sneak attack +1d6 (+3d6 at 9th), a free disarm, sunder or trip when you give up a flank bonus, sniping at -16 (later -8), or +4 Acrobatics and Climb in woods. | db=Guerrilla Tactics (Ex)
3 | Forest Magic | Spell-like abilities at your class level: one at 1st and one more every 2 levels, from alarm and entangle up to barkskin, lead blades, tree shape and freedom of movement, used up to five times a day. | db=Forest Magic (Sp)
3 | Bonus Feats | At 2nd, 5th and 8th, from a list including Spring Attack, Shot on the Run, Whirlwind Attack, Learn Ranger Trap, metamagic and teamwork feats; you must meet prerequisites. | db=Bonus Feats | eitr=2:Combat Expertise is removed and Spring Attack and Shot on the Run need Dodge (now with Mobility); fewer useful picks.
3 | Second Tactic | At 9th, two tactics at once, such as sneak attack and trick shot. | db=Second Tactic (Ex)
3 | Phantom Strike | At 10th, move freely through nonmagical difficult terrain and poor visibility; Int-modifier times a day, +2d6 precision damage or 2d6 rounds of cowering on an unaware foe. | db=Phantom Strike (Ex)
3 | Advanced Tactics | At 6th, a move and a standard action in the surprise round, or dirty tricks with a ranged weapon at -4 (-2 at 9th). | db=Advanced Tactics (Ex)
2 | Unchained Heart | +2 on Will saves against compulsions and mind-affecting effects (+4 at 7th); a success gives +1 attack against the source for 1d4 rounds. | db=Unchained Heart (Ex)
'''

FEEDERS = '''
5 | Ranger | Enters at 6th; aligned class brings favored enemies, combat style feats and spells (if your GM agrees) on schedule.
4 | Slayer | Enters at 6th; studied target and slayer talents stack with guerrilla sneak attack.
3 | Fighter | Enters at 6th; aligned class keeps bonus feats coming, but loses full BAB.
3 | Rogue (Unchained) | Enters at 8th; sneak attack stacks with guerrilla tactics.
2 | Hunter | Enters at 8th; aligned class keeps the companion growing, if spells count ({{label:ask}} #{aligned}).
'''

PATH_ROUTE = 'Ranger 5'
PATH = dict(
    name='Hidden Fang Wood sniper', rating=4, tags=['ranged', 'stealth'],
    pitch='A human archer ranger 5 who enters at 6th, keeps ranger features coming through aligned class, and snipes from cover with sneak attack.',
    online='Online at 6th (forest magic); first aligned ranger level at 7th; guerrilla tactics at 8th; trick shot at 11th; two tactics at 14th; phantom strike at 15th.',
    round='From cover, snipe with sneak attack; in the open, full attack with Rapid Shot and Manyshot.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 14, Dex 18 (16 + 2), Con 14, Int 12, Wis 13, Cha 10.'),
           ('Classes', 'Ranger 5, Hidden Name 195 Warden 10, ranger 5.'),
           ('Alignment', 'Chaotic good or neutral good; archery combat style; aligned class: ranger.')],
    sequence=[['Ranger', 5], ['Hidden Name 195 Warden', 10], ['Ranger', 5]],
    multiclass='Ranger to 5, all ten warden levels, then ranger.',
    levels=[
        (1, 'Ranger 1: Point-Blank Shot, Precise Shot (human). Favored enemy.'),
        (2, 'Ranger 2: Rapid Shot (combat style).'),
        (3, 'Ranger 3: Weapon Focus (longbow).'),
        (5, 'Ranger 5: Improved Initiative. BAB +5; 5 ranks each in Stealth and Survival.'),
        (6, 'Hidden Name 195 Warden 1: forest magic (longstrider), unchained heart.'),
        (7, 'Hidden Name 195 Warden 2: Toughness; Target of Opportunity (bonus). Aligned class: ranger 6 features, Manyshot (combat style).'),
        (8, 'Hidden Name 195 Warden 3: guerrilla tactics; forest magic (spider climb).'),
        (9, 'Hidden Name 195 Warden 4: Clustered Shots. Aligned class: ranger 7 features.'),
        (10, 'Hidden Name 195 Warden 5: Learn Ranger Trap (bonus); forest magic (barkskin).'),
        (11, 'Hidden Name 195 Warden 6: Iron Will. Advanced tactics; aligned class: ranger 8 features.'),
        (13, 'Hidden Name 195 Warden 8: Lightning Reflexes; Quick Trapper (bonus). Aligned class: ranger 9 features.'),
        (14, 'Hidden Name 195 Warden 9: second tactic; forest magic (freedom of movement).'),
        (15, 'Hidden Name 195 Warden 10: Great Fortitude. Phantom strike; aligned class: ranger 10 features.'),
        (17, 'Ranger 7: Skill Focus (Stealth).'),
        (19, 'Ranger 9: Improved Critical (longbow).'),
        (20, 'Ranger 10: further ranger features, as your GM rules for aligned class (Ask Your GM #2).'),
    ],
    items=[('Adaptive composite longbow', 'Adds your Strength to damage as it rises.'),
           ('Belt of incredible dexterity', 'Attacks, AC and Stealth.'),
           ('Cloak of elvenkind', 'Stealth for sniping.')],
    weak=['3/4 BAB for ten levels: BAB +17 at 20th, not +20.',
          'The entry deed depends on the campaign.',
          'Sniping penalties stay large until 9th.'],
    eitr='Under EitR, Precise Shot has no prerequisite and Point-Blank Shot and Rapid Shot need it; Weapon Focus and Improved Critical cover the bow group. The picks stay legal.',
    ask=[1, 2],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry. It changes the bonus feat list (Combat Expertise is removed, Dodge absorbs Mobility) and the sample\'s archery feats.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Most class features']

ASK = [
    ('deed', 'The entry deed',
     'Entry needs a victory over an evil foe of CR 5 above your level, witnessed by a Hidden Name 195 Ranger. Agree with your GM how and when the campaign offers it.'),
    ('aligned', 'What aligned class grants',
     'Aligned class gives "all the class features" of one more level. Agree whether that includes spellcasting, and what level your later levels in that class count as.'),
    ('order', 'Joining the Hidden Name 195 Rangers',
     'The class belongs to a specific group of freedom fighters. Agree how a character outside that region and campaign can join.'),
]
TRAPS = [
    ['Aligned class grants BAB and saves', 'Only class features; BAB, saves, hit dice and skill ranks come from the warden table.'],
    ['All tactics work at once', 'One tactic at a time until 9th, then two; switching is a swift action.'],
    ['Bonus feats ignore prerequisites', 'You must meet them.'],
    ['Phantom strike works on any foe', 'Only on foes unaware of you, and only Int-modifier times a day.'],
]
