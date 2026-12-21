"""Warpriest tome: spells 0 to 6. Rated spells first at each level, then every other spell on the warpriest list by name."""


def spells(g, ask):
    c = g.chapter('Spells, 0 to 6th Level', 'The cleric list to 6th: what to prepare, and what to cast with fervor', key='spells')
    c.bottom('Prepare your fervor buffs first: [[Divine Favor]] at 1st, [[Bull\'s Strength]] and [[Ironskin]] at 2nd, [[Divine Power]] at 4th, '
             '[[Righteous Might]] at 5th. Fill the rest with party buffs and the problem-solvers ([[Dispel Magic]], [[Freedom of Movement]], '
             '[[Breath of Life]], [[Heal]]), and convert spare slots into cure spells.')
    c.callout('tip', 'What fervor can cast',
              'One fervor use casts a prepared spell as a swift action if its casting time is 1 round or less. The spell can target only you, needs '
              'no somatic component and doesn\'t provoke. So personal and touch buffs work; spells that target a weapon or armor probably don\'t '
              f'(Ask Your GM #{ask["objects"]}): cast those in the morning or before the fight. **fervor** below marks a spell worth casting this way.')
    c.p('Each level starts with the rated spells, best first. After the table, every other spell on the warpriest list at that level appears by '
        'name with a link to its rules. Alignment-descriptor spells opposed to you or your deity can\'t be cast. Tags: **fervor** swift self-buff, '
        '**party** party buff, **heal** healing, **ctrl** control, **util** utility.', 'small')
    c.spells(0, '''
4 | Guidance | +1 competence on one attack, save or check. Cast it every time it matters. |
3 | Detect Magic | Find auras and identify items. **util** |
3 | Stabilize | Save a dying ally from range. **heal** |
3 | Light | Light without a torch in hand. **util** |
2 | Create Water | Water in the wilderness. **util** |
2 | Resistance | +1 on saves for 1 minute. |
2 | Read Magic | Needed for unknown scrolls. **util** |
''')
    c.spells(1, '''
5 | Divine Favor | +1 luck on attack and weapon damage per 3 levels (max +3) for 1 minute. The fervor spell to 7th. **fervor** |
4 | Shield of Faith | +2 deflection AC, +1 per 6 levels. **fervor** |
4 | Protection from Evil | +2 deflection AC and resistance on saves against evil, and blocks mind control (the controlling kind, by official FAQ). **fervor** |
3 | Bless | +1 morale on attacks for the party, and on saves against fear. **party** |
3 | Remove Fear | Suppress fear on allies and +4 against fear. **party** |
3 | Command | One-word order for a round (Will negates). **ctrl** |
3 | Murderous Command | The target attacks its nearest ally for a round (Will negates). **ctrl** |
3 | Liberating Command | Immediate action: an ally makes an Escape Artist check with a big bonus. |
2 | Cure Light Wounds | Spontaneous cure if good. A wand is cheaper. **heal** |
2 | Magic Weapon | +1 weapon. Sacred weapon replaces it from 4th. |
2 | Sanctuary | Foes must save to attack the target. **util** |
2 | Obscuring Mist | Concealment to escape or block archers. **util** |
''')
    c.spells(2, f'''
4 | Bull's Strength | +4 Str for 1 minute per level. **fervor** |
4 | Ironskin | +4 enhancement to natural armor (+7 at 15th), and you can end it to negate a crit or sneak attack. **fervor** |
3 | Effortless Armor | Armor no longer slows you, and less armor check penalty. **fervor** |
3 | Bear's Endurance | +4 Con. **fervor** |
3 | Resist Energy | Energy resistance. **fervor** |
3 | Restoration, Lesser | Ends ability damage and fatigue. **heal** |
3 | Hold Person | Paralysis on a failed Will save. **ctrl** |
3 | Instrument of Agony | The weapon\'s next hit nauseates 1d4+1 rounds (Will for sickened). Targets a weapon: cast it before the fight (Ask Your GM #{ask["objects"]}). |
3 | Weapon of Awe | +2 sacred damage, and crits shake the target. Targets a weapon: cast it before the fight. |
3 | Grace | Your movement doesn\'t provoke this turn. **fervor** |
3 | Status | Track the party\'s condition and position. **util** |
3 | Protection from Evil, Communal | Protection from evil split among the party. **party** |
3 | Blessing of Courage and Life | +2 morale against fear and death; the target ends it as a swift action to heal. **heal** |
3 | Ghostbane Dirge | An incorporeal foe takes full damage from everyone. |
3 | Silence | Shuts down a caster\'s verbal spells. **ctrl** |
2 | Owl's Wisdom | +4 Wis for more spells and fervor uses. |
2 | Delay Poison | Stops poison for hours. **heal** |
2 | Heroic Fortune | A hero point for the target (only where hero points are used; the Gambit uses them). |
2 | Air Step | Short-term air walking. **util** |
''')
    c.spells(3, f'''
4 | Magic Vestment | +1 armor or shield enhancement per 4 levels for hours. Cast in the morning; it frees sacred armor for fortification or resistance. |
4 | Deadly Juggernaut | Each kill of a foe with at least your Hit Dice –4 adds +1 luck to melee attack and damage and DR 2/– (max +5 and DR 10/–). **fervor** |
4 | Dispel Magic | Essential utility. **util** |
4 | Protection from Energy | Absorbs energy damage. **fervor** |
4 | Channel Vigor | Hidden Perfection God only (warpriest 3). Limbs focus gives you haste; switch focus as a move action. [3.5e-era, reprinted] **fervor** | ask={ask["old"]}
4 | Paragon Surge | Half-elf only: count as elf and human and gain a feat you qualify for, 1 minute per level (same feat all day, by official FAQ). **fervor** | ask={ask["racelock"]}
3 | Prayer | +1 luck for allies and –1 for foes. **party** |
3 | Archon's Aura | Foes within 20 ft. take –2 on attacks, AC and saves (Will negates). **ctrl** |
3 | Bestow Curse | A strong debuff on a touch. **ctrl** |
3 | Blindness/Deafness | Blinded permanently (Fort negates). **ctrl** |
3 | Magic Circle against Evil | Protection from evil for everyone near you. **party** |
3 | Remove Curse | Utility. **util** |
3 | Invisibility Purge | Reveals invisible foes around you. **util** |
2 | Searing Light | A ray for a warpriest without a bow. |
2 | Cure Serious Wounds | Spontaneous cure. **heal** |
2 | Sacred Bond | Cast touch healing on a bonded ally at close range. **heal** |
''')
    c.spells(4, '''
5 | Divine Power | +1 luck on attack, damage and Strength checks per 3 levels (max +6), 1 temporary hp per level, and an extra attack at full BAB on a full attack. The warpriest\'s best spell. **fervor** |
4 | Blessing of Fervor | Each round, allies pick +30 ft. speed, an extra attack, +2 attack and AC and Reflex, standing up free, or a metamagic option. **party** |
4 | Freedom of Movement | Immune to grapples and paralysis-type movement effects. **fervor** |
3 | Death Ward | Immunity to death effects and negative levels. **fervor** |
3 | Air Walk | Walk on air for 10 minutes per level: fight flyers. **fervor** |
3 | Magic Weapon, Greater | +1 per 4 levels weapon enhancement for hours, so sacred weapon rounds go to abilities. Cast it in the morning. |
3 | Restoration | Ends negative levels and ability drain. **heal** |
3 | Spell Immunity | Immunity to chosen spells of 4th level or lower. **fervor** |
3 | Spiritual Ally | A force ally that attacks each round with your BAB. |
3 | Crusader's Edge | A weapon gets bane against evil outsiders. |
3 | Dismissal | Send an outsider home (Will negates). **ctrl** |
2 | Cure Critical Wounds | Spontaneous cure. **heal** |
''')
    c.spells(5, '''
5 | Righteous Might | Grow one size: +4 Str and Con, +2 natural armor, DR 5/evil or good (10 at 15th). Sacred weapon dice use the Large column while it lasts. **fervor** |
4 | Breath of Life | Heals, and revives a creature that died last round. **heal** |
4 | Cleanse | Heal 4d8 + level and end a long list of conditions, on yourself. **fervor** |
4 | Break Enchantment | Ends curses and enchantments. **util** |
4 | True Seeing | See through illusions and invisibility. **fervor** |
3 | Constricting Coils | Hold monster with constriction damage (Will negates). **ctrl** |
3 | Disrupting Weapon | Destroy weak undead on a hit. |
3 | Spell Resistance | Spell resistance 12 + level. **fervor** |
3 | Raise Dead | Bring back a fallen ally. **heal** |
3 | Plane Shift | Travel, or banish a foe (touch, Will negates). **util** |
2 | Flame Strike | Area damage, half divine. |
''')
    c.spells(6, '''
5 | Heal | Heals 10 per level and ends most conditions. **heal** |
4 | Chains of Light | Paralysis that blocks teleport (Reflex negates, new save each round). **ctrl** |
4 | Dispel Magic, Greater | Better dispel. **util** |
3 | Bull's Strength, Mass | +4 Str for the party. **party** |
3 | Heroes' Feast | Party buff and immunity to fear and poison. **party** |
3 | Antilife Shell | Keep living creatures away. **ctrl** |
3 | Blade Barrier | A wall of blades. **ctrl** |
3 | Banishment | Send outsiders home. **ctrl** |
3 | Word of Recall | Emergency escape to your temple. **util** |
3 | Wind Walk | Fast travel. **util** |
2 | Harm | Big negative-energy touch. |
''')
