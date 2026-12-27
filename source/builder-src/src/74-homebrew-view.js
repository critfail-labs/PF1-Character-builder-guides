/* ---------- Homebrew tab ----------
   Pick homebrew from the loaded packs (56-homebrew-packs.js): boons, items, feats, traits and anything a
   pack adds. Each pick goes where its type says (HB_DEST). "Playing as" (kept in this browser) decides which
   character-specific homebrew is shown. Items to carry (types "item" and "gear") stand together under one heading per kind
   (56-homebrew-groups.js), with what the character owns on top; the other types have a card each. On a phone the groups start
   closed. The search opens what it finds, without re-rendering. */
const HBV = { q: '', type: '', open: {}, setup: false }; // type: a type, or "g:" + a group of items; open: groups the player opened or closed
const hbSwitchName = s => s === 'gambit' ? 'the Gambit house rules' : s === 'eitr' ? 'The Elephant in the Room' : s;
const hbQ = e => lc([e.n, e.summary, e.type, hbType(e.type).n, hbCarried(e) ? hbGroup(e).n : '', e.slot, e.pack.pack, e.text, ...(e.parts || []).map(p => p.n)].join(' '));
function hbPlayingAs() {
  const names = new Set(); for (const e of HBP.entries) for (const n of hbChars(e)) names.add(n.trim());
  for (const s of SLOTS.list || []) if (s.name) names.add(s.name);
  if (PREFS.hbAs && PREFS.hbAs !== '*') names.add(PREFS.hbAs);
  const opts = [['', `The open character (${C.name || 'no name yet'})`], ...[...names].filter(Boolean).sort().map(n => [n, n]), ['*', "Everyone: show all characters' homebrew"]];
  const cur = PREFS.hbAs || '';
  let h = `<label class="hbas"><b>Playing as</b> <select id="hbAs">${opts.map(([v, n]) => `<option value="${esc(v)}" ${v === cur ? 'selected' : ''}>${esc(n)}</option>`).join('')}</select></label>`;
  if (cur && cur !== '*' && lc(cur.trim()) !== lc((C.name || '').trim())) h += ` <span class="small warn">Showing ${esc(cur)}'s homebrew; the open character is ${esc(C.name || 'unnamed')}.</span> <button class="btn" data-act="hbAsOpen">Use the open character</button>`;
  return h;
}
function hbFolderLine() {
  const st = hbStore(); const added = st.files.map(f => f.name);
  const fileBtn = `<label class="btn">Add a pack file…<input type="file" data-act-file="hbpack" accept=".json,application/json" multiple hidden></label>`;
  let h;
  if (!FOLDER_OK) h = `<p class="small">This browser can't link a folder, so add pack files one by one (or drag them onto the page); they stay in this browser. Chrome or Edge can read a whole homebrew folder every time the page opens.</p><p>${fileBtn}</p>`;
  else if (HBP.need) h = `<p>Your homebrew folder is <b>${esc(HBP.dirName || 'linked')}</b>. The browser needs your OK to read it again. <button class="btn pri" data-act="hbAllow">Allow folder</button> ${fileBtn}</p>`;
  else if (HBP.dirName) h = `<p class="small">Homebrew folder <b>${esc(HBP.dirName)}</b>, read ${HBP.at ? new Date(HBP.at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : 'not yet'} · <a href="#" data-act="hbReload">read again</a> · <a href="#" data-act="hbFolder">change</a> · <a href="#" data-act="hbUnlink">unlink</a>. Every .json pack in it loads when the page opens; a new file shows up when you come back to this page.</p><p>${fileBtn}</p>`;
  else h = `<p class="small">Pick a folder to keep homebrew packs in (one .json file per pack). The builder remembers it and reads every pack in it each time it opens, so new homebrew is just a new file.</p><p><button class="btn pri" data-act="hbFolder">Choose homebrew folder</button> ${fileBtn}</p>`;
  const packs = HBP.packs.map(p => `<span class="chip" title="${esc(p.source || '')}">${esc(p.pack)} <span class="mut">(${p.entries.length}, ${esc(p.from)}${p.requires ? ', needs ' + esc(hbSwitchName(p.requires)) : ''}${hbList(p.character).length ? ', for ' + esc(hbList(p.character).join(', ')) : ''})</span>${p.from === 'added file' && added.includes(p.file) ? ` <a href="#" data-act="hbRemove" data-file="${esc(p.file)}" title="Remove this pack from the browser">×</a>` : ''}</span>`).join('');
  h += packs ? `<div class="small">Packs: ${packs}</div>` : '';
  if (HBP.need) return h; // the browser wants an OK: don't hide that
  const mine = HBP.packs.filter(p => p.from !== 'built in').length, has = [HBP.dirName && `folder ${HBP.dirName}`, mine && `${mine} pack${mine === 1 ? '' : 's'} of your own`].filter(Boolean).join(', ');
  return `<details class="hbsetup"${HBV.setup ? ' open' : ''}><summary class="small">Homebrew folder and pack files <span class="mut">${esc(has || 'add your own homebrew')}</span></summary>${h}</details>`;
}
/** Things to carry, shown in groups. A pack that makes one of these types "pick one" keeps it as a list of its own. */
const hbCarried = e => (e.type === 'item' || e.type === 'gear') && !hbType(e.type).one;
/** What the character owns: a line per group, a name opens the text, × takes it off. */
function hbOwnedList(items) {
  const own = items.filter(hbIsOn), free = own.filter(e => e.type === 'item' && +e.price);
  if (!own.length) return '<p class="small mut">You own none yet. Tick an item below.</p>';
  const chip = e => `<span class="chip"><a href="#" data-act="hbText" data-id="${esc(e.id)}">${esc(e.n)}</a>${hbPrice(e) ? ` <span class="mut">${hbPrice(e)}</span>` : ''} <button class="btn x" data-act="hbDrop" data-id="${esc(e.id)}" title="Remove ${esc(e.n)}" aria-label="Remove ${esc(e.n)}">×</button></span>`;
  return `<h3>You own</h3><table class="bd hbownlist">${hbGrouped(own).map(([g, L]) => `<tr><td class="small">${esc(g.n)}</td><td>${L.map(chip).join('')}</td></tr>`).join('')}</table>
    <p class="hint">Their choices and attacks are on the <a href="#" data-tab="gear">Gear &amp; wealth tab</a>.${free.length ? ` Not taken from your gold: ${esc(free.map(e => e.n).join(', '))}.` : ''}</p>`;
}
/** The card of homebrew items: the owned ones, then a fold per group. */
function hbItemsCard(items, R) {
  const picked = items.filter(hbIsOn).length, abouts = [...new Set(items.map(e => hbType(e.type).about).filter(Boolean))];
  const fold = ([g, L]) => {
    const n = L.filter(hbIsOn).length, open = !!HBV.type || (HBV.open[g.key] ?? !NARROW.matches);
    return `<details class="hbsec hbgroup" data-g="${esc(g.key)}" data-open="${open ? 1 : ''}"${open ? ' open' : ''}><summary>${esc(g.n)} <span class="small mut">${L.length}${n ? ` · ${n} owned` : ''}${g.about ? ' · ' + esc(g.about) : ''}</span></summary>
      <div class="hbgrid">${L.map(e => hbEntryRow(e, R, e.pack.from !== 'built in' || e.pack.profile)).join('')}</div></details>`;
  };
  return `<div class="card hbitems"><h2>Homebrew items <span class="small mut">${picked ? `${picked} owned of ${items.length}` : items.length}</span></h2>${abouts.map(a => `<p class="small">${esc(a)}</p>`).join('')}
    ${HBV.type ? '' : hbOwnedList(items)}
    ${hbGrouped(items).filter(([g]) => !HBV.type || HBV.type === 'g:' + g.key).map(fold).join('')}</div>`;
}
function hbEntryRow(e, R, showPack) {
  const t = hbType(e.type), on = hbIsOn(e), st = (C.homebrew || {})[e.id] || {};
  const box = t.one ? `<input type="radio" name="hbone-${esc(e.type)}" data-hb="${esc(e.id)}" ${on ? 'checked' : ''}>` : `<input type="checkbox" data-hb="${esc(e.id)}" ${on ? 'checked' : ''}>`;
  const who = hbChars(e).length ? `<span class="pill p-check">for ${esc(hbChars(e).join(', '))}</span>` : '';
  const reads = hbReadouts(e);
  const more = [
    (e.parts || []).length ? `<ul class="small tight">${e.parts.map(p => `<li><b>${esc(p.n)}</b>: ${esc(String(p.text || '').replace(/^[^:]{1,40}: /, ''))}</li>`).join('')}</ul>` : '',
    reads.length ? `<table class="bd small">${reads.map(([n, v]) => `<tr><td><b>${esc(n)}</b></td><td>${esc(v)}</td></tr>`).join('')}</table>` : '',
    e.ask && on ? `<label class="small">${esc(e.ask)} ${inp(`homebrew.${e.id}.ask`, 'text', 'style="width:280px"')}</label>` : '',
    on && e.applied ? `<p class="hint">${esc(e.applied)}</p>` : '',
    on && e.type === 'gear' ? C.gear.map((g, i) => hbGearIs(g, e) ? gearHoldsPick(g, i) : '').join('') : '', // what is in it (56-homebrew-gear.js)
  ].join('');
  return `<div class="hbrow${on ? ' on' : ''}" data-q="${esc(hbQ(e))}"><label class="hbpick">${box} <b>${esc(e.n)}</b></label> <a href="#" class="small" data-act="hbText" data-id="${esc(e.id)}">text</a> ${who}
    ${showPack ? `<span class="small mut">${esc(e.pack.pack)}</span>` : ''}${hbCarried(e) ? `<span class="small mut">${esc([hbPrice(e), e.slot && (e.type === 'gear' ? 'slot ' : '') + e.slot].filter(Boolean).join(' · '))}</span>` : ''}${e.summary ? `<div class="small">${esc(e.summary)}</div>` : ''}${on ? more : ''}</div>`;
}
VIEWS.homebrew = (R) => {
  hbSync();
  const vis = hbVisible().filter(e => e.type !== 'soul-kind'), soul = soulKinds(), // soul kinds have a tab of their own (74-soul-view.js)
    locked = HBP.entries.filter(e => hbForMe(e) && !hbAvailE(e)), others = HBP.entries.filter(e => !hbForMe(e));
  let h = `<div class="card"><h2>Homebrew <span class="pill p-house">HOMEBREW</span></h2>
    <div class="row">${hbPlayingAs()}</div>${hbFolderLine()}${soul.length ? `<p class="small">The ${soul.length} soul kinds are on the <a href="#" data-tab="soulkind">SoulKind tab</a>.</p>` : ''}</div>`;
  h += powersCard(); // 74-custom-powers-view.js
  const issues = hbPickIssues();
  if (issues.length) h += `<div class="card">${issues.map(i => `<div class="issue bad">${esc(i)}</div>`).join('')}</div>`;
  if (locked.length) { const sw = [...new Set(locked.map(hbNeeds))];
    h += `<div class="issue warn">${locked.length} homebrew entr${locked.length === 1 ? 'y needs' : 'ies need'} ${sw.map(s => esc(hbSwitchName(s))).join(', ')} (Start tab). ${sw.includes('gambit') ? '<button class="btn" data-act="hbGambit">Turn on Gambit house rules</button>' : ''}</div>`; }
  const items = vis.filter(hbCarried), rest = vis.filter(e => !hbCarried(e));
  const types = [...new Set(rest.map(e => e.type))].sort((a, b) => Object.keys(HB_TYPES).indexOf(a) - Object.keys(HB_TYPES).indexOf(b));
  const chips = [['', 'All', vis.length], ...hbGrouped(items).map(([g, L]) => ['g:' + g.key, g.n, L.length]), ...types.map(k => [k, hbType(k).n, rest.filter(e => e.type === k).length])];
  if (!chips.some(([k]) => k === HBV.type)) HBV.type = '';
  if (!vis.length) h += `<div class="card"><p>No homebrew for this character yet.${HBP.entries.length ? '' : ' Add a pack file, choose a homebrew folder above, or make your own below.'}</p></div>`;
  else {
    h += `<div class="card hbfind"><input id="hbq" placeholder="Search homebrew (names, text, packs)" value="${esc(HBV.q)}" autocomplete="off" style="width:100%">
      <div class="row small">${chips.map(([k, n, count]) => `<button class="btn${HBV.type === k ? ' on' : ''}" data-act="hbType" data-t="${esc(k)}">${esc(n)} <span class="mut">${count}</span></button>`).join('')}</div></div>`;
    if (items.length && (!HBV.type || HBV.type.startsWith('g:'))) h += hbItemsCard(items, R);
    for (const k of types) {
      if (HBV.type && HBV.type !== k) continue;
      const t = hbType(k), list = rest.filter(e => e.type === k), picked = list.filter(hbIsOn).length;
      h += `<div class="card hbsec"><h2>${esc(t.n)} <span class="small mut">${picked ? picked + ' picked · ' : ''}goes to the ${esc(HB_DEST[t.dest] || HB_DEST.abilities)}</span></h2>
        ${t.about ? `<p class="small">${esc(t.about)}</p>` : ''}
        ${t.one ? `<div class="hbrow"><label class="hbpick"><input type="radio" name="hbone-${esc(k)}" data-hbnone="${esc(k)}" ${picked ? '' : 'checked'}> <span class="mut">None</span></label></div>` : ''}
        ${list.map(e => hbEntryRow(e, R, new Set(list.map(x => x.pack)).size > 1)).join('')}</div>`;
    }
  }
  const probs = HBP.problems;
  if (probs.length) h += `<div class="card"><h2>Pack problems</h2>${probs.map(p => `<div class="issue ${p.warn ? 'warn' : 'bad'}"><b>${esc(p.file)}</b>: ${esc(p.msg)}</div>`).join('')}</div>`;
  if (others.length) h += `<details class="card small"><summary>${others.length} entr${others.length === 1 ? 'y' : 'ies'} for other characters</summary><ul class="tight">${others.map(e => `<li><b>${esc(e.n)}</b> (${esc(hbType(e.type).n)}, for ${esc(hbChars(e).join(', '))}, ${esc(e.pack.pack)})</li>`).join('')}</ul><p class="hint">Pick that character under "Playing as" to use them.</p></details>`;
  h += hbMakerCard(); // 74-homebrew-maker.js
  setTimeout(hbFilter, 0);
  return h;
};
function hbFilter() {
  const words = lc(HBV.q).split(/\s+/).filter(Boolean);
  for (const el of document.querySelectorAll('.hbrow[data-q]')) el.hidden = !!words.length && !words.every(w => el.dataset.q.includes(w));
  for (const sec of document.querySelectorAll('.hbsec')) {
    sec.hidden = !!words.length && ![...sec.querySelectorAll('.hbrow[data-q]')].some(r => !r.hidden);
    if (sec.dataset.g) sec.open = !!words.length || !!sec.dataset.open;
  }
  const items = document.querySelector('.hbitems'); if (items) items.hidden = !!words.length && [...items.querySelectorAll('.hbsec')].every(s => s.hidden);
}
/** A pick redraws the tab: the row stays where it is on the screen and keeps the keyboard focus. */
function hbPick(id, on) {
  const box = () => document.querySelector(`#view [data-hb="${CSS.escape(id)}"]`), top = () => box() ? box().getBoundingClientRect().top : 0, was = top();
  hbToggle(id, on); render(); if (!box()) return;
  hbFilter(); window.scrollBy(0, top() - was); box().focus({ preventScroll: true });
}
function hbShowText(id) {
  const e = HBP.byId.get(id); if (!e) return;
  showRule(`<h3>${esc(e.n)} <span class="pill p-house">HOMEBREW</span></h3><div class="small mut">${esc(hbType(e.type).n)} · ${esc(e.pack.pack)}${e.source ? ' · ' + esc(e.source) : ''}</div>
    ${e.summary ? `<p><b>Summary:</b> ${esc(e.summary)}</p>` : ''}${hbFx(e).length ? `<p class="small"><b>Applied:</b> ${esc(hbFx(e).map(x => x.fx).join('; '))}</p>` : ''}
    <pre>${esc(e.text || '(no text in the pack)')}</pre>`);
}
document.addEventListener('change', e => {
  const t = e.target;
  if (t.dataset.hb) hbPick(t.dataset.hb, t.checked);
  else if (t.dataset.hbnone) { for (const x of hbVisible()) if (x.type === t.dataset.hbnone) hbToggle(x.id, false); render(); }
  else if (t.id === 'hbAs') { PREFS.hbAs = t.value; savePrefs(); render(); }
  else if (t.dataset.actFile === 'hbpack') { for (const f of t.files) f.text().then(s => { try { if (!hbTakePack(JSON.parse(s), f.name)) throw new Error(`needs "schema": "${HB_SCHEMA}"`); } catch (err) { showRule(`<h3>Not a homebrew pack</h3><p>${esc(f.name)}: ${esc(err.message)}</p>`); } }); t.value = ''; }
});
document.addEventListener('input', e => { if (e.target.id === 'hbq') { HBV.q = e.target.value; hbFilter(); } });
document.addEventListener('click', async e => {
  const fold = e.target.closest('.hbgroup>summary,.hbsetup>summary'); // remember what is open for the next drawing
  if (fold) { const d = fold.parentNode; if (!d.dataset.g) HBV.setup = !d.open; else if (!HBV.q.trim()) { HBV.open[d.dataset.g] = !d.open; d.dataset.open = d.open ? '' : '1'; } return; }
  const t = e.target.closest('[data-act]'); if (!t || !/^hb/.test(t.dataset.act)) return;
  e.preventDefault(); const a = t.dataset.act;
  if (a === 'hbFolder') await hbChooseFolder();
  else if (a === 'hbAllow' || a === 'hbReload') await hbLoadFolder(true);
  else if (a === 'hbUnlink') await hbUnlink();
  else if (a === 'hbRemove') hbRemoveFile(t.dataset.file);
  else if (a === 'hbType') { HBV.type = t.dataset.t; render(); }
  else if (a === 'hbDrop') { hbToggle(t.dataset.id, false); render(); }
  else if (a === 'hbText') hbShowText(t.dataset.id);
  else if (a === 'hbAsOpen') { PREFS.hbAs = ''; savePrefs(); render(); }
  else if (a === 'hbGambit') { C.gambit = true; render(); }
});

// Clear this tab (71-tab-clear.js): every homebrew pick, homebrew traits too
TAB_CLEAR.homebrew = { what: 'homebrew picks (boons, items, bought homebrew gear, homebrew feats and traits); the soul kind, the packs and the folder stay', keys: [],
  after: c => { for (const k of Object.keys(c.homebrew || {})) if ((HBP.byId.get(k) || {}).type !== 'soul-kind') delete c.homebrew[k]; c.traits = c.traits.filter(t => !(TRAIT.get(lc(t.n)) || {}).hb); c.gear = c.gear.filter(g => !(findItem(g.item) || {}).hb); } };
// Step list: a pick-one type to choose, and pick problems (the soul kind's step is on its own tab)
STEP_TODO.homebrew = () => {
  const vis = hbVisible().filter(e => e.type !== 'soul-kind'), out = [];
  for (const k of new Set(vis.map(e => e.type))) { const t = hbType(k); if (t.one) out.push({ t: `Pick a ${t.n.toLowerCase()}`, done: vis.some(e => e.type === k && hbIsOn(e)) }); }
  if (hbPickIssues().length) out.push({ t: 'Homebrew picks within the limits', done: false });
  return out;
};
