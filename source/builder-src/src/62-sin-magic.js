/* ---------- sin magic: the wizard archetype Hidden Sin Empire Specialist (Hidden Middle Sea Magic pg. 17) ----------
   A specialist in one of the seven schools of the hidden sin-wizards, with rules that differ from the other specialists' (62-rogue-arcane.js):
     - two extra spell slots of each spell level instead of one, and both hold the same spell of the school (sinSlots, sinPairMissing);
     - the two opposition schools come with the school (SIN_SCHOOLS). They are prohibited: their spells can't be prepared at all, as
       if they weren't on the wizard list (sinBarred, asked by spellBarred), and their scrolls and wands take Use Magic Device;
     - the feat New Hidden Sin Empire Magic lets the player choose one of the two; the other stays as it is.
   Nothing new is saved: C.school is the school, C.opp[0] and [1] count only with the feat, C.opp[2] is a familiar adept's third school.
   Everything that shows or asks for opposition schools goes through oppSchools(), so a character saved with others is right too. */
const SIN_SCHOOLS = { // school: [sin, prohibited schools]
  Abjuration: ['envy', 'Evocation', 'Necromancy'], Conjuration: ['sloth', 'Evocation', 'Illusion'], Enchantment: ['lust', 'Necromancy', 'Transmutation'], Evocation: ['wrath', 'Abjuration', 'Conjuration'],
  Illusion: ['pride', 'Conjuration', 'Transmutation'], Necromancy: ['gluttony', 'Abjuration', 'Enchantment'], Transmutation: ['greed', 'Enchantment', 'Illusion'],
};
const sinMage = () => hasArch('Hidden Sin Empire Specialist') && !schoolGone();
/** { school, sin, fixed: [two schools] } of a Hidden Sin Empire specialist; null for other wizards and while no school of the seven is chosen. */
function sinMagic() {
  if (!sinMage() || !C.school) return null; const school = cap(schoolWord()), r = SIN_SCHOOLS[school]; return r ? { school, sin: r[0], fixed: r.slice(1) } : null;
}
const sinChoice = () => hasFeat('New Hidden Sin Empire Magic');
/** The opposition schools that count, by name ("Evocation"): the chosen ones, or those the sin prohibits. */
function oppSchools() {
  const chosen = (C.opp || []).filter(Boolean), S = sinMagic(); if (!S) return sinMage() ? [] : chosen;
  const two = (C.opp || []).slice(0, 2).filter(Boolean), own = sinChoice() && two.length === 2 && two[0] !== two[1] && two.some(x => S.fixed.includes(x));
  return [...new Set([...(own ? two : S.fixed), ...(C.opp || []).slice(2).filter(Boolean)])];
}
/** Extra slots of each spell level for the school. */
const sinSlots = () => sinMagic() ? 2 : 1;
/** Why a Hidden Sin Empire specialist can't prepare this spell, or ''. */
function sinBarred(sp, cls) {
  const S = cls === 'Wizard' && sp && sinMagic(); if (!S) return ''; const barred = oppSchools().slice(0, 2).find(x => lc(x) === lc(sp.sch));
  return barred ? `${/^[AEIOU]/.test(barred) ? 'an' : 'a'} ${lc(barred)} spell, a prohibited school of ${S.sin} magic` : '';
}
/** Spell levels whose list uses the extra slots for something else than one spell of the school prepared twice. K: the wizard's caster numbers. */
function sinPairMissing(K) {
  const S = K.ci.cls === 'Wizard' && sinMagic(); if (!S) return []; const book = C[K.store.prepared] || {};
  return Object.keys(K.spd).map(Number).filter(s => { const d = K.spd[s], list = (book[s] || []).filter(Boolean), over = s > 0 && d.dom ? list.length - (d.total - d.dom) : 0; if (over <= 0) return false;
    const n = new Map(); for (const x of list) { const sp = spellNamed(x); if (sp && lc(sp.sch) === lc(S.school)) n.set(sp.n, (n.get(sp.n) || 0) + 1); }
    return Math.max(0, ...n.values()) < Math.min(over, 2); });
}
/** What the Wizard card and the Spells tab say. */
function sinNote(S) { const o = oppSchools(); return `<b>${esc(cap(S.sin))} magic</b> (${esc(lc(S.school))}): two extra slots per spell level, both for the same ${esc(lc(S.school))} spell, prepared twice. Prohibited: ${o.slice(0, 2).map(esc).join(' and ')}. Those spells can't be prepared, and their scrolls and wands take Use Magic Device.${o[2] ? ` Also opposed: ${esc(o[2])} (two slots each).` : ''}`; }
/** The opposition schools in the Wizard card: fixed, or to choose with New Hidden Sin Empire Magic. */
function sinOppHtml(S) {
  const third = oppositionCount() > 2 ? `<label>Third opposition ${sel('opp.2', [['', '—'], ...oppositionOpts(2).filter(x => !oppSchools().slice(0, 2).includes(x))])}</label>` : '';
  if (!sinChoice()) return `<span>Prohibited schools <b>${S.fixed.map(esc).join(', ')}</b></span>${third}`;
  return [0, 1].map(i => `<label>${i ? '' : 'Prohibited '}${sel('opp.' + i, [['', '—'], ...oppositionOpts(i)])}</label>`).join('') + third + `<span class="small mut">New Hidden Sin Empire Magic: choose one of the two; the other stays ${S.fixed.map(esc).join(' or ')}.</span>`;
}
/** Checks for the Rulings tab. */
function sinOpen(R, O) {
  if (!sinMage() || !levelsIn('Wizard')) return; const S = sinMagic();
  if (C.school && !S) O.push({ id: 'sin-school', label: 'CHECK', bad: true, title: `${C.school} isn't a school of Hidden Sin Empire magic`, body: `A Hidden Sin Empire specialist takes one of these: ${Object.entries(SIN_SCHOOLS).map(([n, r]) => `${lc(n)} (${r[0]})`).join(', ')}. Set it in the Wizard card on the Class tab.` });
  if (!S) return;
  const two = (C.opp || []).slice(0, 2).filter(Boolean); if (sinChoice() && two.length && oppSchools().slice(0, 2).join() !== two.join()) O.push({ id: 'sin-opp', label: 'CHECK', title: 'New Hidden Sin Empire Magic: opposition schools', body: `You choose one of your two opposition schools, so one of them stays ${S.fixed.join(' or ')}. Until then ${S.fixed.join(' and ')} count.` });
  for (const K of R.casterCalc || []) { const l = sinPairMissing(K); if (l.length) O.push({ id: 'sin-pair', label: 'CHECK', bad: true, title: 'Hidden Sin Empire specialist: the two extra slots hold one spell twice', body: `${l.map(nth).join(', ')}-level spells: more are prepared than your ordinary slots hold, and the two extra ones must both hold the same ${lc(S.school)} spell. Prepare one ${lc(S.school)} spell twice on the Spells tab, or take one away.` }); }
}
