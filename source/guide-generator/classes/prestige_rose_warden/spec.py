"""Rose Warden: content. Rules from builder-ref text (Paths of the Righteous pg. 20)."""

NAME, PACKAGE, VERSION, MOTIF = 'Rose Warden', 'prestige_rose_warden', '1.0', 'sword'
TAGLINE = 'a short guide to the Rose Warden prestige class, Hidden Uprising Goddess\'s urban insurgent, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Rose Warden is a d8, 3/4 BAB urban insurgent with good Reflex and 4 + Int skills. It keeps pace with a rogue: sneak attack '
        'rises to +5d6, and an insurgent technique every odd level can be a rogue talent (advanced talents from 5th), with warden levels '
        'stacking with rogue levels for talents. On top it adds bonuses in cities, against charm, compulsion and fear, and to hide your identity; '
        'freedom of movement rounds; Stealth while observed; and at 10th smite tyranny, extra sneak attack damage that staggers lawful or evil '
        'foes. Entry needs a chaotic good worshipper of Hidden Uprising Goddess with Iron Will and 5 ranks in Disguise and Stealth.')

GLANCE = [
    ('Role', 'Chaotic good rogue or similar skirmisher who fights tyranny in cities.'),
    ('Best way in', 'Rogue 5 (enter at 6th): both skills are class skills and talents keep coming.'),
    ('Strengths', 'Sneak attack to +5d6 and a talent every other level, as a rogue would; street sentinel and obfuscate in cities; freedom of movement rounds; smite tyranny staggers.'),
    ('Weaknesses', 'Many features work only in urban areas; chaotic good worshippers of Hidden Uprising Goddess only; 3/4 BAB; no trapfinding or rogue skill rank boost.'),
]
BOTTOM = ('A strong pick for a chaotic good rogue of Hidden Uprising Goddess in an urban campaign: enter at 6th and lose almost nothing, since '
          '[[Sneak Attack]] and [[Insurgent Technique|talents]] keep pace, and gain [[Obfuscate]] and [[Smite Tyranny]].')

HOW = {
    'Alignment': 'Chaotic good only.',
    'Deity': 'Worship Hidden Uprising Goddess ({{label:ask}} #{faith}).',
    'Skills': 'Disguise 5 ranks and Stealth 5 ranks: 5th level at the earliest.',
    'Feats': 'Iron Will: one feat.',
}
ENTRY = dict(ranks={'Disguise': 5, 'Stealth': 5}, feats=['Iron Will'],
             other=['chaotic good alignment', 'worship Hidden Uprising Goddess'])

