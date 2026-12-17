"""Hidden Consortium Agent: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide, Paths of Prestige pg. 8)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Consortium Agent', 'prestige_aspis_agent', '1.0', 'book'
TAGLINE = 'a short guide to the Hidden Consortium agent prestige class, the trap-setting fortune hunter, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 2

LEAD = ('The Hidden Consortium agent is the Hidden Consortium\'s field operative: a skill-heavy rogue type with a whip, trap sense and trapfinding, sneak attack, '
        'a choice of agency secrets, and the odd trick of rigging traps to spring on enemies. Its entry needs seven skills at 5 ranks, and most of its '
        'features matter only around traps, so it is a niche pick.')

GLANCE = [
    ('Role', 'Skill-monkey and trap specialist with a whip, some sneak attack and social tricks.'),
    ('Best way in', 'Bard 5 (enter at 6th): proficient with the whip, casts detect secret doors, and has the skill points for 35 ranks.'),
    ('Strengths', 'Agency secrets are flexible (rogue talents, bard caster levels, extra performance levels); trapfinding stacks; crucial taunt banks a feint or demoralize for later; mask alignment.'),
    ('Weaknesses', 'Seven skills at 5 ranks; ambush traps need a trap already in place; only +3d6 sneak attack; no spellcasting advance except through master caster; d8 and 3/4 BAB.'),
]
BOTTOM = ('Worth it only in a trap-heavy or Hidden Consortium-focused campaign. A bard 5 enters at 6th and keeps some casting through [[Agency Secrets]] (master caster). '
          'Otherwise a rogue or bard does the same job better.')

HOW = {
    'Skills': 'Appraise, Bluff, Craft (traps), Disable Device, Intimidate, Knowledge (history) and Perception, 5 ranks each: 35 ranks by 5th level. '
              'A human bard or rogue with Int 14 has enough.',
    'Special': 'Whip proficiency (bards have it; others need Exotic Weapon Proficiency), and either trap sense (core rogue or barbarian 3rd) '
               'or the ability to cast detect secret doors (a 1st-level bard, sorcerer and wizard spell).',
}
ENTRY = dict(ranks={'Appraise': 5, 'Bluff': 5, 'Craft (traps)': 5, 'Disable Device': 5, 'Intimidate': 5, 'Knowledge (history)': 5, 'Perception': 5},
             other=['proficient with the whip', 'trap sense or detect secret doors'])

ROUTES = [
    dict(name='Bard 5', how='Whip proficiency, detect secret doors, and 6 + Int skill points. The standard route.', sequence=[['Bard', 5]]),
    dict(name='Rogue 5', how='Trap sense at 3rd and 8 + Int skills; spend a feat on Exotic Weapon Proficiency (whip). The core rogue, since the Unchained rogue has no trap sense.',
         sequence=[['Rogue', 5]], extra_feats=1),
    dict(name='Wizard 5', how='Detect secret doors is a wizard spell, but the whip and 35 ranks are costly.', sequence=[['Wizard', 5]], extra_feats=1),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies, and no spellcasting advance. Remote activation (8th) works ambush trap from 30 feet away; '
                  'improved trap sense (7th) adds trap sense to all saves against trap effects.')
FEATURES = '''
4 | Agency Secrets | Five, at 2nd, 4th, 6th, 8th and 10th: master caster (+1 bard, inquisitor or mesmerist level, twice), a rogue talent (levels stack), exotic performance (+1 effective bard level for performances), a vigilante talent, hidden stash, shrunken smuggle, conceal thoughts, bluster, or a bonus feat from a short list. | db=Agency Secrets
3 | Crucial Taunt | At 5th, + half your level on feints, demoralize and dirty tricks, and you can delay a success\'s effect for up to a day per level, triggering it as an immediate action within 60 feet. | db=Crucial Taunt (Ex)
3 | Sneak Attack | +1d6 at 3rd, 6th and 9th, stacking with other sneak attack. | db=Sneak Attack (Ex)
3 | Trapfinding | As the rogue\'s; levels stack with other trapfinding. | db=Trapfinding (Ex)
3 | Mask Alignment | At 2nd, detect as any alignment or none; at 6th, identify alignment effects on you and mask as an immediate action; at 10th, be treated as the false alignment by magic. | db=Mask Alignment (Su)
2 | Ambush Trap | At 3rd, rig a mechanical trap you built or beat by 10 to fire as a move action when you are adjacent, with your trap sense and sneak attack added. | db=Ambush Trap (Ex)
2 | Trap Sense | +1 AC and Reflex against traps, +1 at 4th and every 3 levels; stacks with other trap sense. | db=Trap Sense (Ex)
'''

FEEDERS = '''
3 | Bard | Whip, detect secret doors and skills; master caster and exotic performance keep some bard progress.
3 | Rogue | Trap sense, trapfinding and sneak attack stack; the rogue talent secret keeps talents coming.
2 | Vigilante | The vigilante agent secret keeps talents; needs the whip and detect secret doors or trap sense from elsewhere.
1 | Wizard | Detect secret doors only; the skills and whip cost too much.
'''

PATH_ROUTE = 'Bard 5'
PATH = dict(
    name='Consortium operative', rating=2, tags=['skills', 'face', 'support'],
    pitch='A human bard 5 who enters at 6th, keeps bard casting alive with master caster, and finishes as a bard.',
    online='Online at 6th (trapfinding); sneak attack at 8th; crucial taunt at 10th.',
    round='Bard performance and spells first; feint or demoralize with crucial taunt; whip from reach; spring a rigged trap when foes walk into it.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 14, Con 14, Int 14, Wis 10, Cha 18 (16 + 2).'),
           ('Classes', 'Bard 5, Hidden Consortium agent 10, bard 5.'),
           ('Gear', 'Whip and rapier, chain shirt, masterwork thieves\' tools.')],
    sequence=[['Bard', 5], ['Hidden Consortium Agent', 10], ['Bard', 5]],
    multiclass='Bard to 5, all ten agent levels, then bard.',
    levels=[
        (1, 'Bard 1: Improved Initiative, Combat Reflexes (human). Detect secret doors as a spell known.'),
        (3, 'Bard 3: Lingering Performance.'),
        (5, 'Bard 5: Weapon Focus (whip). Five ranks in all seven skills.'),
        (6, 'Hidden Consortium agent 1: trap sense, trapfinding.'),
        (7, 'Hidden Consortium agent 2: Whip Mastery. Agency secret: master caster.'),
        (9, 'Hidden Consortium agent 4: Toughness. Agency secret: master caster.'),
        (11, 'Hidden Consortium agent 6: Iron Will. Agency secret: exotic performance.'),
        (13, 'Hidden Consortium agent 8: Extra Performance. Agency secret: hidden stash.'),
        (15, 'Hidden Consortium agent 10: Lightning Reflexes. Agency secret: conceal thoughts.'),
        (17, 'Bard 7: Spell Focus (enchantment).'),
        (19, 'Bard 9: Great Fortitude.'),
    ],
    items=[('Masterwork thieves\' tools', 'Disable Device for ambush traps.'),
           ('Headband of alluring charisma', 'Bluff, Intimidate and bard spells.'),
           ('Agile whip', 'Dex to damage, if your GM allows the agile property on a whip.')],
    weak=['Bard casting stalls except for the two master caster picks.',
          'Ambush traps need a trap already in the room.',
          'Seven skills at 5 ranks crowd out everything else.'],
    eitr='Under EitR, Exotic Weapon Proficiency is gone, so whip proficiency comes from Weapon Proficiency (the flail group) ({{label:ask}} #{whip}).',
    ask=[1],
)

EITR_INTRO = ('EitR touches the Hidden Consortium agent through its whip requirement and one agency secret.')
EITR_EXTRA = [
    ['Exotic Weapon Proficiency (whip, for entry)', 'Removed; Weapon Proficiency gives one fighter weapon group.', 'A non-bard gets the whip through Weapon Proficiency ({{label:ask}} #{whip}).', 'App. I; Table 2-1'],
    ['Combat Expertise (agency secret bonus feat list)', 'Removed; Defensive Stance is free at BAB +1.', 'One choice on the bonus feat list no longer exists.', 'App. I, II'],
]
EITR_NOT = ['Skill requirements', 'Class features']

ASK = [
    ('whip', 'Whip proficiency under EitR',
     'EitR removes Exotic Weapon Proficiency and gives Weapon Proficiency for a whole fighter weapon group. Agree which group the whip is in, and that it meets the requirement.'),
    ('traps', 'Traps in the campaign',
     'Ambush trap, remote activation and trap sense need traps in play. Ask your GM how often you will find or build them.'),
]
TRAPS = [
    ['An Unchained rogue has trap sense', 'It has danger sense instead; take detect secret doors or a core rogue level.'],
    ['Ambush trap works on any trap', 'Only a mechanical trap you built, or bypassed by beating its Disable Device DC by 10.'],
    ['Master caster gives a full bard level', 'Only spells per day, spells known and caster level, +1 each time (twice at most).'],
    ['Mask alignment protects from alignment effects at once', 'Only from 10th; before that it fools detection only.'],
]
