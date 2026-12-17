"""Min-Max Tome: how to use, stacking rules, and the math chapter (action economy, odds, buff value)."""
from guidegen import chapters

# Critical Fail Labs table baseline (requested 15 Dec 2026)
ROUNDS = (3, 4, 5)          # most combats
FIGHTS = (2, 3, 4)          # most adventuring days
DRAIN = (5, 6, 7)           # resource-drain dungeons


def pct(x):
    return f'{round(100 * x):d}%'


def hit(bonus_minus_ac):
    """Chance to hit when attack bonus - AC = d (needs d20 >= AC - bonus). Natural 1 misses, natural 20 hits."""
    need = -bonus_minus_ac
    return min(0.95, max(0.05, (21 - need) / 20))


def how_to_use(g, ask):
    c = g.chapter('How to Use This Tome', 'Find your number, read its bonus types, take one of each', key='how-to-use', numbered=False)
    c.p('MathFinder is a game of number go up. Almost every roll is d20 + a pile of bonuses, and the rules let you stack as many bonuses as '
        'you like as long as no two share a type. This tome is organized by the number you want to raise. Look at your Wisdom, turn to the '
        'Wisdom section, and you get every kind of bonus that can raise it, how much, what it costs and how long it lasts. Take the best '
        'source of each type you can afford, and your number goes up.', 'lead')
    c.callout('tip', 'Quick start',
              '**1.** Read [[ch:stacking]] once (ten minutes): the one rule that matters is that bonuses of the same type don\'t stack, '
              'except dodge, racial, untyped and most circumstance bonuses.',
              '**2.** Find your number in the Contents. Each number chapter opens with the formula, then a table of sources grouped by '
              'bonus type: **Type**, **Source**, **Bonus**, **Get it** (spell levels or item price and slot), **Lasts · action** and **Notes**.',
              '**3.** Pick one source per type. Permanent items first, then long buffs, then combat buffs. [[ch:math]] tells you which '
              'buffs are worth an action at your table, and [[ch:economy]] what each +1 costs in gold.',
              '**4.** For a finished example, see [[ch:plans]]: ready-made stacks for the common goals.')
    c.table(['Column', 'What it tells you'], [
        ['**Type**', 'The bonus type. Rows of one type compete: only the best one counts. **(stacks)** marks the types that add up.'],
        ['**Get it**', 'For a spell, the lowest level on each spell list (Wiz = sorcerer/wizard/arcanist, Clr = cleric/oracle; "+3" means three more '
                       'lists). For an item, its price and slot (k = thousand gp). Otherwise a feat, trait or class feature.'],
        ['**Lasts · action**', 'For a spell: duration · casting time · who it reaches (self, touch, range or area). "rd/lvl" is rounds per caster '
                               'level, "min/lvl" minutes, "hr/lvl" hours.'],
        ['**Notes**', 'What else it does, what it costs you, and anything that changes with The Elephant in the Room (teal label).'],
    ], [0.2, 0.8], small=False)
    chapters.ratings_and_labels(c, 'min-maxers')
    c.callout('note', 'Standard assumptions',
              '**Table baseline (Critical Fail Labs table):** most combats last **3 to 5 rounds**; an adventuring day has **2 to 4 combats**; a '
              'resource-drain dungeon can reach **5 to 7**. Every "is it worth it" figure in this tome uses these numbers. If your table runs '
              'longer or shorter fights, the formulas in [[ch:math]] let you redo them.',
              '**Wealth:** the Core Rulebook wealth by level (12th: 108,000 gp; 20th: 880,000 gp). Prices are the listed market prices; crafting '
              f'halves them (Ask Your GM #{ask["crafting"]}).',
              '**Ability scores:** 25-point buy, the project standard, when an example needs one.',
              '**Sources:** official material only for every main rule and rating. Third-party material appears only in teal, labelled THIRD-PARTY.',
              '**Lvl** under a rated name is the earliest character level a single-classed character can use it; for spells it is the '
              'lowest-level list.',
              '**Ratings** rate a source for raising its number, for a typical character who can get it. They are this tome\'s own; no '
              'community ratings appear.',
              'Rules text comes from the reference files. Every linked spell, feat, item and trait was checked against them by the build, and '
              'the .json carries every source row (meta.bonus_sources) for the character builder.')
    c.h('Find your number')
    c.table(['Your number', 'Chapter', 'First thing to buy', 'Biggest buff'], [
        ['Str, Dex, Con, Int, Wis, Cha', '[[ch:abilities]]', 'Belt or headband +2 (4,000 gp)', '[[Bull\'s Strength]] and the other +4 spells'],
        ['Armor Class, touch AC', '[[ch:ac]]', '[[Ring of Protection]] +1 (2,000 gp)', '[[Shield]] +4, [[Barkskin]]'],
        ['Fort, Reflex, Will', '[[ch:saves]]', '[[Cloak of Resistance]] +1 (1,000 gp)', '[[Heroism]], [[Good Hope]]'],
        ['Hit points', '[[ch:hp]]', 'Con belt +2 (4,000 gp)', '[[False Life]], [[Heroism, Greater]]'],
        ['Miss chance, DR, resistances, SR', '[[ch:defenses]]', '[[Cloak of Displacement (Minor)]] (24,000 gp)', '[[Displacement]]'],
        ['Healing', '[[ch:healing]]', 'A wand of [[Cure Light Wounds]] (750 gp)', '[[Heal]]'],
        ['Attack rolls', '[[ch:attack]]', '+1 weapon (2,000 gp plus masterwork)', '[[Haste]], [[Bless]]'],
        ['Damage, crits, attacks per round', '[[ch:damage]], [[ch:crits]], [[ch:attacks]]', '[[Keen]] on an 18–20 weapon; [[Boots of Speed]]', '[[Haste]], [[Lead Blades]]'],
        ['CMB, CMD', '[[ch:maneuvers]]', 'Weapon enhancement (counts on weapon maneuvers)', 'Every attack buff counts'],
        ['Initiative', '[[ch:initiative]]', '[[Improved Initiative]], [[Reactionary]]', '[[Anticipate Peril]]'],
        ['Speed, flight', '[[ch:speed]]', '[[Boots of Striding and Springing]] (5,500 gp)', '[[Fly]], [[Expeditious Retreat]]'],
        ['Skills', '[[ch:skills]]', 'A +5 competence item (2,500 gp)', '[[Acute Senses]] (Perception), [[Glibness]]'],
        ['Save DC, caster level, SR checks, concentration', '[[ch:casting]]', 'Headband for your casting ability', '—'],
        ['Spells per day', '[[ch:slots]]', '[[Pearl of Power]] (1,000 gp)', '—'],
        ['Craft checks and magic crafting', '[[ch:crafting]]', '[[Masterwork Tool|Masterwork tools]] (50 gp)', '[[Cooperative Crafting]] partner'],
        ['How high is enough', '[[ch:targets]]', '—', '—'],
    ], [0.27, 0.24, 0.27, 0.22], title='Table: where each number lives')


