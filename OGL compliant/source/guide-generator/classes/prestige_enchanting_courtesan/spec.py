"""Enchanting Courtesan: content. Rules from classes/prestige.md (builder-ref text, Hidden Middle Sea Intrigue)."""

NAME, PACKAGE, VERSION, MOTIF = 'Enchanting Courtesan', 'prestige_enchanting_courtesan', '1.0', 'book'
TAGLINE = 'a short guide to the Enchanting Courtesan prestige class, the spy who charms by touch, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Enchanting Courtesan is an intrigue caster who keeps nine of ten levels of casting and makes enchantments and divinations hard to notice: '
        'cast them covertly, deliver them by touch, and raise their DCs against targets who trust you or don\'t see you. It adds an information network, '
        'contact poisons, and at 10th a touch that staggers or stuns. It shines in a social and spy campaign, and adds little in open battle.')

GLANCE = [
    ('Role', 'Social spy and enchanter: hidden casting, touch-delivered charms, informants and poisons.'),
    ('Best way in', 'Bard 5 (enter at 6th): 2nd-level spells at 4th, and the class skills for Bluff, Sense Motive and Perform. Sorcerers and wizards also enter at 6th.'),
    ('Strengths', 'Only one caster level lost; 6 + Int skills; covert casting; up to +3 DC and caster level against unaware or trusting targets; targets roll saves twice and take the worse from 8th; touch of ecstasy staggers or stuns at 10th.'),
    ('Weaknesses', 'Touch delivery needs a willing target; most features need a social setting; a bard\'s performances and versatile performance stall; 1/2 BAB and d6.'),
]
BOTTOM = ('A good pick for a bard or sorcerer enchanter in an intrigue campaign. Enter at 6th as a bard 5, cast charms with [[Covert Spells]] '
          'or [[Enchanting Touch]], and strike unaware targets to gain [[Hidden Spell]]\'s bonus.')

HOW = {
    'Feats': 'Spell Focus (divination) or Spell Focus (enchantment): one feat.',
    'Skills': 'Bluff 5, Sense Motive 5, Knowledge (arcana) 2, and Perform (act) or (dance) 2 ranks: 5th level at the earliest.',
    'Spells': 'Cast two divination and two enchantment spells, one of each 2nd level or higher: bard or sorcerer 4th, wizard 3rd.',
}
ENTRY = dict(ranks={'Bluff': 5, 'Sense Motive': 5, 'Knowledge (arcana)': 2, 'Perform (dance)': 2}, feats=['Spell Focus'], spell={'any': 2})

ROUTES = [
    dict(name='Bard 5', how='Bluff, Sense Motive, Perform and Knowledge (arcana) are class skills, with many enchantments. The standard route.', sequence=[['Bard', 5]]),
    dict(name='Sorcerer 5', how='Charisma helps Bluff; Sense Motive is cross-class; four divination and enchantment spells use up spells known.', sequence=[['Sorcerer', 5]]),
    dict(name='Wizard 5', how='Easy spell access; Bluff and Sense Motive are cross-class.', sequence=[['Wizard', 5]]),
    dict(name='Inquisitor 5', how='Bluff and Sense Motive are class skills; judgments stall.', sequence=[['Inquisitor', 5]]),
]

FEATURES_INTRO = ('No proficiencies. Spells per day: +1 level of a spellcasting class at 2nd to 10th, none at 1st. d6, 1/2 BAB, good Fortitude and Will, '
                  '6 + Int skills. Poison use at 2nd, and master poisoner (change a poison\'s type with Craft (alchemy)) at 3rd.')
FEATURES = '''
4 | Hidden Spell | At 3rd, +1 on save DCs and caster level checks against foes unaware of you or who think you an ally; +2 at 6th (+1 against flanked or flat-footed foes), +3 at 9th (+2). | db=Hidden Spell (Su)
4 | Covert Spells | Cast divinations and enchantments unnoticed unless observers beat your Bluff with Sense Motive (and your Sleight of Hand with Perception, for spells with somatic or material components). | db=Covert Spells (Su)
4 | Touch of Ecstasy | At 10th, a standard-action touch: staggered for 1d4 rounds, or stunned on a failed Fortitude save (DC 20 + Wis). Mind-affecting. | db=Touch of Ecstasy (Ex)
3 | Enchanting Touch | Deliver a divination or enchantment by touch to a willing target, who takes -4 to notice or identify it. | db=Enchanting Touch (Su)
3 | Overwhelming Touch | At 8th, targets roll twice and take the worse on saves against spells from your enchanting touch. | db=Overwhelming Touch (Su)
3 | Seductive Intuition | At 2nd, half your level on Bluff, Diplomacy, Sense Motive and Sleight of Hand; Sense Motive can replace Diplomacy and Sleight of Hand against attracted targets. | db=Seductive Intuition (Su)
3 | Seducer\'s Leverage | Once a day, an hour with your network reveals one person\'s influence with an organization or person, and you gain edges in verbal duels. | db=Seducer’s Leverage (Ex)
2 | Deluding Touch | At 5th, a target that saves against your touch spell or contact poison saves again to notice anything happened. | db=Deluding Touch (Su)
2 | Informative Liaisons | At 7th, in settlements you know, take 20 on one gather-information check a week, and treat one rumor check as a 20. | db=Informative Liaisons (Ex)
2 | Contact Poison Wielder | At 4th, use contact poison as a touch attack, drawn as a swift action and hidden with Sleight of Hand. | db=Contact Poison Wielder (Ex)
1 | Poison Use | At 2nd, no risk of poisoning yourself. | db=Poison Use (Ex)
1 | Master Poisoner | At 3rd, change a poison\'s type with Craft (alchemy), with half your level on poison checks. | db=Master Poisoner (Ex)
'''

