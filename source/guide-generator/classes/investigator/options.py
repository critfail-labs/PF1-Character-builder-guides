"""Investigator tome: all 37 investigator archetypes, rated, with what each replaces.

Replaced features are from each archetype's record in builder-ref (repl_f) and its text (dump in /tmp/inv/arch.txt). Studied combat,
studied strike and inspiration are the class's core, so an archetype that trades them away pays a high price; one that trades only
poison lore, poison resistance, trapfinding, trap sense or swift alchemy costs almost nothing.
"""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 37 investigator archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('The [[Empiricist]] is the best general archetype: it costs only poison features, swift alchemy and the capstone, and makes '
             'Intelligence your Perception, Sense Motive, Disable Device and Use Magic Device score. For a caster, the [[Questioner]] (bard spells) '
             'and [[Psychic Detective]] (psychic spells) trade alchemy for a spontaneous list. The [[Star Watcher]] is the only way to throw a '
             'studied strike, and the [[Mastermind]] the best face. Most others are cheap themes for one campaign.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature. Archetypes tied to one place or campaign are Ask Your '
        f'GM #{ask["regional"]}.', 'small')
    R = f'ask={ask["regional"]}'
    c.rated('archetype', f'''
5 | Empiricist | Int instead of the usual ability for Disable Device, Perception, Sense Motive and Use Magic Device (and Diplomacy to gather information) at 2nd; +2 (later +4) on Will saves to disbelieve illusions at 4th, immunity at 16th; master intellect at 20th: inspiration on every skill and ability check, initiative included. | replaces=poison lore, poison resistance, swift alchemy, true inspiration
4 | Questioner | Spontaneous arcane spells from the bard list, Int-based, as a bard of your level (cantrips included); +1 on trained Knowledge at 2nd rising to +6, eidetic recollection free at 5th; free inspiration on Stealth. No discoveries. | replaces=alchemy, poison lore
4 | Psychic Detective | Spontaneous psychic spells (psychic list to 6th plus a few detective spells), Int-based, as a bard of your level; a phrenic pool and one amplification at 3rd; saves against psychic magic. No discoveries. | replaces=alchemy, poison lore, poison resistance, swift alchemy, talent at 3rd
4 | Mastermind | Free inspiration on Diplomacy and Intimidate (not Linguistics or Spellcraft); a quiet word lets an ally use your ranks on a Diplomacy or Intimidate check (more skills at 12th); spend inspiration to penalize an attack against you at 4th; immune to divinations that allow a save at 9th. | replaces=trapfinding, trap sense, swift alchemy, talent at 9th
4 | Star Watcher | Horoscopes in place of extracts (keyed to one willing creature each); Knowledge (geography) for Sense Motive; starknife proficiency (not rapier). Shooting star lets studied combat and studied strike work with a thrown starknife: the only thrown studied strike. | replaces=trapfinding, trap sense, swift alchemy
4 | Jinyiwei | Casts as an inquisitor of your level (Wisdom spells) in place of alchemy; Wis adds to the pool instead of Int; half level on Sense Motive and on spotting forgeries, disguises and hidden things; judgment as an inquisitor 3 levels lower at 4th, a second at 11th, a third at 19th. | replaces=alchemy, trapfinding, trap sense, swift alchemy; {R}
4 | Infiltrator | Disguise in 1d3 minutes with smaller penalties at 1st; voice mimicry at 2nd; disguise self and polymorph extracts last as if you were 2 levels higher and give +10 on Disguise as a specific person. | replaces=trapfinding, poison lore, poison resistance
3 | Sleuth | No alchemy: a luck pool equal to Cha that refills on natural 20s and good inspiration rolls while investigating, spent on deeds (daring, evasion on a save, +2 initiative at 1st; borrowed strike talents, speed at 4th; more later). | replaces=alchemy, swift alchemy; ask={ask["luck"]}
3 | Steel Hound | One firearm and the sap and rapier; Amateur Gunslinger and Gunsmithing at 2nd with a battered gun; blind shot (ignore concealment) at 4th; Extra Grit or Rapid Reload as talents, gunslinger deeds as talents at 11th. Studied combat stays melee only. | replaces=weapon and armor proficiencies, poison lore, swift alchemy; ask={ask["firearms"]}
3 | Conspirator | Free inspiration on Bluff, Disable Device, Disguise, Intimidate and Sleight of Hand instead of Knowledge, Linguistics and Spellcraft; sense when you are watched at 3rd; anti-scrying tricks later. | replaces=trapfinding, inspiration (altered), trap sense, talent at 7th
3 | Cipher | Stealth and Disguise specialist: free inspiration on Disguise, Escape Artist, Knowledge (local), Sleight of Hand and Stealth; inattention blindness at 1st; harder to divine, evasive, and foes forget you are a threat. Loses Bluff, Diplomacy, Intimidate and Perform. | replaces=trapfinding, poison lore, poison resistance, trap sense, swift alchemy, several talents
3 | Hallucinist | A hallucinogen (works as a mutagen) for psychedelic senses; share hallucinations at 3rd; study one more foe at once at 6th and every 3 levels. Costs several talents. | replaces=trapfinding, trap sense, poison features, keen recollection, talents at 3rd, 5th, 7th, 9th, 11th and 15th
3 | Profiler | Half level on Sense Motive and free inspiration on it; predict a known creature\'s movements; discern next of kin for one inspiration at 4th; exploit groups at 7th. | replaces=trapfinding, poison features, trap sense, swift alchemy, talent at 7th
3 | Cryptid Scholar | Wis also adds to monster-lore Knowledge checks; share insights and direct allies against a monster\'s weakness. Gives up studied combat and studied strike: a support investigator. | replaces=poison lore, poison resistance, studied combat, studied strike
3 | Bonded Investigator | A familiar at 2nd (as a wizard\'s) that shares extracts and draws on your inspiration at 4th. Studied strike starts at 6th. | replaces=poison features, studied strike at 4th, talent at 7th
3 | Spiritualist | No alchemy: comprehend languages, detect secret doors and identify (1-minute casting) at 1st, more spell-like divinations with level; reroll a failed save at 3rd; spirit aid in combat at 4th. | replaces=alchemy, poison features, trap sense, swift alchemy
3 | Ruthless Agent | Any nongood. Free inspiration on Intimidate, Knowledge and Sense Motive, but never on attacks or saves; half level on Intimidate; interrogate at 3rd; discern lies at 7th; compel obedience at 11th. | replaces=trapfinding, trap sense, swift alchemy, talents at 7th, 11th and 17th
3 | Natural Philosopher | Handaxe, kukri, shortbow, throwing axe and whip; Survival as a class skill; nature-focused inspiration; track; herbalism at 3rd. | replaces=weapon and armor proficiency, trapfinding, trap sense, talent at 3rd
3 | Forensic Physician | Free inspiration on Heal and half level on it; medical deductions. A cheap theme. | replaces=trap sense, talents at 3rd and 5th
3 | Hidden University City Inspector | Interrogation and lie-spotting; keen mind at 3rd; perceptive tracking forced at 3rd; relentless pursuit at 5th. | replaces=trapfinding, trap sense, poison features, swift alchemy, talent at 5th; {R}
3 | Toxin Codexer | Prepare poisons in extract slots; modify toxins at 3rd. For a poisoner. | replaces=trapfinding, talent at 3rd, keen recollection, trap sense
3 | Cult Hunter | Sense madness; saves against compulsions and poisons; planar lore; studied combat +1 against your chosen cult (–1 against others) and d8 studied strike against it. | replaces=trapfinding, poison features, trap sense, swift alchemy, talents at 7th and 13th
2 | Antiquarian | Relic magic (trinkets as a formula book), item lore, curse resistance at 2nd, swift search at 4th. | replaces=poison lore, poison resistance, swift alchemy; {R}
2 | Cartographer | Studied terrain: a sketched map gives free inspiration on movement skills there; geographic lore; swift travels at 4th. A wilderness theme. | replaces=poison features, keen recollection, swift alchemy
2 | Engineer | Custom mechanisms that hand your inspiration die to anyone; construct lore at 3rd. | replaces=trapfinding, poison lore, poison resistance, trap sense
2 | Hidden Name 160 Demolitionist | Improved Sunder free at 2nd; ricochet attacks off walls at 3rd; difficult terrain at 6th. Studied strike grows every 4 levels instead of 2. | replaces=poison features, talents at 3rd and 9th; {R}; eitr=2:Improved Sunder is folded into Powerful Maneuvers: agree what it grants. ASK YOUR GM.
2 | Guardian of Immortality | Half level on Sense Motive at 2nd; Endurance and desert survival; spot forgeries at 7th; sense teleportation at 13th. | replaces=poison features, talents at 7th and 13th; {R}
2 | Skeptic | Find haunts easily; suspect hoaxes; harm a possessing spirit at 7th. For a haunted campaign. | replaces=trapfinding, poison resistance, swift alchemy, talent at 7th
2 | Hidden Law Monitor Arbiter | A bonus mediating language; diplomacy between enemies; protection from language effects. | replaces=trapfinding, poison lore, poison resistance, trap sense; {R}
2 | Malice Binder | No alchemy: sympathetic tokens that shake, hinder, entangle or track a target; Improved Steal at 1st; inspiration on Knowledge (arcana), Spellcraft, Sleight of Hand and Survival. | replaces=trapfinding, trap sense, alchemy, poison features
2 | Lamplighter | Light a lamp as a move action; burn extracts in a lantern for light spells at 2nd; free inspiration on initiative at 3rd. Loses Perform and Profession. | replaces=poison features, keen recollection, trap sense
2 | Gravedigger | Simple weapons and scythes, fights with tools; extracts but no other alchemy; occultist object reading on remains, focus powers as talents, a grave lamp implement. | replaces=weapon and armor proficiencies, trapfinding, trap sense, poison features, swift alchemy
2 | Scavenger | Gadgets in place of extracts (same effects); jury-rig devices; construct mastery. For a clockwork campaign. | replaces=poison lore, poison resistance
2 | Portal Seeker | Find and use portals; resist teleportation at 2nd; ephemeral portals at 4th. Gives up studied strike. | replaces=trapfinding, poison features, studied strike
2 | Dread Investigator | Undead and embalming extracts, but inspiration starts at 4th and studied combat at 7th, with 1d6 less studied strike. | replaces=poison features, talents at 7th, 13th and 19th
2 | Reckless Epicurean | Identify potions, poison resistance against all bad drinks, an experimental potion once a day at 5th. | replaces=trapfinding, talents at 5th and 13th
1 | Majordomo | No alchemy: paperwork, delegation and estate management. For an intrigue campaign at court. | replaces=trapfinding, alchemy, swift alchemy, trap sense
''')
    c.callout('tip', 'Which archetypes combine?',
              'Legal pairs worth knowing: empiricist with conspirator, forensic physician or toxin codexer; steel hound with conspirator; '
              'mastermind with bonded investigator. Pairs that don\'t work: the empiricist with the mastermind, steel hound, questioner, '
              'infiltrator or psychic detective (each also takes poison lore or swift alchemy); the questioner, mastermind and conspirator with '
              'each other (all change inspiration); and any two that replace or change alchemy (questioner, psychic detective, jinyiwei, '
              'sleuth, star watcher, spiritualist and others).')
