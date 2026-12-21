/* ---------- fighter, brawler, ranger ----------
   Same hook contract as 60-class-rules.js; hooks get the class's own level (n). Choices live on the character:
   fighter C.wt[fighter level] = weapon group, C.adv = [advanced weapon/armor training options];
   brawler C.mt[brawler level] = maneuver, C.unarmedEnh; ranger C.style, C.fe / C.feInc, C.ftr / C.ftrInc, C.hbond. */

// A select of class options sorted by guide rating, with ★ labels (type a letter to jump)
function optSel(path, list, kind, blank = '—') {
  const opts = list.slice().sort((a, b) => rnum(rating(kind, b.n)) - rnum(rating(kind, a.n)) || a.n.localeCompare(b.n));
  return sel(path, [['', blank], ...opts.map(x => { const r = rating(kind, x.n); return [x.n, (r ? '★' + r.rating + ' ' : '') + x.n]; })]);
}
// The chosen option: rating, guide note and its rules text (folded)
function optDetails(rec, kind, open) {
  if (!rec) return '';
  const r = rating(kind, rec.n);
  return `${r ? `<div class="issue ok">${sq(r)} ${esc(r.note || '')} ${gLink(r.page, null, r.g)}</div>` : ''}<details${open ? ' open' : ''} class="small"><summary>${esc(rec.n)} rule text</summary><pre>${esc(String(rec.text || '').replace(/^Source [^\n]*\n/, ''))}</pre>${url(rec) ? `<a href="${esc(url(rec))}" target="_blank" rel="noopener">Archives of Nethys ↗</a>` : ''}</details>`;
}
// Training-style picks (weapon training, maneuver training): the k-th pick gets +1 for every later pick level
function trainingBonuses(levels, picks) { return levels.map((l, i) => ({ lvl: l, pick: (picks || {})[l] || '', bonus: levels.length - i })).filter(x => x.pick); }

