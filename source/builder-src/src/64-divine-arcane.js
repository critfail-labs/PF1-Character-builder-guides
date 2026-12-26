/* ---------- cleric, warpriest, sorcerer; domains shared with the druid ----------
   Choices on the character: cleric C.domains [2], C.channel ('positive'|'negative'), C.deity;
   warpriest C.blessings [2], C.focusWeapon, C.deity; sorcerer C.bloodline, C.wildblooded, C.blSkill. */

/* Domains (cleric domains and subdomains, druid terrain domains): records in D.domains. */
function domainRec(n) {
  if (n === undefined) n = C.domain; if (!n) return null;
  return D.domains.find(d => d.n === n) || D.domains.find(d => [d.n, d.n.replace(/ Domain$/, '')].some(x => lc(x) === lc(n) || lc(x) === lc(String(n).replace(/ Domain$/, '')))) || null;
}
/* Spells in domain and bloodline texts carry footnote stars, book initials and a few misprints. */
const SPELL_MISPRINTS = { 'shield of dawn': 'shield of the hidden sun goddess', slipsream: 'slipstream', 'vermin shap ii': 'vermin shape II', 'antilife shield': 'antilife shell', 'protection from chaos/evil/good/law': 'protection from chaos (or evil, good, law)' };
/** A spell as such a text writes it, by its name in the reference files: "*burning hands\\" is Burning Hands, "molten orb (ACG)"
    Molten Orb. A limit stays: "summon monster VIII (elementals only)". */
function textSpell(s) {
  const n = String(s).replace(/\.\s*(\*|If you\b).*$/, '').replace(/[*\\]/g, '').replace(/[.,;\s]+$/, '').replace(/^(.+?) \((mass|greater|lesser)\)/, '$2 $1').trim();
  const plain = SPELL.has(lc(n)) ? n : n.replace(/\s*\([A-Z]{2,4}\)$/, ''); // "Fool's Gold (AA)" is the whole name
  return normSpellName(SPELL_MISPRINTS[lc(plain)] || plain);
}
/** { spell level: name } of a domain. A subdomain's text lists only the spells it replaces; the rest are its parent domain's. */
function domainSpellsOf(d) {
  if (!d) return {}; const base = d.parent || (/Associated Domain\(s\): ([^\n,]+)/.exec(d.text) || [])[1], own = base && domainRec(base), out = own && own !== d ? domainSpellsOf(own) : {}, m = /Domain Spells: ((?:[^\n]+,\s*\n)?[^\n]+)/.exec(d.text);
  if (m) for (const part of m[1].split(/,\s*(?=\d\w\w\s*[—-])/)) { const x = /(\d)\w\w\s*[—-]\s*(.+)/.exec(part);
    if (x) out[+x[1]] = textSpell(x[2]); }
  return out;
}
const domainSpells = () => domainSpellsOf(domainRec()); // the druid's domain
// Every domain the character has: the druid's nature-bond domain and the cleric's two domains
const activeDomains = () => ['Druid', 'Cleric'].filter(c => levelsIn(c)).flatMap(domainsOf);
function domainsOf(cls) {
  if (cls === 'Druid') return bondLost() ? [] : druidDomainNames().map(n => domainRec(n)).filter(Boolean); // 36-archetype-bonds.js
  return cls === 'Cleric' && !replacedBy('domains') ? domainsPicked('Cleric', C.domains, clericDomains()).map(n => domainRec(n)).filter(Boolean) : [];
}
const DRUID_DOMAINS = new Set(['Air', 'Animal', 'Earth', 'Fire', 'Plant', 'Water', 'Weather']);
const druidDomainOk = d => d.grp === 'druid-domains' || DRUID_DOMAINS.has(d.n) || DRUID_DOMAINS.has(d.parent);
const clericDomains = () => D.domains.filter(d => d.grp === 'cleric-domains');
// Power uses and a short list for a domain, bloodline or blessing at class level n
function powerList(text, M, n) { return powersIn(text, M).filter(p => p.lvl <= n); }
/** Every power of a domain up to class level n; a subdomain keeps the power of its parent domain that it doesn't replace (34-granted-powers.js). */
const domainPowers = (d, M, n) => optionPowers(d, parentRec('domain', d), M).filter(p => p.lvl <= n);
const powerHtml = (ps, n) => ps.map(p => `<li>${abilityFold(p.n, p.text, (p.lvl > 1 ? ` <span class="mut">(${nth(p.lvl)})</span>` : '') + (p.uses != null ? ` · <b>${p.uses}/day</b>` : ''))}</li>`).join('');
// A search picker over a list of option records, sorted by guide rating; add(rec) sets the choice
function optPicker(id, list, kind, add, placeholder) {
  const opts = list.slice().sort((a, b) => rnum(rating(kind, b.n)) - rnum(rating(kind, a.n)) || a.n.localeCompare(b.n));
  return picker(id, { placeholder, width: 280, opts: opts.map(x => { const r = rating(kind, x.n); return { v: x.n, label: (r ? '★' + r.rating + ' · ' : '') + (x.parent ? x.parent + ' subdomain' : '') }; }),
    find: v => list.find(x => lc(x.n) === lc(v)) || null,
    preview: x => pkCard(esc(x.n), esc(books(x.src)), ratingLine(rating(kind, x.n)) + pkText(x.text)), add: x => add(x) });
}

