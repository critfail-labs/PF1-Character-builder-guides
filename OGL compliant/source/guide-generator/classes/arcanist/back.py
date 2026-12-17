"""Arcanist tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows).

Every FAQ summary comes from the FAQ text attached to the entry in the reference files (text/feats.json, text/spells.json,
text/magic-items.json, text/traits.json, text/rules.json, text/classes.json). The arcanist class record itself carries no FAQ.
"""

FAQS = [
    ('Quicken Spell on a spontaneous metamagic spell', 'A spell whose casting time grew to a full round because you added metamagic as you cast '
     'can still be quickened, so an arcanist adding Quicken Spell on the fly casts it as a swift action, with other metamagic feats on top.',
     ['Quicken Spell']),
    ('Spell Mastery', 'As written only a 1st-level wizard can take it; official calls letting other book casters take it a reasonable house rule. '
     'The Hidden Jungle Academy Initiate gets it as a bonus feat.', ['Spell Mastery']),
    ('Selective Spell', 'It works only on area spells with an instantaneous duration, not on [[Black Tentacles]] or similar lasting areas.',
     ['Selective Spell']),
    ('Empower Spell and fixed bonuses', 'The +50% applies to the level-based bonus too: an empowered cure spell multiplies dice and bonus.',
     ['Empower Spell']),
    ('Heighten Spell for a spontaneous caster', 'Casting a heightened spell from a higher slot lengthens casting time for a spontaneous caster, '
     'like any metamagic. An arcanist can prepare the spell heightened in the morning and cast it at normal speed.', ['Heighten Spell']),
    ('Widen Spell and lines', 'Lines have no width, so Widen Spell does nothing to them (doubling the length is a house rule).', ['Widen Spell']),
    ('Magical Lineage', 'The trait can\'t lower a spell below its original level.', ['Magical Lineage']),
    ('Augment Summoning and spell-like summons', 'It works on monsters summoned with summon monster spell-like abilities, so an occultist\'s '
     'conjurer\'s focus summons get it.', ['Augment Summoning', 'Occultist']),
    ('Improved Familiar', 'Use your effective wizard level for the familiar in place of "arcane spellcaster level" when picking an improved '
     'familiar. You can dismiss a familiar and take a new one (a week and 200 gp), or swap at once with Improved Familiar.',
     ['Improved Familiar', 'Familiar']),
    ('Mirror Image', 'Magic missile, and so the force strike exploit\'s unerring bolt, bypasses the images. A miss chance such as blur doesn\'t need '
     'rolling when an attack would hit an image.', ['Mirror Image', 'Force Strike']),
    ('Dimension Door with passengers', 'Only the caster loses the rest of the turn; passengers can still act.', ['Dimension Door']),
    ('Grease on an item', 'A creature whose held item is greased and who saves avoids the effect: the item isn\'t greased.', ['Grease']),
    ('Haste and extra attacks', 'Haste adds an attack only to full attacks; a melee touch spell delivered on a held charge doesn\'t get one.',
     ['Haste']),
    ('Headband of Vast Intelligence', 'Its skill ranks are the retroactive ranks for the higher Int, not a second set.',
     ['Headband of Vast Intelligence']),
    ('Pearl of power caster level', 'Crafting a pearl needs only the ability to cast spells of its level; its caster level should be at least '
     'the lowest that casts that level. Whether a pearl helps an arcanist at all is Ask Your GM.', ['Pearl of Power']),
    ('Bonus spells from Intelligence', 'You can use a bonus slot only once your class level grants that spell level.', []),
    ('Prestige classes and spellcasting', 'A prestige class that advances casting gives caster level, spells per day and spells known only. It '
     'gives no free spellbook spells and doesn\'t advance bloodline or school powers, exploits or the reservoir.',
     ['Loremaster', 'Mystic Theurge', 'Eldritch Knight', 'Hidden Jungle Academy Arcanist']),
    ('Class abilities and all your spells', 'An ability that modifies your spellcasting (a bloodline arcana, for example) applies to spells from '
     'all your classes unless it says it applies to one class only.', ['Blood Arcanist']),
    ('Items are not spellcasting', 'Wands, scrolls, staves and potions don\'t get Spell Focus, Augment Summoning or similar boosts unless the '
     'ability says so.', []),
    ('Metamagic rods', 'Rods can\'t alter spell-like abilities.', ['Rod of Metamagic, Quicken']),
]

