"""Hidden Halfling Railroad Tiller: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Halfling Railroad Tiller', 'prestige_bellflower_tiller', '1.1', 'leaf'
TAGLINE = 'a short guide to the Hidden Halfling Railroad tiller prestige class, the guide who smuggles people to freedom, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 2

LEAD = ('The Hidden Halfling Railroad tiller leads a "crop" of allies through danger: better aid another for them, a growing bonus against anything that '
        'threatens them, three bonus teamwork feats, some sneak attack, and trusted contacts in chosen towns. It is a team-support skirmisher whose '
        'teamwork feats only work if allies share them, so it fits a coordinated party or a smuggling campaign best.')

GLANCE = [
    ('Role', 'Skirmisher, guide and team-support rogue for a group that travels together.'),
    ('Best way in', 'Unchained rogue 5 (enter at 6th): sneak attack +2d6 at 3rd, and Disguise, Stealth and Survival ranks. Vigilante 5 also enters at 6th.'),
    ('Strengths', 'Scarecrow grows to +5 attack and damage against foes that threaten your crop; three bonus teamwork feats; +1d6 sneak attack every 3 levels; favored barns give safe houses and skill bonuses.'),
    ('Weaknesses', 'Teamwork feats need allies who have them too; chaotic good only; d8 and 3/4 BAB; favored barns only work inside chosen communities.'),
]
BOTTOM = ('Best in a campaign about smuggling people out of danger, with allies willing to share teamwork feats. A rogue 5 enters at 6th; build around '
          '[[Scarecrow]] and [[Crop Guardian]]. Elsewhere, a straight rogue or vigilante is usually stronger.')

HOW = {
    'Alignment': 'Chaotic good.',
    'Feats': 'Any two teamwork feats. Paired Opportunists and Escape Route have no prerequisites; Precise Strike needs Dex 13 and BAB +1.',
    'Skills': 'Disguise 5, Stealth 5 and Survival 5 ranks (so 5th level), and Knowledge (local) 3.',
    'Special': 'Sneak attack +2d6 (rogue or ninja 3rd, slayer 6th) or any two vigilante talents (vigilante 4th).',
}
ENTRY = dict(ranks={'Disguise': 5, 'Knowledge (local)': 3, 'Stealth': 5, 'Survival': 5}, more_feats=2,
             features=[('Sneak attack +2d6 or two vigilante talents', {'Rogue': 3, 'Rogue (Unchained)': 3, 'Ninja': 3, 'Slayer': 6, 'Vigilante': 4})],
             other=['chaotic good'])

ROUTES = [
    dict(name='Rogue (Unchained) 5', how='Sneak attack +2d6 at 3rd; all the skills are class skills except Survival. The standard route.', sequence=[['Rogue (Unchained)', 5]]),
    dict(name='Vigilante 5', how='Two vigilante talents by 4th; crop guardian stacks with the Hidden Halfling Railroad harvester archetype\'s crop vigilance.', sequence=[['Vigilante', 5]]),
    dict(name='Slayer 6', how='Sneak attack +2d6 at 6th; Survival is a class skill, but entry is a level later.', sequence=[['Slayer', 6]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies, and no spellcasting advance. Swift sower (1st) adds +10 feet (+20 at 6th) to overland speed '
                  'for you and your crop. Hidden Halfling Railroad crop (1st): a standard action makes up to 3 + Cha allies within 30 feet (60 at 7th) your crop.')
FEATURES = '''
4 | Scarecrow | At 2nd, +1 morale on attack and damage against creatures that threaten attacks of opportunity on your crop, +1 every 2 levels to +5 at 10th. | db=Scarecrow (Ex)
4 | Teamwork Feat | Bonus teamwork feats at 2nd, 6th and 10th. | db=Teamwork Feat
3 | Sneak Attack | +1d6 at 3rd, 6th and 9th, stacking with other sneak attack. | db=Sneak Attack
3 | Crop Guardian | At 2nd, aid another gives a crop member +3 instead of +2; stacks with vigilante levels for crop vigilance. | db=Crop Guardian (Ex)
3 | Favored Barn | At 5th, 7th and 9th, a community where you get +2 initiative and +2 Knowledge (local), Perception, Stealth and Survival (half for your crop), leave no trail, and always find a safe house. | db=Favored Barn (Ex)
'''

FEEDERS = '''
3 | Rogue (Unchained) | Sneak attack stacks, finesse training keeps working; rogue talents stall.
3 | Vigilante | Talents meet the entry, and the Hidden Halfling Railroad harvester archetype stacks with crop guardian.
2 | Slayer | Full BAB and Survival, but enters at 7th.
2 | Ninja | Sneak attack +2d6 at 3rd; ki tricks stall.
'''

PATH_ROUTE = 'Rogue (Unchained) 5'
PATH = dict(
    name='Freedom runner', rating=2, tags=['skills', 'melee', 'support'],
    pitch='A human Unchained rogue 5 who enters at 6th, leads a crop of allies with shared teamwork feats, and finishes as a rogue.',
    online='Online at 6th (Hidden Halfling Railroad crop); scarecrow at 7th; first favored barn at 10th; +5 scarecrow at 15th.',
    round='Designate the crop before the fight; flank with crop members using Paired Opportunists and Outflank; hit foes that threaten them for scarecrow damage.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 18 (16 + 2), Con 12, Int 14, Wis 13, Cha 14.'),
           ('Classes', 'Rogue (Unchained) 5, Hidden Halfling Railroad tiller 10, rogue 5.'),
           ('Weapon', 'Rapier with finesse training; a short bow; a chain shirt.')],
    sequence=[['Rogue (Unchained)', 5], ['Hidden Halfling Railroad Tiller', 10], ['Rogue (Unchained)', 5]],
    multiclass='Rogue to 5, all ten tiller levels, then rogue.',
    levels=[
        (1, 'Rogue 1: Paired Opportunists, Escape Route (human).'),
        (3, 'Rogue 3: Precise Strike. Sneak attack +2d6.'),
        (5, 'Rogue 5: Improved Initiative. Five ranks in Disguise, Stealth and Survival.'),
        (6, 'Hidden Halfling Railroad tiller 1: Hidden Halfling Railroad crop, swift sower.'),
        (7, 'Hidden Halfling Railroad tiller 2: Outflank, Shake It Off (bonus). Scarecrow +1.'),
        (9, 'Hidden Halfling Railroad tiller 4: Toughness.'),
        (11, 'Hidden Halfling Railroad tiller 6: Iron Will, Coordinated Defense (bonus).'),
        (13, 'Hidden Halfling Railroad tiller 8: Combat Reflexes.'),
        (15, 'Hidden Halfling Railroad tiller 10: Lightning Reflexes, Swap Places (bonus). Scarecrow +5.'),
        (17, 'Rogue 7: Great Fortitude.'),
        (19, 'Rogue 9: Weapon Focus (rapier).'),
    ],
    items=[('Headband of alluring charisma', 'A bigger crop (3 + Cha allies).'),
           ('Hat of disguise', 'Disguise is half your job.'),
           ('Cloak of elvenkind', 'Stealth for you; the class is about moving unseen.')],
    weak=['Teamwork feats do nothing unless allies have them too.',
          'Rogue talents stop for ten levels.',
          'Favored barns only help inside chosen towns.'],
    eitr='',  # nothing depends on EitR: the path page says 'No change' and the EitR table leaves the path out
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the Hidden Halfling Railroad tiller: teamwork feats are unchanged, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('team', 'Teamwork feats for the party',
     'The class gives teamwork feats but no way to share them. Agree with the other players whether they will take matching teamwork feats, or whether a cavalier '
     'ally can share them with tactician. A hunter\'s tactics shares only with its companion, and an inquisitor\'s solo tactics only helps the inquisitor.'),
    ('barn', 'Favored barns in the campaign',
     'Favored barns need communities of 100 or more people that you will visit. Agree which towns matter before you choose them.'),
]
TRAPS = [
    ['Your crop can be anywhere', 'Crop members must stay within 30 feet (60 at 7th) or be designated again.'],
    ['Scarecrow works against every foe', 'Only against creatures that threaten attacks of opportunity against a crop member.'],
    ['Crop guardian stacks with other aid another boosts', 'It sets the bonus at +3 for crop members; it is not an extra +1.'],
    ['Favored barn bonuses grow everywhere', 'Each new barn adds +2 to one chosen community\'s bonuses only.'],
]
