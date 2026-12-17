"""Paladin tome: spells 1st to 4th. Rated spells first at each level, then every other spell on the paladin list by name (added by the
generator).

Each note was written from the spell's text in builder-ref (casting time, duration and effect). Spell levels are the paladin levels.
"""


def spells(g, ask):
    c = g.chapter('Spells, 1st to 4th Level', 'The paladin list: swift-action litanies and weapon buffs first', key='spells')
    c.bottom('Your best spells are swift actions you cast while you attack: the litanies ([[Litany of Righteousness]] makes an evil foe take '
             'double damage from creatures with a good aura, you included, for a round) and the fire spells that ride on your smite. Before a fight, [[Divine Favor]], '
             '[[Bless Weapon]] and later [[Holy Sword]]. Always keep [[Lesser Restoration|Restoration, Lesser]] and [[Remove Paralysis]] handy, '
             'and carry a wand of [[Cure Light Wounds]].')
    c.p('Each level starts with the rated spells, best first. After the table, every other spell on the paladin list at that level appears by '
        'name with a link to its rules. You cast 1st-level spells from 4th, 2nd from 7th, 3rd from 10th and 4th from 13th, at caster level = '
        'paladin level –3. Litanies are swift actions, and a creature can be the target of only one litany at a time. Tags: **swift** swift or '
        'immediate action, **buff** buff, **smite** works with smite evil, **def** defense, **heal** healing, **ctrl** control, **mount** '
        'mount, **util** utility. *Self* means only you.', 'small')
    c.spells(1, '''
5 | Bless Weapon | Your weapon counts as good for DR, and every threat against an evil foe confirms automatically (not on a keen weapon). A minute a level. **smite** |
4 | Divine Favor | +1 luck on attack and weapon damage per three caster levels (max +3) for a minute (self). **buff** |
4 | Litany of Sloth | A swift action: the target can\'t make attacks of opportunity or cast defensively for a round (Will negates). **swift** |
4 | Hero\'s Defiance | An immediate action as you drop to 0 or below: spend a lay on hands use to heal yourself, plus 1d6. **swift** **heal** |
4 | Lesser Restoration | Dispels a magical ability penalty or heals 1d4 ability damage. | db=Restoration, Lesser
4 | Grace | A swift action: your movement this turn doesn\'t provoke attacks of opportunity (self). **swift** |
4 | Compel Hostility | For a round a level, an immediate action forces a creature attacking an ally to attack you instead (self). **def** |
4 | Protection from Evil | +2 deflection AC and resistance against evil, and a new save against mental control. **def** |
3 | Litany of Duty | An immediate action: reroll a failed save against a spell that forces an action, +2 against enchantment for a round. **swift** |
3 | Challenge Evil | +2 sacred on melee attacks against one evil creature, which is sickened at the end of any turn it doesn\'t attack you. Ends if you move away. **smite** |
3 | Knight\'s Calling | The target spends its turn moving toward you, and you get an attack of opportunity if it ends adjacent (Will negates). **ctrl** |
3 | Stunning Barrier | +1 deflection AC and resistance; the first creature that hits you in melee is stunned for a round (Will negates). **def** |
3 | Veil of Positive Energy | +2 sacred AC and saves against undead for 10 minutes a level. **def** |
3 | Weapons Against Evil | Weapons of allies in range ignore the DR of evil creatures. **smite** |
3 | Bless | +1 morale on attacks and against fear for allies within 50 ft., a minute a level. **buff** |
3 | Cure Light Wounds | Healing from 4th, and wands of it work for you. **heal** |
3 | Shield of Fortification | 25% chance to turn a critical hit or sneak attack against the target into a normal hit. **def** |
3 | Hedging Weapons | Floating force weapons give +1 deflection AC each, more as you level (max +5). **def** |
3 | Wartrain Mount | Gives an animal combat training for an hour a level. **mount** |
3 | Linebreaker | +20 ft. speed when charging and +2 to bull rush and overrun (self). **buff** |
2 | Tactical Acumen | +1 insight more from flanking, cover or high ground for you and allies. **buff** |
2 | Unbreakable Heart | +4 morale on saves against negative-emotion effects. **def** |
2 | Endure Elements | Ignore heat and cold for a day. **util** |
2 | Magic Weapon | +1 enhancement for a minute a level. Your bond replaces it from 5th. **buff** |
2 | Rally Point | A square that heartens good creatures who enter it. **buff** |
2 | Longshot | +10 ft. range increment (self). For the Divine Hunter. **buff** |
''')
    c.spells(2, '''
5 | Litany of Righteousness | A swift action: an evil target takes double damage from attacks by creatures with a good aura (you, other paladins, good outsiders) for a round (Will negates). The best paladin spell. **swift** **smite** |
4 | Paladin\'s Sacrifice | An immediate action: take an attack or failed save meant for an ally. **swift** **def** |
4 | Fire of Entanglement | A swift action: your next smite target is entangled, and can\'t move at all if it starts its turn next to you. **swift** **smite** |
4 | Weapon of Awe | +2 sacred damage, and criticals make the target shaken, for a minute a level. **buff** |
4 | Remove Paralysis | Frees creatures from paralysis, slow and staggered effects. **heal** |
4 | Litany of Defense | A swift action: your armor\'s enhancement bonus doubles and you are immune to fear for a round. **swift** **def** |
4 | Bull\'s Strength | +4 Str for a minute a level. **buff** |
4 | Eagle\'s Splendor | +4 Cha: saves, smite, lay on hands and more for a minute a level. **buff** |
3 | Litany of Warding | A swift action: two more attacks of opportunity this round, +2 AC against them. **swift** |
3 | Lesser Angelic Aspect | Low-light vision, resistances and protection from evil for a minute a level (self). **def** | db=Angelic Aspect, Lesser
3 | Resist Energy | Resistance 10 to one energy, rising with level. **def** |
3 | Delay Poison | Immune to poison for an hour a level. **heal** |
3 | Bestow Grace | Give a good ally your divine grace: its Cha bonus on all saves. **def** |
3 | Blessing of Courage and Life | +2 on saves against fear and death; end it to heal the target. **heal** |
3 | Righteous Vigor | A rising bonus on attacks each time the target hits the same foe. **buff** |
3 | Shield Other | Half the target\'s damage passes to you, plus +1 AC and saves. **def** |
3 | Aura of Greater Courage | Allies in your aura of courage are immune to fear. **def** |
3 | Saddle Surge | You and your mount gain damage for every 5 ft. it moves each round. **mount** |
3 | Effortless Armor | Armor doesn\'t slow you, less armor check penalty (self). **buff** |
3 | Instant Armor | A suit of force armor for a minute a level (self). **def** |
2 | Litany of Eloquence | A swift action: the target is fascinated for a round. **swift** **ctrl** |
2 | Zone of Truth | No deliberate lies in the area. **util** |
2 | Undetectable Alignment | Hides an alignment for a day. **util** |
2 | Widen Auras | Your paladin auras reach twice as far. **def** |
''')
    c.spells(3, '''
5 | Fire of Judgment | A swift action: your next smite target takes 1d6 each turn and 1d6 more each time it attacks someone other than you (1d10 for evil outsiders, dragons and undead). **swift** **smite** |
4 | Prayer | +1 luck for allies and –1 for foes on attacks, damage, saves and skills, a round a level. **buff** |
4 | Remove Curse | Ends curses with a caster level check. **heal** |
4 | Litany of Escape | A swift action: an ally is freed from a grapple and teleported 10 ft. **swift** |
4 | Litany of Sight | A swift action: see invisible creatures within 30 ft. for a round. **swift** |
4 | Holy Whisper | Evil creatures in the burst are sickened (Fortitude negates); evil outsiders, dragons and undead also take 2d8; good allies gain +2 attack and damage. **ctrl** |
4 | Archon\'s Aura | Hostile creatures within 20 ft. take –2 on attacks, saves and AC until they hit you (Will negates). **ctrl** |
4 | Blade of Bright Victory | Your bonded weapon gains ghost touch and can change its damage type. **smite** |
4 | Heal Mount | Heal, but only on your bonded mount. **mount** **heal** |
3 | Magic Weapon, Greater | +1 enhancement per four caster levels for an hour a level. **buff** |
3 | Magic Circle against Evil | Protection from evil in a 10-ft. radius. **def** |
3 | Cure Moderate Wounds | More healing. **heal** |
3 | Dispel Magic | Ends one spell or suppresses an item. **util** |
3 | Deadly Juggernaut | A rising luck bonus on melee attacks and damage with each kill (self). **buff** |
3 | Angelic Aspect | Darkvision, resistances, DR 5/evil and wings (self). **def** |
3 | Burst of Speed | +20 ft. this turn, no attacks of opportunity for moving (self). **buff** |
3 | Litany of Admonition | A swift action: the target is staggered for a round. **swift** **ctrl** |
3 | Wrathful Mantle | +1 resistance on all saves per four caster levels. **def** |
3 | Remove Blindness/Deafness | Cures blindness or deafness. **heal** |
3 | Heroic Fortune | One hero point that lasts a round a level. Strong at a hero point table like the Gambit. **buff** |
2 | Sanctify Armor | Enhancement on your armor and DR 5/evil while you smite. **def** |
2 | Daylight | Bright light in a 60-ft. radius. **util** |
2 | Discern Lies | Know when the target lies. **util** |
''')
    c.spells(4, '''
5 | Holy Sword | Your weapon becomes a +5 holy weapon for a round a level. The paladin\'s signature spell. **buff** **smite** |
4 | Litany of Vengeance | A swift action: everyone who hits the target gains +5 on damage for a round. **swift** |
4 | Litany of Thunder | A swift action: the target is deafened and confused for a round. **swift** **ctrl** |
4 | Fire of Vengeance | A swift action: your next smite target is burned when it attacks anyone but you. **swift** **smite** |
4 | Death Ward | +4 against death effects and immunity to energy drain and negative energy for a minute a level. **def** |
4 | Break Enchantment | Ends enchantments, transmutations and curses. **heal** |
4 | Restoration | Removes negative levels and ability penalties. **heal** |
4 | Angelic Aspect, Greater | DR 10/evil, immunities and flight (self). **def** |
4 | King\'s Castle | Swap places with an ally. **def** |
3 | Dispel Evil | +4 deflection against evil, and a touch that sends an evil creature from another plane home (Will negates) or ends an evil spell. **def** |
3 | Neutralize Poison | Ends poisons. **heal** |
3 | Cure Serious Wounds | More healing. **heal** |
3 | Blaze of Glory | Fall unconscious to heal allies and damage evil foes. A last stand. **heal** |
3 | Mighty Strength | +8 Str, as bull\'s strength. **buff** |
3 | Sacrificial Oath | Take attacks and failed saves meant for one ally for a minute a level. **def** |
3 | Burst of Glory | Allies gain +1 sacred on attacks and temporary hit points; you shine. **buff** |
3 | Raise Animal Companion | Raise dead for your bonded mount. **mount** |
3 | Chains of Light | Paralyze one creature (new save each round). **ctrl** |
2 | Bestow Grace of the Champion | Give an ally paladin powers for a round a level. **buff** |
2 | Mark of Justice | A curse triggered by a behavior you name. **util** |
2 | Resounding Blow | Your hits add 1d6 sonic, stagger your smite target (Fortitude negates) and stun on a critical. **buff** |
''')
