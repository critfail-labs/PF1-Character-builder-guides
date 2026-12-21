/* ---------- Compare two characters ----------
   "Compare" (header More menu, or C) opens a side-by-side table of the open character against another one: a character
   in the characters folder, a file (yours or a friend's), or the character from before the last replace (Undo), which
   shows what a Level up, Quick build or template changed. Rows: class and race, the main numbers, abilities, attacks,
   skills with ranks, feats and traits. Differences are highlighted; feats only one of them has are marked.
   Nothing here changes either character. */
const CMP = { other: null, from: '' };

function calcFor(c) {
  const keep = C; C = c;
  try { ensureLevels(c); useClass(c.cls, c.guide); return calc(); }
  finally { C = keep; useClass(C.cls, C.guide); }
}
function cmpFacts(c) {
  const R = calcFor(c); const f = {};
  withChar(c, () => {
    f['Class'] = classSummary(); f['Level'] = c.level; f['Race'] = c.race.mode === 'custom' ? c.race.name + ' (custom)' : c.race.std;
    f['Hit points'] = c.hpView === 'raw' ? R.hp.raw : R.hp.house; f['AC'] = R.ac.total; f['Touch AC'] = R.touch.total; f['Flat-footed AC'] = R.ff.total;
    f['Fortitude'] = sgn(R.save.fort.total); f['Reflex'] = sgn(R.save.ref.total); f['Will'] = sgn(R.save.will.total); f['Initiative'] = sgn(R.init.total);
    f['BAB'] = sgn(R.bab); f['CMB'] = sgn(R.cmb.total); f['CMD'] = R.cmd.total;
    for (const a of ABIL) f[a] = (R.abil[a] && R.abil[a].total) ?? R.abil[a];
    (R.attacks || []).filter(a => a.label).slice(0, 4).forEach(a => { f['Attack: ' + a.label] = a.its.map(sgn).join('/') + ' · ' + a.dmg; });
    for (const K of R.casterCalc || []) f['Caster level (' + K.ci.cls + ')'] = K.cl;
    for (const n of allSkillNames()) if (R.skill[n] && R.skill[n].r > 0) f['Skill: ' + n] = sgn(R.skill[n].total);
    f['Wealth left'] = gp(R.wealth.left);
    f.__feats = chosenFeats().map(x => x.n); f.__traits = (c.traits || []).map(t => t.n);
  });
  return f;
}
function cmpHtml() {
  const A = cmpFacts(C), Bc = CMP.other, B = Bc ? cmpFacts(Bc) : null;
  let h = `<div class="cmp-head"><h2>Compare characters</h2><button class="btn" data-cmp="close">Close (Esc)</button></div>
   <div class="row">Compare <b>${esc(C.name)}</b> with: ${PREV ? '<button class="btn" data-cmp="prev">Before the last change</button>' : ''}<button class="btn" data-cmp="folder">A saved character…</button><label class="btn">A file…<input type="file" data-cmp-file accept=".json,application/json" hidden></label></div>
   <div id="cmpList"></div>`;
  if (!B) return h + '<p class="small mut">Pick the second character above.</p>';
  const keys = [...new Set([...Object.keys(A), ...Object.keys(B)])].filter(k => !k.startsWith('__'));
  const num = v => typeof v === 'number' ? v : /^[+-]?\d+$/.test(String(v)) ? +v : null;
  h += `<table class="cmp"><tr><th></th><th>${esc(C.name)}</th><th>${esc(Bc.name)} <span class="small mut">(${esc(CMP.from)})</span></th></tr>`;
  for (const k of keys) { const a = A[k] ?? '—', b = B[k] ?? '—'; const same = String(a) === String(b); const na = num(a), nb = num(b);
    const better = !same && na != null && nb != null ? (na > nb ? 'a' : 'b') : '';
    h += `<tr class="${same ? 'same' : 'diff'}"><td>${esc(k)}</td><td class="${better === 'a' ? 'up' : ''}">${esc(String(a))}</td><td class="${better === 'b' ? 'up' : ''}">${esc(String(b))}</td></tr>`; }
  const list = (x, y) => x.map(n => y.includes(n) ? esc(n) : `<b class="only">${esc(n)}</b>`).join(', ') || '—';
  h += `<tr><td>Feats</td><td class="small">${list(A.__feats, B.__feats)}</td><td class="small">${list(B.__feats, A.__feats)}</td></tr>`;
  h += `<tr><td>Traits</td><td class="small">${list(A.__traits, B.__traits)}</td><td class="small">${list(B.__traits, A.__traits)}</td></tr></table>
   <p class="small mut">Highlighted rows differ; the higher number is marked. <b class="only">Bold</b> feats and traits are on only one of them. <label><input type="checkbox" data-cmp="same" ${CMP.hideSame ? 'checked' : ''}> Hide rows that are the same</label></p>`;
  return h;
}
function cmpShow() {
  let el = document.getElementById('cmpBox'); if (!el) { el = document.createElement('div'); el.id = 'cmpBox'; el.className = 'noprint'; el.setAttribute('role', 'dialog'); document.body.appendChild(el); }
  el.innerHTML = cmpHtml(); el.classList.toggle('hide-same', !!CMP.hideSame); el.hidden = false;
}
function cmpTake(j, from) { try { CMP.other = fromSaved(j); CMP.from = from; } catch (e) { CMP.other = null; } cmpShow(); }
document.addEventListener('click', async e => {
  const b = e.target.closest('[data-cmp]'); if (!b || b.tagName === 'INPUT') return; const a = b.dataset.cmp;
  if (a === 'close') document.getElementById('cmpBox').hidden = true;
  else if (a === 'prev') cmpTake(JSON.parse(PREV), 'before the last change');
  else if (a === 'folder') {
    const dir = await slotDir(true); const el = document.getElementById('cmpList');
    if (!dir) { el.innerHTML = '<p class="small">No characters folder linked yet (Save links one). Use "A file…" instead.</p>'; return; }
    const list = await listSlots(dir); el.innerHTML = `<div class="row">${list.map(s => `<button class="btn" data-cmp="slot" data-f="${esc(s.file)}">${esc(s.name)} <span class="small mut">${esc(s.summary)}</span></button>`).join('') || '<span class="small mut">The folder has no characters.</span>'}</div>`;
  }
  else if (a === 'slot') { const dir = await slotDir(true); const h = await dir.getFileHandle(b.dataset.f); cmpTake(JSON.parse(await (await h.getFile()).text()), b.dataset.f); }
});
document.addEventListener('change', e => {
  if (e.target.dataset && e.target.dataset.cmp === 'same') { CMP.hideSame = e.target.checked; document.getElementById('cmpBox').classList.toggle('hide-same', CMP.hideSame); return; }
  if (!e.target.matches || !e.target.matches('[data-cmp-file]')) return; const f = e.target.files[0]; if (!f) return;
  f.text().then(t => { try { const j = JSON.parse(t); if (j.schema !== 'pf1-builder/1') throw 0; cmpTake(j, f.name); } catch (err) { document.getElementById('cmpList').innerHTML = '<p class="small">That file is not a saved character.</p>'; } });
});
document.addEventListener('keydown', e => {
  const box = document.getElementById('cmpBox'); if (e.key === 'Escape' && box && !box.hidden) { box.hidden = true; return; }
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === 'c' || e.key === 'C') { e.preventDefault(); cmpShow(); }
});
