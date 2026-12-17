"""Duelist: content. Rules from classes/prestige.md (builder-ref text, CRB pg. 382) and its official FAQ text."""

NAME, PACKAGE, VERSION, MOTIF = 'Duelist', 'prestige_duelist', '1.0', 'sword'
TAGLINE = 'a short guide to the duelist prestige class, the light-armored fencer, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The duelist is a full-BAB fencer in light or no armor: Intelligence to AC, her level to damage with a light or one-handed piercing weapon, '
        'parries and ripostes, and crippling criticals at 10th. It suits a clever, mobile front-liner, and it pays for the style with feats: Dodge, '
        'Mobility and Weapon Finesse are all required.')

GLANCE = [
    ('Role', 'Single-weapon melee in light armor, with a rapier or another light or one-handed piercing weapon; good AC from Dex and Int.'),
    ('Best way in', 'Fighter 6 (enter at 7th): BAB +6 and the bonus feats to pay for Dodge, Mobility and Weapon Finesse. Swashbuckler 6 enters at 7th too.'),
    ('Strengths', 'Full BAB and d10; canny defense adds up to +10 dodge AC (and touch AC, and CMD) without a max Dex limit; precise strike adds +1 damage per level.'),
    ('Weaknesses', 'Three feat prerequisites; one weapon in one hand (no off-hand weapon, no shield); precise strike and crippling critical fail against '
                   'creatures immune to critical hits; parry costs an attack.'),
]
BOTTOM = ('A good finish for a Dex and Int fencer who would otherwise stay fighter. Enter at 7th as a fighter 6, and keep fighter 4 after it for Weapon '
          'Training feats. Plan your Int score: [[Canny Defense]] is the class\'s best feature.')

HOW = {
    'Base Attack Bonus': '+6: full-BAB classes at 6th, a 3/4-BAB class (rogue, bard) at 8th.',
    'Skills': 'Two ranks each in Acrobatics and any Perform skill: cross-class ranks are fine, since only two are needed.',
    'Feats': 'Dodge (Dex 13), Mobility (Dodge) and Weapon Finesse. A fighter pays for them with bonus feats; an Unchained rogue gets Weapon Finesse free. '
             'A swashbuckler\'s finesse counts as Weapon Finesse only for feat prerequisites ({{label:ask}} #{swash}).',
}
ENTRY = dict(bab=6, ranks={'Acrobatics': 2, 'Perform': 2}, feats=['Dodge', 'Mobility', 'Weapon Finesse'])

ROUTES = [
    dict(name='Fighter 6', how='BAB +6 at 6th, and four bonus feats to spend on the three requirements. The standard route.', sequence=[['Fighter', 6]]),
    dict(name='Swashbuckler 6', how='BAB +6 at 6th. Strictly, swashbuckler finesse meets only feat prerequisites, so also take Weapon Finesse unless your GM allows it ({{label:ask}} #{swash}).',
         sequence=[['Swashbuckler', 6]]),
    dict(name='Ranger 6', how='BAB +6 at 6th; the three feats fit in general feat slots by 5th.', sequence=[['Ranger', 6]]),
    dict(name='Rogue (Unchained) 8', how='BAB +6 at 8th; finesse training gives Weapon Finesse free.', sequence=[['Rogue (Unchained)', 8]], free_feats=1),
    dict(name='Bard 8', how='BAB +6 at 8th; already has Perform. Inspire courage stops improving.', sequence=[['Bard', 8]]),
]

FEATURES_INTRO = ('Proficient with simple and martial weapons and light armor, but not shields. Most features need light or no armor, no shield, and a light or one-handed '
                  'piercing weapon. Minor features, not rated: enhanced mobility (3rd, +4 AC against attacks of opportunity for moving out of a threatened square), '
                  'acrobatic charge (6th, charge over difficult terrain), elaborate defense (7th, +1 dodge AC per 3 levels when fighting defensively) and no retreat '
                  '(9th, adjacent foes who withdraw provoke).')
