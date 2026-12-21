/* ---------- events ---------- */
document.addEventListener('click', e => {
  const t = e.target.closest('[data-rtrait],[data-item],[data-copt],[data-focus],[data-tab],[data-act],[data-del],[data-feat],[data-spell],[data-trait],[data-arch],[data-rule],[data-rb],[data-rbt],[data-bd],[data-close-rule],[data-box],[data-rl-save]');
  if (!t) return;
  if (t.dataset.focus) { e.preventDefault(); const el = document.querySelector(t.dataset.focus); if (el) { el.scrollIntoView({ block: 'center' }); el.focus(); } return; }
  if (t.dataset.tab) { e.preventDefault(); tab = t.dataset.tab; location.hash = tab; render(); window.scrollTo(0, 0); return; }
  if (t.hasAttribute('data-close-rule')) { document.getElementById('rule').classList.remove('on'); return; }
  if (t.dataset.rtrait) { const [race, n] = t.dataset.rtrait.split('|'); const r = raceTraitsOf(race).find(x => x.n === n); return showRule(r ? `<h3>${esc(r.n)} <span class="small mut">${esc(race)} ${r.kind} racial trait</span></h3>${r.repl ? `<p class="small"><b>Replaces:</b> ${esc(r.repl.join(', '))}</p>` : ''}<pre>${esc(r.text)}</pre>` : 'Not in reference files.'); }
  if (t.dataset.item) return showRule(ruleHtml(findItem(t.dataset.item)));
  if (t.dataset.copt) { const [g, n] = t.dataset.copt.split('|'); return showRule(ruleHtml((COPT.get(g) || []).find(r => r.n === n))); }
  if (t.dataset.feat) return showRule(featRuleHtml(t.dataset.feat));
  if (t.dataset.spell) return showRule(ruleHtml(SPELL.get(lc(t.dataset.spell)), 'spell'));
  if (t.dataset.trait) return showRule(ruleHtml(TRAIT.get(lc(t.dataset.trait)), 'trait'));
  if (t.dataset.arch) return showRule(ruleHtml(ARCH.get(lc(t.dataset.arch)), 'archetype'));
  if (t.dataset.rule) { const r = D.rules[t.dataset.rule]; return showRule(r ? `<h3>${esc(r.n)}</h3><div class="small mut">${esc([].concat(r.cite || []).flat().join(' '))}</div>${/FAQ/.test(r.t.slice(0, 200)) ? `<div class="faqbox"><pre>${esc(r.t)}</pre></div>` : `<pre>${esc(r.t)}</pre>`}${url(r) ? `<p><a href="${esc(url(r))}" target="_blank">Archives of Nethys ↗</a></p>` : ''}` : 'Not in reference files.'); }
  if (t.dataset.rb) { const r = D.race_builder.find(x => x.n === t.dataset.rb); return showRule(r ? `<h3>${esc(r.n)}</h3><pre>${esc(r.text)}</pre>${url(r) ? `<p><a href="${esc(url(r))}" target="_blank">Archives of Nethys ↗</a></p>` : ''}` : 'Not in reference files.'); }
  if (t.dataset.rbt) { const r = RB.traits.get(lc(t.dataset.rbt)); return showRule(r ? `<h3>${esc(r.n)} <span class="small mut">${r.rp} RP · ${r.tier} ${esc(r.cat)}</span></h3><pre>${esc(r.text)}</pre><p><a href="${esc(url({ u: r.u, n: r.grp }))}" target="_blank">Archives of Nethys ↗</a></p>` : 'Not in reference files.'); }
  if (t.dataset.bd) { const h = bdHtml(t.dataset.bd); if (h) { tipHide(); showRule(h); } return; }
  if (t.dataset.box) { const k = t.dataset.box, i = +t.dataset.i; const u = +(C.used[k] || 0); C.used[k] = i < u ? i : i + 1; render(); return; }
  if (t.dataset.rlSave) { const id = t.dataset.rlSave; const lab = document.querySelector(`[data-rl-label="${CSS.escape(id)}"]`).value; const txt = document.querySelector(`[data-rl-text="${CSS.escape(id)}"]`).value || t.dataset.title; C.rulings.push({ label: lab === 'GM RULING' ? `GM RULING (${today()})` : lab, text: t.dataset.title + ': ' + txt, date: today(), item: id }); render(); return; }
  if (t.dataset.del) { const arr = get(t.dataset.del); if (Array.isArray(arr)) arr.splice(+t.dataset.i, 1); render(); return; }
  const a = t.dataset.act;
  if (a === 'new') { confirmReplace(); C = blankFor(t.dataset.cls || C.cls); tab = 'start'; }
  else if (a === 'tpl') { confirmReplace(); C = keepStory(keepGestalt(loadTemplate(t.dataset.cls || C.cls, +(t.dataset.g || 0), +(t.dataset.i || 0)), C), C); }
  else if (a === 'path') { const g = fullGuide(D.guide_list[+t.dataset.g]); confirmReplace(); C = keepStory(keepGestalt(fromBuildPath(g, g.build_paths[+t.dataset.i]), C), C); }
  else if (a === 'cls') { if (t.dataset.cls === C.cls) return; confirmReplace(); switchClass(t.dataset.cls); }
  else if (a === 'tplAll') TPL_ALL = t.checked;
  else if (a === 'clrDom') { C.domains = (C.domains || []).slice(); C.domains[+t.dataset.i] = ''; }
  else if (a === 'clrBless') { C.blessings = (C.blessings || []).slice(); C.blessings[+t.dataset.i] = ''; }
  else if (a === 'clrBloodline') { C.bloodline = ''; C.wildblooded = ''; }
  else if (a === 'addRatedSpell') { const sl = t.dataset.s; const bk = t.dataset.bk || spellBookKey(); const o = C[bk] = C[bk] || {}; (o[sl] = o[sl] || []).push(t.dataset.n); }
  else if (a === 'useRace') Object.assign(C.race, { mode: 'standard', std: t.dataset.n, name: t.dataset.n, stdChoice: keyAbil(C.cls) });
  else if (a === 'putFeat') { C.feats[t.dataset.k] = t.dataset.n; FB.slot = null; if (t.dataset.fb) FB.refocus = true; }
  else if (a === 'clearTab') { const k = t.dataset.t; if (!clearTab(k)) return; render(); showRule(`<h3>Cleared the ${esc(tabName(k))} tab</h3><p>Removed: ${esc(TAB_CLEAR[k].what)}. Everything on the other tabs is unchanged.</p><p class="small">Changed your mind? Press <b>Undo replace</b> in the top bar.</p>`); return; }
  else if (a === 'clrFeat') { if (!clearFeatSlot(t.dataset.k)) return; } // stays put, so several slots can be cleared in a row
  else if (a === 'printSheet') { printSheet(); return; }
  else if (a === 'fbSlot') { FB.slot = t.dataset.k; FB.refocus = true; }
  else if (a === 'fbMode') { FB.mode = t.dataset.m; FB.shown = 30; FB.hi = 0; FB.refocus = true; }
  else if (a === 'fbMore') { FB.shown += 30; const el = document.getElementById('fbList'); if (el) el.innerHTML = fbRows(); return; }
  else if (a === 'useTrait' || a === 'takeTrait') { takeTrait(t.dataset.n); if (t.closest('#traitBrowser')) TB.refocus = true; }
  else if (a === 'tbCat') { TB.cat = t.dataset.c; TB.shown = 30; TB.hi = 0; TB.refocus = true; }
  else if (a === 'tbMore') { TB.shown += 30; const el = document.getElementById('tbList'); if (el) el.innerHTML = tbRows(); return; }
  else if (a === 'addItem') { const it = findItem(t.dataset.n); C.gear.push({ item: t.dataset.n, market: it && it.gp != null ? it.gp : 0, how: 'bought', effects: gearEffectGuess(t.dataset.n, ''), note: it && it.gp == null ? 'Price depends on the bonus: set it here' : '' }); }
  else if (a === 'addBonusFeat') { C.bonusFeats.push({ n: '', lvl: 1, why: '' }); FB.slot = 'b' + (C.bonusFeats.length - 1); }
  else if (a === 'buyFeat') { buyFeat(); FB.refocus = true; }
  else if (a === 'addSkill') { const v = document.getElementById('addSkill').value.trim(); if (v && !C.skillList.includes(v)) C.skillList.push(v); }
  else if (a === 'raceAlt') { const L = C.race.alts = C.race.alts || []; const i = L.findIndex(x => x.n === t.dataset.n); if (i >= 0) L.splice(i, 1); else { const r = altRec(C.race.std, t.dataset.n); L.push({ n: t.dataset.n, effect: deriveEffect(r ? r.text : '') }); } }
  else if (a === 'addGear') C.gear.push({ item: '', market: 0, how: 'bought', effects: '', note: '' });
  else if (a === 'addAttack') C.attacks.push({ weapon: '', abil: 'Str', dmgAbil: 'Str', enh: 0 });
  else if (a === 'addBonus') C.bonuses.push({ source: '', amount: 1, target: t.dataset.target || 'AC', type: 'untyped', desc: '', effect: '' });
  else if (a === 'addRuling') C.rulings.push({ label: 'ASK YOUR GM', text: '', date: today() });
  else if (a === 'rest') { for (const k of Object.keys(C.used)) if (k !== 'round' && k !== 'performing') delete C.used[k]; }
  else if (a === 'round+') { C.used.round = (C.used.round || 1) + 1; if (C.used.performing && R.perf) C.used.perf = Math.min(R.perf.total, (+C.used.perf || 0) + 1); }
  else if (a === 'round-') C.used.round = Math.max(1, (C.used.round || 1) - 1);
  else if (a === 'round0') C.used.round = 1;
  else return;
  render(); traitRefocus();
});
let PREV = null;
function confirmReplace() { PREV = JSON.stringify(C); setTimeout(() => { const u = document.getElementById('bUndo'); if (u) u.hidden = false; }, 0); return true; }
document.addEventListener('change', e => {
  const t = e.target;
  if (t.dataset.p) {
    let v = t.type === 'checkbox' ? (t.dataset.invert ? !t.checked : t.checked) : t.type === 'number' ? (t.value === '' ? '' : +t.value) : t.value;
    const p = t.dataset.p;
    const prevItem = /^gear\.\d+\.item$/.test(p) ? get(p) : null;
    if (p === 'level') v = +v;
    if (/^pointBuy\./.test(p)) v = +v;
    if (p === 'cls') { confirmReplace(); switchClass(v); render(); return; }
    if (p === 'guide') v = +v;
    if (p === 'cls2') { const old = C.cls2; C.classLevels2 = (C.classLevels2 || []).map(x => x === old || !x ? v : x); dropStaleArchetypes(); }
    set(p, v);
    if (p === 'gestalt' && !v) dropStaleArchetypes();
    if (/^gear\.\d+\.item$/.test(p)) { // picking an item fills its price and effect, unless they were typed in by hand
      const g = get(p.replace(/\.item$/, '')); const it = findItem(v), was = findItem(prevItem);
      if (it && it.gp != null && (!(+g.market) || (was && was.gp === +g.market))) g.market = it.gp;
      if (!g.effects || g.effects === gearEffectGuess(prevItem || '', g.note)) g.effects = gearEffectGuess(v, g.note); }
    if (/^featFx\./.test(p) && v === '') delete C.featFx[p.slice(7)];
    if (/^featDesc\./.test(p) && v === '') delete C.featDesc[p.slice(9)];
    if (/^race\.traits\.\d+\.param$/.test(p)) { const tr = get(p.replace(/\.param$/, '')); if (tr.n === 'Skill Bonus') tr.effect = `skill:${v} racial +2`; }
    if (p === 'level') { for (let l = 1; l <= C.level; l++) if (!C.fcb[l]) C.fcb[l] = 'hp'; ensureLevels(); }
    if (p === 'race.std') C.race.alts = []; // alternate traits belong to the race
    if (p === 'race.abilQ') { C.race.abilPick = { q: v, grp: 'P', s: [] }; syncAbilMods(); }
    if (/^race\.abilPick\./.test(p)) syncAbilMods();
    render();
  }
});
document.addEventListener('change', e => { if (e.target.dataset && 'focusSel' in e.target.dataset) { setFocus(e.target.value); render(); } });
// Feat browser: typing filters the list in place; Up and Down move the highlight; Enter takes the highlighted feat.
// Trait browser (Traits tab): the same keys as the feat browser
document.addEventListener('input', e => { if (e.target.id === 'tbq') { TB.q = e.target.value; TB.hi = 0; TB.shown = 30; document.getElementById('tbList').innerHTML = tbRows(); } });
document.addEventListener('keydown', e => {
  if (e.target.id !== 'tbq') return;
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); TB.hi = Math.max(0, TB.hi + (e.key === 'ArrowDown' ? 1 : -1)); document.getElementById('tbList').innerHTML = tbRows(); document.querySelector('#tbList tr.hi')?.scrollIntoView({ block: 'nearest' }); }
  else if (e.key === 'Enter') { e.preventDefault(); document.querySelector('#tbList tr.hi [data-act="takeTrait"]')?.click(); }
});
document.addEventListener('input', e => { if (e.target.id === 'fbq') { FB.q = e.target.value; FB.hi = 0; FB.shown = 30; document.getElementById('fbList').innerHTML = fbRows(); } });
document.addEventListener('keydown', e => {
  if (e.target.id !== 'fbq') return;
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); FB.hi = Math.max(0, FB.hi + (e.key === 'ArrowDown' ? 1 : -1)); document.getElementById('fbList').innerHTML = fbRows(); document.querySelector('#fbList tr.hi')?.scrollIntoView({ block: 'nearest' }); }
  else if (e.key === 'Enter') { e.preventDefault(); document.querySelector('#fbList tr.hi [data-act="putFeat"]')?.click(); }
});
// Start tab filter: hides rows as you type (no re-render). "/" jumps to the filter or the first search box.
document.addEventListener('input', e => { if (e.target.id === 'tplq') filterTpl(e.target.value); else if (e.target.id === 'raltq') filterRows('#raltTable', e.target.value); });
// keyboard: "/" jumps to the filter or first search box; "[" and "]" go to the previous and next step; S opens and closes the sheet
document.addEventListener('keydown', e => {
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === '[' || e.key === ']') { const T = TABS_NOW(); const i = T.findIndex(x => x[0] === tab); const n = T[i + (e.key === ']' ? 1 : -1)]; if (n) { tab = n[0]; location.hash = tab; render(); window.scrollTo(0, 0); } return; }
  if (e.key === 's' || e.key === 'S') { setSheet(!SHEET.open); return; }
  if (e.key !== '/') return;
  const el = document.getElementById('tplq') || document.querySelector('[data-picker]'); if (el) { e.preventDefault(); el.focus(); }
});
document.addEventListener('toggle', e => { if (e.target.classList && e.target.classList.contains('howto')) { PREFS.howto = e.target.open; savePrefs(); } }, true);
document.getElementById('bSheet').onclick = () => setSheet(!SHEET.open);
document.getElementById('bNew').onclick = () => { confirmReplace(); C = blankFor(C.cls); tab = 'start'; render(); };
document.getElementById('bTpl').onclick = () => { tab = 'start'; render(); document.querySelector('[data-act="tpl"]')?.focus(); };
function printSheet() { if (!SHEET.open) setSheet(true); setTimeout(() => { try { window.print(); } catch (e) { } }, 50); }
document.getElementById('bPrint').onclick = printSheet;
addEventListener('beforeprint', () => { if (!SHEET.open) setSheet(true); }); // Ctrl+P prints the sheet too
function exportText() { return JSON.stringify(Object.assign({ exported: new Date().toISOString(), builder: 'MF1 Character Builder ' + BUILDER_VERSION, computed: { hp_raw: R.hp.raw, hp_house_rule: R.hp.house, ac: R.ac.total, touch: R.touch.total, flat_footed: R.ff.total, init: R.init.total, fort: R.save.fort.total, ref: R.save.ref.total, will: R.save.will.total, cmb: R.cmb.total, cmd: R.cmd.total } }, C), null, 2); }
document.getElementById('bUndo').onclick = () => { if (PREV) { C = fromSaved(JSON.parse(PREV)); PREV = null; document.getElementById('bUndo').hidden = true; render(); } };
document.getElementById('bCopy').onclick = async () => { const t = exportText(); try { await navigator.clipboard.writeText(t); showRule('<h3>Copied</h3><p>The character JSON is on your clipboard. Paste it into a .json file to keep it.</p>'); } catch (e) { showRule('<h3>Character JSON</h3><p class="small">Copy this text into a .json file.</p><textarea style="height:60vh">' + esc(t) + '</textarea>'); } };
document.getElementById('bSave').onclick = () => saveChar();
document.getElementById('bOpen').onclick = () => openPanel(true);
/** A chosen or dropped file: a character save, a class guide JSON, a Roll20 export, a homebrew pack or a theme file. */
function importFile(f) {
  const rd = new FileReader();
  rd.onload = () => {
    if (frusTakeFile(rd.result, f.name)) return;  // a player's frustration notes (91-frustrations.js)
    try {
      const j = JSON.parse(rd.result);
      if (j.guide && Array.isArray(j.builds)) { const n = addGuide(j, true); tab = 'start'; render(); showRule(`<h3>Guide added</h3><p>${esc(j.title)} v${esc(j.version)}: ${n} sample build(s) are now on the Start tab. It stays in this browser until you clear site data.</p>`); return; }
      if (r20TakeExport(j, f.name)) return;  // a Roll20 (VTTES) export: base for the Roll20 file
      if (hbTakePack(j, f.name)) return;  // a homebrew pack (56-homebrew-packs.js)
      if (thTakeFile(j, f.name)) return;  // a theme file (80-theme.js)
      if (j.schema !== 'pf1-builder/1') throw new Error('Not a builder save file or class guide JSON');
      openCharJson(j, f.name);
    } catch (err) { showRule('<h3>Could not load</h3><p>' + esc(err.message) + '</p>'); }
  };
  rd.readAsText(f);
}
document.addEventListener('change', e => { if (e.target.dataset && e.target.dataset.actFile === 'open') { const f = e.target.files[0]; if (f) importFile(f); e.target.value = ''; } });
/* Class guide JSONs can be imported at runtime (Import JSON), so a guide that gains new sample builds
   (for example level-20 builds) loads without rebuilding this page. A guide with the same file name
   replaces the bundled copy. */
const GUIDE_STORE = 'pf1-builder-guides';
function addGuide(j, persist) {
  const cl = (j.classes || []).filter(c => D.classes[c]); if (!cl.length) throw new Error('This guide is for ' + (j.classes || []).join(', ') + '; the builder supports ' + CLASSES.join(', ') + '.');
  const k = D.guide_list.findIndex(g => g.guide === j.guide); if (k >= 0) D.guide_list[k] = j; else D.guide_list.push(j);
  for (const c of cl) { const list = D.guides[c] = D.guides[c] || []; const i = list.findIndex(g => g.guide === j.guide); if (i >= 0) list[i] = j; else list.push(j); }
  USED = '';
  if (persist) { try { const st = JSON.parse(localStorage.getItem(GUIDE_STORE) || '{}'); st[j.guide] = j; localStorage.setItem(GUIDE_STORE, JSON.stringify(st)); } catch (e) { } }
  return j.builds.length;
}
try { for (const j of Object.values(JSON.parse(localStorage.getItem(GUIDE_STORE) || '{}'))) addGuide(j, false); } catch (e) { }
