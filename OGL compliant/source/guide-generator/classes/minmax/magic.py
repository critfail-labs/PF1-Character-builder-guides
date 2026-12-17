"""Min-Max Tome: caster level, save DCs, spell penetration, concentration; crafting (mundane and magic)."""
from . import src

DC_ROWS = '''
base | 10 + spell level + casting ability | — | The casting ability: Int (wizard, magus, witch, alchemist, arcanist), Wis (cleric, druid, inquisitor, ranger), Cha (sorcerer, bard, oracle, paladin) | get=class; lasts=always
enhancement | Headband (casting ability) | +1 per +2 | The only DC item worth buying: +6 is +3 DC on every spell. Temporary +4 buffs ([[Fox's Cunning]] and friends) raise DCs too | get=4k/16k/36k; lasts=worn
inherent | Tome (casting ability) | +1 per +2 | A +5 tome is +2 DC (with an odd base, +3) | get=27.5k per +1; lasts=permanent
feat | [[Spell Focus]] | +1 | One school; [[Greater Spell Focus]] +1 more | eitr=EitR adds Elemental Focus and Greater Elemental Focus: +1 each to spells of one energy type, and they stack with Spell Focus
- | [[Heighten Spell]] | +1 per level | Cast a spell in a higher slot: its level, and so its DC, goes up |
alchemical | Cognatogen (casting ability) | +2 DC | An alchemist\'s +4 Int cognatogen | get=alchemist 2nd; lasts=10 min/lvl
'''

CL_ROWS = '''
base | Class level | — | Your levels in the casting class; prestige classes add their "+1 level of existing class" | get=class; lasts=always
trait | [[Magical Knack]] | +2 | One class; never above your Hit Dice: for multiclass casters only
feat | [[Hidden Frontier Tattoo]] | +1 | Spells of one school you have Spell Focus in
- | [[Spell Specialization]] | +2 | One spell\'s level-variable effects
untyped | [[Orange Prism (Normal) Ioun Stone]] | +1 | Every spell; 30,000 gp slotless
'''

SR_ROWS = '''
base | d20 + caster level | vs SR | Spell resistance is the AC of magic: caster level is your attack bonus | get=—; lasts=—
feat | [[Spell Penetration]] | +2 | [[Greater Spell Penetration]] +2 more
sacred | Piercing judgment (inquisitor) | +1 to +7 | +1, +1 per 3 levels; also concentration | get=inquisitor 1st; lasts=one combat
other | Caster level bonuses | as CL | Everything in the caster level table counts | get=—; lasts=—
'''

CONC_ROWS = '''
base | d20 + caster level + casting ability | — | Casting defensively: DC 15 + 2 × spell level. Injury: DC 10 + damage + spell level | get=—; lasts=—
feat | [[Combat Casting]] | +4 | Only to cast defensively or while grappled
trait | [[Focused Mind]] | +2 | Every concentration check
- | [[Arcane Temper]] | +1 | Also +1 trait initiative; doesn\'t stack with Focused Mind (both trait)
sacred | Piercing judgment (inquisitor) | +1 to +7 | See spell penetration | get=inquisitor 1st; lasts=one combat
'''

MUNDANE_ROWS = '''
base | Ranks + Int + class skill | — | Craft is a separate skill for each trade | get=skill ranks; lasts=permanent
circumstance | [[Masterwork Tool|Masterwork artisan\'s tools]] | +2 | Improvised tools are –2
- | [[Cooperative Crafting]] | +2 | A helper with the feat; also doubles the gp crafted per day
feat | [[Skill Focus]] | +3 / +6 | One Craft skill
- | [[Master Craftsman]] | +2 | One Craft or Profession; your ranks count as caster level for Craft Wondrous Item and Craft Magic Arms and Armor
- | [[Prodigy]] | +2 / +4 | Two Craft, Perform or Profession skills
trait | [[Artisan]] | +2 | One Craft skill
competence | Inspire competence (bard) | +2 to +6 | Over a week of work | get=bard 3rd; lasts=performance
'''


