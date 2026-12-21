"""Animal companion rows shared by every class with an animal companion (druid, ranger, hunter, and later guides).

Companion archetype rows were checked against each companion archetype's text in builder-ref (archetypes for 'companion').
They describe the archetype only, so they read the same whichever class the master has.
"""

# Rated companion archetypes. Use with c.rated('companion-archetype', COMPANION_ARCHETYPES).
COMPANION_ARCHETYPES = '''
4 | Bodyguard | More defensive feats on its list, shared Alertness when adjacent, always acts in a surprise round (3rd), uncanny dodge (9th). Keeps the companion beside you. |
4 | Totem Guide | Guidance at will on itself or you (3rd), speaks with you (6th), Eldritch Claws (9th), full damage to incorporeal foes (15th). |
3 | Ambusher | +4 Stealth in its home terrain, uncanny dodge (3rd) and initiative and surprise-round bonuses (6th). A scouting companion. |
3 | Bully | Greater bull rush, overrun, reposition and trip feats on its list; a free follow-up on a successful maneuver from 9th. |
3 | Racer | +10 ft. speed unarmored and lightly loaded, racer feats, and a 10x sprint on a charge or run once an hour (6th). A fast mount. |
3 | Wrecker | Sunder feats on its list; its natural attacks ignore 5 points of an object's hardness. A demolition companion. |
3 | Draconic Companion | Darkvision, energy resistance (3rd), immunity to sleep and paralysis (6th), a breath weapon once a day (9th). |
3 | Elemental Companion | An elemental subtype and two elemental manifestations (2nd and 9th), such as a fly speed for air. |
3 | Verdant Companion | Photosynthesis and bonuses on saves against mind-affecting, paralysis, poison, polymorph, sleep and stun. |
3 | Feytouched Companion | Only for a companion that starts Small or smaller: dancing lights, a readied action for your spells (3rd) and DR/cold iron. |
2 | Daredevil | Acrobatics bonus, Mobility (6th), can't be flanked (9th). |
2 | Tracker | Scent tracking bonuses and full-speed tracking (6th). |
2 | Precocious Companion | Twice the bonus tricks (3rd). Utility. |
2 | Apex Species | Bonuses and abilities tied to one favored terrain. |
2 | Aberrant Companion | Darkvision, immunity to animal-only mind effects (6th), compression (9th). Harder to handle. |
2 | Deathtouched Companion | Reacts to positive and negative energy as undead; Fortitude bonuses (6th). |
2 | Augmented Companion | Construct parts: half healing from positive energy, Fortitude bonuses (6th). |
2 | Auspice | Any neutral alignment, guidance at will, aligned attacks (15th). |
1 | Accursed Companion | A horror-campaign companion haunted by a curse. |
1 | Unexpected Intellectual | Vermin only: Int 2, so it can learn skills and feats. |
'''

