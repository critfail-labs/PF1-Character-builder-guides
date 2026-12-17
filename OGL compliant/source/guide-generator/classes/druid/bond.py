"""Druid tome: nature bond, animal companions, domains.

Companion rows were checked against the companion statistics in the reference files (classes/companion-druid-companions.md);
domain rows against the domain texts. Rows came from the Druid Complete Guide v1.1 and were corrected where the old note was wrong.
"""
from classes.common.companion_rows import COMPANION_ARCHETYPES, COMPANIONS_FULL, OTHER_COMPANIONS

def nature_bond(g, ask):
    c = g.chapter('Nature Bond', 'Animal companion, domain or druidic herbalism: the first big choice', key='nature-bond')
    c.bottom('Take the animal companion. It is a second combatant that advances at your full druid level, flanks, carries you and soaks hits, '
             'and your buffs make it strong. A domain is right for a pure caster who wants one more spell a day at each level, or for archetypes '
             'that require it. Herbalism is a noncombat choice.')
    c.rated('bond', f'''
5 | Animal companion | A full-progression second character: fights, scouts, carries you and takes the hits meant for you. The strongest choice for most druids. See [[ch:companions]]. | lvl=1; ref=no; eitr=4:Companions lose Power Attack but can use Risky Strike without a feat, and the companion feat list is shorter (see the EitR chapter).
3 | Domain | One domain (Air, Animal, Earth, Fire, Plant, Water or Weather, or one of their subdomains), its granted powers at your druid level, and an extra domain spell slot of each level. See [[ch:domains]]. | lvl=1; ref=no
2 | Druid Herbalism | Druidic herbalism in place of a companion or domain: a noncombat bond for brewing and crafting. | lvl=1
''')
    c.callout('tip', 'Companion or domain?',
              'A companion is worth roughly a second party member through the whole game. A domain adds seven to nine spells a day and two powers. '
              'Many archetypes decide for you: storm druids must take a domain; feral children, pack lords and dinosaur druids must take a companion.')
    c.h('What every companion gets')
    c.table(['Druid level', 'What changes'], [
        ['1st', 'Link and share spells: you can cast a spell with a target of "you" on the companion instead. Two bonus tricks; teach more with Handle Animal.'],
        ['2nd to 3rd', 'Evasion; more Hit Dice, BAB, saves, skill ranks and feats as you level (the companion table in the reference files).'],
        ['4th or 7th', 'Size and ability advancement for most companions (the companion\'s own entry gives the level and the new statistics).'],
        ['6th', 'Devotion: +4 morale on Will saves against enchantments.'],
        ['9th', 'Multiattack as a bonus feat if it has three or more natural attacks (otherwise a second attack at –5).'],
        ['15th', 'Improved evasion.'],
    ], [0.16, 0.84], small=False)
    c.p('Source: the animal companion rules in the reference files. If a companion dies or you release it, a 24-hour ceremony gets a new one.', 'small')


def companions(g, ask):
    c = g.chapter('Animal Companions', 'The best companions by role, every other one by name, and companion archetypes', key='companions')
    c.bottom('A pouncing cat or dinosaur is the benchmark: [[Cat, Big (Lion, Tiger)]] or [[Dinosaur (Deinonychus)]] get a full attack on every '
             'charge from 7th. For a flying mount take a [[Roc]] or [[Dinosaur (Pteranodon)]]; for a grappler, a [[Crocodile (Alligator)]] or '
             '[[Saber-Toothed Cat]]; under water, an [[Orca]].')
    c.p(f'Statistics are from the companion entries in the reference files: "at 7th" means the 7th-level advancement. Companions from Adventure '
        f'Paths and regional books are Ask Your GM #{ask["ap"]}; item slots for odd body shapes are Ask Your GM #{ask["slots"]}.', 'small')
    c.rated('companion', COMPANIONS_FULL)
    c.h('Every other companion')
    c.p('These are on the druid companion list in the reference files and are rated 2 or lower here: fine for a theme or a campaign (a horse or '
        'pony for a mount, a dog in town, a shark at sea), weaker in a fight than the ones above. ' + OTHER_COMPANIONS, 'small')
    c.h('Companion archetypes')
    c.p('A companion archetype replaces some of the companion\'s own features. It is chosen when the companion is gained.', 'small')
    c.rated('companion-archetype', COMPANION_ARCHETYPES)