TYPE_ROWS = [
    ['**Alchemical**', 'No', 'Ability scores, some saves and skill checks', 'Mutagens and cognatogens, alchemical items and drugs'],
    ['**Armor**', 'No', 'AC (not touch AC)', 'Armor, [[Mage Armor]], [[Bracers of Armor]]. Force armor bonuses still count against incorporeal touch attacks'],
    ['**Circumstance**', 'Yes, from different sources', 'Situational: skills, attacks, AC', 'Masterwork tools, terrain, a crowbar. The Core Rulebook calls out "most" circumstance bonuses as stacking'],
    ['**Competence**', 'No', 'Skills, attack rolls, saves, CMB', 'Skill items, bardic inspire competence, [[Guidance]]'],
    ['**Deflection**', 'No', 'AC, including touch and flat-footed', '[[Ring of Protection]], [[Shield of Faith]]'],
    ['**Dodge**', '**Yes**', 'AC (touch too; lost when you lose your Dex bonus)', '[[Dodge]], [[Haste]], fighting defensively'],
    ['**Enhancement**', 'No', 'Ability scores; the armor, shield or natural armor bonus; weapon attack and damage; speed', 'Belts and headbands, magic armor and weapons, [[Barkskin]], [[Bull\'s Strength]]'],
    ['**Inherent**', 'No (the highest applies)', 'Ability scores only, +5 at most per score', '[[Wish]], manuals and tomes'],
    ['**Insight**', 'No', 'AC, attack, saves, skills, initiative', 'Ioun stones, divination spells, [[Foresight]]'],
    ['**Luck**', 'No', 'Almost anything', '[[Prayer]], [[Divine Favor]], [[Stone of Good Luck (Luckstone)|luckstone]], a hero point (+8)'],
    ['**Morale**', 'No', 'Attack, damage, saves, skills, Str and Con', '[[Heroism]], [[Good Hope]], [[Bless]], [[Rage]], inspire courage (its save bonus only)'],
    ['**Natural armor**', 'No', 'AC (not touch)', 'Racial hide; an *enhancement* bonus to natural armor ([[Amulet of Natural Armor]], [[Barkskin]]) adds on top'],
    ['**Profane / Sacred**', 'No (each type with itself)', 'AC, attack, damage, saves, ability scores', 'Divine effects: inquisitor judgments, [[Beacon of Luck]] and [[Veil of Heaven]] (sacred), [[Desecrate]] (profane, undead only)'],
    ['**Racial**', '**Yes**', 'Skills, saves against named effects', 'Race traits (a dwarf\'s hardy, an elf\'s keen senses)'],
    ['**Resistance**', 'No', 'Saving throws', '[[Cloak of Resistance]], [[Resistance]]'],
    ['**Shield**', 'No', 'AC (not touch)', 'Shields, the [[Shield]] spell. [[Shield of Faith]] is a deflection bonus despite its name'],
    ['**Size**', 'No', 'Str, Dex, Con (from size changes and polymorph)', '[[Enlarge Person]], [[Beast Shape I]] and other polymorph spells'],
    ['**Trait**', 'No', 'Whatever the trait names', 'Character traits: two traits that give a trait bonus to one number don\'t stack'],
    ['**Untyped**', '**Yes**, unless from the same source', 'Anything', 'Feats ([[Weapon Focus]], [[Skill Focus]]), class features, flanking +2, [[Haste]]\'s +1 attack'],
]


