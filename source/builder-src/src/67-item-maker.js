/* ---------- Item maker (Gear tab) ----------
   Step-by-step magic weapons, armor and shields (base item, masterwork, enhancement, special abilities,
   special material) and potions, scrolls and wands (class list, spell, caster level). Prices follow the
   Core Rulebook magic item tables (CRB p.460-462, p.478) and special materials (CRB p.154-155).
   The maker's state (MK) is not part of the character; "Add to gear" copies the result into C.gear with
   g.made = the recipe, so the row can be reopened in the maker and crafting pays the right amount. */
const MK = { mode: 'weapon', base: '', enh: 1, mw: true, abil: [], mat: '', matGp: 0, cls: '', spell: '', cl: '', charges: WAND_CHARGES, aq: '' };
const MK_MODES = [['weapon', 'Weapon'], ['armor', 'Armor'], ['shield', 'Shield'], ['potion', 'Potion'], ['scroll', 'Scroll'], ['wand', 'Wand']];
const isArmsMode = m => m === 'weapon' || m === 'armor' || m === 'shield';
const mkGroupOk = (m, g) => m === 'weapon' ? /^weapons-(?!ammo)/.test(g || '') : m === 'shield' ? g === 'armor-shield' : /^armor-(light|medium|heavy)$/.test(g || '');
const lbs = w => parseFloat(String(w || '').replace(/[^\d.]/g, '')) || 0;
const armorWeight = e => (e.g || '').replace('armor-', ''); // light | medium | heavy | shield

/* Special materials: cost(base record, mode) -> extra gp; mw: true when the masterwork cost is already included.
   Materials not listed here are "Other material", with a price typed in. */
const MATERIALS = {
  'Adamantine': { mw: true, cost: (e, m) => m === 'weapon' ? 3000 : ({ light: 5000, medium: 10000, heavy: 15000, shield: 5000 })[armorWeight(e)], note: 'Bypasses hardness under 20; armor gives DR (1/– light, 2/– medium, 3/– heavy).' },
  'Mithral': { mw: true, cost: (e, m) => m === 'weapon' ? 500 * lbs(e.wt) : ({ light: 1000, medium: 4000, heavy: 9000, shield: 1000 })[armorWeight(e)], note: 'Half weight. Armor counts one category lighter, max Dex +2, check penalty 3 less, spell failure 10% less.' },
  'Darkwood': { mw: false, cost: e => 10 * lbs(e.wt), note: 'Wooden items only. Half weight; a shield\'s check penalty is 2 less.' },
  'Cold iron': { mw: false, cost: (e, m, x) => (+e.gp || 0) + (x.enh > 0 ? 2000 : 0), note: 'Bypasses DR/cold iron (fey, demons). Double the base price, plus 2,000 gp once it has an enhancement.' },
  'Alchemical silver': { mw: false, cost: e => ({ Light: 20, 'One-Handed': 90, 'Two-Handed': 180 })[e.cat] ?? 90, note: 'Bypasses DR/silver (lycanthropes, devils). −1 damage (minimum 1).' },
  'Dragonhide': { mw: true, cost: e => (+e.gp || 0) + 150, note: 'Armor and shields only; double the masterwork price. Immune to the dragon\'s energy type does not apply; check with your GM.' },
};
/* Abilities sold in grades have one price line listing them all, e.g. Fortification "light (+1 bonus), moderate
   (+3 bonus), heavy (+5 bonus)". Each grade becomes its own entry, "Fortification (moderate)", with base = the item. */
const QV = new Map();
function qualityEntries(it) {
  const g = [...String(it.price || '').matchAll(/([^,()]+?)\s*\(\+(\d+) bonus\)/g)];
  if (g.length < 2) return [it];
  return g.map(([, lab, b]) => { const n = `${it.n} (${lab.trim()})`; let v = QV.get(lc(n));
    if (!v) { v = { n, base: it, grade: lab.trim(), slot: it.slot, price: `+${b} bonus`, get text() { return it.text; } }; QV.set(lc(n), v); } return v; });
}
/** A special ability by name. Seven names are both an armor and a weapon ability with another price and text (Ghost Touch,
    Defiant, Spell Storing...), so say which: m = weapon | armor | shield. */
