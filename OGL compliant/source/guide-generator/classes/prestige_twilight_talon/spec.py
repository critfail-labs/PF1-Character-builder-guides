"""Twilight Talon: content. Rules from classes/prestige.md (builder-ref text, Adventurer's Guide)."""

NAME, PACKAGE, VERSION, MOTIF = 'Twilight Talon', 'prestige_twilight_talon', '1.0', 'sword'
TAGLINE = 'a short guide to the Twilight Talon prestige class, the Hidden Republic spy who fights with whatever is at hand, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Twilight Talon is a d8, 3/4-BAB spy prestige class with 6 + Int skills, good Will and sneak attack (+4d6 over ten levels). '
        'Its tattoo grants one spell-like ability a day at every even level (invisibility, glibness, modify memory, mislead), it hides in the '
        'middle of a fight with a swift-action Bluff, forges documents, and pulls gear from dead drops. In combat it makes improvised weapons '
        'deadly: bigger damage dice, a 19-20 threat range, and Critical Focus and Staggering Critical free. Entry needs a nonevil alignment, '
        'Catch Off-Guard, Twilight Tattoo, five skills and an invitation.')

GLANCE = [
    ('Role', 'Infiltrator who keeps a cover, hides mid-fight and stabs with a chair leg or a wine bottle.'),
    ('Best way in', 'Rogue 5 (enter at 6th): sneak attack, every skill is a class skill, and feats to spare.'),
    ('Strengths', 'Sneak attack keeps growing; 6 + Int skills; five once-a-day spell-like abilities at your character level; unassuming presence restealths as a swift action; two critical feats free.'),
    ('Weaknesses', 'Rogue talents stop and sneak attack grows slower (4d6 in ten levels against 5d6); the tattoo spells are once a day; improvised weapons are weak without the class features; you need an invitation.'),
]
BOTTOM = ('A fair pick for a spy campaign: a rogue enters at 6th, keeps sneak attack growing, and gets [[Enhanced Tattoo]] spells and '
          '[[Unassuming Presence]] for infiltration. A straight rogue hits harder; take this for the cover-and-intrigue tools.')

HOW = {
    'Alignment': 'Any nonevil.',
    'Feats': 'Catch Off-Guard (no prerequisite) and Twilight Tattoo (Wis 13, affiliated with the Twilight Talons): two feats.',
    'Skills': 'Bluff, Disguise and Stealth 5 ranks; Knowledge (local) and Linguistics 2 ranks: 5th level at the earliest.',
    'Special': 'A senior Hidden Eagle Order knight invites you: a story requirement to agree with your GM ({{label:ask}} #{invite}).',
}
ENTRY = dict(ranks={'Bluff': 5, 'Disguise': 5, 'Knowledge (local)': 2, 'Linguistics': 2, 'Stealth': 5}, feats=['Catch Off-Guard', 'Twilight Tattoo'],
             other=['any nonevil alignment', 'Wis 13 for Twilight Tattoo', 'an invitation from a senior Hidden Eagle Order knight'])

