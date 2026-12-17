"""Magic Item Guide: potions, scrolls and wands (one-use and charged spell items), then rods and staves.

Potion, scroll and wand prices are computed here from the Core Rulebook formulas (spell level x caster level x 50 / 25 / 750 gp,
0-level spells count as 1/2) at the lowest caster level a cleric or wizard can cast the spell, plus any costly material component.
Rods and staves are rated items whose prices come from builder-ref.
"""
from .data import gp, n
from .rows import rated

POTION_K, SCROLL_K, WAND_K = 50, 25, 750
MIN_CL = {0: 1, 1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}   # cleric or wizard (Core Rulebook Tables 15-12, 15-15, 15-17)
MAX_LEVEL = {'potion': 3, 'scroll': 9, 'wand': 4}
FORM_K = {'potion': POTION_K, 'scroll': SCROLL_K, 'wand': WAND_K}
CHARGES = {'potion': 1, 'scroll': 1, 'wand': 50}


def spell_item_price(form, level, component=0):
    """Market price of a potion, scroll or wand at the minimum cleric/wizard caster level. A costly material component
    is added once per use (50 times for a wand)."""
    assert level <= MAX_LEVEL[form], f'a {form} can\'t hold a {level}th-level spell'
    sl = 0.5 if level == 0 else level
    return sl * MIN_CL[level] * FORM_K[form] + component * CHARGES[form]


# rating | Name | note | spell=..., level=N, comp=gp  (the price is computed from these; the row links to the spell)
POTIONS = [
    (4, 'Potion of Cure Moderate Wounds', 'Cure Moderate Wounds', 2, 0, 'The emergency heal: 2d8+3 for a character the healer can\'t reach, or for the healer. Drinking provokes, so step back first.'),
    (4, 'Potion of Fly', 'Fly', 3, 0, 'Five minutes of flight (60 ft.) for anyone, at the lowest caster level. The answer to a chasm or a flying foe for a party without a caster who has the spell.'),
    (4, 'Oil of Magic Weapon', 'Magic Weapon', 1, 0, '+1 enhancement on one weapon for 1 minute: enough to beat DR/magic before your weapon is magic. 50 gp.'),
    (3, 'Potion of Enlarge Person', 'Enlarge Person', 1, 0, 'Large size for 1 minute: reach and bigger weapon dice for a melee character. Humanoids only; it takes the spell\'s full round.'),
    (3, 'Potion of Invisibility', 'Invisibility', 2, 0, 'Three minutes unseen for scouting or escape. Ends when you attack.'),
    (3, 'Potion of Water Breathing', 'Water Breathing', 3, 0, 'Ten hours of water breathing at the lowest caster level. Buy it before the underwater adventure, not during.'),
    (3, 'Potion of Remove Disease', 'Remove Disease', 3, 0, 'One cure when no cleric is around. A scroll is half the price if your healer can read it.'),
    (2, 'Potion of Barkskin', 'Barkskin', 2, 0, '+2 enhancement to natural armor for 30 minutes. It doesn\'t stack with an amulet of natural armor (both are enhancement).'),
    (2, 'Potion of Bull\'s Strength', 'Bull\'s Strength', 2, 0, '+4 Strength for 3 minutes. Doesn\'t stack with a belt (both enhancement); for characters who haven\'t bought one yet.'),
]
SCROLLS = [
    (5, 'Scroll of Breath of Life', 'Breath of Life', 5, 0, 'Brings back a character who died this round and heals 5d8 + CL. Every cleric party from 9th level should carry one.'),
    (4, 'Scroll of Raise Dead', 'Raise Dead', 5, 5000, 'The 5,000 gp diamond is part of the price. Two negative levels on the raised character. Buy it before you need it.'),
    (4, 'Scroll of Restoration', 'Restoration', 4, 100, 'Removes negative levels and ability damage and drain. With the 100 gp diamond dust; permanent negative levels need the 1,000 gp version.'),
    (4, 'Scroll of Remove Curse', 'Remove Curse', 3, 0, 'For the cursed item or the mummy rot. A caster level check against the curse, so higher-level readers do better.'),
    (4, 'Scroll of Dimension Door', 'Dimension Door', 4, 0, 'The escape spell: up to 400 ft. plus 40 ft. per level, with allies you touch. Arcane and psychic lists (wizard, sorcerer, bard, magus, witch, summoner and others), not cleric or druid.'),
    (3, 'Scroll of Fly', 'Fly', 3, 0, 'Cheaper than a potion when an arcane caster can read it, and lasts a minute per caster level.'),
    (3, 'Scroll of Comprehend Languages', 'Comprehend Languages', 1, 0, 'Reads one inscription or letter for 25 gp. Cheap, and a 1st-level spell no one prepares.'),
]
WANDS = [
    (5, 'Wand of Cure Light Wounds', 'Cure Light Wounds', 1, 0, '50 heals of 1d8+1 (about 275 hit points) for 750 gp: the cheapest healing between fights in the game. Anyone with Use Magic Device can use it.'),
    (5, 'Wand of Infernal Healing', 'Infernal Healing', 1, 0, 'Fast healing 1 for 1 minute: 10 hit points a charge for the same 750 gp, if no one minds the evil descriptor. On the cleric, oracle, sorcerer/wizard, witch, magus and several other lists.'),
    (4, 'Wand of Lesser Restoration', 'Lesser Restoration', 2, 0, 'Cures 1d4 ability damage to one score and removes fatigue (exhausted becomes fatigued). Shadows, poison and diseases drain the party; this keeps them going.'),
    (4, 'Wand of Mage Armor', 'Mage Armor', 1, 0, '+4 armor bonus for an hour a charge. For casters who wear no armor, before they can afford bracers of armor.'),
    (4, 'Wand of Shield', 'Shield', 1, 0, '+4 shield bonus and immunity to magic missile for a minute. A personal spell can go in a wand but not in a potion.'),
    (3, 'Wand of Enlarge Person', 'Enlarge Person', 1, 0, 'The party\'s enlarge on demand for a melee character, if an arcane caster or Use Magic Device user is there to use it.'),
    (3, 'Wand of Glitterdust', 'Glitterdust', 2, 0, 'Reveals invisible creatures (no save). The blindness uses the wand\'s minimum DC (13), so it fails against most foes past 5th level.'),
    (2, 'Wand of Magic Missile', 'Magic Missile', 1, 0, 'One missile (1d4+1) a charge at caster level 1st. Buy a higher caster level wand, or none.'),
]


