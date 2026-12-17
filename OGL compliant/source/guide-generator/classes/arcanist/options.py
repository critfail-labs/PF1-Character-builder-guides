"""Arcanist tome: every arcanist archetype, rated, plus the schools and bloodlines an arcanist can draw on.

Summaries were written from each archetype's full text in builder-ref (text/archetypes.json); replaces= is written by hand for every row,
because several stored lists are split mid-phrase ("arcanist exploits gained at 5th", "11th level"). School and bloodline notes come from
the wizard-schools and sorcerer-bloodlines texts; they are rated here for the school savant and school understanding (schools) and the
blood arcanist and bloodline development (bloodlines).
"""


def archetypes(g, ref, ask):
    n = len(ref.archetypes('arcanist'))
    c = g.chapter('Archetypes', f'All {n} arcanist archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('The strong trades: [[School Savant]] (a wizard school with an extra prepared spell of each level), [[Blood Arcanist]] (a '
             'full sorcerer bloodline), [[White Mage]] (cleric cure spells from your slots), [[Occultist]] (summons for points that last '
             'minutes), and [[Brown-Fur Transmuter]] (bigger transmutation buffs you can share). Most arcanist archetypes cost only exploits, '
             'so two can often be combined.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature: the school savant (1st, 3rd, 7th) and the brown-fur '
        f'transmuter (3rd, 9th) clash at 3rd, and the brown-fur and the white mage (1st, 9th) clash at 9th. Check the exploit levels. Regional and '
        f'organization archetypes are Ask Your GM #{ask["regional"]}.', 'small')
    R = f'ask={ask["regional"]}'
    c.rated('archetype', f'''
5 | School Savant | A wizard arcane school at your arcanist level (school powers use your level as wizard level), a subschool if you like, and one extra spell prepared of each level from that school. Two opposition schools cost two preparations each and –4 on crafting checks. More prepared spells is what an arcanist lacks most. No school understanding. | replaces=arcanist exploits at 1st, 3rd and 7th
4 | Blood Arcanist | A sorcerer bloodline: its arcana and its powers at your arcanist level as sorcerer level, but not its class skill, bonus feats or bonus spells. Arcane (+1 DC on metamagic spells), Draconic or Orc (blasting) and Fey are the picks. No bloodline development; a sorcerer dip must share the bloodline. | replaces=arcanist exploits at 1st, 3rd, 9th and 15th, magical supremacy
4 | White Mage | 1 point and a slot: cast any cleric cure spell of a level you can cast as if prepared. From 10th, 5 points and a 5th-level slot cast [[Breath of Life]]. At 11th, a greater exploit option: fast healing to allies within 30 ft. (half the slot\'s level) for Cha rounds. An arcane healer. | replaces=arcanist exploits at 1st and 9th
4 | Occultist | Conjurer\'s focus: 1 point a spell level casts summon monster as a standard action (summon monster I at 1st, one level higher every two levels, IX at 17th), lasting a minute a level; one at a time. Every planar ally spell added, plane shift as a 5th-level spell, augury and contact other plane at 7th, free summons that last until dismissed at 20th. | replaces=arcanist exploits at 1st and 7th, magical supremacy
4 | Brown-Fur Transmuter | Powerful change (3rd): 1 point makes a transmutation\'s ability bonus 2 higher ([[Bull\'s Strength]] gives +6). Share transmutation (9th): 1 point turns a personal transmutation into touch for a willing ally. At 20th, transmutations are extended free, the bonus is +4 and sharing reaches 30 ft. | replaces=arcanist exploits at 3rd and 9th, magical supremacy
3 | Eldritch Font | One extra slot of each level, but one fewer spell prepared of each. Eldritch surge (3rd): a swift action for +2 caster level and DC (or +2 effective level for an exploit), and you are fatigued, then exhausted. Rerolls at 7th, a forced save reroll at 13th, an hour\'s study to refill points at 20th. | replaces=arcanist exploits at 3rd, 7th and 13th, magical supremacy
3 | Elemental Master | One element: an extra spell prepared of each level with its descriptor (the opposite element costs two). Its blast exploit at 3rd (flame arc, ice missile, lightning lance or acid jet), d8 dice and 60 ft. at 9th, its greater exploit at 11th, and a fly, burrow, swim or speed bonus at 15th. | replaces=arcanist exploits at 1st, 3rd, 9th, 11th and 15th
3 | Hidden Jungle Academy Initiate | Good only. Halcyon spell lore: one druid spell or good cleric spell a level, cast with a slot and half its level in points. Spell Mastery as a bonus feat at 5th (arcanist levels count as wizard levels for feats), aura of good, and the reservoir grows with Hidden Jungle Academy arcanist levels. | replaces=arcanist exploits at 1st, 5th, 9th and 17th. Changes alignment; {R}
3 | Unlettered Arcanist | A familiar holds your spells as a witch\'s does (no patron), and you cast from the witch list instead of the sorcerer/wizard list: the cure spells, [[Heal]] and curses, and still [[Glitterdust]], [[Web]] and [[Black Tentacles]], but no [[Fireball]] or [[Haste]]. Check the witch list before you pick it. | replaces=spellbooks. Changes spells (the witch list)
3 | Blade Adept | A bonded one-handed piercing or slashing weapon (proficiency if simple or martial), a black blade from 3rd advanced by your level and reservoir, and adept exploits: magus arcana, spellstrike, Arcane Strike, Weapon Finesse, Weapon Focus, Weapon Specialization (5th). No familiar. | replaces=arcanist exploits at 1st, 3rd and 9th; ask={ask["blade"]}
2 | Spell Specialist | One signature spell per spell level, cast without preparing it, at +1 DC and +2 concentration (+4 at 10th), with 1 point for a swift dismiss, a bent line or a shaped area. It still takes a preparation of each level. | replaces=arcanist exploits at 1st, 7th, 13th and 19th
2 | Aeromancer | Air mastery: a point on an air, cold, electricity or sonic spell adds 1 more caster level (rising to +5 at 20th) or 1 more DC (2 at 10th). Wind\'s embrace (2 points, air walk and a wind wall around you) at 5th, a hurricane burst or cone (3 points) at 11th. | replaces=arcanist exploits at 1st, 5th and 11th
2 | Harrowed Society Student | Psychic Sensitivity and three class skills, a harrow reading that fills the reservoir in place of consume spells, a divination spell from any list every two levels from 5th, and trump card buffs at 9th. Needs a Hidden Tarot deck. | replaces=arcanist exploits at 1st and 9th, consume spells; {R}
2 | Twilight Sage | Arcane barrier is forced at 1st and lashes back with negative energy. Consume life replaces consume spells (kill a helpless creature for points), one necromancy spell must be prepared at each level, a breath of life that kills someone else at 11th, and a ghostly afterlife at 20th. Evil-leaning. | replaces=consume spells, arcanist exploit at 11th, magical supremacy. Changes arcanist exploit at 1st; {R}
1 | Arcane Tinkerer | Penalties to constructs for a point (slow at 7th, helpless at 13th if you trade those exploits), and spell resistance in place of construct immunity at 5th. A construct-heavy campaign only. | replaces=arcanist exploits at 1st, 5th and 11th
''', extra='replaces', sort=True)
    c.h('Blade adept exploits')
    c.p('A blade adept may take these in place of normal exploits. The magus arcana use your reservoir as the arcane pool and your arcanist level '
        'as magus level. Eldritch Blade uses caster level for the black blade (it matters only after a prestige class).', 'small')
    c.rated('arcana', '''
4 | Arcane Accuracy | A swift action and 1 point: your Int bonus on attack rolls for a turn. With 1/2 BAB, this is how the blade hits. | lvl=1
3 | Hasted Assault | A swift action and 1 point: haste on yourself for rounds equal to your Int bonus. | lvl=9
3 | Close Range | Deliver ranged touch spells through spellstrike. | lvl=1
3 | Critical Strike | Once a day, cast a touch spell as a swift action when you crit. | lvl=12
2 | Dispelling Strike | Points on a hit: a targeted dispel magic up to that spell level. | lvl=9
''', title='Magus arcana a blade adept can take')
    c.h('Schools for the school savant and school understanding')
    c.p('A school savant uses Int and her arcanist level, like a wizard. School understanding gives one 1st-level power at Charisma (3 + Cha uses) '
        'and needs a point for the full power, so pick a power that works at a low number. The school list matters only to the savant.', 'small')
    c.rated('school', '''
5 | Divination School | Forewarned (always act in the surprise round, +1/2 level initiative) and diviner\'s fortune. The best pick for school understanding as well. | lvl=1
5 | Conjuration School | The control spells: [[Grease]], [[Glitterdust]], [[Web]], [[Black Tentacles]] are all conjuration. Summoner\'s charm, acid dart, dimensional steps at 8th. The savant\'s extra slots hold the best spells. | lvl=1
4 | Transmutation School | Physical enhancement (+1 rising), telekinetic fist and change shape at 8th. [[Haste]], [[Slow]], [[Fly]] and the polymorphs. | lvl=1
4 | Illusion School | Extended illusions, blinding ray, and invisibility field at 8th. | lvl=1
3 | Evocation School | Intense spells (+1/2 level damage), force missile, elemental wall. For a blaster. | lvl=1
3 | Abjuration School | Energy resistance and protective ward. A thin list for the extra slots. | lvl=1
2 | Enchantment School | Many foes are immune to mind-affecting magic. | lvl=1
2 | Necromancy School | Power over undead. For an undead campaign. | lvl=1
''', title='Arcane schools (savant or school understanding)', sort=True)
    c.h('Bloodlines for the blood arcanist and bloodline development')
    c.p('A blood arcanist gets the bloodline\'s arcana and powers at her arcanist level, but not its bonus spells, bonus feats or class skill. '
        'Bloodline development gives only the 1st-level power. Bloodline powers use Charisma for their DCs and uses.', 'small')
    c.rated('bloodline', '''
5 | Arcane Bloodline | Arcana: +1 DC on any spell raised a level by metamagic. Arcane bond at 1st, metamagic adept at 3rd (metamagic as you cast with no longer casting time, once a day, up to five), new arcana at 9th, +2 DC in one school at 15th. | lvl=1
4 | Fey Bloodline | Arcana: +2 DC on compulsion spells. Laughing touch, woodland stride, fleeting glance (invisibility). | lvl=1
4 | Draconic Bloodline | Arcana: +1 damage per die on spells of your energy type. Claws, resistance, breath weapon at 9th, wings at 15th. | lvl=1
4 | Orc Bloodline | Arcana: +1 damage per die on all damage spells. Touch of rage, fear immunity, Strength from 9th. | lvl=1
3 | Elemental Bloodline | Arcana: change any energy spell to your element. Elemental ray, resistance, elemental blast at 9th, movement at 15th. | lvl=1
3 | Destined Bloodline | Arcana: a luck bonus on saves after personal spells. Touch of destiny, fated (luck on saves), it was meant to be. | lvl=1
3 | Infernal Bloodline | Arcana: +2 DC on charm spells. Corrupting touch, fire resistance, hellfire, wings. | lvl=1
3 | Celestial Bloodline | Arcana: summons gain DR/evil. Heavenly fire, resistances, wings at 9th. Pairs with the occultist. | lvl=1
''', title='Sorcerer bloodlines (blood arcanist)', sort=True)
