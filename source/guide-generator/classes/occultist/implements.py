"""Occultist tome: mental focus (how to invest it) and the implement schools: every school and panoply in occultist-implements,
its resonant power, base focus power, every focus power and sacred implement power, and the spells it adds.

All power texts are from text/class-options.json (occultist-implements, eight schools from Occult Adventures and four panoplies from
Psychic Anthology). Focus powers have no records of their own in builder-ref, so each row links to its school (db=...).
Spell counts per school are worked out from the occultist list in builder-ref at build time."""
from guidegen.dsl import Table

SCHOOLS = ['abjuration', 'conjuration', 'divination', 'enchantment', 'evocation', 'illusion', 'necromancy', 'transmutation']


def mental_focus(g, ask):
    c = g.chapter('Mental Focus and Investing It', 'How the pool works, how resonant powers scale, and how to split focus at each level',
                  key='mental-focus')
    c.bottom('Invest enough in each implement to reach the next step of its resonant power, then spend focus from it freely: the resonant bonus is '
             'set when you invest and does not drop as you spend, as long as at least 1 point stays in the implement. Keep generic focus to a '
             'minimum, because powers paid with it cost double. Put most points in the one or two schools whose powers you use every fight.')
    c.table(['Rule', 'What it means at the table'], [
        ['Pool', 'Occultist level + Int modifier points, refreshed after 8 hours of sleep, then 1 hour to invest them. Unused focus is lost at the next refresh.'],
        ['Investing', 'Split the pool among your implements as you like. An implement with at least 1 point has its school\'s resonant power, which '
                      'works for whoever carries it. Its points also pay for that school\'s focus powers.'],
        ['Resonant bonus', 'Sized by the points you invest at the start of the day. Spending focus does not lower it. When the implement is empty it '
                           'loses the power until you invest again, so leave 1 point in each implement whose resonant power you want all day.'],
        ['Generic focus', 'Points kept in your body. You can spend them through any implement on any focus power you know, but at double cost '
                          '(and double to maintain). An implement that got no focus in the morning gives no resonant power.'],
        ['Lending', 'Give an implement to an ally and the ally gets its resonant power. You then cast that school\'s spells as without an implement '
                    '(concentration DC 20 + spell level, minimum caster level) and can\'t spend its focus until you get it back or refresh.'],
        ['Losing an implement', 'The focus in it is lost for the day. Carry a spare 10 gp [[Occultist\'s implement]] for each school; you can\'t '
                                'invest in it until tomorrow, but it lets you cast.'],
        ['Shift focus (4th)', '1 minute touching both implements: move points from one to another, losing 1. Lowers the source\'s resonant power and '
                              'never raises the target\'s. [[Efficient Focus Shift]] and the [[Refocusing Rod]] remove the loss.'],
        ['Circles (8th+)', 'Magic circles, outside contact and binding circles each cost 1 point (generic or from any implement).'],
    ], [0.18, 0.82], small=False)
    c.h('Resonant power steps')
    c.p('How many points each resonant power needs for each step, from the school texts. "Max" is the cap the text sets by occultist level.', 'small')
    c.table(['School', 'Resonant power', 'Points per step', 'Cap'], [
        ['Abjuration', 'Warding talisman: resistance bonus on saves', '+1 per 2 points', '1 + 1 per 4 levels (+6 at 20th)'],
        ['Conjuration', 'Casting focus: caster level for the duration of round-per-level conjuration spells', '+1 per 2 points', 'Your level'],
        ['Divination', 'Third eye: insight on Perception, then senses', '+1 per 2 points; low-light 3 (3rd), darkvision 6 (5th), see invisibility 9 (7th), blindsense 12 (13th), blindsight 15 (19th)', 'Your level'],
        ['Enchantment', 'Glorious presence: Charisma-based checks', '+1 per 2 points', '1 + 1 per 4 levels'],
        ['Evocation', 'Intense focus: damage per creature with instantaneous damaging evocations and focus powers', '+1 per 2 points', '1 + 1 per 2 levels'],
        ['Illusion', 'Distortion: miss chance (standard action, until you attack)', '5% per point (50% = invisibility)', '5% + 5% per 2 levels'],
        ['Necromancy', 'Necromantic focus: undead you control, –1 undead saves per 4 points', '+2 HD per point', '4 × your level HD'],
        ['Transmutation', 'Physical enhancement: Str, Dex or Con', '+2 per 3 points', '+2, +4 at 6th, +6 at 12th, +8 at 18th'],
    ], [0.13, 0.34, 0.33, 0.2], small=True)
    c.callout('tip', 'The one-point trick',
              'Invest 9 points in a transmutation belt at 12th: +6 Strength for the whole day. Then spend 8 of them on quickness and legacy weapon. '
              'The belt still gives +6 until the last point is gone. The same works for every resonant power: plan the morning for the bonus you '
              'want, and the afternoon for the powers you need, leaving 1 point behind.')
    c.h('A sample focus budget')
    c.p('Pool assumes Int 18 at 1st, +2 race, increases in Int and a headband of vast intelligence (+2 at 6th, +4 at 10th, +6 at 14th): about '
        'level + 5 at 1st rising to level + 9 at 18th. Your numbers will differ; the shape is what matters. The gish knows transmutation and '
        'abjuration (conjuration at 2nd); the summoner knows conjuration and abjuration (transmutation at 2nd).', 'small')
    c.table(['Lvl', 'Pool', 'Gish: transmutation / abjuration / other', 'Summoner: conjuration / abjuration / other'], [
        ['1', '6', '3 (+2 Str) / 2 (+1 saves) / 1 conj. later', '4 (servitors) / 2 (+1 saves) / 0'],
        ['4', '9', '3 (+2 Str) / 4 (+2 saves) / 2 conjuration (flesh mend)', '5 / 4 (+2 saves) / 0'],
        ['6', '12', '6 (+4 Str) / 4 (+2 saves) / 2 conjuration', '6 / 4 / 2 transmutation (quickness)'],
        ['8', '14', '6 (+4 Str) / 6 (+3 saves) / 2', '7 / 6 (+3 saves) / 1, and 1 for a magic circle'],
        ['12', '19', '9 (+6 Str) / 8 (+4 saves) / 2', '9 / 8 (+4 saves) / 2'],
        ['16', '24', '9 (+6 Str) / 10 (+5 saves) / 5', '12 / 10 (+5 saves) / 2'],
        ['18', '27', '12 (+8 Str) / 10 (+5 saves) / 5', '13 / 10 / 4'],
        ['20', '29 (+4 mastery)', '12 (+8 Str) / 12 (+6 saves) / 5, plus 4 mastered', '15 (+4 mastered) / 12 / 2'],
    ], [0.06, 0.12, 0.41, 0.41], small=True)
    c.p('The abjuration bonus is a resistance bonus: it does not stack with a [[Cloak of Resistance]]. Buy the cloak for an ally, or lend the '
        'abjuration implement and wear the cloak yourself.', 'small')


