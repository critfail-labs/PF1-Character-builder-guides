"""Technomancer: content. Rules from classes/prestige.md (builder-ref text, Technology Guide)."""

NAME, PACKAGE, VERSION, MOTIF = 'Technomancer', 'prestige_technomancer', '1.1', 'book'
PREVIOUS = '1.0 (rules review: the path now lists Craft (mechanical) and Knowledge (engineering) at 7 ranks for Craft Technological Arms and Armor at 7th)'
TAGLINE = 'a short guide to the Technomancer prestige class, the Technic League wizard who fuses magic and super-science, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Technomancer is an arcane caster prestige class for technology campaigns: it keeps 9 of 10 caster levels, adds firearm '
        'proficiency, and turns technology into magic and back. It keeps timeworn gear from glitching, feeds devices charges from spell '
        'slots, casts prepared spells from a device\'s charges instead of slots, studies robots for bonuses against them, commands robots, '
        'and builds new gear from broken parts. Entry needs Skill Focus (Knowledge [engineering]), Technologist, three skills at 6 ranks '
        'and 3rd-level arcane spells.')

GLANCE = [
    ('Role', 'Arcane caster who runs on technology: free spells from device charges, reliable timeworn gear, robot control.'),
    ('Best way in', 'Wizard 6 (enter at 7th): 3rd-level spells at 5th; the 6 skill ranks set the pace.'),
    ('Strengths', 'Only the 1st level loses casting; unified energy turns spare charges into spells without slots; recondition fixes timeworn items; study technology and command robot answer robot foes.'),
    ('Weaknesses', 'Almost everything needs technology in the campaign (Iron Gods, Hidden Star-Metal Land); Disable Device is cross-class for most arcane casters; two feats with little use outside tech.'),
]
BOTTOM = ('A good pick in a technology campaign and a poor one anywhere else: a wizard enters at 7th, loses one caster level, and uses '
          '[[Unified Energy]] and [[Recondition]] to turn found gear into spells and reliable weapons. Check with your GM how much technology to expect.')

HOW = {
    'Feats': 'Skill Focus (Knowledge [engineering]) and Technologist: two feats, both open at 1st.',
    'Skills': 'Disable Device, Knowledge (engineering) and Spellcraft 6 ranks each: 6th level at the earliest. Disable Device is cross-class for wizards and sorcerers.',
    'Special': 'Cast 3rd-level arcane spells: wizard or arcanist 5, sorcerer 6, magus or bard 7.',
}
ENTRY = dict(ranks={'Disable Device': 6, 'Knowledge (engineering)': 6, 'Spellcraft': 6}, feats=['Skill Focus', 'Technologist'],
             spell={'arcane': 3})

ROUTES = [
    dict(name='Wizard 6', how='3rd-level spells at 5th; Disable Device is cross-class; the arcane school and bonus feats stall.', sequence=[['Wizard', 6]]),
    dict(name='Rogue 1 / wizard 5', how='Disable Device becomes a class skill with trapfinding; costs one caster level.', sequence=[['Rogue', 1], ['Wizard', 5]]),
    dict(name='Arcanist 6', how='3rd-level spells at 6th; exploits stall; Disable Device is cross-class.', sequence=[['Arcanist', 6]]),
    dict(name='Sorcerer 6', how='3rd-level spells at 6th; Disable Device is cross-class; bloodline powers stall.', sequence=[['Sorcerer', 6]]),
]

FEATURES_INTRO = ('Proficient with all firearms. Spells: +1 level of an arcane spellcasting class at 9 of 10 levels (not 1st). '
                  'd6, 1/2 BAB, good Will, 4 + Int skills. Most features use the technology rules of the Technology Guide (timeworn items, '
                  'charges, technological crafting), which are only partly in the reference files.')
FEATURES = '''
4 | Unified Energy | At 6th, cast a prepared or known spell from a device\'s charges (2 per spell level) instead of a slot; up to twice your class level in charges a day. | db=Unified Energy (Su)
4 | Recondition | Keep one timeworn item working with no glitches (two at 4th, three at 7th, four at 10th); 1 hour of upkeep a day. | db=Recondition (Su)
3 | Technic Spell Mastery | At 2nd, 5th and 8th, add a technology spell to your list and get one extra casting of it each day. | db=Technic Spell Mastery (Ex)
3 | Study Technology | At 3rd, a move action and a Knowledge (engineering) check give half your level on attacks, saves and checks against a robot, device or trap, and as dodge AC. | db=Study Technology (Ex)
3 | Command Robot | At 5th, suggestion on a robot (not mind-affecting) once a day; twice at 7th, three times at 9th. | db=Command Robot (Sp)
2 | Arcane Battery | At 3rd, a swift action spends a spell or slot to give a device 1 charge per spell level for that round. | db=Arcane Battery (Su)
2 | Recycle Technology | At 4th, break technology down into crafting value for new (timeworn) items. | db=Recycle Technology (Ex)
2 | Technical Expertise | Add your class level to Craft, Disable Device, Knowledge (engineering) and Linguistics checks about technology. | db=Technical Expertise (Ex)
2 | Applied Learning | At 8th, evasion-like protection: a successful save against a technological effect avoids it entirely. | db=Applied Learning (Ex)
1 | Efficient Construction | At 2nd, a technological crafting lab uses 25% less energy (50% at 10th). | db=Efficient Construction (Ex)
1 | Field Improvisation | At 10th, recycle technology works eight times as fast. | db=Field Improvisation (Ex)
'''