# The best companions for a master at full druid level (druid, hunter, nature oracle), rated. Statistics are from the companion
# entries in builder-ref (group companion-druid-companions); "at 7th" means the 7th-level advancement. A ranger's list differs
# (ranger/bond.py), because its companion runs three levels behind. Use with c.rated('companion', COMPANIONS_FULL).
COMPANIONS_FULL = '''
5 | Cat, Big (Lion, Tiger) | Large at 7th with grab, pounce and rake: a full attack on every charge. The benchmark. |
5 | Dinosaur (Deinonychus) | 60 ft. speed; at 7th Medium with 2 talons, a bite, 2 claws and pounce: five attacks on a charge. |
5 | Dinosaur (Velociraptor) | The same statistics as the deinonychus. |
4 | Dinosaur (Allosaurus) | Big cat statistics with +4 natural armor at 1st, grab and pounce at 7th, but no rake. |
4 | Saber-Toothed Cat | Claws with grab from 1st; pounce at 7th, and a big bite while grappling. A grappler cat. |
4 | Warcat of Rull | Big cat statistics (grab, pounce and rake at 7th) with +4 natural armor; regional source. |
4 | Marax | Poison tail barbs from 1st; Large with pounce at 7th. Adventure Path source. |
3 | Ape | Large at 4th: reach and size before almost anything else. |
3 | Megaprimatus | Large at 4th like the ape, with the same dice. |
3 | Devil Monkey | Large at 4th with puncture armor and rock throwing. |
3 | Dinosaur (Elasmosaurus) | Large at 4th with a 2d6 bite; swim 50 ft. A strong aquatic companion. |
3 | Plesiosaurus | Large at 4th with ambush attack and bleed; aquatic. |
3 | Bear | Three attacks from 1st; Medium at 4th, never Large. |
3 | Cat, Small (Cheetah, Leopard) | Trip on the bite; sprint at 4th; never Large. |
3 | Crocodile (Alligator) | Grab, death roll and sprint at 4th; a strong grappler in water. |
3 | Wolf | Trip on every bite from 1st and Large at 7th. A reliable tripper. |
3 | Solifugid, Giant | Pounce and rend at 4th: strong early vermin. |
3 | Mantis, Giant | Claws with grab, lunge and a fly speed from 1st; sudden strike at 7th. The best vermin. |
3 | Scorpion, Giant | Claws with grab and a poison sting; Large at 7th. |
3 | Grizzly Bear | Large at 7th with grab on the claws. |
3 | Marsupial Lion | Large at 7th with grab on the claws and a climb speed. |
3 | Dinosaur (Tyrannosaurus) | Large at 7th with grab and powerful bite; one bite only, so it falls behind the pouncers. |
3 | Giganotosaurus | Large at 7th with grab on the bite; no pounce. |
3 | Ceratosaurus | Large at 7th with a 2d6 bite, blood rage and ferocity. |
3 | Dinosaur (Spinosaurus) | Str 18 and three attacks from 1st; Large at 7th. |
3 | Therizinosaurus | Large at 7th with bleed and sweeping strike. |
3 | Titanoboa | Climb and swim 30 ft.; constrict and grab at 7th. |
3 | Prionosuchus | Grab and constrict on the bite from 1st; aquatic. |
3 | Squid, Giant | Tentacles with grab; constrict and ink cloud at 7th; aquatic. |
3 | Orca | Swim 80 ft.; blindsight 120 ft. at 7th. The best aquatic companion. |
3 | Megafauna (Megalania) | Grab on the bite from 1st; poison at 7th. |
3 | Dinosaur (Triceratops) | Powerful charge with a 2d6 gore at 7th; a charger and tank. |
3 | Rhinoceros | Powerful charge at 7th; a charger. |
3 | Elasmotherium | Impaling horn and powerful charge at 7th. |
3 | Gorthek | Powerful charge (gore, 4d6 plus twice Str) at 7th; darkvision. |
3 | Megafauna (Arsinoitherium) | Powerful charge (2d8) and trample at 7th. |
3 | Megafauna (Megaloceros) | Speed 50 ft.; powerful charge and hooves at 7th. A fast mount. |
3 | Elephant/Mastodon | Gore, slam and trample at 7th. A strong mount and tank. |
3 | Hippopotamus | Large at 7th with a 2d8 bite and trample. |
3 | Roc | Fly 80 ft. from 1st; Large with grab on the talons at 7th. A flying mount. |
3 | Dinosaur (Pteranodon) | Fly 50 ft. (clumsy); Large at 7th with a 2d6 bite. A flying mount. |
3 | Owl, Giant | Fly 60 ft.; Large at 7th with rend and +4 Stealth. A quiet flying mount. |
3 | Vulture, Giant | Fly 50 ft.; Large at 7th with a 2d6 bite. |
3 | Yolubilis Heron | Fly 60 ft.; Large at 7th with a 2d6 bite and still predator. Adventure Path source. |
3 | Dire Bat | Fly 40 ft. (good) and blindsense from 1st; Large at 7th. |
3 | Quetzalcoatlus | Fly 50 ft. (clumsy); Large at 9th with a x3 bite and wing attacks. |
3 | Pterosaur (Quetzalcoatlus) | The Adventure Path printing of the quetzalcoatlus: the same statistics. |
3 | Griffon | A monstrous companion (Hidden Middle Sea Combat): Large from 1st, pounce and rake at 7th, but it can't fly while carrying a rider. |
3 | Snapping Flytrap | A plant: 2 bites with grab from 1st, 3 at 7th; can't be tripped. The best plant companion. |
'''

