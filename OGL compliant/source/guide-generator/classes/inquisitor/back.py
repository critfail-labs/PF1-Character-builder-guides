"""Inquisitor tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows).

FAQs are the inquisitor entries in text/classes.json (index 23; dump in /tmp/inq/faq.txt) and the Magical Lineage trait entry.
EitR facts are from data/eitr.json and text/eitr.json (the removed-feat list, Table 1-1 and the finesse rules on pg. 35).
"""
from classes.common.gambit_rows import weapon_talents

FAQS = [
    ('Slayer and true judgment (errata)', 'Slayer (17th): whenever you use judgment, pick one judgment; it counts as 5 levels higher and '
     'can\'t be changed for the rest of that judgment. The sixth sentence of true judgment is deleted.', ['Inquisitor']),
    ('Solo tactics with Outflank', 'When an ally scores a critical hit on a foe you both flank, the foe provokes an attack of opportunity '
     'from you. The reverse is not true: your allies gain from teamwork feats only if they have them.', ['Outflank']),
    ('Subdomains', 'An inquisitor may take a subdomain of a domain its deity grants, following the subdomain rules.', ['Inquisitor']),
    ('Bane and double weapons', 'Bane affects one end of a double weapon only: the game treats a double weapon as two weapons.',
     ['Inquisitor']),
    ('Magical Lineage', 'The trait can\'t lower a spell below its original level.', ['Magical Lineage']),
]

TRAPS = [
    ['Spend judgment on every fight', 'Judgment is few uses a day until mid levels, and it lasts the whole combat. Save it for fights that '
     'matter, and switch types inside a fight instead of using a new one.'],
    ['Forget that judgment and bane share the swift action', 'Both take a swift action, as do quickened spells and litanies. Plan round '
     'one and two, or take Instant Judgment at 9th.'],
    ['Take Power Attack at 1st', 'With 3/4 BAB you have BAB +0 at 1st; Power Attack, Deadly Aim and Weapon Focus wait for 2nd. Take '
     'Improved Initiative or a feat without a BAB need first.'],
    ['Learn situational spells', 'Spells known are few and fixed. Prefer spells you cast every fight, and buy a Page of Spell Knowledge or '
     'a scroll for the rest.'],
    ['Ignore your deity\'s weapon', 'Your proficiency list is short. Check what your deity\'s weapon is before you plan a melee build, or '
     'take a trait or feat for the weapon you want.'],
    ['Take an archetype that trades judgment without knowing what you lose', 'Sacred huntsmaster, sanctified slayer and monster tactician '
     'lose judgment entirely, and with it second and third judgment, slayer and true judgment.'],
    ['Stack teamwork feats that need an ally to act', 'Solo tactics helps only feats whose benefit is yours. Escape Route, for one, does '
     'nothing alone.'],
]

GAMBIT = [
    ['Inquisitors and firearms (R0002)', 'With firearms counted as simple weapons, every inquisitor is proficient with them. Bane and '
     'judgment work with a gun as with any weapon; the black powder inquisition adds Gunsmithing. Ask Your GM.'],
    ['Favored class bonuses (R0002)', 'With any race\'s bonus allowed, the human and elf one-more-spell-known bonus is the strongest pick '
     '(see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The inquisitor has no Unchained version; Unchained stamina is an option, and several teamwork '
     'feats have combat tricks (Ask Your GM).'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and '
     'a special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. Judgment and bane also need swift '
     'actions, so plan which one you use each round.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. '
     'Hero points are in use too. Background skills help an inquisitor with Craft, Profession and Knowledge.'],
    weapon_talents('An inquisitor has 3/4 BAB, so weapon talents grow more slowly for it than for a fighter.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) rewrites the combat feat tree. It has no inquisitor '
              'errata: class features, judgment, bane, domains, inquisitions, spells and archetypes do not depend on it. Teamwork feats are '
              'unchanged. What changes is the feats each path takes: every path that takes Power Attack or Deadly Aim gains a feat, and '
              'Weapon Proficiency gives a whole fighter weapon group for one feat, which widens an inquisitor\'s short weapon list.')

EITR_ROWS = [
    ['Power Attack, Deadly Aim, Combat Expertise', 'Removed. Risky Strike and Defensive Stance are free options for anyone with BAB +1.',
     'Paths that take Power Attack or Deadly Aim gain a feat. Furious Focus and Dazing Assault still name Power Attack: agree they work with '
     'Risky Strike. ASK YOUR GM.', 'App. I, II'],
    ['Martial and Exotic Weapon Proficiency', 'Removed. Weapon Proficiency lets you use one fighter weapon group without penalty.',
     'Instead of a trait or Martial Weapon Proficiency for one weapon, one feat covers a group (heavy blades, polearms...). The best EitR '
     'change for an inquisitor whose deity\'s weapon doesn\'t fit.', 'Table 1-1'],
    ['Weapon Focus and Improved Critical', 'Select a fighter weapon group, not one weapon.', 'One feat covers a greatsword and your backup '
     'blade, or every bow.', 'Table 1-1'],
    ['Point-Blank Shot, Rapid Shot, Manyshot', 'Point-Blank Shot now needs Precise Shot; Rapid Shot needs Dex 13 and Precise Shot; Manyshot '
     'needs Dex 17, Precise Shot, Rapid Shot and BAB +6.', 'The Bow Inquisitor and the Shadow Judge take Precise Shot first. Coordinated '
     'Shot and Enfilading Fire still name Point-Blank Shot, so keep it.', 'Table 1-1'],
    ['Two-Weapon Fighting', 'Altered; Improved Two-Weapon Fighting is merged into Greater Two-Weapon Fighting (Dex 15, Two-Weapon '
     'Fighting, BAB +6).', 'A Double Bane build gains a feat.', 'App. I'],
    ['Combat Expertise and Gang Up', 'Combat Expertise is removed; Gang Up still names it.', 'Agree what Gang Up needs. ASK YOUR GM.',
     'App. I'],
    ['Weapon Finesse', 'Removed. Anyone may use Dex to hit with light and agile weapons.', 'A Dex inquisitor with a light weapon saves a '
     'feat.', 'pg. 35'],
    ['Shield feats', 'Shield Focus also gives +4 AC against ranged weapons; Iron Guard (Shield Focus, BAB +6) gives evasion with a heavy or '
     'tower shield.', 'The Vigilant Defender gains the most.', 'Table 1-1, 2-2'],
]
