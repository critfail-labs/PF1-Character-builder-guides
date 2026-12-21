/* ---------- homebrew items ----------
   Items come from homebrew packs (entries with "type": "item"; 56-homebrew-packs.js): the built-in packs in homebrew.json
   and pack files from the homebrew folder, so a new item is data, not code.
   Per character: C.homebrew[id] = { on, style, abil, pick: { choiceId: optionId }, charge, prof, enh }.
   What an item can hold (all optional except id, n, text):
     requires   a campaign switch on the Start tab ("gambit" = only with the Gambit house rules)
     styles     pick one at a time; each lists the attacks it uses and unlocks at "from"
     choices    pick one option at a level; "both_at" = the other option comes too from that level
     tracker    a number the player keeps (charge), with a max formula
     attacks    rows for the Attacks table; effects (numbers applied); readouts (lines on the card); rulings
   "when" fields and {braces} in text are small formulas (see hbExpr) over the item's variables (hbVars). */
const HB = []; // the items of the loaded homebrew packs for the character played (filled by hbInstall, 56-homebrew-packs.js)
const hbState = it => (C.homebrew = C.homebrew || {})[it.id] = Object.assign({ on: false, style: it.styles ? it.styles[0].id : '', abil: '', pick: {}, charge: '', prof: false, enh: '' }, (C.homebrew || {})[it.id]);
const hbAvail = it => !it.requires || !!C[it.requires];
const hbOn = () => HB.filter(it => hbAvail(it) && (C.homebrew || {})[it.id] && C.homebrew[it.id].on);
const hbName = it => it.n.split(':')[0];

/* Formulas: numbers, + - * / %, comparisons, && || ! ?:, "strings", floor/ceil/min/max and the item's variables.
   Anything else is refused, so homebrew.json can't run arbitrary code. Compiled once per formula. */