CLASS_RULES.Cleric = {
  key: 'Wis',
  doms() { return domainsOf('Cleric'); },
  companionLevel(n) { return this.doms().some(d => /^(Animal|Fur Subdomain|Feather Subdomain)$/.test(d.n)) && n >= 4 ? n - 3 : 0; },
  calc(R, M, n) {
    const extra = 2 * chosenFeats().filter(f => /^extra channel$/i.test(f.n)).length + (C.traits.some(t => t.n === 'Exalted of the Society') ? 1 : 0);
    const sermons = hasArch('Evangelist') ? [1, 9, 15].filter(l => l <= n).length : 0; // sermonic performance takes the place of these three dice
    R.cleric = { n, dice: replacedBy('channel energy') ? 0 : Math.ceil(n / 2) - sermons + channelDice(C.channel === 'negative'), uses: 3 + M.Cha + extra, dc: 10 + Math.floor(n / 2) + M.Cha, neg: C.channel === 'negative',
      powers: this.doms().map(d => ({ d, ps: domainPowers(d, M, n) })) };
    if (this.doms().length && !domainRules('Cleric').some(r => r.noSlots)) R.domainSlots = true;
  },
  classCard(R, n) {
    const repl = replacedBy('domains'), fixed = domainsOf('Cleric').map(d => d.n), given = fixed.length && !(C.domains || []).filter(Boolean).length, ds = given ? fixed : C.domains || [];
    return `<div class="card"><h2>Cleric: deity, domains and channel energy</h2><div class="row"><label>Deity ${deityInput()}</label><label>Channel ${sel('channel', [['positive', 'positive (cure)'], ['negative', 'negative (inflict)']])}</label></div>${deityNote()}
      ${repl ? `<div class="issue">Domains are replaced by ${esc(repl)}.</div>` : ''}${domainRuleText('Cleric') ? `<div class="issue">${esc(domainRuleText('Cleric'))}</div>` : ''}
      <div class="row">${[0, 1].slice(0, Math.max(domainCount(), ds.filter(Boolean).length)).map(i => `<div style="flex:1;min-width:280px"><b>Domain${domainCount() > 1 ? ' ' + (i + 1) : ''}</b>: ${given && ds[i] ? `<b>${esc(ds[i])}</b> <span class="small mut">(from your archetype)</span>` : ds[i] ? `${sq(rating('domain', ds[i]))}<b>${esc(ds[i])}</b> <button class="btn x" data-act="clrDom" data-i="${i}">×</button>` : optPicker('dom' + i, clericDomains().filter(d => !ds.includes(d.n) && domainFits('Cleric', d)), 'domain', d => { C.domains = (C.domains || ['', '']).slice(); C.domains[i] = d.n; }, 'Search domains and subdomains…')}${ds[i] ? optDetails(domainRec(ds[i]), 'domain') : ''}</div>`).join('')}</div>
      ${R.cleric.powers.map(({ d, ps }) => `<h3>${esc(d.n)} powers</h3><ul class="small abils">${powerHtml(ps, n)}</ul>`).join('')}
      <p class="small">Channel energy <b>${R.cleric.dice}d6</b>, ${R.cleric.uses}/day, Will DC ${R.cleric.dc}. A subdomain replaces its parent domain; take at most one of the two.</p></div>`;
  },
  spellsNote(R) { return `<p class="small">${spontaneousText('Cleric', `Spontaneous casting: lose a prepared spell (not a domain spell) to cast a${C.channel === 'negative' ? 'n <i>inflict</i>' : ' <i>cure</i>'} spell of the same level or lower.`)} ${R.domainSlots ? 'The "+1d" slot each level holds one of your domains\' spells.' : ''}</p>`; },
  sheetBoxes(R) { const c = R.cleric; return c.dice ? statBox('', 'Channel energy', `${c.dice}d6`, null, `${c.uses}/day · DC ${c.dc} · ${c.neg ? 'negative' : 'positive'}`) : ''; },
  resources(R, n) { const c = R.cleric; return [{ key: 'chan', n: 'Channel energy', v: c.dice ? c.uses : 0, unit: 'times', f: 'channel energy' }, ...c.powers.flatMap(({ ps }) => powerResources(ps, { n, L: C.level, M: R.mod, cls: 'Cleric' }))]; },
  open(R, O, n) {
    const ds = this.doms(); if (!replacedBy('domains') && ds.length !== domainCount()) O.push({ id: 'domains', label: 'CHECK', title: 'Cleric domains', body: `This cleric picks ${['no domains', 'one domain', 'two domains'][domainCount()]} from those of their deity. Set that on the Class tab.` });
    const par = ds.filter(d => d.parent && ds.some(e => e.n === d.parent)); for (const d of par) O.push({ id: 'subdom:' + d.n, label: 'CHECK', bad: true, title: `${d.n} with its parent domain`, body: `A subdomain replaces ${esc(d.parent)}; a cleric can't have both.` });
    deityOpen('Cleric', replacedBy('domains') ? [] : (C.domains || []), O); // 66-deities.js
  },
  chartCol: { title: 'Channel', cell: l => { const n = levelsIn('Cleric', l); return n ? Math.ceil(n / 2) + 'd6' : ''; } },
  template(b, c) { if (b.domains) c.domains = [].concat(b.domains).map(d => (domainRec(d) || { n: d }).n).slice(0, 2); },
  fromPath(bp, c, part) {
    const ch = choiceText(part('domain')); const opts = clericDomains().filter(d => lc(d.n) !== lc(ch.deity)).map(d => d.n);
    let ds = namesIn(ch.text, opts); if (!ds.length) ds = namesIn(ch.raw.split(/\.(?:\s|$)/)[0], opts);
    ds = ds.filter(n => !ds.some(o => (domainRec(o) || {}).parent === n)); // a subdomain replaces its parent domain
    if (ds.length) c.domains = ds.slice(0, 2);
    c.deity = (deityRec(ch.deity) || {}).n || c.deity; // the guide's god, by its description
  },
};

