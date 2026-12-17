"""Hidden Revolution Executioner: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Revolution Executioner', 'prestige_gray_gardener', '1.2', 'sword'
PREVIOUS = '1.1 (third rules pass: an inquisitor 5 gets second judgment at 9th, a level after a straight inquisitor, not early)'
TAGLINE = 'a short guide to the Hidden Revolution Executioner prestige class, the masked executioner of the revolution, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden Revolution Executioner is a divine executioner built on the inquisitor. It keeps seven of ten caster levels and adds harsh judgment '
        '(inquisitor judgments, with levels stacking), second judgment at 4th, bane that grows to 4d6, +3d6 sneak attack, four '
        'execution feats without prerequisites, and a slaying-arrow strike at 8th. Entry needs 2nd-level divine spells, Combat '
        'Reflexes, six skills, and a public execution.')

GLANCE = [
    ('Role', 'Inquisitor-style melee hunter with stronger bane and judgments.'),
    ('Best way in', 'Inquisitor 5 (enter at 6th): every skill is a class skill, and judgments stack with harsh judgment.'),
    ('Strengths', 'Judgment levels stack for an inquisitor; second judgment early for a cleric or warpriest (an inquisitor 5 gets it at 9th, one level late); bane to 4d6; +3d6 sneak attack; Vital Strike and finishing feats free; slaying judgment once a day.'),
    ('Weaknesses', 'Three caster levels lost; entry demands a public execution, which may not fit your party; judgments limited to four types; bane rounds use class level only.'),
]
BOTTOM = ('A strong pick for an inquisitor who fights in melee and whose campaign allows the entry rite. Enter at 6th, let '
          '[[Harsh Judgment]] stack with your inquisitor judgments, and gain [[Second Judgment]] at 9th. Clerics and '
          'warpriests gain less.')

HOW = {
    'Feats': 'Combat Reflexes: one feat.',
    'Skills': 'Intimidate 5 and Sense Motive 5 ranks, plus 2 ranks each in Bluff, Diplomacy, Disguise and Perception: 5th level at the earliest.',
    'Spells': 'Cast 2nd-level divine spells: cleric or druid 3, inquisitor or warpriest 4, paladin or ranger 7.',
    'Special': 'Publicly execute a tried and sentenced person, guilty or not ({{label:ask}} #{execution}).',
}
ENTRY = dict(ranks={'Bluff': 2, 'Diplomacy': 2, 'Disguise': 2, 'Intimidate': 5, 'Perception': 2, 'Sense Motive': 5},
             feats=['Combat Reflexes'], spell={'divine': 2}, other=['a public execution of a tried and sentenced person'])

ROUTES = [
    dict(name='Inquisitor 5', how='All six skills are class skills; judgment and stern gaze stack with this class.', sequence=[['Inquisitor', 5]]),
    dict(name='Warpriest 5', how='Intimidate, Sense Motive and Diplomacy are class skills; blessings and fervor stall.', sequence=[['Warpriest', 5]]),
    dict(name='Cleric 5', how='Diplomacy and Sense Motive are class skills; the others are cross-class.', sequence=[['Cleric', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. Spells per day: +1 level of a divine spellcasting class at 2nd to 4th, 6th to 8th and 10th '
                  '(seven of ten). Anonymity: + class level on Bluff and Disguise to hide your identity. Dramatic interrogation: at 3rd, '
                  '+5 on Diplomacy, Intimidate and Perform to influence creatures who care about a helpless creature you threaten. Final '
                  'demise: at 10th, once a week, bind the soul of a creature you kill in your weapon (soul bind). d8, 3/4 BAB, good Fort and '
                  'Will, 6 + Int skills.')
FEATURES = '''
4 | Harsh Judgment | At 2nd, the inquisitor\'s judgment (destruction, piercing, purity or smiting only), 1/day (2 at 6th, 3 at 10th); class levels stack with inquisitor levels for the bonuses. | db=Harsh Judgment (Su)
4 | Second Judgment | At 4th, each judgment or harsh judgment use gives two judgments, and you can swap one as a swift action. | db=Second Judgment (Su)
3 | Bane | At 3rd, the inquisitor\'s bane for class level rounds a day: +2 and +2d6 against a chosen creature type. | db=Bane (Su)
3 | Improved Bane | At 5th, bane damage rises to 3d6. | db=Improved Bane (Su)
3 | Greater Bane | At 9th, bane damage rises to 4d6. | db=Greater Bane (Su)
3 | Slaying Judgment | At 8th, once a day during judgment, a hit forces a Fortitude save as a slaying arrow (DC 10 + class level + Wis). | db=Slaying Judgment (Su)
2 | Sneak Attack | +1d6 at 1st, +2d6 at 5th, +3d6 at 9th; stacks with other sneak attack. | db=Sneak Attack (Ex)
2 | Execution Feats | At 4th, 6th, 8th and 10th, a bonus feat without prerequisites: Enforcer, Gang Up, Sidestep or Vital Strike; from 8th, Dastardly Finish or Deadly Finish too. | db=Execution Feats (Ex)
2 | Stern Gaze | At 2nd, + half class level on Intimidate and Sense Motive; stacks with inquisitor stern gaze. | db=Stern Gaze (Ex)
2 | Grim Investigator | At 4th, use Intimidate to gather information, and reroll a Sense Motive check against Bluff. | db=Grim Investigator (Ex)
2 | True Death | At 10th, raising a creature you killed needs a DC 25 caster level check. | db=True Death (Su)
1 | Sinister Bane | At 7th, a bane melee weapon also gains menacing. | db=Sinister Bane (Su)
'''

FEEDERS = '''
4 | Inquisitor | Every skill is a class skill; judgments and stern gaze stack; second judgment comes at 9th, one level after a straight inquisitor.
3 | Warpriest | Enters at 6th; gains judgment and bane from nothing; blessings, fervor and bonus feats stall.
2 | Cleric | Enters at 6th; many skills cross-class; domains and channel stall.
'''

PATH_ROUTE = 'Inquisitor 5'
PATH = dict(
    name='Masked executioner', rating=3, tags=['melee', 'judgment'],
    pitch='A human inquisitor 5 with a greataxe who enters at 6th, stacks judgments, and swings a 4d6 bane by 14th.',
    online='Online at 6th; harsh judgment at 7th; extra bane rounds at 8th; second judgment at 9th; improved bane at 10th; slaying judgment at 13th; greater bane at 14th.',
    round='Start judgment (two at once from 9th), switch on bane, then Vital Strike or full attack; flank for sneak attack.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 16, Cha 8.'),
           ('Classes', 'Inquisitor 5, Hidden Revolution Executioner 10, inquisitor 5.'),
           ('Weapon', 'Greataxe, in medium armor.')],
    sequence=[['Inquisitor', 5], ['Hidden Revolution Executioner', 10], ['Inquisitor', 5]],
    multiclass='Inquisitor to 5, all ten gardener levels, then inquisitor.',
    levels=[
        (1, 'Inquisitor 1: Combat Reflexes, Iron Will (human).'),
        (3, 'Inquisitor 3: Power Attack. Paired Opportunists (bonus).'),
        (5, 'Inquisitor 5: Weapon Focus (greataxe). Ranks: Intimidate and Sense Motive 5, Bluff, Diplomacy, Disguise and Perception 2.'),
        (6, 'Hidden Revolution Executioner 1: anonymity, sneak attack +1d6.'),
        (7, 'Hidden Revolution Executioner 2: Furious Focus. Harsh judgment, stern gaze.'),
        (8, 'Hidden Revolution Executioner 3: bane, dramatic interrogation.'),
        (9, 'Hidden Revolution Executioner 4: Vital Strike; Enforcer (bonus). Second judgment, grim investigator.'),
        (10, 'Hidden Revolution Executioner 5: improved bane, sneak attack +2d6.'),
        (11, 'Hidden Revolution Executioner 6: Toughness; Gang Up (bonus). Harsh judgment 2/day.'),
        (12, 'Hidden Revolution Executioner 7: sinister bane.'),
        (13, 'Hidden Revolution Executioner 8: Improved Critical (greataxe); Dastardly Finish (bonus). Slaying judgment.'),
        (14, 'Hidden Revolution Executioner 9: greater bane, sneak attack +3d6.'),
        (15, 'Hidden Revolution Executioner 10: Critical Focus; Deadly Finish (bonus). Final demise, true death.'),
        (16, 'Inquisitor 6: Outflank (bonus).'),
        (17, 'Inquisitor 7: Improved Vital Strike.'),
        (19, 'Inquisitor 9: Bleeding Critical; Swap Places (bonus).'),
    ],
    items=[('Belt of giant strength', 'Attack and damage.'),
           ('Headband of inspired wisdom', 'Spells and slaying judgment DC.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Inquisitor spells fall three caster levels behind.',
          'Bane rounds come from class level only (see Ask Your GM).',
          'The entry rite can clash with a good party or campaign.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike replaces it), so Furious Focus changes; Weapon Focus and Improved Critical cover all axes.',
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not change Combat Reflexes, so entry stays at 6th. Execution feats ignore prerequisites, so Gang Up\'s '
              'Combat Expertise does not matter here. In the sample build, Power Attack and the weapon feats change.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'Routes and entry levels']

ASK = [
    ('execution', 'The public execution',
     'Entry needs you to publicly execute a tried and sentenced person, whether guilty or innocent. Agree with your GM and your table whether this fits the campaign and how it plays out, before you plan the class.'),
    ('bane', 'Bane with inquisitor levels',
     'The class\'s bane is "identical to the inquisitor\'s bane" with class level rounds a day, and the text does not say its rounds stack with inquisitor bane. This guide treats them as separate pools; agree it with your GM.'),
]
TRAPS = [
    ['Harsh judgment allows every judgment', 'Only destruction, piercing, purity and smiting.'],
    ['Execution feats can be any combat feat', 'Only Enforcer, Gang Up, Sidestep and Vital Strike, plus Dastardly Finish and Deadly Finish from 8th.'],
    ['Slaying judgment kills outright', 'The target gets a Fortitude save as against a slaying arrow; once a day.'],
    ['Every gardener level adds a caster level', 'Only seven of ten: none at 1st, 5th or 9th.'],
]
