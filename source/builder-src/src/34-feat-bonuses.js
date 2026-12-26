/* ---------- bonuses from feats that need the finished ability scores ----------
   Plain bonuses are effects (featEffect, 20-effects.js; build_data.py reads most from the feat texts). These depend on an
   ability modifier, base attack bonus or the weapons in hand, so calc() adds them once those are known. */
function featBonuses(R, L) {
  const out = [], M = R.mod;
  if (hasFeat('Intimidating Prowess') && M.Str) out.push({ t: 'skill:Intimidate', type: 'untyped', v: M.Str, src: 'Feat: Intimidating Prowess (Str)' });
  if (hasFeat('Defensive Combat Training') && L > R.bab) out.push({ t: 'cmd', type: 'untyped', v: L - R.bab, src: 'Feat: Defensive Combat Training (Hit Dice as base attack bonus)' });
  return out;
}
/** Two-Weapon Defense: a shield bonus while two weapons (an attack row marked "off hand") are in use. */
const twoWeaponDefense = () => { const v = hasFeat('Greater Two-Weapon Defense') ? 3 : hasFeat('Improved Two-Weapon Defense') ? 2 : hasFeat('Two-Weapon Defense') ? 1 : 0;
  return v && C.attacks.some(a => a.hand === 'off' && !/unarmed/i.test(a.weapon || '')) ? [{ t: 'ac', type: 'shield', v, src: 'Two-Weapon Defense (two weapons in use)' }] : []; };
/** The ability for combat maneuvers: Strength; Dexterity for Tiny and smaller creatures, or with Agile Maneuvers (Agile Combatant) when it's better. */
function maneuverAbil(R, size) {
  if (size[0] >= 2) return { a: 'Dex', src: 'Dex (Tiny or smaller)' };
  const by = ['Agile Maneuvers', 'Agile Combatant'].find(hasFeat); // the second: Elephant in the Room's name for it
  return by && R.mod.Dex > R.mod.Str ? { a: 'Dex', src: `Dex (${by})` } : { a: 'Str', src: 'Str' };
}
