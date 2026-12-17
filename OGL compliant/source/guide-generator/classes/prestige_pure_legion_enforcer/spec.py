"""Hidden Purity Legion Enforcer: content. Rules from builder-ref text (Hidden Middle Sea Combat pg. 32)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Purity Legion Enforcer', 'prestige_pure_legion_enforcer', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: voice of law gives +2 on attack rolls; only the damage bonus rises to +4 and +6)'
TAGLINE = 'a short guide to the Hidden Purity Legion Enforcer prestige class, Hidden Godless Kingdom\'s godless hunter of divine magic, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden Purity Legion Enforcer is a full-BAB, d10 hunter of the faithful with good Fortitude and Will and 4 + Int skills. Its core is '
        'voice of law: demoralize every worshipper of one deity within 30 feet, then hit them at +2 on attack rolls and +2, +4 and finally +6 on '
        'damage rolls, as a move action at 4th and a swift action at 6th. Around it: bonuses against divine magic, at-will detect magic and alignment '
        'auras, discern lies, critical hits that cut off a divine caster, and at 10th spell resistance against divine magic. Entry needs a lawful, '
        'godless character with Godless Healing, 5 ranks of Knowledge (religion), 4 of Sense Motive, and no divine spells.')

GLANCE = [
    ('Role', 'Lawful, godless martial who fights cultists, clerics and their followers.'),
    ('Best way in', 'Fighter 5 (enter at 6th): full BAB carries on, and bonus feats pay for the Intimidate support.'),
    ('Strengths', 'Full BAB and d10; voice of law for +2 attack and up to +6 damage as a swift action; saves against divine magic; at-will detect magic; disruptive critical shuts down divine casters.'),
    ('Weaknesses', 'Voice of law only hits worshippers of the deity you name; you must save against your allies\' divine healing, and at 10th your spell resistance blocks it too; no divine casters may enter.'),
]
BOTTOM = ('Strong in a campaign full of cultists and divine casters, narrow elsewhere: enter at 6th from fighter, push Intimidate, and use '
          '[[Voice of Law]] every fight. Plan for healing that is not divine before 10th, because [[Iron-Willed Atheist]] cannot be lowered.')

HOW = {
    'Alignment': 'Any lawful.',
    'Deity': 'Worship no deity.',
    'Feats': 'Godless Healing (you cannot have a patron deity): one feat.',
    'Skills': 'Knowledge (religion) 5 ranks and Sense Motive 4 ranks: 5th level at the earliest.',
    'Special': 'Cannot cast divine spells: no cleric, oracle, inquisitor, paladin, ranger and similar levels that grant them.',
}
ENTRY = dict(ranks={'Knowledge (religion)': 5, 'Sense Motive': 4}, feats=['Godless Healing'],
             other=['any lawful alignment', 'worship no deity', 'cannot cast divine spells'])

ROUTES = [
    dict(name='Fighter 5', how='Full BAB carries on; both skills are cross-class; weapon training stalls.', sequence=[['Fighter', 5]]),
    dict(name='Slayer 5', how='Sense Motive is a class skill, Knowledge (religion) cross-class; studied target and sneak attack stall.', sequence=[['Slayer', 5]]),
    dict(name='Investigator 5', how='Both skills are class skills; extracts and inspiration stall.', sequence=[['Investigator', 5]]),
    dict(name='Cavalier 5', how='Sense Motive is a class skill; mount and challenge stall.', sequence=[['Cavalier', 5]]),
]

FEATURES_INTRO = ('Proficient with simple weapons, the falchion, scimitar and shortbow, light and medium armor, and shields (not tower shields). '
                  'No spellcasting. d10, full BAB, good Fortitude and Will, 4 + Int skills.')
FEATURES = '''
4 | Voice of Law | At 2nd, a standard-action Intimidate check demoralizes every worshipper of one deity within 30 ft.; shaken casters take -4 on concentration for divine spells. | db=Voice of Law (Ex)
4 | Decree of Law | At 4th, voice of law is a move action, and you get +2 morale on attack and damage rolls against creatures it affects. | db=Decree of Law (Ex)
4 | Edict of Law | At 6th, voice of law is a swift action and shakes for at least 1 minute. | db=Edict of Law (Ex)
3 | Absolute Law | At 8th, the damage bonus against creatures affected by voice of law is +4. | db=Absolute Law (Ex)
3 | Disruptive Critical | At 5th, a confirmed critical hit on a divine caster stops divine spells and abilities for 1 round per level, until she passes a concentration check. | db=Disruptive Critical (Su)
3 | Discern Lies | At 5th, discern lies for rounds a day equal to class level, as an immediate action. | db=Discern Lies (Sp)
2 | Nonbeliever | Bonus of half class level on saves against divine spells and abilities, but you must save against beneficial divine magic too. | db=Nonbeliever (Su)
2 | Iron-Willed Atheist | At 10th, SR 11 + character level against divine magic (which you cannot lower, so it blocks your allies\' healing too); the voice of law damage bonus is +6. | db=Iron-Willed Atheist (Su)
2 | Divine Detective | At 2nd, detect magic at will, and half class level on checks to identify divine magic, items and holy symbols. | db=Divine Detective (Sp)
2 | Improved Godless Healing | At 3rd, Godless Healing once more a day, healing +1d8 per 3 levels (to +3d8). | db=Improved Godless Healing (Su)
2 | Aura Sense | Detect chaos, evil, good or law at will, but only moderate or stronger auras. | db=Aura Sense (Sp)
2 | Confiscate | At 4th, +2 to disarm or steal divine items, without provoking. | db=Confiscate (Ex)
2 | Iconoclast | At 7th, +2 to sunder divine items, without provoking. | db=Iconoclast (Ex)
1 | Traces of Divinity | At 9th, divine auras linger longer for your detect magic, and may lead you to the caster. | db=Traces of Divinity (Su)
'''

FEEDERS = '''
4 | Fighter | Full BAB carries on; bonus feats pay for Intimidate and critical feats; weapon training stalls.
3 | Slayer | Full BAB carries on and Sense Motive fits; studied target and sneak attack stall.
3 | Cavalier | Full BAB carries on; Sense Motive fits; mount and challenge stall.
2 | Investigator | Both skills fit, but 3/4 BAB and extracts and inspiration stall.
'''

PATH_ROUTE = 'Fighter 5'
PATH = dict(
    name='Godless inquisitor', rating=3, tags=['melee', 'control'],
    pitch='A human fighter 5 with a falchion who enters at 6th, takes all ten enforcer levels for voice of law, and finishes as a fighter.',
    online='Online at 7th (voice of law); move-action voice and +2 at 9th; disruptive critical at 10th; swift-action voice at 11th; +4 at 13th; +6 and spell resistance at 15th.',
    round='Swift action: voice of law on the enemy faithful; then full attack with the falchion at +2 attack and +2 to +6 damage.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 12, Wis 12, Cha 13.'),
           ('Classes', 'Fighter 5, Hidden Purity Legion Enforcer 10, fighter 5.'),
           ('Alignment', 'Lawful neutral, worshipping no deity.')],
    sequence=[['Fighter', 5], ['Hidden Purity Legion Enforcer', 10], ['Fighter', 5]],
    multiclass='Fighter to 5, all ten enforcer levels, then fighter.',
    levels=[
        (1, 'Fighter 1: Godless Healing, Power Attack (human); Weapon Focus (falchion) (bonus) from fighter.'),
        (2, 'Fighter 2: Intimidating Prowess (bonus) from fighter.'),
        (3, 'Fighter 3: Improved Initiative.'),
        (4, 'Fighter 4: Weapon Specialization (falchion) (bonus) from fighter.'),
        (5, 'Fighter 5: Skill Focus (Intimidate). 5 ranks in Knowledge (religion), 4 in Sense Motive.'),
        (6, 'Enforcer 1: aura sense, nonbeliever.'),
        (7, 'Enforcer 2: Dazzling Display. Divine detective, voice of law.'),
        (9, 'Enforcer 4: Improved Critical (falchion). Confiscate, decree of law.'),
        (10, 'Enforcer 5: discern lies, disruptive critical.'),
        (11, 'Enforcer 6: Shatter Defenses. Edict of law.'),
        (13, 'Enforcer 8: Critical Focus. Absolute law.'),
        (15, 'Enforcer 10: Iron Will. Iron-willed atheist.'),
        (16, 'Fighter 6: Vital Strike (bonus) from fighter.'),
        (17, 'Fighter 7: Staggering Critical.'),
        (18, 'Fighter 8: Greater Weapon Focus (falchion) (bonus) from fighter.'),
        (19, 'Fighter 9: Toughness.'),
        (20, 'Fighter 10: Bleeding Critical (bonus) from fighter.'),
    ],
    items=[('+1 falchion', 'Big critical range for disruptive critical.'),
           ('Belt of giant strength', 'Attack, damage and Intimidate through Intimidating Prowess.'),
           ('Healer\'s kit and alchemical remedies', 'Divine healing gets harder, and from 15th your spell resistance can block it.')],
    weak=['Voice of law hits only worshippers of the named deity.',
          'Divine healing is harder to receive, and impossible to force through spell resistance after 15th.',
          'Weapon training stalls for ten levels.'],
    eitr='Under EitR, Power Attack is removed (Risky Strike is a free option), so the 1st-level pick goes to Toughness; Weapon Focus, Weapon Specialization, Improved Critical and Greater Weapon Focus cover the whole heavy blades group.',
    ask=[1, 2],
)

EITR_INTRO = ('The one entry feat, Godless Healing, is not in EitR and is unchanged, so entry is the same. In the sample build, Power Attack '
              'and the weapon feats change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('godless', 'Godless, lawful and the Hidden Purity Legion',
     'Entry needs a lawful character who worships no deity and cannot cast divine spells. Agree with your GM whether philosophies or other non-deity faiths count as worship, and how a character joins the Hidden Purity Legion in your campaign.'),
    ('heal', 'Healing a nonbeliever',
     'Nonbeliever makes you save against beneficial divine magic, and at 10th iron-willed atheist gives spell resistance against divine magic that you cannot lower. Agree with your GM which healing your party can use on you: arcane, alchemical, psychic or occult healing is not divine.'),
]
TRAPS = [
    ['Voice of law demoralizes everyone nearby', 'Only worshippers of one specific deity, chosen each time.'],
    ['The +2 to +6 bonus applies to every foe', 'Only against creatures affected by your voice of law.'],
    ['You can lower iron-willed atheist for a friendly cleric', 'You cannot voluntarily lower it.'],
    ['Disruptive critical works on arcane casters', 'Only on divine spellcasters, and only until they pass a concentration check.'],
]
