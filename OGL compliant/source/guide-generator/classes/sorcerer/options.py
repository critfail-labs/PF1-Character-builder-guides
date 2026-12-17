"""Sorcerer tome: all 13 sorcerer archetypes, rated. Summaries were written from each archetype's text in builder-ref."""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 13 sorcerer archetypes, rated, with what each one gives up', key='archetypes')
    c.bottom('Most sorcerers take no archetype: the bloodline already gives the class its theme. Three change the class in ways worth building around: '
             '[[Crossblooded]] (two arcanas for fewer spells known), [[Wildblooded]] (a mutated bloodline, such as Int or Wis casting or an animal '
             'companion) and [[Eldritch Scrapper]] (martial flexibility for a melee sorcerer). The [[Seeker]] is a free upgrade if your table allows '
             'MathFinder Society options.')
    c.p('The Replaces column comes from the reference files. Two archetypes can be combined only if they do not replace or change the same class '
        'feature. Crossblooded and Wildblooded both change the bloodline itself.', 'small')
    c.rated('archetype', f'''
4 | Crossblooded | Two bloodlines: both arcanas, both class skills, either bloodline's bonus spells and feats, and one of the two powers at each power level. Costs one spell known at every level (cantrips too) and –2 on Will saves. Strong when the arcanas stack on the same spells (see [[ch:bloodlines]]). | replaces=bloodline (altered)
4 | Wildblooded | A mutated bloodline: keep the parent's skill, spells and feats, but take the mutation's arcana and one or two new powers. No other cost. The Sage, Empyreal and Sylvan mutations are build-defining. | replaces=bloodline arcana and some powers
4 | Seeker | +1/2 level on Disable Device and to find traps (and disarm magic traps) in place of Eschew Materials, +4 on concentration and spell resistance checks for bloodline spells at 3rd, and metamagic on bloodline spells costs one level less at 15th. Replaces the 3rd and 15th-level powers. MathFinder Society Field Guide. | replaces=Eschew Materials, 3rd and 15th-level powers; ask={ask["pfs"]}
3 | Eldritch Scrapper | Brawler's martial flexibility (gain a combat feat for a minute, a move action; two at 9th, three at 15th), with Arcane Strike and Combat Casting counted as combat feats. Claw powers can be taken at 3rd. For a melee sorcerer. | replaces=1st, 9th and 15th-level powers
3 | Tattooed Sorcerer | A familiar that lives as a tattoo, Hidden Frontier Tattoo free (+1 caster level in one school), bloodline spells always enhanced by it, and spell tattoos for allies from 7th. A good trade for a caster. | replaces=1st and 9th-level powers, Eschew Materials, 7th-level feat
3 | Nine-Tailed Heir | Kitsune only. Magical Tail as a bonus feat at 3rd and every 4 levels (more spell-like abilities from your tails) in place of all bloodline spells. Costs nine spells known. | replaces=bloodline spells; ask={ask["races"]}
3 | Mongrel Mage | Pick a different ordinary bloodline each day and activate its powers for a few rounds from a small pool; from 7th, gain that bloodline's spells for the day. Versatile but always weaker than a true bloodline. | replaces=bloodline feats (and changes the bloodline)
3 | Umbral Scion | Shadow bloodline only, one fewer spell per day of each level. A darkness veil, +1 to +4 caster level and +1 to +2 DC on shadow and darkness spells in dim light. | replaces=shadowstrike, 7th and 13th-level feats
2 | Dragon Drinker | Draconic only. Drink dragon blood for small caster level, healing and save bonuses; bleed damage to dragons. Needs a supply of dragon's blood from your GM. | replaces=arcana, claws, bloodline feats
2 | Wishcrafter | Cast through the wishes of others for +1 caster level (never on yourself); extra spells known usable only that way; twisted wishes at 13th. Hard to use well in combat. Efreeti heritage. | replaces=arcana, bloodline spells and feats
2 | Stone Warder | Deep Earth, copper Draconic, earth Elemental, Orc or Shaitan only. +1 caster level or more in hills, mountains or underground, and runes that store spells as traps, but you can't cast air, cold, electricity, fire or water spells. | replaces=Eschew Materials, 3rd-level bloodline spell, 7th-level feat
2 | Hidden False God Priest | A false priest: Use Magic Device bonuses for divine items, False Focus, [[Aid]] and [[Remove Disease]] as bloodline spells, and power divine items with your slots at 9th. | replaces=Eschew Materials, two bloodline spells, 9th-level power
1 | Sorcerer of Sleep | Built around the drug pesh: Hidden Name 92 free and a pesh touch. Loses the arcana. | replaces=arcana, Eschew Materials, 1st-level power
''', extra='replaces', sort=True)