def casting(g, ask):
    c = g.chapter('Caster Level, Save DCs and Spell Penetration', 'The caster\'s attack roll, and how to stack it', key='casting')
    c.p('A spell has four numbers a caster can raise: its **save DC** (10 + spell level + ability modifier), its **caster level** (range, duration, '
        'damage dice and dispel checks), the **caster level check** against spell resistance, and **concentration**. Very few bonus types touch '
        'them, which is why DC and caster level are the hardest numbers to push, and why every point here is worth more than a point on a martial '
        'character\'s attack roll.', 'body')
    c.h('Save DCs')
    src.table(c, g._ref, DC_ROWS, 'Spell DC', g=g)
    c.p('**DC math.** Each +1 DC is 5 percentage points more failures (see [[ch:math]]). Targeting a creature\'s weak save is usually worth 4 to 8 '
        'points. [[Persistent Spell]] (+2 levels) makes a target that saves roll again: a foe who saves 50% of the time is affected 75% of the time, '
        'one who saves 70% of the time 51%: worth about +4 to +5 DC against even and strong saves, less against a foe who almost always saves.', 'small')
    rows = []
    for s in (0.3, 0.5, 0.7, 0.9):
        rows.append([f'{round(s * 100)}%', f'{round((1 - s) * 100)}%', f'{round((1 - s * s) * 100)}%'])
    c.table(['Foe saves normally', 'Affected normally', 'Affected by a persistent spell'], rows, [0.34, 0.33, 0.33],
            title='Table: what Persistent Spell is worth')
    c.h('Caster level')
    src.table(c, g._ref, CL_ROWS, 'Caster level', g=g)
    c.h('Spell penetration (caster level checks against spell resistance)')
    src.table(c, g._ref, SR_ROWS, 'Spell penetration', g=g)
    c.h('Concentration')
    src.table(c, g._ref, CONC_ROWS, 'Concentration', g=g)
    c.rated('feat', '''
4 | Spell Focus | +1 DC with one school; the gateway to Greater Spell Focus and the school feats | lvl=1
3 | Greater Spell Focus | +1 more DC in the same school | lvl=1
4 | Spell Penetration | +2 on caster level checks against spell resistance | lvl=1
3 | Combat Casting | +4 concentration to cast defensively: makes casting in melee safe from about 5th level | lvl=1
3 | Persistent Spell | Foes must save twice: the strongest DC booster against high saves | lvl=1
2 | Hidden Frontier Tattoo | +1 caster level in one school, a free spell-like ability | lvl=1
''')
    c.rated('trait', '''
4 | Magical Knack | +2 caster level for a multiclass caster (capped at your Hit Dice)
3 | Focused Mind | +2 trait bonus on every concentration check
''')


def crafting(g, ask):
    c = g.chapter('Crafting', 'Craft checks, magic item creation, and the gold crafting saves you', key='crafting')
    c.p('Crafting raises numbers twice: the check itself is a number to stack, and a crafted item costs half its price, so crafting nearly doubles '
        f'the wealth you can spend on number-go-up items (Ask Your GM #{ask["crafting"]}).', 'body')
    c.h('Mundane crafting (the Craft skill)')
    c.p('**Price in silver pieces; raw materials cost a third of the price.** Each week, a successful check adds **check result × DC** silver '
        'pieces of progress; fail by 4 or less and you make none, fail by 5 or more and half the materials are ruined. You may raise the DC by +10 '
        'before a check to work faster. Masterwork components (300 gp weapon, 150 gp armor or shield) are crafted separately at DC 20.', 'body')
    src.table(c, g._ref, MUNDANE_ROWS, 'Craft checks', g=g)
    rows = []
    for chk in (20, 25, 30, 40):
        r = [str(chk)]
        for dc in (15, 20):
            r.append(f'{chk * dc} sp' if chk >= dc else 'fails')
            r.append(f'{chk * (dc + 10)} sp' if chk >= dc + 10 else 'fails')
        rows.append(r)
    c.table(['Your check', 'DC 15', 'DC 15 raised to 25', 'DC 20', 'DC 20 raised to 30'], rows, [0.2, 0.2, 0.2, 0.2, 0.2],
            title='Table: weekly progress, and when raising the DC by +10 pays')
    c.p('**Reading it:** progress grows with both your check and the DC, so raising the DC by 10 speeds you up by half or more, but only if you '
        'still make the check. Raise it when your check beats the raised DC on a 5 or better; otherwise every failure costs a week.', 'small')
    c.h('Magic item crafting')
    c.table(['Number', 'Rule', 'How to push it'], [
        ['**Crafting DC**', '5 + the item\'s caster level; +5 for each requirement you don\'t meet (spells, caster level, race and so on: Official FAQ). '
                            'Potions, scrolls and wands need their spell', 'Spellcraft (or the matching Craft skill) stacks every skill bonus above; you may take 10 (official FAQ)'],
        ['**Cost**', 'Half the base price in materials, plus the full masterwork item for arms and armor', 'The whole point: every crafted item is half price'],
        ['**Time**', '8 hours per 1,000 gp of base price, at most one item a day; adventuring nets 2 hours a day', 'Accelerate to 4 hours per 1,000 gp for +5 DC; [[Cooperative Crafting]] doubles the gp per day'],
        ['**Failure**', 'Fail and the item doesn\'t work; fail by 5 or more and it is cursed', 'Keep a margin of 10 over the DC and take 10'],
        ['**Adding abilities**', 'Pay the difference in price; +50% for an item worn in a slot', 'Upgrade the items you already wear step by step'],
    ], [0.18, 0.47, 0.35])
    c.callout('tip', 'A crafter\'s DC margin',
              'A 7th-level wizard crafting a +2 cloak of resistance (CL 5 by the item text) faces DC 10. Spellcraft 7 ranks + 3 class + Int 20 (+5) = '
              '+15, taking 10 = 25: enough margin to skip a requirement (+5) and accelerate (+5) and still succeed automatically.')
    c.rated('feat', '''
4 | Cooperative Crafting | +2 on the check and double the crafting speed for a partner: crafting days are the real limit | lvl=1
3 | Master Craftsman | Lets a non-caster craft wondrous items and arms and armor with a Craft or Profession skill | lvl=5
2 | Prodigy | +2/+4 on two Craft, Perform or Profession skills | lvl=1
''')
    c.rated('trait', '''
3 | Artisan | +2 trait bonus on one Craft skill
''')


