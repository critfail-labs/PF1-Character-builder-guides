/* ---------- class choices for classes without a class module ----------
   A class's table names the levels where it picks something: "ninja trick", "rage power", "hex", "psychic discipline"...
   CLASS_CHOICES says, for each class, which table feature is a pick and which list it picks from (D.class_opts groups,
   from builder-ref class-options; text unpacked on first read). Every class the character holds gets one row per pick
   at the class level that grants it, so a multiclass character fills in each class's choices. genericRules
   (12-classes.js) adds the Class tab card, the to-do items and the checks from here.
   Spec: { id, re (matched against each feature in the table row), grp (list group, or array of names), label,
           once (only the first level that matches), at (a fixed class level, for picks the table doesn't name),
           count (re captures a running total, e.g. "Implements 3": picks = total − previous total) }.
   Picks are stored in C.choices[class][id][class level] (a second pick at the same level: "<level>_2"). */
const CLASS_CHOICES = {
  'Alchemist': [{ id: 'disc', re: /^(grand )?discovery$/i, grp: 'alchemist-discoveries', label: 'Discovery' }],
  'Antipaladin': [{ id: 'cruelty', re: /^cruelty$/i, label: 'Cruelty' }, { id: 'boon', re: /^fiendish boon$/i, label: 'Fiendish boon', grp: ['Fiendish servant', 'Weapon bond'] }],
  'Arcanist': [{ id: 'exploit', re: /^arcanist exploit$/i, grp: 'arcanist-exploits', label: 'Arcanist exploit' }],
  'Barbarian': [{ id: 'rage', re: /^rage power$/i, grp: 'barbarian-rage-powers', label: 'Rage power' }],
  'Barbarian (Unchained)': [{ id: 'rage', re: /^rage power$/i, grp: 'barbarian-unchained-rage-powers', label: 'Rage power' }],
  'Bloodrager': [{ id: 'bloodline', re: /^bloodline$/i, once: true, grp: 'bloodrager-bloodlines', label: 'Bloodline' }],
  'Cavalier': [{ id: 'order', re: /^order$/i, once: true, grp: 'cavalier-orders', label: 'Order' }],
  'Samurai': [{ id: 'order', re: /^order$/i, once: true, grp: 'cavalier-orders', label: 'Order' }],
  'Inquisitor': [{ id: 'domain', re: /^domain$/i, once: true, grp: 'inquisitor-inquisitions', label: 'Inquisition (or type a domain)' }],
  'Investigator': [{ id: 'talent', re: /^investigator talent$/i, grp: 'investigator-talents', label: 'Investigator talent' }],
  'Kineticist': [{ id: 'element', re: /^elemental focus$/i, once: true, grp: 'kineticist-elements', label: 'Elemental focus' },
    { id: 'infusion', re: /^infusion$/i, grp: 'kineticist-talents', label: 'Infusion' }, { id: 'utility', re: /^utility wild talent$/i, grp: 'kineticist-talents', label: 'Utility wild talent' },
    { id: 'expanded', re: /^expanded element$/i, grp: 'kineticist-elements', label: 'Expanded element' }],
  'Magus': [{ id: 'arcana', re: /^magus arcana$/i, grp: 'magus-arcana', label: 'Magus arcana' }],
  'Mesmerist': [{ id: 'trick', re: /^mesmerist trick$/i, grp: 'mesmerist-tricks', label: 'Mesmerist trick' }, { id: 'stare', re: /^bold stare$/i, grp: 'mesmerist-stares', label: 'Bold stare' }],
  'Monk (Unchained)': [{ id: 'ki', re: /^ki power$/i, grp: 'monk-unchained-ki-powers', label: 'Ki power' }, { id: 'style', re: /^style strike\b/i, grp: 'monk-unchained-style-strikes', label: 'Style strike' }],
  'Ninja': [{ id: 'trick', re: /^ninja trick$/i, grp: 'ninja-tricks', label: 'Ninja trick' }],
  'Occultist': [{ id: 'impl', re: /^implements (\d+)$/i, count: true, grp: 'occultist-implements', label: 'Implement school' }],
  'Oracle': [{ id: 'mystery', re: /^mystery$/i, once: true, grp: 'oracle-mysteries', label: 'Mystery' }, { id: 'curse', re: /^oracle.s curse$/i, once: true, grp: 'oracle-curses', label: 'Curse' },
    { id: 'rev', re: /^revelation$/i, label: 'Revelation (from your mystery)' }],
  'Paladin': [{ id: 'mercy', re: /^mercy$/i, grp: 'paladin-mercies', label: 'Mercy' }, { id: 'bond', re: /^divine bond$/i, once: true, grp: 'paladin-divine-bonds', label: 'Divine bond' }],
  'Psychic': [{ id: 'disc', re: /^psychic discipline$/i, once: true, grp: 'psychic-disciplines', label: 'Psychic discipline' }, { id: 'amp', re: /^phrenic amplification$/i, grp: 'psychic-phrenic-amplifications', label: 'Phrenic amplification' }],
  'Shaman': [{ id: 'spirit', re: /^spirit$/i, once: true, grp: 'shaman-spirits', label: 'Spirit' }, { id: 'hex', re: /^hex$/i, grp: 'shaman-hexes', label: 'Hex' }],
  'Shifter': [{ id: 'aspect', re: /^(shifter|second|third|fourth) aspect$/i, grp: 'shifter-aspects', label: 'Aspect' }],
  'Skald': [{ id: 'rage', re: /^rage power$/i, grp: 'barbarian-rage-powers', label: 'Rage power' }],
  'Slayer': [{ id: 'talent', re: /^slayer talent$/i, grp: 'slayer-talents', label: 'Slayer talent' }],
  'Spiritualist': [{ id: 'phantom', re: /^phantom$/i, once: true, grp: 'phantom-focus', label: 'Phantom emotional focus' }],
  'Summoner': [{ id: 'form', re: /^eidolon$/i, once: true, grp: 'eidolon-base-forms', label: 'Eidolon base form' }],
  'Summoner (Unchained)': [{ id: 'sub', re: /^eidolon$/i, once: true, grp: 'eidolon-unchained-subtypes', label: 'Eidolon subtype' }],
  'Vigilante': [{ id: 'spec', re: /^vigilante specialization$/i, once: true, grp: ['Avenger', 'Stalker'], label: 'Specialization' },
    { id: 'social', re: /^social talent$/i, grp: 'vigilante-talents', label: 'Social talent' }, { id: 'vig', re: /^vigilante talent$/i, grp: 'vigilante-talents', label: 'Vigilante talent' }],
  'Witch': [{ id: 'patron', at: 1, grp: 'witch-patrons', label: 'Patron' }, { id: 'hex', re: /^(hex|major hex|grand hex)$/i, grp: 'witch-hexes', label: 'Hex' }]
};
const COPT = (() => { const m = new Map(); for (const r of D.class_opts || []) { if (!m.has(r.grp)) m.set(r.grp, []); m.get(r.grp).push(r); } return m; })();
const coptKey = n => lc(n).replace(/\s*\((ex|su|sp)\)/g, '').trim();
// the records a spec picks from ([] for free text; a fixed name list becomes records without text)
const choiceRecs = sp => !sp.grp ? [] : Array.isArray(sp.grp) ? sp.grp.map(n => ({ n })) : (COPT.get(sp.grp) || []);
const choiceRec = (sp, n) => n ? choiceRecs(sp).find(r => coptKey(r.n) === coptKey(n)) || null : null;
// every pick a class has up to class level n: [{ sp, k (class level), key (storage key), path }]
function choiceSlots(cls, n) {
  const out = [];
  for (const sp of CLASS_CHOICES[cls] || []) {
    const add = (k, i) => { const key = i ? `${k}_${i + 1}` : String(k); out.push({ sp, k, key, path: `choices.${cls}.${sp.id}.${key}` }); };
    if (sp.at) { if (n >= sp.at) add(sp.at, 0); continue; }
    let prev = 0, done = false;
    for (let k = 1; k <= n && !done; k++) for (const f of String((progRow(cls, k) || [])[5] || '').split(/,\s*/)) {
      const m = sp.re.exec(f.trim()); if (!m) continue;
      const cnt = sp.count ? Math.max(0, +m[1] - prev) : 1; if (sp.count) prev = +m[1];
      for (let i = 0; i < cnt; i++) add(k, i);
      if (sp.once) { done = true; break; }
    }
  }
  return out;
}
const choiceVal = s => ((((C.choices || {})[s.path.split('.')[1]] || {})[s.sp.id]) || {})[s.key] || '';
// [label, name] of every pick made, for the sheet
function choicePicks() {
  const out = []; for (const [cls, n] of heldClasses()) for (const s of choiceSlots(cls, n)) { const v = choiceVal(s); if (v) out.push({ cls, k: s.k, label: s.sp.label.replace(/\s*\(.*\)$/, ''), n: v, rec: choiceRec(s.sp, v), grp: typeof s.sp.grp === 'string' ? s.sp.grp : '' }); }
  return out;
}
const choiceListId = sp => 'co-' + (Array.isArray(sp.grp) ? sp.id + sp.grp.length : sp.grp || 'free');
function choiceCard(cls, n) {
  const slots = choiceSlots(cls, n); if (!slots.length) return '';
  const lists = new Map(slots.filter(s => s.sp.grp).map(s => [choiceListId(s.sp), s.sp]));
  let h = `<div class="card"><h2>${esc(cls)}: class choices</h2><table><tr><th class="n">${esc(cls)} lvl</th><th>Choice</th><th>Pick</th><th>What it does</th></tr>`;
  for (const s of slots) {
    const v = choiceVal(s), rec = choiceRec(s.sp, v), lvl = charLevelOf(cls, s.k);
    const tooLow = rec && rec.min && rec.min > s.k;
    h += `<tr><td class="n">${s.k} <span class="small mut">(char ${lvl})</span></td><td class="small">${esc(s.sp.label)}</td><td><input ${s.sp.grp ? `list="${choiceListId(s.sp)}"` : ''} data-p="${esc(s.path)}" value="${esc(v)}" style="width:220px" placeholder="${esc(s.sp.grp ? s.sp.label + '…' : 'Type its name')}"></td>
      <td class="small">${rec ? `${rec.text ? `<a class="rl" data-copt="${esc((Array.isArray(s.sp.grp) ? '' : s.sp.grp) + '|' + rec.n)}">${esc(rec.n)}</a>: ${esc(briefText(rec.text, 180))}` : esc(rec.n)}${tooLow ? ` <span class="warn">needs ${esc(cls)} level ${rec.min}</span>` : ''}` : v && s.sp.grp && !Array.isArray(s.sp.grp) ? '<span class="warn">not found in the reference files</span>' : ''}</td></tr>`;
  }
  for (const [id, sp] of lists) datalist(id, id + choiceRecs(sp).length, () => choiceRecs(sp).map(r => `<option value="${esc(r.n.replace(/\s*\((Ex|Su|Sp)\)/g, ''))}"${r.min ? ` label="from level ${r.min}"` : ''}></option>`).join(''));
  return h + `</table><p class="hint">Each row is a pick your ${esc(cls)} levels give, at the class level that grants it. Type to search; click a name to read the full rules.</p></div>`;
}
function choiceTodo(cls, n) {
  const by = new Map(); for (const s of choiceSlots(cls, n)) { const id = s.sp.id; if (!by.has(id)) by.set(id, { sp: s.sp, all: [], miss: [] }); const g = by.get(id); g.all.push(s); if (!choiceVal(s)) g.miss.push(s); }
  return [...by.values()].map(g => ({ tab: 'class', t: `${cls}: ${g.sp.label.replace(/\s*\(.*\)$/, '').toLowerCase()} (${g.all.length - g.miss.length} of ${g.all.length})`, done: !g.miss.length, focus: g.miss.length ? `[data-p="${CSS.escape(g.miss[0].path)}"]` : null }));
}
function choiceOpen(cls, n, O) {
  for (const s of choiceSlots(cls, n)) {
    const v = choiceVal(s); if (!v || !s.sp.grp || Array.isArray(s.sp.grp)) continue; const rec = choiceRec(s.sp, v);
    if (!rec) O.push({ id: 'copt:' + s.path, label: 'CHECK', title: `${cls} ${s.sp.label.toLowerCase()} not found: ${v}`, body: 'Not in the reference files. Check the spelling or record a ruling.' });
    else if (rec.min && rec.min > s.k) O.push({ id: 'coptmin:' + s.path, label: 'CHECK', bad: true, title: `${rec.n} needs ${cls} level ${rec.min}`, body: `Picked at ${cls} level ${s.k}. Move it to a later pick.` });
  }
}
