"""Skald tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Skald: 3/4 BAB (+1 at 2nd, +4 at 5th, +6 at 8th, +8 at 11th, +10 at 14th). Feats at odd levels (a human adds one at 1st); Scribe Scroll free
at 1st. Rage powers at 3rd and every 3 levels, written in lower case on the level lines (they are not feats). Spells: 1st level from 1st,
2nd from 4th, 3rd from 7th, 4th from 10th, 5th from 13th, 6th from 16th. Ability increases at 4th, 8th, 12th, 16th and 20th. Every array
costs 25 points before racial modifiers (tools/tools_pointbuy.py). Archetype feats are marked "(archetype ...)".
"""

S = [['Skald', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Thirteen ways to play a skald, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, rage powers, feats and spells, then a level table. Use it with the rated chapters: '
        'every name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Rage powers are named on '
        'the level lines in plain text. The teal EitR line says what changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The War Chanter', rating=5, tags=['melee', 'party rage', 'default'],
           pitch='The skald at his best: a greatsword in the front line and a song that turns the whole party into a pack of beasts. Claws at '
                 '3rd, natural armor for everyone at 6th, and pounce for every raging ally at 12th.',
           online='1st (inspired rage); strong at 7th ([[Haste]] and a move-action song) and peaks at 12th (pounce for the party).',
           round='Round 1: start the song (a move action from 7th) and cast [[Haste]], or charge. Round 2+: full attack; from 12th, every ally '
                 'charges and full-attacks. Stop singing every third round and let Lingering Performance carry it.',
           build=[('Race', '[[Human]] (an extra spell known each level and a bonus feat).'),
                  ('Scores', 'Str 16, Dex 13, Con 14, Int 10, Wis 10, Cha 17 (15 + 2). Increases to Str and Cha.'),
                  ('Archetype', 'None.'),
                  ('Rage powers', '[[Beast Totem, Lesser]], [[Beast Totem]], [[Internal Fortitude]], [[Beast Totem, Greater]], '
                                  '[[Increased Damage Reduction]], [[Fearless Rage]].'),
                  ('Feats', 'The war chanter column of the feat plans: [[Lingering Performance]], [[Improved Initiative]], [[Power Attack]], '
                            '[[Furious Focus]], [[Skald\'s Vigor]], [[Discordant Voice]], [[Greater Skald\'s Vigor]].'),
                  ('Spells', '[[Grease]], [[Saving Finale]], [[Heroism]], [[Mirror Image]], [[Haste]], [[Good Hope]], [[Freedom of Movement]], '
                             '[[Heroism, Greater]], [[Brilliant Inspiration]].')],
           levels=[(1, 'Lingering Performance, Improved Initiative (human); Scribe Scroll (bonus); Grease, Saving Finale'),
                   (2, 'Versatile performance (oratory)'), (3, 'Power Attack; rage power: lesser beast totem'),
                   (4, 'Heroism, Mirror Image; Str +1'), (5, 'Furious Focus; spell kenning'), (6, 'Rage power: beast totem'),
                   (7, 'Skald\'s Vigor; Haste; move-action song'), (8, 'Good Hope; inspired rage +4 Str and Con'),
                   (9, 'Toughness; rage power: internal fortitude; DR 1/—'), (10, 'Freedom of Movement; dirge of doom'),
                   (11, 'Discordant Voice'), (12, 'Rage power: greater beast totem (pounce for every raging ally)'),
                   (13, 'Greater Skald\'s Vigor; Heroism, Greater; swift-action song'), (14, 'Song of the fallen; DR 2/—'),
                   (15, 'Improved Critical (greatsword); rage power: increased damage reduction'), (16, 'Brilliant Inspiration; +6 Str and Con'),
                   (17, 'Reckless Rage'), (18, 'Rage power: fearless rage'), (19, 'Extra Performance; DR 3/—'), (20, 'Master skald')],
           items=[('+1 greatsword', 'then [[Furious]] if your GM counts inspired rage'), ('[[Mithral]] [[Breastplate]]', 'medium armor, no spell failure'),
                  ('[[Belt of Physical Might]]', 'Str and Con'), ('[[Headband of Alluring Charisma]]', 'rounds and DCs'),
                  ('[[Amulet of Natural Armor]]', 'adds to beast totem')],
           weak=['Claws do little while your allies hold weapons in both hands; the line pays off at 6th and 12th.',
                 'Casters in the party refuse the song, so the pounce line is for a martial party.'],
           eitr='Power Attack is removed (Risky Strike is free), so the 3rd-level feat becomes Combat Reflexes or Iron Will. Furious Focus and '
                'Reckless Rage need a ruling.', ask=[ask['eitr'], ask['furious']], classes=S)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Spirit Chorus', rating=5, tags=['support', 'party rage', 'spells'],
           pitch='A Charisma skald who leads from the second rank. Lesser spirit totem gives every raging ally a spirit slam powered by your '
                 'Charisma from 3rd level, and your spells do the rest: [[Haste]], [[Good Hope]] and healing.',
           online='3rd (a slam for every ally at your Cha); strong at 7th; the miss chance at 6th and the negative energy aura at 12th.',
           round='Round 1: start the song with the spirit totem powers added. Round 2+: [[Haste]], [[Good Hope]] or [[Glitterdust]]; '
                 'attack with the morningstar when nothing needs a spell. [[Saving Finale]] when an ally fails a save.',
           build=[('Race', '[[Half-Orc]] (+1 song round a level) or [[Human]].'),
                  ('Scores', 'Str 14, Dex 12, Con 14, Int 10, Wis 10, Cha 19 (17 + 2). Increases to Cha.'),
                  ('Archetype', 'None.'),
                  ('Rage powers', '[[Spirit Totem, Lesser]], [[Spirit Totem]], [[Increased Damage Reduction]], [[Spirit Totem, Greater]], '
                                  '[[Internal Fortitude]], [[Fearless Rage]].'),
                  ('Feats', 'The spirit chorus column: [[Lingering Performance]], [[Skald\'s Vigor]], [[Improved Initiative]], [[Extend Spell]], '
                            '[[Shield Focus]], [[Discordant Voice]], [[Greater Skald\'s Vigor]].'),
                  ('Spells', '[[Saving Finale]], [[Cure Light Wounds]], [[Heroism]], [[Glitterdust]], [[Haste]], [[Good Hope]], [[Freedom of '
                             'Movement]], [[Dimension Door]], [[Heroism, Greater]], [[Cure Light Wounds, Mass]], [[Heroes\' Feast]].')],
           levels=[(1, 'Lingering Performance; Saving Finale, Cure Light Wounds'), (2, 'Versatile performance (oratory)'),
                   (3, 'Skald\'s Vigor; rage power: lesser spirit totem'), (4, 'Heroism, Glitterdust; Cha +1'),
                   (5, 'Improved Initiative; spell kenning'), (6, 'Rage power: spirit totem'), (7, 'Extend Spell; Haste, Good Hope'),
                   (9, 'Shield Focus; rage power: increased damage reduction'), (10, 'Freedom of Movement, Dimension Door'),
                   (11, 'Discordant Voice'), (12, 'Rage power: greater spirit totem'), (13, 'Greater Skald\'s Vigor; Heroism, Greater, Cure Light Wounds, Mass'),
                   (15, 'Toughness; rage power: internal fortitude'), (16, 'Heroes\' Feast, Brilliant Inspiration'), (17, 'Iron Will'),
                   (18, 'Rage power: fearless rage'), (19, 'Extra Performance'), (20, 'Master skald')],
           items=[('[[Headband of Alluring Charisma]]', 'every ally\'s slam grows with it'), ('Heavy shield', 'no spell failure for skald spells'),
                  ('[[Runestone of Power]]', 'a second [[Haste]]'), ('[[Cloak of Resistance]]', '')],
           weak=['The slam needs an adjacent living foe: constructs and undead ignore negative energy.',
                 'Your own weapon damage is modest; you win by the party\'s numbers.'],
           eitr='', classes=S)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Elemental Fury', rating=4, tags=['melee', 'reach', 'party rage'],
           pitch='A glaive in the second rank and a song that sets every ally\'s weapon alight: +1d6 energy on every melee hit from 9th, more on '
                 'critical hits from 12th. Reckless abandon and reach keep the attacks landing.',
           online='3rd (reckless abandon for everyone); big at 9th (elemental rage for the party); 12th (critical energy).',
           round='Start the song with elemental rage added (pick the energy the foe doesn\'t resist), step behind the front line and attack '
                 'with reach. Attacks of opportunity with Combat Reflexes.',
           build=[('Race', '[[Suli]] (Str and Cha).'),
                  ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 8 (10 – 2), Wis 10, Cha 17 (15 + 2).'),
                  ('Archetype', 'None.'),
                  ('Rage powers', '[[Reckless Abandon]], [[Elemental Rage, Lesser]], [[Elemental Rage]], [[Elemental Rage, Greater]], '
                                  '[[Increased Damage Reduction]], [[Quick Reflexes]].'),
                  ('Feats', '[[Lingering Performance]], [[Power Attack]], [[Combat Reflexes]], [[Furious Focus]], [[Improved Initiative]], '
                            '[[Discordant Voice]], [[Improved Critical]].'),
                  ('Spells', '[[Grease]], [[Saving Finale]], [[Heroism]], [[Mirror Image]], [[Haste]], [[Displacement]], [[Freedom of Movement]], '
                             '[[Heroism, Greater]], [[Brilliant Inspiration]].')],
           levels=[(1, 'Lingering Performance; Grease, Saving Finale'), (3, 'Power Attack; rage power: reckless abandon'),
                   (4, 'Heroism, Mirror Image; Str +1'), (5, 'Combat Reflexes'), (6, 'Rage power: lesser elemental rage'),
                   (7, 'Furious Focus; Haste, Displacement'), (9, 'Improved Initiative; rage power: elemental rage'),
                   (10, 'Freedom of Movement'), (11, 'Discordant Voice'), (12, 'Rage power: greater elemental rage'),
                   (13, 'Improved Critical (glaive); Heroism, Greater'), (15, 'Reckless Rage; rage power: increased damage reduction'),
                   (16, 'Brilliant Inspiration'), (17, 'Toughness'), (18, 'Rage power: quick reflexes'), (19, 'Skald\'s Vigor'), (20, 'Master skald')],
           items=[('Glaive', 'reach, two-handed'), ('[[Mithral]] [[Breastplate]]', ''), ('[[Belt of Physical Might]]', ''),
                  ('[[Headband of Alluring Charisma]]', '')],
           weak=['Elemental rage needs melee: an archer ally gains nothing from it.', 'Fire-immune and resistant foes blunt the energy; switch type '
                 'with each new song.'],
           eitr='Power Attack is removed (Risky Strike is free): take Combat Reflexes at 3rd. Reckless Rage and Furious Focus need a ruling.',
           ask=[ask['eitr'], ask['races']], classes=S)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Spellbreaker', rating=3, tags=['mage hunter', 'melee'],
           pitch='A longsword-and-shield skald whose song makes the party a wall against magic: better saves against spells, more damage to '
                 'casters, and casting defensively next to any ally becomes a gamble that provokes.',
           online='3rd (superstition); strong at 9th (disruptive) and 12th (spellbreaker).',
           round='Before the fight: [[Heroism]] and [[Haste]] while no one is raging yet (superstition makes allies save against your spells). '
                 'Then start the song with superstition, disruptive and spellbreaker added, and rush the caster.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 10, Wis 8, Cha 16.'),
                  ('Archetype', 'None.'),
                  ('Rage powers', '[[Superstition]], [[Witch Hunter]], [[Disruptive]], [[Spellbreaker]], [[Eater of Magic]], [[Clear Mind]].'),
                  ('Feats', '[[Lingering Performance]], [[Improved Initiative]], [[Power Attack]], [[Step Up]], [[Combat Reflexes]], '
                            '[[Discordant Voice]].'),
                  ('Spells', '[[Grease]], [[Saving Finale]], [[Heroism]], [[Glitterdust]], [[Haste]], [[Dispel Magic]], [[Freedom of Movement]], '
                             '[[Dispel Magic, Greater]].')],
           levels=[(1, 'Lingering Performance, Improved Initiative (human); Grease, Saving Finale'), (3, 'Power Attack; rage power: superstition'),
                   (4, 'Heroism, Glitterdust'), (5, 'Step Up'), (6, 'Rage power: witch hunter'), (7, 'Combat Reflexes; Haste, Dispel Magic'),
                   (9, 'Iron Will; rage power: disruptive'), (10, 'Freedom of Movement'), (11, 'Discordant Voice'),
                   (12, 'Rage power: spellbreaker'), (13, 'Improved Critical (longsword); Dispel Magic, Greater'), (15, 'Toughness; rage power: eater of magic'),
                   (17, 'Reckless Rage'), (18, 'Rage power: clear mind'), (19, 'Skald\'s Vigor'), (20, 'Master skald')],
           items=[('Longsword and heavy shield', ''), ('[[Cloak of Resistance]]', 'stacks with superstition'), ('[[Mithral]] [[Breastplate]]', '')],
           weak=['Superstition blocks your own buffs on raging allies: cast them first.',
                 'Few foes are casters in some campaigns; then this is a weaker war chanter.'],
           eitr='Power Attack is removed: take Combat Reflexes at 3rd and Iron Will at 7th.', ask=[ask['eitr']], classes=S)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Spell Warrior', rating=4, tags=['weapon song', 'support', 'mixed party'],
           pitch='Your song enchants weapons instead of tempers: +1 for the party at 1st, +2 at 5th, up to +5 with flaming, keen or speed, with no '
                 'limits on skills or spells. Archers, rogues and casters all accept it, and your rage powers still reach them.',
           online='1st (+1 weapons for the party); 5th (+2 and greater counterspell); 10th (counterspell as an immediate action while singing).',
           round='Start the weapon song, give the archer and the fighter +2 (or +1 keen at 10th), then cast or attack. Keep slots to counter the '
                 'enemy caster\'s big spell.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 14, Dex 12, Con 14, Int 10, Wis 10, Cha 19 (17 + 2).'),
                  ('Archetype', '[[Spell Warrior]].'),
                  ('Rage powers', '[[Spirit Totem, Lesser]], [[Spirit Totem]], [[Internal Fortitude]], [[Spirit Totem, Greater]], '
                                  '[[Increased Damage Reduction]], [[Fearless Rage]]. Wielders count as in your inspired rage.'),
                  ('Feats', '[[Improved Counterspell]] (archetype), [[Lingering Performance]], [[Improved Initiative]], [[Extend Spell]], '
                            '[[Toughness]], [[Discordant Voice]].'),
                  ('Spells', '[[Grease]], [[Saving Finale]], [[Heroism]], [[Glitterdust]], [[Haste]], [[Good Hope]], [[Dispel Magic]], '
                             '[[Dimension Door]], [[Dispel Magic, Greater]], [[Brilliant Inspiration]].')],
           levels=[(1, 'Lingering Performance, Improved Initiative (human); Improved Counterspell (archetype); enhance weapons +1; Grease, Saving Finale'),
                   (3, 'Extend Spell; rage power: lesser spirit totem'), (4, 'Heroism, Glitterdust'),
                   (5, 'Toughness; greater counterspell (two slots); weapons +2'), (6, 'Rage power: spirit totem'),
                   (7, 'Iron Will; Haste, Dispel Magic'), (9, 'Combat Casting; rage power: internal fortitude'),
                   (10, 'Song of arcane manipulation; weapons +3; Dimension Door'), (11, 'Discordant Voice; counterspell with one slot'),
                   (12, 'Rage power: greater spirit totem'), (13, 'Extra Performance; Dispel Magic, Greater'),
                   (15, 'Lightning Reflexes; weapons +4; rage power: increased damage reduction'), (16, 'Brilliant Inspiration'),
                   (17, 'Spell Focus (enchantment); Parry Spell (archetype)'), (18, 'Rage power: fearless rage'), (19, 'Greater Spell Focus (enchantment)'), (20, 'Spell tamper; weapons +5')],
           items=[('Earth breaker or any weapon', 'the song enchants it'), ('[[Headband of Alluring Charisma]]', ''), ('[[Mithral]] [[Breastplate]]', '')],
           weak=['No Str, Con or Will from the song: a raging barbarian ally loses nothing, but a fighter gains less than from inspired rage.',
                 'Counterspelling needs Spellcraft to identify the spell first.'],
           eitr='', classes=S)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Urban Archer', rating=4, tags=['ranged', 'dex party'],
           pitch='A longbow skald whose controlled rage puts +2 (up to +6) on Dex for the whole party, with no penalty to AC, skills or spells. '
                 'Infuriating mockery weakens the biggest foe, and the moon totem line lets every ally ignore concealment from 12th.',
           online='1st (controlled rage on Dex); 3rd (infuriating mockery); 12th (greater moon totem).',
           round='Start the song with Dex chosen (or Str and Dex split for a mixed party), then full attack with the bow. Infuriating mockery on '
                 'the enemy caster when one shows up.',
           build=[('Race', '[[Half-Elf]] (+1 song round a level, Skill Focus).'),
                  ('Scores', 'Str 12, Dex 18 (16 + 2), Con 13, Int 10, Wis 10, Cha 16.'),
                  ('Archetype', '[[Urban Skald]] (no medium armor: a mithral chain shirt).'),
                  ('Rage powers', '[[Moon Totem, Lesser]], [[Moon Totem]], [[Internal Fortitude]], [[Moon Totem, Greater]], '
                                  '[[Increased Damage Reduction]], [[Fearless Rage]].'),
                  ('Feats', 'The urban archer column: [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], '
                            '[[Lingering Performance]], [[Manyshot]], [[Improved Critical]].'),
                  ('Spells', '[[Saving Finale]], [[Timely Inspiration]], [[Cat\'s Grace]], [[Heroism]], [[Haste]], [[Good Hope]], [[Freedom of '
                             'Movement]], [[Heroism, Greater]], [[Cat\'s Grace, Mass]].')],
           levels=[(1, 'Point-Blank Shot; controlled inspired rage; Saving Finale, Timely Inspiration'), (3, 'Precise Shot; infuriating mockery; rage power: lesser moon totem'),
                   (4, 'Cat\'s Grace, Heroism; Dex +1'), (5, 'Rapid Shot'), (6, 'Rage power: moon totem'), (7, 'Deadly Aim; Haste, Good Hope'),
                   (9, 'Lingering Performance; rage power: internal fortitude'), (10, 'Humiliating defamation; Freedom of Movement'),
                   (11, 'Manyshot'), (12, 'Rage power: greater moon totem'), (13, 'Improved Critical (longbow); Heroism, Greater'),
                   (15, 'Improved Initiative; rage power: increased damage reduction'), (16, 'Cat\'s Grace, Mass'), (17, 'Discordant Voice'),
                   (18, 'Rage power: fearless rage'), (19, 'Toughness'), (20, 'Master skald')],
           items=[('Composite longbow', 'rated for your Str'), ('[[Mithral]] chain shirt', 'light armor'), ('[[Belt of Physical Might]]', 'Dex and Con'),
                  ('[[Headband of Alluring Charisma]]', '')],
           weak=['3/4 BAB archery: you hit less often than a fighter or ranger archer.', 'No DR from the class, and light armor only.'],
           eitr='Take Precise Shot at 1st and Point-Blank Shot at 3rd. Deadly Aim is removed (Risky Strike covers it): take Improved Initiative at 7th.',
           classes=S)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Wyrm Singer', rating=3, tags=['melee', 'party rage'],
           pitch='Draconic rage trades inspired rage\'s Str and Con for a flat +2 morale on melee attack and damage (+3 at 8th, +4 at 16th) for '
                 'every ally, plus a breath weapon at 12th and a dragon form for one ally at 14th.',
           online='1st (+2 attack and damage); 12th (breath weapon); 14th (wyrm saga).',
           round='Start draconic rage, then charge or full attack with the greataxe. At 12th hand the breath weapon to the ally best placed to use it.',
           build=[('Race', '[[Half-Orc]] (+1 song round a level).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14.'),
                  ('Archetype', '[[Wyrm Singer]].'),
                  ('Rage powers', '[[Reckless Abandon]], [[Linnorm Death Curse, Fjord]], [[Increased Damage Reduction]], [[Internal Fortitude]], '
                                  '[[Fearless Rage]] (the 12th-level power becomes the breath weapon).'),
                  ('Feats', '[[Lingering Performance]], [[Power Attack]], [[Furious Focus]], [[Improved Initiative]], [[Toughness]], '
                            '[[Discordant Voice]], [[Improved Critical]]. Skip [[Skald\'s Vigor]]: draconic rage gives no Str bonus.'),
                  ('Spells', '[[Grease]], [[Saving Finale]], [[Mirror Image]], [[Blistering Invective]], [[Haste]], [[Displacement]], '
                             '[[Freedom of Movement]], [[Dimension Door]], [[Unshakable Zeal]].')],
           levels=[(1, 'Lingering Performance; draconic rage; Grease, Saving Finale'), (3, 'Power Attack; rage power: reckless abandon'),
                   (4, 'Mirror Image, Blistering Invective; Str +1'), (5, 'Furious Focus'), (6, 'Rage power: linnorm death curse (fjord)'),
                   (7, 'Improved Initiative; Haste, Displacement'), (9, 'Toughness; rage power: increased damage reduction'),
                   (10, 'Freedom of Movement, Dimension Door'), (11, 'Discordant Voice'), (12, 'Breath weapon (archetype)'),
                   (13, 'Improved Critical (greataxe); Unshakable Zeal'), (14, 'Wyrm saga'), (15, 'Iron Will; rage power: internal fortitude'),
                   (17, 'Reckless Rage'), (18, 'Rage power: fearless rage'), (19, 'Extra Performance'), (20, 'Master skald')],
           items=[('Greataxe', ''), ('[[Mithral]] [[Breastplate]]', ''), ('[[Belt of Giant Strength]]', ''), ('[[Headband of Alluring Charisma]]', '')],
           weak=['A morale bonus on attack and damage overlaps [[Heroism]] and [[Good Hope]]: learn other spells.',
                 'Allies keep the skill and casting limits of inspired rage.'],
           eitr='Power Attack is removed (Risky Strike is free): take Combat Reflexes at 3rd. Furious Focus and Reckless Rage need a ruling.',
           ask=[ask['eitr']], classes=S)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Totem Beast', rating=4, tags=['party rage', 'shapechanger', 'melee'],
           pitch='The totemic skald shares a hunter\'s animal focus with every ally in the song: the bull\'s +2 Str enhancement (+4 at 8th, +6 at '
                 '15th) on top of inspired rage. From 5th you wild shape into your totem animal and keep singing.',
           online='3rd (the bull focus for the party); 5th (wild shape); 12th (pounce from the beast totem line).',
           round='Wild shape before the fight (you can\'t cast in animal form, but you can sing). Start the song: every ally gets inspired rage, '
                 'the bull focus and the beast totem powers. Pounce from 12th.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 10, Wis 10, Cha 15.'),
                  ('Archetype', '[[Totemic Skald]] (bull totem: the focus is an enhancement bonus, so allies with a Str belt gain less).'),
                  ('Rage powers', 'Song of the beast at 3rd, then [[Beast Totem, Lesser]], [[Beast Totem]], [[Beast Totem, Greater]], '
                                  '[[Increased Damage Reduction]], [[Fearless Rage]].'),
                  ('Feats', '[[Lingering Performance]], [[Improved Initiative]], [[Power Attack]], [[Furious Focus]], [[Skald\'s Vigor]], '
                            '[[Discordant Voice]], [[Greater Skald\'s Vigor]].'),
                  ('Spells', '[[Saving Finale]], [[Heroism]], [[Haste]], [[Good Hope]], [[Freedom of Movement]], [[Heroism, Greater]], '
                             '[[Heroes\' Feast]]. Cast them before you change shape.')],
           levels=[(1, 'Lingering Performance, Improved Initiative (human); Saving Finale, Cure Light Wounds'),
                   (3, 'Power Attack; song of the beast (bull)'), (4, 'Heroism; totem empathy; Str +1'), (5, 'Furious Focus; wild shape'),
                   (6, 'Rage power: lesser beast totem'), (7, 'Skald\'s Vigor; Haste, Good Hope'), (9, 'Toughness; rage power: beast totem'),
                   (10, 'Freedom of Movement'), (11, 'Discordant Voice; wild shape 2/day'), (12, 'Rage power: greater beast totem'),
                   (13, 'Greater Skald\'s Vigor; Heroism, Greater'), (15, 'Iron Will; rage power: increased damage reduction'),
                   (16, 'Heroes\' Feast'), (17, 'Reckless Rage; wild shape 3/day'), (18, 'Rage power: fearless rage'),
                   (19, 'Extra Performance'), (20, 'Master skald')],
           items=[('[[Amulet of Mighty Fists]]', 'for your natural attacks in animal form'), ('Wild armor', 'keeps its bonus in animal form'),
                  ('[[Headband of Alluring Charisma]]', '')],
           weak=['No spell kenning, no uncanny dodge. Gear melds in animal form unless it has the wild ability.',
                 'An ally wearing a belt of giant strength gets no extra Str from the bull: pick the bear (Con) for that party.'],
           eitr='Power Attack is removed (Risky Strike is free): take Combat Reflexes at 3rd.', ask=[ask['eitr']], classes=S)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Battle Scion', rating=4, tags=['teamwork', 'melee', 'party rage'],
           pitch='Teamwork feats for everyone. At each rage power level you can take a combat or teamwork feat and grant it to every raging ally '
                 'who meets its prerequisites: the whole party flanks for +4 and an extra 1d6.',
           online='3rd (Precise Strike for the party); 6th (Outflank); 9th (Paired Opportunists).',
           round='Start the song, pay 2 rounds a round while you grant the teamwork feats, and set up flanks with the fighter and the rogue.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 16, Dex 13, Con 14, Int 10, Wis 10, Cha 17 (15 + 2).'),
                  ('Archetype', '[[Battle Scion]] (no dirge, no song of the fallen, no master skald).'),
                  ('Battle prowess', '[[Precise Strike]] (3rd), [[Outflank]] (6th), [[Paired Opportunists]] (9th), [[Beast Totem, Lesser]] '
                                     'as a rage power (12th) or another feat, [[Coordinated Charge]] (15th).'),
                  ('Feats', '[[Lingering Performance]], [[Improved Initiative]], [[Power Attack]], [[Furious Focus]], [[Combat Reflexes]], '
                            '[[Extra Performance]], [[Discordant Voice]].'),
                  ('Spells', '[[Grease]], [[Saving Finale]], [[Heroism]], [[Mirror Image]], [[Haste]], [[Good Hope]], [[Freedom of Movement]], '
                             '[[Heroism, Greater]].')],
           levels=[(1, 'Lingering Performance, Improved Initiative (human); Grease, Saving Finale'),
                   (3, 'Power Attack; Precise Strike (archetype: battle prowess)'), (4, 'Heroism, Mirror Image'), (5, 'Furious Focus'),
                   (6, 'Outflank (archetype: battle prowess)'), (7, 'Combat Reflexes; Haste, Good Hope'),
                   (9, 'Extra Performance; Paired Opportunists (archetype: battle prowess)'), (10, 'Song of questing; Freedom of Movement'),
                   (11, 'Discordant Voice'), (12, 'Rage power: increased damage reduction'), (13, 'Improved Critical (falchion); Heroism, Greater'),
                   (15, 'Toughness; Coordinated Charge (archetype: battle prowess)'), (17, 'Skald\'s Vigor'), (18, 'Rage power: internal fortitude'),
                   (19, 'Extra Performance'), (20, 'Once and future scion')],
           items=[('Falchion', ''), ('[[Mithral]] [[Breastplate]]', ''), ('[[Headband of Alluring Charisma]]', 'rounds: the feats cost 2 a round')],
           weak=['Granting feats doubles the song\'s cost: Extra Performance and Lingering Performance matter.',
                 'Allies must meet each feat\'s prerequisites (Dex 13 for Precise Strike).'],
           eitr='Power Attack is removed (Risky Strike is free): take Iron Will at 3rd.', ask=[ask['eitr']], classes=S)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Hunt Caller', rating=3, tags=['shapechanger', 'party rage', 'exploration'],
           pitch='Your song turns the party into animals for an hour (beast shape I at 6th, up to beast shape III at 18th), gives everyone scent '
                 'and low-light vision, and adds druid spells to your list.',
           online='2nd (song of the senses); 6th (call of the wild, scent for all).',
           round='Before the fight: call of the wild on the martial allies (a round of song each, for an hour). In the fight: start inspired rage '
                 'and attack with natural weapons. Casters stay in their own shape.',
           build=[('Race', '[[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 10, Wis 10, Cha 15.'),
                  ('Archetype', '[[Hunt Caller]] (no spell kenning; no rage powers at 6th and 18th).'),
                  ('Rage powers', '[[Swift Foot]], scent (6th, archetype), [[Primal Scent]], [[Internal Fortitude]], [[Increased Damage Reduction]].'),
                  ('Druid spells', '[[Barkskin]] and [[Lesser Restoration]] (5th), [[Flame Strike]] and [[Freedom of Movement]] (11th), '
                                   '[[Stoneskin]] and [[Wall of Thorns]] (17th): check each against your castable level.'),
                  ('Feats', '[[Lingering Performance]], [[Improved Initiative]], [[Power Attack]], [[Furious Focus]], [[Skald\'s Vigor]], '
                            '[[Discordant Voice]], [[Greater Skald\'s Vigor]].')],
           levels=[(1, 'Lingering Performance; Saving Finale, Grease'), (2, 'Song of the senses'), (3, 'Power Attack; rage power: swift foot'),
                   (4, 'Heroism, Mirror Image'), (5, 'Furious Focus; wilderness magic (two druid spells)'),
                   (6, 'Call of the wild (beast shape I, Small); scent for all (archetype)'), (7, 'Skald\'s Vigor; Haste'),
                   (9, 'Toughness; rage power: primal scent'), (10, 'Call of the wild (Medium)'), (11, 'Discordant Voice; wilderness magic'),
                   (12, 'Rage power: internal fortitude'), (13, 'Greater Skald\'s Vigor; Heroism, Greater'), (14, 'Beast shape II forms'),
                   (15, 'Iron Will; rage power: increased damage reduction'), (17, 'Extra Performance; wilderness magic'),
                   (18, 'Beast shape III forms'), (19, 'Lightning Reflexes'), (20, 'Master skald')],
           items=[('Wild armor', ''), ('[[Amulet of Mighty Fists]]', 'natural attacks'), ('[[Headband of Alluring Charisma]]', '')],
           weak=['Call of the wild costs a round of song per ally per hour and stops casting for anyone in animal form.',
                 'Loses spell kenning, two rage powers and song of the fallen.'],
           eitr='Power Attack is removed (Risky Strike is free): take Combat Reflexes at 3rd.', ask=[ask['eitr']], classes=S)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Herald of the Horn', rating=3, tags=['spells', 'support', 'sonic'],
           pitch='A horn in one hand, a longsword in the other: your horn is a bonded object, sonic spells cast through it get +1 to +3 DC, and from '
                 '11th it blasts like a horn of blasting. The celestial totem line makes every heal on a raging ally bigger.',
           online='1st (arcane bond); 5th (rousing retort); 7th (horn call); 11th (crumbling blast).',
           round='Start the song (the horn is your instrument), then a sonic spell through the horn or a buff. Rousing retort when allies are '
                 'charmed or frightened.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 14, Dex 12, Con 14, Int 10, Wis 10, Cha 19 (17 + 2).'),
                  ('Archetype', '[[Herald of the Horn]] (no spell kenning, no lore master).'),
                  ('Rage powers', '[[Celestial Totem, Lesser]], [[Energy Resistance]], [[Celestial Totem]], [[Celestial Totem, Greater]], '
                                  '[[Increased Damage Reduction]], [[Fearless Rage]].'),
                  ('Feats', '[[Lingering Performance]], [[Improved Initiative]], [[Spell Focus]] (evocation), [[Extend Spell]], [[Toughness]], '
                            '[[Discordant Voice]], [[Greater Spell Focus]].'),
                  ('Spells', '[[Chord of Shards]], [[Cure Light Wounds]], [[Heroism]], [[Blistering Invective]], [[Thundering Drums]], [[Haste]], '
                             '[[Shout]], [[Cure Critical Wounds]], [[Cure Light Wounds, Mass]], [[Shout, Greater]].')],
           levels=[(1, 'Lingering Performance, Improved Initiative (human); arcane bond (horn); Chord of Shards, Cure Light Wounds'),
                   (3, 'Spell Focus (evocation); rage power: lesser celestial totem'), (4, 'Heroism, Blistering Invective'),
                   (5, 'Extend Spell; rousing retort'), (6, 'Rage power: energy resistance (fire)'), (7, 'Toughness; horn call +1 DC; Haste, Thundering Drums'),
                   (9, 'Iron Will; rage power: celestial totem'), (10, 'Shout, Cure Critical Wounds'), (11, 'Discordant Voice; crumbling blast'),
                   (12, 'Rage power: greater celestial totem'), (13, 'Greater Spell Focus (evocation); horn call +2; Cure Light Wounds, Mass'),
                   (15, 'Combat Casting; rage power: increased damage reduction'), (16, 'Shout, Greater'), (17, 'Extra Performance; greater horn of blasting'),
                   (18, 'Rage power: fearless rage'), (19, 'Skald\'s Vigor; horn call +3'), (20, 'Master skald')],
           items=[('Horn (bonded)', 'enchant it like a bonded object'), ('[[Headband of Alluring Charisma]]', ''), ('[[Mithral]] [[Breastplate]]', '')],
           weak=['The bard list has few sonic spells: the DC bonus covers a handful.', 'One hand is always on the horn when you cast.'],
           eitr='', classes=S)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Warlord', rating=3, tags=['intimidate', 'leadership', 'melee'],
           pitch='A heavy flail and a terrifying presence: Intimidating Prowess free, Dazzling Display and Shatter Defenses for the whole battlefield, '
                 'Leadership at 7th, and a song that makes your followers fear you more than the enemy.',
           online='1st (Intimidating Prowess); 7th (Dazzling Display and Leadership); 11th (Shatter Defenses).',
           round='Start the song, then Dazzling Display to shake every foe within 30 ft.; shaken foes are flat-footed to you with Shatter Defenses. '
                 'Intimidating glare for the ones you missed.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14.'),
                  ('Archetype', '[[Warlord]] (Leadership: Ask Your GM).'),
                  ('Rage powers', '[[Intimidating Glare]], [[Battle Roar]], [[Internal Fortitude]], [[Fearless Rage]], '
                                  '[[Increased Damage Reduction]], [[Mighty Swing]].'),
                  ('Feats', '[[Intimidating Prowess]] (archetype), [[Improved Initiative]], [[Power Attack]], [[Weapon Focus]] (heavy flail), '
                            '[[Dazzling Display]], [[Shatter Defenses]], [[Discordant Voice]].'),
                  ('Spells', '[[Grease]], [[Saving Finale]], [[Heroism]], [[Blistering Invective]], [[Haste]], [[Good Hope]], [[Freedom of '
                             'Movement]], [[Heroism, Greater]].')],
           levels=[(1, 'Improved Initiative; Intimidating Prowess (archetype); Grease, Saving Finale'), (2, 'Unshakable'),
                   (3, 'Power Attack; rage power: intimidating glare'), (4, 'Heroism, Blistering Invective'), (5, 'Weapon Focus (heavy flail); fear me'),
                   (6, 'Rage power: battle roar'), (7, 'Dazzling Display; Leadership (archetype); Haste, Good Hope'), (8, 'Intimidated push'),
                   (9, 'Furious Focus; rage power: internal fortitude'), (10, 'Freedom of Movement'), (11, 'Shatter Defenses'),
                   (12, 'Rage power: fearless rage'), (13, 'Discordant Voice; Heroism, Greater'), (15, 'Improved Critical (heavy flail); rage power: increased damage reduction'),
                   (17, 'Toughness'), (18, 'Rage power: mighty swing'), (19, 'Iron Will'), (20, 'Master skald')],
           items=[('Heavy flail', ''), ('[[Mithral]] [[Breastplate]]', ''), ('[[Belt of Giant Strength]]', 'Intimidate too')],
           weak=['Mind-affecting fear fails on undead, constructs and fear-immune foes.', 'Leadership is often banned.'],
           eitr='Power Attack is removed (Risky Strike is free): take Combat Reflexes at 3rd. Weapon Focus covers all flails.',
           ask=[ask['leadership'], ask['eitr']], classes=S)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Dragon Disciple', rating=3, tags=['multiclass', 'melee'],
           pitch='Skald 5, dragon disciple 10, skald 5. Strength and Constitution boosts, natural armor, a bite, a breath weapon, wings and '
                 'dragon form, while your spells keep advancing at 7 of 10 levels. The song stays at a 10th-level skald\'s numbers.',
           online='6th (dragon disciple 1); strong at 9th (+4 Str) and 14th (wings).',
           round='Start the song, then full attack with the greatsword and bite; breath weapon on a crowd. Fly from 14th.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 16, Dex 13, Con 14, Int 10, Wis 10, Cha 17 (15 + 2).'),
                  ('Class', 'Skald 5 / [[Dragon Disciple]] 10 / skald 5. Caster level 17 at 20th. Knowledge (arcana) 5 ranks and Draconic by 5th.'),
                  ('Rage powers', '[[Beast Totem, Lesser]] (3rd), [[Beast Totem]] (skald 6, character 16), [[Internal Fortitude]] (skald 9, character 19).'),
                  ('Feats', '[[Lingering Performance]], [[Improved Initiative]], [[Power Attack]], [[Furious Focus]], [[Skald\'s Vigor]], '
                            '[[Vital Strike]], [[Improved Critical]], [[Discordant Voice]]; bloodline feats [[Great Fortitude]], [[Toughness]], '
                            '[[Blind-Fight]].')],
           levels=[(1, 'Lingering Performance, Improved Initiative (human); skald 1'), (3, 'Power Attack; rage power: lesser beast totem'),
                   (5, 'Furious Focus; spell kenning; skald 5'), (6, 'Dragon disciple 1: blood of dragons, natural armor +1'),
                   (7, 'Skald\'s Vigor; Great Fortitude (bonus: bloodline feat); +2 Str, bite'), (8, 'Breath weapon'),
                   (9, 'Iron Will; +2 Str'), (10, 'Toughness (bonus: bloodline feat); blindsense'), (11, 'Vital Strike; +2 Con'),
                   (12, 'Dragon form'), (13, 'Improved Critical (greatsword); Blind-Fight (bonus: bloodline feat)'), (14, 'Wings'),
                   (15, 'Reckless Rage; dragon disciple 10'), (16, 'Skald 6: rage power: beast totem'), (17, 'Discordant Voice'),
                   (19, 'Extra Performance; skald 9: rage power: internal fortitude'), (20, 'Skald 10: dirge of doom; caster level 17')],
           items=[('Greatsword', ''), ('[[Mithral]] [[Breastplate]]', 'skald spells have no failure in it'), ('[[Belt of Physical Might]]', '')],
           weak=['No master skald, no song of the fallen, and the song and rage powers stop at a 10th-level skald\'s.',
                 'Spell kenning and DR grow slowly.'],
           eitr='Power Attack is removed (Risky Strike is free): take Combat Reflexes at 3rd. The draconic bloodline feat list\'s Power Attack has no swap.',
           ask=[ask['eitr']], classes=[['Skald', 10], ['Dragon Disciple', 10]],
           sequence=[['Skald', 5], ['Dragon Disciple', 10], ['Skald', 5]])
