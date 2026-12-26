/* ---------- cybertech (Technology Guide pg. 34-38) ----------
   Implants are gear rows whose record has the group "cybertech" (paizo-extra/technology.json): slot "cybertech body" and
   imp, the implantation value. Their slots are not those of worn magic items. All implants together may not have a higher
   implantation value than the character's Constitution or Intelligence score; while they do, saving throws take a -4 penalty.
   An Implant Mesh (its own gear row) takes one other implant out of its slot. */
const isImplant = rec => !!rec && rec.g === 'cybertech';
const implants = () => C.gear.filter(g => !g.off && !g.forComp).map(g => ({ g, rec: findItem(g.item) })).filter(x => isImplant(x.rec));
const implantTotal = () => implants().reduce((t, x) => t + (x.rec.imp || 0) * Math.max(1, +x.g.qty || 1), 0);
/** The most the body and the mind can take: { v, a }. A creature without one of the scores is limited by the other. */
function implantLimit(R) {
  if (hasOption('Psychic', 'Mind Over Augmentation')) return { v: R.abil.Int.total + 4, a: 'Intelligence' };
  return [['Con', 'Constitution'], ['Int', 'Intelligence']].filter(([a]) => !R.abil[a].none).map(([a, n]) => ({ v: R.abil[a].total, a: n })).sort((x, y) => x.v - y.v)[0] || { v: Infinity, a: '' };
}
/** The penalty for too many implants, as effects; calc() asks once the ability scores are known. */
const implantStrain = R => implantTotal() > implantLimit(R).v ? parseEffects('saves -4', 'Too many implants') : [];
function implantIssues(R) {
  const list = implants(); if (!list.length) return [];
  const out = [], total = implantTotal(), lim = implantLimit(R), bySlot = new Map(), names = x => x.map(g => esc(g.item)).join(', '), meshed = list.filter(x => /^implant mesh/i.test(x.rec.n)).length;
  if (total > lim.v) out.push({ id: 'implants', label: 'CHECK', bad: true, title: 'Too many implants', body: `Your implants have a total implantation value of ${total}, and your ${lim.a} allows ${lim.v}. One of them doesn't work, and you take a −4 penalty on all saving throws (included).` });
  for (const { g, rec } of list) { const s = rec.slot.replace(/^cybertech /, ''); if (s !== 'none') bySlot.set(s, [...(bySlot.get(s) || []), ...Array(Math.max(1, +g.qty || 1)).fill(g)]); }
  let spare = meshed;
  for (const [slot, held] of bySlot) { // an implant mesh takes one implant out of its slot; there are two arms
    let over = held.length - (slot === 'arm' ? 2 : 1); const used = Math.min(spare, Math.max(0, over)); spare -= used; over -= used;
    if (over > 0) out.push({ id: 'implantslot:' + slot, label: 'CHECK', bad: true, title: `Two implants in the ${slot} slot`, body: `${names([...new Set(held)])}: a slot holds one piece of cybertech, unless an implant mesh is built into the other.` });
  }
  return out;
}