const qItem = (n, m) => (m && abilitiesOf(m).find(it => lc(it.n) === lc(n))) || QV.get(lc(n)) || ITEM.get(lc(n)) || (D.items.filter(it => /quality$/.test(it.slot || '')).forEach(qualityEntries), QV.get(lc(n)));
const qLink = it => (it.base || it).n; // the rule text to open for an entry
/** Link to an ability's rule text. */
const abilityLink = (n, m) => `<a class="rl" data-item="${esc(n)}" data-mode="${m}">${esc(n)}</a>`;
const MKQ = {};
const mkQualities = m => MKQ[m] || (MKQ[m] = D.items.filter(it => m === 'weapon' ? it.slot === 'weapon quality' : m === 'shield' ? /^(shield|armor\/shield) quality$/.test(it.slot) : /^(armor|armor\/shield) quality$/.test(it.slot)).flatMap(qualityEntries));
/* Every special ability of a kind, also about 80 whose slot the source gives as "none" (Agile, Answering...): those are known
   by their price, "+1 bonus" or "+4,000 gp". The maker's list (mkQualities) leaves them out, having no fit rule for them. */
const ABILITIES = {};
const abilitiesOf = m => ABILITIES[m] || (ABILITIES[m] = mkQualities(m).concat(D.items.filter(it => (m === 'weapon' ? /^weapons-/ : /^armor-and-/).test(it.g || '') && !/quality$/.test(it.slot || '') && /^\+\d/.test(it.price || ''))));
/* Which weapons a special ability can go on, from the "can only be placed on…" line of each ability's text
   (Core Rulebook, Ultimate Equipment and later books). Abilities not listed fit any weapon. Ammunition can't be
   made here, so ammunition-only abilities follow the weapon that fires it. */
const W_IS = {
  melee: e => e.cat !== 'Ranged' && e.cat !== 'Ammunition',
  ranged: e => e.cat === 'Ranged' || !!e.rng,
  thrown: e => e.cat !== 'Ranged' && !!e.rng,
  projectile: e => e.cat === 'Ranged',
  firearm: e => /firearm/.test(e.g || '') || /firearm/i.test(e.prof || ''),
  bow: e => /\bbow\b|longbow|shortbow/i.test(e.n) && !/crossbow/i.test(e.n),
  crossbow: e => /crossbow/i.test(e.n),
  light: e => e.cat === 'Light',
  dmg: (e, t) => String(e.type || '').split(/\s*(?:or|and|,|\/)\s*/).includes(t),
};
const WEAPON_FIT = {
  'Adaptive': ['composite bows', e => W_IS.bow(e) && /composite/i.test(e.n)],
  'Anchoring': ['melee or thrown weapons', e => W_IS.melee(e) || W_IS.thrown(e)],
  'Conserving': ['projectile weapons, not firearms', e => W_IS.projectile(e) && !W_IS.firearm(e)],
  'Deadly': ['melee weapons that deal nonlethal damage (whip, sap)', e => W_IS.melee(e) && /whip|sap|nonlethal|blackjack/i.test(e.n)],
  'Designating (greater)': ['ranged weapons', W_IS.ranged], 'Designating (lesser)': ['ranged weapons', W_IS.ranged],
  'Disruption': ['bludgeoning melee weapons', e => W_IS.melee(e) && W_IS.dmg(e, 'B')],
  'Distance': ['ranged weapons', W_IS.ranged], 'Nimble Shot': ['ranged weapons', W_IS.ranged], 'Seeking': ['ranged weapons', W_IS.ranged],
  'Dry Load': ['firearms (their cartridges)', W_IS.firearm],
  'Endless Ammunition': ['bows and crossbows', e => W_IS.bow(e) || W_IS.crossbow(e)],
  'Second Chance': ['bows', W_IS.bow],
  'Impact': ['melee weapons that are not light', e => W_IS.melee(e) && !W_IS.light(e)],
  'Keen': ['piercing or slashing melee weapons', e => W_IS.melee(e) && (W_IS.dmg(e, 'P') || W_IS.dmg(e, 'S'))],
  'Vorpal': ['slashing melee weapons', e => W_IS.melee(e) && W_IS.dmg(e, 'S')],
  'Lucky': ['firearms', W_IS.firearm], 'Lucky, Greater': ['firearms', W_IS.firearm], 'Reliable': ['firearms', W_IS.firearm], 'Reliable (greater)': ['firearms', W_IS.firearm],
  'Returning': ['thrown weapons', W_IS.thrown],
};
for (const n of ['Advancing', 'Benevolent', 'Countering', 'Courageous', 'Dancing', 'Defending', 'Defiant', 'Dueling', 'Furious', 'Fury-Born', 'Furyborn', 'Ghost Touch', 'Glorious', 'Grayflame', 'Grounding', 'Guardian', 'Heartseeker', 'Invigorating', 'Ki Focus', 'Ki Intensifying', 'Lifesurge', 'Menacing', 'Mighty Cleaving', 'Mimetic', 'Negating', 'Neutralizing', 'Nullifying', 'Ominous', 'Pitfall', 'Quenching', 'Repositioning', 'Seaborne', 'Spell Storing', 'Spellstealing', 'Thawing', 'Throwing', 'Transformative', 'Valiant', 'Vicious', 'Wounding'])
  WEAPON_FIT[n] = ['melee weapons', W_IS.melee];