SLOT_ROWS = '''
base | Class table | — | Spells per day by class level; prestige classes that add "+1 level of spellcasting" raise it too | get=class; lasts=—
ability | Bonus spells | by modifier | A casting ability modifier of at least the spell level gives bonus spells of that level (table below). Each +1 to the modifier adds a slot at up to three spell levels at once (for example 1st, 5th and 9th) | get=casting ability; lasts=always
slots | Specialist school (wizard) | +1 per spell level | One extra slot of each level for a spell of your school | get=wizard 1st; lasts=always
- | Domain slot (cleric) | +1 per spell level | One extra slot of each level for a domain spell | get=cleric 1st; lasts=always
- | Arcane bond, bonded object (wizard) | +1 a day | Cast any spell in your spellbook once a day without preparing it | get=wizard 1st; lasts=1/day
- | [[Pearl of Power]] | recall one spell | 1,000 gp × spell level², once a day; a prepared caster gets back a spell already cast
- | [[Runestone of Power]] | +1 casting | 2,000 gp × spell level², once a day: the pearl of power for spontaneous arcane casters
- | [[Ring of Wizardry]] | doubles one level | Type I to IV double 1st to 4th-level arcane slots from the class table (not bonus spells); 20,000 to 100,000 gp
- | [[Page of Spell Knowledge]] | +1 spell known | 1,000 gp × spell level²: a spontaneous caster adds one spell to their list while it is held
other | Scrolls and wands | more castings | A scroll costs 25 × spell level × CL; a wand 750 × spell level × CL for 50 charges: the cheapest extra slots for buffs | get=gold; lasts=—
'''


def bonus_spells(mod, level):
    """Bonus spells per day for a spell level, from the casting ability modifier (Core Rulebook Table 1-3)."""
    return 0 if mod < level else (mod - level) // 4 + 1


def spells_per_day(g, ask):
    c = g.chapter('Spells per Day', 'More slots: bonus spells, school and domain slots, pearls and rings', key='slots')
    c.p('**Spells per day = class table + bonus spells (casting ability) + school or domain slots + items.** For a full caster at the table\'s '
        'baseline (2 to 4 fights a day), spells per day is the budget every other number spends: a slot is a round of a fight, so a 7th-level '
        'wizard with 4 extra slots has two more fights\' worth of good rounds. The casting ability buys DC and slots at the same time: that is '
        'why it is the first +2 every caster buys.', 'body')
    src.table(c, g._ref, SLOT_ROWS, 'Spells per day', g=g)
    scores = (12, 14, 16, 18, 20, 22, 24, 26, 28, 30)
    rows = []
    for sc in scores:
        mod = (sc - 10) // 2
        rows.append([f'{sc}–{sc + 1}', f'+{mod}'] + [str(bonus_spells(mod, lv)) or '—' for lv in range(1, 10)])
    rows = [[x if x != '0' else '—' for x in r] for r in rows]
    c.table(['Score', 'Mod'] + [f'{lv}' for lv in range(1, 10)], rows, [0.13, 0.08] + [0.087] * 9,
            title='Table: bonus spells per day by casting ability (spell levels 1 to 9)')
    c.p('**Reading it.** The first bonus spell of a level arrives when your modifier equals that level; each +4 more adds another. Raising Int from '
        '20 to 22 (+5 to +6) adds a 6th-level slot and a 2nd-level slot; from 22 to 24 adds a 7th and a 3rd. Inherent bonuses from tomes count, '
        'and so does a headband once worn for 24 hours (before that it is a temporary bonus). For temporary increases (1 day or less) the Core '
        'Rulebook lists skill checks and spell DCs; an official FAQ says they apply to anything tied to the score. Either way slots are set when you '
        'prepare, so a fox\'s cunning cast in a fight raises DCs, not slots.', 'small')
    c.callout('tip', 'What one +2 headband does for a 9th-level wizard (Int 20 to 22)',
              '+1 DC on every spell (5% more failed saves), +1 to concentration and caster level checks that add Int, a bonus 2nd-level spell, '
              'and at 11th level a bonus 6th-level spell. For 4,000 gp no other item comes close.')
    c.rated('item', '''
4 | Pearl of Power | A spell back once a day: a 1st-level pearl (1,000 gp) is a free shield or grease every day
3 | Runestone of Power | The pearl for sorcerers, oracles and other spontaneous arcane casters
3 | Ring of Wizardry | Doubles a spell level\'s class slots: expensive, but a lot of spells
2 | Page of Spell Knowledge | One more spell known for a spontaneous caster
''')
