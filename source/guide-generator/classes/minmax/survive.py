"""Min-Max Tome: the numbers that keep you alive and moving.

Defenses past AC (miss chance, damage reduction, energy resistance, spell resistance, immunities), speed, healing and spells per day.
"""
from . import src

DEFENSE_ROWS = '''
miss | [[Blur]] | 20% | Concealment. Touch, 1 min/lvl. Two miss chances don\'t stack: roll only the highest
- | [[Cloak of Displacement (Minor)]] | 20% | Blur all day, every day
- | [[Displacement]] | 50% | Total-concealment-sized miss chance for 1 round/level; see invisibility doesn\'t beat it (true seeing does)
- | [[Cloak of Displacement (Major)]] | 50% | Displacement 15 rounds a day, split as you like: about four fights at your table
- | [[Blink]] | 50% | Against physical attacks (20% if the attacker sees invisible or strikes ethereal); your own attacks have a 20% miss chance
- | [[Invisibility, Greater]] | 50% and no Dex for them | Total concealment and they lose Dex against your attacks; beaten by see invisibility, blindsight, tremorsense
- | [[Obscuring Mist]] | 20% / 50% | Everyone in it, both ways: for an ambush or a retreat
other | [[Mirror Image]] | 1d4 + 1 per 3 CL images (max 8) | Not a miss chance: each image absorbs one hit. Works with a miss chance (roll that first). Useless against area spells
dr | [[Stoneskin]] | 10/adamantine | Until 10 × CL damage prevented (max 150). 250 gp diamond dust each casting. DR from different sources doesn\'t stack: only the best applies
- | [[Adamantine]] armor | 1/– to 3/– | Light, medium, heavy armor. Never runs out
- | Barbarian damage reduction | 1/– to 5/– | +1 at 7th and every 3 levels | get=barbarian 7th; lasts=always
resist | [[Resist Energy]] | 10 / 20 / 30 | One energy type, 10 min/lvl; 20 at CL 7, 30 at CL 11. Energy resistance doesn\'t stack: the best applies
- | [[Protection from Energy]] | absorbs 12 × CL | Full immunity until it has absorbed 12 per CL (max 120); it is used up first, then resist energy applies
- | [[Ring of Energy Resistance]] | 10 / 20 / 30 | 12,000 / 28,000 / 44,000 gp: one type, all day
- | [[Energy Resistance]] | 10 | Armor or shield property, +18,000 gp; improved (20) and greater (30) versions cost more
sr | [[Spell Resistance]] | 12 + CL | 1 min/lvl. Blocks friendly spells too unless you lower it (a standard action)
- | [[Mantle of Spell Resistance]] | 21 | 90,000 gp, chest slot
immunity | [[Freedom of Movement]] | grapple, paralysis, slow | 10 min/lvl. The anti-grapple spell: casters need it from 7th level
- | [[Death Ward]] | energy drain, negative energy | Not immune to death effects: +4 morale on saves against death spells and effects, and a save even when none is allowed; 1 min/lvl
- | [[Heroism, Greater]] | fear | With +4 morale to attack, saves and skills
- | [[Mind Blank]] | mind-affecting, divination | 24 hours: the high-level must-have
- | [[Ring of Freedom of Movement]] | grapple, paralysis | Freedom of movement all day for 40,000 gp
- | [[Periapt of Proof against Poison]] | poison | 27,000 gp, neck slot
'''

