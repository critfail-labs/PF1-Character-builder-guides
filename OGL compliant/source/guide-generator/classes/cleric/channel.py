"""Cleric tome: channel energy, the feats that change it, and all 52 variant channels (cleric-variant-channeling group).

Feat summaries are from each feat's benefit text in builder-ref. The general variant channeling rule (Ultimate Magic pg. 28: how big the
channel bonus is and how much the heal or harm is reduced) is NOT in the reference files; only the per-entry effects are. Channeling Variance
(Magic Tactics Toolbox) confirms that a variant reduces the damage or healing, so the size of that reduction is an Ask Your GM item.
"""


def channel(g, ref, ask):
    c = g.chapter('Channel Energy', 'Healing bursts, channel feats, and all 52 variant channels', key='channel')
    c.bottom('Channel energy is a 30-ft. burst of 1d6, plus 1d6 every two levels after 1st (10d6 at 19th), 3 + Cha times a day. Out of combat it is free healing; in combat it '
             'falls behind the damage foes deal by about 5th level, unless you build for it. A channel build takes [[Selective Channeling]] and '
             '[[Quick Channel]] and a high Charisma. Everyone else spends channels on feats that turn them into something better: '
             '[[Channeled Shield Wall]], [[Channeled Revival]], [[Bless Equipment]], [[Turn Undead]] or [[Command Undead]].')
    c.h('How channel energy works')
    c.bullets([
        'Standard action, 30-ft. burst centered on you, 1d6 at 1st plus 1d6 every two levels (10d6 at 19th). Uses per day: 3 + Cha modifier. '
        'Will save for half against harm, DC 10 + 1/2 cleric level + Cha modifier. It doesn\'t provoke.',
        'A good cleric (or a neutral cleric of a good deity) channels positive energy: it heals the living or harms undead, chosen each time. An '
        'evil cleric channels negative energy: it harms the living or heals undead. A neutral cleric of a neutral deity chooses once, for good, '
        'and the choice also decides spontaneous cure or inflict.',
        'Healing a party and harming foes are separate uses, and the burst hits everyone in range: [[Selective Channeling]] lets you leave out up '
        'to your Cha modifier in targets (you must see them, by official FAQ).',
        'Extra uses from [[Extra Channel]] are "floating": by official FAQ they can be spent on any feat or ability that uses channel energy.',
    ], 'small')
    c.callout('tip', 'Is channel worth building for?',
              'A channel heals about 3.5 hit points per die to everyone in range. That beats a wand when four or more allies are hurt, and it is free. '
              'In a fight, a single foe usually deals more than your channel heals, so most clerics channel between fights and spend combat rounds '
              'on spells. The Channel healer and Shield of the Faith Build Paths are the exceptions.')

    c.rated('feat', f'''
5 | Selective Channeling | Leave up to your Cha modifier in targets out of the burst. Needed by anyone who channels to harm with allies nearby. Cha 13. | lvl=1
4 | Quick Channel | Channel as a move action by spending two uses. Two channels a round with a standard action. Knowledge (religion) 5 ranks. | lvl=5
4 | Channeled Revival | Full-round action, three uses: breath of life on a dead creature in channel range (official FAQ). Channel energy 6d6. | lvl=11
4 | Channeled Shield Wall | Swift action, one use: +2 deflection AC for 1 minute per level while you use a shield, and allies with shields get +2 while adjacent to you. The defender\'s feat. Channel energy 3d6. | lvl=5
4 | Turn Undead | One use: undead within 30 ft. flee as if panicked (Will negates). | lvl=1
4 | Command Undead | One use: enslave undead within 30 ft. (Will negates). The necromancer\'s army. Negative energy only. | lvl=1
4 | Extra Channel | Two more channels a day; the uses float to any channel feat. | lvl=1
3 | Improved Channel | +2 to your channel DC. Take it if you channel to harm or use Turn or Command Undead. | lvl=1
3 | Bless Equipment | Spend channel uses to add a weapon, armor or shield special ability to one item for a while. Caster level 3rd. Improved and Greater Bless Equipment cut the cost and double the duration. | lvl=3
3 | Channel Smite | Swift action, one use: add channel damage to a melee hit against a creature it can harm. Greater Channel Smite makes a pool of dice to spread across a full attack (BAB +8). | lvl=1
3 | Alignment Channel | Channel heals or harms outsiders of one alignment subtype instead. Strong in a demon or devil campaign. | lvl=1
3 | Elemental Channel | The same for one elemental subtype. | lvl=1
3 | Reviving Channel | Focus a channel on one creature below 0 hit points: it rises to 0 first, then heals. Channel energy 3d6. | lvl=5
3 | Channeling Variance | Use one variant channel three times a day (or every time, taken twice), chosen from your deity\'s domains, subdomains or areas of concern; with a variant already, channel without it three times a day. Magic Tactics Toolbox. | lvl=1; ask={ask["variant"]}
3 | Channel Surge | Full-round action, two uses: +50% healing or damage. | lvl=1
3 | Selfish Channel | +50% healing when you are the only creature healed. | lvl=1
3 | Reactive Healing | Immediate action, one use: heal yourself when an attack would drop you to 0. Needs Quick Channel or Quicken Spell. | lvl=5
3 | Channel Ray | Project the channel as a ray (ranged touch) at one target instead of a burst. | lvl=1
3 | Channeling Force | Swift action, one use: your next three weapon attacks deal extra force damage equal to your channel dice. Needs a force spell (spiritual weapon). | lvl=3
3 | Energy Channel | Swift action, one use: your weapon deals extra energy damage of twice your channel dice. Air, Earth, Fire or Water domain. | lvl=1
3 | Guided Hand | Wis instead of Str or Dex for attacks with your deity\'s favored weapon. Needs Channel Smite. | lvl=1; ask={ask["deity"]}
2 | Life Lure | One use: fascinate undead within 30 ft. | lvl=1
2 | Purifying Channel | When you heal, one excluded creature takes fire damage equal to the healing and is dazzled. Cha 15, Selective Channeling. | lvl=1
2 | Versatile Channeler | A neutral cleric can channel the other energy at –2 levels. | lvl=1
2 | Command Animals | One use: control animals (Animal domain). Command Plants does the same with Plant. | lvl=1
2 | Disrupting Fist | Two uses on an unarmed crit against undead: destroy it (Will negates). BAB +9. | lvl=12
1 | Channel Force | Aasimar: channel at one target within 30 ft. and push or pull it 5 ft. | lvl=3; ask={ask["races"]}
''', title='Channel feats')
    c.p('Many deities have a channel feat of their own that only their worshipers can take. The feat text names the deity; check yours.', 'small')
    c.rated('feat', '''
4 | Fateful Channel | Hidden Fate Goddess. Those you heal roll twice on one attack, check or save within a few rounds. Channel energy 3d6. | lvl=5
4 | Liberation Channel | Hidden Ale God. Those you heal get freedom of movement for rounds equal to your Cha modifier. Channel energy 7d6. | lvl=13
4 | Beacon of Hope | Hidden Uprising Goddess. Those you heal get +2 morale on saves, attacks, checks and skills for rounds equal to your Cha bonus. Channel energy 3d6. | lvl=5
3 | Protective Channel | Hidden Valor Goddess. Those you heal get protection from evil. Channel energy 7d6. | lvl=13
3 | Steelskin Channel | Hidden Forge God. Once a day, DR 2/– for minutes equal to your Cha modifier. Channel energy 7d6. | lvl=13
3 | Trailblazing Channel | Hidden Star Goddess. Once a day, healed creatures ignore difficult terrain for minutes. Channel energy 3d6. | lvl=5
3 | Channel Viciousness | Hidden Battle God. One use: allies\' melee weapons within 30 ft. become vicious for minutes. Channel negative energy 4d6. | lvl=7
3 | Bestow Hope | Hidden Sun Goddess. Healing lowers fear by a step. Improved Channel. | lvl=1
3 | Ki Channel | Hidden Perfection God. Healed creatures can regain ki instead. | lvl=1
3 | Seductive Channel | Hidden Revenge Goddess. Healed creatures can take extra healing equal to your Cha bonus at a penalty against your charms. | lvl=1
3 | Shatter Resolve | Hidden Undeath Goddess. Living creatures that fail the save against your harm channel are shaken. | lvl=1
3 | Bolster Undead | Hidden Undeath Goddess. Undead you heal gain channel resistance. Channel energy 6d6. | lvl=11
3 | Forceful Channel | Hidden Magic God. Once a day, a harm channel becomes force damage with a Fortitude save. Channel negative energy 7d6. | lvl=13
3 | Conversion Channel | Hidden Hell Prince. Once a day, a harm channel also heals Hidden Hell Prince\'s faithful in the area. Channel energy 7d6. | lvl=13
2 | Poisoner\'s Channel | Hidden Secrets God. Once a day, those who fail the save take –4 against poison. Channel energy 3d6. | lvl=5
2 | Clarifying Channel | Hidden Beauty Goddess. Once a day, healed creatures under a charm or compulsion get a new save. | lvl=1
2 | Channel Endurance | Hidden Storm God. Once a day, healed creatures get endure elements for 24 hours. Channel positive energy 3d6. | lvl=5
2 | Thicket Channel | Hidden Hunt God. Plants in the area grow (overgrowth). Channel energy 7d6. | lvl=13
''', title='Deity channel feats')

    c.h('Variant channeling')
    c.callout('ask', 'The general rule is not in the reference files',
              'Variant channeling (Ultimate Magic pg. 28) lets a cleric whose deity has a matching portfolio add an effect to channel energy, usually '
              'a "channel bonus" or "channel penalty". The reference files hold each variant\'s effect but not the general rule: how big the '
              'channel bonus is, how much the healing or damage is reduced, and who qualifies. Channeling Variance (Magic Tactics Toolbox) confirms '
              'that a variant reduces the healing or damage, and three variants say they "work like a standard channel (not halved)". Read the rule '
              f'in Ultimate Magic with your GM before you choose one (Ask Your GM #{ask["variant"]}).')
    c.p('Ratings weigh both halves, because you choose heal or harm each time. Variants that keep full channel (marked) are rated higher. Areas '
        'of concern are your deity\'s portfolio, which the reference files don\'t list; the domain names give a guide.', 'small')
    c.rated('variant', '''
4 | Luck | Heal: a channel bonus or a luck bonus on one d20 roll before your next turn. Harm: a channel penalty on all d20 rolls until your next turn. Both halves help in a fight. |
4 | Madness | Heal: a bonus on saves against confusion, insanity and rage. Harm: confused until the end of your next turn. Area confusion. |
4 | Rulership | Heal: a bonus on Diplomacy and the DC of allies\' charms. Harm: dazed for 1 round. Area daze. |
4 | Freedom | Heal: a bonus to escape grapples and on saves against entangle, paralysis and slow. Harm: slowed until the end of your next turn. |
4 | Monuments | Heal: a bonus on saves against speed loss and ability damage for 1 minute. Harm: staggered until the end of your next turn. Disciple\'s Doctrine. |
4 | Bravery/Valor | Heal: a new save against fear with a bonus, or a bonus to AC and charge attacks. Harm: works like a standard channel (not halved). |
4 | Revenge/Vengeance | Heal: works like a standard channel (not halved). Harm: a channel penalty on attacks until your next turn. |
4 | Undeath | Heal: works like a standard channel (not halved). Harm: heals undead more. A necromancer\'s pick. |
3 | Battle/Wrath | Heal: a bonus on weapon damage and crit confirmation until your next turn. Harm: the same as a penalty. |
3 | Protection | Heal: a bonus to AC until your next turn. Harm: a penalty to AC. |
3 | Strength | Heal: a bonus on Strength-based attacks, maneuvers and checks until your next turn. Harm: a penalty on Strength rolls and CMD. |
3 | Strategy | Heal: aid another adds your channel bonus too. Harm: no attacks of opportunity until your next turn. |
3 | Ale/Wine | Heal: ignore nauseated, sickened and poison ability damage until your next turn. Harm: nauseated for 1 round. |
3 | Pain | Heal: a bonus on saves against pain. Harm: sickened for a few rounds; at 10th, one creature is also nauseated. |
3 | Disease | Heal: heals ability damage to one score equal to your channel bonus. Harm: sickened for a few rounds; contagion on one creature at 10th. |
3 | Murder | Heal: crits add bleed. Harm: bleed equal to your channel penalty. |
3 | Sun | Heal: light goes up a step and a bonus against blindness. Harm: dazzled for 1 minute, blinded if light-sensitive. |
3 | Darkness | Heal: low-light vision, darkvision from 5th. Harm: light drops a step (more at 10th and 15th) for 1 minute. |
3 | Earth | Heal: DR 1/adamantine (+1 at 5th and every 5 levels) until your next turn. Harm: difficult terrain for 1 minute. |
3 | Air/Sky/Wind | Heal: a bonus on Acrobatics, Fly and saves against wind and air. Harm: a penalty on ranged attacks, and half speed moving toward you. |
3 | Magic | Heal: a bonus on caster level and concentration checks. Harm: concentration checks to cast until your next turn. |
3 | Cities | Heal: a bonus when flanking and to AC when flanked. Harm: every creature\'s square and reach become difficult terrain. |
3 | Journeys | Heal: a bonus to AC against attacks of opportunity. Harm: speed halved until your next turn. Disciple\'s Doctrine. |
3 | Self-Perfection | Heal: ignore one temporary condition until your next turn. Harm: a penalty to remove ongoing conditions. |
3 | Knowledge | Heal: a bonus on Knowledge and Perception. Harm: 1d2 Int damage (save negates). |
3 | Weather | Heal: a bonus on saves against electricity, sonic and wind. Harm: half the damage can be electricity or sonic. |
3 | Fire | Heal: better for fire creatures. Harm: better against cold creatures, and those who fail catch fire. |
3 | Moonlight | Heal: low-light vision and a bonus on attacks in dim light. Harm: dazzled and a penalty on attacks in dim light. Disciple\'s Doctrine. |
2 | Nightmares | Heal: a bonus on charm and compulsion saves. Harm: a penalty on concentration and saves against fear and phantasms. |
2 | Contracts/Oaths | Heal: a bonus on saves against compulsion. Harm: a penalty on those saves. |
2 | Slavery/Tyranny | Heal: ignore fatigue and exhaustion. Harm: a penalty on saves against compulsion, pain and stun. |
2 | Beauty/Love/Lust | Heal: a bonus on saves against charm and fascination. Harm: a penalty on those saves. |
2 | Art/Music | Heal: a bonus on Perform and saves against illusion, sonic and language effects. Harm: a penalty on those saves. |
2 | Death | Heal: a bonus on stabilizing and saves against death. Harm: a penalty that also reduces healing, fast healing and regeneration. |
2 | Destruction | Heal: a bonus against objects and on sunder. Harm: unattended objects take full damage. |
2 | Duty | Heal: a bonus on attacks of opportunity, bull rush and disarm. Harm: a penalty on those. Disciple\'s Doctrine. |
2 | Envy | Heal: a bonus on disarm, steal, Bluff and Sleight of Hand. Harm: each creature must try to steal from an adjacent enemy. |
2 | Fate | Heal: a bonus on one readied-action roll. Harm: a penalty on ability and skill checks for 1 minute. |
2 | Hunting | Heal: a bonus on Survival and ranged attacks. Harm: –5 on Stealth and no hiding tracks for 1 minute. |
2 | Justice/Law | Heal: lawful creatures get a bonus on Perception, Sense Motive, attacks and saves. Harm: zone of truth. |
2 | Poison | Heal: a bonus on saves against poison. Harm: 1 point of Str, Dex or Con damage. |
2 | Secrets | Heal: a bonus on Sense Motive, caster level checks and divination DCs. Harm: a penalty on saves against divination. |
2 | Trickery | Heal: a bonus on Bluff, Disguise, Sleight of Hand and Stealth. Harm: a penalty on Perception and Sense Motive. |
2 | Dreams | Heal: a new save against sleep, or a bonus while sleeping. Harm: a penalty on Perception and saves against fatigue and sleep. |
2 | Flying Creatures | Heal: a bonus on Fly and +10 ft. fly speed. Harm: a penalty on Fly and –10 ft. fly speed. Disciple\'s Doctrine. |
2 | Forge | Heal: a bonus to AC in metal armor, or repair metal objects and constructs. Harm: better against metal constructs and objects. |
2 | Farming | Heal: ignore fatigue; better for plants. Harm: better against plants, and fatigued. |
2 | Nature | Heal: better for animals and fey, and a bonus on Handle Animal. Harm: better against animals and fey. |
2 | Ocean/Sea/Water | Heal: a bonus on Climb, Swim and holding breath. Harm: better against aquatic and water creatures. |
2 | Monsters | Heal: better for aberrations, dragons, magical beasts and monstrous humanoids. Harm: a penalty against summoned creatures. |
2 | Sexuality | Heal: a bonus on Perform and Bluff or Diplomacy. Harm: a penalty on saves against charm and fascination. Disciple\'s Doctrine. |
1 | Weapons | Heal: a bonus on attacks with your deity\'s favored weapon. Harm: a penalty for those using manufactured weapons. |
''', title='Variant channels', sort=True)