def _rows(form, items):
    lines = []
    for rating, name, spell, level, comp, note in items:
        price = spell_item_price(form, level, comp)
        lines.append(f'{rating} | {name} | {note} | db={spell}; price={gp(price)}; slv={level}')
    return '\n'.join(lines)


def price_table():
    rows = []
    for level in range(0, 7):
        def cell(form):
            if level > MAX_LEVEL[form]:
                return '—'
            return gp(spell_item_price(form, level))
        rows.append([f'{level}' if level else '0 (cantrip)', f'{MIN_CL[level]}', cell('potion'), cell('scroll'), cell('wand')])
    return rows


def consumables(g, ref, ask):
    c = g.chapter('Potions, Scrolls and Wands', 'Spells in a bottle, on paper and in a stick: what each costs and who can use it', key='consumables')
    c.p('Potions, scrolls and wands are spells someone else cast for you. Their price is a formula, so you can price any of them yourself: '
        '**spell level × caster level × 50 gp** for a potion, **× 25 gp** for a scroll and **× 750 gp** for a 50-charge wand (a 0-level spell counts '
        'as ½). A costly material component is added on top, once per use. Shops sell them at the lowest caster level unless you pay for more.', 'lead')
    c.table(['', 'Potion or oil', 'Scroll', 'Wand'], [
        ['**Holds**', 'One spell of 3rd level or lower that targets creatures or objects (no personal spells)', 'Any spell, any level; one use', 'One spell of 4th level or lower; 50 charges'],
        ['**Price**', 'Spell level × caster level × 50 gp', 'Spell level × caster level × 25 gp', 'Spell level × caster level × 750 gp'],
        ['**Who can use it**', 'Anyone who can drink', 'The spell must be on your class list (or Use Magic Device). If your caster level is lower than the scroll\'s, '
                              'a caster level check (DC scroll\'s CL + 1)', 'The spell must be on your class list (or Use Magic Device DC 20)'],
        ['**Action**', 'Standard; provokes attacks of opportunity', 'Standard (or the spell\'s casting time); provokes like casting', 'Standard; doesn\'t provoke'],
        ['**Uses the caster level, DC and ability of**', 'The potion (minimum to cast)', 'The scroll', 'The wand'],
    ], [0.2, 0.27, 0.27, 0.26], title='Table: potions, scrolls and wands compared (Core Rulebook pg. 477, 490, 496)')
    c.table(['Spell level', 'Caster level', 'Potion', 'Scroll', 'Wand (50 charges)'], price_table(), [0.2, 0.16, 0.2, 0.2, 0.24],
            title='Table: price at the lowest caster level (cleric or wizard; computed)')
    c.p('**Per use, a wand is the bargain**: a wand of a 1st-level spell is 15 gp a charge, a potion of the same spell 50 gp. A potion is for '
        'whoever has no other way to cast it, in the moment; a scroll is the cheapest way for a caster to carry a spell they rarely prepare. '
        'A failed scroll caster level check without a mishap does not use up the scroll (official FAQ), and drinking a potion doesn\'t waive your save '
        'against it (official FAQ). Spells from items aren\'t yours: your Spell Focus and caster level feats don\'t apply (official FAQ).', 'small')
    rated(c, ref, 'consumable', _rows('wand', WANDS), title='Table: wands worth buying (best first)')
    rated(c, ref, 'consumable', _rows('potion', POTIONS), title='Table: potions and oils worth buying (best first)')
    rated(c, ref, 'consumable', _rows('scroll', SCROLLS), title='Table: scrolls worth buying (best first)')
    c.bottom('Carry a wand of cure light wounds from 2nd level, a few potions for the moment the healer drops, and from 9th level a scroll of breath of life.')
    return c


