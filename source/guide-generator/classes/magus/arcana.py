"""Magus tome: every magus arcana (class-options group magus-arcana), rated.

Each note was written from the arcana's own text in builder-ref. Lvl is the arcana's minimum level from its text (3 if it has none,
since a magus gets his first arcana at 3rd). Two stored minimums disagree with the text and follow the text here: Circle of Order
(the text says 9th; the data says 20) and Intuitive Protection (the text says 3rd; the data says 7). Pool Strike and Pool Ray carry a
stored minimum of 6, but their texts name 6th only as the first damage increase, so they are lvl 3 here.
"""
import re

SUFFIX = ('', ' (Su)', ' (Ex)', ' (Sp)')


def find_arcana(ref, name):
    """Arcana are stored as "Name (Su)", "Name (Ex)" or "Name (Sp)" (a few have no suffix)."""
    for s in SUFFIX:
        h = ref.find('option', name + s, group='magus-arcana')
        if h:
            return h
    return None


def find_hex(ref, name):
    """Witch hexes for the hexcrafter, stored as "Name (Su)" and the like in witch-hexes."""
    for s in SUFFIX:
        h = ref.find('option', name + s, group='witch-hexes')
        if h:
            return h
    return None


def arcana(g, ref, ask):
    n = len(ref.options('magus-arcana'))
    c = g.chapter('Magus Arcana', f'All {n} magus arcana, rated, with the level each one needs', key='arcana')
    c.bottom('Take [[Arcane Accuracy]] at 3rd: Int to hit for a swift action and one point, the best way to land spell combat. Then the '
             'arcana that add damage or keep you alive: [[Spell Shield]], [[Empowered Magic]], [[Hasted Assault]] at 9th, [[Critical Strike]] '
             'for a crit-fisher, and [[Quickened Magic]] at 15th. [[Close Range]] lets you spellstrike rays. Everything else is for a theme.')
    c.p('You get an arcana at 3rd, 6th, 9th, 12th, 15th and 18th (several archetypes trade some away). Arcana that change spells work only on '
        'magus spells unless they say otherwise, and you can take each one once unless its text says otherwise. Elf and halfling magi can take 1/6 '
        'of a new arcana as their favored class bonus. Lvl is the arcana\'s minimum magus level. Archetype-only arcana (hex arcana, spellblade '
        'arcana and the like) are rated with their archetype in [[ch:archetypes]].', 'small')
    c.rated('arcana', '''
5 | Arcane Accuracy | A swift action and 1 point: insight bonus equal to your Int bonus on all attack rolls until the end of your turn. Spell combat and spellstrike both take penalties; this cancels them and more. Take it at 3rd. | lvl=3
4 | Spell Shield | An immediate action and 1 point: shield bonus to AC equal to your Int bonus until the end of your next turn. You can't use a real shield, so nothing else fills that slot. | lvl=3
4 | Hasted Assault | A swift action and 1 point: haste on yourself for Int bonus rounds. Spell combat counts as a full attack for haste's extra attack (official FAQ). Frees your party from casting haste on you. | lvl=9
4 | Empowered Magic | Once a day, one spell empowered with no level or casting time increase. An empowered intensified shocking grasp is the classic nova. | lvl=6
4 | Quickened Magic | Once a day, one spell quickened with no level increase. Two spells in one round, or a buff and spell combat. | lvl=15
4 | Critical Strike | Once a day, when you crit with a melee weapon, cast a touch spell as a swift action and deliver it as a free touch attack. A crit-fisher's second spell in a round. | lvl=12
4 | Close Range | Deliver ranged touch spells as melee touch spells, so spellstrike carries rays ([[Scorching Ray]], [[Hellfire Ray]]). Only one ray of a multi-ray spell hits. Opens many more spells to spellstrike. | lvl=3
4 | Familiar | A familiar at your magus level as wizard level. Alertness or a skill bonus, and it can deliver touch spells. Bladebound magi can't take it. | lvl=3
3 | Maximized Magic | Once a day, one spell maximized with no level or casting time increase. | lvl=12
3 | Accurate Strike | A swift action and 2 points: all your melee weapon attacks this turn resolve as melee touch attacks. A full round of hits against heavily armored foes. Pricey but strong at 9th+. | lvl=9
3 | Prescient Attack | An immediate action and 1 point after a hit: the target is denied its Dex bonus against you until the end of your next turn. Sets up the [[Maximized Spellstrike]] feat. | lvl=6
3 | Prescient Defense | An immediate action and 1 point after a hit: Int bonus to AC and Reflex against that foe until your next turn. | lvl=9
3 | Pool Strike | A standard action and 1 point: a melee touch for 2d6 energy damage (more every three levels from 6th), and it works with spellstrike. A cheap damage spell that costs pool instead of a slot. | lvl=3
3 | Broad Study | Use spell combat and spellstrike with another casting class\'s spells. Only with a second casting class; the start of the multiclass gish. | lvl=6
3 | Spell Blending | Add one wizard spell of a magus level you can cast to your book as a magus spell (or two of a lower level). Take it more than once. Picks up spells the magus list lacks. | lvl=3
3 | Enduring Blade | 1 extra point: your arcane pool weapon bonus lasts 1 minute per level. One cast a fight becomes one cast a dungeon level. | lvl=6
3 | Ghost Blade | 1 extra point: add brilliant energy and ghost touch to the arcane pool list. Brilliant energy ignores armor and shield bonuses. | lvl=9
3 | Bane Blade | 1 extra point: add bane to your arcane pool weapon. | lvl=15
3 | Wand Wielder | Use a wand or staff in place of the spell in spell combat. Turns cheap wands of [[Shocking Grasp]] or [[Frigid Touch]] into slots. | lvl=3
3 | Arcane Redoubt | A swift action and 1 point: your shield bonus also counts against touch attacks. Only for a magus with a shield (the Skirnir). | lvl=3
3 | Arcane Redoubt, Greater | Shield bonus also on Reflex saves, and evasion (2 points) or improved evasion (4 points) as an immediate action. Needs arcane redoubt. | lvl=12
3 | Dispelling Strike | A swift action and points: your next hit within a minute casts a targeted dispel magic on the target, up to a spell level equal to the points spent. | lvl=9
3 | Reflection | An immediate action: spend points to turn a spell back at its caster, as spell turning, if its level is no higher than the points spent; otherwise the points give a save bonus. | lvl=15
3 | Lingering Pain | An immediate action and 1 point after a hit: the damage counts as continuous for the target\'s concentration checks until your next turn. Ruins an enemy caster\'s next round. | lvl=3
3 | Flamboyant Arcana | The swashbuckler\'s derring-do and opportune parry and riposte deeds, paid from your arcane pool. Needed for arcane deed. | lvl=3
3 | Arcane Deed | One more swashbuckler deed paid from the pool. Take it more than once. Needs flamboyant arcana. | lvl=3
3 | Maneuver Mastery | Use your magus level as BAB for one combat maneuver. For a trip or disarm magus. | lvl=3
3 | Natural Spell Combat | Use spell combat with a natural attack (+2 on concentration). A bite works alongside a weapon. For races or forms with natural attacks. | lvl=3
3 | Disruptive | The Disruptive feat without its 6th-level fighter prerequisite. Casters near you have a harder time casting defensively. | lvl=6
3 | Spellbreaker | The Spellbreaker feat without its prerequisites: foes who fail to cast defensively next to you provoke. | lvl=9
3 | Reach Magic | Once a day, one spell with Reach Spell at no level or casting time increase. A touch spell delivered from close range. | lvl=3
3 | Throwing Magus | 1 extra point adds returning and throwing to your pool weapon; a thrown hit refunds a point (up to Int a day). For a thrown-weapon magus. | lvl=3
2 | Silent Magic | Once a day, one spell silent at no cost. Handy in a silence field. | lvl=3
2 | Still Magic | Once a day, one spell stilled at no cost. Casting while grappled or in heavy armor. | lvl=3
2 | Concentrate | Once a day, reroll a concentration check with +4. | lvl=3
2 | Pool Strike, Thunderous | 1 extra point: pool strike deals sonic damage and deafens one target for a round (save). Needs pool strike. | lvl=6
2 | Pool Strike, Clinging | 1 extra point: half the pool strike damage again next round. Needs pool strike. | lvl=9
2 | Pool Strike, Arcing | 1 extra point: pool strike arcs to Int-modifier foes within 15 ft. by ranged touch. Needs pool strike. | lvl=12
2 | Devoted Blade | 1 extra point: add anarchic, axiomatic, holy or unholy (your own alignment) to the arcane pool list. | lvl=12
2 | Arcane Edge | An immediate action and 1 point after a slashing or piercing hit: bleed equal to your Int modifier. | lvl=9
2 | Vision-Clouding Strike | A swift action and points: the next creature you hit treats you as in dim light for a few rounds (Will negates). | lvl=9
2 | Pool Ray | A standard action and 1 point: your next ranged attack deals 1d6 energy damage more (rising every three levels). Works with ranged spellstrike. | lvl=3
2 | Reach Spellstrike | Deliver touch spells with ranged spellstrike out to close range. Needs ranged spellstrike (the Myrmidarch). | lvl=9
2 | Distant Spellstrike | Spells delivered by a ranged weapon attack reach the weapon\'s maximum range. Needs ranged spellstrike. | lvl=12
2 | Wand Mastery | Your wand spells use your Int for their DC. | lvl=3
2 | Rod Mastery | Your rod spells use your Int for their DC. | lvl=3
2 | Rod Wielder | Int bonus on caster level checks against spell resistance with spells from a rod or a spellstrike through a rod. | lvl=3
2 | Scroll Mastery | 1 point: a scroll spell uses your Int for its DC. | lvl=6
2 | Ki Arcana | Spend arcane pool and ki pool points interchangeably. Needs levels in a ki class. | lvl=6
2 | Arcane Cloak | 1 point: Int bonus on Stealth and on Bluff to create a diversion for a minute. | lvl=3
2 | Spell-Scars | Scar tattoos used like scrolls, and you prepare from them without your spellbook (18 spell levels of room). Insurance against losing the book. | lvl=3
2 | Intuitive Protection | An immediate action and 1 point after you identify an enemy\'s summoning: protection from evil (or chaos, good, law) on yourself, magic circle at 7th. | lvl=3
2 | Planar Hunter | 1 or 2 extra points: add planar or phase locking to your pool weapon. For a planar campaign. | lvl=9
2 | Spell Trickery | Once a day, after a successful dirty trick, cast an illusion or enchantment of a standard action or less as a swift action. | lvl=12
2 | Book-Bound | With your spellbook in your off hand, +4 on a concentration check, three times a day. Holding the book takes your free hand for spell combat. | lvl=3
2 | Arcane Dealer | Deadly Dealer as a bonus feat, and your pool enhances a whole deck of cards as ammunition. For a card-throwing magus. | lvl=6
1 | Divinatory Strike | On a melee crit, you learn about the target as if you rolled a natural 20 to identify it. | lvl=3
1 | Arcane Scent | 1 point: scent for spellcasters only, for hours, and a Spellcraft check to learn their best spell level. | lvl=3
1 | Circle of Order | A swift action and 1 point: dodge AC equal to half your level against chaotic attacks and chaotic outsiders. Narrow. | lvl=9
1 | Dark Shifter | A move action and 1 point: move an ongoing darkness effect to a new target. | lvl=6
1 | Aquatic Agility | An immediate action and 1 point: water breathing, and you ignore rough water and underwater penalties for a round a level. For a sea campaign. | lvl=6
1 | Tabris\'s Step | A swift action and 1 point: water walk for 10 minutes a level (2 points: on many allies). | lvl=6
1 | Rakshasa\'s Fortune | Draw a Hidden Tarot card when you polymorph yourself: longer duration and extra form abilities on a match, a worse form on an opposite match. | lvl=9
1 | Ranger Trap | One ranger trap. A ranger trap without the trapper\'s uses or the ranger\'s other features. | lvl=10
''', sort=True)
    c.h('Arcana by build')
    c.table(['Build', '3rd', '6th', '9th', '12th', '15th', '18th'], [
        ['Crit-fisher (keen scimitar)', 'Arcane Accuracy', 'Empowered Magic', 'Hasted Assault', 'Critical Strike', 'Quickened Magic', 'Spell Shield'],
        ['Strength blade', 'Arcane Accuracy', 'Spell Shield', 'Hasted Assault', 'Maximized Magic', 'Quickened Magic', 'Accurate Strike'],
        ['Ray magus', 'Close Range', 'Arcane Accuracy', 'Hasted Assault', 'Empowered Magic', 'Quickened Magic', 'Maximized Magic'],
        ['Defender (Skirnir)', 'Arcane Redoubt', 'Arcane Accuracy', 'Prescient Defense', 'Arcane Redoubt, Greater', 'Reflection', 'Quickened Magic'],
        ['Archer (eldritch archer)', 'Arcane Accuracy', 'Empowered Magic', 'Hasted Assault', 'Maximized Magic', 'Quickened Magic', 'Spell Shield'],
    ], [0.22, 0.13, 0.13, 0.13, 0.13, 0.13, 0.13], title='Default arcana picks')
    c.p('The myrmidarch trades the 6th, 12th and 18th arcana for weapon training, the kensai the 9th for critical perfection, and the bladebound '
        'and several others the 3rd. Shift the picks down a row when an archetype takes a slot.', 'small')
