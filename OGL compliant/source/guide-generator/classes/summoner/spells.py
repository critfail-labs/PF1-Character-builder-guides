"""Summoner tome: spells 0 to 6th. The Unchained summoner list (the default) is rated level by level; every other Unchained spell follows by
name (added by the generator). Then the Core (Advanced Player's Guide) list's differences, worked out from the two lists in builder-ref
(spell levels "summoner" and "summoner (unchained)").

Each note was written from the spell's text in builder-ref (bq.py get NAME --type spell --text).
"""

SM = 'db=Summon Monster {n} (Summon Monster {r})'


def spells(g, ask):
    c = g.chapter('Spells, 0 to 6th Level', 'The Unchained summoner list rated by level, then the Core list\'s differences', key='spells')
    c.bottom('You know few spells, so each pick must earn its place. Buffs for the eidolon and the party ([[Enlarge Person]], [[Haste]], '
             '[[Greater Invisibility]], [[Heroism]], [[Greater Heroism]]), battlefield control ([[Grease]], [[Glitterdust]], [[Stinking Cloud]], '
             '[[Black Tentacles]], [[Solid Fog]], [[Acid Fog]]), and eidolon care ([[Lesser Rejuvenate Eidolon]], [[Evolution Surge]]). Personal '
             'spells such as [[Shield]], [[Long Arm]] and [[Compel Hostility]] reach the eidolon through share spells.')
    c.p('Each level starts with the rated spells, best first; after the table, every other spell on the Unchained list at that level appears by '
        'name with a link to its rules. A summoner casts 1st-level spells from 1st, 2nd from 4th, 3rd from 7th, 4th from 10th, 5th from 13th and '
        '6th from 16th. Spells known are fixed (two 1st-level spells at 1st), with one swap at 5th and every three levels after. Tags: **buff**, '
        '**ctrl** control, **def** defense, **eid** eidolon care, **move** movement, **blast**, **util** utility, **sum** summoning. *Share* '
        'means a personal spell you can cast on the eidolon with share spells. A spontaneous caster\'s metamagic makes the spell take longer '
        'to cast (a full-round action for a standard-action spell).', 'small')
    c.spells(0, '''
4 | Detect Magic | Find auras and identify items. **util** |
3 | Guidance | +1 on one attack, save or skill check. On the summoner list, not just the cleric's. **buff** |
3 | Resistance | +1 on saves for a minute. **buff** |
3 | Message | Whispered conversation at range, for the party (the eidolon already has telepathy with you). **util** |
3 | Light | A light source for a party without darkvision. **util** |
2 | Mending | Repair small breaks. **util** |
2 | Daze | One humanoid of 4 HD or fewer loses its action (Will negates). **ctrl** |
2 | Acid Splash | 1d3 acid by ranged touch. **blast** |
2 | Mage Hand | Move a small object. **util** |
2 | Read Magic | Read scrolls. **util** |
1 | Open/Close | Open a door at range. **util** |
1 | Arcane Mark | Mark your gear. **util** |
''')
    c.spells(1, f'''
5 | Mage Armor | +4 armor AC for an hour a level. You have no armor proficiency past light; this is your armor. **def** |
5 | Grease | Reflex or fall prone, no spell resistance, and slows movement. The best 1st-level control. **ctrl** |
4 | Enlarge Person | Large size, +2 Str and reach for a humanoid ally. Humanoids only, so not the eidolon: cast it on the party's martial characters. **buff** |
4 | Lesser Rejuvenate Eidolon | Heals the eidolon 1d10 + caster level (max +5). Your eidolon doesn't heal naturally. **eid** | db=Rejuvenate Eidolon, Lesser
4 | Shield | +4 shield AC and immunity to magic missile, a minute a level. *Share*. **def** |
4 | Long Arm | +5 ft. reach for a minute a level. *Share*: more squares threatened for a reach eidolon. **buff** |
4 | Compel Hostility | As an immediate action, a foe that threatens the target and attacks an ally must attack the target instead (Will negates). *Share*: the eidolon tanks for you. **def** |
3 | Protection from Evil | +2 deflection AC and saves against evil, and blocks possession and mental control. **def** |
3 | Daze Monster | One living creature of 6 HD or fewer loses its action (Will negates). **ctrl** |
3 | Expeditious Retreat | +30 ft. speed. *Share*: the eidolon closes faster. **move** |
3 | Magic Fang | +1 on attack and damage with one natural weapon. **buff** |
3 | Barbed Chains | A chain makes an attack or a trip using your BAB and casting modifier. **ctrl** |
3 | Unfetter | The eidolon may go any distance from you without life link penalties. For scouting. **eid** |
3 | Life Conduit | A swift action each round moves 1d6 hit points between you and the eidolon. **eid** |
3 | Snowball | 1d6 cold per level (max 5d6) by ranged touch. Your only real 1st-level damage spell. **blast** |
3 | Glue Seal | A sticky area that entangles (Reflex negates). **ctrl** |
3 | Blurred Movement | Blur when you move 10 ft. or more on your turn. **def** |
3 | Stone Shield | Cover (+4 AC, +2 Reflex) against one foe until your next turn. **def** |
2 | Summon Monster I | You have this as a spell-like ability already. **sum** | {SM.format(n=1, r='I')}
2 | Reduce Person | Small size for an ally who needs to fit or hide. **util** |
2 | Corrosive Touch | 1d4 acid per level (max 5d4) by touch. **blast** |
2 | Obscuring Mist | Concealment fog around you. **def** |
2 | Feather Fall | An immediate action to stop a fall. **util** |
2 | Unseen Servant | Carry and fetch. **util** |
2 | Identify | +10 to identify items with detect magic. **util** |
2 | Endure Elements | Ignore hot and cold weather. **util** |
2 | Ray of Sickening | Sickened by ranged touch (Fortitude negates). **ctrl** |
2 | Infernal Healing | Fast healing 1 for a minute. **eid** |
''')
    c.spells(2, f'''
5 | Glitterdust | Blinds creatures in an area (Will negates) and reveals invisible ones. **ctrl** |
4 | Lesser Evolution Surge | One evolution of up to 2 points for a minute a level: flight, energy attacks or another pair of claws for the fight. **eid** | db=Evolution Surge, Lesser
4 | Bull's Strength | +4 Str. On the eidolon or a martial ally. **buff** |
4 | Invisibility | Scout or reposition; the eidolon's invisible charge. **def** |
4 | Create Pit | A 10-ft. pit that drops a foe out of the fight (Reflex negates). **ctrl** |
3 | Summon Eidolon | Summon the eidolon for 1 minute a level with a 1-round casting, when you lack the minute for the ritual. **eid** |
3 | Blur | 20% miss chance. **def** |
3 | Cat's Grace | +4 Dex. **buff** |
3 | Bear's Endurance | +4 Con: more hit points for the eidolon or you. **buff** |
3 | Eagle's Splendor | +4 Cha: your DCs and summon monster uses don't change after the morning, but Use Magic Device does. **buff** |
3 | Resist Energy | Resistance 10 against one energy. **def** |
3 | Protection from Arrows | DR 10/magic against ranged weapons. **def** |
3 | Barkskin | +2 natural armor (more with level). On the eidolon. **buff** |
3 | Levitate | Move yourself or an ally up and down. **move** |
3 | See Invisibility | See invisible foes. **util** |
3 | Lesser Restore Eidolon | Lesser restoration for the eidolon. **eid** | db=Restore Eidolon, Lesser
2 | Summon Monster II | **sum** | {SM.format(n=2, r='II')}
2 | Fog Cloud | Concealment over a wide area. **def** |
2 | Alter Self | Small or Medium humanoid form. **util** |
2 | Spider Climb | Walk on walls. **move** |
2 | Twisted Space | A foe's melee attacks go to random targets it threatens for a round. **ctrl** |
2 | Detect Thoughts | Read surface thoughts. **util** |
2 | Glide | No falling damage, glide forward. **move** |
''')
    c.page_break()  # keeps the "Level 3 spells" heading off the foot of a full page
    c.spells(3, f'''
5 | Haste | An extra attack on a full attack, +1 attack and AC, more speed, for the party and the eidolon. The best 3rd-level spell. **buff** |
5 | Stinking Cloud | A fog bank that nauseates living creatures inside it (Fortitude negates); an Unchained addition. **ctrl** |
4 | Evolution Surge | One evolution of up to 4 points: Large for a fight, or pounce on a quadruped below 7th. **eid** |
4 | Heroism | +2 morale on attacks, saves and skills for 10 minutes a level. **buff** |
4 | Rejuvenate Eidolon | Heals the eidolon 3d10 + caster level (max +10). **eid** |
4 | Slow | Up to one creature a level slowed (Will negates). **ctrl** |
4 | Fly | 60 ft. fly speed. **move** |
3 | Dispel Magic | End an enemy buff or a spell on an ally. **util** |
3 | Displacement | 50% miss chance. *Share*-style choice: cast it on the eidolon. **def** |
3 | Summon Monster IV | A 3rd-level spell: summon two Medium elementals or one strong creature when the eidolon is already out. **sum** | {SM.format(n=4, r='IV')}
3 | Ablative Barrier | +2 armor AC and the first 5 points of each hit become nonlethal. **def** |
3 | Phase Step | Teleport a touched creature to a point you can see. **move** |
3 | Wind Wall | Blocks arrows and small flyers. **def** |
3 | Protection from Energy | Absorbs energy damage. **def** |
3 | Tongues | Speak any language. **util** |
3 | Invisibility Sphere | Invisibility for everyone near the target. **def** |
3 | Greater Magic Fang | +1 per four levels on a natural weapon for an hour a level. **buff** | db=Magic Fang, Greater
3 | Water Breathing | Breathe water. **util** |
2 | Restore Eidolon | Restoration for the eidolon. **eid** |
2 | Devolution | Strip an enemy eidolon's evolutions. Narrow. **ctrl** |
2 | Spiked Pit | A pit with spikes (Reflex negates). **ctrl** |
''')
    c.spells(4, f'''
5 | Greater Invisibility | Invisibility that lasts through attacks: foes lose Dex against the eidolon. **buff** | db=Invisibility, Greater
5 | Black Tentacles | Tentacles grapple every creature in a 20-ft. radius each round. **ctrl** |
5 | Solid Fog | Movement crawls and attacks suffer in a wide area; an Unchained addition. **ctrl** |
4 | Dimension Door | Short teleport for you and touched allies. **move** |
4 | Greater Evolution Surge | Two evolutions totalling up to 6 points. **eid** | db=Evolution Surge, Greater
4 | Stoneskin | DR 10/adamantine. Costly diamond dust. **def** |
4 | Transmogrify | Rebuild the eidolon's evolutions for the day. **eid** |
4 | Summon Monster V | **sum** | {SM.format(n=5, r='V')}
3 | Dimensional Anchor | Stop a foe teleporting. **ctrl** |
3 | Charm Monster | Make one creature friendly. **ctrl** |
3 | Fire Shield | Damage foes who strike you; resist fire or cold. **def** |
3 | Wall of Fire | Damage barrier. **blast** |
3 | Wall of Ice | Barrier or hemisphere. **ctrl** |
3 | Mass Enlarge Person | Enlarge the party's humanoids at once. **buff** | db=Enlarge Person, Mass
3 | Acid Pit | A pit full of acid. **ctrl** |
3 | Purified Calling | The eidolon returns at full hit points when you summon it. **eid** |
2 | Mass Reduce Person | Shrink the party. **util** | db=Reduce Person, Mass
2 | Locate Creature | Find one creature. **util** |
2 | Communal Tongues | Tongues split among allies. **util** | db=Tongues, Communal
''')
    c.spells(5, f'''
5 | Teleport | Instant travel for the party. **move** |
4 | Cloudkill | Kills weak creatures and deals Con damage to stronger ones, drifting away from you. **ctrl** |
4 | Baleful Polymorph | Turn a foe into a small animal (Fortitude negates). **ctrl** |
4 | Overland Flight | Fly for an hour a level. **move** |
4 | Greater Rejuvenate Eidolon | Heals 5d10 + caster level (max +20). **eid** | db=Rejuvenate Eidolon, Greater
4 | Hold Monster | Paralyze any creature (Will). **ctrl** |
3 | Summon Monster VI | **sum** | {SM.format(n=6, r='VI')}
3 | Dismissal | Send an outsider home. **ctrl** |
3 | Greater Dispel Magic | Dispel several effects at once. **util** | db=Dispel Magic, Greater
3 | Wall of Stone | Shape terrain and block foes. **ctrl** |
3 | Hostile Juxtaposition | Swap places with a foe so it takes the hit or spell meant for you. **def** |
3 | Lesser Planar Binding | Call and bargain with an outsider. **sum** | db=Planar Binding, Lesser
3 | Communal Stoneskin | Stoneskin split among allies. **def** | db=Stoneskin, Communal
2 | Sending | Message across any distance. **util** |
2 | Contact Other Plane | Ask questions of planar powers. **util** |
''')
    c.spells(6, f'''
5 | Greater Heroism | +4 morale on attacks, saves and skills, temporary hit points and immunity to fear. **buff** | db=Heroism, Greater
5 | Acid Fog | Solid fog that also deals acid damage each round; an Unchained addition. **ctrl** |
4 | Mass Invisibility | Invisibility for the whole party. **def** | db=Invisibility, Mass
4 | Plane Shift | Travel between planes. **move** |
4 | Greater Teleport | Teleport with no chance of error. **move** | db=Teleport, Greater
4 | Banishment | Send several outsiders home. **ctrl** |
3 | Summon Monster VII | **sum** | {SM.format(n=7, r='VII')}
3 | True Seeing | See through illusions and invisibility. **util** |
3 | Repulsion | Creatures can't approach you. **def** |
3 | Mass Bull's Strength | +4 Str for the party. **buff** | db=Bull's Strength, Mass
3 | Mass Cat's Grace | +4 Dex for the party. **buff** | db=Cat's Grace, Mass
3 | Spell Turning | Reflect spells aimed at you. **def** |
3 | Planar Binding | Call stronger outsiders. **sum** |
3 | Wall of Iron | A permanent wall. **ctrl** |
''')
    c.h('The Core (Advanced Player\'s Guide) list')
    c.p('If your table uses the Core summoner, its list has the same names at most levels, but many strong spells come a level earlier: '
        '[[Haste]], [[Slow]] and [[Wind Wall]] at 2nd; [[Black Tentacles]], [[Dimension Door]], [[Greater Invisibility]], [[Stoneskin]] and the '
        'walls at 3rd; [[Teleport]], [[Overland Flight]], [[Baleful Polymorph]] and the mass ability spells at 4th; [[Plane Shift]], '
        '[[Greater Heroism]], [[Banishment]] and [[True Seeing]] at 5th. It lacks the cloud and fog spells (fog cloud, stinking cloud, solid fog, '
        'cloudkill, acid fog), obscuring mist and invisibility sphere, and its summon monster spells run one level ahead (VII at 5th, VIII at '
        '6th). Also Core-only and situational: [[Maze]] and [[Teleportation Circle]] '
        '(6th), [[Possession]] and [[Mind Swap]] (5th), [[Mass Human Potential]] (6th). The best spells found only on the Core list:', 'small')
    c.rated('cspell', '''
5 | Simulacrum | A copy of a creature under your control. Core 5th. A spell many GMs limit. |
4 | Dominate Monster | Control any creature. Core 6th. |
4 | Mass Charm Monster | Charm many creatures. Core 6th. | db=Charm Monster, Mass
4 | Greater Planar Binding | Call the strongest outsiders. Core 6th. | db=Planar Binding, Greater
4 | Summon Monster VIII | Core 6th. | db=Summon Monster 8 (Summon Monster VIII)
3 | Protection from Spells | +8 on saves against spells for several allies. Core 6th. |
3 | Greater Grease | Grease that entangles too. Core 5th. | db=Grease, Greater
2 | Alter Summoned Monster | Change a summoned monster into another. Core 2nd. |
2 | Gird Ally | Deflection AC for your summoned creatures. Core 2nd. |
2 | Master's Escape | Teleport to a summoned creature's space as a swift action. Core 3rd. |
2 | Grasping Tentacles | Black tentacles that make dirty tricks instead of grapples. Core 3rd. |
''', title='Spells only on the Core list', sort=True)
