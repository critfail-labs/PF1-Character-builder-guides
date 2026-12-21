"""Alchemist tome: every alchemist archetype, rated. Summaries were written from each archetype's text in builder-ref
(text/archetypes.json); the stored "replaces" lists are often cut short, so every row gives replaces= written from the text.
The count in the chapter title is read from the data (len(ref.archetypes('alchemist')))."""


def archetypes(g, ref, ask):
    n = len(ref.archetypes('alchemist'))
    c = g.chapter('Archetypes', f'All {n} alchemist archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('The strong trades: [[Vivisectionist]] (bombs for full sneak attack), [[Grenadier]] (Brew Potion and poison features for a martial '
             'weapon, free precise bombs and better blasts), [[Beastmorph]] (poison features for monster abilities in the mutagen), [[Mindchemist]] '
             '(an Int cognatogen and doubled Int on Knowledge), [[Chirurgeon]] (cure extracts anyone can drink), [[Preservationist]] (summons as '
             'extracts) and [[Interrogator]] (bombs for charm, hold and truth serums). Most others trade the poison features, which cost little.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature (vivisectionist and beastmorph, for example, combine; '
        f'vivisectionist and interrogator both replace bombs, so they don\'t). The poison features (poison use, poison resistance, swift poisoning, '
        f'poison immunity) and Brew Potion are the cheapest things to give up; bombs and mutagen are the most expensive. Archetypes tied to a race, '
        f'region or organization are Ask Your GM #{ask["races"]} or #{ask["regional"]}.', 'small')
    R = f'ask={ask["races"]}'
    G = f'ask={ask["regional"]}'
    E = f'ask={ask["evil"]}'
    S = f'ask={ask["summons"]}'
    c.rated('archetype', f'''
5 | Vivisectionist | Sneak attack as a rogue of your level (it stacks with other sneak attack), deathwatch at 2nd, Knowledge (nature) for Heal at 3rd, surgery extracts (anthropomorphic animal, awaken, baleful polymorph, regenerate), and bleeding attack or crippling strike as discoveries. Pair with [[Feral Mutagen]] or a finesse weapon and [[Greater Invisibility]]. | replaces=bomb
5 | Grenadier | A martial weapon proficiency, precise bombs free at 2nd, alchemical weapon (put alchemist\'s fire or a bomb\'s effect on a weapon or arrow as a move action), a 20-ft. cone blast at 6th and staggering critical bombs at 10th. Gives up only Brew Potion and the poison features. | replaces=Brew Potion, poison use, poison resistance, swift poisoning, poison immunity
5 | Grenadier [MC] | The same grenadier printed in Monster Codex: martial weapon, alchemical weapon, free precise bombs, directed blast and staggering blast. Use whichever book your GM allows. | replaces=Brew Potion, poison use, poison resistance, swift poisoning, poison immunity
4 | Beastmorph | Your mutagen adds monster shapes: alter self abilities at 3rd, two beast shape I abilities at 6th (pounce, flight, climb, scent), three beast shape II abilities at 10th, four beast shape III abilities at 14th. Gives up only swift alchemy and the poison features. The brute\'s archetype. | replaces=swift alchemy, swift poisoning, poison resistance, poison immunity, persistent mutagen
4 | Mindchemist | A cognatogen (+4 Int, Wis or Cha) instead of a mutagen, Int added twice on Knowledge checks, and Skill Focus or three languages as discoveries. +2 bomb damage and DCs while the cognatogen lasts. | replaces=mutagen, poison use
4 | Chirurgeon | Cure extracts work as infusions that anyone can drink (and you can swap them out), Skill Focus (Heal) at 5th, breath of life as a 4th-level extract at 10th. An official FAQ says the action economy means breath of life can never actually raise the dead. | replaces=poison use, poison resistance +4, poison immunity
4 | Preservationist | Summon nature\'s ally as extracts (bottled allies): I at 2nd, II at 5th, IV at 8th, V at 10th, VII at 14th and IX at 18th, with Handle Animal as a class skill. Keeps bombs and mutagen. | replaces=poison use, poison resistance +4, poison resistance +6, poison immunity, persistent mutagen, 18th-level discovery; {S}
4 | Interrogator | Injections (alchemist level + Int a day) carry serums: charm, hypnosis, confusion, suggestion, hold person, truth, modify memory. Intimidate and Sense Motive as class skills. A social and control alchemist with no bombs or mutagen. | replaces=bomb, mutagen, persistent mutagen
4 | Saboteur | A chameleon mutagen (Stealth bonus and a climb speed, at a cost to Strength) with greater and grand versions that give hide in plain sight and greater invisibility, and complex bomb to mix two bomb types. Keeps bombs. | replaces=mutagen
3 | Ragechemist | A Strength mutagen gives +6 Str instead of +4 (an official FAQ: it replaces the +4), but you lose Will and Int as you take damage. +4 natural armor at 6th, +2 Con at 10th. | replaces=poison use, swift poisoning, poison immunity
3 | Crypt Breaker | Acid alkahest bombs aimed at constructs and undead, a draught (+4 Perception and darkvision, low-light vision or scent, with light blindness) instead of a mutagen, trapfinding, and rogue trap talents as discoveries. A dungeon delver. | replaces=bomb, mutagen, Brew Potion, persistent mutagen
3 | Psychonaut | Bombs one die smaller; divination extracts: augury at 5th, scrying and clairvoyance at 8th, dream, plane shift and sending at 10th, moment of prescience and foresight later. | replaces=bomb, poison resistance +4, poison resistance +6, poison immunity, bomb damage at 15th and 17th
3 | Clone Master | Bombs one die smaller; lesser simulacrum, simulacrum and clone as extracts; a spare clone body from 8th that wakes if you die. | replaces=bomb, poison resistance +6, poison immunity
3 | Internal Alchemist | Breath mastery, monk feats (Improved Unarmed Strike, Stunning Fist, Extra Ki) as discoveries, disease resistance, uncanny dodge at 6th. An unarmed or self-healing alchemist. | replaces=Throw Anything, swift alchemy, swift poisoning
3 | Mad Scientist | Genius extracts: for 1d3 Wisdom damage, a 1st- to 5th-level slot becomes a random formula one level higher, and a mad mutagen lets you pick its type when you drink it (for more Wisdom damage). | replaces=2nd-level discovery, 4th-level discovery
3 | Inspired Chemist | An inspiring cognatogen (investigator inspiration and dodge AC) instead of a mutagen, and investigator talents, Skill Focus or languages as discoveries. | replaces=mutagen
3 | Gloom Chymist | Cold glooms instead of bombs, which change the light level and have their own gloom discoveries (web, black tentacles, negative levels). Glooms don\'t count as bombs for feats or discoveries, so no [[Fast Bombs]]. | replaces=bomb, poison resistance, poison use, swift poisoning
3 | Bramble Brewer | Half-elf. A dendrite mutagen (+4 natural armor, +2 to one physical score, fast healing 1 in bright light), a stronger tanglefoot bomb free at 2nd. | replaces=2nd-level discovery, mutagen; {R}
3 | Promethean Alchemist | A homunculus companion that drinks your extracts, and Craft Construct from 1st. No bombs, no mutagen. | replaces=Brew Potion, Throw Anything, bomb, mutagen; {S}
3 | Homunculist | A homunculus familiar at your level, eidolon evolutions on it from 4th, and Evolved Familiar as a discovery. | replaces=mutagen, poison use, poison resistance, swift poisoning, poison immunity
3 | Construct Rider | A construct mount (horse, camel, pony, wolf) at your full level, Craft Construct at 4th, and mount upgrade discoveries. One fewer extract a level. | replaces=Brew Potion, mutagen, 4th-level discovery; {S}
3 | Winged Marauder | Goblin. A dire bat or giant vulture companion at your full level instead of the mutagen; Acrobatics, Handle Animal and Ride as class skills. Bomb from the air. | replaces=class skills (Disable Device, Sleight of Hand, Use Magic Device), mutagen, persistent mutagen; {R}
3 | Metamorph | Shapechanger (alter self, later stronger forms) for hours a day, mutagen as a normal alchemist, adaptive physiology against crits. No bombs and no extracts. | replaces=alchemy (bombs and extracts), Throw Anything, swift alchemy, swift poisoning, instant alchemy
3 | Eldritch Poisoner | Arcanotoxins (Int-based poisons made on the spot) and sneak attack (+1d6 at 1st and every 4 levels), with toxin discoveries. | replaces=bomb, Throw Anything, mutagen, persistent mutagen, 4th-level discovery
3 | Mnemostiller | Uses Cha for extracts, a rasugen (+2 on all saves and temporary hp, at a cost to skills), psychic anguish bombs (nonlethal, Cha to damage) and infusion free at 2nd. | replaces=Throw Anything, mutagen, bomb, poison resistance, poison use
3 | Blightseeker | Spore bombs (d4s) that carry blights: slowed, sickened, fatigued, later confused, nauseated, staggered, blinded or stunned, and two blights a bomb at 14th. | replaces=6th-, 12th- and 18th-level discoveries, persistent mutagen
3 | Perfumer | Extracts in atomizers you spray on an adjacent ally (as infused), effervescent puddle bombs, and a +4 Cha pheromone instead of a mutagen. | replaces=Brew Potion, mutagen, persistent mutagen
3 | Wasteland Blightbreaker | Healing extracts work as infusions, can be delivered as a swift action from 6th, and end curses and enchantments (break enchantment) at 8th. A healer, often with chirurgeon. | replaces=poison resistance +2, swift poisoning, poison resistance +6, 8th-level discovery
3 | Sacrament Alchemist | A sacramental cognatogen gives the domain powers of one of your deity\'s domains at your level (Int for Wis), at –2 Dex, and a once-a-day divinely inspired extract. Must worship a deity. | replaces=mutagen, swift alchemy; {G}
3 | Dragonblood Chymist | A dragonblood mutagen (+2 natural armor, +2 Str, later dragon powers), breath weapon bombs on every bomb, resistance to paralysis and sleep. | replaces=mutagen (changed), Throw Anything, 2nd-, 12th- and 16th-level discoveries, poison resistance, poison use, swift poisoning
3 | Fire Bomber | Fiery cocktail splits other bomb types into fire, goblin fire feats as discoveries, fire elemental body extracts at 8th, 10th and 14th. | replaces=4th-level discovery, poison resistance +6, poison immunity, persistent mutagen
3 | Ice Chemist | Cold bombs from 1st, frost bomb free at 2nd, cold resistance equal to your level. | replaces=poison resistance, poison immunity, 2nd-level discovery
3 | Deep Bomber | Silent bombs, faerie fire targeting bombs, and stalagmite and meld into stone extracts. Swift alchemy only at 18th. | replaces=poison use, swift alchemy, swift poisoning
3 | Aerochemist | An aeromantic concoction (feather fall, fly from 6th, air walk from 10th, shareable with infusion) instead of the mutagen, and +1 to +5 thrown attacks against foes below you. Never a mutagen. | replaces=mutagen, swift poisoning, persistent mutagen, poison use, swift alchemy, poison resistance
3 | Crimson Chymist | Hidden Mantis Order. A Dex mantis mutagen with claw and blood-sight discoveries. | replaces=mutagen (changed), discovery options (changed); {G}
2 | Horticulturist | Summon nature\'s ally I to VI as extracts, a plant familiar at 4th, d4 herbal bombs, a once-a-day storm spell at 14th. No mutagen. | replaces=mutagen, 2nd-level discovery, poison resistance, poison use, poison immunity, 4th-level discovery, persistent mutagen; {S}
2 | Herbalist | Wisdom instead of Intelligence for everything, druid spells added to your formulae, seedpods instead of bombs (they still take Extra Bombs). Leshy flavor. | replaces=Throw Anything, bomb, poison use, poison resistance, poison immunity
2 | Energist | Positive or negative energy bombs (hurt only undead or only the living), healing ampoules from bomb uses, and cure or inflict extracts. | replaces=poison immunity, 2nd-level discovery, swift poisoning, poison resistance
2 | Energy Scientist | Bombs attuned to one element each day, elemental resistances, temporary weapons from slain elementals. One fewer extract a level. | replaces=Brew Potion, poison resistance, poison immunity, poison use, swift poisoning
2 | First World Innovator | Primal reagents add random effects to bombs, mutagens and extracts. Fewer bombs a day (half level + Int). | replaces=Brew Potion, poison use, swift poisoning, poison immunity, poison resistance
2 | Alchemical Sapper | Demolition bombs that ignore hardness, delayed bomb at 1st, trip mines at 6th. One fewer extract a level, no mutagen. | replaces=mutagen, poison resistance, swift alchemy, 6th-level discovery, poison immunity
2 | Alchemical Trapper | Bomb traps from 2nd and trapfinding at 4th. | replaces=2nd-level discovery, 4th-level discovery
2 | Trap Breaker | Trapfinding, explosive disarming at 5th and land mines at 6th. | replaces=poison use, poison resistance, swift poisoning, poison immunity
2 | Vaultbreaker | Trapfinding against magic traps, penetrating charge free at 1st and incendiary charge at 3rd, rogue movement talents. Bombs lose Int to damage. | replaces=Brew Potion, Throw Anything, poison use
2 | Gun Chemist | A battered gun and Gunsmithing; alchemical ordnance fired from the gun instead of bombs; Rapid Reload at 6th. | replaces=weapon and armor proficiency, bomb, Brew Potion, Throw Anything, poison resistance, swift poisoning; ask={ask["regional"]}
2 | Plague Bringer | A plague vial (a disease on your weapon) instead of the mutagen, and disease resistance. | replaces=mutagen, poison resistance, poison immunity
2 | Toxicant | A toxic skin secretion that adds conditions to anyone who hits you, and a touch poison from it. | replaces=mutagen, persistent mutagen
2 | Royal Alchemist | Alchemical antidotes anyone can drink (bonuses against poison and disease) and court skills. | replaces=class skills (Knowledge (nature), Survival), poison use, swift poisoning
2 | Mixologist | Alcoholic extracts and potions, tipsy-making bombs and drunken resistances. | replaces=mutagen, 2nd-level discovery, persistent mutagen
2 | Concocter | Mutagen effects mixed into potions, and potions combined with extracts. | replaces=2nd-, 4th- and 6th-level discoveries, swift poisoning
2 | Fermenter | Drug and tincture tolerance, stronger but less accurate volatile bombs while intoxicated, batch brewing. | replaces=poison resistance, 10th-level discovery, poison use, swift poisoning
2 | Hidden Name 181 Researcher | An experimental mutagen you can give an ally (half the bonus), and acid resistance 5. | replaces=poison use, swift alchemy; {G}
2 | Oozemaster | Acid ooze bombs with no splash, ooze toxins, and resistance to oozes. | replaces=bomb, Brew Potion, poison resistance, poison immunity
2 | Ectochymist | Coats weapons to hurt incorporeal creatures, and ghost traps. No bombs. For a haunted campaign. | replaces=class skills, bomb, poison resistance, poison use, swift poisoning, 8th-level discovery, poison immunity
2 | Ectoplasm Master | Ectoplasmic reagents and discoveries (ectoplasmic mutagen, summoning extracts, siphon bombs) for haunts. | replaces=Brew Potion, extracts (changed)
2 | Aquachymist | Waterproof extracts, steam bombs that work underwater, and an amphibious mutagen. | replaces=class skills (Swim for Fly), 2nd-level discovery
2 | Bogborn Alchemist | Grippli. An amphibious mutagen with a swim speed, and toxic skin as a discovery. | replaces=Throw Anything; {R}
2 | Dimensional Excavator | Create pit and other pit spells as extracts, but discoveries come as if you were 2 levels lower. | replaces=4th-level discovery, discoveries (changed)
2 | Cruorchymist | A blood homunculus familiar that you heal and boost with your own Constitution. | replaces=mutagen, Brew Potion
2 | Tinkerer | A clockwork spy familiar with upgrades, and clockwork magic item mimics at 14th. | replaces=mutagen, poison resistance, poison use, swift poisoning, poison immunity, persistent mutagen
2 | Blood Alchemist | Lifeblood from coup de grace kills powers free extracts (only if evil), and blood circles instead of bombs. | replaces=mutagen, bomb; {E}
2 | Reanimator | Bombs one die smaller; lesser animate dead, create undead and create greater undead as injected extracts. | replaces=bomb, bomb damage at 13th, 15th and 17th; {E}
1 | Blazing Torchbearer | Everburning torches, brighter light, and explosive torch strikes. | replaces=Brew Potion, poison use, 4th-level discovery
''', extra='replaces', sort=True)
    c.h('Archetypes that combine well')
    c.table(['Combination', 'Why it works'], [
        ['[[Vivisectionist]] + [[Beastmorph]]', 'Sneak attack on every claw and bite, with pounce at 6th. Vivisectionist replaces only bombs; beastmorph '
                                                'replaces swift alchemy and the poison features.'],
        ['[[Vivisectionist]] + [[Chirurgeon]]', 'A sneak attacker who hands out cure extracts. No shared features.'],
        ['[[Grenadier]] + [[Preservationist]]', 'Not legal: both replace poison immunity and the poison resistance steps.'],
        ['[[Chirurgeon]] + [[Wasteland Blightbreaker]]', 'The full healer: infused cures plus swift healing infusions and break enchantment.'],
        ['[[Mindchemist]] + [[Grenadier]]', 'Both replace poison use, so they do not combine. Pick one.'],
        ['[[Interrogator]] + [[Chirurgeon]]', 'A social healer: serums by day, infused cures by night. No shared features.'],
        ['[[Beastmorph]] + [[Ragechemist]]', 'Both replace swift poisoning, so they do not combine. Beastmorph is the stronger of the two.'],
    ], [0.34, 0.66], small=False)
    c.p('Two archetypes combine only if no feature is replaced or changed by both. Check each pair against the Replaces column above.', 'small')
