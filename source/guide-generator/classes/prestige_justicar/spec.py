"""Justicar: content. Rules from classes/prestige.md (builder-ref text, MathFinder #8: Seven Days to the Grave; D&D 3.5-era)."""

NAME, PACKAGE, VERSION, MOTIF = 'Justicar', 'prestige_justicar', '1.0', 'scale'
TAGLINE = 'a short guide to the Justicar prestige class, the appointed crossbow-carrying lawkeeper, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 2

LEAD = ('[3.5e-era] The Justicar (justiciar in its text) is a three-level, full-BAB, d8 lawkeeper with good Fortitude and Reflex. It gives '
        '+4 on Diplomacy and Intimidate when enforcing the law, flawless knowledge of its legal code, a few daily crossbow shots that add '
        'Charisma and class level, and an oathmark that brands whoever breaks a sworn agreement. It was written before the MathFinder RPG: '
        'its skills and feats need conversion ({{label:ask}} #{convert}), and entry needs 8 ranks of Knowledge (local) and an appointment.')

GLANCE = [
    ('Role', 'Social investigator with legal authority and a crossbow.'),
    ('Best way in', 'Investigator 8 (enter at 9th): Knowledge (local) 8 ranks sets the timing, and every listed skill is a class skill.'),
    ('Strengths', 'Only three levels, all full BAB; +4 on Diplomacy and Intimidate over legal matters; oathmark seals agreements; good Fortitude and Reflex.'),
    ('Weaknesses', '3.5-era rules that need conversion; entry at 9th at the earliest; sure shot is weak; breaking your code costs every class feature; a campaign appointment is required.'),
]
BOTTOM = ('A niche pick for an intrigue or city campaign: enter at 9th, take all three levels for [[Authority]] and [[Oathmark]], '
          'and expect little combat power. Agree the conversion with your GM before you plan for it.')

HOW = {
    'Alignment': 'Any lawful.',
    'Skills': 'Diplomacy 4, Knowledge (local) 8, and 6 ranks across Craft, Profession and the listed Knowledges: 8th level at the earliest. The text names 3.5 Knowledge skills ({{label:ask}} #{convert}).',
    'Feats': 'Investigator or Negotiator, which are 3.5 feats with no MathFinder version; this guide uses Persuasive as the stand-in ({{label:ask}} #{convert}). Proficiency with any crossbow, which nearly every class has.',
    'Special': 'Appointed by a lawful religious or secular authority, usually an official who outranks you: a story event.',
}
ENTRY = dict(ranks={'Diplomacy': 4, 'Knowledge (local)': 8, 'Profession': 6}, feats=['Persuasive'],
             other=['any lawful alignment', 'crossbow proficiency', 'appointed by a lawful authority'])

