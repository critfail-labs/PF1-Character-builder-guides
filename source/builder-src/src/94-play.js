/* ---------- Play mode and dice roller ----------
   The header switch "Build | Play" (P key) changes what the page is for. Build mode is the step-by-step builder. Play mode
   hides the build tabs and shows one Play screen for the table:
   - Hit points: current, temporary and nonlethal, with Damage and Heal buttons (an amount box), kept in C.play.
   - Conditions and attack options (Power Attack, charging, haste...): tick them and every number on this screen follows
     (38-table-effects.js), and so does the sheet; the save and the exports keep the character's own numbers. Buffs: 94-buffs.js.
   - Rolls: one click rolls initiative, a save, CMB, an attack (every iterative, with damage) or any skill.
   - Dice roller: type dice ("2d6+3", "1d20+5 + 1d6") or click a die; the last rolls stay in the log.
   - Per-day uses and spell slots: the same boxes as the character sheet (C.used, data-box), with New day.
   - Round counter.
   The Build/Play choice is kept per browser (PREFS.mode); hit points and conditions are saved with the character. */
const PLAY = { log: [], amt: 5, skill: '', expr: '', stale: false }; // stale: a roll changed the character, so the screen has to be drawn again
/** The character's play values, with what an older save lacks filled in; always the same object, so it can be held and changed. */
function playState() {
  const P = C.play = C.play || {}; for (const [k, v] of Object.entries({ hp: null, temp: 0, nonlethal: 0, cond: [], opts: [], neg: 1, buffs: [], quick: [] })) if (P[k] === undefined) P[k] = v; // buffs, quick: 94-buffs.js
  return P;
}
const hpMax = R => R.hp.main;
/** Current hit points with the numbers at the table (T). C.play.hp is kept against the character's own maximum, so what a buff
    adds to the maximum is there at once and gone when it ends (Core Rulebook: a Constitution increase, negative levels). */
const hpShift = T => hpMax(T) - hpMax(R), hpNow = T => { const { hp } = playState(); return hp == null ? hpMax(T) : hp + hpShift(T); };
/** Switches an attack option or class ability; one that rules it out goes off. */
function tableOption(n, on) {
  const P = playState(), not = (optionRec(n) || {}).not;
  P.opts = on ? [...new Set([...P.opts.filter(x => x !== not && (optionRec(x) || {}).not !== n), n])] : P.opts.filter(x => x !== n);
}

/* ----- dice ----- */
// "2d6+3", "1d20 + 5 - 1d4", "d8": [{ total, parts: [{ dice:'2d6', rolls:[..] } | { n }], nat20, nat1 }] or null
function rollExpr(expr) {
  const s = String(expr || '').replace(/\s+/g, '').toLowerCase(); if (!s || !/^[-+]?(\d*d\d+|\d+)([-+](\d*d\d+|\d+))*$/.test(s)) return null;
  const parts = []; let total = 0, nat20 = false, nat1 = false;
  for (const m of s.matchAll(/([-+]?)(\d*)d(\d+)|([-+]?)(\d+)/g)) {
    if (m[3]) { const n = Math.min(100, +(m[2] || 1)), d = Math.min(1000, +m[3]); const sign = m[1] === '-' ? -1 : 1; const rolls = [];
      for (let i = 0; i < n; i++) { const r = 1 + Math.floor(crypto.getRandomValues(new Uint32Array(1))[0] / 4294967296 * d); rolls.push(r); total += sign * r; if (d === 20 && n === 1) { nat20 = r === 20; nat1 = r === 1; } }
      parts.push({ dice: (sign < 0 ? '-' : '') + n + 'd' + d, rolls }); }
    else if (m[5]) { const v = (m[4] === '-' ? -1 : 1) * +m[5]; total += v; parts.push({ n: v }); }
  }
  return { total, parts, nat20, nat1 };
}
function logRoll(label, expr, extra) {
  const r = rollExpr(expr); if (!r) { PLAY.log.unshift({ label, bad: `Can't read "${expr}". Try 2d6+3.` }); return null; }
  const e = Object.assign({ label, expr, at: Date.now() }, r, extra || {}); e.sent = !!e.quiet || lkRolls(); if (heroOnRoll(e)) PLAY.stale = true; // a hero point's bonus lands on it (57-hero-points.js)
  if (e.sent && !e.quiet) lkSendRoll(e); // sent: Roll20 rolls it with its own dice (89-roll20-link.js); quiet: the sheet sends it itself (89-sheet-chat.js)
  PLAY.log.unshift(e); PLAY.log.length = Math.min(PLAY.log.length, 30); return e;
}
const rollDetail = r => r.parts.map(p => p.dice ? `${p.dice} [${p.rolls.join(', ')}]` : sgn(p.n) + (p.src ? ` ${p.src}` : '')).join(' ');
function rollLogHtml() {
  return PLAY.log.length ? PLAY.log.map((r, i) => r.sent ? `<div class="roll"><b>${esc(r.label)}</b> <span class="small mut">rolled in Roll20's chat</span></div>` : r.bad ? `<div class="roll bad">${esc(r.bad)}</div>` : r.note ? `<div class="roll note"><b>${esc(r.label)}</b><div class="small">${esc(r.note)}</div></div>` : `<div class="roll ${r.gone ? 'gone' : ''} ${r.nat20 ? 'nat20' : r.nat1 ? 'nat1' : ''}"><b class="rt">${r.total}</b> <span>${esc(r.label)}</span>${r.nat20 ? ' <span class="pill p-check">NATURAL 20</span>' : r.nat1 ? ' <span class="pill p-ask">NATURAL 1</span>' : ''}${r.jump ? ` · <b>${jumpFeet(r.jump, r.total)} ft.</b>` : ''}${r.dmg ? ` · damage <b>${r.dmg.total}</b> <span class="small mut">${esc(rollDetail(r.dmg))}</span>` : ''}<div class="small mut">${esc(rollDetail(r))}${r.crit ? ' · crit ' + esc(r.crit) : ''}${heroRollButtons(r, i)}</div>${(r.tags || []).map(t => `<span class="pill p-house">${esc(t)}</span>`).join(' ')}</div>`).join('') : '<p class="small mut">Rolls show here, newest first.</p>';
}

