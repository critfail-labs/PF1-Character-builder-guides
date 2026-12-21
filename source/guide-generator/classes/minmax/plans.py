"""Min-Max Tome: ready-made stacks. Each plan lists layers (permanent, pre-buff, in combat) with the bonus type, so no two rows share a type."""

PLANS = [
    ('The unhittable front line (AC, 12th level)', 'A sword-and-board fighter with Dex 16 and 108,000 gp.', 10, [
        ('Permanent', 'Mithral breastplate +3', 'armor', 9),
        ('Permanent', 'Heavy steel shield +3 and [[Shield Focus]]', 'shield', 6),
        ('Permanent', 'Dex 16 + belt +2 (Dex 18), capped by the mithral breastplate\'s max Dex 5', 'Dex', 4),
        ('Permanent', '[[Amulet of Natural Armor]] +2', 'enhancement to natural armor', 2),
        ('Permanent', '[[Ring of Protection]] +2', 'deflection', 2),
        ('Permanent', '[[Dusty Rose Prism (Normal) Ioun Stone|Dusty rose prism ioun stone]]', 'insight', 1),
        ('Permanent', '[[Dodge]]', 'dodge', 1),
        ('In combat', '[[Haste]] from the party caster', 'dodge (stacks)', 1),
        ('In combat', 'Fighting defensively with 3 ranks of Acrobatics', 'dodge (stacks)', 3),
    ], 'Every row is a different type except the dodge rows, and dodge stacks. Touch AC is 10 + 4 + 2 + 1 + 1 + 1 + 3 = 22 in combat: the gap to fix next is '
       'deflection and insight, which count against touch. {{label:eitr}} With The Elephant in the Room on, fighting defensively is replaced by '
       'Defensive Stance (+2 dodge at BAB 12, no Acrobatics bonus): AC 38 and touch 21.'),
    ('The iron will (Will save, 12th level)', 'A fighter (poor Will) with Wis 12.', 0, [
        ('Permanent', 'Base Will (fighter 12)', 'base', 4),
        ('Permanent', 'Wis 12 + headband of inspired wisdom +2 (Wis 14)', 'Wis', 2),
        ('Permanent', '[[Cloak of Resistance]] +4', 'resistance', 4),
        ('Permanent', '[[Iron Will]]', 'untyped (feat)', 2),
        ('Permanent', '[[Indomitable Faith]]', 'trait', 1),
        ('Permanent', '[[Stone of Good Luck (Luckstone)|Luckstone]]', 'luck', 1),
        ('Pre-buff', '[[Heroism]] (10 min/level)', 'morale', 2),
        ('Bravery', 'Fighter bravery +3 (fear only)', 'untyped (fear only)', 0),
    ], 'A +16 Will saves against a 12th-level wizard\'s DC 23 on a 7 (70%); with base Will and Wis 12 alone (+5) it would need an 18 (15%). Bravery isn\'t counted: fear only.'),
    ('The archer\'s first arrow (attack, 10th level)', 'A fighter archer with Dex 22 and a +2 composite longbow.', 0, [
        ('Permanent', 'BAB', 'base', 10),
        ('Permanent', 'Dex 22', 'Dex', 6),
        ('Permanent', '+2 composite longbow', 'enhancement', 2),
        ('Permanent', '[[Weapon Focus]] and [[Greater Weapon Focus]]', 'untyped (feats)', 2),
        ('Permanent', 'Weapon training (bows) at fighter 10', 'untyped (class)', 2),
        ('Permanent', '[[Point-Blank Shot]] within 30 ft.', 'untyped (feat)', 1),
        ('Pre-buff', '[[Heroism]]', 'morale', 2),
        ('In combat', 'Inspire courage +2', 'competence', 2),
        ('In combat', '[[Prayer]]', 'luck', 1),
        ('In combat', '[[Haste]]', 'untyped', 1),
    ], 'Three buff types (morale, competence, luck) plus haste\'s untyped +1, and four untyped permanent sources: none overlapping. The Rapid Shot and Deadly Aim penalties come off this total.'),
    ('The save-or-lose wizard (DC, 15th level)', 'An Int-based caster with Int 18 at 1st, casting 8th-level spells.', 10, [
        ('Permanent', 'Spell level', 'base', 8),
        ('Permanent', 'Int 18 + 3 level increases + headband +6 + tome +2 = Int 29', 'Int', 9),
        ('Permanent', '[[Spell Focus]] and [[Greater Spell Focus]] (enchantment)', 'untyped (feats)', 2),
    ], 'DC 29. A foe with +20 on its strong save saves on a 9 (60%); with +12 on its weak save, only on a 17 (20%). '
       'Picking the weak save is worth more than every feat on this list.'),
    ('The all-seeing scout (Perception, 10th level)', 'Any class with Perception as a class skill and Wis 16.', 0, [
        ('Permanent', 'Ranks', 'base', 10),
        ('Permanent', 'Class skill', 'base', 3),
        ('Permanent', 'Wis 16', 'Wis', 3),
        ('Permanent', '[[Eyes of the Eagle]]', 'competence', 5),
        ('Permanent', 'Keen senses (elf, gnome, halfling)', 'racial', 2),
        ('Permanent', '[[Skill Focus]] (10 ranks)', 'untyped (feat)', 6),
        ('Permanent', '[[Alertness]] (10 ranks)', 'untyped (feat)', 4),
        ('Permanent', '[[Stone of Good Luck (Luckstone)|Luckstone]]', 'luck', 1),
        ('Pre-buff', '[[Heroism]]', 'morale', 2),
        ('Pre-buff', '[[Acute Senses]] from a 10th-level caster (1 min/level)', 'enhancement', 20),
    ], '+36 all day, +56 for the room you are about to search. Take 10 for 66. Skills have no natural 1, so every point pays until you succeed on any roll.'),
    ('The first to act (initiative, any level)', 'Any character with Dex 18.', 0, [
        ('Permanent', 'Dex 18', 'Dex', 4),
        ('Permanent', '[[Improved Initiative]]', 'untyped (feat)', 4),
        ('Permanent', '[[Reactionary]]', 'trait', 2),
        ('Permanent', '[[item:Dueling|Dueling]] weapon (drawn)', 'enhancement', 4),
        ('Permanent', '[[Rod of Alertness]] in hand', 'insight', 1),
        ('Permanent', '[[Dusty Rose Prism (Cracked) Ioun Stone|Cracked dusty rose prism]]', 'competence', 1),
        ('Permanent', '[[Righteous Medal]] (Dex)', 'sacred', 1),
    ], '+17: an average roll of 10 gives 27, and even a roll of 1 gives 18. Add [[Anticipate Peril]] (+5 insight in place of the rod\'s +1) for one fight.'),
]

