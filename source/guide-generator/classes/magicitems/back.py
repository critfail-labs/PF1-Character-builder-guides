"""Magic Item Guide: Official FAQs, traps, Gambit, The Elephant in the Room, Ask Your GM, sources, index."""
from guidegen import chapters
from classes.common import gambit_rows

# Each summary comes from the FAQ text in builder-ref rules.json (faq-magic-items and the crafting FAQs).
FAQS = [
    ('Amulet of mighty fists: new prices, DR, and speed', 'The amulet was repriced (4,000 / 16,000 / 36,000 / 64,000 / 100,000 gp for +1 to +5) and its '
     'enhancement now overcomes DR like a weapon\'s (+3 cold iron and silver, +4 adamantine, +5 alignment). A speed amulet gives one extra attack, '
     'not one per natural weapon.', ['item:Amulet of Mighty Fists']),
    ('The +5 and +10 weapon limits', '[[wability:Bane|Bane]] can raise a weapon past +5 enhancement, but only against its chosen foe; a paladin\'s divine '
     'bond can\'t. +10 total bonus is a hard cap for every weapon.', ['wability:Bane']),
    ('Magic ammunition and DR', 'Ammunition fired from a +1 or better bow counts as magic (and takes the bow\'s alignment), but the bow\'s '
     'enhancement doesn\'t let it overcome DR as cold iron, silver or adamantine. Buy special-material ammunition or ammunition with its own high enhancement.', []),
    ('Two speed weapons, or speed and haste', 'Extra attacks from speed weapons and haste don\'t stack: you get one extra attack however many you have.', ['wability:Speed']),
    ('Courageous, defending and impact', 'Courageous boosts morale bonuses only against fear. Defending works only if you attacked with the weapon '
     'that turn. Impact doesn\'t stack with lead blades or other effective size increases.', ['wability:Courageous', 'wability:Defending', 'wability:Impact']),
    ('Wild armor', 'Melded armor normally stops mattering, but if you still gain its benefits (as with wild), you also take its armor check penalty, speed '
     'reduction and arcane spell failure.', ['aability:Wild']),
    ('Mithral and armor categories', '"One category lighter for other limitations" means class features: a bard casts in a mithral breastplate, a '
     'barbarian keeps fast movement in mithral full plate, a rogue keeps evasion in a mithral breastplate. The armor\'s real category doesn\'t change, so '
     'a mithral breastplate can\'t take abilities that need light armor (brawling).', ['material:Mithral', 'aability:Brawling']),
    ('Headbands give skill ranks, not extra ones', 'An Intelligence headband\'s built-in skill ranks are the retroactive ranks for its Intelligence bonus. '
     'You don\'t get another set of ranks to spend as you like.', ['item:Headband of Vast Intelligence']),
    ('Odd ability bonuses', 'Officially, enhancement bonuses to ability scores are even (+2, +4, +6). For an odd bonus, buy an inherent bonus.', []),
    ('Items aren\'t you casting', 'Using a potion, scroll, wand or staff isn\'t casting a spell: feats and abilities that modify spells you cast (Spell Focus, '
     'Augment Summoning, an evoker\'s extra damage) don\'t apply unless they say so. Potions, scrolls and wands use the item\'s caster level and DC; '
     'a staff\'s own rules let it use your ability score, feats and (if higher) caster level. '
     'Drinking a potion doesn\'t give up your save against it.', []),
    ('Scrolls on a failed check', 'If you fail the caster level check to use a scroll but don\'t roll a mishap, the scroll isn\'t used up.', []),
    ('Crafting: bypassing requirements and taking 10', 'Every requirement except the item creation feat (and the spells of potions, scrolls, wands and '
     'staves) can be skipped for +5 DC each, including caster level and race requirements. You can take 10 on the check.', ['Cooperative Crafting']),
    ('Crafting: caster level and spell-like abilities', 'An item\'s caster level isn\'t a requirement unless its entry lists it. A spell-like ability '
     'can supply a spell requirement, but its caster level doesn\'t qualify you for an item creation feat.', []),
    ('Rings of counterspells and continuation', 'A ring of counterspells only counters spells that target you, not area spells. The ring of continuation was '
     'corrected: a personal spell with a duration of 10 minutes per level or more lasts 24 hours, or until you cast another personal spell.', ['item:Ring of Counterspells']),
    ('Cost multipliers', 'Add the base item and its material first, then multiply for size and shape, then add masterwork, then apply crafting discounts.', []),
]

TRAPS = [
    ['A +2 sword costs twice a +1 sword', 'Bonuses are squared: +1 is 2,000 gp, +2 is 8,000 gp, +5 is 50,000 gp, +10 is 200,000 gp (plus the masterwork weapon).'],
    ['A weapon can have special abilities without enhancement', 'It needs at least +1 enhancement before any special ability can go on it.'],
    ['Flat-price abilities count toward +10', 'Only "+N" abilities count against the +10 total cap. Flat gold abilities (adaptive, glamered) add their price and nothing to the cap.'],
    ['Enhancement past +5 is fine', '+5 is the enhancement cap. Past it, only special abilities raise the total.'],
    ['Upgrading costs the full price of the new item', 'You pay only the difference between the two (weapons and armor, no surcharge).'],
    ['Adding a power to my belt costs its normal price', 'An extra ability on a slotted item costs +50%.'],
    ['Mithral full plate is light armor for proficiency', 'It counts as medium for movement and limits, not proficiency.'],
    ['Adamantine weapons ignore all hardness', 'They ignore hardness less than 20.'],
    ['Cold iron and silver cost the same', 'Cold iron doubles the weapon\'s base price (and +2,000 gp to enchant); alchemical silver is +20 gp (light), +90 gp (one-handed) or +180 gp (two-handed) but costs –1 damage.'],
    ['A +4 belt and bull\'s strength stack', 'Both are enhancement bonuses to Strength: only the higher counts.'],
    ['Two rings of protection stack', 'Both are deflection: only the higher counts. Two rings of different kinds do work.'],
    ['Bracers of armor stack with armor', 'Both give an armor bonus. Bracers are for characters who wear none.'],
    ['Anyone can use a wand', 'Only if the spell is on your class list, or with Use Magic Device (DC 20).'],
    ['Potions of shield or false life', 'Personal spells can\'t be potions. They can be wands and scrolls.'],
    ['Wand spells use my DC', 'Wands, scrolls and potions use the item\'s minimum DC and caster level. Only a staff uses yours.'],
    ['Crafting halves the masterwork cost too', 'You pay the full masterwork weapon or armor cost, then half of the magic.'],
    ['Slotless means free', 'An item with no body slot costs double what the same power in a slot would.'],
    ['I can sell at full price', 'Selling gets half the price (full price for trade goods).'],
]

