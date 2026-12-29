/* ---------- ritual paths and soul jars: the card and the lines on the sheet ----------
   The rules are in 57-soul-rituals.js. ritualCard() stands on the SoulKind tab and in Play (souls are won at the table);
   sheetRituals() is on page 1 of the character sheet. Squares are buttons ([data-rit]) and render the page. The drop-downs
   ([data-ritsel]) only bring the card up to date in place: a new list under the cursor would break typing "fi" for Fire. */
const kindOptions = (now, none, taken = '') => { const ids = soulKinds().map(e => e.id).sort((a, b) => soulName(a).localeCompare(soulName(b))), extra = none === 'empty' ? [SOUL_OTHER] : [];
  if (now && !ids.includes(now) && !extra.includes(now)) extra.push(now); // a kind of a pack that isn't loaded here
  return `<option value="">${none}</option>` + [...ids, ...extra].map(id => `<option value="${esc(id)}" ${id === now ? 'selected' : ''} ${id === taken ? 'disabled' : ''}>${esc(soulName(id))}</option>`).join(''); };
const souls = n => `${n} soul${n === 1 ? '' : 's'}`;
/** What the next ritual of a path takes, and what is still missing for it. */
function ritualText(p) {
  if (!p.kind) return '<span class="mut">Pick the soul kind of this path.</span>';
  const r = ritualNext(p), kind = esc(soulName(p.kind)); if (!r) return `<b class="ok">All ${RITUALS} rituals done.</b>`;
  const pay = r.major ? `best with all ${r.cost} ${kind} (at least ${RITUAL_OWN})` : `at least ${RITUAL_OWN} ${kind}, ${r.cost - RITUAL_OWN > 1 ? `the other ${r.cost - RITUAL_OWN}` : 'the last one'} of any kind`;
  const have = r.need ? `<span class="warn">Still to find: ${r.needOwn === r.need ? `${r.need} ${kind} soul${r.need > 1 ? 's' : ''}` : souls(r.need) + (r.needOwn ? `, ${r.needOwn} of them ${kind}` : '')}.</span>`
    : r.major && r.own < r.cost ? `<b class="ok">Enough souls stored</b>, <span class="warn">but only ${r.own} ${kind}: ${r.cost - r.own} more would make it all ${kind}.</span>` : '<b class="ok">Enough souls stored.</b>';
  return `<div>Next: <b>ritual ${r.n}</b>${r.major ? ' <span class="pill p-ask">MAJOR</span>' : ''} costs <b>${souls(r.cost)}</b>, ${pay}.</div><div>${have}${r.jars > soulsState().jars ? ` <span class="mut">${r.cost} souls take ${r.jars} jars.</span>` : ''}</div>`;
}
function ritualCard() {
  if (!ritualsOn()) return ''; const s = soulsState(), e = soulHeld();
  const pips = (p, i) => `<span class="ritpips" role="group" aria-label="Rituals done on path ${i + 1}">${Array.from({ length: RITUALS }, (_, k) => k + 1).map(n => `<button type="button" class="ritsq${n <= p.level ? ' on' : ''}${ritualMajor(n) ? ' major' : ''}" data-rit="level" data-i="${i}" data-n="${n}" aria-pressed="${n <= p.level}" title="Ritual ${n}${ritualMajor(n) ? ', a major one' : ''}">${n}</button>`).join('')}</span>`;
  const path = (p, i) => `<div class="ritpath"><div class="row"><label><b>Path ${i + 1}</b> <select data-ritsel="path" data-i="${i}">${kindOptions(p.kind, 'none yet', s.paths[1 - i].kind)}</select></label> <span class="nowrap">level <b>${p.level}</b> of ${RITUALS}</span> ${pips(p, i)}</div><div class="small ritout">${ritualText(p)}</div></div>`;
  const jar = (slots, j) => `<fieldset class="souljar"><legend>Jar ${j + 1} <span class="mut">${slots.filter(Boolean).length} of ${JAR_SLOTS}</span></legend>${slots.map((k, i) => `<select data-ritsel="slot" data-i="${j}" data-n="${i}" class="${k ? 'full' : ''}" aria-label="Jar ${j + 1}, slot ${i + 1}">${kindOptions(k, 'empty')}</select>`).join('')}<button type="button" class="btn small" data-rit="empty" data-i="${j}" ${slots.some(Boolean) ? '' : 'disabled'}>Empty this jar</button></fieldset>`;
  const aside = soulsAside();
  return `<div class="card rituals"><h2>Ritual paths and soul jars <span class="pill p-house">HOUSE RULE</span></h2>
    <p>Starting soul: <b>${e ? esc(e.n) : 'not picked yet'}</b></p>${s.paths.map(path).join('')}
    <p class="hint">Click a square for the last ritual you finished; click it again to take it back. Every third ritual is a major one.${s.paths.every(p => p.kind) ? ' Both paths look at the same souls, and each soul can be spent only once.' : ''}</p>
    <h3>Soul jars</h3><div class="row"><span class="ritpips" role="group" aria-label="How many soul jars you have">${s.slots.map((_, j) => `<button type="button" class="ritsq${j < s.jars ? ' on' : ''}" data-rit="jars" data-n="${j + 1}" aria-pressed="${j < s.jars}" title="${j + 1} soul jar${j ? 's' : ''}">${j + 1}</button>`).join('')}</span> <span><b>${s.jars}</b> soul jar${s.jars > 1 ? 's' : ''}, <b>${soulsStored().length}</b> of ${s.jars * JAR_SLOTS} slots full</span></div>
    <div class="souljars">${s.slots.slice(0, s.jars).map(jar).join('')}</div>
    <p class="hint">Click a slot, or Tab to it, and type the first letters of the soul.</p>${aside ? `<p class="small mut">${souls(aside)} in jars you took away ${aside > 1 ? 'are' : 'is'} kept, and back when you add the jar again.</p>` : ''}</div>`;
}
/** On the sheet, once there is something to show. */
function sheetRituals() {
  if (!ritualsOn()) return ''; const s = soulsState(), paths = s.paths.filter(p => p.kind), counts = soulCounts(); if (!paths.length && !counts.length) return '';
  return shead('Ritual paths and soul jars') + `<div class="shero">${paths.map(p => { const r = ritualNext(p); return `<p><b>${esc(soulName(p.kind))} path:</b> level ${p.level} of ${RITUALS}${r ? `; next: ritual ${r.n}${r.major ? ' (major)' : ''}, ${souls(r.cost)}` : ', all done'}.</p>`; }).join('')}
    <p><b>${s.jars} soul jar${s.jars > 1 ? 's' : ''}:</b> ${counts.map(([k, n]) => `${n} ${esc(soulName(k))}`).join(', ') || 'no souls'} (${soulsStored().length} of ${s.jars * JAR_SLOTS} slots).</p></div>`;
}

