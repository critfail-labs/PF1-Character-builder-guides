"""Mesmerist tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Race scores are from the race records in builder-ref; favored class bonuses are the mesmerist entries in the class text
(text/classes.json). Every array below was checked against the 25-point costs used by guidegen/checks.py.
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A mesmerist is a six-level spontaneous psychic caster who casts from Charisma and lives on the Will save. A swift-action hypnotic stare '
        'lowers one foe\'s Will saves, painful stare adds damage whenever anyone hits that foe, and implanted tricks protect allies with free-action '
        'reactions that fire even on the enemy\'s turn. The spell list is enchantment and illusion: charms, holds, confusion, invisibility, mirror '
        'images and shadow magic. This tome is meant to be the one book you need to build any mesmerist: every class feature and capstone, every '
        'bold stare, every trick and masterful trick, every archetype, the psychic spellcasting rules the reference files hold, rated spells from 0 '
        'to 6th, feats by role, multiclassing and prestige classes, gear and fifteen Build Paths, from the hypnotist and the trick master to the '
        'vexing daredevil, the cult leader and the enchanting courtesan.',
        'is the earliest mesmerist level at which a single-classed mesmerist can take or use the option; for spells, the level at which a mesmerist can '
        'cast that spell level (1st at 1st, 2nd at 4th, 3rd at 7th, 4th at 10th, 5th at 13th, 6th at 16th).')


def glance(g):
    c = g.chapter('The Mesmerist at a Glance', 'Who should play one, how a mesmerist wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d8', '3/4', 'Ref, Will', '6 + Int', 'Spontaneous psychic, 0 to 6th', 'Charisma']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Enchanter and debuffer first, then party protector through tricks. A face with Bluff and Diplomacy as class skills and a free '
                     'bonus on Bluff. Able to fight with a weapon (painful stare adds dice to your own hits), but never a front-liner.'],
        ['**Chassis**', 'd8 Hit Die, 3/4 BAB, good Reflex and Will, 6 + Int skills. Simple weapons plus hand crossbow, sap, sword cane and whip; light armor.'],
        ['**Key abilities**', 'Charisma runs everything: spells, DCs, trick uses, trick DCs, touch treatment and towering ego. Dexterity and Constitution next.'],
        ['**Strengths**', 'The stare makes your Will-save spells land; tricks are reactions on top of your own turn; huge skill list; towering ego '
                          'adds Charisma to Will. A strong action economy: swift stare, standard spell, free-action tricks and painful stare.'],
        ['**Weaknesses**', 'Mind-affecting magic does nothing to undead, constructs, oozes and vermin without help. One stare target at a time. Only '
                           'six spell levels and few spells known, so damage is low and the toolbox is narrow.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a mesmerist does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Enchanter and controller | Stare, then [[Hideous Laughter]], [[Hold Person]], [[Confusion]], [[Dominate Person]] and [[Irresistible Dance]] at a Will save already 2 or 3 lower. The class's reason to exist. | ref=no
4 | Trick support | One trick per ally at once from 5th, each a free-action reaction: temporary hit points, mirror images, a better Will save, a swap of places. Halflings, gnomes and kitsune get more uses. | ref=no
4 | Face and spy | Consummate liar, glib lie, 6 + Int skills and charm spells: the best liar in the game, and hard to catch with magic. | ref=no
3 | Illusionist | [[Mirror Image]], [[Displacement]], [[Hypnotic Pattern]], [[Shadow Conjuration]] and [[Mislead]]. Illusions also work on foes that ignore charms. | ref=no
3 | Feint and stare fighter | Consummate liar opens the feint feats; painful stare adds 1/2 level plus 1d6 per 3 levels to your own hit. The Vexing Daredevil makes it a real build. | ref=no
2 | Healer | Touch treatment removes conditions; tricks give temporary hit points. No real hit point healing on the list beyond [[Lesser Restoration|lesser restoration]]. | ref=no
2 | Blaster | Only an archetype (Mindwyrm Mesmer, Vox) gives real damage. The list has almost none. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Regain spell slots. Implant a protective trick in the ally most likely to be hit (from 5th you can have two or more at once, one per creature).'],
        ['Round 1', 'Swift action: hypnotic stare on the most dangerous foe. Standard action: a Will-save spell on that foe ([[Hideous Laughter]], '
                    '[[Hold Person]], [[Confusion]]), or [[Glitterdust]] and [[Mirror Image]] when Will spells are the wrong tool.'],
        ['Round 2+', 'Keep the stare up. Painful stare adds damage the first time each round an ally hits the stared foe. Tricks fire as free actions when their triggers happen.'],
        ['After the fight', 'Touch treatment removes shaken, sickened, confused and worse. Re-implant spent tricks while you have daily uses left.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Charisma first; then Dexterity and Constitution', key='abilities')
    c.bottom('Charisma runs your spells, bonus spells, DCs, trick uses and trick DCs, touch treatment and towering ego: start at 18 to 20 after race. '
             'Then Dexterity (AC in light armor, initiative, a hand crossbow) and Constitution (hit points). 6 + Int skills means Intelligence 10 to 12 '
             'is enough. Strength and Wisdom can be low, because towering ego adds Charisma to Will.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Charisma**', 'Spell DCs, bonus spells, tricks per day (1/2 level + Cha), trick DCs, touch treatment uses, towering ego on Will, Bluff, Diplomacy and Intimidate.'],
        ['4', '**Dexterity**', 'AC in light armor, Reflex, initiative (your stare and control want you to act first), the hand crossbow and finesse weapons.'],
        ['4', '**Constitution**', 'Hit points and Fortitude, your one poor save.'],
        ['2', '**Intelligence**', 'More skill ranks on top of 6 a level. Int 13 is not needed for the feint feats (consummate liar).'],
        ['2', '**Wisdom**', 'Perception and Sense Motive. Will is already covered by a good save and towering ego.'],
        ['1', '**Strength**', 'Only for a weapon build that uses Strength. Most mesmerists dump it.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Caster', '7', '14', '14', '12', '10', '18', 'Cha 20 after a +2 race. Raise Cha at every increase.'],
        ['Balanced caster', '8', '14', '14', '10', '10', '18', 'Str 8 for carrying gear.'],
        ['Feint or finesse fighter', '10', '16', '14', '12', '8', '16', 'Dex or Cha +2 from race. Alternate increases.'],
        ['Strength fighter', '16', '12', '14', '8', '10', '16', 'A nagaji (+2 Str, +2 Cha) or a human with a weapon.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the mesmerist entries in the class text. The strongest is +1/3 trick a day (gnome, halfling, kitsune, '
        'gathlain): about six more tricks at 20th. A race with no mesmerist entry takes +1 hit point or +1 skill rank a level.', 'small')
    c.rated('race', f'''
5 | Gnome | Con and Cha, Small (+1 AC and attack). Favored class: +1/3 trick a day. The best plain mesmerist race. | abilities=+2 Con, +2 Cha, –2 Str
5 | Kitsune | Dex and Cha. Favored class: +1/3 trick a day, or 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str; ask={ask["races"]}
4 | Halfling | Dex and Cha, Small. Favored class: +1/3 trick a day. | abilities=+2 Dex, +2 Cha, –2 Str
4 | Human | A flexible +2 and a bonus feat. Favored class: +1/3 towering ego bonus (up to +2), or take the extra skill rank. | abilities=+2 any
4 | Gathlain | Dex and Cha, Small, fey. Favored class: +1/3 trick a day. Con –2 hurts. | abilities=+2 Dex, +2 Cha, –2 Con; ask={ask["races"]}
3 | Half-Elf | A flexible +2, Skill Focus at 1st. Favored class: +1/2 caster level for the duration of mesmerist enchantment spells. | abilities=+2 any
3 | Half-Orc | A flexible +2, darkvision. Favored class: +1/2 painful stare damage. Good for a stare fighter. | abilities=+2 any
3 | Nagaji | Str and Cha. Favored class: +1/5 to the HD limit of enchantment and illusion spells (stacks with mental potency). The Strength fighter's race. | abilities=+2 Str, +2 Cha, –2 Int; ask={ask["races"]}
3 | Ghoran | Con and Cha, plant. Favored class: one mind-affecting trick or spell also works on intelligent plants. The only race for the [[Aromaphile]]. | abilities=+2 Con, +2 Cha, –2 Int; ask={ask["races"]}
3 | Merfolk | Dex, Con and Cha. Favored class: 1/4 of a new trick. Legless on land (speed 5 ft.), so only for an aquatic campaign. | abilities=+2 Dex, +2 Con, +2 Cha; ask={ask["races"]}
3 | Aasimar | Wis and Cha, darkvision. No mesmerist favored class entry. | abilities=+2 Wis, +2 Cha
3 | Catfolk | Dex and Cha. No mesmerist favored class entry. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Fetchling | Dex and Cha, darkvision. No mesmerist favored class entry. Suits the [[Umbral Mesmerist]]. | abilities=+2 Dex, +2 Cha, –2 Wis
2 | Elf | Dex and Int, no Cha. Favored class: +1/2 Acrobatics through threatened areas and +1/2 Bluff to feint. | abilities=+2 Dex, +2 Int, –2 Con
2 | Tengu | Dex and Wis, Con –2. Favored class: +1/4 meek facade AC. | abilities=+2 Dex, +2 Wis, –2 Con; ask={ask["races"]}
2 | Ratfolk | Dex and Int, Small. Favored class: +1 concentration to keep the stare. | abilities=+2 Dex, +2 Int, –2 Str; ask={ask["races"]}
2 | Wyvaran | Dex and Wis, no Cha. Favored class: +1/4 level for trick effects. | abilities=+2 Dex, +2 Wis, –2 Int; ask={ask["races"]}
1 | Dwarf | Cha –2. Favored class: +1/4 painful stare damage. | abilities=+2 Con, +2 Wis, –2 Cha
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', f'''
4 | Reactionary | +2 initiative. Stare and control work best before foes act. |
4 | Magical Lineage | One spell counts as 1 level lower when you add metamagic. A persistent [[Hold Person]] or [[Confusion]]. |
3 | Wayang Spellhunter | Like Magical Lineage for a spell of 3rd level or lower. A Hidden Name 46 region trait. | ask={ask["races"]}
3 | Gifted Adept | +1 caster level with one spell: longer duration on your main control spell. |
3 | Focused Mind | +2 on concentration checks. Thought components make concentration harder. |
3 | Dangerously Curious | +1 Use Magic Device and it becomes a class skill (it already is: take it only for the +1). |
2 | Fast Talker | +1 Bluff and Bluff as a class skill. You already have both, but the bonus stacks with consummate liar. |
2 | Bully | +1 Intimidate. For an Intimidate face or the Mindwyrm Mesmer. |
2 | Charming | +1 Bluff and Diplomacy, and +1 DC on language-dependent spells, against creatures attracted to you. |
2 | Deft Dodger | +1 Reflex. |
2 | Hidden Revenge Goddess Courtesan | +1 Sense Motive and Diplomacy to gather information. For the Enchanting Courtesan path. |
''')
    c.h('Skills')
    c.p('Six ranks a level plus Int, on a 22-skill list. Bluff carries consummate liar (+1/2 level) and every feint; Use Magic Device runs the '
        'wands and scrolls that cover your short list of spells known. Ranks for prestige classes are in [[ch:multiclass]].', 'small')
    c.table(['Skill', 'Priority', 'Why'], [
        ['Bluff', 'Max', 'Consummate liar adds 1/2 level. Lies, feints, the Misdirection trick, Enchanting Courtesan and Veiled Illusionist entry.'],
        ['Use Magic Device', 'Max', 'Charisma-based: wands of [[Cure Light Wounds]] and the spells you didn\'t learn.'],
        ['Perception', 'Max', 'The most rolled skill in the game.'],
        ['Diplomacy', 'High', 'The party face. The Cult Master adds 1/2 level.'],
        ['Sense Motive', 'High', 'Catch lies; Enchanting Courtesan entry (5 ranks).'],
        ['Spellcraft', 'High', 'Identify spells and items; Gaze Reflection needs 10 ranks.'],
        ['Intimidate', 'Medium', 'Demoralize stacks shaken with your stare penalty; key for the Mindwyrm Mesmer and Intimidating Glance.'],
        ['Disguise, Stealth', 'Medium', 'Spy paths, the Enigma and the Veiled Illusionist (Disguise 5 ranks).'],
        ['Knowledge (arcana, local, nobility, religion)', 'Medium', 'Identify foes before you choose a mind-affecting spell: undead and constructs ignore it.'],
        ['Perform', 'Low', '2 ranks for the Enchanting Courtesan; more for the Argent Dramaturge.'],
        ['Acrobatics', 'Low', 'Not a class skill except for the Vexing Daredevil, who needs it to move around foes.'],
    ], [0.24, 0.1, 0.66], small=False)
    c.p('Two traits at 1st level, from different categories (Reactionary is Combat; Magical Lineage, Gifted Adept and Focused Mind are Magic, '
        'so take only one of them).', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Ref and Will · 6 + Int skills · 6 levels of psychic spells', key='class-features')
    c.bottom('Hypnotic stare is the class: a swift action, every round, on the foe you are about to target. Spend your standard action on a spell that '
             'targets Will, and let painful stare and your tricks work on everyone else\'s turns. Towering ego and a good Will save make you hard to '
             'control, which matters because a dominated mesmerist is a disaster.')
    c.rated('feature', f'''
5 | Hypnotic Stare | Swift action, one creature within 30 ft.: –2 on Will saves (–3 at 8th). Lasts until you stare at another, it dies or moves away, or you fall unconscious. Not a gaze, so averting eyes does not help; mind-affecting. Doesn't stack with another mesmerist's stare or a witch's evil eye. | lvl=1; db=Mesmerist
5 | Spells | Spontaneous psychic casting to 6th from the mesmerist list, Charisma-based. Spell level N arrives at 1st, 4th, 7th, 10th, 13th and 16th. Spell swap at 5th and every 3 levels. See [[ch:spells]]. | lvl=1; db=Mesmerist; ask={ask["psychic"]}
4 | Painful Stare | Once a round, free action, when an attack that deals damage hits your stare target: +1/2 your level damage. On your own hit, +1d6 per 3 levels on top. Precision damage, not multiplied on a crit. Works with every ally's hits. | lvl=1; db=Mesmerist
4 | Mesmerist Tricks | 1/2 level + Cha a day. Implant (standard action, touch or yourself) and trigger as a free action, even on another turn, within medium range. One trick per creature; one implanted at a time until manifold tricks. One known at 1st, one more at 2nd and every 2 levels. See [[ch:tricks]]. | lvl=1; db=Mesmerist
4 | Towering Ego | Cha bonus on Will saves from 2nd. Lost while you can't provide emotion components (fear or non-harmless emotion effects). | lvl=2; db=Mesmerist
4 | Bold Stare | At 3rd and every 4 levels (3rd, 7th, 11th, 15th, 19th), add one more effect to your stare target. Disorientation (attacks) and Sapped Magic (DCs and SR) are the standouts. See [[ch:stares]]. | lvl=3; db=Mesmerist
4 | Manifold Tricks | Two tricks implanted at once from 5th, three at 9th, four at 13th, five at 17th, still one per creature. Lets one mesmerist protect the whole party. | lvl=5; db=Mesmerist
4 | Masterful Tricks | From 12th, take a masterful trick in place of a normal trick, and another every 2 levels. Each use costs two trick uses. | lvl=12; db=Mesmerist
3 | Consummate Liar | +1/2 level (minimum 1) on Bluff. Qualify for Improved Feint and Greater Feint without Combat Expertise or Int 13, and ignore those prerequisites for feats that need the feint feats. | lvl=1; db=Mesmerist
3 | Touch Treatment | 3 + Cha a day, standard action (swift on yourself): remove one condition. Minor (fascinated, shaken) at 3rd, moderate (confused, dazed, frightened, sickened) at 6th, greater (cowering, nauseated, panicked, stunned) at 10th, break enchantment at 14th. Many archetypes trade it away. | lvl=3; db=Mesmerist
3 | Mental Potency | +1 to the HD limit and HD total of enchantment and illusion spells, and +1 creature on spells that already target more than one, from 5th; +2 at 10th, +3 at 15th, +4 at 20th. Good with [[Sleep]], [[Hypnotism]], [[Color Spray]] and mass spells. | lvl=5; db=Mesmerist
3 | Knacks | Known 0-level spells, cast at will: [[Daze]], [[Detect Magic]], [[Prestidigitation]], [[Mage Hand]]. | lvl=1; db=Mesmerist
2 | Glib Lie | From 11th, truth-detecting magic must beat a caster level check (DC 15 + your level) to catch your lies. No Bluff bonus. | lvl=11; db=Mesmerist
2 | Weapon and armor proficiency | Simple weapons, hand crossbow, sap, sword cane and whip; light armor; no shields. | lvl=1; db=Mesmerist
''', sort=True)
    c.callout('note', 'Psychic spellcasting: what the reference files say',
              'Mesmerist spells are psychic spells. You "use thought and emotion components (Occult Adventures 144) instead of verbal and somatic '
              'components" when casting them, and material components are unchanged. The files show these effects: a thought '
              'component raises the DC of concentration checks (the exact increase and centering are on Occult Adventures pg. 144, not quoted); with an emotion component you '
              'can\'t cast while affected by a non-harmless emotion or fear effect, and an official FAQ says the shaken condition from Intimidate counts. '
              '[[Intuitive Spell]] and [[Logical Spell]] (+1 level each) remove the thought or the emotion component. So silence, gags and bonds don\'t '
              f'stop you, but fear does: carry a way to remove shaken. Armor spell failure and the occult skill unlocks are not in the files (Ask Your GM #{ask["psychic"]}).',
              'Metamagic on a spontaneous spell lengthens its casting time (Core Rulebook pg. 113, as for a sorcerer). [[Quicken Spell]] keeps its swift action.')
    c.callout('tip', 'One stare, many uses',
              'Your stare penalty applies to Will saves against everyone, not just you: a party wizard\'s or witch\'s spells on your stare target '
              'land more often too. Bold stares add to the same target. Swap targets as a swift action whenever the dangerous foe changes; the old '
              'target forgets the stare if you want it to.')
    c.h('Level table (mesmerist 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Mesmerist', casting=True))
    c.p('Source: the mesmerist class table in the reference files. Spells per day only; your Charisma adds bonus spells. Spells known: 4 knacks and '
        '2 1st-level spells at 1st, rising to 6/6/6/6/6/5/5 at 20th.', 'small')
    c.h('Capstones')
    c.p('A mesmerist\'s 20th-level capstone is rule minds. Chronicle of Legends lets you take one of the capstones below in its place. A character '
        'who traded rule minds away through an archetype (Cult Master, Enigma, Fey Trickster and others) can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +8 Cha is +4 on every DC, more tricks, more bonus spells. | lvl=20; db=Mesmerist; src=Chronicle of Legends
4 | Piercing Gaze | Your stare penalty increases by 2: –5 on Will saves, and every bold stare that uses the penalty grows with it. The mesmerist's own alternate capstone. | lvl=20; db=Mesmerist; src=Chronicle of Legends
4 | Deep Magics | One more spell known of every spell level you can cast. | lvl=20; db=Mesmerist; src=Chronicle of Legends
4 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Mesmerist; src=Chronicle of Legends
3 | Rule Minds | When an enchantment spell with a save affects your stare target, it saves again (DC 5 lower if not humanoid) or becomes your permanent thrall, as dominate monster. One thrall at a time. Strong but slow. | lvl=20; db=Mesmerist
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Mesmerist; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Mesmerist; src=Chronicle of Legends; ask={ask["leadership"]}
''')
