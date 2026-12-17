"""Sentinel: content. Rules from builder-ref text (Hidden Middle Sea Gods pg. 202)."""

NAME, PACKAGE, VERSION, MOTIF = 'Sentinel', 'prestige_sentinel', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: obedience boons arrive 4 to 6 levels early, not 7 to 11)'
TAGLINE = 'a short guide to the Sentinel prestige class, the deity\'s chosen warrior with its favored weapon, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 5

LEAD = ('The Sentinel is a full-BAB, d10 holy (or unholy) warrior with good Fortitude and 2 + Int skills, and one of the best prestige '
        'classes for a fighter. Its levels count as fighter levels for feat prerequisites, it gives two bonus combat feats, +1 to +4 sacred '
        'or profane bonus on attack and damage with your deity\'s favored weapon, your deity\'s three obedience boons at 3rd, 6th and 9th '
        'instead of at 12, 16 and 20 Hit Dice, initiative, an aligned weapon, Leadership, and at 10th damage reduction (from 3/- to 10/alignment, set by your deity\'s alignment), '
        'acting at negative hit points and a daily cure critical wounds on yourself. Entry needs BAB +5, Deific Obedience and Weapon Focus with '
        'your deity\'s favored weapon.')

GLANCE = [
    ('Role', 'Fighter or other martial who worships a deity and fights with its favored weapon.'),
    ('Best way in', 'Fighter 5 (enter at 6th): sentinel levels count as fighter levels for feats, so almost nothing is lost.'),
    ('Strengths', 'Full BAB and d10; fighter feat progression continues; +4 attack and damage by 9th; obedience boons 4 to 6 levels early; DR at 10th; two bonus combat feats; Leadership.'),
    ('Weaknesses', 'Weapon and armor training stall; everything is tied to your deity\'s favored weapon; daily obedience or lose the class.'),
]
BOTTOM = ('Excellent for a fighter (or any martial) whose deity\'s favored weapon suits the build: enter at 6th, keep fighter feats coming, '
          'and take [[Symbolic Weapon]], early [[Divine Boon|boons]] and [[Unstoppable Warrior]].')

HOW = {
    'Alignment': 'Within one step of your deity\'s ({{label:ask}} #{god}).',
    'Deity': 'Worship one specific deity.',
    'Feats': 'Deific Obedience (Knowledge (religion) 3 ranks) and Weapon Focus with your deity\'s favored weapon: two feats.',
    'Special': 'BAB +5: 5th level for a full-BAB class.',
}
ENTRY = dict(bab=5, ranks={'Knowledge (religion)': 3}, feats=['Deific Obedience', 'Weapon Focus'],
             other=['alignment within one step of the deity', 'worship one deity'])

ROUTES = [
    dict(name='Fighter 5', how='Bonus feats pay for entry; sentinel levels then count as fighter levels for feats.', sequence=[['Fighter', 5]]),
    dict(name='Warpriest 7', how='Knowledge (religion) fits and the favored weapon is already yours; 3/4 BAB delays entry; blessings and spells stall.', sequence=[['Warpriest', 7]]),
    dict(name='Paladin 5', how='Knowledge (religion) is a class skill; smite, spells and auras stall.', sequence=[['Paladin', 5]]),
    dict(name='Barbarian 5', how='Full BAB; Knowledge (religion) is cross-class; rage keeps its rounds but rage powers stall.', sequence=[['Barbarian', 5]]),
]

FEATURES_INTRO = ('Proficient with all simple and martial weapons, all armor and shields (not tower shields). No spellcasting. '
                  'd10, full BAB, good Fortitude, 2 + Int skills.')
FEATURES = '''
5 | Symbolic Weapon | +1 sacred or profane bonus on attack and damage with your deity\'s favored weapon, +2 at 3rd, +3 at 6th, +4 at 9th; it is also your holy symbol. | db=Symbolic Weapon (Su)
5 | Bonus Feat | At 2nd and 7th, a combat feat (with the favored weapon if it names one); sentinel levels stack with fighter levels for feat prerequisites. | db=Bonus Feat
4 | Divine Boon | Your deity\'s three obedience boons at 3rd, 6th and 9th instead of at 12, 16 and 20 Hit Dice; spell-like boons use character level. | db=Divine Boon
4 | Unstoppable Warrior | At 10th, DR set by your deity\'s alignment (10 for LG, LN, CN and LE deities; 5 with a second type, or 3/-, for the rest), act at negative hit points, and cure critical wounds on yourself once a day. | db=Unstoppable Warrior (Su)
3 | Aligned Strike | At 5th, your favored weapon counts as axiomatic, anarchic, holy or unholy (one, by your deity) for damage reduction. | db=Aligned Strike (Su)
3 | Righteous Leader | At 8th, Leadership as a bonus feat, with no penalty for moving around. | db=Righteous Leader (Ex)
2 | Divine Quickness | At 4th, +2 initiative while carrying the favored weapon; +4 at 8th. | db=Divine Quickness (Ex)
2 | Practiced Combatant | At 7th, +2 on combat maneuvers with the favored weapon. | db=Practiced Combatant (Ex)
2 | Stalwart | At 5th, +2 on saves against divine spells. | db=Stalwart (Su)
1 | Obedience | A cost, not a benefit: miss the daily obedience and lose the class\'s abilities. | db=Obedience (Ex)
'''

