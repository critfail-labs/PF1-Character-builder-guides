"""Cleric tome: spells 0 to 9. Rated spells first at each level, then every other spell on the cleric list by name (spell_list='cleric').

Every rated name was checked against the cleric list at that level in builder-ref.
"""


def spells(g, ask):
    c = g.chapter('Spells, 0 to 9th Level', 'The whole cleric list: what to prepare each day, and what to keep for later', key='spells')
    c.bottom('A cleric prepares from the whole list every day, so prepare for the day you expect and keep one slot per level for answers. '
             'The core of most days: [[Bless]] and [[Shield of Faith]], [[Aid]] and [[Resist Energy]], [[Prayer]] and [[Dispel Magic]], '
             '[[Freedom of Movement]], [[Breath of Life]], [[Heal]], [[Holy Word]] and [[Miracle]]. Spare slots become cure (or inflict) spells, '
             'so never prepare cure spells unless you are a healer.')
    c.callout('tip', 'How to prepare',
              'Fill each level with one buff for the fight, one control or damage spell, and one problem-solver (a restoration, a dispel, a remove '
              'condition). Convert the leftovers into cures after the fight. Cast the long buffs ([[Magic Vestment]], [[Greater Magic Weapon]], '
              '[[Death Ward]] at high level) in the morning with an extend rod.')
    c.p('Each level starts with the rated spells, best first. After the table, every other spell on the cleric list at that level appears by '
        'name with a link to its rules. You can\'t cast spells with an alignment descriptor opposed to you or your deity. Tags: **buff** self or '
        'ally buff, **party** party buff, **heal** healing and condition removal, **ctrl** control or debuff, **dmg** damage, **util** utility, '
        '**sum** summoning.', 'small')
    c.spells(0, '''
4 | Guidance | +1 competence on one attack, save or check. Cast it every time it matters. |
4 | Detect Magic | Find auras and identify items. **util** |
3 | Stabilize | Save a dying ally from range. **heal** |
3 | Light | Light without a torch in hand. **util** |
3 | Create Water | Water in the wilderness. **util** |
2 | Resistance | +1 on saves for 1 minute. |
2 | Read Magic | Needed for unknown scrolls. **util** |
2 | Purify Food and Drink | Utility. **util** |
''')
    c.spells(1, f'''
5 | Bless | +1 morale on attacks for the party for minutes, and on saves against fear. **party** |
4 | Shield of Faith | +2 deflection AC, +1 per 6 levels. **buff** |
4 | Protection from Evil | +2 deflection AC and resistance on saves against evil, and blocks mind control (the controlling kind, by official FAQ). **buff** |
4 | Divine Favor | +1 luck on attack and weapon damage per 3 levels (max +3). The battle cleric\'s opener. **buff** |
4 | Command | One-word order for a round (Will negates). **ctrl** |
4 | Murderous Command | The target attacks its nearest ally for a round (Will negates). **ctrl** |
3 | Liberating Command | Immediate action: an ally makes an Escape Artist check with a big bonus. Saves a grappled friend. |
3 | Remove Fear | Suppress fear on allies and +4 against fear. **party** |
3 | Sanctuary | Foes must save to attack the target. **util** |
3 | Obscuring Mist | Concealment to escape or block archers. **util** |
3 | Summon Monster I | Summon a flanker or a distraction. **sum** | db=Summon Monster 1 (Summon Monster I)
3 | Entropic Shield | Ranged attacks against you have a 20% miss chance. **buff** |
2 | Cure Light Wounds | Spontaneous cure if good. A wand is cheaper. **heal** |
2 | Magic Weapon | +1 weapon for a minute per level. |
2 | Doom | Shaken (Will negates). **ctrl** |
2 | Bane | –1 on foes\' attacks and saves against fear. **ctrl** |
''')
    c.spells(2, f'''
4 | Aid | +1 morale on attacks and saves against fear, and temporary hit points. **party** |
4 | Resist Energy | Energy resistance 10, then 20 and 30. **buff** |
4 | Hold Person | Paralysis on a failed Will save. **ctrl** |
4 | Silence | Shuts down a caster\'s verbal spells. **ctrl** |
3 | Restoration, Lesser | Ends ability damage and fatigue. **heal** |
3 | Remove Paralysis | Ends paralysis and slow. **heal** |
3 | Delay Poison | Stops poison for hours. **heal** |
3 | Bull's Strength | +4 Str. **buff** |
3 | Owl's Wisdom | +4 Wis: more spells and higher DCs for the day if cast in the morning with an extend rod. **buff** |
3 | Spiritual Weapon | A force weapon that attacks on its own at your BAB. **dmg** |
3 | Weapon of Awe | +2 sacred damage, and crits shake the target. |
3 | Status | Track the party\'s condition and position. **util** |
3 | Protection from Evil, Communal | Protection from evil split among the party. **party** |
3 | Blessing of Courage and Life | +2 morale against fear and death; the target ends it as a swift action to heal. **heal** |
3 | Ghostbane Dirge | An incorporeal foe takes full damage from everyone. |
3 | Summon Monster II | Small elementals and lantern archons that fit most deities. **sum** | db=Summon Monster 2 (Summon Monster II)
2 | Instrument of Agony | The weapon\'s next hit nauseates (Will for sickened). |
2 | Sound Burst | Area stun (Fort negates) and sonic damage. **dmg** |
2 | Cure Moderate Wounds | Spontaneous cure. **heal** |
''')
    c.spells(3, f'''
5 | Prayer | +1 luck for allies and –1 for foes. **party** |
4 | Dispel Magic | Essential utility. **util** |
4 | Magic Vestment | +1 armor or shield enhancement per 4 levels for hours. Cast in the morning. **buff** |
4 | Protection from Energy | Absorbs energy damage. **buff** |
4 | Blessing of the Mole | Darkvision and +2 on Stealth for the party. **party** |
4 | Archon's Aura | Foes within 20 ft. take –2 on attacks, AC and saves (Will negates). **ctrl** |
3 | Bestow Curse | A strong debuff on a touch. **ctrl** |
3 | Blindness/Deafness | Blinded permanently (Fort negates). **ctrl** |
3 | Magic Circle against Evil | Protection from evil for everyone near you. **party** |
3 | Remove Curse | Ends one curse (caster level check). **heal** |
3 | Remove Disease | Ends a disease, including mummy rot. **heal** |
3 | Remove Blindness/Deafness | Ends blindness or deafness. **heal** |
3 | Invisibility Purge | Reveals invisible foes around you. **util** |
3 | Water Walk | Party walks on water. **util** |
3 | Summon Monster III | Several weaker summons at once for flanking and blocking. **sum** | db=Summon Monster 3 (Summon Monster III)
3 | Animate Dead | Your first undead army. Evil. The Undead Lord\'s spell. **sum** |
2 | Searing Light | A ray that hurts undead more. **dmg** |
2 | Cure Serious Wounds | Spontaneous cure. **heal** |
''')
    c.spells(4, '''
5 | Freedom of Movement | Immune to grapples and paralysis-type movement effects. **buff** |
4 | Divine Power | +1 luck on attack, damage and Strength checks per 3 levels (max +6), 1 temporary hp per level, and an extra attack on a full attack. **buff** |
4 | Blessing of Fervor | Each round, allies pick +30 ft. speed, an extra attack, +2 attack and AC and Reflex, standing up free, or a metamagic option. **party** |
4 | Restoration | Ends negative levels and ability drain. **heal** |
4 | Death Ward | Immunity to death effects and negative levels. **buff** |
4 | Air Walk | Walk on air for 10 minutes per level: fight flyers. **buff** |
3 | Magic Weapon, Greater | +1 per 4 levels weapon enhancement for hours. Cast it in the morning. |
3 | Spell Immunity | Immunity to chosen spells of 4th level or lower. **buff** |
3 | Spiritual Ally | A force ally that attacks each round with your BAB. **dmg** |
3 | Dismissal | Send an outsider home (Will negates). **ctrl** |
3 | Neutralize Poison | Ends poison on a creature or object. **heal** |
3 | Discern Lies | Know when a creature lies. **util** |
3 | Tongues | Speak and understand any language. **util** |
3 | Summon Monster IV | Bigger bodies with useful spell-like abilities. **sum** | db=Summon Monster 4 (Summon Monster IV)
2 | Holy Smite | Area damage that blinds evil creatures. Good only. **dmg** |
2 | Cure Critical Wounds | Spontaneous cure. **heal** |
''')
    c.spells(5, '''
5 | Breath of Life | Heals, and revives a creature that died last round. **heal** |
4 | Break Enchantment | Ends curses and enchantments. **heal** |
4 | Cleanse | Heal 4d8 + level and end a long list of conditions, on yourself. **heal** |
4 | True Seeing | See through illusions and invisibility. **buff** |
4 | Raise Dead | Bring back a fallen ally. **heal** |
4 | Righteous Might | Grow one size: +4 Str and Con, +2 natural armor, DR 5. The battle cleric\'s best buff. **buff** |
3 | Spell Resistance | Spell resistance 12 + level. **buff** |
3 | Plane Shift | Travel, or banish a foe (touch, Will negates). **util** |
3 | Constricting Coils | Hold monster with constriction damage (Will negates). **ctrl** |
3 | Scrying | Spy on a creature from afar. **util** |
3 | Commune | Ask your deity yes-or-no questions. **util** |
3 | Summon Monster V | Outsiders that cast their own spells. **sum** | db=Summon Monster 5 (Summon Monster V)
3 | Command, Greater | Command on several creatures for rounds. **ctrl** |
2 | Flame Strike | Area damage, half divine. **dmg** |
2 | Slay Living | A death touch (Fort for damage). **dmg** |
''')
    c.spells(6, '''
5 | Heal | Heals 10 per level and ends most conditions. **heal** |
4 | Chains of Light | Paralysis that blocks teleport (Reflex negates, new save each round). **ctrl** |
4 | Dispel Magic, Greater | Better dispel. **util** |
4 | Heroes' Feast | Party buff and immunity to fear and poison. **party** |
4 | Word of Recall | Emergency escape to your temple. **util** |
3 | Blade Barrier | A wall of blades. **ctrl** |
3 | Banishment | Send outsiders home. **ctrl** |
3 | Antilife Shell | Keep living creatures away. **ctrl** |
3 | Bull's Strength, Mass | +4 Str for the party. **party** |
3 | Wind Walk | Fast travel. **util** |
3 | Geas/Quest | A long-term command. **ctrl** |
3 | Summon Monster VI | Strong melee outsiders. **sum** | db=Summon Monster 6 (Summon Monster VI)
3 | Create Undead | Ghouls and shadows. Evil. **sum** |
2 | Harm | Big negative-energy touch. **dmg** |
''')
    c.spells(7, '''
5 | Holy Word | Good only. Non-good creatures near you are deafened, blinded, paralyzed or killed by Hit Dice; outsiders are banished. No save against the main effect. Blasphemy, Dictum and Word of Chaos are the same for evil, law and chaos. **ctrl** |
4 | Resurrection | Raise the dead with no level loss except one negative level, from a small part of the body. **heal** |
4 | Destruction | Death touch, or heavy damage on a save. **dmg** |
4 | Ethereal Jaunt | Become ethereal to escape or scout. **util** |
4 | Restoration, Greater | Ends nearly every condition. **heal** |
3 | Regenerate | Regrow limbs. **heal** |
3 | Refuge | A once-only teleport home for an ally. **util** |
3 | Summon Monster VII | Large elementals and strong outsiders. **sum** | db=Summon Monster 7 (Summon Monster VII)
3 | Control Weather | Change the weather over a wide area. **util** |
3 | Repulsion | Creatures can\'t come near you. **ctrl** |
2 | Cure Serious Wounds, Mass | Spontaneous mass cure. **heal** |
''')
    c.spells(8, '''
4 | Holy Aura | +4 AC and saves, SR 25 and blinding retaliation for allies near you. Good only. **party** |
4 | Antimagic Field | Shut down magic around you. **util** |
4 | Dimensional Lock | Stop teleporting in or out. **ctrl** |
4 | Discern Location | Find any creature or object. **util** |
4 | Spell Immunity, Greater | Immunity to chosen spells of 8th level or lower. **buff** |
3 | Fire Storm | Fire area you shape around allies. **dmg** |
3 | Earthquake | Knocks down, buries and collapses buildings. **dmg** |
3 | Summon Monster VIII | Greater elementals and outsiders. **sum** | db=Summon Monster 8 (Summon Monster VIII)
3 | Create Greater Undead | Mummies, spectres and more. Evil. **sum** |
2 | Cure Critical Wounds, Mass | Spontaneous mass cure. **heal** |
''')
    c.spells(9, '''
5 | Miracle | Duplicate any cleric spell of 8th or lower, or other spells of 7th, or ask for more. The capstone spell. **util** |
5 | True Resurrection | Raise the dead from nothing, with no penalty. **heal** |
4 | Gate | Call a powerful outsider to serve, or travel between planes. **sum** |
4 | Heal, Mass | Heal the whole party. **heal** |
4 | Etherealness | Party becomes ethereal. **util** |
4 | Implosion | Kill one creature a round (Fort negates). **dmg** |
3 | Storm of Vengeance | A storm that grows worse each round. **ctrl** |
3 | Summon Monster IX | The strongest list, or several from lower lists. **sum** | db=Summon Monster 9 (Summon Monster IX)
3 | Soul Bind | Trap a soul so it can\'t be raised. Evil. **util** |
''')