TRAPS = [
    ['Casting a spell uses up the preparation', 'No. A prepared spell stays prepared; casting it uses a slot of its level. Cast the same spell as '
     'often as you have slots.'],
    ['Spells prepared go up with Intelligence', 'Only slots do. Spells prepared come from the class\'s Table 1-2; Expanded Preparation and the '
     'human favored class bonus are the ways to add more.'],
    ['Spend a point on every spell', 'The reservoir refills only to 3 + 1/2 level, and anything above 3 + level is lost. One point on the spell '
     'that decides the fight, not on every cast.'],
    ['Two points on one spell', 'The reservoir boost is one point a spell: +1 caster level or +1 DC (+2 with [[Potent Magic]]), not both.'],
    ['Metamagic on the fly at normal speed', 'Added as you cast, metamagic lengthens casting time as for a sorcerer. Prepare it in the morning, '
     'or use [[Metamixing]], for normal speed.'],
    ['Consume spells on a cantrip', 'Only slots of 1st level or higher, and it takes a move action (a swift one with [[Swift Consume]]). Uses a '
     'day equal your Cha modifier, minimum one.'],
    ['Taking greater exploits early', 'Greater exploits need 11th level and usually the exploit they build on.'],
    ['A pearl of power refills a slot', 'A pearl recalls a spell "prepared and then cast". Whether it gives an arcanist a slot back is a GM call.'],
    ['Exploit DCs use Intelligence', 'Exploit DCs are 10 + 1/2 arcanist level + Cha modifier. Spells use Int.'],
    ['Prestige levels add exploits', 'They advance spells per day, spells prepared and caster level only. The reservoir and exploits follow '
     'arcanist level.'],
    ['Hidden University City shifter is the Natural Spell feat', 'It lets you cast while polymorphed, as Natural Spell, for a point; it is not the feat '
     'and doesn\'t count as it for prerequisites.'],
]

GAMBIT = [
    ['Spontaneous progression option (R0005, adopted)', 'An arcanist already casts spontaneously from her prepared spells, on her own table. '
     'Whether the option changes anything for her is unclear. ASK YOUR GM.'],
    ['Extra spell known per level (R0002, adopted)', 'HOUSE RULE: "you gain an extra spell known per level." The arcanist text says effects that '
     'add spells known add spells prepared instead, so this could mean one more spell prepared of each level, which is a big gain. Agree '
     'what it means with the GM. ASK YOUR GM.'],
    ['The best arcanist favored class bonus (R0002)', 'With any race\'s bonus allowed, the human\'s extra spellbook spell, the elf\'s +1 reservoir '
     'point and the halfling\'s 1/6 of an exploit are the strongest (see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The arcanist has no Unchained version. The Unchained rogue is the dip for an Arcane Trickster.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a '
     'special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. A swift action competes with '
     '[[Arcane Barrier]] and [[Swift Consume]]; a potion of cure light wounds is a good default.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells (R0031, R0034, R0109)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally or take one). Filth Ward '
     'Mechanical and Blotch are listed for sorcerers; whether the arcanist\'s sorcerer/wizard list gets them is not stated. HOUSE RULE: read '
     'the full text in the Gambit rules and ASK YOUR GM.'],
    ['Caster tools (#caster-tools)', 'Gambit-only implements such as Puppet hands (cast touch spells through 15 to 30 ft. arms) and Rendering '
     'Diagnosis. Weapon talents and caster tools can\'t be combined. Read the full text before building around one.'],
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no arcanist errata: its Appendix III covers only Core '
              'Rulebook classes. A casting arcanist barely notices it: metamagic, Spell Focus, Augment Summoning, Improved Initiative and '
              'Toughness are unchanged. It matters for the exploit blaster (Elemental Spell and the ranged feats), the blade adept (Weapon '
              'Finesse and Weapon Focus) and the Hidden University City shapechanger (Natural Spell).')

EITR_ROWS = [
    ['Arcanist class errata', 'None. Appendix III covers the Core classes only.', 'Class features, exploits, archetypes and spells are unchanged.',
     'App. III'],
    ['Elemental Spell', 'Changes energy type with no level increase.', 'A blaster swaps energy for free; the elemental bloodline arcana and the '
     'aeromancer lose a little value.', 'Ch. 1; App. I'],
    ['Weapon Finesse', 'Removed; finesse weapons use Dex to hit with no feat.', 'The blade adept saves a feat or an adept exploit.', 'App. I'],
    ['Weapon Focus', 'Covers a whole fighter weapon group; needs BAB +1.', 'A blade adept\'s Weapon Focus covers every light blade. Whether the '
     'adept exploits and Weapon Specialization use groups is a GM call.', 'Ch. 1 feat table'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot loses its prerequisite; Point-Blank Shot needs Precise Shot.', 'A ray or ranged-touch '
     'blaster takes Precise Shot first.', 'Ch. 1 feat table'],
    ['Natural Spell', 'Now works with the wizard\'s change shape too.', 'No change to the Hidden University City shifter exploit, which works as Natural Spell '
     'already.', 'App. I, Table 2-2'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Cheaper defense for the blade adept.', 'Table 2-2'],
    ['Power Attack, Combat Expertise', 'Removed; Risky Strike and Defensive Stance are free at BAB +1.', 'A Strength blade adept gets Risky '
     'Strike free, but its damage never adds to touch spells.', 'App. II'],
    ['Metamagic, Spell Focus, item creation', 'Unchanged.', 'No change for the arcanist\'s core feats.', 'Table 1-1'],
]