FEEDERS = '''
4 | Bard | Enters at 6th with every skill a class skill; performances and versatile performance stall.
4 | Sorcerer | Enters at 6th; Charisma drives Bluff and DCs; bloodline powers stall.
3 | Wizard | Enters at 6th; strong spell access, but social skills are cross-class.
3 | Mesmerist | Its stares and tricks stall, but its enchantments and Bluff fit.
2 | Inquisitor | Enters at 6th; judgments and bane stall for a social role.
'''

PATH_ROUTE = 'Bard 5'
PATH = dict(
    name='Velvet spy', rating=3, tags=['social', 'enchantment'],
    pitch='A human bard 5 who enters at 6th, charms and reads targets unseen, and finishes as a bard.',
    online='Online at 6th (covert spells, enchanting touch); hidden spell at 8th; deluding touch at 10th; overwhelming touch at 13th; touch of ecstasy at 15th.',
    round='Out of combat, cast charms covertly. In combat, a hidden enchantment against an unaware foe, or touch of ecstasy at 15th.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 12, Wis 12, Cha 19 (17 + 2).'),
           ('Classes', 'Bard 5, Enchanting Courtesan 10, bard 5.'),
           ('Skills', 'Bluff and Sense Motive to 5, Knowledge (arcana) and Perform (dance) to 2, by 5th.')],
    sequence=[['Bard', 5], ['Enchanting Courtesan', 10], ['Bard', 5]],
    multiclass='Bard to 5, all ten courtesan levels, then bard.',
    levels=[
        (1, 'Bard 1: Spell Focus (enchantment), Improved Initiative (human).'),
        (3, 'Bard 3: Greater Spell Focus (enchantment).'),
        (5, 'Bard 5: Toughness.'),
        (6, 'Enchanting Courtesan 1: covert spells, enchanting touch, seducer\'s leverage.'),
        (7, 'Enchanting Courtesan 2: Spell Penetration. Seductive intuition, poison use.'),
        (8, 'Enchanting Courtesan 3: hidden spell +1.'),
        (9, 'Enchanting Courtesan 4: Quick Draw. Contact poison wielder.'),
        (10, 'Enchanting Courtesan 5: deluding touch.'),
        (11, 'Enchanting Courtesan 6: Combat Casting. Hidden spell +2.'),
        (13, 'Enchanting Courtesan 8: Extend Spell. Overwhelming touch.'),
        (15, 'Enchanting Courtesan 10: Iron Will. Touch of ecstasy.'),
        (17, 'Bard 7: Persistent Spell.'),
        (19, 'Bard 9: Greater Spell Penetration.'),
        (20, 'Bard 10: caster level 19; 6th-level bard spells.'),
    ],
    items=[('Headband of alluring charisma', 'Spell DCs, Bluff and performances.'),
           ('Hat of disguise', 'For the spy\'s life.'),
           ('Circlet of persuasion', 'Charisma-based checks.')],
    weak=['Bardic performance stays at 5th-level strength until 16th.',
          'Touch delivery needs a willing target.',
          'Little help in open battle before 10th.'],
    eitr='',  # nothing depends on EitR: the path page says 'No change' and the EitR table leaves the path out
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not touch the Enchanting Courtesan: Spell Focus is unchanged, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('tone', 'Tone at the table',
     'The class is built on seduction and intimacy. Agree with your GM and the group how this is handled in play, and what stays off-screen.'),
    ('intrigue', 'Influence, verbal duels and rumors',
     'Seducer\'s leverage and informative liaisons use influence, verbal duels and rumor rules from Ultimate Intrigue and Hidden Middle Sea Intrigue. Agree whether your campaign uses them.'),
]
TRAPS = [
    ['Enchanting touch works on enemies', 'Only on a target willing to be touched.'],
    ['Hidden spell works on any foe', 'Only on foes unaware of you or who think you an ally (and, from 6th, flanked or flat-footed foes at -1).'],
    ['Covert spells hide every spell', 'Only divinations and enchantments.'],
    ['Touch of ecstasy is a spell', 'It is an extraordinary ability, used as a standard action; precision-immune creatures ignore it.'],
]
