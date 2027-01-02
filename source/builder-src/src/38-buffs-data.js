/* ---------- buffs and debuffs: the list ----------
   Spells, songs, hexes and everyday table situations that change a character for a while, whoever they come from. The search
   on the sheet and the Play screen offers them (94-buffs.js); 38-buffs.js turns the active ones into numbers. Numbers are
   the rules' own, checked against the spell texts in the reference data.

   BUFFS       [name, group, effects, what it does, more]
     name      a spell as the reference data calls it ("Heroism, Greater"), so its rules text opens with a click
     group     one of BUFF_GROUPS
     effects   as in 20-effects.js, or (v, pick) => effects. v: the number asked for, pick: the choice made
     more      ask     what v is: 'cl' (caster level, the default when effects depend on v), 'lv:Bard' (levels in that class),
                       or [label, starting value]
               pick    choices, or () => choices. The first one is taken until the player picks another
               row     (x, { v, pick, R }) => change to one attack row, as in ATTACK_OPTIONS (38-table-effects.js)
               grow    size steps up or down, a size name, or (v, pick) => either
               poly    a polymorph effect: only one at a time works, and no other spell changes the size meanwhile (31-size.js)
               temp    (v) => dice of temporary hit points
               also    more words it is found by
               many    can be on more than once (another ability score each time)
               haste   gives the one extra attack that haste gives; two of these don't add up
               half, noDex, fullBab   half speed; no Dexterity bonus to AC; base attack bonus equal to the level
               bad     a debuff
   A new buff is one row here. */
