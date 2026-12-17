"""Shaman tome: every shaman archetype, rated. Summaries were written from each archetype's full text in builder-ref (text/archetypes.json).
The count is printed from the data (ref.archetypes('shaman')). Where the parsed 'repl' field is messy, replaces= is written by hand.
"""


def archetypes(g, ref, ask):
    n = len(ref.archetypes('shaman'))
    c = g.chapter('Archetypes', f'All {n} shaman archetypes, rated, with what each one gives up', key='archetypes')
    c.bottom('Most shaman archetypes trade spirit magic or a few hexes for a theme. The best are the [[Overseer]] (enchantment spirit magic and '
             'single-target mind spells delivered through your spirit animal at +2 caster level), the [[Unsworn Shaman]] (two wandering spirits and a '
             'daily choice of hexes, including witch hexes) and the [[Witch Doctor]] (channel energy and counterspelling for three hexes). The '
             'shaman with no archetype is never wrong.')
    c.p('The Replaces line is from the reference files, written out by hand where the parsed list was unclear. Two archetypes can be combined only '
        'if they don\'t replace or change the same class feature.', 'small')
    c.rated('archetype', f'''
4 | Overseer | Spirit magic list becomes charm person, hideous laughter, hold person, crushing despair, feeblemind, mass suggestion, power word blind, irresistible dance, dominate monster. From 3rd, single-target mind-affecting spells can be delivered through your spirit animal as a touch at +2 caster level. Keeps your spirit's hexes and abilities. The enchanter's archetype. |
4 | Unsworn Shaman | No main spirit: each morning pick minor spirits that give you shaman or witch hexes (not major or grand), one at 1st, two at 4th and one more every 4 levels; by official FAQ these are its only hexes. Wandering spirit at 2nd and a second one at 6th (greater at 10th and 14th, true at 18th and 20th). Spirit magic from 2nd. With no main spirit there is no manifestation and no fixed spirit hex list, but almost everything changes daily. | replaces=replaces spirit and wandering hex, changes hex, spirit animal, wandering spirit and spirit magic; ask={ask["witchhex"]}
4 | Witch Doctor | Not evil. Channel energy at shaman level –3, 3 + Cha a day, from 4th; trade a 3rd-level or higher spirit magic slot for dispel magic or remove curse on allies at 8th; counterspell with a hex at 10th. Costs the hexes at 4th, 8th, 10th and 12th. |
3 | Visionary | Diviner's Delving at 4th, read a creature's bloodline, domain or hexes, divination spirit magic (see invisibility, clairvoyance, prying eyes, moment of prescience, foresight), 90% augury and divination and a 1-minute scrying at 6th. The wandering spirit is delayed to 12th. |
3 | Spirit Warden | Undead-hunting spirit magic (command undead, halt undead, death ward, undeath to death, foresight), channel positive energy against undead (3 + Cha a day) at 2nd, +4 against death effects at 10th. Intimidate as a class skill. |
3 | Serendipity Shaman | Needs a racial luck trait or Defiant Luck. Luck domain spells become your spirit magic; extra hexes: channel luck (8th), tweak the odds (+1 to a die roll, level times a day), an oracle's fortune revelation, and a –2 misfortune against your spells. | ask={ask["races"]}
3 | Benefactor | No curse spells or curse hexes. Adds boon reservoir (a pool for +2 insight on saves, shared with allies), expanded boon (attacks, checks or skills) and suppress curse to your hex list. A support shaman who never curses. |
3 | Animist | Animist spirit magic (speak with animals, malfunction, dream, control construct, trap the soul), wrangle condition (remove conditions with Diplomacy, no roll for minor ones from 5th), exorcism at 8th, magic jar through your spirit animal at 10th, ghost touch at 12th, etherealness at 18th. Loses five hexes and the manifestation. |
3 | Crystal Tender | A crystal spirit animal (+2 natural armor, 750 gp a level to replace), DR 1/adamantine to 5 for you and it in place of the wandering spirit ability, shared ioun stones at 8th, iron body once a day at 20th. |
3 | Grasping Vine | A plant spirit animal, plant spirit magic (entangle, thorny entanglement, command plants, wall of thorns, animate plants, shambler), speak with plants and plant suggestion at 2nd, plant shape at 8th. |
3 | Possessed Shaman | Two skills (one ability) at ranks equal to your level using Wis, a reroll against charm and compulsion at 2nd, and a daily skill at 6th. Loses spirit magic: a big cost. |
2 | Name-Keeper | MathFinder Society. A wayfinder replaces the spirit animal (as a bonded object), keeper spirit magic, and a daily bond with a fallen MathFinder (skills, a second spirit's spells or martial weapons and an extra attack at 12th) in place of the wandering spirit. | ask={ask["pfs"]}
2 | Speaker for the Past | No spirit animal (you prepare without it), the ancestor and time mystery spells added to your list, and oracle revelations at 4th, 6th, 12th, 14th and 20th in place of wandering spirit and hexes. |
2 | Draconic Shaman | A drake companion in place of a spirit animal, no main spirit, hexes only from the general list (no Witch Hex), and no spirit magic until 4th. Loses the hexes at 4th and 10th. | replaces=replaces spirit, spirit animal and the hexes at 4th and 10th, changes spirit magic
2 | Primal Warden | Spirit magic casts a random shaman spell one level higher (rerolls from 8th); primal blessing and greater primal blessing hexes at 4th and 12th; no chant, evil eye, misfortune or witch hexes. Random and hard to plan. | replaces=replaces the hexes at 4th, 8th and 12th and the spirit animal's spirit bonus, changes spirit magic and hexes
2 | True Silvered Throne | Esoteric Order of the Palatine Eye. An occult grimoire replaces the spirit animal, Ritual Hex free, a golden scarab construct at 4th, and a 1-hour wandering ritual in place of the wandering spirit. | ask={ask["pfs"]}
2 | Deep Shaman | Waves spirit only: an aquatic spirit animal, underwater hexes and spirit abilities, and brine dragon form in place of elemental form. For an underwater campaign. |
''', extra='replaces', sort=True)
    c.callout('tip', 'Archetypes that change the spirit animal',
              'The Name-Keeper (wayfinder), True Silvered Throne (grimoire) and Speaker for the Past (nothing) remove the spirit animal, and with it '
              'the risk of losing your spells when it dies. The Draconic Shaman trades it for a drake companion, and the Crystal Tender and Grasping '
              'Vine change its creature type.')