const qualityFits = (it, e) => { const f = WEAPON_FIT[it.n]; return !f || !e || f[1](e); };
// "+2 bonus" -> { bonus: 2 }, "+5,000 gp" -> { gp: 5000 }
const qualityPrice = it => { const s = String(it.price || ''); const b = /^\+(\d+) bonus/.exec(s); if (b) return { bonus: +b[1] }; const g = /^\+?([\d,]+) gp/.exec(s); return g ? { gp: +g[1].replace(/,/g, '') } : { gp: +it.gp || 0 }; };

/** An ability as it stands in an item's name: "light fortification", "improved shadow", "spell resistance (13)". */
const abilityWord = it => { const m = /^(.+), (improved|greater)$/i.exec(it.n); return lc(m ? `${m[2]} ${m[1]}` : !it.base ? it.n : /^\d+$/.test(it.grade) ? `${it.base.n} (${it.grade})` : `${it.grade} ${it.base.n}`); };

/** Weapon/armor/shield recipe -> { name, total, rows: [[label, gp]], bonus, problems, effects, mundane } */
function armsQuote(x) {
  const m = x.mode, e = EQUIP.get(lc(x.base || '')); const P = [];
  if (!e || !mkGroupOk(m, e.g)) return { name: '', total: 0, rows: [], problems: x.base ? [`"${x.base}" isn't a ${m} in the reference files.`] : ['Pick a base ' + m + '.'] };
  const enh = Math.max(0, Math.min(5, +x.enh || 0)); const q = x.abil.map(n => qItem(n, m)).filter(Boolean);
  const qb = q.reduce((s, it) => s + (qualityPrice(it).bonus || 0), 0);
  const bonus = enh + qb; const mat = MATERIALS[x.mat]; const other = x.mat === 'other';
  const rows = [[`${e.n} (base${gunPriced(e) && gunRules().rate(e) < 1 ? ', ' + gunRules().why : ''})`, +priceOf(e) || 0]];
  const matGp = mat ? mat.cost(e, m, x) || 0 : other ? +x.matGp || 0 : 0;
  const needMw = enh > 0 || q.length || x.mw;
  if (needMw && !(mat && mat.mw)) rows.push(['Masterwork', m === 'weapon' ? 300 : 150]);
  if (x.mat) rows.push([`${other ? x.matName || 'Special material' : x.mat}`, matGp]);
  if (bonus) rows.push([`Enhancement +${enh}${qb ? ` and abilities +${qb} (total +${bonus})` : ''}: ${bonus}² × ${m === 'weapon' ? '2,000' : '1,000'}`, bonus * bonus * (m === 'weapon' ? 2000 : 1000)]);
  for (const it of q) { const pr = qualityPrice(it); if (pr.gp) rows.push([it.n, pr.gp]); }
  if (q.length && !enh) P.push('Special abilities need at least a +1 enhancement bonus.');
  if (m === 'weapon') for (const it of q) if (!qualityFits(it, e)) P.push(`${it.n} only goes on ${WEAPON_FIT[it.n][0]}.`);
  if (bonus > 10) P.push(`Total bonus is +${bonus}; the most a ${m} can have is +10 (enhancement up to +5).`);
  if (x.mat === 'Darkwood' && !/bow|club|quarterstaff|spear|shield|staff|lance|javelin|crossbow/i.test(e.n)) P.push('Darkwood is only for items made mostly of wood. Ask your GM.');
  if (x.mat === 'Dragonhide' && m === 'weapon') P.push('Dragonhide is for armor and shields.');
  if (x.mat === 'Alchemical silver' && m !== 'weapon') P.push('Alchemical silver is for weapons.');
  const total = rows.reduce((s, r) => s + r[1], 0);
  const mundane = rows.filter(r => !/^Enhancement/.test(r[0]) && !q.some(it => it.n === r[0])).reduce((s, r) => s + r[1], 0);
  const words = [enh ? '+' + enh : needMw && !(mat && mat.mw) ? 'masterwork' : '', ...q.map(abilityWord), x.mat && !other ? lc(x.mat) : other && x.matName ? lc(x.matName) : '', lc(e.n) + (m === 'shield' && !/shield|buckler|klar|madu/i.test(e.n) ? ' shield' : '')].filter(Boolean);
  const name = words.join(' ');
  return { name, total, rows, bonus, problems: P, mundane, base: e, quals: q, effects: m === 'weapon' ? '' : gearEffectGuess(name, '') };
}

