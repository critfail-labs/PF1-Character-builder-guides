/* ---------- extra powers: the form, the list and powers files ----------
   powersCard(where) is on the SoulKind tab and the Homebrew tab: the character's extra powers (57-custom-powers.js), "Add a
   power", and the powers files. Typing never re-renders the page: the form is a draft in POWV.f until it is saved. Using a power
   is done on the sheet and in Hit points & conditions, like every other one.
   A powers file: a player presses "Load powers from a file" and picks their character; the game master presses "Make a file for
   players", puts one or several characters in it (the open one, or saved character files) and saves it. */
const POWV = { f: null, file: null, make: null }; // f: the power being typed; file: characters of a file just loaded; make: records for a new file
const powBlank = () => ({ id: powerId(), n: '', text: '', uses: '', plus: '', cost: 0, on: 'always', bonuses: [], isNew: true });
const powBonus = () => ({ t: 'attack', v: 1, type: 'untyped', when: '' });

/* ----- the form ----- */
const powOptions = (list, now) => list.map(([v, n]) => `<option value="${esc(v)}" ${v === now ? 'selected' : ''}>${esc(n)}</option>`).join('');
function powTargets(now) {
  const skills = [['skills', 'all skills'], ...allSkillNames().map(n => ['skill:' + n, n])], groups = [...POWER_TARGETS, ['Skills', skills]], known = groups.some(([, l]) => l.some(([k]) => k === now));
  return (known ? '' : powOptions([[now, now.replace(/^skill:/, '')]], now)) + groups.map(([g, l]) => `<optgroup label="${esc(g)}">${powOptions(l, now)}</optgroup>`).join('');
}
const powBonusRow = (b, i) => `<div class="row powb"><input type="number" data-pow="v" data-i="${i}" value="${esc(b.v)}" aria-label="Amount" style="width:5em">
  <span>${powerSets(b.t) ? 'is your' : 'to'}</span> <select data-pow="t" data-i="${i}" aria-label="What it changes">${powTargets(b.t)}</select>
  ${powerSets(b.t) ? '' : `<select data-pow="type" data-i="${i}" aria-label="Bonus type" title="Two bonuses of the same type usually don't add up">${powOptions(BONUS_TYPES.map(t => [t, t === 'untyped' ? 'no type' : t]), b.type)}</select>`}
  <input data-pow="when" data-i="${i}" value="${esc(b.when)}" placeholder="only when... (optional)" aria-label="Only when" autocomplete="off" style="width:13em"><button type="button" class="btn small" data-powa="less" data-i="${i}" aria-label="Remove this bonus">✕</button></div>`;
function powForm() {
  const f = POWV.f; return `<div class="powform hbm"><h3>${f.isNew ? 'New power' : 'Change this power'}</h3>
    <label class="hbm-f wide"><span class="small">Name</span><input data-pow="n" value="${esc(f.n)}" maxlength="120" autocomplete="off"></label>
    <label class="hbm-f wide"><span class="small">What it does</span><textarea data-pow="text" rows="4">${esc(f.text)}</textarea></label>
    <div class="row"><label class="hbm-f"><span class="small">Uses per day (empty = no limit)</span><input type="number" min="0" max="999" data-pow="uses" value="${esc(f.uses)}" style="width:7em"></label>
      <label class="hbm-f"><span class="small">plus</span><select data-pow="plus">${powOptions(POWER_PLUS, f.plus)}</select></label>
      <label class="hbm-f"><span class="small">Hero points for one use (0 = free)</span><input type="number" min="0" max="9" data-pow="cost" value="${esc(f.cost)}" style="width:7em"></label></div>
    <div class="small"><b>Numbers it changes</b> <span class="mut">optional; the sheet adds them by itself</span></div>
    ${f.bonuses.map(powBonusRow).join('')}
    <div class="row"><button type="button" class="btn small" data-powa="more">Add a bonus</button>${f.bonuses.length ? `<label class="small"><input type="checkbox" data-pow="on" ${f.on === 'switch' ? 'checked' : ''}> Only while I switch it on</label>` : ''}</div>
    <div class="row"><button type="button" class="btn pri" data-powa="save">${f.isNew ? 'Add this power' : 'Save changes'}</button><button type="button" class="btn" data-powa="cancel">Cancel</button><span class="small warn" id="powMsg" role="status"></span></div></div>`;
}

