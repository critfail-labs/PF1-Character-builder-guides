"""Swashbuckler tome: playing the class. Panache economy, a deed quick reference, the numbers by level, skills, and tactics.

Deed costs and actions are from the deed texts in builder-ref (text/class-options.json, group swashbuckler-deeds). Class numbers (precise
strike, weapon training, nimble, charmed life) are from the class table and text. The damage column is worked out under the assumptions
printed with it; it is a guide, not a rule.
"""

# level, BAB, precise strike, weapon training, nimble, charmed life/day, average damage per rapier hit (Rapier Duelist path assumptions)
NUMBERS = [
    (1, '+1', '—', '—', '—', '—', '7.5'),
    (3, '+3', '+3', '—', '+1', '3', '10.5'),
    (5, '+5', '+5', '+1', '+1', '3', '17.5'),
    (7, '+7/+2', '+7', '+1', '+2', '4', '20.5'),
    (9, '+9/+4', '+9', '+2', '+2', '4', '24.5'),
    (11, '+11/+6/+1', '+11', '+2', '+3', '5', '27.5'),
    (13, '+13/+8/+3', '+13', '+3', '+3', '5', '33.5'),
    (15, '+15/+10/+5', '+15', '+3', '+4', '6', '36.5'),
    (17, '+17/+12/+7/+2', '+17', '+4', '+4', '6', '41.5'),
    (20, '+20/+15/+10/+5', '+20', '+4', '+5', '7', '44.5'),
]


