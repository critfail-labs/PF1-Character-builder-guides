"""Cleric tome: all 35 cleric archetypes, rated. Summaries were written from each archetype's text in builder-ref."""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 35 cleric archetypes, rated, with what each one gives up', key='archetypes')
    c.bottom('Most cleric archetypes trade a domain, channel energy or a spell slot for a theme. Four are worth building around: the '
             '[[Ecclesitheurge]] (no armor, but it can prepare its primary domain\'s spells in every slot), the [[Herald Caller]] (spontaneous '
             'summons and free Augment and Superior Summoning), the [[Undead Lord]] (a free undead companion and Command Undead) and the '
             '[[Divine Scourge]] (witch hexes for channel energy). The cleric with no archetype is the default and is never wrong.')
    c.p('The Replaces column comes from the reference files. Two archetypes can be combined only if they do not replace or change the same '
        'class feature. "One domain" means you give up your second domain, its powers and its spells.', 'small')
    c.rated('archetype', f'''
5 | Ecclesitheurge | No armor or shields, and a vow: wearing them stops your spells and powers. In return you can prepare spells from your primary domain in any slot, swap your secondary domain\'s spell list each day for another your deity grants, bless an ally as a standard action (+2 on one kind of roll, longer with a channel), and gain a wizard-style bonded holy symbol at 3rd. The best pure caster cleric. |
5 | Herald Caller | One domain, no medium armor or shields, 4 + Int skills. Convert any prepared spell into a summon monster of its level or lower, Augment Summoning free at 4th and Superior Summoning at 8th, and channel always reaches your summons. Summons must fit your deity. |
4 | Undead Lord | Death domain only (Undead subdomain if available). A corpse companion (a skeleton or zombie with HD up to your level, no control needed), Command Undead free, a channel feat at 10th and +50% healing on undead from 8th. |
4 | Divine Scourge | Curse subdomain only. Witch hexes in place of channel energy: one at 3rd and every 4 levels (misfortune, evil eye, slumber, cursed wound and more), major hexes from 11th, with Wis for the DC. |
4 | Theologian | One domain, but its powers work at +2 levels and you can prepare its spells in normal slots. From 5th, one domain spell a time gets a free metamagic feat (Extend, Silent, Still and others), more every 5 levels. |
4 | Evangelist | One domain, no medium armor or shields. Bardic performance through preaching (countersong, fascinate, inspire courage; inspire greatness at 9th, inspire heroics at 15th) with Perform (oratory). Channel energy tops out at 7d6, and spontaneous casting becomes command, enthrall, suggestion and other compulsions. |
3 | Divine Paragon | Deific Obedience free, with boons at 5th, 11th and 14th. Your second domain gives only its spells; you pick evangelist, exalted or sentinel boons in place of its powers. Same alignment as your deity, and you must perform the obedience daily. | ask={ask["obedience"]}
3 | Crusader | One domain, one fewer spell per level. Martial bonus feats at 1st, 5th and every 5 levels (Heavy Armor Proficiency, Weapon Focus, Shield Focus, later Weapon Specialization and Improved Critical with your deity\'s weapon). Legion\'s blessing at 8th: a touch spell on several allies by sacrificing a spell three levels higher. |
3 | Hidden Frontier Pilgrim | Must take Chaos, Community, Liberation, Luck, Travel or Weather (or a listed subdomain). Light armor only. Caravan bond: your domain powers work on your traveling companions at 30 ft., as if they were you. Blessing of the harrow at 8th. Strong with Luck and Travel. | replaces=replaces domains (a variant), medium armor and shield proficiency, one 8th-level domain power
3 | Merciful Healer | Healing domain only; positive channel that can\'t harm undead. Heal and cure without provoking, and remove fatigue, shaken, sickened and worse conditions with each channel from 3rd. The best dedicated healer. |
3 | Separatist | Loses proficiency with your deity\'s weapon. Your second domain can be one your deity doesn\'t grant, at –2 levels. The way to get a domain your god lacks. |
3 | Angelfire Apostle | Good or neutral, positive channel, no medium armor, one fewer spell per level. Extra Channel free; channel dazzles nongood creatures; from 5th, two channels cast a restoration spell (lesser restoration, then remove disease, breath of life at 11th, heal at 13th and more); cleansing flames from 9th. A healer who channels a lot. |
3 | Cloistered Cleric | One domain, one fewer spell per level, light armor and a few simple weapons. 4 + Int skills, half your level on Knowledge checks (untrained too), aid another at 30 ft. from 3rd, Scribe Scroll at 4th. A scholar-priest. |
3 | Blossoming Light | Good only, no armor or shields. No domain spell slots, but channel 5 + Cha times a day plus one every 2 levels, a channel that also burns chaotic evil outsiders, and daylight from 7th. A channel specialist. |
3 | Sacred Attendant | One domain, no light or medium armor. A dodge bonus to AC unarmored (+1, rising to +6), channel can heal Charisma damage, and buffs to Charisma checks. |
3 | Hidden Priest | Disguise your casting as arcane magic with a skill check, and other concealment tricks. Replaces a 1st- and an 8th-level domain power. For a campaign where your faith is outlawed. | replaces=replaces one 1st-level and one 8th-level domain power (your choice)
3 | Idealist | Spontaneously cast three extra spells tied to your deity\'s home plane (for example Heaven: sanctuary, discern lies, holy word). Channel overlays your deity's plane for a few rounds instead of healing. Loses healing channel. |
3 | Divine Strategist | One domain. Act in every surprise round and add half your level to initiative (allies get a quarter), and help other divine casters with caster level and concentration. Loses channel energy. |
3 | Triadic Priest | One domain, but more powers and ritual spells while within 10 ft. of two bonded allies; share teamwork feats with them; a coven hex or Allied Spellcaster free. Hard to keep the bond at the table. |
2 | Cardinal | Light armor, no shields, 6 + Int skills and political class skills, but only one domain and 1/2 BAB. A face and intrigue character. |
2 | Roaming Exorcist | One domain, no medium armor or shields, positive channel only, 4 + Int skills. Bonuses to find haunts, possession and incorporeal foes. For a horror campaign. |
2 | Stoic Caregiver | One domain, positive channel only. Healing also gives partial resistance and Heal bonuses for children and expectant mothers. Niche. |
2 | Foundation of Faith | No channel energy. Con to CMD, Con to concentration, fast healing on stone. A sturdy caster but channel is a big loss. |
2 | Scroll Scholar | Half your level on one Knowledge skill (more every 5 levels) and scroll and item lore. Replaces a 1st-level domain power. MathFinder Society Field Guide. |
2 | Lawspeaker | Lawful, Law domain only. Two channel uses for truth-revealing spell-likes: calm emotions, zone of truth, discern lies, true seeing (self) and more. |
2 | Hidden Crusader Land Priest | One domain, heavy armor. Bonus teamwork or Alignment Channel feats at 4th and 8th and bonuses against demons. For a Hidden Demon Rift campaign. |
2 | Hidden Hell Prince Advocate | Hidden Hell Prince and Trickery only, one domain. A viper familiar, and Profession (barrister) in place of Bluff and Diplomacy. |
2 | Iron Priest | Channel affects robots and clockwork constructs but not undead; make whole as a spontaneous spell. For a technology campaign. |
2 | Forgemaster | Dwarf. Artifice domain only. Runes on weapons and armor, +1 caster level on spells that target gear. Loses channel energy. | ask={ask["races"]}
2 | Crashing Wave | Hidden Storm God only. A balanced channel that both harms and heals, Aquan as a bonus language. Loses normal channel energy. |
2 | Demonic Apostle | Drow-flavored: one domain (Chaos, Evil or Demon), a familiar that becomes a quasit at 7th, and a demonic channel that hurts lawful and good creatures. Evil only. |
2 | Fiendish Vessel | Alignment matches your fiendish patron, Daemon, Demon or Devil subdomain. Channels evil that heals evil creatures and debilitates good ones. |
2 | Elder Mythos Cultist | Chaotic, one domain (Chaos, Madness or Void), Cha casting, Knowledge bonuses. Loses three channel increases and spontaneous cures. For a horror campaign. |
2 | Appeaser | Not evil, but worships an evil god and has an evil aura. No domain; a once-a-day domain power for Charisma damage. Positive channel at –4 levels from 5th. |
1 | Channeler of the Unknown | An ex-cleric archetype: when your deity abandons you, keep casting with one fewer slot per level and channel entropy that harms everything. Only after a fall. |
''')