const blessRec = n => optFind('blessing', n);
const blessingList = () => { const rules = domainRules('Warpriest'); return (D.options.blessing || []).map(blessBare).filter(b => domainFits('Warpriest', b, rules)); }, blessingsHeld = () => domainsPicked('Warpriest', C.blessings, blessingList());
const sacredLevel = n => hasArch('Hidden Imperial Province Arsenal Chaplain') ? 1 : n; // whose sacred weapon stays at 1d6
CLASS_RULES.Warpriest = {
  key: 'Str',
  featSlots(n) {
    const out = replacedBy('focus weapon') ? [] : [{ key: 'wpF', lvl: charLevelOf('Warpriest', 1), why: 'Warpriest 1: focus weapon', fixed: 'Weapon Focus' + (C.focusWeapon ? ' (' + lc(C.focusWeapon) + ')' : '') }];
    // bonus combat feats: warpriest level counts as BAB and as fighter level for qualifying
    return out.concat(replacedBy('bonus feats') ? [] : bonusFeatSlots('Warpriest', n, /\bbonus feat\b/i, k => `Warpriest ${k}: bonus combat feat`, 'wpb', ALLOW.combat,
      k => { const lvl = charLevelOf('Warpriest', k); return { ...classBonusFeat('Warpriest', k), qual: { bab: k + baseAt(lvl).bab - progRow('Warpriest', k)[1], fighter: k } }; }));
  },
  sacred(base) { const fw = lc(C.focusWeapon || ''); return !!base && (featParamFor('Weapon Focus', base) || (fw && lc(base).replace(/s$/, '') === fw.replace(/s$/, ''))); },
  attackMods(base, w, a, n) { return !replacedBy('sacred weapon') && this.sacred(base) ? [{ src: 'Sacred weapon', dice: sizedDice('Warpriest', 'Sacred Weapon Damage', sacredLevel(n)) }] : []; },
  calc(R, M, n) {
    const bl = blessingsHeld().map(blessRec).filter(Boolean);
    R.warpriest = { n, fervor: n >= 2 && !replacedBy('fervor') ? Math.max(1, Math.floor(n / 2) + M.Wis) : 0, fdice: lastNum('Warpriest', n, /fervor (\d)d6/i), bless: replacedBy('blessings') ? 0 : Math.min(13, 3 + Math.floor(n / 2)),
      dc: 10 + Math.floor(n / 2) + M.Wis, sw: sizedDice('Warpriest', 'Sacred Weapon Damage', sacredLevel(n)), swEnh: replacedBy('sacred weapon') ? 0 : lastNum('Warpriest', n, /sacred weapon \+(\d)/i), sa: replacedBy('sacred armor') ? 0 : lastNum('Warpriest', n, /sacred armor \+(\d)/i),
      // channel energy (4th): the fervor dice, two fervor uses each; positive or negative is C.channel (class choices card)
      chan: 0,
      powers: bl.map(b => ({ b, ps: powerList(b.text, M, n) })) };
    const w = R.warpriest; if (n >= 4 && !replacedBy('channel energy') && w.fervor) w.chan = Math.floor(w.fervor / 2);
  },
  classCard(R, n) {
    const w = R.warpriest, k = domainPicks('Warpriest'), given = !(C.blessings || []).filter(Boolean).length && blessingsHeld().length, bs = given ? blessingsHeld() : C.blessings || [];
    return `<div class="card"><h2>Warpriest: deity, blessings and sacred weapon</h2><div class="row"><label>Deity ${deityInput()}</label><label>Focus weapon ${inp('focusWeapon', 'text', 'list="weaponList" style="width:160px" placeholder="e.g. falchion"')}</label></div>${deityNote()}
      ${weaponDatalist()}
      ${domainRuleText('Warpriest') ? `<div class="issue">${esc(domainRuleText('Warpriest'))}</div>` : ''}
      <div class="row">${replacedBy('blessings') ? '' : [0, 1].slice(0, Math.max(k, bs.filter(Boolean).length)).map(i => `<div style="flex:1;min-width:280px"><b>Blessing${k > 1 ? ' ' + (i + 1) : ''}</b>: ${given && bs[i] ? `<b>${esc(bs[i])}</b> <span class="small mut">(from your archetype)</span>` : bs[i] ? `${sq(rating('blessing', bs[i]))}<b>${esc(bs[i])}</b> <button class="btn x" data-act="clrBless" data-i="${i}">×</button>` : optPicker('bl' + i, (D.options.blessing || []).filter(b => !bs.includes(b.n.replace(/ Blessing$/, '')) && domainFits('Warpriest', blessBare(b))), 'blessing', b => { C.blessings = (C.blessings || ['', '']).slice(); C.blessings[i] = b.n.replace(/ Blessing$/, ''); }, 'Search blessings…')}${bs[i] ? optDetails(blessRec(bs[i]), 'blessing') : ''}</div>`).join('')}</div>
      ${w.powers.map(({ b, ps }) => `<h3>${esc(b.n)}</h3><ul class="small abils">${powerHtml(ps, n)}</ul>`).join('')}
      <p class="small">Blessings ${w.bless}/day (DC ${w.dc}) · Fervor ${w.fervor ? `<b>${w.fervor}/day</b>, ${w.fdice}d6` : '—'} · Sacred weapon <b>${esc(w.sw)}</b>${w.swEnh ? `, +${w.swEnh} for ${n} rounds/day` : ''}${w.sa ? ` · Sacred armor +${w.sa} for ${n} minutes/day` : ''}${w.chan ? ` · Channel ${C.channel === 'negative' ? 'negative' : 'positive'} energy <b>${w.fdice}d6</b>, DC ${w.dc}, ${w.chan}/day (2 fervor each)` : ''}</p>
      <p class="hint">Sacred weapon dice apply on the Attacks table to the focus weapon and every weapon with Weapon Focus, when larger than the weapon's own. Its enhancement bonus and sacred armor are buffs you switch on (add them under Other bonuses while active). Bonus combat feats use your warpriest level as BAB and fighter level for prerequisites.</p></div>`;
  },
  spellsNote(R) { return '<p class="small">Spontaneous casting: a warpriest can lose a prepared spell to cast a <i>cure</i> (positive) or <i>inflict</i> (negative) spell of the same level, as their deity allows. Fervor can cast a prepared spell that targets only themselves as a swift action.</p>'; },
  sheetBoxes(R) { const w = R.warpriest; return statBox('', 'Sacred weapon', esc(w.sw) + (w.swEnh ? ` <span class="small">+${w.swEnh}</span>` : ''), null) + (w.fervor ? statBox('', 'Fervor', `${w.fdice}d6`, null, `${w.fervor}/day`) : '') + (w.bless ? statBox('', 'Blessings', w.bless + '/day', null, 'DC ' + w.dc) : '') + (w.chan ? statBox('', 'Channel ' + (C.channel === 'negative' ? 'negative' : 'positive'), `${w.fdice}d6`, null, `DC ${w.dc} · ${w.chan}/day`) : '') + (w.sa ? statBox('', 'Sacred armor', '+' + w.sa, null, R.warpriest.n + ' min/day') : ''); },
  resources(R) { const w = R.warpriest; return [{ key: 'ferv', n: 'Fervor', v: w.fervor, unit: 'times', f: 'fervor' }, { key: 'bless', n: 'Blessings', v: w.bless, unit: 'times', f: 'blessing' }, { key: 'sw', n: 'Sacred weapon', v: w.swEnh ? w.n : 0, unit: 'rounds', f: 'sacred weapon' }]; },
  open(R, O) { if (!replacedBy('blessings') && blessingsHeld().length < domainPicks('Warpriest')) O.push({ id: 'blessings', label: 'CHECK', title: 'Warpriest blessings', body: `Pick ${domainPicks('Warpriest') > 1 ? 'two blessings' : 'a blessing'} from your deity on the Class tab.` }); deityOpen('Warpriest', replacedBy('blessings') ? [] : (C.blessings || []), O); },
  chartCol: { title: 'Sacred wpn', cell: l => { const n = levelsIn('Warpriest', l); return n ? colAt('Warpriest', 'Sacred Weapon Damage', n) : ''; } },
  template(b, c) { if (b.blessings) c.blessings = [].concat(b.blessings).map(x => String(x).replace(/ Blessing$/, '')).slice(0, 2); if (b.focus_weapon) c.focusWeapon = lc(b.focus_weapon); },
  fromPath(bp, c, part) {
    const t = part('bless'); const ch = choiceText(t); const opts = (D.options.blessing || []).map(b => b.n.replace(/ Blessing$/, ''));
    const bs = namesIn(ch.text, opts).filter(b => deityGrants(b, deityRec(ch.deity))); if (bs.length) c.blessings = bs.slice(0, 2);
    c.deity = (deityRec(ch.deity) || {}).n || c.deity; // the guide's god, by its description
    const fw = namesIn(part('weapon') || t, WEAPON_NAMES())[0]; if (fw) c.focusWeapon = lc(fw);
  },
};