def stacking(g, ask):
    c = g.chapter('Number Go Up: How Stacking Works', 'The bonus types, what stacks, and the corner cases', key='stacking')
    c.p('Every bonus in MathFinder has a type, or no type. The Core Rulebook rule is short: **bonuses of the same type don\'t stack; only the '
        'best one applies.** Dodge bonuses, most circumstance bonuses and racial bonuses are the exceptions, and a bonus without a type (an '
        '"untyped" bonus) stacks with everything unless it comes from the same source. So the whole art of min-maxing a number is: find one '
        'source of every type that can apply, and add them up.', 'body')
    c.callout('note', 'The rule, in the Core Rulebook\'s words',
              '"Two bonuses of the same type don\'t generally stack. With the exception of dodge bonuses, most circumstance bonuses, and racial '
              'bonuses, only the better bonus of a given type works." "A bonus that doesn\'t have a type stacks with any bonus." "Bonuses without a '
              'type always stack, unless they are from the same source." (Combining Magic Effects and Special Spell Effects, Core Rulebook pg. 208.)')
    c.h('Every bonus type')
    c.table(['Type', 'Stacks with itself?', 'Usually applies to', 'Typical sources'], TYPE_ROWS, [0.15, 0.17, 0.28, 0.40])
    c.h('The six rules that decide every stack')
    c.table(['Rule', 'What it means', 'Example'], [
        ['**1. Same type: best one only**', 'Two enhancement bonuses to Strength: only the bigger counts.',
         '[[Bull\'s Strength]] (+4) and a +2 [[Belt of Giant Strength]]: +4, not +6.'],
        ['**2. Different types add up**', 'An enhancement, a morale, a size, an inherent and an alchemical bonus to Strength all count.',
         'Belt +6, rage (morale) +4, enlarge (size) +2, manual (inherent) +5: +17 Strength.'],
        ['**3. Same source never stacks**', 'Two castings of one spell, or one ability used twice, count once, even if untyped.',
         'Two clerics casting [[Bless]] on you: still +1.'],
        ['**4. The same ability modifier counts once**', 'Official FAQ: "Strength bonus" added twice to one roll is one source. But a typed bonus '
         'equal to an ability (a deflection bonus equal to your Cha) adds to that ability\'s own use.',
         'A paladin\'s divine grace (Cha to saves) and another untyped "Cha bonus to saves" don\'t stack.'],
        ['**5. Penalties stack**', 'Most penalties are untyped, so they all apply. Typed penalties of one type apply only the worst.',
         'Shaken (–2) and sickened (–2) on attacks: –4.'],
        ['**6. "Does not stack with"**', 'When a spell says it doesn\'t stack with another effect, only the overlapping part fails to stack (official FAQ).',
         '[[Blessing of Fervor]] and [[Haste]]: you get the haste benefits once, but blessing of fervor\'s other choices still work.'],
    ], [0.24, 0.40, 0.36])
    c.h('Corner cases that come up every session')
    c.table(['Case', 'Ruling'], [
        ['**Temporary vs permanent ability bonuses**', 'An ability increase lasting 1 day or less is temporary: it changes the stats that use the score '
         '(a +1 for every 2 points) (the Core Rulebook lists skill checks, saves, attacks, AC and spell DCs; a 2013 official FAQ says it applies to anything tied to the score); Con adds bonus hit points that are removed with it, and since slots and skill ranks are set when you prepare or level, a short buff adds neither in practice. A bonus '
         'that lasts longer than a day becomes permanent after 24 hours (belts and headbands say so in their text).'],
        ['**Only even scores matter**', 'Your modifier is (score – 10) ÷ 2, rounded down. Going from 16 to 17 does nothing except meet a prerequisite; '
         'two odd scores are a wasted point. Every ability bonus in this tome is even for that reason.'],
        ['**Size changes**', 'Two size changes don\'t stack: take the biggest. One actual size change and one "effective size" increase (damage as if '
         f'one size larger) do work together (official FAQ). Polymorph effects don\'t stack with each other (Ask Your GM #{ask["polymorph"]}).'],
        ['**Enhancement on armor vs on you**', 'Armor\'s enhancement bonus raises its armor bonus; it is not a separate "enhancement to AC". An '
         '[[Amulet of Natural Armor]] is an enhancement bonus to natural armor, which is why it adds to a racial natural armor bonus but not to [[Barkskin]].'],
        ['**Temporary hit points**', 'Not a bonus, but the same-source rule applies (official FAQ): two uses of one effect don\'t stack; temporary hit points '
         'from different sources do.'],
        ['**Dodge needs your Dex**', 'Anything that denies your Dex bonus to AC (flat-footed, helpless, many feints) also removes every dodge bonus.'],
        ['**Morale bonuses**', 'Every morale bonus competes: [[Heroism]], [[Good Hope]], rage and [[Bless]] are all morale (inspire courage is morale only on its saves against charm and fear: its attack and damage bonus is competence). Two morale '
         'buffs on one fighter is the most common wasted spell at the table.'],
        ['**Luck bonuses and hero points**', f'A hero point spent before a roll is a +8 luck bonus, so it replaces your [[Prayer]] or luckstone on that roll '
         f'instead of adding to it (Ask Your GM #{ask["hero"]}).'],
    ], [0.27, 0.73], small=False)
    c.bottom('One source per type, every type you can reach. When two buffs share a type, keep the bigger one and spend the other action on '
             'something that adds a new type.')


