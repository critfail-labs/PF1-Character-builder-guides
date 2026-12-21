"""Cleric tome: how to use, at a glance, abilities/races/traits, class features, faith rules and capstones.

Race scores are from the race records in builder-ref; favored class bonuses are the cleric entries in Reference files/classes/cleric-class.md.
Every array below was checked with tools/tools_pointbuy.py (25 points).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A cleric is a full nine-level prepared divine caster with medium armor, the whole cleric spell list every day, two domains that add '
        'powers and a bonus spell slot at each level, and channel energy: a burst that heals the party or hurts undead (or the reverse). It buffs, '
        'heals, removes conditions, fights in the second rank or the first, raises the dead and, at high level, rewrites reality with miracle. This '
        'tome is meant to be the one book you need to build any cleric: every class feature, all 177 domains, subdomains and deity powers, channel '
        'feats and all 52 variant channels, rated spells from 0 to 9th, all 35 archetypes, feats by role and twelve Build Paths, from the luck '
        'buffer and the battle priest to the undead lord, the herald caller and the hex-casting scourge.',
        'is the earliest cleric level at which a single-classed cleric can take or use the option; for spells, the level at which a cleric can '
        'cast that spell level.')


def glance(g):
    c = g.chapter('The Cleric at a Glance', 'Who should play one, how a cleric wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d8', '3/4', 'Fort, Will', '2 + Int', 'Prepared divine, 0 to 9th', 'Wisdom (Cha for channel)']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Buffer and condition-remover first; a front-line fighter, healer, summoner, necromancer or debuffer by build. The class '
                     'with the most answers to "something has gone wrong".'],
        ['**Chassis**', 'd8 Hit Die, 3/4 BAB, good Fortitude and Will, only 2 + Int skills. Simple weapons and your deity\'s favored weapon; light '
                        'and medium armor and shields (not tower shields).'],
        ['**Key abilities**', 'Wisdom runs the spells and domain powers. Charisma runs channel energy (uses and DC). Constitution next. Strength '
                              'only for a melee cleric.'],
        ['**Strengths**', 'Every cleric spell is prepared from the full list, so the right answer is always one rest away: [[Freedom of Movement]], '
                          '[[Restoration]], [[Breath of Life]], [[Heal]], [[Miracle]]. Two domains add a spell per level and powers. Good saves, '
                          'armor and spontaneous cures.'],
        ['**Weaknesses**', 'Few skills, few strong damage spells, and channel energy heals less than a wand once foes hit hard. The class does '
                           'everything moderately unless you build it to do one thing well.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a cleric does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Buffer and support caster | [[Bless]], [[Prayer]], [[Blessing of Fervor]], domain touches and [[Freedom of Movement]] make everyone better; [[Breath of Life]] and [[Heal]] undo the worst rounds. The default cleric. | ref=no
4 | Battle priest | Medium or heavy armor, a two-handed weapon and [[Divine Favor]], [[Divine Power]] and [[Righteous Might]]: a front-liner who also casts 9th-level spells. Behind the warpriest early, ahead of it late. | ref=no
4 | Summoner | [[Summon Monster I|Summon monster]], [[Sacred Summons]] (standard-action summons) and [[Planar Ally]]. The [[Herald Caller]] converts any prepared spell into a summon. | ref=no
4 | Debuffer and controller | [[Command]], [[Hold Person]], [[Blindness/Deafness]], [[Bestow Curse]], [[Chains of Light]] and the domain debuffs; the [[Divine Scourge]] adds witch hexes. | ref=no
3 | Channel healer | Selective channeling heals the whole party for a standard action. Great at low level and between fights; falls behind incoming damage later. | ref=no
3 | Necromancer | Animate dead, Command Undead and the [[Undead Lord]] build an army of skeletons and zombies. Strong, slow and table-dependent. | ref=no
3 | Undead hunter | Positive channel, the Sun domain and [[Undeath to Death]]. Superb in an undead-heavy campaign, narrow elsewhere. | ref=no
2 | Blaster | [[Searing Light]], [[Flame Strike]] and [[Blade Barrier]] work, but cleric damage spells trail the arcane list. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Prepare buffs, two or three problem-solvers and one debuff per level; put your domain spell in its slot. Long buffs '
                    '([[Protection from Evil, Communal|communal protection from evil]], [[Magic Vestment]], [[Greater Magic Weapon|greater magic weapon]]) go up now.'],
        ['Round 1', 'Party buff ([[Bless]], [[Prayer]], [[Blessing of Fervor]]) or a debuff on the most dangerous foe; a battle priest casts '
                    '[[Divine Favor]] or [[Divine Power]] and closes in.'],
        ['Round 2+', 'Fix what went wrong ([[Remove Fear]], [[Breath of Life]], [[Freedom of Movement]]), fight, or turn a prepared spell into a '
                     'cure spell when someone drops.'],
        ['After the fight', 'Heal with a wand of [[Cure Light Wounds]] or a channel if several allies are hurt; remove conditions with '
                            '[[Restoration, Lesser|lesser restoration]] and [[Remove Disease]].'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Wisdom first; then Charisma or Strength, by build', key='abilities')
    c.bottom('Wisdom runs the spells, bonus spells, DCs, domain power uses and Will: start at 16 to 18 after race. Then decide what kind of cleric '
             'you are. A channel healer wants Charisma 14 to 16 (uses and DC); a battle priest wants Strength 16; a caster can dump both. Constitution '
             '14 for every cleric near the front. Intelligence matters only for skills, and you have few.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Wisdom**', 'Spell DCs, bonus spells, concentration, domain power uses (most are 3 + Wis a day), Will and Perception.'],
        ['4', '**Constitution**', 'Hit points and Fortitude for a d8 class that often stands in melee.'],
        ['3', '**Charisma**', 'Channel energy: 3 + Cha uses a day and the save DC. Selective Channeling needs Cha 13. A caster who rarely channels can dump it.'],
        ['3', '**Strength**', 'Only for a battle priest or reach cleric: attacks, damage and carrying medium or heavy armor.'],
        ['2', '**Dexterity**', 'AC in light armor, initiative and Reflex. In medium armor you need only 12 to 14.'],
        ['1', '**Intelligence**', 'Skill ranks. 2 + Int covers Spellcraft and Knowledge (religion); a cleric with Int 8 still gets 1 rank a level.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Caster or buffer', '10', '14', '14', '10', '18', '8', 'Wis 20 after a +2 race. Raise Wis at every increase.'],
        ['Battle priest', '16', '12', '14', '10', '16', '8', 'Str or Wis +2 from race; alternate increases.'],
        ['Channel healer', '10', '12', '14', '8', '16', '16', 'Wis and Cha both 18 with an aasimar.'],
        ['Ecclesitheurge (no armor)', '8', '14', '14', '10', '18', '10', 'Dex for AC; Cha 10 still gives 3 blessing channels.'],
        ['Reach cleric', '16', '14', '14', '10', '15', '8', 'Dex 14: two more attacks of opportunity with Combat Reflexes. Wis 17 after a +2 race.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the cleric entries in the reference files. Several races share the strongest one: +1/2 use a day of a '
        '1st-level domain power that is used 3 + Wis times a day (dwarf, elf, half-orc, halfling, drow). A race with no cleric entry takes +1 '
        'hit point or +1 skill rank a level.', 'small')
    c.rated('race', f'''
5 | Aasimar | Wis and Cha: the best channel healer race. Darkvision, energy resistances. Favored class: +1/2 positive-energy damage against undead (or evil outsiders with Alignment Channel). | abilities=+2 Wis, +2 Cha
4 | Human | A bonus feat at 1st (Selective Channeling or a metamagic feat), a flexible +2. Favored class: +1 caster level against the spell resistance of outsiders. | abilities=+2 any
4 | Dwarf | Con and Wis, darkvision, stability; speed never reduced by armor. Favored class: +1/2 use a day of one 1st-level domain power. The battle priest's race. | abilities=+2 Con, +2 Wis, –2 Cha
4 | Half-Orc | A flexible +2, darkvision, orc ferocity. Favored class: +1/2 use a day of a 1st-level domain power. | abilities=+2 any
4 | Half-Elf | A flexible +2, Skill Focus at 1st. Favored class: +1/3 to channel damage or healing, or +1/4 on caster level checks to remove afflictions. | abilities=+2 any
4 | Oread | Str and Wis: the natural battle priest. Slow (20 ft.), acid resistance. Favored class: Knowledge (planes) about earth only. | abilities=+2 Str, +2 Wis, –2 Cha
3 | Kasatha | Dex and Wis with no penalty, four arms. No cleric favored class entry. | abilities=+2 Dex, +2 Wis
3 | Changeling | Wis and Cha, natural claws; Con –2. A channel healer that is not an aasimar. | abilities=+2 Wis, +2 Cha, –2 Con
3 | Duskwalker | Dex and Wis; Con –2. Favored class: +1/2 positive-energy damage against undead. | abilities=+2 Dex, +2 Wis, –2 Con
3 | Vanara | Dex and Wis, climb speed. | abilities=+2 Dex, +2 Wis, –2 Cha
3 | Tengu | Dex and Wis, a bite, skills. Con –2. Favored class: Diplomacy and Knowledge about local religions. | abilities=+2 Dex, +2 Wis, –2 Con
3 | Undine | Dex and Wis, cold resistance, swim speed. Favored class: +1 caster level against the spell resistance of aquatic creatures. | abilities=+2 Dex, +2 Wis, –2 Str
3 | Samsaran | Int and Wis: more skill ranks. Con –2. | abilities=+2 Int, +2 Wis, –2 Con
3 | Duergar | Con and Wis, but Cha –4 (fewer channels) and light sensitivity. Favored class: +1/2 on checks to craft magic items. | abilities=+2 Con, +2 Wis, –4 Cha
3 | Grippli | Dex and Wis, Small, climb speed. | abilities=+2 Dex, +2 Wis, –2 Str
2 | Halfling | No Wisdom, Str –2. Favored class: +1/2 use a day of a 1st-level domain power. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Elf | No Wisdom, Con –2. Favored class: +1/2 use a day of a 1st-level domain power. | abilities=+2 Dex, +2 Int, –2 Con
2 | Gnome | No Wisdom. Favored class: +1/2 channel healing for animals, fey and plants (and an animal companion). | abilities=+2 Con, +2 Cha, –2 Str
2 | Hobgoblin | No Wisdom, but Dex and Con. Favored class: +1/2 negative-energy spell damage, including inflict spells. | abilities=+2 Dex, +2 Con
2 | Dhampir | Dex and Cha; Con –2. Negative energy heals you, so positive channel hurts you. Favored class: +1 caster level for channeling feats against undead. | abilities=+2 Dex, +2 Cha, –2 Con
1 | Wayang | Wis –2 hurts. Favored class: +1/2 damage on channel energy and energy-damage spells (the best channel-damage bonus). | abilities=+2 Dex, +2 Int, –2 Wis
1 | Kobold | Str –4 and Con –2. Favored class: +1 channel damage against foes denied their Dex bonus. | abilities=+2 Dex, –4 Str, –2 Con
''', extra='abilities')
    c.p(f'Races printed only in bestiaries, Adventure Paths or regional books (kasatha, changeling, duskwalker, tengu, wayang) are Ask Your GM '
        f'#{ask["races"]}.', 'small')
    c.h('Traits')
    c.rated('trait', f'''
4 | Reactionary | +2 initiative. A buff before the enemy acts is worth twice as much. |
4 | Sacred Conduit | +1 to the save DC of your channel energy. For a channel damage build or Turn Undead. |
4 | Fate's Favored | Every luck bonus you receive is 1 higher: [[Divine Favor]], [[Divine Power]], [[Prayer]] and a luckstone all improve. |
3 | Exalted of the Society | One more channel a day. Cleric and MathFinder Society member only. | ask={ask["pfs"]}
3 | Blessed Touch | +1 hit point each time you channel or cast a cure spell (per creature healed). |
3 | Indomitable Faith | +1 Will. |
3 | Magical Lineage | One spell counts as 1 level lower when you add metamagic (not below its own level, by official FAQ). Quickened [[Divine Favor]] or extended buffs. |
3 | Focused Mind | +2 on concentration checks. |
3 | Acolyte of Apocrypha | Opens the apocryphal subdomains (Alchemy, Lightning, Medicine, Portal and others) for the listed deities. Take it only for the subdomain you want. |
2 | Birthmark | +2 on saves against charm and compulsion, and your birthmark is your holy symbol. |
2 | Armor Expert | –1 armor check penalty. Helps a dwarf battle priest in heavy armor. |
2 | Ease of Faith | +1 Diplomacy, and Diplomacy is a class skill (it already is for a cleric). |
1 | Wisdom in the Flesh | Use Wis for one Str-, Dex- or Con-based skill. A religion trait for followers of Hidden Perfection God. |
''')
    c.p('Two traits at 1st level, from different categories (Reactionary is Combat; Sacred Conduit, Fate\'s Favored, Blessed Touch and Acolyte of '
        'Apocrypha are Faith).', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Fort and Will · 2 + Int skills · 9 levels of spells', key='class-features')
    c.bottom('The spell list is the class: every cleric spell, prepared fresh each day. Domains add a bonus slot per level and the class\'s best '
             'low-level powers. Channel energy is a party heal for a standard action, Charisma-based; build around it only if you mean to. '
             'Spontaneous cures turn any spare slot into healing, so never prepare cure spells.')
    c.rated('feature', '''
5 | Spells | Full prepared divine casting to 9th from the whole cleric list, Wisdom-based. Prepare any cleric spell each day after 1 hour of prayer. | lvl=1; db=Cleric
5 | Domains | Two domains from your deity's list: each gives a 1st-level power, a higher power (usually at 6th or 8th) and nine domain spells. One domain spell slot of each level you can cast. See [[ch:domains]]. | lvl=1; db=Cleric
4 | Channel energy | 30-ft. burst, 1d6 plus 1d6 every two levels after 1st (10d6 at 19th), 3 + Cha times a day, standard action. Heals the living or harms undead (positive), or the reverse (negative). Will half, DC 10 + 1/2 level + Cha. See [[ch:channel]]. | lvl=1; db=Cleric
4 | Spontaneous casting | Lose any prepared spell that is not an orison or domain spell to cast a cure spell of the same level or lower (inflict if you channel negative energy). | lvl=1; db=Cleric
3 | Weapon and armor proficiency | Simple weapons, your deity's favored weapon, light and medium armor, shields except tower shields. An exotic favored weapon is proficient one-handed (official FAQ); an unarmed-strike deity grants Improved Unarmed Strike (official FAQ). | lvl=1; db=Cleric
3 | Orisons | Prepared 0-level spells, cast at will: [[Guidance]], [[Detect Magic]], [[Stabilize]]. | lvl=1; db=Cleric
2 | Bonus languages | Celestial, Abyssal and Infernal are added to your bonus language choices. | lvl=1; db=Cleric
1 | Aura | A strong aura of your deity's alignment, visible to detect evil and similar spells. A ribbon that can give you away. | lvl=1; db=Cleric
''')
    c.callout('warn', 'Alignment, your deity and opposed spells',
              'Your alignment must be within one step of your deity\'s on each axis. You can\'t cast spells with an alignment descriptor opposed to '
              'yours or your deity\'s, and you can take Chaos, Evil, Good or Law as a domain only if your own alignment matches. A good cleric (or '
              'a neutral cleric of a good deity) channels positive energy and casts cure spells; an evil one channels negative energy and casts '
              'inflict spells; a neutral cleric of a neutral deity chooses once, for good. A cleric with no deity picks two domains that fit her '
              'ideals with GM approval.')
    c.callout('warn', 'Ex-clerics',
              'A cleric who grossly violates her god\'s code of conduct loses all spells and class features except armor, shield and simple weapon '
              'proficiencies, and can\'t gain cleric levels in that god\'s service until she atones (see [[Atonement]]). The [[Channeler of the '
              'Unknown]] archetype is the one way to keep going as an ex-cleric.')
    c.h('Level table (cleric 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Cleric', casting=True))
    c.p('Source: the cleric class table in the reference files. The "+1" in each spell level is the domain slot. Channel energy gains 1d6 at '
        'every odd level.', 'small')
    c.h('Capstones')
    c.p('The cleric has no capstone of its own. Chronicle of Legends lets a 20th-level cleric take one anyway ("Clerics and wizards can receive a '
        'capstone at 20th level, despite not having one to begin with"). A character who traded a capstone away through an archetype can\'t take one.',
        'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +8 Wis is +4 on every DC, more bonus spells and more domain power uses. | lvl=20; db=Cleric; src=Chronicle of Legends
4 | Proxy | A third domain from your deity's list (its powers and spells), and you know whether your deity would approve an action. | lvl=20; db=Cleric; src=Chronicle of Legends
4 | Soul Channel | Six more channels a day and channel dice one step larger. Only for a channel build. | lvl=20; db=Cleric; src=Chronicle of Legends
4 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Cleric; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Cleric; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers, at the head of a temple or sect. | lvl=20; db=Cleric; src=Chronicle of Legends; ask={ask["leadership"]}
''')
