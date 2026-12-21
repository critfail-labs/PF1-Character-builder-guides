"""Samurai tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows).

FAQs are the sword saint entry in text/archetypes.json and the Vital Strike entry in text/feats.json; the samurai class entry has none.
EitR facts are from data/eitr.json and text/eitr.json (the removed-feat list, Table 1-1 and the finesse rules on pg. 35).
"""
from classes.common.gambit_rows import weapon_talents

FAQS = [
    ('Sword saint and weapon expertise', 'Brutal slash replaces the second sentence of weapon expertise: at 3rd level the sword saint picks '
     'the katana or the wakizashi. It alters weapon expertise, so the sword saint keeps Quick Draw, the +2 to confirm and fighter levels '
     'for that weapon\'s feats, and it replaces mounted archer.', ['Sword Saint']),
    ('Vital Strike with Spring Attack or a charge', 'No. Vital Strike works only with an attack action, and Spring Attack and a charge are '
     'not attack actions. The warrior poet\'s Chrysanthemum\'s Blooming flourish is a specific exception for Spring Attack. A sword saint\'s '
     'iaijutsu strike is a full-round (later standard) action of its own, not an attack action, so Vital Strike doesn\'t apply to it either.',
     ['Vital Strike', 'Warrior Poet']),
]

TRAPS = [
    ['Challenge the first foe you see', 'You have one challenge at 1st and few more later, and it costs –2 AC against everyone else. Save '
     'it for the foe that matters. Defeating it gives back a use of resolve.'],
    ['Spend resolve too early', 'Resolve is your lifeline: a reroll on a deadly Fort or Will save, or staying up below 0. Removing shaken '
     'costs a standard action and a use; often it is better to fight on.'],
    ['Pick weapon expertise for a weapon you won\'t use', 'Weapon expertise is chosen once, at 3rd. Your Weapon Specialization and Greater '
     'feats depend on it, so pick the weapon your path is built around.'],
    ['Build an archer for challenge damage', 'Challenge adds damage to melee attacks only. An archer samurai keeps the order effect and '
     'resolve, not the damage.'],
    ['Take Mounted Archery', 'Mounted archer at 4th already gives the same –2 and –4.'],
    ['Retreat from an honorable stand', 'If you retreat from the challenged foe during an honorable stand, you can\'t challenge for 24 hours.'],
    ['Break an edict and forget it', 'Breaking your order\'s edicts costs its challenge benefit for 24 hours. Agree with your GM what the '
     'edicts mean in play.'],
]

GAMBIT = [
    ['Samurai and firearms (R0002)', 'Samurai are proficient with simple and martial weapons, so with firearms counted as simple every '
     'samurai can use one. Weapon expertise still lists only the katana, longbow, naginata and wakizashi. Ask Your GM.'],
    ['Favored class bonuses (R0002)', 'With any race\'s bonus allowed, compare the bonuses in [[ch:abilities]]; hit points are the usual '
     'pick, since the samurai\'s own reference text lists only the kitsune\'s.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The samurai has no Unchained version; Unchained stamina is an option, and many of its feats have '
     'combat tricks (Ask Your GM).'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and '
     'a special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. Challenge and honorable stand also '
     'need a swift action, so plan which one you use on the first round.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. '
     'Hero points are in use too. Background skills help a samurai with Craft, Profession and Handle Animal.'],
    weapon_talents('A samurai has full BAB, so weapon talents grow as fast for it as for a fighter.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) rewrites the combat feat tree. It has no samurai '
              'errata: class features, resolve, orders, the mount, banners and archetypes do not depend on it. What changes is the feats each '
              'path takes, and one question: weapon expertise counts samurai levels as fighter levels for feats that select its weapon, '
              'while EitR\'s weapon feats select a weapon group. Every Build Path that takes Power Attack gains a feat.')

EITR_ROWS = [
    ['Power Attack, Deadly Aim, Combat Expertise', 'Removed. Risky Strike and Defensive Stance are free options for anyone with BAB +1.',
     'Paths that take Power Attack or Deadly Aim gain a feat. Furious Focus and Dazing Assault still name Power Attack: agree they work with '
     'Risky Strike. ASK YOUR GM.', 'App. I, II'],
    ['Weapon Focus, Weapon Specialization and the Greater feats', 'Select a fighter weapon group, not one weapon.', 'Weapon expertise names '
     'one weapon; agree that its fighter levels count for the group feat that holds it (heavy blades for the katana and wakizashi, polearms '
     'for the naginata, bows for the longbow). ASK YOUR GM.', 'Table 1-1'],
    ['Improved Trip, Improved Feint, Combat Expertise', 'Merged into Deft Maneuvers (Dex 13). Greater Trip needs Deft Maneuvers, Dex 13 and '
     'BAB +6.', 'The Ironbound Sword gains two feats and no longer needs Int 13. The warrior poet\'s free Improved Feint needs a ruling.',
     'App. I'],
    ['Improved Two-Weapon Fighting', 'Merged into Greater Two-Weapon Fighting (Dex 15, Two-Weapon Fighting, BAB +6).', 'The Brawling '
     'Blademaster gains a feat.', 'App. I'],
    ['Improved Unarmed Strike', 'Replaced by Unarmed Combatant (Dex 13).', 'The brawling blademaster\'s empty hand grants the old feat: agree '
     'it grants Unarmed Combatant. ASK YOUR GM.', 'App. I'],
    ['Mobility', 'Removed; Dodge now includes it. Spring Attack needs Dex 13, Dodge and BAB +4.', 'The warrior poet gets the Spring Attack '
     'line free, ignoring prerequisites, so nothing changes.', 'App. I, II'],
    ['Point-Blank Shot', 'Now needs Precise Shot; Rapid Shot needs Dex 13 and Precise Shot.', 'The Mounted Archer swaps its 1st- and 3rd-level '
     'feats.', 'Table 1-1'],
    ['Weapon Finesse', 'Removed. Anyone may use Dex to hit with light and agile weapons.', 'A katana is neither, so the warrior poet\'s '
     'graceful warrior still matters.', 'pg. 35'],
    ['Shield feats', 'Shield Focus also gives +4 AC against ranged weapons; Iron Guard (Shield Focus, BAB +6) gives evasion with a heavy or '
     'tower shield.', 'The Yojimbo gains the most.', 'Table 1-1, 2-2'],
]
