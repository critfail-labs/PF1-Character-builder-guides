/* ---------- homebrew items ----------
   Items come from homebrew packs (entries with "type": "item"; 56-homebrew-packs.js): the built-in packs in homebrew.json
   and pack files from the homebrew folder, so a new item is data, not code.
   Per character: C.homebrew[id] = { on, style, abil, pick: { choiceId: optionId }, charge, prof, enh }.
   What an item can hold (all optional except id, n, text):
     requires   a campaign switch on the Start tab ("gambit" = only with the Gambit house rules)
     styles     pick one at a time; each lists the attacks it uses and unlocks at "from"
     choices    pick one option at a level; "both_at" = the other option comes too from that level
     tracker    a number the player keeps (charge), with a max formula
     features   the item's text in parts, each with its level "lvl" (and "choice" + "opt" for a picked option). One with a "summary"
                (a line for play, {braces} allowed) also stands with the character's abilities on the sheet, in Roll20 and in Foundry
                "spells" ({ spell level: "spell, spell" }) can then be chosen by the character's casting classes
     price      in gp. With "price_open": true the player can change it on the Gear tab (C.homebrew[id].price), and it comes off the
                gold; of other items the price is only shown
     slot       "caster tool" or "belt tool": one of each at a time (56-homebrew-slots.js); belt: a belt with two slots
     attacks    rows for the Attacks table; effects (numbers applied); readouts (lines on the card); rulings
   "when" fields and {braces} in text are small formulas (see hbExpr) over the item's variables (hbVars). */
const HB = []; // the items of the loaded homebrew packs for the character played (filled by hbInstall, 56-homebrew-packs.js)
const hbUnused = it => ({ on: false, style: it.styles ? it.styles[0].id : '', abil: '', pick: {}, charge: '', prof: false, enh: '' }); // an item nobody touched; a short code leaves it out (85-share.js)
const hbState = it => (C.homebrew = C.homebrew || {})[it.id] = Object.assign(hbUnused(it), (C.homebrew || {})[it.id]);
const hbAvail = it => !it.requires || !!C[it.requires];
const hbOn = () => HB.filter(it => hbAvail(it) && (C.homebrew || {})[it.id] && C.homebrew[it.id].on);
const hbName = it => it.n.split(':')[0];

/* Formulas: numbers, + - * / %, comparisons, && || ! ?:, "strings", floor/ceil/min/max and the item's variables (an unknown one
   is 0). They are read and worked out here, never run as code, because packs and powers files come from other people.
   Read once per formula: hbRead() turns the text into a function of the variables. */
const HB_FN = new Map([['floor', Math.floor], ['ceil', Math.ceil], ['min', Math.min], ['max', Math.max]]);
const HB_CACHE = new Map();
const HB_OPS = [{ '||': (a, b) => V => a(V) || b(V) }, { '&&': (a, b) => V => a(V) && b(V) }, // weakest first
  { '===': (a, b) => V => a(V) === b(V), '!==': (a, b) => V => a(V) !== b(V), '==': (a, b) => V => a(V) == b(V), '!=': (a, b) => V => a(V) != b(V) },
  { '<=': (a, b) => V => a(V) <= b(V), '>=': (a, b) => V => a(V) >= b(V), '<': (a, b) => V => a(V) < b(V), '>': (a, b) => V => a(V) > b(V) },
  { '+': (a, b) => V => a(V) + b(V), '-': (a, b) => V => a(V) - b(V) }, { '*': (a, b) => V => a(V) * b(V), '/': (a, b) => V => a(V) / b(V), '%': (a, b) => V => a(V) % b(V) }];
