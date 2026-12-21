/* ---------- Play mode and dice roller ----------
   The header switch "Build | Play" (P key) changes what the page is for. Build mode is the step-by-step builder. Play mode
   hides the build tabs and shows one Play screen for the table:
   - Hit points: current, temporary and nonlethal, with Damage and Heal buttons (an amount box), kept in C.play.
   - Conditions: tick the ones on you; each shows what it does (a reminder; numbers are not changed).
   - Rolls: one click rolls initiative, a save, CMB, an attack (every iterative, with damage) or any skill.
   - Dice roller: type dice ("2d6+3", "1d20+5 + 1d6") or click a die; the last rolls stay in the log.
   - Per-day uses and spell slots: the same boxes as the character sheet (C.used, data-box), with New day.
   - Round counter.
   The Build/Play choice is kept per browser (PREFS.mode); hit points and conditions are saved with the character. */
const PLAY = { log: [], amt: 5, skill: '', expr: '' };
const CONDITIONS = [
  ['Blinded', '-2 AC, lose Dex to AC, -4 on most Str/Dex skills and opposed Perception; 50% miss chance on attacks.'],
  ['Confused', 'Roll each round for what you do.'],
  ['Dazed', 'No actions; no penalty to AC.'],
  ['Dazzled', '-1 on attack rolls and sight-based Perception.'],
  ['Deafened', '-4 initiative; 20% spell failure on verbal spells.'],
  ['Entangled', '-2 attack, -4 Dex; half speed; concentration to cast.'],
  ['Exhausted', '-6 Str and Dex; half speed; no running or charging.'],
  ['Fatigued', '-2 Str and Dex; no running or charging.'],
  ['Frightened', '-2 attacks, saves, skills, ability checks; flee.'],
  ['Grappled', '-4 Dex, -2 attacks and CMB except to grapple; no movement; concentration to cast.'],
  ['Invisible', '+2 attack against foes who can\'t see you; they lose Dex to AC.'],
  ['Nauseated', 'Only a single move action; no attacks or spells.'],
  ['Panicked', '-2 saves, skills, ability checks; drop items and flee.'],
  ['Paralyzed', 'Helpless: Str and Dex count as 0.'],
  ['Prone', '-4 melee attacks; +4 AC vs ranged, -4 AC vs melee.'],
  ['Shaken', '-2 attacks, saves, skills, ability checks.'],
  ['Sickened', '-2 attacks, weapon damage, saves, skills, ability checks.'],
  ['Staggered', 'Only a move or a standard action each round.'],
  ['Stunned', 'Drop what you hold, no actions, -2 AC, lose Dex to AC.'],
];
const playState = () => (C.play = Object.assign({ hp: null, temp: 0, nonlethal: 0, cond: [] }, C.play || {}));
const hpMax = R => C.hpView === 'raw' ? R.hp.raw : R.hp.house;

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
  PLAY.log.unshift(Object.assign({ label, expr, at: Date.now() }, r, extra || {})); PLAY.log.length = Math.min(PLAY.log.length, 30); return r;
}
const rollDetail = r => r.parts.map(p => p.dice ? `${p.dice} [${p.rolls.join(', ')}]` : sgn(p.n)).join(' ');
function rollLogHtml() {
  return PLAY.log.length ? PLAY.log.map(r => r.bad ? `<div class="roll bad">${esc(r.bad)}</div>` : `<div class="roll ${r.nat20 ? 'nat20' : r.nat1 ? 'nat1' : ''}"><b class="rt">${r.total}</b> <span>${esc(r.label)}</span>${r.nat20 ? ' <span class="pill p-check">NATURAL 20</span>' : r.nat1 ? ' <span class="pill p-ask">NATURAL 1</span>' : ''}${r.dmg ? ` · damage <b>${r.dmg.total}</b> <span class="small mut">${esc(rollDetail(r.dmg))}</span>` : ''}<div class="small mut">${esc(rollDetail(r))}${r.crit ? ' · crit ' + esc(r.crit) : ''}</div></div>`).join('') : '<p class="small mut">Rolls show here, newest first.</p>';
}

