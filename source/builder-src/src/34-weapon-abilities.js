/* ---------- special abilities of weapons on the Attacks table ----------
   An attack row's name says what the weapon is: "+1 keen agile rapier". readArms() (68-item-text.js) reads the abilities
   from it; here is what they change. attackRows (30-calc.js) asks for it:
     weaponAbilityMods()  what always counts: keen; furious while a rage is switched on
     agileFor()           agile: Dexterity to damage with a finesse weapon; never more than once the modifier
     impactDice()         impact: the damage dice of a weapon one size larger
     adaptiveBow()        adaptive: the whole Strength bonus on a composite bow (autoAbils, 34-feat-rules.js)
     wielderEffects()     what they give whoever holds the weapon: dueling, grounding (in the effects list, calc)
     weaponExtras()       extra damage and attacks that depend on the target or the moment, as lines beside the row */
const WEAPON_ABILITIES = new Map(); // weapon name -> its abilities' names
function weaponAbilities(name) {
  const k = String(name || ''); let v = WEAPON_ABILITIES.get(k);
  if (!v) { const A = /\s/.test(k) ? readArms(k) : null; v = A && A.mode === 'weapon' ? A.abil.map(it => (it.base || it).n) : []; if (WEAPON_ABILITIES.size > 500) WEAPON_ABILITIES.clear(); WEAPON_ABILITIES.set(k, v); }
  return v;
}
const hasWeaponAbility = (row, n) => weaponAbilities(row.weapon || row.name).includes(n);
/** Whether an ability works on this weapon: keen does nothing on a mace. */
const weaponAbilityOn = (w, row, n) => !!w && hasWeaponAbility(row, n) && (!WEAPON_FIT[n] || WEAPON_FIT[n][1](w));
const raging = () => !!TABLE && TABLE.opts.some(n => /\brage\b|^bloodrage|^raging/i.test(n));
const weaponAbilityMods = (w, row) => [weaponAbilityOn(w, row, 'Keen') && { src: 'Keen', crit: true }, // like Improved Critical, and not on top of it
  raging() && weaponAbilityOn(w, row, 'Furious') && { src: 'Furious (raging)', atk: 2, dmg: 2 }];
const AGILE = 'agile weapon';
const agileFor = (w, base, row) => hasWeaponAbility(row, 'Agile') && finesseBy(w, base, row) ? AGILE : '';
const impactDice = (w, row, dice, size) => weaponAbilityOn(w, row, 'Impact') ? diceUp(dice, size) : dice;
const adaptiveBow = (w, name) => weaponAbilityOn(w, { weapon: name }, 'Adaptive');
const burst = kind => `+1d6 ${kind} damage; on a critical hit also 1d10 (2d10 with a ×3 weapon, 3d10 with ×4)`;
const WEAPON_EXTRAS = {
  'Flaming': '+1d6 fire damage', 'Frost': '+1d6 cold damage', 'Shock': '+1d6 electricity damage', 'Corrosive': '+1d6 acid damage',
  'Flaming Burst': burst('fire'), 'Icy Burst': burst('cold'), 'Shocking Burst': burst('electricity'), 'Corrosive Burst': burst('acid'),
  'Thundering': 'on a critical hit +1d8 sonic damage (2d8 with a ×3 weapon, 3d8 with ×4)',
  'Holy': '+2d6 damage against evil creatures', 'Unholy': '+2d6 damage against good creatures', 'Axiomatic': '+2d6 damage against chaotic creatures', 'Anarchic': '+2d6 damage against lawful creatures',
  'Bane': '+2 to hit and +2d6+2 damage against its chosen foe', 'Furious': '+2 to hit and damage while you rage',
  'Merciful': '+1d6 damage, all of it nonlethal', 'Vicious': '+2d6 damage, and 1d6 to you', 'Wounding': '1 bleed damage per hit, which adds up',
  'Speed': 'one more attack at the highest bonus in a full attack',
};
/** "Flaming: +1d6 fire damage" for each ability of the row's weapon that adds something at the table, and what a named sigil on it does (56-sigils-named.js). */
const weaponExtras = row => [...weaponAbilities(row.weapon || row.name).filter(n => WEAPON_EXTRAS[n] && !(n === 'Furious' && raging())).map(n => `${n}: ${WEAPON_EXTRAS[n]}`), ...namedLines(row.weapon || row.name)];
/** What some abilities give the wielder. All of it depends on the moment, so it is listed under "Only sometimes" on the sheet. */
const WIELDER_FX = {
  'Dueling': 'init enhancement +4 when the dueling weapon is in your hand; cmb +2 when using the dueling weapon to disarm; skill:Bluff +2 when feinting with the dueling weapon; cmd +2 vs being disarmed of the dueling weapon',
  'Countering': 'cmd +2 vs disarm and sunder attempts on the countering weapon', 'Repositioning': 'cmb enhancement +2 when repositioning with the weapon',
  'Grounding': 'saves competence +2 vs air and electricity effects', 'Neutralizing': 'saves competence +2 vs acid and earth effects', 'Quenching': 'saves competence +2 vs fire effects', 'Thawing': 'saves competence +2 vs ice effects',
  'Redeemed': 'skill:Knowledge (planes) competence +5 when used to identify evil outsiders', 'Valiant': 'cmd +4 vs disarm and sunder attempts of a foe you challenge; cmb +2 when disarming or sundering the weapon of a foe you challenge',
};
const wielderEffects = () => (C.attacks || []).flatMap(a => weaponAbilities(a.weapon || a.name).filter(n => WIELDER_FX[n]).flatMap(n => parseEffects(WIELDER_FX[n], `${n} weapon`)));
