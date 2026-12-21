"""Gunslinger tome: firearm rules, reloading, every firearm and the ammunition.

The general firearm chapter of Ultimate Combat (pages 135 to 137) is not in builder-ref. The rules here are only what the reference files
state: the weapon and ammunition texts (text/equipment.json, group weapons-firearm), the deed texts, the Rapid Reload, Gunsmithing,
Prone Slinger and Field Repair feats, and three official FAQs (Firearms, Advanced Firearms and Rapid Reload, Inappropriately Sized Firearms).
Weapon statistics are the builder-ref records. Gambit prices are a tenth of the price (R0002, HOUSE RULE).
"""


def _gp(p):
    """'1,000 gp' -> '100 gp' (a tenth, the Gambit price)."""
    v = float(p.replace(',', '').split()[0]) / 10
    return (f'{v:,.0f}' if v >= 10 or v == int(v) else f'{v:g}') + ' gp'


# name, rating, stats (damage Medium, crit, range, misfire, capacity, hands), price, note
EARLY = [
    ('Pistol', 5, '1d8, x4, 20 ft., misfire 1, capacity 1, one-handed', '1,000 gp',
     'The default gun: the lowest misfire value of any early firearm, and with [[Rapid Reload]] and paper cartridges a free-action reload, so '
     'you full attack like an archer. Short range: stay within 20 ft. for touch AC.'),
    ('Musket', 5, '1d12, x4, 40 ft., misfire 1-2, capacity 1, two-handed', '1,500 gp',
     'Twice the range and a bigger die. Slow to reload (full-round, standard with Rapid Reload) unless you are a [[Musket Master]] or have '
     'lightning reload. A sniper\'s gun.'),
    ('Double-barreled pistol', 4, '1d8, x4, 20 ft., misfire 1-2, capacity 2, one-handed', '1,750 gp',
     'Two shots before reloading, or both at once at -4 each as a standard action (one target). Good before Rapid Reload, and for two-gun builds.'),
    ('Double-barreled musket', 4, '1d12, x4, 40 ft., misfire 1-3, capacity 2, two-handed', '2,500 gp',
     'Two musket shots per reload. The misfire value is high: keep it [[Reliable]] or carry a backup.'),
    ('Pepperbox', 4, '1d8, x4, 20 ft., misfire 1-2, capacity 6, one-handed', '3,000 gp',
     'Six barrels; turning the housing is a free action that needs a free hand. Six shots before you reload, at the cost of a higher misfire value.'),
    ('Dragoon Pistol', 4, '1d8, x3, 30 ft., misfire 1, capacity 3, one-handed', '1,500 gp',
     'Longer range than a pistol and three shots, but it fires only dragoon cartridges (a full-round reload, Rapid Reload helps) and is x3. '
     'Villain Codex.'),
    ('Dragoon Musket', 4, '1d12, x3, 60 ft., misfire 1-2, capacity 3, two-handed', '2,000 gp',
     'The longest range of the early guns. Dragoon cartridges only, and Fast Musket doesn\'t help reload them.'),
    ('Blunderbuss', 3, '1d8, x2, 15-ft. cone (pellets) or 10 ft. (bullet), misfire 1-2, capacity 1, two-handed', '2,000 gp',
     'A cone of pellets, or [[Alchemical cartridge (dragon\'s breath)|dragon\'s breath]] cartridges for 2d6 fire to everything in it. The '
     'scatter gun of the [[Scatter Gunner]] and [[archetype:Siege Gunner]]. x2 means few criticals and little grit back.'),
    ('Dragon pistol', 3, '1d6, x4, 15-ft. cone (pellets) or 10 ft. (bullet), misfire 1-2, capacity 1, one-handed', '1,000 gp',
     'A one-handed blunderbuss: the [[Firebrand]]\'s gun and a good backup cone for any gunslinger.'),
    ('Breech-loader', 3, '1d6, x4, 20 ft., misfire 1, capacity 2, one-handed', '3,000 gp',
     'A standard action (move with Rapid Reload) reloads both barrels. Smaller die than a pistol.'),
    ('Paddle-foot pistol', 3, '1d6, x3, 20 ft. or 20-ft. cone, misfire 1-2, capacity 4, one-handed', '2,500 gp',
     'Four barrels, a bullet or a scattering shot, but a maximum range of three increments.'),
    ('Air repeater', 3, '1d8, x4, 50 ft., misfire 1, capacity 6, two-handed', '600 gp',
     'Six shots per air reservoir (1 minute to swap, a full round with Rapid Reload). A broken misfire destroys the reservoir instead of exploding.'),
    ('Coat pistol', 2, '1d4, x3, 10 ft., misfire 1, capacity 1, one-handed', '750 gp',
     '+2 Sleight of Hand to hide it. A holdout gun, not a weapon to build around.'),
    ('Dagger pistol', 2, '1d4, x3, 10 ft., misfire 1, capacity 1, one-handed', '740 gp',
     'A coat pistol and a dagger in one; enchanted as a double weapon.'),
    ('Sword cane pistol', 2, '1d4, x3, 10 ft., misfire 1, capacity 1, one-handed', '775 gp',
     'A coat pistol in a sword cane. DC 15 Perception to see it is a weapon.'),
    ('Axe musket', 2, '1d8, x4, 30 ft., misfire 1-2, capacity 1, two-handed', '1,600 gp',
     'A short musket with a battleaxe head: enchanted as a double weapon. Gun training needs it as its own type.'),
    ('Warhammer musket', 2, '1d8, x4, 30 ft., misfire 1-2, capacity 1, two-handed', '1,600 gp',
     'The same idea with a warhammer head.'),
    ('Buckler gun', 2, '1d6, x4, 10 ft., misfire 1, capacity 2, one-handed', '750 gp',
     'A double-barreled gun on a buckler; one barrel at a time, always an off-hand weapon, and you remove the buckler to reload.'),
    ('Cylinder rifle', 2, '1d8, x4, 40 ft., misfire 1-3, capacity 8, two-handed', '6,000 gp',
     'Eight shots, but no cartridges, two full rounds to reload, and a misfire fires every loaded bullet with a 50% chance each to hit you.'),
    ('Culverin', 2, '2d8, x4, 30 ft. scatter, misfire 1, capacity 1, two-handed', '4,000 gp',
     'A hand cannon: -4 and knocked prone without a support. Four doses of powder a shot.'),
    ('Double hackbut', 2, '2d12, x4, 50 ft., misfire 1-2, capacity 2, two-handed', '4,000 gp',
     'Huge damage, but it must be mounted on its carriage (a full round to set up) or you take -4 and fall prone.'),
    ('Fire lance', 1, '1d6, x4, 10 ft., misfire 1-4, capacity 1, two-handed', '25 gp',
     'Targets normal AC, not touch AC, and is always treated as broken for misfires. Only a curiosity.'),
]

