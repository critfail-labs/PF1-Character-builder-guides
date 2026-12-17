"""MathFinder 1e Magic Item Guide v1.0: how magic items work, what they cost, and which ones are worth the gold.

Not a class guide. Part I rates and explains; Part II (catalogue.py) lists every item in builder-ref. It follows the order a player meets magic items in: slots and activation, wealth by level and a shopping plan,
then how to build and price a magic weapon and magic armor step by step (enhancement, special abilities, special materials),
specific weapons and armor, every body slot, slotless items, potions, scrolls, wands, rods and staves, and crafting with the
custom pricing table. Every price table is computed in data.py from the Core Rulebook formulas and the base item costs in builder-ref,
and every rated name and link is checked against builder-ref by the build.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import basics, weapons, armor, materials, slots, consumables, crafting, catalogue, back
from .data import LOOKUP  # noqa: F401  (read by build_guide.py: the rated kinds of this guide)


def build(ref):
    g = Guide(
        cls='Adventurer', title='Magic Item Guide', plural='adventurers', noun='guide',
        tagline='magic weapons, armor, materials, every item slot, and what it all costs in MathFinder 1st Edition',
        version='1.4', date='December 2026',
        previous_version='MathFinder 1e Magic Item Guide v1.3.pdf (v1.4 corrects: the poison catalogue now shows each poison\'s secondary effect '
                         '(43 had only the initial effect), the full effect of hazemind poisons, and drops 9 duplicate Core Rulebook rows (7 priced N/A) of poisons '
                         'Ultimate Equipment reprints with a price; the staff intro says only caster level is "if higher" (ability score and feats always apply); the '
                         'items-as-spells FAQ covers staves; Gambit rows: the firearm tenth leaves masterwork and ammunition to the GM, two traits or three '
                         'with a drawback; the oathbow\'s 7-day limit; bracers of falcon\'s aim give 19-20/x3 to bows and crossbows; silver prices by '
                         'light/one-handed/two-handed; a few catalogue summaries that began mid-thought ("These attacks...") now start where the item\'s '
                         'effect is named, and three elixir-only fleshcrafts show their elixir price instead of "gp". v1.3 corrected dimension door, lesser restoration, potion identification, slot count, belt of physical might, '
                         'jingasa, angelskin, the EitR list and Part II filing; v1.2 fit How to Use on one page; v1.1 added Part II)',
        file_stem='MathFinder 1e Magic Item Guide',
        classes=[],
        covers=['How magic items work: slots, activation, identifying, buying and selling', 'Wealth by level and a shopping plan from 3rd to 20th',
                'Making a magic weapon: enhancement, special abilities, gold cost', 'Every weapon special ability, rated and priced',
                'Making magic armor and shields, and every armor ability', 'Special materials and what they add to the price',
                'Specific weapons and armor', 'Slot by slot: the items worth buying', 'Slotless items and ioun stones',
                'Potions, scrolls, wands, rods and staves', 'Crafting and pricing custom items',
                'The complete catalogue: every magic item, alchemical item, poison and drug, A to Z by type and slot',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        cover_motif='sword', lvl_label='Lvl', package='magicitems', has_samples=False,
        cover_topics='Weapons · Armor · Enhancement · Special abilities · Materials · Slots · Wands · Staves · Crafting · Prices',
        community_note='',
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Every price, formula and table in this guide', 'Enhancement bonuses and the +5 / +10 limits',
                            'Special materials and damage reduction', 'Every item, ability and rating not listed below',
                            'Crafting rules and the item creation feats (EitR keeps them, with the same caster levels)',
                            'Arcane Strike, Weapon Focus and the other feats items refer to that EitR keeps'],
    )
    g._ref = ref
    chapters.contents(g)
    ask = {}
    ask['availability'] = g.ask_gm('What you can buy',
        'Buying any item at its listed price assumes a settlement and a GM that sell it. The Core Rulebook limits what a settlement sells '
        '(Table 15-1, in Magic Item Basics). Ask what is for sale before you plan a build around an item, and whether crafting is allowed.')
    ask['crafting'] = g.ask_gm('Crafting time and downtime',
        'Crafting takes 8 hours per 1,000 gp of base price, and half speed while adventuring. Agree how much downtime the campaign gives, '
        'whether a crafter may craft for the whole party, and whether crafted items really cost half price at your table.')
    ask['custom'] = g.ask_gm('Custom magic items',
        'Table 15-29 is a guideline for the GM, not a shopping list: a custom item, or an extra ability added to a slotted item, needs the GM\'s '
        'approval and is compared against published items first. Agree before you plan around one.')
    ask['training'] = g.ask_gm('The training weapon ability',
        'Training grants one combat feat while the weapon is wielded. Which feats count (style feats, feats that are themselves prerequisites, '
        'feats with daily uses) and whether a second training weapon can be swapped in mid-fight vary between tables.')
    ask['finesse'] = g.ask_gm('Agile and dueling without Weapon Finesse',
        'Both abilities refer to the Weapon Finesse feat. Under The Elephant in the Room that feat no longer exists (anyone may finesse light and '
        'agile weapons), so agree whether "a weapon you could use with Weapon Finesse" means "a weapon you may finesse".')
    ask['featnames'] = g.ask_gm('Items that name a removed feat',
        'Some items (shatterspike, cloak of disarming, sash of flowing water) grant or require a feat that The Elephant in the Room removes or merges. Agree which '
        'new feat each one means (usually Powerful Maneuvers, Deft Maneuvers or Unarmed Combatant).')
    ask['abp'] = g.ask_gm('Automatic Bonus Progression',
        'If your table uses Automatic Bonus Progression (MathFinder Unchained), the big six items are replaced by level-based bonuses and '
        'wealth is halved: skip the shopping plan and spend on abilities, utility items and consumables.')
    ask['eitr'] = g.ask_gm('The Elephant in the Room',
        'EitR is a third-party rework of the feat tree, used at the Gambit table. It changes no item, but some items name feats it removes. '
        'Confirm whether your table uses it.')
    basics.how_to_use(g, ask)
    basics.basics(g, ask)
    basics.wealth(g, ask)
    weapons.creating(g, ref, ask)
    weapons.ability_chapter(g, ref, ask)
    armor.creating(g, ref, ask)
    armor.ability_chapter(g, ref, ask)
    materials.materials(g, ref, ask)
    slots.specific(g, ref, ask)
    slots.slots(g, ref, ask)
    slots.slotless(g, ref, ask)
    consumables.consumables(g, ref, ask)
    consumables.rods_staves(g, ref, ask)
    crafting.crafting(g, ref, ask)
    crafting.strange(g, ref, ask)
    catalogue.catalogue(g, ref, ask)       # Part II: every item in the reference files
    back.back(g, ask)
    return g