/* ----- the card ----- */
const powLine = p => { const how = [powerLimits(p, R.mod), powerBonusText(p)].filter(Boolean).join('; ');
  return `<div class="hbrow"><b>${esc(p.n)}</b>${how ? ` <span class="small">(${esc(how)})</span>` : ''} <span class="nowrap"><button type="button" class="btn small" data-powa="edit" data-id="${esc(p.id)}">Change</button> <button type="button" class="btn small" data-powa="drop" data-id="${esc(p.id)}">Remove</button></span>${p.text ? `<div class="small powtext">${esc(p.text)}</div>` : ''}</div>`; };
function powersCard() {
  const list = powersHeld(), f = POWV.f;
  return `<div class="card powers"><h2>Extra powers <span class="small mut">from rituals, your GM or the story</span></h2>
    ${list.map(p => f && f.id === p.id ? powForm() : powLine(p)).join('') || (f ? '' : `<p class="small mut">None yet. Add one whenever ${esc(C.name || 'your character')} gains a power.</p>`)}
    ${f && f.isNew ? powForm() : ''}
    <div class="row">${f ? '' : '<button type="button" class="btn pri" data-powa="new">Add a power</button>'}<label class="btn">Load powers from a file…<input type="file" data-act-file="powers" accept=".json,application/json" hidden></label><button type="button" class="btn" data-powa="make">Make a file for players</button></div>
    <p class="hint">Saved with the character. They show on the character sheet and in Hit points &amp; conditions, where you use them, and go along to Roll20.</p></div>`;
}

/* ----- on the sheet and in Play ----- */
/** Switches of powers whose bonuses count only while they are on. */
const powSwitches = () => powersHeld().filter(powerSwitch).map(p => { const on = powerIsOn(p); return `<button type="button" class="btn small noprint${on ? ' pri' : ''}" data-powa="turn" data-id="${esc(p.id)}" aria-pressed="${on}" title="${esc(powerBonusText(p))}">${esc(p.n)}: ${on ? 'on' : 'off'}</button>`; }).join('');
/** "Extra powers" on page 1 of the character sheet. */
function sheetPowers(R) {
  const list = powersHeld(); if (!list.length) return ''; const spend = p => p.cost && heroOn() ? ` <button type="button" class="btn small noprint" data-hero="use" data-id="${esc(powerKey(p))}" ${heroHeld() < p.cost ? 'disabled title="Not enough hero points"' : ''}>Use</button>` : '';
  return shead('Extra powers') + `<div class="shero spow">${list.map(p => { const how = [powerLimits(p, R.mod), powerBonusText(p)].filter(Boolean).join('; '); return `<div class="huse"><p><b>${esc(p.n)}</b>${how ? ` (${esc(how)})` : ''}${p.text ? `: <span class="powtext">${esc(p.text.replace(/\n\s*\n/g, '\n'))}</span>` : ''}${spend(p)}</p></div>`; }).join('')}${powSwitches()}</div>`;
}
/** The card in Hit points & conditions, for what the hero point card and the daily uses don't show. */
function playPowers(R) {
  const list = powersHeld().filter(p => !p.cost || !heroOn() || powerSwitch(p)); if (!list.length) return '';
  return `<div class="card"><h2>Extra powers</h2>${list.map(p => `<p class="small"><b>${esc(p.n)}</b>${powerLimits(p, R.mod) ? ` (${esc(powerLimits(p, R.mod))})` : ''}${powerBonusText(p) ? `; ${esc(powerBonusText(p))}` : ''}${p.text ? `: ${esc(briefText(p.text, 240))}` : ''}</p>`).join('')}<div class="conds">${powSwitches()}</div></div>`;
}

