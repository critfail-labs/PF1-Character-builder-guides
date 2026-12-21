"""Brawler tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""

FAQS = [
    ('Pummeling Style is unarmed only', 'Pummeling Style works only with unarmed strikes: "You can only use Pummeling Style with unarmed strikes."', ['Pummeling Style']),
    ('Dragon Ferocity and Tiger Claws', 'Dragon Ferocity adds another half Strength bonus: twice your Strength bonus on the first unarmed hit and 1.5 times on the others. '
     'Tiger Claws gets the same correction to its Strength wording.', ['Dragon Ferocity', 'Tiger Claws']),
    ('Boar Style is not ongoing bleed', 'Boar Style deals 2d6 extra damage once when you hit a foe twice, like rend. Only Boar Shred deals ongoing bleed.', ['Boar Style']),
    ('Greater Trip with Vicious Stomp', 'Together they provoke two attacks of opportunity when you trip a foe: the triggers are similar but different.', ['Greater Trip', 'Vicious Stomp']),
    ('Vital Strike on a charge', 'Vital Strike needs the attack action, so it works neither with Spring Attack nor on a charge.', ['Vital Strike']),
    ('Amulet of mighty fists', 'The price is reduced to 4,000 / 16,000 / 36,000 / 64,000 / 100,000 gp. At +3 the amulet lets natural attacks bypass cold iron and silver DR, '
     'at +4 adamantine (not hardness), at +5 alignment DR.', ['Amulet of Mighty Fists']),
    ('Mithral armor and class limits', 'Mithral counts as one category lighter when a class feature demands lighter armor. A brawler keeps the AC bonus in a mithral breastplate.', ['Mithral']),
    ('Slashing Grace and flurries', 'Slashing Grace doesn\'t work with flurry of blows, brawler\'s flurry, two-weapon fighting or spell combat.', []),
    ('Feral Combat Training and flurry', 'For a monk, the chosen natural attack can be used in a flurry of blows as if it were a monk weapon. The FAQ names only the monk\'s flurry.',
     ['Feral Combat Training']),
]

TRAPS = [
    ['Brawler\'s flurry works like a monk\'s flurry', 'It is two-weapon fighting: you get Two-Weapon Fighting (later Improved and Greater) while you flurry, with its penalties. '
     'It does add full Strength on every attack.'],
    ['You can add natural attacks to a flurry', 'No: a brawler with natural weapons can\'t use them in brawler\'s flurry or alongside it.'],
    ['Martial flexibility ignores prerequisites', 'You must meet every prerequisite. From 6th one borrowed feat can meet another\'s prerequisite.'],
    ['Flurry gives Two-Weapon Fighting for feats', 'Only while you flurry. Most tables don\'t let it count as a prerequisite for other feats (Ask Your GM).'],
    ['Close weapons work with Pummeling and Jabbing', 'Both styles need unarmed strikes (Pummeling Style by official FAQ). Close weapon mastery and the styles don\'t mix.'],
    ['The AC bonus works in any armor', 'Lost in medium or heavy armor, with a medium or heavy load, or when immobilized or helpless. Mithral breastplate is fine (official FAQ).'],
    ['Knockout works on anything', 'Creatures immune to critical hits or nonlethal damage are immune. Declare it before the attack roll.'],
    ['Stunning Fist gives one use per 4 levels', 'Martial training counts you as a monk for Stunning Fist, so you get one use per brawler level, plus one per 4 levels in other classes.'],
    ['Brawler\'s strike gives an enhancement bonus', 'It only counts for overcoming DR (and hardness at 17th). You still need an amulet of mighty fists to hit.'],
    ['Power Attack adds full damage to every flurry attack', 'By RAW the off-hand attacks get half the damage bonus; the flurry gives full Strength, not full Power Attack (Ask Your GM).'],
    ['Vital Strike works on a charge', 'No: it needs the attack action (official FAQ).'],
]

GAMBIT = [
    ['Unchained is used (R0004, adopted)', 'Combat Stamina and its combat tricks are available, but confirm the stamina subsystem itself (Ask Your GM).'],
    ['Weapon talents (R0028 to R0030, designated rules channel)', 'Basic Close Quarters Combat (close weapons): once a round, when you miss in a full attack or standard attack, '
     'a free attack with a close weapon or unarmed strike at –4. Strong for a flurry. One talent group at a time; switch as a free action on your turn. Not on the adopted list: confirm.'],
    ['Training room (ship module)', 'A full-BAB teacher of 6th level or higher can teach combat feats. A brawler can teach the feats it owns.'],
]

EITR_INTRO = ('The brawler is not rewritten by EitR, but most of its favourite feats are. Martial flexibility lends whatever feats exist at your table, so it '
              'keeps working, and often gets cheaper because one EitR feat covers what took two or three.')

EITR_ROWS = [
    ['Improved Unarmed Strike', 'Replaced by Unarmed Combatant (Dex 13), which also has the Improved Grapple benefits.', 'EitR changes the monk\'s free feat to Unarmed Combatant; agree the same for the brawler. Grapple borrows become free.', 'App. I; App. III'],
    ['Power Attack, Combat Expertise', 'Removed; Risky Strike and Defensive Stance become free options at BAB +1.', 'Two feats freed. Jabbing Master and Dazing Assault still name Power Attack: agree it is met.', 'App. I; App. II'],
    ['Improved Trip, Disarm, Dirty Trick, Feint, Reposition, Steal', 'Removed; Deft Maneuvers (Dex 13) covers them all.', 'One feat, or one flexibility use, opens every Greater maneuver feat.', 'App. I'],
    ['Improved Bull Rush, Overrun, Sunder', 'Removed; Powerful Maneuvers (Str 13, BAB +1) covers them.', 'The Living Avalanche\'s free feats need a ruling.', 'App. I'],
    ['Dodge and Mobility', 'Merged into one feat.', 'The Jabbing chain costs one feat less.', 'App. I'],
    ['Improved and Greater Two-Weapon Fighting', 'Greater Two-Weapon Fighting now combines both (extra off-hand attacks at BAB +6 and +11).', 'Brawler\'s flurry names Improved Two-Weapon Fighting at 8th: agree what it grants.', 'Table 2-2'],
    ['Scorpion Style', 'Replaced by Scorpion Stance.', 'The Medusa\'s Wrath chain changes.', 'App. I'],
    ['Weapon Finesse', 'Removed; unarmed strikes are always finesse weapons.', 'Dex to hit with unarmed strikes for free. Damage still uses Strength.', 'App. IV'],
]
