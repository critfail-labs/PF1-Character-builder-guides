"""Magus tome: every magus archetype, rated. Summaries were written from each archetype's full text in builder-ref
(text/archetypes.json); replaces= is written by hand for every row, because many stored lists are garbled or name only part of it."""


def archetypes(g, ref, ask):
    n = len(ref.archetypes('magus'))
    c = g.chapter('Archetypes', f'All {n} magus archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('The strong trades: [[Hexcrafter]] (witch hexes for spell recall, and hexes in place of arcana), [[Eldritch Archer]] (spell combat '
             'and spellstrike with a bow, for only counterstrike), [[Kensai]] (Int to AC and perfect strikes for armor and some spells), '
             '[[Bladebound]] (an intelligent black blade for your 3rd-level arcana), [[Myrmidarch]] (ranged spellstrike, weapon and armor '
             'training) and [[Eldritch Scion]] (a spontaneous Charisma magus with a bloodrager bloodline).')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature. "Diminished spellcasting" means one fewer spell of each '
        f'level a day: at the first level of each spell level you cast only with an Intelligence bonus spell. Regional and organization '
        f'archetypes are Ask Your GM #{ask["regional"]}; race-locked ones are Ask Your GM #{ask["races"]}.', 'small')
    R = f'ask={ask["regional"]}'
    RC = f'ask={ask["races"]}'
    c.rated('archetype', f'''
4 | Hexcrafter | A witch hex at 4th (at your magus level as witch level), and any hex in place of an arcana; major hexes from 12th, grand hexes from 18th. Accursed strike delivers [[Bestow Curse]] and other curse spells through spellstrike, and every curse spell of 6th level or lower joins your list. Misfortune, evil eye, slumber and flight are strong picks. | replaces=spell recall; ask={ask["hexes"]}
4 | Eldritch Archer | Spell combat with a ranged weapon (no free hand needed, but you can't take an attack penalty for a concentration bonus), and ranged spellstrike at 2nd: deliver a ray or other ranged-attack spell through an arrow, one ray per attack. A ranged weapon as an arcane bond, Perception as a class skill, and cone or line spells as rays at 16th. Costs only counterstrike. | replaces=counterstrike. Changes class skills, arcane pool (distance, nimble shot and returning in place of dancing, keen and vorpal), spell combat, spellstrike
4 | Kensai | One chosen weapon (martial or exotic), Weapon Focus with it, and canny defense (Int to AC, as a duelist) at 1st. Perfect strike at 4th: 1 point to maximize weapon damage, 2 to add +1 to the crit multiplier. Fighter training at 7th (magus level –3, feats only with the chosen weapon), iaijutsu (Int to initiative) at 7th, critical perfection (Int to confirm, magus level as BAB for Critical Focus feats) at 9th, superior reflexes at 11th, weapon mastery at 20th. No armor and one fewer spell a level. | replaces=weapon and armor proficiency, spell recall, knowledge pool, medium armor, magus arcana at 9th, improved spell recall, heavy armor, greater spell access, true magus. One fewer spell a level
4 | Bladebound | A sentient black blade at 3rd (one-handed slashing weapon, rapier or sword cane): +1 rising to +5, its own pool for black blade strike (bonus damage) and energy attunement, teleport blade, and spell defense. Your own arcane pool drops to 1/3 level + Int. No familiar. The blade has an ego and a mission. | replaces=magus arcana at 3rd. Changes arcane pool (1/3 level + Int); ask={ask["blade"]}
4 | Myrmidarch | Ranged spellstrike at 4th (one ray or missile through a ranged attack; several at 11th), weapon training at 6th, 12th and 18th, fighter level for feats at 7th (magus level –3), armor training at 8th and 14th, DR 5/– in armor at 20th. One fewer spell a level. | replaces=spell recall, improved spell recall, magus arcana at 6th, 12th and 18th, knowledge pool, fighter training, improved spell combat, greater spell combat, true magus. One fewer spell a level
4 | Eldritch Scion | Spontaneous casting from Charisma (bard spells per day and spells known, magus list), a bloodrager bloodline at your level, an eldritch pool (1/2 level + Cha) whose points give 2 rounds of bloodline powers and work as an arcane pool from 4th. Spell combat only in that focus until 8th. Bloodline spells from 7th. | replaces=spells, spell recall, arcane pool, knowledge pool. Changes spell combat (focus only until 8th), improved spell combat (14th), greater spell combat (18th)
3 | Spellblade | Force athame at 2nd: sacrifice a prepared spell (or pool points, with an arcana) as a swift action for an off-hand force dagger with a bonus equal to the spell\'s level. The hand stays free for casting, and pool enhancements cover both weapons. Throw athame and spellblade parry arcana. | replaces=spellstrike
3 | Staff Magus | Simple weapons only, Quarterstaff Master free at 1st (a quarterstaff in one hand for spell combat), quarterstaff defense (shield AC equal to its enhancement) at 7th and +3 at 13th, and a magic staff as a weapon at 10th, with pool points to recharge it. | replaces=weapon and armor proficiency, medium armor, heavy armor, fighter training
3 | Skirnir | A bonded shield with no spell failure, all shields including tower shields, and spellstrike with a shield bash. Spell combat returns at 8th, only with the bonded shield (you lose its AC that round, except a buckler). Pool enhances weapon and shield; spell-storing shield at 7th. One fewer spell a level. | replaces=spell combat, spell recall, knowledge pool, improved spell combat, greater spell combat, greater spell access, counterstrike. One fewer spell a level
3 | Spire Defender | Combat Expertise and Dodge free at 1st; light and one-handed weapons plus one exotic disarm or trip weapon; no armor. Arcane augmentation at 4th: +5 rising to +10 on Acrobatics, Climb, Escape Artist, Perception, Stealth or Swim. Non-elves need GM approval. | replaces=weapon and armor proficiency, spell recall; {R}
3 | Hidden Name 103 Dancer | Bladed scarf proficiency (one-handed), Weapon Focus with it, canny defense with it, and scarf arcana: reach for a turn, ability damage or a teleport on a crit, a steal attempt on a hit. No armor. One fewer spell a level. | replaces=weapon and armor proficiency. One fewer spell a level; {R}
3 | Mindblade | Spontaneous psychic casting from Int (bard spells per day), and a psychic weapon made from the pool (light, one-handed or two-handed) that starts at +1 and rises; two psychic weapons from 7th with spell combat; psychic spells added at 4th and up. | replaces=spellcasting, arcane pool, spell recall, knowledge pool, improved spell recall, medium armor, improved spell combat, heavy armor, greater spell combat, greater spell access
3 | Esoteric | Simple weapons, Improved Unarmed Strike, monk unarmed damage, pool enhancement on unarmed strikes, and spellstrike only with them (from 1st). The pool counts as ki at 4th. Tattooed spells as spell-like abilities at 5th, 11th and 17th; dodge AC from 7th. One fewer spell a level. | replaces=weapon and armor proficiency, spell recall, bonus feats, medium armor, heavy armor, improved spell recall. Changes spellcasting, arcane pool, spellstrike; ask={ask["eitr"]}
3 | Fiend Flayer | Tiefling. Take Con damage to add pool points, then summon a fiendblade (+1 rising to +5, with unholy and anarchic options) or ignore an evil outsider\'s DR. A good pool booster for a tiefling who can afford the Con. | replaces=nothing (adds infernal mortification and two arcana); {RC}
3 | Greensting Slayer | The pool adds sneak attack (1d6, up to 5d6) to your next melee attack instead of enhancing the weapon. Evasion at 7th, improved evasion at 13th. | replaces=medium armor, heavy armor. Changes arcane pool (no weapon enhancement); {R}
3 | Spell Dancer | Spell dance in place of weapon enhancement: a swift action and 1 point for +10 ft. speed and dodge AC against movement provokes (more every four levels), with blur, fly, haste, dimension door or freedom of movement later. Insight AC in light armor from 7th. Elf. | replaces=arcane pool weapon enhancement, 5th-level bonus feat, medium armor, heavy armor. Changes class skills; {RC}
2 | Card Caster | Deadly Dealer free at 1st; spellstrike through a thrown card (range of the card), and the pool works only on ranged weapons. A harrow-card theme. | replaces=spellstrike, magus arcana at 3rd. Changes arcane pool; ask={ask["thirdparty"]}
2 | Armored Battlemage | Medium armor at 1st and heavy at 7th with +4 concentration in them, armor training at 3rd, 8th, 13th and 18th, and the pool enhances armor instead of a weapon. No spell combat at all. | replaces=spell combat, magus arcana at 3rd and 18th, improved spell combat, greater spell combat. Changes arcane pool, medium armor, heavy armor; {R}
2 | Hexbreaker | Repel curse (dispel a curse aimed at a creature near you) at 4th, reflect it at 11th, and remove curse and break enchantment on your list. Narrow. | replaces=spell recall, improved spell recall
2 | Sorrowblade | Pool points make your next hit shake a foe (3rd) or curse it with –2 on most rolls (12th); cruel replaces speed on the pool list. | replaces=magus arcana at 3rd and 12th. Changes arcane pool list
2 | Soul Forger | A bonded weapon (spell combat and spellstrike only with it), Craft bonuses and fast crafting of arms and armor, item repair. One fewer spell a level. For a crafting campaign. | replaces=spell recall, knowledge pool, improved spell recall, counterstrike, greater spell access. One fewer spell a level
2 | Beastblade | The familiar arcana at 3rd, and your familiar holds a charge while you cast another spell; it casts magus spells from 7th. | replaces=magus arcana at 3rd, spell recall, knowledge pool, improved spell recall
2 | Magic Warrior | A nameless mask with scrying protection, an animal aspect (one beast shape I ability) at 3rd, nondetection at 8th, druid spells at 19th. Improved spell combat moves to 14th. | replaces=magus arcana at 3rd, greater spell combat, greater spell access. Changes class skills, improved spell combat; {R}
2 | Deep Marshal | Medium armor and shields at 1st (heavy at 9th), abjuration and earth spells added, a pool of 1/3 level + Int, and dwarven weapons only for spell combat. No enchantment, illusion or necromancy. | replaces=magus arcana at 3rd. Changes armor proficiency, spellcasting, arcane pool, spell combat, spellstrike; {R}
2 | Elemental Knight | Suli. Elemental assault rounds turn into pool points at 4th, plus energy damage and resistance arcana. | replaces=spell recall; {RC}
2 | Iron-Ring Striker | Simple weapons, Improved Unarmed Strike and monk damage, unarmed spellstrike, a maneuver feat at 5th, and size increases for maneuvers. One fewer spell a level. | replaces=medium armor, heavy armor, knowledge pool, counterstrike. Changes weapon proficiency, spellcasting, arcane pool, spellstrike, 5th-level bonus feat; ask={ask["eitr"]}
2 | Hidden Ancient Imperium Artificer | A golem arm treated as an unarmed strike (monk damage 2 levels lower), magic from 3rd, with arm arcana. One fewer spell a level and one fewer cantrip. | replaces=magus arcana at 3rd. Changes spellcasting, arcane pool, cantrips, spellstrike
2 | Puppetmaster | Bard spells added, 4 + Int skills, and the pool raises enchantment and illusion DCs. Spell combat only with enchantment and illusion; no spellstrike. A caster, not a fighter. | replaces=knowledge pool, greater spell access, spellstrike, fighter training, counterstrike, medium armor, heavy armor, true magus. Changes skills, arcane pool, spell combat
1 | Nature-Bonded Magus | A druid spell at each spell level, a plant familiar you can merge with for natural armor, and woodland stride. Loses the arcane pool, and with it spell recall and every pool arcana. | replaces=arcane pool, spell recall, knowledge pool, improved spell recall
1 | Sigilus | Runes that make spell combat –1 with one school and –4 with others, and a Hidden Star Rune rune on light armor (energy resistance, +1 armor). Loses spellstrike. | replaces=spellstrike, medium armor, heavy armor; {R}
1 | Spell Trapper | Ranger traps made from spell slots, arcana three levels late. | replaces=spell recall, fighter training. Changes class skills, magus arcana
''', extra='replaces', sort=True)
    c.h('Hexcrafter hexes')
    c.p(f'A hexcrafter takes one hex at 4th and may take a hex in place of any arcana (a major hex from 12th, a grand hex from 18th). Hexes use '
        f'your magus level as witch level. From the witch class text: using a hex is a standard action that doesn\'t provoke, and its DC is 10 + '
        f'1/2 your level + your Int modifier. A hex is a standard action, so it doesn\'t fit a spell combat round: hex in round 1, then spell combat. '
        f'Which hexes are major or grand is not in the reference files: check the tier on the hex\'s Archives of Nethys page. Hexes that name '
        f'witch features are Ask Your GM #{ask["hexes"]}.', 'small')
    c.rated('hex', f'''
5 | Misfortune | A foe within 30 ft. rolls every d20 twice and takes the worse for a round (longer at 8th and 16th), Will negates. Once a day per foe. Set up your spellstrike or a save spell. |
5 | Slumber | Sleep on a creature of any Hit Dice for rounds equal to your level, Will negates. Damage wakes it, so let an ally coup de grace or tie it up. |
4 | Evil Eye | –2 (–4 at 8th) to AC, attacks, saves, ability or skill checks for 3 + Int rounds; a save cuts it to 1 round. |
4 | Flight | Feather fall at will, levitate at 3rd, fly for minutes a day equal to your level at 5th. Frees your 3rd-level slot from [[Fly]]. Self only. |
3 | Ward | +2 deflection AC and +2 resistance on saves for one ally until it is hit or fails a save. Not on yourself. |
3 | Protective Luck | Attackers roll twice against one ally for a round. Not on yourself. |
3 | Fortune | One creature rerolls one d20 a round, once a day. |
3 | Healing | Cure light wounds (cure moderate at 5th) by touch, once a day per creature. |
3 | Prehensile Hair | A 10-ft. reach hair limb with Str equal to your Int: a secondary natural attack and a third hand. |
2 | Cackle | A move action extends agony, charm, evil eye, fortune or misfortune by a round. No move action is left on a spell combat round. |
2 | Delicious Fright | Shaken for 3 + Int rounds, and you gain +1 morale on attacks and saves within 30 ft. |
2 | Summer\'s Heat | Nonlethal damage equal to your level and fatigue (Fortitude halves and negates fatigue). |
2 | Swamp\'s Grasp | Difficult terrain over one 10-ft. square per level for 3 + Int rounds. |
2 | Charm | Improve an animal or humanoid\'s attitude a step (two at 8th) for Int rounds. |
2 | Tongues | Understand languages, then speak them at 5th. |
2 | Cursed Wound | The target can\'t be fully healed for days. Narrow. |
4 | Agony | Nauseated for rounds equal to your level, Fortitude negates, with a save each round. Once a day per foe. |
4 | Ice Tomb | 3d8 cold, and paralyzed in ice on a failed Fortitude save until the ice (20 hp) breaks. |
3 | Retribution | A foe takes half the melee damage it deals, for Int rounds (Will negates). |
3 | Waxen Image | A wax figure gives you some control over a creature each round (Will). |
2 | Major Healing | Cure serious wounds (critical at 15th), once a day per creature. |
4 | Eternal Slumber | A touch puts a creature to sleep forever (Will negates); only wish-level magic or your death ends it. |
3 | Death Curse | Fatigued, exhausted, then dead in three rounds (Will, then Fortitude). |
1 | Natural Disaster | Storm of vengeance and an earthquake, once a day, while you concentrate. You won\'t fight while it runs. |
''', sort=True)
    c.h('Archetype arcana')
    c.p('Several archetypes add their own arcana, open to that archetype only. Each is rated with its archetype\'s row above; the best of them:',
        'small')
    c.table(['Archetype', 'Arcana', 'What they do'], [
        ['Hexcrafter', 'Accursed strike', 'Deliver bestow curse, major curse and curse spells through spellstrike even though they aren\'t touch spells.'],
        ['Spellblade', 'Pool-sourced athame, spellblade parry, throw athame', 'Make the force athame from pool points; end it for a deflection '
                                                                            'bonus; throw it 60 ft. for up to +2d6.'],
        ['Hidden Name 103 Dancer', 'Elasticity, kapenia curse, spirit fingers, spirit step', 'Reach for a turn; ability damage or a 30-ft. teleport on a '
                                                                                      'crit; a steal attempt after a hit.'],
        ['Fiend Flayer', 'Fiendblade, bypassing strike', 'A conjured +1 to +5 one-handed weapon after infernal mortification; ignore an evil '
                                                          'outsider\'s DR for a turn.'],
        ['Elemental Knight', 'Assault synergy, energy reflection, energy resistance boost', 'Spend elemental assault rounds for +1d6 energy damage, '
                                                                                             'energy spell turning or +5 resistances.'],
        ['Hexbreaker', 'Improved remove curse, wracking dispel', '+2 per point on curse-removal checks; pain for casters whose spells you dispel.'],
        ['Hidden Ancient Imperium Artificer', 'Shielding arm, break spell, flurrying arm, sharpened arm', 'A shield bonus from the golem arm, deflect ray attacks, '
                                                                                             'flurry of blows, or a 19–20 slashing arm with keen.'],
    ], [0.18, 0.3, 0.52], title='Archetype-only arcana (from the archetype texts)')
    c.h('The black blade, level by level')
    c.table(['Magus level', 'Enhancement', 'Int', 'Wis/Cha', 'Ego', 'New power'], [
        ['3rd–4th', '+1', '11', '7', '5', 'Alertness, black blade strike, telepathy, unbreakable'],
        ['5th–6th', '+2', '12', '8', '8', 'Energy attunement'],
        ['7th–8th', '+2', '13', '9', '10', '—'],
        ['9th–10th', '+3', '14', '10', '12', 'Teleport blade'],
        ['11th–12th', '+3', '15', '11', '14', '—'],
        ['13th–14th', '+4', '16', '12', '16', 'Transfer arcana'],
        ['15th–16th', '+4', '17', '13', '18', '—'],
        ['17th–18th', '+5', '18', '14', '22', 'Spell defense'],
        ['19th–20th', '+5', '19', '15', '24', 'Life drinker'],
    ], [0.14, 0.13, 0.08, 0.1, 0.08, 0.47], title='Black blade progression (Bladebound text, Ultimate Magic)')
    c.p(f'The blade has its own arcane pool for black blade strike and energy attunement, separate from yours. Its ego and mission are Ask Your GM '
        f'#{ask["blade"]}.', 'small')
    c.h('Archetype pairs that work')
    c.table(['Pair', 'Why'], [
        ['Kensai + Bladebound', 'The kensai replaces the 9th-level arcana, the bladebound the 3rd; the black blade is your chosen weapon. Check '
                                'that the blade\'s weapon type is your kensai weapon.'],
        ['Hexcrafter + Bladebound', 'Spell recall and the 3rd-level arcana don\'t overlap. Hexes plus a black blade.'],
        ['Eldritch Archer + Hexcrafter', 'Counterstrike and spell recall: a ranged hexer.'],
        ['Spellblade + Hexcrafter', 'Spellstrike and spell recall: hexes plus an off-hand athame.'],
        ['Kensai + Hexcrafter', 'Both replace spell recall: they don\'t combine.'],
    ], [0.3, 0.7])