CLASS_RULES.Fighter = {
  key: 'Str',
  featSlots(n) { return replacedBy('bonus feats') ? [] : bonusFeatSlots('Fighter', n, /\bbonus feat\b/i, k => `Fighter ${k}: bonus feat`, 'fb', ALLOW.combat); },
  wtLevels(n) { return replacedBy('weapon training') ? [] : levelsWith('Fighter', n, /weapon training \d/i); },
  armorLimits(R, n) {
    const at = replacedBy('armor training') ? 0 : lastNum('Fighter', n, /armor training (\d)/i);
    R.armorTraining = at; if (!at || !R.armor) return;
    if (R.maxdex != null) R.maxdex += at;
    if (R.acp) R.acp = Math.min(0, R.acp + at);
  },
  attackMods(base, w, a, n) {
    const wt = trainingBonuses(this.wtLevels(n), C.wt); const gs = groupsOf(base);
    const best = wt.filter(x => gs.includes(x.pick)).sort((x, y) => y.bonus - x.bonus)[0];
    return best ? [{ src: `Weapon training (${best.pick})`, atk: best.bonus, dmg: best.bonus }] : [];
  },
  calc(R, M, n) { R.fighter = { n, bravery: replacedBy('bravery') ? 0 : lastNum('Fighter', n, /bravery \+(\d)/i), wt: trainingBonuses(this.wtLevels(n), C.wt) }; },
  classCard(R, n) {
    const wl = this.wtLevels(n); const groups = Object.keys(WGROUPS).sort();
    const advAll = [...(D.options.awt || []).map(x => Object.assign({ kind: 'awt' }, x)), ...(D.options.aat || []).map(x => Object.assign({ kind: 'aat' }, x))];
    let h = `<div class="card"><h2>Fighter: training</h2><table><tr><th class="n">Fighter lvl</th><th>Weapon group</th><th>Weapons in the group</th></tr>`;
    for (const l of wl) { const g = (C.wt || {})[l]; const b = R.fighter.wt.find(x => x.lvl === l); h += `<tr><td class="n">${l}</td><td>${sel('wt.' + l, [['', '—'], ...groups])} ${b ? `<b>+${b.bonus}</b>` : ''}</td><td class="small">${g ? esc((WGROUPS[g] || []).join(', ')) : ''}</td></tr>`; }
    if (!wl.length) h += `<tr><td colspan="3" class="mut small">${replacedBy('weapon training') ? 'Weapon training is replaced by ' + esc(replacedBy('weapon training')) + '.' : 'Weapon training starts at 5th level.'}</td></tr>`;
    h += `</table><p class="small">Armor training ${R.armorTraining ? `<b>${R.armorTraining}</b>: max Dex +${R.armorTraining}, check penalty −${R.armorTraining} (applied while armor is worn${R.armor ? '; wearing ' + R.armor : '; no armor found on the Gear tab'})` : '—'}. Bravery ${R.fighter.bravery ? '+' + R.fighter.bravery + ' on Will saves against fear' : '—'}.</p>
      <h3>Advanced weapon and armor training</h3><div>${(C.adv || []).map((x, i) => { const rec = advAll.find(o => o.n === x); return `<span class="chip">${sq(rec ? rating(rec.kind, rec.n) : null)}${esc(x)}<button class="btn x" data-del="adv" data-i="${i}">×</button></span>`; }).join('') || '<span class="mut small">None.</span>'}</div>
      ${picker('adv', { placeholder: 'Add an advanced training option…', width: 300, opts: advAll.sort((a, b) => rnum(rating(b.kind, b.n)) - rnum(rating(a.kind, a.n)) || a.n.localeCompare(b.n)).map(x => { const r = rating(x.kind, x.n); return { v: x.n, label: (r ? '★' + r.rating + ' · ' : '') + (x.kind === 'awt' ? 'weapon' : 'armor') }; }), find: v => advAll.find(o => lc(o.n) === lc(v)), preview: x => pkCard(esc(x.n), x.kind === 'awt' ? 'advanced weapon training' : 'advanced armor training', ratingLine(rating(x.kind, x.n)) + `<p>${esc(briefText(x.text, 420))}</p>`), add: x => (C.adv = C.adv || []).push(x.n) })}
      <p class="hint">Weapon training adds to attack and damage on the Attacks table for weapons in the group (highest group only), and to CMB with those weapons (not in the CMB total). Advanced options come from the Advanced Weapon Training and Advanced Armor Training feats (the guide's Ask Your GM #3 covers tables that allow them in place of a training increase). Their effects are not calculated.</p></div>`;
    return h;
  },
  sheetBoxes(R) { const f = R.fighter; return (f.wt.length ? statBox('', 'Weapon training', f.wt.map(x => `${esc(x.pick)} +${x.bonus}`).join('<br>'), null) : '') + (R.armorTraining ? statBox('', 'Armor training', R.armorTraining, null, 'in max Dex and check penalty') : '') + (f.bravery ? statBox('', 'Bravery', '+' + f.bravery, null, 'Will vs fear') : ''); },
  sheetNotes(R, n) { return n >= 19 && !replacedBy('armor mastery') && R.armor ? '<p class="small">Armor mastery: DR 5/— while wearing armor or using a shield.</p>' : ''; },
  open(R, O) {
    const feats = chosenFeats().filter(f => /^advanced (weapon|armor) training$/i.test(f.n)).length;
    if ((C.adv || []).length > feats) O.push({ id: 'advtrain', label: 'ASK YOUR GM', title: 'Advanced training options without the feats', body: `${(C.adv || []).length} option(s) chosen and ${feats} Advanced Weapon/Armor Training feat(s) taken. Taking them in place of a training increase is a table rule (the guide's Ask Your GM #3).` });
    for (const x of R.fighter.wt) if (!WGROUPS[x.pick]) O.push({ id: 'wt:' + x.pick, label: 'CHECK', title: `Weapon group not found: ${x.pick}`, body: 'Pick a group from the list.' });
  },
  chartCol: { title: 'Wpn trn.', cell: l => { const n = levelsIn('Fighter', l); const k = levelsWith('Fighter', n, /weapon training \d/i).length; return k ? '+' + k : ''; } },
  fromPath(bp, c, part) { const m = /weapon training \(([^)]+)\)/i.exec(part('training|weapon') + ' ' + part.levels); if (m) { const g = Object.keys(WGROUPS).find(x => lc(x) === lc(m[1]) || lc(x.split(', ').reverse().join(' ')) === lc(m[1])); if (g) c.wt = { 5: g }; } },
};

