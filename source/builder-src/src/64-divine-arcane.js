/* ---------- cleric, warpriest, sorcerer; domains shared with the druid ----------
   Choices on the character: cleric C.domains [2], C.channel ('positive'|'negative'), C.deity;
   warpriest C.blessings [2], C.focusWeapon, C.deity; sorcerer C.bloodline, C.wildblooded, C.blSkill. */

/* Domains (cleric domains and subdomains, druid terrain domains): records in D.domains. */
function domainRec(n) {
  if (n === undefined) n = C.domain; if (!n) return null;
  return D.domains.find(d => d.n === n) || D.domains.find(d => [d.n, d.n.replace(/ Domain$/, '')].some(x => lc(x) === lc(n) || lc(x) === lc(String(n).replace(/ Domain$/, '')))) || null;
}
function domainSpellsOf(d) {
  const out = {}; if (!d) return out; const m = /Domain Spells: ([^\n]+)/.exec(d.text);
  if (m) for (const part of m[1].split(/,\s*(?=\d\w\w\s*[—-])/)) { const x = /(\d)\w\w\s*[—-]\s*(.+)/.exec(part); if (x) out[+x[1]] = x[2].replace(/\.\s*$/, '').trim(); }
  return out;
}
const domainSpells = () => domainSpellsOf(domainRec()); // the druid's domain
// Every domain the character has: the druid's nature-bond domain and the cleric's two domains
function activeDomains() {
  const out = [];
  if (levelsIn('Druid') && C.bond === 'domain' && C.domain) out.push(domainRec(C.domain));
  if (levelsIn('Cleric')) for (const n of C.domains || []) if (n) out.push(domainRec(n));
  return out.filter(Boolean);
}
const DRUID_DOMAINS = new Set(['Air', 'Animal', 'Earth', 'Fire', 'Plant', 'Water', 'Weather']);
const druidDomainOk = d => d.grp === 'druid-domains' || DRUID_DOMAINS.has(d.n) || DRUID_DOMAINS.has(d.parent);
const clericDomains = () => D.domains.filter(d => d.grp === 'cleric-domains');
// Power uses and a short list for a domain, bloodline or blessing at class level n
function powerList(text, M, n) { return powersIn(text, M).filter(p => p.lvl <= n); }
const powerHtml = (ps, n) => ps.map(p => `<li><b>${esc(p.n)}</b>${p.lvl > 1 ? ` <span class="mut">(${p.lvl}th)</span>` : ''}${p.uses != null ? ` · <b>${p.uses}/day</b>` : ''}: ${esc(briefText(p.text, 220))}</li>`).join('');
// A search picker over a list of option records, sorted by guide rating; add(rec) sets the choice
function optPicker(id, list, kind, add, placeholder) {
  const opts = list.slice().sort((a, b) => rnum(rating(kind, b.n)) - rnum(rating(kind, a.n)) || a.n.localeCompare(b.n));
  return picker(id, { placeholder, width: 280, opts: opts.map(x => { const r = rating(kind, x.n); return { v: x.n, label: (r ? '★' + r.rating + ' · ' : '') + (x.parent ? x.parent + ' subdomain' : '') }; }),
    find: v => list.find(x => lc(x.n) === lc(v)) || null,
    preview: x => pkCard(esc(x.n), esc(books(x.src)), ratingLine(rating(kind, x.n)) + `<p>${esc(briefText(x.text, 480))}</p>`), add: x => add(x) });
}

