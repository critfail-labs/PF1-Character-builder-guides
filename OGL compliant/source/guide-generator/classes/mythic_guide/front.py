"""Mythic Player's Guide: how to use, mythic at a glance, becoming mythic, how mythic modifies your character."""
from guidegen import chapters
from classes.common import mythic_rules as R
from classes.common import mythic_tiers


def how_to_use(g):
    c = g.chapter('How to Use This Guide', 'Ratings, labels and the assumptions behind them', key='how-to-use', numbered=False)
    c.p('Mythic power turns a hero into a legend: rerolls, extra actions, damage that ignores every defence, and abilities no level can buy. '
        'This guide is for players. It explains what mythic changes on your character sheet, how mythic power works and when it comes back, '
        'how to choose a path, and every option open to all paths. Each path has its own tome (Archmage, Champion, Guardian, Hierophant, Marshal, '
        'Trickster) that rates that path\'s abilities and plans its builds, and the Mythic Feat Guide rates every mythic feat.', 'lead')
    c.callout('tip', 'Quick start',
              'New to mythic? Read [[ch:glance]], [[ch:character]] and [[ch:power]] (fifteen minutes). Then pick a path with [[ch:paths]], and '
              'take a starter plan from [[ch:build-paths]] or the Build Paths in that path\'s own tome.')
    chapters.ratings_and_labels(c, 'mythic heroes')
    c.callout('note', 'Standard assumptions',
              '**Tiers, not levels.** In this guide **Tier** under a name is the earliest mythic tier at which you can take it. A tier is not a class level: '
              'tiers come from trials, and class levels from experience as usual.',
              '**Level and tier together.** The rules suggest a pace that keeps your tier at about half your character level, so tier 5 is about level 10 '
              'and tier 10 about level 20. The Build Paths assume that pace.',
              '**Base character.** 25-point buy and official races, built as normal: the base character comes first, and mythic power is added on top.',
              '**Ratings here are general.** Universal and godling abilities are rated for a typical mythic hero; each path tome re-rates them for its path.',
              '**Sources:** official material only for every main rating. Third-party material appears only in teal, labelled THIRD-PARTY.',
              f'**Tier groups.** {mythic_tiers.SOURCE_NOTE}',
              '**No community ratings.** No community mythic guide was in the reference library used for this guide; every rating is the guide\'s own.',
              'Rules text comes from the reference files. The Index gives the file and lines of every rated entry so you can check it.')


def glance(g, ask):
    c = g.chapter('Mythic at a Glance', 'What mythic is, how you get it, and what it gives', key='glance')
    c.p('Mythic rules are an optional layer from **Mythic Adventures**. A mythic character keeps every class level, feat and item it would '
        'normally have, then adds a **mythic tier** (1 to 10) in a **mythic path**. Tiers are not levels: they come from **trials**, big story '
        'moments the GM sets, and you keep earning experience and class levels as normal. Official\'s own summary: mythic is not about more math, '
        'it is about doing amazing, heroic things the normal rules don\'t allow.', 'body')
    c.table(['', 'In short'], [
        ['**Ascension**', 'The story moment you gain your first tier. Common sources: an unstable **artifact**, being **fated** by an auspicious sign, '
                          'being a **godling** (child of a god), being **granted** power by a patron, or having power **passed on** by a dying mythic creature.'],
        ['**Path**', 'Chosen at ascension; works like a second class that grows by tier: archmage, champion, guardian, hierophant, marshal or trickster. '
                     'The [[Dual Path]] feat adds a second path.'],
        ['**Tier**', 'Each tier gives a path ability, and alternate tiers give a mythic feat or +2 to an ability score. 10 is the maximum.'],
        ['**Trials**', 'Tier 1 comes at ascension; then 1, 2, 2, 3, 3, 4, 4, 5 and 5 trials for tiers 2 to 10. The GM can change the count.'],
        ['**Mythic power**', '3 + double your tier uses a day (5 at tier 1, 23 at tier 10), back to full once a day. It fuels surge, amazing initiative, '
                             'your path\'s tier-1 ability, most path abilities, many mythic feats and every mythic spell.'],
        ['**Surge**', 'Spend 1 use after any d20 roll to add 1d6 (growing to 1d12): the basic mythic trick every hero has.'],
        ['**Mythic vs non-mythic**', 'A creature with a tier or rank is mythic, and so is anything it does. Many mythic abilities work only '
                                      'against non-mythic foes, or only fully against them.'],
        ['**Effective level**', 'For challenge and reward, add half your tier (minimum 1) to your level: a 10th-level, 5th-tier hero counts as 12th level.'],
    ], [0.2, 0.8], small=False)
    c.h('The six paths')
    R.six_paths_table(c)
    c.p('Any class can take any path. The path text suggests classes, and [[ch:paths]] matches every base class to the paths that suit it.', 'small')
    c.h('What mythic gives every hero')
    c.p('Path abilities do the heavy lifting, but every mythic character, whatever the path, gets these from the base rules alone.', 'small')
    c.rated('role', '''
5 | Surge | Add 1d6 to 1d12 to any d20 roll after you see it. Turns failed saves into successes and misses into hits. | ref=no; lvl=1
5 | Hard to kill | Stabilize automatically, and die only at negative double your Con: very hard to kill by damage. | ref=no; lvl=1
5 | Amazing initiative | + tier on initiative, and an extra standard action a round for 1 use (not for a spell). | ref=no; lvl=2
5 | Mythic saves | A successful save against a non-mythic effect means no effect at all. | ref=no; lvl=5
4 | Recuperation | Full hit points every night, and 1 use plus an hour's rest refills half your hit points and every daily class feature. | ref=no; lvl=3
4 | Force of will | Reroll your own d20, or force a non-mythic creature to reroll its d20. | ref=no; lvl=6
4 | Unstoppable | End one crippling condition (stunned, paralyzed, nauseated and more) for 1 use, even on a turn you could not act. | ref=no; lvl=8
4 | Immortal | Come back to life after 24 hours unless a mythic foe or epic weapon kills you with a coup de grace or critical hit. | ref=no; lvl=9
4 | Legendary hero | Regain 1 use of mythic power every hour. | ref=no; lvl=10
''')
    c.bottom('Mythic is a second progression: build a normal character, then add a path, ten tiers of path abilities, five mythic feats, five +2s to '
             f'ability scores and a daily pool of mythic power. Agree the campaign\'s mythic pace before you plan (Ask Your GM #{ask["campaign"]}).')


