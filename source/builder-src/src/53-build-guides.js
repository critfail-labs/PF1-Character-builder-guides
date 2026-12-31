/* ---------- Build guides ----------
   A two or three page guide for one build: why each pick, how it plays, split where its play really changes, and the
   math next to what the simulator measured. Opened by "Guide" beside a build under Play style (52-play-styles.js).
   The texts, the numbers and the picks as the builder makes them come from build-guides.json (made by build-guides/
   compile.py), packed in blocks by build_guides() in pack_lib.py: the page reads only the small index until a guide is opened.
   Everything a class guide already says about the build (feats by level, items, weak points, The Elephant in the Room)
   is read from the class guide's build path, not stored twice. The PDFs are printed from the same buildGuideHtml().
   Links and explained terms: 53-guide-links.js.
     guide record: { key: 'guide title|build name' 'workshop|name' 'ready|name' or, for a build of 58-character-plans.js, 'Fallow|name', styles: [[id, score]], fun, race, scores, traits,
       parts: [{ from, to, t, take: [[level, text]], why, play }], math: [[title, text]], facts: { 5: {}, 8: {}, 12: {} },
       how: [text], setup, items, weak, eitr, ask: only where there is no class guide build path to read them from }
   A guide for an animal companion (75-companion-guides.js) is the same record without a race and scores, with a number
   table of its own (table) and the build and spells that its card uses. */
const BG_AT = [5, 8, 12, 16, 20]; // the levels a build is measured at
const BGUIDES = { index: null };
/** { at: { key: [block, place] } }; empty when this page was made without build guides. */
function bgIndex() { if (!BGUIDES.index) { BGUIDES.index = hasBlock('buildguides') ? unpackBlock('buildguides') : { at: {} }; } return BGUIDES.index; }
/** The key a guide is kept under: a plan and its tuned version share one guide. '' without a guide. */
const guideKeyOf = key => [key, /, tuned$/.test(key) ? key.slice(0, -7) : key + ', tuned'].find(k => Object.hasOwn(bgIndex().at, k)) || '';
function buildGuide(key) { const I = bgIndex(), pet = (I.comp || {})[key], k = pet ? key : guideKeyOf(key); if (!k) return null; const [b, i] = pet ? pet.at : I.at[k]; return unpackBlock('bg' + b)[i]; }
/** The key of a build: a class guide's (g its guide, bp its build path), a workshop plan's (53-workshop.js) or a ready-made one's. */
const buildGuideKey = ({ g, bp, ready, tuned }) => ready ? 'ready|' + ready.n : (S(bp.n).startsWith('workshop:') ? 'workshop|' : g.title + '|') + S(bp.name).replace(/, tuned$/, '') + (tuned || /, tuned$/.test(bp.name) ? ', tuned' : '');
/** A guide's own number table: { groups: [[title, columns]], head: [column], rows: [[...]] }. */
const bgOwnTable = t => `<div class="bg-wide"><table class="bg-num bg-own${t.head.length > 11 ? ' bg-many' : ''}"><thead>${t.groups ? `<tr>${t.groups.map(([n, w]) => `<th colspan="${w}">${esc(n)}</th>`).join('')}</tr>` : ''}<tr>${t.head.map(x => `<th>${esc(x)}</th>`).join('')}</tr></thead><tbody>${t.rows.map(r => `<tr>${r.map((x, i) => i ? `<td>${esc(x)}</td>` : `<th>${esc(x)}</th>`).join('')}</tr>`).join('')}</tbody></table></div>`;
/** The "Guide" button beside a build; '' when it has no guide. */
const buildGuideBtn = b => guideBtn(guideKeyOf(buildGuideKey(b)));
const guideBtn = key => key ? `<button type="button" class="btn small" data-bguide="${esc(key)}" title="Why each pick, how it plays level by level, and the math">Guide</button>` : '';

