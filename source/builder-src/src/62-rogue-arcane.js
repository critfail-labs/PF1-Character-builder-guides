/* ---------- rogue (Core and Unchained), wizard, arcane trickster ----------
   Same hook contract as 60-class-rules.js. Hooks get the class's own level (n), not the character level.
   Choices live on the character: C.talents[rogue level], C.finesse[rogue level] (Unchained 3/11/19),
   C.edge[rogue level] (Unchained 5/10/15/20), C.school, C.opp. */
const tkey = n => lc(String(n || '').replace(/\s*\((Ex|Su|Sp|Unchained)\)/g, '').replace(/\s*\(.*\)$/, ''));
function talentRec(n, cls) {
  const lists = cls === 'Rogue (Unchained)' ? ['talent:Rogue (Unchained)', 'talent:Rogue'] : ['talent:Rogue', 'talent:Rogue (Unchained)'];
  for (const l of lists) { const r = (D.options[l] || []).find(x => tkey(x.n) === tkey(n)); if (r) return r; }
  return null;
}
const TALENT_FEAT = /^(combat trick|feat|weapon training|finesse rogue|surprise attack \(feat\))$/; // talents that give a feat

function rogueRules(cls) {
  const unchained = cls === 'Rogue (Unchained)';
  return {
    key: 'Dex',
    effects(n) { return replacedBy('trapfinding') ? [] : [{ t: 'skill:Disable Device', type: 'untyped', v: Math.max(1, Math.floor(n / 2)), src: 'Trapfinding (half rogue level)' }]; },
    calc(R, M, n) {
      const sense = lastNum(cls, n, unchained ? /danger sense \+(\d+)/i : /trap sense \+(\d+)/i);
      R.rogue = { n, sense, senseName: unchained ? 'Danger sense' : 'Trap sense', trap: Math.max(1, Math.floor(n / 2)) };
    },
    featSlots(n) {
      const out = [];
      if (unchained && !replacedBy('finesse training')) out.push({ key: 'ft1', lvl: charLevelOf(cls, 1), why: 'Finesse training (Unchained rogue 1)', fixed: 'Weapon Finesse' });
      for (const k of levelsWith(cls, n, /rogue talent/i)) { const t = (C.talents || {})[k]; if (t && TALENT_FEAT.test(tkey(t))) out.push({ key: 't' + k, lvl: charLevelOf(cls, k), why: `Rogue talent: ${t}`, fixed: tkey(t) === 'finesse rogue' ? 'Weapon Finesse' : undefined }); }
      return out;
    },
    dexDamage(base, n) { if (!unchained || n < 3) return false; return [3, 11, 19].filter(k => k <= n).some(k => (C.finesse || {})[k] && lc(C.finesse[k]).replace(/s$/, '') === lc(base).replace(/s$/, '')); },
    classCard(R, n) {
      const tl = levelsWith(cls, n, /rogue talent/i);
      const opts = (D.options['talent:' + cls] || []).map(x => { const rt = rating('talent', x.n.replace(/\s*\((Ex|Su|Sp|Unchained)\)/g, '')); return `<option value="${esc(x.n.replace(/\s*\((Ex|Su|Sp)\)/g, '').replace(/ \(Unchained\)$/, ''))}" label="${rt ? '★' + rt.rating : ''}"></option>`; }).join('');
      let h = `<div class="card"><h2>${esc(cls)}: talents and choices</h2><table><tr><th class="n">Rogue lvl</th><th>Choice</th><th>What it does</th></tr>`;
      for (const k of tl) {
        const t = (C.talents || {})[k] || ''; const rec = t ? talentRec(t, cls) : null; const rt = t ? rating('talent', tkey(t).replace(/\b\w/g, c => c.toUpperCase())) || rating('talent', t) : null;
        h += `<tr><td class="n">${k}${k >= 10 ? ' <span class="small mut">adv.</span>' : ''}</td><td>${sq(rt)}<input list="talentList" data-p="talents.${k}" value="${esc(t)}" style="width:230px" placeholder="Rogue talent…"></td><td class="small">${rec ? esc(briefText(rec.text, 200)) : t ? '<span class="warn">not found in the reference files</span>' : ''}${t && TALENT_FEAT.test(tkey(t)) ? ' <span class="ok">Adds a feat slot (Feats tab).</span>' : ''}</td></tr>`;
      }
      if (unchained) {
        for (const k of [3, 11, 19].filter(k => k <= n)) h += `<tr><td class="n">${k}</td><td>Finesse training: ${inp('finesse.' + k, 'text', 'list="weaponList" style="width:160px" placeholder="weapon"')}</td><td class="small">Dex to damage with this weapon (applied on the Attacks table). Off hand: half Dex (FAQ).</td></tr>`;
        for (const k of [5, 10, 15, 20].filter(k => k <= n)) { const e = (C.edge || {})[k]; const rec = e ? D.options.edge.find(x => x.n === e) : null; h += `<tr><td class="n">${k}</td><td>Rogue's edge: ${sel('edge.' + k, [['', '—'], ...D.options.edge.map(x => [x.n, x.n + ((rating('edge', x.n) || {}).rating ? ' ★' + rating('edge', x.n).rating : '')])])}</td><td class="small">${rec ? esc(skillUnlockAt(rec.text, ranksIn(e))) : 'Skill unlock for a skill you have ranks in.'}</td></tr>`; }
      }
      h += `</table>${datalist('talentList', opts, () => opts)}${weaponDatalist()}
        <p class="hint">Talents at 10th level and later can be advanced talents. Talents that grant a feat (Combat Trick, Feat, Weapon Training) add a slot on the Feats tab.</p></div>`;
      return h;
    },
    sheetBoxes(R, n) { return statBox('', 'Trapfinding', '+' + R.rogue.trap, null, 'Disable Device (in skills); Perception to find traps') + (R.rogue.sense ? statBox('', R.rogue.senseName, '+' + R.rogue.sense, null, 'Reflex and Perception vs traps') : ''); },
    sheetNotes(R, n) {
      const f = featuresUpTo().filter(x => x.cls === cls).map(x => x.text).join(', ');
      const have = ['Evasion', 'Uncanny dodge', 'Improved uncanny dodge', 'Debilitating injury'].filter(x => new RegExp(x, 'i').test(f) && !replacedBy(x));
      const tal = Object.entries(C.talents || {}).filter(([k, v]) => v && +k <= n).map(([, v]) => v);
      return `<p class="small">${esc(cls)}: ${have.map(esc).join(', ')}${tal.length ? '. Talents: ' + tal.map(esc).join(', ') : ''}. Flat-footed AC above doesn't apply uncanny dodge.</p>`;
    },
    open(R, O, n) {
      for (const [k, t] of Object.entries(C.talents || {})) if (t && +k <= n && !talentRec(t, cls)) O.push({ id: 'talent:' + t, label: 'CHECK', title: `Rogue talent not found: ${t}`, body: 'Not in the reference files. Check the name or record a ruling.' });
    },
    chartCol: { title: 'Sneak', cell: l => { const s = sneakDice(l, []).total; return s ? s + 'd6' : ''; } },
  };
}
// The part of a skill unlock that applies at the ranks you have.
function skillUnlockAt(text, ranks) { const parts = String(text).split(/\n\n(?=\d+ Ranks:)/); return parts.filter(p => { const m = /^(\d+) Ranks:/.exec(p); return m && +m[1] <= Math.max(ranks, 5); }).map(p => p.trim()).join(' ') || briefText(text, 200); }
CLASS_RULES['Rogue (Unchained)'] = rogueRules('Rogue (Unchained)');
CLASS_RULES.Rogue = rogueRules('Rogue');

