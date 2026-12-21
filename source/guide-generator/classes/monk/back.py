"""Monk tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every FAQ summary below comes from the FAQ text attached to the entry in the reference files (text/classes.json, text/feats.json,
# text/archetypes.json, text/magic-items.json).
FAQS = [
    ('Core flurry and BAB from other classes', 'A Core monk flurrying treats his BAB from monk levels as his monk level, and adds BAB from other classes '
     'or racial Hit Dice normally. Power Attack and Combat Expertise use that higher flurry BAB.', ['Flurry of blows (Core)']),
    ('Flurry with one weapon', 'You can make every flurry attack with a single monk weapon, or swap any of them for unarmed strikes. This applies to '
     'both monks.', ['Flurry of blows (Unchained)']),
    ('Monk weapons and proficiency', 'The monk quality lets you flurry with a weapon; it doesn\'t make you proficient with it unless the weapon text '
     'says so.', []),
    ('Ki strike cold iron and silver', 'Official added this to the Core ki pool: from 7th, while you have 1 ki, unarmed strikes count as cold iron and silver '
     'for DR. The Unchained monk has it in its text.', ['Ki pool (Core)']),
    ('Ki attack and haste', 'The extra flurry attack from 1 ki stacks with the extra attack from haste.', ['Ki pool (Core)', 'Boots of Speed']),
    ('Spider Step and Cloud Step at 20th', 'A 20th-level monk\'s unlimited slow fall still allows only 50 ft. with these feats.', ['Spider Step']),
    ('Feral Combat Training and flurry', 'A monk can use the chosen natural attack as a monk weapon in a flurry, but it adds no extra attacks to the flurry.',
     []),
    ('Perfect Strike and unarmed strikes', 'Perfect Strike works only with the weapons it names (kama, nunchaku, quarterstaff, sai, siangham); the zen '
     'archer can use it with a bow.', ['Perfect Strike', 'Zen Archer']),
    ('Pummeling Style is unarmed only', 'Pummeling Style works only with unarmed strikes.', ['Pummeling Style']),
    ('Dragon Ferocity and Tiger Claws', 'Dragon Ferocity gives twice your Str bonus on the first unarmed hit and 1.5 times on the others; Tiger Claws '
     'gets the same correction.', ['Dragon Ferocity', 'Tiger Claws']),
    ('Ki mystic has one ki pool', 'The ki mystic gets Wis-mod ki at 3rd, and at 4th a single pool of 1/2 level + Wis + 2 usable in all the usual ways.',
     ['Ki Mystic']),
    ('Martial artist and abundant step', 'The martial artist should replace abundant step with a monk bonus feat (it has no ki pool).', ['Martial Artist']),
    ('Qinggong with a second archetype', 'Allowed, but the other archetype takes its replaced abilities at their normal levels, and the qinggong monk '
     'can never pick those abilities later.', ['Qinggong Monk']),
    ('Sohei flurry in light armor', 'A sohei can flurry in light armor, but loses the AC bonus in any armor.', ['Sohei']),
    ('Tetori bonus feats', 'The tetori\'s missing feats are replaced: Stunning Pin at 2nd, Pinning Knockout at 10th, Neckbreaker at 18th.', ['Tetori']),
    ('Amulet of mighty fists price and DR', 'The price is 4,000 / 16,000 / 36,000 / 64,000 / 100,000 gp. At +3 unarmed strikes bypass cold iron and '
     'silver DR, at +4 adamantine (not hardness), at +5 alignment DR. A speed amulet doesn\'t give an extra attack with every natural weapon.',
     ['Amulet of Mighty Fists']),
]

TRAPS = [
    ['Style feats are monk bonus feats', 'Style feats are not on either monk bonus list (Scorpion Style is not a style feat). Take Dragon, Crane, Jabbing '
     'and the rest with normal feats, and meet every prerequisite.'],
    ['Bonus feats skip all prerequisites for later feats too', 'A bonus Improved Trip skips Combat Expertise, but Greater Trip taken as a normal feat '
     'still needs Combat Expertise and Int 13.'],
    ['The Core monk has full BAB', 'Only while flurrying. For feats, prestige classes, combat maneuvers (until maneuver training) and single attacks, its '
     'BAB is 3/4: Power Attack waits for 2nd and BAB +6 feats for 8th.'],
    ['The Unchained monk has a good Will save', 'It doesn\'t: Fort and Ref are good, Will is poor. Iron Will, a cloak of resistance and Wis help.'],
    ['Armor is fine with bracers', 'Armor, a shield or a medium load turns off the AC bonus, fast movement and flurry. Bracers of armor are not armor.'],
    ['Flurry with a natural attack or any weapon', 'Only unarmed strikes and monk weapons; natural attacks need Feral Combat Training (official FAQ).'],
    ['Vital Strike or Spring Attack and a flurry', 'Both replace your full attack. A monk wants to flurry every round it can.'],
    ['Stunning Fist works on anything', 'Constructs, oozes, plants, undead, incorporeal creatures and anything immune to critical hits can\'t be stunned. '
     'Against foes you can affect, the other conditions (fatigued from 4th, sickened from 8th, staggered from 12th) are often better; save the stun for the boss.'],
    ['Ki powers can be retrained later', 'A ki power can\'t be changed once chosen.'],
    ['Changing alignment is harmless', 'A non-lawful monk keeps its abilities but can never take another monk level.'],
]

GAMBIT = [
    ['Unchained is used (R0004, adopted)', 'The Unchained monk is this tome\'s default: d10, full BAB, ki powers and style strikes. The Core monk and its '
     'archetypes are covered beside it; agree with the GM whether a Core-only archetype can go on the Unchained monk. Combat Stamina is in Unchained too: '
     'confirm the stamina subsystem.'],
    ['The best monk favored class bonus (R0002)', 'With any race\'s bonus allowed, the +1/4 ki point (human, tengu, nagaji, strix, duskwalker) is the '
     'default; the kobold\'s +1/3 to the AC bonus suits a defender. The monk entries are printed under the Core monk: agree that they apply to the '
     'Unchained monk (see [[ch:abilities]]).'],
    ['Monks and firearms (R0002)', 'A monk is proficient only with its listed weapons, not all simple weapons, so firearms counted as simple don\'t help, '
     'and a firearm can\'t be used in a flurry.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a special belt '
     'holds one nonmagical tool, explosive, trap or potion you can use as a swift action. The ki attack in a flurry also takes your swift action, so '
     'choose one each round.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells (R0031 to R0037)', 'A monk casts no spells, so the world spells don\'t apply (a qinggong spell power is a spell-like ability, not a '
     'spell known). ASK YOUR GM.'],
    weapon_talents('An Unchained monk has full BAB, so its talents grow as fast as a fighter\'s; the Close talent\'s follow-through works with unarmed strikes.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) gives errata only for the Unchained monk: unarmed strike grants '
              'Unarmed Combatant, and the bonus feat list is rewritten. It gives no Core monk errata and suggests the Unchained monk. Style feats, ki '
              'powers, style strikes, vows and archetypes are untouched, but many feats they name are merged or removed.')

EITR_ROWS = [
    ['Unchained unarmed strike', 'Grants Unarmed Combatant (Dex 13) in place of Improved Unarmed Strike; it also has the Improved Grapple benefits.',
     'A free grapple feat. Feats that name Improved Unarmed Strike read it as Unarmed Combatant.', 'App. III'],
    ['Unchained bonus feat list', '1st: Catch Off-Guard, Combat Reflexes, Deflect Arrows, Dodge, Scorpion Stance. 6th: Deft Maneuvers, Gorgon\'s Fist, '
     'Greater Grapple, Powerful Maneuvers. 10th: Improved Critical, Medusa\'s Wrath, Snatch Arrows, Spring Attack.', 'Improved Grapple, Throw Anything, '
     'Mobility and the Improved maneuver feats leave; Deft Maneuvers and Powerful Maneuvers cover them.', 'App. III'],
    ['Power Attack, Combat Expertise', 'Removed; Risky Strike and Defensive Stance are free options at BAB +1.', 'Every path gains a feat. Jabbing Master '
     'and Tiger Pounce still name Power Attack: agree they are met. ASK YOUR GM.', 'App. I; App. II'],
    ['Improved Trip, Disarm, Feint', 'Removed; Deft Maneuvers (Dex 13) covers trip, disarm and feinting.', 'The tripper\'s chain is one feat shorter; '
     'Greater Trip and Tripping Strike need a ruling on their Int 13 and Combat Expertise prerequisites. ASK YOUR GM.', 'App. I'],
    ['Improved Bull Rush, Overrun, Sunder', 'Removed; Powerful Maneuvers (Str 13, BAB +1) covers them.', 'Improved Ki Throw and Hurricane Punch need a '
     'ruling. ASK YOUR GM.', 'App. I'],
    ['Dodge and Mobility', 'Merged into one feat.', 'The Jabbing chain and Shadowdancer entry cost one feat less.', 'Table 2-2'],
    ['Scorpion Style', 'Replaced by Scorpion Stance (bull rush, hamstring, overrun or trip larger foes; more with 1 ki).', 'Gorgon\'s Fist needs Scorpion '
     'Stance; Medusa\'s Wrath needs Gorgon\'s Fist and BAB +11.', 'App. I'],
    ['Weapon Focus, Improved Critical', 'Apply to a whole fighter weapon group.', 'One feat covers unarmed strikes and close weapons.', 'App. I'],
    ['Weapon Finesse, Agile Maneuvers', 'Weapon Finesse removed (finesse weapons use Dex to hit); Agile Maneuvers renamed Agile Combatant.', 'A Dex monk '
     'saves a feat; damage still needs Str or the agile property.', 'App. I; Table 2-2'],
    ['Core monk', 'No errata.', 'Use the Core lists as printed, with the feat replacements above where a list names a removed feat. ASK YOUR GM.',
     'App. III'],
]
