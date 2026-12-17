"""Kineticist tome: feats by role and feat plans 1 to 20. Every note is checked against the feat text in builder-ref.
The kineticist feats are the feats whose text names the kineticist, kinetic blast, wild talents or burn (18 in builder-ref, of which the
monster feat Draconic Heritage and the paladin feat Sunblade only mention it). Lvl for feats with a 'kineticist level N' prerequisite is set
by hand (the build check reads only BAB, fighter level, caster level, skill ranks and feats). EitR lines are from The Elephant in the Room."""

PLAN_COLUMNS = ['Blaster', 'Blade (kinetic blade and whip)', 'Controller and defender']
# A kineticist gets a feat at every odd level (a human adds one at 1st). Weapon Focus needs BAB +1 (kineticist 2nd), so it comes at 3rd.
PLANS = [
    ('1', 'Point-Blank Shot', 'Toughness', 'Improved Initiative'),
    ('3', 'Precise Shot', 'Weapon Focus (kinetic blast)', 'Toughness'),
    ('5', 'Weapon Focus (kinetic blast)', 'Combat Reflexes', 'Iron Will'),
    ('7', 'Extra Wild Talent', 'Extra Wild Talent', 'Extra Wild Talent'),
    ('9', 'Improved Initiative', 'Dodge', 'Mobile Gathering'),
    ('11', 'Improved Critical (kinetic blast)', 'Improved Critical (kinetic blast)', 'Extra Wild Talent'),
    ('13', 'Extra Wild Talent', 'Iron Will', 'Point-Blank Shot'),
    ('15', 'Iron Will', 'Extra Wild Talent', 'Precise Shot'),
    ('17', 'Toughness', 'Lunge', 'Weapon Focus (kinetic blast)'),
    ('19', 'Extra Wild Talent', 'Improved Initiative', 'Elemental Overload'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Kineticist feats, ranged-attack feats that work with blasts, and defense', key='feats')
    c.bottom('A blaster takes [[Point-Blank Shot]], [[Precise Shot]] (shooting into melee is otherwise –4) and [[Weapon Focus]] (kinetic blast), '
             'then [[Extra Wild Talent]] from 7th as often as you like. Everyone wants [[Toughness]] (burn eats hit points), [[Improved Initiative]] '
             'and [[Iron Will]]. A blade build adds [[Combat Reflexes]] for kinetic whip attacks of opportunity. Feats that need a full attack '
             '(Rapid Shot, Manyshot) or Vital Strike don\'t work with blasts.')
    c.p(f'Lvl is the earliest kineticist level that meets the prerequisites (ability scores aside). Kinetic blasts count as weapons for feats such '
        f'as Weapon Focus (class text). Whether feats that name "ranged attacks" or "melee attacks" without naming weapons (Deadly Aim, Power Attack '
        f'with kinetic blade) work with blasts is Ask Your GM #{ask["feats"]}.', 'small')
    c.h('Kineticist feats')
    c.rated('feat', f'''
5 | Extra Wild Talent | A wild talent (infusion or utility) at least 2 levels below the highest you can use, from any of your elements. Take it many times. | lvl=6
3 | Kinetic Invocation | Spells of your elements become utility talents (1 burn each, ending when your burn is removed): expeditious retreat, gaseous form, wind walk and more. A lot of utility for one feat. | lvl=1
3 | Mobile Gathering | Move half your speed while gathering power. Movement provokes and raises the concentration DC. | lvl=7
3 | Kinetic Crafting | Craft magic items with your kineticist level as caster level and wild talents as spell prerequisites. | lvl=3; ask={ask["crafting"]}
2 | Expanded Metakinesis | Disrupting, ectoplasmic, furious, merciful or piercing metakinesis for 1 burn. Piercing (against spell resistance) is the pick. | lvl=5
2 | Gather Might | Gathered power gives +2 Str, Dex and Con per point instead of a burn cut, until the end of your turn. For a blade build. | lvl=8
2 | Kinetic Counter | Ready a fire blast to counter water and ice effects (or water or cold to counter fire), even breath weapons, with a caster level check. |
2 | Elemental Overload | More fortification chance at 4+ burn. | lvl=15
2 | Delay Blast | Delay a blast 1 to 5 rounds: a trap for a door or a fleeing foe. |
2 | Elemental Ki | Burn works as a ki pool: an extra flurry attack, speed or dodge for 1 burn. Needs flurry of blows (the elemental ascetic has it). | lvl=4
1 | Enduring Might | Gather Might lasts until your next turn. | lvl=8
1 | Improved Elemental Counterspell | Counterspell more descriptors with a readied blast. Rarely used. | lvl=7
1 | Interweave Composite Blast | Combine simple blasts with another kineticist who has the feat. Needs a partner. |
1 | Kinetic Leap | +10 (or +20) on Acrobatics to jump once a day, at will for 1 burn. |
1 | Parting Blast | Explode when you die. |
1 | Primal Kineticist | Random blasts in primal magic zones. Campaign-specific. | ask={ask["regional"]}
''', sort=True)
    c.h('Ranged-attack feats with kinetic blasts')
    c.rated('feat', f'''
5 | Precise Shot | No –4 for blasting into melee. Every blaster needs it. | eitr=5:No prerequisite: take it first.
4 | Point-Blank Shot | +1 attack and damage within 30 ft., the blast\'s base range. | eitr=4:Needs Precise Shot.
4 | Weapon Focus | +1 attack with kinetic blast (the class text names Weapon Focus). | eitr=3:EitR Weapon Focus covers a fighter weapon group, and kinetic blast is in none. ASK YOUR GM.; ask={ask["eitr"]}
3 | Improved Critical | Doubles the blast\'s threat range (kinetic blast counts as a weapon for such feats). |
2 | Improved Precise Shot | Ignore cover and concealment short of total. Needs Dex 19 and BAB +11 (15th). |
2 | Deadly Aim | –1 attack for +2 damage on ranged attacks. Whether it applies to blasts is a table call. | ask={ask["feats"]}; eitr=X:Removed. Risky Strike gives the trade to everyone for free.
1 | Rapid Shot | Needs a full attack. A blast is a standard action, so it does nothing (the Elemental Annihilator\'s flurry of devastation is the exception). |
1 | Far Shot | A kinetic blast has a fixed range, not range increments. Does nothing for blasts. |
''', sort=True)
    c.h('Defense, initiative and saves')
    c.rated('feat', '''
4 | Toughness | +3 hit points, +1 per Hit Die past 3rd. Burn takes 1 hit point per level per point, so you need the cushion. |
4 | Improved Initiative | +4 initiative. A blaster should act first. |
4 | Iron Will | +2 Will, your weak save. |
3 | Dodge | +1 dodge AC. | eitr=3:Merged with Mobility.
2 | Mobility | +4 AC against attacks of opportunity for moving. | eitr=2:Merged with Dodge.
2 | Combat Casting | +4 on concentration checks to use a wild talent defensively (blasts are spell-like abilities and provoke). |
2 | Lightning Reflexes | +2 Reflex. Already a good save. |
1 | Great Fortitude | +2 Fortitude. Already a good save, with high Con. |
''', sort=True)
    c.h('Blade, whip and fist')
    c.rated('feat', f'''
4 | Combat Reflexes | Attacks of opportunity with a kinetic whip, which threatens until your next turn. |
4 | Weapon Finesse | Dex to attack with a light kinetic blade. | eitr=X:Removed: finesse weapons always use Dex. Whether a kinetic blade counts is a table call.; ask={ask["eitr"]}
3 | Lunge | +5 ft. reach for a –2 AC. More reach for kinetic blade. |
2 | Power Attack | –1 attack for +2 damage. Whether it adds to kinetic blade damage is a table call. | ask={ask["feats"]}; eitr=X:Removed. Risky Strike is free.
2 | Improved Unarmed Strike | Unarmed attacks for kinetic fist (the elemental ascetic gets it free). |
''', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='Prerequisites are met at each level: Weapon Focus needs BAB +1 (2nd), Extra Wild Talent kineticist 6th, Mobile Gathering 7th, '
                 'Improved Critical BAB +8 (11th), Lunge BAB +6 (8th), Elemental Overload 15th, Precise Shot needs Point-Blank Shot. A human adds a '
                 'feat at 1st: Precise Shot for the blaster (move the 3rd-level pick on), Improved Initiative for the blade, Toughness for the '
                 'controller. Under EitR take Precise Shot before Point-Blank Shot, and agree how Weapon Focus covers kinetic blast.')