/** A square pressed again takes back the last step. */
const ritPress = (now, n) => now === n ? n - 1 : n;
const RIT_CLICKS = {
  level: d => { const p = soulsState().paths[+d.i]; p.level = ritPress(p.level, +d.n); },
  jars: d => { const s = soulsState(); s.jars = Math.max(1, ritPress(s.jars, +d.n)); },
  empty: d => { soulsState().slots[+d.i].fill(''); },
};
document.addEventListener('click', e => {
  const b = e.target.closest('[data-rit]'); if (!b || !RIT_CLICKS[b.dataset.rit]) return; const { rit, i, n } = b.dataset;
  RIT_CLICKS[rit](b.dataset); render(); // the page is new: the focus goes back to the square, or to the first slot of a jar just emptied
  document.querySelector(rit === 'empty' ? `[data-ritsel="slot"][data-i="${i}"]` : `[data-rit="${rit}"]${i == null ? '' : `[data-i="${i}"]`}[data-n="${n}"]`)?.focus({ preventScroll: true });
});
document.addEventListener('change', e => {
  const t = e.target, d = t.dataset; if (!d || !d.ritsel) return; const s = soulsState();
  if (d.ritsel === 'path') s.paths[+d.i].kind = t.value; else s.slots[+d.i][+d.n] = t.value;
  save(); domSync(t.closest('.rituals'), ritualCard()); atTable(drawSheet);
});