/* ----- the Play screen ----- */
VIEWS.play = R => {
  const P = playState(); const max = hpMax(R); const cur = P.hp == null ? max : P.hp;
  const pct = Math.max(0, Math.min(100, Math.round(cur / Math.max(1, max) * 100)));
  const rb = (label, mod, extra = '') => `<button class="btn" data-pl="roll" data-x="1d20${mod >= 0 ? '+' : ''}${mod}" data-l="${esc(label)}" ${extra}>${esc(label)} <b>${sgn(mod)}</b></button>`;
  let h = `<div class="play"><div class="card"><h2>${esc(C.name)} <span class="small mut">${esc(classSummary())}</span></h2>
    <div class="hpbar"><div style="width:${pct}%" class="${pct <= 25 ? 'low' : pct <= 50 ? 'mid' : ''}"></div></div>
    <div class="row play-hp"><span class="hpnum"><b>${cur}</b> / ${max} HP</span>${P.temp ? `<span>+${P.temp} temporary</span>` : ''}${P.nonlethal ? `<span>${P.nonlethal} nonlethal</span>` : ''}${cur <= 0 ? `<span class="pill p-ask">${cur <= -(R.abil.Con.total ?? R.abil.Con) ? 'DEAD' : cur === 0 ? 'DISABLED' : 'DYING'}</span>` : ''}</div>
    <div class="row"><input type="number" id="plAmt" value="${PLAY.amt}" min="0" style="width:5em" aria-label="Amount"><button class="btn pri" data-pl="dmg">Damage</button><button class="btn" data-pl="heal">Heal</button><button class="btn" data-pl="temp">Add temporary</button><button class="btn" data-pl="nl">Nonlethal</button><button class="btn" data-pl="full">Full HP</button></div>
    <p class="small mut">Damage takes temporary hit points first. AC <b>${R.ac.total}</b> · touch ${R.touch.total} · flat-footed ${R.ff.total} · CMD ${R.cmd.total}</p></div>`;
  h += `<div class="card"><h2>Rolls</h2><div class="row">${rb('Initiative', R.init.total)}${rb('Fortitude', R.save.fort.total)}${rb('Reflex', R.save.ref.total)}${rb('Will', R.save.will.total)}${rb('CMB', R.cmb.total)}</div>`;
  for (const [i, a] of (R.attacks || []).entries()) if (a.label) h += `<div class="row"><b>${esc(a.label)}</b> ${a.its.map((v, j) => `<button class="btn" data-pl="atk" data-i="${i}" data-j="${j}">${j ? 'Iterative ' + (j + 1) : 'Attack'} <b>${sgn(v)}</b></button>`).join('')}<button class="btn" data-pl="fullatk" data-i="${i}">Full attack</button><span class="small mut">${esc(a.dmg)} · ${esc(a.crit || '')}</span></div>`;
  const sk = allSkillNames().filter(n => R.skill[n] && (R.skill[n].r > 0 || !/^(Craft|Perform|Profession|Knowledge)/.test(n)));
  h += `<div class="row"><select id="plSkill" aria-label="Skill">${sk.map(n => `<option value="${esc(n)}" ${n === PLAY.skill ? 'selected' : ''}>${esc(n)} ${sgn(R.skill[n].total)}</option>`).join('')}</select><button class="btn" data-pl="skill">Roll skill</button></div></div>`;
  h += `<div class="card"><h2>Dice</h2><div class="row">${[4, 6, 8, 10, 12, 20, 100].map(d => `<button class="btn" data-pl="roll" data-x="1d${d}" data-l="d${d}">d${d}</button>`).join('')}</div>
    <div class="row"><input id="plExpr" placeholder="e.g. 2d6+3 or 1d20+7" value="${esc(PLAY.expr)}" style="width:14em"><button class="btn pri" data-pl="expr">Roll</button><button class="btn" data-pl="clearlog">Clear</button></div>
    <div id="plLog">${rollLogHtml()}</div></div>`;
  h += `<div class="card"><h2>Conditions</h2><div class="conds">${CONDITIONS.map(([n, t]) => `<label class="cond ${P.cond.includes(n) ? 'on' : ''}" title="${esc(t)}"><input type="checkbox" data-pl="cond" data-n="${esc(n)}" ${P.cond.includes(n) ? 'checked' : ''}> ${esc(n)}</label>`).join('')}</div>
    ${P.cond.length ? `<ul class="small">${P.cond.map(n => `<li><b>${esc(n)}:</b> ${esc((CONDITIONS.find(c => c[0] === n) || [, ''])[1])}</li>`).join('')}</ul><p class="small mut">Reminders only: the numbers above don't change.</p>` : ''}</div>`;
  const box = (key, n) => { const used = +(C.used[key] || 0); let s = ''; for (let i = 0; i < n; i++) s += `<span class="box ${i < used ? 'used' : ''}" data-box="${key}" data-i="${i}"></span>`; return s; };
  const tr = hookAll('trackers', (f, n) => f(R, box, n)).join('') + extraTrackers(R, box);
  let spells = '';
  for (const K of R.casterCalc || []) { const book = withCaster(K, () => spellBook()); const i = K.ci.idx;
    spells += `<h3>${esc(K.ci.cls)} spells <span class="small mut">DC 10 + level ${sgn(R.mod[K.ca])} · concentration ${sgn(K.conc.total)}</span></h3>`;
    for (const s of Object.keys(K.spd).map(Number).sort((a, b) => a - b)) { const d = K.spd[s]; if (typeof d.total !== 'number' || s === 0) continue; const key = (i ? 'sp' + i + '_' : 'sp') + s;
      spells += `<div class="row small"><b style="width:3em">${s}${ordSuffix(s)}</b>${box(key, d.total)}<span class="mut">${esc(((book[s] || []).filter(Boolean)).join(', ') || '—')}</span></div>`; } }
  h += `<div class="card"><h2>Per-day uses</h2>${tr || '<p class="small mut">No per-day class abilities.</p>'}${spells}<div class="row"><button class="btn" data-act="rest">New day (clear all boxes)</button><span class="small mut">Click a box to use it, click again to give it back.</span></div>
    <div class="row"><button class="btn" data-act="round-">−</button><b>Round ${C.used.round || 1}</b><button class="btn" data-act="round+">Next round</button><button class="btn" data-act="round0">End combat</button></div></div></div>`;
  return h;
};

