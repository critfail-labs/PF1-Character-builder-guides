"""Bard tome: spells 0 to 6. Rated spells first at each level, then every other spell on the bard list by name."""


def spells(g, ask):
    c = g.chapter('Spells, 0 to 6th Level', 'Every spell on the bard list: the ones worth a spell known rated, the rest listed', key='spells')
    c.bottom('A bard knows few spells, so each one must earn its place. Party buffs ([[Heroism]], [[Haste]], [[Good Hope]]), control '
             '([[Grease]], [[Glitterdust]], [[Hold Person]], [[Confusion]]) and the immediate-action rescue spells ([[Saving Finale]], '
             '[[Gallant Inspiration]]) come first. Leave situational spells to scrolls and Use Magic Device.')
    c.p('Each level starts with the rated spells, best first. After the table, every other spell on the bard list at that level appears by name with a '
        'link to its rules, so nothing is missing. Many bard spells are finales: they need a performance running and end it when cast.', 'small')
    c.p('Build Path tags in the notes: **buff** maestro, **ench** enchanter, **ctrl** controller, **melee** dervish or duelist, **arch** archer, '
        '**face** face and infiltrator, **heal** healer.', 'small')
    c.spells(0, '''
4 | Detect Magic | Identify items and find auras. The spell you will cast most. |
4 | Prestidigitation | Small utility effects that solve a dozen problems a day. |
3 | Message | Silent party chatter in combat or on a stealth mission. |
3 | Mage Hand | Move small objects at range. |
3 | Ghost Sound | Distractions and cheap illusions. **face** |
3 | Light | Light without a torch in hand. |
2 | Lullaby | –5 Perception and –2 on Will saves against sleep in a 10-ft. burst. |
2 | Summon Instrument | Only if you lose your instrument. |
2 | Daze | One humanoid of 4 HD or less loses its action. Weak after the first levels. |
2 | Read Magic | Needed for unknown scrolls. |
''')
    c.spells(1, '''
5 | Grease | Reflex or fall; no spell resistance on the area version. Useful at every level. **ctrl** |
5 | Hideous Laughter | One creature falls prone laughing and loses its actions (Will negates). The enchanter's opener. **ench** |
4 | Saving Finale | Immediate action: when an ally affected by your performance fails a save, end the performance and it rerolls. **buff** |
4 | Timely Inspiration | Immediate action after an ally fails an attack or skill check: +1 competence per five caster levels (max +3), retroactively. **buff** |
4 | Vanish | Invisibility for 1 round per level (up to 5 rounds). A cheap escape. |
3 | Moment of Greatness | An ally with a morale bonus doubles it on one roll. Pairs with [[Heroism]] and [[Good Hope]]. **buff** |
3 | Heightened Awareness | +2 Perception and trained Knowledge checks; dismiss it for +4 on initiative. |
3 | Liberating Command | Immediate action: an ally makes an Escape Artist check with a big bonus to escape a grapple or bindings. |
3 | Cure Light Wounds | In-combat healing; a wand is cheaper. **heal** |
3 | Charm Person | Social control for the face. **face** |
3 | Silent Image | Flexible visual illusion. |
3 | Feather Fall | Immediate action; saves lives. |
3 | Disguise Self | Infiltration. **face** |
2 | Adoration | +2 morale on Diplomacy to influence creatures. **face** |
2 | Sleep | Only low Hit Dice; falls off fast. |
2 | Ear-Piercing Scream | Small sonic damage and a daze. |
''')
    c.spells(2, f'''
5 | Heroism | +2 morale on attacks, saves and skill checks for 10 minutes per level. Stacks with inspire courage. **buff** |
5 | Glitterdust | Blinds in an area (Will negates) and reveals invisible creatures. No spell resistance. **ctrl** |
4 | Hold Person | Paralyses a humanoid (Will negates, new save each round). **ench** |
4 | Gallant Inspiration | Immediate action: +2d4 on an ally's failed attack roll or skill check. **buff** |
4 | Mirror Image | Strong defence for a bard in melee or when targeted. **melee** |
4 | Invisibility | Scouting and escape. |
4 | Unadulterated Loathing | The target must stay 60 ft. away from a creature you choose (Will negates). Keeps a brute off the wizard for a day per level. **ench** |
3 | Reckless Infatuation | The target must stay within 30 ft. of a creature you choose (Will negates). **ench** |
3 | Suggestion | Social control without a performance. **face** |
3 | Cacophonous Call | The target is nauseated (Will negates). **ench** |
3 | Hypnotic Pattern | Fascinates creatures by Hit Dice; a bard performs as the verbal component. |
4 | Allegro | [[Haste]] on yourself while you maintain a performance; dismiss it to reroll a Reflex save or Dex-based check. A 2nd-level self-haste for the melee bard. **melee** |
3 | Heroic Fortune | The target gains a hero point it must spend before the spell ends. Only with hero points (they are in use at Gambit, HOUSE RULE). |
3 | Cure Moderate Wounds | More healing. **heal** |
3 | Blistering Invective | Intimidate all foes within 30 ft.; the shaken ones catch fire. |
3 | Silence | Shuts down enemy casters, and your own audible performance. |
3 | Cat's Grace | +4 Dex for a finesse ally or yourself. **melee** |
3 | Eagle's Splendor | +4 Cha for you or a sorcerer. |
3 | Pilfering Hand | Steal or disarm at range. |
3 | Daze Monster | Daze one living creature of 6 HD or less. |
2 | Tongues | Speak any language. |
2 | Path of Glory | Glowing squares that heal allies who end their turn in them. **heal** |
''')
    c.spells(3, '''
5 | Haste | One extra attack on a full attack, +1 on attack, AC and Reflex and +30 ft. speed for the party. The bard's best spell. **buff** |
5 | Good Hope | +2 morale on attacks, saves, skill checks, ability checks and weapon damage for the party. Stacks with inspire courage. **buff** |
4 | Confusion | Area confusion (Will negates). **ench** |
4 | Slow | Area slow (Will negates). **ctrl** |
4 | Dispel Magic | Removes buffs and debuffs. |
4 | Displacement | 50% miss chance for an ally. |
4 | Arcane Concordance | Arcane spells cast by allies inside the 10-ft. emanation get +1 DC and a free Enlarge, Extend, Silent or Still effect with no level increase. Needs a spent wand. Great beside a wizard or sorcerer. |
3 | Charm Monster | Charm person for any creature. **face** |
3 | Deep Slumber | Sleep up to 10 HD. |
3 | Reviving Finale | Swift action: end your performance and allies within 20 ft. heal 2d6. **heal** |
3 | Thundering Drums | 1d8 sonic per level (max 5d8) and prone in a 15-ft. cone (Fortitude partial). |
4 | Exquisite Accompaniment | A phantom instrument maintains your performance without spending rounds. **buff** |
3 | Crushing Despair | Cone debuff: –2 on attacks, damage, saves and checks. |
3 | Cure Serious Wounds | More healing. **heal** |
3 | Major Image | Illusion with sound and smell. |
3 | See Invisibility | Find invisible creatures. |
3 | Purging Finale | End a performance to free an ally from one condition (cowering, dazzled, exhausted, paralyzed, shaken or stunned). |
3 | Haunting Choir | Creatures within 30 ft. of the choir take –2 on attack rolls and more from wracking pain (Will negates). |
2 | Glibness | Huge Bluff bonus out of combat. **face** |
2 | Scrying | Spy at a distance. |
''')
    c.spells(4, '''
5 | Dimension Door | Escape or reposition. |
5 | Invisibility, Greater | Invisibility that does not end when you attack. |
4 | Virtuoso Performance | Two performances at once (3 rounds per round). Inspire courage plus dirge of doom. **buff** |
4 | Freedom of Movement | Immunity to grapples and paralysis. |
4 | Hold Monster | Hold person for any creature. **ench** |
4 | Dominate Person | Long-term control of a humanoid. **ench** |
4 | Break Enchantment | Ends curses, petrification and transformations. |
4 | Daze, Mass | Daze several creatures (Will negates). **ench** |
3 | Shout | Cone of sonic damage and deafness. |
3 | Heroic Finale | End a performance to give one ally a move or standard action. **buff** |
3 | Rainbow Pattern | Fascinates many creatures. |
3 | Shadow Conjuration | Mimic conjuration spells. |
4 | Dance of a Hundred Cuts | Morale bonus of +1 per 3 caster levels on melee attacks, melee damage, Acrobatics and AC while you keep moving or attacking. **melee** |
3 | Cure Critical Wounds | More healing. **heal** |
2 | Modify Memory | Social control. **face** |
''')
    c.spells(5, '''
5 | Heroism, Greater | +4 morale on attacks, saves and skill checks, fear immunity and temporary hit points. **buff** |
5 | Dispel Magic, Greater | Area or targeted dispel. |
4 | Stunning Finale | End a performance to stun up to three creatures for a round (staggered on a save). **ench** |
4 | Suggestion, Mass | Many suggestions at once. **face** |
4 | Song of Discord | Enemies attack each other. **ench** |
4 | Mislead | Invisibility plus an illusory double. |
4 | Bard's Escape | Move yourself and willing allies to any spaces within range. |
4 | Unshakable Zeal | +4 morale on the next attempt after any failed attack, save or check. **buff** |
3 | Phantasmal Web | Those who fail to disbelieve are caught as in a web and may be nauseated. **ctrl** |
3 | Cacophonous Call, Mass | Nauseate several creatures. **ench** |
3 | Shadow Evocation | Mimic evocation spells. |
3 | Cure Light Wounds, Mass | Party healing. **heal** |
3 | Frozen Note | Paralyses every creature within 30 ft., friend and foe, while you hold the note and do nothing else. |
3 | Seeming | Disguise the party. **face** |
2 | Joyful Rapture | Frees allies from harmful emotion effects and cures mental ability damage. |
2 | Dream | Message anywhere. |
''')
    c.spells(6, '''
5 | Irresistible Dance | Touch: the target can do nothing but dance, takes –4 AC and –10 Reflex and provokes attacks of opportunity (Will partial). **ench** |
4 | Brilliant Inspiration | The subject rolls two d20s on attacks, ability and skill checks and takes the better, until it rolls a natural 20. **buff** |
4 | Heroes' Feast | Party-wide immunity and bonuses for 12 hours. **buff** |
4 | Song of Discord, Greater | Affected creatures attack the nearest target each round, with +4 Str. **ench** |
4 | Charm Monster, Mass | Charm many creatures. **face** |
4 | Dance of a Thousand Cuts | The 4th-level dance with bigger bonuses. **melee** |
3 | Shout, Greater | A large sonic cone. |
3 | Project Image | Cast through an illusory double. |
3 | Deadly Finale | End a performance: 2d8 sonic and 3d6 bleed to one creature per 3 levels. |
3 | Cure Moderate Wounds, Mass | Party healing. **heal** |
4 | Overwhelming Presence | One creature per level prostrates itself and is helpless (Will negates; a new save each round). **ench** |
3 | Veil | Disguise many creatures. **face** |
2 | Euphoric Tranquility | A creature becomes helpful and peaceful. |
2 | Geas/Quest | Long-term control. |
2 | Find the Path | Navigation. |
''')
