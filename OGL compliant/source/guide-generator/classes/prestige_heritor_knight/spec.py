"""Heritor Knight: content. Rules from classes/prestige.md (builder-ref text, Paths of the Righteous)."""

NAME, PACKAGE, VERSION, MOTIF = 'Heritor Knight', 'prestige_heritor_knight', '1.0', 'sword'
TAGLINE = 'a short guide to the Heritor Knight prestige class, Hidden Valor Goddess\'s longsword champion, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Heritor Knight is a full-BAB, d10 longsword fighter that loses nothing as a fighter: its levels stack with fighter levels for '
        'weapon training and feat prerequisites. On top it adds Charisma to Will saves, free Vital Strike and Improved Vital Strike '
        'applied to any standard-action attack, special longsword strikes against grapplers, fliers and undead, a 3/day healing or '
        'harming touch, and air walk at 10th. Entry needs three feats, a worshipper of Hidden Valor Goddess, and BAB +5.')

GLANCE = [
    ('Role', 'Longsword fighter of Hidden Valor Goddess who keeps fighter progress and adds holy tricks.'),
    ('Best way in', 'Fighter 5 (enter at 6th): BAB +5 and three feats by 5th; Knowledge (religion) is cross-class.'),
    ('Strengths', 'Counts as fighter levels for weapon training and feats; Cha to Will saves; free Improved Vital Strike on every standard-action melee attack; heal or harm 1d6 per level 3/day; constant air walk at 10th.'),
    ('Weaknesses', 'Longswords only for most features; Skill Focus is a feat spent for entry; 2 + Int skills; tied to one god.'),
]
BOTTOM = ('A strong pick for a fighter of Hidden Valor Goddess: enter at 6th, keep weapon training and fighter-only feats climbing through '
          '[[Skill and Heart as One]], and swing a free Improved Vital Strike every time you move and attack with [[Mighty Strike]].')

HOW = {
    'Base Attack Bonus': '+5: fighter, paladin or cavalier 5.',
    'Alignment': 'Lawful good, lawful neutral or neutral good.',
    'Deity': 'Worship Hidden Valor Goddess.',
    'Skills': 'Knowledge (religion) 5 ranks: 5th level at the earliest.',
    'Feats': 'Iron Will, Skill Focus (Knowledge (religion)) and Weapon Focus (longsword, BAB +1): three feats.',
}
ENTRY = dict(bab=5, ranks={'Knowledge (religion)': 5}, feats=['Iron Will', 'Skill Focus', 'Weapon Focus'],
             other=['lawful good, lawful neutral or neutral good', 'worships Hidden Valor Goddess'])

ROUTES = [
    dict(name='Fighter 5', how='Three bonus feats by 5th; weapon training stacks with this class. Knowledge (religion) is cross-class.', sequence=[['Fighter', 5]]),
    dict(name='Paladin 5', how='Knowledge (religion) is a class skill; a human has three feats by 3rd. Smite and spells stall.', sequence=[['Paladin', 5]]),
    dict(name='Cavalier 5', how='Order and challenge stall; Knowledge (religion) is cross-class.', sequence=[['Cavalier', 5]]),
]

FEATURES_INTRO = 'No new proficiencies listed. d10, full BAB, good Fortitude and Will, 2 + Int skills.'
FEATURES = '''
5 | Skill and Heart as One | Class levels stack with fighter levels for weapon training and for feat prerequisites. | db=Skill and Heart as One (Ex)
4 | Mighty Strike | At 6th, Vital Strike and Improved Vital Strike as bonus feats, and any standard-action melee attack applies Improved (or Greater) Vital Strike. | db=Mighty Strike (Ex)
4 | Heritor’s Honor | At 2nd, + Cha modifier on Will saves (does not stack with similar effects). | db=Heritor’s Honor (Su)
3 | Image of Divinity | At 7th, 3/day as a swift action, a touch heals a good creature 1d6 per class level plus restoration, or harms an evil one by the same and may stagger it. | db=Image of Divinity (Su)
3 | Sky Stride | At 10th, constant air walk. | db=Sky Stride (Su)
3 | Freed by Blood | At 9th, 3/day, take up to 9 damage to give an ally within 30 ft. the same bonus on a save against death, paralysis or compulsion. | db=Freed by Blood (Su)
2 | Skyreaver | At 3rd, a longsword attack (standard action) for half damage that grounds a flier if it beats its CMD. | db=Skyreaver (Su)
2 | Savior of the Swallowed | A longsword attack (standard action) that ends a grapple, pin or swallow on an ally if it beats the holder\'s CMD. | db=Savior of the Swallowed (Ex)
2 | Wraithwall | At 4th, 1/day, allies within 30 ft. get ghost touch armor and +4 on saves against ability damage, drain and negative levels for 1 minute. | db=Wraithwall (Su)
2 | Witches’ Woe | At 2nd, + half class level on saves against hexes and curses, and remove curse 1/day. | db=Witches’ Woe (Sp, Su)
2 | Mohrgbreaker | At 5th, a longsword attack that strips an undead\'s natural-weapon and touch special attacks on a failed Will save. | db=Mohrgbreaker (Su)
1 | Redeemer of Undeath | At 8th, a longsword hit destroys an undead that was good in life, on a failed Will save. | db=Redeemer of Undeath (Su)
1 | Reforged Heart | At 6th, greater make whole once a day. | db=Reforged Heart (Su/Sp)
1 | Unveiling Mistress | At 10th, 1/day, a 30-ft. aura for 1 minute that shows creatures\' true forms. | db=Unveiling Mistress (Su)
'''

