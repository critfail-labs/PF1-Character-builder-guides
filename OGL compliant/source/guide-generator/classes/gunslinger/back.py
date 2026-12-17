"""Gunslinger tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every summary below comes from the FAQ text attached to the entry in the reference files (text/rules.json, text/class-options.json,
# text/equipment.json, text/feats.json).
FAQS = [
    ('Dead shot counts only BAB attacks', 'Dead shot makes one roll per attack from base attack bonus (two at 7th, three at 11th, four at 16th). '
     'Rapid Shot and haste add no rolls. Official calls it a backup for hardness and misfire-prone situations.', ['Dead Shot']),
    ('No misfire on a critical confirmation', 'You cannot misfire on a critical hit confirmation roll; a misfire result there is a normal roll '
     'that may or may not confirm.', []),
    ('Rapid Reload with advanced firearms', 'Advanced firearms get no extra reduction from metal cartridges; their reload is a move action, and '
     'Rapid Reload makes it a free action.', ['Rapid Reload', 'Revolver', 'Rifle']),
    ('Big guns for small shooters', 'A firearm\'s size never changes how many hands it takes, but that does not let a Medium character use a '
     'two-handed firearm sized for a Large or larger creature (or a Small character a Medium one). Goblins have [[Goblin Gunslinger]].',
     ['Goblin Gunslinger']),
    ('Snap Shot and Combat Reflexes', 'With Snap Shot and Combat Reflexes you can make several ranged attacks of opportunity, as long as you can '
     'reload as a free action as part of each one.', ['Snap Shot']),
    ('Prone Shooter was rewritten', 'The feat lost its Weapon Focus prerequisite; prone since your last turn, you take only -2 AC against melee '
     'and get +6 against ranged attacks.', ['Prone Shooter']),
    ('Double-barreled weapons', 'The double-barreled musket\'s range increment is 40 ft. (10 ft. was a misprint), and the double-barreled pistol '
     'and shotgun use the musket\'s corrected wording.', ['Double-barreled musket', 'Double-barreled pistol', 'Double-barreled shotgun']),
    ('Mithral armor and class features', 'Mithral armor counts as one category lighter for class features that limit armor, so a mithral '
     'breastplate keeps nimble (light armor) and a mithral full plate allows gunslinger\'s dodge (medium armor).', []),
    ('Vital Strike only on the attack action', 'Vital Strike works only with the attack action, not a charge or similar full-round actions.',
     ['Vital Strike']),
    ('Point-Blank Shot and splash weapons', 'Point-Blank Shot\'s damage applies only to the direct hit of a splash weapon (or a bomb), not the '
     'splash.', ['Point-Blank Shot']),
]

TRAPS = [
    ['Guns hit touch AC at any range', 'An early gun only inside its first range increment (20 ft. for a pistol); advanced guns in their first '
     'five. Beyond that you need deadeye (1 grit per increment), a [[Far-Reaching Sight]] or the [[Distance]] ability.'],
    ['Rapid Reload alone makes a pistol free to reload', 'It makes a pistol a move action. You need paper cartridges too (one step faster) for a '
     'free action, and a musket needs fast musket or lightning reload as well.'],
    ['Reloading is safe in melee', 'Reloading provokes. Lightning reload (11th), [[Deft Shootist]], the vaulter\'s art of the gun and '
     '[[Protective Line]] are the ways out.'],
    ['Deadly Aim does nothing for gun shots', 'Its text excludes touch attacks, but the firearm rules say a shot resolved against touch AC is '
     'not a touch attack for feats such as Deadly Aim. It adds its damage in full.'],
    ['Grit comes back after a rest', 'You start each day with grit equal to your Wisdom modifier. In a fight it comes back only from confirmed '
     'criticals and killing blows with a firearm (or a daring act, if your table uses it), and not from easy targets.'],
    ['Dead shot is your big attack', 'Only BAB attacks count (FAQ), so a full attack with Rapid Shot usually does more. Use it against hardness and '
     'damage reduction.'],
    ['Gun training covers every gun', 'One specific type per training (pistol, musket...), a new type at 9th, 13th and 17th. Only the Personal '
     'Armory capstone covers all firearms.'],
    ['Nimble works in any armor', 'Light or no armor only, and it goes away whenever you lose your Dex bonus. A mithral breastplate counts as light (FAQ).'],
    ['The battered gun is worth something', 'Others treat it as broken, and it sells for scrap (4d10 gp). Upgrade it to masterwork with Gunsmithing '
     'for 300 gp and a day.'],
    ['Bonus feats can be anything', 'They must be combat or grit feats. Impressive Grit is a weapon mastery feat, so it goes in a normal feat '
     'slot.'],
    ['True grit and Signature Deed reduce every deed', 'Slinger\'s luck, the pistolero\'s up close and deadly, the stranger\'s clipping shot and '
     'the bolt ace\'s sharp shoot say their cost can\'t be reduced.'],
    ['A Pistolero has deadeye from 1st', 'She gets deadeye at 7th, in place of startling shot.'],
    ['Startling shot and lightning reload cost grit', 'They only need 1 grit in the pool. So do gunslinger initiative, utility shot and evasive.'],
]

GAMBIT = [
    ['**Firearms are simple weapons at a tenth of the price (R0002)**', 'The biggest house rule for this class. Every gun, early or advanced, '
     'is a simple weapon, so every class with simple weapon proficiency shoots touch AC with no feat, and a pistol costs 100 gp, a revolver 400 gp '
     'and a rifle 500 gp. For a gunslinger: buy a revolver or rifle as soon as you can afford one (a free-action reload with Rapid Reload, FAQ). '
     'The Pistolero\'s and Musket Master\'s proficiency limits stop mattering. See the Gambit prices beside every gun in [[ch:firearms]].'],
    ['Ammunition at the Gambit (R0002)', 'If the tenth covers ammunition too, a paper cartridge costs 1.2 gp and silver and adamantine bullets '
     'become routine; if it covers only the guns, ammunition is now most of your firearm spending. ASK YOUR GM which.'],
    ['Gunsmith and Gunsmithing at the Gambit (R0002)', 'The battered gun is worth less when a new pistol costs 100 gp, and the 300 gp masterwork '
     'upgrade can cost more than a new gun (ASK YOUR GM whether masterwork on a gun is also a tenth). Gunsmithing still matters: restoring a '
     'broken gun each day, and ammunition at a tenth (cartridges at half).'],
    ['Multiclassing at the Gambit (R0002)', 'Nobody dips gunslinger for proficiency any more. The reasons to take gunslinger levels are grit, '
     'deeds, gun training and nimble, and the reason to stay is that other classes now shoot touch AC too: the gunslinger\'s edge is Dex to '
     'damage, deeds and the bonus feats. A fighter, ranger or slayer who shoots gains most from gunslinger 1 or 5 (see [[ch:multiclass]]).'],
    ['Exotic Weapon Proficiency (firearms) prerequisites (R0002)', 'Musketeer\'s Dodge, Musketeer\'s Reposition, the Villain Codex Covering Fire and '
     'Protective Line name Exotic Weapon Proficiency (firearms). With guns simple, ASK YOUR GM whether simple proficiency meets it (this tome '
     'assumes it does).'],
    ['The best gunslinger favored class bonus (R0002)', 'Any race\'s bonus is allowed: the human, half-elf, hobgoblin or fetchling +1/4 grit for '
     'most builds, the kobold\'s +1/4 nimble (up to +4) for AC, or the ifrit\'s +1/2 gunslinger initiative.'],
    ['EitR is in use (R0001, adopted)', 'At this table EitR is live. For a gunslinger the big question is Rapid Reload: EitR rewrites it for '
     'crossbows and thrown weapons only. ASK YOUR GM to let it take the firearms group; without it, a pistol reloads as a move action with '
     'cartridges until lightning reload at 11th. Deadly Aim is gone (Risky Strike is free), and Dodge includes Mobility (Deft Shootist is '
     'cheaper).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The gunslinger has no Unchained version. [[Combat Stamina]] tricks (Rapid Reload\'s speeds any reload '
     'by a step) and the Unchained rogue dip are open; ask whether stamina is used.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a '
     'special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. A potion of cure light wounds or an '
     'alchemical item is the obvious pick; whether a loaded backup gun counts is not stated (ASK YOUR GM).'],
    ['Spontaneous progression and extra spells (R0005, R0002)', 'Not used: the gunslinger casts no spells.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    weapon_talents('A gunslinger has full BAB, so talents grow as fast as a fighter\'s. The Pistols and Shotguns talents are the ones to ask about.'),
    ['World spells (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally, or take one) matters only if a caster in '
     'the party has it. HOUSE RULE: read the full text in the Gambit rules.'],
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no gunslinger errata; its effect comes from the feat '
              'changes. The biggest is Rapid Reload, rewritten for crossbows and thrown weapons only. Class features, deeds, dares, archetypes, '
              'firearms and items do not depend on it.')

EITR_ROWS = [
    ['Rapid Reload', 'Choose the crossbows or thrown group: free reload for hand and light crossbows and slings, move action for heavy '
     'crossbows, and it no longer provokes.', 'No firearm version as written. Most gunslinger paths need a ruling (let it take the firearms group); '
     'without one, cartridges and lightning reload (11th) are the only speed-ups. The Bolt Ace gains (no attacks of opportunity). ASK YOUR GM.',
     'Ch. 1; Table 2-2'],
    ['Deadly Aim', 'Removed; Risky Strike (-1 attack, +2 damage, rising with BAB) is free at BAB +1.', 'A free feat for every path. Risky Strike '
     'also excludes touch attacks; the firearm rule that gun shots are not touch attacks names Deadly Aim, so agree whether it covers Risky Strike. Redirected Shot loses its prerequisite.', 'App. I; App. II'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot has no prerequisite; Point-Blank Shot, Rapid Shot and Far Shot need Precise Shot.',
     'Take Precise Shot first. Clustered Shots and Snap Shot still name Point-Blank Shot, so the feat count is the same.', 'Ch. 1 feat table'],
    ['Exotic Weapon Proficiency', 'Removed; Weapon Proficiency covers one fighter weapon group.', 'A gunslinger is proficient anyway. Musketeer '
     'feats and Protective Line name it: agree they need firearm proficiency.', 'App. I; Ch. 1'],
    ['Weapon Focus and Improved Critical', 'Apply to a whole fighter weapon group.', 'One feat covers every firearm: a second gun for Snap Shot '
     'costs nothing.', 'Ch. 1'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Deft Shootist, Leaping Shot and Shot on the Run need one feat less.', 'Table 2-2'],
    ['Two-weapon fighting', 'Improved Two-Weapon Fighting is merged into Greater Two-Weapon Fighting (Dex 15, BAB +6).', 'A two-gun or sword and '
     'pistol path gets both extra off-hand attacks at 6th.', 'Table 2-2'],
    ['Weapon Finesse and Combat Expertise', 'Removed; finesse weapons always use Dex, and Defensive Stance is free.', 'A sword and pistol '
     'buccaneer saves Weapon Finesse; Fencing Grace\'s prerequisite is gone. Improved Called Shot loses Combat Expertise.', 'App. I; App. IV'],
]
