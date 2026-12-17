"""Mythic rules content shared by the Mythic Player's Guide and every mythic path guide.

Every rule here comes from the reference files: rules/optional-rules/mythic/*.md (Mythic Adventures ch. 1, 3 and 4) and
classes/mythic-paths.md. Path guides call the chapter builders with their own path; the Player's Guide uses the same
tables and adds its own longer chapters.
"""
SURGE = {1: '1d6', 2: '1d6', 3: '1d6', 4: '1d8', 5: '1d8', 6: '1d8', 7: '1d10', 8: '1d10', 9: '1d10', 10: '1d12'}
BASE = {1: 'Hard to kill, mythic power, surge', 2: 'Amazing initiative', 3: 'Recuperation', 4: 'Surge die 1d8', 5: 'Mythic saves',
        6: 'Force of will (see Ask Your GM)', 7: 'Surge die 1d10', 8: 'Unstoppable', 9: 'Immortal', 10: 'Legendary hero, surge die 1d12'}
TRIALS = {1: 'Ascension', 2: '1', 3: '2', 4: '2', 5: '3', 6: '3', 7: '4', 8: '4', 9: '5', 10: '5'}

# Path facts from classes/mythic-paths.md (Mythic Adventures pp. 14-49).
PATHS = {
    'Archmage': dict(hp=3, call='Archmage arcana', call_opts=['Arcane Surge', 'Mage Strike', 'Wild Arcana'], cap='True archmage',
                     built='Arcane spellcasters: freer, stronger spells and magical knowledge.', scores='Int or Cha',
                     classes='sorcerers and wizards most; bards, summoners and witches also do well', page='14'),
    'Champion': dict(hp=5, call='Champion\'s strike', call_opts=['Distant Barrage', 'Fleet Charge', 'Sudden Attack'], cap='Legendary champion',
                     built='Weapon users and combat maneuvers: more accurate strikes, astounding maneuvers, moving freely.', scores='Str, then Con',
                     classes='barbarians, cavaliers, fighters, monks, paladins and rangers; magi and rogues can use it too', page='20'),
    'Guardian': dict(hp=5, call='Guardian\'s call', call_opts=['Absorb Blow', 'Beast\'s Fury', 'Sudden Block'], cap='True defender',
                     built='Front-liners who take the hits, hold the line and protect allies.', scores='Con',
                     classes='barbarians, cavaliers, fighters, inquisitors, monks and paladins; druids, rangers and summoners for the companion powers', page='26'),
    'Hierophant': dict(hp=4, call='Divine surge', call_opts=['Beast\'s Fury', 'Inspired Spell', 'Recalled Blessing'], cap='Divine vessel',
                       built='Divine spellcasters: healing, channeling and divine power.', scores='Wis, then Cha',
                       classes='clerics, druids and oracles most; inquisitors and paladins also have options', page='32'),
    'Marshal': dict(hp=4, call='Marshal\'s order', call_opts=['Advance', 'Decisive Strike', 'Rally'], cap='Visionary commander',
                    built='Leaders who grant allies bonuses and extra actions.', scores='Cha, then Int',
                    classes='bards, cavaliers, clerics, inquisitors and paladins, and anyone who aids others', page='38'),
    'Trickster': dict(hp=4, call='Trickster attack', call_opts=['Deadly Throw', 'Fleet Charge', 'Surprise Strike'], cap='Supreme trickster',
                      built='Skill users and precision strikers: deception, stealth and impossible stunts.', scores='Dex and Cha',
                      classes='alchemists, bards and rogues; gunslingers, monks and rangers also find options', page='44'),
}