FEEDERS = '''
5 | Fighter | Sentinel levels count as fighter levels for feats, so Weapon Specialization and the Greater feats stay on time; only weapon and armor training stall.
3 | Barbarian | Full BAB and rage rounds carry on; rage powers stall.
3 | Paladin | Knowledge (religion) fits; smite, spells and auras stall.
2 | Warpriest | The favored weapon fits, but entry is at 8th and blessings, fervor and spells stall.
'''

PATH_ROUTE = 'Fighter 5'
PATH = dict(
    name='Champion of the faith', rating=5, tags=['melee', 'striker'],
    pitch='A human fighter 5 who enters at 6th, takes all ten sentinel levels with the deity\'s favored weapon, and finishes as a fighter.',
    online='Online at 6th (symbolic weapon +1); first boon at 8th; aligned strike at 10th; second boon at 11th; Greater Weapon Specialization at 12th; Leadership at 13th; third boon at 14th; DR at 15th.',
    round='Full attack with the favored weapon at up to +4 sacred or profane attack and damage, with Power Attack; Vital Strike when you must move.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 14.'),
           ('Classes', 'Fighter 5, Sentinel 10, fighter 5.'),
           ('Alignment', 'Within one step of your deity.')],
    sequence=[['Fighter', 5], ['Sentinel', 10], ['Fighter', 5]],
    multiclass='Fighter to 5, all ten sentinel levels, then fighter.',
    waived=['Greater Weapon Focus', 'Greater Weapon Specialization'],
    levels=[
        (1, 'Fighter 1: Power Attack, Weapon Focus (favored weapon) (human); Improved Initiative (bonus) from fighter.'),
        (2, 'Fighter 2: Combat Reflexes (bonus) from fighter.'),
        (3, 'Fighter 3: Deific Obedience. 3 ranks in Knowledge (religion).'),
        (4, 'Fighter 4: Weapon Specialization (favored weapon) (bonus) from fighter.'),
        (5, 'Fighter 5: Iron Will.'),
        (6, 'Sentinel 1: obedience, symbolic weapon +1.'),
        (7, 'Sentinel 2: Vital Strike; Lunge (bonus) from sentinel.'),
        (8, 'Sentinel 3: divine boon 1, symbolic weapon +2.'),
        (9, 'Sentinel 4: Improved Critical (favored weapon). Divine quickness +2.'),
        (10, 'Sentinel 5: aligned strike, stalwart.'),
        (11, 'Sentinel 6: Greater Weapon Focus (favored weapon). Divine boon 2, symbolic weapon +3.'),
        (12, 'Sentinel 7: Greater Weapon Specialization (favored weapon) (bonus) from sentinel; practiced combatant.'),
        (13, 'Sentinel 8: Critical Focus. Divine quickness +4; Leadership (bonus) from righteous leader.'),
        (14, 'Sentinel 9: divine boon 3, symbolic weapon +4.'),
        (15, 'Sentinel 10: Staggering Critical. Unstoppable warrior.'),
        (16, 'Fighter 6: Improved Vital Strike (bonus) from fighter.'),
        (17, 'Fighter 7: Lightning Reflexes.'),
        (18, 'Fighter 8: Greater Vital Strike (bonus) from fighter.'),
        (19, 'Fighter 9: Great Fortitude.'),
        (20, 'Fighter 10: Bleeding Critical (bonus) from fighter.'),
    ],
    items=[('+1 favored weapon', 'Every class feature keys off it.'),
           ('Belt of giant strength', 'Attack and damage.'),
           ('Cloak of resistance', 'Saves; Will is poor.')],
    weak=['Weapon and armor training stall for ten levels.',
          'Everything keys off one weapon chosen by your deity.',
          'Miss the obedience and lose the class.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), so the 1st-level pick goes elsewhere; Weapon Focus, Weapon Specialization, Improved Critical and the Greater weapon feats cover the favored weapon\'s whole fighter weapon group.',
    ask=[1, 2],
)

EITR_INTRO = ('Deific Obedience is not in EitR and is unchanged. Weapon Focus now covers a whole fighter weapon group, which includes your deity\'s '
              'favored weapon, so entry is the same or easier. In the sample build, Power Attack and the weapon feats change.')
EITR_EXTRA = []
EITR_NOT = ['Deity, alignment and BAB requirements', 'Class features']

ASK = [
    ('god', 'Your deity, alignment, weapon and boons',
     'Entry needs an alignment within one step of your deity\'s, and the favored weapon, obedience and boons come from your deity\'s entry (Hidden Middle Sea Gods), outside the reference files. Agree them with your GM; this guide does not list them.'),
    ('fighter', 'Sentinel levels as fighter levels',
     'Sentinel levels stack with fighter levels for feat prerequisites. This guide reads that for every feat (Greater Weapon Focus at 11th: fighter 5 plus sentinel 6), not only the class bonus feats; agree it with your GM.'),
]
TRAPS = [
    ['Divine boons come on top of the Hit Dice boons', 'They only come earlier; you never get extra uses once your Hit Dice would grant them.'],
    ['Symbolic weapon works with any weapon', 'Only your deity\'s favored weapon.'],
    ['Aligned strike gives two alignments', 'One, chosen once, even if your deity allows more.'],
    ['Unstoppable warrior heals others', 'Its daily cure critical wounds targets only yourself.'],
]
