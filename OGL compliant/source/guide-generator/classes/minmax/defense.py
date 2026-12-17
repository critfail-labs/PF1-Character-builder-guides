"""Min-Max Tome: Armor Class, saving throws, hit points."""
from . import src

AC_ROWS = '''
base | Armor (worn) | +1 to +9 | The base number. Mithral raises the maximum Dex bonus by 2 and lowers the check penalty by 3 | get=armor slot; lasts=worn
armor | [[Mage Armor]] | +4 | Force: also works against incorporeal touch attacks. Doesn\'t stack with worn armor |
- | [[Bracers of Armor]] | +1 to +8 | For casters and monks with no armor. Doesn\'t stack with worn armor
enhancement | Magic armor | +1 to +5 | Adds to the armor bonus. 1,000 gp × bonus² plus the masterwork armor | get=1k/4k/9k/16k/25k; lasts=worn
- | Magic shield | +1 to +5 | Adds to the shield bonus. Same price as armor | get=1k/4k/9k/16k/25k; lasts=held
shield | Shield (carried) | +1 to +4 | Buckler +1, light +1, heavy +2, tower +4 (tower: –2 attack) | get=shield; lasts=held
- | [[Shield]] | +4 | Also immunity to magic missile. Doesn\'t stack with a carried shield |
- | [[Shield Focus]] | +1 | Raises your shield\'s bonus; [[Greater Shield Focus]] adds +1 more (fighter 8th) | eitr=EitR Shield Focus: +1, and +5 against ranged attacks
- | [[Two-Weapon Defense]] | +1 | +2 when fighting defensively or on total defense; needs two weapons | eitr=Fighting defensively is gone, total defense still gives the +2, and whether Defensive Stance does is a GM call
natural | Racial natural armor | +1 or more | Some races and every polymorph form. Two natural armor bonuses don\'t stack | get=race or polymorph; lasts=permanent
- | Mutagen | +2 | +4 greater, +6 grand. A natural armor bonus: doesn\'t stack with racial natural armor or polymorph | get=alchemist 1st; lasts=10 min/lvl · std
na-enh | [[Amulet of Natural Armor]] | +1 to +5 | An enhancement bonus to natural armor: adds even if you have none (a creature without natural armor counts as +0)
- | [[Barkskin]] | +2 to +5 | +1 per 3 caster levels above 3rd, +5 at CL 12. Doesn\'t stack with the amulet (both enhancement)
deflection | [[Ring of Protection]] | +1 to +5 | Also works against touch and flat-footed: the best AC item per gold for a touch-heavy campaign
- | [[Shield of Faith]] | +2 to +5 | +1 per 6 caster levels. A wand of it (CL 1, +2) is 750 gp
- | [[Jingasa of the Fortunate Soldier]] | +1 | 5,000 gp head slot; also negates one critical hit or sneak attack
- | [[Protection from Evil]] | +2 | Against evil creatures only; also +2 resistance on saves against them
- | [[Shield Other]] | +1 | 1 hr/lvl on an ally, with +1 resistance on saves; you take half their damage
dodge | [[Dodge]] | +1 | Every dodge bonus stacks with every other dodge bonus | eitr=EitR Dodge also includes Mobility (+5 against AoOs from moving)
- | [[Haste]] | +1 | Also +1 attack, +1 Reflex, extra attack
- | Fighting defensively | +2 | –4 on attacks; +3 dodge with 3 ranks of Acrobatics | get=anyone; lasts=1 round · with an attack action; eitr=Replaced by Defensive Stance: –1 melee attack and CMB for +1 dodge AC, –2/+2 from BAB +4 (the most it gives), no Acrobatics bonus
- | Total defense | +4 | Standard action, no attacks; +6 with 3 ranks of Acrobatics | get=anyone; lasts=1 round · std
- | [[Combat Expertise]] | +1 per step | –1 melee attack per +1 dodge; the step grows at BAB +4 and every 4 after | eitr=Removed: everyone gets Defensive Stance (–1 melee attack and CMB for +1 dodge AC, –2/+2 at BAB +4)
- | Inspire heroics (bard 15th) | +4 | Also +4 morale on saves | get=bard 15th; lasts=performance
- | [[Blessing of Fervor]] | +2 | One choice each round: also +2 attack. Doesn\'t stack with haste
insight | [[Dusty Rose Prism (Normal) Ioun Stone]] | +1 | 5,000 gp, slotless. The cheapest permanent new AC type
- | [[Foresight]] | +2 | Also +2 insight on Reflex; 9th level
- | [[Cape of Bravado]] | +1 | 7,000 gp, held like a cape (ready it as a move action); also +5 to feint
- | [[Anticipate Thoughts]] | +2 | Against one creature\'s attacks, 1 rd/lvl; if it fails a Will save also +2 on your attacks and damage against it
- | [[Perfect Placement]] | +1 | One creature per level; +3 against attacks of opportunity
sacred | Protection judgment (inquisitor) | +1 to +5 | +1, +1 per 5 inquisitor levels; profane for evil inquisitors | get=inquisitor 1st; lasts=one combat · swift
- | [[Veil of Heaven]] | +2 | Paladin 1st; only against evil outsiders
- | [[Planned Assault]] | +2 to +6 | First round only, after a minute of planning: +4 at CL 10, +6 at CL 15; also saves and checks. A one-round ambush buff for the party
- | [[Oath of Peace]] | +5 | Paladin 4th, 1 rd/lvl; also +5 sacred on saves and DR 10/evil, but ends if you attack
luck | [[Unwilling Shield]] | +1 | Also +1 luck on saves; the target shares the wounds you take
class | Monk AC bonus | Wis + up to +5 | Wis bonus, +1 at 4th and every 4 levels. Unarmored only; works against touch and flat-footed | get=monk 1st; lasts=always
other | Size | +1 Small to +8 Fine | The size modifier: Large –1, Huge –2. [[Reduce Person]] is +1 AC | get=race or spell; lasts=—
penalty | Rage, enlarge, charging | –1 to –2 | Rage –2; enlarge person –1; charging –2 until your next turn | get=—; lasts=while active
'''