FEATURES = '''
5 | Canny Defense | In light or no armor without a shield, add your Int bonus (up to your duelist level) as a dodge bonus to AC while wielding a melee weapon. Lost when you are denied your Dex bonus. Official FAQ: it adds to CMD and touch AC, and ignores armor's max Dex. | db=Canny Defense (Ex)
4 | Precise Strike | Add your duelist level to damage with a light or one-handed piercing weapon; no weapon in the other hand, no shield. Only against creatures with discernible anatomy; anything immune to critical hits is immune. | db=Precise Strike (Ex)
3 | Crippling Critical | At 10th, on a confirmed critical with your weapon, add one: -10 ft. speed, 1d4 Str or Dex damage, -4 on saves, -4 AC or 2d6 bleed, for 1 minute. | db=Crippling Critical (Ex)
3 | Improved Reaction | +2 initiative at 2nd, +4 at 8th; stacks with Improved Initiative. | db=Improved Reaction (Ex)
3 | Grace | At 4th, +2 competence bonus on Reflex saves in light or no armor and no shield. | db=Grace (Ex)
2 | Parry | At 2nd, give up one attack of a full attack; until your next turn, an immediate action attack roll can make one attack against you or an adjacent ally miss (-4 per size larger, -4 for an ally). Costs damage and your immediate action. | db=Parry (Ex)
2 | Riposte | At 5th, an attack of opportunity against a creature whose attack you parry, if it is in reach. | db=Riposte (Ex)
3 | Combat Reflexes | At 4th, the feat's benefit with a light or one-handed piercing weapon. Saves a feat if you had not taken it. |
2 | Deflect Arrows | At 9th, the feat's benefit with your weapon, with no free hand needed. |
'''

FEEDERS = '''
4 | Fighter | Bonus feats pay for the requirements, and enters at 7th; return to fighter after for Weapon Training feats.
3 | Swashbuckler | Same timing and the same weapons; deeds and panache stall. Whether swashbuckler finesse meets the requirement is a GM call.
3 | Rogue (Unchained) | Free Weapon Finesse and Dex to damage, but BAB +6 only at 8th; sneak attack stalls.
2 | Ranger | Full BAB and enters at 7th, but the three feats use general slots, and favored enemy and spells stall.
2 | Bard | Has Perform; enters at 9th and loses inspire courage progress.
2 | Magus | Enters at 9th; spell combat needs a free hand, which precise strike allows, but magus casting stops.
'''

PATH_ROUTE = 'Fighter 6'
PATH = dict(
    name='Rapier duelist', rating=3, tags=['melee', 'defense'],
    pitch='A human fighter 6 who enters at 7th, fights with a rapier at high AC, and returns to fighter for the last four levels.',
    online='Online at 4th (Weapon Specialization); enters at 7th; canny defense reaches your full Int bonus (+2) at duelist 2; crippling critical at 16th.',
    round='Full attack with the rapier, adding precise strike; parry when a big hit is coming. Keep foes in front of you; you have no shield.',
    build=[('Race', 'Human: a bonus feat and +2 Dex.'),
           ('Scores', 'Str 12, Dex 18 (16 + 2), Con 14, Int 14, Wis 13, Cha 10.'),
           ('Classes', 'Fighter 6, duelist 10, fighter 4.'),
           ('Weapon', 'Rapier (agile or keen later); a mithral chain shirt or another light armor.')],
    sequence=[['Fighter', 6], ['Duelist', 10], ['Fighter', 4]],
    multiclass='Fighter to 6, all ten duelist levels, then fighter.',
    levels=[
        (1, 'Fighter 1: Weapon Finesse, Dodge (B), Weapon Focus (rapier) (human).'),
        (2, 'Fighter 2: Mobility (B).'),
        (3, 'Fighter 3: Fencing Grace.'),
        (4, 'Fighter 4: Weapon Specialization (rapier) (B).'),
        (5, 'Fighter 5: Combat Expertise.'),
        (6, 'Fighter 6: Improved Initiative (B). Two ranks in Acrobatics and Perform by now.'),
        (7, 'Duelist 1: Iron Will. Canny defense, precise strike.'),
        (9, 'Duelist 3: Improved Critical (rapier).'),
        (11, 'Duelist 5: Critical Focus.'),
        (13, 'Duelist 7: Bleeding Critical.'),
        (15, 'Duelist 9: Lunge.'),
        (16, 'Duelist 10: crippling critical.'),
        (17, 'Fighter 7: Toughness.'),
        (18, 'Fighter 8: Greater Weapon Focus (rapier) (B).'),
        (19, 'Fighter 9: Great Fortitude.'),
        (20, 'Fighter 10: Staggering Critical (B).'),
    ],
    items=[('Mithral chain shirt', 'Light armor with a high max Dex; canny defense ignores max Dex anyway.'),
           ('Agile or keen rapier', 'Dex to damage (if not using Fencing Grace) or a wider critical range for the critical feats.'),
           ('Headband (Int)', 'Every +2 Int is +1 AC through canny defense, up to your duelist level.')],
    weak=['One weapon, no shield: you depend on AC from Dex and Int.',
          'Precise strike and crippling critical fail against creatures immune to critical hits.',
          'Parry spends an attack and your immediate action.'],
    eitr='Weapon Finesse and Mobility are removed, so this path needs the entry ruling ({{label:ask}} #{eitr}); Combat Expertise is removed '
         '(Defensive Stance is free), which frees a feat. Fencing Grace names Weapon Finesse and needs the same ruling.',
    ask=[1],
)