ADVANCED = [
    ('Revolver', 5, '1d8, x4, 20 ft., misfire 1, capacity 6, one-handed', '4,000 gp',
     'Six metal cartridges, and the cylinder turns by itself. With Rapid Reload an advanced firearm reloads as a free action (official FAQ). The '
     'best one-handed gun when your campaign allows advanced firearms, and at the Gambit it costs 400 gp.'),
    ('Rifle', 5, '1d10, x4, 80 ft., misfire 1, capacity 1, two-handed', '5,000 gp',
     '80-ft. increments and misfire 1. Move-action reload, free with Rapid Reload. The sniper\'s gun.'),
    ('Pepperbox rifle', 4, '1d10, x4, 80 ft., misfire 1-2, capacity 4, two-handed', '7,000 gp',
     'Four rifle shots; turning the housing is a free action.'),
    ('Shotgun', 3, '1d8, x2, 30-ft. cone (pellets) or 20 ft. (slug), misfire 1-2, capacity 1, two-handed', '5,000 gp',
     'A 30-ft. cone, twice a blunderbuss\'s.'),
    ('Double-barreled shotgun', 3, '1d8, x2, 30-ft. cone or 20 ft., misfire 1-2, capacity 2, two-handed', '7,000 gp',
     'Both barrels at one target with bullets: 2d8 each at -4.'),
]