function hbRead(src) {
  const T = [], text = String(src), re = /\s*(?:(\d+(?:\.\d+)?|\.\d+)|([A-Za-z_]\w*)|"([^"]*)"|(===|!==|==|!=|<=|>=|&&|\|\||[-+*\/%<>!?:(),]))/y; let at = 0;
  const refuse = () => { throw new Error('homebrew formula refused: ' + src); };
  while (text.slice(at).trim()) { re.lastIndex = at; const m = re.exec(text); if (!m) refuse(); at = re.lastIndex; T.push(m[1] != null ? { v: +m[1] } : m[2] ? { id: m[2] } : m[3] != null ? { v: m[3] } : { op: m[4] }); }
  if (T.length > 500) refuse();
  let i = 0; const is = op => T[i] && T[i].op === op, eat = op => is(op) ? (i++, true) : false, need = op => { if (!eat(op)) refuse(); };
  const choice = () => { const q = level(0); if (!eat('?')) return q; const a = choice(); need(':'); const b = choice(); return V => q(V) ? a(V) : b(V); };
  const level = n => { if (n === HB_OPS.length) return unary(); let a = level(n + 1); while (T[i] && T[i].op && Object.hasOwn(HB_OPS[n], T[i].op)) { const f = HB_OPS[n][T[i++].op]; a = f(a, level(n + 1)); } return a; };
  const unary = () => { if (eat('-')) { const a = unary(); return V => -a(V); } if (eat('+')) { const a = unary(); return V => +a(V); } if (eat('!')) { const a = unary(); return V => !a(V); } return value(); };
  const value = () => {
    if (eat('(')) { const a = choice(); need(')'); return a; } const t = T[i++]; if (!t || t.op) refuse();
    if (!t.id) return () => t.v; if (!eat('(')) return V => Object.hasOwn(V, t.id) ? V[t.id] ?? 0 : 0;
    const f = HB_FN.get(t.id), args = []; if (!f) refuse(); if (!eat(')')) { do args.push(choice()); while (eat(',')); need(')'); } return V => f(...args.map(a => a(V)));
  };
  const f = choice(); if (i < T.length) refuse(); return f;
}
function hbExpr(src, vars) { let f = HB_CACHE.get(src); if (!f) HB_CACHE.set(src, f = hbRead(src)); return f(vars); }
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
function hbVars(it, M, scores) {
  const st = hbState(it); const ci = casterInfo(); const cl = ci ? ci.cl : C.level;
  const ab = M ? hbAbil(it, M) : '', V = { lvl: C.level, cl, mod: M ? M[ab] : 0, score: scores && ab ? scores[ab].total : 0 }; // score: that ability itself, not its modifier
  if (it.tracker) { V.max = Math.max(0, Math.floor(hbExpr(it.tracker.max, V))); V.charge = Math.min(V.max, Math.max(0, st.charge === '' || st.charge == null ? V.max : +st.charge || 0)); }
  for (const s of it.styles || []) V['style_' + s.id] = hbStyle(it) === s ? 1 : 0;
  for (const ch of it.choices || []) for (const [o] of ch.opts) V[ch.id + '_' + o] = hbHas(it, ch, o) ? 1 : 0;
  return V;
}
const hbHeld = (it, f) => !f.choice || hbHas(it, (it.choices || []).find(c => c.id === f.choice), f.opt);
const hbHeldFeatures = it => it.features.filter(f => f.lvl <= C.level && hbHeld(it, f));
/** Spells the items carried put on a class's list, as rows for archSpellRows() (14-archetype-spells.js). A spell the class has already keeps its level. */
function hbItemSpells(cls) {
  const news = n => { const sp = spellNamed(n); return sp && spellLv(sp, castingRecord(cls)) == null; };
  return hbInUse().flatMap(it => hbHeldFeatures(it).filter(f => f.spells).map(f => ({ cls, arch: `${hbName(it)}, ${f.n}`, add: Object.fromEntries(Object.entries(f.spells).map(([s, l]) => [s, l.split(', ').filter(news).join(', ')]).filter(([, l]) => l)) }))).filter(r => Object.keys(r.add).length);
}
/** Powers of the items carried, as rows for hbAbilityRows() (56-homebrew-packs.js): those with a summary, from their level on. */
const hbItemPowers = R => hbInUse().flatMap(it => { const V = hbVars(it, R.mod, R.abil);
  return hbHeldFeatures(it).filter(f => f.summary).map(f => ({ e: { id: it.id, n: f.n, type: 'item', text: f.text, pack: it.pack }, type: hbName(it), line: hbFill(f.summary, V) })); });
