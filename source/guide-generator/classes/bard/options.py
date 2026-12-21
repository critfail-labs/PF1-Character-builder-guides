"""Bard tome: archetypes."""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 73 bard archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('Many bard archetypes trade away inspire courage, and that is usually a bad trade. The ones worth it either keep it '
             '(Dirge Bard, Songhealer, Arcane Duelist, Lotus Geisha), double it on yourself (Hidden Sun Goddess Dervish), or replace it with something as '
             'strong for a specific build (Archaeologist, Court Bard, Magician). The core bard with no archetype is the default.')
    c.p('The Replaces column comes from the reference files. Two archetypes can be combined only if they do not replace or change the same class feature.', 'small')
    c.rated('archetype', '''
4 | Hidden Sun Goddess Dervish | Battle dance doubles your performance bonuses, but they affect only you; [[Dervish Dance]] free; spinning spellcaster (+4 to cast defensively) and meditative whirl (healing while you dance) at 8th. Must worship Hidden Sun Goddess. The best melee bard, but your party loses your inspire courage. | replaces=replaces rapier and whip proficiency, bardic knowledge, lore master, dirge of doom. Changes bardic performance
4 | Archaeologist | Trades bardic performance for archaeologist's luck: a swift action gives you +1 luck on attacks, saves, skill checks and weapon damage (rising with level) (+2 at 5th, +3 at 11th, +4 at 17th). It counts as bardic performance for feats, so [[Lingering Performance]] stretches it. Also trapfinding, uncanny dodge, evasion and rogue talents. The best bard skill monkey and a strong solo character. |
4 | Arcane Duelist | Keeps inspire courage. Arcane Strike free, rallying cry, bladethirst (+1 enhancement on one weapon at 6th, up to +5), a bonded weapon at 5th, set bonus feats (Combat Casting, Disruptive, Spellbreaker and more) and medium-armor casting at 10th. Loses bardic knowledge, versatile performance and the skill features. |
4 | Dirge Bard | Keeps inspire courage. Secrets of the grave (your mind-affecting spells work on undead, even mindless ones), haunting refrain (Perform to demoralize, –2 on saves against your fear effects), haunted eyes and dance of the dead at 10th. Strong for an evil or undead-themed party. |
4 | Magician | Dweomercraft (+1 for allies on caster level checks, concentration and spell attacks, rising) replaces inspire courage. Expanded repertoire (spells from any arcane list), Improved Counterspell, spell suppression, wand mastery and arcane bond. A caster bard. |
4 | Court Bard | Satire (–1 on enemy attack and damage and on saves against charm and fear, rising) replaces inspire courage; mockery, glorious epic (enemies flat-footed, Will negates) at 8th and scandal ([[Song of Discord]]) at 14th. Heraldic expertise and a 60-ft. cone option. Better than inspire courage when the party has few martial characters. |
4 | Songhealer | Keeps inspire courage. Enhance healing (Cha times a day, a wand or scroll of healing works at your bard level), healing performance (a [[Heal]] effect) at 14th and a resurrection performance at 20th. The healer bard. |
3 | Sound Striker | Wordstrike (1 round of performance: damage to a creature or object) and weird words at 6th (one 4d6 sonic ranged touch word per 4 bard levels) give the bard real damage. Keeps inspire courage. Official errata changed weird words: read the current text. |
3 | Arrowsong Minstrel | Longbow proficiency, sorcerer/wizard attack spells added to the list, Precise Shot and arrowsong strike (spells through arrows). Diminished spellcasting (one fewer spell per day). The archer bard. |
3 | Sandman | Loses inspire courage. Sneakspell, sneak attack, trap sense, stealspell and slumber song. A spell-thief infiltrator. |
3 | Detective | Loses inspire courage. Careful teamwork (initiative, Perception and Disable Device), arcane insight (magical trapfinding), extra divination spells and true confession. A strong investigator. |
3 | Daredevil | Loses inspire courage. Agile (Acrobatics, Bluff, Climb, Escape Artist), derring-do (party bonus on mobility checks), canny foe and scoundrel's fortune. A swashbuckling skill bard. |
3 | Dervish Dancer | Battle dance, rain of blows, razor's kiss and leaf on the wind. Loses most utility performances, versatile performance and bardic knowledge. A weaker Hidden Sun Goddess Dervish without the deity. |
3 | Celebrity | Famous, gather crowd and shining star. Loses inspire courage. A social campaign pick. |
3 | Hidden Devil Empire Diva | Prima donna (spend more rounds to boost several performances), devastating aria (sonic damage), scathing tirade (frightens one foe) and medium-armor casting at 5th. Keeps inspire courage but loses inspire competence and dirge. |
3 | Wit | Way with words (+1 on five social skills, rising), cutting remark damage, always acts in the surprise round, take 10 on initiative from 5th. Keeps inspire courage. |
3 | Masked Performer | Dual identity as a vigilante, a social talent, exaggerated pose, stage combat and rogue talents. For an intrigue campaign. |
3 | Fortune-Teller | Extra divination spells, oracular performance (rerolls) and transparent fate at 8th. Keeps inspire courage. |
3 | Brazen Deceiver | Half your level on Bluff, Disguise and Stealth, Spellsong free, deceptive tale. A con artist; keeps inspire courage. |
3 | Duettist | A familiar that performs with you: performing familiar at 4th, harmonizing at 8th, symphonic at 14th. Loses bardic knowledge, lore master, dirge and frightening tune. |
3 | Dwarven Scholar | Uses Wisdom instead of Charisma for class features, bonus combat feats and war chant. Loses inspire courage and versatile performance. A Wis-based melee bard for dwarves. |
3 | Filidh | Divine bard spells, nature's song performances (divination, speak with plants and animals). Loses inspire courage. |
3 | First World Minstrel | Summon nature's ally on the list, wild empathy, echoes of the First World and gremlin's luck. Loses inspire courage. |
3 | Mute Musician | Eschew Materials, bonus summoning spells, symphony of silence, eldritch caesura. Cannot speak. A horror-campaign bard. |
3 | Ringleader (UI) | Inspired plan (bank a performance for one ally), hidden plans, prepared. Keeps inspire courage. |
3 | Hidden Name 229 Arbiter | Allies count as having your teamwork feats while you perform (inspire teamwork), plus bonus teamwork feats. Keeps inspire courage. |
4 | Lotus Geisha | Spell Focus (enchantment) free at 1st and Greater Spell Focus (enchantment) at 5th, plus an enrapturing performance alongside bardic performance. Keeps inspire courage. The enchanter bard. |
3 | Negotiator | Hard bargainer (half level on five social skills), fast talk, rogue talents and binding contract ([[Geas/Quest]]) at 9th. Loses inspire courage. |
2 | Savage Skald | Inspiring blow, incite rage, berserkergang and battle song. Replaced in practice by the skald class. |
2 | Animal Speaker | Animal friends, speak with animals, summon nature's ally I and rat swarms. Keeps inspire courage; for an animal campaign. |
2 | Arcane Healer | Channel positive energy as a cleric one level lower and inspiring healing at 5th. Loses versatile performance and lore master. |
2 | Argent Voice | Limning verse (fiends glow), shattering crescendo and devilbane refrain. A fiend-hunter for Hidden Devil Empire campaigns. |
2 | Buccaneer | Hilt bash (nonlethal), song of surrender and knock out. A pirate campaign bard. |
2 | Busker | Busker stunts (Acrobatics and Sleight of Hand tricks) in place of some performances. Flavourful, weaker. |
2 | Chronicler of Worlds | Int-based class features, planar lore, quintessence infusion and mantra of Tabris. A planar campaign scholar. |
2 | Court Fool | Buffoonery, distracting motley, defuse tension, caper and jeer. Keeps inspire courage, loses inspire competence. |
2 | Cultivator | Plant spells, verdant voice and song of growth. A Green Faith nature bard. |
2 | Demagogue | Famous, gather crowd, incite violence and righteous cause. Weakens inspire courage at 1st. Crowd-control in a city campaign. |
2 | Disciple of the Forked Tongue | One curse spell from any list, discordant spiral (–1 on mind-affecting saves) and venomous whispers. Loses inspire courage. |
2 | Dragon Herald | Dragon patron, energy resistance, dragon voice and diplomatic protection. Loses many utility performances. |
2 | Faith Singer | Must worship a deity; once-a-day domain spells. Loses versatile performance. |
2 | Fey Courtier | Fey contacts, summon fey allies (Augment Summoning free), scorn of the wilds. Keeps inspire courage. |
2 | Fey Prankster | Mischievous talent, song of clumsiness, Improved Dirty Trick free and embarrassing satire. Loses inspire courage. |
2 | Flame Dancer | Fire dance, song of the fiery gaze, fire break, and fire spells added at 8th. Keeps inspire courage. |
2 | Flamesinger | Fire Music free, blazing blades (flaming weapons for allies) and wildfire speed. Loses inspire courage and versatile performance. |
2 | Geisha | Tea ceremony (inspire courage after 10 minutes of tea), geisha knowledge and Scribe Scroll. Loses armor and weapons. |
2 | Hidden Name 177 Agent | Called favor, informed persuasion and master of manipulation. A Hidden Desert Satrapy spy. |
2 | Hoaxer | Counterfeiter, cursed-item performances and curse crafting. Loses inspire courage and most support performances. |
2 | Impervious Messenger | Perfect recall, song of subterfuge, unbroken stride and cryptic whisper. A courier. |
2 | Juggler | Deflect Arrows and Snatch Arrows free, combat juggling, evasion. Loses versatile performance and soothing performance. |
2 | Luring Piper | Bonuses against animals and fey, piper's attention. Monster-hunter flavour. |
2 | Phrenologist | Psychic Sensitivity, skull sonata, in your head and fingers of fascination. Loses inspire courage. |
2 | Hidden Bandit Kingdom: Academy of Grand Arts | Extra Performance free for one Perform type. A small bonus. |
2 | Plant Speaker | Mind-affecting spells and abilities work on plants; mystical allegory; leshy speaker. A plant-heavy campaign only. |
2 | Prankster | Mock and punchline ([[Hideous Laughter]] through performance), swap. Loses fascinate and suggestion. |
2 | Provocateur | Use Perform for Bluff and Diplomacy, calumny and damning performance. An intrigue campaign bard. |
2 | Ringleader (AG) | Cunning plan, never lose face, sinister mien (Intimidate for performance) and countless contingencies. |
2 | Sea Singer | Sea shanty, still water, whistle the wind, a monkey or parrot familiar, sea legs. A naval campaign bard. |
2 | Shadow Puppeteer | Shadow servant and shadow puppets. Loses inspire courage and inspire competence. |
2 | Silver Balladeer | Good only. Break curse, holy vibration, pure heart and silver mastery. |
2 | Solacer | Learned physician, inspire tenacity, creative treatment and invigorating artistry. A healer of minds. |
2 | Sorrowsoul | Lyric sorrow, darkness denied (+4 against negative energy and death), spurn harm. |
2 | Speaker of the Palatine Eye | Angelic grace, ritual magic and corpse speaker. A Palatine Eye campaign bard. |
2 | Stonesinger | Stone song, tremor and quake. Loses countersong and dirge. Underground campaigns. |
2 | Street Performer | Disappearing act, harmless performer, madcap prank and gladhanding. Loses all the inspire performances. |
2 | Studious Librarian | Scribe Scroll, comparative arcane studies and research bonuses. A library campaign scholar. |
2 | Thundercaller | Thunder call, incite rage, [[Call Lightning]] and call lightning storm through performance. Keeps inspire courage. |
2 | Voice of Hidden Clockwork Goddess | Performances that work on constructs. Construct-heavy campaigns only. |
2 | Voice of the Wild | Druid or ranger spells known, song of the wild (animal aspects for allies). Loses all versatile performance. |
2 | Watersinger | Watersong, waterstrike and lifewater; water spells added. Needs water nearby. | replaces=replaces fascinate, suggestion, mass suggestion, inspire competence, the 5th-level use of lore master
2 | Archivist | Naturalist, lamentable belaborment and pedantic lecture. Loses inspire courage for a performance that needs fascinate first. |
1 | Dragon Yapper | Kobold only. Yapping song and frightful song. Loses fascinate and dirge. |
1 | Wasteland Chronicler | Wasteland knowledge and favored terrains. Loses bardic knowledge and inspire competence. |
''', extra='replaces', sort=True)
    c.callout('tip', 'Pairs that work',
              'Dirge Bard, Songhealer and Lotus Geisha change different features and keep inspire courage, so they combine with several others (check the Replaces lists). '
              'Archaeologist gives up bardic performance itself, so it cannot pair with any archetype that changes a performance. The builder checks conflicts for you.')
