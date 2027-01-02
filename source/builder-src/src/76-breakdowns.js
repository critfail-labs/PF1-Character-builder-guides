/* ---------- number breakdowns ----------
   Every number with a data-bd="key" attribute has a breakdown: each bonus, its type and where it comes from.
   bdHtml(key) builds it from R (the last calc). The same HTML is used for the hover tip (sheet and tabs) and,
   on click, for the panel beside the tab, so the two can never disagree.
   Keys: abil.Str · mod.Str · save.fort · savepart.fort.base|abil|res|misc · hp · ac · touch · ff · actype.<type> ·
   armor · init · bab · cmb · cmd · speed · skill.<name> · ranks · atk.<i> · dmg.<i> · sneak ·
   cl.<i> · conc.<i> · dc.<i>.<lvl> · spd.<i>.<lvl> · wealth · wbl (gold by level) · rp · and any R field that is a { total, parts } stat. */
const BD_TYPE_NAME = { base: '', dex: 'Dex', size: 'size', untyped: 'untyped' };
// guide numbers to compare against (C.expected, from a loaded guide build)
const BD_GUIDE_KEY = { hp: 'hp_raw', ac: 'ac', touch: 'touch', ff: 'flat_footed', init: 'init', 'save.fort': 'fort', 'save.ref': 'ref', 'save.will': 'will', cmb: 'cmb', cmd: 'cmd', bab: 'bab' };

/* A breakdown row's source, with what can be looked up: gear items link to Archives of Nethys (new tab), feats and
   traits open their rule, and a miscellaneous bonus shows its description. Links work in the pinned panel (click
   a number); the hover tip shows the same text. CMD rows carry " (type)" after the source. */
function bdSrcHtml(src) {
  src = String(src ?? ''); const m = /^(Gear|Feat|Trait|Misc): (.+?)( \([a-z ]+\))?$/.exec(src); if (!m) return esc(src);
  const [, kind, name, tail = ''] = m;
  if (kind === 'Gear') { const g = C.gear.find(x => x.item === name); const it = g && g.made ? null : findItem(name); const u = it && url(it);
    return `Gear: ${u ? `<a href="${esc(u)}" target="_blank" rel="noopener" title="Archives of Nethys">${esc(name)} ↗</a>` : esc(name)}${esc(tail)}${g && g.note ? `<div class="small mut">${esc(g.note)}</div>` : ''}`; }
  if (kind === 'Feat') return `Feat: <a class="rl" data-feat="${esc(name)}">${esc(name)}</a>${esc(tail)}`;
  if (kind === 'Trait') return `Trait: <a class="rl" data-trait="${esc(name)}">${esc(name)}</a>${esc(tail)}`;
  const b = bonusOf(src.replace(/ \([a-z ]+\)$/, '')); return esc(src) + (b && b.desc ? `<div class="small mut">${esc(b.desc)}</div>` : '');
}
// one table: rows of { src, type, v, on }, then the total line. Bonuses that don't stack are struck through.
function bdTableHtml(parts, total, totalLabel = 'Total') {
  const rows = parts.map(p => `<tr class="${p.on === false ? 'na' : ''}"><td>${bdSrcHtml(p.src)}${p.say ? ` <span class="small mut">${esc(p.say)}</span>` : ''}</td><td class="small mut">${esc(BD_TYPE_NAME[p.type] ?? p.type ?? '')}</td><td class="n">${typeof p.v === 'number' ? sgn(p.v) : esc(p.v)}</td></tr>`).join('');
  return `<table class="bd">${rows}<tr><th>${esc(totalLabel)}</th><th></th><th class="n">${esc(total)}</th></tr></table>` +
    (parts.some(p => p.on === false) ? '<div class="hint">Struck-through bonuses don\'t stack: same bonus type, only the highest counts.</div>' : '');
}
const bdStat = (title, s, shown, note) => s && s.parts ? `<h3>${esc(title)}</h3>` + bdTableHtml(s.parts, shown ?? s.total) + (note ? `<p class="small">${note}</p>` : '') : '';
const onParts = (s, pred) => (s && s.parts || []).filter(p => p.on !== false && pred(p));
const sumParts = (s, pred) => onParts(s, pred).reduce((t, p) => t + p.v, 0);
// save columns, as on the sheet: base, ability, resistance, everything else
const SAVE_ABIL = { fort: 'Con', ref: 'Dex', will: 'Wis' };
const SAVE_COL = {
  base: (s, p) => p.type === 'base' && /^Base save/.test(p.src),
  abil: (s, p) => p.type === 'base' && p.src === (s === 'fort' ? bodyAbility() : SAVE_ABIL[s]),
  res: (s, p) => p.type === 'resistance',
  misc: (s, p) => p.type !== 'base' && p.type !== 'resistance'
};
// AC columns: the types the sheet shows in their own box; every other type goes to "other"
const AC_COLS = ['base', 'armor', 'dex', 'natural', 'deflection', 'dodge', 'shield', 'size'];
const acCol = p => AC_COLS.includes(p.type) ? p.type : 'other';