/* ----- the Play screen ----- */
let PLAY_R = null; // the numbers the Play screen shows and rolls: R with the ticked conditions and options
VIEWS.play = R0 => {
  const P = playState(), R = PLAY_R = tableCalc(R0); const max = hpMax(R), cur = hpNow(R);
  const pct = Math.max(0, Math.min(100, Math.round(cur / Math.max(1, max) * 100)));
  const rb = (label, mod, extra = '') => `<button class="btn" data-pl="roll" data-x="1d20${mod >= 0 ? '+' : ''}${mod}" data-l="${esc(label)}" ${extra}>${esc(label)} <b>${sgn(mod)}</b></button>`;
  let h = `<div class="play"><div class="card plhp"><h2 class="plnote">${esc(C.name)} <span class="small mut">${esc(classSummary())}</span></h2>
    <div class="hpbar"><div style="width:${pct}%" class="${pct <= 25 ? 'low' : pct <= 50 ? 'mid' : ''}"></div></div>
    <div class="row play-hp"><span class="hpnum"><b>${cur}</b> / ${max} HP</span>${P.temp ? `<span>+${P.temp} temporary</span>` : ''}${P.nonlethal ? `<span>${P.nonlethal} nonlethal</span>` : ''}${cur <= 0 ? `<span class="pill p-ask">${R.abil.Con.none ? 'DESTROYED' : cur <= -R.abil.Con.total ? 'DEAD' : cur === 0 ? 'DISABLED' : P.stable ? 'STABLE' : 'DYING'}</span>` : ''}</div>
    <div class="row"><input type="number" id="plAmt" value="${PLAY.amt}" min="0" style="width:5em" aria-label="Amount"><button class="btn pri" data-pl="dmg">Damage</button><button class="btn" data-pl="heal">Heal</button><button class="btn" data-pl="temp" title="Add temporary hit points"><span class="plnote">Add temporary</span></button><button class="btn" data-pl="nl">Nonlethal</button><button class="btn" data-pl="full">Full HP</button></div>
    <p class="small mut"><span class="plnote">Damage takes temporary hit points first. </span>AC <b>${R.ac.total}</b> · touch ${R.touch.total} · flat-footed ${R.ff.total} · CMD ${R.cmd.total}</p></div>`;
  h += `<div class="plcol plmain"><div class="card"><h2 class="plnote">Buffs and conditions</h2>${buffCard('play')}</div>`; // 94-buffs.js
  h += `<div class="card"><h2 class="plnote">Rolls</h2><div class="row">${rb('Initiative', R.init.total)}${rb('Fortitude', R.save.fort.total)}${rb('Reflex', R.save.ref.total)}${rb('Will', R.save.will.total)}${rb('CMB', R.cmb.total)}</div>`;
  for (const [i, a] of (R.attacks || []).entries()) if (a.label) h += `<div class="row"><b>${esc(a.label)}</b> ${a.its.map((v, j) => `<button class="btn" data-pl="atk" data-i="${i}" data-j="${j}">${j ? 'Iterative ' + (j + 1) : 'Attack'} <b>${sgn(v)}</b></button>`).join('')}<button class="btn" data-pl="fullatk" data-i="${i}">Full attack</button><span class="small mut">${esc(a.dmg)} · ${esc(a.crit || '')}</span></div>`;
  const held = optionsHeld(), box1 = o => `<label class="cond ${P.opts.includes(o.n) ? 'on' : ''}" title="${esc(o.t)}"><input type="checkbox" data-pl="opt" data-n="${esc(o.n)}" ${P.opts.includes(o.n) ? 'checked' : ''}> ${esc(o.n)}</label>`;
  for (const [label, list] of [['Attack options', held.filter(o => !o.cls)], ['Class abilities', held.filter(o => o.cls)]]) if (list.length) h += `<div class="small mut">${label}</div><div class="conds" role="group" aria-label="${label}">${list.map(box1).join('')}</div>`;
  const sk = allSkillNames().filter(n => R.skill[n] && (R.skill[n].r > 0 || !/^(Craft|Perform|Profession|Knowledge)/.test(n)));
  h += `<div class="row"><select id="plSkill" aria-label="Skill">${sk.map(n => `<option value="${esc(n)}" ${n === PLAY.skill ? 'selected' : ''}>${esc(n)} ${sgn(R.skill[n].total)}</option>`).join('')}</select><button class="btn" data-pl="skill">Roll skill</button></div></div>`;
  h += heroCard(R); // hero points and the soul kind (74-soul-view.js)
  h += ritualCard(); // ritual paths and soul jars (74-soul-rituals-view.js)
  h += '</div><div class="plcol plstate">'; // columns count inside Roll20 only (body.embedded in template.html)
  h += `<div class="card pldice"><h2 class="plnote">Dice</h2><div class="row">${[4, 6, 8, 10, 12, 20, 100].map(d => `<button class="btn" data-pl="roll" data-x="1d${d}" data-l="d${d}">d${d}</button>`).join('')}</div>
    <div class="row"><input id="plExpr" placeholder="e.g. 2d6+3 or 1d20+7" value="${esc(PLAY.expr)}" style="width:14em"><button class="btn pri" data-pl="expr">Roll</button><button class="btn" data-pl="clearlog">Clear</button></div>
    <div id="plLog">${rollLogHtml()}</div></div>`;
  h += `<div class="card"><h2>Conditions</h2><div class="conds">${CONDITIONS.map(([n, t]) => `<label class="cond ${P.cond.includes(n) ? 'on' : ''}" title="${esc(t)}"><input type="checkbox" data-pl="cond" data-n="${esc(n)}" ${P.cond.includes(n) ? 'checked' : ''}> ${esc(n)}</label>`).join('')}</div>
    ${P.cond.length ? `<ul class="small plnote">${P.cond.map(n => `<li><b>${esc(n)}:</b> ${esc((condRec(n))[1])}</li>`).join('')}</ul>${P.cond.includes('Energy drained') ? `<p><label>Negative levels <input type="number" min="1" max="20" data-pl="neg" value="${Math.max(1, +P.neg || 1)}" style="width:4em"></label></p>` : ''}<p class="small mut plnote">Every number on this screen and on the sheet counts them. The save and the exports keep your own numbers.</p>` : ''}</div>`;
  const box = (key, n) => { const used = +(C.used[key] || 0); let s = ''; for (let i = 0; i < n; i++) s += `<span class="box ${i < used ? 'used' : ''}" data-box="${key}" data-i="${i}"></span>`; return s; };
  let spells = '';
  for (const K of R.casterCalc || []) { const book = bookWithBonus(K); const i = K.ci.idx;
    spells += `<h3>${esc(K.ci.cls)} spells <span class="small mut">DC 10 + level ${sgn(R.mod[K.ca])} · concentration ${sgn(K.conc.total)}</span></h3>`;
    for (const s of Object.keys(K.spd).map(Number).sort((a, b) => a - b)) { const d = K.spd[s]; if (typeof d.total !== 'number' || s === 0) continue; const key = spellPool(K, s);
      if (isPrepared(K)) { const day = (book[s] || []).filter(isDaySpell); spells += `<div class="row small suses"><b>${nth(s)}</b>${slotsOf(K, s).map(x => slotUse(x, R, spellLink)).join('') || '—'}${day.length ? `<span class="mut">${day.map(spellLink).join(', ')}</span>` : ''}</div>`; continue; }
      spells += `<div class="row small"><b style="width:3em">${s}${ordSuffix(s)}</b>${box(key, d.total)}<span class="mut">${(book[s] || []).filter(Boolean).map(spellLink).join(', ') || '—'}</span></div>`; } }
  h += `</div><div class="plcol pluses"><div class="card"><h2>Abilities to use</h2>${playAbilities(R, spells)}<div class="row"><button class="btn" data-act="rest">New day (clear all boxes)</button><span class="small mut plnote">Click a box to use it, click again to give it back.</span></div>
    <div class="row"><button class="btn" data-act="round-">−</button><b>Round ${C.used.round || 1}</b><button class="btn" data-act="round+">Next round</button><button class="btn" data-act="round0">End combat</button></div></div></div></div>`;
  return h;
};