CLASS_RULES.Cleric = {
  key: 'Wis',
  doms() { return (C.domains || []).filter(Boolean).map(domainRec).filter(Boolean); },
  companionLevel(n) { return this.doms().some(d => /^(Animal|Fur Subdomain|Feather Subdomain)$/.test(d.n)) && n >= 4 ? n - 3 : 0; },
  calc(R, M, n) {
    const extra = 2 * chosenFeats().filter(f => /^extra channel$/i.test(f.n)).length;
    R.cleric = { n, dice: replacedBy('channel energy') ? 0 : Math.ceil(n / 2), uses: 3 + M.Cha + extra, dc: 10 + Math.floor(n / 2) + M.Cha, neg: C.channel === 'negative',
      powers: this.doms().map(d => ({ d, ps: powerList(d.text, M, n) })) };
    if (this.doms().length && !replacedBy('domains')) R.domainSlots = true;
  },
  classCard(R, n) {
    const ds = C.domains || []; const repl = replacedBy('domains');
    return `<div class="card"><h2>Cleric: deity, domains and channel energy</h2><div class="row"><label>Deity ${inp('deity', 'text', 'style="width:160px" placeholder="optional"')}</label><label>Channel ${sel('channel', [['positive', 'positive (cure)'], ['negative', 'negative (inflict)']])}</label></div>
      ${repl ? `<div class="issue">Domains are replaced by ${esc(repl)}.</div>` : ''}
      <div class="row">${[0, 1].map(i => `<div style="flex:1;min-width:280px"><b>Domain ${i + 1}</b>: ${ds[i] ? `${sq(rating('domain', ds[i]))}<b>${esc(ds[i])}</b> <button class="btn x" data-act="clrDom" data-i="${i}">×</button>` : optPicker('dom' + i, clericDomains().filter(d => !ds.includes(d.n)), 'domain', d => { C.domains = (C.domains || ['', '']).slice(); C.domains[i] = d.n; }, 'Search domains and subdomains…')}${ds[i] ? optDetails(domainRec(ds[i]), 'domain') : ''}</div>`).join('')}</div>
      ${R.cleric.powers.map(({ d, ps }) => `<h3>${esc(d.n)} powers</h3><ul class="small">${powerHtml(ps, n)}</ul>`).join('')}
      <p class="small">Channel energy <b>${R.cleric.dice}d6</b>, ${R.cleric.uses}/day, Will DC ${R.cleric.dc}. A subdomain replaces its parent domain; take at most one of the two.</p></div>`;
  },
  spellsNote(R) { return `<p class="small">Spontaneous casting: lose a prepared spell (not a domain spell) to cast a${C.channel === 'negative' ? 'n <i>inflict</i>' : ' <i>cure</i>'} spell of the same level or lower. The "+1d" slot each level holds one of your domains' spells.</p>`; },
  sheetBoxes(R) { const c = R.cleric; return c.dice ? statBox('', 'Channel energy', `${c.dice}d6`, null, `${c.uses}/day · DC ${c.dc} · ${c.neg ? 'negative' : 'positive'}`) : ''; },
  trackers(R, box) { const c = R.cleric; let h = c.dice ? `<p class="small"><b>Channel energy</b> (${c.uses})<br>${box('chan', c.uses)}</p>` : ''; for (const { ps } of c.powers) for (const p of ps) if (p.uses) h += `<p class="small"><b>${esc(p.n)}</b> (${p.uses})<br>${box('pw:' + p.n, p.uses)}</p>`; return h; },
  open(R, O, n) {
    const ds = this.doms(); if (!replacedBy('domains') && ds.length < 2) O.push({ id: 'domains', label: 'CHECK', title: 'Cleric domains', body: 'A cleric picks two domains from those of their deity. Set them on the Class tab.' });
    const par = ds.filter(d => d.parent && ds.some(e => e.n === d.parent)); for (const d of par) O.push({ id: 'subdom:' + d.n, label: 'CHECK', bad: true, title: `${d.n} with its parent domain`, body: `A subdomain replaces ${esc(d.parent)}; a cleric can't have both.` });
  },
  chartCol: { title: 'Channel', cell: l => { const n = levelsIn('Cleric', l); return n ? Math.ceil(n / 2) + 'd6' : ''; } },
  template(b, c) { if (b.domains) c.domains = [].concat(b.domains).map(d => (domainRec(d) || { n: d }).n).slice(0, 2); if (b.deity) c.deity = b.deity; },
  fromPath(bp, c, part) {
    const ch = choiceText(part('domain')); const opts = clericDomains().filter(d => lc(d.n) !== lc(ch.deity)).map(d => d.n);
    let ds = namesIn(ch.text, opts); if (!ds.length) ds = namesIn(ch.raw.split(/\.(?:\s|$)/)[0], opts);
    ds = ds.filter(n => !ds.some(o => (domainRec(o) || {}).parent === n)); // a subdomain replaces its parent domain
    if (ds.length) c.domains = ds.slice(0, 2);
    if (ch.deity && !domainRec(ch.deity) && !/^(any|none)$/i.test(ch.deity)) c.deity = ch.deity;
  },
};

