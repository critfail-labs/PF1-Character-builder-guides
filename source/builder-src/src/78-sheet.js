/* ---------- character sheet (Vessa layout) ----------
   The sheet is laid out like the Vessa Thrennic level-12 sheet: four letter-size pages (1 abilities, defense,
   saves, combat, attacks, special abilities; 2 skills, race, feats, traits, gear; 3 spells and per-day resources;
   4 summary and tactics, rulings, round tracker, plus the leveling chart; 5 portrait and backstory, only when the
   Story tab has either). It opens and closes with the Sheet
   toggle in the top-right corner (or the S key), sits beside the tabs on a wide screen, and is rebuilt from R after
   every render while open, so it always shows the current choices. Closed, it holds no HTML at all.
   Every number has a breakdown (data-bd, see 76-breakdowns.js): hover or Tab to it for the tip, click to pin it.
   Blue names open their rules text. A number that changed since the last render flashes with the change. */
const SHEET = { open: false, prev: null, c: null };
const ALIGNMENTS = ['', 'LG', 'NG', 'CG', 'LN', 'N', 'CN', 'LE', 'NE', 'CE'];
const CR_XP = [0, 400, 600, 800, 1200, 1600, 2400, 3200, 4800, 6400, 9600, 12800, 19200, 25600, 38400, 51200, 76800, 102400, 153600, 204800, 307200];

// building blocks
const sn = (k, txt, bd, cls = '') => `<b class="sn ${cls}" data-lk="${esc(k)}"${bd ? ` data-bd="${esc(bd)}" tabindex="0"` : ''}>${txt}</b>`;
const sbox = (label, inner, cls = '') => `<div class="sf ${cls}"><div class="sv">${inner}</div><div class="sl">${label}</div></div>`;
const shead = t => `<div class="sh">${esc(t)}</div>`;
const tipAttr = t => t ? ` data-tip="${esc(t)}" tabindex="0"` : '';
const sLink = (kind, n, txt) => `<a class="sk" data-${kind}="${esc(n)}">${esc(txt || n)}</a>`;
const pageFoot = (n, of) => `<div class="pf">${esc(C.name)} · MathFinder 1e character sheet · page ${n} of ${of} · hover values for breakdowns, click blue names for rules</div>`;

function sheetHtml(R) {
  const pages = [sheetPage1(R), sheetPage2(R), sheetPage3(R), sheetPage4(R)]; if (storyHas()) pages.push(sheetPage5());
  return pages.map((p, i) => `<section class="pg">${p}${pageFoot(i + 1, pages.length)}</section>`).join('');
}

