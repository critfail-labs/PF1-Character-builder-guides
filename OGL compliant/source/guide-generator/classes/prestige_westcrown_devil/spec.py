"""Hidden Twilight City Devil: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Twilight City Devil', 'prestige_westcrown_devil', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: the sample build now lists the founders\' favor gains at Hidden Twilight City devil 4th and 8th)'
TAGLINE = 'a short guide to the Hidden Twilight City Devil prestige class, the Council of Thieves\' finesse longsword rogue, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Hidden Twilight City Devil is a d8, 3/4-BAB rogue prestige class with 6 + Int skills, good Reflex, sneak attack (+3d6) and a rogue '
        'talent at every even level (advanced talents from 6th), using character level as rogue level. It finesses a one-handed '
        'longsword, and spends a pool of favor points on skill bonuses and founder powers: seeing through locks and walls, urban speed, '
        'warp wood and passwall, water breathing, healing, and at 10th suggestion and longsword attack bonuses. Entry needs a nonlawful '
        'alignment, Weapon Finesse and one skill feat, and four skills.')

GLANCE = [
    ('Role', 'Urban rogue who keeps talents and sneak attack coming and adds a finesse longsword and city magic.'),
    ('Best way in', 'Unchained rogue 5 (enter at 6th): Weapon Finesse is free from finesse training and every skill fits.'),
    ('Strengths', 'Talents keep coming (character level counts as rogue level), so little stalls; longsword finesse; favor points add to any skill check; useful founder powers, including healing.'),
    ('Weaknesses', 'Sneak attack grows slower (+3d6 in ten levels); many favors work best in a city; an unchained rogue loses finesse training and debilitating injury growth.'),
]
BOTTOM = ('A strong pick for an urban rogue: enter at 6th, keep earning talents, finesse a longsword with [[Classically Trained]], and spend '
          '[[Founders\' Favor]] points on skills and city magic. Only the slower sneak attack is a real cost.')

HOW = {
    'Alignment': 'Any nonlawful.',
    'Feats': 'Weapon Finesse plus one of Alertness, Athletic, Deceitful, Deft Hands, Magical Aptitude, Persuasive or Stealthy: two feats. An unchained rogue gets Weapon Finesse free.',
    'Religion': 'Do not worship Hidden Secrets God.',
    'Skills': 'Knowledge (local) 5 ranks and 5 ranks in three listed skills (Acrobatics, Bluff and Stealth, for example): 5th level at the earliest.',
}
ENTRY = dict(ranks={'Knowledge (local)': 5, 'Acrobatics': 5, 'Bluff': 5, 'Stealth': 5}, feats=['Weapon Finesse'], more_feats=1,
             other=['any nonlawful alignment', 'does not worship Hidden Secrets God'])

ROUTES = [
    dict(name='Unchained rogue 5', how='Weapon Finesse free at 1st; every skill fits; finesse training and debilitating injury stall.', sequence=[['Rogue (Unchained)', 5]], free_feats=1),
    dict(name='Rogue 5', how='Every skill fits; talents continue through council\'s secret; sneak attack +3d6 stacks.', sequence=[['Rogue', 5]]),
    dict(name='Slayer 5', how='Sneak attack and studied target; Knowledge (local), Acrobatics, Bluff and Stealth fit.', sequence=[['Slayer', 5]]),
    dict(name='Investigator 5', how='Every skill fits; council\'s secret gives rogue talents; extracts stall.', sequence=[['Investigator', 5]]),
]

FEATURES_INTRO = ('Proficient with the longsword. No spellcasting (council\'s secret can trade a talent for a psychic spellcasting level instead). '
                  'd8, 3/4 BAB, good Reflex, 6 + Int skills.')
FEATURES = '''
4 | Council\'s Secret | At 2nd and every 2 levels, a rogue talent with character level as rogue level; advanced talents from 6th. Or +1 psychic spellcasting level (up to three times). | db=Council’s Secret
4 | Founders\' Favor | Class level + Int, Wis or Cha points a day: +1/2 class level on a skill check, and founder powers (see through locks and walls, urban speed, warp wood, water breathing, cure serious wounds, suggestion). | db=Founders’ Favor (Su)
3 | Sneak Attack | +1d6 at 3rd, 6th and 9th, stacking with other sneak attack. | db=Sneak Attack (Ex)
3 | Classically Trained | Use Weapon Finesse with a longsword held in one hand. | db=Classically Trained (Ex)
'''

FEEDERS = '''
5 | Rogue (Unchained) | Weapon Finesse free, Dex to damage at 3rd, and talents continue; finesse training stalls.
4 | Rogue | Talents continue and sneak attack stacks; needs Weapon Finesse as a feat.
3 | Investigator | Skills fit and talents arrive; inspiration helps skill checks; extracts stall.
3 | Slayer | Sneak attack and studied target; talents continue as rogue talents.
2 | Mesmerist | Council\'s secret can advance psychic casting instead; tricks stall.
'''

PATH_ROUTE = 'Unchained rogue 5'
PATH = dict(
    name='Council blade', rating=4, tags=['melee', 'skills'],
    pitch='A human unchained rogue 5 who enters at 6th, finesses a longsword, keeps taking talents, and finishes as a rogue.',
    online='Online at 6th (longsword finesse, favor points); a talent at 7th; urban speed and sneak attack at 8th; warp wood at 10th; advanced talents from 11th; healing at 13th.',
    round='Flank or catch a foe flat-footed; hit with a finessed longsword for sneak attack; spend favor on a key Acrobatics or Stealth check.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 14, Wis 10, Cha 14.'),
           ('Classes', 'Rogue (Unchained) 5, Hidden Twilight City Devil 10, rogue (unchained) 5.'),
           ('Alignment', 'Any nonlawful.')],
    sequence=[['Rogue (Unchained)', 5], ['Hidden Twilight City Devil', 10], ['Rogue (Unchained)', 5]],
    multiclass='Unchained rogue to 5, all ten Hidden Twilight City devil levels, then unchained rogue.',
    levels=[
        (1, 'Rogue 1: Deceitful, Dodge (human); Weapon Finesse (bonus) from finesse training.'),
        (2, 'Rogue 2: fast stealth (talent).'),
        (3, 'Rogue 3: Combat Reflexes.'),
        (4, 'Rogue 4: trap spotter (talent).'),
        (5, 'Rogue 5: Iron Will. 5 ranks in Knowledge (local), Acrobatics, Bluff and Stealth.'),
        (6, 'Hidden Twilight City Devil 1: classically trained, founders\' favor (eye of Hidden Name 458).'),
        (7, 'Hidden Twilight City Devil 2: Weapon Focus (longsword); offensive defense (talent).'),
        (8, 'Hidden Twilight City Devil 3: Hidden Name 975\'s guidance; sneak attack.'),
        (9, 'Hidden Twilight City Devil 4: Mobility; resiliency (talent). Eye of Hidden Name 458 (barriers).'),
        (10, 'Hidden Twilight City Devil 5: Adel\'s craftsmanship.'),
        (11, 'Hidden Twilight City Devil 6: Toughness; crippling strike (talent).'),
        (12, 'Hidden Twilight City Devil 7: Hidden Name 743\'s bounty.'),
        (13, 'Hidden Twilight City Devil 8: Improved Critical (longsword); opportunist (talent). Adel\'s craftsmanship (passwall, statue), Hidden Name 131\'s recovery.'),
        (14, 'Hidden Twilight City Devil 9: Dotara\'s shroud; sneak attack.'),
        (15, 'Hidden Twilight City Devil 10: Lightning Reflexes; defensive roll (talent).'),
        (17, 'Rogue 7: Spring Attack.'),
        (19, 'Rogue 9: Great Fortitude.'),
    ],
    items=[('Agile longsword', 'Dex to damage with the finessed longsword, if your GM allows agile on it (see Ask Your GM).'),
           ('Belt of incredible dexterity', 'Attack, AC, Reflex and skills.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Sneak attack grows by only 3d6 in ten levels.',
          'Unchained finesse training and debilitating injury stall.',
          'Several founder powers need a city or wood.'],
    eitr='Under EitR, Weapon Finesse no longer exists ({{label:ask}} #{finesse}): the unchained rogue\'s finesse training grant and the requirement need a ruling, and a longsword is not a finesse weapon. Dodge includes Mobility, so the 9th-level pick goes to Improved Initiative; Spring Attack needs only Dodge; Weapon Focus and Improved Critical cover heavy blades.',
    ask=[1, 2],
)

EITR_INTRO = ('EitR removes Weapon Finesse, which is part of the feat requirement, and lets anyone use Dex with finesse weapons. The seven skill '
              'feats are unchanged (+2, or +4 at 10 ranks). Classically trained needs a ruling too.')
EITR_EXTRA = [
    ['Classically trained (class feature)', 'Weapon Finesse is gone; Dex to hit applies to finesse weapons, and a longsword is not one.',
     'Needs a ruling: the simplest is that a Hidden Twilight City devil treats a one-handed longsword as a finesse weapon ({{label:ask}} #{finesse}).', 'App. I, IV'],
]
EITR_NOT = ['Alignment, religion and skill requirements', 'Founders\' favor, council\'s secret and sneak attack']

ASK = [
    ('finesse', 'Weapon Finesse under EitR',
     'EitR removes Weapon Finesse. Agree with your GM whether the requirement is waived, met by Agile Combatant (EitR\'s swap table), or met by the unchained rogue\'s finesse training; and that classically trained makes a one-handed longsword a finesse weapon for you.'),
    ('agile', 'Agile on a longsword',
     'The agile weapon property normally needs a weapon usable with Weapon Finesse. Agree that classically trained makes your longsword qualify, and whether an unchained rogue can pick the longsword for finesse training\'s Dex to damage.'),
]
TRAPS = [
    ['Classically trained lets you finesse any longsword', 'Only one sized for you and wielded one-handed.'],
    ['Favor adds to any roll', 'Skill checks only (attack rolls with longswords too at 10th), once per check, before the result is known.'],
    ['Council\'s secret always gives a talent', 'You may trade it for a psychic spellcasting level, at most three times over the class.'],
    ['Sneak attack grows like a rogue\'s', 'Only +1d6 at 3rd, 6th and 9th.'],
]