GAMBIT = [
    ['**Firearms cost a tenth** (R0002, adopted)', 'HOUSE RULE: firearms are simple weapons and cost a tenth. A magic gun\'s enhancement still costs '
     'bonus² × 2,000 gp: only the gun\'s base price falls. Whether the +300 gp for masterwork, ammunition and black powder fall too is not '
     'stated (ASK YOUR GM).'],
    ['**A belt slot for one tool** (R0007, adopted)', 'HOUSE RULE: environmental actions are swift actions, and a special belt holds one nonmagical '
     'tool, explosive, trap or potion that you can use as a swift action. A potion of cure moderate wounds or an alchemist\'s fire in that slot is '
     'a swift-action emergency item.'],
    ['**Unchained rules** (R0004, adopted)', 'HOUSE RULE: the MathFinder Unchained class versions are used. If your GM also uses Automatic Bonus '
     'Progression, the big six change (Ask Your GM).'],
    ['**Two traits** (R0008, adopted)', 'HOUSE RULE: two traits, or three with a drawback. A multiclass crafter can take [[Magical Knack]] (+2 caster level '
     'in one class, up to your Hit Dice): a higher caster level meets more caster level requirements and raises the caster level of the items you make.'],
    gambit_rows.weapon_talents(),
]

EITR_INTRO = ('EitR never changes item prices, special abilities, materials or crafting. It changes this guide only where an item or ability '
              'names a feat that EitR removes or merges: the item still works, but who qualifies for it needs a ruling. Everything listed below depends on it.')

EITR_ROWS = [
    ['**Weapon Finesse removed**', 'Anyone may use Dexterity to hit with light and agile weapons (rapier, whip, spiked chain, elven curve blade).',
     'The [[wability:Agile|agile]] and [[wability:Dueling|dueling]] abilities say "with Weapon Finesse": read it as "a weapon you may finesse". '
     'Effortless lace, gloves of marking and dueling cuffs need the same ruling.', 'Equipment Errata, pg. 35'],
    ['**Maneuver feats merged**', 'Improved Trip, Disarm, Sunder and the rest fold into Deft Maneuvers, Powerful Maneuvers and Unarmed Combatant.',
     '[[arms:Shatterspike]] (Improved Sunder) and other items that grant or require an Improved maneuver feat '
     '(cloak of disarming, brutal axe) need a ruling on which new feat they mean.', 'New feats, pg. 14-29'],
    ['**Improved Unarmed Strike becomes Unarmed Combatant**', 'One feat for unarmed strikes and grapple.', 'Items that require Improved Unarmed Strike '
     '(deep red sphere ioun stones, righteous fist amulet, sash of flowing water) work with Unarmed Combatant.', 'New feats, pg. 14-29'],
    ['**Power Attack and Combat Expertise removed**', 'Everyone gets Risky Strike and Defensive Stance as free options.', 'Items that boost or '
     'require Power Attack (amulet of quaking strikes) or Combat Expertise (hooked massacre) apply to Risky Strike or Defensive Stance.', 'Combat Errata, pg. 33'],
    ['**Exotic Weapon Proficiency removed**', 'One of the feats EitR removes from the game.', 'Items that grant or need Exotic Weapon Proficiency '
     '(crossbow of the crab) need a ruling, and [[wability:Training|training]] can\'t grant a removed feat.', 'Removed feats, pg. 31'],
    ['**Weapon group feats**', 'Weapon Focus, Weapon Specialization and Improved Critical cover a whole fighter weapon group.',
     'A [[wability:Transformative|transformative]] weapon matters less (your feats already cover the group). [[wability:Keen|Keen]] still doesn\'t '
     'stack with Improved Critical.', 'Feats, pg. 19-29'],
]

EITR_EXTRA = [
    ('Weapon Special Abilities: agile and dueling', 'Their Weapon Finesse wording needs a ruling (any weapon you may finesse)', 'Equipment Errata, pg. 35'),
    ('Weapon Special Abilities: training', 'Can\'t grant a removed feat; maneuver feats become Deft or Powerful Maneuvers', 'New feats'),
    ('Specific Weapons and Armor: shatterspike', 'Improved Sunder is part of Powerful Maneuvers', 'New feats'),
    ('Slot by Slot: monk and unarmed items', 'Improved Unarmed Strike requirements read as Unarmed Combatant', 'New feats'),
]


def back(g, ask):
    g.eitr_extra = EITR_EXTRA
    chapters.back_matter(
        g, FAQS, TRAPS, GAMBIT, EITR_INTRO, EITR_ROWS,
        'No community magic item guide was used.',
        'Every price table was computed from the Core Rulebook formulas and the base item costs in the reference files.')
