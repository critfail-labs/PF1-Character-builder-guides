"""Vigilante tome: archetypes, and the talents that only an archetype can take. Notes are written from each archetype's full text in builder-ref
(text/archetypes.json); the Replaces column is written by hand from that text because the repl field is uneven (split level lists)."""


def archetypes(g, ref, ask):
    n = len(ref.archetypes('vigilante'))
    c = g.chapter('Archetypes', f'All {n} vigilante archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('[[Warlock]] (magus casting from the sorcerer/wizard list and mystic bolts) is the strongest archetype. [[Zealot]], [[Cabalist]] '
             'and [[Magical Child]] are the other casters. [[Wildsoul]] keeps your specialization and adds animal powers; [[Mounted Fury]] gets '
             'a full-level mount; [[Half-Elf Double Scion]] replaces nothing. Casting archetypes give up five vigilante talents and your '
             'specialization: no avenger BAB and no hidden strike.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature. Archetypes tied to a region, faith or Adventure Path '
        f'are Ask Your GM #{ask["ap"]}; race-locked ones say so. Count from the reference files: {n}.', 'small')
    A = f'ask={ask["ap"]}'
    R = f'ask={ask["races"]}'
    c.rated('archetype', f'''
5 | Warlock | Casts arcane spells as a magus (Int, spellbook, 1st- to 6th-level sorcerer/wizard spells, no failure in light armor). Mystic bolts: at-will 1d6 (+1 per 4 levels) energy attacks in melee or to 30 ft., used like light weapons in a full attack or two-weapon fighting (no Str to damage, by the FAQ); one becomes a touch attack at 3rd, all at 5th. Warlock talents (arcane striker, elemental armor, familiar). 4 + Int skills. | replaces=Specialization, unshakable, vigilante talents at 4th, 8th, 10th, 14th, 16th. Alters class skills, skill ranks, armor
4 | Zealot | Casts divine spells as an inquisitor (Wis, 1st to 6th level, spontaneous), proficiency with the deity\'s favored weapon, an inquisition at vigilante level, and zealot talents (smite, channel energy, harsh judgement). 4 + Int skills. | replaces=Specialization, vigilante talents at 4th, 8th, 10th, 14th, 16th. Alters class skills, skill ranks, weapons; ask={ask["deity"]}
4 | Cabalist | Casts arcane spells as a magus from the witch list (Int, spellbook, up to 6th level). Spill blood: bleed equal to your level with piercing or slashing attacks on an unaware, allied-seeming or Dex-denied foe. Bloodbound spell (–1 or –2 saves for bleeding foes) at 5th, bloody horror at 11th, blur and greater invisibility at 17th. Cabalist talents (familiar, living shadow, shadow jump). No medium armor; 4 + Int skills. | replaces=Specialization, appearances, vigilante talents at 4th, 8th, 10th, 14th, 16th. Alters class skills, skill ranks, armor
4 | Wildsoul | Keeps your specialization and picks a course: arachnid (stalker sense, webs as tanglefoot bags, web-swinging), falconine (perfect fall, eagle eye, 40-ft. fly at 12th, a diving attack), ursine (claws, bite, natural armor, bear form) or feline (scent, uncanny dodge, mad rush, defensive roll). Obvious animal powers impose –10 on social Disguise. | replaces=Vigilante talents at 2nd, 6th, 12th, 18th. Alters specialization
4 | Mounted Fury | A mount as a druid\'s animal companion at full vigilante level, avenger talents (without avenger BAB) or teamwork feats in place of talents, +4 on mounted charges with no AC penalty at 6th, doubled threat range and a free maneuver on a mounted charge at 12th. Changing always takes 1 minute (no quick change). | replaces=Specialization, vigilante talents at 6th, 12th. Alters class skills, dual identity, vengeance strike; ask={ask["mount"]}
4 | Magical Child | Casts as an unchained summoner (Cha, spontaneous, summoner list without eidolon spells, 1st to 6th level), a familiar that becomes an improved familiar at 3rd and shares your appearance abilities, and transformation sequence free. No medium armor; 4 + Int skills. | replaces=Specialization, vigilante talents at 4th, 8th, 10th, 14th, 16th. Alters class skills, skill ranks, armor, appearances
4 | Half-Elf Double Scion | Replaces nothing: your two identities are your elf and human sides (one alignment). Adds three talents to your list: elven weapon command (elven weapons as martial, Weapon Focus), slick step (move 10 ft. without provoking) and arrogant strike (auto-confirm crits for a round, 10th). Half-elf only. | replaces=Nothing. Alters dual identity; {R}
3 | Brute | In vigilante identity you grow one size, use vigilante level as BAB (+1 to +3 melee from 5th), but take –2 AC and can\'t use most Int, Dex or Cha skills. Limited hours, fatigue afterwards, a forced change in danger, and a risk of attacking allies. Good Fort, poor Ref and Will. Brute talents (heavy punches, awesome blow). | replaces=Specialization, vengeance strike. Alters dual identity, saves, proficiencies, talents; ask={ask["brute"]}
3 | Mutated Defender | Avenger BAB (vigilante level as BAB) and a mutant deformity that vanishes in your social identity, plus mutant talents: eidolon evolutions (repeatable), detect thoughts, elemental ray. Not an avenger for avenger-only talents. | replaces=Specialization. Alters vigilante talents
3 | Chu Ye Enforcer | Improved Unarmed Strike with +1/2 level damage at 1st, alter self (giant form I and II later) at 4th, a gore at 6th, and a 180-ft. 4d6 (8d6) fire beam as a swift action, level times a day, from 12th. Non-good vigilante alignment. | replaces=1st-level social talent, vigilante talents at 4th, 6th, 12th, 14th, 18th. Alters dual identity; {A}
3 | Darklantern | Elf only. Your vigilante identity is a drow: +2 Dex and Cha, darkvision, drow spell-likes and spell resistance 6 + level at 4th, but light blindness, a chaotic evil vigilante alignment and Will saves to change back. | replaces=1st-level social talent, 4th-level vigilante talent. Alters dual identity; {A}
3 | Dragonscale Loyalist | Hidden Dueling School dueling sword proficiency, a full round in the surprise round (then staggered) at 3rd, a house bonus feat at 5th, perceive betrayal at 11th, and conqueror\'s wrath (full attack while moving your speed) at 17th. Noble social identity. | replaces=1st-level social talent, unshakable, appearances. Alters social talents; {A}
3 | Splintersoul | Quick change at 3rd and immediate change at 7th, ignoring their levels. From 7th, revealing your vigilante identity with immediate change lets you use startling appearance on a foe that didn\'t know your identity, and frightening and stunning appearance Cha times a day. No vigilante talents in your social identity. | replaces=Unshakable. Alters social talents at 3rd and 7th, dual identity, appearances
3 | Teisatsu | Stalker only, ninja weapons, no shields. A ninja\'s ki pool at 2nd, and ki powers or ninja tricks as talents instead of rogue talent. | replaces=Proficiencies, 2nd-level vigilante talent. Alters specialization, talents
3 | Serial Killer | Stalker only, evil vigilante. Slayer studied target (3 levels lower) at 4th, a nonmagical charm hex at 5th, an assassin\'s death attack at 6th, quiet death at 12th and swift death at 17th; hidden strike counts as sneak attack for prerequisites. Loses many talents. | replaces=Unshakable, appearances, vigilante talents at 4th, 6th, 12th, 14th, social talents at 7th, 9th, 19th. Alters specialization
3 | Ferocious Hunter | Half-orc only. Signature weapon at 2nd for a falchion, greataxe or orc weapon whatever your specialization, Improved Critical with it at 8th (vigilante level as BAB for Critical Focus chains), and more rounds of orc ferocity. | replaces=Unshakable, vigilante talents at 2nd and 8th. Alters dual identity; {R}
3 | Masked Maiden | Avenger only. Hidden Maiden Guard plate free (battered) with proficiency, and the fighter\'s armor training from 3rd and armor mastery at 19th. Starts each day in social identity and may be forced to change; –2 on Cha checks and no morale bonuses in vigilante identity. | replaces=Seamless guise, social talents at 3rd, 7th, 11th, 15th, 19th. Alters proficiencies, dual identity; {A}
3 | Psychometrist | No spells, but occultist implements and focus powers from 2nd (one more school at 6th, 12th and 18th), mental focus 1/2 level + Int, object reading, and Psychic Sensitivity. | replaces=1st-level social talent, unshakable, vigilante talents at 2nd, 6th, 12th, 18th. Alters class skills, vengeance strike
3 | Avenging Beast | Casts divine spells as a hunter (Wis) plus a witch patron\'s spells, and wild shape into your mask\'s animal (beast shape I only) from 5th. 4 + Int skills. | replaces=Specialization, appearances, vigilante talents at 4th, 8th, 10th, 14th, 16th. Alters class skills, skill ranks, dual identity
3 | Gunmaster | All firearms, gunsmith and a battered gun at 1st, +1 attack and damage with firearms at 5th and every 4 levels, gunmaster talents (deadeye, gunmaster initiative, lightning reload, nimble at 4th). No martial weapons or medium armor. | replaces=Specialization, unshakable. Alters proficiencies, talents
2 | Hidden Halfling Railroad Harvester | Aid another to allies in your crop gives +3 (to +6); share a teamwork feat with your crop from 2nd (Stealth Synergy free); Bluff to deflect suspicion. Counts as a stalker for talents but has no hidden strike. Chaotic good vigilante. | replaces=Specialization, 1st-level social talent, 2nd-level vigilante talent. Alters dual identity; {A}
2 | Faceless Enforcer | Heavy armor proficiency (no shields), faster donning and no armor check penalty on stealth skills, a fictional third identity at 5th, +4 Intimidate against lone foes at 6th. Changing means donning armor: no quick change. | replaces=Vigilante talents at 2nd and 6th, social talents at 5th, 11th, 17th. Alters proficiencies, dual identity; {A}
2 | Experimenter | An alchemist\'s mutagen, alchemical discoveries for it in place of talents, Brew Potion, lore master and Craft Construct. No martial weapons, medium armor or shields, and stress can trigger a confused mutagen fit. | replaces=Specialization, 1st-level social talent, unshakable, appearances. Alters class skills, proficiencies
2 | Agathiel | Neutral good (within one step). Your vigilante identity is an animal form (beast shape I abilities at 4th, rising to IV at 16th) and Aspect of the Beast at 2nd. Can\'t use hands in animal form. | replaces=Vigilante talents at 2nd, 4th, 8th, 12th, 16th. Alters dual identity; {A}
2 | Hangman | Stalker only. A noose used as net or whip that grapples (Improved Grapple), zone of truth on a grappled foe, Chokehold at 5th, and suffocation at 17th. | replaces=Unshakable, vigilante talents at 2nd and 4th, appearances. Alters proficiencies, specialization
2 | Imperial Agent | Slander (lower the public\'s attitude to a target), +1/2 level on Bluff and Intimidate outside combat, and a false-flag identity that blames a faction. | replaces=Social talents at 1st and 5th, unshakable; {A}
2 | Hidden Current | Many guises on land at 1st, +5 Stealth when moving between land and water, and dimension door between sea and land at 11th. An aquatic campaign archetype. | replaces=1st-level social talent, 2nd-level vigilante talent, frightening appearance; {A}
1 | Hidden Name 178 Thought-Killer | Cut out your tongue to change identities (no speech, so no verbal spells), silent communication, protection from mind reading, and thought-scent. A Hidden Secrets God cult archetype. | replaces=Social talents at 2nd and 6th, vigilante talents at 7th and 15th; {A}
''', extra='replaces', sort=True)
    c.callout('warn', 'What a casting archetype costs',
              'Warlock, zealot, cabalist, magical child and avenging beast give up five of your ten vigilante talents and your specialization: '
              'BAB stays 3/4 and there is no hidden strike. They also drop to 4 + Int skills. In return you get six levels of casting on the '
              f'magus or inquisitor schedule (1st-level spells at 1st, 6th-level at 16th). Caster level is Ask Your GM #{ask["spells"]}.')

    c.h('Archetype-only talents')
    c.p('These talents are printed in the archetype texts, not in the talent group, so they are rated here. Only that archetype can take them '
        '(Past Your Limits can open one at 20th with the GM\'s approval).', 'small')
    c.table(['Rating', 'Archetype', 'Talent', 'What it does'], [
        ['5', 'Warlock', 'Arcane striker', 'Arcane Strike free; at 12th it also adds flaming, frost, shock or thundering, and at 16th burst or '
                                           'alignment abilities. Works on mystic bolts.'],
        ['4', 'Warlock', 'Elemental armor', 'Resist 5 (10 at 8th, immunity at 16th) to one energy in vigilante identity, and 1d6 (2d6) damage to '
                                            'creatures that hit you in melee from 4th.'],
        ['3', 'Warlock', 'Familiar', 'A familiar at vigilante level as wizard level, with its own social identity.'],
        ['2', 'Warlock', 'Social simulacrum', 'A 4-hour lesser simulacrum of your social identity once a day: an alibi. 8th level.'],
        ['3', 'Warlock, cabalist', 'Tattoo chamber', 'Store one item plus one per 3 levels in a tattoo; retrieve as a swift action or use '
                                                     'their spell-trigger powers from the tattoo.'],
        ['4', 'Cabalist', 'Bond of blood', '1d6 temporary hit points (+1d6 per 4 levels) once an hour when you make an adjacent foe bleed, and '
                                           'blood armor once a day at 4th.'],
        ['3', 'Cabalist', 'Living shadow', 'Shadow body once a day for a round a level (a minute a level and casting at 14th). 12th level.'],
        ['3', 'Cabalist', 'Necromantic focus', 'Spell Focus (necromancy) and six necromancy spells added to your spellbook.'],
        ['3', 'Cabalist', 'Shadow jump', 'The shadowdancer\'s shadow jump at vigilante level –6. 10th level.'],
        ['3', 'Cabalist', 'Familiar', 'As the warlock\'s.'],
        ['5', 'Zealot', 'Zealot smite', 'A paladin-style smite: Cha to attack (max 1/2 level), level to damage (double on the first hit against '
                                        'outsiders and the like), DR bypassed as +5. 1/day, +1 at 5th and every 3 levels.'],
        ['3', 'Zealot', 'Channel energy', 'Channel at vigilante level –4 in vigilante identity.'],
        ['3', 'Zealot', 'Stern gaze', '+1/2 level morale bonus on Intimidate and Sense Motive.'],
        ['3', 'Zealot', 'Stalwart', 'A successful Fort or Will save against a partial effect negates it. 12th level.'],
        ['2', 'Zealot', 'Discern lies', 'Discern lies for level rounds a day, as an immediate action. 6th level.'],
        ['2', 'Zealot', 'Empower symbol', 'Your holy symbol becomes a consecrate or desecrate center. 6th level.'],
        ['4', 'Brute', 'Heavy punches', 'Unarmed strikes deal monk damage for your size and level in vigilante identity.'],
        ['3', 'Brute', 'Awesome blow', 'The monster feat in vigilante identity, at 1d6 + Str or unarmed damage; any size at 16th. 8th level.'],
        ['3', 'Brute', 'Sizing equipment', 'Magic arms and armor sized for your social identity work (with small penalties until 6th).'],
        ['2', 'Brute', 'Total destruction', 'Throw Anything, and throw objects (later creatures) for 1d6 or 1d8 + 1.5 Str.'],
        ['2', 'Brute', 'Scale surroundings', 'Climb speed 30 ft. in vigilante identity. 4th level.'],
        ['4', 'Gunmaster', 'Gunmaster initiative', '+2 initiative, and draw a firearm with Quick Draw as part of the roll. 4th level.'],
        ['4', 'Gunmaster', 'Nimble (feature)', 'Not a talent: +1 dodge AC in light armor at 4th, +3 at 16th (replaces unshakable).'],
        ['3', 'Gunmaster', 'Deadeye', 'Resolve a shot beyond the first range increment against touch AC, once a day plus more at 6th and every 4 levels.'],
        ['3', 'Gunmaster', 'Lightning reload', 'Reload a barrel as a swift action (free with Rapid Reload or cartridges) 1/2 level times a day. 12th level.'],
        ['2', 'Gunmaster', 'Quick clear', 'Remove the broken condition from a misfire once a day.'],
        ['2', 'Gunmaster', 'Death\'s shot', 'Three times a day on a crit, Fort or die. 20th level only.'],
        ['4', 'Double scion', 'Arrogant strike', 'Auto-confirm every crit for a round, once a day (more at 14th, 18th). 10th level.'],
        ['3', 'Double scion', 'Slick step', 'Move 10 ft. as a move action without provoking.'],
        ['2', 'Double scion', 'Elven weapon command', 'Elven weapons count as martial; Weapon Focus with one.'],
        ['3', 'Teisatsu', 'Shadow tricks', 'One ninja trick (not master); asterisk tricks apply to hidden strike.'],
        ['3', 'Teisatsu', 'Ki power', 'One unchained monk ki power.'],
        ['4', 'Mutated defender', 'Mutant evolution', 'A 1-point eidolon evolution (not climb, improved natural armor, mount, skilled or '
                                                      'swim), repeatable; a natural attack evolution replaces one hand.'],
        ['3', 'Mutated defender', 'Mutant blast', 'The elemental bloodline\'s elemental ray at vigilante level. 9th level.'],
        ['2', 'Mutated defender', 'Mutated lobe', 'Detect thoughts once a day per 4 levels. 4th level.'],
    ], [0.08, 0.16, 0.2, 0.56], small=True)
    c.p('Harsh judgement (zealot) is in the talent group and is rated in [[ch:vigilante-talents]].', 'small')
