"""Hunter tome: all 21 hunter archetypes, rated, with what each replaces.

Replaced features are from each archetype's record in builder-ref (repl_f) and its text (dump in /tmp/hun/arch.txt). Hunter tactics and
the bonus teamwork feats are the class's core, so an archetype that trades them away pays a high price.
"""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 21 hunter archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('Most hunters should stay unarchetyped: hunter tactics and the bonus teamwork feats are the class. The exceptions change the '
             'build entirely. The [[Feral Hunter]] gives up the companion to become the beast (an endless focus on themself, wild shape at 4th). '
             'The [[Forester]] gives up the companion for bonus combat feats and teamwork feats for the whole party. The [[Colluding '
             'Scoundrel]] and [[Primal Companion Hunter]] trade only animal focus. [[Aquatic Beastmaster]] and [[Scarab Stalker]] cost almost '
             'nothing in their own settings.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature. Archetypes tied to one place or campaign are Ask Your '
        f'GM #{ask["regional"]}.', 'small')
    R = f'ask={ask["regional"]}'
    c.rated('archetype', f'''
4 | Feral Hunter | No companion. Feral focus: your animal focus on yourself with no time limit (a polymorph effect). Wild shape into animals at 4th at your full level; summon nature\'s ally adds one animal of your aspect\'s kind from 6th, and one such spell lasts 1 minute a level. Your teamwork feats go to your summoned animals. Keeps the teamwork feat at 3rd only. | replaces=animal companion, hunter tactics, speak with master, bonus tricks, empathic links, raise animal companion, teamwork feats at 6th to 18th
4 | Forester | No companion: your aspect always applies to you. A bonus combat feat at 2nd, 7th, 13th and 19th; tactician (a standard action grants one teamwork feat to allies within 30 ft. for rounds) at 3rd; evasion at 4th, favored terrain at 5th and every 4 levels, camouflage at 7th, breath of life once a day at 10th, improved evasion at 11th, hide in plain sight at 14th. Keeps the bonus teamwork feats. | replaces=animal companion, precise companion, hunter tactics, empathic links, bonus tricks, raise animal companion, speak with master
4 | Colluding Scoundrel | Scapegoat: a swift action, hunter level times a day, makes a foe take –2 (–4 at 8th, –6 at 15th) on attacks against anyone but an adjacent ally you name (often the companion), and a spell failure chance on spells that miss that ally. Backstabber: +2d6 precision damage against that foe at 8th (3d6 at 15th). | replaces=animal focus, second animal focus, master hunter
4 | Primal Companion Hunter | A swift action gives the companion temporary eidolon evolutions from a pool of 2 points (4 at 8th, 6 at 15th), for 1 minute a day per level, using your level as summoner level. Primal surge once a day at 8th adds one more evolution. | replaces=animal focus, second animal focus, master hunter
4 | Aquatic Beastmaster | Aquatic aspects (crab, dolphin, eel, manta ray and others) in place of the land ones; wild empathy on any swimming or aquatic creature with Int 2 or less; +4 on saves against water spells and aquatic creatures\' abilities from 4th. | replaces=improved empathic link; {R}
3 | Packmaster | Several companions that share your effective druid level; your free companion aspect goes on one companion at a time. A teamwork feat may instead let one more companion share your teamwork feats. Strong at 1st to 4th, weak later as levels spread thin. | replaces=animal companion, animal focus, second animal focus, master hunter
3 | Scarab Stalker | Sacred aspects (bee, cat, cow, crocodile, ibis, jackal, kite and others) beside bull, falcon and snake; desert walker at 5th. You lose bear and tiger. | replaces=woodland stride; {R}
3 | Divine Hunter | A domain from your deity at 3rd (cleric level = hunter level –2) and its domain spells added to your spells known from 1st to 6th; the companion gains the celestial or fiendish template at 3rd. You lose all bonus teamwork feats and hunter tactics. | replaces=bonus teamwork feats, hunter tactics; ask={ask["deity"]}
3 | Totem-Bonded | A companion from a list of big northern animals (bear, big cat, mastodon, rhinoceros and others). Shared strength: for minutes a day you borrow one of its traits (natural armor, speed, climb or swim, its natural attacks); two at 8th with more choices. | replaces=animal focus
3 | Patient Ambusher | Trapfinding; ranger snare trap at 3rd and a new ranger trap every 3 levels (half level + Wis uses a day); launch a trap on an arrow at 10th. Keeps the companion. | replaces=nature training, wild empathy, hunter tactics, bonus teamwork feats, raise animal companion
3 | Urban Hunter | A city companion (dog, horse, axe beak, bird and others). No penalty for nonlethal damage at 3rd; a combat maneuver feat for you and the companion at 6th and every 3 levels; an insight bonus against deception at 5th. Diplomacy, Knowledge (local) and Sense Motive as class skills. | replaces=hunter tactics, teamwork feats, woodland stride, one with the wild; {R}
3 | Treestrider | Brachiation (a climb speed for minutes a day), Improved Unarmed Strike at 2nd, tree stride at 10th. Ape theme. | replaces=animal focus, second animal focus, precise companion, raise animal companion
3 | Verminous Hunter | A vermin companion; vermin aspects (ant for Strength, beetle for natural armor, mantis and others); swarm stride at 5th. A giant mantis is a strong companion. | replaces=animal focus, woodland stride
3 | Plant Master | A plant companion (the snapping flytrap is the best); plant aspects such as assassin vine for grappling; green empathy. | replaces=animal companion, animal focus, wild empathy, one with the wild
2 | Feykiller | Fey-hunting aspects in place of bear, frog, monkey, mouse and snake; a cold iron natural attack for the companion, resist nature\'s lure at 4th, protection against fey illusions and enchantments at 17th. | replaces=wild empathy, speak with master, improved empathic link, one with the wild
2 | Flood Flourisher | You and the companion share every benefit: Athletic or Stealthy at 3rd, a swim speed at 5th, Shot on the Run or Spring Attack while swimming at 6th, swamp ambushes, a full surprise round at 12th. Swamp campaigns only. | replaces=hunter tactics, all bonus teamwork feats, woodland stride, swift tracker; {R}
2 | Pelagic Hunter | Aspects of deep-sea monsters (aboleth, cetus, kraken and others); blood to water at 5th. For an ocean campaign. | replaces=woodland stride; {R}
2 | Courtly Hunter | Social aspects (eagle for Charisma, fox, beaver and others); the companion shrinks to a Tiny spy at 2nd and uses your skill ranks at 3rd. | replaces=precise companion, hunter tactics, bonus teamwork feats, bonus tricks
2 | Roof Runner | Acrobatics, Escape Artist and Sleight of Hand; jumping, full speed on narrow surfaces at 5th, fast stealth at 8th, a climb speed at 20th. You lose medium armor and shields. | replaces=medium armor and shield proficiency, track, woodland stride, swift tracker, master hunter
2 | Uprooter Scout | Bonuses on initiative and skills in the Abyss or Abyss-tainted lands; demoralize demons at 17th. A Hidden Demon Rift campaign only. | replaces=empathic links, speak with master, raise animal companion, one with the wild; {R}
1 | Chameleon Adept | The companion takes your race\'s form (alter self) at 3rd; you take the shape of its animal form for movement at 5th. A disguise theme that gives up every teamwork feat. | replaces=bonus teamwork feats, hunter tactics, wild empathy, precise companion, woodland stride, raise animal companion
''')
    c.callout('tip', 'Which archetypes combine?',
              'Aquatic beastmaster, scarab stalker, pelagic hunter and feykiller all change animal focus, so they combine neither with each other nor with the '
              'archetypes that replace it (colluding scoundrel, primal companion hunter, packmaster, totem-bonded, treestrider, verminous '
              'hunter, plant master). Feral hunter and forester both replace the companion. A pair that touches different features is legal: '
              'colluding scoundrel with aquatic beastmaster is not (both touch animal focus), but colluding scoundrel with urban hunter is.')
