"""Oracle tome: all 26 oracle archetypes, rated, with what each replaces.

Replaced features are from each archetype's record in builder-ref (repl_f) and its text (dump in /tmp/ora/arch.txt). Where an archetype
forces revelations at set levels, those revelation picks are what it costs.
"""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 26 oracle archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('Most oracle archetypes swap the mystery\'s bonus spells or a few revelations for a fixed package, so they are cheap. The '
             '[[Dual-Cursed Oracle]] trades three bonus spells for two extra revelations and fortune and misfortune: the strongest trade. The '
             '[[Warsighted]] gives up four revelations for a fighter\'s feats on demand. The [[Spirit Guide]] and [[Ocean\'s Echo]] add a '
             'shaman\'s hexes or a bard\'s inspire courage. Seeker is a solid free pick for any caster.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature. Archetypes tied to one people or region are Ask Your '
        f'GM #{ask["regional"]}.', 'small')
    R = f'ask={ask["regional"]}'
    c.rated('archetype', f'''
5 | Dual-Cursed Oracle | Two curses (one never grows); two extra revelations, at 5th and 13th; misfortune (make a creature reroll a d20, immediate action) at 1st and fortune (reroll your own) at 5th, taken as revelations. Ill omen, oracle\'s burden and bestow curse in place of three bonus spells. No mystery class skills. | replaces=mystery class skills, bonus spells at 2nd, 4th and 6th
4 | Warsighted | Martial flexibility: a move action gives you a combat feat you don\'t have for 1 minute, 3 + 1/2 level times a day; two at once at 7th, three at 11th, faster at 15th. Battle, bones, nature or metal. | replaces=revelations at 1st, 7th, 11th and 15th
4 | Spirit Guide | A shaman\'s wandering spirit each day from 3rd: one hex, the spirit\'s spells known at 4th, its spirit ability at 7th and greater ability at 15th. All Knowledge skills. | replaces=mystery class skills, revelations at 3rd, 7th and 15th
4 | Seeker | Disable Device as a class skill and +1/2 level on it and on finding traps; +4 on concentration and against spell resistance at 3rd; metamagic on mystery spells costs one level less at 15th. | replaces=mystery class skills, revelations at 3rd and 15th; {f'ask={ask["pfs"]}'}
4 | Ocean\'s Echo | Merfolk. A bard\'s inspire courage at 1st, competence at 3rd and heroics at 15th (rounds equal to level + Cha). Sound burst, shout and song of discord as bonus spells. | replaces=revelations at 1st, 3rd and 15th, five bonus spells; {R}
4 | Divine Numerologist | Calculate the odds (Cha bonus on your next d20, a swift action) at 1st; program the divine algorithm (take a roll\'s average, later its maximum) at 7th. Late bonus spells: prying eyes, moment of prescience, foresight. | replaces=bonus spells at 10th to 18th, revelations at 1st and 7th, final revelation
3 | Psychic Searcher | An investigator\'s inspiration pool (Cha-based, free on Diplomacy, Knowledge and Sense Motive) at 2nd; investigator talents in place of revelations. Divination bonus spells. | replaces=mystery spell at 2nd, revelation at 3rd, six bonus spells
3 | Inerrant Voice | Vigilant protector at 3rd: an immediate-action abjuration on your ward when attacked; swap places with the ward at 11th. Shield other and augury as bonus spells. | replaces=revelation at 3rd, four bonus spells
3 | Purifier | One fewer spell a day per level and no free cure spells, but celestial armor (armor training) at 7th, channel against evil outsiders at 5th, see sin, and anti-evil bonus spells. | replaces=revelations at 3rd, 7th and 11th
3 | Elementalist Oracle | An elemental language at 1st, an elemental subtype at 11th, free Elemental Spell at 20th. Elemental body bonus spells. | replaces=bonus spells, revelations at 1st and 11th, final revelation
3 | Planar Oracle | Pick an Outer Plane: resistance 10 to its energy at 3rd (20 at 11th); plane shift and gate as bonus spells; become an outsider at 20th. | replaces=bonus spells, revelation at 3rd, final revelation
3 | Possessed Oracle | Haunted or tongues curse; two minds (+2 Will against enchantment, a reroll at 7th) at 1st. | replaces=revelation at 1st, seven bonus spells
3 | Reincarnated Oracle | Haunted or tongues curse; location memories and spirit memories as revelations. | replaces=two revelations, five bonus spells
3 | Seer | Natural divination at 1st and gift of prophecy at 3rd (augury, then divination, from a trance); scrying and foresight as bonus spells. | replaces=revelations at 1st and 3rd, bonus spells
3 | Stargazer | Guiding star at 1st and star chart at 7th, from heavens; faerie fire and glitterdust as bonus spells. | replaces=mystery class skills, revelations at 1st and 7th, five bonus spells
3 | Community Guardian | Good only. Spirit of community and renewing radiance as forced revelations; bless water, consecrate and hallow as bonus spells. | replaces=mystery class skills, two revelations, five bonus spells
3 | Cyclopean Seer | Haunted, hunger, powerless prophecy or tongues; divination bonus spells from any list; doomsaying, flash of insight and prescience as revelations. | replaces=mystery class skills, bonus spells, some revelations, final revelation
3 | Enlightened Philosopher | Lawful only. Mental acuity at 7th; owl\'s wisdom, discern lies and true seeing as bonus spells; a final revelation like heavens\'. | replaces=mystery class skills, revelation at 7th, bonus spells, final revelation
3 | Hidden Sultanate Prophet | Divining dance at 1st: a daily Perform (dance) check for a divination. Perception and Knowledge as class skills. | replaces=mystery class skills, revelation at 1st, five bonus spells; {R}
3 | Shigenjo | Neutral only. A ki pool at 7th (+1 DC, stronger curse, insight); quivering palm in place of a revelation at 15th. | replaces=Diplomacy, six bonus spells, revelations at 7th and 15th, final revelation; {R}
3 | Black-Blooded Oracle | The curse of black blood: positive energy harms you, –4 on Dex skills, cold resistance growing to immunity; black blood revelations. | replaces=oracle\'s curse
3 | Ancient Lorekeeper | Elf. A wizard spell known (one level higher) at 2nd and every even level, in place of mystery spells. | replaces=mystery class skills, mystery bonus spells; {R}
2 | Hermit | Reclusive curse; a mystery with Survival; recluse\'s stride; blindness/deafness, wall of force and maze as bonus spells. | replaces=some revelations, four bonus spells
2 | Pei Zin Practitioner | Healer\'s way (healing by touch, 1 + Cha a day) and master healing technique; herbalism. Hidden Far East. | replaces=mystery bits, revelations; {R}
2 | River Soul | Your power is bound to a river: the river bound curse, river revelations and a river final revelation. | replaces=mystery class skills, bonus spells, curse, final revelation; {R}
2 | Tree Soul | Bound to a tree: damage to it hurts you; no metal armor; transform wood and living steel dolls. | replaces=mystery class skills, bonus spells, curse, final revelation
''', extra='replaces', sort=True)
