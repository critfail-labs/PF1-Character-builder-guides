"""Medium tome: feats by role and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref; the build works out each feat's earliest level from
the medium's 3/4 BAB (BAB +1 at 2nd, +6 at 8th). Feats that need a caster level use the build checks' medium caster level (level - 3).
EitR notes come from The Elephant in the Room. The reference files hold no Extra Spirit feat, so none is rated."""

PLAN_COLUMNS = ['Champion (no archetype)', 'Archmage and marshal caster (no archetype)', 'Unarmed (Medium of the Master)']
PLANS = [
    ('1', 'Spirit Focus (champion) · Improved Initiative (human)', 'Spirit Focus (archmage) · Improved Initiative (human)', 'Dodge · Improved Initiative (human)'),
    ('3', 'Power Attack', 'Toughness', 'Crane Style'),
    ('5', 'Furious Focus', 'Extend Spell', 'Power Attack'),
    ('7', 'Weapon Focus (greatsword)', 'Craft Wondrous Item', 'Crane Wing'),
    ('9', 'Legendary Influence', 'Legendary Influence', 'Weapon Focus (unarmed strike)'),
    ('11', 'Improved Critical (greatsword)', 'Spell Focus (evocation)', 'Crane Riposte'),
    ('13', 'Iron Will', 'Iron Will', 'Improved Critical (unarmed strike)'),
    ('15', 'Improved Legendary Influence', 'Persistent Spell', 'Iron Will'),
    ('17', 'Toughness', 'Improved Legendary Influence', 'Toughness'),
    ('19', 'Great Fortitude', 'Great Fortitude', 'Great Fortitude'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Medium feats, then weapon, casting, defence, social and crafting feats; then feat plans to 20th', key='feats')
    c.bottom('A medium gets ten feats (eleven as a human) and no bonus feats. Take [[Spirit Focus]] for your main legend at 1st: +1 spirit bonus on '
             'every roll that legend covers. A champion medium then takes [[Power Attack]] and [[Furious Focus]]; a caster takes [[Toughness]], '
             '[[Extend Spell]] and a crafting feat. [[Legendary Influence]] at 9th or later buys one extra feat per legend for 1 influence.')
    c.p('Lvl is the earliest medium level at which a single-classed medium can take the feat. Weapon feats help only with weapons you are proficient '
        'with, so a martial weapon focus works on champion days only; pick the weapon you name for the champion\'s taboo.', 'small')
    c.rated('feat', f'''
5 | Spirit Focus | +1 spirit bonus with one legend. On a champion that is +1 attack, damage and Fortitude every champion day, from 1st. Take it once for your main legend. | lvl=1
4 | Legendary Influence | Pick one feat (not item creation) for each legend now. At each seance, 1 influence gives you that legend's feat for the day: Power Attack for the champion, Extend Spell for the archmage, Persuasive for the marshal. Costs a starting point of influence, so you are at 2 all day. | lvl=1
3 | Improved Legendary Influence | A second feat per legend for 1 more influence (3 influence: the penalty all day). Needs propitiation (9th) to make it livable. | lvl=9
2 | Third Eye | Open a third eye for minutes a day: +8 Perception against invisible creatures and disguises, and faster aura reading. The Hidden Wizard Nation Channeler gets it free. | lvl=1
2 | Spirit Sense | +5 to notice haunts, and 75% (not 50%) for non-damaging effects on incorporeal foes. | lvl=1
1 | Channel Spirit | A spirit's bonus and boon for hours with no influence. A medium already channels better; only for a non-medium. | lvl=1
1 | Psychic Sensitivity | Occult skill unlocks. You already have them as a psychic caster. | lvl=1
1 | Absorb Spirit | Absorb a rejuvenating undead or haunt (+2 for a haunt channeler) at a cost in Con and Wis. Needs a death or a possession. | lvl=1
''', title='Medium feats', sort=True)
    c.rated('feat', '''
5 | Power Attack | –1 attack for +2 damage (+3 two-handed), growing with BAB. The champion's spirit bonus covers the attack penalty. | lvl=2; eitr=X:Removed under EitR. Risky Strike is a free combat option at BAB +1.
4 | Furious Focus | No Power Attack penalty on your first attack each round. | lvl=2; eitr=X:Its prerequisite is removed under EitR.
4 | Improved Critical | Doubles the threat range of one weapon. BAB +8. | lvl=11
3 | Weapon Focus | +1 attack with one weapon (champion days for a martial weapon). | lvl=2; eitr=5:Covers a whole weapon group under EitR.
3 | Combat Reflexes | More attacks of opportunity; a reach weapon champion locks down a hall. | lvl=1
3 | Step Up | Follow a foe who 5-foot steps away, keeping full attacks with sudden attack. | lvl=2
3 | Dodge | +1 dodge AC. Dex 13. Needed for Crane Style. | lvl=1; eitr=4:Merged with Mobility into one feat under EitR.
3 | Crane Style | Fighting defensively costs –1 and gives +1 more AC. Medium of the Master path (Dodge, unarmed strike, BAB +2). | lvl=3
3 | Crane Wing | +4 dodge AC against melee while fighting defensively with a hand free (lost once an attack misses by 4 or less); deflect one melee attack a round in total defense. BAB +5. | lvl=7
2 | Crane Riposte | An attack of opportunity on a deflected attacker. BAB +8. | lvl=11
2 | Lunge | +5 ft. reach for a round at –2 AC. BAB +6. | lvl=8
2 | Cleave | An extra attack on an adjacent foe when the first hits. Competes with sudden attack: full attacks are better. | lvl=2
2 | Vital Strike | Double weapon dice on a single attack. Weak with sudden attack and fleet charge, which both want full attacks. | lvl=8
2 | Two-Weapon Fighting | Two weapons; sudden attack adds to the full attack. Dex 15 on a Strength class. | lvl=1
2 | Exotic Weapon Proficiency | Only for an exotic weapon on non-champion days; the champion gives one each seance. | lvl=2; eitr=X:Removed under EitR (weapon groups).
2 | Armor Proficiency, Heavy | Heavy armor every day, not only on guardian days. Medium armor is usually enough. | lvl=1
''', title='Weapon and martial feats', sort=True)
    c.rated('feat', '''
4 | Point-Blank Shot | +1 attack and damage within 30 ft. The start of every archery line; champion and trickster archers. | lvl=1
4 | Precise Shot | No –4 for shooting into melee. | lvl=1; eitr=5:Needs no prerequisite under EitR (Point-Blank Shot needs it instead).
4 | Rapid Shot | One more arrow on a full attack; stacks with sudden attack and haste. Dex 13. | lvl=1
3 | Deadly Aim | –1 attack for +2 damage with ranged attacks. Dex 13. | lvl=2; eitr=X:Removed under EitR (Risky Strike covers ranged attacks).
3 | Clustered Shots | Total your arrows' damage against DR once. BAB +6. | lvl=8
2 | Manyshot | Two arrows with the first attack. Dex 17, BAB +6. | lvl=8
''', title='Archery feats', sort=True)
    c.rated('feat', '''
3 | Bodyguard | Aid another to an adjacent ally's AC as an attack of opportunity. A guardian's job. | lvl=1
3 | In Harm's Way | Take the hit for an ally you protect with Bodyguard. | lvl=1
3 | Shield Focus | +1 shield AC; guardian days only (you have no shield proficiency otherwise). | lvl=2; eitr=5:Also +4 AC against ranged attacks under EitR.
3 | Lingering Performance | Storyteller: performance lasts 2 rounds after you stop (it counts as bardic performance for feats). | lvl=1
3 | Extra Performance | Storyteller: six more rounds of performance a day. | lvl=1
''', title='Guardian and Storyteller feats', sort=True)
    c.rated('feat', f'''
4 | Extend Spell | Double duration for +1 level: [[Heroism]], [[Fly]], [[Death Ward]] last all morning. | lvl=1
3 | Spell Focus | +1 DC in one school. Archmage blasts (evocation) or the medium's own enchantments. | lvl=1
3 | Persistent Spell | A foe that saves must save again. +2 levels: only worth it on archmage days with high slots. | lvl=1
3 | Combat Casting | +4 to cast defensively. The guardian's influence penalty forces you to cast defensively. | lvl=1
2 | Logical Spell | Drop the emotion component for +1 level: cast while shaken. | lvl=1
2 | Quicken Spell | +4 levels: only a 1st- or 2nd-level spell in an archmage's top slots. | lvl=1
2 | Spell Penetration | +2 on caster level checks against spell resistance. | lvl=1
1 | Intuitive Spell | Drop the thought component for +1 level. Rarely needed. | lvl=1
''', title='Spellcasting and metamagic feats', sort=True)
    c.rated('feat', f'''
4 | Improved Initiative | +4 initiative: offsets the –2 you take at 3 influence. | lvl=1
4 | Toughness | +3 hit points, +1 per Hit Die beyond 3. | lvl=1
3 | Iron Will | +2 Will. A failed Will save at 4 influence can end your day. | lvl=1
3 | Great Fortitude | +2 Fortitude, a poor save (the champion and guardian help). | lvl=1
3 | Lightning Reflexes | +2 Reflex, a poor save (the guardian and trickster help). | lvl=1
2 | Improved Iron Will | Reroll one Will save a day. | lvl=1
2 | Skill Focus | +3 (+6 at 10 ranks) on one skill. Perform for the Storyteller. | lvl=1
2 | Persuasive | +2 Diplomacy and Intimidate. A marshal face. | lvl=1
2 | Leadership | A cohort and followers. | lvl=7; ask={ask["leadership"]}
''', title='Defence and social feats', sort=True)
    c.rated('feat', f'''
4 | Craft Wondrous Item | Half price on your cloak, belt and headband. Caster level 3rd. | lvl=6; ask={ask["crafting"]}
3 | Craft Magic Arms and Armor | Your champion weapon and spirit-bonded medium armor at half price. Caster level 5th. | lvl=8; ask={ask["crafting"]}
''', title='Item creation feats', sort=True)
    c.h('Feat plans, 1st to 20th level')
    c.p(f'Three general plans. Each Build Path in [[ch:build-paths]] has its own level table. Feats at odd levels; a human adds one more at 1st. Crafting '
        f'feats sit late because the build checks treat a medium\'s caster level as level minus 3 (Ask Your GM #{ask["cl"]}).', 'small')
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='The Medium of the Master gets Improved Unarmed Strike free at 1st and a style feat with both follow-ups at 17th. Legendary champion (17th) adds '
                 'two combat feats each champion day, such as Weapon Specialization and Greater Weapon Focus.')
