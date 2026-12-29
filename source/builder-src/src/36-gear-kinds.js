/* ---------- what kind of thing a gear row is ----------
   gearKind(g)  'weapon' | 'armor' | 'worn' | 'pack': the sections of the Gear tab.
   rowAbils()   the abilities a new attack row starts with.
   gearWorn(g)  worn or held, as against carried in the pack (potions, scrolls, wands, ammunition, tools, slotless
                items without a bonus). A saved or exported character says so per item ("worn"), so a virtual table
                knows what is in the pack.
   metalArmor() names of metal armor and shields in use, for the classes that may not wear metal. */
const WORN_SLOT = /^(ring|belt|waist|body|chest|torso|eyes|goggles|feet|boots|hands?|gloves|head|helmet|headband|face|mask|neck|necklace|amulet|mantle|shoulders?|cloak|back|wrists?|swift belt)\b/;
function gearKind(g) {
  const made = g.made && g.made.mode; if (made) return made === 'weapon' ? 'weapon' : /armor|shield/.test(made) ? 'armor' : 'pack';
  const w = weaponOf(g.item).w, it = findItem(g.item) || {}, grp = it.g || '';
  if (w && /^weapons-/.test(w.g || '')) return w.dmg ? 'weapon' : 'pack'; // no damage of its own: arrows, bullets, black powder
  if (/^armor-(light|medium|heavy|shield)/.test((w || {}).g || '') || armorEffect(g.item) || /^armor-/.test(grp) || /^(armor|shield)/.test(it.slot || '')) return 'armor';
  if (/^weapons-/.test(grp)) return 'weapon';
  return WORN_SLOT.test(it.slot || '') || grp === 'rings' || grp === 'gear-clothing' || (/^(wondrous|intelligent|cybertech)/.test(grp) || !grp) && !/^(potion|scroll|wand|oil|elixir)\b/i.test(g.item) && parseEffects(g.effects, '').length ? 'worn' : 'pack';
}
/** The abilities a new attack row starts with: "auto", worked out from the weapon and the feats each time (autoAbils, 34-feat-rules.js). */
const rowAbils = () => ({ abil: '', dmgAbil: '' });
const wearing = item => C.gear.some(g => !g.off && !g.forComp && (lc(g.item) === lc(item) || lc((namedOn(g.item) || {}).n) === lc(item)));
const gearWorn = g => !g.off && gearKind(g) !== 'pack';
const metalArmor = () => C.gear.filter(g => !g.off && !g.forComp && gearKind(g) === 'armor' && /\b(chain|scale|breastplate|plate|banded|splint|mail|chainmail|steel|mithral|adamantine)\b/i.test(bareArms(g.item)) && !/ironwood|darkwood|wooden|dragonhide|bone|wild\b/i.test(bareArms(g.item))).map(g => g.item);
const NO_METAL = {
  Druid: 'A druid who does can\'t cast druid spells or use supernatural or spell-like class abilities, then and for 24 hours after.',
  Shifter: 'A shifter who does can\'t use the aspect, claws, wild shape or other supernatural or spell-like abilities, then and for 24 hours after.',
};
/** The rulings about metal armor, for each class held that may not wear it. */
const metalIssues = () => { const worn = metalArmor(); return worn.length ? Object.keys(NO_METAL).filter(c => levelsIn(c, C.level)).map(c => ({ id: 'metal', label: 'CHECK', bad: true, title: 'Metal armor or shield', body: `${esc(worn.join(', '))}: ${c.toLowerCase()}s may not wear metal armor or use metal shields. ${NO_METAL[c]} Hide, leather, wooden shields and dragonhide are fine.` })) : []; };
/** Body armor or a shield the character isn't proficient with: its check penalty also applies to attack rolls and to every
    Strength and Dexterity skill. Without a check penalty nothing happens, so nothing is said. */
function armorNotHeld() {
  const can = armorHeld(), out = [], worn = armorWorn(true), held = C.gear.filter(g => !g.off && !g.forComp && /\bac shield \+/i.test(g.effects || '')).map(g => lc(bareArms(g.item)));
  if (worn && !can.has(worn + ' armor')) out.push(worn + ' armor');
  for (const n of held) { const kind = /tower/.test(n) ? 'tower shield' : /buckler/.test(n) ? 'buckler' : 'shield'; if (!can.has(kind)) out.push(kind + 's'); }
  return [...new Set(out)];
}
/** What that costs on attack rolls (0 or less): the check penalties of the pieces worn without proficiency. shield: the shield's own part of R.acp. */
function armorAttackPenalty(R, shield) {
  if (!R.acp) return 0; const no = armorNotHeld(), held = Math.min(shield, -R.acp);
  return -((no.some(n => /armor/.test(n)) ? -R.acp - held : 0) + (no.some(n => !/armor/.test(n)) ? held : 0)) || 0;
}
function armorProfIssues(R) {
  const out = R.acp ? armorNotHeld() : [], worn = armorWorn(true);
  return out.length ? [{ id: 'armorprof', label: 'CHECK', bad: true, title: `Not proficient with ${out.join(' or ')}`, body: `Its armor check penalty (${R.acpAttack}) also applies to attack rolls, which the builder counts, and to every Strength and Dexterity skill. Wear a kind your class can use, or take the proficiency feat.${worn && worn !== armorWorn() ? ' Mithral makes armor count as lighter, but not for proficiency.' : ''}` }] : [];
}