/** "a **bold** word and {rolled8}": bold, and the numbers filled in from the facts so a new simulation updates the text. */
function bgText(s, g, L, where) {
  s = L ? L.text(s, where) : S(s).replace(/\[\[([^\]|]+)[^\]]*\]\]/g, '$1'); // a title shows a link's words only
  const f = g.facts || {}, num = { pct: v => Math.round(v * 100) + '%', one: v => String(Math.round(v)) };
  const h = esc(s).replace(/\{([a-zA-Z]+)(\d+)\}/g, (_, k, L) => { const v = (f[L] || {})[k]; return v == null ? '(no number)' : /^(hit|held|left)$/.test(k) ? num.pct(v) : typeof v === 'number' ? num.one(v) : v; }).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/\*(.+?)\*/g, '<i>$1</i>');
  return L ? L.html(h) : h;
}
/** What a build was compared with: gestalt builds (two classes in its class line) have their own ladder, 53-gestalt.js. */
const bgLadder = g => / \/\/ /.test(g.cls) ? 'gestalt builds' : 'builds';
const bgLevels = p => p.from === p.to ? `Level ${p.from}` : `Levels ${p.from} to ${p.to}`;
/** The class guide's build path behind a build guide, or null. */
function bgPath(g) {
  const [title, name] = g.key.split('|'); if (title === 'ready') return null; if (title === 'workshop') return workshopByKey('workshop:' + name);
  const x = D.guide_list.find(q => q.title === title); return x ? (fullGuide(x).build_paths || []).find(p => p.name === name.replace(/, tuned$/, '')) || null : null;
}
const bgRow = (a, b) => `<tr><th>${a}</th><td>${b}</td></tr>`;

