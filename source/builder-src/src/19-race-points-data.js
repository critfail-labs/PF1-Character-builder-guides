/* ---------- the standard races in race points ----------
   What each racial trait costs, by race and trait: "RP race builder trait (what it names) + ...". Used by 19-race-points.js.
   RACE_RP       races whose breakdown is printed in the Advanced Race Guide (race examples); `total` is the printed total
                 and tests/race-points.js adds every race up against it. Costs are the printed ones, also where they differ from
                 the trait's own price (svirfneblin Defensive Training, the oread's languages).
   RACE_RP_MATCHED  races without a printed breakdown. A trait has a price only when the race builder sells the same thing;
                 the others are left out here and shown as "no listed price", never guessed. Traits with the price in their
                 name ("Rain Frenzy (4 RP)") need no entry.
   type, abil, lang: [RP, label], only where they can't be worked out from the race. typeTraits: traits that only name the type.
   rest: [RP, text] for printed traits the builder's list for this race leaves out. '0 -' costs nothing by itself. */
const { RACE_RP, RACE_RP_MATCHED } = (() => {
const SKILL_RP = (...skills) => skills.map(s => `2 Skill Bonus (${s})`).join(' + ');
const WF1 = '1 Weapon Familiarity', WF2 = '1 Weapon Familiarity + 1 Weapon Familiarity', DARK = '2 Darkvision 60 Feet', DARK_FREE = '0 Darkvision 60 Feet', LOW = '1 Low-Light Vision', LOW_FREE = '0 Low-Light Vision', ARMOR2 = '2 Natural Armor + 1 Improved Natural Armor';
const SLA = rp => `${rp} Spell-Like Ability, Lesser`;
const RACE_RP = {
  'Dwarf': { total: 11, t: { 'Darkvision': DARK, 'Defensive Training': '1 Defensive Training, Lesser', 'Greed': '1 Greed', 'Hatred': '1 Hatred', 'Hardy': '3 Hardy', 'Stability': '1 Stability', 'Stonecunning': '1 Stonecunning', 'Weapon Familiarity': WF2 } },
  'Elf': { total: 10, t: { 'Low-Light Vision': LOW, 'Elven Immunities': '2 Elven Immunities', 'Elven Magic': '3 Elven Magic', 'Keen Senses': SKILL_RP('Perception'), 'Weapon Familiarity': WF2 } },
  'Gnome': { total: 10, t: { 'Low-Light Vision': LOW, 'Defensive Training': '1 Defensive Training, Lesser', 'Gnome Magic': '2 Gnome Magic', 'Hatred': '1 Hatred', 'Illusion Resistance': '1 Illusion Resistance', 'Keen Senses': SKILL_RP('Perception'), 'Obsessive': SKILL_RP('a Craft or Profession'), 'Weapon Familiarity': WF1 } },
  'Half-Elf': { total: 10, type: [0, 'Humanoid (elf, human)'], t: { 'Low-Light Vision': LOW, 'Adaptability': '2 Static Bonus Feat (Skill Focus)', 'Elf Blood': '0 -', 'Elven Immunities': '2 Elven Immunities', 'Keen Senses': SKILL_RP('Perception'), 'Multitalented': '2 Multitalented' } },
  'Half-Orc': { total: 8, type: [0, 'Humanoid (human, orc)'], t: { 'Darkvision': DARK, 'Intimidating': SKILL_RP('Intimidate'), 'Orc Blood': '0 -', 'Orc Ferocity': '2 Orc Ferocity', 'Weapon Familiarity': WF2 } },
  'Halfling': { total: 9, t: { 'Fearless': '1 Fearless', 'Halfling Luck': '2 Lucky, Lesser', 'Keen Senses': SKILL_RP('Perception'), 'Sure-Footed': SKILL_RP('Acrobatics', 'Climb'), 'Weapon Familiarity': WF1 } },
  'Human': { total: 9, t: { 'Bonus Feat': '4 Flexible Bonus Feat', 'Skilled': '4 Skilled' } },
  'Aasimar': { total: 15, t: { 'Darkvision': DARK_FREE, 'Skilled': SKILL_RP('Diplomacy', 'Perception'), 'Spell-Like Ability': '3 Spell-Like Ability, Greater', 'Celestial Resistance': '3 Celestial Resistance' } },
  'Catfolk': { total: 9, t: { 'Low-Light Vision': LOW, 'Cat’s Luck': '1 Cat’s Luck', 'Natural Hunter': SKILL_RP('Perception', 'Stealth', 'Survival'), 'Sprinter': '1 Sprinter' } },
  'Dhampir': { total: 11, t: { 'Senses': `${DARK} + ${LOW}`, 'Manipulative': SKILL_RP('Bluff', 'Perception'), 'Undead Resistance': '1 Undead Resistance', 'Light Sensitivity': '-1 Light Sensitivity', 'Negative Energy Affinity': '-1 Negative Energy Affinity', 'Spell-Like Ability': SLA(3), 'Resist Level Drain': '1 Resist Level Drain' } },
  'Drow': { total: 14, typeTraits: ['Elf'], t: { 'Darkvision': '3 Darkvision 120 Feet', 'Drow Immunities': '2 Elven Immunities', 'Keen Senses': SKILL_RP('Perception'), 'Poison Use': '1 Poison Use', 'Spell Resistance': '2 Spell Resistance, Lesser', 'Spell-Like Abilities': SLA(4), 'Light Blindness': '-2 Light Blindness', 'Weapon Familiarity': WF2 } },
  'Drow Noble': { total: 41, type: [0, 'Humanoid (elf)'], lang: [0, 'Standard'], rest: [8, 'The drow traits that don\'t change (immunities, keen senses, poison use, weapons, darkvision, light blindness)'],
    t: { 'Spell Resistance': '3 Spell Resistance, Greater', 'Spell-Like Abilities': '1 Spell-Like Ability, Lesser + 6 Spell-Like Ability, Greater + 3 Constant Spell-Like Divination + 16 Spell-Like Ability, At-Will' } },
  'Duergar': { total: 8, typeTraits: ['Dwarf'], t: { 'Superior Darkvision': '3 Darkvision 120 Feet', 'Duergar Immunities': '4 Duergar Immunities', 'Stability': '1 Stability', 'Spell-Like Abilities': SLA(3), 'Light Sensitivity': '-1 Light Sensitivity' } },
  'Fetchling': { total: 17, t: { 'Darkvision': DARK_FREE, 'Low-Light Vision': LOW, 'Skilled': SKILL_RP('Knowledge (planes)', 'Stealth'), 'Shadow Blending': '1 Shadow Blending', 'Shadowy Resistance': '2 Shadow Resistance', 'Spell-Like Abilities': '1 Spell-Like Ability, Lesser + 5 Shadow Travel' } },
  'Goblin': { total: 10, t: { 'Darkvision': DARK, 'Skilled': '6 Sneaky Rider' } },
  'Grippli': { total: 7, t: { 'Natural Climber': '2 Climb', 'Darkvision': DARK, 'Camouflage': '1 Camouflage', 'Swamp Stride': '1 Terrain Stride (swamp)', 'Weapon Familiarity': WF1 } },
  'Hobgoblin': { total: 9, t: { 'Darkvision': DARK, 'Sneaky': '5 Sneaky' } },
  'Ifrit': { total: 6, t: { 'Darkvision': DARK_FREE, 'Spell-Like Ability': SLA(1), 'Energy Resistance': '1 Energy Resistance (fire)', 'Fire Affinity': '1 Elemental Affinity (fire)' } },
  'Kobold': { total: 5, t: { 'Darkvision': DARK, 'Armor': '2 Natural Armor', 'Crafty': '2 Skill Bonus (Craft (traps)) + 2 Skill Bonus (Profession (miner)) + 1 Skill Training (Craft (traps), Profession (miner))', 'Light Sensitivity': '-1 Light Sensitivity' } },
  'Orc': { total: 8, t: { 'Darkvision': DARK, 'Light Sensitivity': '-1 Light Sensitivity', 'Ferocity': '4 Ferocity', 'Weapon Familiarity': WF2 } },
  'Oread': { total: 6, lang: [1, 'Standard'], t: { 'Darkvision': DARK_FREE, 'Spell-Like Ability': SLA(1), 'Energy Resistance': '1 Energy Resistance (acid)', 'Earth Affinity': '1 Elemental Affinity (earth)' } },
  'Ratfolk': { total: 9, t: { 'Darkvision': DARK, 'Rodent Empathy': '1 Rodent Empathy', 'Swarming': '1 -', 'Tinker': SKILL_RP('Craft (alchemy)', 'Perception', 'Use Magic Device') } },
  'Suli': { total: 16, t: { 'Low-Light Vision': LOW, 'Negotiator': SKILL_RP('Diplomacy', 'Sense Motive'), 'Elemental Assault': Array(4).fill('1 Elemental Assault').join(' + '), 'Energy Resistance': ['acid', 'cold', 'electricity', 'fire'].map(e => `1 Energy Resistance (${e})`).join(' + ') } },
  'Svirfneblin': { total: 24, typeTraits: ['Gnome'], t: { 'Defensive Training': '3 Defensive Training, Greater', 'Senses': `3 Darkvision 120 Feet + ${LOW}`, 'Fortunate': '4 Lucky, Greater', 'Skilled': SKILL_RP('Craft (alchemy)', 'Perception') + ' + 5 Underground Sneak', 'Hatred': '1 Hatred', 'Stonecunning': '1 Stonecunning', 'Spell Resistance': '3 Spell Resistance, Greater', 'Svirfneblin Magic': '2 Svirfneblin Magic' } },
  'Sylph': { total: 6, t: { 'Darkvision': DARK_FREE, 'Spell-Like Ability': SLA(1), 'Energy Resistance': '1 Energy Resistance (electricity)', 'Air Affinity': '1 Elemental Affinity (air)' } },
  'Tengu': { total: 13, t: { 'Senses': LOW, 'Sneaky': SKILL_RP('Perception', 'Stealth'), 'Gifted Linguist': '2 Gifted Linguist', 'Swordtrained': '4 Swordtrained', 'Natural Weapon': '1 Natural Attack (bite)' } },
  'Tiefling': { total: 13, t: { 'Darkvision': DARK_FREE, 'Skilled': SKILL_RP('Bluff', 'Stealth'), 'Spell-Like Ability': SLA(2), 'Fiendish Resistance': '3 Fiendish Resistance', 'Fiendish Sorcery': '1 Fiendish Sorcery' } },
  'Undine': { total: 8, t: { 'Normal Speed': '2 Swim', 'Darkvision': DARK_FREE, 'Spell-Like Ability': SLA(1), 'Energy Resistance': '1 Energy Resistance (cold)', 'Water Affinity': '1 Elemental Affinity (water)' } },
  'Vanara': { total: 9, t: { 'Normal Speed': '2 Climb', 'Low-Light Vision': LOW, 'Nimble': SKILL_RP('Acrobatics', 'Stealth'), 'Prehensile Tail': '2 Prehensile Tail' } },
  'Vishkanya': { total: 13, t: { 'Low-Light Vision': LOW, 'Keen Senses': SKILL_RP('Perception'), 'Limber': SKILL_RP('Escape Artist', 'Stealth'), 'Poison Resistance': '3 Poison Resistance', 'Poison Use': '0 Poison Use', 'Toxic': '1 Toxic', 'Weapon Familiarity': WF2 } },
  'Gathlain': { total: 12, t: { 'Normal Speed': '4 Flight + 2 Flight', 'Low-Light Vision': LOW_FREE, 'Natural Armor': '2 Natural Armor', 'Spell-Like Abilities': '1 Spell-Like Ability, Lesser (entangle) + 1 Spell-Like Ability, Lesser (feather step)' } },
  'Kasatha': { total: 20, t: { 'Defensive Training': '4 Defensive Training, Greater', 'Desert Runner': '2 Desert Runner', 'Desert Stride': '1 Terrain Stride (desert)', 'Jumper': '2 Jumper', 'Multi-Armed': '4 Multi-Armed + 4 Multi-Armed', 'Stalker': '1 Stalker' } },
  'Trox': { total: 28, abil: [5, 'Paragon, and Advanced Strength'], t: { 'Darkvision': DARK, 'Burrow': '3 Burrow', 'Frenzy': '2 Frenzy', 'Grabbing Appendages': '6 Grabbing Appendages' } },
  'Wyrwood': { total: 20, t: { 'Darkvision': DARK_FREE, 'Low-Light Vision': LOW_FREE } },
  'Wyvaran': { total: 17, t: { 'Flight': '4 Flight', 'Slapping Tail': '3 Slapping Tail', 'Darkvision': DARK_FREE, 'Low-Light Vision': LOW_FREE } },
};
const SWIM_RP = extra => ['2 Swim', ...Array(extra).fill('1 Powerful Swimmer')].join(' + '), BITE_1D4 = '1 Bite + 1 Bite', FULL_ELF = RACE_RP.Elf.t;
const RACE_RP_MATCHED = {
  'Adaro': { t: { 'Blindsense': '4 Blindsense 30 Feet', 'Darkvision': DARK_FREE, 'Low-Light Vision': LOW, 'Natural Armor': ARMOR2, 'Swim Speed': SWIM_RP(2), 'Amphibious': '2 Amphibious', 'Poison Use': '1 Poison Use' } },
  'Android': { t: { 'Exceptional Senses (Ex)': `${DARK} + ${LOW} + ${SKILL_RP('Perception')}` } },
  'Aphorite': { t: { 'Darkvision': DARK_FREE, 'Skilled': SKILL_RP('a Craft'), 'Spell-Like Ability': SLA(1) } },
  'Aquatic Elf': { typeTraits: ['Aquatic'], t: { 'Normal Speed': '2 Swim', 'Amphibious': '2 Amphibious', 'Low-Light Vision': LOW, 'Elven Immunities': FULL_ELF['Elven Immunities'], 'Elven Magic': FULL_ELF['Elven Magic'], 'Keen Senses': FULL_ELF['Keen Senses'], 'Weapon Familiarity': WF2 } },
  'Astomoi': { t: { 'Scent': '4 Scent' } },
  'Being of Ib': { type: [null, 'its own'], t: { 'Darkvision': DARK, 'Low-Light Vision': LOW, 'Amphibious': '2 Amphibious', 'Speed': '2 Swim' } },
  'Caligni': { t: { 'See in Darkness': '4 See in Darkness', 'Light Sensitivity': '-1 Light Sensitivity' } },
  'Cecaelia': { t: { 'Darkvision': DARK_FREE, 'Natural Armor': ARMOR2, 'Swim Speed': SWIM_RP(1), 'Amphibious': '2 Amphibious' } },
  'Changeling': { t: { 'Claws': '2 Claws', 'Natural Armor': '2 Natural Armor', 'Darkvision': DARK } },
  'Deep One Hybrid': { t: { 'Low-Light Vision': LOW, 'Natural Armor': '2 Natural Armor' } },
  'Duskwalker': { t: { 'Darkvision': DARK_FREE, 'Skilled': SKILL_RP('Knowledge (religion)', 'Heal') } },
  'Ganzi': { t: { 'Darkvision': DARK_FREE, 'Skilled': SKILL_RP('Sense Motive', 'Survival') } },
  'Ghoran': { type: [null, 'Plant, without most of its immunities'], typeTraits: ['Plant'], t: { '+2 Natural Armor': ARMOR2 } },
  'Gillman': { typeTraits: ['Aquatic'], t: { 'Normal Speed': '2 Swim', 'Amphibious': '2 Amphibious' } },
  'Green Martian': { t: { 'Fearless': '1 Fearless', 'Ferocity': '4 Ferocity', 'Multi-Armed': '4 Multi-Armed + 4 Multi-Armed', 'Weapon Familiarity': WF1, 'Skill Training': '1 Skill Training (Ride, Survival)' } },
  'Grindylow': { t: { 'Darkvision': DARK_FREE, 'Natural Armor': ARMOR2, 'Swim Speed': '2 Swim', 'Bite': BITE_1D4, 'Amphibious': '2 Amphibious', 'Sneaky': '5 Sneaky' } },
  'Kitsune': { t: { 'Low-Light Vision': LOW, 'Change Shape': '3 Change Shape, Lesser', 'Agile': SKILL_RP('Acrobatics'), 'Natural Weapons': BITE_1D4 } },
  'Kuru': { t: { 'Low-Light Vision': LOW, 'Light Sensitivity': '-1 Light Sensitivity' } },
  'Lashunta': { abil: [null, 'its own'], t: { 'Knowledgeable': SKILL_RP('a Knowledge') } },
  'Locathah': { typeTraits: ['Aquatic'], t: { 'Low-Light Vision': LOW, 'Natural Armor': ARMOR2, 'Amphibious': '2 Amphibious' } },
  'Merfolk': { typeTraits: ['Aquatic'], t: { 'Slow Speed': SWIM_RP(2), 'Amphibious': '2 Amphibious', 'Low-Light Vision': LOW, 'Armor': ARMOR2 } },
  'Monkey Goblin': { t: { 'Low-Light Vision': LOW, 'Acrobatic': SKILL_RP('Acrobatics', 'Stealth'), 'Fearless': '1 Fearless', 'Prehensile Tail (Ex)': '2 Prehensile Tail' } },
  'Munavri': { t: { 'Darkvision': '3 Darkvision 120 Feet', 'Light Blindness': '-2 Light Blindness' } },
  'Nagaji': { t: { 'Low-Light Vision': LOW, 'Armored Scales': '2 Natural Armor', 'Resistant': '2 Resistant' } },
  'Naiad': { t: { 'Speed': '2 Swim', 'Low-Light Vision': LOW, 'Fey Nature': SKILL_RP('Handle Animal', 'Knowledge (nature)') } },
  'Orang-Pendak': { typeTraits: ['Type'], t: { 'Low-Light Vision': LOW } },
  'Primitive Human': { type: [0, 'Humanoid (human)'], abil: [null, 'its own'], t: { 'Savage Skills': SKILL_RP('Climb', 'Survival', 'Swim') } },
  'Reborn Samsaran': { t: { 'Low-Light Vision': LOW, 'Psychic Attunement': '2 Static Bonus Feat' } },
  'Reptoid': { t: { 'Low-Light Vision (Ex)': LOW, 'Scales': '2 Natural Armor', 'Cold-Blooded (Ex)': '2 Resistant' } },
  'Rougarou': { t: { 'Senses': `${LOW} + 4 Scent`, 'Natural Weapon': BITE_1D4 } },
  'Sahuagin': { t: { 'Blindsense': '4 Blindsense 30 Feet', 'Darkvision': DARK_FREE, 'Light Blindness': '-2 Light Blindness', 'Natural Armor': ARMOR2 + ' + 2 Improved Natural Armor', 'Bite': BITE_1D4, 'Claws': '2 Claws', 'Blood Frenzy': '2 Frenzy' } },
  'Samsaran': { t: { 'Low-Light Vision': LOW, 'Lifebound': '2 Lifebound', 'Samsaran Magic': '2 Samsaran Magic', 'Shards of the Past': '5 Shards of the Past' } },
  'Shabti': { t: { 'Darkvision': DARK_FREE, 'Resist Level Drain (Ex)': '1 Resist Level Drain' } },
  'Skinwalker': { abil: [null, 'its own'], t: { 'Low-Light Vision': LOW, 'Spell-Like Ability': SLA(1) } },
  'Strix': { t: { 'Low-Light Vision': LOW, 'Darkvision': DARK, 'Suspicious': '1 Illusion Resistance' } },
  'Syrinx': { t: { 'Low-Light Vision': LOW, 'Darkvision': DARK } },
  'Triaxian': { t: { 'Low-Light Vision': LOW, 'Keen Senses': SKILL_RP('Perception'), 'Bonus Feat': '4 Flexible Bonus Feat' } },
  'Triton': { typeTraits: ['Outsider'], t: { 'Darkvision': DARK_FREE, 'Low-Light Vision': LOW, 'Natural Armor': ARMOR2, 'Swim Speed': SWIM_RP(1) } },
  'Vine Leshy': { type: [null, 'Plant, without most of its immunities'], typeTraits: ['Leshy'], t: { 'Darkvision': DARK, 'Low-Light Vision': LOW, 'Climber': SKILL_RP('Climb') } },
  'Wayang': { t: { 'Darkvision': DARK, 'Light and Dark': '1 Light and Dark', 'Lurker': SKILL_RP('Perception', 'Stealth'), 'Shadow Magic': '2 Shadow Magic' } },
  'Yaddithian': { t: { 'Darkvision': DARK, 'Claws': '2 Claws', 'Rugose': '2 Natural Armor' } },
};
return { RACE_RP, RACE_RP_MATCHED };
})();
