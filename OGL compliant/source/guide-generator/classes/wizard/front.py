"""Wizard tome: front matter, at a glance, abilities/races/traits, class features."""
from guidegen.dsl import Table


def progression_table(ref, cls):
    """Class table straight from builder-ref: BAB, saves, special and spells per day."""
    k = ref.klass(cls)['rec']
    rows = []
    for lvl, bab, f, r, w, special in k['prog']:
        spd = k['spd'].get(str(lvl), [])
        cast = '/'.join(str(x) for x in spd if x is not None)
        rows.append([str(lvl), f'+{bab}', f'+{f}', f'+{r}', f'+{w}', cast, special.replace('\u2014', '')])
    return Table(['Lvl', 'BAB', 'Fort', 'Ref', 'Will', 'Spells/day: 0/1st/2nd/\u2026', 'Special'], rows,
                 [0.05, 0.06, 0.06, 0.06, 0.06, 0.27, 0.44])



def how_to_use(g):
    c = g.chapter('How to Use This Tome', 'Ratings, labels and the assumptions behind them', key='how-to-use', numbered=False)
    c.p('A wizard wins by choosing the right spell before the fight starts. This tome is meant to be the one book you need to '
        'build any wizard: every arcane school, discovery, archetype and familiar archetype in the reference set is rated, '
        'every spell on the wizard list is listed by level (the ones worth preparing are rated), and the Build Paths chapter '
        'shows how to put the pieces together for fifteen different kinds of wizard, from the classic controller to a '
        'shapechanging melee wizard and an invisible spellslinger sniper.', 'lead')
    c.table(['Rating', 'What it means'], [
        ['{{rating:5}}', 'Build-defining. Plan around it.'],
        ['{{rating:4}}', 'Excellent for most wizards who can use it.'],
        ['{{rating:3}}', 'Solid; worth a slot in the right build.'],
        ['{{rating:2}}', 'For a narrow build or campaign.'],
        ['{{rating:1}}', 'Better options exist, or it does not work the way it looks. The note says why.'],
    ], [0.22, 0.78], small=False)
    c.callout('tip', 'Quick start',
              'New to wizards? Read the Wizard at a Glance ([[ch:glance]]), pick a Build Path from the table there, and follow its level table. '
              'Every name in that table links to its rating, and every rating links to its rules on Archives of Nethys.')
    c.table(['Label', 'What it means'], [
        ['{{label:eitr}}',
         '**The Elephant in the Room** (Mammoth Island, 2021) is a third-party feat overhaul. It is **off by default**: every main rating '
         'assumes official rules only. A teal line under an entry gives its rating with EitR on. [[ch:the-elephant-in-the-room|The Elephant in the Room chapter]] lists everything in this tome that depends on it.'],
        ['{{label:faq}}', 'An official FAQ answer changes or clarifies the entry. [[ch:faqs|The official FAQs chapter]] summarizes the ones wizards need.'],
        ['{{label:house}}', 'A Gambit table rule ([[ch:gambit]]). Shown beside the rules-as-written number, never in place of it.'],
        ['{{label:ask}}', 'Tables disagree or the rules are unclear. Each one is numbered and explained in [[ch:ask-your-gm]].'],
        ['[3.5e-era, reprinted]', 'D&D 3.5-era material that MathFinder reprinted (shown in grey under the name).'],
    ], [0.24, 0.76], small=False)
    c.callout('note', 'Standard assumptions',
              '**Ability scores:** 25-point buy (the level-12 standard), every score 8 to 18 before race. Arrays for 20 and 15 points are in [[ch:abilities]].',
              '**Race:** official races, or a custom race of 25 RP for the sample builds.',
              '**Wealth:** 108,000 gp at 12th level and 880,000 gp at 20th (the wealth-by-level figures this project uses; the table itself is not in the reference files).',
              '**Sources:** official material only for every main rating. Third-party material appears only in teal, labelled THIRD-PARTY.',
              '**Lvl** is the earliest wizard level at which a single-classed wizard can take the option.',
              '**Community ratings** in small grey text come from Iluzry\'s and Professor Q\'s wizard guides (opinions, not rules). The squares are this tome\'s own ratings.',
              'Rules text comes from the reference files. The Index gives the file and lines of every rated entry so you can check it.')