EITR_INTRO = ('The duelist is one of the prestige classes EitR affects most: two of its three required feats no longer exist.')
EITR_EXTRA = [
    ['Combat Expertise', 'Removed; Defensive Stance is free at BAB +1.', 'Frees the sample build\'s 5th-level feat.', 'App. I, II'],
    ['Fencing Grace', 'Not in EitR; names Weapon Finesse as a prerequisite.', 'Needs the same ruling as the entry requirement ({{label:ask}} #{eitr}).', 'Not covered'],
]
EITR_NOT = ['Class features', 'Base attack bonus and skill requirements']

FAQS = [
    ('Canny defense and CMD',
     'Since the Core Rulebook\'s 6th printing, canny defense is a dodge bonus to AC, so it adds to CMD (earlier printings said it did not).', ['Canny Defense']),
    ('Canny defense and armor\'s max Dex',
     'The Int bonus is not a Dex bonus, so armor\'s maximum Dex does not limit it. It applies to touch AC, and is lost whenever you are denied your Dex bonus.',
     ['Canny Defense']),
]

ASK = [
    ('eitr', 'Duelist entry under EitR',
     'EitR removes Mobility (merged into Dodge) and Weapon Finesse (Dex to hit is free with light and agile weapons) but never mentions prestige classes. '
     'Agree what replaces them: EitR\'s own swap table gives Spring Attack for Mobility and Agile Combatant for Weapon Finesse; the lightest ruling '
     'drops them and keeps Dodge.'),
    ('swash', 'Swashbuckler finesse as Weapon Finesse',
     'Swashbuckler finesse "counts as having the Weapon Finesse feat for purposes of meeting feat prerequisites". A prestige class requirement is not a '
     'feat prerequisite, so read strictly, a swashbuckler must still take Weapon Finesse. Many tables allow it; agree first.'),
]
TRAPS = [
    ['Canny defense adds all your Int bonus at once', 'At most 1 point per duelist level.'],
    ['Precise strike works with any finesse weapon', 'Only light or one-handed piercing weapons, with nothing in the other hand and no shield.'],
    ['Parry is free', 'You give up one attack in a full attack, then spend an immediate action and win an opposed attack roll.'],
    ['Precise strike stacks with the swashbuckler\'s precise strike', 'The texts do not say; each adds its own class level. Ask your GM before counting both.'],
    ['The duelist works in medium armor', 'Canny defense, enhanced mobility and grace need light or no armor and no shield.'],
]
