"""Gunslinger tome: level by level, skills and crafting, and the spells that help or hurt a gunslinger.

Class features by level are from the Gunslinger class table in builder-ref. Skill notes are from the class skill list and the feat, deed and
item texts that name skills. Spell notes are from the spell texts in builder-ref (text/spells.json); the gunslinger casts no spells, so these
are spells allies cast, potions, wands (with Use Magic Device) or effects to expect from enemies.
"""

LEVELS = [
    ['1', 'Grit, deadeye, gunslinger\'s dodge, quick clear, gunsmith (a battered gun, Gunsmithing)', 'Rapid Reload and Point-Blank Shot. '
     'Upgrade the battered gun to masterwork as soon as you have 300 gp.'],
    ['2', 'Nimble +1', 'Buy paper cartridges: with Rapid Reload a pistol now reloads as a free action.'],
    ['3', 'Gunslinger initiative, pistol-whip, utility shot', 'Precise Shot. Keep 1 grit in the pool for initiative.'],
    ['4', 'Bonus feat (combat or grit), ability increase', 'Rapid Shot: two shots a round, three from 6th.'],
    ['5', 'Gun training 1: Dex to damage with one gun type', 'Your damage jumps. Deadly Aim.'],
    ['6', 'Nimble +2; BAB +6/+1', 'An iterative attack: three shots a round with Rapid Shot.'],
    ['7', 'Dead shot, startling shot, targeting', 'Targeting is the best deed in the class. Extra Grit to pay for it.'],
    ['8', 'Bonus feat, ability increase', 'Weapon Focus, so Snap Shot can follow at 9th.'],
    ['9', 'Gun training 2', 'A second gun type (a backup gun, or the musket for range).'],
    ['10', 'Nimble +3', 'Buy a reliable gun and distance or seeking.'],
    ['11', 'Bleeding wound, expert loading, lightning reload; BAB +11/+6/+1', 'Signature Deed. Reloading no longer provokes.'],
    ['12', 'Bonus feat, ability increase', 'Improved Critical: more criticals, more grit.'],
    ['13', 'Gun training 3', 'Clustered Shots against damage reduction.'],
    ['14', 'Nimble +4', ''],
    ['15', 'Evasive, menacing shot, slinger\'s luck', 'Evasion and improved uncanny dodge for free; Impressive Grit.'],
    ['16', 'Bonus feat, ability increase; BAB +16', 'A fourth BAB attack: five shots a round with Rapid Shot.'],
    ['17', 'Gun training 4', ''],
    ['18', 'Nimble +5', ''],
    ['19', 'Cheat death, death\'s shot, stunning shot', 'Keep 1 grit for cheat death.'],
    ['20', 'Bonus feat, ability increase, true grit (or an alternate capstone)', 'True grit on targeting and deadeye, or Personal Armory.'],
]

SKILLS = '''
5 | Perception | Wis-based and a class skill. Spot the ambush so you act in the surprise round. | ref=no
4 | Acrobatics | Dex-based: move past foes to a clear line without provoking, and jump with daring vault or Leaping Shot. | ref=no
4 | Craft (alchemy) | 1 rank lets Gunsmithing make alchemical cartridges at half price; 3 ranks open Battering Ram and Blowout Shot Deed. | ref=no
3 | Intimidate | Class skill: demoralize, Gun Twirling, Black Powder Spectacle, screaming bullets. 7 ranks for Signature Strike Style. | ref=no
3 | Sleight of Hand | Hide a coat pistol (+2) or a holdout gun; 1 rank for Secret Stash Deed. | ref=no
3 | Knowledge (engineering) | Siege engines (Siege Engineer needs 5 ranks), and the Siege Gunner\'s engineer training. | ref=no
3 | Bluff | Class skill: a Mysterious Stranger or Buccaneer is the party face; 4 ranks for No Name. | ref=no
2 | Heal | Treat your own wounds, and remove a burrowing bullet. | ref=no
2 | Survival, Climb, Swim, Ride | Class skills for an outdoor campaign. | ref=no
2 | Craft (weapons) | Not needed: Gunsmithing crafts firearms without a check. | ref=no
'''