const blessRec = n => optFind('blessing', n);
CLASS_RULES.Warpriest = {
  key: 'Str',
  featSlots(n) {
    const out = replacedBy('focus weapon') ? [] : [{ key: 'wpF', lvl: charLevelOf('Warpriest', 1), why: 'Warpriest 1: focus weapon', fixed: 'Weapon Focus' + (C.focusWeapon ? ' (' + lc(C.focusWeapon) + ')' : '') }];
    // bonus combat feats: warpriest level counts as BAB and as fighter level for qualifying
    return out.concat(replacedBy('bonus feats') ? [] : bonusFeatSlots('Warpriest', n, /\bbonus feat\b/i, k => `Warpriest ${k}: bonus combat feat`, 'wpb', ALLOW.combat,
      k => { const lvl = charLevelOf('Warpriest', k); return { qual: { bab: k + baseAt(lvl).bab - progRow('Warpriest', k)[1], fighter: k } }; }));
  },
  sacred(base) { const fw = lc(C.focusWeapon || ''); return !!base && (featParamFor('Weapon Focus', base) || (fw && lc(base).replace(/s$/, '') === fw.replace(/s$/, ''))); },
  attackMods(base, w, a, n) { return !replacedBy('sacred weapon') && this.sacred(base) ? [{ src: 'Sacred weapon', dice: sizedDice('Warpriest', 'Sacred Weapon Damage', n) }] : []; },
  calc(R, M, n) {
    const bl = (C.blessings || []).filter(Boolean).map(blessRec).filter(Boolean);
    R.warpriest = { n, fervor: n >= 2 && !replacedBy('fervor') ? Math.max(1, Math.floor(n / 2) + M.Wis) : 0, fdice: lastNum('Warpriest', n, /fervor (\d)d6/i), bless: replacedBy('blessings') ? 0 : Math.min(13, 3 + Math.floor(n / 2)),
      dc: 10 + Math.floor(n / 2) + M.Wis, sw: sizedDice('Warpriest', 'Sacred Weapon Damage', n), swEnh: lastNum('Warpriest', n, /sacred weapon \+(\d)/i), sa: lastNum('Warpriest', n, /sacred armor \+(\d)/i),
      // channel energy (4th): the fervor dice, two fervor uses each; positive or negative is C.channel (class choices card)
      chan: 0,
      powers: bl.map(b => ({ b, ps: powerList(b.text, M, n) })) };
    const w = R.warpriest; if (n >= 4 && !replacedBy('channel energy') && w.fervor) w.chan = Math.floor(w.fervor / 2);
  },
  classCard(R, n) {
    const w = R.warpriest; const bs = C.blessings || [];
    return `<div class="card"><h2>Warpriest: deity, blessings and sacred weapon</h2><div class="row"><label>Deity ${inp('deity', 'text', 'style="width:150px" placeholder="optional"')}</label><label>Focus weapon ${inp('focusWeapon', 'text', 'list="weaponList" style="width:160px" placeholder="e.g. falchion"')}</label></div>
      ${weaponDatalist()}
      <div class="row">${[0, 1].map(i => `<div style="flex:1;min-width:280px"><b>Blessing ${i + 1}</b>: ${bs[i] ? `${sq(rating('blessing', bs[i]))}<b>${esc(bs[i])}</b> <button class="btn x" data-act="clrBless" data-i="${i}">×</button>` : optPicker('bl' + i, (D.options.blessing || []).filter(b => !bs.includes(b.n.replace(/ Blessing$/, ''))), 'blessing', b => { C.blessings = (C.blessings || ['', '']).slice(); C.blessings[i] = b.n.replace(/ Blessing$/, ''); }, 'Search blessings…')}${bs[i] ? optDetails(blessRec(bs[i]), 'blessing') : ''}</div>`).join('')}</div>
      ${w.powers.map(({ b, ps }) => `<h3>${esc(b.n)}</h3><ul class="small">${powerHtml(ps, n)}</ul>`).join('')}
      <p class="small">Blessings ${w.bless}/day (DC ${w.dc}) · Fervor ${w.fervor ? `<b>${w.fervor}/day</b>, ${w.fdice}d6` : '—'} · Sacred weapon <b>${esc(w.sw)}</b>${w.swEnh ? `, +${w.swEnh} for ${n} rounds/day` : ''}${w.sa ? ` · Sacred armor +${w.sa} for ${n} minutes/day` : ''}${w.chan ? ` · Channel ${C.channel === 'negative' ? 'negative' : 'positive'} energy <b>${w.fdice}d6</b>, DC ${w.dc}, ${w.chan}/day (2 fervor each)` : ''}</p>
      <p class="hint">Sacred weapon dice apply on the Attacks table to the focus weapon and every weapon with Weapon Focus, when larger than the weapon's own. Its enhancement bonus and sacred armor are buffs you switch on (add them under Other bonuses while active). Bonus combat feats use your warpriest level as BAB and fighter level for prerequisites.</p></div>`;
  },
  spellsNote(R) { return '<p class="small">Spontaneous casting: a warpriest can lose a prepared spell to cast a <i>cure</i> (positive) or <i>inflict</i> (negative) spell of the same level, as their deity allows. Fervor can cast a prepared spell that targets only themselves as a swift action.</p>'; },
  sheetBoxes(R) { const w = R.warpriest; return statBox('', 'Sacred weapon', esc(w.sw) + (w.swEnh ? ` <span class="small">+${w.swEnh}</span>` : ''), null) + (w.fervor ? statBox('', 'Fervor', `${w.fdice}d6`, null, `${w.fervor}/day`) : '') + (w.bless ? statBox('', 'Blessings', w.bless + '/day', null, 'DC ' + w.dc) : '') + (w.chan ? statBox('', 'Channel ' + (C.channel === 'negative' ? 'negative' : 'positive'), `${w.fdice}d6`, null, `DC ${w.dc} · ${w.chan}/day`) : '') + (w.sa ? statBox('', 'Sacred armor', '+' + w.sa, null, R.warpriest.n + ' min/day') : ''); },
  trackers(R, box) { const w = R.warpriest; return (w.fervor ? `<p class="small"><b>Fervor</b> (${w.fervor})<br>${box('ferv', w.fervor)}</p>` : '') + (w.bless ? `<p class="small"><b>Blessings</b> (${w.bless})<br>${box('bless', w.bless)}</p>` : '') + (w.swEnh ? `<p class="small"><b>Sacred weapon</b> (${w.n} rounds)<br>${box('sw', w.n)}</p>` : ''); },
  open(R, O) { if (!replacedBy('blessings') && (C.blessings || []).filter(Boolean).length < 2) O.push({ id: 'blessings', label: 'CHECK', title: 'Warpriest blessings', body: 'Pick two blessings from your deity on the Class tab.' }); },
  chartCol: { title: 'Sacred wpn', cell: l => { const n = levelsIn('Warpriest', l); return n ? colAt('Warpriest', 'Sacred Weapon Damage', n) : ''; } },
  template(b, c) { if (b.blessings) c.blessings = [].concat(b.blessings).map(x => String(x).replace(/ Blessing$/, '')).slice(0, 2); if (b.focus_weapon) c.focusWeapon = lc(b.focus_weapon); if (b.deity) c.deity = b.deity; },
  fromPath(bp, c, part) {
    const t = part('bless'); const ch = choiceText(t); const opts = (D.options.blessing || []).map(b => b.n.replace(/ Blessing$/, ''));
    const bs = namesIn(ch.text, opts); if (bs.length) c.blessings = bs.slice(0, 2);
    if (ch.deity && !blessRec(ch.deity) && !/^(any|none)$/i.test(ch.deity)) c.deity = ch.deity;
    const fw = namesIn(part('weapon') || t, WEAPON_NAMES())[0]; if (fw) c.focusWeapon = lc(fw);
  },
};