FEEDERS = '''
4 | Wizard | 3rd-level spells at 5th and Int for every skill; only the 1st level loses casting; school powers stall.
3 | Arcanist | Prepared casting fits unified energy; exploits stall.
3 | Sorcerer | 3rd-level spells at 6th; Int is not its casting stat, so skill points are thin.
2 | Magus | Firearms and a robot study bonus suit a gish; enters late (3rd-level spells at 7th); arcana stall.
2 | Rogue | A one-level dip makes Disable Device a class skill and adds trapfinding.
'''

PATH_ROUTE = 'Wizard 6'
PATH = dict(
    name='Technic League mage', rating=3, tags=['casting', 'utility'],
    pitch='A human wizard 6 who enters at 7th, takes all ten levels in a technology campaign, crafts and fixes gear, and finishes as a wizard.',
    online='Online at 7th (reconditioned gear); technic spell mastery at 8th; study technology at 9th; command robot at 11th; unified energy at 12th.',
    round='Cast your best spell; study a robot as a move action first when one shows up; fire a reconditioned firearm or spend device charges on extra spells.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 20 (18 + 2), Wis 12, Cha 8.'),
           ('Classes', 'Wizard 6, Technomancer 10, wizard 4.'),
           ('Alignment', 'Any.')],
    sequence=[['Wizard', 6], ['Technomancer', 10], ['Wizard', 4]],
    multiclass='Wizard to 6, all ten technomancer levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Skill Focus (Knowledge (engineering)), Technologist (human); Scribe Scroll (bonus).'),
        (3, 'Wizard 3: Improved Initiative.'),
        (5, 'Wizard 5: Craft Technological Item; Craft Wondrous Item (bonus). 3rd-level spells; 5 ranks in Craft (mechanical).'),
        (6, 'Wizard 6: 6 ranks each in Disable Device, Knowledge (engineering) and Spellcraft.'),
        (7, 'Technomancer 1: Craft Technological Arms and Armor. Recondition, technical expertise, firearms. 7 ranks each in Craft (mechanical) and Knowledge (engineering).'),
        (8, 'Technomancer 2: technic spell mastery, efficient construction.'),
        (9, 'Technomancer 3: Spell Penetration. Arcane battery, study technology.'),
        (10, 'Technomancer 4: recycle technology.'),
        (11, 'Technomancer 5: Extend Spell. Command robot.'),
        (12, 'Technomancer 6: unified energy.'),
        (13, 'Technomancer 7: Greater Spell Penetration.'),
        (14, 'Technomancer 8: applied learning.'),
        (15, 'Technomancer 9: Quicken Spell.'),
        (16, 'Technomancer 10: field improvisation.'),
        (17, 'Wizard 7: Toughness.'),
        (19, 'Wizard 9: Iron Will.'),
        (20, 'Wizard 10: Maximize Spell (bonus). Wizard caster level 19; 9th-level spells.'),
    ],
    items=[('Headband of vast intelligence', 'Spells, DCs and skill points.'),
           ('Charged technology (batteries, a laser pistol)', 'Charges for unified energy and arcane battery.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Without technology in the campaign, most features do nothing.',
          'Arcane school powers stall for ten levels.',
          'Disable Device is cross-class.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not change Skill Focus (it keeps +3, or +6 at 10 ranks) or Technologist, so entry does not change. Nothing in the '
              'sample build depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('tech', 'How much technology is in the campaign?',
     'Recondition, arcane battery, unified energy, recycle technology and command robot all need technological items or robots. Agree with your GM how often you will find charged devices and timeworn gear.'),
    ('rules', 'Technology Guide rules',
     'Timeworn items, glitches, charges and technological crafting labs come from the Technology Guide and are only partly in the reference files. Agree with your GM which of these rules your table uses.'),
]
TRAPS = [
    ['Unified energy is unlimited', 'At most twice your technomancer level in charges a day, 2 charges per spell level, and it cannot exceed your highest spell level.'],
    ['Arcane battery charges last', 'Unused charges are lost at the end of the round.'],
    ['Command robot is mind-affecting', 'It is not, so robots are not immune; it works only on constructs with the robot subtype.'],
    ['A reconditioned item works for anyone', 'Only the technomancer avoids glitches and can recharge it.'],
]
