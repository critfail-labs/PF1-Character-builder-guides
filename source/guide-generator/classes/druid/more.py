"""Druid tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level tables are from Reference files/classes/prestige.md (each class's Requirements section and table).
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the druid class, and what it costs', key='multiclass')
    c.bottom('Stay a druid. Spells, wild shape, the companion and the capstone all follow druid level, and a druid has no dead levels. The Green Faith '
             'Acolyte is the one prestige class that keeps everything: full casting, and its levels add to both your companion and your wild shape. '
             'The Evangelist costs one level and then counts as druid. Any other dip costs a spell level for a small gain.')
    c.rated('multiclass', '''
2 | Barbarian 1 | Rage (+4 Str and Con) for a wild shape brawler, and fast movement. You can't cast while raging, and Natural Spell doesn't change that. | ref=no
2 | Fighter 1 or 2 | A combat feat per level and full BAB for those levels, for a brawler. Delays every spell level. | ref=no
2 | Ranger 1 | Favored enemy, favored terrain (which the Nature Warden needs) and a combat style feat. | ref=no
1 | Cleric 1 | A second set of domains and channel energy. Druid spells and cleric spells don't stack. | ref=no
1 | Monk (Unchained) 1 | Wis to AC in no armor, and Improved Unarmed Strike. Your AC bonus doesn't work in most wild shape forms. | ref=no
1 | Any class past 2nd level | Every level away from druid delays your next spell level, your wild shape forms and your companion. [[Shaping Focus]] and [[Boon Companion]] give back 4 levels of wild shape and companion, up to your character level. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
5 | Green Faith Acolyte | d8, 3/4 BAB, +1 level of divine casting at all 10 levels. Companion bond adds +1 effective druid level to your companion at 1st, 3rd, 5th, 7th, 9th and 10th; wild link adds +1 to wild shape at 2nd, 4th, 6th, 8th, 9th and 10th. Power over nature (extra damage or healing on animals, fey and plants), venom immunity, and the Grand Druid title at 10th (10 extra spell levels a day). Needs the [[Green Faith Acolyte]] feat, any neutral alignment, Handle Animal, Knowledge (nature) and Survival 5 ranks, and 3rd-level divine spells. Archdruid, Great Druid and Grand Druid are titles you win in the story. |
4 | Evangelist | d8, 3/4 BAB. From its 2nd level, its levels count as druid levels for every druid class feature (spells, wild shape, companion); you keep its own Hit Die (d8), 3/4 BAB and saves (only Reflex is good). One level lost, then divine boons. Needs [[Deific Obedience]] and a deity, and one of BAB +5, 5 ranks in a skill other than Knowledge (religion), or 3rd-level spells. |
4 | Exalted | d8, 3/4 BAB, +1 level of divine casting at all 10 levels, divine boons and a few divine powers. Needs your deity\'s exact alignment, [[Deific Obedience]], [[Skill Focus]] (Knowledge [religion]), Diplomacy and Knowledge (religion) 5 ranks, and 3rd-level divine spells. Your companion and wild shape stop advancing. |
3 | Nature Warden | d8, 3/4 BAB, +1 level of divine casting at 7 of its 10 levels. Its levels stack with druid levels for your companion, which shares your travel and polymorph spells at 7th. Needs BAB +4, an animal companion, wild empathy and favored terrain (a druid needs a ranger level or an archetype that grants it), Handle Animal, Knowledge (geography), Knowledge (nature) and Survival 5 ranks, and 2nd-level divine spells. |
3 | Divine Scion | d8, 3/4 BAB, +1 level of divine casting at all 10 levels, and domain specialization. Needs a patron deity of your exact alignment, [[Iron Will]], [[Weapon Focus]] with the deity\'s favored weapon, and Knowledge (planes), Knowledge (religion) and Spellcraft 5 ranks. Only for a domain druid. |
3 | Feysworn | d8, 3/4 BAB, +1 level of existing class at 9 of its 10 levels, fey boons and summon fey. Needs [[Fey Obedience]] (worship one of the Eldest), Aklo, First Speech or Sylvan, and Knowledge (planes) 5 ranks. |
3 | Stargazer | d6, 3/4 BAB, +1 level of casting at all 10 levels, oracle mystery magic and sidereal arcana. Needs to worship Pulura, NG, CG or CN, Knowledge (geography) and Knowledge (planes) 5 ranks, Survival 3 ranks, and 3rd-level spells. |
2 | Hinterlander | d10, 3/4 BAB, +1 level of casting at 9 of its 10 levels, favored enemy and master archer bonus feats. A longbow build. Needs to worship Hidden Hunt God, LG or NG, [[Endurance]], [[Weapon Focus]] (longbow), Knowledge (nature) and Survival 5 ranks. A druid isn\'t proficient with the longbow: you need a feat or a dip. |
2 | Tattooed Mystic | d6, 1/2 BAB, +1 level of casting at 7 of its 10 levels, and tattoo powers. Needs [[Hidden Frontier Tattoo]], Craft (tattoo) and Spellcraft 5 ranks, 2nd-level spells and the Hidden Sin Empire language. |
2 | Mystic Theurge | d6, 1/2 BAB, +1 level of both arcane and divine casting at every level. Needs 2nd-level arcane and divine spells, so three or four levels of an arcane class. Druid and arcane both fall far behind a single-class caster. |
2 | Mammoth Rider | d12, full BAB. Your companion becomes Huge with large Str and Con bonuses. No spell progression. Needs BAB +6, Handle Animal and Ride 9 ranks, Survival 5 ranks and a companion of 6 Hit Dice: entry at druid 10 at the earliest. |
1 | Horizon Walker | d10, full BAB, favored terrains. No spell progression. Needs [[Endurance]] and Knowledge (geography) 6 ranks. |
1 | Living Monolith | d8, 3/4 BAB, stone powers. No spell progression in its main table. Needs BAB +5, [[Endurance]], [[Iron Will]], two languages, three Knowledge skills and a stone scarab bound in a ritual. |
1 | Hidden Lantern Bearer | d10, full BAB. No spell progression. Needs BAB +5, any good alignment and longbow proficiency. |
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. A prestige class '
        'that gives "+1 level of casting" adds spells per day and caster level only: wild shape, the companion and domain powers stop '
        'advancing unless the class says otherwise. Each prestige class also gets its own short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A druid can\'t wear metal armor, so wear hide or leather (darkleaf cloth later) with the [[Wild]] ability, which keeps its AC in wild '
             'shape. Put gold into a [[Headband of Inspired Wisdom]], a [[Cloak of Resistance]], a [[Druid\'s Vestment]] for one more wild shape, '
             'and [[Pearl of Power|pearls of power]]. A brawler adds an [[Amulet of Mighty Fists]] and a [[Belt of Physical Might]].')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Hide or leather armor, a wooden shield, a scimitar or spear and a sling, a wand of [[Cure Light Wounds]] for the party.'],
        ['4 to 6', '[[Cloak of Resistance]] +1, [[Headband of Inspired Wisdom]] +2, [[Druid\'s Vestment]], a 1st-level [[Pearl of Power]].'],
        ['7 to 9', 'Wild armor (a brawler); [[Handy Haversack]]; [[Ring of Protection]] +1; barding and an amulet for the companion '
                   f'(Ask Your GM #{ask["slots"]}).'],
        ['10 to 12', 'A [[Belt of Physical Might]] or [[Amulet of Mighty Fists]] (brawler), a lesser [[Rod of Metamagic, Extend|extend rod]] '
                     '(caster), higher pearls of power.'],
        ['13 and up', '+4 to +6 headband, [[Ring of Freedom of Movement]], a +3 cloak and ring.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
4 | Scimitar | The druid\'s best melee weapon (18–20 crit). Melds into your form when you wild shape. |
3 | Spear | Two-handed, x3 crit, can be set against a charge and thrown. |
3 | Sling | Free ammunition, adds Strength to damage. A caster\'s backup. |
3 | Quarterstaff | Two-handed, double weapon. |
2 | Sickle | Light; trip. |
2 | Club | Cheap and simple. |
''', title='Weapons')
    c.p('Druids are proficient with the club, dagger, dart, quarterstaff, scimitar, scythe, sickle, shortspear, sling and spear, and with the '
        'natural attacks of any form they take. Weapons meld into your form when you wild shape, so a brawler spends on the amulet, not the weapon.', 'small')
    c.rated('item', '''
5 | Wild | Armor or shield ability (+3 bonus): you keep the armor bonus, and its enhancement, in wild shape. Its penalties apply only when you are getting the benefit (official FAQ). |
4 | Darkleaf Cloth | Leather or hide that weighs half as much, with +2 max Dex and 3 less armor check penalty. Darkleaf hide is +4 AC, max Dex +6, no penalty. |
4 | Hide | +4 armor, max Dex +4, armor check penalty -3. Medium armor, no metal. |
3 | Leather | +2 armor, max Dex +6, no armor check penalty. |
3 | Dragonhide | Masterwork hide armor made from a dragon\'s hide: a material for Wild hide armor. Expensive. |
3 | Rhino Hide | +2 hide armor that adds 2d6 damage on a charge. |
''', title='Armor')
    c.p('A druid may wear only padded, leather or hide armor (no metal), or wooden armor treated with [[Ironwood|ironwood]], and only wooden shields. '
        'In prohibited armor a druid can\'t cast druid spells or use supernatural or spell-like class abilities, while wearing it and for 24 '
        'hours after.', 'small')
    c.rated('item', f'''
5 | Headband of Inspired Wisdom | Wisdom: spell DCs, bonus spells and Will saves. |
5 | Cloak of Resistance | Every save. |
5 | Druid\'s Vestment | One more wild shape a day (body slot, 3,750 gp). |
4 | Pearl of Power | Recall one spell a day of its level. Buy one for each of your best spell levels. |
4 | Amulet of Mighty Fists | Enhancement bonus on all your natural attacks in wild shape. A speed amulet doesn\'t give an extra attack per natural weapon (official FAQ). |
4 | Belt of Physical Might | Str and Con for a brawler. Wild shape adds its size bonuses on top. |
4 | Ring of Protection | Deflection AC, also in wild shape. |
4 | Rod of Metamagic, Extend | Extend three spells a day without a higher slot. The lesser rod (1,500 gp) handles your early buffs. |
3 | Handy Haversack | Fast access to components, wands and scrolls. |
3 | Ring of Freedom of Movement | Grapples and paralysis can\'t hold you. |
3 | Amulet of Natural Armor | Natural armor AC. |
3 | Staff of the Woodlands | Barkskin, summon nature\'s ally VI and wall of thorns, recharged from your own slots. |
''', title='Magic items')