/* ----- mode switch ----- */
const playing = () => PREFS.mode === 'play';
function setMode(m) { PREFS.mode = m; savePrefs(); document.body.classList.toggle('playing', m === 'play'); paintModeSwitch(); render(); window.scrollTo(0, 0); }
function paintModeSwitch() { const el = document.getElementById('modeSw'); if (el) el.innerHTML = ['build', 'play'].map(m => `<button data-mode="${m}" class="${(PREFS.mode || 'build') === m ? 'on' : ''}" aria-pressed="${(PREFS.mode || 'build') === m}">${m === 'build' ? 'Build' : 'Play'}</button>`).join(''); }
function refreshLog() { const el = document.getElementById('plLog'); if (el) el.innerHTML = rollLogHtml(); }

document.addEventListener('click', e => {
  const m = e.target.closest('[data-mode]'); if (m) { setMode(m.dataset.mode); return; }
  const b = e.target.closest('[data-pl]'); if (!b || b.tagName === 'INPUT') return; const a = b.dataset.pl; const P = playState();
  const amt = Math.max(0, +(document.getElementById('plAmt') || {}).value || 0); PLAY.amt = amt; const max = hpMax(R); const cur = P.hp == null ? max : P.hp;
  if (a === 'roll') { logRoll(b.dataset.l, b.dataset.x); refreshLog(); return; }
  if (a === 'expr') { PLAY.expr = document.getElementById('plExpr').value; logRoll(PLAY.expr, PLAY.expr); refreshLog(); return; }
  if (a === 'clearlog') { PLAY.log = []; refreshLog(); return; }
  if (a === 'skill') { const n = document.getElementById('plSkill').value; PLAY.skill = n; const t = R.skill[n].total; logRoll(n, '1d20' + (t >= 0 ? '+' : '') + t); refreshLog(); return; }
  if (a === 'atk' || a === 'fullatk') { const at = R.attacks[+b.dataset.i]; const js = a === 'atk' ? [+b.dataset.j] : at.its.map((_, j) => j);
    for (const j of js.reverse()) { const v = at.its[j]; const dmgExpr = String(at.dmg).replace(/\s+/g, '').replace(/^\?/, ''); const dmg = rollExpr(dmgExpr);
      logRoll(`${at.label}${js.length > 1 || j ? ' #' + (j + 1) : ''}`, '1d20' + (v >= 0 ? '+' : '') + v, { dmg, crit: at.crit }); }
    refreshLog(); return; }
  if (a === 'dmg') { let d = amt; const t = Math.min(P.temp, d); P.temp -= t; d -= t; P.hp = cur - d; }
  else if (a === 'heal') { P.hp = Math.min(max, cur + amt); P.nonlethal = Math.max(0, P.nonlethal - amt); }
  else if (a === 'temp') P.temp += amt;
  else if (a === 'nl') P.nonlethal += amt;
  else if (a === 'full') { P.hp = null; P.temp = 0; P.nonlethal = 0; }
  else return;
  if (P.hp === max) P.hp = null; render();
});
document.addEventListener('change', e => { const b = e.target; if (b.dataset && b.dataset.pl === 'cond') { const P = playState(); const n = b.dataset.n; P.cond = b.checked ? [...new Set([...P.cond, n])] : P.cond.filter(x => x !== n); render(); } });
document.addEventListener('keydown', e => {
  if (e.target.id === 'plExpr' && e.key === 'Enter') { e.preventDefault(); document.querySelector('[data-pl="expr"]').click(); return; }
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === 'p' || e.key === 'P') { e.preventDefault(); setMode(playing() ? 'build' : 'play'); }
});
document.body.classList.toggle('playing', playing()); paintModeSwitch();