SAVE_ROWS = '''
base | Base save + ability | — | Fort (Con), Reflex (Dex), Will (Wis). Good saves start at +2 | get=class; lasts=always
resistance | [[Cloak of Resistance]] | +1 to +5 | 1,000 gp × bonus². The cheapest save bonus there is
- | [[Resistance]] | +1 | A 0-level spell; 1 minute
- | [[Protection from Evil]] | +2 | Against evil creatures only (and the other alignments\' versions)
- | [[Holy Aura]] | +4 | Also +4 deflection AC and spell resistance against evil; 8th level
- | [[Shield Other]] | +1 | 1 hr/lvl, with +1 deflection AC
luck | [[Stone of Good Luck (Luckstone)]] | +1 | Also skill and ability checks; 20,000 gp slotless
- | [[Prayer]] | +1 | Also attack, damage, skills; foes take –1. Area, 1 rd/lvl
- | [[Unwilling Shield]] | +1 | With +1 luck AC; you take half of the target\'s wounds
- | Hero point | +8 | Spent before the roll (+4 after); one per round | get=hero points (optional); lasts=one roll · no action; ask=3
morale | [[Heroism]] | +2 | Also attack and skills; 10 min/lvl, touch
- | [[Heroism, Greater]] | +4 | Also attack and skills, immunity to fear and temporary hit points
- | [[Good Hope]] | +2 | Also attack, damage, skills and ability checks, for a whole group
- | Rage (barbarian, bloodrager) | +2 Will | +3 at 11th, +4 at 20th | get=barbarian 1st; lasts=rounds/day · free
competence | [[Pale Green Prism (Normal) Ioun Stone]] | +1 | Also attack, skills and ability checks; 30,000 gp slotless
- | [[Transformation]] | +5 Fort | Personal; no spellcasting while it lasts
alchemical | [[Orchid's Drop]] | +2 | Alchemist and investigator 3rd, personal, 1 hour per level: the all-day save buff nobody else can stack with
insight | [[Foresight]] | +2 Reflex | Personal (or one other creature)
- | [[Perfect Placement]] | +1 Reflex | One creature per level, 1 rd/lvl; also AC
dodge | [[Haste]] | +1 Reflex | Dodge bonuses apply to Reflex here, and stack
sacred | Purity judgment (inquisitor) | +1 to +5 | +1, +1 per 5 levels; doubled against curses, disease and poison at 10th | get=inquisitor 1st; lasts=one combat · swift
- | [[Beacon of Luck]] | +2 | Personal, 1 min/lvl; also lets you share good fortune
- | [[Oath of Peace]] | +5 | Paladin 4th; also AC
- | [[Planned Assault]] | +2 to +6 | First round only
racial | Halfling luck | +1 | Halflings: all saves | get=halfling; lasts=always
- | Hardy (dwarf) | +2 | Against poison, spells and spell-like abilities; [[Steel Soul]] makes it +4 against spells | get=dwarf; lasts=always
trait | [[Resilient]] | +1 Fort | Two trait bonuses to one save don\'t stack
- | [[Deft Dodger]] | +1 Reflex |
- | [[Indomitable Faith]] | +1 Will |
feat | [[Great Fortitude]] | +2 Fort | [[Lightning Reflexes]] (Reflex) and [[Iron Will]] (Will) are the same. The Improved versions are rerolls, not bonuses
class | Divine grace (paladin) | + Cha bonus | Paladin 2nd: Cha bonus on all saves. Counts as your Cha bonus for the same-source rule | get=paladin 2nd; lasts=always
'''