def math(g, ask):
    c = g.chapter('Min-Max Math', 'Action economy, odds, and what a buff is really worth at your table', key='math')
    # ---------------------------------------------------------------- actions
    c.h('Action economy: the currency behind every number')
    c.p('Every round you get a standard action, a move action, a swift action, a 5-foot step if you don\'t move, and free actions; or a full-round '
        'action instead of the standard and move. Immediate actions use your next swift action. A buff that costs a standard action is paid for '
        'with an attack or a spell. The cheaper the action, the more often a buff is worth it.', 'body')
    c.table(['Action', 'You get', 'Typical number-go-up use', 'Cost of using it on a buff'], [
        ['**Standard**', '1 a round', 'Cast most buffs, drink a potion, read a scroll, use a wand, aid another', 'A whole attack or spell: the most expensive'],
        ['**Move**', '1 a round (or trade your standard for a second)', 'Draw a potion or weapon, stand up, some class abilities', 'Usually your movement'],
        ['**Full-round**', 'Instead of standard + move', 'Full attack, charge, cast a touch spell on up to six friends', 'Your whole turn'],
        ['**Swift / immediate**', '1 a round, shared', 'Quickened spells, many class features, some item activations', 'Cheap: the best buff action'],
        ['**Free**', 'Several, within reason', 'Start some abilities, drop an item, speak', 'Almost nothing'],
        ['**Before the fight**', 'As long as you know a fight is coming', 'Any buff whose duration outlasts the walk to the door', 'Nothing in combat: the best of all'],
    ], [0.15, 0.2, 0.37, 0.28])
    c.p('**Ways to buy extra actions:** [[Haste]] (an extra attack on a full attack), [[Quicken Spell]] (cast a spell as a swift action '
        f'from a slot four levels higher), a hero point (one extra standard or move action, Ask Your GM #{ask["hero"]}), and mythic amazing initiative. '
        'Each of these is worth more than almost any flat bonus, because an extra attack is worth roughly 50 to 100% of one attack\'s damage, '
        'and a +1 is worth about 5% of a hit.', 'small')
    # ---------------------------------------------------------------- the d20
    c.h('What a +1 is worth on a d20')
    c.p('On any d20 roll, +1 moves you 5 percentage points (one face of the die) until you hit the natural 1 or natural 20. Attack rolls and saving '
        'throws always fail on a 1 and always succeed on a 20; skill checks and ability checks don\'t, so a skill can climb past certain success. '
        'The **relative** value of +1 depends on how often you already succeed: from 50% to 55% is 10% more successes; from 20% to 25% is 25% more.', 'body')
    rows = []
    for need in (21, 19, 17, 15, 13, 11, 9, 7, 5, 3, 2):
        p = min(0.95, max(0.05, (21 - need) / 20))
        p1 = min(0.95, max(0.05, (21 - (need - 1)) / 20))
        rows.append([f'{need}+' if need <= 20 else 'only a 20', pct(p), pct(p1), f'+{round(100 * (p1 - p) / p)}%' if p1 > p else '+0% (capped)'])
    c.table(['You need (on the d20)', 'Success chance', 'With +1', 'More successes from that +1'], rows, [0.25, 0.25, 0.2, 0.3],
            title='Table: the value of +1 (attacks and saves; natural 1 fails and 20 succeeds)')
    c.p('**Reading it:** a +1 matters most when you are rarely succeeding, and is wasted when you already succeed on a 2. The same table read the other '
        'way is your **defence**: each +1 AC or +1 save cuts your enemy\'s successes by the same share. That is why AC and saves have *increasing* '
        'returns: going from being hit on an 11 to being hit on a 16 halves the hits you take, and every further +1 cuts a bigger share, until '
        'only natural 20s hit you (attackers) or only natural 1s fail you (saves).', 'small')
    # ---------------------------------------------------------------- DPR
    c.h('Damage per round (DPR)')
    c.p('For each attack: **expected damage = hit chance × average damage + threat chance × confirm chance × extra critical damage**. Add the '
        'attacks of a full attack (each later attack at –5 per step). This is the number to compare when you choose between a bonus to hit and a '
        'bonus to damage, between a feat and an item, or between buffing and attacking.', 'body')
    c.table(['Lever', 'What +1 step is worth', 'Best when'], [
        ['**+1 to hit**', '5% of your average damage per attack, divided by your hit chance (relative: +10% at a 50% hit chance)', 'You hit less than about 60% of the time'],
        ['**+1 damage**', '+1 × hit chance per attack (relative: +1 ÷ your average damage)', 'You already hit often, or your damage per hit is low'],
        ['**One more attack**', 'Another whole attack at your top bonus (haste) or at a penalty', 'Always: it is the biggest single number in the game'],
        ['**Wider threat range**', 'Each extra threat face adds 5% × confirm chance × (multiplier – 1) of a hit', 'Big multipliable damage (Str, enhancement, weapon dice)'],
    ], [0.18, 0.5, 0.32])
    c.h('Power Attack (and Risky Strike) math')
    c.p('[[Power Attack]] trades –1 to hit for +2 damage (+3 two-handed) per step: the step grows at base attack +4 and every 4 after. It pays when '
        'the damage you add on hits outweighs the hits you lose. Worked out, it pays when your hit chance *before* the penalty is at least '
        '**D ÷ 40 + k ÷ 20** one-handed or **D ÷ 60 + k ÷ 20** two-handed, where D is your average damage per hit and k the number of steps '
        '(1 at BAB +1, 2 at +4, 3 at +8, 4 at +12, 5 at +16). Crits multiply both sides, so they barely change it.', 'body')
    rows = []
    for D in (10, 15, 20, 30, 40):
        r = [str(D)]
        for k in (1, 3, 5):
            one = min(0.95, D / 40 + k / 20)
            two = min(0.95, D / 60 + k / 20)
            r.append(f'{pct(one)} / {pct(two)}')
        rows.append(r)
    c.table(['Average damage per hit before it', 'BAB +1 to +3 (k = 1)', 'BAB +8 to +11 (k = 3)', 'BAB +16 to +20 (k = 5)'], rows, [0.31, 0.23, 0.23, 0.23],
            title='Table: hit chance you need before Power Attack pays (one-handed / two-handed)')
    c.p('**Reading it:** a two-handed fighter with 20 average damage at BAB +8 should Power Attack whenever it hits at least 48% of the time without it, '
        'which is almost always. A one-handed character with 40 damage per hit (lots of buffs and precision damage already) should turn it off against '
        'high AC. {{label:eitr}} With The Elephant in the Room on, Power Attack and Deadly Aim are removed and everyone gets **Risky Strike** with the '
        'same numbers, so the same table applies without spending a feat.', 'small')
    # ---------------------------------------------------------------- saves and DCs
    c.h('Save DCs: the caster\'s attack roll')
    c.p('A foe fails your save when it rolls below DC – its save bonus. Each +1 DC is +5 percentage points of failure, capped at 95% (a natural 20 '
        'always saves) and 5% (a natural 1 always fails). The biggest lever is not DC at all: it is **targeting the weak save**. A monster\'s weak '
        'save is often 4 to 8 points lower than its strong one, which is worth more than every DC feat combined.', 'body')
    # ---------------------------------------------------------------- buff value
    c.h('Valuing a buff: rounds, fights and uses per day')
    c.p('The Critical Fail Labs table baseline: **3 to 5 rounds a combat, 2 to 4 combats a day** (5 to 7 in a resource-drain dungeon). Three numbers decide what a '
        'buff is worth: how many rounds of a fight it covers, how many fights a day it covers, and how many creatures it helps.', 'body')
    rows = []
    for f in FIGHTS + DRAIN:
        rows.append([f'{f} combats' + (' (drain)' if f in DRAIN else ''), *[str(f * r) for r in ROUNDS]])
    c.table(['Combats a day', '3-round fights', '4-round fights', '5-round fights'], rows, [0.31, 0.23, 0.23, 0.23],
            title='Table: rounds of combat in an adventuring day')
    c.p('**Typical day: 12 rounds** (3 fights × 4 rounds); a light day is 6, a heavy day 20, and a drain dungeon up to 35. Use this to size any '
        '"rounds per day" pool (rage, bardic performance, many class features): a pool of 12+ rounds covers a typical day; a pool of 20 '
        'covers nearly any normal day; only drain dungeons empty it.', 'small')
    c.table(['Duration', 'At 5th level', 'At 10th level', 'Covers in practice', 'How to use it'], [
        ['**1 round/level**', '5 rounds', '10 rounds', 'One fight', 'Cast in round 1. Covers the whole fight from 3rd–5th level on.'],
        ['**1 minute/level**', '50 rounds', '100 rounds', 'One fight, two if they are back to back', 'Cast right before the door, or round 1.'],
        ['**10 minutes/level**', '50 minutes', '100 minutes', 'Every fight in one dungeon wing', 'Pre-cast at the door; it lasts through the next fights.'],
        ['**1 hour/level**', '5 hours', '10 hours', 'Most of the day by 8th–10th level', 'Cast in the morning. Free AC or saves all day.'],
        ['**24 hours or permanent**', 'all day', 'all day', 'Every fight', 'Items, inherent bonuses, long buffs: the base of every stack.'],
    ], [0.17, 0.13, 0.13, 0.25, 0.32], title='Table: what a duration covers')
    c.p('**Uses per day.** An ability you can use X times a day covers about X ÷ (combats) of your fights: once a day is a quarter to half of your '
        'fights at 2 to 4 combats, three times a day is three quarters to all of them. Save a 1/day ability for the fight that matters; spend a '
        '3/day ability freely.', 'small')
    # worked example numbers
    c.h('Is a round-1 buff worth your action?')
    c.p('Casting a buff in round 1 costs one action and helps for the rest of the fight: about 2 to 4 more rounds at your table. A buff is worth it when '
        '**(gain per creature per round) × (creatures helped) × (rounds left) > what your action would otherwise do**. The gain from +1 to hit is about '
        '5% of a creature\'s damage per attack divided by its hit chance; a +1 to damage is +1 per hit.', 'body')
    ex = _examples()
    c.table(['Buff', 'Who and when', 'Gain over the fight', 'Your action instead', 'Verdict'], ex, [0.13, 0.27, 0.2, 0.2, 0.2],
            title='Table: worked buff values at the Critical Fail Labs baseline (4-round fight, cast in round 1)')
    c.p('Assumptions: allies hit 60% of the time; a 1st-level martial deals 9 per hit, a 5th-level martial 14 per hit and a 10th-level martial 22 per hit; '
        'a full attack at 10th is two attacks. These are illustrations, not rules: change them to your party.', 'small')
    c.callout('tip', 'Rules of thumb from the math',
              '**Pre-buff whenever you can.** A buff cast before initiative covers every round; in a 3-round fight a round-1 buff loses a third of its value.',
              '**Swift beats standard.** A swift-action buff costs you almost nothing, so even a small one is worth it every fight.',
              '**Party buffs scale, personal buffs don\'t.** [[Haste]], [[Good Hope]], [[Prayer]] and inspire courage multiply by the party size; a +1 '
              'on yourself has to beat your own attack.',
              '**Long durations first.** Hours-per-level and permanent bonuses are free in every fight; spend gold on those and actions on what can\'t be bought.',
              '**Don\'t double up a type.** The second morale buff is worth zero. Check the type before you cast.',
              '**Extra attacks beat bonuses.** One extra attack a round is worth more than +3 to hit for most martial characters.')
    c.h('A buff timeline: when to cast what')
    c.table(['When', 'Duration that fits', 'Offense', 'Defense', 'Skills and utility'], [
        ['**Morning (after rest)**', 'hours/level, 24 hours', '[[Magic Weapon, Greater]], [[Magic Fang, Greater]]', '[[Mage Armor]], [[Shield Other]], [[Orchid\'s Drop]], [[Overland Flight]]', '[[Longstrider]], [[Hunter\'s Blessing]], [[Mind Blank]]'],
        ['**At the dungeon door**', '10 minutes/level', '[[Heroism]], [[Keen Edge]]', '[[Barkskin]], [[Resist Energy]], [[Stoneskin]], [[Freedom of Movement]]', '[[Heightened Awareness]], [[Perceive Cues]], [[Spider Climb]]'],
        ['**Outside the room**', '1 minute/level', '[[Bless]], [[Good Hope]], [[Bull\'s Strength]], [[Enlarge Person]], [[Lead Blades]]', '[[Shield of Faith]], [[Blur]], [[Shield]], [[Fly]]', '[[Acute Senses]], [[Invisibility]]'],
        ['**Round 1**', '1 round/level', '[[Haste]], [[Prayer]], [[Divine Power]], [[Rage]]', '[[Displacement]], [[Blink]]', '—'],
        ['**Each turn (swift or free)**', 'instant or 1 round', 'Arcane Strike, judgments, inspire courage (move or swift later)', 'Fighting defensively, Defensive Stance', '—'],
    ], [0.17, 0.15, 0.24, 0.24, 0.2], title='Table: a pre-buff routine by duration')
    c.p('Work down the table: anything in a higher row costs no combat actions at all. The rows are the reason a 10th-level party can walk into a '
        'fight with five or six bonus types already on every character, and why the first round of a well-run fight is often the last.', 'small')