def ask_items(g, extra=()):
    """The Ask Your GM items every mythic guide shares, in a fixed order, then the guide's own (title, text) pairs.
    Returns {key: number}."""
    a = {}
    a['campaign'] = g.ask_gm('Mythic in your campaign',
        'Mythic is an optional rules layer. The GM decides when you ascend, your source of power, how many trials each tier takes and whether '
        'every PC is mythic. The rules suggest a pace that keeps your tier at about half your level. Settle all four before you plan past 1st tier.')
    a['eitr'] = g.ask_gm('Mythic feats when EitR removes the base feat',
        'The Elephant in the Room removes or merges several feats that mythic feats build on (Power Attack, Deadly Aim, Weapon Finesse, the Improved maneuver '
        'feats, Improved Unarmed Strike and others). EitR never mentions mythic. Agree how each mythic feat is reached: the usual ruling is that the '
        'replacement (for example Risky Strike for Power Attack) counts as the base feat.')
    a['fow'] = g.ask_gm('Force of will: 6th or 7th tier',
        'Table 1-1 lists force of will at 6th tier, but the ability\'s own text says 7th tier. Agree which one your table uses.')
    a['realms'] = g.ask_gm('Place-bound and source-bound path abilities',
        'Some path abilities need a Mythic Realms location (Cenotaph, Doorway to the Red Star, Mana Well, Mordant Spire, Star Tower), a Herald trial '
        '(Mythic Origins), power from a cyclops myth-speaker (Distant Shores), a godling parent or the Hidden Ascension Stone. Only take them if your campaign gives you that source.')
    a['legendary'] = g.ask_gm('Legendary items',
        'The GM decides the trial that bonds you to a legendary item, and can change the rolls an item\'s legendary surge applies to. Agree the item and its '
        'first abilities when you take the path ability.')
    a['pace'] = g.ask_gm('Experience and wealth for mythic characters',
        'Mythic characters face higher adjusted CRs, so the rules suggest the medium or slow XP and treasure track. Your level-to-tier ratio, and so the '
        'Build Path tables, depend on that choice.')
    a['reset'] = g.ask_gm('When mythic power comes back',
        'The rules say you can spend your mythic power "each day" and that it refreshes completely each day, but not at what moment. Agree one: '
        'at dawn, or after your 8 hours of rest (when spellcasters prepare). Recuperation and other mid-day rests never restore it.')
    for k, title, text in extra:
        a[k] = g.ask_gm(title, text)
    return a


def base_table(c):
    rows = []
    for t in range(1, 11):
        rows.append([str(t), BASE[t], '+2' if t % 2 == 0 else '', 'Mythic feat' if t % 2 else '', str(3 + 2 * t), SURGE[t], TRIALS[t]])
    c.table(['Tier', 'Base mythic abilities', 'Ability', 'Feat', 'Power/day', 'Surge', 'Trials'], rows,
            [0.06, 0.42, 0.08, 0.13, 0.1, 0.09, 0.12])
    c.p('**Ability score:** +2 to any score at tiers 2, 4, 6, 8 and 10 (the same score or different ones). **Mythic feat:** at tiers 1, 3, 5, 7 and 9, '
        'take a mythic feat or a normal feat as a bonus feat; you must qualify for it. **Trials:** the number to reach that tier (Table 1-2).', 'small')


def base_abilities(c, ask):
    c.table(['Ability', 'Tier', 'What it does'], [
        ['**Hard to kill**', '1', 'Below 0 hit points you stabilize automatically, and you die only at negative hit points equal to **double** your Constitution score. '
                                  'Bleed still hurts, and an ability that lets you act below 0 still costs hit points.'],
        ['**Mythic power**', '1', '3 + double your tier uses a day. You can never have more than that maximum, even when an ability restores uses.'],
        ['**Surge**', '1', 'Immediate action after you see a d20 roll: spend 1 use of mythic power and add 1d6 (1d8 at tier 4, 1d10 at 7, 1d12 at 10). '
                           'It can change the outcome: a miss into a hit, a failed save into a success.'],
        ['**Amazing initiative**', '2', 'Add your tier to initiative. Once a round, as a free action on your turn, spend 1 use for an **extra standard action**, '
                                        'which can\'t be used to cast a spell.'],
        ['**Recuperation**', '3', 'Full hit points after 8 hours of rest. Spend 1 use and rest 1 hour: regain half your hit points and every daily class '
                                  'feature (rage, bardic performance, spells per day). It does **not** restore mythic power or daily mythic abilities.'],
        ['**Mythic saves**', '5', 'A successful save against a non-mythic spell or ability means no effect at all (no half damage). Mythic sources work normally.'],
        ['**Force of will**', '6 or 7', f'Immediate action, 1 use: reroll a d20 you just rolled, or force a non-mythic creature to reroll one. The second roll stands. '
                                        f'Table 1-1 says 6th tier and the text says 7th (Ask Your GM #{ask["fow"]}).'],
        ['**Unstoppable**', '8', 'Free action, 1 use: end one of bleed, blind, confused, cowering, dazed, dazzled, deafened, entangled, exhausted, fascinated, '
                                 'fatigued, frightened, nauseated, panicked, paralyzed, shaken, sickened, staggered or stunned, even at the start of a turn you couldn\'t act.'],
        ['**Immortal**', '9', 'If killed, you return to life 24 hours later. It fails against a coup de grace or critical hit by a mythic creature or by a weapon '
                              'that bypasses DR/epic; at tier 10, only a coup de grace or critical hit with an artifact kills you.'],
        ['**Legendary hero**', '10', 'Regain 1 use of mythic power every hour, on top of the full daily refresh.'],
    ], [0.18, 0.08, 0.74])