ROUTES = [
    dict(name='Rogue 5', how='Both skills are class skills; rogue talents stack with warden levels.', sequence=[['Rogue', 5]]),
    dict(name='Slayer 5', how='Both skills are class skills; sneak attack stacks; studied target stalls.', sequence=[['Slayer', 5]]),
    dict(name='Bard 5', how='Both skills are class skills; bard casting and performance stall.', sequence=[['Bard', 5]]),
    dict(name='Vigilante 5', how='Both skills are class skills; social talents and vigilante talents stall.', sequence=[['Vigilante', 5]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. No spellcasting. Insurgent technique DCs are 10 + class level + Int modifier. '
                  'd8, 3/4 BAB, good Reflex, 4 + Int skills.')
FEATURES = '''
4 | Sneak Attack | +1d6 at 2nd, rising by 1d6 every two levels to +5d6 at 10th; stacks with sneak attack from other classes. | db=Sneak Attack (Ex)
4 | Insurgent Technique | At 1st, 3rd, 5th, 7th and 9th: a rogue talent (levels stack with rogue levels), chaos hammer or holy smite once a day, or holy thorns (good-aligned weapon that staggers). | db=Insurgent Technique
4 | Obfuscate | At 7th, use Stealth while observed; in a city, hide in the open with nothing to hide behind. | db=Obfuscate (Su)
3 | Advanced Insurgent Technique | From 5th, in place of a technique: an advanced rogue talent, a daily dimension door between narrow spaces, sneak attack against larger foes, or a wall of roses. | db=Advanced Insurgent Technique
3 | Smite Tyranny | At 10th, 3 + Cha times a day, sneak attack against a lawful or evil target adds 2 damage per die and staggers (Fort DC 20 + Cha). | db=Smite Tyranny (Su)
3 | Street Sentinel | In urban areas, +2 on initiative, Knowledge (local), Perception, Stealth and Survival, and no trail; +4 at 6th. | db=Street Sentinel (Ex)
3 | Insurrectionist | At 4th, freedom of movement for rounds a day equal to class level, and once a day for all allies within 30 ft. | db=Insurrectionist (Su)
2 | Liberated Mind | +2 on saves against charm, compulsion and fear; +4 at 5th. | db=Liberated Mind (Su)
2 | Rallying Courage | At 8th, immune to fear; once a day, let a frightened ally save again. | db=Rallying Courage (Su)
2 | Cunning Disarm | At 3rd, disarm with Sleight of Hand, without provoking. | db=Cunning Disarm (Ex)
2 | Anonymity | + class level on Bluff and Disguise checks to hide your identity. | db=Anonymity (Ex)
1 | Voice of the Masses | At 2nd, crowds do not slow you, and + class level to influence crowds. | db=Voice of the Masses (Ex)
'''

FEEDERS = '''
5 | Rogue | Talents and sneak attack keep pace with a rogue; both skills fit.
3 | Slayer | Sneak attack stacks and both skills fit; full BAB and studied target stall.
3 | Vigilante | Both skills fit and the urban theme matches; vigilante talents stall.
2 | Bard | Both skills fit, but casting and performance stall for ten levels.
'''

PATH_ROUTE = 'Rogue 5'
PATH = dict(
    name='Thorn of the streets', rating=4, tags=['melee', 'skills', 'striker'],
    pitch='A human rogue 5 with a rapier who enters at 6th, takes all ten warden levels, and finishes as a rogue.',
    online='Online at 6th (street sentinel, holy thorns); sneak attack keeps rising from 7th; insurrectionist at 9th; obfuscate at 12th; smite tyranny at 15th.',
    round='Hide in the crowd, then flank or strike from Stealth for sneak attack; holy thorns against lawful or evil foes; smite tyranny from 15th.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 12, Wis 13, Cha 14.'),
           ('Classes', 'Rogue 5, Rose Warden 10, rogue 5.'),
           ('Alignment', 'Chaotic good, worshipping Hidden Uprising Goddess.')],
    sequence=[['Rogue', 5], ['Rose Warden', 10], ['Rogue', 5]],
    multiclass='Rogue to 5, all ten warden levels, then rogue.',
    levels=[
        (1, 'Rogue 1: Iron Will, Weapon Finesse (human).'),
        (2, 'Rogue 2: Weapon Focus (rapier) (bonus) from combat trick (talent).'),
        (3, 'Rogue 3: Improved Initiative.'),
        (4, 'Rogue 4: fast stealth (talent).'),
        (5, 'Rogue 5: Dodge. 5 ranks each in Disguise and Stealth.'),
        (6, 'Warden 1: anonymity, holy thorns (technique), liberated mind, street sentinel.'),
        (7, 'Warden 2: Mobility. Sneak attack +1d6, voice of the masses.'),
        (8, 'Warden 3: cunning disarm; surprise attack (talent) as a technique.'),
        (9, 'Warden 4: Spring Attack. Insurrectionist, sneak attack +2d6.'),
        (10, 'Warden 5: alleyport (advanced technique), liberated mind +4.'),
        (11, 'Warden 6: Toughness. Sneak attack +3d6, street sentinel +4.'),
        (12, 'Warden 7: small but fierce (advanced technique), obfuscate.'),
        (13, 'Warden 8: Improved Critical (rapier). Rallying courage, sneak attack +4d6.'),
        (14, 'Warden 9: wall of roses (advanced technique).'),
        (15, 'Warden 10: Critical Focus. Smite tyranny, sneak attack +5d6.'),
        (17, 'Rogue 7: Great Fortitude.'),
        (19, 'Rogue 9: Bleeding Critical.'),
    ],
    items=[('+1 rapier', 'Sneak attack, Weapon Focus and Improved Critical all use it.'),
           ('Belt of incredible dexterity', 'Attack, AC, Reflex and Stealth.'),
           ('Cloak of elvenkind', 'Stealth.')],
    weak=['Several features need a city.',
          'Smite tyranny only works on lawful or evil targets.',
          '3/4 BAB and d8.'],
    eitr='Under EitR, Weapon Finesse is removed (Dex to hit with light and agile weapons is free), so the 1st-level pick goes elsewhere; Dodge includes Mobility, so the 7th-level pick is free; Spring Attack needs only Dex 13, Dodge and BAB +4; Weapon Focus and Improved Critical cover the light blades group.',
    ask=[1, 2],
)

EITR_INTRO = ('The one entry feat, Iron Will, is unchanged by EitR, so entry is the same. In the sample build, the finesse and mobility feats change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('faith', 'Worshipping Hidden Uprising Goddess',
     'Entry needs a chaotic good worshipper of Hidden Uprising Goddess. This guide does not describe Hidden Uprising Goddess; agree with your GM what the faith expects of you and what happens if you lose it.'),
    ('talents', 'Rogue talents from a technique',
     'A technique can be a rogue talent you qualify for, and warden levels stack with rogue levels for its level-based effects. Agree with your GM whether a non-rogue may take talents that build on rogue features, and which talent books are allowed.'),
]
TRAPS = [
    ['Obfuscate works anywhere with no cover', 'Stealth while observed works anywhere; hiding with nothing to hide behind needs an urban area.'],
    ['Street sentinel always applies', 'Only in urban areas.'],
    ['Smite tyranny works on any sneak attack', 'Only against lawful or evil targets, 3 + Cha times a day.'],
    ['Rose warden levels count as rogue levels for everything', 'Only for the level-based effects of rogue talents.'],
]