/* ----- page 1: identity, abilities, defense, saves, combat, attacks, special abilities ----- */
function sheetPage1(R) {
  const L = C.level, O = openItems(R).filter(o => !o.done).length;
  const race = C.race.mode === 'custom' ? `${C.race.name} (${rpTotal().tot} RP)` : C.race.std;
  const size = sizeNameNow(), fp = focusPath();
  let h = `<div class="st">${C.art ? `<a class="stok" data-tab="story" title="Picture and token: Story tab">${tokenTag(64)}</a>` : ''}<input class="sname" data-p="name" value="${esc(C.name)}" aria-label="Character name"${C.name.length > 24 ? ` style="font-size:${Math.max(1.3, 2.6 * 24 / C.name.length).toFixed(2)}em"` : ''}><span class="stag">MathFinder RPG Character Sheet${gestaltOn() ? ' <span class="pill p-house">GESTALT</span>' : ''}</span></div>
  <div class="ssub">${O ? `${O} open item${O > 1 ? 's' : ''} on the Rulings tab` : 'All rulings recorded'} · ${C.rulings.length} ruling${C.rulings.length === 1 ? '' : 's'}${fp ? ' · build path: ' + esc(fp.bp.n) : ''}${C.gambit ? ' · Gambit house rules' : ''}${C.eitr ? ' · Elephant in the Room on' : ''}</div>
  <div class="srow ids">
   ${sbox('Class &amp; level', `<span class="sk"${tipAttr(heldClasses().map(([c, n]) => `${c} ${n}`).join(', ') + (C.favored && C.favored !== C.cls ? '; favored class ' + C.favored : ''))}>${esc(classSummary())}</span>`, 'w3')}
   ${sbox('Archetypes', C.archetypes.length ? C.archetypes.map(a => sLink('arch', a)).join(', ') : '<span class="mut">none</span>', 'w3')}
   ${sbox('Race', C.race.mode === 'custom' ? `<span class="sk" data-bd="rp" tabindex="0">${esc(race)}</span>` : sLink('rule', C.race.std, race), 'w2')}
   ${sbox('Align', `<select data-p="alignment" aria-label="Alignment">${ALIGNMENTS.map(a => `<option ${a === C.alignment ? 'selected' : ''}>${a}</option>`).join('')}${ALIGNMENTS.includes(C.alignment) ? '' : `<option selected>${esc(C.alignment)}</option>`}</select>`)}
   ${sbox('Size', `<span${tipAttr(`${size}: ${sgn(R.size[0])} AC and attack, ${sgn(R.size[1])} CMB and CMD.`)}>${esc(size)}</span>`, 'w1')}
   ${sbox('CR', `<span${tipAttr(`A character with class levels and PC gear counts as CR = level (${L}). Used when this character is run as an NPC.`)}>${L}</span>`)}
   ${sbox('XP', `<span${tipAttr(`XP award for CR ${L} (Core Rulebook table 12-2).`)}>${CR_XP[L].toLocaleString()}</span>`, 'w1')}
   ${sbox('Player', `<input data-p="player" value="${esc(C.player)}" aria-label="Player">`, 'w1')}
  </div>
  <div class="srow">${sbox('Personality / notes', `<input data-p="notes" value="${esc(C.notes)}" placeholder="One line: how this character talks and acts" aria-label="Personality">`, 'wide')}</div>`;
  // abilities | defense
  h += `<div class="sgrid g1"><div>${shead('Ability scores')}<div class="abh"><span></span><span>Score</span><span>Modifier</span></div>
   ${ABIL.map(a => `<div class="ab"><span class="abl">${a.toUpperCase()}</span>${sn('abil.' + a, R.abil[a].total, 'abil.' + a, 'bx u')}${sn('mod.' + a, sgn(R.mod[a]), 'mod.' + a, 'bx')}</div>`).join('')}</div>
   <div>${shead('Defense')}${sheetDefense(R)}</div></div>`;
  // saves | initiative, speed, combat
  h += `<div class="sgrid g2"><div>${shead('Saving throws')}${sheetSaves(R)}</div><div>${shead('Initiative / speed / combat')}${sheetCombat(R)}</div></div>`;
  h += shead('Attacks') + sheetAttacks(R);
  h += shead('Special abilities & class features') + sheetSpecial(R);
  return h;
}
function sheetDefense(R) {
  const house = C.hpView !== 'raw';
  const hpMain = house ? R.hp.house : R.hp.raw, hpAlt = house ? R.hp.raw : R.hp.house;
  const ac = ty => sumParts(R.ac, p => acCol(p) === ty);
  const cols = [['base', 'Base'], ['armor', 'Armor'], ['dex', 'Dex'], ['natural', 'Natural'], ['deflection', 'Deflect'], ['dodge', 'Dodge'], ['shield', 'Shield'], ['size', 'Size'], ['other', 'Other']]
    .filter(([k]) => !['size', 'other'].includes(k) || ac(k));
  const defs = sheetDefenses(R);
  return `<div class="srow hp">${sbox('Hit points', sn('hp', hpMain + (house && R.hp.house !== R.hp.raw ? '*' : ''), 'hp', 'big'), 'w2')}${sbox(house ? 'RAW-avg HP' : 'House-rule HP', sn('hpalt', hpAlt, 'hpalt', 'mid'), 'w2')}
    ${sbox('HP note', `<span class="note">${house ? '* uses the average rounded up after 1st level (house rule); the RAW average (rounded down) is shown for reference.' : 'RAW average hit points; the house-rule value (rounded up) is shown for reference.'}${R.hp.rolled != null ? ` Rolled: ${R.hp.rolled}.` : ''} ${esc(R.hp.conNote)}</span>`, 'w5 left')}</div>
   <div class="srow ac">${sbox('AC', sn('ac', R.ac.total, 'ac', 'big u'), 'w2')}${sbox('Touch', sn('touch', R.touch.total, 'touch', 'big u'), 'w2')}${sbox('Flat-footed', sn('ff', R.ff.total, 'ff', 'big u'), 'w2')}${sbox('Max Dex', sn('maxdex', R.maxdex == null ? '—' : '+' + R.maxdex, 'armor', 'big u'), 'w2')}
    ${sbox('Armor', `<span class="note">${R.armor ? esc(R.armor) + ' armor · ' : 'No armor · '}check penalty ${sn('acp', R.acp, 'armor')} · spell failure ${sn('asf', R.asf + '%', 'armor')}</span>`, 'w3 left')}</div>
   <div class="srow acp">${cols.map(([k, t]) => sbox(t, sn('ac.' + k, k === 'base' ? 10 : sgn(ac(k)), 'actype.' + k, k === 'base' || k === 'dex' ? '' : 'u'))).join('')}</div>
   <div class="srow">${sbox('Miss chances / DR / resist / immune / SR', defs || '<span class="mut">None yet. Gear and buffs with effects such as <code>dr =5</code>, <code>sr =20</code> or <code>resist:fire =10</code> show here.</span>', 'wide left')}</div>`;
}
// DR, SR, resistances and immunities from effects (targets dr, sr, resist:<energy>, immune:<thing>, miss)
function sheetDefenses(R) {
  const out = [];
  for (const e of R.E) {
    const t = e.t; const v = e.set != null ? e.set : e.v; if (v == null || !/^(dr|sr|resist|immune|miss)\b/.test(t)) continue;
    const label = t === 'dr' ? `DR ${v}` : t === 'sr' ? `SR ${v}` : t === 'miss' ? `${v}% miss chance` : t.startsWith('resist') ? `Resist ${t.split(':')[1] || ''} ${v}` : `Immune ${t.split(':')[1] || ''}`;
    out.push(`<span class="sk"${tipAttr('From ' + e.src)}>${esc(label)}</span>`);
  }
  return out.join(' &nbsp; ');
}
function sheetSaves(R) {
  const col = (s, c) => sumParts(R.save[s], p => SAVE_COL[c](s, p));
  const row = (s, name) => `<div class="sv5"><span class="abl">${name}</span>${sn('sv.' + s, sgn(R.save[s].total), 'save.' + s, 'bx')}${sn('svb.' + s, col(s, 'base'), 'savepart.' + s + '.base', 'bx u')}${sn('sva.' + s, sgn(col(s, 'abil')) + ' ' + SAVE_ABIL[s], 'savepart.' + s + '.abil', 'bx')}${sn('svr.' + s, sgn(col(s, 'res')), 'savepart.' + s + '.res', 'bx u')}${sn('svm.' + s, sgn(col(s, 'misc')), 'savepart.' + s + '.misc', 'bx u')}</div>`;
  return `<div class="sv5 hd"><span></span><span>Total</span><span>Base</span><span>Ability</span><span>Resist</span><span>Misc</span></div>${row('fort', 'FORTITUDE')}${row('ref', 'REFLEX')}${row('will', 'WILL')}`;
}
function sheetCombat(R) {
  const its = []; for (let b = R.bab; its.length === 0 || b > 0; b -= 5) its.push('+' + b);
  const moves = (R.moves || []).map(x => `<span class="sk"${tipAttr(x.src.join('\n'))}>${esc(x.mode)} ${x.ft} ft${x.man ? ' (' + x.man + ')' : ''}</span>`);
  const reach = /Large|Huge/.test(sizeNameNow()) ? 10 : 5;
  const senses = sheetSenses();
  const K = R.casterCalc[0];
  return `<div class="srow cb">${sbox('Initiative', sn('init', sgn(R.init.total), 'init', 'big u'))}${sbox('BAB', sn('bab', its.join('/'), 'bab', 'mid u'))}${sbox('CMB', sn('cmb', sgn(R.cmb.total), 'cmb', 'mid'))}${sbox('CMD', sn('cmd', R.cmd.total, 'cmd', 'mid'))}</div>
   <div class="srow">${sbox('Speed', `${sn('speed', R.speed.total + ' ft', 'speed', 'u')}${moves.length ? ' &nbsp; ' + moves.join(' &nbsp; ') : ''}`, 'wide left')}</div>
   <div class="sline"><span${tipAttr(`${sizeNameNow()} creatures have ${reach} ft reach.`)}>Reach ${reach} ft</span>${senses.length ? ' | ' + senses.map(esc).join(', ') : ''}${K ? ` | Concentration ${sn('conc', sgn(K.conc.total), 'conc.0')}` : ''}${R.sneak.total ? ` | Sneak attack ${sn('sneak', '+' + R.sneak.total + 'd6', 'sneak')}` : ''}</div>`;
}
function sheetSenses() {
  const names = C.race.mode === 'custom' ? [...C.race.traits.map(t => t.n), ...((typeInfo(C.race.type) || {}).senses || [])] : ((RACE.get(lc(C.race.std)) || {}).traits || []);
  return [...new Set(names.filter(n => /darkvision|low-light|scent|blindsense|blindsight|tremorsense|see in darkness/i.test(n)))];
}
function sheetAttacks(R) {
  const rows = R.attacks.map((x, i) => `<div class="atk"><div class="sf"><div class="sv left"><b>${esc(x.label || 'attack')}</b></div><div class="sl">Weapon / attack</div></div>
    ${sbox('Attack bonus', sn('atk' + i, x.its[0] === 'auto' ? 'auto-hit' : x.its.map(sgn).join('/'), 'atk.' + i))}
    ${sbox('Note', `<span class="note">${esc([x.crit, x.a.note, x.prof === false ? 'not proficient' : ''].filter(Boolean).join(' · ')) || '&nbsp;'}</span>`)}
    ${sbox('Damage', sn('dmg' + i, esc(x.dmg), 'dmg.' + i))}</div>`).join('');
  return rows || '<p class="snote">No attacks yet. Add weapons on the Gear &amp; wealth tab.</p>';
}
// class features to date (one line per feature; the latest entry of a feature that grows, like sneak attack +3d6)
function sheetFeatures() {
  const byKey = new Map();
  for (const ft of featuresUpTo()) for (const raw of ft.text.split(/,\s*/)) {
    const x = raw.trim(); if (!x || x === '—') continue;
    const key = ft.cls + '|' + lc(x).replace(/\s*[+(]?\d.*$/, '').replace(/\s+\d+\/day$/, '');
    byKey.set(key, { n: x, cls: ft.cls, n0: (byKey.get(key) || {}).n0 || ft.n, l: (byKey.get(key) || {}).l || ft.l, last: ft.n, rep: replacedBy(x) });
  }
  return [...byKey.values()];
}
function sheetSpecial(R) {
  const boxes = hookAll('sheetBoxes', (f, n) => f(R, n)).join('');
  const feats = sheetFeatures();
  const rows = [
    ...hbAbilityRows().map(r => [`<b>${esc(r.e.n)}</b>`, `${esc(r.type)} (homebrew): ${esc(r.line)}`]), // soul kind, boons... (56-homebrew-packs.js)
    ...(R.mythic ? [[`<b>Mythic ${esc(R.mythic.path)} ${R.mythic.tier}</b>`, `Mythic power ${R.mythic.power}/day, surge +${R.mythic.surge}; ${esc(R.mythic.features.join(', '))}`], ...R.mythic.abilities.map(a => [`<b>${esc(a.n)}</b>`, `Path ability (${esc(a.path)}, tier ${a.tier})`]), ...R.mythic.feats.map(f => [`<b>${esc(f)}</b>`, 'Mythic feat'])] : []), // 99-mythic.js
    ...C.archetypes.map(an => { const a = ARCH.get(lc(an)); return [sLink('arch', an), 'Archetype' + (a && (a.repl || []).length ? ': replaces ' + esc(a.repl.join(', ')) : '')]; }),
    ...choicePicks().map(p => [p.rec && p.rec.text ? `<a class="sk" data-copt="${esc(p.grp + '|' + p.rec.n)}">${esc(p.n)}</a>` : `<b>${esc(p.n)}</b>`, `${esc(p.label)} (${esc(p.cls)} ${p.k})${p.rec && p.rec.text ? ': ' + esc(briefText(p.rec.text, 110)) : ''}`]),
    ...feats.map(f => [f.rep ? `<span class="strike">${esc(f.n)}</span>` : `<b>${esc(f.n)}</b>`, f.rep ? `replaced by ${esc(f.rep)}` : `${esc(f.cls)} ${f.n0}${f.last !== f.n0 ? ` (improves to class level ${f.last})` : ''}`])
  ];
  return (boxes ? `<div class="cboxes">${boxes}</div>` : '') +
    (rows.length ? `<table class="sab">${rows.map(([a, b]) => `<tr><td>${a}</td><td>${b}</td></tr>`).join('')}</table>` : '<p class="snote">No class features yet.</p>') +
    hookAll('sheetNotes', (f, n) => f(R, n)).join('') +
    `<p class="snote">Values include the gear and bonuses marked On (Gear &amp; wealth tab).</p>`;
}

/* ----- page 2: skills, race, feats, traits, gear ----- */
function sheetPage2(R) {
  const sk = allSkillNames().filter(n => R.skill[n].r > 0 || R.vpSub[n]);
  const skRow = n => { const s = R.skill[n], abil = R.mod[s.a], misc = s.total - s.r - abil; const vs = R.vpSub[n] && R.vpSub[n].v > s.total ? R.vpSub[n] : null;
    return `<tr><td>${s.cs ? '<b>' + esc(n) + '</b>' : esc(n)}</td><td class="n">${sn('sk.' + n, sgn(vs ? vs.v : s.total), 'skill.' + n, 'u')}</td><td class="n">${s.r}</td><td class="n">${sgn(abil)}</td><td class="n">${misc ? sgn(misc) : '-'}</td></tr>`; };
  let h = `<div class="sgrid g3"><div>${shead('Skills')}<table class="stb"><tr><th>Skill</th><th class="n">Total</th><th class="n">Ranks</th><th class="n">Abil</th><th class="n">Class/misc</th></tr>${sk.map(skRow).join('') || '<tr><td colspan="5" class="mut">No ranks yet (Skills tab).</td></tr>'}</table>
    <p class="snote">${sn('ranks', `${R.ranksUsed} of ${R.ranksAvail.total} skill ranks used`, 'ranks')} (${esc(R.ranksAvail.perLevel)} per level). Bold = class skill.</p></div>
   <div>${shead(C.race.mode === 'custom' ? `Race: ${C.race.name} (${rpTotal().tot} RP, ${C.race.power})` : 'Race: ' + C.race.std)}${sheetRace()}</div></div>`;
  const fs = chosenFeats();
  h += shead('Feats') + (fs.length ? `<div class="scol2">${fs.map(f => `<div>${sLink('feat', f.n)} <span class="mut small">(${esc(f.slot.why === 'Character level ' + f.lvl ? 'lvl ' + f.lvl : f.slot.why)})</span></div>`).join('')}</div>` : '<p class="snote">No feats yet (Feats tab).</p>');
  const fcbHp = fcbCount('hp', C.level), fcbSk = fcbCount('skill', C.level);
  h += shead('Traits & class choices') + `<div class="scol2">${C.traits.map(t => `<div>${sLink('trait', t.n)} <span class="small">${esc(t.effect || '')}</span></div>`).join('') || '<div class="mut">No traits yet.</div>'}</div>
   <div class="sline2">${[C.school && sLink('rule', C.school), C.bloodline && esc('Bloodline: ' + C.bloodline), (C.domains || []).length && esc('Domains: ' + C.domains.join(', ')), (C.blessings || []).length && esc('Blessings: ' + C.blessings.join(', ')), C.deity && esc('Deity: ' + C.deity),
      (fcbHp || fcbSk) && `<span class="sk"${tipAttr(`Favored class (${favored()}) bonus taken on ${fcbHp + fcbSk} levels.`)}>FCB: ${[fcbHp && '+' + fcbHp + ' hp', fcbSk && '+' + fcbSk + ' skill ranks'].filter(Boolean).join(', ')}</span>`].filter(Boolean).join(' &nbsp; ')}</div>`;
  h += shead('Gear (market / paid)') + `<table class="stb gear"><tr><th>Item</th><th class="n">Market</th><th class="n">Paid</th><th class="n">Sells for</th><th>Notes</th></tr>${C.gear.map(g => `<tr class="${g.off ? 'na' : ''}"><td>${findItem(g.item) ? sLink('item', g.item) : esc(g.item)}${g.forComp ? ' <span class="small mut">(companion)</span>' : ''}</td><td class="n">${(+g.market || 0).toLocaleString()}</td><td class="n">${gearPaid(g).toLocaleString()}</td><td class="n">${gearSell(g).toLocaleString()}</td><td class="small">${esc([g.how, g.note].filter(Boolean).join(' · '))}${g.effects ? ' · ' + fxSummary(g.effects) : ''}</td></tr>`).join('') || '<tr><td colspan="5" class="mut">No gear yet (Gear &amp; wealth tab).</td></tr>'}
   <tr class="tot"><td>TOTALS</td><td class="n">${R.wealth.market.toLocaleString()}</td><td class="n">${sn('paid', R.wealth.paid.toLocaleString(), 'wealth', 'u')}</td><td class="n">${R.wealth.sell.toLocaleString()}</td><td>Unspent: ${gp(R.wealth.left)}${R.wealth.feats ? ` (after ${gp(R.wealth.feats)} of bought feats)` : ''} · WBL ${gp(R.wealth.budget)}</td></tr></table>`;
  return h;
}
function sheetRace() {
  if (C.race.mode === 'custom') { const t = rpTotal();
    return `<table class="srace">${t.parts.map(([n, v]) => { const base = n.replace(/^(Type|Size|Speed|Ability modifiers|Languages): /, ''); const isTrait = !/^(Type|Size|Speed|Ability modifiers|Languages): /.test(n);
      return `<tr><td>${isTrait ? sLink('rbt', n.replace(/\s*\(.*\)$/, ''), n) : esc(n)}</td><td class="n"><b>${v} RP</b></td></tr>`; }).join('')}</table><p class="snote">${sn('rp', `Total ${t.tot} RP of ${C.race.rpLimit}`, 'rp', 'u')}.</p>`; }
  const r = RACE.get(lc(C.race.std)) || {}, rep = stdReplaced();
  const std = (r.traits || []).filter(t => !rep.has(lc(t))).map(t => { const rec = raceTraitsOf(r.n).find(x => x.kind === 'standard' && lc(x.n) === lc(t)); return `<tr><td>${rec ? sLink('rtrait', r.n + '|' + rec.n, t) : esc(t)}</td><td></td></tr>`; });
  const alt = (C.race.alts || []).map(a => `<tr><td>${sLink('rtrait', r.n + '|' + a.n, a.n)}</td><td class="n small">alternate${a.effect ? ': ' + fxSummary(a.effect) : ''}</td></tr>`);
  return `<table class="srace">${[...std, ...alt].join('') || '<tr><td class="mut">No racial traits listed.</td></tr>'}</table>`;
}

/* ----- page 3: spells, companion, per-day resources ----- */
function sheetPage3(R) {
  let h = '';
  for (const K of R.casterCalc) h += withCaster(K, () => sheetSpells(K));
  if (!R.casterCalc.length) h += shead('Spells') + '<p class="snote">This character casts no spells.</p>';
  const comp = companionSheetCard(R); if (comp) h += shead('Companion') + `<div class="sinset">${comp}</div>`;
  const coh = cohortSheetLine(R); if (coh) h += shead('Leadership') + `<div class="sinset">${coh}</div>`; // 77-cohort.js
  const cards = hookAll('sheetCards', (f, n) => f(R, n)).join(''); if (cards) h += `<div class="sinset">${cards}</div>`;
  const box = (key, n) => { const used = +(C.used[key] || 0); let s = ''; for (let i = 0; i < n; i++) s += `<span class="box ${i < used ? 'used' : ''}" data-box="${key}" data-i="${i}"></span>`; return s; };
  const tr = hookAll('trackers', (f, n) => f(R, box, n)).join('') + extraTrackers(R, box);
  h += shead('Per-day resources') + `<div class="sres">${tr || '<p class="snote">No per-day class abilities.</p>'}<button class="btn noprint" data-act="rest">New day (clear all boxes)</button></div>`;
  return h;
}
function sheetSpells(K) {
  const i = K.ci.idx, book = spellBook(), spont = SB.spont;
  const lvls = Object.keys(K.spd).map(Number).sort((a, b) => a - b);
  const opp = (C.opp || []).filter(Boolean);
  const bonus = lvls.filter(s => s > 0).map(s => K.spd[s].bonus || 0).join('/');
  let h = shead(`Spells - ${K.ci.cls} ${K.ci.lv}${C.school && /wizard/i.test(K.ci.cls) ? ' (' + C.school.replace(/ School$/, '') + ')' : ''}`);
  h += `<div class="sline3">CL ${sn('cl' + i, K.cl, 'cl.' + i, 'u')} &nbsp; Concentration ${sn('conc' + i, sgn(K.conc.total), 'conc.' + i)} &nbsp; DC 10 + level ${sgn(R.mod[K.ca])} (${K.ca})${Object.entries(K.dcSchool).map(([k, v]) => ` (+${v} ${esc(k)})`).join('')}${opp.length ? ` &nbsp; Opposition: ${opp.map(esc).join(', ')}` : ''}<br><span class="small">Bonus spells (${K.ca} ${R.abil[K.ca].total}): ${bonus || 'none'}${K.slotLabel === 'school' ? ' · school slot: +1 each level' : K.domainSlots ? ' · domain slot: +1 each level' : ''} · ${spont ? 'spells known' : 'spells prepared'}</span></div>`;
  for (const s of lvls) {
    const d = K.spd[s]; const list = (book[s] || []).filter(Boolean); const atWill = typeof d.total === 'string';
    const key = (i ? 'sp' + i + '_' : 'sp') + s; const used = +(C.used[key] || 0);
    const boxAt = j => atWill ? '' : `<span class="box ${j < used ? 'used' : ''}" data-box="${key}" data-i="${j}"></span>`;
    const names = list.map((n, j) => { const base = n.replace(/\s*\(.*\)$/, ''); const sp = SPELL.get(lc(base)) || {}; const dc = sp.save && !/^none/i.test(sp.save) && s > 0 ? K.dcBase + s + (K.dcSchool[sp.sch] || 0) : null;
      return `<div>${spont ? '' : boxAt(j)}${sLink('spell', base, n)}${dc ? ` <span class="small mut">(DC ${dc})</span>` : ''}</div>`; }).join('');
    const slots = atWill ? (s === 0 ? 'at will' : d.total) : `${d.base}${d.bonus ? '+' + d.bonus : ''}${d.dom ? '+' + d.dom : ''} = ${d.total}`;
    h += `<div class="spl"><div class="splh"><b>${s === 0 ? '0' : s + ordSuffix(s)}</b>${sn('spd' + i + '.' + s, atWill ? 'at will' : d.total + '/day', 'spd.' + i + '.' + s)}</div><div class="splb"><div class="splm">${s > 0 ? `Base DC ${sn('dc' + i + '.' + s, K.dcBase + s, 'dc.' + i + '.' + s)}` : 'Cantrips (at will once prepared)'}<span>Slots: ${slots}</span>${spont && !atWill ? `<span class="slots">${Array.from({ length: d.total }, (_, j) => boxAt(j)).join('')}</span>` : ''}</div><div class="spln">${names || '<span class="mut small">None chosen yet (Spells tab).</span>'}</div></div></div>`;
  }
  return h;
}
const ordSuffix = n => n === 1 ? 'st' : n === 2 ? 'nd' : n === 3 ? 'rd' : 'th';

/* ----- page 4: summary and tactics, rulings, round tracker, leveling chart ----- */
function sheetPage4(R) {
  let h = shead('30-second summary & tactics') + `<div class="stac"><label>Summary<textarea data-p="summary" placeholder="Role, opening move, typical round, biggest threat...">${esc(C.summary)}</textarea></label><label>Tactics<textarea data-p="tactics" placeholder="Before combat, priorities, retreat...">${esc(C.tactics)}</textarea></label></div>`;
  const O = openItems(R).filter(o => !o.done);
  h += shead('Rulings') + `<ol class="srul">${C.rulings.map(r => `<li>${pill(r.label)}${esc(r.text)}${r.date ? ' <span class="mut">(' + esc(r.date) + ')</span>' : ''}</li>`).join('')}</ol>${C.rulings.length ? '' : '<p class="snote">No rulings recorded yet.</p>'}${O.length ? `<p class="snote warn">${O.length} open item${O.length > 1 ? 's' : ''} on the Rulings tab.</p>` : ''}`;
  const rd = C.used.round || 1;
  h += shead('Round tracker') + `<div class="row noprint"><button class="btn" data-act="round-">−</button><b>Round ${rd}</b><button class="btn" data-act="round+">Next round</button>${levelsIn('Bard') ? `<label><input type="checkbox" data-p="used.performing" ${C.used.performing ? 'checked' : ''}> Performing</label>` : ''}<button class="btn" data-act="round0">Reset</button></div>
   <table class="stb rt"><tr><th>Rd</th><th>HP (${C.hpView === 'raw' ? R.hp.raw : R.hp.house})</th><th>Effects running</th><th>Uses spent</th></tr>${[1, 2, 3, 4, 5, 6].map(n => `<tr class="${n === rd ? 'cur' : ''}"><td><b>${n}</b></td><td></td><td></td><td></td></tr>`).join('')}</table>`;
  h += shead('Leveling chart') + sheetChart();
  return h;
}
/* ----- page 5 (only with a backstory or picture, from the Story tab): portrait, token, backstory ----- */
function sheetPage5() {
  const paras = String(C.backstory || '').trim().split(/\n\s*\n/).filter(Boolean);
  return shead('Portrait & backstory') + `<div class="sstory">${C.art ? `<div class="sart"><img src="${C.art}" alt="Portrait of ${esc(C.name)}">${tokenTag(110)}</div>` : ''}
   <div class="sbs">${paras.length ? paras.map(t => `<p>${esc(t)}</p>`).join('') : '<p class="snote">No backstory yet: add one on the Story tab.</p>'}</div></div>`;
}
function sheetChart() {
  const cc = CR().chartCol, multiC = heldClasses().length > 1, gst = gestaltOn();
  let h = `<table class="stb chart"><tr><th class="n">Lvl</th>${multiC ? '<th>Class</th>' : ''}<th class="n">BAB</th><th class="n">F/R/W</th><th class="n">HP RAW/HR</th><th>Features</th><th>Feats</th><th class="n">Spells/day</th>${cc ? `<th class="n">${cc.title}</th>` : ''}</tr>`;
  for (let l = 1; l <= C.level; l++) {
    const bs = baseAt(l), per = x => hpPerm(l, x) - (l > 1 ? hpPerm(l - 1, x) : 0), sides = SIDES().map(sd => classLevelAt(l, sd));
    const ftxt = sides.map(([c2, n2]) => { const t = String(progRow(c2, n2)[5]).split(/,\s*/).filter(x => x && x !== '—').map(x => replacedBy(x) ? `<span class="strike">${esc(x)}</span>` : esc(x)).join(', '); return gst && t ? `<b>${esc(c2)}:</b> ${t}` : t; }).filter(Boolean).join(gst ? '<br>' : '');
    const fs = chosenFeats().filter(f => f.lvl === l).map(f => esc(f.n)).join(', ');
    const spd = casterInfos(l).map(ci => (casterInfos().length > 1 ? ci.cls.slice(0, 3) + ' ' : '') + (ci.SB.spd[ci.lv] || []).filter(x => x != null).join('/')).join('<br>');
    h += `<tr><td class="n">${l}</td>${multiC ? `<td>${sides.map(([a, b]) => esc(a) + ' ' + b).join(' // ')}</td>` : ''}<td class="n">+${bs.bab}</td><td class="n">+${bs.fort}/+${bs.ref}/+${bs.will}</td><td class="n">${per(false)}/${per(true)}</td><td>${ftxt}${l % 4 === 0 ? ` · +1 ${esc(C.increases[l] || '')}` : ''}</td><td>${fs}</td><td class="n">${spd}</td>${cc ? `<td class="n">${cc.cell(l)}</td>` : ''}</tr>`;
  }
  return h + '</table><p class="snote">Per-level HP here uses permanent scores (no gear).</p>';
}

/* ----- open, close, draw ----- */
function setSheet(on) {
  SHEET.open = !!on; document.body.classList.toggle('sheet-open', SHEET.open);
  const b = document.getElementById('bSheet'); if (b) { b.setAttribute('aria-pressed', String(SHEET.open)); b.innerHTML = SHEET.open ? 'Close sheet <span aria-hidden="true">✕</span>' : '<span aria-hidden="true">▤</span> Sheet'; }
  tipHide(); if (R) drawSheet(R);
}
function drawSheet(R) {
  const el = document.getElementById('sheet'); if (!el) return;
  if (!SHEET.open) { el.hidden = true; el.innerHTML = ''; SHEET.prev = null; return; }
  const top = el.scrollTop; el.hidden = false;
  el.innerHTML = `<div class="sbar"><b>Character sheet</b><span class="small">Hover or Tab to any number for its breakdown · click blue names for rules · S opens and closes</span><button class="btn noprint" data-act="printSheet">Print</button></div>${sheetHtml(R)}`;
  el.scrollTop = top; paintTokens(el); // token canvases (74-story.js)
  // flash the numbers that changed since the last draw, with the change
  const now = {}; for (const b of el.querySelectorAll('[data-lk]')) now[b.dataset.lk] = b.textContent;
  if (SHEET.prev && SHEET.c === C) for (const b of el.querySelectorAll('[data-lk]')) {
    const was = SHEET.prev[b.dataset.lk]; if (was === undefined || was === b.textContent) continue;
    const num = t => { const m = /^[+-]?\d+/.exec(String(t).trim().replace(/,/g, '')); return m ? +m[0] : null; };
    const a = num(was), z = num(b.textContent); b.classList.add('chg');
    if (a != null && z != null && a !== z) { b.classList.add(z > a ? 'up' : 'down'); b.insertAdjacentHTML('beforeend', `<sup class="dlt ${z > a ? 'up' : 'down'}">${sgn(z - a)}</sup>`); }
  }
  SHEET.prev = now; SHEET.c = C;
}
