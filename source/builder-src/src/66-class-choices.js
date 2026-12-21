/* ---------- class choices: one card per class held, under the class levels table ----------
   A class's table names the levels where it picks something: "ninja trick", "rage power", "hex", "gun training"...
   CLASS_CHOICES says, for each class, which table feature is a pick and what it picks from. Every class the character
   holds gets one row per pick at the class level that grants it, so a multiclass character fills in each class's
   choices. This applies to every class, with or without a class module: hookAll (12-classes.js) adds the card, the
   to-do items, the checks and the skill substitutions from here after each module's own hooks. A module keeps the
   choices it calculates with (cleric domains, wizard school...); the picks listed here are the rest.
   Spec: { id, label,
           re (matched against each feature in the table row) | at (a fixed class level, for picks the table doesn't name),
           once (only the first level that matches), count (re captures a running total, e.g. "Implements 3"),
           what it picks from, one of: grp (a D.class_opts group from builder-ref class-options, text unpacked on first
             read) · names (a fixed list, typed with a search list) · opts ([[value, label]]: a drop-down) ·
             from (() => records [{ n, text? }], e.g. animal companions, firearms) · none of them: free text,
           field (store in this top-level character field instead of C.choices, e.g. 'channel', 'deity'; one pick),
           optional (not counted as a to-do), repl (the class feature an archetype may replace; the pick is hidden then),
           info(R, n, value) (HTML for the "What it does" column, e.g. channel dice), vp (a versatile performance pick),
           sheet: false (the sheet shows it elsewhere),
           comp ('companion' | 'mount', or (value) => one of them: this pick gives an animal companion that uses the class
             level as its effective druid level, so the Companion tab shows its stat block; companionLevel below) }.
   Picks are stored in C.choices[class][id][class level] (a second pick at the same level: "<level>_2"). */
const CHANNEL_OPTS = [['positive', 'Positive: heals the living, harms undead'], ['negative', 'Negative: harms the living, heals undead']];
const FIREARMS = () => D.equipment.filter(e => W_IS.firearm(e));
const COMPANIONS = () => D.companions || [];
// A paladin's divine bond: the two core bonds, then the other bonds in the reference files (Agathion, Angelic, Archon)
const PALADIN_BONDS = () => [
  { n: 'Weapon', text: 'As a standard action, call a celestial spirit into your weapon for 1 minute per paladin level: +1 enhancement at 5th level (+1 more every three levels after) to spend on enhancement or weapon special abilities. Once per day at 5th level, one more time per day every four levels after.' },
  { n: 'Mount', text: 'An unusually intelligent, strong and loyal steed (usually a heavy horse, or a pony for a Small paladin) that serves as an animal companion using your paladin level as your effective druid level. From 11th level it can be called as a celestial creature for 1 minute per level.' },
  ...(COPT.get('paladin-divine-bonds') || [])];
// The taboos of the spirit picked on the Medium's spirit row (its "Taboos: Choose one: a; b; c" sentence)
const MEDIUM_TABOOS = () => {
  const sp = (((C.choices || {}).Medium || {}).spirit || {})['1']; const rec = sp && (COPT.get('medium-spirits') || []).find(r => coptKey(r.n) === coptKey(sp));
  const m = rec && /Taboos?:\s*(?:Choose one:\s*)?([^\n]+)/i.exec(rec.text || ''); if (!m) return [];
  return m[1].split(/;\s*/).map(t => t.trim().replace(/\.$/, '')).filter(Boolean).map(t => ({ n: t.charAt(0).toUpperCase() + t.slice(1), text: t }));
};
const DEITY = req => ({ id: 'deity', at: 1, field: 'deity', label: req ? 'Deity' : 'Deity (optional)', optional: !req, sheet: false });
const VCHAN = at => ({ id: 'vchan', at, grp: 'cleric-variant-channeling', optional: true, repl: 'channel energy', label: 'Variant channeling (optional rule)',
  info: () => '<span class="pill p-house">ASK YOUR GM</span> Optional rule (Ultimate Magic): your channel adds a themed effect from your deity\'s portfolio, and heals or harms only half as much.' });
