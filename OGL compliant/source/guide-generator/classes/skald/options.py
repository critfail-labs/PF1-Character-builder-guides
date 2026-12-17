"""Skald tome: every skald archetype, rated; the skald sagas and the bard masterpieces a skald may learn.

Archetype summaries were written from each archetype's full text in builder-ref (text/archetypes.json). replaces= is written by hand for
every row, because several stored lists are cut or merged ("dirge of doom raging song", "second", "third daily uses...") and the court poet's
stored list leaves out inspired rage. Saga and masterpiece notes come from their texts (skald-sagas and bard-masterpieces groups); Lvl for
a masterpiece or saga is the skald level at which you can have the Perform ranks it needs (ranks = level).
"""


def archetypes(g, ref, ask):
    n = len(ref.archetypes('skald'))
    c = g.chapter('Archetypes', f'All {n} skald archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('The strong trades: [[Spell Warrior]] (a song that enchants every ally\'s weapon, no skill or casting limits), [[Totemic Skald]] '
             '(a hunter\'s animal focus for the whole party, plus wild shape), [[Urban Skald]] (rage on Str, Dex or Con with no penalties) and '
             '[[Battle Scion]] (teamwork and combat feats for every ally). Most skald archetypes cost spell kenning, lore master or a minor song, '
             'so two can often be combined.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature. Spell kenning is the most common clash (augur, herald '
        f'of the horn, hunt caller, instigator, serpent herald, spell warrior, sunsinger, totem channeler, totemic skald, undying word, war '
        f'painter and warlord all trade it). Regional and faith archetypes are Ask Your GM #{ask["regional"]}.', 'small')
    R = f'ask={ask["regional"]}'
    c.rated('archetype', f'''
4 | Spell Warrior | Weapon song in place of inspired rage: allies\' weapons gain +1 enhancement (+1 at 5th and every 5 levels; +5 on one weapon, +2 on four or more), spent on bonuses or abilities such as flaming, keen or speed. No skill or casting limits, and wielders count as in your inspired rage for your rage powers. Improved Counterspell, counterspelling with two slots (one at 11th), immediate-action counterspells from 10th, backlash at 20th. | replaces=Scribe Scroll, inspired rage, spell kenning, dirge of doom, master skald
4 | Totemic Skald | At 3rd pick a hunter animal focus: every ally in your raging song gains its animal focus at your skald level. Totem empathy and charm animal (4th), wild shape into a Small or Medium totem animal (5th, singing still works in animal form). | replaces=rage power at 3rd, uncanny dodge, improved uncanny dodge, spell kenning
4 | Urban Skald | Controlled inspired rage: +2 morale to Str, Dex or Con (split in 2s, +4 at 8th, +6 at 16th), no Will bonus, no AC penalty, no skill or casting limits. Infuriating mockery (3rd): a foe takes –2 AC and attacks and must concentrate to cast (Will negates), more foes at 7th and every 4 levels. Humiliating defamation (10th) cuts a foe off from morale bonuses and allies. +1 dodge AC beside 2 allies. No medium armor. | replaces=song of marching, damage reduction, dirge of doom. Changes armor proficiency, inspired rage
4 | Battle Scion | At each rage power level you may take a combat or teamwork feat instead, and grant it to raging allies who meet its prerequisites for 2 rounds of song a round. +1/2 level on Intimidate, bardic knowledge on four Knowledge skills only. Song of questing (10th) and a return from death at 20th. | replaces=dirge of doom, song of the fallen, master skald. Changes bardic knowledge, rage powers
3 | Wyrm Singer | Draconic rage in place of inspired rage: +2 morale on melee attack and damage (+3 at 8th, +4 at 16th) and on saves against paralysis and sleep, –1 AC, the same limits on allies. A breath weapon you can hand to one ally once a day (12th) and form of the dragon I for one ally (14th). | replaces=inspired rage, song of the fallen, rage power at 12th
3 | Totem Channeler | Rage powers from more than one totem group, one group per song; from 5th, add another group for a round of song each round (more groups at 11th and 17th). +1 insight AC and saves for the party with your first totem power at 9th (+2 at 14th). | replaces=bardic knowledge, spell kenning, damage reduction. Changes rage powers; {R}
3 | Red Tongue | Bonus spells known: doom, castigate, charm monster, denounce, greater command, mass eagle\'s splendor. +1/2 level on Bluff and on Intimidate to improve attitude. Rogue talents at 7th, 12th and 17th, and you can share one through the song. Songs only through Perform (oratory). | replaces=bardic knowledge, versatile performance at 7th, 12th and 17th. Changes raging song; {R}
3 | Serpent Herald | At 3rd, raging allies gain one serpent aspect (+2 natural armor, low-light vision and scent, +8 Climb and Swim, or a poison bite). Wild shape into a reptile or aquatic animal from 5th. | replaces=rage power at 3rd, spell kenning
3 | Hidden Slaver Tribes Demon Dancer | At 3rd every raging ally gets a bite (1d6, growing). Fiend totem free at 6th and greater fiend totem at 9th. From 7th, allies can give in to an urge to dominate a foe for +2 more Str and Con. Perform (dance) for versatile performance. Evil-flavoured. | replaces=rage power at 3rd. Changes rage powers at 6th and 9th, versatile performance; {R}
3 | Herald of the Horn | A horn as a bonded object (arcane bond), a new save against enchantment or fear for allies for 4 rounds of song (5th), +1 DC on sonic spells cast with the horn (7th, more at 13th and 19th), and a horn of blasting once a day at 11th (greater at 17th). | replaces=Scribe Scroll, spell kenning, lore master
3 | Hunt Caller | Song of the senses (2nd): low-light vision and +2 Perception and Survival for the party for an hour. Call of the wild (6th): allies take beast shape I forms for an hour (Medium at 10th, beast shape II at 14th, III at 18th). Druid spells added at 5th, 11th and 17th; scent for everyone at 6th. | replaces=well-versed, song of strength, song of the fallen, rage powers at 6th and 18th, spell kenning
3 | War Painter | Paint a raging song onto an ally in 10 minutes; she starts it herself later as a move action. An extra blood or totem power through the paint from 5th, and a spell stored in the paint from 7th. | replaces=spell kenning, lore master. Changes raging song; {R}
3 | Court Poet | Insightful contemplation in place of inspired rage: +2 morale on Int and Cha (+4 at 8th, +6 at 16th) and Will, –1 AC; allies lose Str skills and Con checks instead. Good with a caster-heavy party. Song of inspiration adds 1/2 level to a Wis check (6th). | replaces=inspired rage, song of strength, well-versed
3 | Sunsinger | Pillar of light turns the song into fascinate (3rd). Channel positive energy once a day at 5th (twice at 11th, three times at 17th), with faerie fire. Its text names a required deity and alignment. | replaces=song of marching, spell kenning; {R}
3 | Fated Champion | +1/2 level on initiative (2nd). Divination spells cost a level less with spell kenning, damage spells a level more. Fear immunity and +5 against fear for allies while singing (10th). A reroll for 10 rounds of song at 20th. | replaces=well-versed, dirge of doom, master skald. Changes spell kenning
3 | Warlord | Intimidating Prowess, +2 against fear, fear me (allies use your Intimidate against fear, 5th), Leadership at 7th, and a bigger Will bonus for your cohort and followers at 8th. | replaces=Scribe Scroll, well-versed, spell kenning, lore master, improved uncanny dodge; ask={ask["leadership"]}
3 | Augur | Cha on monster lore (2nd), augury as a spell-like ability (divination at 7th, commune at 12th), and a predictive strike once a day from 5th (flat-footed target, no concealment or cover). | replaces=well-versed, every versatile performance, spell kenning
3 | Bacchanal | Goodberry known and once a day, fermented. Drinks keep the song going for free (2nd), with cure light wounds, remove fear, heroism or persistent vigor from 7th. Song of urging (animals) and maddening dance (confusion, 10th). | replaces=Scribe Scroll, versatile performance, song of marching, dirge of doom
2 | Twilight Speaker | Elves only. Inspired devotion in place of inspired rage: +1 competence on attacks and +1 morale on saves (+1 at 6th, 12th, 18th), with no limits in its text. The Community domain, tongues as a song, a stealth song, and spell trigger items from any list. Loses most of the class. | replaces=bardic knowledge, inspired rage, song of strength, dirge of doom, versatile performance, well-versed, lore master, master skald; {R}
2 | Undying Word | Inspire resilience: inspired rage without the Str bonus or AC penalty. Endurance-line bonus feats, endure elements for the party, a dirge that ignores ability damage, and endurance rage powers at 5th, 11th and 17th from a short list. | replaces=Scribe Scroll, lore master, inspired rage, song of strength, dirge of doom, spell kenning
2 | Boaster | Endurance, a marching song that shares your Endurance-line feats, climb or swim speeds for an hour (7th), frightening tune at 14th, and an Endurance feat at 6th. First rage power only at 4th. | replaces=Scribe Scroll, uncanny dodge, lore master, song of the fallen, rage power at 6th. Changes song of marching, rage powers
2 | Elegist | A spiritualist\'s phantom (despair focus) in place of raging song, inspired rage and rage powers, manifested for rounds a day. A pet class; no party buff. | replaces=raging song and every song, rage powers, well-versed. Changes damage reduction
2 | Bold Schemer | Disable Device, Sleight of Hand and Stealth as class skills, and an insight bonus on infiltration skills after 8 hours watching a place (half for allies at 10th). | replaces=uncanny dodge, improved uncanny dodge, damage reduction, dirge of doom. Changes class skills, bardic knowledge
2 | Instigator | Enthrall as a song (5th), foster hatred on enthralled crowds (10th), and rerolls against compulsions. For an intrigue campaign. | replaces=spell kenning, dirge of doom, lore master
2 | Dragon Skald | Alter winds, fog cloud and obscuring mist added to the list, +1/2 level on sailing and swimming, +4 against fear, and a 10-minute epic that boosts a hero\'s Diplomacy or Intimidate. | replaces=Scribe Scroll, bardic knowledge, well-versed, song of marching; {R}
2 | Hidden Orc Hold War Drummer | Simple weapons and the greatclub only. Quick Draw and bonus damage with clubs, Improved Critical (6th), Craft Magic Arms and Armor (7th), siege drums (7th). Losing martial weapons hurts. | replaces=bardic knowledge, Scribe Scroll, lore master, versatile performance at 7th. Changes weapon proficiency; {R}
''', extra='replaces', sort=True)


def songs(g, ref, ask):
    c = g.chapter('Skald Sagas and Bard Masterpieces', 'Pay a feat or a spell known for a new song', key='songs')
    c.bottom('A masterpiece is a performance: while one runs, your inspired rage doesn\'t. The best ones for a skald are short or out of combat: '
             '[[Triple Time (Percussion, String, Wind)|Triple Time]] for travel, [[Relentless Reprise (Keyboard, Sing, String, Wind)|Relentless '
             'Reprise]] when the song ends, and [[Hymn of Restorative Harmonics (Sing, Wind)|Hymn of Restorative Harmonics]] after a bad round. '
             'Pay with a spell known you rarely cast, not a feat.')
    c.table(['Rule', 'What it means'], [
        ['Who', 'The skald text says a skald may learn bard masterpieces. The two skald sagas are written for the skald.'],
        ['Cost', f'A feat, or a spell known of the listed level. The sagas say "skald spell known"; the masterpieces say "bard spell known" '
                 f'(Ask Your GM #{ask["masterpiece"]}).'],
        ['Prerequisite', 'Ranks in one of the listed Perform skills. Oratory, percussion, sing, string and wind are skald class skills.'],
        ['Use', 'Each spends raging song rounds and takes the action its entry lists. One performance at a time: it replaces inspired rage while it runs.'],
    ], [0.18, 0.82], small=False)
    c.h('Skald sagas')
    c.rated('saga', '''
2 | Lay of Scholar-King (Oratory, Sing) | Add your Cha modifier to Int-based skill checks while you perform, but take your Int bonus as a penalty on Cha-based checks. 1 minute to start, 1 round of song a round. Knowledge (history) 2 ranks. Feat or 2nd-level skald spell. | lvl=4
2 | Saga of the Witch Queen (Oratory, Sing) | After 10 minutes and 10 rounds of song, learn where a creature you have seen is, as discern location; it learns your name. Knowledge (history) 7 ranks. Feat or 5th-level skald spell. | lvl=15
''', sort=True)
    c.h('Masterpieces worth it for a skald')
    c.rated('masterpiece', '''
4 | Triple Time (Percussion, String, Wind) | +10 ft. land speed for one ally per level for an hour, for 1 round of song. Cheap: a 1st-level spell known. | lvl=3
4 | Relentless Reprise (Keyboard, Sing, String, Wind) | An immediate action when you end a performance: creatures within 30 ft. that fail a Will save take –4 on concentration, initiative and Perception for a day per level. Feat or 2nd-level spell. | lvl=4
4 | Hymn of Restorative Harmonics (Sing, Wind) | Allies within 30 ft. get a new save to end one of exhausted, fatigued, nauseated, sickened, staggered or stunned. 3 rounds of song, a full round. Feat or 3rd-level spell. | lvl=6
4 | Life Budding in Salted Earth (Sing, String, Wind) | Fast healing 1 for allies within 30 ft. while you perform; spend more rounds for more. Healing between fights. Feat or 3rd-level spell. | lvl=4
3 | Blazing Rondo (Oratory, Percussion) | One ally per level within 60 ft. gains haste while you perform. Replaces inspired rage while it runs, so it is for fights where your allies don\'t want the rage. Feat or 3rd-level spell. | lvl=7
3 | Battle Song of the People's Revolt | All allies within 30 ft. gain a teamwork feat you choose while you perform. Replaces inspired rage while it runs. Feat or 2nd-level spell. | lvl=4
3 | Symphony of Hidden Name 468’s Ascent (Percussion, Wind) | Allies within 30 ft. are immune to one chosen condition (charm, dazed, fear, magical sleep, paralysis, staggered or stunned) while they hear you. Feat or 3rd-level spell. | lvl=7
3 | Symphony of the Elysian Heart (Keyboard, Wind) | You and one ally per level within 30 ft. move as with freedom of movement while you perform. Feat or 3rd-level spell. | lvl=7
3 | The Tragedy of False Hope (Oratory, Sing) | One foe within 30 ft. is flat-footed while you perform (Will negates). Feat or 2nd-level spell. | lvl=4
3 | Song of Hidden Lost Kingdom (Oratory, Sing) | Allies within 30 ft. get a free attack of opportunity when dropped or hit hard. 2 rounds of song a round. Feat or 4th-level spell. | lvl=10
3 | The Requiem of the Fallen Priest-King (Oratory, Sing) | Within the next 10 minutes, once: a swift action for a move or standard action. Feat or 3rd-level spell. | lvl=10
3 | Clamor of the Heavens (Percussion, Sing) | Evil creatures that fail a Will save are blinded and deafened (shaken on a save); evil undead and outsiders are stunned. 5th-level spell known only. | lvl=10
3 | Wise King’s Saga (Oratory, Sing) | One creature gains a commune while you keep telling the tale. Feat or 5th-level spell. | lvl=15
2 | Hidden Linnorm Father and the First King (String, Wind) | Dragons that hear it all must save or improve their attitude two steps; other listeners save or turn against you. Feat or 2nd-level spell. | lvl=6
2 | Ancients' Flight (Oratory) | Dragons that hear it must save or join the recital: no bite, breath or spoken spells. Feat or 5th-level spell. | lvl=13
2 | The Depths of the Mountain (Percussion, Wind) | After 10 rounds, an earthquake, with aftershocks while you keep playing. Feat or 5th-level spell. | lvl=15
2 | Stirring Discourse of the Mind (Oratory) | +4 insight on research and identifying items for listeners. Feat or 2nd-level spell. | lvl=4
2 | The Rheumy Refrain (Sing) | A foe that fails a Will save can only move or make one melee attack each round without a concentration check. Feat or 2nd-level spell. | lvl=5
''', sort=True)
    c.p('The other masterpieces are for bards: many need Perform (act, comedy, dance or keyboard), which a skald can buy only cross-class, or '
        'they replace inspired rage in the fights where you want it most. The bard tome rates every one.', 'small')
