"""Hidden Golden Legionnaire: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Golden Legionnaire', 'prestige_golden_legionnaire', '1.2', 'shield'
PREVIOUS = '1.1 (second rules pass: Dex 13 by 7th for Dodge in the Legion shield path)'
TAGLINE = 'a short guide to the Hidden Golden Legionnaire prestige class, the shield of the Hidden Eagle Order, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden Golden Legionnaire is a full-BAB, d10 bodyguard. A move-action command gives you and the allies who follow it +1 (later +2) '
        'on attacks, damage, saves and AC; four free guardian feats (Stand Still, Bodyguard, In Harm\'s Way, Swift Aid) arrive without '
        'prerequisites; and its later features punish foes who step away, move in or hit the ally beside you. Entry needs a good '
        'alignment, BAB +5, heavy armor and an invitation from a senior Hidden Eagle Order knight.')

GLANCE = [
    ('Role', 'Front-line defender who protects and commands the party.'),
    ('Best way in', 'Cavalier 5 (enter at 6th): BAB +5, heavy armor, and Diplomacy and Intimidate as class skills.'),
    ('Strengths', 'Full BAB and d10; a party-wide +1 or +2 to attacks, damage, saves and AC; four guardian feats free; foes who 5-foot step away or move in provoke attacks; a daily reroll at 10th.'),
    ('Weaknesses', 'Good alignment and an invitation; only 2 + Int skills; no spellcasting; the guardian feats need Combat Reflexes and a high Dexterity to shine.'),
]
BOTTOM = ('A solid choice for a cavalier or fighter who wants to protect the party. Enter at 6th as a cavalier 5, give orders every round, '
          'and let the free [[Legion Feats]] and [[Hold the Line]] lock foes in place.')

HOW = {
    'Alignment': 'Any good.',
    'Base Attack Bonus': '+5: fighter, cavalier or paladin 5.',
    'Skills': 'Diplomacy 5 and Intimidate 5 ranks: 5th level at the earliest.',
    'Armor Proficiency': 'Proficient with heavy armor: fighter, cavalier, paladin, samurai or warpriest 1, or the Heavy Armor Proficiency feat.',
    'Special': 'A senior Hidden Eagle Order knight must invite you into the organization ({{label:ask}} #{invite}).',
}
ENTRY = dict(bab=5, ranks={'Diplomacy': 5, 'Intimidate': 5},
             features=[('Heavy armor proficiency', {'Fighter': 1, 'Cavalier': 1, 'Paladin': 1, 'Samurai': 1, 'Warpriest': 1})],
             other=['good alignment', 'invited by a senior Hidden Eagle Order knight'])

ROUTES = [
    dict(name='Cavalier 5', how='Diplomacy and Intimidate are class skills; tactician fits the commands.', sequence=[['Cavalier', 5]]),
    dict(name='Paladin 5', how='Diplomacy is a class skill, Intimidate is not; smite and spells stall.', sequence=[['Paladin', 5]]),
    dict(name='Fighter 5', how='Intimidate is a class skill, Diplomacy is not; three bonus feats by 5th.', sequence=[['Fighter', 5]]),
    dict(name='Samurai 5', how='Diplomacy and Intimidate are class skills; as the cavalier.', sequence=[['Samurai', 5]]),
]

FEATURES_INTRO = ('Proficient with simple and martial weapons and all armor and shields. Authoritative command: as a move action (swift at '
                  '8th), order up to half your character level in allies within 30 feet; if at least one obeys, you and every ally who '
                  'obeys gain +1 (+2 at 6th) competence bonus on attacks, weapon damage and saves and to AC for 1 round. '
                  'd10, full BAB, good Fortitude, 2 + Int skills.')
FEATURES = '''
4 | Legion Feats | Stand Still (2nd), Bodyguard (4th), In Harm\'s Way (6th) and Swift Aid (8th), without their prerequisites; if you have one already, take any combat feat instead. | db=Legion Feats
4 | Hold the Line | At 5th, a foe that 5-foot steps or withdraws out of a square next to you and threatened by you provokes an attack of opportunity. | db=Hold the Line (Ex)
3 | Retaliate | At 9th, once a round, an attack of opportunity against a foe you threaten that hits an ally next to you. | db=Retaliate (Ex)
3 | Preemptive Strike | At 7th, an attack of opportunity against a foe moving into any square you threaten, once a day per foe. | db=Preemptive Strike (Ex)
3 | Guardian of Liberty | At 10th, once a day as an immediate action, reroll your attack or save, or force a foe to reroll an attack against you or an adjacent ally. | db=Guardian of Liberty (Ex)
2 | United Defense | At 2nd, as a swift action, an adjacent ally gains a +2 dodge bonus to AC (+4 at 6th, +6 at 10th) and you take -1 (-2, -3). | db=United Defense (Ex)
2 | Defy Danger | +2 on saves against one danger (charms and compulsions, curses, disease, fear, poison, traps, or one creature type\'s innate powers); another +2 at 5th and 9th. | db=Defy Danger (Ex)
2 | Allied Retribution | At 3rd, a creature that attacks you or an ally within 60 feet becomes a designated adversary: +1 (+2 at 7th) morale bonus on attacks and damage against it for class level rounds. | db=Allied Retribution (Ex)
2 | Improved Aid | At 4th, your aid another gives +1 more (+2 at 9th). | db=Improved Aid (Ex)
1 | Intercept | At 2nd, + half class level on Stand Still checks and to CMD against Acrobatics through your squares. | db=Intercept (Ex)
'''

FEEDERS = '''
4 | Cavalier | Both skills are class skills; tactician and banner stack with the command bonuses. Mount and order stall.
3 | Fighter | Bonus feats for Combat Reflexes and a weapon line; Diplomacy is cross-class.
3 | Paladin | Good saves and smite; spells and lay on hands stall; Intimidate is cross-class.
3 | Samurai | As the cavalier, with resolve stalling.
'''

PATH_ROUTE = 'Cavalier 5'
PATH = dict(
    name='Legion shield', rating=3, tags=['defender', 'support'],
    pitch='A human good cavalier 5 who enters at 6th, commands the party every round, and punishes foes who try to slip past.',
    online='Online at 6th (commands); Stand Still at 7th; Bodyguard at 9th; hold the line at 10th; In Harm\'s Way at 11th; preemptive strike at 12th; swift commands at 13th; retaliate at 14th.',
    round='Move-action command for the bonuses, then attack; take attacks of opportunity on foes who step away or hit your ally.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. The 4th-level increase goes to Dex (13, for Dodge at 7th); the rest to Str.'),
           ('Classes', 'Cavalier 5, Hidden Golden Legionnaire 10, cavalier 5.'),
           ('Weapon', 'Longsword and heavy shield, full plate.'),
           ('Order', 'Order of the lion, a commander\'s order.')],
    sequence=[['Cavalier', 5], ['Hidden Golden Legionnaire', 10], ['Cavalier', 5]],
    multiclass='Cavalier to 5, all ten legionnaire levels, then cavalier.',
    levels=[
        (1, 'Cavalier 1: Combat Reflexes, Weapon Focus (longsword) (human); Paired Opportunists (bonus, tactician). Order of the lion.'),
        (3, 'Cavalier 3: Shield Focus.'),
        (5, 'Cavalier 5: Improved Initiative. 5 ranks each in Diplomacy and Intimidate.'),
        (6, 'Hidden Golden Legionnaire 1: authoritative command +1, defy danger (fear).'),
        (7, 'Hidden Golden Legionnaire 2: Dodge. Stand Still (bonus); intercept, united defense.'),
        (8, 'Hidden Golden Legionnaire 3: allied retribution.'),
        (9, 'Hidden Golden Legionnaire 4: Vital Strike. Bodyguard (bonus); improved aid.'),
        (10, 'Hidden Golden Legionnaire 5: defy danger (charms and compulsions), hold the line.'),
        (11, 'Hidden Golden Legionnaire 6: Iron Will. In Harm\'s Way (bonus); command +2.'),
        (12, 'Hidden Golden Legionnaire 7: preemptive strike.'),
        (13, 'Hidden Golden Legionnaire 8: Improved Vital Strike. Swift Aid (bonus); command as a swift action.'),
        (14, 'Hidden Golden Legionnaire 9: retaliate.'),
        (15, 'Hidden Golden Legionnaire 10: Critical Focus. Guardian of liberty.'),
        (16, 'Cavalier 6: Outflank (bonus).'),
        (17, 'Cavalier 7: Toughness.'),
        (19, 'Cavalier 9: Greater Vital Strike; Coordinated Defense (bonus, greater tactician).'),
    ],
    items=[('Belt of physical might (Str/Con)', 'Attack, damage and hit points.'),
           ('Cloak of resistance', 'Saves.'),
           ('Ring of protection', 'Armor Class, as you take the hits.')],
    weak=['Mount, order and challenge stall for ten levels.',
          'Few skill ranks: Diplomacy and Intimidate eat most of them.',
          'Commands need allies who follow them; they gain nothing if they ignore the order.'],
    eitr='Under EitR, Dodge includes Mobility, and Weapon Focus covers all heavy blades; nothing in entry changes.',
    ask=[1],
)

EITR_INTRO = ('Entry needs no feats, so EitR never changes when you can enter. The legion feats are granted without prerequisites. '
              'In the sample build, Dodge and Weapon Focus change under EitR.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'Routes and entry levels']

ASK = [
    ('invite', 'Joining the Hidden Eagle Order',
     'Entry needs an invitation from a senior Hidden Eagle Order knight. Agree with your GM how your character earns it, and whether a campaign far from that organization allows the class at all.'),
]
TRAPS = [
    ['Authoritative command works on every ally', 'Up to half your character level in allies, and only those who obey the order gain the bonus.'],
    ['Hold the line makes every move provoke', 'Only a 5-foot step or a withdraw out of a square next to you that you threaten.'],
    ['Preemptive strike works every round', 'Once a day against each foe, and at most once a round.'],
    ['Legion feats replace taken feats with anything', 'If you already have one, you may take any combat feat whose prerequisites you meet.'],
]
