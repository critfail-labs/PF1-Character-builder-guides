"""Alchemist tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every summary below comes from the FAQ text attached to the entry in the reference files (text/rules.json). Rule summaries without an
# FAQ are quoted from the rules text they name.
FAQS = [
    ('Bombs, extracts and mutagens are standard actions', 'Using an extract, a mutagen or throwing a bomb is a standard action. The action includes '
     'getting the materials out of your supplies, the way retrieving a material component is part of casting a spell.', ['Bomb', 'Mutagen']),
    ('Fast bombs and extra attacks', 'With fast bombs, Rapid Shot, Two-Weapon Fighting, Improved Two-Weapon Fighting, haste and similar effects all add '
     'bombs, because fast bombs works just like a full attack with a ranged weapon.', ['Fast Bombs', 'Rapid Shot', 'Haste']),
    ('Point-Blank Shot and bombs', 'Point-Blank Shot\'s damage applies to bombs, but only to the target of a direct hit, not to splash damage.',
     ['Point-Blank Shot']),
    ('Smoke, stink, poison and inferno bombs still deal damage', 'They deal normal bomb damage as well as their special effect: a smoke bomb deals '
     'bomb damage and makes smoke.', ['Smoke Bomb', 'Stink Bomb', 'Poison Bomb', 'Inferno Bomb']),
    ('Confusion bomb has a save', 'The target gets a Will save against the confusion, using the bomb\'s DC.', ['Confusion Bomb']),
    ('Infusing personal formulae', 'You can infuse a personal-range formula such as true strike so that someone else can drink it.',
     ['Infusion', 'True Strike']),
    ('Choices are made when you drink', 'For a multiple-choice formula such as protection from energy, you choose when you drink the extract, not when '
     'you make it.', ['Protection from Energy']),
    ('Accelerated Drinker and extracts', 'The Accelerated Drinker trait does not let you drink an extract as a move action. Potion Glutton also says it '
     'works on potions and elixirs, not extracts.', ['Accelerated Drinker']),
    ('Alchemists are not spellcasters for crafting', 'Alchemists are not spellcasters for crafting magic items other than potions, so they can\'t take '
     'Craft Wondrous Item and similar feats.', []),
    ('Poisons are alchemical items', 'For the alchemist\'s class abilities, poisons count as alchemical items (so swift alchemy speeds them up).', []),
    ('Tentacle and vestigial arm add no attacks', 'Neither discovery gives extra attacks: with two weapons and a tentacle you still make two attacks, '
     'choosing which limbs make them. A vestigial arm can hold a weapon, a shield or a potion, but never adds a third attack.',
     ['Tentacle', 'Vestigial Arm']),
    ('Precise bombs picks squares, not creatures', 'Precise bombs excludes squares from your splash, unlike Selective Channeling, which picks creatures '
     'you can see.', ['Precise Bombs']),
    ('Ragechemist Strength', 'A rage mutagen gives +6 Str in place of the normal +4, not on top of it.', ['Ragechemist']),
    ('Chirurgeon breath of life', 'Drawing and drinking an extract is a standard action and giving a potion to an unconscious (or dead) creature takes a '
     'full round, so a chirurgeon can never use the breath of life extract to bring someone back within the 1 round the spell allows.',
     ['Chirurgeon']),
    ('Blood alchemist pool and circles', 'The blood pool refreshes when you refresh your extract slots. Circles are 10-ft. radius and last until broken '
     'or until the pool refreshes. Blood knowledge has no other trade-off.', ['Blood Alchemist']),
    ('Master chymist dual mind', 'Overriding a failed save with the dual mind advanced mutagen spends one of your daily uses of mutate.',
     ['Master Chymist']),
    ('Spell Mastery', 'As written an alchemist can\'t take Spell Mastery (it needs wizard 1st level), but allowing it for a formula book is called a '
     'reasonable house rule.', []),
]

TRAPS = [
    ['Bomb damage dice multiply on a crit', 'Only the first die and the Int bonus are multiplied; the extra dice from odd levels are not, and Vital '
     'Strike doesn\'t double them either.'],
    ['Deadly Aim adds bomb damage', 'Its bonus damage does not apply to touch attacks, and bombs are ranged touch attacks. Take [[Concentrated Splash]] '
     'or [[Point-Blank Shot]] instead.'],
    ['Power Attack at 1st', 'It needs BAB +1, and an alchemist has BAB +0 at 1st. Take it at 3rd.'],
    ['Extracts work on the party', 'Only with [[Infusion]] (or an archetype that says so, like the chirurgeon for cure extracts). Otherwise every '
     'extract affects only you, whatever the spell\'s range.'],
    ['You can take Craft Wondrous Item', 'An official FAQ says alchemists are not spellcasters for crafting anything but potions. Use '
     '[[Promethean Disciple]] for constructs.'],
    ['Feral mutagen needs Multiattack', 'The claws and bite are all primary attacks at full BAB. [[Multiattack]] only helps secondary attacks.'],
    ['Two mutagens at once', 'Brewing a second dose makes the first inert, and a non-alchemist who drinks your mutagen is nauseated. [[Infuse Mutagen]] '
     'keeps a spare that stays potent.'],
    ['Splash hurts only foes', 'Splash hits everyone adjacent to the target, allies too, until you take [[Precise Bombs]].'],
    ['Gloom chymists get fast bombs', 'Glooms don\'t count as bombs for feats or discoveries, so no [[Fast Bombs]], Extra Bombs or bomb discoveries.'],
    ['Chirurgeons raise the dead', 'The breath of life extract can\'t be used in time to raise anyone (official FAQ). It still heals the living.'],
]

GAMBIT = [
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. For an alchemist '
     'the changes are small but awkward: Throw Anything is folded into Catch Off-Guard, Precise Shot comes before Point-Blank Shot, and Weapon Focus '
     'names a weapon group that bombs don\'t belong to. Background skills give a skill-heavy class even more ranks.'],
    ['The best alchemist favored class bonus (R0002)', 'With any race\'s bonus allowed, the tiefling\'s, half-orc\'s or vanara\'s +1/2 bomb damage '
     'suits a bomber, and the ratfolk\'s or catfolk\'s 1/6 discovery suits everyone (see [[ch:abilities]]).'],
    ['Extra spell known per level (R0002, adopted)', 'HOUSE RULE: whether an alchemist\'s extra "spell known" means an extra formula is not stated. '
     'ASK YOUR GM.'],
    ['Spontaneous progression option (R0005, adopted)', 'A prepared caster may use sorcerer spell progression instead. The alchemist casts extracts on '
     'a six-level table, so how this works is unclear. ASK YOUR GM before you choose it.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The alchemist has no Unchained version. The Unchained rogue is the dip for a vivisectionist (see '
     '[[ch:multiclass]]).'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a special '
     'belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. Whether a bomb or an extract counts is not stated; ASK '
     'YOUR GM. A tanglefoot bag or potion of cure light wounds is a good default.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally, or take one). Whether an alchemist can learn it '
     'as a formula is not stated. HOUSE RULE: read the full text in the Gambit rules.'],
    weapon_talents('An alchemist has 3/4 BAB, so weapon talents grow slowly. Whether bombs belong to a talent group is not stated; a brute\'s claws '
                   'belong to none.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no alchemist errata. It matters to an alchemist through '
              'the ranged feats (Precise Shot first, Rapid Shot without Point-Blank Shot), the removal of Throw Anything (folded into Catch '
              'Off-Guard), Weapon Focus by weapon group, and the free Risky Strike and finesse rules for a brute or vivisectionist. Class features, '
              'discoveries, archetypes and extracts do not depend on it.')

EITR_ROWS = [
    ['Throw Anything', 'Removed; Catch Off-Guard combines both feats (it needs Unarmed Combatant and Dex 13).', 'Your free Throw Anything has no EitR '
     'equivalent in the alchemist text. Agree that it becomes Catch Off-Guard (EitR swaps it that way for monsters), so Concentrated Splash and '
     'Ricochet Splash Weapon stay open. ASK YOUR GM.', 'Table 2-2; App. V'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot loses its prerequisite; Point-Blank Shot needs Precise Shot.', 'A bomber takes Precise Shot '
     'first.', 'Ch. 1 feat table'],
    ['Rapid Shot', 'Needs Dex 13 and Precise Shot.', 'A bomber reaches Rapid Shot for fast bombs a feat sooner.', 'Ch. 1 feat table'],
    ['Weapon Focus', 'Needs BAB +1 and covers a whole fighter weapon group.', 'Bombs are in no group; agree whether Weapon Focus (bomb) still exists. '
     'ASK YOUR GM.', 'App. I'],
    ['Power Attack and Deadly Aim', 'Removed; Risky Strike is a free option at BAB +1. Its damage skips touch attacks.', 'A brute gains a feat; a bomber '
     'loses nothing (neither feat ever worked on bombs).', 'App. I; App. II'],
    ['Weapon Finesse, Combat Expertise', 'Removed; finesse weapons always use Dex, and Defensive Stance is a free option.', 'A vivisectionist saves a '
     'feat. Natural attacks are not finesse weapons unless your GM says so.', 'App. I; App. II'],
    ['Improved Two-Weapon Fighting', 'Merged into Greater Two-Weapon Fighting.', 'A two-weapon vivisectionist gets every off-hand attack from one feat '
     '(Dex 19, BAB +11).', 'Table 2-2'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Cheaper defense against the attacks of opportunity bombs provoke.', 'Table 2-2'],
]