def _examples():
    def gain_hit(bonus, dmg, p, attacks=1):
        return bonus * 0.05 * dmg * attacks          # extra expected damage per round from +bonus to hit
    rows = []
    # Bless, 1st level: 4 allies (cleric + 3), martial 9 per hit, 3 rounds left
    g1 = round(gain_hit(1, 9, 0.6) * 4 * 3)
    own1 = round(0.6 * 6)
    rows.append(['[[Bless]] (1st)', '4 allies, 3 rounds left', f'about {g1} damage', f'about {own1} damage (a cleric\'s mace)', 'Worth it from round 1; better pre-cast'])
    # Haste at 5th: 2 martials get one extra attack at top bonus each round, plus +1 hit; 3 rounds
    extra = 0.6 * 14
    g2 = round((extra + gain_hit(1, 14, 0.6)) * 2 * 3)
    rows.append(['[[Haste]] (5th)', '2 martial allies, 3 rounds left', f'about {g2} damage', 'about 17 a target ([[Fireball]] 5d6, before saves)', 'The best 3rd-level buff in the game'])
    # Good Hope at 10th: 4 allies, +2 hit and +2 damage on 2 attacks, 3 rounds
    per = (gain_hit(2, 22, 0.6, 2) + 2 * 0.6 * 2)
    g3 = round(per * 4 * 3)
    rows.append(['[[Good Hope]] (10th)', '4 allies, 2 attacks each, 3 rounds left', f'about {g3} damage', 'one 3rd-level spell or a bard\'s weak attack', 'Strong; stacks with inspire courage (competence), not with heroism or bless (morale)'])
    # Divine favor at 1st on self: +1 hit and damage, own 1 attack, 3 rounds, costs a round of attacking
    g4 = round((gain_hit(1, 9, 0.6) + 0.6) * 3, 1)
    rows.append(['[[Divine Favor]] (1st)', 'yourself, 3 rounds left', f'about {g4} damage', f'about {round(0.6 * 9, 1)} damage (one attack)', 'A loss in a 4-round fight; only worth it pre-cast or in long fights'])
    return rows
