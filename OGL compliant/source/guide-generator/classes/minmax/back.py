"""Min-Max Tome: Official FAQs, traps, Gambit, The Elephant in the Room, Ask Your GM, sources, index."""
from guidegen import chapters

# Each summary comes from the FAQ text in builder-ref rules.json (faq-rules-other, faq-rules-combat, faq-magic-items).
FAQS = [
    ('The same ability modifier counts once', 'An ability bonus such as "Strength bonus" is one source: you can\'t add it twice to one roll through two '
     'effects. A typed bonus equal to an ability ("a deflection bonus equal to your Charisma modifier") does add on top of that ability\'s normal use. '
     'A paladin\'s divine grace counts as "Charisma bonus" for this rule.', []),
    ('"Does not stack with" means the overlapping part', 'When a spell says it doesn\'t stack with another effect, only the effects that apply to the '
     'same rule fail to stack. [[Blessing of Fervor]] and [[Haste]]: you get haste\'s speed, attack and AC once, but blessing of fervor\'s other '
     'choices still work.', ['Haste']),
    ('Size and effective size', 'Two size changes don\'t stack, and two effective size increases don\'t stack: take the biggest. One actual size '
     'change and one effective size increase do work together (enlarge person and a bashing shield).', ['Lead Blades', 'Enlarge Person']),
    ('Temporary hit points from the same source', 'They don\'t stack (the general same-source rule); temporary hit points from different sources '
     '(aid, false life, vampiric touch) do.', ['False Life', 'Aid']),
    ('Bonus dice are never multiplied', 'On a critical hit you multiply only the weapon\'s own dice; extra dice from spells, properties or abilities '
     'are never multiplied.', ['Vital Strike']),
    ('Odd ability items', 'Officially, enhancement bonuses to ability scores are even (+2, +4, +6). For an odd bonus, buy an inherent bonus.', ['Manual of Gainful Exercise']),
    ('The +5 and +10 weapon limits', '[[item:Bane|Bane]] can raise a weapon past +5 enhancement, but only against its chosen type. A paladin\'s divine '
     'bond can\'t. +10 total bonus equivalent is a hard cap for every weapon.', []),
    ('Crafting: bypassing requirements and taking 10', 'You can take 10 on the Spellcraft check to craft. Every requirement except the item creation '
     'feat (and the spells of potions, scrolls and wands) can be skipped for +5 DC each, including caster level and race requirements.', ['Cooperative Crafting']),
]

TRAPS = [
    ['Two buffs, twice the bonus', 'Only if their types differ. [[Heroism]], [[Good Hope]], [[Bless]], rage and inspire courage\'s save bonus are all morale.'],
    ['Inspire courage is a morale bonus', 'Its attack and damage bonus is **competence**; only its bonus against charm and fear is morale. It stacks with heroism\'s attack bonus.'],
    ['Shield of faith is a shield bonus', 'It is **deflection**: it doesn\'t stack with a ring of protection, but does stack with a shield.'],
    ['Barkskin stacks with an amulet of natural armor', 'Both are enhancement bonuses to natural armor: only the higher counts.'],
    ['A mutagen\'s natural armor stacks with my race\'s', 'Both are natural armor bonuses. Only an *enhancement* to natural armor (amulet, barkskin) adds to racial natural armor.'],
    ['Haste\'s +1 attack is a dodge bonus', 'The attack bonus is untyped; the AC and Reflex bonuses are dodge. All of them stack with nearly everything.'],
    ['An odd ability score helps', 'Only even totals change your modifier (except to meet a prerequisite).'],
    ['A +4 belt stacks with bull\'s strength', 'Both are enhancement bonuses to Strength: +4, not +8.'],
    ['Bracers of armor stack with armor', 'Both give an armor bonus. Bracers are for characters who wear none.'],
    ['Weapon enhancement helps every maneuver', 'Only maneuvers made with that weapon (trip, disarm, sunder with it). Grapple doesn\'t use your weapon.'],
    ['Armor and natural armor count on CMD', 'They never do. Only circumstance, deflection, dodge, insight, luck, morale, profane and sacred AC bonuses count.'],
    ['Flaming dice double on a crit', 'Extra dice never multiply. Strength, enhancement and flat bonuses do.'],
    ['A hero point stacks with my luckstone', 'It is a +8 luck bonus: on that roll it replaces the luckstone\'s +1.'],
    ['More DC is the best way to land spells', 'Choosing the weak save is usually worth more than every DC feat.'],
    ['Saves can climb forever', 'A natural 1 always fails a save: past about 95% success, a point is wasted.'],
    ['Keen plus Improved Critical is 15–20 on a longsword', 'Threat range expanders never stack: keen, keen edge, Improved Critical and aspect of the falcon all overlap. 17–20 is the most a longsword gets.'],
    ['Haste plus a speed weapon is two extra attacks', 'One haste-type extra attack counts (haste, speed, divine power, blessing of fervor). Unchained flurry is the exception.'],
    ['Blur plus displacement is a 70% miss chance', 'Miss chances don\'t add: roll the highest, 50%. Mirror image is not a miss chance, so it does work on top.'],
    ['Resist energy plus a ring of energy resistance is resist 30', 'Energy resistance to one type doesn\'t stack: only the best applies. Protection from energy is used up first, then resistance applies.'],
    ['Reactionary plus Arcane Temper is +3 initiative', 'Both are trait bonuses: only the +2 counts.'],
    ['Expeditious retreat plus haste is +60 ft', 'Both are enhancement bonuses to speed: +30. Fleet and fast movement are untyped and do stack.'],
]

