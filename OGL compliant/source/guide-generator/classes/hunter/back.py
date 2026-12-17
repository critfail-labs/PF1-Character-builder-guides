"""Hunter tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows).

The reference files hold no hunter FAQ; the FAQs below are attached to feats and items a hunter uses (featb.py and the druid tome's FAQ
summaries, each from the FAQ text in builder-ref). EitR facts are from data/eitr.json and text/eitr.json.
"""
from classes.common.gambit_rows import weapon_talents

FAQS = [
    ('Pack Flanking is a combat feat', 'Official confirms Pack Flanking is a combat feat, so it can be taken with any bonus combat feat (the '
     'forester\'s, a fighter dip\'s).', ['Pack Flanking']),
    ('Bodyguard still needs aid another\'s conditions', 'You must threaten the attacker; it uses an attack of opportunity but the foe hasn\'t '
     'provoked, so Paired Opportunists doesn\'t add to it.', ['Bodyguard']),
    ('Vital Strike needs the attack action', 'It works neither on a charge nor with Spring Attack, so not with pounce.', ['Vital Strike']),
    ('Amulet of mighty fists and speed', 'A speed amulet doesn\'t give an extra attack with each natural weapon.', ['Amulet of Mighty Fists']),
    ('Magic fang on an unarmed strike', 'A creature\'s unarmed strike is its whole body, so one magic fang covers all its unarmed strikes.',
     ['Magic Fang']),
    ('Augment Summoning on spell-like abilities', 'It applies to creatures summoned with a summon nature\'s ally spell-like ability too.',
     ['Augment Summoning']),
    ('Quicken a summon', 'Spells with a casting time of 1 round (summon nature\'s ally) can be quickened. It costs four spell levels.',
     ['Quicken Spell']),
    ('Point-Blank Shot and splash weapons', 'The extra damage applies only to the target of a direct hit.', ['Point-Blank Shot']),
]

TRAPS = [
    ['Take spells that need a favored enemy or terrain', 'Hunter\'s howl, instant enemy, enemy insight and terrain bond are on your list because '
     'they are ranger spells, but a hunter has no favored enemy or terrain (the forester alone gets terrain).'],
    ['Take Boon Companion', 'Your companion already uses your full hunter level. The feat only helps if you multiclass.'],
    ['Stack bull\'s strength on the bull aspect', 'Both are enhancement bonuses to Strength: only the higher counts. The same goes for cat\'s grace '
     'and tiger, bear\'s endurance and bear, and every belt.'],
    ['Spend your own minutes of focus all day', 'Your own aspect lasts minutes a day equal to your level, in 1-minute blocks. Switch it on in fights; '
     'the companion\'s is free all day.'],
    ['Take a teamwork feat your companion can\'t use', 'Hunter tactics gives it every teamwork feat, but it still has to act: Coordinated Shot and '
     'Target of Opportunity need a ranged attacker, and a companion doesn\'t shoot.'],
    ['Leave the companion to die', 'If it dies you lose its focus, the teamwork feats\' partner and half your damage. Buff it, give it barding and '
     'an amulet, and keep a way to raise it (the spell-like ability from 10th).'],
    ['Metamagic is free for a spontaneous caster', 'A metamagic spell takes a full-round action to cast, except with Quicken Spell.'],
    ['Pick a feral hunter and keep the companion builds', 'The feral hunter has no companion, so the companion feats, foci and most teamwork feats '
     'change. Its teamwork feats go to the animals you summon.'],
    ['Buy a headband for spells', 'Wisdom 16 is enough to cast 6th-level spells. A headband adds bonus spells and DCs only.'],
]

GAMBIT = [
    ['Extra spell known per level (R0002, adopted)', 'HOUSE RULE: "you gain an extra spell known per level." A hunter gains a lot from it: spells '
     'known are tight. The rule doesn\'t say whether it means per class level or per spell level, so agree the count with the GM.'],
    ['The best hunter favored class bonus (R0002)', 'With any race\'s bonus allowed, the half-orc\'s +1 companion hit point or the gnome\'s DR/magic '
     'for the companion are the strongest; the catfolk\'s teamwork feat suits a pack flanker (see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The hunter has no Unchained version; Unchained feats and skill unlocks are options.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. Power Attack '
     'and Deadly Aim are gone (Risky Strike instead), Pack Flanking loses its Combat Expertise step, and the companion uses the EitR feat list.'],
    weapon_talents('A hunter has 3/4 BAB, so weapon talents grow more slowly for it than for a fighter.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) rewrites the combat feat tree. It has no hunter errata: '
              'class features, animal foci, spells, companions and archetypes do not depend on it. It changes the feats a hunter and a '
              'companion take: Power Attack and Deadly Aim are removed, Combat Expertise is gone (so Pack Flanking needs a ruling), and the '
              'companion feat list is shorter.')

EITR_ROWS = [
    ['Teamwork feats', 'Unchanged, apart from prerequisites that name a removed feat.', 'Outflank, Paired Opportunists, Precise Strike and the '
     'rest work as written.', 'Table 1-1'],
    ['Combat Expertise', 'Removed; Defensive Stance is a free option.', 'Pack Flanking names Combat Expertise: agree that it falls away (and Int 13 '
     'with it). ASK YOUR GM.', 'App. I; App. II'],
    ['Power Attack and Deadly Aim', 'Removed; Risky Strike is a free option at BAB +1.', 'Every path gains a feat, and so does every companion. '
     'Furious Focus still names Power Attack: agree it works with Risky Strike.', 'App. I; App. II'],
    ['Point-Blank Shot and Precise Shot', 'Point-Blank Shot needs Precise Shot.', 'An archer takes Precise Shot from precise companion at 2nd, then '
     'Point-Blank Shot: the human 1st-level feats change.', 'Table 1-1'],
    ['Improved Trip', 'Merged into Deft Maneuvers (Dex 13).', 'A tripping hunter saves a feat and Int 13.', 'App. I'],
    ['Weapon Focus', 'Needs BAB +1 and covers a whole fighter weapon group.', 'One feat covers all bows or all heavy blades.', 'App. I'],
    ['Animal companion feats', 'A shorter list: Acrobatic, Armor Proficiency, Athletic, Blind-Fight, Combat Reflexes, Diehard, Dodge, Endurance, '
     'Great Fortitude, Improved Initiative, Improved Natural Attack, Intimidating Prowess, Iron Will, Lightning Reflexes, Powerful Maneuvers, '
     'Run, Skill Focus, Spring Attack, Stealthy, Toughness, Weapon Focus. Int 3 or more: any feat.', 'Teamwork feats still come free through '
     'hunter tactics.', 'App. III'],
]
