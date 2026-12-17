"""Medium tome: spells 0 to 4th. Rated spells first at each level, then every other spell on the medium list by name; then the
sorcerer/wizard and cleric picks for archmage arcana and divine surge.

Every rated name was checked against the medium list in builder-ref (bq.py spells --class medium --level N); the level each spell sits at
on that list is the level it is rated at. Archmage and hierophant picks were checked against the wizard and cleric lists (bq.py spells
--class wizard/cleric). Notes were written from each spell's text in builder-ref."""


def spells(g, ask):
    c = g.chapter('Spells, 0 to 4th Level', 'Psychic casting, choosing spells known, every spell on the medium list, and the archmage and hierophant picks',
                  key='spells')
    c.bottom('The medium list is a buffer\'s and utility list. Take [[Remove Fear]] at 1st (fear shuts off psychic spells), [[Haste]] and [[Heroism]] '
             'at 2nd, [[Fly]], [[Dimension Door]] or [[Dispel Magic]] at 3rd, and [[Freedom of Movement]], [[Death Ward]] or [[Teleport]] at 4th. '
             'Buff spells work on champion days too, as long as you cast them before your influence reaches 3 (the champion\'s penalty lowers '
             'caster level). On archmage and hierophant days add one sorcerer/wizard or cleric spell per level.')
    c.callout('note', 'Psychic spellcasting in short',
              'Medium spells are psychic spells: thought and emotion components replace verbal and somatic ones, and material components are unchanged. '
              'A thought component raises concentration DCs (the exact increase is not quoted in the reference files); you can\'t cast while under a '
              'fear or non-harmless emotion effect (an official FAQ says the shaken condition from Intimidate counts). Silence and manacles don\'t stop you; '
              'fear does. Archmage spells are arcane and need verbal and somatic components; hierophant spells are divine and need a divine focus. '
              'Your 0-level spells are knacks, cast at will. A spell swap comes at 5th and every 3 levels. Armor and occult skill unlocks are not '
              f'covered in the reference files: Ask Your GM #{ask["psychic"]}. Caster level: Ask Your GM #{ask["cl"]}.')
    c.callout('tip', 'Choosing spells known',
              'You know two to six spells per level and cast few a day, so each must be useful whatever spirit you channel. Prefer buffs that help '
              'everyone ([[Haste]], [[Heroism]], [[Freedom of Movement]]) and escapes ([[Dimension Door]], [[Teleport]]) over attack spells, which your '
              'spirit (champion, archmage) covers better. Buy situational spells as scrolls and wands: Use Magic Device is a class skill.')
    c.p('Each level starts with the rated spells, best first; the rest of the medium list at that level follows by name with a link to its rules. Tags: '
        '**war** champion and guardian days, **sup** support and marshal, **heal** hierophant and healing, **util** utility and travel, **ctrl** control.',
        'small')

    c.spells(0, '''
4 | Guidance | +1 on one attack, save or check. Cast it before every skill check that matters. **sup** |
4 | Detect Magic | Finds auras and items. You will cast it every day. **util** |
4 | Stabilize | Saves a dying ally from range. **heal** |
3 | Light | Light without a torch. **util** |
3 | Mage Hand | Fetch keys and spring traps from range. **util** |
3 | Prestidigitation | Small conveniences. **util** |
3 | Resistance | +1 on saves for a minute. **sup** |
3 | Message | Silent talk across the battlefield. **util** |
3 | Read Magic | Read scrolls you don\'t know. **util** |
2 | Virtue | 1 temporary hit point. **sup** |
2 | Daze | One low-HD humanoid loses its action. Weak after 3rd. **ctrl** |
2 | Grave Words | Make a corpse speak a few words. Investigation flavour. **util** |
2 | Detect Psychic Significance | Spots strong psychic auras. **util** |
2 | Open/Close | Opens doors and chests from range. **util** |
1 | Bleed | Keeps a dying foe dying. |
1 | Flare | Dazzles one creature. |
''')
    c.spells(1, '''
5 | Remove Fear | +4 against fear and suppresses fear for a group. Fear stops your casting: this keeps you and the party in the fight. **sup** |
4 | Liberating Command | Immediate escape from a grapple or bonds with +2 per caster level. Cast it on someone else\'s turn. **sup** |
4 | Command | One word, one round. **ctrl** |
4 | Enlarge Person | Size Large and reach for a champion day: +1 damage step and a bigger threatened area. **war** |
4 | Protection from Evil | +2 AC and saves, and blocks possession and mental control. **sup** |
4 | Anticipate Peril | A big insight bonus on the next initiative. Offsets the –2 you take at 3 influence. **sup** |
3 | Murderous Command | The target attacks its nearest ally. **ctrl** |
3 | Confusion, Lesser | One round of confusion, no HD cap. **ctrl** |
3 | Ill Omen | The target rolls twice and takes the worse on its next d20, no save. **ctrl** |
3 | Unprepared Combatant | –4 initiative and Reflex for minutes. **ctrl** |
3 | Summon Monster I | A body on the battlefield. Weak but flexible. | db=Summon Monster 1 (Summon Monster I)
3 | Heightened Awareness | +2 Perception and Knowledge, or +4 initiative once. **util** |
3 | Unerring Weapon | +2 or more to confirm critical hits. With Improved Critical. **war** |
3 | Long Arm | +5 ft. reach for a minute a level. A champion without a reach weapon threatens more. **war** |
3 | Comprehend Languages | Read and hear any language. **util** |
3 | Identify | Learn item properties. **util** |
2 | Expeditious Retreat | +30 ft. speed. **util** |
2 | Disguise Self | A new face for minutes a level. **util** |
2 | Silent Image | A visual illusion. **ctrl** |
2 | Unseen Servant | Carries, fetches and springs traps. **util** |
2 | Cause Fear | Frightens one low-HD foe. **ctrl** |
2 | Delusional Pride | –2 attacks and skills on one foe. **ctrl** |
2 | Deathwatch | See who is dying. **heal** |
''')
    c.spells(2, '''
5 | Haste | An extra attack on full attacks for the whole party, +1 attack, AC and Reflex, +30 ft. speed. Stacks with sudden attack. A 3rd-level wizard spell at 2nd for you. **sup** |
5 | Heroism | +2 attack, saves and skills for 10 minutes a level. **sup** |
4 | Bull\'s Strength | +4 Str on a champion day. **war** |
4 | Mirror Image | Images that soak attacks. **war** |
4 | Invisibility | Scouting and escape. **util** |
4 | Hold Person | Paralyzes a humanoid. **ctrl** |
4 | Bear\'s Endurance | +4 Con: hit points and Fortitude. **sup** |
4 | Cat\'s Grace | +4 Dex. **sup** |
4 | Eagle\'s Splendor | +4 Cha: DCs and bonus spells on a caster day. **sup** |
4 | Slow | Slows a group, Will negates. Counters haste. **ctrl** |
4 | Spiritual Weapon | A force weapon that attacks each round at range. Uses your BAB. **war** |
4 | Tongues | Speak and understand any language. **util** |
3 | Blur | 20% miss chance. **war** |
3 | False Life | Temporary hit points for hours. **war** |
3 | Hideous Laughter | Prone and helpless for rounds. **ctrl** |
3 | Daze Monster | Any creature of 6 HD or less loses an action. **ctrl** |
3 | Suggestion | A reasonable order. **ctrl** |
3 | Aid | +1 attack and fear saves, temporary hit points. **sup** |
3 | Bestow Weapon Proficiency | Proficiency with any one weapon held, exotic too. A martial weapon on non-champion days. **war** |
3 | Speak with Dead | Question a corpse. **util** |
3 | Levitate | Up and down. **util** |
3 | Rope Trick | A safe rest spot. **util** |
3 | Alter Self | A form for swim, climb or darkvision. **util** |
3 | Purge Spirit | 1d6 per level to incorporeal, ethereal and astral foes and haunts. Your answer to ghosts. **war** |
3 | Bestow Curse | A long debuff by touch. **ctrl** |
3 | Summon Monster II | A small summon. | db=Summon Monster 2 (Summon Monster II)
2 | Spider Climb | Walk on walls. **util** |
2 | Darkvision | See in the dark. **util** |
2 | Knock | Opens locks. **util** |
2 | Owl\'s Wisdom | +4 Wis. **sup** |
2 | Fox\'s Cunning | +4 Int. **sup** |
2 | Tactical Acumen | +1 more on flanking and higher ground for the party. **sup** |
2 | Inflict Pain | Pain penalty on a foe. **ctrl** |
2 | Detect Thoughts | Read surface thoughts. **util** |
2 | Augury | A weal or woe answer. **util** |
2 | Zone of Truth | Interrogation. **util** |
''')
    c.spells(3, '''
5 | Fly | A fly speed for minutes a level. Flying champions full attack where foes can\'t reach. **util** |
5 | Dimension Door | Teleport up to long range, with allies. The escape and the flank. **util** |
5 | Dispel Magic | Ends spells on a foe or an area. **util** |
4 | Displacement | 50% miss chance on one ally. **war** |
4 | Invisibility, Greater | Invisible while attacking: a champion gets flat-footed foes. **war** |
4 | Remove Curse | Ends curses. **heal** |
4 | Summon Monster IV | A real summon at 10th. | db=Summon Monster 4 (Summon Monster IV)
4 | Magic Circle against Evil | Protection from evil for the whole party, and a planar trap. **sup** |
3 | Daze, Mass | A group loses its actions. **ctrl** |
3 | Phantasmal Killer | Save or die. **ctrl** |
3 | Possession | Take over a body. **ctrl** |
3 | Dimensional Anchor | Stop teleporting foes. **ctrl** |
3 | Burst of Speed | Free movement through foes for a turn. **war** |
3 | False Life, Greater | More temporary hit points. **war** |
3 | Gaseous Form | Escape through cracks. **util** |
3 | Sending | Talk across any distance. **util** |
3 | Scrying | Spy on a target. **util** |
3 | Call Spirit | Question a dead spirit. Location channel does it free. **util** |
3 | Vampiric Touch | Damage and temporary hit points by touch. **war** |
3 | Discern Lies | Catch liars. **util** |
3 | Retrocognition | See the past of a place. **util** |
3 | Major Image | A full illusion. **ctrl** |
3 | Locate Creature | Find a creature. **util** |
2 | Borrow Fortune | Reroll a d20, then roll twice and take the worse for 2 rounds. **sup** |
2 | Planar Ally, Lesser | An outsider\'s service for a price. **util** |
2 | Divination | Useful advice. **util** |
''')
    c.spells(4, '''
5 | Freedom of Movement | No grapples, paralysis or slowing. Cast it on the champion. **sup** |
5 | Teleport | Cross a continent with the party. **util** |
4 | Death Ward | Immunity to death effects and energy drain. **sup** |
4 | Hold Monster | Paralyzes any creature. **ctrl** |
4 | Break Enchantment | Frees allies from charms, curses and transmutations. **heal** |
4 | Plane Shift | Travel to another plane. **util** |
4 | True Seeing | See through illusions and invisibility. **util** |
4 | Command, Greater | Command on a group, every round. **ctrl** |
4 | Feeblemind | A failed Will save drops Int and Cha to 1 (arcane casters save at –4). Ends an enemy caster. **ctrl** |
3 | Summon Monster V | A strong summon. | db=Summon Monster 5 (Summon Monster V)
3 | Dismissal | Banish an outsider. **ctrl** |
3 | Fear | A cone of panic. **ctrl** |
3 | Spiritual Ally | A force guardian that attacks each round. **war** |
3 | Spirit-Bound Blade | Ghost touch and a property (vicious, returning and others) on a weapon. **war** |
3 | Grand Destiny | +4 on two (later three) rolls of the target\'s choice. **sup** |
3 | Deathless | The target can\'t die from hit point damage for rounds. **sup** |
3 | Legend Lore | Learn the tales of a person, place or thing. **util** |
3 | Telepathic Bond | The party talks mind to mind. **util** |
3 | Lesser Planar Binding | Bind an outsider. | db=Planar Binding, Lesser
3 | Modify Memory | Change a memory. **ctrl** |
2 | Banishing Blade | Free bull rush on hits; extraplanar foes may be banished. **war** |
2 | Battlemind Link | You and an ally share the higher attack die. **war** |
2 | Mage\'s Private Sanctum | Blocks spying. **util** |
2 | Seeming | Disguise the party. **util** |
2 | Nightmare | Damage and fatigue from afar. **ctrl** |
''')
    c.table(['Level', 'Buff the party', 'Survive and escape', 'Control', 'Utility'], [
        ['1st', 'Remove Fear, Anticipate Peril', 'Protection from Evil, Liberating Command', 'Command, Murderous Command', 'Comprehend Languages'],
        ['2nd', 'Haste, Heroism, Bull\'s Strength', 'Mirror Image, Invisibility', 'Hold Person, Slow', 'Tongues, Speak with Dead'],
        ['3rd', 'Magic Circle against Evil', 'Dimension Door, Displacement', 'Mass Daze, Phantasmal Killer', 'Fly, Dispel Magic'],
        ['4th', 'Freedom of Movement, Death Ward, Grand Destiny', 'Teleport, Deathless', 'Hold Monster, Greater Command', 'Plane Shift, True Seeing'],
    ], [0.07, 0.25, 0.25, 0.23, 0.2], title='Top spells by job')

    c.h('Archmage arcana picks (sorcerer/wizard)')
    c.p(f'On an archmage day you use the mesmerist table of spells per day and add one sorcerer/wizard spell of each level you can cast. The table '
        f'below rates the picks, by the sorcerer/wizard level you add them at; they are arcane spells with verbal and somatic components for the day. '
        f'Wild arcana (11th) lets you cast any of them, and legendary archmage (17th) any spell once a day. 5th- and 6th-level picks are Ask Your GM '
        f'#{ask["arcana"]}. Spells already on your medium list ([[Haste]], [[Fly]], [[Dimension Door]], [[Teleport]]) are not worth a pick.', 'small')
    c.rated('arcane-pick', '''
5 | Grease | 1st. No spell resistance, no mind: trips foes and frees grappled allies. | lvl=1
4 | Magic Missile | 1st. Never misses; the seance boon adds +2 per missile target. | lvl=1
4 | Color Spray | 1st. Ends low-level fights. | lvl=1
4 | Mage Armor | 1st. +4 armor for hours on a medium in light armor. | lvl=1
5 | Glitterdust | 2nd. Blinds a group and reveals invisible foes. | lvl=4
4 | Web | 2nd. Area entangle and anchor. | lvl=4
4 | Scorching Ray | 2nd. 4d6 fire per ray (more rays later), +2 per ray from the boon. | lvl=4
5 | Fireball | 3rd. The classic blast; +2 per target from the boon. | lvl=7
5 | Stinking Cloud | 3rd. Nauseates a group. | lvl=7
5 | Black Tentacles | 4th. Grapples a whole area. | lvl=10
4 | Stoneskin | 4th. DR 10/adamantine for the champion. | lvl=10
4 | Wall of Fire | 4th. Blocks and burns. | lvl=10
5 | Wall of Force | 5th. Splits a fight in two. | lvl=13
4 | Cone of Cold | 5th. A big blast. | lvl=13
4 | Overland Flight | 5th. Flight for hours. | lvl=13
5 | Disintegrate | 6th. Kills or removes walls. | lvl=16
4 | Chain Lightning | 6th. A blast that skips allies. | lvl=16
4 | Dispel Magic, Greater | 6th. Area or multi-target dispel. | lvl=16
5 | Time Stop | 9th, through legendary archmage once a day. | lvl=17
4 | Wish | 9th, through legendary archmage; the material component still applies. | lvl=17
''', title='Archmage picks by sorcerer/wizard level', sort=False)
    c.h('Divine surge and energy font picks (cleric)')
    c.p(f'On a hierophant day you use the mesmerist table and add one cleric/oracle spell of each level you can cast, as divine spells with a divine focus. '
        f'Energy font (6th) adds cure spells of every level you can cast free and channels 1 + Cha times a day (Ask Your GM #{ask["font"]}). So pick '
        f'what cures don\'t cover.', 'small')
    c.rated('divine-pick', '''
5 | Bless | 1st. +1 attack and fear saves for the party. | lvl=1
4 | Shield of Faith | 1st. Deflection AC. | lvl=1
4 | Cure Light Wounds | 1st. Before 6th, when energy font adds cures free. | lvl=1
5 | Restoration, Lesser | 2nd. Removes ability damage and conditions. | lvl=4
4 | Silence | 2nd. Shuts down enemy casters (your own psychic spells ignore it, your divine picks don\'t). | lvl=4
4 | Remove Paralysis | 2nd. Frees held allies. | lvl=4
5 | Prayer | 3rd. +1 for the party and –1 for foes. | lvl=7
4 | Remove Disease | 3rd. Ends diseases. | lvl=7
4 | Searing Light | 3rd. A ray, strong against undead. | lvl=7
5 | Restoration | 4th. Ends negative levels and ability drain. | lvl=10
4 | Divine Power | 4th. Fighter BAB, Str and an extra attack: a champion buff for yourself. | lvl=10
4 | Neutralize Poison | 4th. Ends poison. | lvl=10
5 | Breath of Life | 5th. Raises a just-dead ally. | lvl=13
4 | Raise Dead | 5th. Raises the dead for a diamond. | lvl=13
5 | Heal | 6th. Full healing and condition removal. | lvl=16
4 | Blade Barrier | 6th. A deadly wall. | lvl=16
''', title='Hierophant picks by cleric level', sort=False)