def play(g, ask):
    c = g.chapter('Playing a Swashbuckler', 'Panache economy, a deed quick reference, the numbers by level, skills and tactics', key='play')
    c.bottom('Hold 1 panache at all times: it keeps precise strike, initiative, evasive and the other "while you have 1 panache" deeds on. '
             'Spend the rest on opportune parry and riposte and on a doubled precise strike. Earn it back with crits (weapon training gives '
             'Improved Critical) and killing blows on real threats.')

    c.h('The panache economy')
    c.table(['Where panache comes from', 'How much'], [
        ['Start of the day', 'Cha modifier (minimum 1); the usual cap is the same number.'],
        ['Confirmed critical hit', '1, with a light or one-handed piercing melee weapon, against a foe that is not helpless or unaware and has '
                                   'at least half your character level in Hit Dice. Archetypes change the weapon (the Flying Blade\'s dagger, '
                                   'the Inspired Blade\'s rapier only).'],
        ['Killing blow', '1, on the same terms (dropping a foe to 0 or fewer hit points). The Inspired Blade gets none; the Whirling Dervish '
                         'only from evil outsiders, undead or nonlethal damage; the Guiding Blade from her allies\' kills.'],
        ['[[Extra Panache]]', '+2 at the start of the day and +2 to the cap, each time you take it.'],
        ['[[Plume of Panache]]', '1 point once a day, for a deed.'],
        ['Favored class bonus', 'Human, elf or kitsune: +1/4 point a level (+5 at 20th).'],
        ['Grit', 'Grit and panache are one pool for a character with both.'],
    ], [0.3, 0.7], small=True)
    c.callout('tip', 'When you are full, spend',
              'Panache can\'t usually go above the cap, so a crit or kill while you are full is wasted. At the cap, spend a point on a doubled '
              'precise strike or a parry before your next crit lands.')

    c.h('Deed quick reference')
    c.p('"Hold 1" means the deed works while you have at least 1 panache, at no cost. Costs marked * can\'t be reduced by [[Signature Deed]].',
        'small')
    c.table(['Lvl', 'Deed', 'Cost', 'Action', 'In one line'], [
        ['1', 'Derring-do', '1', 'none (after the roll)', '+1d6 (exploding) on Acrobatics, Climb, Escape Artist, Fly, Ride or Swim.'],
        ['1', 'Dodging panache', '1', 'immediate', 'Move 5 ft. and add Cha to AC against one melee attack.'],
        ['1', 'Opportune parry and riposte', '1*', 'immediate, uses an AoO', 'Beat the attack roll to make it miss; riposte with 1 left.'],
        ['3', 'Kip-up', 'hold 1, or 1', 'move, or swift for 1', 'Stand from prone without provoking.'],
        ['3', 'Menacing swordplay', 'hold 1', 'swift, after a hit', 'Demoralize the foe you hit.'],
        ['3', 'Precise strike', 'hold 1 (1* to double)', 'free; swift to double', '+swashbuckler level damage with your blade.'],
        ['3', 'Swashbuckler initiative', 'hold 1', '—', '+2 initiative; draw with Quick Draw as you roll.'],
        ['7', 'Superior feint', 'hold 1', 'standard', 'Miss on purpose; the foe loses its Dex bonus to AC.'],
        ['7', 'Swashbuckler\'s grace', 'hold 1', '—', 'Full speed while tumbling through threatened squares.'],
        ['7', 'Targeted strike', '1', 'full-round', 'One attack that disarms, confuses, trips or staggers.'],
        ['11', 'Bleeding wound', '1 or 2', 'free, on a hit', 'Bleed equal to Dex, or 1 point of ability bleed for 2.'],
        ['11', 'Evasive', 'hold 1', '—', 'Evasion, uncanny dodge, improved uncanny dodge.'],
        ['11', 'Subtle blade', 'hold 1', '—', 'Immune to disarm, steal and sunder of your blade.'],
        ['15', 'Dizzying defense', '1', 'swift', 'Fight defensively with +4 dodge and only –2 to attack.'],
        ['15', 'Perfect thrust', 'hold 1', 'full-round', 'One attack against touch AC that ignores all DR.'],
        ['15', 'Swashbuckler\'s edge', 'hold 1', '—', 'Take 10 on derring-do skills under pressure.'],
        ['19', 'Cheat death', 'all (at least 1)', '—', 'Drop to 1 hit point instead of 0 or below.'],
        ['19', 'Deadly stab', '1', 'on a confirmed crit', 'Fort save or die (no panache back from that crit).'],
        ['19', 'Stunning stab', '2', 'on a hit', 'Fort save or stunned 1 round.'],
    ], [0.06, 0.24, 0.14, 0.2, 0.36], small=True)

    c.h('Level by level')
    c.p('What a single-classed swashbuckler gets at each level (class table and text) and what most builds do with it. Feats follow the Rapier '
        'Duelist path; see [[ch:build-paths]] for others.', 'small')
    c.table(['Lvl', 'You gain', 'What to do with it'], [
        ['1', 'Panache, swashbuckler finesse, derring-do, dodging panache, opportune parry and riposte', 'Weapon Focus and Fencing Grace (or '
              'Slashing Grace); a rapier and buckler. Parry only big hits: your pool is 2 or 3.'],
        ['2', 'Charmed life 3/day', 'Save it for Will saves against domination and Fortitude saves against poison.'],
        ['3', 'Precise strike, menacing swordplay, swashbuckler initiative, kip-up; nimble +1', 'Your damage arrives. Never drop below 1 panache '
              'from now on. Combat Reflexes for more parries.'],
        ['4', 'Bonus combat feat', 'Weapon Specialization (your levels count as fighter levels).'],
        ['5', 'Weapon training +1 and Improved Critical', 'A rapier threatens on 15–20: panache comes back often. Buy a +1 weapon.'],
        ['6', 'Charmed life 4/day', 'Plume of Panache and a cloak if you haven\'t yet.'],
        ['7', 'Superior feint, swashbuckler\'s grace, targeted strike; nimble +2', 'Targeted strike (1 panache) disarms, trips, confuses or staggers '
              'in one attack. Extra Panache.'],
        ['8', 'Bonus combat feat', 'Greater Weapon Focus; a +2 Dex belt.'],
        ['9', 'Weapon training +2', 'Critical Focus: crits confirm, panache returns.'],
        ['10', 'Charmed life 5/day', 'Winged boots or another way to reach flyers.'],
        ['11', 'Bleeding wound, evasive, subtle blade; nimble +3', 'Evasion and uncanny dodge while you hold 1 panache. Iron Will.'],
        ['12', 'Bonus combat feat', 'Greater Weapon Specialization.'],
        ['13', 'Weapon training +3', 'A critical feat (Staggering Critical).'],
        ['14', 'Charmed life 6/day', 'Critical Mastery is open now if you have two critical feats.'],
        ['15', 'Dizzying defense, perfect thrust, swashbuckler\'s edge; nimble +4', 'Perfect thrust plus a doubled precise strike ends a foe '
               'with high AC or DR.'],
        ['16', 'Bonus combat feat', 'Blinding Critical.'],
        ['17', 'Weapon training +4', 'A +5 total weapon.'],
        ['18', 'Charmed life 7/day', 'Improved Iron Will.'],
        ['19', 'Cheat death, deadly stab, stunning stab; nimble +5', 'Stunning stab (2 panache) on a big foe; deadly stab on a crit.'],
        ['20', 'Bonus combat feat, swashbuckler weapon mastery (or an alternate capstone)', 'Critical Mastery; every threat is a crit.'],
    ], [0.06, 0.42, 0.52], small=True)

    c.h('The numbers by level')
    c.p('Average damage per hit is for the Rapier Duelist path: rapier 1d6, Dex modifier to damage ([[Fencing Grace]]) rising from +4 to +8 '
        'with increases and a belt, precise strike, weapon training, [[Weapon Specialization]] from 4th and its greater version from 12th, and '
        'an assumed weapon enhancement of +1 at 5th rising to +5 at 17th. A doubled precise strike adds the precise strike number once more.',
        'small')
    c.table(['Level', 'Attacks (BAB)', 'Precise strike', 'Weapon training', 'Nimble', 'Charmed life', 'Avg. per hit'],
            [list(map(str, r)) for r in NUMBERS], [0.09, 0.21, 0.14, 0.14, 0.1, 0.13, 0.19], small=True)

    c.h('Skills')
    c.p('4 + Int ranks a level. Class skills: Acrobatics, Bluff, Climb, Craft, Diplomacy, Escape Artist, Intimidate, Knowledge (local), Knowledge '
        '(nobility), Perception, Perform, Profession, Ride, Sense Motive, Sleight of Hand and Swim. Derring-do adds its die to Acrobatics, Climb, '
        'Escape Artist, Fly, Ride and Swim.', 'small')
    c.rated('skill', '''
5 | Acrobatics | Tumble past foes without provoking, stand up, jump; derring-do and swashbuckler's grace make it your signature skill. | ref=no
4 | Perception | The most-rolled skill in the game, and a class skill for you. | ref=no
4 | Intimidate | Menacing swordplay and Dazzling Display use it; shaken foes are easier to hit and to parry. | ref=no
4 | Bluff | Feints (superior feint doesn't need it, Improved Feint does) and lies. Cha-based. | ref=no
3 | Sense Motive | Spot lies and feints; the Student of War and Hidden Dueling School Swordlord want ranks. | ref=no
3 | Diplomacy | Be the party face. Cha-based. | ref=no
2 | Climb and Swim | Derring-do adds to both. A few ranks for adventure use. | ref=no
2 | Escape Artist | Escape grapples with derring-do. Light-armored duelists get grappled. | ref=no
2 | Perform | 2 ranks for the Duelist; dance for Dervish Dance and the Shadowdancer. | ref=no
2 | Sleight of Hand | Hide a blade (the Veiled Blade) or steal (the Dashing Thief). | ref=no
1 | Knowledge (local or nobility) | Useful in cities and courts; 1 rank each for the class-skill bonus. | ref=no
1 | Ride | Derring-do adds to it, but the class has nothing for mounted combat. | ref=no
''')

    c.h('Tactics')
    c.table(['Situation', 'What to do'], [
        ['A foe immune to precise strike', 'Oozes, elementals, most undead and constructs. Use [[Structural Strike]] (one attack, standard '
                                           'action), the Hilt Hammer renowned deed. Targeted strike fails too (same immunity). Defend '
                                           'an ally and let others deal damage.'],
        ['A big single foe', 'Full attack with precise strike; parry its best attack each round (–2 per size larger on your roll). Combat '
                             'Reflexes gives more parries, but each costs 1 panache.'],
        ['Many weak foes', 'Kills refill panache only from foes with at least half your character level in Hit Dice. Don\'t spend freely '
                           'against mooks; save points for the boss.'],
        ['Spellcasters and save effects', 'Charmed life before the roll (immediate action). Keep at least one use for Will saves against '
                                          'domination: a charmed swashbuckler is a party killer.'],
        ['You are prone or grappled', 'Kip-up stands you up without provoking. Escape Artist with derring-do gets you out of grapples.'],
        ['Flying or ranged foes', 'Carry daggers to throw (precise strike within 30 ft.) or a composite bow; buy [[Winged Boots]] by 10th.'],
    ], [0.27, 0.73], small=True)