# Each plan's total against the median monster of a CR (targets.stats): (CR, text builder)
CMP = {
    'The unhittable front line': (12, lambda o, t: f"The median CR 12 creature attacks at +{o['atk']}: against AC {t} it needs a {t - o['atk']} "
                                  f"({max(5, 105 - 5 * (t - o['atk']))}%). Even the toughest one in ten (+{o['atk90']}) needs a {t - o['atk90']}."),
    'The iron will': (12, lambda o, t: f"The median CR 12 ability DC is {o['dc']}: +{t} saves on a {max(2, o['dc'] - t)} "
                      f"({min(95, 105 - 5 * max(2, o['dc'] - t))}%)."),
    'The archer': (10, lambda o, t: f"The median CR 10 AC is {o['ac']} (toughest one in ten {o['ac90']}): the first arrow at +{t} hits on a "
                   f"{max(2, o['ac'] - t)}, and the second iterative (–5) on a {max(2, o['ac'] - t + 5)}."),
    'The save-or-lose wizard': (15, lambda o, t: f"Median CR 15 saves: Fort +{o['fort']}, Ref +{o['ref']}, Will +{o['will']}, weakest +{o['low']}. "
                                f"DC {t} against the weakest save: it fails on a {t - o['low'] - 1} or less "
                                f"({min(95, 5 * (t - o['low'] - 1))}%)."),
    'The all-seeing scout': (10, lambda o, t: f"The median CR 10 creature has Perception +{o['per']}; a +{t} scout outdoes the best "
                             f"one in ten (+{o['per90']}) by {t - o['per90']}."),
    'The first to act': (10, lambda o, t: f"The median CR 10 initiative is {o['init']:+d}: +{t} acts first about "
                         f"{round(100 * _opposed(t - o['init']))}% of the time; against the quickest one in ten ({o['init90']:+d}), "
                         f"{round(100 * _opposed(t - o['init90']))}%."),
}