const MANEUVERS = ['bull rush', 'dirty trick', 'disarm', 'drag', 'grapple', 'overrun', 'reposition', 'steal', 'sunder', 'trip'];
CLASS_RULES.Brawler = {
  key: 'Str',
  featSlots(n) {
    const out = replacedBy('unarmed strike') ? [] : [{ key: 'brIUS', lvl: charLevelOf('Brawler', 1), why: 'Brawler 1: unarmed strike', fixed: 'Improved Unarmed Strike' }];
    return out.concat(replacedBy('bonus combat feats') ? [] : bonusFeatSlots('Brawler', n, /bonus combat feat/i, k => `Brawler ${k}: bonus combat feat`, 'brb', ALLOW.combat));
  },
  mtLevels(n) { return replacedBy('maneuver training') ? [] : levelsWith('Brawler', n, /maneuver training \d/i); },
  effects(n) { const ac = replacedBy('ac bonus') ? 0 : lastNum('Brawler', n, /AC bonus \+(\d)/i); return ac && !['medium', 'heavy'].includes(armorWorn()) ? [{ t: 'ac', type: 'dodge', v: ac, src: 'Brawler AC bonus (light or no armor; also CMD)' }] : []; },
  calc(R, M, n) {
    R.brawler = { n, flex: replacedBy('martial flexibility') ? 0 : 3 + Math.floor(n / 2), ko: replacedBy('knockout') ? 0 : lastNum('Brawler', n, /knockout (\d)\/day/i), koDC: 10 + Math.floor(n / 2) + Math.max(M.Str, M.Dex), dmg: sizedDice('Brawler', 'Unarmed Damage', n), mt: trainingBonuses(this.mtLevels(n), C.mt) };
  },
  attacks(R, M, n) {
    if (replacedBy('unarmed strike')) return [];
    const amf = Math.max(0, ...C.gear.filter(g => !g.off && !g.forComp).map(g => +((/amulet of mighty fists \+(\d)/i.exec(g.item) || [])[1] || 0)));
    const row = { weapon: 'Unarmed strike', cls: 'Brawler', abil: 'Str', dmgAbil: 'Str', enh: Math.max(+C.unarmedEnh || 0, amf), dmg: R.brawler.dmg, hand: 'one', crit: 'x2', note: 'Brawler unarmed strike: full Str to damage, lethal or nonlethal.' };
    const rows = [row];
    if (n >= 2 && !replacedBy("brawler's flurry")) {
      const main = []; for (let b = R.bab; main.length === 0 || b > 0; b -= 5) main.push(b - R.bab);
      const extra = [0, ...(n >= 8 ? [-5] : []), ...(n >= 15 ? [-10] : [])];
      rows.push(Object.assign({}, row, { weapon: "Brawler's flurry", its: [...main, ...extra].sort((a, b) => b - a).map(x => x - 2), note: 'Full attack as two-weapon fighting (−2 on every attack), full Str on each hit. Extra attacks at 8th and 15th.' }));
    }
    return rows;
  },
  classCard(R, n) {
    const b = R.brawler; const ml = this.mtLevels(n);
    return `<div class="card"><h2>Brawler</h2><table><tr><th class="n">Brawler lvl</th><th>Maneuver training</th></tr>${ml.map(l => { const x = b.mt.find(y => y.lvl === l); return `<tr><td class="n">${l}</td><td>${sel('mt.' + l, [['', '—'], ...MANEUVERS.map(m => { const r = rating('maneuver', m.replace(/\b\w/g, ch => ch.toUpperCase())); return [m, (r ? '★' + r.rating + ' ' : '') + m]; })])} ${x ? `<b>+${x.bonus}</b> CMB and CMD` : ''}</td></tr>`; }).join('') || '<tr><td colspan="2" class="mut small">From 3rd level.</td></tr>'}</table>
      <p class="small">Unarmed strike <b>${esc(b.dmg)}</b> (${esc(sizeNameNow())}) · enhancement (an amulet of mighty fists on the Gear tab counts) ${inp('unarmedEnh', 'number', 'min="0" max="5" style="width:46px" placeholder="0"')} · Martial flexibility <b>${b.flex}/day</b>${b.ko ? ` · Knockout <b>${b.ko}/day</b>, DC ${b.koDC}` : ''}</p>
      <p class="hint">The unarmed strike and brawler's flurry rows are on the Attacks table (Gear tab). Brawler levels count as fighter and monk levels for feat prerequisites. The AC bonus is a dodge bonus to AC and CMD in light or no armor.</p></div>`;
  },
  sheetBoxes(R) { const b = R.brawler; return statBox('', 'Unarmed damage', esc(b.dmg), null) + (b.flex ? statBox('', 'Martial flexibility', b.flex + '/day', null) : '') + (b.ko ? statBox('', 'Knockout', b.ko + '/day', 'knockout_dc', 'DC ' + b.koDC) : '') + (b.mt.length ? statBox('', 'Maneuver training', b.mt.map(x => `${esc(x.pick)} +${x.bonus}`).join('<br>'), null) : ''); },
  trackers(R, box) { const b = R.brawler; return (b.flex ? `<p class="small"><b>Martial flexibility</b> (${b.flex})<br>${box('flex', b.flex)}</p>` : '') + (b.ko ? `<p class="small"><b>Knockout</b> ${box('ko', b.ko)}</p>` : ''); },
  chartCol: { title: 'Unarmed', cell: l => { const n = levelsIn('Brawler', l); return n ? colAt('Brawler', 'Unarmed Damage', n) : ''; } },
  template(b, c) { const x = b.brawler || {}; for (const [l, m] of Object.entries(x.maneuver_training || {})) (c.mt = c.mt || {})[l] = lc(m); },
  fromPath(bp, c, part) { const t = part('maneuver'); if (t) { const picks = MANEUVERS.map(x => [x, lc(t).indexOf(x)]).filter(x => x[1] >= 0).sort((a, b) => a[1] - b[1]).map(x => x[0]); c.mt = {}; [3, 7, 11, 15, 19].forEach((l, i) => { if (picks[i]) c.mt[l] = picks[i]; }); } },
};