const CLASS_CHOICES = {
  'Alchemist': [{ id: 'disc', re: /^(grand )?discovery$/i, grp: 'alchemist-discoveries', label: 'Discovery' }],
  'Antipaladin': [DEITY(false), { id: 'cruelty', re: /^cruelty$/i, label: 'Cruelty' }, { id: 'boon', re: /^fiendish boon$/i, label: 'Fiendish boon', names: ['Fiendish servant', 'Weapon bond'] }],
  'Arcanist': [{ id: 'exploit', re: /^arcanist exploit$/i, grp: 'arcanist-exploits', label: 'Arcanist exploit' }],
  'Barbarian': [{ id: 'rage', re: /^rage power$/i, grp: 'barbarian-rage-powers', label: 'Rage power' }],
  'Barbarian (Unchained)': [{ id: 'rage', re: /^rage power$/i, grp: 'barbarian-unchained-rage-powers', label: 'Rage power' }],
  'Bloodrager': [{ id: 'bloodline', re: /^bloodline$/i, once: true, grp: 'bloodrager-bloodlines', label: 'Bloodline' }],
  'Cavalier': [{ id: 'order', re: /^order$/i, once: true, grp: 'cavalier-orders', label: 'Order' }, { id: 'mount', re: /^mount$/i, once: true, repl: 'mount', from: COMPANIONS, field: 'comp.kind', comp: 'mount', label: 'Mount (horse, pony, camel... as the class allows)' }],
  'Cleric': [VCHAN(1)],
  'Gunslinger': [{ id: 'gun', re: /^gunsmith$/i, once: true, repl: 'gunsmith', names: ['Blunderbuss', 'Musket', 'Pistol'], label: 'Starting firearm (gunsmith)' },
    { id: 'gt', re: /^gun training\b/i, repl: 'gun training', from: FIREARMS, label: 'Gun training: firearm type', info: () => 'Dex modifier on damage with this firearm type; misfire value rises by 2 instead of 4.' }],
  'Hunter': [{ id: 'comp', re: /^animal companion$/i, once: true, repl: 'animal companion', from: COMPANIONS, field: 'comp.kind', comp: 'companion', label: 'Animal companion' }],
  'Inquisitor': [DEITY(true), { id: 'domain', re: /^domain$/i, once: true, grp: 'inquisitor-inquisitions', label: 'Inquisition (or type a domain)' }],
  'Investigator': [{ id: 'talent', re: /^investigator talent$/i, grp: 'investigator-talents', label: 'Investigator talent' }],
  'Kineticist': [{ id: 'element', re: /^elemental focus$/i, once: true, grp: 'kineticist-elements', label: 'Elemental focus' },
    { id: 'infusion', re: /^infusion$/i, grp: 'kineticist-talents', label: 'Infusion' }, { id: 'utility', re: /^utility wild talent$/i, grp: 'kineticist-talents', label: 'Utility wild talent' },
    { id: 'expanded', re: /^expanded element$/i, grp: 'kineticist-elements', label: 'Expanded element' }],
  'Magus': [{ id: 'arcana', re: /^magus arcana$/i, grp: 'magus-arcana', label: 'Magus arcana' }],
  'Mesmerist': [{ id: 'trick', re: /^mesmerist trick$/i, grp: 'mesmerist-tricks', label: 'Mesmerist trick' }, { id: 'stare', re: /^bold stare$/i, grp: 'mesmerist-stares', label: 'Bold stare' }],
  'Monk (Unchained)': [{ id: 'ki', re: /^ki power$/i, grp: 'monk-unchained-ki-powers', label: 'Ki power' }, { id: 'style', re: /^style strike\b/i, grp: 'monk-unchained-style-strikes', label: 'Style strike' }],
  'Ninja': [{ id: 'trick', re: /^ninja trick$/i, grp: 'ninja-tricks', label: 'Ninja trick' }],
  'Occultist': [{ id: 'impl', re: /^implements (\d+)$/i, count: true, grp: 'occultist-implements', label: 'Implement school' },
    { id: 'focus', re: /^focus powers?$/i, repl: 'focus powers', label: 'Focus power (from your implement schools)' }],
  'Oracle': [{ id: 'mystery', re: /^mystery$/i, once: true, grp: 'oracle-mysteries', label: 'Mystery' }, { id: 'curse', re: /^oracle.s curse$/i, once: true, grp: 'oracle-curses', label: 'Curse' },
    { id: 'rev', re: /^revelation$/i, label: 'Revelation (from your mystery)' }],
  'Medium': [{ id: 'spirit', at: 1, grp: 'medium-spirits', optional: true, label: 'Spirit you usually channel (optional: you pick one each day)' },
    { id: 'taboo', at: 1, optional: true, from: MEDIUM_TABOOS, label: 'Taboo you accept (optional, from that spirit)',
      info: () => (C.choices?.Medium?.spirit?.['1'] ? '' : 'Pick the spirit first: its taboos are listed then.') }],
  'Paladin': [DEITY(false), { id: 'mercy', re: /^mercy$/i, grp: 'paladin-mercies', label: 'Mercy' }, { id: 'bond', re: /^divine bond$/i, once: true, from: PALADIN_BONDS, comp: v => /^mount$/i.test(v) && 'mount', label: 'Divine bond' }],
  'Psychic': [{ id: 'disc', re: /^psychic discipline$/i, once: true, grp: 'psychic-disciplines', label: 'Psychic discipline' }, { id: 'amp', re: /^phrenic amplification$/i, grp: 'psychic-phrenic-amplifications', label: 'Phrenic amplification' }],
  'Samurai': [{ id: 'order', re: /^order$/i, once: true, grp: 'cavalier-orders', label: 'Order' }, { id: 'mount', re: /^mount$/i, once: true, repl: 'mount', from: COMPANIONS, field: 'comp.kind', comp: 'mount', label: 'Mount (horse or pony, as the class allows)' }],
  'Shaman': [{ id: 'spirit', re: /^spirit$/i, once: true, grp: 'shaman-spirits', label: 'Spirit' }, { id: 'animal', re: /^spirit animal$/i, once: true, repl: 'spirit animal', grp: 'familiar-wizard-familiars', label: 'Spirit animal (familiar)' },
    { id: 'hex', re: /^hex$/i, grp: 'shaman-hexes', label: 'Hex' }],
  'Shifter': [{ id: 'aspect', re: /^(shifter|second|third|fourth) aspect$/i, grp: 'shifter-aspects', label: 'Aspect' }],
  'Skald': [{ id: 'rage', re: /^rage power$/i, grp: 'barbarian-rage-powers', label: 'Rage power' },
    { id: 'vp', re: /^versatile performance$/i, repl: 'versatile performance', vp: true, opts: Object.values(PERFORM_TYPES).map(p => [p, p]), label: 'Versatile performance',
      info: (R, n, v) => v ? `Uses your ${esc(v)} bonus for ${esc(vpSkills(v).join(', '))} when higher.` : '' }],
  'Slayer': [{ id: 'talent', re: /^slayer talent$/i, grp: 'slayer-talents', label: 'Slayer talent' }],
  'Spiritualist': [{ id: 'phantom', re: /^phantom$/i, once: true, grp: 'phantom-focus', label: 'Phantom emotional focus' }],
  'Summoner': [{ id: 'form', re: /^eidolon$/i, once: true, grp: 'eidolon-base-forms', label: 'Eidolon base form' }],
  'Summoner (Unchained)': [{ id: 'sub', re: /^eidolon$/i, once: true, grp: 'eidolon-unchained-subtypes', label: 'Eidolon subtype' }, { id: 'form', re: /^eidolon$/i, once: true, grp: 'eidolon-unchained-base-forms', label: 'Eidolon base form' }],
  'Vigilante': [{ id: 'spec', re: /^vigilante specialization$/i, once: true, names: ['Avenger', 'Stalker'], label: 'Specialization' },
    { id: 'social', re: /^social talent$/i, grp: 'vigilante-talents', label: 'Social talent' }, { id: 'vig', re: /^vigilante talent$/i, grp: 'vigilante-talents', label: 'Vigilante talent' }],
  'Warpriest': [{ id: 'channel', re: /^channel energy$/i, once: true, field: 'channel', repl: 'channel energy', opts: CHANNEL_OPTS, label: 'Channel energy',
      info: (R, n) => { const w = R.warpriest; return w && w.chan ? `${w.fdice}d6 in a 30-ft burst, Will DC ${w.dc} for half. Costs 2 fervor (${w.chan}/day). Good or good-deity warpriests channel positive, evil ones negative; neutral ones pick (and match cure or inflict casting).` : ''; } },
    VCHAN(4)],
  'Witch': [{ id: 'patron', at: 1, grp: 'witch-patrons', label: 'Patron' }, { id: 'familiar', re: /^witch.s familiar$/i, once: true, repl: "witch's familiar", grp: 'familiar-wizard-familiars', label: 'Familiar' },
    { id: 'hex', re: /^(hex|major hex|grand hex)$/i, grp: 'witch-hexes', label: 'Hex' }]
};
const COPT = (() => { const m = new Map(); for (const r of D.class_opts || []) { if (!m.has(r.grp)) m.set(r.grp, []); m.get(r.grp).push(r); } return m; })();
const coptKey = n => lc(n).replace(/\s*\((ex|su|sp)\)/g, '').trim();
// the records a spec picks from ([] for free text)
const choiceRecs = sp => sp.from ? sp.from() : sp.names ? sp.names.map(n => ({ n })) : sp.opts ? sp.opts.map(([n]) => ({ n })) : sp.grp ? (COPT.get(sp.grp) || []) : [];
const choiceRec = (sp, n) => n ? choiceRecs(sp).find(r => coptKey(r.n) === coptKey(n)) || null : null;
const hasList = sp => !!(sp.grp || sp.names || sp.from || sp.opts);
// every pick a class has up to class level n: [{ sp, cls, k (class level), key (storage key), path }]
function choiceSlots(cls, n) {
  const out = [];
  for (const sp of CLASS_CHOICES[cls] || []) {
    if (sp.repl && replacedBy(sp.repl)) continue;
    const add = (k, i) => { const key = i ? `${k}_${i + 1}` : String(k); out.push({ sp, cls, k, key, path: sp.field || `choices.${cls}.${sp.id}.${key}` }); };
    if (sp.at) { if (n >= sp.at) add(sp.at, 0); continue; }
    let prev = 0, done = false;
    for (let k = 1; k <= n && !done; k++) for (const f of String((progRow(cls, k) || [])[5] || '').split(/,\s*/)) {
      const m = sp.re.exec(f.trim()); if (!m) continue;
      const cnt = sp.count ? Math.max(0, +m[1] - prev) : 1; if (sp.count) prev = +m[1];
      for (let i = 0; i < cnt; i++) add(k, i);
      if (sp.once || sp.field) { done = true; break; }
    }
  }
  return out;
}
/* A build path names its one-time picks from a fixed list in its text ("Avenger specialization", "Order of the Lion"):
   fill those in when the path loads (fromBuildPath), so numbers that depend on them (avenger BAB) are right at once. */
