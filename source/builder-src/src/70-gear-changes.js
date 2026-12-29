/* ---------- what the magic items change ----------
   The part beside the figure of the equipment slots that opens: every number of the character without and with its magic items, and what
   each item does alone. Nothing is added up here: the character is worked out again on a copy without the items (gearWhatIf), so
   bonuses that don't stack, limits and everything that hangs on an ability score come out as on the sheet.
   gearChanges()   { rows: [{ k, n, was, now, by }], items: [{ x, diff }] }, kept until the character changes.
   A magic weapon or armor counts against the plain one, not against bare hands or no armor. */
const magicThings = () => [
  ...C.gear.map((g, i) => ({ g, i, n: gearName(g) })).filter(({ g }) => !g.off && !g.forComp && S(g.item).trim() && !usedUpGear(g) && (magicGear(g) ? gearWorn(g) || S(g.effects).trim() : !g.made && !gearRec(g) && gearKind(g) === 'worn' && S(g.effects).trim())),
  ...hbInUse().filter(it => isCasterTool(it) || (it.effects || []).length || placesOf(it.slot).length).map(it => ({ hb: it, n: hbName(it) })),
];
/** The plain version of a magic weapon or armor row, on a copy of the character: its attack rows too. */
function gearMadePlain(c, g) {
  const A = g.made ? recipeArms(g.made) : readArms(g.item), named = !g.made && armorOfItem(g.item), enh = (A && A.enh) || +((/^\+(\d)/.exec((named || {}).b || '') || [])[1] || 0);
  if (gearKind(g) === 'weapon') {
    const w = weaponOf(g.item).w, same = a => lc(a.weapon) === lc(gearName(g)), like = c.attacks.filter(same); if (!w) return;
    for (const a of like.length ? like : c.attacks.filter(a => (weaponOf(a.weapon).w || {}).n === w.n)) { a.weapon = w.n; a.enh = 0; }
  } else if (A && A.named) g.effects = armorEffect(['masterwork', lc(A.mat), A.e.n].filter(Boolean).join(' ')); // the named sigil took its changes along
  else g.effects = S(g.effects).split(';').map(p => p.trim().replace(/^(ac (?:armor|shield) \+)(\d+)$/i, (x, a, n) => a + Math.max(0, n - enh))).filter(p => /^(ac (armor|shield)|maxdex|acp|asf|speed)\b/i.test(p)).join('; ');
  if (A && A.e) g.item = A.e.n; delete g.made;
}
/** The numbers of the character without these things. */
function gearWhatIf(things) {
  const { art, token, ...rest } = C, c = structuredClone(rest), keep = [SB, SK]; // calc() points SB and SK at the copy's caster
  try {
    return withChar(c, () => {
      for (const x of things) { if (x.hb) for (const it of isCasterTool(x.hb) ? casterTools() : [x.hb]) c.homebrew[it.id].on = false; // else the next caster tool would take the slot
        else if (/^(weapon|armor)$/.test(gearKind(c.gear[x.i]))) gearMadePlain(c, c.gear[x.i]); else c.gear[x.i].off = true; }
      return gearNumbers(calc());
    });
  } finally { [SB, SK] = keep; }
}
/** Every number worth comparing: key -> { n: name, v: number or text, sg: shown with a sign, skill }. */
function gearNumbers(R) {
  const m = new Map(), put = (k, n, v, more) => { if (v != null) m.set(k, { n, v, ...more }); }, sg = { sg: true };
  for (const a of ABIL) if (!R.abil[a].none) put('abil.' + a, ABIL_NAMES[a], R.abil[a].total);
  put('hp', 'Hit points', R.hp.main); put('ac', 'AC', R.ac.total); put('touch', 'Touch AC', R.touch.total); put('ff', 'Flat-footed AC', R.ff.total);
  for (const [s, n] of [['fort', 'Fortitude'], ['ref', 'Reflex'], ['will', 'Will']]) put('save.' + s, n, R.save[s].total, sg);
  put('init', 'Initiative', R.init.total, sg); put('cmb', 'CMB', R.cmb.total, sg); put('cmd', 'CMD', R.cmd.total); put('speed', 'Speed (ft.)', R.speed.total);
  for (const x of R.moves || []) put('move.' + x.mode, `${cap(x.mode)} speed (ft.)`, x.ft);
  R.attacks.forEach((x, i) => { const n = x.a.homebrew ? x.label : `Attack ${i + 1}`; if (typeof x.its[0] === 'number') put('atk.' + n, `${x.label || n}: attack`, x.its[0], sg); put('dmg.' + n, `${x.label || n}: damage`, x.dmg); });
  (R.casterCalc || []).forEach(K => { const c = K.ci.cls, one = R.casterCalc.length < 2 ? '' : ` (${c})`; put('cl.' + c, 'Caster level' + one, K.cl); put('dc.' + c, 'Spell save DC, before the spell\'s level' + one, K.dcBase); put('conc.' + c, 'Concentration' + one, K.conc.total, sg);
    for (const [s, d] of Object.entries(K.spd)) if (typeof d.total === 'number') put(`spd.${c}.${s}`, `Spells per day, level ${s}${one}`, d.total); });
  for (const [n, s] of Object.entries(R.skill)) put('skill.' + n, n, s.total, { sg: true, skill: true });
  for (const d of defenseList(R.E)) put('def.' + d.t + '|' + (d.vs || ''), d.txt.replace(/ \d+(?=\/|$)/, '').replace(/^\d+% /, ''), d.txt);
  for (const s of sheetSenses(R.E)) put('sense.' + lc(s).replace(/ [\d(].*$/, ''), 'Senses', s);
  return m;
}
/** Where two sets of numbers differ. */
function gearDiff(was, now) {
  return [...new Set([...now.keys(), ...was.keys()])].filter(k => (was.get(k) || {}).v !== (now.get(k) || {}).v).map(k => { const a = was.get(k), b = now.get(k), x = b || a; return { k, n: x.n, sg: x.sg, skill: x.skill, was: a && a.v, now: b && b.v, d: typeof x.v === 'number' ? (b ? b.v : 0) - (a ? a.v : 0) : null }; });
}
const GCH = { key: '', data: null };
function gearChanges() {
  const { art, token, ...rest } = C, key = JSON.stringify(rest) + '|' + JSON.stringify(HBP.vis); if (GCH.key === key) return GCH.data;
  const now = gearNumbers(R), things = magicThings(), items = things.map(x => ({ x, diff: gearDiff(gearWhatIf([x]), now) }));
  const rows = things.length ? gearDiff(gearWhatIf(things), now).map(r => ({ ...r, by: items.filter(o => o.diff.some(d => d.k === r.k)).map(o => o.x.n) })) : [];
  GCH.key = key; return GCH.data = { rows, items };
}

const chValue = (v, sg) => v == null ? '—' : sg ? sgn(v) : esc(v);
/** "+2 Reflex, +1 AC": numbers that changed by the same amount on several skills stand together. */
function chWords(diff) {
  const all = new Map(diff.map(d => [d.k, d])), isNew = d => /^(atk|dmg)\./.test(d.k) && d.was == null;
  const out = diff.filter(d => !d.skill && !(isNew(d) && /^dmg/.test(d.k) && all.has(d.k.replace('dmg', 'atk')))).map(d => isNew(d) ? `the attack ${esc(d.n.replace(/: (attack|damage)$/, ''))}${/^atk/.test(d.k) ? ' ' + sgn(d.now) : ''}${(x => x ? ` (${esc(x.now)})` : '')(all.get(d.k.replace('atk', 'dmg')))}` : d.d != null ? `${sgn(d.d)} ${esc(d.n)}` : d.now == null ? `no ${esc(d.was)}` : /^dmg/.test(d.k) && d.was != null ? `${esc(d.n)} ${esc(d.now)} instead of ${esc(d.was)}` : esc(d.now)), by = new Map();
  for (const d of diff) if (d.skill) by.set(d.d, [...(by.get(d.d) || []), d.n]);
  return [...out, ...[...by].map(([v, l]) => `${sgn(v)} on ${esc(l.join(', '))}`)].join('; ');
}
/** Bonuses of an item that count only sometimes. */
const chSometimes = x => { const l = x.g ? parseEffects(x.g.effects, '') : [...R.E].filter(e => S(e.src).startsWith(hbSrc(x.hb))); return condEffects(l).map(c => c.txt); };
function gearChangesBody() {
  const { rows, items } = gearChanges(); if (!items.length) return '<p class="mut">You wear no magic items yet.</p>';
  const plain = rows.filter(r => !r.skill), skills = rows.filter(r => r.skill), from = r => r.by.length ? esc(r.by.join(', ')) : 'several that don\'t stack';
  const line = r => `<tr class="${typeof (r.now ?? r.was) === 'number' ? '' : 'chtext'}"><td>${esc(r.n)}</td><td class="n">${chValue(r.was, r.sg)}</td><td class="n"><b>${chValue(r.now, r.sg)}</b></td><td class="n">${r.d != null ? sgn(r.d) : ''}</td><td class="small mut">${from(r)}</td></tr>`;
  const table = rows.length ? `<table class="chtable slide"><tr><th></th><th class="n">Without</th><th class="n">With</th><th class="n">Change</th><th>From</th></tr>${plain.map(line).join('')}${skills.length ? `<tr><th colspan="5">Skills</th></tr>${skills.map(line).join('')}` : ''}</table>` : '<p class="mut">None of them changes a number on the sheet.</p>';
  const each = items.map(({ x, diff }) => {
    const some = chSometimes(x), it = x.g && gearRec(x.g), sum = it && it.sum ? esc(it.sum) : '', fixed = x.g && parseEffects(x.g.effects, '').some(e => !e.cond && !e.bad);
    const does = diff.length ? chWords(diff) : fixed ? '<span class="warn">Adds nothing right now: you already have as much or more from something of the same type.</span>' : some.length ? '' : sum || (x.hb ? 'Changes no number; its powers are on the sheet.' : 'Changes no number; its power is in its description.');
    return `<li><b>${esc(x.n)}</b>${x.g ? ` <a class="rl small" data-item="${esc(x.g.item)}">What it does</a>` : ''}<div class="small">${[does, some.length ? `Only sometimes: ${esc(some.join(', '))}` : ''].filter(Boolean).join('. ')}</div></li>`; }).join('');
  return `<h4>All together</h4>${table}<h4>Item by item</h4><p class="hint">What you would lose by taking off that one item.</p><ul class="chitems">${each}</ul>`;
}
const gearChangesHtml = () => `<details class="gearch" data-gearch ${SLV.open ? 'open' : ''}><summary>What your magic items change</summary><div>${SLV.open ? gearChangesBody() : ''}</div></details>`;
document.addEventListener('toggle', e => { const d = e.target; if (!d.matches || !d.matches('[data-gearch]') || d.open === SLV.open) return; SLV.open = d.open; if (d.open) d.lastElementChild.innerHTML = gearChangesBody(); }, true);
