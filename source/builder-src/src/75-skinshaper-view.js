/* ---------- skinshaper: what you see ----------
   Inside the wild shape card (75-wild-shape-view.js): where the ability bonuses go, what the shape gives at 8th, 12th and 16th
   level, and the list of shapes. Rules: 37-skinshaper.js. */
const skinSelect = (path, options, value, label) => `<select data-p="${esc(path)}" aria-label="${esc(label)}">${options.map(([v, t]) => `<option value="${esc(v)}" ${v === value ? 'selected' : ''}>${esc(t)}</option>`).join('')}</select>`;
function skinCardPart(w, form) {
  const house = skinHouse(), abil = skinAbilities(w.n), line = (label, html, extra = '') => `<p class="small" ${extra}><b>${label}:</b> ${html}</p>`; let h = '';
  if (house) h += line('Size', skinSelect('skin.size', Object.entries(houseSizes()).map(([k, v]) => [k, `${k} (${[k === raceSizeName() && 'your own size', ...Object.entries(v).map(([a, x]) => `${a} ${sgn(x)}`)].filter(Boolean).join(', ')})`]), form.size, 'Size while skinshaping'))
    + line('From 4th level', HOUSE_BASE.map(([k, n]) => `<label>${inp('skin.base.' + k, 'checkbox')} ${esc(n)}</label>`).join(' '), 'id="skinBase"');
  if (abil.length) h += line(`${house ? 'Untyped' : 'Enhancement'} +2 to`, `${abil.map(x => `<label>${ordinalOf(x.at)} ${skinSelect('skin.abil.' + x.at, x.can.map(a => [a, a]), x.a, `Ability for the ${ordinalOf(x.at)}-level bonus`)}</label>`).join(' ')} <span class="mut">at most +4 on one score</span>${form.skin && skinOwnShape(form.skin) ? ' <span class="bad">Not in a shape of your own race.</span>' : ''}`, 'id="skinAbil"');
  for (const x of house ? houseSteps(w.n) : skinSteps(form.skin, w.n)) h += line(`${esc(x.n)} (${ordinalOf(x.at)})`, house ? skinSelect('skin.pick.' + x.at, x.options.map(o => [o.id, o.n]), x.used.id, x.n) : x.options.length ? esc(x.options.map(o => o.n).join(', ')) : `<span class="mut">${esc(form.n)} has none.</span>`);
  if (house) h += `<p class="small">These numbers are your character's everywhere: the sheet, Play, Roll20 and the other exports. If the form ends for a moment, tick "${SKIN_OUT}" on the Play screen.</p>
    <p class="small"><span class="pill p-house">HOUSE RULE</span> Gambit: skinshaping is always on. You improve your own body instead of turning into another race. The ability bonuses are untyped, so they add to belts and headbands, and you have one ability at a time from each of the 8th, 12th and 16th-level lists.</p>`;
  return h;
}
/** Every shape with what it offers at this level. */
function skinTable(w, list, now) {
  const at = SKIN_STEPS.filter(x => w.n >= x.at);
  return `<details open><summary class="small">Humanoid shapes</summary><div style="max-height:300px;overflow:auto"><table class="bd small"><tr><th>Shape</th><th>Size</th><th>Senses</th>${at.map(x => `<th>${esc(x.n)} (${ordinalOf(x.at)})</th>`).join('')}<th></th></tr>${list.map(({ n, fixed: f }) => { const s = f.skin;
    return `<tr><td>${esc(n)}</td><td>${esc(s.size)}</td><td>${esc([s.dark && `darkvision ${Math.min(SKIN_BASE.dark, s.dark)}`, s.low && 'low-light', s.scent && 'scent'].filter(Boolean).join(', '))}</td>${at.map(x => `<td>${esc(x.of(s).map(o => o.n).join(', '))}</td>`).join('')}<td>${lc(n) === lc(now) ? '<span class="ok">✓</span>' : `<button class="btn" data-act="wildForm" data-n="${esc(n)}">Use</button>`}</td></tr>`; }).join('')}</table></div></details>`;
}
/** What the form that is always on gives, in one line for the sheet and the exports: "Small, darkvision 60 ft., scent, swim 30 ft.; +2 Dex, +4 Wis; +4 Perception". Its numbers are in the character's own. */
function skinLine(form) {
  const fx = parseEffects([...Object.entries(form.abil).map(([a, v]) => `${a} ${sgn(v)}`), ...form.fx].join('; ')), by = {};
  for (const e of fx) if (ABIL.includes(e.t)) by[e.t] = (by[e.t] || 0) + e.v;
  return [[form.size, ...form.gives, ...Object.entries(form.mv).map(([m, ft]) => `${m} ${ft} ft.${m === 'fly' && form.man ? ` (${form.man})` : ''}`)], ABIL.filter(a => by[a]).map(a => `${sgn(by[a])} ${a}`), fx.filter(e => e.t.startsWith('skill:')).map(e => `${sgn(e.v)} ${e.t.slice(6)}`)].filter(l => l.length).map(l => l.join(', ')).join('; ');
}
/** Whether the numbers in R have the form in them: not at the table while SKIN_OUT is on. */
const formIsOn = R => !(R.atTable && playState().opts.includes(SKIN_OUT));
const skinRuleText = () => (/Skinshaping \(Su\):([\s\S]*?)This ability replaces wild shape/.exec((ARCH.get(lc(SKIN_ARCH)) || {}).text || '') || [0, ''])[1].trim();