def becoming(g, ask):
    c = g.chapter('Becoming Mythic', 'Ascension, trials and the pace of tiers', key='becoming')
    c.h('Creating a mythic character')
    c.p('You start by building a normal character with the Core Rulebook rules: mythic characters start with the same class features as anyone else. '
        'How you become mythic depends on the campaign. Either the GM adds mythic power as one part of the story (often the same source for every PC, '
        'perhaps only for a while), or ascension is the heart of the whole campaign, and each PC may have a different source worked out with the GM. '
        'Either way there is one moment when the power arrives or wakes: the **moment of ascension**. From then on you are mythic, with a path and tier 1.', 'body')
    c.h('Five common ascensions')
    c.table(['Origin', 'What happens', 'What it suggests for play'], [
        ['**Artifact**', 'An unstable artifact pours some of its power into you.', 'You may need to protect the artifact, the source of your power.'],
        ['**Fated**', 'You were born under an auspicious sign; the power comes when it repeats.', 'A destiny the world knows about, for good or ill.'],
        ['**Godling**', 'You are the child of a god; the power comes when you learn the truth or meet your parent.', 'Opens the godling path abilities ([[ch:godling]]).'],
        ['**Granted**', 'A divine agent or other great power makes you its representative.', 'The power may last only while you serve the patron and keep its tenets.'],
        ['**Passed on**', 'A dying, perhaps mythic, creature gives you its power, or you take it by slaying a mythic creature.', 'Can be the way every PC in a campaign gains power.'],
    ], [0.14, 0.48, 0.38], small=False)
    c.h('Gaining tiers: trials')
    c.p('A **trial** is a difficult task that adds to your legend: usually the end of a whole adventure or a short series of adventures, against mythic foes, '
        'not a single fight. The GM decides what counts; you might not know a trial is happening until it is over. Tiers and levels advance separately: '
        'you still earn experience for every encounter, but only trials raise your tier, and no one gains more than 10 tiers.', 'body')
    rows = [[str(t), R.TRIALS[t], str(sum(int(R.TRIALS[x]) for x in range(2, t + 1)) if t > 1 else '0'), str(2 * t)] for t in range(1, 11)]
    c.table(['Tier', 'Trials for this tier', 'Trials in total', 'About this level at the suggested pace'], rows, [0.12, 0.28, 0.22, 0.38])
    c.p('**The suggested pace:** face the trials for a tier in the time it takes to gain two character levels, so your tier stays about half your level. '
        'A hero who ascends at 1st level reaches tier 2 around 4th level. A hero who ascends late may face trials in quick succession, or start with '
        'several tiers. The GM can also make every trial worth a tier (rarer trials), or double the count (more common ones).', 'small')
    c.callout('note', 'Ascending late',
              'If you gain several tiers at once, take each tier\'s choices in order: as soon as you reach a tier you choose all of its new powers, and a '
              'tier-1 pick can\'t be a 3rd-tier ability even if you will be 3rd tier tomorrow.')
    c.callout('ask', 'Agree these four before you plan',
              f'When you ascend, your source, how many trials each tier takes, and whether every PC is mythic (Ask Your GM #{ask["campaign"]}). Also the XP '
              f'and treasure track: mythic heroes beat higher-CR foes, so the rules suggest the medium or slow track (Ask Your GM #{ask["pace"]}).')


