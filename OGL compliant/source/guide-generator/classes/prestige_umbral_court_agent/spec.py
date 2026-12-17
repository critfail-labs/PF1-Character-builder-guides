"""Umbral Court Agent: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Umbral Court Agent', 'prestige_umbral_court_agent', '1.0', 'book'
TAGLINE = 'a short guide to the Umbral Court Agent prestige class, the shadow-wielding courtier of Hidden Shadow Nation, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Umbral Court Agent is a d8, 3/4-BAB caster prestige class with good Fortitude and Will that keeps 7 of 10 caster levels. '
        'It gains the Darkness domain (stacking with a cleric\'s), applies Tenebrous Spell for free, and turns touch of darkness into '
        'shadow chains that reach farther, entangle, grapple with Wisdom and finally constrict and strangle. It adds a fear gaze, shadow '
        'jump, darkvision and a large bonus on Bluff, Diplomacy and Knowledge (nobility). Entry needs a lawful evil worshipper of '
        'Hidden Pain God with Deceitful, three skills and 2nd-level spells.')

GLANCE = [
    ('Role', 'Evil cleric or inquisitor courtier who controls the battlefield with shadow chains and a fear gaze.'),
    ('Best way in', 'Cleric 7 with the Darkness domain (enter at 8th): the agent\'s levels stack for its powers.'),
    ('Strengths', 'Tenebrous Spell free, with +2 caster level and DC on darkness and shadow spells; shadow chains add reach, entangle and Wis-based grapples; shadow jump; big social bonuses.'),
    ('Weaknesses', 'Late entry (the 7-rank Knowledges set 8th); three caster levels lost; tenebrous spells are hard to cast in bright light; Bluff is cross-class for a cleric.'),
]
BOTTOM = ('A fair pick for an evil cleric in a court-intrigue or shadow campaign: enter at 8th with the Darkness domain, and use '
          '[[Shadow Chains]], [[Grasping Darkness]] and [[Unnerving Gaze]] to lock down foes. A straight cleric keeps more spells.')

HOW = {
    'Alignment': 'Lawful evil.',
    'Deity': 'Worship Hidden Pain God: a cleric, inquisitor or warpriest of that god, or a lay worshipper ({{label:ask}} #{deity}).',
    'Feats': 'Deceitful: one feat, no prerequisite.',
    'Skills': 'Bluff 5 ranks, Knowledge (nobility) and Knowledge (religion) 7 ranks each: 7th level at the earliest.',
    'Spells': 'Any 2nd-level spells: cleric or wizard 3, inquisitor or bard 4.',
}
ENTRY = dict(ranks={'Bluff': 5, 'Knowledge (nobility)': 7, 'Knowledge (religion)': 7}, feats=['Deceitful'], spell={'any': 2},
             other=['lawful evil', 'worships Hidden Pain God'])

ROUTES = [
    dict(name='Cleric 7', how='Take the Darkness domain so the agent\'s levels stack with it; Bluff is cross-class; channel stalls.', sequence=[['Cleric', 7]]),
    dict(name='Inquisitor 7', how='Bluff and Knowledge (religion) are class skills; judgments and bane stall.', sequence=[['Inquisitor', 7]]),
    dict(name='Bard 7', how='Every skill is a class skill; performances stall; Wisdom-based features are weak for a bard.', sequence=[['Bard', 7]]),
    dict(name='Wizard 7', how='Both Knowledges are class skills; Bluff is cross-class; school powers stall.', sequence=[['Wizard', 7]]),
]

FEATURES_INTRO = ('Proficient with the spiked chain. Spells: +1 level of a spellcasting class at 7 of 10 levels (not 1st, 5th or 9th). '
                  'd8, 3/4 BAB, good Fort and Will, 4 + Int skills. Shadow chains, unnerving gaze and grasping darkness use Wisdom.')
FEATURES = '''
4 | Blessings of Darkness | The Darkness domain powers at your class level, stacking with a cleric\'s Darkness domain (no domain spells or slots). | db=Blessings of Darkness
4 | Shadow Chains | At 3rd, one more touch of darkness a day; it gains 5 ft. of reach and entangles for 1d4 rounds (Reflex, DC 10 + level + Wis). | db=Shadow Chains (Sp)
4 | Grasping Darkness | At 6th, another touch of darkness, 10 ft. of reach, and a grapple using Wis that does not provoke (+5 in dim light). | db=Grasping Darkness (Sp)
4 | Tenebrous Magic | Tenebrous Spell free at no spell-level cost; +2 caster level and DC on darkness and shadow spells. | db=Tenebrous Magic
3 | Unnerving Gaze | At 5th, a swift-action gaze for level rounds a day: shaken, then 1d4 rounds at 7th, staggered at 9th (Will, DC 10 + level + Wis). | db=Unnerving Gaze (Su)
3 | Shadow Jump | At 4th, travel between shadows as a shadowdancer: 40 ft. a day, doubling at 6th, 8th and 10th. | db=Shadow Jump (Su)
3 | Crushing Umbra | At 10th, touch of darkness at will, 20 ft. of reach, and 5d6 constriction that strangles. | db=Crushing Umbra (Sp)
2 | Umbral Courtier | + class level on Bluff, Diplomacy and Knowledge (nobility). | db=Umbral Courtier (Ex)
2 | Darkvision | At 2nd, darkvision 60 ft. (or +30 ft.); another +30 ft. at 7th. | db=Darkvision (Ex)
'''

FEEDERS = '''
4 | Cleric | The Darkness domain stacks and Wisdom runs the chains; Bluff is cross-class.
3 | Inquisitor | Bluff and Wisdom fit; enters at 8th; judgments stall.
2 | Warpriest | Wisdom and a weapon; blessings and fervor stall; spell levels come slowly.
2 | Bard | All skills fit, but Wisdom-based DCs are weak.
1 | Wizard | Gets the domain fresh; Wisdom is not its key score.
'''

PATH_ROUTE = 'Cleric 7'
PATH = dict(
    name='Shadow courtier', rating=3, tags=['control', 'casting'],
    pitch='A human cleric 7 of Hidden Pain God with the Darkness domain who enters at 8th, takes all ten levels for shadow chains, and finishes as a cleric.',
    online='Online at 8th (Darkness domain powers stack, free Tenebrous Spell); shadow chains at 10th; shadow jump at 11th; unnerving gaze at 12th; grasping darkness at 13th.',
    round='Turn on the gaze as a swift action; grab a foe with touch of darkness chains from range; cast darkness or shadow spells in dim light.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 13, Con 14, Int 12, Wis 18 (16 + 2), Cha 14.'),
           ('Classes', 'Cleric 7, Umbral Court Agent 10, cleric 3.'),
           ('Alignment', 'Lawful evil.')],
    sequence=[['Cleric', 7], ['Umbral Court Agent', 10], ['Cleric', 3]],
    multiclass='Cleric to 7 (Darkness and Law domains), all ten agent levels, then cleric.',
    levels=[
        (1, 'Cleric 1: Deceitful, Improved Initiative (human).'),
        (3, 'Cleric 3: Combat Casting.'),
        (5, 'Cleric 5: Extend Spell.'),
        (7, 'Cleric 7: Spell Focus (conjuration). 5 ranks in Bluff, 7 in Knowledge (nobility) and Knowledge (religion).'),
        (8, 'Umbral Court Agent 1: Tenebrous Spell (bonus) from tenebrous magic. Blessings of darkness, umbral courtier.'),
        (9, 'Umbral Court Agent 2: Spell Penetration. Darkvision.'),
        (10, 'Umbral Court Agent 3: shadow chains.'),
        (11, 'Umbral Court Agent 4: Quicken Spell. Shadow jump.'),
        (12, 'Umbral Court Agent 5: unnerving gaze.'),
        (13, 'Umbral Court Agent 6: Greater Spell Penetration. Grasping darkness.'),
        (15, 'Umbral Court Agent 8: Iron Will.'),
        (17, 'Umbral Court Agent 10: Toughness. Crushing umbra.'),
        (19, 'Cleric 9: Improved Iron Will.'),
        (20, 'Cleric 10: cleric caster level 17; 9th-level spells.'),
    ],
    items=[('Headband of inspired wisdom', 'Chain, gaze and spell DCs.'),
           ('Amulet of natural armor', 'AC while you stand in reach of the foes you chain.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Three caster levels are lost.',
          'Channel energy stalls for ten levels.',
          'Tenebrous spells need a concentration check in bright light.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not change Deceitful (it keeps +2, or +4 at 10 ranks), so entry does not change. Nothing in the sample build depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('deity', 'Worshipping Hidden Pain God',
     'The class needs you to worship Hidden Pain God. Agree with your GM what that means for a non-divine caster, and what the church of Hidden Shadow Nation expects of an agent.'),
    ('domain', 'Blessings of darkness for a non-cleric',
     'The agent gains the Darkness domain using class level as cleric level. Agree how the domain\'s powers use Wisdom for a bard or wizard, and that the agent gets no domain spells or slots from it.'),
]
TRAPS = [
    ['Blessings of darkness gives domain spells', 'It gives the domain\'s granted powers only: no bonus spells or domain slots.'],
    ['Tenebrous magic is always free', 'It adds no spell levels or casting time, but a tenebrous spell still needs a concentration check in bright light.'],
    ['Shadow chains adds uses at will', 'One more touch of darkness a day at 3rd and another at 6th; it becomes at will only at 10th.'],
    ['Unnerving gaze affects allies safely', 'It is a gaze attack on all creatures within 30 ft. that can see you.'],
]
