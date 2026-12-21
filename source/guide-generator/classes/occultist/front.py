"""Occultist tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Race scores are from the race records in builder-ref; favored class bonuses are the occultist entries in the class text
(text/classes.json). Every array below was checked against the 25-point costs used by guidegen/checks.py.
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'An occultist is a six-level spontaneous psychic caster who casts from Intelligence, fights with martial weapons in medium armor and a '
        'shield, and runs on mental focus: a daily pool (occultist level + Int modifier) that you invest in your implements each morning. Every '
        'point you put in an implement turns on that school\'s resonant power for the day, and the same points pay for focus powers: summoned '
        'servitors, energy rays, mind barriers, legacy weapons, haste on a touch. Your spells come from the schools you know, one spell of each '
        'level per school. This tome is meant to be the one book you need to build any occultist: every class feature and capstone, a full '
        'chapter on investing mental focus, all eight implement schools and four panoplies with every focus power and resonant power rated, every '
        'archetype, rated spells from 0 to 6th sorted by school, a chapter on playing the class, feats by role, multiclassing and prestige classes, '
        'gear and fourteen Build Paths, from the legacy-weapon warrior and the servitor summoner to the evoker, the necromancer, the warded tank, '
        'the battle host and the tome eater.',
        'is the earliest occultist level at which a single-classed occultist can take or use the option; for spells, the level at which an occultist '
        'can cast that spell level (1st at 1st, 2nd at 4th, 3rd at 7th, 4th at 10th, 5th at 13th, 6th at 16th). For a focus power, it is the '
        'minimum level its text names.')


def glance(g):
    c = g.chapter('The Occultist at a Glance', 'Who should play one, how mental focus works, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d8', '3/4', 'Fort, Will', '4 + Int', 'Spontaneous psychic, 0 to 6th', 'Intelligence']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'A flexible half-caster. Pick your schools and you are a gish, a summoner, a blaster, a healer, a debuffer or a tank, and you can '
                     'change roles a little each day by moving mental focus. Best as a second-string fighter or support caster that never runs dry.'],
        ['**Chassis**', 'd8 Hit Die, 3/4 BAB, good Fortitude and Will, 4 + Int skills. All simple and martial weapons, light and medium armor and '
                        'shields (not tower shields). The best proficiencies of any six-level psychic caster.'],
        ['**Key abilities**', 'Intelligence runs spells, DCs, bonus spells, mental focus and focus power DCs. Then Strength or Dexterity for weapons, '
                              'and Constitution.'],
        ['**Strengths**', 'Resonant powers are free all-day buffs (saves, AC, ability scores, concealment). Focus powers are spell-like abilities on '
                          'a big daily pool. Use Magic Device gets +1/2 level, so wands and scrolls cover the spells you don\'t know.'],
        ['**Weaknesses**', 'Few spells known (one per school per level), all tied to implements you must carry. Mental focus is spread thin: every point '
                           'spent on a power can be a point not in a resonant power. Slow, fiddly mornings, and many powers cost a standard action.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What an occultist does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
4 | Weapon gish | Transmutation's physical enhancement (+2 to +8 Strength), legacy weapon, quickness (haste on a touch) and martial weapons in medium armor. [[Enlarge Person]] and [[Haste]] on your own list. | ref=no
4 | Summoner | Conjuration's servitor is summon monster I to VII as a 1-point spell-like ability lasting a minute, and the casting focus resonant power stretches it. Illusion's shadow beast adds shadow summons later. | ref=no
4 | Support and healer | Flesh mend heals 1d8 + level a point, quickness hastes an ally, inspired assault and the resonant powers buff the party all day. [[Cure Light Wounds]] to [[Heal]] are on the conjuration list. | ref=no
3 | Blaster | Energy ray (1d6 per 2 levels, 1 point) and energy blast (5d6 to 12d6, 2 points), plus [[Fireball]], [[Lightning Bolt]] and [[Cone of Cold]] from the evocation list. Good, not great. | ref=no
3 | Tank | Abjuration's warding talisman, mind barrier, aegis and medium armor and a shield. The Battle Host adds heavy armor and bonus combat feats. | ref=no
3 | Controller | Cloud mind, mind slumber and binding pattern on one target, and [[Hold Person]], [[Confusion]] and [[Dominate Person]] a level or two later than a full caster. | ref=no
3 | Scout and investigator | Object reading, aura sight, outside contact, divination's third eye (darkvision, see invisibility, blindsense) and mind eye. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Sleep 8 hours, refresh mental focus, then spend 1 hour investing it in your implements (see [[ch:mental-focus]]). Leave a few '
                    'points as generic focus only if you want flexibility; generic focus costs double.'],
        ['Before a fight', 'Hand out implements whose resonant power helps an ally (a cloak for saves, a belt for the fighter\'s Strength) or keep them '
                           'yourself. Pre-cast long buffs.'],
        ['Round 1', 'A focus power or spell that changes the fight: a servitor, quickness on the fighter, energy blast, mind slumber on the biggest foe.'],
        ['Round 2+', 'Fight with your weapon, rays or spells. Swift-action powers (mind barrier, sudden insight, sudden speed) fill the gaps. '
                     'Immediate-action defenses (mind barrier at 2 points, danger sight) save you from the big hit.'],
        ['After the fight', 'Flesh mend or a wand of [[Cure Light Wounds]] (with magic item skill). Shift focus (1 minute) from a spent implement '
                            'to the one you need next.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Intelligence first; then a fighting ability and Constitution', key='abilities')
    c.bottom('Intelligence runs your spells, DCs, bonus spells, mental focus pool and focus power DCs: start at 16 to 18 after race (a weapon '
             'occultist can start at 16). Then Strength (or Dexterity) if you fight with a weapon, Constitution for hit points, and Dexterity for '
             'AC in medium armor (maximum Dex +3 in a breastplate). Charisma and Wisdom can be low: Will is a good save.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Intelligence**', 'Spell DCs, bonus spells, focus points (level + Int), focus power DCs, skill ranks, Spellcraft and Knowledge.'],
        ['4', '**Constitution**', 'Hit points: a weapon occultist stands in melee with a d8.'],
        ['4', '**Strength**', 'For a weapon build. Transmutation\'s physical enhancement adds +2 to +8 more, so a modest start goes far.'],
        ['3', '**Dexterity**', 'AC up to the armor\'s maximum Dex, initiative, Reflex (a poor save), rays and ranged attacks.'],
        ['2', '**Wisdom**', 'Perception and Sense Motive. Will is already good.'],
        ['1', '**Charisma**', 'Diplomacy for outside contact bargaining. Use Magic Device is Charisma-based, but magic item skill and [[Pragmatic Activator]] cover it.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Caster', '8', '14', '14', '18', '10', '10', 'Int 20 after a +2 race. Raise Int at every increase.'],
        ['Weapon gish (Str)', '16', '12', '14', '16', '10', '8', 'Human or half-orc +2 to Str or Int. Physical enhancement adds Str.'],
        ['Finesse or ranged (Dex)', '10', '16', '14', '16', '10', '10', 'Elf or ratfolk +2 Dex and +2 Int.'],
        ['Tank', '15', '10', '16', '16', '10', '8', 'Medium armor and a shield; Dex 10 is fine in heavy armor (Battle Host).'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the occultist entries in the class text. The best are +1/2 mental focus a level (elf, halfling: ten more '
        'points at 20th) and 1/6 of a focus power (human, ratfolk, vanara: three more powers by 18th). A race with no occultist entry takes +1 hit '
        'point or +1 skill rank a level.', 'small')
    c.rated('race', f'''
5 | Elf | Dex and Int. Favored class: +1/2 point of mental focus a level. Con –2 hurts a front-liner, not a caster. The best caster race. | abilities=+2 Dex, +2 Int, –2 Con
5 | Human | A flexible +2 and a bonus feat. Favored class: 1/6 of a new focus power (three more by 18th). The best weapon occultist race. | abilities=+2 any
4 | Ratfolk | Dex and Int, Small, darkvision. Favored class: 1/6 of a new focus power. A ranged or ray occultist. | abilities=+2 Dex, +2 Int, –2 Str; ask={ask["races"]}
3 | Half-Elf | A flexible +2. Favored class: +1/2 Spellcraft to identify items and +1/2 Use Magic Device to emulate a race. Weak bonus, take the extra skill rank or hit point instead. | abilities=+2 any
4 | Half-Orc | A flexible +2, darkvision, orc ferocity. Favored class: +1/2 damage with focus powers (energy ray, flesh rot, energy blast). | abilities=+2 any
4 | Halfling | Dex and Cha, Small. Favored class: +1/2 point of mental focus a level. No Int bonus, but the focus bonus is the best. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Tiefling | Dex and Int, darkvision. No occultist favored class entry. | abilities=+2 Dex, +2 Int, –2 Cha
3 | Sylph | Dex and Int, darkvision. No occultist favored class entry. Con –2. | abilities=+2 Dex, +2 Int, –2 Con; ask={ask["races"]}
3 | Samsaran | Int and Wis. No occultist favored class entry. | abilities=+2 Int, +2 Wis, –2 Con; ask={ask["races"]}
3 | Wayang | Dex and Int, Small, darkvision. No occultist favored class entry. Suits an illusion occultist. | abilities=+2 Dex, +2 Int, –2 Wis; ask={ask["races"]}
3 | Vanara | Dex and Wis. Favored class: 1/6 of a new focus power. No Int, but the focus power bonus is strong. | abilities=+2 Dex, +2 Wis, –2 Cha; ask={ask["races"]}
2 | Gnome | Con and Cha, Small. Favored class: +1 minute on minor figment and +2% distortion miss chance (not above the maximum). Narrow. | abilities=+2 Con, +2 Cha, –2 Str
2 | Dwarf | Con and Wis. Favored class: +1/3 Appraise and Use Magic Device on stone and metal objects. Sturdy, but no Int. | abilities=+2 Con, +2 Wis, –2 Cha
2 | Kitsune | Dex and Cha. Favored class: 1/6 of a Magical Tail feat. No Int. | abilities=+2 Dex, +2 Cha, –2 Str; ask={ask["races"]}
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', f'''
4 | Pragmatic Activator | Intelligence instead of Charisma on Use Magic Device. With magic item skill (+1/2 level), you use any wand or scroll by mid levels. |
4 | Reactionary | +2 initiative. Many focus powers and spells cost a standard action: go first. |
3 | Magical Lineage | One spell counts as 1 level lower when you add metamagic. |
3 | Clever Wordplay | One Charisma-based skill uses Int: Diplomacy for outside contact bargaining, or Disguise. |
3 | Focused Mind | +2 on concentration checks. Thought components and casting in melee make concentration matter. |
3 | Armor Expert | –1 armor check penalty in any armor. Good in medium armor and a shield. |
3 | Heirloom Weapon | A family weapon. A legacy weapon occultist already has martial proficiency, so take its +2 on one combat maneuver or +1 on attacks of opportunity. |
3 | Gifted Adept | +1 caster level with one spell: longer duration on your main buff or summon spell. |
2 | Arcane Temper | +1 on concentration and initiative checks. |
2 | Deft Dodger | +1 Reflex, your poor save. |
2 | Student of Philosophy | Int instead of Cha on Diplomacy to persuade and on Bluff to tell a lie. |
2 | Bruising Intellect | Int instead of Cha on Intimidate, and Intimidate as a class skill. For a fear-based necromancy occultist (mind fear). |
''')
    c.h('Skills')
    c.p('Four ranks a level plus Int, on an 18-skill list. Use Magic Device carries magic item skill (+1/2 level); Spellcraft and the Knowledges '
        'make you the party\'s identifier, and object reading does the rest. Ranks for prestige classes are in [[ch:multiclass]].', 'small')
    c.table(['Skill', 'Priority', 'Why'], [
        ['Use Magic Device', 'Max', 'Magic item skill adds 1/2 level: wands of [[Cure Light Wounds]] and scrolls of every school you don\'t know.'],
        ['Perception', 'Max', 'The most rolled skill. Divination\'s third eye adds an insight bonus.'],
        ['Spellcraft', 'High', 'Identify spells and items (object reading identifies items already).'],
        ['Knowledge (arcana, planes, religion)', 'High', 'Identify monsters; planes for outside contact and summons; arcana and history for prestige classes.'],
        ['Diplomacy', 'Medium', 'Outside contact bargaining uses Diplomacy or Intimidate. Enchantment\'s glorious presence adds to it.'],
        ['Knowledge (history, engineering)', 'Medium', 'History for the Ritualist and the occult historian; engineering for constructs.'],
        ['Disable Device', 'Medium', 'A class skill: an Int-based occultist can be the party\'s trapfinder with divination\'s Perception bonus.'],
        ['Sense Motive, Linguistics', 'Low', 'Social and research work.'],
        ['Fly', 'Low', 'For mind over gravity (fly 60 ft.) from 7th.'],
    ], [0.24, 0.1, 0.66], small=False)
    c.p('Two traits at 1st level, from different categories (Reactionary, Armor Expert and Deft Dodger are Combat; Pragmatic Activator, Magical '
        'Lineage, Focused Mind, Gifted Adept and Arcane Temper are Magic, so take only one of those).', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Fort and Will · 4 + Int skills · 6 levels of psychic spells', key='class-features')
    c.bottom('Implements and mental focus are the class: your two starting schools decide your role for the whole game, and each new school '
             '(2nd, 6th, 10th, 14th, 18th) adds a base focus power, a resonant power, a knack and one spell of every level. Spend focus powers '
             'freely; they come back every morning. The circle and contact features are good for investigation, not combat.')
    c.rated('feature', f'''
5 | Implements | Two schools at 1st, one more at 2nd and every 4 levels (seven at 18th). Each school adds its spells (one of each level you can cast), its base focus power, its resonant power and a knack. You may pick a school twice for more spells. You must carry a matching implement to cast its spells (or a DC 20 + spell level concentration check, at minimum caster level). See [[ch:implement-schools]]. | lvl=1; db=Occultist
5 | Mental Focus | Occultist level + Int modifier points a day. Invest them in implements for 1 hour after resting: each invested implement gains its resonant power (sized when you invest, not cut by spending) and pays for its focus powers. Generic focus kept in your body costs double. See [[ch:mental-focus]]. | lvl=1; db=Occultist
5 | Focus Powers | Both base powers at 1st, one more focus power at 1st, and another at 3rd and every 2 levels. Each costs mental focus from an implement of its school. DC 10 + 1/2 level + Int. Each can be taken only once. | lvl=1; db=Occultist
4 | Spells | Spontaneous psychic casting to 6th, Intelligence-based, with thought and emotion components and an implement component. Spells known: one of each level per school you know (chosen from that school's part of the occultist list). Spell level N arrives at 1st, 4th, 7th, 10th, 13th and 16th. Swap one spell at 5th and every 3 levels. See [[ch:spells]]. | lvl=1; db=Occultist; ask={ask["psychic"]}
4 | Weapon and armor proficiency | All simple and martial weapons, light and medium armor, and shields except tower shields. A great chassis for a gish. | lvl=1; db=Occultist; ask={ask["psychic"]}
4 | Implement Mastery | 20th: pick one school. Its focus powers get +4 DC and work as if you were 4 levels higher, you gain 4 focus points that must go into that school, and its implements gain hardness +20 while they hold focus. | lvl=20; db=Occultist
3 | Magic Item Skill | +1/2 level on Use Magic Device. Wands and scrolls of the spells you don\'t know become reliable. | lvl=2; db=Occultist
3 | Knacks | One 0-level psychic spell each time you pick a school (also when you pick one again), cast at will. | lvl=1; db=Occultist
3 | Shift Focus | 1 minute touching both implements: move focus from one to another, losing 1 point. It can lower the source\'s resonant power but never raises the target\'s. A way to refill a spent power, not to re-plan the day. | lvl=4; db=Occultist
2 | Object Reading | 1 minute handling an item: a magic item\'s properties and command word (cursed only if your level is at least its caster level), one fact about its history, and a glimpse of its last user. At will, no check. Fun and useful in mysteries. | lvl=2; db=Occultist
2 | Aura Sight | A standard action: aura sight for 1 round (alignment and power of auras around you). A quick read of a room. | lvl=5; db=Occultist
2 | Outside Contact | From 8th, 1 more focus point when you draw a magic circle lures an outsider of 3 HD or fewer whose true name you know: bargain (Diplomacy or Intimidate against its Sense Motive, 10 to 30 gp) for one divination-quality answer in 1d3 hours. More outsiders and questions at 12th, 16th, 20th; messages and 1-lb. deliveries at 16th. | lvl=8; db=Occultist; ask={ask["outsider"]}
2 | Magic Circles | 1 minute and 1 focus point: a permanent magic circle against an alignment that isn\'t part of yours, until a living creature breaks it. One at a time. A safe camp. | lvl=8; db=Occultist
2 | Binding Circles | 12th: 1 more focus point makes the circle an invisible trap that binds a creature of the chosen alignment (Reflex to dive out, Will each hour). Strong if you can lure a foe. | lvl=12; db=Occultist
2 | Fast Circles | 16th: draw a circle as a full-round action, lasting 1 minute a level (a binding circle 1 round a level). Makes binding circles usable in a fight. | lvl=16; db=Occultist
''', sort=True)
    c.callout('note', 'Psychic spellcasting: what the reference files say',
              'Occultist spells are psychic spells with thought and emotion components in place of verbal and somatic ones (Occult Adventures 144); '
              'material components are unchanged, and every occultist spell also has an implement component. A thought '
              'component adds 10 to the DC of any concentration check for the spell unless you take a move action first to center yourself, that you can\'t cast an emotion-component spell while '
              'under a fear or non-harmless emotion effect (an official FAQ counts the shaken condition from Intimidate), and that [[Intuitive Spell]] '
              'and [[Logical Spell]] remove one component type for +1 level. Silence and gags don\'t stop you; fear and a lost implement do. '
              'Every psychic caster also gets the occult skill unlocks (once a day or week, for trained skills). '
              f'How armor interacts with psychic spells is not in the files (Ask Your GM #{ask["psychic"]}).',
              'Metamagic on a spontaneous spell lengthens its casting time (Core Rulebook pg. 113). [[Quicken Spell]] keeps its swift action.')
    c.callout('tip', 'Spells known come from schools',
              'With two schools at 1st you know two 1st-level spells, one from each. A school picked twice gives two spells a level from it, and needs '
              'two implements of that school. When you learn a new school at 6th, you add one spell of every level you can already cast from it. '
              'Your list never holds spells of a school you don\'t know, which also limits spell trigger and completion items to a Use Magic Device check.')
    c.h('Level table (occultist 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Occultist', casting=True))
    c.p('Source: the occultist class table in the reference files. Spells per day only; Intelligence adds bonus spells. Knacks (0-level) are cast at '
        'will. Spells known: one per school per spell level, so 2 at 1st (two schools) and 7 per level by 18th.', 'small')
    c.h('Capstones')
    c.p('An occultist\'s 20th-level capstone is implement mastery. Chronicle of Legends lets you take one of the capstones below in its place. A '
        'character who traded implement mastery away through an archetype can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +8 Int is +4 on every DC, 4 more focus points and more bonus spells. | lvl=20; db=Occultist; src=Chronicle of Legends
4 | Implement Mastery | +4 DC and +4 effective level on one school\'s focus powers, 4 extra focus for that school. Best on evocation (energy blast), conjuration (servitor) or enchantment (binding pattern). | lvl=20; db=Occultist
4 | Collector of the Strange | Two more focus powers and 6 more focus points, but no more than one third of your focus in any one school. Strong for a generalist with five or more schools. | lvl=20; db=Occultist; src=Chronicle of Legends
4 | Deep Magics | One more spell known of every level you can cast. Worth more to an occultist than to most: your spells known are few. | lvl=20; db=Occultist; src=Chronicle of Legends
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Occultist; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. A legacy weapon or a favorite implement. | lvl=20; db=Occultist; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Occultist; src=Chronicle of Legends; ask={ask["leadership"]}
''')