/* Sorcerer bloodlines: class skill, bonus spells (gained at 3rd, 5th... as spells known), bonus feats,
   arcana and powers, read from the bloodline text. */
function bloodline(n = C.bloodline) {
  const rec = optFind('bloodline', n); if (!rec) return null; const t = rec.text;
  const g = re => { const m = re.exec(t); return m ? m[1].trim() : ''; };
  const spells = {}; for (const m of g(/Bonus Spells: ([^\n]+)/).matchAll(/([^,(]+?) \((\d+)\w\w\)/g)) spells[(+m[2] - 1) / 2] = normSpellName(m[1].trim().replace(/^and /, ''));
  return { rec, skill: g(/Class Skill: ([^\n]+?)\.?$/m), spells, feats: g(/Bonus Feats: ([^\n]+)/).replace(/\.$/, '').split(/,\s*/).map(x => x.replace(/\*|\s*\([A-Z]{2,}\)$/g, '').replace(/\[/g, '(').replace(/\]/g, ')').trim()), arcana: g(/Bloodline Arcana: ([^\n]+)/) };
}
CLASS_RULES.Sorcerer = {
  key: 'Cha',
  featSlots(n) {
    const bl = bloodline(); const out = replacedBy('eschew materials') ? [] : [{ key: 'soEM', lvl: charLevelOf('Sorcerer', 1), why: 'Sorcerer 1: Eschew Materials', fixed: 'Eschew Materials' }];
    return out.concat(replacedBy('bloodline feat') ? [] : bonusFeatSlots('Sorcerer', n, /bloodline feat/i, k => `Sorcerer ${k}: bloodline feat`, 'sob', bl ? ALLOW.list(bl.feats, 'bloodline bonus feat') : null));
  },
  classSkills() { const bl = bloodline(); if (!bl) return []; return /any/i.test(bl.skill) ? (C.blSkill ? [C.blSkill] : []) : [bl.skill.replace(/\s*\(.*any.*\)$/i, '')]; },
  bonusKnown(R, n) { const bl = bloodline(); const out = {}; if (bl && !replacedBy('bloodline spell')) for (const [s, nm] of Object.entries(bl.spells)) if (n >= 2 * s + 1 && R.spd[s] != null) out[s] = nm; return out; },
  calc(R, M, n) { const bl = bloodline(); const wb = optFind('wildblooded', C.wildblooded); R.sorc = { n, bl, wb, powers: bl ? powerList(bl.rec.text, M, n) : [], wpowers: wb ? powerList(wb.text, M, n) : [] }; },
  classCard(R, n) {
    const s = R.sorc; const bl = s.bl;
    const wbs = (D.options.wildblooded || []).filter(w => !bl || new RegExp('Associated Bloodline: ' + bl.rec.n.replace(/ Bloodline$/, ''), 'i').test(w.text));
    return `<div class="card"><h2>Sorcerer: bloodline</h2><div class="row"><div style="flex:1;min-width:300px">${bl ? `${sq(rating('bloodline', bl.rec.n))}<b>${esc(bl.rec.n)}</b> <button class="btn x" data-act="clrBloodline">×</button>` : optPicker('bloodline', D.options.bloodline || [], 'bloodline', b => { C.bloodline = b.n; }, 'Search bloodlines…')}</div>
      ${bl ? `<label>Wildblooded ${optSel('wildblooded', wbs, 'wildblooded', 'none')}</label>` : ''}</div>
      ${bl ? optDetails(bl.rec, 'bloodline') + (s.wb ? optDetails(s.wb, 'wildblooded') : '') + `<p class="small"><b>Class skill:</b> ${esc(bl.skill)}${/any/i.test(bl.skill) ? ' ' + inp('blSkill', 'text', 'list="skillNames" style="width:180px" placeholder="which skill"') + `<datalist id="skillNames">${allSkillNames().map(x => `<option value="${esc(x)}">`).join('')}</datalist>` : ''} · <b>Bonus feats</b> (7th, 13th, 19th): ${bl.feats.map(esc).join(', ')}</p>
      <p class="small"><b>Bloodline spells</b> (known automatically): ${Object.entries(bl.spells).map(([sl, nm]) => `<span class="${n >= 2 * sl + 1 ? '' : 'mut'}">${2 * sl + 1}th: ${SPELL.get(lc(nm)) ? ruleLink('spell', nm) : esc(nm)}</span>`).join(', ')}</p>
      <p class="small"><b>Bloodline arcana:</b> ${esc(bl.arcana)}</p><h3>Powers</h3><ul class="small">${powerHtml([...s.powers, ...s.wpowers], n)}</ul>` : ''}
      <p class="hint">A wildblooded mutation replaces parts of its bloodline (read its text). Bloodline powers with "3 + Charisma modifier" uses are counted for you.</p></div>`;
  },
  spellsNote(R) { const bl = R.sorc.bl; return bl ? `<p class="small">${esc(bl.rec.n)} arcana: ${esc(briefText(bl.arcana, 260))}</p>` : ''; },
  sheetBoxes(R) { return R.sorc.powers.filter(p => p.uses).map(p => statBox('', esc(p.n), p.uses + '/day', null)).join(''); },
  trackers(R, box) { return [...R.sorc.powers, ...R.sorc.wpowers].filter(p => p.uses).map(p => `<p class="small"><b>${esc(p.n)}</b> (${p.uses})<br>${box('pw:' + p.n, p.uses)}</p>`).join(''); },
  open(R, O) { if (!R.sorc.bl) O.push({ id: 'bloodline', label: 'CHECK', title: 'Sorcerer bloodline not chosen', body: 'Pick a bloodline on the Class tab. It sets a class skill, bonus spells and the bloodline feat list.' }); },
  chartCol: { title: 'Bloodline', cell: l => { const n = levelsIn('Sorcerer', l); const bl = bloodline(); return n && bl && n % 2 === 1 && n >= 3 && bl.spells[(n - 1) / 2] ? esc(bl.spells[(n - 1) / 2]) : ''; } },
  fromPath(bp, c, part) { const t = part('bloodline'); const b = namesIn(t, (D.options.bloodline || []).map(x => x.n.replace(/ Bloodline$/, '')))[0]; if (b) c.bloodline = b + ' Bloodline'; if (/wildblooded/i.test(t)) { const w = namesIn(t, (D.options.wildblooded || []).map(x => x.n))[0]; if (w) c.wildblooded = w; } },
};

/* Guided steps (src/68-steps.js) */
CLASS_RULES.Cleric.todo = function () {
  const out = [{ tab: 'class', t: 'Name a deity', done: !!C.deity, focus: '[data-p="deity"]' }];
  if (!replacedBy('domains')) { const k = (C.domains || []).filter(Boolean).length; out.push({ tab: 'class', t: `Choose two domains (${k} of 2)`, done: k >= 2, focus: '[data-picker="dom' + (C.domains && C.domains[0] ? 1 : 0) + '"]' }); }
  return out;
};
CLASS_RULES.Warpriest.todo = function () {
  const out = [{ tab: 'class', t: 'Name a deity', done: !!C.deity, focus: '[data-p="deity"]' }];
  if (!replacedBy('focus weapon')) out.push({ tab: 'class', t: 'Choose a focus weapon', done: !!C.focusWeapon, focus: '[data-p="focusWeapon"]' });
  if (!replacedBy('blessings')) { const k = (C.blessings || []).filter(Boolean).length; out.push({ tab: 'class', t: `Choose two blessings (${k} of 2)`, done: k >= 2 }); }
  return out;
};
CLASS_RULES.Sorcerer.todo = function () { return [{ tab: 'class', t: 'Choose a bloodline', done: !!C.bloodline }]; };
