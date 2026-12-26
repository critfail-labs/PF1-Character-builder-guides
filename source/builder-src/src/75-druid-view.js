/* ---------- druid: nature bond and companion (wild shape: 75-wild-shape-view.js) ---------- */
const COMP = byName(D.companions);
function parseComp(rec) {
  if (!rec) return null;
  const t = rec.text.replace(/\s+/g, ' ');
  const sec = (re) => { const m = re.exec(t); return m ? m[1] : ''; };
  const start = sec(/Starting Statistics: (.*?)(?=\d+\w\w-Level Advancement|$)/);
  const advM = /(\d+)\w\w-Level Advancement: (.*?)(?=Source|$)/.exec(t);
  const fields = s => {
    const f = {}; const g = re => { const m = re.exec(s); return m ? m[1].trim() : null; };
    f.size = g(/Size (\w+)/); f.speed = g(/Speed ([^;]+)/); f.nat = +(g(/AC \+(\d+) natural armor/) || 0);
    f.attack = g(/(?<!Special )Attacks? ((?:\([^)]*\)|[^;(])+)/); f.sa = g(/Special Attacks ([^;]+)/); f.sq = g(/Special Qualities ([^;]+)/);
    // the bustard's advancement says "Attack Str +2" for its ability scores
    f.abil = {}; const ab = g(/(?:Ability Scores|Attack(?= Str)) ([^;]+)/); if (ab) for (const m of ab.matchAll(/(Str|Dex|Con|Int|Wis|Cha) ([+\-–]?\d+|—)/g)) f.abil[m[1]] = m[2] === '—' ? null : +m[2].replace('–', '-');
    return f;
  };
  return { n: rec.n, start: fields(start), adv: advM ? fields(advM[2]) : null, advLevel: advM ? +advM[1] : null, text: rec.text, u: rec.u, src: rec.src };
}
// Effective druid level for the animal companion: each class's companionLevel hook (druid nature bond,
// ranger hunter's bond, cleric Animal domain), added together (levels that grant a companion stack).
const bondLevels = () => hookAll('companionLevel', (h, n) => h(n) || 0).reduce((a, b) => a + b, 0);
function compLevel() { const own = bondLevels(); return Math.min(20, bondFeats(own).reduce((t, x) => t + x.v, own)); } // Boon Companion and the like: 75-companion-master.js
function companionCalc(R) {
  const eff = compLevel(); if (!eff || !C.comp.kind) return eff ? { eff, none: true } : null;
  const P = parseComp(COMP.get(lc(C.comp.kind))); if (!P) return { eff, none: true };
  const row = D.companion_table[eff - 1];
  const [, hd, bab, fb, rb, wb, skills, feats, natBonus, sdBonus, tricks, special] = row;
  const X = compArchCalc(P, eff, hd); // companion archetypes (75-companion-archetypes.js)
  const advd = P.adv && eff >= P.advLevel && X.advKind !== 'all';
  const G = masterGives(P, eff, hd, (advd && P.adv.size) || P.start.size || 'Medium'), size = G.size; // what the character's classes and feats give it (75-companion-master.js)
  const abil = {}; const incLv = D.companion_table.filter(r => r[0] <= eff && /Ability score increase/i.test(r[11])).map(r => r[0]);
  const E = companionGearFx();
  for (const [src, fx] of X.fx) E.push(...parseEffects(fx, src)); E.push(...G.fx);
  const allFeats = [...(C.comp.feats || []), ...X.feats.map(f => f[0]), ...G.feats.map(f => f[0])];
  for (const f of allFeats) { const fx = compFeatEffect(f, hd); if (fx) E.push(...parseEffects(fx, 'Feat: ' + f)); }
  E.push(...parseEffects(C.comp.effects, 'Other'));
  for (const a of ABIL) {
    const from = a === 'Cha' && G.body === 'Cha' && !G.setAbil.Cha ? 'Con' : a; // an undead mount: its Constitution is its Charisma
    const s = a === 'Con' && G.body !== 'Con' ? null : G.setAbil[a] ? G.setAbil[a].v : P.start.abil[from] ?? X.abilSet[from]; if (s == null) { abil[a] = { total: null, parts: [] }; continue; }
    const base = [{ src: G.setAbil[a] ? G.setAbil[a].src : P.start.abil[from] == null ? 'Archetype: ' + X.list.find(x => x.rule.abilSet)?.n : 'Starting', v: s }];
    if (X.advAbil[from]) base.push({ src: `Archetype: ${X.noAdv} (instead of the ${P.advLevel}th-level advancement)`, v: X.advAbil[from] });
    if (advd && P.adv.abil[from] && !X.advKind) base.push({ src: P.advLevel + 'th-level advancement', v: P.adv.abil[from] });
    base.push(...G.abil.filter(x => x.a === from).map(({ src, v }) => ({ src, v })));
    if ((a === 'Str' || a === 'Dex') && sdBonus) base.push({ src: 'Str/Dex bonus (table)', v: sdBonus });
    const n = incLv.filter(l => [a, from].includes((C.comp.incs || {})[l])).length; if (n) base.push({ src: 'Ability score increases', v: n });
    const low = G.minAbil[a], had = base.reduce((t, x) => t + x.v, 0); if (low && had < low.v) base.push({ src: `${low.src}: at least ${low.v}`, v: low.v - had });
    abil[a] = stat(base, t => t === a, E);
  }
  const M = {}; for (const a of ABIL) M[a] = abil[a].total == null ? 0 : mod(abil[a].total);
  const sz = SIZES[size] || [0, 0];
  const hide = allFeats.filter(f => lc(f) === 'improved natural armor').length; // may be taken again
  const nat = P.start.nat + (advd ? P.adv.nat : 0) + natBonus + X.nat + hide + G.nat.reduce((t, x) => t + x.v, 0);
  const acFx = E.filter(e => e.t === 'ac' && e.v != null).map(e => ({ src: e.src, type: e.type, v: e.v })); stack(acFx);
  const acOn = acFx.filter(p => p.on).reduce((s, p) => s + p.v, 0);
  const ac = { total: 10 + M.Dex + nat + sz[0] + acOn, parts: [{ src: '10', v: 10 }, { src: 'Dex', v: M.Dex }, { src: `Natural armor (${P.start.nat} start${advd ? ' + ' + P.adv.nat + ' advancement' : ''} + ${natBonus} table${X.nat ? ` ${X.nat} ${X.list.find(x => x.rule.nat9).n}` : ''}${hide ? ` + ${hide} Improved Natural Armor` : ''}${G.nat.map(x => ` + ${x.v} ${x.src}`).join('')})`, v: nat, type: 'natural' }, ...(sz[0] ? [{ src: 'Size', v: sz[0] }] : []), ...acFx] };
  const touch = 10 + M.Dex + sz[0] + acFx.filter(p => p.on && !['armor', 'natural', 'shield'].includes(p.type)).reduce((s, p) => s + p.v, 0);
  const ff = ac.total - Math.max(0, M.Dex) - acFx.filter(p => p.on && p.type === 'dodge').reduce((s, p) => s + p.v, 0);
  const body = G.body ? M[G.body] : 0, half = v => G.halfHp ? Math.floor(v / 2) : v, extra = G.hp.reduce((t, x) => t + x.v, 0);
  const tough = allFeats.some(f => lc(f) === 'toughness') ? Math.max(3, hd) : 0;
  const hpFx = E.filter(e => e.t === 'hp' && e.v != null).reduce((s, e) => s + e.v, 0);
  const hp = { faq: half(Math.floor(hd * 4.5) + body * hd + tough + hpFx + extra), up: half(hd * 5 + body * hd + tough + hpFx + extra), parts: [{ src: `${hd} HD × 4.5, rounded down (FAQ / PFS method)`, v: Math.floor(hd * 4.5), alt: hd * 5 }, ...(G.body ? [{ src: `${G.body} ${sgn(body)} × ${hd}`, v: body * hd }] : []), ...G.hp, ...(tough ? [{ src: 'Toughness', v: tough }] : []), ...E.filter(e => e.t === 'hp' && e.v != null).map(e => ({ src: e.src, v: e.v }))] };
  const saveAs = { good: Math.max(fb, wb), bad: Math.min(fb, wb) };
  const save = {}; for (const [k, a, b] of [['fort', G.body || 'Con', fb], ['ref', 'Dex', rb], ['will', 'Wis', wb]]) save[k] = stat([{ src: 'Base save', v: G.save[k] ? saveAs[G.save[k]] : b }, { src: a, v: M[a] }], t => t === k || t === 'saves', E);
  const init = stat([{ src: 'Dex', v: M.Dex }], t => t === 'init', E);
  const atkFx = stat([], t => t === 'attack', E).total, dmgFx = stat([], t => t === 'damage', E).total;
  const attacks = companionAttacks({ P, advd, eff, bab, M, size: sz[0], feats: allFeats, atkFx, dmgFx, X, grown: G.dice }); // 75-companion-attacks.js
  // maneuvers: Dex instead of Str for the bonus of a Tiny or smaller animal; deflection, dodge and the like also raise CMD
  const cmb = bab + (SIZE_ORDER.indexOf(size) <= 2 ? M.Dex : M.Str) + sz[1], cmd = 10 + bab + M.Str + M.Dex + sz[1] + acFx.filter(raisesCmd).reduce((s, p) => s + p.v, 0);
  return { eff, P, row, hd, bab, size, abil, M, ac, touch, ff, hp, save, init, cmb, cmd, attacks, skills: skills + G.ranks, feats, tricks: tricks * X.trickMul + G.tricks, special: compSpecials(eff, X, G), speed: G.speeds.reduce((v, f) => f(v), caSpeed((advd && P.adv.speed) || P.start.speed, X.speed)) + (X.speed && X.speedNote ? ` (+${X.speed} ${X.speedNote})` : ''), sa: (advd && P.adv.sa) || P.start.sa, sq: P.start.sq, incLv, advd, X, G, archLines: X.lineFor(M), devotion: !X.replaced.devotion && eff >= 6 };
}
/* The companion table's special abilities up to level eff ("3: Evasion"), with each one a companion archetype
   replaces shown as replaced. */
