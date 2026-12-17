"""Investigator tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows).

The investigator FAQ (spell trigger items) is in the class text in builder-ref; the others are attached to the discovery, feats and spells
an investigator uses (featb.py and the FAQ text in builder-ref). EitR facts are from data/eitr.json and text/eitr.json; EitR has no
investigator errata, so only feats change.
"""
from classes.common.gambit_rows import weapon_talents

FAQS = [
    ('Investigators can\'t use spell trigger items', 'The alchemist\'s line that lets extracts count for spell trigger items was left out of '
     'the investigator on purpose: no wands or staves through your class. Use Magic Device still works.', ['Alchemy', 'Device Talent']),
    ('Infusions of personal formulae', 'An infused extract of a personal-range formula, such as true strike, can be drunk by someone else. Official '
     'noted the design team may close this loophole.', ['Infusion', 'True Strike']),
    ('Weapon Finesse and combat maneuvers', 'With a finesse weapon, Dexterity replaces Strength on disarm, sunder and trip checks (the maneuvers '
     'made with the weapon), not on the others.', ['Weapon Finesse', 'Toppling Strike']),
    ('Haste and unarmed strikes', 'Haste\'s extra attack works with any full attack, unarmed strikes included, but not with single attacks.',
     ['Haste']),
    ('True seeing and phantasmal killer', 'True seeing protects you: you see that nothing is really there.', ['True Seeing']),
    ('Contact other plane and taking 10', 'You can\'t take 10 on the Intelligence check: the threat to your mind is a distraction.',
     ['Contact Other Plane']),
    ('Rapid Reload and advanced firearms', 'Advanced firearms get no extra reload reduction from metal cartridges; their listed reload time '
     'applies.', ['Rapid Reload']),
]

TRAPS = [
    ['Make the studied strike on your first hit', 'It ends studied combat. Keep the study\'s bonus for the whole full attack and strike on the '
     'last hit, or on the hit that drops the foe.'],
    ['Study a foe you will shoot', 'Studied combat and studied strike are melee only. The star watcher\'s shooting star is the one exception, '
     'and only with a thrown starknife.'],
    ['Plan on wands', 'Official\'s FAQ: your class can\'t use spell trigger items. Use Magic Device (with Pragmatic Activator) or the device '
     'talent is the way.'],
    ['Take Weapon Finesse for the sword cane', 'The sword cane is a one-handed weapon, not a finesse weapon. Use a rapier, short sword or sap.'],
    ['Spend inspiration on every attack at low level', 'Attacks and saves cost two uses each until combat inspiration (9th). Keep the pool for '
     'skills, saves that matter and the one swing that must hit.'],
    ['Expect free inspiration on untrained Knowledge', 'Keen recollection lets you try any Knowledge untrained, but free inspiration needs '
     'training (or inspired intelligence).'],
    ['Study the same foe again next round', 'Once studied, a foe can\'t be studied again for 24 hours unless you spend one inspiration.'],
    ['Brew a Strength mutagen', 'It costs 2 Intelligence while it lasts: fewer rounds of study and lower DCs. A Dexterity mutagen costs only '
     'Wisdom.'],
    ['Skip quick study', 'Without it, studying takes your move action, so you can\'t study and full attack in the same turn.'],
]

GAMBIT = [
    ['Extra spell known per level (R0002, adopted)', 'HOUSE RULE: "you gain an extra spell known per level." An investigator prepares from a '
     'formula book and already learns a formula each level, so this reads as one more formula a level; for a questioner or psychic detective '
     'it is a spell known. Agree the count with the GM.'],
    ['The best investigator favored class bonus (R0002)', 'With any race\'s bonus allowed, the elf\'s +1/3 inspiration use or the half-elf\'s '
     '+1/4 on every inspiration roll are the strongest (see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The investigator has no Unchained version; Unchained feats such as Signature Skill and the skill '
     'unlocks are options.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. Weapon '
     'Finesse is gone (finesse weapons use Dexterity to hit), which frees a feat for every melee path; Fencing Grace needs a ruling. Background '
     'skills give an investigator even more ranks.'],
    weapon_talents('An investigator has 3/4 BAB, so weapon talents grow more slowly for it than for a fighter.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) rewrites the combat feat tree. It has no investigator '
              'errata: class features, talents, extracts and archetypes do not depend on it. It changes the feats an investigator takes: Weapon '
              'Finesse is removed (finesse weapons use Dexterity to hit by default), Mobility joins Dodge, Combat Expertise and the Improved '
              'maneuver feats become Deft Maneuvers, and Power Attack and Deadly Aim become the free Risky Strike option.')

EITR_ROWS = [
    ['Weapon Finesse', 'Removed; finesse weapons use Dexterity to hit by default.', 'Every melee path gains a feat. Fencing Grace still names '
     'Weapon Finesse: agree that the prerequisite falls away. ASK YOUR GM.', 'App. I; Table 2-2'],
    ['Dodge and Mobility', 'Mobility merges into Dodge (+1 AC, +5 against attacks of opportunity for moving).', 'One feat where two were.',
     'Table 2-2'],
    ['Two-weapon fighting', 'Two-Weapon Fighting is altered (lighter penalties with a finesse off-hand weapon); Improved Two-Weapon Fighting '
     'becomes Greater Two-Weapon Fighting (Dex 15, a third attack at BAB +11).', 'The two-weapon path needs Dex 15, not 17.', 'Table 2-2'],
    ['Combat Expertise and Improved maneuvers', 'Removed; Deft Maneuvers (Dex 13) covers trip, disarm and feint; Defensive Stance is free.',
     'Unbalancing trick and the Hidden Name 160 demolitionist\'s Improved Sunder need a ruling. ASK YOUR GM.', 'App. I; App. II'],
    ['Power Attack and Deadly Aim', 'Removed; Risky Strike is a free option at BAB +1.', 'A Strength or ranged investigator gains a feat.',
     'App. II'],
    ['Point-Blank Shot', 'Needs Precise Shot.', 'The star watcher and steel hound take Precise Shot first.', 'Table 1-1'],
    ['Weapon Focus', 'Covers a whole fighter weapon group.', 'One feat covers rapier, short sword and sword cane (light blades).', 'App. I'],
]
