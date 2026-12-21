/* ---------- Gambit house rule warnings ----------
   With the Gambit house rules switched on, choices that break an adopted rule (R0001-R0013) show as CHECK items in
   Rulings and in the step list, each naming the rule. Rules the builder already applies itself (traits R0008, hero
   points, background skills) are not repeated here. Called from openItems (40-open-items.js). */
const UNCHAINED_OF = { 'Barbarian': 'Barbarian (Unchained)', 'Monk': 'Monk (Unchained)', 'Rogue': 'Rogue (Unchained)', 'Summoner': 'Summoner (Unchained)' };
function gambitIssues(R) {
  if (!C.gambit) return [];
  const out = []; const add = (id, title, body) => out.push({ id: 'gambit:' + id, label: 'CHECK', bad: true, title: 'Gambit: ' + title, body });
  if (C.race.mode === 'custom') { const rp = rpTotal().tot; if (rp > 25) add('rp', `custom race is ${rp} RP (R0001)`, 'The Gambit house rules cap a built race at 25 race points. Remove traits on the Race tab until it is 25 or less.'); }
  if (+C.pbBudget !== 25) add('pb', `point buy is ${C.pbBudget}, not 25 (R0006)`, 'The Gambit uses a 25-point buy. Set the budget to 25 on the Abilities tab.');
  const tp = [...chosenFeats().map(f => [findFeat(f.n), 'feat']), ...(C.traits || []).map(t => [TRAIT.get(lc(t.n)), 'trait']), ...(C.gear || []).map(g => [findItem(g.item), 'item'])]
    .filter(([r]) => r && (r.tags || []).includes('third-party')).map(([r, k]) => `${r.n} (${k})`);
  if (tp.length) add('3pp', `third-party content (R0002)`, `Third-party content is banned unless the GM agrees: ${tp.map(esc).join(', ')}. The Elephant in the Room is the adopted exception.`);
  if (gestaltOn()) add('gestalt', 'gestalt is not in the house rules', 'The Gambit house rules don\'t include gestalt. Ask your GM before using it.');
  if (C.mythic && C.mythic.on) add('mythic', 'mythic is not in the house rules', 'The Gambit house rules don\'t include mythic tiers. Ask your GM before using them.');
  const chained = heldClasses().map(([c]) => c).filter(c => UNCHAINED_OF[c]);
  if (chained.length) add('unchained', `${chained.join(', ')}: the Gambit uses Unchained (R0004)`, `R0004 adopts the Unchained classes. Use ${chained.map(c => UNCHAINED_OF[c]).join(', ')} unless your GM agrees to the original.`);
  const guns = (C.gear || []).filter(g => { const e = EQUIP.get(lc(String(g.item || '').replace(/\s*\(.*\)$/, ''))); return e && W_IS.firearm(e) && e.gp && +g.market >= e.gp; });
  if (guns.length) add('guns', 'firearms cost a tenth (R0002)', `Firearms are simple weapons at 1/10 of the listed price in the Gambit. Lower the price of: ${guns.map(g => esc(g.item)).join(', ')} (Gear tab).`);
  return out;
}