ALLY_SPELLS = '''
5 | Haste | One extra shot at your full BAB in every full attack, +1 attack and AC. The best spell anyone can cast on you. |
4 | Greater Magic Weapon | Up to 50 bullets at +1 per four caster levels for hours. Cheaper than enchanting ammunition. |
4 | Stabilize Powder | A loaded gun\'s misfire range drops by 1 + 1 per five caster levels (minimum 0) for the ammunition in it. |
4 | Bullet Shield | +4 deflection (rising to +8) against firearms and ranged attacks. Your defense against enemy gunslingers and archers. |
3 | Reloading Hands | Once a round, phantom hands load your gun with conjured ammunition that counts as magic for DR. |
3 | Heroism | +2 on attacks, saves and skills for minutes per level. |
3 | Good Hope | +2 morale on attacks, saves and skills for the party. |
3 | Cat\'s Grace | +4 Dex: attack, damage (gun training), AC. |
3 | Ricochet Shot | A hit carries on to a second target within 20 ft., but the ricochet targets normal AC. |
3 | Bullet Ward | Hovering adamantine bullets give +10 AC against single firearm shots. A caster\'s defense against you, or an ally\'s for you. |
3 | Displacement | 50% miss chance against attacks on you. |
3 | Fly | Shoot from where melee foes can\'t reach. |
2 | Abundant Ammunition | Refills a container of nonmagical ammunition each round. Whether it refills black powder and cartridges is unclear. |
'''

ENEMY_SPELLS = '''
3 | Damp Powder | Ruins the loaded ammunition: the shot fails and clearing the gun takes a full-round action (a standard action if you identify it first, Spellcraft DC 16). |
3 | Destabilize Powder | +1 misfire range (more at higher levels) for the loaded ammunition. |
3 | Violent Misfire | Your next shot misfires; if it explodes, the burst is doubled at maximum damage and you take extra fire damage. |
3 | Flash Fire | Your gun flashes: Fortitude at -4 or blinded 1d4 rounds (everyone within 15 ft. saves too). |
2 | Recoil Fire | Your gun fires itself: you are flat-footed (or prone if already flat-footed), and the load is wasted. |
2 | Thunder Fire | A thunderous report: Fortitude at -4 or deafened, and +1 misfire range for a few rounds. |
2 | Weaken Powder | Halved range increment and -2 damage for the loaded shot. |
'''


def level_by_level(g, ask):
    c = g.chapter('The Gunslinger Level by Level', 'What each level gives, and what to do with it', key='levels')
    c.bottom('The class comes together at 5th (gun training), 7th (targeting) and 11th (lightning reload and Signature Deed). Your shots a round '
             'go from one at 1st to five at 16th with Rapid Shot, as long as every reload is a free action.')
    c.table(['Lvl', 'Class features', 'What to do'], LEVELS, [0.06, 0.47, 0.47])
    c.h('What a full attack looks like')
    c.table(['Level', 'Shots (pistol, Rapid Shot)', 'Damage per hit (pistol, within 30 ft.)'], [
        ['1st', '1 (Rapid Reload alone is a move action: reload, then shoot)', '1d8 + 1 (Point-Blank Shot)'],
        ['2nd to 5th', '2 (free-action reloads with paper cartridges and Rapid Reload, from 4th with Rapid Shot)',
         '1d8 + 1, plus Dex from 5th (gun training) and Deadly Aim from 5th'],
        ['6th to 10th', '3 (BAB +6/+1, and Rapid Shot)', '1d8 + Dex + 1 (+ Deadly Aim) + enhancement'],
        ['11th to 15th', '4 (BAB +11/+6/+1, and Rapid Shot)', 'The same; Clustered Shots totals it before DR'],
        ['16th to 20th', '5 (BAB +16/+11/+6/+1, and Rapid Shot), 6 with haste', 'The same, x4 on a critical'],
    ], [0.14, 0.43, 0.43])
    c.p(f'Every shot inside the first range increment is against touch AC, so most of them hit, and Deadly Aim still '
        f'adds its damage (Ask Your GM #{ask["deadly"]}). The Pistolero and Musket Master add +1 per four levels after 5th to their Dex damage; the Mysterious Stranger adds '
        'Charisma with focused aim.', 'small')