function choicesFromPath(c, text) {
  for (const cls of new Set(c.classLevels)) for (const sp of CLASS_CHOICES[cls] || []) {
    if (!sp.once || !sp.names || sp.field) continue;
    const hit = sp.names.filter(n => new RegExp('\\b' + n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\b', 'i').test(text)); if (hit.length !== 1) continue;
    const slot = withChar(c, () => choiceSlots(cls, 20)).find(x => x.sp === sp);
    if (slot) { ((c.choices = c.choices || {})[cls] = c.choices[cls] || {}); (c.choices[cls][sp.id] = c.choices[cls][sp.id] || {})[slot.key] = hit[0]; }
  }
}
const choiceVal = s => s.sp.field ? (get(s.sp.field) || '') : ((((C.choices || {})[s.cls] || {})[s.sp.id]) || {})[s.key] || '';
// [label, name] of every pick made, for the sheet
function choicePicks() {
  const out = []; for (const [cls, n] of heldClasses()) for (const s of choiceSlots(cls, n)) { const v = choiceVal(s); if (v && s.sp.sheet !== false) out.push({ cls, k: s.k, label: s.sp.label.replace(/\s*\(.*\)$/, ''), n: s.sp.opts ? ((s.sp.opts.find(o => o[0] === v) || [v, v])[1].split(':')[0]) : v, rec: choiceRec(s.sp, v), grp: typeof s.sp.grp === 'string' ? s.sp.grp : '' }); }
  return out;
}
const choiceListId = sp => 'co-' + (sp.grp || sp.id + (sp.names || []).length);
function choiceCard(cls, n, R) {
  const slots = choiceSlots(cls, n); if (!slots.length) return '';
  const lists = new Map(slots.filter(s => hasList(s.sp) && !s.sp.opts).map(s => [choiceListId(s.sp), s.sp]));
  let h = `<div class="card"><h2>${esc(cls)}: class choices</h2><table><tr><th class="n">${esc(cls)} lvl</th><th>Choice</th><th>Pick</th><th>What it does</th></tr>`;
  for (const s of slots) {
    const v = choiceVal(s), rec = choiceRec(s.sp, v), lvl = charLevelOf(cls, s.k);
    const tooLow = rec && rec.min && rec.min > s.k;
    const pick = s.sp.opts ? sel(s.path, [["", "—"], ...s.sp.opts], "style=\"max-width:320px\"")
      : `<input ${hasList(s.sp) ? `list="${choiceListId(s.sp)}"` : ''} data-p="${esc(s.path)}" value="${esc(v)}" style="width:220px" placeholder="${esc(hasList(s.sp) ? s.sp.label.replace(/\s*\(.*\)$/, '') + '…' : 'Type its name')}">`;
    const what = s.sp.opts ? '' : rec ? `${rec.text ? (typeof s.sp.grp === 'string' ? `<a class="rl" data-copt="${esc(s.sp.grp + '|' + rec.n)}">${esc(rec.n)}</a>` : `<b>${esc(rec.n)}</b>`) + ': ' + esc(briefText(rec.text, 180)) : ''}${tooLow ? ` <span class="warn">needs ${esc(cls)} level ${rec.min}</span>` : ''}`
      : v && s.sp.grp ? '<span class="warn">not found in the reference files</span>' : '';
    const info = s.sp.info ? s.sp.info(R, n, v) : '';
    h += `<tr><td class="n">${s.k} <span class="small mut">(char ${lvl})</span></td><td class="small">${esc(s.sp.label)}</td><td>${pick}</td><td class="small">${[what, info].filter(Boolean).join(' ')}</td></tr>`;
  }
  for (const [id, sp] of lists) datalist(id, id + choiceRecs(sp).length, () => choiceRecs(sp).map(r => `<option value="${esc(r.n.replace(/\s*\((Ex|Su|Sp)\)/g, ''))}"${r.min ? ` label="from level ${r.min}"` : ''}></option>`).join(''));
  return h + `</table><p class="hint">Each row is a pick your ${esc(cls)} levels give, at the class level that grants it. Type to search; click a name to read the full rules. Rows marked optional can stay blank.</p></div>`;
}
function choiceTodo(cls, n) {
  const by = new Map(); for (const s of choiceSlots(cls, n)) { if (s.sp.optional) continue; const id = s.sp.id; if (!by.has(id)) by.set(id, { sp: s.sp, all: [], miss: [] }); const g = by.get(id); g.all.push(s); if (!choiceVal(s)) g.miss.push(s); }
  return [...by.values()].map(g => ({ tab: 'class', t: `${cls}: ${g.sp.label.replace(/\s*\(.*\)$/, '').toLowerCase()} (${g.all.length - g.miss.length} of ${g.all.length})`, done: !g.miss.length, focus: g.miss.length ? `[data-p="${CSS.escape(g.miss[0].path)}"]` : null }));
}
function choiceOpen(cls, n, O) {
  for (const s of choiceSlots(cls, n)) {
    const v = choiceVal(s); if (!v || !s.sp.grp) continue; const rec = choiceRec(s.sp, v);
    if (!rec) O.push({ id: 'copt:' + s.path, label: 'CHECK', title: `${cls} ${s.sp.label.toLowerCase()} not found: ${v}`, body: 'Not in the reference files. Check the spelling or record a ruling.' });
    else if (rec.min && rec.min > s.k) O.push({ id: 'coptmin:' + s.path, label: 'CHECK', bad: true, title: `${rec.n} needs ${cls} level ${rec.min}`, body: `Picked at ${cls} level ${s.k}. Move it to a later pick.` });
  }
}
/* Versatile performance: each chosen Perform skill stands in for its associated skills when its total is higher.
   Shared by the bard module (C.vp) and versatile performance picks here (skald). */
function vpApply(R, perf) {
  if (!perf || !R.skill[perf]) return;
  for (const s of vpSkills(perf)) { const cur = R.vpSub[s]; if (!cur || R.skill[perf].total > cur.v) R.vpSub[s] = { v: R.skill[perf].total, perf }; }
}
// 'companion' or 'mount' when the class's picks up to level n give an animal companion (Hunter, Cavalier/Samurai mount,
// a paladin's divine bond mount), else ''. Hunter, cavalier and paladin mounts use the class level as druid level.
function choiceComp(cls, n) {
  for (const s of choiceSlots(cls, n)) { const c = s.sp.comp; if (!c) continue; const k = typeof c === 'function' ? c(choiceVal(s)) : c; if (k) return k; }
  return '';
}
function choiceSkills(cls, n, R) { for (const s of choiceSlots(cls, n)) if (s.sp.vp) vpApply(R, choiceVal(s)); }
// the hooks hookAll adds for every class held (12-classes.js)
const CHOICE_HOOKS = {
  classCard: c => (R, n) => choiceCard(c, n, R) + evoCard(c, n), // evolutions: 67-eidolon.js
  todo: c => (R, n) => [...choiceTodo(c, n), ...evoTodo(c, n)],
  open: c => (R, O, n) => { choiceOpen(c, n, O); evoOpen(c, n, O); },
  afterSkills: c => (R, n) => choiceSkills(c, n, R),
  companionLevel: c => n => choiceComp(c, n) ? n : 0,
};
