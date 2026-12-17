"""Opening chapters: how to use the guide, the best feats at a glance, how feats work, and the big feat chains."""
import collections, re

from guidegen import chapters

# Class bonus feat kinds (what the bonus feat may be). Levels are read from builder-ref's class tables.
BONUS_KINDS = {
    'Fighter': 'Combat feats',
    'Brawler': 'Combat feats',
    'Cavalier': 'Combat feats',
    'Samurai': 'Combat feats',
    'Gunslinger': 'Combat or grit feats',
    'Swashbuckler': 'Combat or panache feats',
    'Warpriest': 'Combat feats; warpriest level counts as BAB and as fighter level for them',
    'Magus': 'Combat, item creation or metamagic feats',
    'Monk': 'From the monk bonus feat list',
    'Monk (Unchained)': 'From the monk bonus feat list',
    'Ranger': 'From the chosen combat style list, ignoring prerequisites',
    'Hunter': 'Teamwork feats',
    'Inquisitor': 'Teamwork feats',
    'Wizard': 'Item creation or metamagic feats, or Spell Mastery (plus Scribe Scroll at 1st)',
    'Sorcerer': 'From the bloodline feat list',
    'Bloodrager': 'From the bloodline feat list',
}


def how_to_use(g):
    c = g.chapter('How to Use This Guide', 'Ratings, labels and the assumptions behind them', key='how-to-use', numbered=False)
    c.p('This guide rates the feats worth knowing about for any character, grouped by what you are building. You don\'t need to read it in '
        'order. Find your build in the table in [[ch:glance]], go to its chapter, and take the highest-rated feats you qualify for. '
        'Every feat name links to its rules on Archives of Nethys.', 'lead')
    c.callout('tip', 'Quick start',
              '**Building a character now?** Open [[ch:glance]]: it lists the first three feats and the chapter for each common build. '
              '**Choosing a feat at level-up?** Go to your build\'s chapter; feats are sorted best first, and the grey line under each name tells you '
              'the earliest level and what it needs. **Looking for one feat?** Every feat is in the A to Z chapters at the back, by name: either rated there or linked from there '
              'to its build chapter.')
    chapters.ratings_and_labels(c, 'characters', g.noun)
    c.callout('note', 'Standard assumptions',
              '**Rated for the build.** Each feat is rated for the characters its chapter is about: a metamagic feat for a full caster, a mounted '
              'feat for a rider. A class tome may rate the same feat higher or lower for its class ([[ch:by-class]]).',
              '**Lvl** under a name is the earliest character level that meets the feat\'s level-based prerequisites for a character with full BAB '
              'and full caster level. A "fighter level" or other class-level prerequisite counts as that many levels in that class; Hit Dice count '
              'as levels, a base save bonus as the level a good save reaches it, and "ability to cast 3rd-level spells" as the level a full '
              'caster (or the class the feat names) gets them. Ability scores, '
              'race and class features are not counted: read the Needs text. Where a prerequisite offers a choice such as "BAB +6 or flurry '
              'of blows", Lvl is for the BAB (or save) route; a class with the named feature can take the feat sooner (a monk or brawler takes '
              'Jabbing Style well before 6th), and the Needs line shows the choice.',
              '**Needs** is the prerequisite line from the feat itself, shortened (BAB = base attack bonus, CL = caster level).',
              '**One place per feat.** Each feat is rated once, in the chapter where it matters most. Other chapters link to it.',
              '**Coverage.** Every one of the 3,457 feats in the reference files is rated. The build chapters rate the feats worth building '
              'around, with notes written for the build; the A to Z chapters rate the rest, with the start of each feat\'s Benefit text as the note.',
              '**Sources:** official material only for every main rating. Third-party material appears only in teal, labelled THIRD-PARTY.',
              '**Ratings** are this guide\'s own; no community ratings appear. Rules text comes from the reference files.')


