"""Sorcerer tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Race scores are from the race records in builder-ref; favored class bonuses are the sorcerer entries in Reference files/classes/sorcerer-class.md.
Every array below was checked with tools/tools_pointbuy.py (25 points).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A sorcerer is a full nine-level spontaneous arcane caster: the wizard\'s spell list, cast from Charisma, with more spells per day but only a '
        'handful of spells known. A bloodline adds an arcana that shapes every spell, five powers, nine bonus spells and three bonus feats. It controls, '
        'blasts, summons, charms, shapechanges or fights with claws, depending on the bloodline and the spells you choose. This tome is meant to be the '
        'one book you need to build any sorcerer: every class feature and capstone, all 51 bloodlines and 24 wildblooded mutations, crossblooded '
        'pairings, rated spells from 0 to 9th with advice on spells known, all 13 archetypes, feats by role and twelve Build Paths, from the arcane '
        'metamagician and the crossblooded blaster to the Dragon Disciple, the beastmaster and the empyreal theurge.',
        'is the earliest sorcerer level at which a single-classed sorcerer can take or use the option; for spells, the level at which a sorcerer can '
        'cast that spell level.')


def glance(g):
    c = g.chapter('The Sorcerer at a Glance', 'Who should play one, how a sorcerer wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d6', '1/2', 'Will', '2 + Int', 'Spontaneous arcane, 0 to 9th', 'Charisma']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Controller, blaster or buffer first; a summoner, enchanter, shapechanger or claw fighter by bloodline. The party\'s heavy artillery, '
                     'with enough spells per day to cast every round of every fight.'],
        ['**Chassis**', 'd6 Hit Die, 1/2 BAB, good Will only, 2 + Int skills. Simple weapons, no armor or shields. Eschew Materials free at 1st.'],
        ['**Key abilities**', 'Charisma runs everything: spells per day, DCs and bloodline power uses. Constitution and Dexterity next. Strength only for '
                              'a claw or Dragon Disciple build.'],
        ['**Strengths**', 'More spells per day than a wizard, cast any spell known without preparing it, and a bloodline that adds a DC or damage '
                          'bonus to every spell. Charisma also makes you the party face and a strong Use Magic Device user.'],
        ['**Weaknesses**', 'Very few spells known, and each spell level arrives one class level after the wizard\'s. Metamagic makes a spell slower '
                           'to cast. Fragile: d6, no armor and a poor Fortitude save.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a sorcerer does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Controller | [[Grease]], [[Glitterdust]], [[Web]], [[Slow]], [[Black Tentacles]] and [[Wall of Force]], cast every round. Spontaneous casting means the right control spell is always ready. | ref=no
5 | Blaster | Draconic, Orc or Elemental arcana add damage or swap energy on every spell, and spare slots mean you never run dry. The sorcerer is the best blaster in the game. | ref=no
4 | Enchanter and face | Fey or Infernal arcana: +2 DC on compulsions or charms, and Charisma for Diplomacy and Bluff. Strong until you meet mindless foes. | ref=no
4 | Summoner | Abyssal or Celestial arcana add DR to your summons; Augment Summoning comes as a bloodline feat. Summon every round, since your slots are deep. | ref=no
3 | Buffer | [[Haste]], [[Heroism]], [[Fly]], [[Greater Invisibility]]. Good, but each buff costs a precious spell known. | ref=no
3 | Claw fighter | Abyssal or Draconic claws, inherent Strength and the Dragon Disciple. A real melee threat with self-buffs, fragile without them. | ref=no
3 | Pet sorcerer | The Sylvan wildblooded gets an animal companion three levels behind a druid. A pet fights while you cast. | ref=no
2 | Healer | Unicorn or Phoenix bloodline can heal, but the arcane list has few healing spells. Possible, never efficient. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Rest 8 hours and spend 15 minutes to regain your slots. No preparing: every spell known is ready. Cast [[Mage Armor]] and other '
                    'hour-long buffs.'],
        ['Round 1', 'Control or a party buff: [[Glitterdust]] or [[Web]] early, [[Haste]] or [[Slow]] at 6th, [[Black Tentacles]] at 8th, [[Wall of Force]] later.'],
        ['Round 2+', 'Blast what the control left standing, or add more control. With slots to spare, cast your best spell every round.'],
        ['After the fight', 'You have no healing; buy a wand of [[Cure Light Wounds]] and use Use Magic Device, or let the cleric work.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Charisma first; then Dexterity and Constitution', key='abilities')
    c.bottom('Charisma runs your spells, bonus spells, DCs and bloodline powers: start at 18 to 20 after race. Then Dexterity (AC with no armor, '
             'initiative and ray attacks) and Constitution (hit points on a d6). Intelligence buys skills but you can live with 10. Strength and Wisdom '
             'can be dumped, though Will is your one good save. The Sage and Empyreal mutations cast from Intelligence or Wisdom instead.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Charisma**', 'Spell DCs, bonus spells, bloodline power uses (most are 3 + Cha a day), concentration, Bluff, Diplomacy, Intimidate and Use Magic Device.'],
        ['4', '**Constitution**', 'Hit points and Fortitude for a d6 class with a poor Fortitude save.'],
        ['4', '**Dexterity**', 'AC and Reflex with no armor, initiative, and hitting with rays.'],
        ['2', '**Intelligence**', 'Skill ranks. 2 + Int is few; a human\'s skilled trait or a headband helps.'],
        ['2', '**Wisdom**', 'Will and Perception. Will is already good.'],
        ['1', '**Strength**', 'Only for a claw fighter or Dragon Disciple. Everyone else dumps it.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Caster', '7', '14', '14', '12', '10', '18', 'Cha 20 after a +2 race. Raise Cha at every increase.'],
        ['Claw fighter or Dragon Disciple', '16', '12', '14', '10', '8', '16', 'Str or Cha +2 from race; alternate increases.'],
        ['Sage (Int caster)', '8', '14', '14', '18', '10', '10', 'Int 20 after a +2 race; many skill points.'],
        ['Empyreal (Wis caster)', '8', '14', '14', '10', '18', '10', 'Wis 20 after a +2 race; good for a Mystic Theurge.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the sorcerer entries in the reference files. The strongest is an extra spell known per level (human, '
        'gillman). Many races (elf, half-elf, gnome, halfling, catfolk, tengu, vishkanya) take +1/2 use a day of a 1st-level bloodline power. A race '
        'with no sorcerer entry takes +1 hit point or +1 skill rank a level.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat, a flexible +2. Favored class: one extra spell known each level, which fixes the sorcerer's biggest weakness. | abilities=+2 any
4 | Half-Elf | A flexible +2, Skill Focus at 1st. Favored class: +1/2 use a day of a 1st-level bloodline power. | abilities=+2 any
4 | Kitsune | Dex and Cha, a bite, change shape. Favored class: +1/4 to the DC of enchantment spells, or 1/6 of a Magical Tail feat. The [[Nine-Tailed Heir]]'s race. | abilities=+2 Dex, +2 Cha, –2 Str
4 | Aasimar | Cha and Wis, darkvision, resistances. Favored class: +1/4 caster level on good spells. | abilities=+2 Wis, +2 Cha
4 | Gillman | Con and Cha. Favored class: one extra spell known, like a human. Needs water to stay healthy. | abilities=+2 Con, +2 Cha, –2 Wis
3 | Half-Orc | A flexible +2, darkvision, orc ferocity. Favored class: +1/2 fire damage on fire spells. | abilities=+2 any
3 | Halfling | Dex and Cha, Small (+1 AC and attack), luck to saves. Favored class: +1/2 use of a 1st-level bloodline power. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Gnome | Con and Cha, Small. Favored class: +1/2 use of a 1st-level bloodline power. | abilities=+2 Con, +2 Cha, –2 Str
3 | Kobold | Small and Dex. Favored class: +1/2 damage of one energy type on spells. Str –4 and Con –2 hurt a d6 caster. | abilities=+2 Dex, –4 Str, –2 Con
3 | Ifrit | Dex and Cha, fire resistance. Favored class: a fire bloodline power counts as up to 2 levels higher. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Catfolk | Dex and Cha. Favored class: +1/2 use of a 1st-level bloodline power. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Tiefling | Dex and Int but Cha –2. Favored class: more corrupting touch or abyssal claw uses. Better as a Sage. | abilities=+2 Dex, +2 Int, –2 Cha
3 | Drow | Dex and Cha. Favored class: an extra curse, evil or pain spell known. Spell resistance and light blindness. | abilities=+2 Dex, +2 Cha, –2 Con
3 | Nagaji | Str and Cha, natural armor. Favored class: longer self-transmutations and poison spells. | abilities=+2 Str, +2 Cha, –2 Int
2 | Elf | Dex and Int, but no Cha. Favored class: +1/2 use of a 1st-level bloodline power. A good Sage. | abilities=+2 Dex, +2 Int, –2 Con
2 | Dwarf | Con and Wis, Cha –2. Favored class: +1/2 acid and earth damage. A good Empyreal. | abilities=+2 Con, +2 Wis, –2 Cha
2 | Fetchling | Dex and Cha. Favored class: +1/2 cold or electricity resistance. | abilities=+2 Dex, +2 Cha, –2 Wis
2 | Vishkanya | Dex and Cha, poison. Favored class: +1/2 use of a 1st-level bloodline power. | abilities=+2 Dex, +2 Cha, –2 Wis
''', extra='abilities')
    c.p(f'Races printed only in bestiaries, Adventure Paths or regional books (kitsune, gillman, nagaji, vishkanya) are Ask Your GM #{ask["races"]}.', 'small')
    c.h('Traits')
    c.rated('trait', f'''
5 | Magical Lineage | One spell counts as 1 level lower when you add metamagic (official FAQ: never below its own level). A quickened or empowered favorite spell. |
4 | Wayang Spellhunter | Like Magical Lineage for a spell of 3rd level or lower, and stacks with it on the same spell. A Hidden Name 46 region trait. | ask={ask["races"]}
4 | Reactionary | +2 initiative. Control spells work best before foes act. |
3 | Arcane Temper | +1 initiative and +1 concentration. |
3 | Focused Mind | +2 on concentration checks. |
3 | Gifted Adept | +1 caster level with one spell: your main blast or [[Scorching Ray]]. |
3 | Fate's Favored | +1 to every luck bonus you receive; best with the Destined bloodline. |
3 | Pragmatic Activator | Use Int for Use Magic Device. Only for a Sage; a normal sorcerer already uses Cha. |
3 | Dangerously Curious | +1 Use Magic Device and it becomes a class skill (it already is for a sorcerer: take another). |
2 | Hedge Magician | 5% off the cost of crafting magic items. |
2 | Eldritch Delver | +1 caster level on divination spells and Knowledge bonuses. |
2 | Desperate Focus | +2 on concentration checks. |
2 | Blood of Dragons | A Perception bonus, low-light vision or +2 against sleep and paralysis. Race trait. |
''')
    c.p('Two traits at 1st level, from different categories (Reactionary is Combat; Magical Lineage, Arcane Temper, Focused Mind and Gifted Adept are '
        'Magic, so take only one of them).', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd6 · 1/2 BAB · good Will · 2 + Int skills · 9 levels of spells', key='class-features')
    c.bottom('Spells known are the class: pick spells that work in most fights, and let your bloodline add the rest. You cast any spell you know '
             'from any open slot, so a sorcerer never wastes a slot on the wrong spell. Metamagic still works, but the spell takes longer to cast unless '
             'it is Quicken Spell or you have an ability that says otherwise.')
    c.rated('feature', '''
5 | Spells | Spontaneous arcane casting to 9th from the sorcerer/wizard list, Charisma-based. More spells per day than a wizard, but only the spells you know. Spell level N arrives at sorcerer level 2N (1st at 1st). | lvl=1; db=Sorcerer
5 | Bloodline | Class skill, arcana, powers at 1st, 3rd, 9th, 15th and 20th, a bonus spell known at 3rd and every two levels, and bonus feats at 7th, 13th and 19th. See [[ch:bloodlines]]. | lvl=1; db=Sorcerer
4 | Spell swap | At 4th and every even level after, swap one spell known for another of the same level. Your old 1st-level blasts become better control. | lvl=4; db=Sorcerer
3 | Cantrips | Known 0-level spells, cast at will: [[Detect Magic]], [[Prestidigitation]], [[Mage Hand]]. | lvl=1; db=Sorcerer
3 | Metamagic | You add metamagic as you cast, using a higher slot, but the casting time increases (Core Rulebook pg. 113). [[Quicken Spell]] keeps its swift action. The Arcane bloodline's metamagic adept removes the delay. | lvl=1; db=Sorcerer
2 | Eschew Materials | Cast without inexpensive material components. A spell component pouch already does most of this. | lvl=1; db=Sorcerer
1 | Weapon and armor proficiency | Simple weapons only. No armor or shields; arcane spell failure applies to armor. | lvl=1; db=Sorcerer
''')
    c.callout('tip', 'Spells known versus spells per day',
              'A 10th-level sorcerer casts six 1st-level spells a day (plus Charisma bonus spells) but knows only five. Each new spell level starts '
              'with one spell known. Choose spells that solve many problems, take narrow answers as scrolls and wands, and use the spell swap to trade '
              'early picks that stop working ([[Color Spray]], [[Sleep]]).')
    c.h('Level table (sorcerer 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Sorcerer', casting=True))
    c.p('Source: the sorcerer class table in the reference files. Spells per day only; your Charisma adds bonus spells, and each spell level is '
        'usable only once your class level grants it.', 'small')
    c.h('Capstones')
    c.p('A sorcerer\'s 20th-level capstone is the bloodline\'s last power. Chronicle of Legends lets you take one of the capstones below in its '
        'place. A character who traded a capstone away through an archetype can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +8 Cha is +4 on every DC and more bonus spells. | lvl=20; db=Sorcerer; src=Chronicle of Legends
5 | Deep Magics | One more spell known of every spell level you can cast. Ten more spells for a class that needs them. | lvl=20; db=Sorcerer; src=Chronicle of Legends
4 | Unique Bloodline | A second bloodline's arcana and its 1st, 3rd and 9th-level powers. A second arcana (+2 DC on charms with Infernal) can beat any 20th-level power. | lvl=20; db=Sorcerer; src=Chronicle of Legends
4 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Sorcerer; src=Chronicle of Legends
3 | Bloodline 20th-level power | Keep your bloodline's own capstone: immunities and DR for most, metamagic at full speed for Arcane. | lvl=20; ref=no
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Sorcerer; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Sorcerer; src=Chronicle of Legends; ask={ask["leadership"]}
''')