# Companions on the druid list rated 2 or lower: named, not rated, so a companion chapter stays readable.
OTHER_COMPANIONS = (
    'Amargasaurus; Anglerfish; Ant, Giant; Antelope; Archaeopyeryx; Armorfish; Assassin Bug, Giant; Aurochs; Axe Beak; Baboon; Bacallia; '
    'Badger (Wolverine); Beetle, Giant; Bird (Eagle/Hawk/Owl); Blackwisp Egret; Blue Whale; Boar; Bristle Boar; Brontotherium; Bull of Zagresh; '
    'Bustard; Camel; Cameroceras; Capybara; Caterpillar, Giant; Cattle; Cave Salamander; Centipede, Giant; Chalicotherium; Chimpanzee; Cockroach, '
    'Giant; Corpse-Eater Fungus; Crab, Giant; Creeping Puffball; Dallo; Deinotherium; Digmaul; Dinosaur (Ankylosaurus); Dinosaur (Brachiosaurus); '
    'Dinosaur (Dimetrodon); Dinosaur (Dimorphodon); Dinosaur (Diplodocus); Dinosaur (Iguanodon); Dinosaur (Pachycephalosaurus); Dinosaur '
    '(Parasaurolophus); Dinosaur (Stegosaurus); Dinosaur (Styracosaurus); Dinosaur (Tylosaurus); Dire Polar Bear; Dire Rat; Dog; Dolphin; '
    'Dragonfly, Giant; Dunkleosteus; Electric Eel; Elk; Enchanter Heron; Eohippus; Eurypterid; Faerie Mount; Falcon; Frilled Lizard, Giant; Frog; '
    'Frog Father; Gallerok; Gar; Giant Raven; Giraffe; Gliding Turtle; Goblin Dog; Goliath Frog; Gulper Plant; Hammerhead Shark; Hippocampus; '
    'Hippogriff; Hobbe Hound; Horse; Hunting Cactus; Hyena; Impaler Shrike; Kangaroo; Kaprosuchus; Kentrosaurus; Leech, Giant; Lizard (Giant '
    'Chameleon); Lizard (Giant Gecko); Lizard (Monitor Lizard); Llama; Locust, Giant; Manta Ray; Mantis Shrimp, Giant; Marsupial Devil; Megafauna '
    '(Archelon); Megafauna (Baluchitherium); Megafauna (Basilosaurus); Megafauna (Chalicotherium); Megafauna (Deinotherium); Megafauna '
    '(Embolotherium); Megafauna (Glyptodon); Megafauna (Megatherium); Mindspin Ram; Moa; Mokele-Mbembe; Mole, Giant; Mome Rath; Moose; Moray Eel; '
    'Mosquito, Giant; Narwhale; Octopus; Ornithomimosaur; Ostrich; Panda; Pilo; Polar Bear; Pony; Porcupine, Giant; Pterosaur (Dimorphodon); '
    'Pygmy Hippopotamus; Ram; Rash Creeper; Raven, Giant; Reef Snake; Reindeer; Riding Python; Riding Rat; Ringhorn; Salamander, Giant; Sea '
    'Crawler; Seahorse, Giant; Shark; Shissah; Skittergoat; Skunk, Giant; Slithering Sundew; Slug, Giant; Snake, Constrictor; Snake, Viper; '
    'Sniper Cactus; Sorico; Spider, Giant; Spider, Web Tyrant; Spitting Cobra; Squid; Stag; Stingray; Swan, Trumpeter; Switchback Jackal; '
    'Termite, Giant; Thylacine; Tortoise, Giant; Troodon; Turtle, Giant Snapping; Uintatherium; Walrus; Wasp, Giant; Weasel, Giant; Whiptail '
    'Centipede, Giant; Whisperfall Vulture; Wolfdog; Wolliped; Worg; Yak; Yzobu; Zebra.')