def _spell_counts(ref):
    """{school: [count of 0th, 1st ... 6th-level spells]} on the occultist list in builder-ref."""
    out = {s: [0] * 7 for s in SCHOOLS}
    for lvl, r in ref.class_spells('occultist'):
        s = (r.get('sch') or '').lower()
        if s in out and 0 <= lvl <= 6:
            out[s][lvl] += 1
    return out


def schools(g, ref, ask):
    n = len(ref.options('occultist-implements'))
    counts = _spell_counts(ref)
    c = g.chapter('Implement Schools and Focus Powers', f'All {n} implement schools and panoplies: resonant powers, base focus powers, every '
                  'focus power and the spells each school adds', key='implement-schools')
    c.bottom('Transmutation and conjuration are the strongest schools: physical enhancement, quickness and legacy weapon make a fighter, and '
             'servitor and flesh mend make a summoner and healer. Abjuration (mind barrier, energy shield, unraveling) is the best second school '
             'for anyone. Evocation, illusion and enchantment each carry one build. A school\'s spells matter as much as its powers, because '
             'each school is also one spell of every level.')
    c.p('You learn two schools at 1st and one more at 2nd, 6th, 10th, 14th and 18th. Each school gives its base focus power free; you choose one '
        'more focus power at 1st and one at 3rd and every 2 levels from all the schools you know. Lvl on a focus power is the minimum level its '
        'text names. A school can be picked twice for more spells (and needs two implements then).', 'small')
    rows = []
    impl = {'abjuration': 'Amulet, armor, bell, bracers, brooch, cloak, holy symbol, shield',
            'conjuration': 'Bowl, brazier, compass, figurine, lantern, mirror',
            'divination': 'Book, crystal ball, goggles, Hidden Tarot deck, headband, lenses, planchette',
            'enchantment': 'Censer, crown, helm, musical instrument, necklace',
            'evocation': 'Gloves, rod, staff, wand',
            'illusion': 'Crystal, hat, mask, prism, ring',
            'necromancy': 'Bone, coin, doll, drum, robe, skull',
            'transmutation': 'Belt, boots, sandals, vest, weapon'}
    base = {'abjuration': 'Mind barrier', 'conjuration': 'Servitor', 'divination': 'Sudden insight', 'enchantment': 'Cloud mind',
            'evocation': 'Energy ray', 'illusion': 'Minor figment', 'necromancy': 'Mind fear', 'transmutation': 'Legacy weapon'}
    for s in SCHOOLS:
        k = counts[s]
        rows.append([s.capitalize(), impl[s], base[s], ' / '.join(str(x) for x in k[1:]) + f' (0: {k[0]})'])
    c.table(['School', 'Implements', 'Base power', 'Spells on the list, 1st to 6th'], rows, [0.14, 0.42, 0.16, 0.28],
            title='The eight schools at a glance (spell counts from the reference files)')
    c.rated('implement', f'''
5 | Transmutation | +2 to +8 Strength, Dexterity or Constitution all day, legacy weapon, quickness (haste plus +2 AC on a touch), size alteration and mind over gravity. Spells: [[Enlarge Person]], [[Haste]], [[Fly]], [[Slow]], [[Overland Flight]], [[Disintegrate]]. The gish\'s school. | db=Transmutation Implements
5 | Conjuration | Servitor (summon monster I to VII for 1 point), flesh mend healing, side step teleport, psychic fog. Spells: [[Cure Light Wounds]] to [[Heal]], [[Glitterdust]], [[Dimension Door]], [[Teleport]], [[Wall of Stone]]. | db=Conjuration Implements
4 | Abjuration | A resistance bonus on saves all day, mind barrier, energy shield, unraveling (dispel by touch) and globe of negation. Spells: [[Shield]], [[Dispel Magic]], [[Freedom of Movement]], [[Stoneskin]], [[Spell Resistance]], [[Antimagic Field]]. The best second school. | db=Abjuration Implements
4 | Evocation | Energy ray, energy blast (a 2-point fireball that scales to 12d6), shape mastery and walls. Spells: [[Fireball]], [[Lightning Bolt]], [[Wall of Fire]], [[Cone of Cold]], [[Wall of Force]], [[Chain Lightning]]. | db=Evocation Implements
4 | Illusion | Distortion (concealment up to invisibility), unseen (invisibility on you or an ally), shadow beast summons from 9th, color beam. Spells: [[Invisibility]], [[Mirror Image]], [[Displacement]], [[Invisibility, Greater|greater invisibility]], [[Mislead]]. | db=Illusion Implements
4 | Enchantment | Binding pattern (paralysis), mind slumber, mental discord and cloud mind. Spells: [[Sleep]], [[Charm Person]], [[Hold Person]] (3rd), [[Confusion]] (4th), [[Dominate Person]] (5th), each a level later than a wizard\'s. | db=Enchantment Implements
4 | Trappings of the Warrior | Panoply (shield and weapon). Martial skill raises your BAB by 1 per 4 points invested, up to your level: full BAB and extra attacks for a gish. Warrior\'s resilience, counterstrike, shield ally. No spells of its own. | db=Trappings of the Warrior; ask={ask["panoply"]}
4 | Mage's Paraphernalia | Panoply (crystal ball, robe, wand). Metamagic master applies metamagic with no higher slot and no longer casting time for focus; arcane inspiration prepares sorcerer/wizard divination, evocation and necromancy spells from a spellbook. | db=Mage's Paraphernalia; ask={ask["panoply"]}
3 | Divination | Third eye: Perception, darkvision, see invisibility, blindsense. Danger sight (immediate AC or save bonus), sudden insight, mind eye. Spells: [[See Invisibility]], [[Arcane Sight]], [[Scrying]], [[True Seeing]], [[Find the Path]]. A utility pick. | db=Divination Implements
3 | Necromancy | Spirit shroud temporary hit points, necromantic servant, pain wave, flesh rot, mind fear. Spells: [[False Life]], [[Animate Dead]], [[Fear]], [[Death Ward]], [[Harm]]. | db=Necromancy Implements
2 | Saint's Holy Regalia | Panoply (censer and holy symbol). More healing on cure spells, restoring touch for ability damage, guardian aura and martyr\'s benediction. | db=Saint's Holy Regalia; ask={ask["panoply"]}
2 | Performer's Accoutrements | Panoply (mask and musical instrument). Bluff, Disguise and Perform, a false persona against divinations, puppet master suggestions. A spy\'s tool. | db=Performer's Accoutrements; ask={ask["panoply"]}
''', title='Schools and panoplies, rated', sort=True)

    c.h('Abjuration')
    c.p(f'Spells from this school ({sum(counts["abjuration"][1:])} on the list): [[Shield]] and [[Abjuring Step]] at 1st, [[Resist Energy]] at 2nd, '
        '[[Dispel Magic]] and [[Protection from Energy]] at 3rd, [[Freedom of Movement]], [[Stoneskin]] and [[Dimensional Anchor]] at 4th, '
        '[[Spell Resistance]] and [[Dispel Magic, Greater|greater dispel magic]] at 5th, [[Antimagic Field]] and [[Repulsion]] at 6th.', 'small')
    c.rated('focus', f'''
4 | Mind Barrier | Base power. Swift action, 1 point: absorbs 2 damage per level until the start of your next turn. As an immediate action it costs 2 points. Cheap, strong armor against one big round. | db=Abjuration Implements
4 | Energy Shield | Swift action, 1 point: absorbs 5 acid, cold, electricity or fire damage per level for 1 minute (as protection from energy). Immediate for 2 points. Doesn\'t stack with protection or resist energy. | db=Abjuration Implements; lvl=3
4 | Unraveling | Standard action, 1 point: a targeted dispel magic on an adjacent effect, +5 against psychic magic, automatic on effects targeting an object you hold. Dispel for 1 point all day. | db=Abjuration Implements; lvl=5
4 | Globe of Negation | Standard action, 3 points: a 10-ft. stationary globe that cancels spells of any level cast into it, up to your level in spell levels, for rounds equal to your level. | db=Abjuration Implements; lvl=11
3 | Warding Talisman | Resonant power: +1 resistance bonus on saves per 2 points (max 1 + 1 per 4 levels). Doesn\'t stack with a cloak of resistance: lend one or the other. | db=Abjuration Implements
3 | Aegis | Standard action, 1 point: armor or shield enhancement +1 (+1 per 6 levels, max +4), or armor special abilities of that value, for 1 minute. Total enhancement +5. | db=Abjuration Implements; ask={ask["legacy"]}
3 | Planar Ward | Standard action, 2 points: creatures not native to your plane take –4 to hit you and you get +4 on saves against their abilities, for 1 minute. Strong against summons and outsiders. | db=Abjuration Implements
2 | Loci Sentry | Standard action, 1 point: a ward up to 10 ft. + 5 ft. per level that dazes the first intruder for 1 round (Will) and alerts you. Lasts 1 hour a level. A camp alarm. | db=Abjuration Implements
2 | Grandmother's Ward | Sacred implement (a brooch; deity Hidden Fate Goddess; opposition school necromancy). 3 points: a 5-ft. ward around you that burns undead (1d4 + 1d4 per 2 levels) for 1 round a level. | db=Abjuration Implements; ask={ask["deity"]}
''', sort=True)

    c.h('Conjuration')
    c.p(f'Spells from this school ({sum(counts["conjuration"][1:])} on the list): [[Cure Light Wounds]], [[Mage Armor]] and [[Mount]] at 1st, '
        '[[Glitterdust]] and [[Cure Moderate Wounds]] at 2nd, [[Cure Serious Wounds]] and [[Phantom Steed]] at 3rd, [[Dimension Door]] and '
        '[[Cure Critical Wounds]] at 4th, [[Teleport]], [[Wall of Stone]] and [[Planar Binding, Lesser|lesser planar binding]] at 5th, [[Heal]], '
        '[[Planar Binding]] and [[Wall of Iron]] at 6th. No summon monster spells: servitor is your summon.', 'small')
    c.rated('focus', f'''
5 | Servitor | Base power. Standard action, 1 point: one creature as summon monster I, for 1 minute; the spell level rises at 4th and every 3 levels (VII at 19th). 1 more point (free action) adds a minute. One servitor at a time. A cheap, reliable summon all day. | db=Conjuration Implements; ask={ask["summon"]}
4 | Flesh Mend | Standard action, 1 point: touch heals 1d8 + your level, +1d8 per 4 levels beyond 3rd (5d8 + 19 at 19th). Better than a wand at every level. | db=Conjuration Implements; lvl=3
4 | Side Step | 1 point as part of a move action: teleport to a square you can see within 10 ft. per level, using 5 ft. of movement, with no attacks of opportunity. Escape, flank or cross a chasm. | db=Conjuration Implements; lvl=7
4 | Amber Prison | Sacred implement (a bowl; deity Hidden Hell Prince; opposition school transmutation). 3 points: a creature within 40 ft. is paralyzed and unconscious in amber for 1 minute a level (Reflex negates); the prison has 20 hp. Once per creature per day. | db=Conjuration Implements; ask={ask["deity"]}
3 | Psychic Fog | Standard action, 1 point: fog cloud that wind can\'t disperse, 1 minute a level. From 7th, 1 more point makes it solid fog for rounds a level that doesn\'t slow psychic casters. | db=Conjuration Implements; lvl=3
3 | Mind Steed | Standard action, 1 point: a Medium or Large spectral horse (as mount) for 10 minutes a level, +20 ft. speed from 5th, and fly 60 ft. for 1 more point from 9th. | db=Conjuration Implements
3 | Purge Corruption | Standard action, 1 point, touch with the implement: neutralize poison or remove disease at your level. | db=Conjuration Implements; lvl=5
2 | Casting Focus | Resonant power: +1 caster level per 2 points, for duration only, on conjuration spells measured in rounds per level. Few of your conjurations are; servitor lasts minutes. | db=Conjuration Implements
1 | Conjure Implement | 1 point: a masterwork implement of a school you know for 10 minutes a level. It can cast but can\'t hold focus. Carry a spare 10 gp implement instead. | db=Conjuration Implements
''', sort=True)

    c.h('Divination')
    c.p(f'Spells from this school ({sum(counts["divination"][1:])} on the list): [[Anticipate Peril]] and [[Identify]] at 1st, [[See Invisibility]], '
        '[[Augury]] and [[Locate Object]] at 2nd, [[Arcane Sight]], [[Clairaudience/Clairvoyance]] and [[Locate Weakness]] at 3rd, [[Scrying]] '
        'and [[Arcane Eye]] at 4th, [[True Seeing]] and [[Commune]] at 5th, [[Find the Path]] and [[Legend Lore]] at 6th.', 'small')
    c.rated('focus', f'''
4 | Third Eye | Resonant power: +1 insight on Perception per 2 points (max your level), low-light vision at 3 points (3rd), darkvision 60 ft. at 6 (5th), see invisibility at 9 (7th), blindsense 60 ft. at 12 (13th), blindsight 30 ft. at 15 (19th). Senses for the whole party\'s scout. | db=Divination Implements
4 | Danger Sight | Immediate action, 1 point, when attacked or forced to save: +1/2 level insight to AC or that save. A cheap answer to the big hit or the save-or-die. | db=Divination Implements; lvl=3
3 | Sudden Insight | Base power. Swift action, 1 point: before one ability check, attack roll or skill check this turn, add +1/2 level (min +1). A sure hit or a sure Use Magic Device. | db=Divination Implements
3 | Mind Eye | Standard action, 1 point: an invisible Fine sensor that flies 60 ft. up to 1 mile, sees with your senses, for 1 minute a level (concentrate to direct). A cheap arcane eye. | db=Divination Implements; lvl=5
2 | Future Gaze | Standard action, 1 point: augury at your level. | db=Divination Implements
2 | Watchful Eye | Standard action, 1 point: an invisible sensor on a 5-ft. square within 30 ft. sends you an image of whoever enters, for 10 minutes a level. More points widen it. | db=Divination Implements
2 | Object Seer | Full-round action, 1 point: ask one question tied to an object you hold (as commune). Investigation only. | db=Divination Implements; lvl=7
1 | Powerful Connection | 1 point: double the scrying penalty from a possession or body part, or +2 DC on another divination with one. Narrow. | db=Divination Implements
''', sort=True)

    c.h('Enchantment')
    c.p(f'Spells from this school ({sum(counts["enchantment"][1:])} on the list): [[Sleep]], [[Charm Person]] and [[Command]] at 1st, '
        '[[Daze Monster]] and [[Calm Emotions]] at 2nd, [[Hold Person]], [[Suggestion]] and [[Deep Slumber]] at 3rd, [[Confusion]], '
        '[[Hold Monster]] and [[Charm Monster]] at 4th, [[Dominate Person]] and [[Mind Fog]] at 5th, [[Charm Monster, Mass|mass charm monster]] '
        'and [[Antipathy]] at 6th. Most sit a level higher than on the wizard list.', 'small')
    c.rated('focus', f'''
5 | Binding Pattern | Standard action, 1 point, 30 ft.: a living creature is paralyzed for 1 round per 2 levels (Will negates); it saves again at the end of each turn, and if it succeeds it is staggered for the rest. Hold monster for 1 point. | db=Enchantment Implements; lvl=7
4 | Mind Slumber | Standard action, 1 point, 30 ft.: a living creature falls asleep for rounds equal to your level or until damaged (Will negates, save again each turn, immune 24 hours). It drops what it holds. | db=Enchantment Implements; lvl=3
4 | Mental Discord | Standard action, 1 point, 30 ft.: no concentrating on spells, a concentration check (DC 15 + double the level) to cast, and –2 on Will saves, for 1 round a level (Will negates). Shuts down casters. | db=Enchantment Implements
3 | Cloud Mind | Base power. Standard action, 1 point, 30 ft.: dazed for 1 round if its HD are no more than your level, else staggered (Will negates). Immune for a day either way. | db=Enchantment Implements
3 | Inspired Assault | Standard action, 1 point, touch: +1 morale on attack rolls (+1 per 6 levels, max +4) and on saves against fear, for 1 minute. | db=Enchantment Implements
3 | Obey | Standard action, 1 point, 30 ft.: command on a living creature that understands you; –2 on the save if it shares your type. | db=Enchantment Implements
2 | Glorious Presence | Resonant power: +1 competence on Charisma-based skills and checks per 2 points (max 1 + 1 per 4 levels). For a face or a Use Magic Device user. | db=Enchantment Implements
2 | Forced Alliance | Standard action, 1 point (2 if another creature type): the creature treats you (not your allies) as an ally for 1 round a level (Will negates). | db=Enchantment Implements; lvl=5
2 | Forgotten | Sacred implement (a necklace; deity Hidden Dead God; opposition school illusion). 3 points: modify memory to erase the last 5 minutes of contact with you. | db=Enchantment Implements; ask={ask["deity"]}
''', sort=True)

    c.h('Evocation')
    c.p(f'Spells from this school ({sum(counts["evocation"][1:])} on the list): [[Burning Hands]] and [[Shocking Grasp]] at 1st, [[Flaming Sphere]], '
        '[[Shatter]] and [[Darkness]] at 2nd, [[Fireball]], [[Lightning Bolt]], [[Daylight]] and [[Tiny Hut]] at 3rd, [[Wall of Fire]], [[Ice Storm]] '
        'and [[Resilient Sphere]] at 4th, [[Cone of Cold]] and [[Wall of Force]] at 5th, [[Chain Lightning]], [[Blade Barrier]] and [[Contingency]] at 6th.', 'small')
    c.rated('focus', f'''
5 | Energy Blast | Standard action (provokes), 2 points: a 20-ft.-radius burst within 100 ft., 5d6 energy +1d6 per 2 levels beyond 5th (12d6 at 19th), Reflex half. A fireball you can cast many times a day. | db=Evocation Implements; lvl=5
4 | Energy Ray | Base power. Standard action (provokes), 1 point: ranged touch within 30 ft., 1d6 energy +1d6 per 2 levels beyond 1st (10d6 at 19th), type chosen each time. | db=Evocation Implements
3 | Intense Focus | Resonant power: +1 damage per 2 points to each creature, on instantaneous damaging evocation spells and focus powers (max 1 + 1 per 2 levels). Good with energy blast. | db=Evocation Implements
3 | Shape Mastery | When you cast an area evocation spell, spend up to your Int modifier in points to leave that many squares out. Fireball next to your allies. | db=Evocation Implements
3 | Energy Ward | Standard action, 1 point: resistance 10 to one energy (15 at 13th, 20 at 19th) and 1d6 of it to anyone hitting you with a non-reach melee attack, 1 round a level. | db=Evocation Implements; lvl=7
3 | Light Matrix | Standard action, 1 point: a light orb for an hour a level; from 5th it can make a melee touch attack within 30 ft. to blind for 1d4 rounds (Fort negates), which ends it. | db=Evocation Implements
3 | Wall of Power | Standard action, 1 point: a wall 5 ft. long per level that deals 2d6 + level energy to anyone passing through, for 1 round a level. | db=Evocation Implements; lvl=9
2 | Radiance | Standard action, 1 point: a weapon sheds light for 1 minute a level; on a critical hit the foe is outlined (no concealment, no invisibility, +2 to hit it) for 1d4 rounds. | db=Evocation Implements
2 | Footsteps of the Rough Beast | Sacred implement (a figurine; deity Hidden World-Eater; opposition school abjuration). Move action, 1 point: difficult terrain around you that grows while you concentrate. | db=Evocation Implements; ask={ask["deity"]}
''', sort=True)

    c.h('Illusion')
    c.p(f'Spells from this school ({sum(counts["illusion"][1:])} on the list): [[Silent Image]], [[Disguise Self]] and [[Vanish]] at 1st, '
        '[[Invisibility]], [[Mirror Image]] and [[Blur]] at 2nd, [[Displacement]], [[Major Image]] and [[Invisibility Sphere]] at 3rd, '
        '[[Invisibility, Greater|greater invisibility]] and [[Illusory Wall]] at 4th, [[Mislead]], [[Persistent Image]] and [[Seeming]] at 5th, '
        '[[Project Image]] and [[Permanent Image]] at 6th.', 'small')
    c.rated('focus', f'''
4 | Unseen | Standard action, 1 point: invisibility on you for 1 minute a level (2 points on an adjacent ally). When the invisible creature attacks, 1 more point (if it is within 30 ft.) keeps it invisible. Near greater invisibility for a rogue ally. | db=Illusion Implements; lvl=3
4 | Shadow Beast | Standard action, 1 point: shadow conjuration that copies summon monster up to V, rising 1 level per 2 levels beyond 9th (IX at 17th), for 1 round a level. Disbelievers take 50% damage. | db=Illusion Implements; lvl=9; ask={ask["summon"]}
3 | Distortion | Resonant power: the bearer takes a standard action to gain 5% miss chance per point (max 5% + 5% per 2 levels) until it attacks; at 50% it gains invisibility. Lend it to a caster who stays back. | db=Illusion Implements
3 | Color Beam | Standard action, 1 point: ranged touch within 30 ft. blinds for 1 round if its HD are no more than your level, else dazzles (Will negates). Immune for a day. | db=Illusion Implements
3 | Psychic Mirage | Sacred implement (a mask; deity Hidden Secrets God; opposition school conjuration). 1 point: invisible to one creature within 30 ft. for 1 minute a level, and 1 more point reads its surface thoughts. | db=Illusion Implements; ask={ask["deity"]}
2 | Minor Figment | Base power. Standard action, 1 point: ghost sound or minor image for rounds a level (minutes from 7th, with one triggered change). | db=Illusion Implements
2 | Cloak Image | Standard action, 1 point: disguise self for 1 minute a level; another creature type for 2 points from 5th; on a willing ally for 1 more point from 7th. | db=Illusion Implements
2 | Mirage | Standard action, 1 point: change the look of one 5-ft. cube per level (hide a door, fake a pit), as major image; interacting allows a Will save. | db=Illusion Implements; lvl=5
2 | Masquerade | Standard action, 1 point: look like a creature you touch (touch attack if unfriendly, no save), +level + 10 on Disguise to look like it, 10 minutes a level. | db=Illusion Implements; lvl=7
''', sort=True)

    c.h('Necromancy')
    c.p(f'Spells from this school ({sum(counts["necromancy"][1:])} on the list): [[Cause Fear]] and [[Inflict Light Wounds]] at 1st, [[False Life]], '
        '[[Spectral Hand]] and [[Animate Dead, Lesser|lesser animate dead]] at 2nd, [[Animate Dead]], [[Bestow Curse]] and [[Gentle Repose]] at 3rd, '
        '[[Fear]], [[Death Ward]] and [[Possession]] at 4th, [[Suffocation]] and [[Curse, Major|major curse]] at 5th, [[Harm]] and [[Symbol of Death]] at 6th.', 'small')
    c.rated('focus', f'''
4 | Spirit Shroud | Standard action, 1 point: 1d6 + level temporary hit points for 1 minute a level; from 4th a resistance bonus on saves against death, fear, negative levels and negative energy. | db=Necromancy Implements; lvl=3
4 | Necromantic Servant | Standard action, 1 point: a human skeleton or zombie with half your maximum hit points, your BAB and +1/2 level damage, for 10 minutes a level. From 5th, 1 point (immediate) brings it back to full when destroyed; templates at 9th, it splits at 13th, a teamwork feat at 17th. | db=Necromancy Implements; ask={ask["evil"]}
4 | Pain Wave | Standard action, 1 point: every living creature in a 20-ft. burst within 100 ft. is sickened for 1 round a level (Will: 1 round). Your allies too, so place it well. | db=Necromancy Implements; lvl=7
3 | Mind Fear | Base power. Standard action, 1 point, 30 ft.: frightened for 1d4 rounds if its HD are no more than yours, else shaken (Will negates). Fear also stops emotion-component spells. | db=Necromancy Implements
3 | Flesh Rot | Standard action, 1 point, melee touch: 1d8 + level, +1d8 per 4 levels beyond 3rd (5d8). A miss wastes the point. | db=Necromancy Implements; lvl=3
3 | Necromantic Focus | Resonant power: +2 HD of undead controlled per point (max 4 × level), as many more HD when you create undead with a spell, and undead take –1 on saves against your spells per 4 points. | db=Necromancy Implements; ask={ask["evil"]}
2 | Psychic Curse | Standard action, 1 point, 30 ft.: memory lapse, mental block (one action needs a Will save) or pain confusion, for 1 day a level (Will negates). | db=Necromancy Implements; lvl=5
2 | Soulbound Puppet | Full-round action, 1 point: a bone, skull or doll becomes a familiar-like construct (your level as wizard level) for 10 minutes a level. | db=Necromancy Implements
2 | Wake | Sacred implement (a coin; deity Hidden Undeath Goddess; opposition school evocation). 1 point: +level on Diplomacy and Intimidate against one creature for 1 minute, or dazzled 1 round a level in combat. | db=Necromancy Implements; ask={ask["deity"]}
''', sort=True)

    c.h('Transmutation')
    c.p(f'Spells from this school ({sum(counts["transmutation"][1:])} on the list, the biggest): [[Enlarge Person]], [[Magic Weapon]] and '
        '[[Feather Fall]] at 1st, [[Spider Climb]], [[Levitate]] and [[Knock]] at 2nd, [[Haste]], [[Fly]], [[Slow]] and [[Magic Weapon, Greater|'
        'greater magic weapon]] at 3rd, [[Air Walk]] at 4th, [[Overland Flight]] and [[Telekinesis]] at 5th, [[Disintegrate]], [[Transformation]] '
        'and [[Statue]] at 6th.', 'small')
    c.rated('focus', f'''
5 | Physical Enhancement | Resonant power: +2 enhancement to Str, Dex or Con per 3 points (max +2, +4 at 6th, +6 at 12th, +8 at 18th). A free belt of physical might, all day. | db=Transmutation Implements
5 | Quickness | Standard action, 1 point, you or a willing creature you touch: haste with +2 AC and Reflex, for 1 round a level. The best buff in the class. | db=Transmutation Implements; lvl=5
4 | Legacy Weapon | Base power. Standard action, 1 point, touch a weapon: enhancement +1 (+1 per 6 levels, max +4) or weapon special abilities of that value, for 1 minute. Total +5. A standard action each fight is the cost. | db=Transmutation Implements; ask={ask["legacy"]}
4 | Mind Over Gravity | Standard action, 1 point: fly 60 ft. with perfect maneuverability for 1 minute a level. | db=Transmutation Implements; lvl=7
4 | Size Alteration | Standard action, 1 point, touch: enlarge or reduce any creature one step (any type) for 1 round a level; a hostile one gets a touch attack and a Fortitude save. | db=Transmutation Implements
3 | Philosopher's Touch | Standard action, 1 point: a weapon counts as cold iron or silver against DR for 1 minute a level; one more weapon at 4th and every 4 levels; adamantine (DR only) from 11th. | db=Transmutation Implements
3 | Sudden Speed | Swift action, 1 point: +30 ft. land speed for 1 minute. | db=Transmutation Implements
3 | Telekinetic Mastery | Standard action, 1 point: telekinesis without concentration for 1 round a level, each use a standard action (bull rush, disarm, hurl objects). | db=Transmutation Implements; lvl=9
1 | Parity | Sacred implement (a vest; deity Hidden Magic God; opposition school divination). 1 point: split an enhancement bonus between two linked abilities. Rarely worth a school\'s opposition penalty. | db=Transmutation Implements; ask={ask["deity"]}
''', sort=True)

    c.h('Panoplies')
    c.p(f'A panoply ties two or three implements of different schools together. Its resonant power works once all its implements hold focus, '
        f'and its base focus power and focus powers join your list. A panoply adds no spells. The general rules for learning one are not in the '
        f'reference files (Ask Your GM #{ask["panoply"]}); the [[Panoply Savant]] text treats it as learned in place of a school.', 'small')
    c.rated('focus', f'''
5 | Martial Skill | Trappings of the Warrior resonant power: with the panoply\'s weapon, BAB +1 per 4 points in the shield and weapon (max your level), with extra iterative attacks, up to your occultist level (the text\'s own example gives BAB +11 at 12th with 12 points). | db=Trappings of the Warrior; ask={ask["panoply"]}
5 | Metamagic Master | Mage\'s Paraphernalia, free action while casting: spend focus equal to a metamagic feat\'s level increase (min 1) to apply it with no higher slot and no longer casting time. Quicken for 4 points. | db=Mage's Paraphernalia; ask={ask["panoply"]}
4 | Warrior's Resilience | Trappings of the Warrior, immediate action: stay at 0 hp when you would drop below, for 1 point per 5 damage below 0. Not against death effects. | db=Trappings of the Warrior; ask={ask["panoply"]}
4 | Arcane Inspiration | Mage\'s Paraphernalia base power. 15 minutes with a spellbook and focus equal to the slot level: prepare one sorcerer/wizard divination, evocation or necromancy spell from it in an unused slot, cast once as a psychic spell. | db=Mage's Paraphernalia; ask={ask["panoply"]}
3 | Counterstrike | Trappings of the Warrior, immediate action, 1 point, when a threatened creature hits you in melee: an attack of opportunity at your highest BAB with +1/3 level damage. | db=Trappings of the Warrior; ask={ask["panoply"]}
3 | Shield Ally | Trappings of the Warrior, immediate action, 2 points: an attack or spell aimed at an adjacent ally targets you instead. | db=Trappings of the Warrior; ask={ask["panoply"]}
3 | Combat Trick | Trappings of the Warrior base power. Move action, 3 points: one combat feat you qualify for, for 1 minute. | db=Trappings of the Warrior; ask={ask["panoply"]}
3 | Metamagic Knowledge | Mage\'s Paraphernalia, standard action, 3 points: a metamagic feat you qualify for until you refresh. Pairs with metamagic master. | db=Mage's Paraphernalia; ask={ask["panoply"]}
3 | Spell Power | Mage\'s Paraphernalia, free action, 2 points: +2 caster level on a spell; 1 more point for +1 more at 12th and 18th. | db=Mage's Paraphernalia; ask={ask["panoply"]}
3 | False Persona | Performer\'s Accoutrements base power. 1 minute, 2 points: a false identity that every divination reads instead of you, for 24 hours. | db=Performer's Accoutrements; ask={ask["panoply"]}
3 | False Confidence | Performer\'s Accoutrements, 1 point: +2 morale on checks, attacks and saves for 10 minutes, which you can later shatter (move action) into a –2 penalty (Will negates). | db=Performer's Accoutrements; ask={ask["panoply"]}
3 | Puppet Master | Performer\'s Accoutrements, 2 points: suggestion at your level, and the target can forget it happened. | db=Performer's Accoutrements; ask={ask["panoply"]}
3 | Guardian Aura | Saint\'s Holy Regalia, full-round action, 3 points: you and allies within 20 ft. get +1/4 level sacred AC for 1 minute, but your speed is 10 ft. | db=Saint's Holy Regalia; ask={ask["panoply"]}
3 | Restoring Touch | Saint\'s Holy Regalia base power, 2 points: cure 1 point of ability damage per 3 levels; drain for 1 more point from 10th. | db=Saint's Holy Regalia; ask={ask["panoply"]}
2 | Scholarly Knowledge | Mage\'s Paraphernalia resonant power: +1 on Knowledge per 4 points (max 1/2 level), trained in all Knowledges, and augury from 5th. | db=Mage's Paraphernalia; ask={ask["panoply"]}
2 | Actor's Skill | Performer\'s Accoutrements resonant power: +1 Bluff, Disguise, Perform and saves against divination per 3 points (max 1/2 level). | db=Performer's Accoutrements; ask={ask["panoply"]}
2 | Hypnotic Gaze | Performer\'s Accoutrements, 1 point: fascinate one creature that sees you while you maintain it (move action), with a growing Will penalty. | db=Performer's Accoutrements; ask={ask["panoply"]}
2 | Font of Healing | Saint\'s Holy Regalia resonant power: +1 hp per 3 points on cure spells (max 1/2 level). | db=Saint's Holy Regalia; ask={ask["panoply"]}
2 | Martyr's Benediction | Saint\'s Holy Regalia, immediate action, 1 point, when you would drop or die: allies within 30 ft. heal 1d8 + level and reroll fear saves. | db=Saint's Holy Regalia; ask={ask["panoply"]}
2 | Rebuke Anathema | Saint\'s Holy Regalia, 2 points: a creature far enough from your and your deity\'s alignment can\'t move toward you for rounds equal to your level (Will negates). | db=Saint's Holy Regalia; ask={ask["deity"]}
''', title='Panoply powers', sort=True)
    c.h('Best school pairs at 1st level')
    c.table(['Pair', 'Who it is for', 'Why'], [
        ['Transmutation + abjuration', 'Weapon gish, tank', '+2 Str and +1 saves from the start, legacy weapon and mind barrier; quickness at 5th, energy shield at 3rd.'],
        ['Conjuration + abjuration', 'Summoner, healer', 'Servitor every fight, flesh mend from 3rd, [[Mage Armor]] and [[Shield]] for a back-line caster.'],
        ['Transmutation + conjuration', 'Gish and healer', 'The two best schools; healing and haste for the party.'],
        ['Evocation + abjuration', 'Blaster', 'Energy ray at 1st, energy blast at 5th, and defenses to survive at range.'],
        ['Enchantment + illusion', 'Controller', 'Mind slumber, binding pattern, unseen and [[Mirror Image]]; [[Sleep]] at 1st.'],
        ['Necromancy + conjuration', 'Necromancer', 'Necromantic servant and spirit shroud, with healing and a servitor.'],
        ['Divination + transmutation', 'Scout, skill monkey', 'Third eye senses and sudden insight on top of a Str or Dex fighter.'],
    ], [0.27, 0.2, 0.53], small=False)