ROUTES = [
    dict(name='Investigator 8', how='Diplomacy, Knowledge (local) and Profession are class skills; inspiration and studied combat stall three levels.', sequence=[['Investigator', 8]]),
    dict(name='Rogue 8', how='All the skills are class skills; sneak attack stalls three levels.', sequence=[['Rogue', 8]]),
    dict(name='Bard 8', how='All the skills are class skills and Charisma suits authority and sure shot, but casting stalls three levels.', sequence=[['Bard', 8]]),
    dict(name='Cleric 8', how='Aura of law is stronger with cleric levels, but Knowledge (local) is cross-class and casting stalls.', sequence=[['Cleric', 8]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. d8, full BAB, good Fortitude and Reflex, 4 + Int skills; three levels only.')
FEATURES = '''
3 | Authority | Absolute authority to enforce your code; +4 on Diplomacy and Intimidate over the law and your authority, where your code applies; flawless knowledge of the code and take 10 on Knowledge checks about it. | db=Authority (Su)
3 | Oathmark | At 3rd, three times a day, link two willing creatures to an agreement; the one who breaks it is branded with a mark (-4 on some social checks) that resists remove curse. | db=Oathmark (Su)
2 | Sure Shot | At 2nd, class level times a day, add Charisma to a crossbow attack roll and +1 damage per class level. | db=Sure Shot
1 | Aura of Law | Your aura of law is as strong as your character level (+4 with cleric or paladin levels). | db=Aura of Law (Ex)
1 | Lawkeeper | Breaking your code, an oath or a contract, even in spirit, costs every class feature until atonement or a pardon. | db=Lawkeeper
'''

FEEDERS = '''
3 | Investigator | Every listed skill is a class skill and Intelligence pays for the ranks; studied combat stalls.
3 | Rogue | Skills fit; sneak attack stalls three levels.
2 | Bard | Skills and Charisma fit; three caster levels are lost.
2 | Cleric | Stronger aura of law; Knowledge (local) is cross-class and casting stalls.
'''

PATH_ROUTE = 'Investigator 8'
PATH = dict(
    name='Crossbow magistrate', rating=2, tags=['ranged', 'social'],
    pitch='A human investigator 8 with a light crossbow who enters at 9th, takes all three justicar levels, and finishes as an investigator.',
    online='Online at 9th (authority); sure shot at 10th; oathmark at 11th.',
    round='Talk first with authority; in a fight, Rapid Shot with the crossbow and spend sure shot on the important hit.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 16, Con 14, Int 16 (14 + 2), Wis 12, Cha 13.'),
           ('Classes', 'Investigator 8, Justicar 3, investigator 9.'),
           ('Alignment', 'Any lawful.')],
    sequence=[['Investigator', 8], ['Justicar', 3], ['Investigator', 9]],
    multiclass='Investigator to 8, all three justicar levels, then investigator.',
    levels=[
        (1, 'Investigator 1: Point-Blank Shot, Persuasive (human, stand-in for Negotiator).'),
        (3, 'Investigator 3: Precise Shot.'),
        (5, 'Investigator 5: Rapid Reload (light crossbow).'),
        (7, 'Investigator 7: Weapon Focus (light crossbow).'),
        (8, 'Investigator 8: 8 ranks in Knowledge (local), 4 in Diplomacy, 6 in Profession.'),
        (9, 'Justicar 1: Rapid Shot. Aura of law, authority, lawkeeper.'),
        (10, 'Justicar 2: sure shot.'),
        (11, 'Justicar 3: Deadly Aim. Oathmark.'),
        (13, 'Investigator 10: Improved Critical (light crossbow).'),
        (15, 'Investigator 12: Clustered Shots.'),
        (17, 'Investigator 14: Iron Will.'),
        (19, 'Investigator 16: Toughness.'),
    ],
    items=[('+1 light crossbow', 'Sure shot needs a crossbow.'),
           ('Headband of vast intelligence', 'Investigator features and skills.'),
           ('Circlet of persuasion', 'Diplomacy and Intimidate.')],
    weak=['Sure shot adds little with a modest Charisma.',
          'Three levels of investigator progress delayed.',
          'Breaking your code or an oath costs every class feature.'],
    eitr='Under EitR, Deadly Aim is removed (Risky Strike covers ranged attacks), Point-Blank Shot needs Precise Shot (swap the 1st- and 3rd-level picks), and Weapon Focus and Improved Critical cover all crossbows.',
    ask=[1, 2],
)

EITR_INTRO = ('Persuasive, the stand-in feat, is unchanged by EitR, and crossbow proficiency comes from the class, so EitR does not change entry. '
              'In the sample build, the archery feats change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('convert', 'Converting a 3.5-era class',
     'The class uses 3.5 skills (Gather Information, Speak Language, Knowledge (architecture and engineering)) and the 3.5 feats Investigator and Negotiator. Agree a conversion before play; this guide uses Persuasive for the feat, Diplomacy for Gather Information and Linguistics for Speak Language.'),
    ('appoint', 'The appointment',
     'Entry needs an appointment by a lawful authority who outranks you, and your authority applies only where your code has force. Agree with your GM who appoints you and where your code applies.'),
]
TRAPS = [
    ['Authority works on anyone', 'Not where your code has no bearing, such as against monsters; the GM decides.'],
    ['Sure shot works with any ranged weapon', 'Only crossbows.'],
    ['Oathmark can be forced on someone', 'Both creatures must be willing and state the agreement.'],
    ['Lawkeeper only covers the law', 'It covers your code and any oath or contract you willingly agree to.'],
]