FEEDERS = '''
5 | Fighter | Weapon training and fighter-only feats keep climbing; nothing of the fighter is lost.
3 | Paladin | Knowledge (religion) is a class skill; smite, spells and lay on hands stall.
2 | Cavalier | Order and mount stall; the class gives little back to them.
'''

PATH_ROUTE = 'Fighter 5'
PATH = dict(
    name='Inheritor\'s blade', rating=4, tags=['melee', 'fighter'],
    pitch='A human fighter 5 with longsword and shield who enters at 6th and stays a full fighter while gaining holy strikes and free Vital Strike.',
    online='Online at 6th; Cha to Will saves at 7th; mighty strike at 11th; image of divinity at 12th; Greater Weapon Specialization at 15th; air walk at 15th.',
    round='Move and attack with mighty strike (Improved Vital Strike), or full attack when you stand still; use the special strikes on grapplers, fliers and undead.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 14.'),
           ('Classes', 'Fighter 5, Heritor Knight 10, fighter 5.'),
           ('Faith', 'Hidden Valor Goddess; lawful good.')],
    sequence=[['Fighter', 5], ['Heritor Knight', 10], ['Fighter', 5]],
    multiclass='Fighter to 5, all ten knight levels, then fighter.',
    levels=[
        (1, 'Fighter 1: Weapon Focus (longsword), Iron Will (human), Power Attack (bonus).'),
        (2, 'Fighter 2: Dodge (bonus).'),
        (3, 'Fighter 3: Skill Focus (Knowledge (religion)).'),
        (4, 'Fighter 4: Weapon Specialization (longsword) (bonus).'),
        (5, 'Fighter 5: Improved Initiative. 5 ranks in Knowledge (religion).'),
        (6, 'Heritor Knight 1: skill and heart as one, savior of the swallowed.'),
        (7, 'Heritor Knight 2: Shield Focus. Heritor\'s honor, witches\' woe.'),
        (8, 'Heritor Knight 3: skyreaver.'),
        (9, 'Heritor Knight 4: Improved Critical (longsword). Wraithwall.'),
        (10, 'Heritor Knight 5: mohrgbreaker.'),
        (11, 'Heritor Knight 6: Greater Weapon Focus (longsword). Mighty strike: Vital Strike, Improved Vital Strike (bonus).'),
        (12, 'Heritor Knight 7: image of divinity.'),
        (13, 'Heritor Knight 8: Critical Focus. Redeemer of undeath.'),
        (14, 'Heritor Knight 9: freed by blood.'),
        (15, 'Heritor Knight 10: Greater Weapon Specialization (longsword). Sky stride, unveiling mistress.'),
        (16, 'Fighter 6: Greater Vital Strike (bonus).'),
        (17, 'Fighter 7: Staggering Critical.'),
        (18, 'Fighter 8: Lunge (bonus).'),
        (19, 'Fighter 9: Toughness.'),
        (20, 'Fighter 10: Bleeding Critical (bonus).'),
    ],
    items=[('Belt of giant strength', 'Attack and damage.'),
           ('+1 longsword', 'Every special strike needs a longsword.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Most special strikes take a standard action and need a longsword.',
          'Skill Focus (Knowledge (religion)) is a feat spent only for entry.',
          'Few skill ranks; Knowledge (religion) is cross-class for a fighter.'],
    eitr='Under EitR, Weapon Focus and Improved Critical cover all heavy blades, Dodge includes Mobility, and Power Attack is removed (Risky Strike replaces it); entry still needs Weapon Focus.',
    ask=[1],
)

EITR_INTRO = ('Under EitR, Weapon Focus covers a whole weapon group, which includes the longsword, so it still meets the requirement. '
              'Iron Will and Skill Focus are unchanged. In the sample build, Power Attack, Dodge and Improved Critical change.')
EITR_EXTRA = []
EITR_NOT = ['The skill, BAB and faith requirements', 'Class features']

ASK = [
    ('faith', 'Hidden Valor Goddess and the alignment list',
     'Entry needs you to worship Hidden Valor Goddess and be lawful good, lawful neutral or neutral good. Agree with your GM how your character\'s faith shows in play, and what happens if it lapses, since the reference text gives no ex-member rule.'),
]
TRAPS = [
    ['Mighty strike works on full attacks', 'It applies to a melee attack made as a standard action.'],
    ['Skill and heart as one adds fighter levels for everything', 'Only weapon training and feat prerequisites.'],
    ['Image of divinity heals anyone', 'Good creatures are healed and evil ones harmed; neutral creatures are unaffected.'],
    ['Heritor\'s honor stacks with similar bonuses', 'It does not stack with bonuses from similar effects.'],
]
