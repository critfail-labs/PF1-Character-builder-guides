/* ---------- proficiencies on the character sheet and the one-page summary ----------
   profLines() turns profSources() (13-proficiency.js) into what a player reads: "all simple and martial weapons", then
   only what goes beyond that. Each entry: { t: text, from: [who gives it], house, ask }; ask = the player still has to
   name the weapon. The sheet shows it under the attacks, hover or Tab gives the source. */
const PROF_ARMOR = [['light armor', 'light'], ['medium armor', 'medium'], ['heavy armor', 'heavy']];
const PROF_SHIELDS = [['shield', 'shields'], ['tower shield', 'tower shields']];
const weaponNamed = n => EQUIP.get(n) || D.equipment.find(e => /^weapons-/.test(e.g || '') && weaponKey(e.n) === n);
const groupHeld = (g, H) => (g === 'Simple' && (H.simple || H.martial)) || (g === 'Martial' && H.martial);
// a weapon that needs no entry of its own: another entry already says it
const weaponCovered = (n, H) => { const w = weaponNamed(n); return !!w && (groupHeld(profOf(w), H) || (w.g === 'weapons-firearm' && H.firearms) || H.fits.some(f => f(w))); };
function weaponLines(S, H) {
  const out = new Map(), guns = gunRules(), gunsAsGroup = !!guns.prof && groupHeld(guns.prof, H), allGuns = H.firearms || gunsAsGroup;
  const add = (t, src, more) => { const x = out.get(t) || { t, from: [] }; if (!x.from.includes(src)) x.from.push(src); out.set(t, Object.assign(x, more)); };
  for (const s of S) if (s.simple || s.martial) add(H.martial ? 'all simple and martial weapons' : 'all simple weapons', s.src);
  for (const s of S) if (s.firearms) add('all firearms', s.src);
  if (gunsAsGroup && !H.firearms) add('firearms', `${guns.why}: firearms are ${lc(guns.prof)} weapons`);
  if (H.firearms) { const by = S.filter(s => s.firearms); if (by.every(s => s.house)) out.get('all firearms').house = true; }
  for (const s of S) {
    if (s.monk) add('monk weapons', s.src);
    for (const g of s.groups) add(`the ${g} weapon group`, s.src);
    for (const f of s.fits) if (!(allGuns && /firearms/.test(f.says))) add(f.says, s.src);
    if (H.martial) for (const w of s.words) add(`any weapon with "${w}" in its name`, s.src);
    for (const n of [...s.names, ...(H.martial ? s.asMartial : [])]) if (!weaponCovered(n, H)) add(n, s.src);
    if (s.deity) add(deityRec() ? `your deity's favored weapon (${deityRec().weapon})` : C.deity ? `the favored weapon of ${C.deity}` : "your deity's favored weapon", s.src);
    if (s.unsure) add('a weapon of your choice', s.src, { ask: true });
  }
  return [...out.values()];
}
/** { weapons, armor, shields }: lists of { t, from, house, ask }; an empty list means no proficiency. */
function profLines() {
  const S = profSources(), H = profHeld(S), kinds = list => list.filter(([k]) => H.armor.has(k)).map(([k, t]) => ({ t, from: S.filter(s => s.armor.includes(k)).map(s => s.src) }));
  const shields = kinds(PROF_SHIELDS); if (!H.armor.has('shield')) shields.unshift(...kinds([['buckler', 'bucklers only']]));
  return { weapons: weaponLines(S, H), armor: kinds(PROF_ARMOR), shields };
}
/** What a class forbids although it is proficient: "no metal armor or shields". */
const profLimit = () => { const by = Object.keys(NO_METAL).filter(c => levelsIn(c, C.level)); return by.length ? `no metal armor or shields (${by.join(', ')})` : ''; };
const PROF_ROWS = [['weapons', 'Weapons'], ['armor', 'Armor'], ['shields', 'Shields']];
/** Page 1 of the sheet, under the attacks. */
function sheetProficiencies() {
  const P = profLines(), limit = profLimit();
  const chip = (x, i) => `${x.house ? '<span class="pill p-house">HOUSE RULE</span> ' : ''}<span class="sk"${tipAttr('From: ' + x.from.join('; '))}>${esc(i ? x.t : cap(x.t))}</span>${x.ask ? ' <span class="mut">(not named yet)</span>' : ''}`;
  return `<div class="srow sprof">${PROF_ROWS.map(([k, label]) => sbox(label, `<span class="note">${P[k].map(chip).join(', ') || '<span class="mut">None</span>'}${k === 'armor' && limit ? `; ${esc(limit)}` : ''}</span>`, k === 'weapons' ? 'w3 left' : 'left')).join('')}</div>`;
}
/** The same as plain text, for the one-page summary and the exports: [[label, text], ...]. */
const profText = () => { const P = profLines(), limit = profLimit(); if (P.shields.length === 1 && P.shields[0].t === 'shields') P.shields = [{ t: 'all except tower shields' }]; return PROF_ROWS.map(([k, label]) => [label, cap(P[k].map(x => x.t).join(', ') || 'none') + (k === 'armor' && limit ? `; ${limit}` : '')]); };