/** What an item costs this character: the price typed on it when it is open to change, else the pack's (null: none given). */
const hbCost = it => { const own = it.price_open ? S(((C.homebrew || {})[it.id] || {}).price).trim() : ''; return own ? Math.max(0, +own || 0) : it.price == null || it.price === '' ? null : +it.price; };
/** The items whose price counts against the gold: [{ item, market }] (30-calc.js, 78-sheet.js). */
const hbBought = () => hbOn().filter(it => it.price_open && hbCost(it)).map(it => ({ item: hbName(it), market: hbCost(it) }));
const hbSrc = it => 'Homebrew: ' + hbName(it) + (hbStyle(it) ? ' (' + hbStyle(it).n + ')' : '');
function homebrewEffects() {
  const E = [];
  for (const it of hbInUse()) { const V = hbVars(it); for (const e of it.effects || []) if (hbWhen(e.when, V)) E.push(...parseEffects(e.fx, hbSrc(it) + (e.src ? ', ' + e.src : ''))); }
  E.push(...soulEffects(), ...borrowedEffects()); // soul kinds (57-soul-kinds.js, 57-soul-orthodoxy.js)
  E.push(...hbEntryEffects()); // soul kinds, boons and other picked homebrew (56-homebrew-packs.js)
  E.push(...powerEffects()); // extra powers (57-custom-powers.js)
  return E;
}
function homebrewAttacks(M) {
  const rows = [];
  for (const it of hbInUse()) {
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
// Gear tab: the homebrew items turned on, with their choices, in the groups of the Homebrew tab (items are picked there)
function homebrewCard(R) {
  const all = HB.filter(hbAvail), list = all.filter(it => hbState(it).on); if (!all.length) return '';
  if (!list.length) return `<div class="card small">${all.length} homebrew item${all.length === 1 ? '' : 's'} can be picked on the <a href="#" data-tab="homebrew">Homebrew tab</a>.</div>`;
  const hints = [list.some(it => it.attacks) && 'Attacks appear in the Attacks table below.', list.some(it => (it.rulings || []).length) && 'Open questions are on the Rulings tab.', list.some(it => +it.price && !it.price_open) && 'Prices here are not taken from your gold.'].filter(Boolean);
  return `<div class="card hbcard"><h2>Homebrew items <span class="pill p-house">HOMEBREW</span> <a class="small" href="#" data-tab="homebrew">more on the Homebrew tab</a></h2>${hbGrouped(list).map(([g, L]) => `<h3>${esc(g.n)}</h3>${L.map(it => `<div class="hbown">
    <div class="hbhead"><b>${esc(it.n)}</b> <span class="small mut">${hbPrice(it)}</span> <button class="btn x" data-act="hbDrop" data-id="${esc(it.id)}" title="Remove ${esc(it.n)}" aria-label="Remove ${esc(it.n)}">×</button>${isCasterTool(it) && it !== casterToolNow() ? '<div class="small warn">Carried, not in the caster tool slot: its powers wait.</div>' : ''}</div>${hbBody(it, R)}</div>`).join('')}`).join('')}
    ${hints.length ? `<p class="hint">${hints.join(' ')}</p>` : ''}</div>`;
}
function hbBody(it, R) {
  const s = hbStyle(it); const p = 'homebrew.' + it.id; const V = hbVars(it, R.mod, R.abil);
  const ctl = [];
  if (it.styles) ctl.push(`<label>Style ${sel(p + '.style', it.styles.map(x => [x.id, x.n + (x.from > C.level ? ` (from level ${x.from})` : '')]))}</label>`);
  for (const ch of it.choices || []) ctl.push(`<label>${esc(ch.n)} ${C.level >= (ch.both_at || 99) ? '<span class="chip">both</span>' : sel(p + '.pick.' + ch.id, ch.opts.map(([o, n]) => [o, n + (ch.lvl > C.level ? ` (from level ${ch.lvl})` : '')]))}</label>`);
  if (it.mod_choice) ctl.push(`<label>"${esc(it.mod_choice)}" uses ${sel(p + '.abil', [['', 'auto (' + hbAbil(it, R.mod) + ')'], ...ABIL.map(a => [a, a])])}</label>`);
  if (it.tracker) ctl.push(`<label>${esc(it.tracker.n)} ${inp(p + '.charge', 'number', `min="0" max="${V.max}" placeholder="${V.max}" style="width:52px"`)} / ${V.max}</label>`);
  if (it.price_open) ctl.push(`<label>Price ${inp(p + '.price', 'number', `min="0" inputmode="numeric" placeholder="${+it.price || 0}" style="width:90px"`)} gp</label>`);
  if (it.prof_opt) ctl.push(`<label>${inp(p + '.prof', 'checkbox')} ${esc(it.prof_opt)}</label>`);
  if (it.enh_opt) ctl.push(`<label>Enhancement ${sel(p + '.enh', [['', '+0'], ...[1, 2, 3, 4, 5].map(n => [String(n), '+' + n])])}</label>`);
  if (s && s.fly) ctl.push(`<span class="chip">Fly ${R.speed.total} ft. (good)</span>`);
  if (s && s.swap) ctl.push(`<span class="chip">Switch style: ${esc(s.swap)}</span>`);
  const feats = it.features.map(f => { const later = f.lvl > C.level, off = !later && !hbHeld(it, f);
    return `<tr class="${later || off ? 'na' : ''}"><td class="n">${f.lvl}</td><td><b>${esc(f.n)}</b>${later ? ' <span class="mut">(not yet)</span>' : off ? ' <span class="mut">(not chosen)</span>' : ''}${f.summary && !later && !off ? `<div>${esc(hbFill(f.summary, V))}</div>` : ''}<details><summary>Text</summary><p style="white-space:pre-wrap">${esc(f.text)}</p></details></td></tr>`; }).join('');
  const reads = (it.readouts || []).filter(r => hbWhen(r.when, V)).map(r => `<tr><td><b>${esc(r.n)}</b></td><td>${esc(hbFill(r.v, V))}</td></tr>`).join('');
  // an item with one feature has nothing by level: its text is the full text below
  return `${it.summary ? `<div class="small">${esc(it.summary)}</div>` : ''}${ctl.length ? `<div class="row small" style="margin-top:4px">${ctl.join('')}</div>` : ''}
      ${reads ? `<table class="bd small">${reads}</table>` : ''}
      ${it.features.length > 1 ? `<table class="bd small">${feats}</table>` : ''}
      ${it.applied ? `<p class="hint">${esc(it.applied)}</p>` : ''}
      <details class="small"><summary>Full item text (verbatim)</summary><p style="white-space:pre-wrap">${esc(it.text)}</p><p class="mut">${esc(it.source || it.pack.pack)}</p></details>`;
}