/* ----- mode switch ----- */
const playing = () => PREFS.mode === 'play';
function setMode(m) { PREFS.mode = m; savePrefs(); document.body.classList.toggle('playing', m === 'play'); paintModeSwitch(); uncoverTabs(); render(); window.scrollTo(0, 0); }
function paintModeSwitch() { const el = document.getElementById('modeSw'); if (el) el.innerHTML = ['build', 'play'].map(m => `<button data-playmode="${m}" class="${playing() === (m === 'play') ? 'on' : ''}" aria-pressed="${playing() === (m === 'play')}">${m === 'build' ? 'Build' : 'Play'}</button>`).join(''); paintEmbedViews(); }
function refreshLog() { if (PLAY.stale) { PLAY.stale = false; render(); return; } const el = document.getElementById('plLog'); if (el) el.innerHTML = rollLogHtml(); }

document.addEventListener('click', e => {
  const m = e.target.closest('[data-playmode]'); if (m) { setMode(m.dataset.playmode); return; }
  const b = e.target.closest('[data-pl]'); if (!b || b.tagName === 'INPUT') return; const a = b.dataset.pl; const P = playState();
  const T = PLAY_R; const amt = Math.max(0, +(document.getElementById('plAmt') || {}).value || 0); PLAY.amt = amt; const max = hpMax(T), cur = hpNow(T), shift = hpShift(T);
  if (a === 'roll') { logRoll(b.dataset.l, b.dataset.x); refreshLog(); return; }
  if (a === 'expr') { PLAY.expr = document.getElementById('plExpr').value; logRoll(PLAY.expr, PLAY.expr); refreshLog(); return; }
  if (a === 'clearlog') { PLAY.log = []; refreshLog(); return; }
  if (a === 'skill') { const n = document.getElementById('plSkill').value; PLAY.skill = n; const t = T.skill[n].total; logRoll(n, '1d20' + (t >= 0 ? '+' : '') + t); refreshLog(); return; }
  if (a === 'atk' || a === 'fullatk') { const at = T.attacks[+b.dataset.i]; const js = a === 'atk' ? [+b.dataset.j] : at.its.map((_, j) => j);
    for (const j of js) { const v = at.its[j]; const dmgExpr = String(at.dmg).replace(/\s+/g, '').replace(/^\?/, ''); const dmg = rollExpr(dmgExpr);
      logRoll(`${at.label}${js.length > 1 || j ? ' #' + (j + 1) : ''}`, '1d20' + (v >= 0 ? '+' : '') + v, { dmg, dmgExpr: dmg ? dmgExpr : '', crit: at.crit }); }
    PLAY.log.splice(0, js.length, ...PLAY.log.slice(0, js.length).reverse()); // rolled in order, shown with the first attack on top
    refreshLog(); return; }
  if (a === 'dmg') { let d = amt; const t = Math.min(P.temp, d); P.temp -= t; d -= t; P.hp = cur - d - shift; if (d) P.stable = false; }
  else if (a === 'heal') { P.hp = Math.min(max, cur + amt) - shift; if (P.hp + shift >= 0) P.stable = false; P.nonlethal = Math.max(0, P.nonlethal - amt); }
  else if (a === 'temp') P.temp += amt;
  else if (a === 'nl') P.nonlethal += amt;
  else if (a === 'full') { P.hp = null; P.temp = 0; P.nonlethal = 0; P.stable = false; }
  else return;
  if (P.hp === max - shift) P.hp = null; render();
});
document.addEventListener('change', e => { const b = e.target; if (b.dataset && b.dataset.pl === 'neg') { playState().neg = Math.max(1, Math.min(20, +b.value || 1)); render(); }
  if (b.dataset && b.dataset.pl === 'opt') { tableOption(b.dataset.n, b.checked); render(); }
  if (b.dataset && b.dataset.pl === 'cond') { const P = playState(); const n = b.dataset.n; P.cond = b.checked ? [...new Set([...P.cond, n])] : P.cond.filter(x => x !== n); render(); } });
document.addEventListener('keydown', e => {
  if (e.target.id === 'plExpr' && e.key === 'Enter') { e.preventDefault(); document.querySelector('[data-pl="expr"]').click(); return; }
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === 'p' || e.key === 'P') { e.preventDefault(); setMode(playing() ? 'build' : 'play'); }
});
document.body.classList.toggle('playing', playing()); paintModeSwitch();
