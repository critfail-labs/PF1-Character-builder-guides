"""Bloodrager tome: spells 1st to 4th. Rated spells first at each level, then every other spell on the bloodrager list by name (added by the
generator). Each note was written from the spell's text in builder-ref. Spell levels are the bloodrager levels.
"""


def spells(g, ask):
    c = g.chapter('Spells, 1st to 4th Level', 'The bloodrager list: buffs you can cast while raging', key='spells')
    c.bottom('You cast to make yourself hit harder and survive: [[Enlarge Person]] and [[Shield]] at 4th, [[Blood Armor]], [[False Life]] and '
             '[[Pouncing Fury]] at 7th, [[Haste]] at 10th, [[Stoneskin]] at 13th. From 11th, greater bloodrage applies a touch or personal '
             'spell of 2nd level or lower for the whole rage as you enter it, so your best 2nd-level buffs become free-action buffs that last all fight.')
    c.p(f'Each level starts with the rated spells, best first. After the table, every other spell on the bloodrager list at that level appears '
        f'by name with a link to its rules. You cast 1st-level spells from 4th, 2nd from 7th, 3rd from 10th and 4th from 13th, and blood casting '
        f'lets you cast them while raging. Your caster level is Ask Your GM #{ask["caster"]}. **GB** marks a touch or personal spell of 2nd level '
        'or lower that works with greater bloodrage. Tags: **buff** buff, **def** defence, **melee** melee, **move** movement, **ctrl** control, '
        '**dmg** damage, **heal** healing, **util** utility. *Self* means only you.', 'small')
    c.spells(1, '''
5 | Enlarge Person | Large for a minute a level: +2 Str, reach, bigger weapon dice. A full round to cast, so cast it before the fight or on round 1. It doesn\'t stack with demonic bulk or other size increases. **buff** |
5 | Shield | +4 shield AC, which also works against incorporeal touch, and no magic missiles, for a minute a level (self). **def** **GB** |
4 | Long Arm | +5 ft. reach for a minute a level (self). With a polearm or Combat Reflexes it controls a whole area. **melee** **GB** |
4 | Line in the Sand | For a round a level, extra attacks of opportunity (your Cha modifier) against creatures in the area. **melee** |
4 | Mage Armor | +4 armor AC for an hour a level. Useful only if you wear no armor, such as a bloody-knuckled rowdy or a blood conduit. **def** **GB** |
4 | Expeditious Retreat | +30 ft. land speed for a minute a level (self). Charge further. **move** **GB** |
3 | Blurred Movement | Blur, but only while you move 10 ft. or more, for a minute a level (self). Protects you from attacks of opportunity on the way in. **def** **GB** |
3 | Magic Weapon | +1 enhancement on one weapon. Low-level answer to DR/magic. **melee** **GB** |
3 | True Strike | +20 insight on your next attack roll. One big Vital Strike, or a sure hit against a foe with concealment. **melee** **GB** |
3 | Cheetah\'s Sprint | A swift action: charge or run up to ten times your base speed this turn. **move** **GB** |
3 | Stone Fist | Unarmed strikes deal 1d6 lethal and don\'t provoke, for a minute a level (self). For a rowdy before monk damage grows. **melee** **GB** |
3 | Shocking Grasp | 1d6 electricity per caster level (max 5d6), +3 to hit a target in metal armor. A blood conduit delivers it through a grapple. **dmg** **GB** |
3 | Infernal Healing | Fast healing 1 for a minute: 10 hit points of out-of-combat healing for a slot. **heal** **GB** |
3 | Celestial Healing | The good-aligned version of infernal healing: fast healing 1, a round per 2 levels. **heal** **GB** |
3 | Unerring Weapon | +2 to confirm critical hits for a round a level. **melee** |
3 | Phantom Blood | Temporary hit points if the end of your bloodrage would knock you out or kill you. **def** **GB** |
3 | Protection from Evil | +2 deflection AC and saves against evil, and protection from mental control. **def** **GB** |
3 | Feather Fall | An immediate action that saves the party from a fall. **util** |
3 | Endure Elements | Ignore heat and cold for a day. **util** **GB** |
2 | Ray of Enfeeblement | –1d6+1 Str per two caster levels on a ranged touch. **ctrl** |
2 | Burning Hands | A small cone, 1d4 per caster level (max 5d4). Elemental bloodline spell. **dmg** |
2 | Magic Missile | Unerring force damage at range. Arcane bloodline spell. **dmg** |
2 | Mount | A light horse or pony for 2 hours a level. **util** |
''')
    c.spells(2, '''
5 | Pouncing Fury | When you charge, a full attack with your claws (one attack per claw) for a round a level (self). With greater bloodrage it lasts the whole rage: pounce for any clawed bloodrager. **melee** **GB** |
5 | False Life | 1d10 + caster level temporary hit points (max +10) for an hour a level (self). Cast it in the morning or apply it with greater bloodrage. **def** **GB** |
5 | Blood Armor | Your armor gains +1 enhancement AC each time you take 5 or more piercing or slashing damage, up to +5, for a minute a level (self). **def** **GB** |
4 | Mirror Image | 1d4 images plus one per three caster levels (max 8) for a minute a level (self). Great at 11th with greater bloodrage. **def** **GB** |
4 | Ironskin | +4 enhancement to natural armor (more at higher levels), and you can end it to turn a critical hit or sneak attack into a normal hit (self). **def** **GB** |
4 | Protection from Arrows | DR 10/magic against ranged weapons for an hour a level, until it stops a set amount. **def** **GB** |
4 | Resist Energy | Resistance 10 to one energy, rising with level, for 10 minutes a level. **def** **GB** |
4 | Bull\'s Strength | +4 enhancement to Str for a minute a level. Skip it once you have a belt. **buff** **GB** |
4 | Ablative Barrier | +2 armor AC and the first 5 lethal damage of each attack becomes nonlethal, for an hour a level. Cast in the morning. **def** **GB** |
3 | Bear\'s Endurance | +4 enhancement to Con: hit points and Fortitude. Temporary Con never adds rounds of bloodrage. **buff** **GB** |
3 | Cat\'s Grace | +4 Dex: AC and Reflex. **buff** **GB** |
3 | Elemental Touch | A touch attack, and your unarmed strike or one claw or slam, deals +1d6 energy with a rider (electricity staggers on a failed save) for a round a level (self). **melee** **GB** |
3 | Glitterdust | Blinds a group (Will negates) and outlines invisible foes. The bloodrager\'s answer to invisibility. **ctrl** |
3 | See Invisibility | See invisible and ethereal creatures for 10 minutes a level (self). **util** **GB** |
3 | Scorching Ray | One ray of 4d6 fire, more rays from 7th and 11th caster level. Elemental and infernal bloodline spell. **dmg** |
3 | Spider Climb | Climb speed 20 ft. with hands free. **move** **GB** |
3 | Extreme Flexibility | +1 dodge AC and +4 against grapples for a minute a level (self). **def** **GB** |
3 | Defensive Shock | Creatures that strike you take 1d6 electricity per two caster levels (max 6d6), until discharged. **def** **GB** |
2 | Animal Aspect | One animal trait for a minute a level (self). **buff** **GB** |
2 | Eagle\'s Splendor | +4 Cha: more spells per day and higher DCs. **buff** **GB** |
2 | Shadow Claws | Two primary claws (1d4, plus 1 Str damage unless the foe makes a Fortitude save) for a minute a level, for a bloodline with no claws. Then add Pouncing Fury. **melee** **GB** |
2 | Frigid Touch | A 4d6 cold touch that staggers for a round. **dmg** **GB** |
''')
    c.spells(3, '''
5 | Haste | An extra attack on a full attack, +1 attack and dodge AC and +30 ft. speed for you and allies, a round a level. Close range, so greater bloodrage can\'t apply it: cast it on round 1. **buff** |
4 | Magic Weapon, Greater | +1 enhancement per four caster levels (max +5) on one weapon for an hour a level. Cast in the morning. **melee** |
4 | Fly | Fly 60 ft. (40 ft. in medium armor) for a minute a level. **move** |
4 | Heroism | +2 morale on attacks, saves and skills. It doesn\'t stack with other morale bonuses to the same roll. **buff** |
4 | Beast Shape I | A Small or Medium animal form with its natural attacks and some movement for a minute a level (self). Works with spontaneous change (shapechanger bloodline) and the rageshaper. **melee** |
4 | Monstrous Physique I | A Small or Medium monstrous humanoid form (self). **melee** |
4 | Protection from Energy | Immunity to one energy until it absorbs 12 points per caster level. **def** |
3 | Burst of Speed | A swift action: +20 ft. speed and movement that doesn\'t provoke this turn. **move** |
3 | Locate Weakness | Roll critical damage dice twice and take the higher, for a minute a level (self). **melee** |
3 | Keen Edge | Double a weapon\'s threat range for 10 minutes a level. It doesn\'t stack with Improved Critical. **melee** |
3 | Countless Eyes | All-around vision and you can\'t be flanked, for an hour a level. **def** |
3 | Clay Skin | DR 5/adamantine until it stops 5 damage per caster level. **def** |
3 | Resinous Skin | DR 5/piercing and help against disarms for 10 minutes a level (self). **def** |
3 | Allied Cloak | +2 shield AC and a cloak that aids your attacks or skills, a round a level (self). **def** |
3 | Titanic Anchoring | Bull rushes, grapples, overruns, repositions and trips by creatures your size or smaller always fail, a round a level (self). **def** |
3 | Fireball | 1d6 per caster level in a 20-ft. radius. A ranged option when you can\'t reach. **dmg** |
3 | Vampiric Touch | 1d6 per two caster levels and as many temporary hit points. **dmg** |
3 | Slow | Up to one foe per level staggered and slowed (Will negates). **ctrl** |
3 | Rage | +2 Str and Con and +1 Will to allies. Not for you: a new rage replaces your bloodrage (official FAQ). **buff** |
2 | Lightning Bolt | A 120-ft. line, 1d6 per caster level. Arcane and naga bloodline spell. **dmg** |
2 | Phantom Steed | A fast magical mount for an hour a level. **util** |
''')
    c.spells(4, '''
5 | Stoneskin | DR 10/adamantine until it stops 10 points per caster level (max 150). Needs granite and diamond dust worth 250 gp each cast. **def** |
4 | False Life, Greater | 2d10 + caster level temporary hit points (max +20) for an hour a level (self). **def** |
4 | Beast Shape II | A Tiny or Large animal form with pounce, grab, trip and better movement (self). **melee** |
4 | Monstrous Physique II | A Tiny or Large monstrous humanoid form (self). **melee** |
4 | Fire Shield | Attackers take fire or cold damage, and you resist the other, for a round a level (self). **def** |
4 | Enlarge Person, Mass | Enlarge yourself and the party\'s martials at once. **buff** |
4 | Elemental Body I | A Small elemental form (self). Elemental bloodline spell. **util** |
3 | Dimensional Blade | A swift action: your weapon attacks against touch AC for a round. **melee** |
3 | Shocking Image | Mirror image whose images shock attackers who destroy them (self). **def** |
3 | Horrific Doubles | Mirror image that can shake foes who see it (self). **def** |
3 | Black Tentacles | Grapples everything in a 20-ft. radius. **ctrl** |
3 | Confusion | Area confusion (Will negates). **ctrl** |
3 | Fear | A cone of panic (Will partial). **ctrl** |
3 | Wreath of Blades | Spinning blades around you hurt foes who start their turn near you, a round a level. **dmg** |
3 | Celestial Healing, Greater | Fast healing 4 for a round per 2 levels. **heal** |
2 | Dragon\'s Breath | A breath weapon of 1d6 per caster level (max 12d6). **dmg** |
2 | Ball Lightning | Globes of lightning you steer each round. **dmg** |
''')