function bdHtml(k) {
  if (!R || !k) return '';
  const [head, ...rest] = k.split('.'); const arg = rest.join('.');
  const f = BD[head]; let h = f ? f(arg, k) : (R[k] && R[k].parts ? bdStat(k, R[k]) : '');
  const gk = BD_GUIDE_KEY[k];
  if (h && gk && !R.atTable && C.expected && C.expected[gk] !== undefined) {
    const shown = { hp: R.hp.main, ac: R.ac.total, touch: R.touch.total, ff: R.ff.total, init: sgn(R.init.total), cmb: sgn(R.cmb.total), cmd: R.cmd.total, bab: '+' + R.bab }[k] ?? sgn(R.save[k.slice(5)].total);
    const same = String(C.expected[gk]).replace(/^\+/, '') === String(shown).replace(/^\+/, '');
    h += `<div class="small ${same ? 'ok' : 'bad'}">${same ? '✓ matches the guide' : 'Guide build says ' + esc(C.expected[gk])}</div>`;
  }
  return h;
}
/** The breakdown of the number el shows: on the sheet and in the header with what is on at the table counted in, as the number is. */
const bdOf = el => el.closest('#sheet') ? atTable(() => bdHtml(el.dataset.bd)) : bdHtml(el.dataset.bd);
const BD = {
  comp: path => petBreakdown(R.comp, path.split('.')), fam: path => petBreakdown(R.familiar, path.split('.')), pet: path => { const [cls, ...rest] = path.split('.'); return petBreakdown((R.pets || {})[cls], rest); }, // 75-pet-view.js
  abil: a => { const s = R.abil[a]; return s ? bdStat(`${a} ${abilText(s)}`, s) + `<p class="small">Modifier ${sgn(R.mod[a])} = (${s.total} − 10) ÷ 2, rounded down.</p>` : ''; },
  mod: a => R.abil[a] ? `<h3>${a} modifier ${sgn(R.mod[a])}</h3><p class="small">(score ${R.abil[a].total} − 10) ÷ 2, rounded down.</p>` : '',
  save: s => R.save[s] ? bdStat(`${{ fort: 'Fortitude', ref: 'Reflex', will: 'Will' }[s]} ${sgn(R.save[s].total)}`, R.save[s]) : '',
  savepart: arg => { const [s, col] = arg.split('.'); const S = R.save[s]; if (!S) return '';
    const ps = onParts(S, p => SAVE_COL[col](s, p)); const title = { base: 'Base save', abil: 'Ability modifier', res: 'Resistance bonus', misc: 'Other bonuses' }[col];
    return `<h3>${title}</h3>` + (ps.length ? bdTableHtml(ps, sgn(ps.reduce((t, p) => t + p.v, 0))) : '<p class="small mut">Nothing here yet.</p>'); },
  hp: () => `<h3>Hit points</h3><table class="bd">${R.hp.parts.map(p => `<tr><td>${esc(p.src)}</td><td class="n">${p.v}${p.alt != null ? ' | ' + p.alt : ''}</td></tr>`).join('')}<tr><th>RAW <span class="pill p-raw">RAW</span></th><th class="n">${R.hp.raw}</th></tr><tr><th>HOUSE RULE <span class="pill p-house">HOUSE RULE</span></th><th class="n">${R.hp.house}</th></tr>${/rolled|max/.test(R.hp.how) ? `<tr><th>${HP_WAYS[R.hp.how]}${R.hp.open && R.hp.how === 'rolled' ? ` (${R.hp.open} not rolled yet: average)` : ''}</th><th class="n">${R.hp.main}</th></tr>` : ''}</table><p class="small">On the sheet: <b>${R.hp.main}</b> (${lc(HP_WAYS[R.hp.how])}). Change it on the Class tab.</p>${R.hp.conNote ? `<p class="small">${esc(R.hp.conNote)}</p>` : ''}`,
  hpalt: () => `<h3>Other hit point methods</h3><p class="small">RAW average (each level rounded down): <b>${R.hp.raw}</b><br>House rule (each level rounded up): <b>${R.hp.house}</b><br>Average with the half point kept, rounded once at the end: <b>${R.hp.avg}</b>${R.hp.rolled != null ? `<br>Rolled: <b>${R.hp.rolled}</b>` : ''}</p>`,
  ac: () => bdStat(`AC ${R.ac.total}`, R.ac),
  touch: () => bdStat(`Touch AC ${R.touch.total}`, R.touch, null, 'Touch attacks ignore armor, shield and natural armor bonuses.'),
  ff: () => bdStat(`Flat-footed AC ${R.ff.total}`, R.ff, null, 'Flat-footed you lose your Dex bonus (a Dex penalty still counts) and dodge bonuses.'),
  actype: ty => { const ps = onParts(R.ac, p => acCol(p) === ty); const off = (R.ac.parts || []).filter(p => p.on === false && acCol(p) === ty);
    return `<h3>AC: ${ty === 'other' ? 'other bonus types' : ty}</h3>` + (ps.length || off.length ? bdTableHtml([...ps, ...off], sgn(ps.reduce((t, p) => t + p.v, 0))) : '<p class="small mut">No bonus of this type yet. Gear and buffs with an AC effect show up here (Gear & wealth tab).</p>'); },
  armor: () => `<h3>Armor limits</h3><p class="small">${R.armor ? 'Armor worn: <b>' + esc(R.armor) + ' armor</b><br>' : ''}Max Dex bonus: <b>${R.maxdex == null ? 'none' : '+' + R.maxdex}</b><br>Armor check penalty: <b>${R.acp}</b> (on Str and Dex skills)<br>Arcane spell failure: <b>${R.asf}%</b>${R.armorTraining ? `<br>Armor training ${R.armorTraining} is included.` : ''}</p>`,
  init: () => bdStat(`Initiative ${sgn(R.init.total)}`, R.init),
  bab: () => { const bs = baseAt(); const rows = held => optOn('frac') ? fracBase(held).frac.map(x => `<tr><td>${esc(x.c)} ${x.n}</td><td class="n">+${fracText(x.bab)}</td></tr>`).join('') : held.map(([c, n]) => `<tr><td>${esc(c)} ${n}</td><td class="n">+${progRow(c, n)[1]}</td></tr>`).join('');
    const its = []; for (let b = R.bab; its.length === 0 || b > 0; b -= 5) its.push('+' + b);
    return (bs.sides ? `<h3>BAB (gestalt)</h3>${bs.sides.map((sd, i) => `<table class="bd"><tr><th colspan="2">Side ${i + 1}</th></tr>${rows(sd.held)}<tr><th>Side total</th><th class="n">+${sd.bab}</th></tr></table>`).join('')}<p class="small">The better side counts: <b>+${R.bab}</b>.</p>` : `<h3>Base attack bonus</h3><table class="bd">${rows(heldClasses())}<tr><th>Total</th><th class="n">+${R.bab}</th></tr></table>`) + `<p class="small">Full attack: ${its.join('/')} (one more attack for each full +5).</p>`; },
  cmb: () => bdStat(`CMB ${sgn(R.cmb.total)}`, R.cmb),
  cmd: () => bdStat(`CMD ${R.cmd.total}`, R.cmd),
  speed: () => bdStat(`Speed ${R.speed.total} ft.`, R.speed),
  skill: n => { const s = R.skill[n]; if (!s) return ''; const vs = R.vpSub[n];
    return bdStat(`${n} ${sgn(s.total)}`, s, null, (s.cs ? 'Class skill: +3 once it has at least 1 rank.' : 'Not a class skill.') + (vs ? ` Uses ${esc(vs.perf)} (${sgn(vs.v)}).` : '')); },
  ranks: () => `<h3>Skill ranks ${R.ranksUsed} / ${R.ranksAvail.total}</h3><table class="bd"><tr><td>Class ranks per level (${esc(R.ranksAvail.perLevel)}, with Int)</td><td class="n">${R.ranksAvail.total - R.ranksAvail.fcb - R.ranksAvail.race}</td></tr>${R.ranksAvail.fcb ? `<tr><td>Favored class bonus (skill)</td><td class="n">${R.ranksAvail.fcb}</td></tr>` : ''}${R.ranksAvail.race ? `<tr><td>Race</td><td class="n">${R.ranksAvail.race}</td></tr>` : ''}<tr><th>Available</th><th class="n">${R.ranksAvail.total}</th></tr><tr><td>Spent</td><td class="n">${R.ranksUsed}</td></tr></table>${R.ranksAvail.bg ? `<p class="small">Plus ${R.ranksAvail.bg} background ranks (${R.bgUsed} spent). They pay for background skills first; what goes over them is in the normal ranks above.</p>` : ''}`,
  atk: i => { const x = R.attacks[+i]; if (!x) return ''; const first = x.its[0] === 'auto' ? 'auto-hit' : sgn(x.its[0]);
    return `<h3>${esc(x.label)}: attack</h3>` + bdTableHtml(x.parts.map(p => Object.assign({ type: '' }, p)), first, 'First attack') + (x.its.length > 1 && x.its[0] !== 'auto' ? `<p class="small">Full attack: ${x.its.map(sgn).join('/')}.</p>` : '') + (x.prof === false ? '<p class="small bad">Not proficient: −4.</p>' : ''); },
  dmg: i => { const x = R.attacks[+i]; if (!x) return ''; return `<h3>${esc(x.label)}: damage ${esc(x.dmg)}</h3>` + bdTableHtml(x.dmgParts.map(p => Object.assign({ type: '' }, p)), sgn(x.dmgParts.reduce((t, p) => t + p.v, 0)), 'Bonus on the dice') + (x.crit ? `<p class="small">Critical: ${esc(x.crit)}</p>` : ''); },
  sneak: () => `<h3>Sneak attack +${R.sneak.total}d6</h3>` + bdTableHtml(R.sneak.parts.map(p => ({ src: p.src, v: p.v + 'd6' })), R.sneak.total + 'd6'),
  cl: i => { const K = R.casterCalc[+i]; return K ? `<h3>${esc(K.ci.cls)} caster level ${K.cl}</h3>` + bdTableHtml(K.clParts.map(p => Object.assign({ type: '' }, p)), K.cl) : ''; },
  conc: i => { const K = R.casterCalc[+(i || 0)]; return K ? bdStat(`Concentration ${sgn(K.conc.total)}`, K.conc) : ''; },
  dc: arg => { const [i, s] = arg.split('.'); const K = R.casterCalc[+i]; if (!K) return ''; const fx = K.dcBase - 10 - R.mod[K.ca];
    return `<h3>Spell DC, level ${s}: ${K.dcBase + +s}</h3>` + bdTableHtml([{ src: 'Base', v: 10 }, { src: 'Spell level', v: +s }, { src: K.ca + ' modifier', v: R.mod[K.ca] }, ...(fx ? [{ src: 'Effects on all spell DCs', v: fx }] : [])], K.dcBase + +s) +
      (Object.keys(K.dcSchool).length ? `<p class="small">Add for its school or the spell: ${Object.entries(K.dcSchool).map(([sc, v]) => esc(sc) + ' ' + sgn(v)).join(', ')} (Spell Focus, traits and the like).</p>` : ''); },
  spd: arg => { const [i, s] = arg.split('.'); const K = R.casterCalc[+i]; const d = K && K.spd[s]; if (!d) return '';
    if (typeof d.total === 'string') return `<h3>Level ${s} spells: ${esc(d.total)}</h3><p class="small">Cantrips and orisons can be cast at will once known or prepared.</p>`;
    return `<h3>Level ${s} spells per day: ${d.total}</h3>` + bdTableHtml([{ src: `${K.ci.cls} table (caster level ${K.ci.lv})`, v: d.base }, ...(d.bonus ? [{ src: `Bonus spells (${K.ca} ${R.abil[K.ca].total})`, v: d.bonus }] : []), ...(d.dom ? [{ src: cap(K.slotLabel || 'domain') + ' slot', v: d.dom }] : [])], d.total) +
      (s > 0 && !d.bonus ? `<p class="small">Bonus spells at this level start at ${K.ca} ${10 + 2 * +s}.</p>` : ''); },
  wealth: () => `<h3>Wealth</h3><table class="bd"><tr><td>Market value of gear</td><td class="n">${gp(R.wealth.market)}</td></tr><tr><td>Paid (crafted at half, found free)</td><td class="n">${gp(R.wealth.paid)}</td></tr><tr><td>Sells for (half of market)</td><td class="n">${gp(R.wealth.sell)}</td></tr>${R.wealth.feats ? `<tr><td>Bought feats (Gambit house rule)</td><td class="n">${gp(R.wealth.feats)}</td></tr>` : ''}<tr><td>Budget (wealth by level)</td><td class="n">${gp(R.wealth.budget)}</td></tr><tr><th>Unspent</th><th class="n">${gp(R.wealth.left)}</th></tr></table>`,
  wbl: () => { // two columns of ten levels, so the whole table fits a hover tip and a phone
    const cell = lv => { const own = lv === C.level ? 'own' : ''; return `<td class="${own}">${lv}</td><td class="n ${own}">${gp(usualWealth(purseClass(C.cls, lv), lv))}</td>`; };
    return `<h3>Recommended gold by level</h3><table class="bd wbl"><tr>${'<th>Level</th><th class="n">Gold</th>'.repeat(2)}</tr>${Array.from({ length: 10 }, (_, i) => `<tr>${cell(i + 1)}${cell(i + 11)}</tr>`).join('')}</table>
    <p class="small mut">What all your gear together should be worth (Core Rulebook table 12-4). Level 1 is the average starting gold of your class.${optOn('abp') ? ' From level 2 on it is halved, because automatic bonus progression is on.' : ''}</p>`; },
  rp: () => { const t = rpTotal(); return `<h3>Race points ${t.tot} / ${raceLimit()}</h3>` + bdTableHtml(t.parts.map(([n, v]) => ({ src: n, v: rpText(v) })), rpTotalText(t)); }
};