/* Potions, scrolls, wands: price = spell level (0-level counts ½) × caster level × 50 / 25 / 750 (CRB p.460),
   plus costly material components (×1 for potions and scrolls, once per charge for a wand). A new wand has 50 charges;
   one with fewer costs its share. What is left after using it is g.charges (36-gear-charges.js). */
const CONSUMABLE = { potion: { k: 50, max: 3, mat: 1 }, scroll: { k: 25, max: 9, mat: 1 }, wand: { k: 750, max: 4, mat: WAND_CHARGES } };
const castingClasses = () => Object.keys(D.classes).filter(n => D.classes[n].spd && D.classes[n].list).sort();
/** Lowest caster level at which a class casts spells of level s (0 = cantrips/orisons). */
function minCasterLevel(cls, s) {
  const c = D.classes[cls]; if (!c || !c.spd) return null; const from = c.spd_from ?? 1;
  for (let L = 1; L <= 20; L++) { const row = c.spd[L]; if (!row) continue; if (s === 0 ? from === 0 || row.length : row[s - from] != null) return Math.max(1, L - (c.cl_off || 0)); }
  return null;
}
const spellLevelFor = (sp, cls) => { const c = D.classes[cls]; if (!sp || !c) return null; const v = sp.lv[lc(cls)] ?? sp.lv[c.list]; return v == null ? null : +v; };
const materialGp = sp => { const m = /\bM(?:\/DF)?\s*\(([^)]*)\)/.exec(sp.comp || ''); if (!m) return 0; const g = /([\d,]+)\s*gp/.exec(m[1]); return g ? +g[1].replace(/,/g, '') : 0; };
/** Why a spell can't go in a potion (CRB p.477): 4th level or higher, personal range, or an area or effect spell. */
function potionProblems(sp, lvl) {
  const P = [];
  if (lvl > 3) P.push('4th level or higher');
  if (/^personal/i.test(sp.rng || '') || /^you\b/i.test(sp.tgt || '')) P.push('personal range (targets only the caster)');
  if (sp.area) P.push('area spell (' + sp.area + ')');
  if (sp.eff) P.push('effect spell (' + sp.eff + ')');
  if (!sp.tgt && !P.length) P.push('no creature or object target');
  return P;
}
function consumableQuote(x) {
  const T = CONSUMABLE[x.mode]; const sp = spellNamed(x.spell); const lvl = spellLevelFor(sp, x.cls);
  if (!sp) return { problems: [x.spell ? `"${x.spell}" isn't a spell in the reference files.` : 'Pick a spell.'], rows: [], total: 0 };
  if (lvl == null) return { problems: [`${sp.n} isn't on the ${x.cls} spell list.`], rows: [], total: 0 };
  const minCl = minCasterLevel(x.cls, lvl) || 1; const cl = Math.max(minCl, +x.cl || minCl);
  const wand = x.mode === 'wand', charges = wand ? Math.max(1, Math.min(WAND_CHARGES, Math.floor(+x.charges) || WAND_CHARGES)) : T.mat, part = charges / T.mat;
  const unit = lvl === 0 ? 0.5 : lvl; const mat = materialGp(sp) * charges;
  const rows = [[`Spell level ${lvl === 0 ? '0 (counts as ½)' : lvl} × caster level ${cl} × ${T.k}${part < 1 ? ` × ${charges} of ${T.mat} charges` : ''}`, Math.round(unit * cl * T.k * part * 100) / 100]];
  if (mat) rows.push([`Material component${wand ? ` × ${charges} charge${charges === 1 ? '' : 's'}` : ''}`, mat]);
  const P = x.mode === 'potion' ? potionProblems(sp, lvl) : lvl > T.max ? [`${lvl}th-level spell; a ${x.mode} holds spells up to ${T.max}th level`] : [];
  const name = `${cap(x.mode)} of ${sp.n}` + (cl !== minCl || x.mode !== 'potion' ? ` (CL ${cl})` : '') + (wand ? ` [${charges} charge${charges === 1 ? '' : 's'}]` : '');
  return { name, total: rows.reduce((s, r) => s + r[1], 0), rows, problems: P, sp, lvl, cl, minCl, mat, charges };
}
const mkQuote = () => isArmsMode(MK.mode) ? armsQuote(MK) : consumableQuote(MK);

