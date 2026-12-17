"""Winter Witch: content. Rules from classes/prestige.md (builder-ref text, Hidden Middle Sea Magic, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Winter Witch', 'prestige_winter_witch', '1.1', 'book'
PREVIOUS = '1.0 (rules review: the sample build now lists the hexes at 16th, 18th and 20th, with a grand hex at 18th)'
TAGLINE = 'a short guide to the Winter Witch prestige class, the Hidden Winter Realm witch whose cold ignores resistance, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Winter Witch is a witch-only prestige class: it adds witch spellcasting at 9 of 10 levels, and its levels stack with witch '
        'levels for hexes, the familiar and major and grand hexes, so almost nothing stalls. It makes cold magic hard to resist: half cold '
        'resistance at 3rd, half the damage ignoring resistance and immunity at 8th, and +1 caster level on cold spells at 10th. It adds '
        'wall of ice, icy prison and freezing sphere to your list, and ice tools (freeze and thaw, sculpting, iceglide). Entry needs two '
        'skills, three cold spells (one of 3rd level), and the winter witch archetype\'s patron and ice magic.')

GLANCE = [
    ('Role', 'Cold-blasting, hexing witch who keeps nearly all witch progress.'),
    ('Best way in', 'Winter witch (witch archetype) 5 (enter at 6th): ice magic and 3rd-level spells at 5th.'),
    ('Strengths', 'Only the 1st level loses casting; hexes and the familiar keep growing; unearthly cold beats cold immunity; three strong arcane cold spells join your list.'),
    ('Weaknesses', 'Only for the winter witch archetype, which cannot cast fire spells; your first major hexes must be the three winter hexes; few cold spells on the witch list before 4th level.'),
]
BOTTOM = ('A strong pick for a winter witch: enter at 6th, lose one caster level, keep every hex, and make cold spells work against '
          'anything with [[Unnatural Cold]] and [[Unearthly Cold]]. There is little reason for a winter witch to stay a straight witch.')

HOW = {
    'Skills': 'Knowledge (arcana) and Spellcraft 5 ranks each: 5th level at the earliest. Both are witch class skills.',
    'Spells': 'Three different cold spells, one of 3rd level or higher: a witch 5 knowing frostbite, icicle dagger or snowball, and sleet storm or ice spears.',
    'Special': 'A patron and the ice magic class feature: the winter witch archetype for witches, from 1st level.',
}
ENTRY = dict(ranks={'Knowledge (arcana)': 5, 'Spellcraft': 5}, spell={'arcane': 3},
             features=[('Patron and ice magic (winter witch)', {'Witch': 1})],
             other=['three cold spells, one of 3rd level or higher'])

ROUTES = [
    dict(name='Winter witch 5', how='The archetype gives ice magic and the patron; 3rd-level spells at 5th; cold flesh replaces the 4th-level hex.', sequence=[['Witch', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. Spells: +1 level of witch at 9 of 10 levels (not 1st), with patron spells. d6, 1/2 BAB, good Will, 2 + Int skills.')
FEATURES = '''
5 | Winter Witchcraft | Class levels stack with witch levels for new hexes, hex effects, the familiar, and major and grand hexes. | db=Winter Witchcraft
4 | Unearthly Cold | At 8th, half the cold damage of your spells and abilities ignores cold resistance and immunity. | db=Unearthly Cold (Su)
3 | Unnatural Cold | At 3rd, targets count as having half their cold resistance against your cold damage. | db=Unnatural Cold (Su)
3 | Inexorable Cold | At 10th, +1 caster level with cold spells, +1 on caster level checks with them, and +1 to the DC to dispel them. | db=Inexorable Cold (Su)
3 | Hyperboreal Patronage | Wall of ice at 3rd, icy prison at 5th and freezing sphere at 7th join your spell list (not learned free). | db=Hyperboreal Patronage
2 | Winter Hex | From 5th, your major hexes must be ice tomb, hoarfrost and numbing chill (a swift-action Dex damage and stagger rider on cold spells) until you have all three. | db=Winter Hex
2 | Sculpt Ice and Snow | At 4th, stone shape for ice and snow, half class level times a day; fabricate with ice at 7th. | db=Sculpt Ice and Snow (Sp)
2 | Iceglide | At 10th, move through ice and snow at your land speed for 10 minutes a day. | db=Iceglide (Su)
1 | Blizzard Sight | At 6th, see normally in rain, fog, snow and blizzards. | db=Blizzard Sight (Su)
1 | Freeze and Thaw | At 2nd, melt or freeze small amounts of water with a touch. | db=Freeze and Thaw (Su)
'''

FEEDERS = '''
5 | Witch | The winter witch archetype is the only way in, and almost nothing stalls.
'''

PATH_ROUTE = 'Winter witch 5'
PATH = dict(
    name='Daughter of the long winter', rating=4, tags=['blasting', 'control'],
    pitch='A human winter witch 5 who enters at 6th, keeps every hex, blasts with cold that ignores resistance, and finishes as a witch.',
    online='Online at 6th (hexes keep coming); unnatural cold at 8th; wall of ice on the list at 8th; ice tomb at 10th; unearthly cold at 13th; inexorable cold at 15th.',
    round='Open with a hex (slumber or misfortune) or a cold area spell; add numbing chill to a cold spell to stagger a key foe; use ice walls to split the fight.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 18 (16 + 2), Wis 12, Cha 14.'),
           ('Classes', 'Witch (winter witch) 5, Winter Witch 10, witch 5.'),
           ('Alignment', 'Any.')],
    sequence=[['Witch', 5], ['Winter Witch', 10], ['Witch', 5]],
    multiclass='Winter witch to 5, all ten prestige levels, then witch.',
    levels=[
        (1, 'Witch 1: Spell Focus (evocation), Improved Initiative (human). Slumber (hex).'),
        (2, 'Witch 2: misfortune (hex).'),
        (3, 'Witch 3: Extra Hex. Evil eye (hex).'),
        (5, 'Witch 5: Spell Penetration. 3rd-level spells (sleet storm or ice spears); 5 ranks in Knowledge (arcana) and Spellcraft.'),
        (6, 'Winter Witch 1: hyperboreal patronage, winter witchcraft; frostfoot (hex).'),
        (7, 'Winter Witch 2: Extend Spell. Freeze and thaw.'),
        (8, 'Winter Witch 3: unnatural cold; frozen caress (hex).'),
        (9, 'Winter Witch 4: Quicken Spell. Sculpt ice and snow.'),
        (10, 'Winter Witch 5: ice tomb (hex).'),
        (11, 'Winter Witch 6: Greater Spell Penetration. Blizzard sight.'),
        (12, 'Winter Witch 7: hoarfrost (hex).'),
        (13, 'Winter Witch 8: Toughness. Unearthly cold.'),
        (14, 'Winter Witch 9: numbing chill (hex).'),
        (15, 'Winter Witch 10: Iron Will. Iceglide, inexorable cold.'),
        (16, 'Witch 6: major hex: retribution (hex).'),
        (17, 'Witch 7: Combat Casting.'),
        (18, 'Witch 8: grand hex: eternal slumber (hex).'),
        (19, 'Witch 9: Maximize Spell.'),
        (20, 'Witch 10: major hex: waxen image (hex). Witch caster level 19; 9th-level spells.'),
    ],
    items=[('Headband of vast intelligence', 'Spells, hex DCs and skill points.'),
           ('Rod of extend metamagic', 'Longer walls and buffs without higher slots.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Only the winter witch archetype qualifies, and it can never cast fire spells.',
          'The first three major hexes are chosen for you.',
          'Ice and snow features do little outside cold climates.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('No entry requirement is a feat, so EitR does not change entry. Nothing in the sample build depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('hexes', 'Hexes from Ultimate Magic',
     'Ice tomb, hoarfrost and several winter witch hexes come from Ultimate Magic and are not fully in the reference files. Agree with your GM how they work, and whether hoarfrost counts as a major hex for winter hex.'),
    ('cold', 'Which spells count as cold spells?',
     'Entry needs three spells with the cold descriptor. Agree whether a spell made cold by the frozen caress hex, or a cantrip such as ray of frost, counts.'),
]
TRAPS = [
    ['Hyperboreal patronage teaches the spells', 'It only adds them to your list; you still learn them from your patron or familiar as normal.'],
    ['Unearthly cold ignores all resistance', 'Only half the cold damage ignores resistance and immunity.'],
    ['Winter witchcraft adds casting levels', 'It stacks levels for hexes and the familiar; casting comes from the spells per day column (not at 1st).'],
    ['Any witch can enter', 'Only one with a patron and the ice magic feature of the winter witch archetype.'],
]
