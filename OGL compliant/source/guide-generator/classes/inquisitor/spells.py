"""Inquisitor tome: spells 0 to 6th. Rated spells first at each level, then every other spell on the inquisitor list by name (added by
the generator).

Each note was written from the spell's text in builder-ref (casting time, duration and effect; scripts/spdesc.py and sp2.py). Spell
levels are the inquisitor levels. Spells printed only in 3.5-era books (Fallback Strategy) are left unrated.
"""


def spells(g, ask):
    c = g.chapter('Spells, 0 to 6th Level', 'The inquisitor list: self-buffs, litanies and the spells only an inquisitor gets', key='spells')
    c.bottom('You know few spells, so pick ones you will cast every fight. [[Divine Favor]] and [[Wrath]] at 1st, [[Weapon of Awe]] and a '
             'litany at 2nd, [[Heroism]], [[Greater Magic Weapon|Magic Weapon, Greater]] and [[Litany of Righteousness]] at 3rd, and '
             '[[Divine Power]] at 4th carry a fighting inquisitor. Keep one slot for a problem solver at each level: [[Invisibility]], '
             '[[Dispel Magic]], [[Freedom of Movement]], [[True Seeing]], [[Heal]].')
    c.p('Each level starts with the rated spells, best first. After the table, every other spell on the inquisitor list at that level appears by '
        'name with a link to its rules. Spells known are fixed by the class table, so each pick costs a lot; the human and elf favored class '
        'bonuses add spells known. Litanies are swift actions, and a creature can be the target of only one litany at a time. Tags: **swift** '
        'swift or immediate action, **buff** buff, **def** defense, **heal** healing, **ctrl** control, **dmg** damage, **info** detection and '
        'investigation, **util** utility. *Self* means only you.', 'small')
    c.spells(0, '''
5 | Guidance | +1 competence on one attack, save or skill check within a minute. **buff** |
4 | Stabilize | A creature at –1 or fewer hit points stops dying. **heal** |
4 | Detect Magic | Magical auras, more detail each round you concentrate. **info** |
3 | Virtue | 1 temporary hit point for a minute. **buff** |
3 | Disrupt Undead | Ranged touch, 1d6 to an undead creature. **dmg** |
3 | Light | An object glows like a torch for 10 minutes a level. **util** |
3 | Sift | A Perception check at range (–5) to search an area. **info** |
2 | Resistance | +1 resistance on saves for a minute. **def** |
2 | Brand | Marks a creature with a rune of up to 6 characters for a day a level (Fortitude negates). **util** |
2 | Read Magic | Read scrolls and magical writing. **util** |
''')
    c.spells(1, '''
5 | Divine Favor | +1 luck on attack and weapon damage per three caster levels (max +3) for a minute (self). Your core buff. **buff** |
5 | Wrath | +1 morale on attack and weapon damage per three caster levels (max +3) against one foe you can see for a minute, and on caster level checks against its spell resistance (self). Stacks with Divine Favor. **buff** |
4 | Shield of Faith | +2 deflection AC (+1 per six caster levels) for a minute a level. **def** |
4 | Lend Judgment | An ally gains one of your active judgments for a round a level. **buff** |
4 | Heightened Awareness | +2 Perception and trained Knowledge for 10 minutes a level; dismiss it for +4 on initiative (self). **info** |
4 | Cure Light Wounds | 1d8 + caster level (max +5). Wands of it work for you. **heal** |
4 | Protection from Evil | +2 deflection AC and resistance against evil, and a new save against mental control. **def** |
4 | Litany of Sloth | A swift action: the target can\'t make attacks of opportunity or cast defensively for a round (Will negates). **swift** **ctrl** |
3 | Bless | +1 morale on attacks and against fear for allies within 50 ft., a minute a level. **buff** |
3 | Command | One word (approach, drop, fall, flee, halt) for a round (Will negates). **ctrl** |
3 | Forbid Action | The target can\'t take one kind of action (attack, cast, move and so on) for a round (Will negates). **ctrl** |
3 | Know the Enemy | +10 insight on one Knowledge check about a creature type you met in the last day. **info** |
3 | Unerring Weapon | +2 to confirm criticals, rising with level, for a round a level. **buff** |
3 | Magic Weapon | +1 enhancement for a minute a level. **buff** |
3 | Longshot | +10 ft. range increment (self). For an archer. **buff** |
3 | Expeditious Retreat | +30 ft. base land speed for a minute a level (self). **util** |
3 | Litany of Weakness | A swift action: the target is fatigued for a round (no save). **swift** **ctrl** |
3 | Compel Hostility | For a round a level, an immediate action forces a creature attacking an ally to attack you instead (self). **def** |
3 | Hedging Weapons | Floating force weapons give deflection AC, more as you level (self). **def** |
3 | Shield of Fortification | 25% chance to turn a critical hit or sneak attack into a normal hit. **def** |
3 | Stunning Barrier | +1 deflection AC and resistance; the first creature that hits you in melee is stunned for a round (Will negates). **def** |
3 | Interrogation | One question per two caster levels: the target answers or takes 1d4 + your Wis bonus damage (Fortitude negates). **info** |
3 | Disguise Self | Look like someone else, 10 minutes a level (self). **util** |
2 | Comprehend Languages | Understand any spoken or written language. **util** |
2 | Remove Fear | +4 morale against fear for 10 minutes, and suppresses fear. **def** |
2 | Doom | One target is shaken for a minute a level (Will negates). **ctrl** |
2 | True Strike | +20 insight on your next attack (self). A standard action costs you an attack. **buff** |
2 | Cause Fear | A creature under 6 HD is frightened 1d4 rounds (shaken on a save). **ctrl** |
2 | Bowstaff | Your bow works as a melee weapon (a club or quarterstaff) for a round a level. **util** |
2 | Tireless Pursuit | Halve damage from hustling and forced marching, and ignore its fatigue (self). **util** |
''')
    c.spells(2, '''
5 | Weapon of Awe | +2 sacred damage, and criticals shake the target for a round, for a minute a level. Works on a bow\'s ammunition. **buff** |
4 | Invisibility | Invisible until you attack, a minute a level. **util** |
4 | Litany of Defense | A swift action: your armor\'s enhancement bonus doubles and you are immune to fear for a round (self). **swift** **def** |
4 | Hold Person | A humanoid is paralyzed, a new save each round (Will negates). **ctrl** |
4 | Silence | A 20-ft. radius with no sound, a round a level. Stops verbal spells. **ctrl** |
4 | See Invisibility | See invisible and ethereal creatures for 10 minutes a level (self). **info** |
4 | Restoration, Lesser | Dispels a magical ability penalty or heals 1d4 ability damage. **heal** |
4 | Blessing of Luck and Resolve | +2 morale against fear; on a failed fear save, end it to reroll with +4. **def** |
3 | Litany of Duty | An immediate action: reroll a failed save against a spell that forces an action, +2 against enchantment for a round (self). **swift** **def** |
3 | Tactical Acumen | +1 insight (more from 10th) on attack and AC from flanking, cover or high ground for you and allies within 30 ft. Good with teamwork feats. **buff** |
3 | Effortless Armor | Your armor doesn\'t slow you, and its check penalty drops by 1 + 1 per five levels (self). **util** |
3 | Remove Paralysis | Frees up to four creatures from paralysis and related magic. **heal** |
3 | Resist Energy | Resistance 10 to one energy, rising with level. **def** |
3 | Tongues | Speak and understand any language for 10 minutes a level. **util** |
3 | Zone of Truth | Creatures in a 20-ft. radius can\'t lie deliberately (Will negates). **info** |
3 | Confess | One question: the target answers truthfully or takes 1d6 damage (Will partial). **info** |
3 | Castigate | The target cowers in fear for a round a level (shaken for a round on a save). **ctrl** |
3 | Aid | +1 morale on attacks and against fear, and 1d8 + caster level temporary hit points. **buff** |
3 | Spiritual Weapon | A force weapon attacks for 1d8 + 1 per three levels at range, a round a level. **dmg** |
3 | Cure Moderate Wounds | 2d8 + caster level (max +10). **heal** |
3 | Bloodhound | Scent and tracking by scent for an hour a level (self). **info** |
3 | Delay Poison | Immune to poison for an hour a level. **heal** |
3 | Shield Other | Half the damage to an ally is taken by you instead, and the ally gets +1 AC and saves. **def** |
2 | Ghostbane Dirge | An incorporeal creature takes half damage from nonmagical attacks and full from magic ones (Will negates). **dmg** |
2 | Align Weapon | A weapon counts as chaotic, evil, good or lawful for DR. Smiting judgment does this from 6th. **buff** |
2 | Detect Thoughts | Read surface thoughts in a cone (Will negates). **info** |
2 | Undetectable Alignment | Hide an alignment from divination for a day. **util** |
2 | Bestow Insight | +2 insight on one skill you have a rank in. **buff** |
2 | Calm Emotions | Calms creatures in a 20-ft. spread, ending rage and fear (Will negates). **ctrl** |
''')
    c.spells(3, '''
5 | Litany of Righteousness | A swift action: an evil target takes double damage from creatures with a good aura (you, if you are good, and other good clerics, paladins and outsiders) for a round (Will negates). **swift** **dmg** |
5 | Magic Weapon, Greater | +1 enhancement per four caster levels (max +5) for an hour a level, or on 50 arrows. Cast it in the morning. **buff** |
5 | Heroism | +2 morale on attacks, saves and skill checks for 10 minutes a level. **buff** |
4 | Prayer | +1 luck on attacks, damage, saves and skills for allies, –1 for foes, in a 40-ft. burst, a round a level. **buff** |
4 | Dispel Magic | End a spell, suppress an item, or counter a casting. **util** |
4 | Righteous Vigor | Each melee hit gives +1 morale on attacks (max +4) and 1d8 temporary hit points (max 20) for a round a level; a miss resets the attack bonus. **buff** |
4 | Litany of Warding | A swift action: two more attacks of opportunity this round and +2 sacred AC against them (self). **swift** |
4 | Coordinated Effort | Allies (one per three levels) gain one of your teamwork feats for a minute a level. Made for a teamwork build. **buff** |
4 | Keen Edge | Doubles a piercing or slashing weapon\'s threat range for 10 minutes a level. **buff** |
4 | Channel Vigor | Pick limbs (haste), mind (+4 ranged attacks, Knowledge and Perception), spirit or torso for a round a level (self); change as a move action. **buff** |
3 | Litany of Entanglement | A swift action: the target is entangled for a round (Will negates). **swift** **ctrl** |
3 | Litany of Eloquence | A swift action: the target is fascinated for a round. **swift** **ctrl** |
3 | Burst of Speed | A swift action: +20 ft. (+10 ft. in medium armor), no attacks of opportunity from moving, through larger creatures\' spaces (self). **swift** |
3 | Searing Light | Ranged touch, 1d8 per two levels (max 5d8); 1d6 per level against undead. **dmg** |
3 | Second Wind | A swift or immediate action below a quarter of your hit points: heal 2d8 + caster level (self). **swift** **heal** |
3 | Remove Curse | Ends curses with a caster level check. **heal** |
3 | Remove Disease | Ends diseases with a caster level check. **heal** |
3 | Protection from Energy | Immunity to one energy type until it absorbs 12 points a level. **def** |
3 | Magic Vestment | +1 enhancement per four caster levels on armor or a shield for an hour a level. **def** |
3 | Invisibility Purge | Negates invisibility within 5 ft. a level of you. **info** |
3 | Dimensional Anchor | A ray that blocks teleporting and planar travel. **ctrl** |
3 | Hunter\'s Eye | See one creature when it is invisible or ethereal for a minute a level. **info** |
3 | Speak with Dead | A corpse answers one question per two levels. **info** |
3 | Cure Serious Wounds | 3d8 + caster level (max +15). **heal** |
3 | Battle Trance | Ferocity, 1d6 + caster level temporary hit points and +4 against mind-affecting effects; you can\'t withdraw (self). **buff** |
2 | Retribution | A creature that just hit you takes damage for a round a level (Fortitude partial). **dmg** |
2 | Daylight | Bright light in a 60-ft. radius. **util** |
2 | Locate Object | The direction to an object you know or picture. **info** |
2 | Glyph of Warding | A trapped area or object. **util** |
''')
    c.spells(4, '''
5 | Divine Power | +1 luck on attack, weapon damage and Str checks per three caster levels (max +6) and temporary hit points, a round a level (self). **buff** |
5 | Freedom of Movement | Move and attack normally despite paralysis, grapples and impeding magic, 10 minutes a level. **def** |
4 | Death Ward | +4 against death effects, immune to energy drain and negative energy, a minute a level. **def** |
4 | Restoration | Lesser restoration plus negative levels. **heal** |
4 | Litany of Sight | A swift action: see invisible creatures within 30 ft. for a round (self). **swift** **info** |
4 | Litany of Escape | A swift action: a grappled ally is freed and teleported 10 ft. **swift** **util** |
4 | Invisibility, Greater | Invisible even while you attack, a round a level. **buff** |
4 | Hold Monster | Paralyze any living creature (Will negates). **ctrl** |
4 | Forceful Strike | A swift action as you hit: +1d4 force per caster level (max 10d4) and a free bull rush. **swift** **dmg** |
4 | Judgment Light | With a judgment active, a 30-ft. burst whose effect depends on it: destruction deals 4d8 and shakes foes, healing heals allies, and so on. **dmg** |
4 | Shared Wrath | Wrath\'s bonus against one foe for up to one ally a level. **buff** |
4 | Dismissal | Sends an extraplanar creature home (Will negates). **ctrl** |
4 | Stoneskin | DR 10/adamantine until it stops 10 points a level. **def** |
3 | Spell Immunity | Immunity to one spell of 4th level or lower per four levels. **def** |
3 | Neutralize Poison | Ends poison with a caster level check. **heal** |
3 | Cure Critical Wounds | 4d8 + caster level (max +20). **heal** |
3 | Crusader\'s Edge | A melee weapon gains bane against evil outsiders, and crits nauseate them. **buff** |
3 | Coward\'s Lament | A creature that doesn\'t attack you in melee takes a cumulative –1 to AC, attacks and saves (max –5). **ctrl** |
3 | Rebuke | Foes within 20 ft. take 1d8 per two levels (max 5d8) and are staggered a round (Fortitude partial). **dmg** |
3 | Fear | A cone panics creatures (shaken a round on a save). **ctrl** |
3 | Find Quarry | Learn whether a creature you know is within 20 miles, and where. **info** |
3 | Blade of Light | A melee weapon sheds daylight and counts as magic and good. **buff** |
2 | Divination | Advice about a goal within a week. **info** |
2 | Sending | A 25-word message to a creature you know. **util** |
2 | Geas, Lesser | A command on a creature of 7 HD or less. **ctrl** |
''')
    c.spells(5, '''
5 | Righteous Might | Grow one size: +4 Str and Con, +2 natural armor and DR 5/evil (or good), a round a level (self). **buff** |
5 | True Seeing | See through darkness, illusions, invisibility and shapechanges for a minute a level. **info** |
4 | Litany of Vengeance | A swift action: everyone who hits the target adds +5 damage this round. **swift** **dmg** |
4 | Litany of Thunder | A swift action: the target is deafened and confused for a round (Fortitude negates). **swift** **ctrl** |
4 | Break Enchantment | Frees creatures from enchantments, transmutations and curses. **heal** |
4 | Lend Judgment, Greater | An ally gains all your active judgments for a round a level. **buff** |
4 | Resounding Blow | A swift action. For a round a level, melee hits add 1d6 sonic and stagger your judgment target; criticals stun and deafen (Fortitude negates the extras). **swift** **dmg** |
4 | Command, Greater | Command one creature a level for a round a level. **ctrl** |
4 | Banishing Blade | The first hit each round bull rushes the target, and extraplanar foes may be banished. **ctrl** |
3 | Spell Resistance | SR 12 + caster level. **def** |
3 | Dispel Evil | +4 deflection AC against evil creatures; a touch can send an evil outsider home or dispel an evil spell. **def** |
3 | Flame Strike | A 10-ft. column, 1d6 per level (max 15d6), half fire and half divine (Reflex half). **dmg** |
3 | Disrupting Weapon | Undead with HD up to your caster level are destroyed when hit (Will negates). **dmg** |
3 | Hunter\'s Blessing | +2 sacred attack, damage and skill bonuses against one creature type for allies, an hour a level. **buff** |
3 | Cure Light Wounds, Mass | 1d8 + caster level to one creature a level. **heal** |
3 | Divine Pursuit | Gain the fly, swim, climb or burrow speed of a creature you damaged. **util** |
3 | Stoneskin, Communal | Stoneskin split among allies. **def** |
3 | Telepathic Bond | Silent talk among allies for 10 minutes a level. **util** |
2 | Banishment | Sends several extraplanar creatures home. **ctrl** |
2 | Commune | Yes-or-no questions to your deity. **info** |
2 | Atonement | Removes the burden of misdeeds. **util** |
2 | Mark of Justice | A curse that triggers on a behavior you name. **util** |
''')
    c.spells(6, '''
5 | Heal | Heals 10 a level (max 150) and ends many conditions. **heal** |
4 | Dispel Magic, Greater | Ends several spells, or affects an area. **util** |
4 | Heroes\' Feast | After an hour, +1 morale on attacks and Will, temporary hit points and +4 against fear and poison for 12 hours. **buff** |
4 | Litany of Madness | A swift action: the target is confused until it saves. **swift** **ctrl** |
4 | Blade Barrier | A wall of blades, 1d6 a level (max 15d6). **dmg** |
4 | Unshakable Zeal | After a failed roll, +4 morale on the retry within a round; dismiss it to ignore a fear effect. An hour a level. **buff** |
3 | Harm | 10 damage a level (max 150), half on a save. **dmg** |
3 | Litany of Truth | A swift action: illusions on the target are suppressed for a round. **swift** **info** |
3 | Cleanse | Heal 4d8 + caster level and end many conditions (self). **heal** |
3 | Overwhelming Presence | One creature a level is helpless with awe (Will negates, a new save each round). **ctrl** |
3 | Cure Moderate Wounds, Mass | 2d8 + caster level to one creature a level. **heal** |
3 | Repulsion | Creatures can\'t approach you (Will negates). **def** |
3 | Blessing of Luck and Resolve, Mass | Blessing of luck and resolve for one creature a level. **def** |
3 | Holy Word | Nongood creatures within 40 ft. are deafened, blinded, paralyzed or killed by Hit Dice. **ctrl** |
3 | Undeath to Death | Destroys undead in a 40-ft. burst. **dmg** |
2 | Find the Path | The shortest route to a place. **util** |
2 | Legend Lore | Legends about a person, place or thing. **info** |
2 | Forbiddance | Seals an area against planar travel. **util** |
''')