GLANCE = [
    # build, chapter key, first three feats, then
    ('Two-handed Str melee', 'two-handed', '[[Power Attack]], [[Furious Focus]], [[Improved Initiative]]', '[[Cornugon Smash]], the critical feats'),
    ('Sword and board / defender', 'defense', '[[Shield Focus]], [[Power Attack]], [[Combat Reflexes]]', '[[Saving Shield]], [[Bodyguard]]'),
    ('Dex melee (rapier, scimitar)', 'dex', '[[Weapon Finesse]], [[Weapon Focus]], [[Fencing Grace]] or [[Slashing Grace]]', '[[Improved Critical]], [[Shadow Strike]]'),
    ('Two-weapon fighter', 'twf', '[[Two-Weapon Fighting]], [[Weapon Focus]], [[Double Slice]]', '[[Improved Two-Weapon Fighting]] at BAB +6'),
    ('Archer', 'ranged', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]]', '[[Deadly Aim]], [[Manyshot]], [[Clustered Shots]]'),
    ('Thrower', 'ranged', '[[Quick Draw]], [[Point-Blank Shot]], [[Startoss Style]]', '[[Two-Handed Thrower]], [[Startoss Comet]]'),
    ('Reach and trip control', 'maneuvers', '[[Combat Reflexes]], [[Combat Expertise]], [[Improved Trip]]', '[[Greater Trip]], [[Stand Still]], [[Vicious Stomp]]'),
    ('Mounted lancer', 'mounted', '[[Mounted Combat]], [[Ride-By Attack]], [[Spirited Charge]]', '[[Power Attack]], [[Trample]]'),
    ('Monk or brawler', 'unarmed', '[[Crane Style]] or [[Jabbing Style]], [[Dodge]], [[Improved Initiative]]', '[[Crane Wing]], [[Pummeling Style]]'),
    ('Intimidator', 'fear', '[[Intimidating Prowess]], [[Weapon Focus]], [[Dazzling Display]]', '[[Shatter Defenses]], [[Cornugon Smash]]'),
    ('Save-or-lose caster', 'casting', '[[Spell Focus]], [[Improved Initiative]], [[Extend Spell]]', '[[Persistent Spell]], [[Quicken Spell]]'),
    ('Blaster', 'metamagic', '[[Spell Focus]], [[Spell Penetration]], [[Elemental Spell]]', '[[Dazing Spell]], [[Intensified Spell]]'),
    ('Summoner (any class)', 'summoning', '[[Spell Focus]] (conjuration), [[Augment Summoning]], [[Superior Summoning]]', '[[Extend Spell]], [[Quicken Spell]]'),
    ('Healer and buffer', 'channel', '[[Selective Channeling]], [[Extend Spell]], [[Reach Spell]]', '[[Quick Channel]], [[Craft Wondrous Item]]'),
    ('Skill monkey or face', 'skills', '[[Additional Traits]], [[Skill Focus]], [[Signature Skill]]', '[[Eldritch Heritage]], [[Persuasive]]'),
]



TITLES = {}   # chapter key -> title, filled by guide.py before glance() runs


def glance(g, ask):
    c = g.chapter('Feats at a Glance', 'Where to start for each build, and the best feats in the game', key='glance')
    c.bottom('Take [[Improved Initiative]] unless your build\'s first three feats are more urgent. Martials: finish your style\'s core chain '
             'first (Power Attack, the archery chain, Two-Weapon Fighting). Casters: [[Spell Focus]] in your main school, then metamagic. '
             'A save feat ([[Iron Will]] for most) by mid levels keeps you in the fight.')
    c.h('Start here: your build')
    c.table(['Build', 'Chapter', 'First three feats', 'Then'],
            [[b, f'[[ch:{k}|{TITLES[k]}]]', f, t] for b, k, f, t in GLANCE], [0.2, 0.2, 0.35, 0.25])
    c.h('The best feats in MathFinder')
    c.p('Every feat rated 5 (Essential) in this guide, with its chapter.', 'small')
    c.table(['Feat', 'Chapter', 'Why'], [], [0.27, 0.13, 0.6])
    g._best_table = c.blocks[-1]