def _opposed(d):
    from .targets import opposed
    return opposed(d)


def plans(g, ask):
    from .targets import stats
    S, _ = stats(g._ref)
    c = g.chapter('Ready-Made Stacks', 'Worked examples: one source per type, totalled', key='plans')
    c.p('Each stack below takes one source per bonus type from the number chapters and adds them up, layer by layer: what you own (permanent), '
        'what you cast before the door (pre-buff), and what the party adds in the fight. Use them as templates: swap any row for another source of '
        'the **same type** from the chapter, and the total changes by the difference.', 'body')
    for title, who, base, rows in [(p[0], p[1], p[2], p[3]) for p in PLANS]:
        note = [p[4] for p in PLANS if p[0] == title][0]
        c.h(title)
        c.p(who, 'small')
        body, total = [], base
        if base:
            body.append(['Base', '10 (the base of every AC and DC)', '—', '10', '10'])
        for layer, src_, typ, val in rows:
            total += val
            body.append([layer, src_, typ, f'+{val}' if val else '—', str(total)])
        c.table(['Layer', 'Source', 'Type', 'Bonus', 'Running total'], body, [0.13, 0.47, 0.18, 0.1, 0.12])
        c.p(note, 'small')
        cmp = next((v for k, v in CMP.items() if title.startswith(k)), None)
        if cmp:
            c.p('**Against the targets ([[ch:targets]]):** ' + cmp[1](S[cmp[0]], total), 'small')


ORDER = ['Enhancement', 'Enhancement (natural armor)', 'Armor', 'Shield', 'Natural armor', 'Deflection', 'Dodge', 'Insight', 'Luck', 'Morale',
         'Competence', 'Circumstance', 'Sacred', 'Profane', 'Resistance', 'Alchemical', 'Inherent', 'Racial', 'Size', 'Trait']


def crossref(g, ask):
    """Reverse index: for each bonus type, every number the tome lists it for, built from the source rows of the number chapters."""
    rows = g.meta.get('bonus_sources', [])
    c = g.chapter('Bonus Types, Number by Number', 'The reverse index: pick a bonus type, see every number it can raise', key='crossref')
    c.p('The number chapters answer "what raises my AC?". This chapter answers the other question: "I already have a luck bonus to '
        'attack: what else can luck raise?" and "which of my numbers still has no sacred bonus?". It is built from every source row in '
        'the tome, so it lists exactly what the chapters list. A bonus type you have filled on one number may still be open on another: '
        'a luckstone fills luck on saves and skills but not on attack or AC.', 'body')
    by = {}
    for r in rows:
        by.setdefault(r['type'], {}).setdefault(r['number'], []).append(r)
    body = []
    for t in ORDER:
        if t not in by: continue
        nums = by[t]
        cells = []
        for num, rs in nums.items():
            names = []
            for r in rs:
                n = r['source']
                if n not in names: names.append(n)
            cells.append(f"**{num}**: " + ', '.join(names[:4]) + (f' (+{len(names) - 4} more)' if len(names) > 4 else ''))
        stacks = 'yes' if any(r['stacks_with_itself'] for rs in nums.values() for r in rs) else 'no'
        body.append([f'**{t}**', stacks, str(len(nums)), '; '.join(cells)])
    c.table(['Bonus type', 'Stacks with itself', 'Numbers', 'Where the tome lists it, with examples'], body, [0.14, 0.09, 0.08, 0.69],
            title='Table: every typed bonus in the tome, by the numbers it reaches')
    c.callout('tip', 'How to use the reverse index',
              'Write your current bonuses on each number by type (the character sheet\'s own breakdown). For each open type on a number '
              'you care about, find that type here and pick the cheapest source. The fastest wins are usually types that are open on '
              'several numbers at once: a single morale source ([[Good Hope]]) or luck source ([[Prayer]]) fills attack, damage, saves '
              'and skills together.')
