/* ---------- technological items ----------
   The same kind of rows as GEAR_ROWS (36-gear-rows.js, where the format is explained), added to it below, for the Technology
   Guide's gear and cybertech: what build_data.py doesn't read. Things that run on charges for a while (a jetpack, a frenzychip)
   are "when" effects: listed under Only sometimes and in no total. Suits meant to be worn powered count as powered.
   TECH_COLORS: the ratings from brown to prismatic, for the items sold in every color. Pharmaceuticals and grenades have no
   rows, like potions. */
const TECH_ENERGY = n => ['acid', 'cold', 'electricity', 'fire'].map(e => `resist:${e} =${n}`).join('; ');
const TECH_COLORS = { black: 1, white: 2, gray: 3, green: 4, red: 5, blue: 6, orange: 7, prismatic: 10 };
const SEALED_SUIT = `immune:inhaled poisons and diseases =1; ${TECH_ENERGY(10)}`;
const TECH_GEAR_ROWS = {
  // cybertech and artifacts
  'Arms of the Iron God': 'Str enhancement +4; skill:Climb circumstance +5; cmd +5 vs disarm', 'Cybernetic Arm': 'skill:Climb circumstance +5 when both arms are cybernetic',
  Frenzychip: 'Str morale +2 when the frenzychip is active; Dex morale +2 when the frenzychip is active; ref morale +1 when the frenzychip is active; will -2 when the frenzychip is active',
  'Optical Turrets': 'immune:blinded =1; immune:dazzled =1',
  'Powered Armor': `${SEALED_SUIT}; speed:fly =20; speed:fly =60 when in areas of no gravity; skill:Perception +10; sense:low-light vision =0; sense:darkvision =120`,
  // gear
  Chemalyzer: 'skill:Craft,Knowledge (engineering) competence +5 when identifying an unknown pharmaceutical, poison or chemical', 'Filter mask': 'immune:inhaled poisons and diseases =1',
  Jetpack: 'speed:fly =60 when the jetpack is running (90 in overdrive)', 'Motion tracker': 'skill:Perception circumstance +10 when noticing moving objects of size Tiny or larger within 30 feet',
  Magboots: '=skill:Climb circumstance +10 when climbing metal surfaces', 'Proximity helmet': '=skill:Perception competence +5 when noticing moving targets within 60 feet',
  'Laser sight': 'attack circumstance +1 when using the weapon it is attached to', 'Nutrient training node': 'Int inherent +1 when you have eaten from this node for 6 days in a row',
  'Veemod (gray)': 'sense:low-light vision =0', 'Veemod (blue)': 'sense:all-around vision =0', 'Veemod (orange)': 'sense:see in darkness =0', 'Veemod (prismatic)': 'sense:x-ray vision =20',
  // armor
  'Deep diving suit': 'immune:inhaled poisons =1; speed:swim =20 when the fins are out; skill:Swim +8 when the fins are out; speed =20 when the fins are out',
  'Gravity suit': 'cmd +5 vs bull rush, overrun and trip; speed:fly =60 when the suit is set to fly', 'HEV suit': SEALED_SUIT, Spacesuit: `${SEALED_SUIT}; speed:fly =20 when in areas of no gravity`,
  'Heavy weapon harness': 'attack circumstance +1 when using a harnessed heavy weapon and proficient with heavy weapons', 'Hard light shield': 'AC shield +2 vs the touch attacks of beam weapons and rays, except lasers',
  'Nanite ablative armor': 'saves resistance +4 vs nanite effects', 'Panic suit': `${TECH_ENERGY(5)}; saves +4 vs inhaled poisons and diseases`,
  'Smart armor (compact form)': 'dr =2', 'Smart armor (expanded form)': 'dr =2',
  // weapons
  'Arc pistol': 'attack circumstance +2 when shooting this pistol at metal targets or wearers of medium or heavy metal armor', Chainsaw: 'skill:Stealth -10 when the chainsaw is running; skill:Intimidate morale +2 when the chainsaw is running',
  'Gravity rifle': 'cmb +4 when using this rifle on its sustained setting', 'Nuclear resonator': 'skill:Stealth -4 when the resonator is active', 'Fleshnet cannon': 'attack -2 when using this cannon'
};
for (const [color, n] of Object.entries(TECH_COLORS)) {
  TECH_GEAR_ROWS[`E-pick (${color})`] = `skill:Disable Device competence +${n} vs electronic locks and devices`;
  TECH_GEAR_ROWS[`Force field (${color})`] = 'immune:critical hits =1 when the force field is active';
}
Object.assign(GEAR_ROWS, TECH_GEAR_ROWS);
// A cortex gun is used once, for good, on the ability score it is set to.
GEAR_OPTIONS.push([/^cortex gun \(mark (i{1,3}|iv|v)\)$/i, m => pickEach(ABIL, a => `${a} inherent +${['i', 'ii', 'iii', 'iv', 'v'].indexOf(lc(m[1])) + 1}`)]);
