/* ---------- eidolon and phantom: what you see ----------
   The stat-block card on the Class tab (with the few things the player sets), the same block on the sheet, the steps still
   to do and the warnings. The numbers come from R.pets (75-pet-calc.js). */
/** What the kinds with a file of their own show in the shared card: { name(c), kind(c), row(path): their own pick lists, hint, shares:
    false when it wears its own magic items }. */
const PET_LOOK = {};
const petName = (cls, c) => petSet(cls).name || (PET_LOOK[c.pet] ? PET_LOOK[c.pet].name(c) : c.pet === 'eidolon' ? c.form.n + ' eidolon' : c.pet === 'drake' ? c.type + ' drake' : `${c.focus.n} phantom`);
const petKind = c => PET_LOOK[c.pet] ? PET_LOOK[c.pet].kind(c) : c.pet === 'eidolon' ? [c.sub && c.sub.n, c.form.n, 'eidolon'].filter(Boolean).join(' ') : c.pet === 'drake' ? `${c.type} drake` : `${c.focus.n} phantom`;
const petAcText = c => c.pet === 'phantom' && c.ecto && c.incorp ? `<b>${c.ecto.total}</b> ectoplasmic (touch ${c.ecto.touch}, flat-footed ${c.ecto.ff}), <b>${c.incorp.total}</b> incorporeal (touch ${c.incorp.touch}, flat-footed ${c.incorp.ff})` : `<b>${c.ac.total}</b> (touch ${c.ac.touch}, flat-footed ${c.ac.ff})`;
const petSkillText = c => c.skills.map(s => `${esc(s.n)} ${sgn(s.total)}`).join(', ');
/** Everything the sheet and the card print under the numbers: [[label, html]]. */
function petRows(c) {
  return [['Attacks', compAttackText(c) + (c.rake ? '; ' + esc(c.rake) : '')], ['Speed', esc(c.speed)], ...(c.dr ? [[c.drName || 'Ectoplasmic form', esc(c.dr)]] : []), ['Skills', petSkillText(c)], ['Feats', c.feats.map(esc).join(', ')], ...(c.powers ? [['Defenses', c.powers.defense.map(esc).join('; ')], ['Senses', c.powers.senses.map(esc).join(', ')], ['Powers', c.powers.powers.map(esc).join('; ')]] : []), ...(c.fused ? [['You, fused', esc(fusedText(c.fused))]] : []), ['Special', c.special.map(esc).join(', ')], ...(c.more ? c.more() : [])].filter(r => r[1]);
}
/** The numbers of a card: notes, abilities, hit points to maneuvers, and the rows below them. */
function petNumbers(key, c) {
  const box = (k, l, v, sub) => statBox(`pet.${key}.${k}`, l, v, null, sub), printed = !!c.rec; // rec: from a printed stat block, whose hit points are fixed
  return `${c.notes.map(t => `<div class="issue">${esc(t)}</div>`).join('')}
    <div class="grid" style="margin-top:8px">${ABIL.map(a => box('abil.' + a, a, `${c.abil[a].total ?? '—'} <span class="small">${c.abil[a].total == null ? '' : '(' + sgn(c.M[a]) + ')'}</span>`)).join('')}</div>
    <div class="grid" style="margin-top:8px">${box('hp', printed ? 'HP' : 'HP <span class="pill p-ask">ASK YOUR GM</span>', c.hp.total, printed ? '' : `average; ${c.hp.up} rounding each Hit Die up`)}${c.pet === 'phantom' && c.ecto && c.incorp ? box('ecto', 'AC ectoplasmic', c.ecto.total, `touch ${c.ecto.touch}, flat-footed ${c.ecto.ff}`) + box('incorp', 'AC incorporeal', c.incorp.total, `touch ${c.incorp.touch}, flat-footed ${c.incorp.ff}`) : box('ac', 'AC', c.ac.total, `touch ${c.ac.touch}, flat-footed ${c.ac.ff}`)}
      ${box('save.fort', 'Fort', sgn(c.save.fort.total))}${box('save.ref', 'Ref', sgn(c.save.ref.total))}${box('save.will', 'Will', sgn(c.save.will.total))}${box('init', 'Init', sgn(c.init.total))}${statBox('', 'BAB', '+' + c.bab)}${statBox('', 'CMB / CMD', sgn(c.cmb) + ' / ' + c.cmd)}</div>
    ${petRows(c).map(([l, t]) => `<p class="small"><b>${l}:</b> ${t}</p>`).join('')}`;
}
/** Ready builds and guides, for a kind that has a row in GUIDE_KINDS (75-companion-guides.js). */
const petGuides = pet => GUIDE_KINDS[pet] ? guideCards(pet, R) : '';
function petBlockCard(cls, n) {
  const pet = PETS[petLike(cls)]; if (!pet || n < 1) return ''; const gone = petGone(cls), title = cap(pet);
  if (gone) return `<div class="card"><h2>${title}</h2><div class="issue">${esc(gone)} replaces the ${pet}. Read the archetype for what it gives instead.</div></div>`;
  const c = R.pets[cls], i = cls, S = 'pet.' + cls; if (!c) return '';
  if (c.none) return `<div class="card"><h2>${title}</h2><p class="hint">Choose ${{ eidolon: 'its base form', phantom: 'its emotional focus', drake: 'its subtype' }[pet]} above and its hit points, armor class, attacks and skills appear here.${GUIDE_KINDS[pet] ? ' Or take a ready one:' : ''}</p>${petGuides(pet)}</div>`;
  const pick = (path, label, opts) => `<label>${label} ${sel(path, opts)}</label>`, abil = [['', 'choose…'], ...ABIL], archs = petArchs(cls);
  const sizes = pet === 'eidolon' ? (c.evos.some(e => e.k === 'large') ? null : c.form.small ? [['', 'Small'], ['Medium', 'Medium (2 evolution points)']] : [['', 'Medium'], 'Small']) : pet === 'drake' || PET_LOOK[pet] ? null : [['', 'Medium'], 'Small', ...(raceSizeName() === 'Large' || petSet(cls).size === 'Large' ? ['Large'] : [])];
  const skillOpts = [['', 'Skill…'], ...D.skills.map(s => s.n)];
  let h = `<div class="card"><h2>${title}: ${esc(petName(cls, c))} <span class="small mut">${esc(petKind(c))}, ${esc(c.size)}, ${c.hd} Hit Dice</span></h2>${petGuides(pet)}
    <div class="row"><label>Name ${inp(S + '.name')}</label>${sizes ? pick(S + '.size', 'Size', sizes) : ''}${petWantsPlant(cls) ? pick(S + '.plant', 'Plant form', petPlants().map((p, i) => i ? p : ['', p])) : ''}${c.sub && c.sub.n === 'Elemental' ? pick(S + '.element', 'Element', [['', 'choose…'], ...Object.keys(PET_ELEMENT)]) : ''}${archs.some(a => a.foci) ? pick(S + '.focus', 'Horseman', Object.keys(archs.find(a => a.foci).foci).map(f => f === 'War' ? ['', 'War'] : f)) : ''}${archs.some(a => a.bipedPick) && c.form.n === 'Biped' ? pick(S + '.biped', '+2 to', abil) : ''}${PET_LOOK[pet]?.row ? PET_LOOK[pet].row(S) : ''}</div>
    ${petFocus(cls) ? `<div class="row">${Array.from({ length: petFocus(cls).slots }, (_, k) => pick(`${S}.foci.${k}`, ['Animal focus', 'Second animal focus', 'Third animal focus'][k], [['', 'choose…'], ...Object.keys(ANIMAL_FOCI[''])])).join('')}</div>` : ''}
    ${petNumbers(i, c)}
    <div class="row small">${c.incLv.map(l => pick(`${S}.incs.${l}`, `+1 at level ${l}`, abil)).join('')}${pet === 'eidolon' ? petFreeChoices(cls, c.n).map(([l, k, opts]) => k === 'skilled' ? pick(`${S}.free.${l}`, `Skilled, +8 (${esc(c.sub.n)})`, skillOpts) : k === 'ability increase' ? pick(`${S}.free.${l}`, `+2 at level ${parseInt(l)} (${esc(c.sub.n)})`, abil) : pick(`${S}.free.${l}`, `${esc(cap(k))} (${c.sub ? esc(c.sub.n) : 'archetype'})`, [['', 'choose…'], ...opts])).join('') : ''}</div>`;
  if (pet === 'eidolon') h += eidolonWeaponRow(cls, c);
  if (c.perHD) h += `<h3>Skills <span class="small mut">${c.ranks} ranks: ${c.perHD} skill${c.perHD > 1 ? 's' : ''} at the maximum of ${c.hd}</span></h3><div class="row small">${Array.from({ length: c.perHD }, (_, k) => sel(`${S}.skills.${k}`, skillOpts, `aria-label="${pet} skill ${k + 1}"`)).join('')}</div>`;
  if ((c.lines || []).length) h += `<details><summary class="small">${pet === 'eidolon' ? `What the ${esc(c.sub.n)} subtype gives` : pet === 'drake' ? 'Drake powers' : `Powers of ${esc(c.focus.n)}`} up to level ${c.n}</summary>${c.lines.map(([l, t]) => `<p class="small"><b>${l}:</b> ${esc(t)}</p>`).join('')}</details>`;
  return h + `<p class="small">Other effects ${inp(S + '.effects', 'text', 'style="width:300px" placeholder="e.g. AC natural +1; Str enhancement +2"')} · ${R.comp && !R.comp.none ? `Gear marked "companion" goes to your animal companion; type the ${pet}'s items here.` : 'Gear marked "companion" on the Gear tab applies here.'}</p>
    <p class="hint">${PET_LOOK[pet] ? esc(PET_LOOK[pet].hint) : pet === 'drake' ? 'Its size, powers, feats and items are counted.' : `You and your ${pet} share magic item slots. Its size, evolutions, feats and items are counted; bonuses that need a situation are in the text.`}</p></div>`;
}
/** The stat blocks on page 3 of the sheet. */
const petSheetCards = R => Object.entries(R.pets || {}).filter(([, c]) => !c.none).map(([cls, c]) => `<div class="card"><h2>${cap(c.pet)}: ${esc(petName(cls, c))} <span class="small mut">${esc(petKind(c))}, ${esc(c.size)}, ${c.hd} HD</span></h2>
  <p class="small">${ABIL.map(a => `${a} ${c.abil[a].total ?? '—'}`).join(', ')}</p>
  <p class="small">HP <b>${c.hp.total}</b> · AC ${petAcText(c)} · Fort ${sgn(c.save.fort.total)} Ref ${sgn(c.save.ref.total)} Will ${sgn(c.save.will.total)} · Init ${sgn(c.init.total)} · BAB +${c.bab} · CMB ${sgn(c.cmb)} CMD ${c.cmd}</p>
  ${petRows(c).map(([l, t]) => `<p class="small"><b>${l}</b> ${t}</p>`).join('')}</div>`).join('');
/** Steps: ability increases and skills still open. */
function petTodo(cls, n) {
  const c = R && R.pets && R.pets[cls]; if (!c || c.none || c.n !== petLevel(cls, n)) return [];
  const S = petSet(cls), ups = [...c.incLv.map(l => ['incs', l]), ...(c.pet === 'eidolon' ? petFreeChoices(cls, c.n).map(([l]) => ['free', l]) : [])], open = ups.filter(([k, l]) => !(S[k] || {})[l]), got = byPosition(S.skills).slice(0, c.perHD).filter(Boolean).length, at = p => `[data-p="${CSS.escape(`pet.${cls}.${p}`)}"]`;
  return [...(ups.length ? [{ tab: 'class', t: `${cls}: ${c.pet} ability increases${ups.some(([k, l]) => k === 'free' && l === '1') ? ' and free skill' : ''} (${ups.length - open.length} of ${ups.length})`, done: !open.length, focus: open.length ? at(open[0].join('.')) : '' }] : []),
    ...(c.perHD ? [{ tab: 'class', t: `${cls}: ${c.pet} skills (${got} of ${c.perHD})`, done: got === c.perHD, focus: at('skills.' + got) }] : [])];
}
function petOpen(cls, O) {
  const need = petArchs(cls).map(a => a.align).find(Boolean); if (need && C.alignment && !need.includes(C.alignment)) O.push({ id: 'petalign:' + cls, label: 'CHECK', bad: true, title: `Your archetype must be ${need.join(' or ')}`, body: `You are ${C.alignment}. Change the alignment on the Start tab, or the archetype.` });
  const c = R && R.pets && R.pets[cls]; if (!c || c.none) return;
  if (c.pet === 'phantom') phantomOpen(c, O); // 75-phantom.js
  if (c.pet !== 'eidolon') return;
  if (c.natural > c.max) O.push({ id: 'petatk:' + cls, label: 'CHECK', bad: true, title: `Eidolon attacks: ${c.natural} natural attacks, at most ${c.max} at this level`, body: 'Remove an attack evolution on the Class tab.' });
}
/** Breakdowns (76-breakdowns.js): "pet.<class>.<number>", "comp.<number>". */
const PET_BD_NAME = { hp: 'Hit points', ac: 'AC', ecto: 'AC, ectoplasmic form', incorp: 'AC, incorporeal form', init: 'Initiative', fort: 'Fortitude', ref: 'Reflex', will: 'Will' };
function petBreakdown(o, path) { const s = path.reduce((x, k) => x && x[k], o), k = path[path.length - 1]; return s && s.parts && s.total != null ? bdStat(`${PET_BD_NAME[k] || k} ${s.total}`, s) : ''; }