AMMO = '''
5 | Alchemical cartridge (paper, bullet or pellet) | Black powder and a bullet or pellets in one paper packet: reloading is one step faster (a standard action becomes a move action, a move action a free action). Misfire value +1. Every pistol user\'s ammunition. | price=12 gp each (Gambit 1.2 gp, see the note)
4 | Firearm bullet (1) | With a dose of black powder, the basic load. Reloading takes the full time. | price=1 gp, powder 10 gp a dose
4 | Alchemical cartridge (dragon\'s breath) | Scatter weapons only: a 2d6 fire cone (Reflex DC 15 half) instead of an attack. Misfires if either damage die rolls a 1. | price=40 gp
3 | Metal cartridge | The only ammunition of advanced firearms. It doesn\'t speed reloading. | price=15 gp
3 | Firearm bullet, silver | Automatically confirms critical threats against lycanthropes. -1 damage. | price=25 gp
3 | Bullet, adamantine | Ignores hardness 20 or less against objects, and adamantine damage reduction. | price=61 gp
3 | Alchemical cartridge (entangling shot) | Scatter weapons only: half damage, Reflex DC 15 or entangled 2d4 rounds. Misfire value +2. | price=40 gp
3 | Alchemical cartridge (flare) | Half damage, the target is blinded 1 round (Fortitude DC 15 dazzled instead) and creatures within 20 ft. are dazzled. Misfire value +2 (+1 in a blunderbuss or dragon pistol). | price=10 gp
3 | Alchemical cartridge (gray dust) | Half damage, -10 on concentration and no casting defensively for 1d4 rounds. A caster stopper. | price=50 gp
2 | Alchemical cartridge (molten shot) | Scatter weapons only: fire damage, smoldering 1d6 a round (Reflex DC 15) and burning caltrops. Misfire value +2. | price=40 gp
2 | Alchemical cartridge (salt shot) | Scatter weapons only: nonlethal damage. Misfire value +1. | price=12 gp
2 | Alchemical cartridge (smoke cartridge) | Scatter weapons only: no damage, a 20-ft. smoke cloud. | price=35 gp
2 | Alchemical cartridge (toxin) | Scatter weapons only: a cone of burning gas that nauseates (Fortitude DC 15). Misfire value +1. | price=100 gp
2 | Pitted bullet | Holds a poison compound (DC -2 on the poison). Not with cartridges. | price=5 gp
2 | Bullet, screaming | +5 on an Intimidate check, or startling shot leaves the target flat-footed one round longer. | price=20 gp
'''


def _rows(guns):
    out = []
    for name, rating, stats, price, note in guns:
        out.append(f'{rating} | {name} | {stats}. {note} | price={price} (Gambit {_gp(price)})')
    return '\n'.join(out)