/* ----- powers files ----- */
const recordText = c => [c.powers.length ? `${c.powers.length} power${c.powers.length > 1 ? 's' : ''}` : '', ...Object.keys(c.picks).map(id => (c.entries.find(e => e.id === id) || HBP.byId.get(id) || {}).n).filter(Boolean)].join(', ') || 'nothing custom yet';
/** A file with powers was opened: which character is it for? */
function powersPick(list) {
  POWV.file = list; const mine = c => lc(c.name.trim()) === lc((C.name || '').trim());
  showRule(`<h3>Which character is yours?</h3><p class="small">What you pick is added to <b>${esc(C.name || 'the open character')}</b>. Powers already there stay.</p>
    ${list.map((c, i) => [c, i]).sort((a, b) => mine(b[0]) - mine(a[0])).map(([c, i]) => `<p><button type="button" class="btn${mine(c) || list.length === 1 ? ' pri' : ''}" data-powa="take" data-i="${i}"><b>${esc(c.name)}</b></button> <span class="small">${esc(recordText(c))}</span></p>`).join('')}`);
  document.querySelector('#rule [data-powa="take"]')?.focus();
}
/** A file chosen or dropped on the page. Returns true when it was a powers file (importFile, 90-events.js). */
function powTakeFile(j) { if (!j || j.schema !== POWERS_SCHEMA) return false; powersPick(readPowersFile(j)); return true; }
function powMake() {
  const list = POWV.make;
  showRule(`<h3>Make a file for players</h3><p class="small">Put in each character whose powers you want to hand out. Players press "Load powers from a file" and pick their own.</p>
    ${list.map((c, i) => `<p><b>${esc(c.name)}</b> <span class="small">${esc(recordText(c))}</span> <button type="button" class="btn small" data-powa="out" data-i="${i}" aria-label="Take ${esc(c.name)} out">✕</button></p>`).join('') || '<p class="small mut">Nobody in it yet.</p>'}
    <p><button type="button" class="btn" data-powa="put">Put in ${esc(C.name || 'the open character')}</button> <label class="btn">Add from files…<input type="file" data-act-file="powersMake" accept=".json,application/json" multiple hidden></label></p>
    <p class="hint">Files: saved characters, or a powers file you made before.</p>
    <p><button type="button" class="btn pri" data-powa="write" ${list.length ? '' : 'disabled'}>Save the file</button></p>`);
}
/** One record per character name: a newer one takes the place of the old. */
function powPut(rec) { const L = POWV.make, i = L.findIndex(c => lc(c.name) === lc(rec.name)); if (i < 0) L.push(rec); else L[i] = rec; }
async function powMakeFrom(files) {
  const bad = [];
  for (const f of files) { try { const j = JSON.parse(await f.text());
    if (j.schema === POWERS_SCHEMA) readPowersFile(j).forEach(powPut); else if (j.schema === 'pf1-builder/1') powPut(withChar(fromSaved(j), powersRecord)); else bad.push(f.name); } catch (e) { bad.push(f.name); } }
  hbSync(); powMake(); if (bad.length) document.getElementById('rule').insertAdjacentHTML('beforeend', `<p class="small warn">Not a character or powers file: ${esc(bad.join(', '))}</p>`);
}
function powWrite() {
  const L = POWV.make, name = (L.length === 1 ? `${L[0].name} - powers` : 'Extra powers').replace(/[\\/:*?"<>|]+/g, '-') + '.json';
  downloadFile(name, JSON.stringify({ schema: POWERS_SCHEMA, characters: L }, null, 2));
  showRule(`<h3>File saved</h3><p><b>${esc(name)}</b> is in your Downloads folder. Send it to your players. They press "Load powers from a file" on the SoulKind or Homebrew tab, or drop it on the page, and pick their character.</p>`);
}

/* ----- buttons and typing ----- */
const powFocus = sel => { const el = document.querySelector('.powform ' + sel); if (el) el.focus(); };
const POW_CLICKS = {
  new: () => { POWV.f = powBlank(); render(); powFocus('[data-pow="n"]'); },
  edit: d => { const p = powersHeld().find(x => x.id === d.id); if (p) { POWV.f = JSON.parse(JSON.stringify(p)); render(); powFocus('[data-pow="n"]'); } },
  cancel: () => { POWV.f = null; render(); },
  save: () => { if (!POWV.f.n.trim()) { document.getElementById('powMsg').textContent = 'Give it a name first.'; return powFocus('[data-pow="n"]'); } powerSave(POWV.f); POWV.f = null; render(); document.querySelector('[data-powa="new"]')?.focus(); },
  drop: d => { const p = powersHeld().find(x => x.id === d.id); if (!p) return; confirmReplace(); powerDrop(d.id); if (POWV.f && POWV.f.id === d.id) POWV.f = null; render(); showRule(`<h3>Removed</h3><p><b>${esc(p.n)}</b> is off this character. "Undo replace" in the top bar brings it back.</p>`); },
  more: () => { POWV.f.bonuses.push(powBonus()); render(); powFocus('.powb:last-of-type input'); }, less: d => { POWV.f.bonuses.splice(+d.i, 1); render(); },
  turn: d => { const p = powersHeld().find(x => x.id === d.id); if (p) { powerTurn(p, !powerIsOn(p)); render(); } },
  take: d => { const rec = (POWV.file || [])[+d.i]; if (!rec) return; confirmReplace(); const x = takePowers(rec); POWV.f = null; render();
    const say = [x.added && `${x.added} new power${x.added > 1 ? 's' : ''}`, x.updated && `${x.updated} updated`, x.picked && `${x.picked} homebrew pick${x.picked > 1 ? 's' : ''}`].filter(Boolean).join(', ') || 'nothing to add';
    showRule(`<h3>Added to ${esc(C.name || 'your character')}</h3><p>From ${esc(rec.name)}: ${say}.</p>${x.lost.length ? `<p class="small warn">${x.lost.length} pick${x.lost.length > 1 ? 's' : ''} of the file could not be found in this builder.</p>` : ''}<p class="small">"Undo replace" in the top bar takes it back. Press Save to keep it in your character file.</p>`); },
  make: () => { POWV.make = POWV.make || []; powPut(powersRecord()); powMake(); }, put: () => { powPut(powersRecord()); powMake(); }, out: d => { POWV.make.splice(+d.i, 1); powMake(); }, write: powWrite,
};
document.addEventListener('click', e => { const b = e.target.closest('[data-powa]'); if (!b || !POW_CLICKS[b.dataset.powa]) return; e.preventDefault(); POW_CLICKS[b.dataset.powa](b.dataset); });
document.addEventListener('input', e => { const d = e.target.dataset, f = POWV.f; if (!f || !d || !d.pow || e.target.type === 'checkbox') return; (d.i != null ? f.bonuses[+d.i] : f)[d.pow] = e.target.value; });
document.addEventListener('change', e => {
  const t = e.target, d = t.dataset; if (!d) return;
  if (POWV.f && d.pow === 'on') POWV.f.on = t.checked ? 'switch' : 'always';
  else if (POWV.f && d.pow === 't') { render(); powFocus(`[data-pow="t"][data-i="${+d.i}"]`); } // "+2 to" and "10 is your" have different fields
  else if (d.actFile === 'powers') { const f = t.files[0]; if (f) f.text().then(s => { try { if (!powTakeFile(JSON.parse(s))) throw new Error('This is not a powers file. Open saved characters with Open in the top bar.'); } catch (err) { showRule(`<h3>Could not load ${esc(f.name)}</h3><p>${esc(err.message)}</p>`); } }); t.value = ''; }
  else if (d.actFile === 'powersMake') { powMakeFrom([...t.files]); t.value = ''; }
});
document.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.dataset && e.target.dataset.pow && e.target.tagName === 'INPUT') { e.preventDefault(); POW_CLICKS.save(); } });
