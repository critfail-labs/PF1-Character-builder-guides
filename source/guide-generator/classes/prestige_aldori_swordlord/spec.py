"""Hidden Dueling School Swordlord: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide pg. 20, Paths of Prestige pg. 4)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Dueling School Swordlord', 'prestige_aldori_swordlord', '1.0', 'sword'
TAGLINE = 'a short guide to the Hidden Dueling School swordlord prestige class, the dueling-sword master, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden Dueling School swordlord masters one weapon, the Hidden Dueling School dueling sword: full BAB, Dex to damage with it one- or two-handed, a parrying AC bonus, '
        'and tricks that demoralize foes and suppress their morale bonuses. It is a solid finesse fighter, but it costs four feats to enter and '
        'everything it does needs that one sword and an empty other hand.')

GLANCE = [
    ('Role', 'Dex-based single-weapon duelist and intimidator, with good Reflex saves.'),
    ('Best way in', 'Fighter 5 (enter at 6th): bonus feats pay for the four required feats, and Intimidate is a class skill.'),
    ('Strengths', 'Full BAB and d10; Dex to damage with no feat; dodge AC on full attacks; saving slash turns criticals into normal hits; shatter confidence suppresses rage and other morale bonuses.'),
    ('Weaknesses', 'Four feat prerequisites, two of which EitR removes; one weapon and an empty off hand; 2 + Int skills; poor Fort save.'),
]
BOTTOM = ('A good finish for a Dex fighter who loves the Hidden Dueling School dueling sword. Enter at 6th as a fighter 5, return to fighter for Weapon Training feats, '
          'and agree the EitR entry ruling first. [[Deft Strike]] is the reason to take it.')

HOW = {
    'Feats': 'Dazzling Display (needs Weapon Focus), Exotic Weapon Proficiency (Hidden Dueling School dueling sword), Weapon Finesse and Weapon Focus (Hidden Dueling School dueling sword): '
             'four feats, easy for a fighter with bonus feats. An Unchained rogue gets Weapon Finesse free.',
    'Skills': 'Intimidate 5 ranks (so 5th level), and 3 ranks each in Acrobatics, Knowledge (nobility) and Sense Motive: 14 ranks, partly cross-class for most fighters.',
}
ENTRY = dict(ranks={'Acrobatics': 3, 'Intimidate': 5, 'Knowledge (nobility)': 3, 'Sense Motive': 3},
             feats=['Dazzling Display', 'Exotic Weapon Proficiency', 'Weapon Finesse', 'Weapon Focus'])

ROUTES = [
    dict(name='Fighter 5', how='Three bonus feats by 4th pay for most of the four requirements; Intimidate is a class skill. The standard route.',
         sequence=[['Fighter', 5]]),
    dict(name='Rogue (Unchained) 5', how='Weapon Finesse free at 1st, the skills are easy, and debilitating injury suits a duelist; sneak attack stalls.',
         sequence=[['Rogue (Unchained)', 5]], free_feats=1),
    dict(name='Swashbuckler 5', how='A bonus feat at 4th; whether swashbuckler finesse covers Weapon Finesse is a GM call ({{label:ask}} #{swash}).',
         sequence=[['Swashbuckler', 5]], bonus_feats={4: 1}),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. Unless noted, features need a Hidden Dueling School dueling sword and nothing in your other hand. '
                  'Dexterous duelist (7th): with a free hand, you keep your Dex bonus while balancing or climbing, and stand from prone without provoking.')
FEATURES = '''
5 | Deft Strike | Dex instead of Str to damage with a Hidden Dueling School dueling sword, one- or two-handed; not with a shield or off-hand weapon. | db=Deft Strike (Ex)
3 | Defensive Parry | At 3rd, +1 dodge AC when you make a full attack with the sword, +2 at 7th; stacks with the Hidden Dueling School defender fighter archetype. | db=Defensive Parry (Ex)
3 | Saving Slash | At 6th, an immediate action with a 25% chance to turn a melee critical hit on you into a normal hit; not with fortification. | db=Saving Slash (Ex)
3 | Greater Saving Slash | At 9th, saving slash works 50% of the time, and 25% against ranged and ray criticals. | db=Greater Saving Slash
3 | Shatter Confidence | At 5th, a swift-action demoralize after a critical hit or a disarm, reposition or sunder (any hit if the foe is already shaken); success suppresses its morale bonuses, rage\'s included, for rounds equal to your level. | db=Shatter Confidence (Ex)
3 | Adaptive Tactics | At 4th, -1 to the penalty for fighting defensively or Combat Expertise (-2 at 8th); a swift-action Sense Motive against a foe you attacked last round gives +2 attack or AC against it. | db=Adaptive Tactics (Ex)
2 | Confounding Duelist | At 10th, shatter confidence also suppresses competence and insight bonuses. | db=Confounding Duelist (Ex)
2 | Display Weapon Prowess | At 2nd, + half your level on Intimidate with Dazzling Display, +1 per sword feat you have; bonuses in dueling and performance combat. | db=Display Weapon Prowess (Ex)
2 | Quick Draw | Bonus feat at 1st; if you have it, Hidden Dueling School Dueling Mastery, or a combat feat if you have both. | db=Quick Draw
'''

FEEDERS = '''
4 | Fighter | Bonus feats for the four requirements; returns to fighter for Weapon Training and the Hidden Dueling School defender archetype stacks with defensive parry.
3 | Rogue (Unchained) | Free Weapon Finesse and Dex to damage; sneak attack stalls and the BAB jump is welcome.
3 | Swashbuckler | Same weapon style, and a bonus feat at 4th; deeds stall, and the Weapon Finesse requirement needs a ruling.
2 | Slayer | Full BAB and good skills, but only general feats to pay for the four requirements.
'''

PATH_ROUTE = 'Fighter 5'
PATH = dict(
    name='Dueling-sword master', rating=3, tags=['melee', 'defense'],
    pitch='A human fighter 5 who enters at 6th, fights with the Hidden Dueling School dueling sword in one hand, and returns to fighter for the last five levels.',
    online='Online at 6th (deft strike); defensive parry at 8th; saving slash at 11th; greater saving slash at 14th.',
    round='Full attack with the dueling sword for the parry bonus; open with Dazzling Display; demoralize after criticals with shatter confidence.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 12, Dex 18 (16 + 2), Con 14, Int 13, Wis 13, Cha 12.'),
           ('Classes', 'Fighter 5, Hidden Dueling School swordlord 10, fighter 5.'),
           ('Weapon', 'Hidden Dueling School dueling sword; a mithral chain shirt or another light armor.')],
    sequence=[['Fighter', 5], ['Hidden Dueling School Swordlord', 10], ['Fighter', 5]],
    multiclass='Fighter to 5, all ten swordlord levels, then fighter.',
    levels=[
        (1, 'Fighter 1: Weapon Finesse, Exotic Weapon Proficiency (Hidden Dueling School dueling sword) (bonus), Weapon Focus (Hidden Dueling School dueling sword) (human).'),
        (2, 'Fighter 2: Dazzling Display (bonus).'),
        (3, 'Fighter 3: Combat Expertise.'),
        (4, 'Fighter 4: Weapon Specialization (Hidden Dueling School dueling sword) (bonus).'),
        (5, 'Fighter 5: Dodge. Five ranks in Intimidate.'),
        (6, 'Hidden Dueling School swordlord 1: deft strike, Quick Draw (bonus).'),
        (7, 'Hidden Dueling School swordlord 2: Iron Will.'),
        (9, 'Hidden Dueling School swordlord 4: Improved Critical (Hidden Dueling School dueling sword).'),
        (11, 'Hidden Dueling School swordlord 6: Critical Focus.'),
        (13, 'Hidden Dueling School swordlord 8: Shatter Defenses.'),
        (15, 'Hidden Dueling School swordlord 10: Toughness.'),
        (16, 'Fighter 6: Combat Reflexes (bonus).'),
        (17, 'Fighter 7: Great Fortitude.'),
        (18, 'Fighter 8: Greater Weapon Focus (Hidden Dueling School dueling sword) (bonus).'),
        (19, 'Fighter 9: Deadly Stroke.'),
        (20, 'Fighter 10: Staggering Critical (bonus).'),
    ],
    items=[('Agile or keen Hidden Dueling School dueling sword', 'Keen widens the critical range for shatter confidence; deft strike already gives Dex to damage.'),
           ('Mithral chain shirt', 'Light armor with a high max Dex.'),
           ('Cloak of resistance', 'Your Fort and Will saves are poor.')],
    weak=['Four feats to enter, and two of them only exist for the entry.',
          'Everything needs the one sword and an empty off hand.',
          'Poor Fort save.'],
    eitr='Weapon Finesse, Exotic Weapon Proficiency and Combat Expertise are removed under EitR, so the entry needs a ruling ({{label:ask}} #{eitr}); '
         'Weapon Focus and Improved Critical cover the heavy blades group.',
    ask=[1],
)

EITR_INTRO = ('EitR hits the swordlord hard: two of its four required feats are removed, and adaptive tactics improves Combat Expertise, which EitR also removes.')
EITR_EXTRA = [
    ['Combat Expertise (adaptive tactics, sample 3rd)', 'Removed; Defensive Stance is a free option at BAB +1.', 'Adaptive tactics still helps fighting defensively; agree whether it applies to Defensive Stance ({{label:ask}} #{eitr}).', 'App. II'],
]
EITR_NOT = ['Skill requirements', 'Most class features']

ASK = [
    ('eitr', 'Swordlord entry under EitR',
     'EitR removes Weapon Finesse (Dex to hit is free with finesse and agile weapons) and Exotic Weapon Proficiency, but never mentions prestige classes. '
     'Agree what replaces them (EitR\'s swap table gives Agile Combatant for Weapon Finesse), how a character becomes proficient with the Hidden Dueling School dueling sword, '
     'and whether adaptive tactics reduces the Defensive Stance penalty.'),
    ('swash', 'Swashbuckler finesse as Weapon Finesse',
     'Swashbuckler finesse counts as Weapon Finesse "for purposes of meeting feat prerequisites"; a prestige class requirement is not a feat prerequisite. '
     'Agree before relying on it.'),
]
TRAPS = [
    ['Deft strike works with a buckler or off-hand weapon', 'No shield and no off-hand weapon, including armor spikes, unarmed strikes or natural weapons.'],
    ['Defensive parry works on every attack', 'Only when you make a full attack with the dueling sword.'],
    ['Saving slash stacks with fortification', 'It does not stack with fortification or similar effects.'],
    ['Shatter confidence ends a rage', 'It suppresses only morale bonuses; the rage and its other effects continue.'],
]