def how_feats_work(g, ref, ask):
    c = g.chapter('How Feats Work', 'Slots, bonus feats, prerequisites and feat types', key='rules')
    c.bullets([
        'Every character gets a feat at **1st level and every odd level** (3rd, 5th … 19th): ten by 19th. **Humans** get one more at 1st.',
        'Many classes add **bonus feats** (table below). A bonus feat must come from the class\'s list, and you must meet its prerequisites '
        'unless the class says otherwise (a ranger\'s combat style feats ignore them).',
        'You must meet a feat\'s **prerequisites** to take it. If you lose one (a drained ability score, a lost class feature), you lose the '
        'feat\'s benefit until you meet it again.',
        'Most feats can be taken once. A feat that says it can be taken more than once (Weapon Focus, Spell Focus, Extra Hex) applies to a new '
        'choice each time unless it says its effects stack.',
        f'Retraining a feat is an optional rule (Ask Your GM #{ask["retrain"]}). Plan as if the feat is permanent.',
        'Archetypes, traits and items can stand in for a feat. A trait, an archetype bonus feat or a dip often removes a "feat tax" '
        '(a feat you take only to unlock another).',
    ])
    rows = []
    for k in ref.core['classes']:
        if k.get('kind') != 'base' or 'prog' not in k: continue
        lv = [str(r[0]) for r in k['prog'] if re.search(r'feat|combat style', r[5], re.I)]
        if lv and k['n'] in BONUS_KINDS:
            rows.append([f'**{k["n"]}**', ', '.join(lv), BONUS_KINDS[k['n']]])
    c.h('Class bonus feats')
    c.p('Levels from each class table in the reference files. Archetypes can change them; many other classes gain feats through talents, '
        'deeds or other class options (a rogue\'s combat trick, a slayer\'s talents).', 'small')
    c.table(['Class', 'Bonus feat at level', 'What it can be'], rows, [0.2, 0.32, 0.48])
    c.h('Feat types')
    cnt = collections.Counter(t for r in ref.records('feats') for t in r.get('ft', []))
    total = len(ref.records('feats'))
    types = [
        ('Combat', 'Fighter-type bonus feats can pick these. Most martial feats.'),
        ('Metamagic', 'Change a spell for a higher-level slot ([[ch:metamagic]]).'),
        ('Item Creation', 'Make magic items at half price ([[ch:crafting]]).'),
        ('Teamwork', 'Work only when an ally also has the feat ([[ch:teamwork]]).'),
        ('Style', 'Martial-arts styles: a swift action to enter, one style at a time ([[ch:unarmed]]).'),
        ('Critical', 'Add an effect to a confirmed critical; one per crit unless you have Critical Mastery ([[ch:crits]]).'),
        ('Grit, Panache', 'For gunslingers and swashbucklers (or anyone with a grit or panache pool).'),
        ('Story', 'Need a story event; the benefit grows when you complete a goal. Ask your GM before taking one.'),
        ('Monster', 'Bestiary feats for creatures; companions and eidolons can take some ([[Improved Natural Attack]]).'),
        ('Achievement', 'Earned in play by doing something many times, not taken in a slot.'),
    ]
    trows = []
    for t, what in types:
        n = sum(cnt.get(x.strip(), 0) for x in t.split(','))
        trows.append([f'**{t}**', str(n), what])
    trows.append(['**General**', str(total - sum(1 for r in ref.records('feats') if r.get('ft'))), 'Everything without a type: saves, skills, Extra feats, racial feats.'])
    c.table(['Type', 'Feats', 'What it means'], trows, [0.18, 0.08, 0.74])