METAMAGIC_RODS = '''
5 | Rod of Metamagic, Extend | Doubles the duration of three spells a day. The lesser rod (3,000 gp) turns every 1st- to 3rd-level buff (mage armor, haste, heroism) into twice the value. The best first rod.
5 | Rod of Metamagic, Quicken | Three quickened spells a day: two spells in one round. Expensive and worth it at high level.
4 | Rod of Metamagic, Persistent | Targets who save must save again. Against strong saves, a persistent spell lands far more often (see the Min-Max Tome\'s DC math).
4 | Rod of Metamagic, Selective | Keep up to four allies out of your area spell. A blaster\'s friendly-fire fix.
4 | Rod of Metamagic, Maximize | Maximize three blasts a day. Best on spells with many dice.
4 | Rod of Metamagic, Dazing | Every creature that takes damage is dazed for rounds equal to the spell\'s original level (Will negates). Control on top of damage.
3 | Rod of Metamagic, Empower | +50% to variable numbers. Cheaper than maximize and better on high dice counts.
3 | Rod of Metamagic, Reach | Touch spells at close range and so on. Clerics with touch healing and inflicts.
'''

OTHER_RODS = '''
4 | Immovable Rod | Fixes in place and holds 8,000 lb. Doors, ladders, climbing aids, trapping a creature: the classic problem solver.
3 | Rod of Escape | +5 CMD against grapples and can\'t be pinned, plus +5 competence on Escape Artist. For casters who fear grapplers.
3 | Rod of Cancellation | Drains one magic item of its magic (Will DC 23) and is used up. A one-shot answer to a boss\'s best item.
3 | Rod of Absorption | Absorbs single-target spells and rays aimed at you or your gear and stores them for your own spells. A very expensive counterspell.
2 | Rod of Splendor | +4 enhancement to Charisma (no better than a headband, and it doesn\'t stack with one), plus noble clothing once a day and a palatial tent once a week.
1 | Rod of Wonder | A random effect each use. Fun, not reliable.
'''

