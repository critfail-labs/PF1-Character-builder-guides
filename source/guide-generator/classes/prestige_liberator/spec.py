"""Liberator: content. Rules from classes/prestige.md (builder-ref text, Second Darkness Player's Guide; D&D 3.5-era)."""

NAME, PACKAGE, VERSION, MOTIF = 'Liberator', 'prestige_liberator', '1.0', 'axe'
TAGLINE = 'a short guide to the Liberator prestige class, the chain-breaking rescuer of slaves, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 2

LEAD = ('[3.5e-era] The Liberator is a full-BAB, d10 rescuer with good Fortitude and 2 + Int skills. It rallies allies with a morale '
        'bonus, picks locks and slips bonds, sunders quietly and ignores half of an object\'s hardness, catches slavers flat-footed, '
        'resists poison and domination, and ends with permanent freedom of movement. It was written before the MathFinder RPG and uses '
        '3.5 skills such as Open Lock, so your GM must convert it ({{label:ask}} #{convert}). Entry needs BAB +5, three feats and 6 ranks in two skills.')

GLANCE = [
    ('Role', 'Two-handed sunderer and rescuer who frees prisoners and rallies allies.'),
    ('Best way in', 'Fighter 6 (enter at 7th): BAB +5 and the three feats come easily; the 6 skill ranks set the timing.'),
    ('Strengths', 'Full BAB and d10; to the rescue gives allies +1 to hit and +4 against fear; a free re-save against charm and compulsion at 7th; permanent freedom of movement at 10th.'),
    ('Weaknesses', '3.5-era rules that need conversion; two cross-class skills for most fighters; sunder is niche; few combat features; only one bonus feat.'),
]
BOTTOM = ('A niche pick for a slave-freeing campaign: enter at 7th as a fighter 6, take all ten levels for [[Steely Resolve]] and '
          'permanent freedom of movement, and use [[To the Rescue]] to lift allies. Agree the conversion with your GM first.')

HOW = {
    'Alignment': 'Any nonlawful.',
    'Base Attack Bonus': '+5: 5th level for a full-BAB class.',
    'Skills': 'Escape Artist 6 ranks and Open Lock 6 ranks: 6th level at the earliest. Open Lock is not a MathFinder skill; the usual conversion is Disable Device ({{label:ask}} #{convert}).',
    'Feats': 'Improved Sunder (Str 13, Power Attack, BAB +1), Power Attack and Stealthy: three feats.',
}
ENTRY = dict(bab=5, ranks={'Escape Artist': 6, 'Disable Device': 6}, feats=['Improved Sunder', 'Power Attack', 'Stealthy'],
             other=['any nonlawful alignment'])

ROUTES = [
    dict(name='Fighter 6', how='BAB +5 and bonus feats; Escape Artist and Disable Device are cross-class.', sequence=[['Fighter', 6]]),
    dict(name='Brawler 6', how='Full BAB and bonus feats; Escape Artist is a class skill; martial flexibility stalls.', sequence=[['Brawler', 6]]),
    dict(name='Rogue 7', how='Both skills are class skills; BAB +5 waits until 7th; sneak attack stalls.', sequence=[['Rogue', 7]]),
]

FEATURES_INTRO = ('No new proficiencies and no spellcasting. At 10th, freedom of movement (not in the reference feature list, so not rated here; '
                  'worth 4): permanent freedom of movement that cannot be dispelled, and once a day for others. d10, full BAB, good Fortitude, 2 + Int skills.')
FEATURES = '''
4 | Steely Resolve | At 7th, a failed save against charm or compulsion can be retried 1 round later, once per effect. | db=Steely Resolve (Ex)
3 | To the Rescue | A standard action gives allies within 30 ft. +1 morale on attacks, +4 on Escape Artist and +4 against fear for 3 + Cha rounds. | db=To the Rescue (Su)
3 | Slaver’s Ruin | At 5th, a foe engaged in slavery is flat-footed against your next attack ({{label:ask}} #{ruin}). | db=Slaver’s Ruin (Ex)
2 | Greater Sunder | At 6th, ignore half an object\'s hardness, and +2 morale on sunder attempts. | db=Greater Sunder (Ex)
2 | Lockbreaker | At 2nd, + half class level on Open Lock, and on Escape Artist against bindings. | db=Lockbreaker (Ex)
2 | Poison Resistance | +2 on saves against poison, +4 at 7th. | db=Poison Resistance (Ex)
2 | Darkvision | At 8th, darkvision 60 ft., or +60 ft. if you have it. | db=Darkvision (Su)
1 | Bonus Feat | At 3rd, Blind-Fight, Iron Will or Skill Focus (a class skill). | db=Bonus Feat
1 | Silent Sunder | At 3rd, sunder and break objects no louder than talking. | db=Silent Sunder (Ex)
1 | Quick Pick | At 9th, pick a lock as a move action. | db=Quick Pick (Ex)
'''