function bgRace(g, T) {
  const r = g.race; if (!r) return '';
  if (r.std) return `<b>${esc(r.n)}</b>, kept because the plan is built around it${(r.alts || []).length ? `. Alternate traits: ${esc(r.alts.join(', '))}` : ''}.`;
  const mods = Object.entries(r.mods).filter(x => x[1]).map(([a, v]) => `${sgn(v)} ${a}`).join(', '), sum = new Map(); let tot = 0;
  for (const [n, rp] of r.parts) { const x = sum.get(n) || [0, 0]; sum.set(n, [x[0] + 1, x[1] + rp]); tot += rp; }
  const cost = [...sum].map(([n, [c, rp]]) => /^Ability mod/.test(n) ? `ability scores (${mods}) ${rp}` : `${esc(n)}${c > 1 ? ` (${c} times)` : ''} ${rp}`).join(', '), other = ((bgPath(g) || {}).build || []).filter(x => /^race$/i.test(x.what)).map(x => x.text).join(' ');
  return `<b>${esc(r.n)}</b>, a custom ${r.size} race. What it costs under the ${T('[[race builder|https://www.aonprd.com/Rules.aspx?ID=1163]]')} rules: ${cost} = <b>${tot} race points</b>. ${g.raceWhy ? T(g.raceWhy) : ''}${g.raceStd ? ` <b>Only standard races allowed?</b> ${T(g.raceStd)}` : other && !/25 race points|custom race/i.test(other) ? ` <b>Only standard races allowed?</b> ${T(other)}` : ''}`;
}
/** One attack routine as a player writes it: "+15/+15/+10". */
const bgAtk = f => f.atk.map(a => `${a.n > 1 ? a.n + ' ' : ''}${esc(a.lab)} ${a.its.map(sgn).join('/<wbr>')}`).join(', '); // <wbr>: a long row of attacks may break there
function bgWorked(L, f) { // one round at one level, step by step, against the usual monster; then what the simulator made of it
  const r1 = n => n.toFixed(1), pct = n => Math.round(n * 100) + '%', target = f.foe[f.atk[0].touch ? 1 : 0], all = f.atk.flatMap(a => a.its.flatMap(b => Array(a.n).fill([a, b])));
  const p = (a, b) => Math.min(.95, Math.max(.05, (21 + b - Math.round(a.touch ? f.foe[1] : f.foe[0])) / 20)), [a0, b0] = all[0], p0 = p(a0, b0), need = Math.round(Math.max(2, Math.min(20, Math.round(target) - b0)));
  const hits = all.map(([a, b]) => p(a, b) * a.avg), sum = hits.reduce((t, x) => t + x, 0), crit = all.reduce((t, [a, b]) => { const m = /(?:(\d+)-20\/)?x(\d)/.exec(a.crit) || [0, 20, 2], q = p(a, b); return t + q * a.avg * (m[2] - 1) * Math.min((21 - (m[1] || 20)) / 20, q); }, 0);
  return `<div class="bg-sum"><h3>One round at level ${L}, step by step</h3><ol>
   <li><b>The target.</b> A usual monster of this level has ${a0.touch ? 'touch AC' : 'AC'} ${Math.round(target)} and ${Math.round(f.foe[2])} hit points.</li>
   <li><b>Does it hit?</b> You roll a d20 and add ${Math.round(b0)} (${esc(a0.lab)}${f.opts.length ? `, with ${esc(f.opts.slice(0, 5).map(o => o.replace(/^(?:Power Attack|Deadly Aim)$/, 'Risky Strike')).join(', '))}` : ''}). That hits on a roll of ${need} or more: ${pct(p0)} of the time.</li>
   <li><b>What is a hit worth?</b> ${+r1(a0.avg)} damage on average. ${pct(p0)} of ${+r1(a0.avg)} is ${r1(hits[0])}.</li>
   ${all.length > 1 ? `<li><b>All ${all.length} attacks:</b> ${all.length > 8 ? '' : hits.map(r1).join(' + ') + ' = '}${r1(sum)}.</li>` : ''}
   <li><b>Critical hits</b> add about ${r1(crit)}: ${r1(sum)} + ${r1(crit)} = <b>${r1(sum + crit)}</b>.</li>
   <li><b>Every monster, not only the usual one.</b> Some are harder to hit, some shrug off part of each hit. Averaged over all of them: <b>${Math.round(f.paper)} on paper</b>. The simulator rolled 20,000 rounds and got <b>${Math.round(f.rolled)}</b>.</li></ol></div>`;
}
function bgMath(g) {
  if (g.table) return bgOwnTable(g.table);
  const f = g.facts || {}, Ls = BG_AT.filter(L => f[L]); if (!Ls.length) return '';
  const row = (n, get) => { const v = Ls.map(L => get(f[L])); return v.every(x => x == null || x === '') ? '' : `<tr><th>${n}</th>${v.map(x => `<td>${x == null || x === '' ? '–' : x}</td>`).join('')}</tr>`; };
  const fights = g.fights !== 'no' && Ls.some(L => f[L].paper), r = Math.round, sim = g.sim || {};
  let h = `<div class="bg-wide"><table class="bg-num"><tr><th></th>${Ls.map(L => `<th>Level ${L}</th>`).join('')}</tr>`;
  if (fights && !g.sim) h += row('Attack routine', x => x.atk.length ? bgAtk(x) : '') + row('Average damage per hit', x => x.atk.length ? x.atk.map(a => a.avg).join(' / ') : '')
    + row('First attack hits', x => x.hit && r(x.hit * 100) + '%') + row('Damage a round, on paper', x => x.paper && `<b>${r(x.paper)}</b>`) + row('Damage a round, simulated', x => x.rolled && `<b>${r(x.rolled)}</b>`)
    + row(bgLadder(g) === 'builds' ? 'The middle build of this style' : 'The middle build of one class in this style', x => x.usual && r(x.usual)) + row('Rounds to drop a usual monster', x => x.rolled && (x.foe[2] / x.rolled).toFixed(1));
  for (const [n, v] of Object.entries(sim)) h += `<tr><th>${bgText(n, g)}</th>${Ls.map((L, i) => v[i] == null ? '<td>–</td>' : `<td><b>${esc(v[i])}</b></td>`).join('')}</tr>`; // a simulation of its own may stop at 12
  h += row('Companion adds a round', x => x.pets.length ? r(x.pets.reduce((t, p) => t + p.rolled, 0)) : '');
  h += row('Best spell level and save DC', x => x.cast.length ? x.cast.map(c => `${c.mx}${['', 'st', 'nd', 'rd'][c.mx] || 'th'}, DC ${c.dc}`).join('; ') : '');
  h += row('That spell lands (Fort / Ref / Will)', x => x.cast.length ? x.cast.map(c => c.land.map(v => r(v * 100) + '%').join(' / ')).join('; ') : '');
  h += row('Best maneuver works', x => g.styles.some(s => /grapple|reach/.test(s[0])) ? `${sgn(x.cmb)}, ${r(x.held * 100)}%` : '');
  h += row('AC / hit points', x => `${(x.buffed || [x.ac])[0]} / ${(x.buffed || [0, x.hp])[1]}`) + row('Rounds it stands against two monsters (of 6)', x => x.stand.toFixed(1));
  h += '</table></div>';
  const at = Ls.includes(8) ? 8 : Ls[0]; if (fights && !g.sim && f[at].atk.length) h += bgWorked(at, f[at]);
  return h;
}
/** The guide as HTML. Self-contained but for its styles (.bg in template.html). g: a record from elsewhere (the writers' tool). */
function buildGuideHtml(key, g = buildGuide(key)) {
  if (!g) return ''; const bp = bgPath(g) || {}, L = bgLinker(g), T = (s, where) => bgText(s, g, L, where), name = key.split('|')[1];
  const style = id => (PLAY_STYLES.find(s => s.id === id) || {}).n || id, best = g.styles[0], S = g.scores || {};
  let h = `<article class="bg"><header><div><span class="bg-kick">${T(g.cls, 'class')}</span><h1>${esc(name)}</h1></div><div class="bg-tags">${g.styles.map(([id, v]) => `<span title="Did as well as or better than ${v}% of the ${bgLadder(g)} tested for this style">${esc(style(id))} <b>${v}</b></span>`).join('')}</div></header>
   <p class="bg-pitch">${T(g.pitch || bp.pitch || '')}</p>`;
  if (g.fun) h += `<p class="bg-fun"><b>A build for fun.</b> ${T(g.fun)}</p>`;
  if ((g.how || []).length) h += `<section class="bg-how"><h2>How it works</h2><ol>${g.how.map(x => `<li>${T(x)}</li>`).join('')}</ol></section>`;
  h += `<nav class="bg-bar" aria-label="When its play changes">${g.parts.map((p, i) => `<div style="flex:${p.to - p.from + 1.6}" class="s${i % 5}"><b>${p.from === p.to ? p.from : p.from + '–' + p.to}</b><span>${bgText(p.t, g)}</span></div>`).join('')}</nav>`;
  L.section(); const setup = g.setup || (bp.build || []).filter(x => !/^(race|scores|feats|traits|at the gambit)$/i.test(x.what)).map(x => [x.what, x.text]);
  h += `<h2>Setting it up</h2><table class="bg-set">${g.race ? bgRow('Race', bgRace(g, T)) : ''}${S[1] ? bgRow('Scores', `${ABIL.map(a => `${a} ${S[1][a]}`).join(', ')} at 1st level, race included (bought as ${ABIL.map(a => g.pb[a]).join('/')}). Raises go to ${esc([...new Set(Object.values(g.inc || {}))].join(', then ') || 'your best score')}.`) : ''}${setup.map(([a, b]) => bgRow(bgText(a, g), T(b, 'take'))).join('')}${(g.traits || []).length ? bgRow('Traits', T(g.traitWhy || g.traits.join(', ') + '.', 'trait')) : ''}</table>`;
  L.section(); h += guideBuildsHtml(g, T); // 75-companion-guides.js
  h += g.parts.map((p, i) => { L.section(); const take = p.take || (bp.levels || []).filter(l => l.lvl >= p.from && l.lvl <= p.to).map(l => [l.lvl, l.text]);
    return `<section class="bg-part s${i % 5}"><h2><span>${bgLevels(p)}</span> ${bgText(p.t, g)}</h2><div class="bg-take">${take.map(([l, t]) => `<div><b>${l}</b><span>${T(t, 'take')}</span></div>`).join('')}</div>${p.why ? `<p><b>Why.</b> ${T(p.why)}</p>` : ''}<p><b>At the table.</b> ${T(p.play)}</p></section>`; }).join('');
  L.section(); h += `<h2>The math</h2>${(g.math || []).map(([t, x]) => { const [say, ...steps] = x.split(/ *(?<!:)\/\/ */); return `<p><b>${bgText(t, g)}</b> ${T(say)}</p>${steps.length ? `<ol class="bg-steps">${steps.map(x => `<li>${T(x)}</li>`).join('')}</ol>` : ''}`; }).join('')}${bgMath(g)}`;
  const score = best && best[1] ? ` <b>The number beside each style</b> at the top is its place among all ${bgLadder(g)} tested for that style: ${best[1]} means it did as well as or better than ${best[1]}% of them at ${esc((PLAY_STYLES.find(s => s.id === best[0]) || {}).test || 'the style\'s own job')}. It is not a win rate.` : '';
  h += `<div class="bg-test"><h3>How the test works</h3><p>${g.simNote ? T(g.simNote) + score : `We built this character in the builder at levels ${BG_AT.join(', ').replace(/, (?=\d+$)/, ' and ')}, with Gambit house rules and The Elephant in the Room on, and let a simulator play it against the published numbers of every monster of its level. <b>On paper</b> is the chance to hit times the damage, added up for all attacks. <b>Simulated</b> is what 20,000 rounds of rolled dice gave. <b>Stands</b> is how many of six rounds it stays up with two such monsters attacking it.${score} Monsters only attack, and nobody hides behind terrain or flies away.`} Use the numbers to compare builds, not to predict a fight.</p></div>`;
  const items = g.items || (bp.items || []).map(x => [x.item, x.why]), weak = g.weak || bp.weak_points || [];
  h += '<div class="bg-two">'; L.section(); if (items.length) h += `<div><h2>What to buy, in order</h2><ol class="bg-items">${items.map(([a, b]) => `<li><b>${T(a, 'item')}</b>${b ? ': ' + T(b) : ''}</li>`).join('')}</ol></div>`;
  if (weak.length) h += `<div><h2>Where it struggles</h2><ul>${weak.map(x => `<li>${T(x)}</li>`).join('')}</ul></div>`; h += '</div>';
  const eitr = g.eitr || bp.eitr; h += `<div class="bg-eitr"><h2><span>THIRD-PARTY</span> <a href="${EITR_URL}" target="_blank" rel="noopener">The Elephant in the Room</a></h2><p>${eitr ? T(eitr) : 'Nothing in this build depends on it. The feats play the same with it on or off.'}</p>${(g.swap || []).length ? `<p>With it switched on, the builder's own version of this build picks: ${g.swap.map(([l, n]) => `${l}: ${esc(n)}`).join('; ')}.</p>` : ''}</div>`;
  const house = (bp.build || []).filter(x => /^at the gambit$/i.test(x.what)).map(x => x.text); if (g.house || house.length) h += `<div class="bg-house"><h2><span>HOUSE RULE</span> At a Gambit table</h2><p>${T(g.house || house.join(' '))}</p></div>`;
  if ((g.ask || []).length) h += `<h2>Ask your GM</h2><ul>${g.ask.map(x => `<li>${T(x)}</li>`).join('')}</ul>`;
  return h + bgWords(L) + `<footer>${esc(name)} · build guide · MF1 Character Builder</footer></article>`;
}
const BG_DARK = '#171a24'; // the paper of a dark guide, as --bg in template.html
function buildGuideShow(key) {
  popupHtml('buildGuide', 'Build guide', `<div class="op-bar noprint"><b>Build guide</b> <button class="btn pri" data-bguide="print">Save as PDF</button><button class="btn" data-bguide="paper" title="Dark text on white, to save ink">Print on paper</button><button class="btn" data-bguide="close">Close (Esc)</button></div>${buildGuideHtml(key) || '<p>This build has no guide yet.</p>'}`); // 69-popups.js
}
/** Prints the open guide alone, dark or (paper) dark on white. The page's own colour is set by a rule of its own while
    printing: @page can't be scoped. All of it stays until the browser says it is done: the phone app reads the page after print() returns. */
function buildGuidePrint(paper) {
  const el = document.getElementById('buildGuide'), st = document.createElement('style'), title = document.title;
  st.textContent = `@page{size:auto;margin:12mm 14mm;background:${paper ? '#fff' : BG_DARK}}`; document.head.appendChild(st);
  document.body.classList.add('print-guide'); el.classList.toggle('paper', paper); document.title = `${(el.querySelector('h1') || el).textContent.trim()} build guide`; // the name offered for the file
  addEventListener('afterprint', () => { document.body.classList.remove('print-guide'); el.classList.remove('paper'); st.remove(); document.title = title; }, { once: true });
  setTimeout(() => window.print(), 50);
}
document.addEventListener('click', e => { const b = e.target.closest('[data-bguide]'); if (!b) return; const what = b.dataset.bguide;
  if (what === 'close') popupClose('buildGuide');
  else if (what === 'print' || what === 'paper') buildGuidePrint(what === 'paper');
  else buildGuideShow(what); });