HP_ROWS = '''
base | Hit Dice + Con | per level | Your class Hit Die (average rounded down by RAW, or rolled) plus your Con modifier each level | get=class; lasts=permanent
- | Favored class bonus | +1 a level | Take +1 hit point instead of +1 skill rank at each favored class level | get=favored class; lasts=permanent
- | Mythic tiers | +3 to +5 a tier | By path (archmage 3, champion and guardian 5, others 4) | get=mythic; lasts=permanent
feat | [[Toughness]] | +3, +1/HD over 3 | One HP per level for a feat; the best defensive feat for low-HD classes
enhancement | Con items and spells | +1/HD per +2 Con | A +2 belt is +1 HP per level; [[Bear's Endurance]] is +2 per level | get=see Constitution; lasts=—
morale | Rage | +2/HD | +4 Con while raging (+3/HD at +6, +4/HD at +8) | get=barbarian 1st; lasts=rounds/day
untyped | Temporary hit points | varies | Absorb damage first, then vanish when the effect ends. Different sources stack; the same source doesn\'t | get=—; lasts=—
- | [[False Life]] | 1d10 + CL (max +10) | 1 hour/level: the arcane caster\'s daily cushion
- | [[False Life, Greater]] | 2d10 + CL (max +20) |
- | [[Aid]] | 1d8 + CL (max +10) | Also +1 morale attack and saves against fear
- | [[Heroism, Greater]] | CL (max 20) | With +4 morale attack, saves and skills
- | [[Heroes' Feast]] | 1d8 + 1/2 CL (max +10) | For the whole party; also +1 morale attack and Will
- | [[Vampiric Touch]] | the damage dealt | Lasts 1 hour; a melee touch attack
- | Inspire greatness (bard 9th) | 2d10 + 2 × Con | Two bonus Hit Dice: also +2 competence attack and +1 Fort | get=bard 9th; lasts=performance
'''


def ac(g, ask):
    c = g.chapter('Armor Class', 'Every AC bonus type, touch AC, flat-footed AC, and how to stack them', key='ac')
    c.p('**AC = 10 + armor + shield + Dex (up to the armor\'s maximum) + size + natural armor + deflection + dodge + every other bonus.** AC has '
        'more bonus types than any other number, which is why a min-maxed tank can be nearly unhittable. **Touch AC** drops armor, shield and '
        'natural armor; **flat-footed AC** drops Dex and every dodge bonus. Deflection, insight, luck, sacred and profane bonuses count against '
        'both, so they are worth more than their size suggests in a campaign full of casters.', 'body')
    src.table(c, g._ref, AC_ROWS, 'AC', g=g)
    c.callout('tip', 'A permanent AC stack at 12th level (108,000 gp)',
              'Mithral breastplate +3 (6 + 3), heavy shield +2 (2 + 2), Dex 16 (+3 with a mithral max Dex of 5), ring of protection +2, amulet of natural '
              'armor +2, dusty rose prism ioun stone +1, Dodge +1: **10 + 9 + 4 + 3 + 2 + 2 + 1 + 1 = 32**, for about 43,000 gp of the 108,000. '
              'Add [[Haste]], [[Barkskin]] (doesn\'t stack with the amulet: skip it) and a shield of faith wand charge (doesn\'t stack with the ring until '
              'CL 6+ beats it) and you see why the type column matters.')
    c.h('The best AC sources, rated')
    c.rated('item', '''
5 | Ring of Protection | Deflection works on touch and flat-footed AC; every character wants one by 6th level
5 | Amulet of Natural Armor | An enhancement to natural armor: a new AC type even with no natural armor; 2,000 gp for +1
5 | Dusty Rose Prism (Normal) Ioun Stone | A whole new bonus type (insight) for 5,000 gp; slotless
4 | Bracers of Armor | The armor bonus for anyone who can\'t wear armor, up to +8
3 | Jingasa of the Fortunate Soldier | +1 deflection for 5,000 gp and a crit negation: a cheap ring of protection +1 for the head slot
''')
    c.rated('spell', '''
5 | Mage Armor | +4 armor for hours for a 1st-level slot: the caster\'s armor | lvl=1
4 | Shield | +4 shield for minutes; personal; stacks with mage armor | lvl=1
4 | Shield of Faith | +2 deflection (+3 at CL 6) on anyone; wand-cheap | lvl=1
4 | Barkskin | +2 to +5 natural armor enhancement for 10 min/level; only if you have no amulet | lvl=3
3 | Foresight | +2 insight AC and Reflex and can\'t be surprised; 9th-level | lvl=17
''')
    c.rated('feat', '''
4 | Dodge | +1 to every AC but flat-footed; a prerequisite for half the defensive feats | lvl=1; eitr=5:Dodge absorbs Mobility, so the one feat does both
3 | Shield Focus | +1 shield bonus for a feat: worth it for a sword-and-board character | lvl=1; eitr=4:+5 against ranged attacks too
2 | Combat Expertise | +1 dodge per step for –1 attack: a tax feat for most builds | lvl=1; eitr=X:Removed, Defensive Stance does it for everyone without a feat
''')