CLASS_RULES.Wizard = {
  key: 'Int',
  // school powers with a plain number, read from the school text
  effects(n) { const sc = (D.options.school || []).find(x => x.n === C.school); return sc && /bonus on initiative checks equal to 1\/2 your wizard level \(minimum \+1\)/.test(sc.text) ? [{ t: 'init', type: 'untyped', v: Math.max(1, Math.floor(n / 2)), src: C.school.replace(/ School$/, '') + ': forewarned' }] : []; },
  featSlots(n) {
    const out = [{ key: 'wz1', lvl: charLevelOf('Wizard', 1), why: 'Wizard: Scribe Scroll', fixed: 'Scribe Scroll' }];
    for (const k of [5, 10, 15, 20]) if (k <= n) out.push({ key: 'wz' + k, lvl: charLevelOf('Wizard', k), why: `Wizard ${k} bonus feat (metamagic, item creation or Spell Mastery)` });
    return out;
  },
  fromPath(bp, c, part) {
    const t = part('school'); const sc = namesIn(choiceText(t).text, (D.options.school || []).map(x => x.n))[0]; if (sc) c.school = sc;
    const op = /oppose (\w+)(?: and (\w+))?/i.exec(t); if (op) c.opp = [op[1], op[2] || ''].map(x => SCHOOLS.find(s => lc(s) === lc(x)) || '');
    const b = part('^bond'); if (b) c.arcaneBond = b.split(/[.;(]/)[0].trim().slice(0, 60);
  },
  calc(R) { const sc = C.school; if (sc && !/universalist/i.test(sc)) { R.domainSlots = true; R.slotLabel = 'school'; } },
  classCard(R, n) {
    const sc = (D.options.school || []).find(x => x.n === C.school);
    return `<div class="card"><h2>Wizard: school and bond</h2><div class="row"><label>Arcane school ${sel('school', [['', '—'], ...(D.options.school || []).map(x => [x.n, x.n])])}</label>
      ${C.school && !/universalist/i.test(C.school) ? `<label>Opposition ${sel('opp.0', [['', '—'], ...SCHOOLS])}</label><label>${sel('opp.1', [['', '—'], ...SCHOOLS])}</label>` : ''}<label>Arcane bond ${inp('arcaneBond', 'text', 'list="bondList" style="width:200px" placeholder="familiar or bonded item"')}</label></div>${bondDatalist()}
      ${sc ? `<details class="small"><summary>${esc(sc.n)} rule text</summary><p style="white-space:pre-wrap">${esc(briefText(sc.text, 1600))}</p></details>` : ''}
      <p class="hint">A specialist gets one extra spell slot per spell level for a spell of the school. Preparing a spell from an opposition school uses two slots.</p></div>`;
  },
  spellsNote(R) { return C.school && !/universalist/i.test(C.school) ? `<p class="small">${esc(C.school)}: one extra slot per spell level for a ${esc(C.school.replace(/ School$/, '').toLowerCase())} spell (counted as "+1" above).${(C.opp || []).filter(Boolean).length ? ' Opposition: ' + C.opp.filter(Boolean).map(esc).join(', ') + ' (two slots each).' : ''}</p>` : ''; },
  open(R, O) { if (C.school && !/universalist/i.test(C.school) && (C.opp || []).filter(Boolean).length < 2) O.push({ id: 'opp', label: 'CHECK', title: 'Opposition schools', body: 'A specialist wizard picks two opposition schools (one for an elemental school). Set them in the Wizard card on the Class tab.' }); },
};
// arcane bond suggestions: the bonded objects, then every familiar (builder-ref familiar list)
const bondDatalist = () => { datalist('bondList', 'bond' + (COPT.get('familiar-wizard-familiars') || []).length, () => ['Bonded object: amulet', 'Bonded object: ring', 'Bonded object: staff', 'Bonded object: wand', 'Bonded object: weapon', ...(COPT.get('familiar-wizard-familiars') || []).map(r => 'Familiar: ' + r.n)].map(n => `<option value="${esc(n)}"></option>`).join('')); return ''; };
const SCHOOLS = ['Abjuration', 'Conjuration', 'Divination', 'Enchantment', 'Evocation', 'Illusion', 'Necromancy', 'Transmutation'];

CLASS_RULES['Arcane Trickster'] = {
  calc(R, M, n) { R.at = { tricky: lastNum('Arcane Trickster', n, /tricky spells (\d+)\/day/i), impromptu: lastNum('Arcane Trickster', n, /impromptu sneak attack (\d+)\/day/i) }; },
  sheetBoxes(R) { return (R.at.impromptu ? statBox('', 'Impromptu sneak attack', R.at.impromptu + '/day', null) : '') + (R.at.tricky ? statBox('', 'Tricky spells', R.at.tricky + '/day', null) : ''); },
  trackers(R, box) { return (R.at.impromptu ? `<p class="small"><b>Impromptu sneak attack</b> ${box('isa', R.at.impromptu)}</p>` : '') + (R.at.tricky ? `<p class="small"><b>Tricky spells</b> ${box('tricky', R.at.tricky)}</p>` : ''); },
};

/* Guided steps (src/68-steps.js) */
for (const cls of ['Rogue', 'Rogue (Unchained)']) CLASS_RULES[cls].todo = function (R, n) {
  const out = []; const tl = levelsWith(cls, n, /rogue talent/i); const miss = tl.filter(k => !(C.talents || {})[k]);
  if (tl.length) out.push({ tab: 'class', t: `Rogue talents (${tl.length - miss.length} of ${tl.length})`, done: !miss.length, focus: `[data-p="talents.${miss[0]}"]` });
  if (cls === 'Rogue (Unchained)') {
    const fl = [3, 11, 19].filter(k => k <= n), fm = fl.filter(k => !(C.finesse || {})[k]); if (fl.length) out.push({ tab: 'class', t: `Finesse training weapons (${fl.length - fm.length} of ${fl.length})`, done: !fm.length, focus: `[data-p="finesse.${fm[0]}"]` });
    const el = [5, 10, 15, 20].filter(k => k <= n), em = el.filter(k => !(C.edge || {})[k]); if (el.length) out.push({ tab: 'class', t: `Rogue's edge skills (${el.length - em.length} of ${el.length})`, done: !em.length, focus: `[data-p="edge.${em[0]}"]` });
  }
  return out;
};
CLASS_RULES.Wizard.todo = function () {
  const spec = C.school && !/universalist/i.test(C.school);
  return [{ tab: 'class', t: 'Choose an arcane school', done: !!C.school, focus: '[data-p="school"]' },
    ...(spec ? [{ tab: 'class', t: 'Choose two opposition schools', done: (C.opp || []).filter(Boolean).length >= 2, focus: '[data-p="opp.0"]' }] : []),
    { tab: 'class', t: 'Choose an arcane bond (familiar or bonded item)', done: !!C.arcaneBond, focus: '[data-p="arcaneBond"]' }];
};