function compSpecials(eff, X, G) {
  return D.companion_table.filter(r => r[0] <= eff && r[11] !== '—').map(r => r[0] + ': ' + r[11].split(/,\s*/).map(f => { const by = X.replaced[lc(f)], no = G.lost[lc(f)]; return by ? `${f} (replaced by ${by})` : no ? `${f} (not for a ${no}'s animal)` : f; }).join(', '));
}
function compFeatEffect(f, hd) {
  const b = lc(f.replace(/\s*\(.*\)$/, ''));
  if (b === 'improved initiative') return 'init +4'; if (b === 'iron will') return 'will +2'; if (b === 'lightning reflexes') return 'ref +2'; if (b === 'great fortitude') return 'fort +2'; if (b === 'dodge') return 'AC dodge +1';
  return '';
}
function wildShapeText(cls = 'Druid') { const m = /Wild Shape \(Su\):([\s\S]*?)(?=\n\n[A-Z][\w' ]+ \((Ex|Su|Sp)\):|$)/.exec((CLS(cls) || {}).text || '') || (cls !== 'Druid' && [0, wildShapeText()]); return m ? m[1].trim() : ''; }
const rsel = (kind, n) => sq(rating(kind, n));
/* Companion tab: each class's bondCard (druid nature bond, ranger hunter's bond), the animal companion,
   then bondExtra (druid wild shape), then the Leadership cohort. */
VIEWS.bond = (R) => hookAll('bondCard', (f, n) => f(R, n)).join('') + companionCard(R) + hookAll('bondExtra', (f, n) => f(R, n)).join('') + cohortCard(R); // cohort: 77-cohort.js
CLASS_RULES.Druid.bondCard = function (R) {
  const L = levelsIn('Druid'), repl = bondLost(), bond = druidBond(), must = druidRules().find(r => r.must), said = druidRules().filter(r => r.what || r.doms || r.more || r.not || r.must);
  const radio = (v, text) => `<label${must && must.must !== v ? ' class="mut"' : ''}><input type="radio" name="bond" data-p="bond" value="${v}" ${bond === v ? 'checked' : ''} ${must ? 'disabled' : ''}> ${rsel('bond', text)}${text}</label>`;
  let h = `<div class="card"><h2>Nature bond ${gLink((G.sections || {})['Nature Bond'])}</h2>${repl ? `<div class="issue">Nature bond is replaced by ${esc(repl)}. Read the archetype for what it gives instead.</div></div>` : ''}`;
  if (repl) return h;
  h += `${said.length ? `<div class="issue">${said.map(r => `<b>${esc(r.arch)}:</b> ${r.must ? `always ${r.must === 'domain' ? 'a domain' : 'an animal companion'}` : 'an animal companion or a domain'}${r.what ? `; the companion must be ${esc(r.what)}` : ''}${r.doms || r.more || r.not ? '; the list below shows the domains it can take' : ''}.`).join(' ')}</div>` : ''}
   <div class="row">${radio('companion', 'Animal companion')}${radio('domain', 'Domain')}${said.length ? '' : radio('herbalism', 'Druidic herbalism')}</div>`;
  if (bond === 'herbalism') { const r = (COPT.get('druid-herbalism') || [])[0]; h += `<p><b>Free herbal concoctions per day: ${Math.max(0, R.mod.Wis)}</b> (your Wisdom modifier). More cost ${L >= 4 ? 'half' : 'as much as'} the price of brewing the potion${L >= 7 ? ', and take 1 minute' : ''}.</p>${r ? `<pre style="white-space:pre-wrap;font:12.5px/1.45 Georgia,serif">${esc(r.text)}</pre>` : ''}`; }
  if (bond === 'domain') {
    const list = druidDomainList(), names = druidDomainNames(), two = druidRules().find(r => r.second && L >= r.second);
    const groups = {}; for (const d of list) { const k = d.grp === 'druid-domains' ? 'Druid (terrain) domains' : d.parent ? d.parent + ' subdomains' : 'Cleric domains open to druids'; (groups[k] = groups[k] || []).push(d); }
    const pick = (path, v) => `<select data-p="${path}"><option value="">Choose a domain…</option>${v && !list.some(x => x.n === v) ? `<option value="${esc(v)}" selected>${esc(v)} (not allowed by your archetype)</option>` : ''}${Object.entries(groups).map(([k, ds]) => `<optgroup label="${esc(k)}">${ds.map(x => { const rt = rating('domain', x.n); return `<option value="${esc(x.n)}" ${x.n === v ? 'selected' : ''}>${rt ? '★' + rt.rating + ' ' : ''}${esc(x.n)}</option>`; }).join('')}</optgroup>`).join('')}</select>`;
    h += `<p>${pick('domain', names[0])}${two ? ' ' + pick('domain2', C.domain2) : ''}</p>`;
    for (const d of domainsOf('Druid')) { const r = rating('domain', d.n); h += `${r ? `<div class="issue ok">${sq(r)} ${esc(r.note || '')} ${gLink(r.page, null, r.g)}</div>` : ''}<pre style="white-space:pre-wrap;font:12.5px/1.45 Georgia,serif">${esc(d.text)}</pre><p class="small">${esc(books(d.src))} · <a href="${esc(url(d) || '#')}" target="_blank">Archives of Nethys ↗</a></p>`; }
    if (names.length) h += `<p class="small">Domain powers use 3 + Wisdom modifier (${3 + R.mod.Wis}) where the text says so; your effective cleric level is your druid level (${L}). Subdomains and terrain domains: <span class="pill p-ask">ASK YOUR GM</span> if your table limits them.</p>`;
  }
  h += '</div>';
  return h;
};
function companionSheetCard(R) {
  const c = R.comp; if (!c || c.none) return '';
  return `<div class="card"><h2>Companion: ${esc(C.comp.name || c.P.n)} <span class="small mut">${esc(c.P.n)}${c.X.list.length ? ' (' + esc(c.X.list.map(x => x.n).join(', ')) + ')' : ''}, ${esc(c.size)}, ${c.hd} HD</span></h2><p class="small">HP <b>${c.hp.faq}</b> (4.5/HD; ${c.hp.up} at 5/HD) · AC <b>${c.ac.total}</b>, touch ${c.touch}, flat-footed ${c.ff} · Fort ${sgn(c.save.fort.total)} Ref ${sgn(c.save.ref.total)} Will ${sgn(c.save.will.total)} · Init ${sgn(c.init.total)} · CMB ${sgn(c.cmb)} CMD ${c.cmd} · Speed ${esc(c.speed || '')}</p><p class="small">${ABIL.map(x => `${x} ${c.abil[x].total ?? '—'}`).join(' · ')}</p><p class="small">${compAttackText(c)} · Feats: ${[...(C.comp.feats || []), ...c.X.feats.map(f => f[0])].map(esc).join(', ')}</p>${C.comp.skills || C.comp.tricks ? `<p class="small">${[C.comp.skills && 'Skills: ' + esc(C.comp.skills), C.comp.tricks && 'Tricks: ' + esc(C.comp.tricks)].filter(Boolean).join(' · ')}</p>` : ''}${c.archLines.length ? `<p class="small">${c.archLines.map(([, l, t]) => esc(t)).join('; ')}</p>` : ''}${C.expected && C.expected.comp_hp != null ? `<p class="small ${C.expected.comp_hp === c.hp.faq && C.expected.comp_ac === c.ac.total ? 'ok' : 'bad'}">Guide: HP ${C.expected.comp_hp}, AC ${C.expected.comp_ac}</p>` : ''}</div>` + packSheetCards(R);
}
function companionOpen(R, O) {
  const c = R.comp; compArchOpen(R, O); packOpen(O);
  if (c && !c.none) O.push({ id: 'comphp', label: 'ASK YOUR GM', title: 'Animal companion hit points', body: `Shown as 4.5 per Hit Die rounded down (the FAQ/PFS method): ${c.hp.faq}. At 5 per Hit Die it would be ${c.hp.up}. Pick the method your table uses.` });
  if (c && C.gear.some(g => g.forComp)) O.push({ id: 'compslots', label: 'ASK YOUR GM', title: 'Magic items on the companion', body: 'Which slots an animal can use depends on its body shape. Confirm with your GM that each companion item fits a slot it has.' });
}
function companionCard(R) {
  let h = '';
  const cl = compLevel();
  if (cl) {
    const c = R.comp;
    const mount = cl === Math.min(20, heldClasses().reduce((t, [k, n]) => t + (choiceComp(k, n) === 'mount' ? n : 0), 0)); // all of it from mount picks
    h += `<div class="card"><h2>${mount ? 'Mount' : 'Animal companion'} <span class="small mut">effective druid level ${cl}${bondFeats(bondLevels()).map(x => `, ${esc(x.src)} +${x.v}`).join('')}</span> ${gLink((G.sections || {})['Animal Companions'])}</h2><div class="row"><label>Name ${inp('comp.name')}</label><label>Animal <select data-p="comp.kind"><option value="">Choose…</option>${C.comp.kind && COMP.get(lc(C.comp.kind)) && compBarred(COMP.get(lc(C.comp.kind))) ? `<option value="${esc(C.comp.kind)}" selected>${esc(C.comp.kind)} (not allowed by your archetype)</option>` : ''}${companionList().sort((a, b) => ((rating('companion', b.n) || {}).rating || 0) - ((rating('companion', a.n) || {}).rating || 0) || a.n.localeCompare(b.n)).map(x => { const rt = rating('companion', x.n); return `<option value="${esc(x.n)}" ${x.n === C.comp.kind ? 'selected' : ''}>${rt ? '★' + rt.rating + ' ' : ''}${esc(x.n)}</option>`; }).join('')}</select></label>${compSplits() ? `<label>Druid levels this one has ${inp('comp.levels', 'number', 'min="1" max="20" style="width:56px" placeholder="all"')}</label>` : ''}</div>${compLimitText() ? `<div class="issue">${esc(compLimitText())}</div>` : ''}${compSplits() ? '<p class="hint">Your archetype can keep several companions that share your effective druid level. The first one is shown in full, the others under "The rest of the pack".</p>' : ''}`;
    if (c && !c.none) {
      const r = rating('companion', c.P.n); const X = c.X;
      const en = C.eitr && EITR() && EITR().note('Animal companion', 'bond');
      h += `${r ? `<div class="issue ok">${sq(r)} ${esc(r.note || '')} ${gLink(r.page, null, r.g)}</div>` : ''}
      ${en ? `<div class="issue"><span class="pill p-3p">ELEPHANT IN THE ROOM</span> ${esc(en)} <span class="small mut">Depends on the Elephant in the Room switch (Start tab): the guide's companion rating and its feat advice.</span></div>` : ''}
      ${mount && !mountFits(c.size) ? `<div class="issue bad">Too small to ride: this mount is ${esc(c.size)}, and a ${esc(sizeNameNow() || 'Medium')} rider needs one at least one size larger (the Undersized Mount feat allows the same size).</div>` : ''}
      ${compArchPicker(c)}${masterCard(c)}
      <div class="grid" style="margin-top:8px">
       ${ABIL.map(a => `<div class="stat" data-bd="comp.abil.${a}"><div class="k">${a}</div><div class="v">${c.abil[a].total ?? '—'} <span class="small">${c.abil[a].total == null ? '' : '(' + sgn(c.M[a]) + ')'}</span></div></div>`).join('')}</div>
      <div class="grid" style="margin-top:8px">
       ${statBox('comp.hp', 'HP <span class="pill p-ask">ASK YOUR GM</span>', c.hp.faq, 'comp_hp', `4.5/HD rounded down; ${c.hp.up} at 5/HD`)}
       ${statBox('comp.ac', 'AC', c.ac.total, 'comp_ac', `touch ${c.touch}, flat-footed ${c.ff}`)}
       ${statBox('comp.save.fort', 'Fort', sgn(c.save.fort.total))}${statBox('comp.save.ref', 'Ref', sgn(c.save.ref.total))}${statBox('comp.save.will', 'Will', sgn(c.save.will.total), null, c.devotion ? 'devotion: +4 morale vs enchantment' : '')}
       ${statBox('comp.init', 'Init', sgn(c.init.total))}${statBox('', 'BAB', '+' + c.bab)}${statBox('', 'CMB / CMD', sgn(c.cmb) + ' / ' + c.cmd)}${statBox('', 'Size', esc(c.size))}${statBox('', 'HD', c.hd)}
      </div>
      <p class="small"><b>Attacks:</b> ${compAttackText(c) || '—'}. Natural attacks don't get iterative attacks.${c.eff >= 9 ? ' At 9th: Multiattack if it has three or more natural attacks, otherwise a second attack at −5.' : ''}</p>
      <p class="small"><b>Speed</b> ${esc(c.speed || '')} · <b>Special attacks</b> ${esc(c.sa || '—')} · <b>Special qualities</b> ${esc(c.sq || '—')}${c.advd ? ` · advanced at ${c.P.advLevel}th` : c.P.advLevel ? ` · advances at ${c.P.advLevel}th` : ''}</p>
      <p class="small"><b>Table:</b> ${c.skills} skill ranks · ${c.feats} feats · ${c.tricks} bonus tricks${X.trickMul > 1 ? ' (doubled)' : ''} · ${c.special.map(esc).join('; ')}</p>
      ${c.archLines.length ? `<p class="small"><b>From its archetype${X.list.length > 1 ? 's' : ''}:</b> ${c.archLines.map(([n, l, t]) => `${l > 1 ? l + ': ' : ''}${esc(t)}${X.list.length > 1 ? ` <span class="mut">(${esc(n)})</span>` : ''}`).join('; ')}</p>` : ''}
      ${X.noAdv && c.P.advLevel ? `<p class="small">${esc(X.noAdv)} replaces its ${c.P.advLevel}th-level ${X.advKind === 'all' ? `advancement: it stays ${esc(c.P.start.size || 'its starting size')} and gets` : 'ability changes: it gets'} ${Object.entries(COMP_ARCH_RULES[X.noAdv].advAbil).map(([a, v]) => a + ' +' + v).join(', ')} instead${c.eff < c.P.advLevel ? ` at ${c.P.advLevel}th` : ''}.</p>` : ''}
      <div class="row small">${c.incLv.map(l => `<label>Ability increase at ${l} ${sel('comp.incs.' + l, [['', 'choose…'], ...ABIL])}</label>`).join('') || ''}</div>
      <h3>Feats (${(C.comp.feats || []).length} / ${c.feats})</h3>${X.feats.length + c.G.feats.length ? `<p class="small">Bonus feats: ${[...X.feats, ...c.G.feats].map(([f, a]) => esc(f) + ' <span class="mut">(' + esc(a) + ')</span>').join(', ')}</p>` : ''}${X.featList.length ? `<p class="small">Its archetype also lets it pick: ${X.featList.map(([f]) => { const ff = findFeat(f); return ff ? ruleLink('feat', ff.n, f) : esc(f); }).join(', ')}.</p>` : ''}<div>${(C.comp.feats || []).map((f, i) => { const ff = findFeat(f); return `<span class="chip">${sq(rating('companion-feat', f) || rating('feat', f))}${ff ? ruleLink('feat', ff.n, f) : esc(f)}<button class="btn x" data-del="comp.feats" data-i="${i}">×</button></span>`; }).join('')}</div>
      ${picker('cfeat', PICK.feat(n => (C.comp.feats = C.comp.feats || []).push(n), 'Add companion feat…'))}
      <p class="small">Other companion effects ${inp('comp.effects', 'text', 'style="width:300px" placeholder="e.g. AC enhancement +1"')} · Gear marked "companion" on the Gear tab applies here.</p>
      <p class="small">Skills ${inp('comp.skills', 'text', 'style="width:300px" placeholder="e.g. Perception +8, Stealth +6"')} Tricks ${inp('comp.tricks', 'text', 'style="width:260px" placeholder="e.g. attack, come, defend, heel"')} <span class="mut">Shown on the sheet and in the exports.</span></p>
      <details><summary class="small">Rule text: ${esc(c.P.n)}</summary><pre style="white-space:pre-wrap;font:12.5px/1.45 Georgia,serif">${esc(c.P.text)}</pre><p class="small"><a href="${esc(url(c.P) || '#')}" target="_blank">Archives of Nethys ↗</a></p></details>
      <details><summary class="small">Companion rules (base statistics, link, share spells …)</summary><pre style="white-space:pre-wrap;font:12.5px/1.45 Georgia,serif">${esc(D.companion_text)}</pre></details>`;
    }
    h += packCard(R) + '</div>';
  }
  return h;
}
CLASS_RULES.Druid.bondExtra = function (R) {
  const L = levelsIn('Druid'); let h = '';
  h += wildShapeCard(R) || (replacedBy('wild shape') ? '' : `<div class="card"><h2>Wild shape: not yet (level ${L < 4 ? 4 : 6})</h2></div>`); // 75-wild-shape-view.js
  const has = n => !replacedBy(n), goliath = hasArch('Goliath Druid');
  const line = [has('wild empathy') && `Wild empathy: d20 ${sgn(R.wildEmpathy)} (druid level + Cha)${goliath ? ', only with creatures that are Large or larger' : ''}.`, has('nature sense') && 'Nature sense: +2 Knowledge (nature) and Survival (included in skills).',
    L >= 4 && has("resist nature's lure") && "Resist nature's lure: +4 on saves against fey spell-like and supernatural abilities and plant-targeting effects (not in the save totals).", L >= 4 && goliath && "Face nature's might: +4 on saves against giants' spell-like and supernatural abilities (not in the save totals).",
    L >= 9 && has('venom immunity') && 'Venom immunity.', 'Druids may not wear metal armor or use metal shields.'].filter(Boolean).join(' ');
  h += `<div class="card"><h2>Other druid features</h2><p class="small">${esc(line)}</p></div>`;
  return h;
};

/* Quick start: the animal named first in a guide's companion text ("A big cat companion", "a Wolf or Dog").
   Each companion is matched by its name, its words reversed ("Cat, Big" → "big cat") and the animals in brackets. */
function companionIn(text) {
  const al = []; for (const x of D.companions) {
    const base = x.n.replace(/\s*\(.*\)$/, ''); al.push([x.n, x.n], [base, x.n]); if (base.includes('/')) for (const a of base.split('/')) al.push([a, x.n]);
    if (base.includes(', ')) al.push([base.split(', ').reverse().join(' '), x.n]);
    const inner = /\(([^)]*)\)$/.exec(x.n); if (inner) for (const a of inner[1].split(/[,/]/)) al.push([a.trim(), x.n]);
  }
  const hit = namesIn(text, al.map(a => a[0]))[0]; return hit ? al.find(a => a[0] === hit)[1] : '';
}
CLASS_RULES.Druid.fromPath = function (bp, c, part) {
  const t = part('nature bond|bond'); if (!t) return;
  const first = t.split(/,?\s+or\s+|[;]|\.(?:\s|$)/)[0];
  const opts = D.domains.filter(druidDomainOk); const d = namesIn(first, opts.map(x => x.n).concat(opts.map(x => x.n.replace(/ Domain$/, ''))))[0];
  if (d) { c.bond = 'domain'; c.domain = (domainRec(d) || {}).n || d; } else { c.bond = 'companion'; c.comp.kind = companionIn(first); }
  // what the plan's archetypes don't allow is left open for quick build to fill
  withChar(c, () => { const rec = c.comp.kind && COMP.get(lc(c.comp.kind)), dr = c.domain && domainRec(c.domain); if (rec && compBarred(rec)) c.comp.kind = ''; if (dr && !druidDomainFits(dr)) c.domain = ''; });
};