/* Hover tip: shows bdHtml for [data-bd], or the plain text of [data-tip]. Also on keyboard focus (sheet numbers are
   focusable), so Tab through the sheet reads every breakdown. Escape hides it. Click still pins the breakdown in
   the panel beside the tab. */
const TIP = { el: null, on: null };
function tipShow(t) {
  const html = t.dataset.bd ? bdOf(t) : t.dataset.tip ? `<p class="small">${esc(t.dataset.tip)}</p>` : '';
  if (!html) return tipHide();
  const el = TIP.el || (TIP.el = Object.assign(document.createElement('div'), { id: 'tip', role: 'tooltip' }));
  if (!el.isConnected) document.body.appendChild(el);
  el.innerHTML = html; el.hidden = false; TIP.on = t;
  const r = t.getBoundingClientRect(), w = el.offsetWidth, hgt = el.offsetHeight, vw = innerWidth, vh = innerHeight;
  let x = r.left + r.width / 2 - w / 2, y = r.bottom + 6;
  if (y + hgt > vh - 6) y = Math.max(6, r.top - hgt - 6);
  el.style.left = Math.max(6, Math.min(vw - w - 6, x)) + 'px'; el.style.top = y + 'px';
}
function tipHide() { if (TIP.el) TIP.el.hidden = true; TIP.on = null; }
document.addEventListener('mouseover', e => { const t = e.target.closest('[data-bd],[data-tip]'); if (t && t.dataset.bd !== '' && t !== TIP.on) tipShow(t); else if (!t && TIP.on) tipHide(); });
document.addEventListener('focusin', e => { const t = e.target.closest && e.target.closest('[data-bd],[data-tip]'); if (t && t.dataset.bd !== '') tipShow(t); else tipHide(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && TIP.on) tipHide(); });
addEventListener('scroll', tipHide, true);
