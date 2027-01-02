/* ---------- Mythic (Mythic Adventures) ----------
   A "Mythic" box beside Gestalt in the campaign settings (Start tab) (C.mythic.on) adds a Mythic tab after Class & levels. There the
   player picks a path (Archmage, Champion, Guardian, Hierophant, Marshal, Trickster; a second path optional for dual
   path), a tier (1-10), and for each tier: a path ability (from the path's list, plus Universal and Godling, only the
   ones open at that tier), a mythic feat at tiers 1, 3, 5, 7 and 9, and the +2 ability score at tiers 2, 4, 6, 8, 10.
   Numbers the builder applies: bonus hit points per tier (by path), Amazing Initiative (+tier, tier 2+), the ability
   increases, mythic power per day (3 + 2 x tier, a tracker) and the surge die. The rest of the general features
   (Hard to Kill, Recuperation, Mythic Saving Throws, Force of Will, Unstoppable, Immortal, Legendary Hero) are listed
   with what they do. Data: D.mythic_paths, D.mythic_abilities, D.mythic_feats, D.mythic_spells (build_data.py).
   R.mythic (see mythicCalc) is what exporters read. Save: C.mythic = { on, tier, path, path2, abilities, feats, abil }. */
const MYTHIC_PATHS = ['Archmage', 'Champion', 'Guardian', 'Hierophant', 'Marshal', 'Trickster'];
const MYTHIC_FEATURES = [[1, 'Hard to Kill', 'Below 0 hit points you stabilize automatically, and you die only at negative hit points equal to double your Con score.'],
  [1, 'Mythic Power', 'Uses per day: 3 + 2 x tier, for surge and path abilities.'], [1, 'Surge', 'Spend one use of mythic power to add the surge die to a d20 roll you just made.'],
  [2, 'Amazing Initiative', '+tier on initiative checks; once per round, spend one use of mythic power for an extra standard action.'],
  [3, 'Recuperation', 'Full hit points after 8 hours of rest; spend one use and rest 1 hour to regain half your hit points and per-day uses.'],
  [5, 'Mythic Saving Throws', 'A successful save against a non-mythic spell or ability means no effect at all.'],
  [6, 'Force of Will', 'Immediate action, one use: reroll a d20 you just rolled, or make a non-mythic creature reroll.'],
  [8, 'Unstoppable', 'Free action, one use: end one condition such as bleed, blinded, confused, dazed, nauseated, paralyzed, staggered or stunned.'],
  [9, 'Immortal', 'If killed, you come back to life 24 hours later, unless a mythic creature or effect killed you.'],
  [10, 'Legendary Hero', 'You regain one use of mythic power every hour, on top of the daily refresh.']];
const myOn = () => !!(C.mythic && C.mythic.on && C.mythic.path);
const mythicTier = () => myOn() ? Math.max(0, Math.min(10, +C.mythic.tier || 0)) : 0;
const mythicSurge = t => t >= 10 ? '1d12' : t >= 7 ? '1d10' : t >= 4 ? '1d8' : '1d6';
function mythicHp() { const t = mythicTier(); if (!t) return 0; const p = (D.mythic_paths || {})[C.mythic.path]; return t * ((p && p.hp) || 3); }
function mythicAbil(a) { const t = mythicTier(); if (!t) return 0; let n = 0; for (let k = 2; k <= t; k += 2) if ((C.mythic.abil || {})[k] === a) n += 2; return n; }
function mythicCalc() {
  const t = mythicTier(); if (!t) return null; const m = C.mythic;
  return { tier: t, path: m.path, path2: m.path2 || '', hp: mythicHp(), power: 3 + 2 * t, surge: mythicSurge(t), init: t >= 2 ? t : 0,
    feats: Object.entries(m.feats || {}).filter(([k, v]) => v && +k <= t).map(([, v]) => v),
    abilities: Object.entries(m.abilities || {}).filter(([k, v]) => v && +k <= t).map(([k, v]) => { const r = mythAbilRec(v); return { n: v, tier: +k, path: r ? r.path : m.path }; }),
    features: [...MYTHIC_FEATURES.filter(f => f[0] <= t).map(f => f[1]), ((D.mythic_paths || {})[m.path] || {}).first, t >= 10 ? ((D.mythic_paths || {})[m.path] || {}).last : ''].filter(Boolean) };
}
const mythAbilRec = n => (D.mythic_abilities || []).find(a => lc(a.n) === lc(n));
const mythFeatRec = n => (D.mythic_feats || []).find(a => lc(a.n) === lc(n));
// path abilities open at tier k: the path(s) chosen, Universal and Godling, lowest tier <= k
const mythAbilOpts = k => (D.mythic_abilities || []).filter(a => [C.mythic.path, C.mythic.path2, 'Universal', 'Godling'].includes(a.path) && (+a.tier || 1) <= k);

