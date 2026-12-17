"""Warpriest tome: feats by fighting style, and feat plans 1 to 20."""

PLAN_COLUMNS = ['Two-handed (sample build)', 'Archer (composite longbow)', 'Dex melee (scimitar)']
PLANS = [
    ('1', 'Improved Initiative · Fey Foundling (human)', 'Point-Blank Shot · Precise Shot (human)', 'Weapon Finesse · Slashing Grace (human)'),
    ('3', 'Power Attack · Furious Focus (B)', 'Rapid Shot · Deadly Aim (B)', 'Power Attack · Improved Initiative (B)'),
    ('5', 'Extend Spell', 'Improved Initiative', 'Extend Spell'),
    ('6', 'Weapon Specialization (B)', 'Manyshot (B)', 'Weapon Specialization (B)'),
    ('7', 'Martial Focus', 'Martial Focus', 'Martial Focus'),
    ('9', 'Lunge · Improved Critical (B)', 'Extend Spell · Clustered Shots (B)', 'Combat Reflexes · Improved Critical (B)'),
    ('11', 'Quicken Blessing', 'Quicken Blessing', 'Quicken Blessing'),
    ('12', 'Greater Weapon Focus (B)', 'Improved Precise Shot (B)', 'Greater Weapon Focus (B)'),
    ('13', 'Critical Focus', 'Divine Interference', 'Critical Focus'),
    ('15', 'Divine Interference · Staggering Critical (B)', 'Toughness · Weapon Specialization (B)', 'Divine Interference · Staggering Critical (B)'),
    ('17', 'Toughness', 'Blessed Striker', 'Toughness'),
    ('18', 'Greater Weapon Specialization (B)', 'Pinpoint Targeting (B)', 'Greater Weapon Specialization (B)'),
    ('19', 'Blessed Striker', 'Iron Will', 'Blessed Striker'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Warpriest feats, then each fighting style: two-handed, ranged, Dex, two-weapon, shield, unarmed and more', key='feats')
    c.bottom('Own [[Power Attack]] (or [[Deadly Aim]]) and your style\'s core chain, put [[Weapon Specialization]] and the fighter-level feats in '
             'bonus slots, and take [[Quicken Blessing]] at 11th. [[Extend Spell]] makes the 1-minute buffs last two fights. A warpriest has more '
             'combat feats than most martials, so it can afford one utility feat like [[Improved Initiative]].')
    c.p(f'(B) marks a warpriest bonus feat: combat feats only, with warpriest level as BAB and as fighter level for prerequisites (Ask Your GM '
        f'#{ask["fighter"]}). Lvl is the earliest warpriest level, counting those bonus slots. Feats that name your deity\'s favored weapon need a '
        'deity (the reference files list the favored weapon of the 20 core deities only; check any other).', 'small')
    c.rated('feat', f'''
5 | Quicken Blessing | Spend two blessing uses to deliver one standard-action blessing as a swift action. Take it for your best touch blessing (War or Destruction). | lvl=11
4 | Fey Foundling | 1st level only. +2 hit points per die of magical healing you receive (cure spells and, by most readings, fervor and channel) and +2 on saves against death effects. | lvl=1; ask={ask["old"]}
4 | Extend Spell | Doubles the duration of the 1-minute buffs ([[Divine Favor]], [[Bull's Strength]]) so they cover two fights. A [[Rod of Metamagic, Extend|lesser extend rod]] does it without the higher slot. | lvl=1
3 | Divine Interference | Immediate action: sacrifice a prepared spell to make a foe reroll a hit on an ally, at a penalty equal to the spell\'s level. | lvl=11
3 | Deific Obedience | A daily ritual for a bonus, then your deity\'s boons at 12, 16 and 20 Hit Dice. Knowledge (religion) 3 ranks. | lvl=3; ask={ask["obedience"]}
3 | Divine Fighting Technique | Your deity\'s fighting technique, if it has one. Several are strong for their weapon. | lvl=1
3 | Dual Enhancement | One sacred weapon activation enhances both weapons (or both ends of a double weapon). | lvl=3
3 | Weapon of the Chosen | Swift action: your next attack with your deity\'s favored weapon counts as magic and rerolls a concealment miss. Needed for the chain. | lvl=1; ask={ask["deity"]}
4 | Greater Weapon of the Chosen | Roll two dice on a single attack with the attack action using your deity\'s weapon, and take the higher. The Vital Striker\'s feat. | lvl=3; ask={ask["deity"]}
2 | Improved Weapon of the Chosen | Weapon of the Chosen lasts all round and adds one of your deity\'s alignments for DR. A tax for the Greater feat. | lvl=3; ask={ask["deity"]}
2 | Blessed Striker | All your attacks count as the alignments you share with your deity for DR. | lvl=15
2 | Channeled Blessing | When you channel to heal, give one creature in the area a standard-action blessing instead. | lvl=4
2 | Extra Channel | Four more fervor uses a day, only for channel energy (two more channels). For a healer. | lvl=4
2 | Channel Smite | Spend a channel (two fervor uses) as a swift action to add channel damage to a melee hit. Expensive. | lvl=4
1 | Believer\'s Boon | A 1st-level domain power once a day. Meant for non-casters. | lvl=1
1 | Combat Casting | +4 to cast defensively. Fervor already casts without provoking. | lvl=1
1 | Reach Spell | Touch spells at range. Rarely worth a slot. | lvl=1
''', title='Warpriest and faith feats')
    c.rated('feat', f'''
5 | Weapon Focus | Free at 1st (focus weapon). A second Weapon Focus makes a second sacred weapon, such as a bow for a melee build. | lvl=1; eitr=5:Covers a whole fighter weapon group. Whether sacred weapon covers the whole group too is Ask Your GM #{ask["eitr"]}.
5 | Power Attack | –1 attack for +2 damage (+3 two-handed), growing every 4 BAB. Every Strength build. | lvl=3; eitr=X:Removed. Risky Strike is a free option at BAB +1 with the same numbers.
4 | Furious Focus | No Power Attack penalty on the first attack each turn with a two-handed weapon. | lvl=3; eitr=3:Still names Power Attack, which no longer exists. Agree it applies to Risky Strike.
4 | Weapon Specialization | +2 damage with one weapon. Bonus slot at 6th (fighter level 4). | lvl=6; ask={ask["fighter"]}; eitr=4:Covers a weapon group.
4 | Improved Critical | Doubles the threat range: 15–20 with a falchion, scimitar or nodachi. | lvl=9; eitr=4:Covers a weapon group.
3 | Martial Focus | +1 damage with every weapon in one fighter weapon group, and counts as weapon training for weapon mastery feats. BAB +5. | lvl=7
3 | Greater Weapon Focus | +1 more attack. Bonus slot at 9th (fighter level 8). | lvl=9; ask={ask["fighter"]}; eitr=3:Covers a weapon group.
3 | Greater Weapon Specialization | +2 more damage. Bonus slot at 12th (fighter level 12). | lvl=12; ask={ask["fighter"]}; eitr=3:Covers a weapon group.
3 | Critical Focus | +4 to confirm critical hits. The gate for the critical feats. | lvl=9
3 | Staggering Critical | A confirmed crit staggers for 1d4+1 rounds (Fort reduces it to 1). | lvl=15
3 | Blinding Critical | A confirmed crit blinds permanently (Fort for dazzled). | lvl=15
2 | Sickening Critical | A confirmed crit sickens for 1 minute, no save. | lvl=12
2 | Critical Mastery | Two critical feats on one crit. | lvl=15
3 | Lunge | +5 ft. reach until your turn ends, for –2 AC. | lvl=6
3 | Combat Reflexes | More attacks of opportunity; good with reach and [[Pin Down]]. | lvl=1
3 | Pin Down | A foe that 5-ft. steps or withdraws provokes, and a hit stops it. Fighter level 11: a bonus slot at 12th. | lvl=12; ask={ask["fighter"]}
3 | Cleaving Finish | When you drop a foe, another attack against a foe in reach. | lvl=5
2 | Improved Cleaving Finish | Cleaving Finish any number of times a round. | lvl=9
2 | Cleave | Standard action: hit one foe, then an adjacent foe. | lvl=3; eitr=3:No longer needs Power Attack, and Whirling Cleave adds a 5-ft. step.
2 | Great Cleave | Cleave keeps going while you hit. | lvl=6
2 | Cleave Through | Dwarf only: 5-ft. steps between Cleave attacks. | lvl=12; ask={ask["racelock"]}
2 | Step Up | Follow a foe that 5-ft. steps away. | lvl=3
2 | Disruptive | +4 to the DC for foes to cast defensively near you. | lvl=6
2 | Spellbreaker | Foes who fail to cast defensively near you provoke. | lvl=12
2 | Dazing Assault | –5 attack to daze on a hit (Fort DC 10 + BAB). | lvl=12
''', title='Two-handed and critical feats')
    c.rated('feat', '''
3 | Vital Strike | Roll weapon dice twice on an attack action; sacred weapon dice count. | lvl=6
3 | Devastating Strike | +2 damage per extra Vital Strike die, multiplied on a crit. | lvl=9
3 | Improved Vital Strike | Three times the dice. | lvl=12
3 | Greater Vital Strike | Four times the dice: 8d8 with Large sacred weapon dice at 18th. | lvl=18
2 | Improved Devastating Strike | Add the Devastating Strike bonus to crit confirmation. | lvl=15
''', title='Vital Strike feats')
    c.rated('feat', f'''
5 | Deadly Aim | Ranged Power Attack: –1 attack for +2 damage, growing every 4 BAB. | lvl=3; eitr=X:Removed. Risky Strike works for ranged attacks too.
4 | Precise Shot | No –4 for shooting into melee. | lvl=3; eitr=4:Now the first feat of the chain, Point-Blank Shot needs it.
4 | Rapid Shot | One more arrow on a full attack, at –2. | lvl=3; eitr=4:Needs Dex 13 and Precise Shot.
4 | Manyshot | The first full-attack shot fires two arrows. Dex 17. | lvl=6
4 | Clustered Shots | Total all hits before DR on a full attack. | lvl=6
3 | Point-Blank Shot | +1 attack and damage within 30 ft. A tax for the chain. | lvl=1; eitr=3:Needs Precise Shot.
3 | Improved Precise Shot | Ignore cover and concealment short of total. Dex 19. | lvl=12
3 | Pinpoint Targeting | One shot as a standard action ignores armor and shield bonuses. | lvl=18
3 | Two-Handed Thrower | 1 1/2 Str on a two-handed throw, and the throw is a standard action. For a thrown-weapon build. | lvl=1
3 | Ricochet Toss | A thrown weapon returns after each attack. A weapon mastery feat: needs [[Quick Draw]], [[Martial Focus]] (thrown) and a normal slot. | lvl=9; ask={ask["fighter"]}
2 | Quick Draw | Draw as a free action. Needed to full attack with thrown weapons. | lvl=3
2 | Snap Shot | Threaten 5 ft. with a bow and make attacks of opportunity. | lvl=6
2 | Improved Snap Shot | Threaten 10 ft. | lvl=9
''', title='Ranged feats')
    c.rated('feat', '''
4 | Slashing Grace | Dex to damage with one light or one-handed slashing weapon used one-handed; it counts as piercing for feats. The scimitar build. | lvl=1
4 | Fencing Grace | Dex to damage with a rapier used one-handed. | lvl=1
4 | Dervish Dance | Dex to attack and damage with a scimitar, no shield or off-hand. Needs Perform (dance) 2 ranks, a cross-class skill. | lvl=3
3 | Piranha Strike | Power Attack for light weapons. | lvl=3; eitr=3:Names Power Attack, agree it works with Risky Strike.
3 | Weapon Finesse | Dex to attack with light weapons, rapier, whip or spiked chain. Needed for the Grace feats. | lvl=1; eitr=X:Removed. Anyone can use Dex to hit with light weapons, and the rapier is agile.
2 | Agile Maneuvers | Dex instead of Str for CMB. | lvl=1; eitr=X:Renamed Agile Combatant, it adds the hamstring maneuver.
2 | Dodge | +1 dodge AC. | lvl=1; eitr=3:Includes Mobility.
1 | Mobility | +4 AC against attacks of opportunity for movement. | lvl=3; eitr=X:Merged into Dodge.
1 | Spring Attack | Move, attack and move on. Weak for a warpriest, who wants full attacks. | lvl=6
''', title='Dexterity feats')
    c.rated('feat', '''
3 | Two-Weapon Fighting | Reduces two-weapon penalties. Dex 15. | lvl=1
3 | Double Slice | Full Str on off-hand damage. | lvl=3
3 | Improved Two-Weapon Fighting | A second off-hand attack. | lvl=6; eitr=X:Merged into Greater Two-Weapon Fighting.
2 | Greater Two-Weapon Fighting | A third off-hand attack. | lvl=12; eitr=3:Now gives both extra off-hand attacks, at BAB +6 and +11.
2 | Two-Weapon Rend | Extra damage once a round when both weapons hit. | lvl=12
2 | Two-Weapon Defense | +1 shield AC while fighting with two weapons. | lvl=3
''', title='Two-weapon feats')
    c.rated('feat', '''
4 | Shield Master | No two-weapon penalty on shield attacks, and the shield\'s enhancement adds to its attack and damage. | lvl=12
3 | Improved Shield Bash | Keep your shield AC when you bash. Free for a Shieldbearer. | lvl=1
3 | Shield Slam | A free bull rush on every shield bash hit. | lvl=6
3 | Bashing Finish | A free shield bash after a melee crit. | lvl=12
2 | Shield Focus | +1 shield AC. | lvl=3; eitr=3:Also +4 AC against ranged attacks.
2 | Saving Shield | Immediate action: +2 shield AC for an adjacent ally being attacked. | lvl=1
''', title='Shield feats')
    c.rated('feat', '''
4 | Jabbing Style | +1d6 when you hit a foe you already hit with an unarmed strike that round, more with the later feats. Good with a Sacred Fist\'s flurry. | lvl=6
3 | Improved Unarmed Strike | Free for a Sacred Fist or a warpriest whose deity\'s favored weapon is the unarmed strike. | lvl=1; eitr=X:Replaced by Unarmed Combatant, which adds the Improved Grapple benefits.
3 | Dragon Style | Better charges, saves against sleep, paralysis and stun, and 1 1/2 Str on the first unarmed hit each round. | lvl=3
3 | Pummeling Style | Total all unarmed hits on one foe before DR. | lvl=6
3 | Crusader\'s Flurry | A Sacred Fist uses its deity\'s favored weapon as a monk weapon in the flurry. Needs channel energy. | lvl=4
3 | Dragon Ferocity | More Str on Dragon Style hits. Needs [[Stunning Fist]]. | lvl=11
2 | Stunning Fist | Stun on an unarmed hit (Fort negates). A tax for Dragon Ferocity. | lvl=9
2 | Feral Combat Training | Use one natural weapon with feats that need Improved Unarmed Strike. For a Feral Champion. | lvl=3
2 | Jabbing Dancer | A 5-ft. move after each unarmed hit in Jabbing Style. | lvl=9
''', title='Unarmed and natural attack feats')
    c.rated('feat', f'''
4 | Cornugon Smash | A free demoralize when you hit with Power Attack. Intimidate 6 ranks. | lvl=6; eitr=3:Names Power Attack, agree it works with Risky Strike.
3 | Intimidating Prowess | Add Str to Intimidate. | lvl=1
3 | Hurtful | After a successful demoralize, a swift-action melee attack. Competes with fervor for the swift action. | lvl=3
3 | Shatter Defenses | Shaken foes you hit are flat-footed to you. | lvl=6
3 | Improved Trip | +2 to trip, no attack of opportunity. | lvl=3; eitr=X:Removed, Deft Maneuvers covers it.
3 | Greater Trip | Tripped foes provoke. | lvl=6
3 | Quick Dirty Trick | A dirty trick in place of your first attack. | lvl=6
2 | Dazzling Display | Full-round demoralize of every foe within 30 ft. | lvl=1
2 | Enforcer | A free demoralize when you deal nonlethal damage. For a Proselytizer. | lvl=1
2 | Improved Dirty Trick | +2 to dirty trick, no attack of opportunity. | lvl=3; eitr=X:Removed, Deft Maneuvers covers it.
2 | Greater Dirty Trick | Dirty trick penalties last longer. | lvl=6
1 | Combat Expertise | Int 13. A tax for the maneuver chains. | lvl=1; eitr=X:Removed, Defensive Stance is a free option.
''', title='Fear and maneuver feats')
    c.rated('feat', f'''
4 | Spirited Charge | Double damage on a mounted charge (triple with a lance). | lvl=3
3 | Mounted Combat | A Ride check negates a hit on your mount once a round. | lvl=1
3 | Ride-By Attack | Move before and after a mounted charge. | lvl=3
3 | Monstrous Mount | An exotic beast as your Divine Commander\'s mount. | lvl=5
3 | Beast Rider | Half-orc or orc: bigger mounts such as an elephant. | lvl=7; ask={ask["racelock"]}
2 | Undersized Mount | Ride a mount your own size. | lvl=1
''', title='Mounted feats')
    c.rated('feat', f'''
4 | Improved Initiative | +4 initiative. Cast your swift buff before the enemy acts. | lvl=1
4 | Leadership | A cohort is a second character\'s worth of actions. | lvl=7; ask={ask["leadership"]}
3 | Steel Soul | Dwarf: +4 on saves against spells instead of +2. | lvl=1; ask={ask["racelock"]}
3 | Craft Wondrous Item | Cheaper belts, headbands and cloaks if your GM allows the time. | lvl=3; ask={ask["crafting"]}
3 | Improved Iron Will | Reroll a Will save once a day. | lvl=3
2 | Iron Will | +2 Will (already a good save). | lvl=1
2 | Lightning Reflexes | +2 Reflex, your weak save. | lvl=1
2 | Toughness | +3 hit points, +1 per Hit Die past 3. | lvl=1
2 | Diehard | Stay conscious below 0 hit points. | lvl=3
2 | Stalwart | Trade the dodge AC from fighting defensively for DR. | lvl=7
2 | Improved Stalwart | Doubles Stalwart\'s DR. | lvl=15
2 | Craft Magic Arms and Armor | Sacred weapon and sacred armor add enhancement already, so crafting matters less. | lvl=5; ask={ask["crafting"]}
1 | Endurance | A tax for Diehard. | lvl=1
1 | Great Fortitude | +2 Fortitude (already a good save). | lvl=1
''', title='Defence, general and crafting feats')
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='25-point buy, human (a bonus feat at 1st). (B) is a warpriest bonus feat. Levels with no feat are left out. Under EitR, '
                 'Power Attack and Deadly Aim become the free Risky Strike option, Weapon Finesse is removed, and Point-Blank Shot needs Precise '
                 'Shot (take Precise Shot first); fill the freed slots with Toughness, Iron Will or Improved Initiative.')
    g.feat_plans = {'page': None, 'columns': PLAN_COLUMNS, 'rows': [{'lvl': l, 'plans': list(p)} for l, *p in PLANS]}