GAMBIT = [
    ['**EitR is in use** (R0001, adopted)', 'Read every teal THIRD-PARTY line in this tome as the rule: Power Attack, Deadly Aim and Combat Expertise are free '
     'options (Risky Strike, Defensive Stance), Weapon Finesse is free for finesse and agile weapons, the maneuver feats merge, and Weapon Focus, '
     'Weapon Specialization and Improved Critical cover a whole weapon group.'],
    ['**Hero points** (R0001, adopted)', 'A hero point is a +8 luck bonus before a roll (+4 after), an extra standard or move action, or a reroll. Remember it '
     'is luck: it replaces, not adds to, another luck bonus on that roll. One per round.'],
    ['**Background skills** (R0001, adopted)', 'Extra ranks for Craft, Profession, Perform and Knowledge-type skills make the crafting chapter\'s numbers '
     'easier to reach without spending adventuring skill ranks.'],
    ['**25-point buy** (R0006, adopted)', 'The same as this tome\'s examples.'],
]

EITR_INTRO = ('EitR never touches bonus types, stacking rules, spells, items or class features. It changes this tome only through feats: the '
              'feats that cost a min-maxer a slot just to unlock a number (Power Attack, Deadly Aim, Combat Expertise, Weapon Finesse, the '
              'Improved maneuver feats) become free options or merge, so the same numbers cost fewer feats. Everything listed below depends on it.')

EITR_ROWS = [
    ['**Risky Strike** (replaces Power Attack and Deadly Aim)', 'Anyone with BAB +1: –1 attack and CMB for +2 damage; +50% two-handed, –50% off-hand; '
     'the step grows at BAB +4 and every 4 after. No feat.', 'Damage chapter: the biggest damage bonus becomes free for everyone, and the Power Attack '
     'table in Min-Max Math applies to it unchanged.', 'Combat Errata, pg. 33'],
    ['**Defensive Stance** (replaces Combat Expertise and fighting defensively)', 'Anyone with BAB +1: –1 melee attack and CMB for +1 dodge AC; –2/+2 at BAB +4.',
     'AC chapter: a free dodge bonus; it stacks with every other dodge bonus.', 'Combat Errata, pg. 33'],
    ['**Weapon Finesse removed**', 'Anyone may use Dex to hit with finesse (light) weapons; agile weapons (rapier, whip, spiked chain, elven curve blade) too.',
     'Attack chapter: Dex builds save a feat.', 'Equipment Errata, pg. 35'],
    ['**Maneuver feats merged**', 'Deft Maneuvers (trip, disarm, feint), Powerful Maneuvers (bull rush, overrun, sunder, hamstring), Unarmed Combatant (grapple): '
     '+2 on each, +2 CMD against each, no attacks of opportunity.', 'Combat Maneuvers chapter: one feat gives +2 to three maneuvers.', 'New feats, pg. 14–29'],
    ['**Weapon group feats**', 'Weapon Focus, Weapon Specialization (and greater) and Improved Critical apply to a fighter weapon group, not one weapon.',
     'Attack and damage chapters: the same +1 / +2 covers every weapon in the group.', 'Feats, pg. 19–29'],
    ['**Dodge includes Mobility**', '+1 dodge AC, +5 against attacks of opportunity from moving.', 'AC chapter.', 'Altered feats, pg. 14'],
    ['**Shield Focus**', '+1 shield bonus, +5 against ranged attacks; Greater Shield Focus extends it to ranged touch attacks.', 'AC chapter.', 'Altered feats, pg. 18, 25'],
    ['**Elemental Focus** (added)', '+1 DC for spells of one energy type; Greater Elemental Focus +1 more. Stacks with Spell Focus (untyped feats from '
     'different sources).', 'Spell DC chapter: a second untyped DC feat line.', 'Added feats, pg. 15, 17'],
]

EITR_EXTRA = [
    ('Attack Rolls: base row (Weapon Finesse)', 'Weapon Finesse removed; Dex to hit with finesse and agile weapons for everyone', 'Equipment Errata, pg. 35'),
    ('Armor Class: Combat Expertise row', 'Replaced by Defensive Stance for everyone', 'Combat Errata, pg. 33'),
    ('Damage: Power Attack and Deadly Aim rows', 'Replaced by Risky Strike for everyone', 'Combat Errata, pg. 33'),
    ('Combat Maneuvers: the maneuver feat rows', 'Merged into Deft Maneuvers, Powerful Maneuvers and Unarmed Combatant', 'New feats'),
    ('Spell DCs: Spell Focus row', 'Elemental Focus and Greater Elemental Focus added', 'Added feats, pg. 15, 17'),
    ('Min-Max Math: Power Attack table', 'Applies to Risky Strike unchanged', 'Combat Errata, pg. 33'),
]


def back(g, ask):
    g.eitr_extra = EITR_EXTRA
    chapters.back_matter(
        g, FAQS, TRAPS, GAMBIT, EITR_INTRO, EITR_ROWS,
        'No community min-max guide was used.',
        'The ready-made stacks were added up from the source rows in the number chapters.')