/* ---------- the card ---------- */
function makerCard() {
  const m = MK.mode; if (!MK.cls) MK.cls = (casterInfo() && casterInfo().cls) || 'Wizard';
  const Q = mkQuote();
  let h = `<div class="card" id="mkCard"><h2>Make an item</h2><div class="row" role="tablist">${MK_MODES.map(([k, n]) => `<button class="btn ${k === m ? 'on' : ''}" data-act="mkMode" data-mode="${k}" role="tab" aria-selected="${k === m}">${n}</button>`).join('')}</div>`;
  if (isArmsMode(m)) {
    const list = 'mkBase-' + m;
    h += `<div class="mkgrid"><label>1. Base ${m}<br><input data-mk="base" list="${list}" value="${esc(MK.base)}" placeholder="e.g. ${m === 'weapon' ? 'Greatsword' : m === 'shield' ? 'Heavy steel shield' : 'Full plate'}" style="width:220px" autocomplete="off"></label>
      ${datalist(list, techKey(), () => D.equipment.filter(e => mkGroupOk(m, e.g) && techFits(e)).map(e => `<option value="${esc(e.n)}">${e.gp != null ? priceOf(e) + ' gp' : ''}</option>`).join(''))}
      <label>2. Masterwork<br><input type="checkbox" data-mk="mw" ${MK.mw || MK.enh > 0 || MK.abil.length ? 'checked' : ''} ${MK.enh > 0 || MK.abil.length ? 'disabled title="Magic items are always masterwork"' : ''}> ${m === 'weapon' ? '+1 attack, 300 gp' : 'check penalty 1 less, 150 gp'}</label>
      <label>3. ${C.gambit ? 'Sigil: enhancement' : 'Enhancement'}<br><select data-mk="enh">${[0, 1, 2, 3, 4, 5].map(n => `<option value="${n}" ${+MK.enh === n ? 'selected' : ''}>${n ? '+' + n : 'none'}</option>`).join('')}</select></label>
      <label>5. Special material<br><select data-mk="mat"><option value="">none</option>${Object.keys(MATERIALS).map(k => `<option ${MK.mat === k ? 'selected' : ''}>${k}</option>`).join('')}<option value="other" ${MK.mat === 'other' ? 'selected' : ''}>Other (type it)</option></select>
      ${MK.mat === 'other' ? `<input data-mk="matName" value="${esc(MK.matName || '')}" placeholder="material" style="width:110px"> <input type="number" data-mk="matGp" value="${esc(MK.matGp || '')}" placeholder="extra gp" style="width:80px">` : ''}</label></div>
      ${MATERIALS[MK.mat] ? `<p class="small mut">${esc(MATERIALS[MK.mat].note)} (CRB p.154)</p>` : ''}`;
    if (C.gambit) h += `<p class="small mut">${SIGIL_PILL} In the Gambit all magic on weapons and armor comes from sigils on a masterwork item. They cost the same and can be moved later: click the item in the inventory. Named ones, like Flame Tongue, are added there too.</p>`;
    const shown = mkShownQualities();
    h += `<div><b>4. Special abilities${C.gambit ? ', as sigils' : ''}</b> ${MK.abil.map((n, i) => `<span class="chip">${abilityLink(n, m)} <span class="mut">${priceLabel(qItem(n, m))}</span> <button class="btn x" data-act="mkDelAbil" data-i="${i}" aria-label="Remove">×</button></span>`).join(' ') || '<span class="small mut">none</span>'}
      <div class="row" style="margin-top:4px"><input id="mkAq" data-mk-q="aq" value="${esc(MK.aq)}" placeholder="Search ${mkShownQualities(true).length} ${m} abilities (holy, flaming, fortification…)" style="width:320px" autocomplete="off"></div>
      <div class="row small" style="margin-top:4px" role="group" aria-label="Price">${mkBandButtons()}</div>
      <div class="mkq" id="mkQList">${mkQualityRows(shown)}</div></div>`;
  } else {
    const T = CONSUMABLE[m]; const cls = MK.cls; const list = 'mkSp-' + lc(cls).replace(/\W+/g, '');
    h += `<div class="mkgrid"><label>1. Class spell list<br><select data-mk="cls">${castingClasses().map(n => `<option ${n === cls ? 'selected' : ''}>${esc(n)}</option>`).join('')}</select></label>
      <label>2. Spell<br><input data-mk="spell" list="${list}" value="${esc(MK.spell)}" placeholder="Type a spell name" style="width:240px" autocomplete="off"></label>
      ${datalist(list, 'v1', () => D.spells.map(sp => [sp, spellLevelFor(sp, cls)]).filter(([, l]) => l != null).sort((a, b) => a[1] - b[1] || a[0].n.localeCompare(b[0].n)).map(([sp, l]) => `<option value="${esc(sp.n)}" label="level ${l}${m === 'potion' && potionProblems(sp, l).length ? ' · can\'t be a potion' : l > T.max ? ` · too high for a ${m}` : ''}"></option>`).join(''))}
      <label>3. Spell level<br><b>${Q.lvl ?? '—'}</b></label>
      <label>4. Caster level<br><input type="number" data-mk="cl" value="${esc(Q.cl ?? MK.cl)}" min="${Q.minCl || 1}" max="20" style="width:60px"> <span class="small mut">${Q.minCl ? 'lowest ' + Q.minCl : ''}</span></label>
      ${m === 'wand' ? `<label>5. Charges<br><input type="number" data-mk="charges" value="${esc(Q.charges || MK.charges)}" min="1" max="${WAND_CHARGES}" style="width:60px"> <span class="small mut">of ${WAND_CHARGES}</span></label>` : ''}</div>
      ${m === 'potion' ? '<p class="small mut">A potion holds a spell of 3rd level or lower that targets one or more creatures or objects. Not allowed: personal-range spells (range "personal" or target "you"), area spells and effect spells (CRB p.477).</p>' : m === 'wand' ? '<p class="small mut">A wand holds a spell of 4th level or lower and is made with 50 charges (CRB p.496). One with fewer, found or bought used, costs its share.</p>' : ''}
      ${Q.sp ? `<p class="small"><a class="rl" data-spell="${esc(Q.sp.n)}">${esc(Q.sp.n)}</a> · ${esc([Q.sp.rng && 'range ' + Q.sp.rng, Q.sp.tgt && 'target ' + Q.sp.tgt, Q.sp.area && 'area ' + Q.sp.area, Q.sp.eff && 'effect ' + Q.sp.eff, Q.sp.comp].filter(Boolean).join(' · '))}</p>` : ''}`;
  }
  h += `<div class="mkout"><div><b style="font-size:15px">${esc(Q.name || '—')}</b> <span class="big">${gp(Q.total || 0)}</span></div>
    ${Q.rows.length ? `<table class="small">${Q.rows.map(([l, v]) => `<tr><td>${esc(l)}</td><td class="n">${gp(v)}</td></tr>`).join('')}</table>` : ''}
    ${Q.effects ? `<div class="small">Applies: ${fxSummary(Q.effects)}</div>` : ''}
    ${Q.quals && Q.quals.length ? `<div class="small mut">${Q.quals.map(it => esc(it.n) + ': ' + esc(briefText(qualityText(it), 110))).join('<br>')}</div>` : ''}
    ${Q.problems.length ? `<div class="${m === 'potion' && Q.sp ? 'bad' : 'warn'} small">${m === 'potion' && Q.sp ? 'Can\'t be a potion: ' : ''}${Q.problems.map(esc).join('; ')}</div>` : ''}
    <p><button class="btn" data-act="mkAdd" ${Q.name && !Q.problems.length ? '' : 'disabled'}>Add to gear</button>${m === 'weapon' ? ` <button class="btn" data-act="mkAddAtk" ${Q.name && !Q.problems.length ? '' : 'disabled'}>Add to gear and attacks</button>` : ''}${MK.editing != null ? ` <span class="small mut">Editing gear row ${MK.editing + 1}: Add replaces it.</span> <a href="#" data-act="mkCancel">cancel</a>` : ''}</p></div></div>`;
  return h;
}
// rule text without its Aura / Slot, Price, Weight header lines
const qualityText = it => String((it && it.text) || '').replace(/^\s*\d+\s*\n/, '').replace(/^(Source|Aura|Slot|Price|Weight|Construction|Requirements|Cost)\b[^\n]*\n/gm, '');
const priceLabel = it => { if (!it) return ''; const p = qualityPrice(it); return p.bonus ? '+' + p.bonus + ' bonus' : gp(p.gp || 0); };
// taken already, or another grade of one that is (one fortification per armor)
const mkTaken = it => MK.abil.some(n => { const t = qItem(n, MK.mode); return t && qLink(t) === qLink(it); });
// price band of an ability: '+1'…'+5' or 'gp'; the band buttons filter the list to one band
const qBand = it => { const p = qualityPrice(it); return p.bonus ? '+' + p.bonus : 'gp'; };
function mkBandButtons() {
  const all = mkShownQualities(true); const n = b => all.filter(it => qBand(it) === b).length;
  const bands = ['+1', '+2', '+3', '+4', '+5', 'gp'].filter(n);
  return `<span class="mut">Price:</span> <button class="btn ${!MK.band ? 'on' : ''}" data-act="mkBand" data-b="">All ${all.length}</button>` + bands.map(b => `<button class="btn ${MK.band === b ? 'on' : ''}" data-act="mkBand" data-b="${b}">${b === 'gp' ? 'Flat gp' : b} <span class="mut">${n(b)}</span></button>`).join('');
}
/** Abilities to offer: not taken, fitting the chosen base weapon, matching the search; cheapest first. */
function mkShownQualities(anyBand) {
  const e = EQUIP.get(lc(MK.base || '')); const ql = lc(MK.aq || '');
  const key = it => { const p = qualityPrice(it); return p.bonus ? p.bonus * 2000 : 1e6 + (p.gp || 0); };
  return mkQualities(MK.mode).filter(it => !mkTaken(it) && (MK.mode !== 'weapon' || qualityFits(it, e)) && (!ql || lc(it.n).includes(ql) || lc(qualityText(it)).includes(ql)) && (anyBand || !MK.band || qBand(it) === MK.band))
    .sort((a, b) => key(a) - key(b) || a.n.localeCompare(b.n));
}
// rows under "+1 bonus", "+2 bonus"… and "Flat price" headings, so every price band is visible at once
function mkQualityRows(shown) {
  if (!shown.length) return '<div class="small mut">No ability matches.</div>';
  const e = MK.mode === 'weapon' ? EQUIP.get(lc(MK.base || '')) : null;
  const hidden = e ? mkQualities('weapon').filter(it => !mkTaken(it) && !qualityFits(it, e)).length : 0;
  let h = '', band = '';
  for (const it of shown) {
    const p = qualityPrice(it); const b = p.bonus ? `+${p.bonus} bonus` : 'Flat price';
    if (b !== band) { band = b; h += `<div class="mkband">${b === 'Flat price' ? 'Flat price (doesn\'t count toward the +10 limit)' : b + ' (counts toward the +10 limit)'}</div>`; }
    const fit = WEAPON_FIT[it.n];
    h += `<div class="mkqr"><button class="btn" data-act="mkAbil" data-n="${esc(it.n)}">Add</button> ${abilityLink(it.n, MK.mode)} <span class="small mut">${p.gp ? gp(p.gp) + ' · ' : ''}${fit ? 'only ' + esc(fit[0]) + ' · ' : ''}${lateBrief(it, 90, () => qualityText(it))}</span></div>`;
  }
  return h + (hidden ? `<div class="small mut">${hidden} abilities don't fit a ${esc(lc(e.n))} and are not listed (for example melee-only or ranged-only ones).</div>` : '');
}