def firearm_rules(g, ref, ask):
    c = g.chapter('Firearms and Their Rules', 'Touch attacks, misfires, reloading, cartridges, and every gun rated', key='firearms')
    c.bottom('Take a pistol and paper cartridges, add [[Rapid Reload]] at 1st, and you reload as a free action and full attack against touch AC '
             'within 20 ft. Snipers take a musket (or a rifle where advanced firearms exist). Fix misfires with quick clear in combat and '
             'Gunsmithing after it. If your table allows advanced firearms, the revolver beats every early pistol.')
    c.callout('ask', 'Firearms are an optional rule',
              f'The rules below are from the firearm rules of Ultimate Combat (page 135) and the weapon, feat, deed and FAQ texts. Confirm your '
              f'table uses them as written (Ask Your GM #{ask["rules"]}).')
    c.h('The rules that make or break a gunslinger')
    c.table(['Rule', 'What the reference files say', 'Where it is stated'], [
        ['**Touch AC**', 'An early firearm attack inside the gun\'s first range increment resolves against touch AC. Beyond it, normal AC '
                         '(with the -2 per increment), unless you spend grit on deadeye or use a [[Far-Reaching Sight]] (full round, touch AC '
                         'at any increment). The shot is not a touch attack for feats such as Deadly Aim. Early guns reach five increments.',
         'Firearm rules (UC 135); deadeye deed; far-reaching sight'],
        ['**Advanced firearms**', 'Revolver, rifle, pepperbox rifle and shotguns use metal cartridges. They resolve against touch AC in their '
                                  'first five range increments and reach ten.',
         'Firearm rules (UC 135); weapon texts'],
        ['**Misfire**', 'Each gun has a misfire value (the natural attack rolls that misfire, such as 1 or 1-2). A misfire gives the gun the broken '
                        'condition. Cartridges and some guns raise the value; [[Reliable]] lowers it.',
         'Weapon texts; quick clear; gun training; reliable'],
        ['**Broken guns**', 'Broken raises the misfire value by 4 (gun training: by 2 with your trained type). A broken gun that misfires explodes, '
                            'centred on a corner of your square with a radius equal to its misfire burst (the number in brackets, such as "(5 ft.)"). '
                            'Everyone in the burst, you included, takes damage as if hit by the gun (DC 12 Reflex for half). A nonmagical gun is '
                            'destroyed; a magic one is wrecked until restored. Advanced guns never explode.',
         'Firearm rules (UC 135); gun training'],
        ['**No misfire on confirmation**', 'A misfire result on a critical confirmation roll is just a normal roll.', 'Official FAQ (Firearms)'],
        ['**Fixing a broken gun**', 'Quick clear (standard action, or a move action for 1 grit) fixes a misfire. [[Gunsmithing]] restores one '
                                    'broken firearm a day with an hour\'s work. [[Field Repair]]: a Craft check (DC 20 for a hand-held gun).',
         'Quick clear; Gunsmithing; Field Repair'],
        ['**Reload time**', 'One-handed firearm: a standard action. Two-handed firearm: a full-round action. Advanced firearms: a move action. '
                            'Loading needs at least one free hand and provokes attacks of opportunity.', 'Firearm rules (UC 135); Rapid Reload'],
        ['**Firing while prone**', 'Crossbows and firearms are the only ranged weapons you can use while prone. [[Prone Shooter]] makes it safer.',
         'Prone Slinger (Normal)'],
        ['**Gun size**', 'The size of a firearm never changes how many hands it takes, and a Medium character can\'t use a two-handed firearm '
                         'sized for a Large creature. Small guns deal a die less; a goblin\'s [[Goblin Gunslinger]] removes the size penalty '
                         'for Medium guns.', 'Official FAQ (Inappropriately Sized Firearms)'],
        ['**Double barrels**', 'Fire each barrel as a separate attack, or both at once as a standard action at -4 each against one target.',
         'Double-barreled pistol and musket'],
        ['**Ammunition**', 'An early firearm uses a bullet (or pellets) and a dose of black powder, or one alchemical cartridge. Advanced firearms '
                           'need metal cartridges. A powder horn protects powder from fire and misfires.', 'Weapon and ammunition texts'],
    ], [0.17, 0.58, 0.25])
    c.h('Reloading, step by step')
    c.p(f'From Rapid Reload, the cartridge text and the Rapid Reload FAQ. Loading needs one free hand (firearm rules); whether the two '
        f'one-step reductions stack exactly as shown is Ask Your GM #{ask["reload"]}. A free-action reload is what lets you take iterative attacks and Rapid Shot.',
        'small')
    c.table(['Gun', 'Base', 'Paper cartridge', 'Rapid Reload', 'Both', 'Lightning reload (11th)'], [
        ['Pistol and other one-handed early guns', 'Standard', 'Move', 'Move', '**Free**', 'Swift, or free with either; no AoO'],
        ['Musket and other two-handed early guns', 'Full-round', 'Standard', 'Standard', 'Move', 'Swift, or free with either; no AoO'],
        ['Musket with fast musket (Musket Master 3rd)', 'Standard', 'Move', 'Move', '**Free**', 'Swift, or free with either; no AoO'],
        ['Revolver, rifle and other advanced guns', 'Move', '(metal only)', '**Free** (FAQ)', '-', 'Swift, or free with Rapid Reload; no AoO'],
    ], [0.3, 0.11, 0.14, 0.14, 0.1, 0.21])
    c.callout('house', 'HOUSE RULE (Gambit, R0002): firearms are simple weapons at a tenth of the price',
              'Every class with simple weapon proficiency can fire a gun, up to advanced firearms, with no feat. A pistol costs 100 gp, a musket '
              '150 gp, a revolver 400 gp and a rifle 500 gp, so the revolver or rifle is the default at the Gambit table. The Gambit price is shown '
              f'beside every gun below. Whether the tenth also covers bullets, powder and cartridges is not in the summary this tome uses (Ask Your '
              f'GM #{ask["gambit"]}); if it does, a paper cartridge costs 1.2 gp and ammunition stops mattering. See [[ch:gambit]].')
    c.h('Early firearms')
    c.rated('firearm', _rows(EARLY), title='Early firearms', extra='price', sort=True)
    c.h('Advanced firearms')
    c.p(f'Advanced firearms need your GM\'s say-so in most campaigns (Ask Your GM #{ask["campaign"]}). The reference files also hold '
        'Adventure Path and Hidden Name 14 guns (the Nagant revolver, machine guns and mortars from Rasputin Must Die!, and the radium and Thark '
        'rifles from Barsoom); they exist only in those campaigns and are not rated.', 'small')
    c.rated('firearm', _rows(ADVANCED), title='Advanced firearms', extra='price', sort=True)
    c.h('Ammunition')
    c.rated('ammo', AMMO, title='Bullets and cartridges', extra='price')
    c.p('Gunsmithing crafts bullets, pellets and powder for a tenth of the price, and alchemical cartridges for half (with 1 rank in Craft '
        '(alchemy)); a day of work per 1,000 gp of ammunition.', 'small')
