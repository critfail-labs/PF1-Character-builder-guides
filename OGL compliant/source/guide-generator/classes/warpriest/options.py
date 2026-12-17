"""Warpriest tome: archetypes."""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 18 warpriest archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('Bonus feats, sacred weapon and fervor are the warpriest\'s best features, so an archetype must pay for any it takes. The Sacred Fist '
             'trades armor and sacred weapon for a monk\'s flurry and AC; the Hidden Imperial Province Arsenal Chaplain trades channel energy and sacred armor for '
             'fighter weapon training. Most others are for a theme or a campaign. The warpriest with no archetype is the default.')
    c.p('The Replaces column comes from the reference files. Two archetypes can be combined only if they do not replace or change the same '
        'class feature.', 'small')
    c.rated('archetype', f'''
4 | Sacred Fist | A monk\'s flurry of blows (with warpriest BAB), monk unarmed damage by warpriest level, Wis and a dodge bonus to AC and CMD unarmored, blessed fortitude (Fortitude evasion) at 3rd, bonus style feats at 6th, 12th and 18th, and a ki pool at 7th. Keeps fervor, blessings, spells and channel energy. No armor or shields. |
4 | Hidden Imperial Province Arsenal Chaplain | War blessing only, but it grows: [[Quicken Blessing]] (War) free at 7th, War Mind at 30 ft. at 13th, two targets at 16th and any number at 19th. Fighter weapon training for sacred weapons from 5th. Sacred weapon dice stay at 1d6, so it suits big weapons. Loses channel energy and sacred armor. |
3 | Shieldbearer | [[Improved Shield Bash]] free at 1st; shields are sacred weapons; enhance your shield with sacred shield from 4th. Its sacred weapon enhancement starts at 7th instead. The sword-and-board archetype. |
3 | Champion of the Faith | Smite your opposed alignment from 4th: Cha to attack, your level to damage, bypasses DR, deflection AC against the target; once a day plus one per 4 levels. Sacred weapons count as your alignment for DR from 4th, and add holy (or another) 1/day from 12th. Loses sacred weapon enhancement, channel energy and the 3rd-level bonus feat. Wants Cha. |
3 | Divine Commander | A mount that advances as a druid\'s animal companion at your level, blessed with a template at 6th; teamwork feats shared with allies from 3rd. Loses both blessings and four bonus feats. The mounted build. |
3 | Feral Champion | Claws on both hands that use sacred weapon damage and enhancement, and wild shape from 7th (level –3, no elemental or plant forms). Must take Animal and gets no second blessing. Loses sacred armor. |
3 | Cult Leader | 4 + Int skills with Stealth, Bluff and Disguise as class skills, sneak attack +1d6 per 3 levels from 3rd, enthrall for two fervor uses, hide in plain sight at 12th. Light armor and a short weapon list. Loses focus weapon, channel energy and four bonus feats. An infiltrator. |
3 | Divine Champion | [[Deific Obedience]] free at 3rd with sentinel boons; +2 attack and damage against followers of an enemy faith from 6th; fervor casts boon spell-like abilities from 9th. Loses five bonus feats. Depends on your deity\'s obedience (Ask Your GM #{ask["obedience"]}). |
3 | Sixth Wing Bulwark | Hidden Vengeance Angel only. Tower shield proficiency, Shield Focus free, and a sacred shield that gives DR and fire resistance and can fly to protect an ally; swap places with an ally at 12th. A defender. | replaces=replaces focus weapon, sacred weapon, bonus feats at 6th, 12th and 18th, changes proficiencies and sacred armor
2 | Proselytizer | A social warpriest: charm and suggestion spells added to the list, sacred weapon damage becomes nonlethal. Loses heavy armor, martial weapons, sacred armor and the 3rd-level bonus feat. |
2 | Forgepriest | One blessing, [[Craft Magic Arms and Armor]] at 3rd, item creation feats as bonus feats, +1 sacred weapon or armor enhancement on items you made (two fervor uses). Loses channel energy and two bonus feats. |
2 | Hidden Ancient Imperium Magistrate | One elemental blessing; spontaneous summon monster for elementals (one fervor use makes it a standard action lasting minutes); Elemental Channel at 4th. |
2 | Liberty\'s Blade | Liberation blessing only; devilbane on sacred weapon and devil-defiant on sacred armor; channel energy heals half but frees allies like liberating command. A devil-hunter. |
2 | Proclaimer | Not evil. Fervor damages evil outsiders around you as a swift action and pushes them back. Loses sacred armor, channel energy and fervor healing. A demon-hunter. |
2 | Fist of the Hidden Five-Claw Order | Lawful, worships a Hidden Five-Claw Order deity, must take Law and Hidden Five-Claw Order. Detect chaos at 3rd; Alignment Channel against chaotic outsiders at 6th; an aspect of law at 20th. Loses three bonus feats and aspect of war. |
2 | Calamity Caller | Elf only. At-will calamity: 1d6 + 1d6 per 2 levels in a 5-ft. square within 30 ft. (save for half), with stronger effects a few times a day; must take a disaster blessing. Loses focus weapon, sacred weapon, all bonus feats and aspect of war. A caster, not a warrior. |
2 | Mantis Zealot | Hidden Mantis God and lawful evil only. Sneak attack +1d6 at 4th and every 4 levels (in place of sacred weapon), and sacred reflexes (uncanny dodge, later evasion) in place of sacred armor. Light armor only, no shields; sawtooth sabre proficiency. |
1 | Disenchanter | Bonus feats only from a short list of save and counterspell feats; a channel that adds to saves against spells. Gives up the combat feats that make the class strong. |
''')