STAVES = '''
5 | Staff of Healing | Cure serious wounds, lesser restoration, remove blindness/deafness and remove disease. Uses your caster level, so it heals more as you level.
4 | Staff of Life | Heal and raise dead (5 charges). Raises without a diamond: the spell\'s component is paid when the staff is made, not when you use it.
4 | Staff of Power | Ten attack and defense spells, +2 luck to AC and saves, a +2 quarterstaff, and a retributive strike. The wizard\'s end-game staff.
4 | Staff of Fire | Burning hands, fireball and wall of fire at your caster level and DCs. A cheap backup arsenal for any wizard or sorcerer with the spells on their list.
4 | Staff of Journeys | Endure elements, longstrider, pass without trace and freedom of movement (2 charges). The overland travel staff.
3 | Staff of Frost | Ice storm, wall of ice and cone of cold. Higher level than the staff of fire, same idea.
3 | Staff of Understanding | Comprehend languages, detect thoughts and tongues. Every language problem.
3 | Staff of the Master | A +1/+1 quarterstaff with three spells of one school; you can apply a metamagic feat you know by spending extra charges, without a longer casting time. One per school.
3 | Staff of Minor Arcana | Shield and magic missile for 8,000 gp. A first staff for a wizard.
2 | Staff of Blessed Relief | Create water, stabilize and bless. Cheap, but low-level utility a cleric already casts.
'''


def rods_staves(g, ref, ask):
    c = g.chapter('Rods and Staves', 'Metamagic rods, utility rods, and staves that cast at your level', key='rods-staves')
    c.p('**Anyone can use a rod**; you must hold it to use it. **A staff is a spell trigger item** like a wand (the spell must be on your list, or '
        'Use Magic Device), but it holds several spells, sets their save DCs with the **wielder\'s ability score and feats**, and uses the **wielder\'s '
        'caster level** when that is higher than the staff\'s, so it grows with you.', 'lead')
    c.h('Metamagic rods')
    c.p('A metamagic rod applies its feat to three spells a day without raising the spell slot. A lesser rod works on spells of 3rd level or lower, '
        'a normal rod on 6th or lower and a greater rod on 9th or lower (Core Rulebook pg. 484). A spontaneous caster still takes a full-round '
        'action to use one, as with a metamagic feat (quicken is the exception). A rod can\'t alter a spell-like ability (official FAQ).', 'body')
    c.table(['Metamagic feat (spell levels added)', 'Lesser', 'Normal', 'Greater'], [
        ['+1: Extend, Reach, Selective, Bouncing and others', '3,000 gp', '11,000 gp', '24,500 gp'],
        ['+2: Empower, Persistent and others', '9,000 gp', '32,500 gp', '73,000 gp'],
        ['+3: Maximize, Dazing, Echoing', '14,000 gp', '54,000 gp', '121,500 gp'],
        ['+4: Quicken', '35,000 gp', '75,500 gp', '170,000 gp'],
    ], [0.46, 0.18, 0.18, 0.18], title='Table: metamagic rod prices (from the rod entries)')
    rated(c, ref, 'item', METAMAGIC_RODS, title='Table: metamagic rods (best first)')
    rated(c, ref, 'item', OTHER_RODS, title='Table: other rods (best first)')
    c.h('Staves')
    c.p('A staff has **10 charges**, and each spell costs one or more. Each morning a caster who has one of its spells on their list can restore '
        'one charge by giving up a spell slot of the staff\'s highest spell level (one charge per staff per day, one staff per caster). The minimum '
        'caster level of a staff is 8th.', 'body')
    c.callout('note', 'How a staff is priced (Creating Staves, Core Rulebook pg. 552)',
              'The **highest-level spell**: 400 gp × spell level × caster level. **The next**: 300 gp × spell level × caster level. **Each other spell**: '
              '200 gp × spell level × caster level. Divide a spell\'s value by the charges it uses. This gives the cost to create; the market price is double.',
              f'**Staff of fire** (CL 8th): wall of fire {n(400 * 4 * 8)} ÷ 3 charges = {n(round(400 * 4 * 8 / 3))}, fireball {n(300 * 3 * 8)} ÷ 2 = '
              f'{n(300 * 3 * 8 // 2)}, burning hands {n(200 * 1 * 8)}: about {n(round(400 * 4 * 8 / 3) + 300 * 3 * 8 // 2 + 200 * 8)} gp to create, '
              'against a listed cost of 9,475 gp and a price of 18,950 gp. Published staves follow the formula closely, not exactly; use the listed price.',
              'Staves from the Advanced Player\'s Guide were misprinted at half price; the correct (double) prices are in Ultimate Equipment (official FAQ).')
    rated(c, ref, 'item', STAVES, title='Table: staves (best first)')
    c.bottom('A lesser extend rod is the first rod for any buffer; a staff is a caster\'s spare spell list that scales with level.')
    return c