// Its line under Variant and optional rules (38-optional-rules.js), beside Gestalt
function mythicRow() {
  const on = !!(C.mythic && C.mythic.on);
  return settingRow({ id: 'mythic', on, box: inp('mythic.on', 'checkbox', TICK), name: 'Mythic', pill: '<span class="pill p-raw">MYTHIC ADVENTURES</span>', short: 'For this character. Tiers on top of class levels, for Wrath of the Righteous and other mythic games.', more: on ? '<a data-tab="mythic" href="#mythic">Go to the Mythic tab</a>' : '' });
}
VIEWS.mythic = R => {
  const m = C.mythic; const t = mythicTier(); const P = D.mythic_paths || {};
  let h = `<div class="card"><h2>Mythic <span class="pill p-raw">MYTHIC ADVENTURES</span></h2>
   <div class="row"><label>Path ${sel('mythic.path', [['', 'Choose a path'], ...MYTHIC_PATHS.map(p => [p, `${p} (${(P[p] || {}).hp || '?'} hp per tier)`])])}</label>
   <label>Tier ${sel('mythic.tier', Array.from({ length: 10 }, (_, i) => [i + 1, String(i + 1)]))}</label>
   <label class="small">Second path (dual path, optional) ${sel('mythic.path2', [['', 'None'], ...MYTHIC_PATHS.filter(p => p !== m.path).map(p => [p, p])])}</label></div>`;
  if (!m.path) return h + '<p>Pick a path to see its tiers.</p></div>';
  const R2 = R.mythic || {}, stars = f => (plainMode() ? null : rankedFeat(f.n, true)), feats = (D.mythic_feats || []).map(f => [f, stars(f)]).sort(([, a], [, b]) => (b ? b.rating : 0) - (a ? a.rating : 0) || (a ? a.place : 999) - (b ? b.place : 999)); // 26-feat-ranks.js
  h += `<p><b>Mythic power</b> ${R2.power}/day · <b>surge</b> +${R2.surge} · <b>bonus hit points</b> +${R2.hp} (in your hp) · <b>initiative</b> ${R2.init ? '+' + R2.init + ' (in your initiative)' : '—'}</p>
   <details><summary class="small">What the ${esc(m.path)} path is</summary><pre class="small">${esc(((P[m.path] || {}).text || '').slice(0, 3000))}</pre></details></div>`;
  h += `<div class="card"><h2>Tiers</h2><table><tr><th class="n">Tier</th><th>Path ability</th><th>Mythic feat / ability score</th><th>General features</th></tr>`;
  for (let k = 1; k <= t; k++) {
    const opts = mythAbilOpts(k); const ab = (m.abilities || {})[k] || ''; const ar = ab && mythAbilRec(ab);
    const listId = 'myab' + k;
    const abCell = `<input list="${listId}" data-p="mythic.abilities.${k}" value="${esc(ab)}" placeholder="Type or pick (${opts.length} open)" style="width:16em"><datalist id="${listId}">${opts.map(a => `<option value="${esc(a.n)}">${esc(a.path)}${a.tier > 1 ? ', tier ' + a.tier + '+' : ''}</option>`).join('')}</datalist>${ar ? ` <a class="rl" data-myab="${esc(ar.n)}">rule</a>` : ab ? ' <span class="warn small">not in the list</span>' : ''}`;
    let fCell = '';
    if (k % 2) { const f = (m.feats || {})[k] || ''; const fr = f && mythFeatRec(f); fCell = `${fr ? sq(stars(fr)) + ' ' : ''}<input list="myfeats" data-p="mythic.feats.${k}" value="${esc(f)}" placeholder="Mythic feat" style="width:15em">${fr ? ` <a class="rl" data-myfeat="${esc(fr.n)}">rule</a>` : ''}${fr && fr.pre && !hasFeat(String(fr.pre).replace(/\.$/, '').split(/[,;]/)[0].trim()) ? ` <span class="warn small">needs ${esc(fr.pre)}</span>` : ''}`; }
    else fCell = `+2 to ${sel(`mythic.abil.${k}`, [['', 'choose'], ...ABIL.map(a => [a, a])])}`;
    const gen = MYTHIC_FEATURES.filter(f => f[0] === k).map(f => `<span title="${esc(f[2])}">${esc(f[1])}</span>`).join(', ') + (k === 1 ? `, <b>${esc((P[m.path] || {}).first || m.path + ' 1st-tier ability')}</b>` : '') + (k === 10 && (P[m.path] || {}).last ? `, <b>${esc(P[m.path].last)}</b>` : '') + ([4, 7, 10].includes(k) ? ` · surge ${mythicSurge(k)}` : '');
    h += `<tr><td class="n">${k}</td><td>${abCell}</td><td>${fCell}</td><td class="small">${gen}</td></tr>`;
  }
  h += `</table><datalist id="myfeats">${feats.map(([f, r]) => `<option value="${esc(f.n)}">${r ? '★'.repeat(r.rating) + '☆'.repeat(5 - r.rating) : ''}</option>`).join('')}</datalist>
   <p class="hint">Hover a general feature to see what it does. Path abilities and mythic feats open their rules with "rule". Mythic spells: ${(D.mythic_spells || []).length} are in the data; a caster can learn mythic versions of spells they know with path abilities such as Mythic Spellcasting.</p></div>`;
  return h;
};
// rule panel links
document.addEventListener('click', e => {
  const a = e.target.closest('[data-myab],[data-myfeat]'); if (!a) return;
  const r = a.dataset.myab ? mythAbilRec(a.dataset.myab) : mythFeatRec(a.dataset.myfeat);
  if (r) showRule(`<h3>${esc(r.n)} <span class="small mut">${a.dataset.myab ? esc(r.path + (r.type ? ' (' + r.type + ')' : '') + ', tier ' + (r.tier || 1)) : 'mythic feat'}</span></h3>${r.pre ? `<p><b>Prerequisites:</b> ${esc(r.pre)}</p>` : ''}<pre>${esc(r.text || '')}</pre>`);
});

