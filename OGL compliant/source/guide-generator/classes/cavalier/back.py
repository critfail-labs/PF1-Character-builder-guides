"""Cavalier tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows).

FAQs are the cavalier entry in text/classes.json (mount stacking) and the general FAQs the cavalier's features run into: the mounted
charge (text/rules.json, Mounted Combat), the lance (text/equipment.json) and Power Attack with a lance (text/feats.json).
EitR facts are from text/eitr.json (Table 1-1, the removed-feat list on pg. 31 and the finesse rules on pg. 35).
"""
from classes.common.gambit_rows import weapon_talents

FAQS = [
    ('Druid and cavalier levels for one animal', 'Druid (or ranger) and cavalier levels stack for one animal only if it is on the cavalier '
     'mount list and on the other class\'s companion list, such as a horse for a Medium character. Otherwise you keep two animals, a '
     'companion and a mount. Official discourages having two.', ['Mount']),
    ('Who charges on a mounted charge', 'You and your mount charge in unison: both take the AC penalty and get the attack bonus. On a mounted '
     'charge your first melee attack deals double damage with a lance (or with any weapon if you have Spirited Charge), and triple damage '
     'with a lance and Spirited Charge.', ['Spirited Charge', 'Mounted Combat']),
    ('Lance and pounce', 'With pounce, only the first lance attack of a charge gets the charge multiplier; the iterative attacks don\'t.',
     ['Lance']),
    ('Power Attack with a lance in one hand', 'Two official answers disagree. One says a lance wielded in one hand while mounted still gets '
     'Power Attack\'s +50% two-handed damage. A later, general answer says a two-handed weapon wielded in one hand counts as one-handed for '
     'Strength and Power Attack. Agree with your GM which one your table uses.', ['Power Attack']),
]

TRAPS = [
    ['Build around the horse in a dungeon campaign', 'A Large horse can\'t follow you through doors, tunnels and stairs. Ask about the '
     'campaign first; go Small on a Medium mount, or pick the Dismounted Knight or an archetype without a mount.'],
    ['Challenge the first foe you see', 'You have one challenge at 1st and few more later, and it costs –2 AC against everyone else. Save '
     'it for the foe that matters, and take Chain Challenge or the order of the flame to carry it on.'],
    ['Improved Critical on the lance', 'Mighty charge already doubles your threat range on a mounted charge and doesn\'t stack with Improved '
     'Critical or keen. Take Critical Focus and the critical feats instead.'],
    ['Forget the mount\'s defenses', 'Your mount is your best weapon and the easiest target. Buy barding and an amulet of natural armor, and '
     'take Mounted Combat to negate hits.'],
    ['Teamwork feats no one can use', 'Tactician grants them to allies for a few rounds; pick feats the party can use from where they stand '
     '(flanking, adjacent allies).'],
    ['Break an edict and forget it', 'Breaking your order\'s edicts costs its challenge bonus. Agree with your GM what the edicts mean in play.'],
    ['Take Vital Strike for the charge', 'Vital Strike needs an attack action; a charge isn\'t one. It suits the Pistoleer, not the lancer.'],
]

GAMBIT = [
    ['Cavaliers and firearms (R0002)', 'Cavaliers are proficient with simple and martial weapons, so with firearms counted as simple every '
     'cavalier can use one, not only the musketeer. Ask Your GM.'],
    ['Favored class bonuses (R0002)', 'With any race\'s bonus allowed, compare the bonuses in [[ch:abilities]]; the dwarf\'s challenge damage '
     'and the human\'s banner bonus are the best.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The cavalier has no Unchained version; Unchained stamina is an option, and the mounted feats have '
     'good combat tricks (Ask Your GM).'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and '
     'a special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. Challenge also needs a swift '
     'action, so plan which one you use on the first round.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. '
     'Hero points are in use too. Background skills help a cavalier with Handle Animal and Knowledge (nobility).'],
    weapon_talents('A cavalier has full BAB, so weapon talents grow as fast for it as for a fighter.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) rewrites the combat feat tree. It has no cavalier '
              'errata: class features, orders, the mount, banners and archetypes do not depend on it. What changes is the feats each path '
              'takes. The mounted feats keep their place (Mounted Combat, Ride-By Attack, Spirited Charge, Trample), and teamwork feats are '
              'unchanged. Every Build Path that takes Power Attack gains a feat.')

EITR_ROWS = [
    ['Power Attack, Deadly Aim, Combat Expertise', 'Removed. Risky Strike and Defensive Stance are free options for anyone with BAB +1.',
     'Paths that take Power Attack gain a feat. Furious Focus, Great Cleave and Dazing Assault still name Power Attack: agree they work with '
     'Risky Strike. ASK YOUR GM.', 'App. I, II'],
    ['Improved Bull Rush, Improved Overrun', 'Removed. Powerful Maneuvers (Str 13, BAB +1) covers bull rush, overrun and sunder.', 'Unseat '
     'needs Powerful Maneuvers in their place. The gendarme\'s list names both: agree the replacements. ASK YOUR GM.', 'App. I, Unseat'],
    ['Mobility', 'Removed; Dodge now includes it. Spring Attack needs Dex 13, Dodge and BAB +4.', 'The Gendarme and the Daring Champion gain '
     'a feat.', 'App. I, II'],
    ['Stand Still', 'Removed.', 'The order of the shield\'s stem the tide grants it: agree what it grants instead. ASK YOUR GM.', 'App. I'],
    ['Weapon Finesse', 'Removed. Anyone may use Dex to hit with finesse (light) weapons and agile weapons such as the rapier.', 'The Daring '
     'Champion\'s finesse is now everyone\'s; its Cha for Int prerequisites still matters.', 'pg. 35'],
    ['Weapon Focus, Improved Critical', 'Apply to one fighter weapon group, not one weapon.', 'One feat covers your lance and a backup spear.',
     'Table 1-1'],
    ['Shield feats', 'Shield Focus also gives +4 AC against ranged weapons; Iron Guard (Shield Focus, BAB +6) gives evasion with a heavy or '
     'tower shield.', 'The Lance Charger, the Banner Knight and the Honor Guard gain the most.', 'Table 1-1, 2-2'],
]
