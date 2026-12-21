/* ---------- One-page table summary ----------
   Everything a player looks at during a session on one printed page (More menu > One-page summary, or O): the main
   numbers, abilities, attacks, skills with ranks, feats, spells per day with DCs and the spells, per-day abilities as
   tick boxes, and special abilities by name. "Print" prints only this page (body.print-one); the full character
   sheet (S) stays the detailed version. Built from R, so it always matches the builder. */
function onePageHtml(R) {
  const hp = C.hpView === 'raw' ? R.hp.raw : R.hp.house;
  const ab = ABIL.map(a => { const v = (R.abil[a] && R.abil[a].total) ?? R.abil[a]; return `<td><b>${a}</b><br>${v} <span class="mut">(${sgn(R.mod[a])})</span></td>`; }).join('');
  const box = n => '<span class="obox"></span>'.repeat(Math.max(0, Math.min(n, 30)));
  let h = `<div class="op"><div class="op-top"><div><h1>${esc(C.name)}</h1><div>${esc(classSummary())} · ${esc(C.race.mode === 'custom' ? C.race.name : C.race.std)} ${C.alignment ? '· ' + esc(C.alignment) + ' ' : ''}· level ${C.level}</div></div>
   <div class="op-hp">HP <b>${hp}</b><div class="op-line"></div></div></div>
   <table class="op-big"><tr><td>AC<br><b>${R.ac.total}</b></td><td>Touch<br><b>${R.touch.total}</b></td><td>Flat-footed<br><b>${R.ff.total}</b></td><td>CMD<br><b>${R.cmd.total}</b></td><td>Fort<br><b>${sgn(R.save.fort.total)}</b></td><td>Ref<br><b>${sgn(R.save.ref.total)}</b></td><td>Will<br><b>${sgn(R.save.will.total)}</b></td><td>Init<br><b>${sgn(R.init.total)}</b></td><td>BAB<br><b>${sgn(R.bab)}</b></td><td>CMB<br><b>${sgn(R.cmb.total)}</b></td><td>Speed<br><b>${R.speed.total} ft</b></td></tr></table>
   <table class="op-ab"><tr>${ab}</tr></table>`;
  const atk = (R.attacks || []).filter(a => a.label);
  h += `<h2>Attacks</h2>${atk.length ? `<table class="op-t"><tr><th>Weapon</th><th>Attack</th><th>Damage</th><th>Critical</th></tr>${atk.map(a => `<tr><td>${esc(a.label)}</td><td>${a.its.map(sgn).join('/')}</td><td>${esc(a.dmg)}</td><td>${esc(a.crit || '')}</td></tr>`).join('')}</table>` : '<p class="mut">No attacks entered (Gear tab).</p>'}`;
  const sk = allSkillNames().filter(n => R.skill[n] && R.skill[n].r > 0);
  h += `<div class="op-cols"><div><h2>Skills</h2><div class="op-sk">${sk.map(n => `<span>${esc(n)} <b>${sgn(R.skill[n].total)}</b></span>`).join('') || '<span class="mut">No ranks yet.</span>'}</div>
   <h2>Feats</h2><p>${chosenFeats().map(f => esc(f.n)).join(', ') || '<span class="mut">None yet.</span>'}</p>
   <h2>Traits &amp; specials</h2><p>${[...(C.traits || []).map(t => t.n), ...choicePicks().map(p => p.n), ...hbAbilityRows().map(r => r.e.n)].map(esc).join(', ') || '<span class="mut">None.</span>'}</p></div><div>`;
  for (const K of R.casterCalc || []) { const book = withCaster(K, () => spellBook());
    h += `<h2>${esc(K.ci.cls)} spells <span class="mut">CL ${K.cl} · concentration ${sgn(K.conc.total)}</span></h2><table class="op-t">`;
    for (const s of Object.keys(K.spd).map(Number).sort((a, b) => a - b)) { const d = K.spd[s]; const list = (book[s] || []).filter(Boolean);
      h += `<tr><td><b>${s}</b></td><td>${typeof d.total === 'number' && s > 0 ? box(d.total) : 'at will'}</td><td>DC ${K.dcBase + s}</td><td class="small">${esc(list.join(', ') || '—')}</td></tr>`; }
    h += '</table>'; }
  const tick = (key, n) => box(n);
  const tr = hookAll('trackers', (f, n) => f(R, tick, n)).join('') + extraTrackers(R, tick);
  if (tr) h += `<h2>Per day</h2><div class="op-tr">${tr}</div>`;
  h += `</div></div><div class="op-foot">MF1 Character Builder ${BUILDER_VERSION} · ${new Date().toLocaleDateString()}</div></div>`;
  return h;
}
function onePageShow() {
  let el = document.getElementById('onePage'); if (!el) { el = document.createElement('div'); el.id = 'onePage'; document.body.appendChild(el); }
  render(); el.innerHTML = `<div class="op-bar noprint"><b>One-page summary</b> <button class="btn pri" data-op="print">Print</button><button class="btn" data-op="close">Close (Esc)</button></div>` + onePageHtml(R); el.hidden = false;
}
document.addEventListener('click', e => { const b = e.target.closest('[data-op]'); if (!b) return;
  if (b.dataset.op === 'close') document.getElementById('onePage').hidden = true;
  if (b.dataset.op === 'print') { document.body.classList.add('print-one'); setTimeout(() => { window.print(); document.body.classList.remove('print-one'); }, 50); } });
document.addEventListener('keydown', e => {
  const el = document.getElementById('onePage'); if (e.key === 'Escape' && el && !el.hidden) { el.hidden = true; return; }
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === 'o' || e.key === 'O') { e.preventDefault(); onePageShow(); }
});
