/* ---------- several animal companions ----------
   A pack lord, packmaster, huntmaster, beast master or jungle lord may keep more than one animal; they share the effective
   druid level (BOND_RULES split in 36-archetype-bonds.js). The first one is C.comp, as for everybody; the others are
   C.comp.pack = [{ kind, name, levels, incs, feats, arch, skills, tricks }]. Every number of an animal comes from
   companionCalc, which reads C.comp: asPackAnimal(i, f) runs f with the pack's animal i in its place. */
/** Which animal is being worked out: 0 the first one, 1 and up the pack's, -1 none: the whole druid level, before it is shared. */
let PACK_AT = 0;
const packAnimals = () => compSplits() ? (C.comp.pack || []).filter(Boolean) : [];
function asPackAnimal(i, f) {
  const own = C.comp, at = PACK_AT; C.comp = own.pack[i]; PACK_AT = i + 1;
  try { return f(); } finally { C.comp = own; PACK_AT = at; }
}
/** Levels the others have taken from the first animal's share. */
const packLevels = () => PACK_AT > 0 ? 0 : packAnimals().reduce((t, p) => t + (+p.levels || 1), 0);
/** Boon Companion taken again is for the next animal. */
const boonHere = () => PACK_AT > 0 ? chosenFeats().filter(f => /^Boon Companion/i.test(f.n)).length > PACK_AT : hasFeat('Boon Companion');
/** The numbers of the others: [{ i, p, c }]. */
const packCalc = R => packAnimals().map((p, i) => ({ i, p, c: asPackAnimal(i, () => companionCalc(R)) }));
const packLine = ({ p, c }) => !c || c.none ? '' : `HP <b>${c.hp.faq}</b> · AC <b>${c.ac.total}</b>, touch ${c.touch}, flat-footed ${c.ff} · Fort ${sgn(c.save.fort.total)} Ref ${sgn(c.save.ref.total)} Will ${sgn(c.save.will.total)} · CMB ${sgn(c.cmb)} CMD ${c.cmd} · Speed ${esc(c.speed || '')} · ${esc(c.size)}, ${c.hd} HD<br>${compAttackText(c)}${(p.feats || []).length ? ` · Feats: ${p.feats.map(esc).join(', ')}` : ''}`;
/** The rest of the pack on the Companion tab. */
function packCard(R) {
  if (!compSplits()) return ''; const all = R.pack || [], kinds = () => [['', 'Choose…'], ...companionList().map(r => r.n).sort()];
  return `<h3>The rest of the pack</h3>${all.map(x => `<div class="issue"><div class="row"><label>Name ${inp(`comp.pack.${x.i}.name`)}</label><label>Animal ${sel(`comp.pack.${x.i}.kind`, kinds())}</label><label>Druid levels ${inp(`comp.pack.${x.i}.levels`, 'number', 'min="1" max="20" style="width:56px"')}</label><button class="btn" data-act="packFirst" data-i="${x.i}" title="Shows all of its numbers and picks above">Show in full</button><button class="btn x" data-del="comp.pack" data-i="${x.i}" aria-label="Remove this animal">×</button></div>${x.c && !x.c.none ? `<p class="small">${packLine(x)}</p>` : ''}</div>`).join('')}
    <button class="btn" data-act="packAdd">Add an animal</button>`;
}
/** The pack on the sheet. */
const packSheetCards = R => (R.pack || []).filter(x => x.c && !x.c.none).map(x => `<div class="card"><h2>Companion: ${esc(x.p.name || x.c.P.n)} <span class="small mut">${esc(x.c.P.n)}</span></h2><p class="small">${packLine(x)}</p></div>`).join('');
/** The effective druid level all animals share. */
function packPool() { const at = PACK_AT; PACK_AT = -1; try { return bondLevels(); } finally { PACK_AT = at; } }
function packOpen(O) {
  if (!packAnimals().length) return; const have = packPool(), used = (+C.comp.levels || 1) + packLevels();
  if (used > have) O.push({ id: 'packlevels', label: 'CHECK', bad: true, title: 'Your animals have more levels than you can share out', body: `Together they may have ${have} druid levels; they have ${used}. Change the numbers on the Companion tab.` });
}
/** The buttons of packCard (90-events.js). */
function packAct(act, i) {
  const own = C.comp, l = own.pack = (own.pack || []).filter(Boolean);
  if (act === 'packAdd') { l.push({ kind: own.kind, name: '', levels: 1, incs: {}, feats: [], skills: '', tricks: '', arch: [] }); return; }
  if (!+own.levels) own.levels = Math.max(1, bondLevels());
  const next = l[i], rest = l.slice(); rest[i] = own; delete own.pack; C.comp = Object.assign(next, { pack: rest });
}
