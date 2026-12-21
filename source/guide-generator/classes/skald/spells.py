"""Skald tome: bard spells 0 to 6, rated for a skald. Rated spells first at each level, then every other spell on the list by name.

Spell facts come from the spell texts in builder-ref. The skald casts from the bard list (class text); a raging song counts as bardic
performance for any effect that affects bardic performances, so the finale spells and allegro work during a raging song.
"""


def spells(g, ask):
    c = g.chapter('Spells, 0 to 6th Level', 'Every spell on the bard list: the ones worth a skald\'s spell known rated, the rest listed',
                  key='spells')
    c.bottom('A skald knows few spells and gets 3rd-level spells only at 7th, so each pick must earn its place. Buffs that stack with inspired '
             'rage come first ([[Haste]], [[Good Hope]], [[Heroism]]), then the finales that use your song ([[Saving Finale]]), a little '
             'control ([[Grease]], [[Glitterdust]], [[Hold Person]]) and defenses for a front-liner ([[Mirror Image]], [[Displacement]]). '
             'Spell kenning covers the cleric and wizard spells you lack.')
    c.p('Each level starts with the rated spells, best first. After the table, every other spell on the bard list at that level appears by name '
        'with a link to its rules, so nothing is missing. Finale spells need a bardic performance running and end it: a raging song counts. '
        'Tags: **song** uses or needs your song, **melee** for a front-line skald, **ctrl** control, **heal** healing.', 'small')
    c.spells(0, '''
4 | Detect Magic | Identify items and find auras. |
3 | Prestidigitation | Small utility effects all day. |
3 | Message | Silent party chatter. |
3 | Light | Light without a torch in hand. |
3 | Mage Hand | Move small objects at range. |
2 | Resistance | +1 on saves for a minute, before a known fight. |
2 | Ghost Sound | Distractions. |
2 | Read Magic | Unknown scrolls. |
2 | Mending | Repair gear. |
2 | Daze | One humanoid of 4 HD or less loses its action. Weak after the first levels. |
''')
    c.spells(1, '''
5 | Saving Finale | Immediate action: when an ally in your song fails a save, end the song and the ally rerolls. Restart the song next turn. **song** |
5 | Grease | Reflex or fall; no spell resistance on the area version. Useful at every level. **ctrl** |
4 | Hideous Laughter | One creature falls prone laughing and loses its actions (Will negates). **ctrl** |
4 | Timely Inspiration | Immediate action after an ally fails an attack or skill check: a retroactive competence bonus. |
4 | Cure Light Wounds | In-combat healing; a wand is cheaper. The class text calls the skald a healer out of combat. **heal** |
3 | Heightened Awareness | +2 Perception and trained Knowledge; dismiss it for +4 initiative. |
3 | Vanish | Invisibility for a few rounds. A cheap escape. |
3 | Feather Fall | Immediate action; saves lives. |
3 | Liberating Command | Immediate action: an ally makes an Escape Artist check with a big bonus to escape a grapple. |
3 | Charm Person | Social control out of combat. |
3 | Moment of Greatness | An ally with a morale bonus doubles it on one roll. Inspired rage gives morale bonuses. **song** |
2 | Chord of Shards | A small sonic cone. |
2 | Ear-Piercing Scream | Small sonic damage and a daze. |
2 | Sleep | Only low Hit Dice; falls off fast. |
2 | Confusion, Lesser | One creature is confused for a round. |
''')
    c.spells(2, '''
5 | Heroism | +2 morale on attacks, saves and skill checks for 10 minutes a level. The attack bonus stacks with inspired rage\'s Str (the Will bonus doesn\'t). |
5 | Glitterdust | Blinds in an area (Will negates) and reveals invisible creatures. No spell resistance. **ctrl** |
4 | Mirror Image | A front-liner\'s best defense spell. **melee** |
4 | Allegro | Haste on yourself while you keep a performance going (your song counts); dismiss it to reroll a Reflex save or Dex check. Self-haste at 4th. **song** **melee** |
4 | Hold Person | Paralyses a humanoid (Will negates, a new save each round). Your raging allies get easy hits. **ctrl** |
4 | Gallant Inspiration | Immediate action: +2d4 on an ally\'s failed attack roll or skill check. |
4 | Blistering Invective | Intimidate every foe within 30 ft.; the shaken ones catch fire. Intimidate is a class skill. **melee** |
3 | Cure Moderate Wounds | More healing. **heal** |
3 | Invisibility | Scouting and escape. |
3 | Cacophonous Call | The target is nauseated (Will negates). **ctrl** |
3 | Silence | Shuts down enemy casters, and your own song: every skald spell has a verbal component. |
3 | Cat\'s Grace | +4 Dex for an archer ally or the urban skald. |
3 | Eagle\'s Splendor | +4 Cha for you: DCs and song rounds. |
3 | Heroic Fortune | The target gains a hero point it must spend before the spell ends. Only with hero points. |
2 | Rage | Morale Str, Con and Will like inspired rage. Rages don\'t stack (official FAQ), so it adds nothing to your song. |
2 | Tongues | Speak any language. |
2 | Daze Monster | Daze one living creature of 6 HD or less. |
''')
    c.spells(3, '''
5 | Haste | One more attack on a full attack, +1 on attack, AC and Reflex and +30 ft. speed for the party. From 7th, start the song and cast it in one turn. |
5 | Good Hope | +2 morale on attacks, saves, skill checks, ability checks and weapon damage for the party. Stacks with inspired rage except on Will. |
4 | Displacement | 50% miss chance for you or an ally. **melee** |
4 | Slow | Area slow (Will negates). **ctrl** |
4 | Dispel Magic | Removes buffs and debuffs. |
4 | Confusion | Area confusion (Will negates). **ctrl** |
3 | Cure Serious Wounds | More healing. **heal** |
3 | Reviving Finale | End your song: allies within 20 ft. heal 2d6. **song** **heal** |
3 | Purging Finale | End your song to free an ally from one condition. **song** |
3 | Exquisite Accompaniment | A phantom instrument keeps a performance going without spending rounds. **song** |
3 | Thundering Drums | Sonic damage and prone in a 15-ft. cone (Fortitude partial). |
3 | See Invisibility | Find invisible foes. |
3 | Remove Curse | Answers a curse. |
3 | Charm Monster | Charm for any creature. |
2 | Deep Slumber | Sleep up to 10 HD. |
2 | Invisibility Sphere | Hides the party. |
''')
    c.spells(4, '''
5 | Freedom of Movement | Immunity to grapples and paralysis. A front-liner\'s best 4th. **melee** |
5 | Dimension Door | Escape or reposition. |
4 | Invisibility, Greater | Invisibility that does not end when you attack. **melee** |
4 | Heroic Finale | End your song to give one ally a move or standard action. **song** |
4 | Dance of a Hundred Cuts | A morale bonus on melee attack, melee damage, Acrobatics and AC while you keep moving or attacking. **melee** |
4 | Hold Monster | Hold person for any creature. **ctrl** |
4 | Break Enchantment | Ends curses, petrification and transformations. |
3 | Cure Critical Wounds | More healing. **heal** |
3 | Virtuoso Performance | Run two performances at once for 3 rounds of song a round: inspired rage and a masterpiece. **song** |
3 | Shout | A cone of sonic damage and deafness. |
3 | Daze, Mass | Daze several creatures (Will negates). **ctrl** |
''')
    c.spells(5, '''
5 | Heroism, Greater | +4 morale on attacks, saves and skill checks, fear immunity and temporary hit points. |
4 | Dispel Magic, Greater | Area or targeted dispel. |
4 | Unshakable Zeal | +4 morale on the next attempt after any failed attack, save or check. |
4 | Cure Light Wounds, Mass | Party healing. **heal** |
4 | Stunning Finale | End your song to stun up to three creatures for a round. **song** **ctrl** |
3 | Song of Discord | Enemies attack each other. **ctrl** |
3 | Mislead | Invisibility plus an illusory double. |
3 | Bard\'s Escape | Move yourself and willing allies to spaces within range. |
3 | Shadow Walk | Fast travel. |
''')
    c.spells(6, '''
5 | Brilliant Inspiration | The subject rolls twice on attacks, ability checks and skill checks until it rolls a natural 20. Put it on the party\'s best hitter. |
5 | Heroes\' Feast | An hour\'s feast: cures sickness and nausea, neutralizes poison, removes disease and gives temporary hit points. |
4 | Dance of a Thousand Cuts | Dance of a hundred cuts plus haste on yourself. **melee** |
4 | Irresistible Dance | The subject can only dance: –4 AC, –10 Reflex, no shield. **ctrl** |
4 | Cure Moderate Wounds, Mass | Party healing. **heal** |
3 | Cat\'s Grace, Mass | Cat\'s grace for several allies. |
3 | Eagle\'s Splendor, Mass | Eagle\'s splendor for several allies. |
3 | Shout, Greater | 10d6 sonic in a cone, stunned and deafened (Fortitude partial). |
3 | Deadly Finale | End your song: 2d8 sonic and bleed on several foes. **song** |
2 | Dirge of the Victorious Knights | Spectral knights ride down a line of foes, 1d6 a caster level, half cold. |
''')