def power_economy(c, ask):
    """How mythic power is gained, spent and reset: the rules every guide repeats."""
    c.table(['Question', 'Answer'], [
        ['**How much?**', '3 + double your tier a day: 5 at tier 1, 7 at 2, 9 at 3 and so on to 23 at tier 10. That is your maximum; nothing raises '
                          'your current uses above it.'],
        ['**When does it come back?**', 'Once a day you are back to your maximum. The rules don\'t say at what moment (dawn or after rest: '
                                        f'Ask Your GM #{ask["reset"]}). Recuperation and other mid-day rests do **not** restore it.'],
        ['**What can restore it during the day?**', 'A **mythic boon** from the GM (1 use, at most once an encounter), **legendary hero** at tier 10 (1 an hour), '
                                                    'and path capstones or abilities that say so (true archmage, legendary champion, Eldritch Reciprocation and others).'],
        ['**How do I get more?**', '[[Extra Mythic Power]] (universal path ability, +2, up to three times) and the [[mythic:Extra Mythic Power|Extra Mythic Power feat]] (+2).'],
        ['**What spends it?**', 'Surge, amazing initiative, force of will, unstoppable, your path\'s tier-1 ability, most path abilities, many mythic feats, '
                                'every mythic spell (1 use, more when augmented, potent or resilient) and legendary item abilities.'],
        ['**Uses in a row**', 'Most mythic abilities are swift, immediate or free actions. You get one swift **or** immediate action a round, so you can\'t surge '
                              'and use a swift-action power in the same round.'],
    ], [0.24, 0.76], small=False)


def feats_spells_items(c, ask, caster=False):
    c.h('Mythic feats')
    c.bullets([
        'Mythic feats can be taken **only** with the mythic feat slots of tiers 1, 3, 5, 7 and 9 (or abilities that grant one, such as '
        '[[Extra Mythic Feat]]), never with normal feat slots or class bonus feats. A mythic slot may take a normal feat instead.',
        'Most need the normal feat of the same name and make it much stronger. If you have nothing to upgrade yet, you may wait and take the mythic feat at '
        'your next tier or level.',
        'A bonus based on a fraction of your tier is always at least 1.',
        'If you stop being mythic you keep the feats but lose their benefits until you are mythic again.',
        'Every mythic feat in the reference files is rated, for every kind of character, in the **Mythic Feat Guide**.',
    ])
    c.h('Mythic spells' + ('' if caster else ' (for casters)'))
    c.bullets([
        'You learn mythic spells from the [[Mythic Spellcasting]] universal ability or the [[Mythic Spell Lore]] feat: a number of spells equal to your tier, '
        'one more each new tier. Each must be a spell you can already cast.',
        'Cast the normal spell and spend 1 use of mythic power as you cast it to make it mythic. You never prepare a mythic version, the slot level doesn\'t change '
        'and, unless the spell says so, neither does the casting time.',
        'A mythic spell keeps all the normal spell\'s effects unless it says it replaces or upgrades them.',
        '**Augmented** versions cost the uses listed (that number includes the first use) and may need a minimum tier, shown as "Augmented (4th)". '
        'Decide the version when you cast: you can\'t upgrade a spell later.',
        '**Potent** (+2 save DC, +2 on caster level checks against spell resistance) and **resilient** (-4 on checks to dispel it, and it can\'t be countered '
        'unless the counterspeller also spends mythic power) each cost 1 more use, and can be combined.',
        'Mythic spells can\'t be put into potions, scrolls or wands (only artifacts).',
    ])
    c.h('Legendary items')
    c.p('The [[Legendary Item]] universal ability makes one non-consumable magic item legendary and bonds it to you. '
        'It gains a pool of **legendary power** (at least 2 uses a day), a **legendary surge** for the rolls that suit its type, and up to 3 legendary '
        'abilities (no more than your tier), added one a day. Take the ability again at tier 3 for up to 6 abilities (a minor artifact) and at tier 6 for up '
        'to 10 (a major artifact). You can spend your own mythic power as legendary power, and a bonded mythic bearer rolls her surge die one step larger '
        f'on the item\'s legendary surge. The GM sets the bonding trial (Ask Your GM #{ask["legendary"]}).', 'body')