// Per-day resources that don't belong to a class: Gambit hero points and mythic power (82-resources.js)
function extraResources(R) {
  return [...optionalResources(R), ...borrowedUses(R), ...powerResourceRows(R), ...(heroOn() ? [{ key: 'hero', n: 'Hero points', v: heroMax(), left: heroHeld(), unit: 'points', house: C.gambit, day: false, own: true, note: `${heroHeld()} now; +${heroGain()} at each new level` }] : []), // 57-hero-points.js, 57-soul-orthodoxy.js
    ...(R.mythic ? [{ key: 'mythic', n: 'Mythic power', v: R.mythic.power, unit: 'times', note: `surge +${R.mythic.surge}` }] : [])];
}

// step list: open mythic picks (path, a path ability per tier, feats at odd tiers, ability at even tiers)
STEP_TODO.mythic = () => { if (!C.mythic || !C.mythic.on) return []; const t = mythicTier(), m = C.mythic; if (!m.path) return [{ t: 'Choose a mythic path', done: false, focus: '[data-p="mythic.path"]' }];
  let ab = 0, ft = 0, sc = 0; for (let k = 1; k <= t; k++) { if (!(m.abilities || {})[k]) ab++; if (k % 2 && !(m.feats || {})[k]) ft++; if (!(k % 2) && !(m.abil || {})[k]) sc++; }
  return [{ t: ab ? `Pick ${ab} path abilit${ab > 1 ? 'ies' : 'y'}` : 'Path abilities chosen', done: !ab }, { t: ft ? `Pick ${ft} mythic feat${ft > 1 ? 's' : ''}` : 'Mythic feats chosen', done: !ft }, ...(t >= 2 ? [{ t: sc ? `Place ${sc} mythic ability increase${sc > 1 ? 's' : ''}` : 'Mythic ability increases placed', done: !sc }] : [])]; };