def saves(g, ask):
    c = g.chapter('Saving Throws', 'Fortitude, Reflex and Will: the numbers that keep you in the fight', key='saves')
    c.p('**Save = base save + ability modifier + every bonus.** A failed save against a save-or-lose spell ends your fight no matter how big your '
        'AC or damage is, so saves are the number min-maxers neglect most and regret most. Will matters most (domination turns you on the '
        'party), then Fortitude, then Reflex (usually just damage). Remember the natural 1: it always fails, so past about 95% success a save is '
        'wasted gold.', 'body')
    src.table(c, g._ref, SAVE_ROWS, 'Saving throws', g=g)
    c.callout('tip', 'A Will stack for a 12th-level fighter (Wis 12)',
              'Base +4, Wis +1, cloak of resistance +4, [[Iron Will]] +2, [[Indomitable Faith]] +1, luckstone +1, plus [[Heroism]] (+2 morale) from the '
              'party: **+15** against a 12th-level wizard\'s DC 23 spells: you save on an 8 or better (65%), instead of a 13 (40%) with the cloak alone. '
              'A headband of inspired wisdom +2 adds another +1.')
    c.rated('item', '''
5 | Cloak of Resistance | +1 to +5 on all three saves for 1,000 gp × bonus²: the cheapest number in the game per point
4 | Stone of Good Luck (Luckstone) | +1 luck to saves, skills and checks; slotless, 20,000 gp
3 | Pale Green Prism (Normal) Ioun Stone | +1 competence to attacks, saves, skills and checks: pricey (30,000 gp) but four numbers
''')
    c.rated('feat', '''
4 | Iron Will | +2 Will: the save that ends fights. Take it on any poor-Will character | lvl=1
3 | Great Fortitude | +2 Fort for a poor-Fort caster | lvl=1
2 | Lightning Reflexes | +2 Reflex: usually only half damage at stake | lvl=1
''')
    c.rated('trait', '''
4 | Indomitable Faith | +1 trait bonus on Will saves: the best defensive trait
3 | Resilient | +1 trait bonus on Fortitude saves
2 | Deft Dodger | +1 trait bonus on Reflex saves
''')
    c.rated('spell', '''
5 | Heroism | +2 morale to attack, saves and skills for 10 min/level: pre-cast and forget | lvl=5
4 | Good Hope | +2 morale to saves, attack, damage and skills for the party | lvl=7
4 | Prayer | +1 luck for allies and –1 for foes on attack, damage, saves and skills | lvl=5
''')


def hp(g, ask):
    c = g.chapter('Hit Points', 'Bigger pools, temporary hit points, and what stacks', key='hp')
    c.p('**Hit points = each level\'s Hit Die + Con modifier per level + favored class bonus + feats.** Hit points are a buffer, not a bonus, so '
        'most of the bonus-type rules don\'t apply. The exception is temporary hit points: they absorb damage first and vanish when their effect '
        'ends, and two uses of the same effect don\'t stack (official FAQ), but temporary hit points from different sources do.', 'body')
    src.table(c, g._ref, HP_ROWS, 'Hit points', g=g)
    c.p('**Constitution is the biggest lever.** Every +2 Con is +1 hit point per level, on every level you have ever taken. A +4 belt on a 12th-level '
        'character is +24 hit points, the same as two Toughness feats. Temporary Con boosts (rage, [[Bear\'s Endurance]]) add those hit points '
        'and take them away again when they end, which can drop you below 0.', 'small')
    c.rated('feat', '''
4 | Toughness | +3 hit points, +1 per Hit Die past 3rd: +20 at 20th for one feat | lvl=1
''')
    c.rated('spell', '''
4 | False Life | 1d10 + CL temporary hit points for an hour per level: the caster\'s morning cushion | lvl=3
3 | Aid | Temporary hit points plus +1 morale attack, for a touch | lvl=3
3 | Heroes' Feast | Temporary hit points, +1 morale attack and Will and poison immunity for the party for 12 hours | lvl=11
''')
