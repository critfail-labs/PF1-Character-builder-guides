/* ---------- Race tab ----------
   Every racial quality row shows: what it requires, what the builder applies to your numbers,
   and the rule paragraph from the reference files. Ability modifiers are chosen through
   dropdowns that can only produce the pattern the chosen quality allows. */
const sizeSummary = (size, withAbil = true) => {
  const s = SIZES[size] || [0, 0]; const parts = [];
  if (s[0]) parts.push(`AC ${sgn(s[0])}, attack ${sgn(s[0])}`);
  if (s[1]) parts.push(`CMB/CMD ${sgn(s[1])}`);
  const fx = sizeEffectsFor(size, withAbil).join('; ');
  if (fx) parts.unshift(fxSummary(fx));
  return parts.join(', ') || 'no size modifiers';
};
const speedFeet = n => { const m = /base speed of (\d+) feet/.exec(rbOptText(RB.speedText, n)); return m ? +m[1] : null; };
function abilQSummary(q) {
  const spec = ABILQ_SPEC[q]; if (!spec) return '';
  const lab = sl => sl.all === 'X' ? `${sgn(sl.v)} to all of one type` : sl.all === 'other0' ? `${sgn(sl.v)} to all of the other type` : sgn(sl.v) + (sl.pool === 'P' ? ' physical' : sl.pool === 'M' ? ' mental' : sl.pool === 'X' ? ' (chosen type)' : sl.pool === 'Y' ? ' (other type)' : ' any');
  return spec.slots.map(lab).join(', ');
}
function ensureAbilPick() {
  const r = raceForm(); if (!r.abilQ || (!customRace() && !pointsOn())) return;
  if (!r.abilPick || r.abilPick.q !== r.abilQ) {
    const solved = abilQSolve(r.abilQ, r.abilMods);
    r.abilPick = Object.assign({ q: r.abilQ, grp: 'P', s: [] }, solved || {}, { q: r.abilQ });
    r.abilPick.custom = !solved && ABIL.some(a => +r.abilMods[a]); // saved numbers that fit no pattern: keep them until a pick changes
  }
}
function syncAbilMods() {
  const r = raceForm(); const pk = r.abilPick; if (!pk) return;
  const spec = ABILQ_SPEC[r.abilQ]; if (!spec) return;
  // drop picks that are no longer valid (wrong group or duplicates)
  const seen = new Set();
  pk.s = spec.slots.map((sl, i) => { if (sl.all) return ''; const a = pk.s[i]; if (!a || !slotPool(sl, pk.grp || 'P').includes(a) || seen.has(a)) return ''; seen.add(a); return a; });
  // fill a slot automatically when only one score is left for it
  spec.slots.forEach((sl, i) => { if (sl.all || pk.s[i]) return; const left = slotPool(sl, pk.grp || 'P').filter(a => !pk.s.includes(a)); if (left.length === 1) pk.s[i] = left[0]; });
  pk.custom = false;
  r.abilMods = abilQApply(r.abilQ, pk);
}
function qualityInfo({ req, reqOk = true, applies, text, ruleName }) {
  return `<div class="qinfo small">${req ? `<div class="${reqOk ? '' : 'bad'}"><b>Requires:</b> ${esc(req)}${reqOk ? '' : ' ✗'}</div>` : ''}<div><b>Changes:</b> ${applies}</div>${text ? `<details><summary>Rule text</summary><p>${esc(text)}</p>${ruleName ? ruleLink('rb', ruleName, 'Full rule') : ''}</details>` : ''}</div>`;
}
function raceCustomView(R) {
  const r = raceForm(), P = raceFormPath(), std = pointsOn() ? ownRace(C.race.std) : null; ensureAbilPick(); // std: a standard race opened up (19-race-points.js); '' keeps its own quality
  const own = (k, list, sz) => std ? [['', `${C.race.std}: ${std.quals[k].label} (${rpText(std.quals[k].rp)})`], ...list] : list, kept = `<div class="qinfo small mut">As the ${esc(lc(C.race.std))} has it. Pick another one to change it.</div>`;
  const rp = rpTotal(); const lim = raceLimit(); const typeNow = r.type || (std && std.quals.type.name) || '', sizeNow = r.size || (std && std.quals.size.label) || '';
  const PT = powerTable(); const pw = PT[r.power] || { max: Infinity, perCat: POWER_MAX_PER_CAT[r.power] || 5 };
  const perCat = {}; [...ownAs(), ...r.traits].forEach(t => { const d = RB.traits.get(lc(t.n)); if (d && d.gambit) return; const c = d ? d.cat : '?'; perCat[c] = (perCat[c] || 0) + 1; });
  const maxCat = pw.perCat || POWER_MAX_PER_CAT[r.power] || 5;
  // Type
  const ti = typeInfo(typeNow) || { bullets: [], senses: [], rp: 0 };
  const typeOk = ti.rp < (pw.max === Infinity ? Infinity : pw.max) || pw.max === Infinity;
  const typeOpts = RB.types.filter(t => bookFits(t) || t.n === typeNow).map(t => { const x = typeInfo(t.n); const okP = pw.max === Infinity || t.rp < pw.max; return [t.n, `${t.n} (${t.rp} RP)${x.senses.length ? ': ' + x.senses.join(', ') : ''}${t.only ? ` (${t.only})` : ''}${okP ? '' : ' (needs a higher power level)'}`]; });
  const subNeed = !std && r.type === 'Humanoid' && !String(r.subtype || '').trim();
  const typeRow = qualityInfo({
    req: `${pw.max === Infinity ? 'any type at monstrous power' : `a type costing less than ${pw.max} RP at ${r.power} power`}${typeNow === 'Humanoid' ? '; humanoids need at least one subtype' : ''}${ti.pre ? '; ' + ti.pre : ''}`, reqOk: typeOk && !subNeed,
    applies: (ti.senses.length ? `grants ${ti.senses.map(esc).join(', ')} at no extra RP (doesn't count toward the senses limit). ` : '') + (ti.bullets.filter(b => !/racial trait/.test(b)).map(esc).join(' ') || 'no other changes') + (ti.fx ? ' Immunities are applied.' : '') + ' <span class="mut">(not used in the numbers; type matters for prerequisites and spells that target types)</span>',
    text: rbBody(ti.text || '').replace(/^Source [^\n]+\n/, ''), ruleName: 'Type Quality'
  });
  // Size
  const sz = RB.sizes.find(x => x.n === sizeNow) || {};
  const typeSize = (ti.sizes || []).includes(sizeNow); // a Gambit type that qualifies all the same (22-gambit-races.js)
  const sizeReqOk = !sz.pre || typeSize || (sizeNow === 'Large' ? !(typeNow === 'Humanoid' && !/giant/i.test(r.subtype || '')) : sizeNow === 'Tiny' ? /aberration|construct|dragon|fey|outsider|plant/i.test(typeNow) : true);
  const sizeRow = qualityInfo({ req: (sz.pre || '') + (typeSize ? `; ${typeNow} qualifies too (Gambit house rule)` : ''), reqOk: sizeReqOk, applies: esc(sizeSummary(r.size)) + ' <span class="mut">(applied to your numbers)</span>', text: rbOptText(RB.sizeText, r.size), ruleName: 'Size Quality' });
  // Speed
  const ft = speedFeet(r.speed);
  const speedRow = qualityInfo({ applies: `base speed ${ft ?? '?'} ft. <span class="mut">(applied)</span>` + (r.speed === 'Slow Speed' && sizeNow === 'Medium' ? '; Medium + slow: speed is never reduced by armor or encumbrance' : ''), text: rbOptText(RB.speedText, r.speed), ruleName: 'Base Speed Quality' });
  // Ability modifiers
  const aq = RB.abilQ.find(x => x.n === r.abilQ) || {};
  const spec = ABILQ_SPEC[r.abilQ]; const pk = r.abilPick;
  const aqText = rbOptText(RB.abilText, r.abilQ);
  const aqReq = rbPrereq(aqText) || (aq.pre ? aq.pre.split(';')[0] : '');
  const aqReqOk = r.abilQ === 'Advanced' ? r.power !== 'standard' : r.abilQ === 'Human Heritage' ? /human/i.test(r.subtype || '') : true;
  let guided = '';
  if (spec) {
    guided = `<div class="row small" style="margin-top:4px">${spec.group ? `<label>Type ${sel(P + '.abilPick.grp', [['P', 'Physical (Str, Dex, Con)'], ['M', 'Mental (Int, Wis, Cha)']])}</label>` : ''}${spec.slots.map((sl, i) => {
      if (sl.all === 'X') return `<span class="chip">${sgn(sl.v)} ${GRP[pk.grp || 'P'].join(', ')}</span>`;
      if (sl.all === 'other0') { const a0 = pk.s[0]; return `<span class="chip">${sgn(sl.v)} ${a0 ? GRP[PHYS.includes(a0) ? 'M' : 'P'].join(', ') : 'all of the other type'}</span>`; }
      const pool = slotPool(sl, pk.grp || 'P'); const taken = pk.s.filter((a, j) => j !== i && a);
      return `<label>${esc(slotLabel(sl, pk.grp || 'P'))} ${sel(P + '.abilPick.s.' + i, [['', '—'], ...pool.filter(a => !taken.includes(a)).map(a => [a, a])])}</label>`;
    }).join('')}</div>`;
  }
  const done = spec && abilQComplete(r.abilQ, pk);
  const result = ABIL.filter(a => +r.abilMods[a]).map(a => `${a} ${sgn(+r.abilMods[a])}`).join(', ');
  const status = pk && pk.custom ? `<div class="bad small">Saved numbers (${esc(result)}) don't fit ${esc(r.abilQ)}. Choose above to replace them.</div>` : done ? `<div class="ok small">✓ ${esc(result)}</div>` : `<div class="warn small">Choose ${spec ? spec.slots.filter((sl, i) => !sl.all && !(pk && pk.s[i])).length : ''} more score(s) above.</div>`;
  const abilRow = qualityInfo({ req: aqReq, reqOk: aqReqOk, applies: `${esc(abilQSummary(r.abilQ))}. Racial bonuses count for trait prerequisites${r.abilQ === 'Human Heritage' ? ' (except this one)' : ''}. <span class="mut">(applied)</span>`, text: rbBody(aqText), ruleName: 'Ability Score Quality' });
  // Languages
  const subRec = RB.subs.find(x => x.n === r.special);
  const specialRow = subRec ? qualityInfo({ req: 'any type except construct and undead; a humanoid also picks another subtype for its other half', reqOk: !/^(construct|undead)$/i.test(typeNow),
    applies: 'immunities and traits listed in the rule text <span class="mut">(not used in the numbers; check them with your GM)</span>', text: subRec.text, ruleName: 'Special Subtypes' }) : '';
  const langRow = qualityInfo({ applies: esc(rbOptText(RB.langText, r.lang) || 'see rule'), text: '', ruleName: 'Language Quality' });

  const keptAbil = std && !r.abilQ, rpCell = i => rp.parts[i][1] == null ? '<span class="warn small">no listed price</span>' : rp.parts[i][1];
  const row = (label, rule, control, rpv, info) => `<tr><td>${label} ${rule ? ruleLink('rb', rule, '?') : ''}</td><td>${control}${info}</td><td class="n">${rpv}</td></tr>`;
  let h = `<div class="cols"><div><div class="card"><h2>Racial qualities ${ruleLink('rb', 'Creating a New Race', 'power levels')}</h2>
   <div class="row"><label>Power level ${sel(P + '.power', ['standard', 'advanced', 'monstrous'].map(p => [p, `${p}${PT[p] ? ` (${PT[p].min}${PT[p].max === Infinity ? '+' : '–' + PT[p].max} RP, ${PT[p].perCat} traits per category)` : ''}`]))}</label>${std ? '' : `<label>RP limit ${inp('race.rpLimit', 'number', 'style="width:60px"')}</label>`}</div>
   <p class="hint">Power level sets which traits you can buy (standard, advanced, monstrous tiers), how many per category, and which types are allowed.${std ? ` Each quality stays the ${esc(lc(C.race.std))}'s own until you pick another one.` : ' 25 RP is the starting limit here; ask your GM.'}</p>
   <table class="qual"><tr><th>Quality</th><th>Choice and what it does</th><th class="n">RP</th></tr>
   ${row('Type', 'Type Quality', `${sel(P + '.type', own('type', typeOpts))} subtype ${inp(P + '.subtype', 'text', 'style="width:140px" placeholder="e.g. human, giant"')}`, rpCell(0), std && !r.type ? kept : typeRow)}
   ${RB.subs.length ? row('Special subtype', 'Special Subtypes', sel(P + '.special', [['', 'None'], ...RB.subs.map(x => [x.n, `${x.n} (${x.rp} RP)`])]), (RB.subs.find(x => x.n === r.special) || {}).rp || 0, specialRow) : ''}
   ${row('Size', 'Size Quality', sel(P + '.size', own('size', RB.sizes.map(t => [t.n, `${t.n} (${t.rp} RP): ${sizeSummary(t.n)}`]))), rpCell(1), std && !r.size ? kept : sizeRow)}
   ${row('Base speed', 'Base Speed Quality', sel(P + '.speed', own('speed', RB.speeds.map(t => [t.n, `${t.n} (${t.rp} RP): ${speedFeet(t.n) ?? '?'} ft.`]))), rpCell(2), std && !r.speed ? kept : speedRow)}
   ${row('Ability modifiers', 'Ability Score Quality', sel(P + '.abilQ', own('abil', RB.abilQ.map(t => [t.n, `${t.n} (${t.rp} RP): ${abilQSummary(t.n)}`]))) + (keptAbil ? '' : guided + status), rpCell(3), keptAbil ? kept : abilRow)}
   ${row('Languages', 'Language Quality', sel(P + '.lang', own('lang', RB.langs.map(t => [t.n, `${t.n} (${t.rp} RP)`]))), rpCell(4), std && !r.lang ? kept : langRow)}
   </table></div>
  <div class="card"><h2>RP total: <span class="${rp.tot > lim ? 'bad' : rp.tot === lim ? 'ok' : 'warn'}">${rp.tot} / ${lim}</span></h2>
   ${rp.open ? `<div class="issue">${rp.open} part${rp.open > 1 ? 's have' : ' has'} no listed price and count${rp.open > 1 ? '' : 's'} as 0. Agree on a price with your GM${ownRows().some(x => !x.listed) ? ' and type it next to the trait' : ''}.</div>` : ''}
   ${rp.tot > lim ? '<div class="issue bad">Over the RP limit.</div>' : rp.tot < lim ? `<div class="issue">${lim - rp.tot} RP unspent.</div>` : '<div class="issue ok">Exactly at the limit.</div>'}
   <table class="bd">${rp.parts.map(p => `<tr><td>${esc(p[0])}</td><td class="n">${p[1] ?? '<span class="warn small">no price</span>'}</td></tr>`).join('')}</table>
   <p class="small">Traits per category (max ${maxCat} at ${r.power}): ${Object.entries(perCat).map(([c, n]) => `<span class="${n > maxCat ? 'bad' : ''}">${esc(c)} ${n}</span>`).join(' · ') || '—'}</p>
  </div></div><div>
  <div class="card"><h2>Racial traits</h2>`;
  if (std) h += ownRowsHtml();
  h += rbtBrowser(r, perCat, maxCat);
  if (r.traits.length || !std) h += `${std ? '<h3>Bought traits</h3>' : ''}<table style="margin-top:8px"><tr><th>Trait</th><th class="n">RP</th><th>Builder applies (editable)</th><th></th></tr>`;
  const costs = raceTraitCost(r.traits, ownAs()), says = raceWording();
  r.traits.forEach((t, i) => {
    const d = RB.traits.get(lc(t.n)); const tierBad = d && !TIER_OK[r.power].includes(d.tier);
    const pre = d ? rbTraitPre(d) : '';
    h += `<tr><td>${d ? `<a class="rl" data-rbt="${esc(d.n)}">${esc(t.n)}</a>` : esc(t.n)}${t.param ? ' (' + esc(t.param) + ')' : ''}${onlyNote(d)} <span class="small mut">${esc(d ? d.cat : '?')}</span>${tierBad ? ` <span class="bad small">${d.tier} trait not allowed at ${r.power}</span>` : ''}
      ${d ? `<div class="small">${esc(rbTraitBenefit(d).slice(0, 220))}${rbTraitBenefit(d).length > 220 ? '…' : ''}</div>` : ''}${pre ? `<div class="small warn">Requires: ${esc(pre)}</div>` : ''}</td>
      <td class="n">${costs[i]}</td><td>${inp(`${P}.traits.${i}.effect`, 'text', `style="width:180px" placeholder="${rbAuto(t.n) ? 'see below' : 'no number changes'}"`)}${t.effect ? `<div class="small mut">${fxSummary(says(t.n, t.effect))}</div>` : ''}${rbAuto(t.n) ? `<div class="small ok">Automatic: ${esc(rbAuto(t.n))}</div>` : ''}${rbParamHtml(t, i)}${r.traits.findIndex(x => x.n === t.n) === i ? racePicksHtml(t.n) : ''}</td><td><button class="btn x" data-del="${P}.traits" data-i="${i}">×</button></td></tr>`;
  });
  if (r.traits.length || !std) h += '</table>';
  h += `${racePicksHtml()}<p class="hint">"Builder applies" is the short effect the calculator uses, filled in from the rule text when the wording is simple (<code>saves racial +2</code>, <code>skill:Stealth racial +4</code>, <code>init +2</code>, <code>AC natural +1</code>). Blank means the trait doesn't change a number on the sheet, or needs a ruling. Check them.</p></div></div></div>`;
  return h;
}
/* The race's own traits in race points: take one away, put it back, or price one the books don't. */
function ownRowsHtml() {
  const race = C.race.std, rows = ownRows(), is = x => x.as.map(a => a.n + (a.param ? ` (${a.param})` : '')).join(', ');
  const tr = x => { const gone = x.off && !x.by, name = `<a class="rl" data-rtrait="${esc(race + '|' + x.n)}">${esc(x.n)}</a>`;
    const price = x.by ? '' : x.listed ? x.rp : `<input type="number" data-own-rp="${esc(x.n)}" value="${esc(x.rp ?? '')}" placeholder="?" style="width:52px" aria-label="Race points for ${esc(x.n)}, no listed price" title="No listed price: type what your GM says">`;
    return `<tr><td>${gone || x.by ? `<span class="strike">${name}</span>` : name}${x.by ? ` <span class="small mut">swapped for ${esc(x.by)}</span>` : is(x) && is(x) !== x.n ? ` <span class="small mut">${esc(is(x))}</span>` : ''}${x.listed || x.by ? '' : ' <span class="small warn">no listed price</span>'}</td><td class="n">${gone ? `<span class="mut">${x.listed ? x.rp : ''}</span>` : price}</td><td>${x.by ? '' : `<button class="btn${gone ? '' : ' x'}" data-act="${gone ? 'ownBack' : 'ownDrop'}" data-n="${esc(x.n)}" ${gone ? '' : `title="Take away ${esc(x.n)}" aria-label="Take away ${esc(x.n)}"`}>${gone ? 'Put back' : '×'}</button>`}</td></tr>`; };
  const alts = (C.race.alts || []).map(a => { const p = altPoints(a.n); return `<tr><td><a class="rl" data-rtrait="${esc(race + '|' + a.n)}">${esc(a.n)}</a> <span class="small mut">alternate trait, keeps the points of ${esc(p.for.join(', ') || 'what it replaces')}</span></td><td class="n">${p.rp ?? '?'}</td><td><button class="btn x" data-act="raceAlt" data-n="${esc(a.n)}" title="Swap back" aria-label="Swap back ${esc(a.n)}">×</button></td></tr>`; });
  return `<h3>${esc(race)} traits</h3><table class="ownrace"><tr><th>Trait</th><th class="n">RP</th><th></th></tr>${rows.map(tr).join('')}${alts.join('')}</table>${rows.length ? '' : '<p class="small mut">This race has no traits of its own besides its qualities.</p>'}<h3>Add traits</h3>`;
}
/** The switch on the race card: off, a box for the points and the button; on, the total and the way back. */
function racePointsBar(s) {
  if (!s) return ''; const own = ownRace(s.n), kept = C.race.points && !C.race.points.on && pointsChanged();
  if (pointsOn()) { const t = rpTotal(), lim = raceLimit();
    return `<div class="row"><label>Race points ${inp('race.points.limit', 'number', 'style="width:64px" min="0"')}</label> <b class="${t.tot > lim ? 'bad' : 'ok'}">${esc(rpTotalText(t))} used</b> <button class="btn" data-act="racePointsOff">Back to the normal ${esc(lc(s.n))}</button></div><p class="hint">Still counts as ${/^[aeiou]/i.test(s.n) ? 'an' : 'a'} ${esc(lc(s.n))} for feats, favored class bonuses and everything else that asks for the race. ${own.total != null ? `Unchanged it costs ${own.total} RP, as printed in the Advanced Race Guide.` : 'The Advanced Race Guide prints no breakdown for this race: a trait has a price where the race builder sells the same one.'}</p>`; }
  return `<div class="row"><label>Race points <input type="number" id="racePtsAsk" value="${+(C.race.points && C.race.points.limit) || 25}" min="0" style="width:64px"></label><button class="btn pri" data-act="racePointsOn">Enable race points</button> <span class="small mut">${kept ? 'Brings back your changes to this race.' : `Take ${esc(lc(s.n))} traits away and add others. ${own.total != null ? `As ${s.gambit ? 'written' : 'printed'} it costs ${own.total} RP.` : ''}`}</span></div>`;
}
/* Racial trait browser: one collapsible section per category (ability score, defense, offense…) and one search box
   over all of them. Typing filters rows in place (no re-render) and opens the sections that have matches. */