FEEDERS = '''
3 | Fighter | Feats come easily and full BAB carries on; two skills are cross-class.
3 | Brawler | Full BAB and Escape Artist fit; martial flexibility stalls.
2 | Rogue | Both skills fit, but entry waits until 8th and sneak attack stalls.
2 | Barbarian | Power Attack fits, but both skills are cross-class and rage powers stall.
'''

PATH_ROUTE = 'Fighter 6'
PATH = dict(
    name='Chainbreaker', rating=2, tags=['melee', 'two-handed'],
    pitch='A human two-handed fighter 6 who enters at 7th, takes all ten liberator levels, and finishes as a fighter.',
    online='Online at 7th (to the rescue); slaver\'s ruin at 11th; greater sunder at 12th; steely resolve at 13th; freedom of movement at 16th.',
    round='Rally allies with to the rescue, then full attack with Power Attack; open on a slaver with slaver\'s ruin.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 12, Wis 12, Cha 13.'),
           ('Classes', 'Fighter 6, Liberator 10, fighter 4.'),
           ('Alignment', 'Any nonlawful.')],
    sequence=[['Fighter', 6], ['Liberator', 10], ['Fighter', 4]],
    multiclass='Fighter to 6, all ten liberator levels, then fighter.',
    levels=[
        (1, 'Fighter 1: Power Attack, Furious Focus (human); Weapon Focus (greataxe) (bonus).'),
        (2, 'Fighter 2: Improved Sunder (bonus).'),
        (3, 'Fighter 3: Stealthy.'),
        (4, 'Fighter 4: Weapon Specialization (greataxe) (bonus).'),
        (5, 'Fighter 5: Toughness.'),
        (6, 'Fighter 6: Vital Strike (bonus). 6 ranks each in Escape Artist and Disable Device.'),
        (7, 'Liberator 1: Iron Will. To the rescue, poison resistance.'),
        (8, 'Liberator 2: lockbreaker.'),
        (9, 'Liberator 3: Improved Critical (greataxe); Blind-Fight (bonus) from the bonus feat; silent sunder.'),
        (11, 'Liberator 5: Improved Vital Strike. Slaver\'s ruin.'),
        (12, 'Liberator 6: greater sunder.'),
        (13, 'Liberator 7: Critical Focus. Steely resolve.'),
        (14, 'Liberator 8: darkvision.'),
        (15, 'Liberator 9: Staggering Critical. Quick pick.'),
        (16, 'Liberator 10: freedom of movement.'),
        (17, 'Fighter 7: Lightning Reflexes.'),
        (18, 'Fighter 8: Greater Weapon Focus (greataxe) (bonus).'),
        (19, 'Fighter 9: Great Fortitude.'),
        (20, 'Fighter 10: Greater Vital Strike (bonus).'),
    ],
    items=[('Belt of giant strength', 'Attack and damage.'),
           ('+1 greataxe', 'Sunder and big crits.'),
           ('Masterwork thieves\' tools', 'Locks and bindings.')],
    weak=['Fighter bonus feats and weapon training stall for ten levels.',
          'Two key skills are cross-class for a fighter.',
          'Sunder and lockpicking are niche in many campaigns.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option) and Improved Sunder merges into Powerful Maneuvers, so entry needs a ruling; Furious Focus also needs one, and Weapon Focus and Improved Critical cover all axes ({{label:ask}} #{eitr}).',
    ask=[1, 2, 3],
)

EITR_INTRO = ('Two of the three required feats change under EitR, so entry needs a ruling: Risky Strike, which anyone has, for Power Attack, and '
              'Powerful Maneuvers (Str 13, BAB +1) for Improved Sunder. Stealthy is unchanged.')
EITR_EXTRA = []
EITR_NOT = ['Class features', 'The skill and base attack bonus requirements']

ASK = [
    ('convert', 'Converting a 3.5-era class',
     'The class uses 3.5 skills (Open Lock, Gather Information, Hide, Search, Use Rope). Agree a conversion before play; this guide uses Disable Device for Open Lock, and the usual swaps are Diplomacy, Stealth and Perception for the others.'),
    ('ruin', 'How often slaver\'s ruin works',
     'The text gives no daily limit or action for slaver\'s ruin. Agree with your GM how often it can be used and what counts as engaging in slavery.'),
    ('eitr', 'Entry under EitR',
     'With EitR on, agree that Risky Strike meets Power Attack, that Powerful Maneuvers meets Improved Sunder, and what Furious Focus keys off.'),
]
TRAPS = [
    ['Greater sunder is the Greater Sunder feat', 'It is a class feature: half hardness and +2 on sunder attempts; it does not meet feat prerequisites.'],
    ['To the rescue lasts the whole fight', '3 + Cha rounds (minimum 1), started as a standard action.'],
    ['Steely resolve gives a re-save every round', 'One extra save, 1 round later, per effect.'],
    ['Slaver\'s ruin works on anyone', 'Only on creatures engaged in imprisonment or slavery, and not on those who cannot be caught flat-footed.'],
]
