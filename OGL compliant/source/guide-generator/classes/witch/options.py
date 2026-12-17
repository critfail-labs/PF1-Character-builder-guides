"""Witch tome: every witch archetype, rated. Summaries were written from each archetype's full text in builder-ref (text/archetypes.json).
The count is printed from the data (ref.archetypes('witch')). replaces= is written by hand for every row, because the parsed 'repl' field
is often cut or garbled (Gingerbread Witch, Hagbound and Havocker carry fragments).
"""


def archetypes(g, ref, ask):
    n = len(ref.archetypes('witch'))
    c = g.chapter('Archetypes', f'All {n} witch archetypes, rated, with what each one gives up', key='archetypes')
    c.bottom('Most witch archetypes trade a few hexes or the familiar for a theme. The strongest are the [[Hex Channeler]] (channel energy for one '
             'hex), the [[Ley Line Guardian]] (sorcerer casting and a caster level boost), the [[Scarred Witch Doctor]] (+2 effective Int for '
             'spells and hexes, no familiar to lose) and the [[Winter Witch]] (cold DCs and the [[prestige:Winter Witch|Winter Witch]] prestige class). The witch with no '
             'archetype is never wrong: hexes are the class\'s best feature, so count what you lose.')
    c.p('The Replaces line is written from each archetype\'s text. Two archetypes combine only if they don\'t replace or change the same class '
        'feature (and each numbered hex counts separately).', 'small')
    c.rated('archetype', f'''
4 | Hex Channeler | Channel positive or negative energy (by alignment) 3 + Cha times a day from you or your familiar, 1d6; trade any later hex (not Extra Hex picks) for +1d6. Uses witch level as cleric level for channel feats. | replaces=the hex at 2nd
4 | Ley Line Guardian | Spontaneous casting with sorcerer spells known and slots; patron spells added to spells known. Conduit surge: +1d4–1 caster level (1d4 at 8th) as a swift action, 3 + Cha a day, Fort or staggered. | replaces=familiar and the hexes at 1st and 8th, changes spellcasting
4 | Scarred Witch Doctor | Int counts 2 higher for spell level, slots, DCs and hex effects. A fetish mask stores spells (+2 Heal and Intimidate worn), crafted like a wondrous item from 5th. Scarshield: natural armor +1/2 level for minutes a day. | replaces=familiar and the hex at 1st
4 | Winter Witch | +1 DC on cold spells; no fire spells at all. Cold resistance 5 at 4th, 10 at 9th, immunity at 14th. A cold-native familiar and limited patrons. Adds ray of frost. Two winter hexes (frostfoot, frozen caress). The entry to the Winter Witch prestige class. | replaces=the hex at 4th, changes familiar choice and patron
3 | Herb Witch | Profession (herbalist) in place of Craft (alchemy) with +1/2 level; 3 + Int remedies a day that suppress a poison or disease or remove blinded, deafened, fatigued, nauseated, sickened or staggered (end it outright at 10th on a check beaten by 10). Must take cauldron at 2nd; limited patrons. | replaces=the hexes at 1st and 10th, changes patron and the hex at 2nd
3 | Hedge Witch | Lose any prepared spell to cast a cure spell of that level or lower; take a poison or disease save for another creature. Usually a healing patron. | replaces=the hexes at 4th and 8th
3 | Gravewalker | Command undead and animate dead as patron spells, a 20-ft. desecrating aura (to 70 ft.), bonethrall (control undead by hex DC, 1 HD a caster level) at 1st and possess undead at 8th. A skin poppet holds your spells. | replaces=familiar, patron spells at 4th, 6th, 12th, 14th and 16th, the hexes at 1st, 4th and 8th
3 | Dreamweaver | Changeling. +1 DC on mind spells against targets asleep from your slumber or spells, modify memory on them at 6th, magic jar into them at 10th. Its own spell list. | replaces=the hexes at 2nd, 6th and 10th, some patron spells
3 | Beast-Bonded | Your familiar can take your feats; it counts one level higher at 4th; beast shape II into its kind at 8th; at 10th your souls share one body when either would die. | replaces=the hexes at 4th and 8th, the major hex at 10th
3 | Invoker | Invoke patron as a swift action: a hunter's animal focus of patron facets (+2 to +6 Str, Dex or Con, +1 to +3 hex and patron DCs, and more), minutes equal to your level; two facets at 10th. | replaces=the hexes at 1st, 8th and 16th
3 | Seducer | Cha replaces Int for every witch feature. Charm hex at 1st with +1 to +3 DC; seducer's kiss (staggered, then stunned at 10th) at 6th; a healing garden at 8th. Limited patrons. | replaces=the hexes at 6th and 8th, changes the hex at 1st
3 | Mountain Witch | Shaman stone spirit hexes as witch hexes (Int-based); stone patron spells (stoneskin, wall of stone, statue); wild empathy with mountain animals. | replaces=the hex at 2nd, some patron spells
3 | Coral Witch | Shaman waves spirit hexes as witch hexes; a coral familiar (vermin, amphibious, mind-immune, healed free near a reef; no improved familiar); +level CMD against moves when you stand still. | replaces=the hex at 8th, changes familiar
3 | Jinx Witch | Tengu. Eat a spell you save against for +1 or +2 caster level on your next spell; at 6th that spell may not use a slot; at 10th cast the eaten spell. | replaces=the hexes at 2nd and 6th, the major hex at 10th
3 | Season Witch | Pick a season as your patron: +1 DC with one energy type and a free hex at 1st (charm or disguise, fortune or misfortune, blight or slumber, healing or ward). Keeps every hex. | replaces=nothing, changes patron and the hex at 1st
3 | Veneficus Witch | Alchemist poison discoveries as hexes; imbue a single-target hex with a held poison (–2 DC on both, –1 at 10th). | replaces=the hexes at 2nd and 10th
3 | Bonded Witch | Written for half-elves. A bonded item holds spells and casts one item spell a day (wand: magic missile up to empowered maximized fireball). | replaces=familiar
3 | White-Haired Witch | A primary hair attack (1d4 + Int, reach 5 ft. growing to 30 ft.) that grapples free with Int, then constrict, trip, pull and strangle. Rogue talents in place of major and grand hexes. By official FAQ, Str still adds to its attack roll. | replaces=all hexes, major hexes and grand hexes
3 | Havocker | A kineticist element and kinetic blast at witch level; infusions every 4 levels, paid by sacrificing a prepared spell (no burn). | replaces=patron spells, the hex at 1st, all later hexes, major and grand hexes, changes familiar
3 | Pact Witch | A planar pact replaces the patron: protection from an alignment, planar allies, banishment, plane shift and gate. Your familiar becomes an outsider of your plane at 6th. | replaces=patron and the hex at 6th, changes familiar
3 | Ashiftah | Hidden Desert Satrapy. A veil holds spells and delivers touch spells 20 ft. Ghostwalk: after a hex, a move action vanishes you (invisible) and lets you 5-ft. step. Fog of war at 6th stretches hex range in a 20-ft. mist. | replaces=familiar and the hexes at 2nd and 6th; ask={ask["regional"]}
3 | Synergist | Meld with your familiar: darkvision, then its beast shape I to IV abilities, flight and natural attacks while melded (it can't be harmed then). | replaces=the hexes at 1st, 8th and 14th
3 | Hidden Wizard Nation Spellspy | Nondetection as a 4th-level spell; cast divinations through your familiar; store false divination results to fool scryers. | replaces=the hex at 4th, changes deliver touch spells
3 | Witch-Watcher | One fewer spell a level; a daily covenant ally gets temporary hit points, deflection or resistance, spell suppression or spell resistance, 1/2 level times a day. Keeps every hex. | replaces=nothing, changes spellcasting
2 | Cartomancer | A Hidden Tarot deck holds spells; Deadly Dealer at 2nd (with Arcane Strike for it); deliver touch spells with thrown cards. Harrowing curse and soothsayer hexes. | replaces=familiar and the hex at 2nd
2 | Gingerbread Witch | Cauldron and child-scent at 1st and cook people at 10th; a gingerbread construct familiar (no master bonus); candy goodberries; shadow conjuration at 8th; swallow foes at 12th; feast of ashes at 16th. | replaces=the hexes at 1st, 4th, 8th, 10th, 12th and 16th, changes familiar
2 | Demon-Sworn | Demonic patron spells; every hex adds 1d4 nonlethal (2d4 major, 4d4 grand) and 4s hurt you; a quasit familiar at 6th that can't be replaced without a negative level. | replaces=the hex at 6th, some patron spells, changes hexes
2 | Dimensional Occultist | Dimensions patron (blink, dimensional anchor, planar bindings, gate); slow-cast +1 caster level; contact other plane weekly at 8th; teleport waypoints at 12th. | replaces=the hexes at 2nd, 8th and 12th, changes patron
2 | Flood Walker | Evil. Breath-holding aura, water walk at 6th, death knell when creatures drown near you at 10th. | replaces=the hexes at 1st, 6th and 10th, some patron spells
2 | Hag of Hidden Hag Goddess | For women, by its text; limited patrons. +2 DC on fear spells 1/2 level a day; dismiss a mind effect to waste an ally's buff at 8th; a night hag ally at 12th. | replaces=the hexes at 2nd, 8th and 12th, some patron spells; ask={ask["deity"]}
2 | Hagbound | First level must be witch; you can't multiclass. Claws, +2 to +6 Str, disguise self then alter self at will, bestow curse at will (24 hours) at 10th, a true hag at 20th. | replaces=the hexes at 1st, 2nd, 4th, 8th, 10th, 12th, 14th and 20th
2 | Medium | Ectoplasmic Spell free and free uses of it; borrow an undead's Knowledge checks at 6th; incorporeal at 20th. Limited patrons. | replaces=the hexes at 2nd, 6th and 20th
2 | Bouda | Evil. A fetish holds spells and delivers ranged touch spells; bouda's eye (a stronger evil eye) at 1st; hyena shape at 10th. | replaces=familiar and the major hex at 10th
2 | Alley Witch | A crowd patron of urban spells; +2 to +10 on initiative and city skills in your chosen city; seal a hex into a token at 6th. | replaces=patron, the hexes at 1st and 6th, changes class skills and familiar
2 | Mirror Witch | A mirror replaces the familiar: +2 Diplomacy, omens, augury, clairvoyance and scrying through it. Can't use familiar-only hexes such as blight. | replaces=familiar
2 | Putrefactor | Chaotic, limited patrons. Your familiar lives inside you with a swarm: swarm damage to attackers, fortification, vomit a swarm at 6th. | replaces=the hexes at 1st, 2nd, 4th, 6th, 10th and 16th
2 | Rhetorician | Its own enchantment list (lesser confusion, glibness, modify memory, weird) and counterargument with Diplomacy. | replaces=patron spells and the hex at 1st
2 | Sea Witch | Sea patron spells (water breathing, control water, cloudkill, tsunami), know direction at will near water, wild empathy with sea creatures. | replaces=the hex at 1st, some patron spells
2 | Tatterdemalion | Bolas, nets, whips; prehensile clothing; moth-eaten, web-like lace, sewn-shut eyes or mouth at 12th, a teleporting unravel at 16th. | replaces=the hexes at 1st, 4th, 8th, 12th and 16th, changes cantrips
2 | Vellemancer | Not evil. Implant beneficial hexes in allies to trigger later; +1 caster level on spells cast through an ally's wish; ability-boost spells on spare slots at 8th. | replaces=the hexes at 2nd, 6th and 8th
2 | Venom Siphoner | Your familiar's bite or claws carry Dex poison; toxic blood at 6th puts the poison on single-target Fort spells. | replaces=the hexes at 1st, 2nd and 6th, the familiar's Alertness
2 | Wyrm Witch | A treasure hoard holds spells; one of six draconic patrons; once a day cast any hoard spell unprepared. Sleep on the hoard or take concentration checks. | replaces=familiar, changes patron
''', extra='replaces', sort=True)
    c.callout('tip', 'Archetypes that stack well',
              'The Season Witch and Witch-Watcher replace no hex and stack with almost anything. The Scarred Witch Doctor (familiar and 1st-level '
              'hex) pairs with the Hex Channeler (2nd-level hex) or the Winter Witch (4th-level hex). Many familiar-replacing archetypes can\'t '
              'combine with each other.')
