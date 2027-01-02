/* ---------- events ---------- */
document.addEventListener('click', e => {
  const t = e.target.closest('[data-rtrait],[data-cfeat],[data-item],[data-copt],[data-focus],[data-tab],[data-act],[data-del],[data-feat],[data-spell],[data-trait],[data-arch],[data-rule],[data-rb],[data-rbt],[data-bd],[data-close-rule],[data-box],[data-rl-save]');
  if (!t) return;
  if (t.dataset.focus) { e.preventDefault(); const el = document.querySelector(t.dataset.focus) || gearReveal(t.dataset.focus) || featReveal(t.dataset.focus); if (el) { reveal(el).scrollIntoView({ block: 'center' }); el.focus(); } return; }
  if (t.dataset.tab) { e.preventDefault(); if (PREFS.mode === 'play') setMode('build'); uncoverTabs(); tab = t.dataset.tab; location.hash = tab; render(); window.scrollTo(0, 0); return; }
  if (t.hasAttribute('data-close-rule')) { document.getElementById('rule').classList.remove('on'); return; }
  if (t.dataset.rtrait) { const [race, n] = t.dataset.rtrait.split('|'); const r = raceTraitsOf(race).find(x => x.n === n); return showRule(r ? `<h3>${esc(r.n)} <span class="small mut">${esc(race)} ${r.kind} racial trait</span></h3>${r.repl ? `<p class="small"><b>Replaces:</b> ${esc(r.repl.join(', '))}</p>` : ''}<pre>${esc(r.text)}</pre>` : 'Not in reference files.'); }
  if (t.dataset.item) return showRule(itemHtml(t.dataset.item, t.dataset.mode));
  if (t.dataset.cfeat) { const [c, n] = t.dataset.cfeat.split('|'); return showRule(`<h3>${esc(n)}</h3><div class="small mut">${esc(c)}</div>${ruleText(featureText(c, n))}`); }
  if (t.dataset.copt) { const [g, n] = t.dataset.copt.split('|'); return showRule(ruleHtml((COPT.get(g) || []).find(r => r.n === n))); }
  if (t.dataset.feat) return showRule(featRuleHtml(t.dataset.feat));
  if (t.dataset.spell) return showRule(ruleHtml(spellNamed(t.dataset.spell), 'spell'));
  if (t.dataset.trait) return showRule(ruleHtml(TRAIT.get(lc(t.dataset.trait)), 'trait'));
  if (t.dataset.arch) return showRule(ruleHtml(ARCH.get(lc(t.dataset.arch)), 'archetype'));
  if (t.dataset.rule) { const r = D.rules[t.dataset.rule]; return showRule(r ? `<h3>${esc(r.n)}</h3><div class="small mut">${esc([].concat(r.cite || []).flat().join(' '))}</div>${/FAQ/.test(r.t.slice(0, 200)) ? `<div class="faqbox"><pre>${esc(r.t)}</pre></div>` : `<pre>${esc(r.t)}</pre>`}${url(r) ? `<p><a href="${esc(url(r))}" target="_blank">Archives of Nethys ↗</a></p>` : ''}` : 'Not in reference files.'); }
  if (t.dataset.rb) { const r = D.race_builder.find(x => x.n === t.dataset.rb); return showRule(r ? `<h3>${esc(r.n)}</h3><pre>${esc(r.text)}</pre>${url(r) ? `<p><a href="${esc(url(r))}" target="_blank">Archives of Nethys ↗</a></p>` : ''}` : 'Not in reference files.'); }
  if (t.dataset.rbt) { const r = RB.traits.get(lc(t.dataset.rbt)); return showRule(r ? `<h3>${esc(r.n)} <span class="small mut">${r.rp} RP · ${r.tier} ${esc(r.cat)}</span></h3>${r.gambit ? `<p>${tagPills(r)} ${r.pre ? esc(cap(rbTraitPre(r))) + '.' : 'Gambit house rules.'}</p>` : ''}<pre>${esc(r.text)}</pre>${r.gambit ? '' : `<p><a href="${esc(url({ u: r.u, n: r.grp }))}" target="_blank">Archives of Nethys ↗</a></p>`}` : 'Not in reference files.'); }
  if (t.dataset.bd) { const h = bdOf(t); if (h) { tipHide(); showRule(h); } return; }
  if (t.dataset.box) { const k = t.dataset.box, i = +t.dataset.i; const u = +(C.used[k] || 0); C.used[k] = i < u ? i : i + 1; render(); return; }
  if (t.dataset.rlSave) { const id = t.dataset.rlSave; const lab = document.querySelector(`[data-rl-label="${CSS.escape(id)}"]`).value; const txt = document.querySelector(`[data-rl-text="${CSS.escape(id)}"]`).value || t.dataset.title; C.rulings.push({ label: lab === 'GM RULING' ? `GM RULING (${today()})` : lab, text: t.dataset.title + ': ' + txt, date: today(), item: id }); render(); return; }
  if (t.dataset.del) { const arr = get(t.dataset.del); if (Array.isArray(arr)) arr.splice(+t.dataset.i, 1); render(); return; }
  const a = t.dataset.act;
  if (a === 'new') newCharacter(t.dataset.cls || C.cls);
  else if (a === 'favMain') C.favored = '';
  else if (a === 'tacOwn' || a === 'tacAuto') tacticsAct(a, t.dataset.k);
  else if (a === 'fcb') toggleFcb(t.dataset.k);
  else if (a === 'tpl') { confirmReplace(); C = keepStory(keepGestalt(keepHouseRules(loadTemplate(t.dataset.cls || C.cls, +(t.dataset.g || 0), +(t.dataset.i || 0)), C), C), C); eitrRefit(); }
  else if (a === 'path') { const g = fullGuide(D.guide_list[+t.dataset.g]); confirmReplace(); C = keepStory(keepGestalt(fromBuildPath(g, g.build_paths[+t.dataset.i]), C), C); eitrRefit(); }
  else if (a === 'packAdd' || a === 'packFirst') packAct(a, +t.dataset.i);
  else if (a === 'classBuild') return classBuildAct(t);
  else if (a === 'gestaltBuild') return gestaltAct(t);
  else if (a === 'gestaltAll') gestaltAct(t);
  else if (a === 'ready') return loadReady(readyBuild(t.dataset.n));
  else if (a === 'rank') return rankAct(t);
  else if (a === 'style' || a === 'styleAll' || a === 'styleBuild') return playStyleAct(a, t);
  else if (a === 'eitrRefit') { confirmReplace(); const m = eitrRefitText(eitrRefit()); render(); return showRule(`<h3>Feats adjusted</h3><p>${esc(m || 'Nothing to change.')}</p><p class="small">Undo replace (top bar) brings the old feats back.</p>`); }
  else if (a === 'cls') { if (t.dataset.cls === C.cls) return playStyleAct('styleAll', t); setStyleClass(true); confirmReplace(); switchClass(t.dataset.cls); }
  else if (a === 'tplAll') TPL_ALL = t.checked;
  else if (a === 'techPrices') repriceGuns();
  else if (a === 'clrDom') { C.domains = (C.domains || []).slice(); C.domains[+t.dataset.i] = ''; }
  else if (a === 'clrBless') { C.blessings = (C.blessings || []).slice(); C.blessings[+t.dataset.i] = ''; }
  else if (a === 'clrBloodline') { C.bloodline = ''; C.wildblooded = ''; }
  else if (a === 'addRatedSpell') { const sl = t.dataset.s; const bk = t.dataset.bk || spellBookKey(); const o = C[bk] = C[bk] || {}; fillSlot(o[sl] = o[sl] || [], t.dataset.n); }
  else if (a === 'useRace') { const same = C.race.std === t.dataset.n, now = { mode: 'standard', std: t.dataset.n, name: t.dataset.n, stdChoice: keyAbil(C.cls) }; if (same) Object.assign(C.race, now, { picks: {} }); else changeStdRace(now); }
  else if (a === 'racePointsOn') enableRacePoints();
  else if (a === 'racePointsOff') { C.race.points.on = false; if (!pointsChanged()) C.race.points = null; }
  else if (a === 'ownDrop') { if (!C.race.points.drop.includes(t.dataset.n)) C.race.points.drop.push(t.dataset.n); }
  else if (a === 'ownBack') C.race.points.drop = C.race.points.drop.filter(n => n !== t.dataset.n);
  else if (a === 'putFeat') { C.feats[t.dataset.k] = t.dataset.n; FB.slot = null; if (t.dataset.fb) FB.refocus = true; }
  else if (a === 'daySpellOff') C.daySpell = '';
  else if (a === 'clearTab') { const k = t.dataset.t; if (!clearTab(k)) return; render(); showRule(`<h3>Cleared the ${esc(tabName(k))} tab</h3><p>Removed: ${esc(TAB_CLEAR[k].what)}. Everything on the other tabs is unchanged.</p><p class="small">Changed your mind? Press <b>Undo replace</b> in the top bar.</p>`); return; }
  else if (a === 'clrFeat') { if (!clearFeatSlot(t.dataset.k)) return; } // stays put, so several slots can be cleared in a row
  else if (a === 'printSheet') { printSheet(); return; }
  else if (a === 'sheetBar') { toggleSheetBar(); return; }
  else if (a === 'featWeapon') setFeatWeapon(t.dataset.p, t.dataset.w);
  else if (a === 'flOpen') FL.open = FL.open === t.dataset.k ? null : t.dataset.k; // 71-feat-list.js
  else if (a === 'eitrFree') { PREFS.eitrFree = !PREFS.eitrFree; savePrefs(); }
  else if (a === 'fbSlot') { FB.slot = t.dataset.k; FB.refocus = true; }
  else if (a === 'fbMode') { FB.mode = t.dataset.m; FB.shown = 30; FB.hi = 0; FB.refocus = true; }
  else if (a === 'fbMore') { FB.shown += 30; const el = document.getElementById('fbList'); if (el) el.innerHTML = fbRows(); return; }
  else if (a === 'useTrait' || a === 'takeTrait') { takeTrait(t.dataset.n); if (t.closest('#traitBrowser')) TB.refocus = true; }
  else if (a === 'tbCat') { TB.cat = t.dataset.c; TB.shown = 30; TB.hi = 0; TB.refocus = true; }
  else if (a === 'tbMore') { TB.shown += 30; const el = document.getElementById('tbList'); if (el) el.innerHTML = tbRows(); return; }
  else if (a === 'addItem') { const n = startTier(t.dataset.n) || t.dataset.n, it = findItem(n); C.gear.push({ item: n, market: it && it.gp != null ? priceOf(it) : 0, how: 'bought', effects: gearEffectGuess(n, ''), note: it && it.gp == null ? 'Price depends on the bonus: set it here' : '' }); }
  else if (a === 'addBonusFeat') { C.bonusFeats.push({ n: '', lvl: 1, why: '' }); FB.slot = 'b' + (C.bonusFeats.length - 1); }
  else if (a === 'buyFeat') { buyFeat(); FB.refocus = true; }
  else if (a === 'addSkill') { const v = document.getElementById('addSkill').value.trim(); if (v && !C.skillList.includes(v)) C.skillList.push(v); }
  else if (a === 'raceAlt') { const L = C.race.alts = C.race.alts || []; const i = L.findIndex(x => x.n === t.dataset.n); if (i >= 0) L.splice(i, 1); else { const r = altRec(C.race.std, t.dataset.n); L.push({ n: t.dataset.n, effect: altEffect(r) }); if (pointsOn()) C.race.points.drop = C.race.points.drop.filter(n => !altReplaces(t.dataset.n).some(x => lc(x) === lc(n))); } } // a swap needs the traits it takes the place of
  else if (a === 'addGear') { addGearRow(); render(); const q = document.querySelector('.invedit [list]'); if (q) { q.scrollIntoView({ block: 'center' }); q.focus({ preventScroll: true }); } return; }
  else if (a === 'addAttack') C.attacks.push({ weapon: '', ...rowAbils(), enh: '' });
  else if (a === 'addBonus') C.bonuses.push({ source: '', amount: 1, target: t.dataset.target || 'AC', type: 'untyped', desc: '', effect: '' });
  else if (a === 'addRuling') C.rulings.push({ label: 'ASK YOUR GM', text: '', date: today() });
  else if (a === 'rest') { for (const k of Object.keys(C.used)) if (k !== 'round' && k !== 'performing') delete C.used[k]; heroNewDay(); }
  else if (a === 'round+') { heroNextRound(); C.used.round = (C.used.round || 1) + 1; if (C.used.performing && R.perf) C.used.perf = Math.min(R.perf.total, (+C.used.perf || 0) + 1); }
  else if (a === 'round-') C.used.round = Math.max(1, (C.used.round || 1) - 1);
  else if (a === 'round0') { C.used.round = 1; heroEndFight(); }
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
    if (/^gear\.\d+\.item$/.test(p)) { renameGear(get(p.replace(/\.item$/, '')), v); render(); return; } // 70-gear-list.js
    if (p === 'level') { v = +v; if (wealthIsUsual(C.cls, C.level)) C.wealth = usualWealth(C.cls, v); } // a budget nobody changed follows the level
    if (p === 'opt.abp' && wealthIsUsual(C.cls, C.level)) { set(p, v); C.wealth = usualWealth(C.cls, C.level); } // the same with automatic bonus progression, which halves it
    if (/^pointBuy\./.test(p)) v = +v;
    if (/^skills\./.test(p) && v !== '') v = wholeRanks(v);
    if (p === 'cls') { confirmReplace(); switchClass(v); render(); return; }
    if (p === 'guide') v = +v;
    if (p === 'cls2') { const old = C.cls2; C.classLevels2 = (C.classLevels2 || []).map(x => x === old || !x ? v : x); dropStaleArchetypes(); }
    set(p, v);
    if (p === 'gestalt' && !v) dropStaleArchetypes();
    if (p === 'gambit') repriceGuns(); // R0002: guns cost a tenth
    if (/^featFx\./.test(p) && v === '') delete C.featFx[p.slice(7)];
    if (/^featDesc\./.test(p) && v === '') delete C.featDesc[p.slice(9)];
    if (/^race\.(points\.)?traits\.\d+\.param$/.test(p)) { const tr = get(p.replace(/\.param$/, '')); if (tr.n === 'Skill Bonus') tr.effect = `skill:${v} racial +2`; }
    if (p === 'level') { for (let l = 1; l <= C.level; l++) if (!C.fcb[l]) C.fcb[l] = 'hp'; ensureLevels(); }
    if (p === 'race.std') { changeStdRace(); const s = RACE.get(lc(v)); if (s && s.choice) C.race.stdChoice = raceChoice(s); else if (!ABIL.includes(C.race.stdChoice)) C.race.stdChoice = keyAbil(C.cls); } // alternate traits belong to the race
    if (/^race\.(points\.)?abilQ$/.test(p)) { raceForm().abilPick = { q: v, grp: 'P', s: [] }; syncAbilMods(); }
    if (/^race\.(points\.)?abilPick\./.test(p)) syncAbilMods();
    render();
  }
});
document.addEventListener('change', e => { if (e.target.dataset && e.target.dataset.wfeat && e.target.value.trim()) { setFeatWeapon(e.target.dataset.wfeat, e.target.value); render(); } }); // weapon for Weapon Focus and the like (Feats tab)
document.addEventListener('change', e => { const d = e.target.dataset; if (d && d.fpick) { setFeatPick(d.fpick, +d.i, e.target.value); render(); } }); // what a feat asks the player to choose (34-feat-rules.js)
document.addEventListener('change', e => { const d = e.target.dataset; if (d && d.gtier && e.target.value) { setGearTier(+d.gtier, e.target.value); render(); } }); // the tier of an item (68-item-tiers-view.js)
document.addEventListener('change', e => { const d = e.target.dataset; if (d && d.gopt) { chooseGearOption(+d.gopt, e.target.value); render(); } }); // the choice of a magic item (36-gear-options.js)
document.addEventListener('change', e => { const d = e.target.dataset; if (d && d.hskill) { pickItemSkill(+d.hskill, e.target.value); render(); } }); // the skills of a headband (36-gear-skills.js)
document.addEventListener('change', e => { const d = e.target.dataset; if (d && d.topt) { chooseTraitOption(+d.topt, e.target.value); render(); } }); // the benefit of a trait that offers several (73-trait-options.js)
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
document.addEventListener('input', e => { if (e.target.id === 'tplq') filterTpl(e.target.value); else if (e.target.id === 'styleq') styleSearch(e.target.value); else if (e.target.id === 'raltq') filterRows('#raltTable', e.target.value); else if (e.target.id === 'fcbq') filterRows('#fcbTable', e.target.value); });
// keyboard: "/" jumps to the filter or first search box; "[" and "]" go to the previous and next step; S opens and closes the sheet
document.addEventListener('keydown', e => {
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === '[' || e.key === ']') { const T = TABS_NOW(); const i = T.findIndex(x => x[0] === tab); const n = T[i + (e.key === ']' ? 1 : -1)]; if (n) { tab = n[0]; location.hash = tab; render(); window.scrollTo(0, 0); } return; }
  if (e.key === 's' || e.key === 'S') { setSheet(!SHEET.open); return; }
  if (e.key !== '/') return;
  const el = document.getElementById('tplq') || document.querySelector('[data-picker]'); if (el) { e.preventDefault(); reveal(el).focus(); }
});
document.addEventListener('toggle', e => { if (e.target.classList && e.target.classList.contains('howto')) { PREFS.howto = e.target.open; savePrefs(); } }, true);
document.getElementById('bSheet').onclick = () => setSheet(!SHEET.open);
document.getElementById('bNew').onclick = () => { newCharacter(C.cls); render(); };
document.getElementById('bTpl').onclick = () => { tab = 'start'; render(); reveal(document.querySelector('#classBuilds [data-act="tpl"]') || document.getElementById('tplq'))?.focus(); };
function printSheet() { if (!SHEET.open) setSheet(true); setTimeout(() => { try { window.print(); } catch (e) { } }, 50); }
document.getElementById('bPrint').onclick = printSheet;
addEventListener('beforeprint', () => { if (!SHEET.open) setSheet(true); }); // Ctrl+P prints the sheet too
function exportText() { return JSON.stringify(Object.assign({ exported: new Date().toISOString(), builder: 'MF1 Character Builder ' + BUILDER_VERSION, computed: { hp: R.hp.main, hp_raw: R.hp.raw, hp_house_rule: R.hp.house, ac: R.ac.total, touch: R.touch.total, flat_footed: R.ff.total, init: R.init.total, fort: R.save.fort.total, ref: R.save.ref.total, will: R.save.will.total, cmb: R.cmb.total, cmd: R.cmd.total } }, C, { gear: C.gear.map(g => Object.assign({}, g, { worn: gearWorn(g) })) }), null, 2); }
document.getElementById('bUndo').onclick = () => { if (PREV) { C = fromSaved(JSON.parse(PREV)); PREV = null; document.getElementById('bUndo').hidden = true; render(); } };
document.getElementById('bCopy').onclick = async () => { const t = exportText(); try { await navigator.clipboard.writeText(t); showRule('<h3>Copied</h3><p>The character JSON is on your clipboard. Paste it into a .json file to keep it. It is too long for a Discord message: <a href="#" data-share="open">Share</a> has a short code.</p>'); } catch (e) { showRule('<h3>Character JSON</h3><p class="small">Copy this text into a .json file.</p><textarea style="height:60vh">' + esc(t) + '</textarea>'); } };
document.getElementById('bSave').onclick = () => saveChar();
document.getElementById('bOpen').onclick = () => openPanel(true);
/** A chosen or dropped file: a character save, a class guide JSON, a Roll20 export, a homebrew pack or a theme file. */
function importFile(f) {
  const rd = new FileReader(); rd.onload = () => importText(rd.result, f.name); rd.readAsText(f);
}
/** The same for its text; also for a text pasted on the Open panel (85-share.js). */
function importText(text, name) {
  if (frusTakeFile(text, name)) return;  // a player's frustration notes (91-frustrations.js)
  try {
    const code = /^\s*[{[]/.test(text) ? null : shareFind(text); if (code) { if (code.missing) throw new Error(`Part ${code.missing.join(' and ')} of ${code.of} of this short code is missing.`); return shareOpen(code); }
    const j = JSON.parse(text);
    if (j.guide && Array.isArray(j.builds)) { const n = addGuide(j, true); tab = 'start'; render(); showRule(`<h3>Guide added</h3><p>${esc(j.title)} v${esc(j.version)}: ${n} sample build(s) are now on the Start tab. It stays in this browser until you clear site data.</p>`); return; }
    if (r20TakeExport(j, name)) return;  // a Roll20 (VTTES) export: base for the Roll20 file
    if (hbTakePack(j, name)) return;  // a homebrew pack (56-homebrew-packs.js)
    if (powTakeFile(j)) return;  // powers of one or more characters (74-custom-powers-view.js)
    if (thTakeFile(j, name)) return;  // a theme file (80-theme.js)
    if (j.schema !== 'pf1-builder/1') throw new Error('Not a builder save file or class guide JSON');
    openCharJson(j, name);
  } catch (err) { showRule('<h3>Could not load</h3><p>' + esc(err.message) + '</p>'); }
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
  if (persist) { try { const st = JSON.parse(localStorage.getItem(GUIDE_STORE) || '{}'); st[j.guide] = j; putLocal(GUIDE_STORE, JSON.stringify(st)); } catch (e) { } }
  return j.builds.length;
}
try { for (const j of Object.values(JSON.parse(localStorage.getItem(GUIDE_STORE) || '{}'))) addGuide(j, false); } catch (e) { }