const RBT_OPEN = new Set();
let RBT_Q = '';
// Cost label for a trait in the browser: fixed RP, or the spell-like ability's range
const rbCostLabel = t => { const sp = repeatRule(t.n).spell; return sp ? `${Math.max(sp.floor, sp.lo * sp.mult)}–${sp.hi * sp.mult} RP` : `${t.rp} RP`; };
const TIER_POWER = { Standard: 'standard', Advanced: 'advanced', Monstrous: 'monstrous' };
function rbtBrowser(r, perCat, maxCat) {
  const count = {}; for (const t of [...ownAs(), ...r.traits]) count[lc(t.n)] = (count[lc(t.n)] || 0) + 1;
  const byCat = new Map(RB.cats.map(c => [c, []]));
  // Every trait is listed; ones above the power level are greyed out with a button to raise it, so a search always finds them
  for (const t of RB.traits.values()) if (bookFits(t)) (byCat.get(t.cat) || byCat.set(t.cat, []).get(t.cat)).push(t);
  let h = `<input id="rbtq" value="${esc(RBT_Q)}" placeholder="Search all racial traits (name, category or what it does)…" style="width:100%" autocomplete="off" aria-label="Search racial traits"><div id="rbtCats">`;
  const l = lc(RBT_Q.trim()); const hit = (t, cat) => lc(t.n + ' ' + cat + ' ' + rbTraitBenefit(t)).includes(l);
  for (const [cat, list] of byCat) {
    if (!list.length) continue; list.sort((a, b) => (a.rp ?? 0) - (b.rp ?? 0) || a.n.localeCompare(b.n));
    const n = perCat[cat] || 0; const any = !l || list.some(t => hit(t, cat));
    const open = list.filter(t => TIER_OK[r.power].includes(t.tier)).length;
    h += `<details class="rbcat" data-cat="${esc(cat)}" ${(l ? any : RBT_OPEN.has(cat)) ? 'open' : ''} ${any ? '' : 'hidden'}><summary><b>${esc(cat)}</b> <span class="small mut">${open} traits${open < list.length ? ` (+${list.length - open} at a higher power level)` : ''}</span>${n ? ` <span class="small ${n > maxCat ? 'bad' : n === maxCat ? 'ok' : ''}">${n} taken${n >= maxCat ? ' (category full)' : ''}</span>` : ''}</summary><table class="small">`;
    for (const t of list) {
      const ben = rbTraitBenefit(t); const k = count[lc(t.n)] || 0; const rule = repeatRule(t.n); const pre = rbTraitPre(t);
      const locked = !TIER_OK[r.power].includes(t.tier);
      const full = n >= maxCat ? ' title="This category is full at this power level"' : '';
      const btn = locked ? `<button class="btn" data-act="rbtPower" data-p="${TIER_POWER[t.tier]}" title="${esc(t.tier)} trait: switch the race to ${TIER_POWER[t.tier]} power level">Needs ${TIER_POWER[t.tier]}</button>`
        : k === 0 ? `<button class="btn" data-act="rbtAdd" data-n="${esc(t.n)}"${full}>Add</button>`
        : k < rule.max ? `<span class="ok">✓${k > 1 ? ' ×' + k : ''}</span> <button class="btn" data-act="rbtAdd" data-n="${esc(t.n)}"${full} title="Take it again${rule.spell ? ' (another spell)' : `: ${rbPickCost(t.n, k + 1, {})} RP`}">+1 more</button>`
        : `<span class="ok">✓ taken${k > 1 ? ' ×' + k : ''}</span>`;
      const rep = rule.max > 1 ? ` <span class="mut">(${rule.max >= 9 ? 'repeatable' : `up to ${rule.max}×`}${rule.step ? ', +' + rule.step + ' RP each extra' : rule.extra ? ', ' + rule.extra + ' RP each extra' : ''})</span>` : '';
      h += `<tr data-s="${esc(lc(t.n + ' ' + cat + ' ' + ben))}"${locked ? ' class="mut" style="opacity:.6"' : ''} ${!l || hit(t, cat) ? '' : 'hidden'}><td>${btn}</td><td><a class="rl" data-rbt="${esc(t.n)}">${esc(t.n)}</a>${onlyNote(t)}</td><td class="n">${rbCostLabel(t)}</td><td class="mut">${t.tier === 'Standard' ? '' : esc(t.tier)}</td><td>${esc(briefText(ben, 120))}${rep}${pre ? ` <span class="warn">Requires: ${esc(pre)}</span>` : ''}</td></tr>`;
    }
    h += '</table></details>';
  }
  return h + '</div><p class="hint">Click a trait name for its full text. Taken traits are listed below. Greyed-out traits need a higher power level.</p>';
}
function rbtFilter(q) {
  RBT_Q = q; const l = lc(q.trim());
  for (const d of document.querySelectorAll('#rbtCats details')) {
    let any = false; for (const tr of d.querySelectorAll('tr[data-s]')) { const ok = !l || tr.dataset.s.includes(l); tr.hidden = !ok; any = any || ok; }
    d.hidden = !!l && !any; d.open = l ? any : RBT_OPEN.has(d.dataset.cat);
  }
}
document.addEventListener('input', e => { if (e.target.id === 'rbtq') rbtFilter(e.target.value); });
document.addEventListener('keydown', e => { if (e.target.id === 'rbtq' && e.key === 'Enter') { e.preventDefault(); (document.querySelector('#rbtCats tr[data-s]:not([hidden]) [data-act="rbtAdd"]') || document.querySelector('#rbtCats tr[data-s]:not([hidden]) [data-act="rbtPower"]'))?.click(); } });
document.addEventListener('toggle', e => { const d = e.target; if (d.classList && d.classList.contains('rbcat') && !RBT_Q.trim()) { if (d.open) RBT_OPEN.add(d.dataset.cat); else RBT_OPEN.delete(d.dataset.cat); } }, true);
document.addEventListener('click', e => { const b = e.target.closest('[data-act="rbtPower"]'); if (b) { raceForm().power = b.dataset.p; render(); } });
document.addEventListener('click', e => {
  const t = e.target.closest('[data-act="rbtAdd"]'); if (!t) return;
  const d = RB.traits.get(lc(t.dataset.n)); if (!d) return;
  const k = builtCount(d.n) + 1;
  raceForm().traits.push(Object.assign({ n: d.n, param: '', effect: rbPickEffect(d, k) }, repeatRule(d.n).spell ? { lvl: '' } : {})); render();
  if (RBT_Q) document.getElementById('rbtq')?.focus({ preventScroll: true });
});
// What a taken pick names: a skill, an energy type, a spell (with its level, which sets the RP)…
function rbParamHtml(t, i) {
  const rule = repeatRule(t.n); if (!rule.param) return '';
  if (!rule.spell) return `<br><span class="small">${esc(rule.param)} ${t.n === 'Skill Bonus' ? sel(`${raceFormPath()}.traits.${i}.param`, [['', 'choose a skill…'], ...allSkillNames().sort()], 'style="max-width:180px"') : rule.param === ENERGY ? sel(`${raceFormPath()}.traits.${i}.param`, [['', 'choose…'], ...new Set([...ENERGY_NAMES, t.param].filter(Boolean))], `aria-label="Energy for ${esc(t.n)}"`) : inp(`${raceFormPath()}.traits.${i}.param`, 'text', 'style="width:140px"')}</span>`;
  const sp = rule.spell; const id = `slaList${sp.lo}${sp.hi}`;
  datalist(id, 'v1', () => D.spells.map(x => [x.n, slaLevel(x.n)]).filter(([, L]) => L != null && L >= sp.lo && L <= sp.hi).sort((a, b) => a[1] - b[1] || a[0].localeCompare(b[0])).map(([n, L]) => `<option value="${esc(n)}" label="level ${L}">`).join(''));
  const auto = slaLevel(t.param); const L = t.lvl !== '' && t.lvl != null ? +t.lvl : auto;
  const bad = L != null && (L < sp.lo || L > sp.hi);
  return `<br><span class="small">spell ${inp(`${raceFormPath()}.traits.${i}.param`, 'text', `style="width:150px" list="${id}" placeholder="level ${sp.lo}–${sp.hi} spell"`)} level ${inp(`${raceFormPath()}.traits.${i}.lvl`, 'number', `style="width:44px" min="0" max="9" placeholder="${auto ?? ''}"`)}</span>
    <div class="small ${bad ? 'bad' : 'mut'}">${bad ? `Needs a level ${sp.lo}–${sp.hi} spell. ` : ''}${L == null ? 'Pick a spell to set the cost. ' : ''}Costs ${sp.mult > 1 ? sp.mult + ' × ' : ''}the spell's level${sp.floor ? ` (at least ${sp.floor} RP)` : ''}; the spell can't attack a creature or deal damage. Level is the lowest on any class list; type one to change it.</div>`;
}
const rbTraitPre = d => { const p = String(d.pre || ''); const x = p.split(/; (?:Benefit|Weakness)/)[0]; return x && x !== 'None' && !/^None/.test(x) ? x : ''; };
const rbTraitBenefit = d => String(d.text || '').replace(new RegExp('^[^\\n]*' + RB_HEAD + ':?\\s*'), '').replace(/^Prerequisites?: [^;]+;\s*/, '').replace(/^(Benefits?|Weakness): /, '').trim();
/* Standard race traits, each with its rules text on hover (click for all of it); a trait an alternate replaces is struck. */
function stdTraitList(s, rep) {
  const recs = raceTraitsOf(s.n).filter(t => t.kind === 'standard');
  return (s.traits || []).map(n => { const r = recs.find(t => lc(t.n) === lc(n)); const by = rep.get(lc(n)); const label = by ? `<span class="strike">${esc(n)}</span> <span class="mut">(${by === PTS ? 'taken away' : `replaced by ${esc(by)}`})</span>` : esc(n);
    return r ? `<a class="rl" data-rtrait="${esc(s.n + '|' + r.n)}" data-tip="${esc(briefText(r.text, 260))}">${label}</a>` : label; }).join(' · ');
}
/* Alternate racial traits: tick to take one. Each replaces the standard traits it names (stdReplaced, 30-calc.js); its
   effect is read from its text where the wording is simple and can be edited. All are ASK YOUR GM. */