SPEED_ROWS = '''
base | Race | 20 or 30 ft | Small and dwarf 20 ft; most others 30 ft. Medium and heavy armor drop 30 to 20 (dwarves excepted) | get=race; lasts=always
enhancement | [[Longstrider]] | +10 ft | Base land speed only; 1 hr/lvl, personal
- | [[Boots of Striding and Springing]] | +10 ft | 5,500 gp feet slot; also +5 competence on Acrobatics to jump
- | [[Expeditious Retreat]] | +30 ft | 1 min/lvl, personal. The biggest land speed buff and only 1st level
- | [[Haste]] | +30 ft | Every movement mode, up to double. An enhancement bonus, so it doesn\'t stack with expeditious retreat
untyped | [[Fleet]] | +5 ft | Light or no armor; take it again and it stacks
- | Fast movement (barbarian) | +10 ft | Not in heavy armor | get=barbarian 1st; lasts=always
- | Fast movement (monk) | +10 ft per 3 levels | Unarmored, from 3rd level: +60 ft at 18th | get=monk 3rd; lasts=always
other | [[Fly]] | fly 60 ft | Good maneuverability, 1 min/lvl; 40 ft in medium or heavy armor or load
- | [[Winged Boots]] | fly 60 ft | 16,000 gp; three uses a day of 5 minutes each
- | [[Overland Flight]] | fly 40 ft | 1 hr/lvl: all-day flight
- | [[Dimension Door]] | teleport 400 ft + | Instant, long range; the escape and repositioning spell
'''

HEAL_ROWS = '''
heal | [[Cure Light Wounds]] | 1d8 + CL (max 5) | The base unit of healing: a wand of 50 charges at CL 1 is 750 gp
- | [[Cure Moderate Wounds]] | 2d8 + CL (max 10) |
- | [[Heal]] | 10 × CL (max 150) | Plus a long list of conditions removed. The in-combat heal that matters
- | [[Breath of Life]] | 5d8 + CL (max 25) | Also raises a creature that died this round
- | Channel energy (cleric, oracle with Life) | 1d6 per 2 levels | 30-ft burst, everyone at once: 3 + Cha times a day | get=cleric 1st; lasts=instant · std
- | [[Phylactery of Positive Channeling]] | +2d6 channel | 11,000 gp headband; channel heals and harms 2d6 more
other | [[Infernal Healing]] | fast healing 1 for 10 rounds | 10 hp from a 1st-level spell or a 15 gp wand charge. Evil descriptor; heals between fights, not during them
- | [[Blessing of the Salamander]] | fast healing 5 | 1 round/level; also fire resistance 20 and +2 competence to CMD
- | [[Ring of Regeneration]] | regenerates 1/round | 90,000 gp; regrows limbs
'''


def defenses(g, ask):
    c = g.chapter('Defenses Past AC', 'Miss chance, damage reduction, energy resistance, spell resistance and immunities', key='defenses')
    c.p('**AC decides whether a hit lands; these decide what happens after.** None of these are bonuses, so the bonus type rules don\'t apply. '
        'Each has its own stacking rule, and every one is "best one only": two miss chances don\'t stack (roll the higher), two damage '
        'reductions don\'t stack, two energy resistances to the same type don\'t stack. A miss chance is rolled after the attack hits, so it '
        'multiplies with AC: AC that makes them need a 15 (30%) plus a 50% miss chance leaves them landing 15% of their swings.', 'body')
    src.table(c, g._ref, DEFENSE_ROWS, 'Defenses past AC', g=g)
    rows = []
    for hit in (0.8, 0.65, 0.5, 0.3):
        rows.append([f'{round(hit * 100)}%'] + [f'{round(hit * (1 - m) * 100)}%' for m in (0, 0.2, 0.5)]
                    + [f'{round(hit * 0.5 * 100)}% then images'])
    c.table(['Their hit chance from AC', 'No miss chance', 'Blur (20%)', 'Displacement (50%)', 'Displacement + mirror image'], rows,
            [0.24, 0.17, 0.17, 0.2, 0.22], title='Table: share of their attacks that land')
    c.p('**DR and energy resistance are per hit.** DR 10 against a monster that hits four times for 15 removes 40 of 60 damage; against one '
        'hit for 60, only 10. They are best against many small attacks (swarms of claws, rays, scorching ray\'s separate rays). Check the '
        '[[ch:targets]] tables: by CR 16–20 almost half of monsters resist fire, so expect your enemies to bring the same defenses against you '
        'that you bring against them.', 'small')
    c.rated('spell', '''
5 | Displacement | A 50% miss chance on everything that attacks you for a 3rd-level spell: halves damage from weapons | lvl=5
4 | Blur | 20% miss chance for minutes per level at 2nd level | lvl=3
4 | Freedom of Movement | The answer to grapples and paralysis | lvl=7
4 | Resist Energy | Cheap, long and subtracts from every energy hit | lvl=3
3 | Stoneskin | DR 10 against weapons until used up: costs 250 gp each time | lvl=7
3 | Mind Blank | Immune to mind-affecting and scrying for a day | lvl=15
''')
    c.rated('item', '''
4 | Cloak of Displacement (Minor) | A permanent 20% miss chance for 24,000 gp
3 | Ring of Freedom of Movement | Never be grappled or paralyzed
''')


