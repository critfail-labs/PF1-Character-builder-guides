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

/* A fighter's weapon and armor trainings are numbered 1 to 4. An archetype that replaces only some of them leaves the others
   (TRAINING_LOST says which it takes); one whose rules text replaces the whole feature takes all four. ONE_GROUP: archetypes
   that train with one weapon group only ('' = any), whose bonus still grows at 9th, 13th and 17th level. */
const TRAINING_LOST = {
  weapon: { 'Cyber-Soldier': [1], 'Opportunist': [1], 'Scrapper': [1], 'Tactician': [1], 'Hidden Old Empire: Hidden Name 94 Duelist': [1], 'Thunderstriker': [3, 4], 'Gloomblade': [1, 2, 3, 4], 'Dragoon': [], 'Drill Sergeant': [], 'Foehammer': [] },
  armor: { 'Cyber-Soldier': [2, 4], 'Dragoon': [2, 3, 4], 'Mobile Fighter': [3, 4], 'Seasoned Commander': [1, 3, 4], 'Tactician': [3, 4], 'Hidden Old Empire: Hidden Name 94 Duelist': [1, 3], 'Unarmed Fighter': [1, 2, 4], 'Unbreakable': [3, 4], 'Weapon Bearer Squire': [1] },
};
const ONE_GROUP = { 'Dragoon': 'Spears', 'Drill Sergeant': '', 'Foehammer': 'Hammers', 'Tribal Fighter': 'Tribal' };
const trainingLost = kind => new Set(C.archetypes.flatMap(a => TRAINING_LOST[kind][a] || (archReplaces(a, `${kind} training`) ? [1, 2, 3, 4] : [])));
const TRAINED_AT = { weapon: [5, 9, 13, 17], armor: [3, 7, 11, 15] };
const trainingLevels = (kind, n) => { const lost = trainingLost(kind); return TRAINED_AT[kind].filter((l, i) => l <= n && !lost.has(i + 1)); };
const oneGroup = () => Object.keys(ONE_GROUP).find(hasArch);
CLASS_RULES.Fighter = {
  key: 'Str',
  featSlots(n) {
    const own = replacedBy('bonus feats') ? [] : bonusFeatSlots('Fighter', n, /\bbonus feat\b/i, k => `Fighter ${k}: bonus feat`, 'fb', null, k => classBonusFeat('Fighter', k));
    return own.concat(trainingHeld().map((t, i) => [TRAINING_FEATS[t], t, i]).filter(([f]) => f).map(([f, t, i]) => ({ key: 'adv' + i, lvl: C.level, why: `Advanced training: ${t}`, fixed: typeof f === 'string' ? f : undefined, allow: f.ok ? f : undefined }))); // 38-class-fx.js
  },
  /** Fighter levels at which a weapon group is picked, the bonus with the first of them, and the groups held: [{ lvl, pick, bonus }]. */
  wtLevels(n) { return trainingLevels('weapon', n).slice(0, oneGroup() ? 1 : 4); },
  wtBonus(n) { return trainingLevels('weapon', n).length; },
  trained(n) { const one = oneGroup(), pick = one && (ONE_GROUP[one] || (C.wt || {})[5]);
    return !one ? trainingBonuses(this.wtLevels(n), C.wt) : pick && n >= 5 ? [{ lvl: 5, pick, bonus: this.wtBonus(n) }] : []; },
  armorLimits(R, n) {
    const at = trainingLevels('armor', Math.min(20, n + gearLevels('armor training'))).length;
    R.armorTraining = at; if (!at || !R.armor) return;
    const tower = hasArch('Tower Shield Specialist') && gearFx(/\bac shield \+/i).some(g => /tower/i.test(g.item)); // "the armor penalty is reduced by 3 and the maximum Dexterity bonus increases by 2"
    if (R.maxdex != null) R.maxdex += at + (tower ? 1 : 0);
    if (R.acp) R.acp = Math.min(0, R.acp + at + (tower ? 2 : 0));
  },
  attackMods(base, w, a, n) {
    if (hasArch('Two-Handed Fighter') && !isMelee(w || {}, 'Two-Handed')) return [];
    const wt = this.trained(n); const gs = groupsOf(base);
    const best = wt.filter(x => gs.includes(x.pick)).sort((x, y) => y.bonus - x.bonus)[0];
    const gloves = best && wearing('Gloves of Dueling') ? 2 : 0; // "his weapon training bonus increases by +2"
    return best ? [{ src: `Weapon training (${best.pick}${gloves ? ', gloves of dueling +2' : ''})`, atk: best.bonus + gloves, dmg: best.bonus + gloves }] : [];
  },
  calc(R, M, n) { R.fighter = { n, bravery: braveryBonus(), wt: this.trained(n) }; },
  classCard(R, n) {
    const wl = this.wtLevels(n), fixed = ONE_GROUP[oneGroup()], groups = fixed ? [fixed] : Object.keys(WGROUPS).sort();
    const advAll = [...(D.options.awt || []).map(x => Object.assign({ kind: 'awt' }, x)), ...(D.options.aat || []).map(x => Object.assign({ kind: 'aat' }, x))];
    let h = `<div class="card"><h2>Fighter: training</h2><table><tr><th class="n">Fighter lvl</th><th>Weapon group</th><th>Weapons in the group</th></tr>`;
    for (const l of wl) { const g = fixed || (C.wt || {})[l]; const b = R.fighter.wt.find(x => x.lvl === l); h += `<tr><td class="n">${l}</td><td>${fixed ? esc(fixed) : sel('wt.' + l, [['', '—'], ...groups])} ${b ? `<b>+${b.bonus}</b>` : ''}</td><td class="small">${g ? esc((WGROUPS[g] || []).join(', ')) : ''}</td></tr>`; }
    if (!wl.length) h += `<tr><td colspan="3" class="mut small">${replacedBy('weapon training') ? 'Weapon training is replaced by ' + esc(replacedBy('weapon training')) + '.' : 'Weapon training starts at 5th level.'}</td></tr>`;
    h += `</table><p class="small">Armor training ${R.armorTraining ? `<b>${R.armorTraining}</b>: max Dex +${R.armorTraining}, check penalty −${R.armorTraining} (applied while armor is worn${R.armor ? '; wearing ' + R.armor : '; no armor found on the Gear tab'})` : '—'}. Bravery ${R.fighter.bravery ? '+' + R.fighter.bravery + ' on Will saves against fear' : '—'}.</p>
      <h3>Advanced weapon and armor training</h3><div>${(C.adv || []).map((x, i) => { const rec = advAll.find(o => o.n === x); return `<span class="chip">${sq(rec ? rating(rec.kind, rec.n) : null)}${rec ? abilityFold(x, rec.text, '', rec) : esc(x)}<button class="btn x" data-del="adv" data-i="${i}">×</button></span>`; }).join('') || '<span class="mut small">None.</span>'}</div>
      ${picker('adv', { placeholder: 'Add an advanced training option…', width: 300, opts: advAll.sort((a, b) => rnum(rating(b.kind, b.n)) - rnum(rating(a.kind, a.n)) || a.n.localeCompare(b.n)).map(x => { const r = rating(x.kind, x.n); return { v: x.n, label: (r ? '★' + r.rating + ' · ' : '') + (x.kind === 'awt' ? 'weapon' : 'armor') }; }), find: v => advAll.find(o => lc(o.n) === lc(v)), preview: x => pkCard(esc(x.n), x.kind === 'awt' ? 'advanced weapon training' : 'advanced armor training', ratingLine(rating(x.kind, x.n)) + pkText(x.text)), add: x => (C.adv = C.adv || []).push(x.n) })}
      <p class="hint">Weapon training adds to attack and damage on the Attacks table for weapons in the group (highest group only), and to CMB with those weapons (not in the CMB total). Advanced options come from the Advanced Weapon Training and Advanced Armor Training feats (the guide's Ask Your GM #3 covers tables that allow them in place of a training increase). Plain bonuses, damage reduction and bonus feats from them count; options you use a limited number of times or on some attacks only are left to you.</p></div>`;
    return h;
  },
  sheetBoxes(R) { const f = R.fighter; return (f.wt.length ? statBox('', 'Weapon training', f.wt.map(x => `${esc(x.pick)} +${x.bonus}`).join('<br>'), null) : '') + (R.armorTraining ? statBox('', 'Armor training', R.armorTraining, null, 'in max Dex and check penalty') : '') + (f.bravery ? statBox('', 'Bravery', '+' + f.bravery, null, 'Will vs fear') : ''); },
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
  /** Close weapon mastery: close weapons hit as hard as the unarmed strike of a brawler four levels lower. */
  attackMods(base, w, a, n) { const dice = n >= 5 && !replacedBy('close weapon mastery') && groupsOf(base).includes('Close') && sizedDice('Brawler', 'Unarmed Damage', n - 4, weaponSize()); return dice ? [{ src: 'Close weapon mastery', dice }] : []; },
  calc(R, M, n) {
    R.brawler = { n, flex: replacedBy('martial flexibility') ? 0 : 3 + Math.floor(n / 2), ko: replacedBy('knockout') ? 0 : lastNum('Brawler', n, /knockout (\d)\/day/i), koDC: 10 + Math.floor(n / 2) + Math.max(M.Str, M.Dex), dmg: sizedDice('Brawler', 'Unarmed Damage', n), mt: trainingBonuses(this.mtLevels(n), C.mt) };
  },
  attacks(R, M, n) {
    if (replacedBy('unarmed strike')) return [];
    const row = { ...unarmedRow('Brawler', M), note: 'Brawler unarmed strike: full Str to damage, lethal or nonlethal.' };
    const rows = [row];
    if (n >= 2 && !replacedBy("brawler's flurry")) {
      const its = [...iteratives(R.bab), R.bab, ...(n >= 8 ? [R.bab - 5] : []), ...(n >= 15 ? [R.bab - 10] : [])].map(x => x - 2), how = 'Full attack as two-weapon fighting (−2 on every attack), full Str on each hit. Extra attacks at 8th and 15th.';
      rows.push(flurryRow(row, "Brawler's flurry", R, [...its], how), ...weaponFlurries(M, R, its, how, (w, base) => groupsOf(base).some(g => /^(Close|Monk)$/.test(g)), { cls: 'Brawler', mult: 1 }, "Brawler's flurry"));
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
  resources(R) { return [{ key: 'flex', n: 'Martial flexibility', v: R.brawler.flex, unit: 'times', f: 'martial flexibility' }, { key: 'ko', n: 'Knockout', v: R.brawler.ko, unit: 'times', f: 'knockout' }]; },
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
  for (const [l, f] of STYLE_LATER[rec.n] || []) (out.find(t => t[0] === l) || [0, []])[1].push(f);
  return out;
}
// archetypes that must take one combat style, or have a list of their own, or add feats to the style's list
const STYLE_FORCED = { 'Bow Nomad': 'Archery', 'Elemental Envoy': 'Elemental', 'Hooded Champion': 'Archery', 'Horse Lord': 'Mounted Combat', 'Hidden Name 170 Archer': 'Archery', 'Shapeshifter': 'Natural Weapon', 'Stormwalker': 'Archery' };
const STYLE_OWN = { 'Wave Warden': { n: 'Aquatic prowess', text: 'If the ranger is a wave warden, he can choose from the following list whenever he gains a combat style feat: Dodge, Mobility, Net Adept, Net and Trident, Net Maneuvering, Precise Shot, Rapid Reload, Sea Hunter, and Two-Weapon Fighting. At 6th level, he adds Improved Two-Weapon Fighting, Net Trickery, and Spring Attack to the list. At 10th level, he adds Greater Two-Weapon Fighting and Improved Precise Shot to the list.' } };
const STYLE_ADDS = { 'Sable Company Marine': [[2, 'Monstrous Mount'], [6, 'Monstrous Mount Mastery']] };
const STYLE_LATER = { 'Archery': [[6, 'Point-Blank Master']] }; // the feat's own text opens it to the style
const byArchetype = table => Object.keys(table).filter(hasArch).map(a => table[a])[0];
const styleSet = () => { const own = byArchetype(STYLE_OWN), forced = byArchetype(STYLE_FORCED); return own || (forced ? optFind('style', forced) : null); }; // the style an archetype settles, or null
const styleRec = () => styleSet() || optFind('style', C.style);
// Archetypes whose own feature replaces hunter's bond with an animal companion: at ranger level - 3, and at the full
// ranger level from 12th ("Strong Bond")
const RANGER_COMPANION = { 'Beast Master': 'Animal Companion', 'Horse Lord': 'Mounted Bond' };
CLASS_RULES.Ranger = {
  key: 'Dex',
  tabs: [['bond', "Hunter's bond", 'class']],
  companionLevel(n) {
    const by = replacedBy("hunter's bond"), rules = bondRules('Ranger'); if (n < 4 || bondGiven('Ranger', n)) return 0; // given: CHOICE_HOOKS.companionLevel
    return by ? (RANGER_COMPANION[by] ? compShare(n >= 12 ? n : n - 3) : 0) : rules.some(r => r.none) ? 0 : C.hbond === 'companion' || rules.some(r => r.must) ? compShare(n >= 12 && hasArch('Jungle Lord') ? n : n - 3) : 0;
  },
  featSlots(n) {
    const st = styleRec(), second = pickedFor('Ranger', 'style2')[0], both = hasArch('Sword-Devil') && second ? styleTiers(optFind('style', second)).map(([l, f]) => [Math.max(l, 11), f]) : [];
    const tiers = [...styleTiers(st), ...both, ...(byArchetype(STYLE_ADDS) || []).map(([l, f]) => [l, [f]])];
    const out = replacedBy('combat style feat') ? [] : bonusFeatSlots('Ranger', n, /combat style feat/i, k => `Ranger ${k}: combat style feat`, 'rs',
      k => st ? ALLOW.list(tiers.filter(t => t[0] <= k).flatMap(t => t[1]), st.n.toLowerCase() + (both.length && k >= 11 ? ` or ${lc(second)}` : '') + ' style feat') : null, () => ({ noPrereq: 'Prerequisites waived (combat style feat)' }));
    if (n >= 3 && !replacedBy('endurance')) out.push({ key: 'rsEnd', lvl: charLevelOf('Ranger', 3), why: 'Ranger 3: Endurance', fixed: 'Endurance' });
    return out;
  },
  picks(n, re, sel, inc) { // favored enemies / terrains: [{ lvl, pick, bonus }]
    const lv = levelsWith('Ranger', n, re); const out = lv.map(l => ({ lvl: l, pick: (C[sel] || {})[l] || '', bonus: 2 }));
    for (const l of lv.slice(1)) { const t = out.find(x => x.lvl === +((C[inc] || {})[l])); if (t) t.bonus += 2; }
    return out;
  },
  featureNote(name, n) { // the enemies and terrains picked, for the feature list
    if (name === "hunter's bond") return C.hbond === 'companion' ? 'animal companion' : 'companions';
    const E = /^favored (enemy|terrain)$/.exec(name); if (!E) return '';
    const got = E[1] === 'enemy' ? this.picks(n, /favored enemy/i, 'fe', 'feInc') : this.picks(n, /favored terrain/i, 'ftr', 'ftrInc');
    return got.map(x => (x.pick || 'not chosen') + ' +' + x.bonus).join(', ');
  },
  calc(R, M, n) {
    R.ranger = { n, fe: replacedBy('favored enemy') ? [] : this.picks(n, /favored enemy/i, 'fe', 'feInc'), ft: replacedBy('favored terrain') ? [] : this.picks(n, /favored terrain/i, 'ftr', 'ftrInc'), empathy: n + M.Cha, track: Math.max(1, Math.floor(n / 2)) };
  },
  classCard(R, n) {
    const r = R.ranger; const st = styleRec(); const E = CLS('Ranger').enemies || [], T = CLS('Ranger').terrains || [];
    const tbl = (list, path, incPath, opts, kind, word) => list.length ? `<table><tr><th class="n">Ranger lvl</th><th>${word}</th><th class="n">Bonus</th><th>+2 goes to</th></tr>${list.map((x, i) => `<tr><td class="n">${x.lvl}</td><td>${sel(path + '.' + x.lvl, [['', '—'], ...opts.map(o => { const rr = rating(kind, o.replace(/\s*\(.*\)$/, '')) || rating(kind, o); return [o, (rr ? '★' + rr.rating + ' ' : '') + o]; })])}</td><td class="n"><b>+${x.bonus}</b></td><td>${i ? sel(incPath + '.' + x.lvl, [['', '—'], ...list.slice(0, i + 1).map(y => [String(y.lvl), (y.pick || 'level ' + y.lvl)])]) : ''}</td></tr>`).join('')}</table>` : '';
    return `<div class="card"><h2>Ranger</h2><div class="row">${styleSet() ? `Combat style: <b>${esc(st.n)}</b> (set by your archetype)` : `<label>Combat style ${optSel('style', D.options.style || [], 'style')}</label>`}</div>${optDetails(st, 'style')}
      ${st ? `<p class="small">Style feats: ${styleTiers(st).map(([l, fs]) => `${l}th: ${fs.map(esc).join(', ')}`).join(' · ')}. Prerequisites are waived; the benefits need light, medium or no armor.</p>` : ''}
      <h3>Favored enemies</h3>${tbl(r.fe, 'fe', 'feInc', E, 'enemy', 'Creature type')}
      ${r.ft.length ? `<h3>Favored terrains</h3>${tbl(r.ft, 'ftr', 'ftrInc', T, 'terrain', 'Terrain')}` : ''}
      <p class="hint">Favored enemy: +bonus on Bluff, Knowledge, Perception, Sense Motive and Survival checks and weapon attack and damage rolls against that type. Favored terrain: +bonus on initiative, Knowledge (geography), Perception, Stealth and Survival there. These are situational and are not added to the totals. Hunter's bond and the companion are on their own tab.</p></div>`;
  },
  bondCard(R, n) {
    if (n < 4) return `<div class="card"><h2>Hunter's bond</h2><p class="mut">From 4th ranger level.</p></div>`;
    const repl = replacedBy("hunter's bond");
    if (repl) return `<div class="card"><h2>${esc(RANGER_COMPANION[repl] || "Hunter's bond")}</h2><p class="small">${esc(repl)} replaces hunter's bond${RANGER_COMPANION[repl] ? `: an animal companion at effective druid level ${this.companionLevel(n)}` : ''}.</p></div>`;
    return `<div class="card"><h2>Hunter's bond ${gLink((G.sections || {})["Hunter's Bond"] || (G.sections || {})['Animal Companions'])}</h2>
     <div class="row"><label><input type="radio" name="hbond" data-p="hbond" value="companion" ${C.hbond === 'companion' ? 'checked' : ''}> ${sq(rating('bond', 'Animal companion'))}Animal companion (effective druid level ${n - 3})</label><label><input type="radio" name="hbond" data-p="hbond" value="allies" ${C.hbond === 'allies' ? 'checked' : ''}> ${sq(rating('bond', 'Companions') || rating('bond', 'Allies'))}Bond with allies</label></div>
     ${C.hbond === 'allies' ? `<p class="small">As a move action, grant allies within 30 ft. half your favored enemy bonus against your current quarry type (+${Math.floor(Math.max(0, ...R.ranger.fe.map(x => x.bonus)) / 2)}) for ${Math.max(1, R.mod.Wis)} round(s).</p>` : ''}</div>`;
  },
  sheetBoxes(R) { const r = R.ranger; return (r.fe.length ? statBox('', 'Favored enemies', r.fe.map(x => `${esc(x.pick || '?')} +${x.bonus}`).join('<br>'), null) : '') + (r.ft.length ? statBox('', 'Favored terrains', r.ft.map(x => `${esc((x.pick || '?').replace(/\s*\(.*\)$/, ''))} +${x.bonus}`).join('<br>'), null) : '') + statBox('', 'Wild empathy', sgn(r.empathy), null); },
  sheetNotes(R, n) { return `<p class="small">Track: +${R.ranger.track} on Survival to follow tracks.${n >= 9 && !replacedBy('evasion') ? ' Evasion.' : ''}${n >= 11 && !replacedBy('quarry') ? ' Quarry (+2 attack, auto-confirm crits; +4 at 19th).' : ''} Combat style feats need light, medium or no armor.</p>`; },
  open(R, O, n) { if (n >= 2 && !styleRec() && !replacedBy('combat style feat')) O.push({ id: 'style', label: 'CHECK', title: 'Ranger combat style not chosen', body: 'Pick a combat style on the Class tab; it sets which feats the combat style slots accept.' }); },
  chartCol: { title: 'Fav. enemies', cell: l => { const n = levelsIn('Ranger', l); return n ? levelsWith('Ranger', n, /favored enemy/i).length : ''; } },
  fromPath(bp, c, part) {
    const st = namesIn(part('style'), (D.options.style || []).map(x => x.n))[0]; if (st) c.style = st;
    const hb = part("hunter's bond|bond|companion").split(/,?\s+or\s+|[;.]/)[0]; // "A wolf or the bond to companions": the first one
    c.hbond = !hb ? 'allies' : /\ballies|party|\b(?:to|with) (?:your )?companions\b|companions \(/i.test(hb) && !/animal companion/i.test(hb) ? 'allies' : 'companion'; if (c.hbond === 'companion') c.comp.kind = companionIn(hb);
    const fe = namesIn(part('favored enem|enem'), CLS('Ranger').enemies || []); if (fe.length) { c.fe = {}; [1, 5, 10, 15, 20].forEach((l, i) => { if (fe[i]) c.fe[l] = fe[i]; }); }
  },
};

/* Guided steps (src/68-steps.js) */
CLASS_RULES.Fighter.todo = function (R, n) { const wl = this.wtLevels(n), m = ONE_GROUP[oneGroup()] ? [] : wl.filter(l => !(C.wt || {})[l]); return wl.length ? [{ tab: 'class', t: `Weapon training groups (${wl.length - m.length} of ${wl.length})`, done: !m.length, focus: `[data-p="wt.${m[0]}"]` }] : []; };
CLASS_RULES.Brawler.todo = function (R, n) { const ml = this.mtLevels(n), m = ml.filter(l => !(C.mt || {})[l]); return ml.length ? [{ tab: 'class', t: `Maneuver training (${ml.length - m.length} of ${ml.length})`, done: !m.length, focus: `[data-p="mt.${m[0]}"]` }] : []; };
CLASS_RULES.Ranger.todo = function (R, n) {
  const r = R.ranger || { fe: [], ft: [] }; const out = [];
  if (n >= 2 && !replacedBy('combat style feat')) out.push({ tab: 'class', t: 'Choose a combat style', done: !!styleRec(), focus: '[data-p="style"]' });
  const fe = r.fe.filter(x => !x.pick); if (r.fe.length) out.push({ tab: 'class', t: `Favored enemies (${r.fe.length - fe.length} of ${r.fe.length})`, done: !fe.length, focus: fe.length ? `[data-p="fe.${fe[0].lvl}"]` : '' });
  const ft = r.ft.filter(x => !x.pick); if (r.ft.length) out.push({ tab: 'class', t: `Favored terrains (${r.ft.length - ft.length} of ${r.ft.length})`, done: !ft.length, focus: ft.length ? `[data-p="ftr.${ft[0].lvl}"]` : '' });
  if (n >= 4 && this.companionLevel(n)) out.push({ tab: 'bond', t: 'Choose an animal companion', done: !!(C.comp && C.comp.kind), focus: '[data-p="comp.kind"]' });
  return out;
};