const capAt = (max, v) => Math.min(max, v), everyCl = (step, v) => Math.floor(v / step);
const fullAbility = a => cap(Object.keys(ABIL_FULL).find(k => ABIL_FULL[k] === a)); // Str -> Strength
/** Ability damage and penalties: -1 on everything the ability does for every 2 points, so an odd point does nothing yet. */
const evenLoss = v => 2 * Math.floor(Math.abs(v) / 2);
const BUFF_ENERGIES = ['fire', 'cold', 'electricity', 'acid', 'sonic'], WARD_AGAINST = ['evil', 'good', 'chaos', 'law'];
const buffWeapons = test => () => [...new Set(((R || {}).attacks || []).filter(test).map(x => x.label)), 'All of them'];
const onPick = (x, pick) => !pick || pick === 'All of them' || x.label === pick;
const isWeaponRow = x => !!x.w && !x.nat, isBodyRow = x => !!x.nat || isUnarmed(x);
/** An enhancement bonus on a weapon counts only as far as it is better than the one it has. */
function enhanceRow(x, v) {
  const had = l => Math.max(0, ...l.filter(p => /^(Enhancement|Masterwork)$|weapon attunement$| \(enhancement\)$/.test(p.src)).map(p => p.v));
  return { atk: Math.max(0, v - had(x.parts)), dmg: Math.max(0, v - had(x.dmgParts)), tag: ' (enhancement)' };
}
const enhanceWeapon = (test, by) => ({ pick: buffWeapons(test), row: (x, { v, pick }) => test(x) && onPick(x, pick) && enhanceRow(x, by(v)) });
const plusFour = (abil, more = '') => `${abil} enhancement +4${more}`;
const wardFrom = (n, what) => `ac deflection +${n} vs ${what}; saves resistance +${n} vs ${what}`;
const FEARED = 'attack fear -2; saves fear -2; skills fear -2';
const songStep = v => v >= 17 ? 4 : v >= 11 ? 3 : v >= 5 ? 2 : 1;
const BUFF_GROUPS = ['Spells', 'Spells that change your shape', 'Class abilities of allies', 'At the table', 'Harmful'];
const BUFFS = [
  /* ----- spells ----- */
  ...[["Bear's Endurance", 'Con'], ["Bull's Strength", 'Str'], ["Cat's Grace", 'Dex'], ["Eagle's Splendor", 'Cha'], ["Fox's Cunning", 'Int'], ["Owl's Wisdom", 'Wis']]
    .map(([n, a]) => [n, 'Spells', plusFour(a), `+4 enhancement bonus to ${fullAbility(a)}.`, { also: fullAbility(a) }]),
  ['Ablative Barrier', 'Spells', 'ac armor +2', '+2 armor bonus to AC; turns the first 5 lethal damage of a hit into nonlethal.'],
  ['Aid', 'Spells', 'attack morale +1; saves morale +1 vs fear', '+1 morale on attacks and saves against fear, and temporary hit points.', { ask: 'cl', temp: v => `1d8+${capAt(10, v)}` }],
  ['Angelic Aspect', 'Spells', `resist:acid =10; resist:cold =10; dr =5 vs evil; speed:fly =30; sense:darkvision =60; ${wardFrom(2, 'evil')}`, 'Wings (fly 30 ft.), DR 5/evil, resist acid and cold 10, darkvision, and protection from evil.'],
  ['Angelic Aspect, Greater', 'Spells', `dr =10 vs evil; speed:fly =60; sense:darkvision =60; immune:acid =1; immune:cold =1; resist:electricity =10; resist:fire =10; saves racial +4 vs poison; ${wardFrom(4, 'evil')}`, 'Wings (fly 60 ft.), DR 10/evil, immunity to acid and cold, and a protective aura against evil: +4 deflection to AC, +4 resistance on saves.'],
  ['Aspect of the Bear', 'Spells', 'ac natural +2 enhances; cmb enhancement +2', '+2 enhancement to natural armor and +2 on combat maneuvers.'],
  ['Aspect of the Falcon', 'Spells', 'skill:Perception competence +3; attack:ranged competence +1', '+3 competence on Perception, +1 competence on ranged attacks.'],
  ['Aspect of the Stag', 'Spells', 'ac dodge +2 against attacks of opportunity; speed enhancement +20', '+20 ft. speed, +2 dodge to AC against attacks of opportunity.'],
  ['Aspect of the Wolf', 'Spells', `${plusFour('Str')}; ${plusFour('Dex')}`, '+4 enhancement to Strength and Dexterity; scent.'],
  ['Barkskin', 'Spells', v => `ac natural +${capAt(5, 2 + Math.max(0, everyCl(3, v - 3)))} enhances`, 'Enhancement to natural armor: +2, one more for every 3 caster levels above 3rd, at most +5.', { ask: 'cl', also: 'natural armor druid' }],
  ['Blend', 'Spells', 'skill:Stealth circumstance +4', '+4 circumstance on Stealth, and you can hide without cover or concealment, while you move at most half your speed. Ends when you attack.'],
  ['Blend with Surroundings', 'Spells', () => `skill:Stealth +${20 - ((R || {}).acp || 0)}`, 'You look like a statue, a bush or another object of your size: +20 on Stealth while you stay still, even when observed, and no armor check penalty on Stealth (counted in the bonus). Ends when you move.'],
  ['Bless', 'Spells', 'attack morale +1; saves morale +1 vs fear', '+1 morale on attacks and on saves against fear.'],
  ['Blessing of Fervor', 'Spells', (v, p) => ({ '+2 attack, AC and Reflex': 'attack +2; ac dodge +2; ref dodge +2', '+30 ft. speed': 'speed enhancement +30' })[p] || '', 'Each round one of these: +30 ft. speed, one more attack, or +2 on attacks, AC and Reflex.', { pick: ['+2 attack, AC and Reflex', 'One more attack', '+30 ft. speed'], haste: p => p === 'One more attack' }],
  ['Blur', 'Spells', 'miss =20', 'Attacks against you miss 20% of the time.', { also: 'concealment' }],
  ['Burst of Speed', 'Spells', () => `speed +${/medium|heavy/.test((R || {}).armor) ? 10 : 20}`, '+20 ft. speed for a round (+10 in medium or heavy armor).'],
  ['Chameleon Stride', 'Spells', 'skill:Stealth +4', '+4 on Stealth; concealment (20% miss chance) from creatures more than 5 ft. away.'],
  ['Channel Vigor', 'Spells', (v, p) => ({ 'Mind': 'skill:Knowledge competence +4; skill:Perception competence +4; attack:ranged competence +4', 'Spirit': 'will competence +6; skill:Bluff competence +6; skill:Intimidate competence +6', 'Torso': 'fort competence +6; concentration competence +6' })[p] || 'attack +1; ac dodge +1; ref dodge +1; speed enhancement +30', 'Channel your energy into limbs (as haste), mind, spirit or torso.', { pick: ['Limbs (haste)', 'Mind', 'Spirit', 'Torso'], haste: p => /^Limbs/.test(p) }],
  ['Darkvision', 'Spells', 'sense:darkvision =60', 'Darkvision 60 ft.'],
  ['Deadly Juggernaut', 'Spells', v => `attack luck +${capAt(5, v)}; damage luck +${capAt(5, v)}; dr =${2 * capAt(5, v)} vs —`, '+1 luck on melee attacks and damage and DR 2/— for every foe you bring down, at most five times.', { ask: ['Kills', 1] }],
  ['Death Ward', 'Spells', 'saves morale +4 vs death effects', '+4 morale on saves against death effects; no negative levels, energy drain or negative energy effects.'],
  ['Displacement', 'Spells', 'miss =50', 'Attacks against you miss 50% of the time.', { also: 'concealment' }],
  ['Divine Favor', 'Spells', v => { const n = Math.max(1, capAt(3, everyCl(3, v))); return `attack luck +${n}; damage luck +${n}`; }, 'Luck bonus on attacks and weapon damage: +1 for every 3 caster levels, +1 to +3.', { ask: 'cl' }],
  ['Divine Power', 'Spells', v => { const n = Math.max(1, capAt(6, everyCl(3, v))); return `attack luck +${n}; damage luck +${n}; skill:Climb luck +${n}; skill:Swim luck +${n}`; }, 'Luck bonus on attacks, weapon damage and Strength skills (+1 for every 3 caster levels, at most +6), one more attack in a full attack, and temporary hit points.', { ask: 'cl', temp: v => String(v), haste: true }],
  ['Effortless Armor', 'Spells', '', 'Armor no longer slows you; its check penalty gets smaller.'],
  ['Elemental Body I', 'Spells that change your shape', (v, p) => ({ Air: 'Dex size +2; ac natural +2; speed:fly =60', Earth: 'Str size +2; ac natural +4', Fire: 'Dex size +2; ac natural +2; resist:fire =10', Water: 'Con size +2; ac natural +4; speed:swim =60' })[p] + '; sense:darkvision =60', 'A Small elemental. Armor melds into the form (switch it off on the Gear tab); slams and other attacks are not added.', { pick: ['Air', 'Earth', 'Fire', 'Water'], grow: 'Small', poly: true }],
  ['Entropic Shield', 'Spells', '', 'Ranged attacks against you miss 20% of the time.', { also: 'concealment miss chance' }],
  ['Expeditious Retreat', 'Spells', 'speed enhancement +30', '+30 ft. enhancement to land speed.'],
  ['False Life', 'Spells', '', 'Temporary hit points: 1d10 and 1 for each caster level, at most +10.', { ask: 'cl', temp: v => `1d10+${capAt(10, v)}` }],
  ['False Life, Greater', 'Spells', '', 'Temporary hit points: 2d10 and 1 for each caster level, at most +20.', { ask: 'cl', temp: v => `2d10+${capAt(20, v)}` }],
  ['Fly', 'Spells', v => `speed:fly =60; skill:Fly +${everyCl(2, v)}`, 'Fly 60 ft. (40 in medium or heavy armor), good maneuverability; half your caster level on Fly checks.', { ask: 'cl' }],
  ['Foresight', 'Spells', 'ac insight +2; ref insight +2', '+2 insight to AC and Reflex; never surprised or flat-footed.'],
  ['Freedom of Movement', 'Spells', '', 'You move and attack normally; grapple attempts against you fail.', { also: 'paralysis grapple web' }],
  ['Good Hope', 'Spells', 'attack morale +2; damage morale +2; saves morale +2; skills morale +2', '+2 morale on attacks, weapon damage, saves, skills and ability checks.'],
  ['Gravity Bow', 'Spells', '', 'Arrows and bolts deal damage as if one size larger.', { row: x => !!x.w && (W_IS.bow(x.w) || W_IS.crossbow(x.w)) && { up: 1 } }],
  ['Guidance', 'Spells', 'attack competence +1; saves competence +1; skills competence +1', '+1 competence on one attack, save or skill check: use it, then switch it off.'],
  ['Heroes\' Feast', 'Spells', 'attack morale +1; will morale +1; saves morale +4 vs poison and fear', '+1 morale on attacks and Will, +4 against poison and fear, temporary hit points.', { ask: 'cl', temp: v => `1d8+${capAt(10, everyCl(2, v))}` }],
  ['Heroism', 'Spells', 'attack morale +2; saves morale +2; skills morale +2', '+2 morale on attacks, saves and skills.'],
  ['Heroism, Greater', 'Spells', 'attack morale +4; saves morale +4; skills morale +4; immune:fear =1', '+4 morale on attacks, saves and skills, immunity to fear, temporary hit points.', { ask: 'cl', temp: v => String(capAt(20, v)) }],
  ['Holy Aura', 'Spells', 'ac deflection +4; saves resistance +4', '+4 deflection to AC and +4 resistance on saves; spell resistance 25 against evil spells.'],
  ['Holy Sword', 'Spells', '', 'A melee weapon becomes a +5 holy weapon: +5 on attacks and damage, 2d6 more against evil.', enhanceWeapon(x => isWeaponRow(x) && rowMelee(x), () => 5)],
  ['Invisibility', 'Spells', 'skill:Stealth +20; attack +2', '+20 on Stealth (+40 standing still), +2 on attacks against foes who can\'t see you; they lose Dexterity to AC. Ends when you attack.'],
  ['Invisibility, Greater', 'Spells', 'skill:Stealth +20; attack +2', '+20 on Stealth (+40 standing still), +2 on attacks against foes who can\'t see you; they lose Dexterity to AC. Doesn\'t end when you attack.'],
  ['Ironskin', 'Spells', v => `ac natural +${capAt(7, 4 + Math.max(0, everyCl(4, v - 4)))} enhances`, 'Enhancement to natural armor: +4, one more for every 4 caster levels above 4th, at most +7.', { ask: 'cl' }],
  ['Jump', 'Spells', v => `skill:Acrobatics enhancement +${v >= 9 ? 30 : v >= 5 ? 20 : 10} when jumping`, 'Enhancement on Acrobatics checks to jump: +10, +20 at 5th, +30 at 9th.', { ask: 'cl' }],
  ['Keen Edge', 'Spells', '', 'Doubles the threat range of a slashing or piercing weapon.', { pick: buffWeapons(isWeaponRow), row: (x, { pick }) => isWeaponRow(x) && onPick(x, pick) && { note: 'Keen edge: the threat range is doubled (not with Improved Critical or a keen weapon)' } }],
  ['Lead Blades', 'Spells', '', 'Your melee weapons deal damage as if one size larger.', { row: x => isWeaponRow(x) && rowMelee(x) && { up: 1 } }],
  ['Longstrider', 'Spells', 'speed enhancement +10', '+10 ft. enhancement to land speed.'],
  ['Mage Armor', 'Spells', 'ac armor +4', '+4 armor bonus to AC (doesn\'t add to worn armor).'],
  ['Magic Circle against Evil', 'Spells', (v, p) => wardFrom(2, p), '+2 deflection to AC and +2 resistance on saves against that alignment, for everyone within 10 ft.', { pick: WARD_AGAINST, also: 'magic circle against good chaos law' }],
  ['Magic Fang', 'Spells', '', '+1 enhancement on attacks and damage of one natural weapon or unarmed strike.', enhanceWeapon(isBodyRow, () => 1)],
  ['Magic Fang, Greater', 'Spells', '', 'One natural weapon gets +1 for every 4 caster levels, at most +5.', { ask: 'cl', ...enhanceWeapon(isBodyRow, v => Math.max(1, capAt(5, everyCl(4, v)))) }],
  ['Magic Vestment', 'Spells', (v, p) => `ac ${p === 'Shield' ? 'shield' : 'armor'} +${Math.max(1, capAt(5, everyCl(4, v)))} stacks`, 'Enhancement on armor or a shield: +1 for every 4 caster levels, at most +5. For armor without an enhancement of its own; with one, type the difference as your own effect.', { ask: 'cl', pick: ['Armor', 'Shield'] }],
  ['Magic Weapon', 'Spells', '', '+1 enhancement on attacks and damage of one weapon.', enhanceWeapon(isWeaponRow, () => 1)],
  ['Magic Weapon, Greater', 'Spells', '', 'One weapon gets +1 for every 4 caster levels, at most +5.', { ask: 'cl', ...enhanceWeapon(isWeaponRow, v => Math.max(1, capAt(5, everyCl(4, v)))) }],
  ['Mind Blank', 'Spells', 'saves resistance +8 vs mind-affecting effects', '+8 resistance on saves against mind-affecting effects; hidden from divination.'],
  ['Mirror Image', 'Spells', '', 'Attacks may hit an image instead: 1d4 images and one for every 3 caster levels, at most 8.'],
  ['Paragon Surge', 'Spells', 'Dex enhancement +2; Int enhancement +2', '+2 enhancement to Dexterity and Intelligence, and a feat.'],
  ['Prayer', 'Spells', 'attack luck +1; damage luck +1; saves luck +1; skills luck +1', '+1 luck on attacks, weapon damage, saves and skills.'],
  ['Protection from Evil', 'Spells', (v, p) => wardFrom(2, p), '+2 deflection to AC and +2 resistance on saves against that alignment.', { pick: WARD_AGAINST, also: 'protection from good chaos law' }],
  ['Rage', 'Spells', 'Str morale +2; Con morale +2; will morale +1; ac -2', '+2 morale to Strength and Constitution, +1 morale on Will, -2 AC (the spell).'],
  ['Resist Energy', 'Spells', (v, p) => `resist:${p} =${v >= 11 ? 30 : v >= 7 ? 20 : 10}`, 'Resistance to one energy type: 10, 20 at 7th, 30 at 11th.', { ask: 'cl', pick: BUFF_ENERGIES, many: true, also: 'fire cold electricity acid sonic' }],
  ['Protection from Energy', 'Spells', '', 'Absorbs 12 damage of one energy type for each caster level, at most 120.', { pick: BUFF_ENERGIES, many: true }],
  ['Resistance', 'Spells', 'saves resistance +1', '+1 resistance on saves.'],
  ['See Invisibility', 'Spells', '', 'You see invisible and ethereal things.'],
  ['Shield', 'Spells', 'ac shield +4', '+4 shield bonus to AC; stops magic missiles.'],
  ['Shield of Faith', 'Spells', v => `ac deflection +${capAt(5, 2 + everyCl(6, v))}`, 'Deflection to AC: +2, one more for every 6 caster levels, at most +5.', { ask: 'cl' }],
  ['Shield Other', 'Spells', 'ac deflection +1; saves resistance +1', '+1 deflection to AC, +1 resistance on saves; the caster takes half of your damage.'],
  ['Spell Resistance', 'Spells', v => `sr =${12 + v}`, 'Spell resistance 12 + caster level.', { ask: 'cl' }],
  ['Spider Climb', 'Spells', 'speed:climb =20', 'Climb speed 20 ft. (with its +8 on Climb), even on ceilings.'],
  ['Stoneskin', 'Spells', 'dr =10 vs adamantine', 'DR 10/adamantine until it has stopped 10 points for each caster level, at most 150.'],
  ['Stunning Barrier', 'Spells', 'ac deflection +1; saves resistance +1', '+1 deflection to AC, +1 resistance on saves; stuns the first creature that hits you.'],
  ['Transformation', 'Spells', 'Str enhancement +4; Dex enhancement +4; Con enhancement +4; ac natural +4; fort competence +5', '+4 enhancement to Strength, Dexterity and Constitution, +4 natural armor, +5 competence on Fortitude, base attack bonus equal to your level. You can\'t cast spells.', { fullBab: true }],
  ['True Strike', 'Spells', 'attack insight +20', '+20 insight on your next attack: use it, then switch it off.'],
  ['Unbreakable Heart', 'Spells', 'saves morale +4 vs mind-affecting effects that rely on negative emotions', '+4 morale on saves against effects that work on despair, fear or anger.'],
  ['Virtue', 'Spells', '', '1 temporary hit point.', { temp: () => '1' }],
  ['Weapon of Awe', 'Spells', '', 'One weapon gets a +2 sacred bonus on damage; critical hits leave the target shaken.', { pick: buffWeapons(isWeaponRow), row: (x, { pick }) => isWeaponRow(x) && onPick(x, pick) && { dmg: 2 } }],
  ['Wrath', 'Spells', v => { const n = Math.max(1, capAt(3, everyCl(3, v))); return `attack morale +${n}; damage morale +${n}`; }, 'Morale on attacks and weapon damage against one enemy: +1 for every 3 caster levels, +1 to +3.', { ask: 'cl' }],
  /* ----- size and shape ----- */
  ['Alter Self', 'Spells that change your shape', (v, p) => p === 'Small' ? 'Dex size +2' : 'Str size +2', 'A humanoid: Small +2 Dexterity, Medium +2 Strength.', { pick: ['Medium', 'Small'], grow: (v, p) => p, poly: true }],
  ['Animal Growth', 'Spells that change your shape', 'Str size +8; Con size +4; Dex size -2; ac natural +2', 'For an animal: one size larger, +8 Strength, +4 Constitution, -2 Dexterity, +2 natural armor.', { grow: 1 }],
  ['Beast Shape I', 'Spells that change your shape', (v, p) => p === 'Small' ? 'Dex size +2; ac natural +1' : 'Str size +2; ac natural +2', 'A Small or Medium animal. Armor melds into the form (switch it off on the Gear tab); its attacks are not added.', { pick: ['Medium', 'Small'], grow: (v, p) => p, poly: true }],
  ['Beast Shape II', 'Spells that change your shape', (v, p) => p === 'Tiny' ? 'Dex size +4; Str size -2; ac natural +1' : 'Str size +4; Dex size -2; ac natural +4', 'A Tiny or Large animal. Armor melds into the form (switch it off on the Gear tab); its attacks are not added.', { pick: ['Large', 'Tiny'], grow: (v, p) => p, poly: true }],
  ['Enlarge Person', 'Spells that change your shape', 'Str size +2; Dex size -2', 'One size larger with your gear: +2 Strength, -2 Dexterity, -1 on attacks and AC, bigger weapons, 10 ft. reach when Large.', { grow: 1, also: 'large size' }],
  ['Form of the Dragon I', 'Spells that change your shape', 'Str size +4; Con size +2; ac natural +4; speed:fly =60; sense:darkvision =60', 'A Medium dragon: bite, claws, wings and a breath weapon (not added to the attacks). Armor melds into the form (switch it off on the Gear tab).', { grow: 'Medium', poly: true }],
  ['Giant Form I', 'Spells that change your shape', 'Str size +6; Dex size -2; Con size +4; ac natural +4; sense:darkvision =60', 'A Large giant: +6 Strength, -2 Dexterity, +4 Constitution, +4 natural armor.', { grow: 'Large', poly: true }],
  ['Monstrous Physique I', 'Spells that change your shape', (v, p) => p === 'Small' ? 'Dex size +2; ac natural +1' : 'Str size +2; ac natural +2', 'A Small or Medium monstrous humanoid.', { pick: ['Medium', 'Small'], grow: (v, p) => p, poly: true }],
  ['Reduce Person', 'Spells that change your shape', 'Dex size +2; Str size -2', 'One size smaller with your gear: +2 Dexterity, -2 Strength, +1 on attacks and AC, smaller weapons.', { grow: -1, also: 'small size' }],
  ['Righteous Might', 'Spells that change your shape', (v, p) => `Str size +4; Con size +4; Dex size -2; ac natural +2 enhances; dr =${v >= 15 ? 10 : 5} vs ${p}`, 'One size larger: +4 Strength and Constitution, -2 Dexterity, +2 natural armor, damage reduction.', { ask: 'cl', pick: ['evil', 'good'], grow: 1 }],
  /* ----- class abilities of allies ----- */
  ['Inspire Courage', 'Class abilities of allies', v => `attack competence +${songStep(v)}; damage competence +${songStep(v)}; saves morale +${songStep(v)} vs charm and fear`, 'Bard song: competence on attacks and weapon damage, morale on saves against charm and fear (+1; +2 at 5th, +3 at 11th, +4 at 17th).', { ask: 'lv:Bard', also: 'bardic performance bard song' }],
  ['Inspire Competence', 'Class abilities of allies', (v, p) => `skill:${p} competence +${Math.max(2, 2 + everyCl(4, v - 3))}`, 'Bard song: +2 competence on one skill, one more for every 4 bard levels above 3rd.', { ask: 'lv:Bard', pick: () => allSkillNames(), also: 'bardic performance bard song' }],
  ['Inspire Greatness', 'Class abilities of allies', 'attack competence +2; fort competence +1', 'Bard song: +2 competence on attacks, +1 competence on Fortitude, two bonus Hit Dice of temporary hit points.', { temp: () => { const c = R ? 2 * R.mod[bodyAbility()] : 0; return `2d10${c ? sgn(c).replace('−', '-') : ''}`; }, also: 'bardic performance bard song' }],
  ['Inspire Heroics', 'Class abilities of allies', 'saves morale +4; ac dodge +4', 'Bard song: +4 morale on saves, +4 dodge to AC.', { also: 'bardic performance bard song' }],
  ['Inspired Rage', 'Class abilities of allies', v => { const s = v >= 16 ? 6 : v >= 8 ? 4 : 2; return `Str morale +${s}; Con morale +${s}; will morale +${1 + everyCl(4, v)}; ac -1`; }, 'Skald\'s raging song: morale to Strength and Constitution (+2; +4 at 8th, +6 at 16th) and on Will, -1 AC. No spellcasting or patient skills.', { ask: 'lv:Skald', also: 'raging song skald' }],
  ['Flagbearer', 'Class abilities of allies', 'attack morale +1; damage morale +1; saves morale +1 vs charm and fear', 'An ally with the feat holds a flag within 30 ft.: +1 morale on attacks, weapon damage and saves against charm and fear.'],
  ['Cavalier\'s Banner', 'Class abilities of allies', v => `saves morale +${2 + everyCl(5, v - 5)} vs fear; attack morale +${1 + everyCl(5, v - 5)} when charging`, 'Within 60 ft. of the banner: morale on saves against fear and on charge attacks.', { ask: ['Cavalier level', 5] }],
  ['Aura of Courage', 'Class abilities of allies', 'saves morale +4 vs fear', 'Within 10 ft. of a paladin: +4 morale on saves against fear.', { also: 'paladin' }],
  ['Aura of Resolve', 'Class abilities of allies', 'saves morale +4 vs charm', 'Within 10 ft. of a paladin: +4 morale on saves against charm.', { also: 'paladin' }],
  ['Ward (hex)', 'Class abilities of allies', v => { const n = v >= 16 ? 4 : v >= 8 ? 3 : 2; return `ac deflection +${n}; saves resistance +${n}`; }, 'Witch hex: +2 deflection to AC and +2 resistance on saves until you are hit or fail a save (+3 at 8th, +4 at 16th).', { ask: 'lv:Witch', also: 'witch' }],
  ['Fortune (hex)', 'Class abilities of allies', '', 'Witch hex: once a round roll a d20 twice and take the better one.', { also: 'witch' }],
  ['Mutagen (infused)', 'Class abilities of allies', (v, p) => `${p} alchemical +4; ${{ Str: 'Int', Dex: 'Wis', Con: 'Cha' }[p]} -2; ac natural +2`, 'An alchemist\'s mutagen: +4 alchemical to one physical score, -2 to its mental one, +2 natural armor.', { pick: ['Str', 'Dex', 'Con'], also: 'alchemist' }],
  /* ----- at the table ----- */
  ['Aid Another', 'At the table', (v, p) => ({ 'AC': 'ac +2', 'Skill check': 'skills +2' })[p] || 'attack +2', 'An ally helps you: +2 on your next attack, to AC against one attack, or on a skill check.', { pick: ['Attack', 'AC', 'Skill check'] }],
  ['Cover', 'At the table', (v, p) => ({ 'Partial': 'ac +2; ref +1', 'Soft (creatures in the way)': 'ac +4', 'Improved': 'ac +8; ref +4' })[p] || 'ac +4; ref +2', 'Something solid stands between you and the attacker.', { pick: ['Cover', 'Partial', 'Soft (creatures in the way)', 'Improved'] }],
  ['Concealment', 'At the table', (v, p) => `miss =${p === 'Total' ? 50 : 20}`, 'Fog, darkness, foliage: attacks against you miss 20% (total: 50%) of the time.', { pick: ['Partial', 'Total'] }],
  ['Higher Ground', 'At the table', '', '+1 on melee attacks.', { row: x => rowMelee(x) && { atk: 1 } }],
  ['Antitoxin', 'At the table', 'fort alchemical +5 vs poison', '+5 alchemical on Fortitude against poison for an hour.'],
  ['Antiplague', 'At the table', 'fort alchemical +5 vs disease', '+5 alchemical on Fortitude against disease for a day.'],
  ['Squeezing', 'Harmful', 'attack -4; ac -4', 'In a space too narrow for you: -4 on attacks and AC, every square counts double.'],
  /* ----- harmful ----- */
  ['Ability Damage or Penalty', 'Harmful', (v, p) => `${p} damage -${evenLoss(v)}`, '-1 on everything the score does for every 2 points.', { ask: ['Points', 2], pick: ABIL, many: true, also: 'poison ' + ABIL.map(a => fullAbility(a)).join(' ') }],
  ['Ability Drain', 'Harmful', (v, p) => `${p} drain -${Math.abs(v)}`, 'The score itself is lower until it is restored.', { ask: ['Points', 2], pick: ABIL, many: true, also: ABIL.map(a => fullAbility(a)).join(' ') }],
  ['Archon\'s Aura', 'Harmful', 'attack -2; saves -2; ac -2', '-2 on attacks, AC and saves within 20 ft. of the caster.'],
  ['Bane', 'Harmful', 'attack -1; saves -1 vs fear', '-1 on attacks and on saves against fear.'],
  ['Bestow Curse', 'Harmful', (v, p) => p === '-4 attacks, saves, skills' ? 'attack -4; saves -4; skills -4' : `${/^\w+/.exec(p)[0]} curse -6`, '-6 to an ability score, or -4 on attacks, saves, skills and ability checks.', { pick: ['-4 attacks, saves, skills', ...ABIL.map(a => a + ' -6')] }],
  ['Crushing Despair', 'Harmful', 'attack -2; saves -2; skills -2; damage -2', '-2 on attacks, saves, skills, ability checks and weapon damage.'],
  ['Doom', 'Harmful', FEARED, 'Shaken: -2 on attacks, saves, skills and ability checks.'],
  ['Evil Eye', 'Harmful', (v, p) => ({ AC: 'ac', Attacks: 'attack', Saves: 'saves', Skills: 'skills' })[p] + ` -${v >= 8 ? 4 : 2}`, 'Witch hex: -2 (-4 from 8th level) on AC, attacks, saves or skills.', { ask: ['Witch level', 1], pick: ['AC', 'Attacks', 'Saves', 'Skills'], many: true, also: 'witch hex' }],
  ['Faerie Fire', 'Harmful', 'skill:Stealth -20', 'Outlined in light: no help from blur, displacement, invisibility or concealment; -20 on Stealth.'],
  ['Misfortune (hex)', 'Harmful', '', 'Witch hex: roll every d20 twice and take the worse one.', { also: 'witch' }],
  ['Prayer (an enemy\'s)', 'Harmful', 'attack -1; damage -1; saves -1; skills -1', '-1 on attacks, weapon damage, saves and skills.'],
  ['Ray of Enfeeblement', 'Harmful', v => `Str enfeeblement -${evenLoss(v)}`, 'Penalty to Strength: 1d6 and 1 for every 2 caster levels, at most 1d6+5.', { ask: ['Points', 6] }],
  ['Slow', 'Harmful', 'attack -1; ac -1; ref -1', '-1 on attacks, AC and Reflex, half speed, only one move or standard action a turn.', { half: true }],
  ['Touch of Idiocy', 'Harmful', v => ['Int', 'Wis', 'Cha'].map(a => `${a} idiocy -${evenLoss(v)}`).join('; '), 'Penalty of 1d6 to Intelligence, Wisdom and Charisma.', { ask: ['Points', 4] }],
];
/** Words by which a condition is found: what puts it on you. */
const CONDITION_WORDS = { Blinded: 'blindness glitterdust', Confused: 'confusion', Dazed: 'daze', Dazzled: 'flare', Deafened: 'blindness/deafness', 'Energy drained': 'negative level enervation energy drain vampire', Entangled: 'entangle web tanglefoot bag net',
  Exhausted: 'ray of exhaustion waves', Fascinated: 'hypnotic pattern fascinate', Fatigued: 'touch of fatigue after rage tired', Frightened: 'fear cause fear scare', Grappled: 'grapple grab', Helpless: 'sleep hold bound', Nauseated: 'stinking cloud',
  Panicked: 'fear', Paralyzed: 'hold person ghoul paralysis', Pinned: 'pin grapple', Prone: 'trip grease knocked down', Shaken: 'intimidate demoralize fear scared', Sickened: 'stench', Staggered: 'staggering slow', Stunned: 'stunning fist stun', Unconscious: 'sleep knocked out' };