function raceAltCard(s) {
  if (!s) return '';
  const alts = raceTraitsOf(s.n).filter(t => t.kind === 'alternate'); const mine = C.race.alts || [];
  if (!alts.length) return `<div class="card"><h2>Alternate racial traits</h2><p class="small mut">None listed for ${esc(s.n)} in the reference files.</p></div>`;
  const clash = new Map(); for (const a of mine) for (const r of (altRec(s.n, a.n) || {}).repl || []) clash.set(lc(r), (clash.get(lc(r)) || 0) + 1);
  let h = `<div class="card"><h2>Alternate racial traits <span class="pill p-ask">ASK YOUR GM</span></h2>
   <p class="small">${alts.length} for ${esc(s.n)}. Each one replaces the standard traits it lists; ask your GM before taking one. Ticked traits swap out what they replace: a replaced bonus feat or Skilled trait stops giving its feat slot or ranks, a trait that grants a feat adds it on the Feats tab, and one that changes the race's ability modifiers gives its own (choose them under the race, where the trait leaves a choice).</p>`;
  const says = raceWording(); if (mine.length) h += `<table class="small"><tr><th>Taken</th><th>Replaces</th><th>Effect (mini-format)</th><th></th></tr>${mine.map((a, i) => { const r = altRec(s.n, a.n); const bad = ((r && r.repl) || []).filter(x => clash.get(lc(x)) > 1);
    return `<tr><td><a class="rl" data-rtrait="${esc(s.n + '|' + a.n)}">${esc(a.n)}</a></td><td>${esc(((r && r.repl) || []).join(', '))}${bad.length ? ` <span class="bad">also replaced by another trait you took</span>` : ''}</td><td>${inp(`race.alts.${i}.effect`, 'text', 'style="width:240px" placeholder="nothing automatic"')}${a.effect ? ` <span class="mut">${fxSummary(says(a.n, a.effect))}</span>` : ''}${raceFeatAuto(a.n, s.n) ? `<div class="ok">Automatic: ${esc(raceFeatAuto(a.n, s.n))}</div>` : ''}</td><td><button class="btn x" data-act="raceAlt" data-n="${esc(a.n)}" title="Remove">×</button></td></tr>`; }).join('')}</table>`;
  h += `<div class="row" style="margin:6px 0"><input id="raltq" placeholder="Filter alternate traits…" style="width:240px" autocomplete="off"></div><table id="raltTable" class="small"><tr><th></th><th>Trait</th><th>Replaces</th><th>What it does</th></tr>${alts.map(a => { const on = mine.some(x => x.n === a.n);
    return `<tr data-q="${esc(lc(a.n + ' ' + (a.repl || []).join(' ') + ' ' + a.text))}"><td><input type="checkbox" data-act="raceAlt" data-n="${esc(a.n)}" ${on ? 'checked' : ''} aria-label="Take ${esc(a.n)}"></td><td><a class="rl" data-rtrait="${esc(s.n + '|' + a.n)}"><b>${esc(a.n)}</b></a></td><td>${esc((a.repl || []).join(', ') || '—')}</td><td>${esc(briefText(a.text, 200))}</td></tr>`; }).join('')}</table></div>`;
  return h;
}
VIEWS.race = (R) => {
  const r = C.race;
  let h = `<div class="card"><h2>Race</h2><div class="row"><label>${sel('race.mode', [['custom', 'Custom race (ARG race builder)'], ['standard', 'Standard race']])}</label><label>Name ${inp('race.name')}</label></div></div>`;
  if (r.mode !== 'standard') return h + raceCustomView(R);
  const on = pointsOn();
  const s = RACE.get(lc(r.std));
  h += `<div class="card"><div class="row"><label>Race ${sel('race.std', D.races.filter(x => techFits(x) || x.n === r.std).map(x => [x.n, x.gambit ? x.n + ' (Gambit)' : x.n]))}</label>${s && s.choice ? `<label>Modifiers ${sel('race.stdChoice', Object.entries(s.choice).map(([k, m]) => [k, (ABIL.includes(k) ? '' : k + ': ') + Object.entries(m).map(([a, v]) => a + ' ' + sgn(v)).join(', ')]))}</label>` : s && s.abil === 'any+2' ? `<label>+2 to ${sel('race.stdChoice', ABIL)}</label>` : ''}</div>`;
  const rep = stdReplaced(); h += racePointsBar(s);
  if (s && s.gambit) h += `<p class="small">${tagPills(s)} A race of the Gambit house rules. Playing it in another campaign? Ask your GM first. ${s.about ? `<details class="small"><summary>About the ${esc(lc(s.n))}</summary>${esc(s.about)}</details>` : ''}</p>`;
  if (s) h += `<p class="small">Ability modifiers: <b>${raceQ('abilQ') || s.abil === 'picks' || [...rep.keys()].some(k => ABIL_TRAIT.test(k)) ? Object.entries(raceMods()).filter(([, v]) => v).map(([a, v]) => a + ' ' + sgn(v)).join(', ') || 'choose them below' : typeof s.abil === 'object' && s.abil ? Object.entries(s.abil).map(([a, v]) => a + ' ' + sgn(v)).join(', ') : esc(s.abil || 'not parsed: see rule text')}</b> · Size ${esc(raceSizeName())} (${esc(sizeSummary(raceSizeName(), !!raceQ('size')))}) · Speed ${esc(ownLand())} ft.</p><p class="small">Traits: ${stdTraitList(s, rep)}</p><p class="small">${esc(C.cls)} favored class option: ${fcbFor(s).length ? fcbFor(s).map(f => esc(f[1])).join('<br>') : '<span class="mut">none listed in the reference files</span>'}</p>`;
  const auto = stdTraitsHeld().filter(t => t.fx); if (auto.length) h += `<p class="small ok">Counted automatically: ${auto.map(t => `${esc(t.n)} (${fxSummary(t.fx)})`).join(' · ')}</p>`;
  if (!on) h += racePicksHtml();
  h += `<p><label>Other racial effects (mini-format) ${inp('race.stdEffect', 'text', 'style="width:420px" placeholder="nothing else"')}</label></p><p class="hint">For bonuses that depend on something, if you want them counted. Standard races aren't the Vessa default. Hover a trait for what it does; click it for the full text.</p></div>`;
  return h + (on ? raceCustomView(R) : '') + raceAltCard(s);
};
/* ----- race points on a standard race ----- */
function enableRacePoints() {
  const want = Math.max(0, Math.round(+(document.getElementById('racePtsAsk') || {}).value)) || 25, p = C.race.points;
  C.race.points = p ? Object.assign(p, { on: true, limit: want }) : newRacePoints(want);
}
document.addEventListener('keydown', e => { if (e.target.id === 'racePtsAsk' && e.key === 'Enter') { e.preventDefault(); enableRacePoints(); render(); } });
document.addEventListener('change', e => { const n = e.target.dataset && e.target.dataset.ownRp; if (n) { C.race.points.own[n] = e.target.value; render(); } });