def speed(g, ask):
    c = g.chapter('Speed and Movement', 'Get where the fight is: land speed, flight and teleports', key='speed')
    c.p('**Speed = base speed (race, armor) + enhancement bonus + untyped bonuses.** Speed buffs use the same bonus types as everything else: '
        'one enhancement bonus counts (expeditious retreat, haste, longstrider and striding boots overlap), but class fast movement and '
        '[[Fleet]] are untyped and stack with it and with each other. Speed matters most to a melee character: every five feet is the '
        'difference between a full attack (stand still, swing four times) and a single attack after a move.', 'body')
    src.table(c, g._ref, SPEED_ROWS, 'Speed', g=g)
    c.callout('tip', 'The fastest legal sprinter at 3rd level',
              'Human barbarian 3: 30 ft + fast movement 10 + [[Fleet]] 5 + [[Expeditious Retreat]] 30 (from a potion or a party wizard) '
              '= **75 ft**, 300 ft running. Swap expeditious retreat for [[Haste]] later: the same enhancement bonus, plus everything else haste does.')
    c.rated('spell', '''
4 | Fly | A 60-ft fly speed for minutes per level: the first answer to flying monsters (about a third fly at CR 6–10) | lvl=5
3 | Expeditious Retreat | +30 ft for minutes at 1st level | lvl=1
3 | Dimension Door | Out of a grapple, over a chasm, behind the caster | lvl=7
''')
    c.rated('item', '''
3 | Boots of Striding and Springing | +10 ft all day for 5,500 gp
3 | Winged Boots | Fly 60 ft three times a day for 16,000 gp
''')


def healing(g, ask):
    c = g.chapter('Healing', 'Hit points back: the cheapest healing per gold, and in-combat healing that keeps up', key='healing')
    c.p('**Healing is a number too: hit points restored per action, per spell slot and per gold.** Out of combat, healing is a gold problem '
        '(wands); in combat it is an action problem: a 1st-level cure undoes about one monster hit at 5th level and a fraction of one at 10th, '
        'so ending the fight is usually the better heal. The exceptions are big heals ([[Heal]], [[Breath of Life]]) and channel energy, '
        'which heals everyone at once.', 'body')
    src.table(c, g._ref, HEAL_ROWS, 'Healing', g=g)
    rows = []
    for name, avg, cost in (('[[Cure Light Wounds]] wand (CL 1)', 4.5 + 1, 15), ('Cure light wounds cast at CL 5 (your own slot)', 9.5, 0),
                            ('[[Infernal Healing]] wand (10 rounds of fast healing 1)', 10, 15),
                            ('[[Cure Moderate Wounds]] wand (CL 3)', 9 + 3, 90), ('Potion of cure light wounds', 5.5, 50),
                            ('Potion of cure moderate wounds', 12, 300)):
        rows.append([name, f'{avg:g}', f'{cost} gp' if cost else 'a slot', f'{cost / avg:.1f} gp' if cost else '—'])
    c.table(['Source', 'Average hp', 'Cost per use', 'Gold per hp'], rows, [0.5, 0.14, 0.18, 0.18], title='Table: healing per gold')
    c.p('Wand charges cost 1/50 of the wand: a CL 1 cure light wounds wand is 750 gp, 15 gp a charge. Potions cost 50 × spell level × CL. '
        'Infernal healing is the cheapest healing per gold in the game but is evil (ask your GM); cure light wounds wands are the standard. '
        'Potions cost several times more per hit point than wands: drink one only when nobody can use a wand on you.', 'small')
