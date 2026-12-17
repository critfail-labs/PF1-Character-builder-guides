"""Antipaladin tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# The only antipaladin-specific FAQ in the reference files is the Tyrant one (text/rules.json). The rest are general FAQs
# that the antipaladin's features run into; their texts are dumped in /tmp/pal/faq.txt.
FAQS = [
    ('Tyrant: axiomatic, not anarchic', 'The tyrant\'s fiendish boon offers axiomatic weapons, not anarchic ones, and its spells are the '
     'versions against chaos (dispel chaos, protection from chaos and so on), not against law. Official said the errata would fix the text.',
     ['Tyrant']),
    ('Channel Smite dice on a critical', 'Bonus dice from Channel Smite are not multiplied on a critical hit; only the weapon\'s own dice are.',
     ['Channel Smite']),
    ('Fiendish weapon and the +5 limit', 'The boon uses the same words as the paladin\'s divine bond, which official ruled on: its bonuses stack '
     'with the weapon\'s own only to +5. A +5 weapon can\'t go to +6, but the boon can still add properties such as unholy. The +10 total '
     'is a hard cap for every weapon.', []),
    ('Charisma twice on one roll', 'Two effects that add the same ability modifier to the same roll don\'t stack, but a typed bonus equal to '
     'your Charisma modifier does stack with your Charisma modifier.', []),
]

TRAPS = [
    ['Smite anyone who looks dangerous', 'Smite good works only on a good target; on anyone else the use is gone. Use detect good first '
     'when you are unsure, or save smite for paladins, good outsiders and good dragons.'],
    ['Touch of corruption heals me', 'It does not. It harms the living and heals undead, so a living antipaladin has no self-healing from '
     'it. Carry potions or wands, or ask about self-healing (see Ask Your GM).'],
    ['Touch in every round', 'Using touch of corruption is a standard action. From 3rd it carries a cruelty, so it is worth that action '
     'against a strong foe, but on most rounds your weapon deals more damage.'],
    ['Pick cruelties for damage', 'Cruelties add a condition, not damage. Pick the ones that stop a foe from acting well (staggered, '
     'stunned, dazed) over the ones it may shrug off with a save.'],
    ['Dump Charisma for Strength', 'Charisma powers smite, unholy resilience, touch of corruption uses and spells. Keep it at 14 or more.'],
    ['The code is only role-play', 'Willingly doing good costs you every antipaladin spell and class feature. Agree with your GM, before play, '
     'how an evil character works in the party.'],
    ['Every archetype keeps touch of corruption', 'Some replace it (the Iron Tyrant and the Fearmonger among them). Check the replaces column '
     'in [[ch:archetypes]].'],
]

GAMBIT = [
    ['Evil characters at the table', 'An antipaladin is chaotic evil by class. Agree with your GM and the group before play that an evil '
     'character fits the campaign. ASK YOUR GM.'],
    ['Antipaladins and firearms (R0002)', 'Antipaladins are proficient with simple and martial weapons, so with firearms counted as simple '
     'every antipaladin can use one. Ask Your GM.'],
    ['Favored class bonuses (R0002)', 'With any race\'s bonus allowed, compare the bonuses in [[ch:abilities]]; most are touch of corruption '
     'or spell bonuses.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The antipaladin has no Unchained version; Unchained stamina is an option (Ask Your GM).'],
    ['Spontaneous progression option (R0005, adopted)', 'An antipaladin may use sorcerer spell progression instead, with its boons and '
     'flaws. For a four-level caster this is unclear, so agree the details with your GM first. ASK YOUR GM.'],
    ['Extra spell known per level (R0002, adopted)', 'Only matters if you take the spontaneous progression option.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and '
     'a special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. Smite good also needs a swift '
     'action, but a belt potion is the antipaladin\'s fastest self-healing.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. '
     'Hero points are in use too.'],
    weapon_talents('An antipaladin has full BAB, so weapon talents grow as fast for it as for a fighter.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) rewrites the combat feat tree. It has no antipaladin '
              'errata: class features, cruelties, fiendish boons, spells and archetypes do not depend on it. What changes is the feats '
              'each path takes. Extra Lay On Hands (which adds touch of corruption uses), Channel Smite and Augment Summoning are unchanged. '
              'Every Build Path takes Power Attack, so every path gains a feat.')

EITR_ROWS = [
    ['Power Attack, Deadly Aim, Combat Expertise', 'Removed. Risky Strike and Defensive Stance are free options for anyone with BAB +1.',
     'Paths that take Power Attack gain a feat. Furious Focus, Hurtful, Great Cleave and Dazing Assault still name Power Attack: agree they '
     'work with Risky Strike. ASK YOUR GM.', 'App. I, II'],
    ['Weapon Focus, Improved Critical', 'Apply to one fighter weapon group, not one weapon.', 'One feat covers your main weapon and a backup.',
     'Table 1-1'],
    ['Cleave', 'Needs only Str 13 and BAB +1; Whirling Cleave adds a 5-foot step.', 'The Insinuator\'s bonus Cleave comes sooner if you '
     'take it as a feat.', 'Table 1-1, 2-1'],
    ['Shield feats', 'Shield Focus also gives +4 AC against ranged weapons; Iron Guard (Shield Focus, BAB +6) gives evasion with a heavy or '
     'tower shield.', 'The Iron Tyrant and the Knight of the Sepulcher gain the most.', 'Table 1-1, 2-2'],
    ['Improved Unarmed Strike', 'Merged with Improved Grapple into Unarmed Combatant.', 'The Iron Tyrant\'s free Improved Unarmed Strike needs '
     'a ruling. ASK YOUR GM.', 'App. I'],
    ['Intimidate feats', 'Dazzling Display and Shatter Defenses keep their place in the tree; Weapon Focus now covers a group.', 'The Terror '
     'Knight\'s chain needs no change.', 'Table 1-1'],
    ['Improved Bull Rush, Overrun, Sunder', 'Merged into Powerful Maneuvers.', 'Feats that name them (Unseat for a mounted antipaladin) need '
     'a ruling. ASK YOUR GM.', 'App. I'],
]
