"""Cleric tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""

# Every summary below comes from the FAQ text attached to the entry in the reference files.
FAQS = [
    ('Extra Channel uses float', 'The extra uses can be spent on anything that uses channel energy, such as Turn Undead or Channeled Shield Wall, not only on healing.',
     ['Extra Channel']),
    ('Selective Channeling needs sight', 'You must be able to see a creature to leave it out of your channel.', ['Selective Channeling']),
    ('Channeled Revival range', 'It works on a dead creature within your channel energy\'s range, not by touch.', ['Channeled Revival']),
    ('Outsider subdomains and planar binding', 'The outsider subdomains (Archon, Azata, Demon and the rest) can use their planar binding domain spell without the opposed '
     'magic circle it normally needs.', ['Archon Subdomain']),
    ('Believer\'s Boon and archetype powers', 'Feats like Believer\'s Boon can\'t pick powers that exist only in an archetype.', ['Believer\'s Boon']),
    ('Protection from evil and mind control', 'It blocks only charm and compulsion effects where the caster controls the target (charm person, command, dominate), '
     'not effects like sleep or confusion.', ['Protection from Evil']),
    ('An exotic favored weapon', 'A cleric whose deity favors an exotic weapon such as the bastard sword is proficient with it as an exotic weapon, so can use it one-handed.',
     []),
    ('A deity who favors unarmed strike', 'The cleric gains Improved Unarmed Strike as a bonus feat.', []),
    ('Subdomains for other classes', 'Druids and inquisitors who choose domains can take subdomains too, by the same rules.', []),
]

TRAPS = [
    ['Channel energy heals and harms at once', 'Each use either heals or harms; you choose each time. Positive energy heals the living and harms undead; negative is the reverse.'],
    ['Channel only affects the creatures you choose', 'It hits everyone in the burst, foes included, unless you have Selective Channeling.'],
    ['Domain spells can be converted into cures', 'They can\'t: spontaneous casting works only with non-domain slots.'],
    ['You can take any two domains', 'Only domains your deity grants; Chaos, Evil, Good and Law need a matching alignment. A subdomain and its own domain can\'t be taken together.'],
    ['Evil clerics can still cast cure spells spontaneously', 'An evil cleric (or a neutral one who chose negative energy) converts spells into inflict spells, not cures.'],
    ['A good cleric can cast animate dead', 'It has the evil descriptor; a cleric can\'t cast spells of an alignment opposed to hers or her deity\'s.'],
    ['Mithral armor counts as lighter for proficiency', 'It is lighter for movement and other limits, but proficiency follows the armor\'s real category.'],
    ['Domain powers use your Charisma', 'Domain powers use Wisdom for uses and DCs; channel energy uses Charisma.'],
    ['Turn Undead uses no channel', 'Turn Undead, Command Undead and the other channel feats each spend a use of channel energy.'],
    ['Variant channeling is free', 'A variant changes the heal or harm and reduces it; read the Ultimate Magic rule with your GM first.'],
    ['Deific Obedience boons come at 3rd', 'Boons come at 12, 16 and 20 Hit Dice from the feat alone; Evangelist, Exalted and Sentinel levels or the Divine Paragon speed them up.'],
]

GAMBIT = [
    ['Spontaneous progression option (R0005, adopted)', 'A cleric may use sorcerer spell progression instead, with its boons and flaws (more slots, fewer spells '
     'known). You lose the cleric\'s main strength, preparing from the whole list each day, so most clerics should decline. Agree how domain slots work first.'],
    ['Extra spell known per level (R0002, adopted)', 'Only matters if you take the spontaneous progression option.'],
    ['Clerics and firearms (R0002)', 'Clerics are proficient with all simple weapons, so with firearms counted as simple, every cleric can use one.'],
    ['The best cleric favored class bonus (R0002)', 'With any race\'s bonus allowed, consider the halfling\'s extra uses of a 1st-level domain power or the '
     'kobold\'s channel damage (see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The cleric has no Unchained version; Unchained feats and skill unlocks are options.'],
    ['World spells for clerics (R0031, R0032, R0034, R0035, R0037)', 'Filth Ward Mechanical (cleric 0: keeps firearms and machinery working for 24 hours), Exchange '
     'Heart (1st, all classes: pass a hero point to a willing ally or take one), Four Layered Insight (cleric 1: learn a creature\'s plan for its next action), Punishment '
     'Heart Stake (cleric 3: the target takes the last damage it took this round again, up to 5 per level, max 50; R0033 notes its level may drop) and Lily Brush (Plant '
     'domain 1: a line of entangling flowers). HOUSE RULE: read the full text in the Gambit rules.'],
]

EITR_INTRO = ('EitR changes almost nothing a caster cleric uses: the channel feats, metamagic feats, Spell Focus, Augment Summoning and Toughness are unchanged. '
              'It matters for the battle priest, the reach warden, the shield cleric and the Holy Vindicator, whose combat feats are rewritten.')

EITR_ROWS = [
    ['Channel feats', 'Unchanged: Alignment, Elemental, Extra, Improved and Selective Channeling, Turn and Command Undead, Channel Smite.', 'No change for any channel build.', 'Table 1-1'],
    ['Power Attack', 'Removed; Risky Strike is a free option at BAB +1.', 'The battle priest, reach warden and Holy Vindicator each gain a feat. Furious Focus still names '
     'Power Attack: agree it works with Risky Strike.', 'App. I; App. II'],
    ['Weapon Focus', 'Needs BAB +1 and covers a whole fighter weapon group.', 'One feat covers every spear or every heavy blade.', 'App. I'],
    ['Combat Expertise and Weapon Finesse', 'Removed; free options instead.', 'A Dex cleric saves a feat.', 'App. I; App. IV'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Rarely taken by clerics.', 'App. I'],
    ['Armor Proficiency feats', 'Named Light, Medium and Heavy; clerics have Light and Medium free.', 'Heavy still costs a feat.', 'Table 1-1'],
    ['Shield Focus', 'Also +4 AC against ranged attacks.', 'Better for the Shield of the Faith path.', 'Table 2-2'],
    ['Toughness, Extend Spell, Quicken Spell, Spell Focus, Augment Summoning', 'Unchanged.', 'No change for casters and summoners.', 'Table 1-1'],
]