/* Sorcerer bloodlines: class skill, bonus spells (gained at 3rd, 5th... as spells known), bonus feats,
   arcana and powers, read from the bloodline text (once for each bloodline). */
const BLOODLINES_READ = new WeakMap();
function bloodline(n = C.bloodline) {
  const rec = optFind('bloodline', n); if (!rec) return null;
  if (!BLOODLINES_READ.has(rec)) BLOODLINES_READ.set(rec, readBloodline(rec)); return BLOODLINES_READ.get(rec);
}
function readBloodline(rec) {
  const t = rec.text;
  const g = re => { const m = re.exec(t); return m ? m[1].trim() : ''; };
  const spells = {}; for (const m of g(/Bonus Spells: ([^\n]+)/).matchAll(/([^,(]+(?:\([^)]*\)[^,(]*)*?) \((\d+)\w\w\)/g)) spells[(+m[2] - 1) / 2] = textSpell(m[1].trim().replace(/^and /, ''));
  return { rec, skill: g(/Class Skill: ([^\n]+?)\.?$/m), spells, feats: g(/Bonus Feats: ([^\n]+)/).replace(/\.$/, '').split(/,\s*/).map(x => x.replace(/\*|\s*\([A-Z]{2,}\)$/g, '').replace(/\[/g, '(').replace(/\]/g, ')').trim()), arcana: g(/Bloodline Arcana: ([^\n]+)/) };
}
CLASS_RULES.Sorcerer = {
  key: 'Cha',
  featSlots(n) {
    const bls = bloodlines(); const out = eschewLost() ? [] : [{ key: 'soEM', lvl: charLevelOf('Sorcerer', 1), why: 'Sorcerer 1: Eschew Materials', fixed: 'Eschew Materials' }];
    return out.concat(replacedBy('bloodline feat') ? [] : bonusFeatSlots('Sorcerer', n, /bloodline feat/i, k => `Sorcerer ${k}: bloodline feat`, 'sob', bls.length ? ALLOW.list(bls.flatMap(b => b.feats), 'bloodline bonus feat') : null));
  },
  classSkills() { return bloodSkills(); }, // 35-bloodlines.js
  bonusKnown(R, n) { return Object.fromEntries(Object.entries(bloodSpells(n - famSpellDelay('Sorcerer'))).filter(([s]) => R.spd[s] != null)); },
  companionLevel(n) { return hasWild('Sylvan') ? Math.max(1, n - 3) : 0; },
  calc(R, M, n) { R.sorc = { n, bl: bloodline(), bls: bloodlines(), wb: wildRec(), powers: bloodPowers(bloodLevel(n), M) }; },
  classCard(R, n) {
    const s = R.sorc; const bl = s.bl;
    const wbs = (D.options.wildblooded || []).filter(w => !bl || new RegExp('Associated Bloodline: ' + bl.rec.n.replace(/ Bloodline$/, ''), 'i').test(w.text));
    return `<div class="card"><h2>Sorcerer: bloodline</h2><div class="row"><div style="flex:1;min-width:300px">${bl ? `${sq(rating('bloodline', bl.rec.n))}<b>${esc(bl.rec.n)}</b> <button class="btn x" data-act="clrBloodline">×</button>` : optPicker('bloodline', D.options.bloodline || [], 'bloodline', b => { C.bloodline = b.n; }, 'Search bloodlines…')}</div>
      ${bl && !isCrossblooded() ? `<label>Wildblooded ${optSel('wildblooded', wbs, 'wildblooded', 'none')}</label>` : ''}</div>
      ${s.bls.map(b => optDetails(b.rec, 'bloodline')).join('')}${s.wb ? optDetails(s.wb, 'wildblooded') : ''}
      ${bl ? `<p class="small"><b>Class skills:</b> ${s.bls.map(b => esc(b.skill)).join(', ')}${s.bls.some(b => /any/i.test(b.skill)) ? ' ' + inp('blSkill', 'text', 'list="skillNames" style="width:180px" placeholder="which skill"') + `<datalist id="skillNames">${allSkillNames().map(x => `<option value="${esc(x)}">`).join('')}</datalist>` : ''} · <b>Bonus feats</b> (7th, 13th, 19th): ${[...new Set(s.bls.flatMap(b => b.feats))].map(esc).join(', ')}</p>
      <p class="small"><b>Bloodline spells</b> (known automatically): ${Object.entries(bloodSpells(20)).map(([sl, nm]) => `<span class="${n >= 2 * sl + 1 ? '' : 'mut'}">${2 * sl + 1}th: ${spellLink(nm)}</span>`).join(', ') || '<span class="mut">none yet</span>'}</p>
      ${arcanaLost() ? '' : s.bls.map(b => `<p class="small"><b>Bloodline arcana:</b> ${esc((s.wb && (/Bloodline Arcana: ([^\n]+)/.exec(s.wb.text) || [])[1]) || b.arcana)}</p>`).join('')}<h3>Powers</h3><ul class="small abils">${powerHtml(s.powers, n)}</ul>` : ''}
      <p class="hint">The powers listed are the ones you have: what a wildblooded bloodline or an archetype replaces is left out, and what is always on counts in your numbers. Bloodline powers with "3 + Charisma modifier" uses are counted for you.</p></div>`;
  },
  spellsNote(R) { return arcanaLost() ? '' : R.sorc.bls.map(b => `<p class="small">${esc(b.rec.n)} arcana: ${esc(b.arcana)}</p>`).join(''); },
  sheetBoxes(R) { return R.sorc.powers.filter(p => p.uses).map(p => statBox('', esc(p.n), p.uses + '/day', null)).join(''); },
  resources(R, n) { return powerResources(R.sorc.powers, { n: bloodLevel(n), L: C.level, M: R.mod, cls: 'Sorcerer' }); },
  open(R, O) { if (!R.sorc.bl) O.push({ id: 'bloodline', label: 'CHECK', title: 'Sorcerer bloodline not chosen', body: 'Pick a bloodline on the Class tab. It sets a class skill, bonus spells and the bloodline feat list.' }); },
  chartCol: { title: 'Bloodline', cell: l => { const n = levelsIn('Sorcerer', l); return n % 2 === 1 && n >= 3 ? esc(bloodSpells(n)[(n - 1) / 2] || '') : ''; } },
  fromPath(bp, c, part) { const t = part('bloodline'); const b = namesIn(t, (D.options.bloodline || []).map(x => x.n.replace(/ Bloodline$/, '')))[0]; if (b) c.bloodline = b + ' Bloodline'; if (/wildblooded/i.test(t)) { const w = namesIn(t, (D.options.wildblooded || []).map(x => x.n))[0]; if (w) c.wildblooded = w; }
    const two = namesIn(t, (D.options.bloodline || []).map(x => x.n.replace(/ Bloodline$/, ''))); if ((c.archetypes || []).includes('Crossblooded') && two[1]) ((c.choices = c.choices || {}).Sorcerer = c.choices.Sorcerer || {}).second = { 1: two[1] + ' Bloodline' }; },
};

/* Guided steps (src/68-steps.js) */
CLASS_RULES.Cleric.todo = function () {
  const out = [{ tab: 'class', t: 'Choose a deity', done: !!C.deity, focus: '[data-p="deity"]' }];
  if (!replacedBy('domains')) { const k = domainsOf('Cleric').length; if (domainCount()) out.push({ tab: 'class', t: `Choose ${domainCount() > 1 ? 'two domains' : 'a domain'} (${k} of ${domainCount()})`, done: k >= domainCount(), focus: '[data-picker="dom' + (C.domains && C.domains[0] ? 1 : 0) + '"]' }); }
  return out;
};
CLASS_RULES.Warpriest.todo = function () {
  const out = [{ tab: 'class', t: 'Choose a deity', done: !!C.deity, focus: '[data-p="deity"]' }];
  if (!replacedBy('focus weapon')) out.push({ tab: 'class', t: 'Choose a focus weapon', done: !!C.focusWeapon, focus: '[data-p="focusWeapon"]' });
  if (!replacedBy('blessings')) { const k = blessingsHeld().length, of = domainPicks('Warpriest'); out.push({ tab: 'class', t: `Choose ${of > 1 ? 'two blessings' : 'a blessing'} (${k} of ${of})`, done: k >= of }); }
  return out;
};
CLASS_RULES.Sorcerer.todo = function () { return [{ tab: 'class', t: 'Choose a bloodline', done: !!C.bloodline }]; };