CHAINS = [
    ('Power Attack', '[[Power Attack]] (Str 13, BAB +1) → [[Furious Focus]] → [[Dreadful Carnage]] (Str 15, BAB +11)', 'Big two-handed damage, then fear on kills', '5'),
    ('Archery', '[[Point-Blank Shot]] → [[Precise Shot]] → [[Rapid Shot]] (Dex 13) → [[Manyshot]] (Dex 17, BAB +6) → [[Improved Precise Shot]] (Dex 19, BAB +11) → [[Pinpoint Targeting]] (BAB +16)', 'Full attacks from safety', '5'),
    ('Two-weapon', '[[Two-Weapon Fighting]] (Dex 15) → [[Improved Two-Weapon Fighting]] (Dex 17, BAB +6) → [[Greater Two-Weapon Fighting]] (Dex 19, BAB +11)', 'Up to three off-hand attacks', '4'),
    ('Trip', '[[Combat Expertise]] (Int 13) → [[Improved Trip]] → [[Greater Trip]] (BAB +6); add [[Combat Reflexes]] and [[Vicious Stomp]]', 'Foes knocked down and hit on the way', '4'),
    ('Dex to damage', '[[Weapon Finesse]] → [[Weapon Focus]] → [[Slashing Grace]], [[Fencing Grace]] or [[Dervish Dance]] (Dex 13)', 'Dex to hit and damage', '5'),
    ('Critical', '[[Improved Critical]] (BAB +8) → [[Critical Focus]] (BAB +9) → [[Staggering Critical]] (BAB +13) → [[Stunning Critical]] (BAB +17); [[Critical Mastery]] at fighter 14', 'Crits that disable', '3'),
    ('Vital Strike', '[[Vital Strike]] (BAB +6) → [[Devastating Strike]] (BAB +9) → [[Improved Vital Strike]] (BAB +11) → [[Greater Vital Strike]] (BAB +16)', 'Damage when you must move', '3'),
    ('Intimidation', '[[Weapon Focus]] → [[Dazzling Display]] → [[Shatter Defenses]] (BAB +6) → [[Deadly Stroke]] (Greater Weapon Focus, BAB +11)', 'Shaken foes are flat-footed', '4'),
    ('Mobility', '[[Dodge]] (Dex 13) → [[Mobility]] → [[Spring Attack]] (BAB +4) → [[Whirlwind Attack]] (Int 13, Combat Expertise)', 'Hit and run; long for its payoff', '2'),
    ('Mounted', '[[Mounted Combat]] (Ride 1) → [[Ride-By Attack]] → [[Spirited Charge]]', 'Double or triple damage on a charge', '5'),
    ('Shield bash', '[[Improved Shield Bash]] → [[Two-Weapon Fighting]] → [[Shield Slam]] (BAB +6) → [[Shield Master]] (BAB +11)', 'Attack and defend with one shield', '3'),
    ('Crane', '[[Improved Unarmed Strike]], [[Dodge]] → [[Crane Style]] (BAB +2) → [[Crane Wing]] (BAB +5) → [[Crane Riposte]] (BAB +8)', '+4 AC while fighting defensively; a deflection in total defense', '4'),
    ('Summoning', '[[Spell Focus]] (conjuration) → [[Augment Summoning]] → [[Superior Summoning]] (CL 3)', 'Stronger and more summons', '5'),
    ('Eldritch Heritage', '[[Skill Focus]] (bloodline skill) → [[Eldritch Heritage]] (Cha 13, level 3) → [[Improved Eldritch Heritage]] (Cha 15, level 11) → [[Greater Eldritch Heritage]] (Cha 17, level 17)', 'Sorcerer bloodline powers for anyone', '3'),
    ('Toughness line', '[[Endurance]] → [[Diehard]] → [[Stalwart]] (BAB +4), [[Heroic Recovery]] (base Fort +4)', 'Survive and shrug off conditions', '2'),
]


def chains(g, ask):
    c = g.chapter('The Big Feat Chains', 'Each step, what it needs and when the payoff arrives', key='chains')
    c.p('A chain is worth starting only if you will reach its payoff. The levels assume full BAB (a 3/4-BAB class reaches BAB +6 at 8th, '
        '+11 at 15th); ability scores are the ones the feats themselves need. The rating is for the finished chain.', 'small')
    c.table(['Chain', 'Steps (→ = then)', 'Payoff', 'Rating'],
            [[f'**{n}**', s, p, f'{{{{rating:{r}}}}}'] for n, s, p, r in CHAINS], [0.14, 0.52, 0.2, 0.14])
    c.callout('eitr', 'THIRD-PARTY · EitR shortens most of these chains',
              'With The Elephant in the Room, Power Attack, Deadly Aim and Combat Expertise become free options, Precise Shot comes before '
              'Point-Blank Shot, Mobility is part of Dodge and the Improved maneuver feats merge into Deft Maneuvers, Powerful Maneuvers and '
              f'Unarmed Combatant. See [[ch:the-elephant-in-the-room]] and Ask Your GM #{ask["eitr"]}.')
