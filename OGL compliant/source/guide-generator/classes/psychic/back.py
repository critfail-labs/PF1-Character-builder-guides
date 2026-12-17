"""Psychic tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""

# Every FAQ summary below comes from the FAQ text attached to the entry in the reference files (text/rules.json).
# Traps quote the rules text they name.
FAQS = [
    ('Shaken stops emotion components', 'The shaken condition from Intimidate and similar effects counts as a fear effect for blocking spells with '
     'emotion components. A demoralized psychic can\'t cast his emotion-component spells until it ends; discipline powers and the phrenic pool '
     'still work.', ['Logical Spell']),
    ('Overwhelming presence is a 9th-level psychic spell', 'Rapport psychics gain overwhelming presence as a 9th-level discipline spell, and the '
     'FAQ confirms it is a 9th-level spell on the psychic list too (the list once showed it at 4th).', ['Overwhelming Presence']),
    ('Psychic spells and "arcane spellcasting class"', 'An official FAQ on the psychic bloodline sorcerer confirms that psychic spells qualify for '
     'abilities that need the ability to cast psychic spells, not those that need arcane spells. This tome reads every arcane-only or '
     'divine-only option as closed to a psychic.', []),
    ('Dimension door passengers', 'Only the caster loses the rest of his actions after dimension door. Passengers can still act on their turn.',
     ['Dimension Door']),
    ('Haste and attacks', 'Haste adds an extra attack to any full attack, including unarmed strikes, but not to single touch attacks delivered '
     'round by round.', ['Haste']),
    ('Mirror image and magic missile', 'Magic missile needs no attack roll, so it ignores the images. With a miss chance and mirror image, roll the '
     'miss chance only when the attack would hit you, not an image.', ['Mirror Image']),
    ('True seeing beats phantasmal killer', 'A creature with true seeing automatically succeeds at the Will save against phantasmal killer and never '
     'has to make the Fortitude save. Expect the same from weird.', ['True Seeing', 'Phantasmal Killer']),
    ('Contact other plane: no taking 10', 'You can\'t take 10 on the Intelligence check, because the threat of losing Int and Cha is distracting.',
     ['Contact Other Plane']),
    ('Fabricate makes masterwork and special materials', 'Yes, if you provide the materials and make the Craft check: the spell only saves time.',
     ['Fabricate']),
    ('Massacre is a 60-foot line', 'Massacre\'s area is a 60-foot line; the 30-foot mention is an error.', ['Massacre']),
]

TRAPS = [
    ['Psychic spells are silent, so nothing can stop them', 'Thought components add 10 to every concentration DC (until you spend a move action to '
     'center yourself), and emotion components fail under any fear or emotion effect, shaken included. Logical Spell and Intuitive Spell fix this.'],
    ['Armor spoils psychic casting', 'No rule in the reference files says so: psychic spells have no somatic components. Light armor is cheap AC if '
     'your GM agrees (see Ask Your GM).'],
    ['Spend phrenic points freely at low level', 'The pool is small (1/2 level + Wis or Cha) and refills only on rest or through your discipline\'s '
     'recharge. Plan one amplified spell per fight.'],
    ['Major amplifications at any level', 'They need 11th level and replace a normal amplification pick. Plan the first major for 11th.'],
    ['Metamagic is free for a spontaneous caster', 'It lengthens the casting time (Core Rulebook pg. 113). [[Quicken Spell]] is the exception.'],
    ['A pearl of power refills a slot', 'A pearl recalls prepared spells. A spontaneous caster needs a [[Runestone of Power]].'],
    ['Arcane items and feats work for psychics', 'Psychic spells are neither arcane nor divine. Items and feats that need arcane spellcasting, and '
     'arcane or divine prestige classes, are closed unless your GM rules otherwise.'],
    ['Cloak of resistance stacks with every save buff', 'Resistance bonuses don\'t stack with each other; the headband\'s Int bonus and fox\'s '
     'cunning are both enhancement bonuses too.'],
    ['Learn every version of mind thrust', 'Undercasting lets mind thrust III be cast as I or II. Learn the highest version you can and swap the '
     'lower ones for new spells.'],
]

GAMBIT = [
    ['Psychic casters at the Gambit (R0001 and the reference files)', 'HOUSE RULE: EitR (R0001) changes no spell, discipline or phrenic rule. It '
     'rewrites feats only, so a casting psychic is nearly unchanged; the free Light Armor Proficiency is the main gain (see the EitR chapter).'],
    ['The best psychic favored class bonus (R0002)', 'HOUSE RULE: with any race\'s bonus allowed, the human\'s extra spell known each level is the strongest for every '
     'build; 1/6 of a phrenic amplification (half-elf, ratfolk, drow, wyrwood) is next, then +1/3 phrenic pool point (elf, gnome). See [[ch:abilities]].'],
    ['Extra spell known per level (R0002, adopted)', 'HOUSE RULE: "you gain an extra spell known per level." A psychic knows few spells, so this is a big '
     'gain: take one more defence or utility spell. The rule doesn\'t say whether it means per class level or per spell level: agree with the GM.'],
    ['Firearms are simple weapons (R0002, adopted)', 'HOUSE RULE: firearms count as simple weapons at a tenth of the cost, so a psychic is proficient. '
     'A pistol targets touch AC at short range: a backup when spells run out.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The psychic has no Unchained version and few Unchained dips help it (see [[ch:multiclass]]).'],
    ['Spontaneous progression option (R0005, adopted)', 'The psychic is already a spontaneous caster with its own table, so the option changes nothing. '
     'ASK YOUR GM if your table reads it otherwise.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a special belt '
     'holds one nonmagical tool, explosive or potion usable as a swift action. A potion is the safe choice for a psychic.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells for psychic casters (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally or take one). HOUSE RULE: read the '
     'full text in the Gambit rules; other world spells name class lists that don\'t include the psychic.'],
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no psychic errata. It changes feats only, so spells, '
              'disciplines, the phrenic pool, amplifications and archetypes are untouched. For a psychic the free Light Armor Proficiency is the '
              'main change; the Mutant and Perfected Body paths also feel the Power Attack and Dodge changes.')

EITR_ROWS = [
    ['Light Armor Proficiency', 'Free for every class except monks, sorcerers and wizards.', 'A psychic gets it free. Whether armor hampers psychic '
     'casting is ASK YOUR GM (no rule says it does).', 'Ch. 1'],
    ['Power Attack', 'Removed: Risky Strike (a combat option for BAB +1) gives the same trade to everyone.', 'The Mutant path saves a feat at 3rd.',
     'App. I; App. II'],
    ['Weapon Finesse', 'Removed; finesse weapons always use Dex on attacks.', 'A Self-Perfection psychic with a dagger saves a feat.', 'App. IV'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot loses its prerequisite; Point-Blank Shot needs Precise Shot.', 'A ray psychic takes Precise '
     'Shot first.', 'Ch. 1 feat table'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Cheaper defence for the Perfected Body path.', 'Table 2-2'],
    ['Metamagic, Spell Focus, Extra Amplification, psychic feats', 'Unchanged.', 'No change for casting paths.', 'Table 1-1'],
]