ROUTES = [
    dict(name='Rogue 5', how='Every skill is a class skill; sneak attack +3d6 keeps stacking; talents stall.', sequence=[['Rogue', 5]]),
    dict(name='Investigator 5', how='Every skill is a class skill; inspiration helps the many skill checks; extracts and talents stall.', sequence=[['Investigator', 5]]),
    dict(name='Slayer 5', how='Sneak attack +1d6 and studied target; Linguistics is cross-class.', sequence=[['Slayer', 5]]),
    dict(name='Bard 5', how='Bluff, Disguise, Stealth, Knowledge (local) and Linguistics are all class skills; casting and performances stall.', sequence=[['Bard', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. No spellcasting. d8, 3/4 BAB, good Will, 6 + Int skills.')
FEATURES = '''
4 | Enhanced Tattoo | At 2nd and every 2 levels, one spell-like ability a day at your character level: disguise self, invisibility, glibness, modify memory, mislead and more. | db=Enhanced Tattoo (Sp)
4 | Unassuming Presence | At 6th, 3/day, a swift-action Bluff against every enemy within 30 ft.; if all fail, Stealth as if you had concealment, + class level. | db=Unassuming Presence (Su)
4 | Sneak Attack | +1d6 at 1st, 4th, 7th and 10th, stacking with other sneak attack. | db=Sneak Attack
3 | Resourceful Agent | At 2nd, improvised weapons deal a step more damage; at 5th they threaten on 19-20 and you get Critical Focus; Staggering Critical at 9th. | db=Resourceful Agent (Ex)
2 | Dead Drop | At 5th, pay into a fund in town and later buy Core Rulebook gear from a cache in the wild. | db=Dead Drop (Ex)
2 | Eye for Detail | At 3rd, +8 on Linguistics checks to forge government documents. | db=Eye for Detail (Ex)
1 | Many Hats | Use Sense Motive in place of a Profession check near someone who has that Profession. | db=Many Hats (Ex)
'''

FEEDERS = '''
4 | Rogue | Every skill fits and sneak attack stacks; talents stall.
3 | Investigator | Every skill fits and inspiration helps; studied combat stalls.
3 | Slayer | Sneak attack and studied target; Linguistics is cross-class; talents stall.
2 | Vigilante | Social identity suits a spy; enters at 6th; talents stall.
2 | Bard | Social skills and Cha fit the tattoo DCs; casting stalls.
'''

PATH_ROUTE = 'Rogue 5'
PATH = dict(
    name='Hidden Republic infiltrator', rating=3, tags=['skills', 'melee'],
    pitch='A human rogue 5 who enters at 6th, takes all ten levels for the tattoo spells and improvised-weapon tricks, and finishes as a rogue.',
    online='Online at 6th (sneak attack +4d6); disguise self at 7th; Critical Focus at 10th; unassuming presence at 11th; Staggering Critical at 14th.',
    round='Stay hidden or in cover; strike a flat-footed foe with an improvised weapon for sneak attack; use unassuming presence to vanish again.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 14, Dex 18 (16 + 2), Con 12, Int 13, Wis 13, Cha 12.'),
           ('Classes', 'Rogue 5, Twilight Talon 10, rogue 5.'),
           ('Alignment', 'Any nonevil.')],
    sequence=[['Rogue', 5], ['Twilight Talon', 10], ['Rogue', 5]],
    multiclass='Rogue to 5, all ten Twilight Talon levels, then rogue.',
    levels=[
        (1, 'Rogue 1: Catch Off-Guard, Twilight Tattoo (human).'),
        (2, 'Rogue 2: fast stealth (talent).'),
        (3, 'Rogue 3: Skill Focus (Bluff).'),
        (4, 'Rogue 4: combat trick (talent); Combat Reflexes (bonus) from combat trick.'),
        (5, 'Rogue 5: Iron Will. 5 ranks in Bluff, Disguise and Stealth; 2 in Knowledge (local) and Linguistics.'),
        (6, 'Twilight Talon 1: sneak attack, many hats.'),
        (7, 'Twilight Talon 2: Improved Initiative. Enhanced tattoo (disguise self), resourceful agent.'),
        (8, 'Twilight Talon 3: eye for detail.'),
        (9, 'Twilight Talon 4: Dodge. Enhanced tattoo (invisibility).'),
        (10, 'Twilight Talon 5: Critical Focus (bonus) from resourceful agent. Dead drop.'),
        (11, 'Twilight Talon 6: Toughness. Enhanced tattoo (glibness), unassuming presence.'),
        (13, 'Twilight Talon 8: Improvised Weapon Mastery. Enhanced tattoo (modify memory).'),
        (14, 'Twilight Talon 9: Staggering Critical (bonus) from resourceful agent.'),
        (15, 'Twilight Talon 10: Lightning Reflexes. Enhanced tattoo (mislead).'),
        (17, 'Rogue 7: Great Fortitude.'),
        (19, 'Rogue 9: Improved Iron Will.'),
    ],
    items=[('Hat of disguise', 'Covers on demand, with the veil.'),
           ('Belt of physical might', 'Str for improvised weapons and Dex for Stealth.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Rogue talents and sneak attack grow slower for ten levels.',
          'Each tattoo spell-like ability is once a day.',
          'Improvised weapons depend on what is at hand.'],
    eitr='Under EitR, Catch Off-Guard\'s feat entry needs Unarmed Combatant and Dex 13 ({{label:ask}} #{cog}): take Unarmed Combatant and Catch Off-Guard at 1st and Twilight Tattoo at 3rd. Improvised Weapon Mastery then needs Unarmed Combatant and BAB +6, and only raises damage; Dodge includes Mobility.',
    ask=[1, 2],
)

EITR_INTRO = ('EitR merges Throw Anything into Catch Off-Guard, and its feat entry gives Catch Off-Guard new prerequisites, which can cost '
              'an extra feat on the way in. Twilight Tattoo is unchanged.')
EITR_EXTRA = [
    ['Improvised Weapon Mastery (sample build)', 'Needs Unarmed Combatant, Catch Off-Guard and BAB +6; only raises improvised weapon damage by a step (Catch Off-Guard already removes the penalties).',
     'Comes earlier, and its damage step may stack with resourceful agent\'s ({{label:ask}} #{cog}).', 'Table 2-2; feat entry'],
]
EITR_NOT = ['Skill and special requirements', 'Class features']

ASK = [
    ('invite', 'The Hidden Eagle Order knight invitation',
     'The class needs an invitation from a senior Hidden Eagle Order knight, and Twilight Tattoo needs you to be affiliated with the Twilight Talons. Agree with your GM how your character joins, and what the Talons expect in return.'),
    ('cog', 'Catch Off-Guard under EitR',
     'EitR\'s Table 1-1 lists no prerequisite for Catch Off-Guard, but its feat entry needs Unarmed Combatant and Dex 13. Agree which applies, and whether resourceful agent\'s damage step stacks with EitR\'s Improvised Weapon Mastery.'),
]
TRAPS = [
    ['Tattoo spells use your Twilight Talon level', 'They use your character level as caster level; the save DC is 10 + half your Talon level + Cha.'],
    ['Unassuming presence always hides you', 'You must beat every enemy within 30 ft. with the Bluff check, then still roll Stealth.'],
    ['Resourceful agent improves real weapons', 'Only improvised weapons.'],
    ['Dead drops have any item', 'Core Rulebook gear only, unless the GM allows more, and never more than the fund holds.'],
]