def character(g, ask):
    c = g.chapter('How Mythic Modifies Your Character', 'What changes on your sheet, tier by tier, and what never changes', key='character')
    c.p('Mythic adds to your character; it never replaces anything. Your class levels, BAB, saves, skill ranks, Hit Dice, feats and spells per day '
        'are exactly what they would be without mythic. On top of them you gain the following.', 'body')
    c.table(['What you gain', 'When', 'How it works'], [
        ['**A mythic path**', 'Tier 1', 'Chosen at ascension and permanent. It gives your bonus hit points, a tier-1 ability, the path ability list and a tier-10 capstone.'],
        ['**Bonus hit points**', 'Every tier', 'Archmage 3 a tier; hierophant, marshal and trickster 4; champion and guardian 5. They stack, and don\'t change Hit Dice or anything based on them.'],
        ['**Your path\'s tier-1 ability**', 'Tier 1', 'One of three options (the champion\'s strike, the archmage\'s arcana and so on). Permanent once chosen. [[ch:paths]] rates all 18.'],
        ['**A path ability**', 'Every tier', 'From your path\'s list or the universal list. Each has a minimum tier (1st, 3rd or 6th). Permanent once chosen; most can be taken only once.'],
        ['**A mythic feat**', 'Tiers 1, 3, 5, 7, 9', 'A mythic feat or a normal feat as a bonus feat; you must qualify. Mythic feats can be taken only here.'],
        ['**+2 to an ability score**', 'Tiers 2, 4, 6, 8, 10', 'Permanent. The same score every time or different ones.'],
        ['**Base mythic abilities**', 'Tiers 1 to 10', 'Hard to kill, mythic power and surge at tier 1, then amazing initiative, recuperation, mythic saves, force of will, unstoppable, immortal and legendary hero.'],
        ['**Mythic power**', 'Tier 1, grows', '3 + double your tier uses a day: the pool almost every mythic ability spends.'],
        ['**Mythic status**', 'Tier 1', 'You are now a mythic creature: your attacks, spells and effects are mythic sources, and "non-mythic only" effects no longer touch you.'],
    ], [0.22, 0.16, 0.62], small=False)
    c.h('Table 1-1: the base mythic progression')
    R.base_table(c)
    c.h('Bonus hit points by path')
    rows = []
    for name, p in R.PATHS.items():
        rows.append([name, str(p['hp'])] + [str(p['hp'] * t) for t in (1, 3, 5, 10)])
    c.table(['Path', 'Per tier', 'Tier 1', 'Tier 3', 'Tier 5', 'Tier 10'], rows, [0.24, 0.14, 0.155, 0.155, 0.155, 0.155])
    c.h('Your mythic character sheet, step by step')
    c.table(['Step', 'What to write down'], [
        ['**1. Path and tier**', 'Path, tier and trials completed toward the next tier.'],
        ['**2. Hit points**', 'Normal hit points + bonus hit points (path figure × tier). Note your death threshold: negative double your Con.'],
        ['**3. Mythic power**', 'Maximum (3 + 2 × tier, plus Extra Mythic Power) and a row of boxes to tick off. Note when it resets at your table.'],
        ['**4. Surge die**', '1d6, 1d8 at tier 4, 1d10 at 7, 1d12 at 10.'],
        ['**5. Initiative**', 'From tier 2, add your tier.'],
        ['**6. Ability scores**', 'Add each +2 from tiers 2, 4, 6, 8 and 10 and recompute everything that uses the score.'],
        ['**7. Mythic feats**', 'Mark each as mythic; note any that spend power and their action.'],
        ['**8. Path abilities**', 'Name, tier taken, action and mythic power cost of each.'],
        ['**9. Actions**', 'One swift or immediate action a round: list which mythic powers use each so you don\'t double-book.'],
    ], [0.24, 0.76], small=False)
    c.callout('tip', 'Worked example: a fighter ascends',
              'A 5th-level fighter becomes a 1st-tier champion. She keeps everything she had and adds: 5 bonus hit points; 5 uses of mythic power a day; '
              'surge (1d6); hard to kill; the Sudden Attack champion\'s strike; one path ability (say [[universal:Extra Mythic Power|Extra Mythic Power]], '
              'taking her to 7 uses); and a mythic feat ([[mythic:Mythic Power Attack|Mythic Power Attack]]). At 6th level she still has tier 1; when she completes one trial she becomes '
              'tier 2 and gains amazing initiative, +2 Strength and another path ability.')