def other_rules(c):
    c.bullets([
        '**Mythic or not.** A creature with a tier or rank is mythic, and so is anything it does: its attacks, spells, items and effects. Many mythic '
        'abilities work only against non-mythic foes, or only fully against them.',
        '**DR/epic** is overcome only by a weapon with a +6 enhancement bonus, or a total bonus (enhancement plus special abilities) of +6 or more.',
        '**Mythic boons:** the GM can restore 1 use of mythic power to every PC involved in an astounding moment, at most once an encounter.',
        '**Mythic flaws** (optional): weaknesses the GM may attach at ascension, such as a material or weapon weakness. They give no benefit.',
        '**Effective level:** add half your tier (minimum 1) to your level for challenge and reward: a 10th-level, 5th-tier hero counts as 12th level. '
        'Foes add half their rank or tier to their CR.',
    ])


def path_features(c, path, intro=''):
    p = PATHS[path]
    c.table(['Tier', 'Path features'], [['1st', f'{p["call"]}, path ability'], ['2nd to 9th', 'Path ability'],
                                       ['10th', f'{p["cap"]}, path ability']], [0.2, 0.8], small=False)
    if intro:
        c.p(intro, 'small')


def six_paths_table(c, bold=None):
    rows = []
    for name, p in PATHS.items():
        cells = [name, p['built'], p['scores'], str(p['hp'])]
        if name == bold:
            cells = [f'**{x}**' for x in cells]
        rows.append(cells)
    c.table(['Path', 'Built for', 'Key scores', 'HP/tier'], rows, [0.14, 0.62, 0.14, 0.1], small=False)


def building(g, ask, path, notes):
    """Step-by-step building chapter for a path guide. notes: dict with keys feats, path_pick, tier1, scores, budget, weak."""
    p = PATHS[path]
    c = g.chapter('Building a Mythic Character', f'Step by step, with {path.lower()} notes in bold', key='building')
    c.p('A mythic character is a normal character with a second, smaller progression on top. Build the base character exactly as you would '
        f'without mythic, then add the mythic layer. The bold notes are for {path.lower()}s; the Mythic Player\'s Guide covers every path.', 'small')
    c.table(['Step', 'What to do', 'Why'], [
        ['**1. Agree the campaign**', f'When do you ascend, what is your source, how fast do tiers come, and is everyone mythic (Ask Your GM #{ask["campaign"]}).',
         'A tier-1 hero at level 1 plans very differently from one who ascends at level 12 with three tiers at once.'],
        ['**2. Build the base character**', f'Class, race, scores and feats as normal. {notes["feats"]}',
         'Most mythic feats need the normal feat first, and mythic feats can\'t be taken with normal feat slots.'],
        ['**3. Pick the path**', notes['path_pick'], 'The path decides almost all your mythic abilities.'],
        ['**4. Tier 1 choices**', f'**{p["call"]}** (permanent), one path ability, one mythic feat.', notes['tier1']],
        ['**5. Spend ability increases**', f'+2 at tiers 2, 4, 6, 8 and 10. {notes["scores"]}', 'Five +2s on one score add +10: the biggest numeric boost mythic gives.'],
        ['**6. Pick path abilities by tier**', 'Each ability unlocks at 1st, 3rd or 6th tier (shown as **Tier** under its name). Plan the 3rd- and 6th-tier '
         'picks you want and fill earlier tiers with abilities you will still use.', 'Path abilities can never be changed once picked.'],
        ['**7. Budget mythic power**', notes['budget'], 'An empty pool turns a mythic hero back into a normal one.'],
        ['**8. Cover the weak spots**', notes['weak'], 'Mythic foes target your weakest defence.'],
        ['**9. Write down the power uses**', 'List every ability that costs mythic power and its action type on your sheet.',
         'Swift, immediate and free actions collide: only one swift or immediate action a round.'],
    ], [0.2, 0.47, 0.33], small=False)
    c.callout('note', 'Ascending late',
              'A character who ascends at a high level often gains several tiers quickly. Take the tier-1 choices first, in order, then each tier\'s choices: '
              'you choose all of a tier\'s new powers as soon as you reach it, and you can\'t pick a 3rd-tier ability with your 1st-tier pick.')
    c.h(f'What {"an" if path[0] in "AEIOU" else "a"} {path.lower()} gains, tier by tier')
    rows = []
    for t in range(1, 11):
        feat = 'Mythic feat' if t % 2 else '+2 ability'
        ch = f'{p["call"]}, path ability' if t == 1 else (f'{p["cap"]}, path ability' if t == 10 else 'Path ability')
        rows.append([str(t), BASE[t], feat, ch, str(3 + 2 * t), str(p['hp'] * t)])
    c.table(['Tier', 'Base mythic', 'Feat or score', path, 'Power/day', 'Bonus HP'], rows, [0.06, 0.32, 0.14, 0.28, 0.1, 0.1])
    return c