def skills_and_crafting(g, ask):
    c = g.chapter('Skills and Gunsmithing', 'Skills worth ranks, and what Gunsmithing saves you', key='skills')
    c.bottom('4 + Int skill ranks: Perception and Acrobatics first, then 1 rank of Craft (alchemy) so Gunsmithing makes cartridges at half price. '
             'Gunsmithing pays for itself many times over: ammunition at a tenth, guns at half price, and a free repair every day.')
    c.rated('skill', SKILLS, title='Skills, rated')
    c.h('What Gunsmithing does for you')
    c.table(['Use', 'Cost and time (Gunsmithing text)', 'What it means'], [
        ['Restore a broken firearm', 'An hour a day, during a rest; no check.', 'Quick clear fixes a misfire in combat; Gunsmithing fixes '
                                                                                'anything else the next morning.'],
        ['Upgrade the battered gun', '300 gp and 1 day (gunslinger only).', 'A masterwork gun of its type that you can then enchant.'],
        ['Craft early firearms', 'Half the price; 1 day per 1,000 gp. Advanced firearms at your GM\'s discretion.', 'A pistol for 500 gp, a musket '
                                                                                                                  'for 750 gp.'],
        ['Craft bullets, pellets, powder', 'A tenth of the price; 1 day per 1,000 gp of ammunition.', '30 bullets for 3 gp, a dose of powder for '
                                                                                                    '1 gp.'],
        ['Craft alchemical cartridges', 'Half the price, with 1 rank of Craft (alchemy).', 'Paper cartridges for 6 gp each. Metal cartridges at '
                                                                                          'your GM\'s discretion.'],
        ['Without a gunsmith\'s kit', 'You can\'t construct or maintain firearms at all.', 'Carry one (15 gp).'],
    ], [0.22, 0.4, 0.38])
    c.p(f'Crafting time and downtime are a table question (Ask Your GM #{ask["crafting"]}). At the Gambit, where guns cost a tenth, crafting '
        f'saves less on guns; whether ammunition is a tenth too is Ask Your GM #{ask["gambit"]}.', 'small')


def spells_for_you(g, ask):
    c = g.chapter('Spells That Help and Hurt a Gunslinger', 'Ask your casters for these; watch for those', key='spells')
    c.bottom('[[Haste]] is the best thing a caster can do for you, then [[Greater Magic Weapon]] on a box of bullets and [[Stabilize Powder]] '
             'on a misfire-prone gun. Enemy casters have a whole family of powder-ruining spells: carry a backup gun and learn Spellcraft or '
             'keep an ally who has it.')
    c.p('A gunslinger casts no spells. These come from allies, potions, scrolls or wands (with Use Magic Device). Spell levels vary by class; '
        'see each spell\'s link. Enemy spells allow a Will save for the gun (an object); a loaded backup gun and a '
        '[[Gunsmith\'s kit (Weapons, Firearm)|gunsmith\'s kit]] answer all of them. Also handy at 2: [[Fabricate Bullets]] (a pound of lead into bullets), [[Alchemical Tinkering]] (swap a gun for '
        'minutes) and [[True Strike]] (+20 on one big shot).', 'small')
    c.rated('spell', ALLY_SPELLS, title='Spells to ask for', sort=True)
    c.rated('spell', ENEMY_SPELLS, title='Spells enemies use against you', sort=True)
