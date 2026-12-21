"""Paladin tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every summary below comes from the FAQ text attached to the entry in the reference files (text/classes.json, text/archetypes.json,
# text/rules.json); /tmp/pal/faq.txt holds the dump.
FAQS = [
    ('Divine health and mummy rot', 'A paladin immune to disease is immune to mummy rot, which is both a curse and a disease.', []),
    ('Lay on hands is positive energy', 'Yes: lay on hands uses positive energy, so it harms undead and works with effects that name '
     'positive energy.', ['Extra Lay On Hands']),
    ('Smite and incorporeal foes', 'Smite evil is an effect on you, not on your weapon, so it does not get past the incorporeal defense. You '
     'still need a magic weapon, and the miss chance and half damage still apply.', []),
    ('Two bond uses at once', 'You may spend two daily uses of divine bond to enhance two of your weapons, or both ends of a double weapon.',
     ['Dual Enhancement']),
    ('Detect evil on one target', 'A paladin can spend a move action to study one creature or item without first spending a standard action '
     'on normal detect evil.', []),
    ('Divine bond and the +5 limit', 'Bond bonuses stack with the weapon\'s own only to a maximum of +5. A +5 longsword can\'t go to +6, but the '
     'bond can still add properties such as flaming. The +10 total is a hard cap for every weapon.', ['Holy Avenger']),
    ('Channel Smite dice on a critical', 'Bonus dice from Channel Smite are not multiplied on a critical hit; only the weapon\'s own dice are.',
     ['Channel Smite']),
    ('Charisma twice on one roll', 'Two effects that add the same ability modifier to the same roll don\'t stack, but a typed bonus equal to '
     'your Charisma modifier (a deflection bonus, say) does stack with your Charisma modifier.', []),
    ('Silver smite bracelet', 'Treating your level as 4 higher for smite evil affects only smite\'s damage bonus and uses per day, the only '
     'level-based parts of smite.', ['Silver Smite Bracelet']),
    ('Sacred servant domains', 'A sacred servant gets the full domain: granted powers, domain spells and a domain slot at each spell level it '
     'can cast. A paladin with no deity may pick a subdomain for a domain its class can take.', ['Sacred Servant']),
    ('Warrior of the holy light nimbus', 'The nimbus counts as light until 8th level, then as daylight. Each use spends one lay on hands.',
     ['Warrior of the Holy Light']),
]

TRAPS = [
    ['Smite anything that looks dangerous', 'Smite evil on a foe that is not evil is wasted, and the use is gone. Use detect evil (a move '
     'action on one target) first when you are unsure.'],
    ['I can lay on hands with a sword and shield in hand', 'You can\'t: lay on hands needs one free hand. Healing needs no touch attack, only '
     'the free hand, so plan how you free one (sheathe or drop the weapon first) before the fight.'],
    ['The code is only role-play', 'Breaking the code costs you every paladin spell and class feature until you atone. Agree with your GM what '
     'it means in your campaign before play.'],
    ['Heavy armor and Dexterity', 'Full plate caps your Dexterity bonus at +1, so Dex above 12 is wasted in it. Put the points into Charisma.'],
    ['Spells start at 4th', 'They do, with 0 slots: you need Cha 12 for a 1st-level spell at 4th, and so on at 7th, 10th and 13th.'],
    ['Dump Charisma for Strength', 'Charisma powers smite, divine grace, lay on hands and spells. Keep it at 14 or more.'],
    ['Wait for the mount to fight indoors', 'A bonded horse can\'t follow you into most dungeons. Pick a weapon bond, or a Small race with a '
     'smaller mount, if the campaign is underground.'],
    ['Every archetype keeps smite evil', 'Many replace it (Holy Gun, Holy Tactician, Hidden Perfection God Paladin, Sacred Shield). Check the replaces '
     'column in [[ch:archetypes]].'],
]

GAMBIT = [
    ['Paladins and firearms (R0002)', 'Paladins are proficient with simple and martial weapons, so with firearms counted as simple every '
     'paladin can use one, and the Holy Gun gains little from its proficiency. Ask Your GM.'],
    ['The best paladin favored class bonus (R0002)', 'With any race\'s bonus allowed, the extra lay on hands healing bonuses are the strongest '
     'default (see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The paladin has no Unchained version; Unchained stamina is an option (Ask Your GM).'],
    ['Spontaneous progression option (R0005, adopted)', 'A paladin may use sorcerer spell progression instead, with its boons and flaws. For a '
     'four-level caster this is unclear, so agree the details with your GM first. ASK YOUR GM.'],
    ['Extra spell known per level (R0002, adopted)', 'Only matters if you take the spontaneous progression option.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a '
     'special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. Swift actions compete with smite and '
     'lay on hands, so a belt potion is for a paladin out of lay on hands.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. '
     'Hero points are in use too, so [[Heroic Fortune]] (paladin 3rd) is worth more at this table.'],
    ['World spells for paladins (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally or take one). HOUSE RULE: read '
     'the full text in the Gambit rules.'],
    weapon_talents('A paladin has full BAB, so weapon talents grow as fast for it as for a fighter.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) rewrites the combat feat tree. It has no paladin '
              'errata: class features, mercies, oaths, divine bonds, spells and archetypes do not depend on it. What changes is the feats '
              'each path takes. Extra Lay On Hands, Extra Mercy and Channel Smite are unchanged.')

EITR_ROWS = [
    ['Power Attack, Deadly Aim, Combat Expertise', 'Removed. Risky Strike and Defensive Stance are free options for anyone with BAB +1.',
     'Paths that take Power Attack or Deadly Aim gain a feat. Furious Focus and Dazing Assault still name Power Attack: agree they work with Risky Strike. ASK YOUR GM.',
     'App. I, II'],
    ['Weapon Focus, Improved Critical', 'Apply to one fighter weapon group, not one weapon.', 'One feat covers your main weapon and a backup.',
     'Table 1-1'],
    ['Cleave', 'Needs only Str 13 and BAB +1; Whirling Cleave adds a 5-foot step.', 'A two-handed paladin can cleave through a crowd.',
     'Table 1-1, 2-1'],
    ['Dodge and Mobility', 'Merged into Dodge.', 'The Virtuous Bravo and Hidden Perfection God Paladin save a feat.', 'Table 1-1'],
    ['Shield feats', 'Shield Focus also gives +4 AC against ranged weapons; Iron Guard (Shield Focus, BAB +6) gives evasion with a heavy or '
     'tower shield.', 'Sword-and-board and Sacred Shield paladins gain the most.', 'Table 1-1, 2-2'],
    ['Weapon Finesse', 'Removed: light and agile weapons always use Dex to hit.', 'Fencing Grace loses its prerequisite: ASK YOUR GM.',
     'App. I, IV'],
    ['Archery feats', 'Precise Shot has no prerequisite; Point-Blank Shot, Rapid Shot and Far Shot need it.', 'The Divine Hunter\'s free Precise '
     'Shot is now the start of the tree.', 'Table 1-1'],
    ['Improved Unarmed Strike', 'Merged with Improved Grapple into Unarmed Combatant.', 'The Hidden Perfection God Paladin\'s bonus feat and Crusader\'s Fist '
     'need a ruling. ASK YOUR GM.', 'App. I'],
    ['Improved Bull Rush, Overrun, Sunder', 'Merged into Powerful Maneuvers.', 'Feats that name them (Unseat for a mounted paladin) need a '
     'ruling. ASK YOUR GM.', 'App. I'],
]