def rules_chapter(g, ask, path, budget_para, caster=False):
    """The mythic rules for a path guide: Table 1-1, base abilities, power economy, feats, spells, items, other rules."""
    c = g.chapter('The Mythic Rules for Players', 'Base mythic abilities, mythic power, feats, spells, items and boons', key='rules')
    c.p(f'Everything here applies to every mythic path. The {path.lower()}\'s own features are in [[ch:path]]. The Mythic Player\'s Guide explains each rule at more length.', 'small')
    c.h('Table 1-1: what every mythic character gains')
    base_table(c)
    c.h('The base mythic abilities')
    base_abilities(c, ask)
    c.h('Mythic power: the budget that runs everything')
    c.p(budget_para, 'body')
    power_economy(c, ask)
    feats_spells_items(c, ask, caster)
    c.h('Other rules you will meet')
    other_rules(c)
    c.callout('faq', 'Official FAQ: is mythic a replacement for epic rules?',
              'No. Epic rules are for characters above 20th level. Mythic works from 1st level up, and can continue a hero\'s growth after 20th level.')
    return c


FAQS = [
    ('How do the mythic rules work?', 'You pick a mythic path, gain mythic power to alter d20 rolls after you roll them, and become more durable. Tiers come from '
     'GM-set goals, not experience; you keep gaining XP and levels as normal. There are 10 tiers. Official stresses that mythic adds amazing options rather '
     'than extra math.', []),
    ('Is mythic a replacement for epic rules?', 'No. Epic rules are for characters above 20th level; mythic works from 1st level and can also continue a '
     'hero\'s growth after 20th.', []),
    ('Are there mythic monsters?', 'Yes: Mythic Adventures includes familiar monsters made mythic, and mythic foes are the ones many abilities treat '
     'differently (mythic saves, force of will and every "non-mythic only" power).', []),
]

TRAPS = [
    ['Mythic feats can be taken with normal feat slots', 'Only with the mythic feat slots of tiers 1, 3, 5, 7 and 9, or an ability that grants one. A mythic slot can also take a normal feat.'],
    ['You can change your tier-1 path choice or path abilities later', 'No. Both are permanent once chosen.'],
    ['Amazing initiative gives a second spell', 'Its extra standard action can\'t cast a spell, and works once a round.'],
    ['Recuperation refills mythic power', 'It refills hit points and daily class features, not mythic power or daily mythic abilities.'],
    ['Mythic saves protect you from everything', 'Only from non-mythic sources, and only when you succeed.'],
    ['Immortal makes you unkillable', 'A coup de grace or critical hit from a mythic creature, or from a weapon that beats DR/epic, still kills you (an artifact, at tier 10).'],
    ['You can surge and force of will in the same round', 'Both are immediate actions: one a round, and none on your next turn if you use it off-turn.'],
    ['Bonus hit points add Hit Dice', 'They are flat hit points per tier and don\'t change Hit Dice or anything based on them.'],
    ['You can take any path ability at tier 1', 'Each ability has a tier group: 1st, 3rd or 6th. A 3rd-tier ability needs 3rd tier.'],
]

GAMBIT = [
    ['**Mythic is not in the Gambit home rules**', 'The home rules say nothing about mythic tiers, paths or feats. Agree with the GM before planning a mythic character (Ask Your GM #{campaign}).'],
    ['**EitR is in use, and EitR never mentions mythic**', 'Every mythic feat built on a feat EitR removes needs a ruling before you take it (Ask Your GM #{eitr}). Settle them all at once.'],
]

