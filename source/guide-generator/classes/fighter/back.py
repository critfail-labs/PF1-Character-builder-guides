"""Fighter tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every summary below comes from the FAQ text attached to the entry in the reference files (fighter-class.md and builder-ref feats).
FAQS = [
    ('Retraining fighter bonus feats', 'Only your fighter bonus feats can be retrained at 4th, 8th and so on, not your normal feats, and not '
     'your armor proficiencies (the class grants proficiency, not the feats). Mark your bonus feats on your sheet.', ['Fighter']),
    ('Retrain into a feat you now qualify for', 'Yes: a bonus feat from 1st level can become a feat you qualify for now (Cleave into Lunge), '
     'as long as nothing else depends on the old feat.', ['Fighter']),
    ('Vital Strike needs the attack action', 'It works neither on a charge nor with Spring Attack.', ['Vital Strike']),
    ('Manyshot locks you into a full attack', 'Once you fire two arrows with Manyshot, you can\'t cancel the full attack to move.', ['Manyshot']),
    ('Power Attack with a two-handed weapon in one hand', 'A lance used one-handed while mounted still gets the +50%. But a weapon a feat or '
     'ability lets you wield in one hand counts as one-handed for Str and Power Attack while you hold it in one hand.', ['Power Attack']),
    ('Snap Shot and Combat Reflexes', 'If you can reload as a free action, you can make several ranged attacks of opportunity a round.',
     ['Snap Shot']),
    ('Bodyguard uses an AoO but isn\'t one', 'You must still threaten the attacker, as for any aid another; the enemy hasn\'t provoked.',
     ['Bodyguard']),
    ('Shield Master removes only two-weapon penalties', 'It ignores the Two-Weapon Fighting penalties on shield attacks, not other penalties.',
     ['Shield Master']),
    ('Cleave and mirror image', 'You can\'t cleave to or from a mirror image, and you can\'t take a 5-foot step in the middle of a Cleave.',
     ['Cleave']),
]

TRAPS = [
    ['Weapon Focus on one weapon is enough', 'Your feats lock you into one weapon type, but you will meet DR, flyers and swarms. Carry a bow, '
     'a cold iron and a silver weapon. [[Weapon Specialist]] or [[Martial Versatility]] spreads your feats over a whole group.'],
    ['Bravery fixes your Will save', 'It only works against fear. Charm and domination turn you on the party: take [[Iron Will]] and a '
     '[[Cloak of Resistance]].'],
    ['Heavy armor is always best', 'Without armor training (many archetypes trade it away) heavy armor slows you to 20 ft. A mithral breastplate '
     'or medium armor is often better.'],
    ['Every archetype is a free upgrade', 'Archetypes that replace weapon training also shut off [[Advanced Weapon Training]] and Weapon '
     'Specialist. Check the Replaces column before you combine.'],
    ['You can take Advanced Weapon Training every time weapon training goes up', 'The feat is limited to once per 5 fighter levels (once per 3 '
     'for Advanced Armor Training). Trading training steps for options is a separate rule your GM must allow.'],
    ['Vital Strike works on a charge', 'It doesn\'t (official FAQ). A charging fighter wants Power Attack and a mounted Spirited Charge instead.'],
    ['Weapon Finesse is enough for a Dex fighter', 'It adds Dex to attack only. Dex to damage needs [[Fencing Grace]], [[Slashing Grace]] or '
     '[[Dervish Dance]] with a specific weapon.'],
    ['A fighter has no reason for skills', 'Climb, Swim, Ride, Intimidate and Perception (not a class skill, but cheap) still win fights. Put '
     'your few ranks into them.'],
]

GAMBIT = [
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. '
     'For a fighter that is the biggest change in the tome: Power Attack, Deadly Aim and Combat Expertise are free options, the maneuver feats '
     'merge, and Weapon Focus, Weapon Specialization and Improved Critical apply to a whole weapon group. Background skills add ranks a '
     'fighter badly needs.'],
    weapon_talents(),
    ['25-point buy (R0006, adopted)', 'The Gambit uses 25-point buy, the same as the arrays in the Build Paths. Other point buys are in the Ability '
     'Scores chapter.'],
    ['Unchained is used (R0004, adopted)', 'The fighter has no Unchained version, but Unchained options are open: [[Combat Stamina]] and the '
     'combat tricks it unlocks on every combat feat, and Signature Skill. Ask whether the stamina system itself is used.'],
    ['World spells (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally, or take one) matters only if a caster in '
     'the party has it. HOUSE RULE: read the full text in the Gambit rules.'],
]

EITR_INTRO = ('EitR changes the fighter more than any other class: it is a rewrite of the combat feat tree. Power Attack, Deadly Aim and '
              'Combat Expertise become free options for everyone (Risky Strike and Defensive Stance), so the fighter\'s edge in feat count is '
              'smaller, but the weapon feats now cover a whole weapon group. EitR has no fighter class errata: class features, training and '
              'archetypes are unchanged.')

EITR_ROWS = [
    ['Power Attack, Deadly Aim, Combat Expertise', 'Removed. Risky Strike (–1 attack for +2 damage, rising, +50% two-handed) and Defensive '
     'Stance (–1 attack for +1 dodge AC, rising) are free for anyone with BAB +1.', 'Two-handed, archer and maneuver fighters save one to two '
     'feats. Furious Focus, Cleaving Finish, Shield of Swings, Pushing Assault, Dreadful Carnage, Cornugon Smash, Hurtful and Felling Smash lose '
     'a prerequisite (ASK YOUR GM).', 'App. I, II'],
    ['Weapon Focus, Weapon Specialization, Greater versions, Improved Critical', 'Apply to one fighter weapon group, not one weapon.',
     'Weapon Specialist and Martial Versatility are worth much less; one feat covers your main and backup weapon.', 'Table 1-1'],
    ['Weapon Proficiency (new)', 'Proficiency with one fighter weapon group; replaces Martial Weapon Proficiency.', 'A fighter is already '
     'proficient with all martial weapons; this matters only for dips into other classes.', 'Table 2-1'],
    ['Improved Trip, Improved Disarm, Improved Feint', 'Merged into Deft Maneuvers (Dex 13). Greater Trip, Disarm and Feint need Deft '
     'Maneuvers and BAB +6.', 'The trip fighter needs Dex 13 instead of Int 13. A lore warden\'s skill over strength (counts as Combat '
     'Expertise) needs a ruling.', 'App. I'],
    ['Improved Bull Rush, Overrun, Sunder', 'Merged into Powerful Maneuvers (Str 13, BAB +1), which also covers the new hamstring maneuver. '
     'Greater versions need Powerful Maneuvers and BAB +6.', 'One feat for every Str maneuver. Unseat still lists Improved Bull Rush (ASK YOUR '
     'GM).', 'App. I'],
    ['Improved Grapple, Improved Unarmed Strike', 'Merged into Unarmed Combatant (Dex 13).', 'The Unarmed Fighter archetype\'s bonus feats '
     'and style feats that need Improved Unarmed Strike need a ruling.', 'App. I'],
    ['Stand Still, Scorpion Style', 'Removed. Hamstring is a new maneuver; Greater Hamstring stops a foe\'s movement, and Scorpion Stance '
     'replaces Scorpion Style.', 'A reach fighter takes Powerful Maneuvers and Greater Hamstring instead of Stand Still.', 'App. I, II'],
    ['Two-weapon feats', 'Improved Two-Weapon Fighting is removed; Greater Two-Weapon Fighting (Dex 15, BAB +6) grants all your iterative '
     'off-hand attacks. Two-Weapon Rend needs Double Slice, Greater TWF and BAB +11.', 'Two feats and four points of Dex saved.', 'Table 1-1'],
    ['Archery feats', 'Precise Shot has no prerequisite; Point-Blank Shot, Rapid Shot and Far Shot need it. Point-Blank Master works with a '
     'ranged weapon group.', 'Take Precise Shot at 1st.', 'Table 1-1'],
    ['Dodge and Mobility', 'Merged into Dodge; Spring Attack needs Dex 13, Dodge and BAB +4; Whirlwind Attack drops Int 13 and Combat '
     'Expertise.', 'Mobile fighters save a feat; Whirlwind Attack becomes reachable.', 'Table 1-1'],
    ['Shield feats', 'Shield Focus also gives +4 AC against ranged weapons; Greater Shield Focus also works against ranged touch attacks. '
     'New Iron Guard (Shield Focus, BAB +6): evasion with a heavy or tower shield. Deflect Arrows can be taken with Shield Focus.',
     'Sword-and-board fighters gain the most from EitR.', 'Table 1-1, 2-2'],
    ['Weapon Finesse, Agile Maneuvers', 'Weapon Finesse is removed: anyone uses Dex to hit with light weapons and agile weapons (elven curve '
     'blade, rapier, spiked chain, whip). Agile Maneuvers is renamed Agile Combatant.', 'Fencing Grace, Slashing Grace, Dervish Dance and '
     'Fighter\'s Finesse lose their prerequisite (ASK YOUR GM).', 'App. I, IV'],
    ['Cleave and Whirling Cleave', 'Cleave needs only Str 13 and BAB +1; new Whirling Cleave lets you take a 5-foot step during a Cleave or '
     'Great Cleave.', 'A two-handed fighter can cleave through a crowd.', 'Table 1-1, 2-1'],
    ['Savage Charge (new)', 'Vital Strike on a charge or Spring Attack (Str 15, Spring Attack, Vital Strike, BAB +8).', 'Fixes the Vital '
     'Strike FAQ for a charging fighter.', 'Table 1-1'],
]