/** Copies the maker's result into the gear list (and an attack for a weapon). */
function mkAdd(withAttack) {
  const Q = mkQuote(); if (!Q.name || Q.problems.length) return;
  const recipe = Object.assign({}, MK, { abil: [...MK.abil] }); delete recipe.editing; delete recipe.aq; if (MK.mode === 'wand') recipe.charges = Q.charges; else delete recipe.charges;
  const note = isArmsMode(MK.mode) ? [MATERIALS[MK.mat] && MK.mat, ...Q.quals.map(it => it.n)].filter(Boolean).join(', ') : `${MK.cls} list, spell level ${Q.lvl}, CL ${Q.cl}${Q.mat ? `, includes ${gp(Q.mat)} material` : ''}`;
  // Crafting pays half of the magic part only: the base item, masterwork, material and costly components are paid in full.
  const full = isArmsMode(MK.mode) ? Q.mundane : Q.mat;
  const row = { item: Q.name, market: Q.total, how: 'bought', effects: Q.effects || '', note, made: Object.assign(recipe, { full }) };
  const old = MK.editing != null && C.gear[MK.editing]; if (old && chargesBought(old) !== chargesBought(row)) delete old.charges; // another number bought: it starts full again
  if (old) { const n = gearQty(old); Object.assign(old, { item: row.item, market: row.market, effects: row.effects, note: row.note, made: row.made }); setGearQty(old, n); } // a changed recipe keeps the amount
  else C.gear.push(row);
  if (withAttack) C.attacks.push({ weapon: Q.name, ...rowAbils(), hand: Q.base.cat === 'Two-Handed' ? 'two' : 'one', enh: '' });
  MK.editing = null; MK.charges = WAND_CHARGES;
}
document.addEventListener('change', e => {
  const k = e.target.dataset && e.target.dataset.mk; if (!k) return;
  const v = e.target.type === 'checkbox' ? e.target.checked : e.target.value;
  MK[k] = k === 'enh' ? +v : v;
  if (k === 'cls' || k === 'spell') MK.cl = ''; // back to the lowest caster level for the new spell
  if (k === 'enh' && +v > 0) MK.mw = true;
  render();
});
document.addEventListener('input', e => { if (e.target.dataset && e.target.dataset.mkQ === 'aq') { MK.aq = e.target.value; document.getElementById('mkQList').innerHTML = mkQualityRows(mkShownQualities()); } });
document.addEventListener('keydown', e => { if (e.target.id === 'mkAq' && e.key === 'Enter') { e.preventDefault(); document.querySelector('#mkQList [data-act="mkAbil"]')?.click(); } });
document.addEventListener('click', e => {
  const t = e.target.closest('[data-act]'); if (!t || !/^mk/.test(t.dataset.act)) return; e.preventDefault();
  const a = t.dataset.act;
  if (a === 'mkMode') { const was = MK.mode; MK.mode = t.dataset.mode; if (isArmsMode(was) !== isArmsMode(MK.mode) || (isArmsMode(was) && was !== MK.mode)) { MK.base = ''; MK.abil = []; MK.mat = ''; MK.aq = ''; } MK.band = ''; MK.editing = null; }
  else if (a === 'mkAbil') { MK.abil.push(t.dataset.n); MK.aq = ''; if (!(+MK.enh)) MK.enh = 1; }
  else if (a === 'mkBand') MK.band = t.dataset.b;
  else if (a === 'mkDelAbil') MK.abil.splice(+t.dataset.i, 1);
  else if (a === 'mkAdd') mkAdd(false);
  else if (a === 'mkAddAtk') mkAdd(true);
  else if (a === 'mkCancel') MK.editing = null;
  else if (a === 'mkEdit') { const g = C.gear[+t.dataset.i]; if (!g || !g.made) return; Object.assign(MK, { charges: WAND_CHARGES }, g.made, { abil: [...(g.made.abil || [])], editing: +t.dataset.i, aq: '' }); render(); document.getElementById('mkCard')?.scrollIntoView({ block: 'start' }); return; }
  render();
  if (a === 'mkAbil') document.getElementById('mkAq')?.focus();
});