const HB_FN = { floor: Math.floor, ceil: Math.ceil, min: Math.min, max: Math.max };
const HB_CACHE = new Map();
function hbExpr(src, vars) {
  let f = HB_CACHE.get(src);
  if (!f) {
    const strs = []; const body = String(src).replace(/"[^"]*"/g, s => (strs.push(s), `\u0001${strs.length - 1}\u0001`));
    if (!/^[\w\s+\-*/%().,<>=!&|?:\u0001]*$/.test(body)) throw new Error('homebrew formula refused: ' + src);
    const js = body.replace(/([A-Za-z_]\w*)(\s*\()?/g, (_, id, call) => call && HB_FN[id] ? `F.${id}(` : `(V.${id} ?? 0)` + (call || '')).replace(/\u0001(\d+)\u0001/g, (_, i) => strs[+i]);
    f = new Function('V', 'F', `return (${js});`); HB_CACHE.set(src, f);
  }
  return f(vars, HB_FN);
}
const hbWhen = (w, V) => w == null || !!hbExpr(w, V);
const hbFill = (s, V) => String(s ?? '').replace(/\{([^{}]+)\}/g, (_, e) => hbExpr(e, V));

function hbStyle(it) {
  if (!it.styles) return null;
  const st = hbState(it); const ok = it.styles.filter(s => s.from <= C.level);
  return ok.find(s => s.id === st.style) || ok[0] || it.styles[0];
}
// "primary caster mod (OR DEX)": the ability the player picked, else the casting ability (if higher than Dex when Dex is allowed).
function hbAbil(it, M) {
  const st = hbState(it); if (st.abil) return st.abil; const ci = casterInfo(); const dexOk = /DEX/i.test(it.mod_choice || '');
  if (ci) return dexOk && M && M.Dex >= M[ci.SB.cast] ? 'Dex' : ci.SB.cast;
  return dexOk ? 'Dex' : 'Cha';
}
// The option held for a choice: the one picked (first by default) once its level is reached; both from "both_at".
function hbHas(it, ch, opt) {
  if (C.level < ch.lvl) return false; if (ch.both_at && C.level >= ch.both_at) return true;
  return (hbState(it).pick[ch.id] || ch.opts[0][0]) === opt;
}
function hbVars(it, M) {
  const st = hbState(it); const ci = casterInfo(); const cl = ci ? ci.cl : C.level;
  const V = { lvl: C.level, cl, mod: M ? M[hbAbil(it, M)] : 0 };
  if (it.tracker) { V.max = Math.max(0, Math.floor(hbExpr(it.tracker.max, V))); V.charge = Math.min(V.max, Math.max(0, st.charge === '' || st.charge == null ? V.max : +st.charge || 0)); }
  for (const s of it.styles || []) V['style_' + s.id] = hbStyle(it) === s ? 1 : 0;
  for (const ch of it.choices || []) for (const [o] of ch.opts) V[ch.id + '_' + o] = hbHas(it, ch, o) ? 1 : 0;
  return V;
}
const hbSrc = it => 'Homebrew: ' + hbName(it) + (hbStyle(it) ? ' (' + hbStyle(it).n + ')' : '');
function homebrewEffects() {
  const E = [];
  for (const it of hbOn()) { const V = hbVars(it); for (const e of it.effects || []) if (hbWhen(e.when, V)) E.push(...parseEffects(e.fx, hbSrc(it) + (e.src ? ', ' + e.src : ''))); }
  E.push(...hbEntryEffects()); // soul kinds, boons and other picked homebrew (56-homebrew-packs.js)
  return E;
}
function homebrewAttacks(M) {
  const rows = [];
  for (const it of hbOn()) {
    const st = hbState(it); const V = hbVars(it, M); const s = hbStyle(it); const ab = hbAbil(it, M);
    for (const [key, d] of Object.entries(it.attacks || {})) {
      if ((s && !s.attacks.includes(key)) || !hbWhen(d.when, V)) continue;
      const mods = (d.mods || []).filter(m => hbWhen(m.when, V)).map(m => ({ src: m.src, atk: m.atk ? +hbExpr(m.atk, V) : 0, dmg: m.dmg ? +hbExpr(m.dmg, V) : 0 }));
      rows.push({
        weapon: hbFill(d.n, V), base: d.base, homebrew: it.id, abil: d.abil === 'finesse' ? (hasFeat('Weapon Finesse') ? 'Dex' : 'Str') : d.abil || 'Str',
        dmgAbil: d.dmgAbil === 'item' ? ab : d.dmgAbil || 'Str', enh: d.enh === 'item' ? (+st.enh || 0) : 0, dmg: d.dice ? hbFill(d.dice, V) : '', plus: d.plus,
        hand: d.hand || 'one', single: !!d.single, mult: d.mult, auto: !!d.auto, noSneak: !!d.noSneak, note: hbFill(d.note, V), crit: d.auto ? '—' : d.crit || (d.base ? '' : 'x2'),
        prof: d.prof === 'opt' && st.prof ? true : undefined, mods,
      });
    }
  }
  return rows;
}
function homebrewOpen(O) {
  for (const it of [...hbOn(), ...hbPicked().filter(e => e.type !== 'item')]) for (const r of it.rulings || []) O.push({ id: 'hb:' + it.id + ':' + r.id, label: r.label, title: `${hbName(it)}: ${r.title}`, body: esc(r.body) + ' <span class="pill p-house">HOMEBREW</span>' });
}
// Gear tab: the homebrew items turned on, with their choices (items are picked on the Homebrew tab)
function homebrewCard(R) {
  const all = HB.filter(hbAvail), list = all.filter(it => hbState(it).on); if (!all.length) return '';
  if (!list.length) return `<div class="card small">${all.length} homebrew item${all.length === 1 ? '' : 's'} can be picked on the <a href="#" data-tab="homebrew">Homebrew tab</a>.</div>`;
  return `<div class="card"><h2>Homebrew items <span class="pill p-house">HOMEBREW</span> <a class="small" href="#" data-tab="homebrew">more on the Homebrew tab</a></h2>${list.map(it => {
    const st = hbState(it); const p = 'homebrew.' + it.id;
    return `<div style="margin:6px 0"><label><input type="checkbox" data-p="${p}.on" ${st.on ? 'checked' : ''}> <b>${esc(it.n)}</b></label> <span class="small mut">${esc(it.source)}</span>${st.on ? hbBody(it, R) : ''}</div>`;
  }).join('')}</div>`;
}
function hbBody(it, R) {
  const st = hbState(it); const s = hbStyle(it); const p = 'homebrew.' + it.id; const V = hbVars(it, R.mod);
  const ctl = [];
  if (it.styles) ctl.push(`<label>Style ${sel(p + '.style', it.styles.map(x => [x.id, x.n + (x.from > C.level ? ` (from level ${x.from})` : '')]))}</label>`);
  for (const ch of it.choices || []) ctl.push(`<label>${esc(ch.n)} ${C.level >= (ch.both_at || 99) ? '<span class="chip">both</span>' : sel(p + '.pick.' + ch.id, ch.opts.map(([o, n]) => [o, n + (ch.lvl > C.level ? ` (from level ${ch.lvl})` : '')]))}</label>`);
  if (it.mod_choice) ctl.push(`<label>"${esc(it.mod_choice)}" uses ${sel(p + '.abil', [['', 'auto (' + hbAbil(it, R.mod) + ')'], ...ABIL.map(a => [a, a])])}</label>`);
  if (it.tracker) ctl.push(`<label>${esc(it.tracker.n)} ${inp(p + '.charge', 'number', `min="0" max="${V.max}" placeholder="${V.max}" style="width:52px"`)} / ${V.max}</label>`);
  if (it.prof_opt) ctl.push(`<label>${inp(p + '.prof', 'checkbox')} ${esc(it.prof_opt)}</label>`);
  if (it.enh_opt) ctl.push(`<label>Enhancement ${sel(p + '.enh', [['', '+0'], ...[1, 2, 3, 4, 5].map(n => [String(n), '+' + n])])}</label>`);
  if (s && s.fly) ctl.push(`<span class="chip">Fly ${R.speed.total} ft. (good)</span>`);
  if (s && s.swap) ctl.push(`<span class="chip">Switch style: ${esc(s.swap)}</span>`);
  const held = f => !f.choice || hbHas(it, (it.choices || []).find(c => c.id === f.choice), f.opt);
  const feats = it.features.map(f => { const later = f.lvl > C.level, off = !later && !held(f);
    return `<tr class="${later || off ? 'na' : ''}"><td class="n">${f.lvl}</td><td><b>${esc(f.n)}</b>${later ? ' <span class="mut">(not yet)</span>' : off ? ' <span class="mut">(not chosen)</span>' : ''}<details><summary>Text</summary><p style="white-space:pre-wrap">${esc(f.text)}</p></details></td></tr>`; }).join('');
  const reads = (it.readouts || []).filter(r => hbWhen(r.when, V)).map(r => `<tr><td><b>${esc(r.n)}</b></td><td>${esc(hbFill(r.v, V))}</td></tr>`).join('');
  return `<div class="row small" style="margin-top:4px">${ctl.join('')}</div>
      ${reads ? `<table class="bd small">${reads}</table>` : ''}
      <table class="bd small">${feats}</table>
      <p class="hint">Attacks appear in the Attacks table below.${it.applied ? ' ' + esc(it.applied) : ''} Open questions are on the Rulings tab.</p>
      <details class="small"><summary>Full item text (verbatim)</summary><p style="white-space:pre-wrap">${esc(it.text)}</p></details>`;
}