// Ranger combat style feat lists: [[ranger level, [feat names]], ...] read from the style text
function styleTiers(rec) {
  if (!rec) return [];
  const split = s => s.replace(/\s+and\s+/g, ', ').split(/,\s*/).map(x => x.trim()).filter(Boolean);
  const out = []; const first = /following list[^:]*: ([^.]+)\./.exec(rec.text); if (first) out.push([2, split(first[1])]);
  for (const m of rec.text.matchAll(/At (\d+)\w\w level, he adds ([^.]+?) to the list/g)) out.push([+m[1], split(m[2])]);
  return out;
}
const styleRec = () => optFind('style', C.style);
CLASS_RULES.Ranger = {
  key: 'Dex',
  tabs: [['bond', "Hunter's bond", 'class']],
  companionLevel(n) { return C.hbond === 'companion' && n >= 4 && !replacedBy("hunter's bond") ? n - 3 : 0; },
  featSlots(n) {
    const st = styleRec(); const tiers = styleTiers(st);
    const out = replacedBy('combat style feat') ? [] : bonusFeatSlots('Ranger', n, /combat style feat/i, k => `Ranger ${k}: combat style feat`, 'rs',
      k => st ? ALLOW.list(tiers.filter(t => t[0] <= k).flatMap(t => t[1]), st.n.toLowerCase() + ' style feat') : null, () => ({ noPrereq: 'Prerequisites waived (combat style feat)' }));
    if (n >= 3 && !replacedBy('endurance')) out.push({ key: 'rsEnd', lvl: charLevelOf('Ranger', 3), why: 'Ranger 3: Endurance', fixed: 'Endurance' });
    return out;
  },
  picks(n, re, sel, inc) { // favored enemies / terrains: [{ lvl, pick, bonus }]
    const lv = levelsWith('Ranger', n, re); const out = lv.map(l => ({ lvl: l, pick: (C[sel] || {})[l] || '', bonus: 2 }));
    for (const l of lv.slice(1)) { const t = out.find(x => x.lvl === +((C[inc] || {})[l])); if (t) t.bonus += 2; }
    return out;
  },
  calc(R, M, n) {
    R.ranger = { n, fe: replacedBy('favored enemy') ? [] : this.picks(n, /favored enemy/i, 'fe', 'feInc'), ft: replacedBy('favored terrain') ? [] : this.picks(n, /favored terrain/i, 'ftr', 'ftrInc'), empathy: n + M.Cha, track: Math.max(1, Math.floor(n / 2)) };
  },
  classCard(R, n) {
    const r = R.ranger; const st = styleRec(); const E = CLS('Ranger').enemies || [], T = CLS('Ranger').terrains || [];
    const tbl = (list, path, incPath, opts, kind, word) => list.length ? `<table><tr><th class="n">Ranger lvl</th><th>${word}</th><th class="n">Bonus</th><th>+2 goes to</th></tr>${list.map((x, i) => `<tr><td class="n">${x.lvl}</td><td>${sel(path + '.' + x.lvl, [['', '—'], ...opts.map(o => { const rr = rating(kind, o.replace(/\s*\(.*\)$/, '')) || rating(kind, o); return [o, (rr ? '★' + rr.rating + ' ' : '') + o]; })])}</td><td class="n"><b>+${x.bonus}</b></td><td>${i ? sel(incPath + '.' + x.lvl, [['', '—'], ...list.slice(0, i + 1).map(y => [String(y.lvl), (y.pick || 'level ' + y.lvl)])]) : ''}</td></tr>`).join('')}</table>` : '';
    return `<div class="card"><h2>Ranger</h2><div class="row"><label>Combat style ${optSel('style', D.options.style || [], 'style')}</label></div>${optDetails(st, 'style')}
      ${st ? `<p class="small">Style feats: ${styleTiers(st).map(([l, fs]) => `${l}th: ${fs.map(esc).join(', ')}`).join(' · ')}. Prerequisites are waived; the benefits need light, medium or no armor.</p>` : ''}
      <h3>Favored enemies</h3>${tbl(r.fe, 'fe', 'feInc', E, 'enemy', 'Creature type')}
      ${r.ft.length ? `<h3>Favored terrains</h3>${tbl(r.ft, 'ftr', 'ftrInc', T, 'terrain', 'Terrain')}` : ''}
      <p class="hint">Favored enemy: +bonus on Bluff, Knowledge, Perception, Sense Motive and Survival checks and weapon attack and damage rolls against that type. Favored terrain: +bonus on initiative, Knowledge (geography), Perception, Stealth and Survival there. These are situational and are not added to the totals. Hunter's bond and the companion are on their own tab.</p></div>`;
  },
  bondCard(R, n) {
    if (n < 4) return `<div class="card"><h2>Hunter's bond</h2><p class="mut">From 4th ranger level.</p></div>`;
    const repl = replacedBy("hunter's bond");
    return `<div class="card"><h2>Hunter's bond ${gLink((G.sections || {})["Hunter's Bond"] || (G.sections || {})['Animal Companions'])}</h2>${repl ? `<div class="issue">Hunter's bond is replaced by ${esc(repl)}.</div>` : ''}
     <div class="row"><label><input type="radio" name="hbond" data-p="hbond" value="companion" ${C.hbond === 'companion' ? 'checked' : ''}> ${sq(rating('bond', 'Animal companion'))}Animal companion (effective druid level ${n - 3})</label><label><input type="radio" name="hbond" data-p="hbond" value="allies" ${C.hbond === 'allies' ? 'checked' : ''}> ${sq(rating('bond', 'Companions') || rating('bond', 'Allies'))}Bond with allies</label></div>
     ${C.hbond === 'allies' ? `<p class="small">As a move action, grant allies within 30 ft. half your favored enemy bonus against your current quarry type (+${Math.floor(Math.max(0, ...R.ranger.fe.map(x => x.bonus)) / 2)}) for ${Math.max(1, R.mod.Wis)} round(s).</p>` : ''}</div>`;
  },
  sheetBoxes(R) { const r = R.ranger; return (r.fe.length ? statBox('', 'Favored enemies', r.fe.map(x => `${esc(x.pick || '?')} +${x.bonus}`).join('<br>'), null) : '') + (r.ft.length ? statBox('', 'Favored terrains', r.ft.map(x => `${esc((x.pick || '?').replace(/\s*\(.*\)$/, ''))} +${x.bonus}`).join('<br>'), null) : '') + statBox('', 'Wild empathy', sgn(r.empathy), null); },
  sheetNotes(R, n) { return `<p class="small">Track: +${R.ranger.track} on Survival to follow tracks.${n >= 9 && !replacedBy('evasion') ? ' Evasion.' : ''}${n >= 11 && !replacedBy('quarry') ? ' Quarry (+2 attack, auto-confirm crits; +4 at 19th).' : ''} Combat style feats need light, medium or no armor.</p>`; },
  open(R, O, n) { if (n >= 2 && !C.style && !replacedBy('combat style feat')) O.push({ id: 'style', label: 'CHECK', title: 'Ranger combat style not chosen', body: 'Pick a combat style on the Class tab; it sets which feats the combat style slots accept.' }); },
  chartCol: { title: 'Fav. enemies', cell: l => { const n = levelsIn('Ranger', l); return n ? levelsWith('Ranger', n, /favored enemy/i).length : ''; } },
  fromPath(bp, c, part) {
    const st = namesIn(part('style'), (D.options.style || []).map(x => x.n))[0]; if (st) c.style = st;
    const hb = part("hunter's bond|bond|companion"); c.hbond = !hb ? 'allies' : /\ballies|party|companions \(/i.test(hb) && !/animal companion/i.test(hb) ? 'allies' : 'companion'; if (c.hbond === 'companion') c.comp.kind = companionIn(hb.split(/,?\s+or\s+|[;.]/)[0]);
    const fe = namesIn(part('favored enem|enem'), CLS('Ranger').enemies || []); if (fe.length) { c.fe = {}; [1, 5, 10, 15, 20].forEach((l, i) => { if (fe[i]) c.fe[l] = fe[i]; }); }
  },
};

/* Guided steps (src/68-steps.js) */
CLASS_RULES.Fighter.todo = function (R, n) { const wl = this.wtLevels(n), m = wl.filter(l => !(C.wt || {})[l]); return wl.length ? [{ tab: 'class', t: `Weapon training groups (${wl.length - m.length} of ${wl.length})`, done: !m.length, focus: `[data-p="wt.${m[0]}"]` }] : []; };
CLASS_RULES.Brawler.todo = function (R, n) { const ml = this.mtLevels(n), m = ml.filter(l => !(C.mt || {})[l]); return ml.length ? [{ tab: 'class', t: `Maneuver training (${ml.length - m.length} of ${ml.length})`, done: !m.length, focus: `[data-p="mt.${m[0]}"]` }] : []; };
CLASS_RULES.Ranger.todo = function (R, n) {
  const r = R.ranger || { fe: [], ft: [] }; const out = [];
  if (n >= 2 && !replacedBy('combat style feat')) out.push({ tab: 'class', t: 'Choose a combat style', done: !!C.style, focus: '[data-p="style"]' });
  const fe = r.fe.filter(x => !x.pick); if (r.fe.length) out.push({ tab: 'class', t: `Favored enemies (${r.fe.length - fe.length} of ${r.fe.length})`, done: !fe.length, focus: fe.length ? `[data-p="fe.${fe[0].lvl}"]` : '' });
  const ft = r.ft.filter(x => !x.pick); if (r.ft.length) out.push({ tab: 'class', t: `Favored terrains (${r.ft.length - ft.length} of ${r.ft.length})`, done: !ft.length, focus: ft.length ? `[data-p="ftr.${ft[0].lvl}"]` : '' });
  if (n >= 4 && !replacedBy("hunter's bond") && C.hbond === 'companion') out.push({ tab: 'bond', t: 'Choose an animal companion', done: !!(C.comp && C.comp.kind), focus: '[data-p="comp.kind"]' });
  return out;
};