def domains(g, ask):
    c = g.chapter('Domains', 'Every domain and subdomain a druid can take with nature bond', key='domains')
    c.bottom('If you take a domain, take [[Weather]] or its [[Storms Subdomain]] for control powers and spells, or the [[Plains Domain]] (pounce '
             'from 6th) and [[Wolf Domain]] for a wild shape brawler. The terrain and animal domains (Ultimate Magic) are druid-only.')
    c.p('A druid who takes a domain uses her druid level as her cleric level for its powers and spells, and gets one domain spell slot of each '
        'level. A druid who worships no deity may take one subdomain of an allowed domain (official FAQ). The druid-only domains below the cleric '
        'ones come from Ultimate Magic.', 'small')
    c.rated('domain', f'''
4 | Weather | Storm burst (ranged touch, nonlethal, hampers the target) and lightning lord from 8th; strong control spells. |
4 | Storms Subdomain | Weather with a gale aura from 6th that slows foes and blows away fog. |
3 | Air | Lightning arc (ranged touch) and electricity resistance from 6th. |
3 | Cloud Subdomain | Air with thundercloud at 8th: a fog cloud that also deals electricity. |
3 | Wind Subdomain | Air with wind blast, a bull rush along a 30-ft. line. |
3 | Lightning Subdomain | Air with lightning rod for your electricity spells. |
3 | Animal | Speak with animals, and from 4th a second companion at druid level –3. |
3 | Feather Subdomain | Animal with eyes of the hawk: Perception bonus and initiative help. |
3 | Fur Subdomain | Animal with predator's grace: a swift-action speed bonus. |
2 | Insect Subdomain | Animal with exoskeleton: a swift-action natural armor bonus. |
3 | Earth | Acid dart (ranged touch) and acid resistance from 6th; earth control spells. |
3 | Caves Subdomain | Earth with tunnel runner at 8th. |
3 | Petrification Subdomain | Earth with fossil form: a swift-action defense at the start of your turn. |
2 | Metal Subdomain | Earth with metal fist; metal-themed spells sit poorly with a druid. |
1 | Radiation Subdomain | Technology campaigns only. |
3 | Fire | Fire bolt (ranged touch) and fire resistance from 6th. |
3 | Ash Subdomain | Fire with a wall of ashes at 8th. |
3 | Smoke Subdomain | Fire with cloud of smoke: a small cloud that hampers foes. |
2 | Arson Subdomain | Fire with call fire. |
2 | Plant | Wooden fist and bramble armor from 6th. |
3 | Growth Subdomain | Plant with enlarge: a swift action to grow one size for a round. |
2 | Decay Subdomain | Plant with an aura of decay at 8th. |
2 | Leshy Subdomain | Plant with leshy caller: swap domain spells for summon nature's ally. |
3 | Thorns Subdomain | Plant with cruel thicket: thorny difficult terrain around you. |
2 | Water | Icicle (ranged touch) and cold resistance from 6th. |
3 | Ice Subdomain | Water with body of ice at 8th. |
2 | Oceans Subdomain | Water with surge: push or pull one creature. |
2 | Rivers Subdomain | Water with current flow: +10 ft. speed or swim speed. |
2 | Flowing Subdomain | Water with go with the flow: calm a creature's strong emotions. |
1 | Flotsam Subdomain | Water with sift. |
2 | Monsoon Subdomain | Weather with refreshing rain at 8th. |
2 | Seasons Subdomain | Weather with untouched by the seasons (endure elements by touch). |
4 | Plains Domain | Summoned herd animals last twice as long and move faster; pounce once a day from 6th, more later. |
4 | Wolf Domain | [[Improved Trip]] at 1st and pack tactics at 8th (attack as if from an adjacent square for flanking). | eitr=4:EitR removes Improved Trip, and its monster feat swap table would make it Greater Trip. ASK YOUR GM.; ask={ask["eitr"]}
4 | Desert Domain | Heat shimmer (blur, and melee attackers may be dazzled) and a janni ally at 8th. |
3 | Cave Domain | Darkvision by touch and tremorsense from 6th. |
3 | Crocodile Domain | A dwarf caiman familiar, death roll while grappling, sneak attack +1d6 at 6th. |
3 | Eagle Domain | A hawk familiar, hawkeye (bonus on a ranged attack or Perception), evasion while flying at 6th. |
3 | Monkey Domain | A monkey familiar, skill bonuses, and Disable Device and Sleight of Hand at 30 ft. from 6th. |
3 | Mountain Domain | Foothold terrain shaping, then a thin-air aura at 8th. |
3 | Panther Domain | Scent and better vision on command, then Stealth and initiative bonuses in darkness at 8th. |
3 | Serpent Domain | A viper familiar, slither through narrow spaces, snake venom immunity at 6th. |
3 | Plane of Earth Domain | Spelunker, and earth glide as a swift action at 8th. |
3 | Plane of Water Domain | Aquatic veil and hydraulic crush at 8th. |
2 | Plane of Air Domain | Aerial agility and wind savant at 8th. |
2 | Plane of Fire Domain | Fire resistance 5 and flaming weapons for allies at 8th. |
2 | Aquatic Domain | Channel energy (Cha) to heal or command water creatures. For an aquatic campaign. |
2 | Arctic Domain | Channel energy (Cha) for cold creatures; banish flame at 6th. |
2 | Badlands Domain | Subsistence and wasteland stride at 2nd. |
2 | Erosion Domain | Rusting touch and an erosion aura at 8th. Anti-metal. |
2 | Frog Domain | A toad familiar and a sticky tendril that pulls a target; amphibious at 6th. |
2 | Jungle Domain | Brachiation climb and trap sense. |
2 | Ruins Domain | Ruin touch and remembrance in ruins. |
2 | Swamp Domain | Channel energy to heal animals and plants (your companion), and reed hunter blindsense at 6th. |
2 | Vermin Domain | Wild empathy on vermin and a sudden sting at 8th. |
2 | Vulture Domain | Save bonus against death effects and reincarnate as a spell-like ability at 8th. |
1 | The Uskbond Domain | Absorb pain and a gruesome display; a dark, setting-specific domain. |
''')