def glance(g):
    c = g.chapter('The Wizard at a Glance', 'Who should play one, and how a wizard wins fights', key='glance')
    c.table(['Hit Die', 'BAB', 'Good save', 'Skills', 'Casting', 'Key ability'],
            [['d6', '1/2', 'Will', '2 + Int', 'Prepared arcane, 0 to 9th', 'Intelligence']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Battlefield controller, problem solver and party force multiplier. A wizard ends fights with one spell, removes obstacles '
                     'the party cannot otherwise pass, and makes allies stronger with [[Haste]].'],
        ['**Chassis**', 'd6 Hit Die, 1/2 BAB, good Will, 2 + Int skills. Club, dagger, crossbows and quarterstaff; no armor or shields '
                        '(armor causes arcane spell failure).'],
        ['**Key ability**', 'Intelligence sets spell DCs, bonus spells, skill ranks and whether you can cast a spell at all (10 + spell level).'],
        ['**Strengths**', 'Full 9th-level casting from the biggest spell list in the game, a spellbook that can hold every spell you find, '
                          'school powers, and four free bonus feats.'],
        ['**Weaknesses**', 'Fewest hit points of any class, poor Fortitude and Reflex, and every spell must be chosen in the morning. '
                           'A bad guess about the day costs you.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a wizard does well, from strongest to weakest at a typical table. The roles that look weak here can still work: the Build Paths '
        'chapter shows how each one is built, and what it costs.', 'small')
    c.rated('role', '''
5 | Battlefield controller | Conjuration (creation) spells such as [[Grease]], [[Glitterdust]], [[Web]] and [[Black Tentacles]] ignore spell resistance and stop whole groups. The strongest default. | ref=no
5 | Buffer and utility caster | [[Haste]], [[Enlarge Person]] and [[Fly]] on the party, then [[Dimension Door]] and [[Teleport]] to solve the adventure. Weak alone, superb in a group. | ref=no
4 | Summoner (conjurer) | [[Augment Summoning]] monsters flank, block and absorb attacks; your summons stay longer with the conjurer's school power. | ref=no
4 | Diviner | Always acts in the surprise round, big initiative and a touch buff 3 + Int times a day. Fits any build. | ref=no
3 | Save-or-suck specialist | Stacked [[Spell Focus]] and [[Persistent Spell]] on enchantment or transmutation. Powerful, but one save ends your turn's value. | ref=no
3 | Blaster (evoker) | Intense spells add damage to [[Fireball]] and [[Scorching Ray]]. Fun and reliable early, but control and buffs do more from 7th level on. | ref=no
3 | Ray sniper | Rays and ranged touch spells from far away while invisible and flying. Strong with the Spellslinger's arcane gun; needs a party that holds the line. | ref=no
3 | Shapechanger (melee) | Polymorph spells turn the wizard into a beast or dragon. Works from 7th level with a strong school or Spell Focus (transmutation) plan; before that, you are a d6 class in melee. | ref=no
2 | Necromancer | Undead armies are strong but hard to manage at the table, and need GM buy-in. | ref=no
2 | Weapon gish | A wizard with a weapon needs feats, a prestige class or an archetype to keep up. The Eldritch Knight path is the reliable route. | ref=no
''')
    c.h('A typical combat round')
    c.table(['When', 'What to do'], [
        ['Before the fight', '[[Mage Armor]] (hours), [[False Life]] if necromancy is not an opposition school, [[Overland Flight]] for travel. '
                             'Read the room with [[Detect Magic]] and [[Arcane Sight]].'],
        ['Surprise round', 'One standard action: the biggest control spell you have, or [[Haste]] if the party is in melee range.'],
        ['Round 1', 'Control the battlefield: [[Glitterdust]], [[Web]], [[Stinking Cloud]] or [[Black Tentacles]] on the most foes. If allies will fight, [[Haste]] first.'],
        ['Round 2+', 'Finish the disabled foes with [[Slow]], [[Create Pit]] or a wall; [[Dispel Magic]] the enemy caster\'s buffs. Damage spells only when the fight is already won.'],
        ['Defence', '[[Mirror Image]] and [[Displacement]] before you are targeted; [[Shield]] against archers. Stay 30 ft. or more from melee.'],
        ['Getting out', '[[Dimension Door]], [[Fly]] or [[Greater Invisibility]]. The teleportation school\'s shift needs only a swift action.'],
    ], [0.18, 0.82], small=False)
    c.h('Find your build path')
    c.p('Fifteen ways to play a wizard, each a half to a full page in [[ch:build-paths]] with the race, scores, school, feats, spells, items '
        'and level-by-level picks. Click a name to jump to it.', 'small')
    c.auto('path_index')


def abilities(g):
    c = g.chapter('Ability Scores, Races and Traits', 'Intelligence first; then enough Con and Dex to survive', key='abilities')
    c.bottom('Intelligence sets everything a wizard does. After that, Constitution keeps you alive and Dexterity improves AC, initiative and rays. '
             'A melee or shapechanger wizard still wants Int first: polymorph spells set your physical scores for you.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Intelligence**', 'Save DCs, bonus spells, skill ranks and the highest spell you can cast. Start at 18 after race if you can; raise it at every level-up.'],
        ['4', '**Constitution**', 'Hit points and Fortitude. A d6 caster dies from one bad round, so 14 is the usual minimum.'],
        ['3', '**Dexterity**', 'Initiative, AC, Reflex and ranged touch attacks for rays. 14 is plenty; the ray sniper wants 16.'],
        ['2', '**Wisdom**', 'Will is already your good save; Perception is the only skill that cares. 10 to 12. Under EitR, a shapechanger wants Wis 13 for [[Natural Spell]].'],
        ['1', '**Charisma**', 'No wizard feature uses it. A safe dump stat.'],
        ['1', '**Strength**', 'Carrying capacity, and melee before your polymorph spells come online. A weapon gish wants 14 to 16; everyone else dumps it.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Controller (25-point buy)', '8', '14', '14', '18', '12', '8', 'The sample build\'s array.'],
        ['Controller (20-point buy)', '8', '14', '14', '17', '11', '8', 'Int 17 + 2 racial = 19; first level-up makes it 20.'],
        ['Controller (15-point buy)', '8', '14', '11', '17', '10', '8', 'Leaner hit points; take [[Toughness]] or a toad familiar.'],
        ['Ray sniper (25-point buy)', '8', '16', '14', '17', '11', '8', 'Dex for ranged touch and Stealth.'],
        ['Shapechanger (25-point buy)', '12', '12', '14', '18', '13', '7', 'Wis 13 only if your table uses EitR ([[Natural Spell]]).'],
        ['Weapon gish (25-point buy)', '15', '14', '14', '16', '10', '8', 'Eldritch Knight route; Str drops for a Dex weapon.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.rated('race', '''
5 | Elf | Immune to magic sleep and +2 against enchantment; +2 on caster level checks against spell resistance and on Spellcraft to identify items; +2 Perception. | abilities=+2 Dex, +2 Int, –2 Con; community=Iluzry 5/5 · Professor Q 4/4
5 | Human | A bonus feat at 1st and an extra skill rank every level. Put the +2 in Int. The weapon gish and shapechanger like the extra feat most. | abilities=+2 any; community=Iluzry 5/5 · Professor Q 4/4
5 | Samsaran | Int and Will both rise; +2 on two chosen skills that are always class skills. | abilities=+2 Int, +2 Wis, –2 Con; community=Iluzry 5/5 · Professor Q 4/4
4 | Tiefling | Darkvision 60 ft., cold/electricity/fire resistance 5, darkness once a day. Favored class: +1/2 use of one 3 + Int school power. | abilities=+2 Dex, +2 Int, –2 Cha; community=Iluzry 5/5 · Professor Q 4/4
4 | Sylph | Darkvision 60 ft., electricity resistance 5, feather fall once a day. Favored class strengthens an air or wood elemental school power. Good for the flying sniper. | abilities=+2 Dex, +2 Int, –2 Con; community=Iluzry 5/5 · Professor Q 3/4
4 | Wayang | Small (+1 AC and attack), darkvision 60 ft., +1 DC on shadow subschool spells. | abilities=+2 Dex, +2 Int, –2 Wis; community=Iluzry 5/5 · Professor Q 3/4
4 | Ratfolk | Small, darkvision 60 ft., +2 on Perception and Use Magic Device. Int and Dex at no cost to Con. | abilities=+2 Dex, +2 Int, –2 Str; community=Professor Q 4/4
3 | Half-Elf | Skill Focus at 1st, elven immunities, +2 Perception. Can use human and elf options (official FAQ). Favored class: +1/3 caster level for enchantment durations. | abilities=+2 any; community=Professor Q 3/4
3 | Half-Orc | +2 to any one score and weapon familiarity with greataxes and falchions: a free martial weapon for the weapon gish. Darkvision and ferocity. | abilities=+2 any
3 | Gnome | No Int bonus, but +1 DC on illusion spells and a favored class that adds +1/2 use of a school power. Best as an illusionist. | abilities=+2 Con, +2 Cha, –2 Str
3 | Kitsune | The alternate racial trait that swaps Cha for Int makes it +2 Dex, +2 Int, –2 Str. | abilities=+2 Dex, +2 Cha, –2 Str; community=Professor Q 2/4
2 | Aasimar | Default aasimar has no Int bonus; some heritages change the modifiers (check the race file). | abilities=+2 Wis, +2 Cha; community=Professor Q 3/4
2 | Halfling | No Int. Favored class improves your familiar. | abilities=+2 Dex, +2 Cha, –2 Str
1 | Kobold | Two penalties and no Int. | abilities=+2 Dex, –4 Str, –2 Con; community=Professor Q 1/4
''', extra='abilities')
    c.callout('tip', 'Custom races (25 RP)',
              'The sample builds use a 25 RP custom race at the monstrous power level, as the level-12 standard allows: Advanced ability '
              'scores, Advanced Intelligence twice, Flexible Bonus Feat and Quick Reactions (Improved Initiative). Confirm custom races at any other table '
              '(Ask your GM #1 lists the points to agree).')
    c.h('Traits')
    c.rated('trait', '''
5 | Magical Lineage | One chosen spell counts as 1 level lower for metamagic. Quickened [[Glitterdust]] in a 5th-level slot, persistent in a 3rd. | community=Professor Q 4/4
4 | Reactionary | +2 initiative. Acting first is how a controller wins. | community=Professor Q 4/4
3 | Arcane Temper | +1 concentration and +1 initiative (a trait bonus: does not stack with Reactionary's). |
3 | Focused Mind | +2 concentration checks. Helps when you must cast in melee: the shapechanger and weapon gish want it. |
3 | Pragmatic Activator | Use Intelligence instead of Charisma for Use Magic Device: wands of cure spells become yours. |
3 | Classically Schooled | +1 Spellcraft and it is always a class skill. Useful for crafters. |
2 | Hedge Magician | 5% off magic item creation costs. |
2 | Gifted Adept | +1 caster level with one spell. Pick a level-dependent spell such as [[Scorching Ray]]. | community=Professor Q 2/4
''')
    c.p('Two traits at 1st level, from different categories. Magical Lineage is a magic trait; Reactionary is a combat trait. '
        'Check the category before you pair them.', 'small')


def class_features(g, ref):
    c = g.chapter('Class Features and Capstone', 'd6 · 1/2 BAB · good Will · 2 + Int skills', key='class-features')
    c.table(['Rating', 'Feature', 'Level', 'What it means for a wizard'], [
        ['5', '**Spells**', '1st', 'Prepared arcane casting to 9th level from the sorcerer/wizard list. Your spellbook can hold every spell you find.'],
        ['5', '**Arcane school**', '1st', 'School powers, plus one extra slot per spell level for a spell of your school. Universalists give up the slot for flexibility ([[ch:schools]]).'],
        ['4', '**Arcane bond**', '1st', 'A bonded object (one free spell from your book each day) or a familiar ([[ch:bond]]).'],
        ['4', '**Bonus feats**', '5th, 10th, 15th, 20th', 'A metamagic, item creation or Spell Mastery feat. Most wizards also trade some for arcane discoveries ([[ch:discoveries]]).'],
        ['3', '**Scribe Scroll**', '1st', 'Bonus feat: scrolls of rarely needed spells for half price.'],
        ['3', '**Cantrips**', '1st', 'Unlimited 0-level spells: [[Detect Magic]], [[Prestidigitation]], [[Mage Hand]].'],
        ['3', '**Spellbooks**', '1st', 'All 0-level spells plus three 1st-level spells and one per Int modifier at 1st level; two free spells each level after.'],
    ], [0.08, 0.17, 0.13, 0.62], small=False)
    c.callout('note', 'Opposition schools',
              'A specialist picks two opposition schools: preparing one of their spells takes two slots of that level, and crafting an item that needs one '
              'takes a –4 penalty. Pick schools whose best spells you can live without. Enchantment, necromancy and evocation are the usual picks for a conjurer; '
              'the shapechanger keeps transmutation and conjuration and drops enchantment and illusion.')
    c.h('Level table (wizard 1 to 20, spells per day before bonus spells)')
    c.blocks.append(progression_table(ref, 'Wizard'))
    c.p('Add one school slot per spell level (specialists) and bonus spells from Intelligence. Source: the Wizard class table in the reference files.', 'small')
    c.h('Capstones')
    c.p('The wizard has no class capstone, but Chronicle of Legends lets a wizard take one of the capstones below at 20th level anyway, on top of '
        'the 20th-level school power and bonus feat. A wizard who traded a 20th-level feature away through an archetype can\'t take one.', 'small')
    c.rated('capstone', '''
4 | Well-Prepared | The wizard\'s own capstone: two more cantrips a day, six more 1st- and 2nd-level slots, four more 3rd- and 4th-level slots, two more 5th-level slots and one more 6th-level slot. A deep pool of buffs and utility spells. | lvl=20; db=Wizard; src=Chronicle of Legends
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +8 Int is +4 on every DC and more bonus spells. | lvl=20; db=Wizard; src=Chronicle of Legends
3 | Arch-Familiar | Familiar wizards only: the familiar gains +5 Int and 12 spell levels a day of spell-like abilities from spells you can cast, at your caster level and DCs. | lvl=20; db=Wizard; src=Chronicle of Legends
3 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Wizard; src=Chronicle of Legends
3 | With This Sword | One item (your bonded object is the obvious pick) becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Wizard; src=Chronicle of Legends
2 | Walking Library | 100 spell levels of spells added to your spellbook and +4 insight on Knowledge checks. By 20th most wizards already own the spells they need. | lvl=20; db=Wizard; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. Many tables ban or limit Leadership: ask first. | lvl=20; db=Wizard; src=Chronicle of Legends
''', title='')
    c.h('Late levels')
    c.p('A single-classed wizard gets 9th-level spells at 17th, a 20th-level school power (most schools) or arcane discovery, and the 20th-level bonus feat. '
        'The strongest late picks are [[Opposition Research]] at 9th, [[Time Stutter]] at 10th, and the 9th-level spells themselves '
        '([[Wish]], [[Time Stop]], [[Gate]], [[Foresight]], [[Shapechange]]). Arcane discoveries that need 20th level, such as [[Immortality]], are flavour.')
