/* ---------- rogue (Core and Unchained), wizard, arcane trickster ----------
   Same hook contract as 60-class-rules.js. Hooks get the class's own level (n), not the character level.
   Choices live on the character: C.talents[rogue level], C.finesse[rogue level] (Unchained 3/11/19),
   C.edge[rogue level] (Unchained 5/10/15/20), C.school, C.opp. */
const TKEYS = new Map(); // worked out once per name
const tkey = n => { let k = TKEYS.get(n); if (k == null) TKEYS.set(n, k = lc(String(n || '').replace(/\s*\((Ex|Su|Sp|Unchained)\)/g, '').replace(/\s*\(.*\)$/, ''))); return k; };
/* The unchained rogue's list has talents that build on these two (Unlock Ki, Ninja Trick) without repeating them. */
{ const list = D.options['talent:Rogue (Unchained)']; for (const r of D.options['talent:Rogue']) if (/^(ki pool|master tricks)$/.test(tkey(r.n)) && !list.some(x => tkey(x.n) === tkey(r.n))) list.push(r); }
function talentRec(n, cls) {
  const lists = cls === 'Rogue (Unchained)' ? ['talent:Rogue (Unchained)', 'talent:Rogue'] : ['talent:Rogue', 'talent:Rogue (Unchained)'];
  const own = rogueArchTalents().find(x => tkey(x.n) === tkey(n)); if (own) return own; // 66-options-archetype2.js: an archetype's version of a talent goes first
  for (const l of lists) { const r = (D.options[l] || []).find(x => tkey(x.n) === tkey(n)); if (r) return r; }
  return null;
}

/** The rogue talents picked at each level, and one for each Extra Rogue Talent: { k: rogue level, key in C.talents, feat }. */
const rogueTalentSlots = (cls, n) => { const by = levelsWith(cls, n, /rogue talent/i).map(k => ({ k, key: String(k) })); if (!by.length) return by;
  return [...by, ...featsStored('Extra Rogue Talent').map((f, i) => { const k = Math.max(by[0].k, levelsIn(cls, f.lvl)); return { k, key: `${k}_x${i + 1}`, feat: 'Extra Rogue Talent' }; }).filter(s => s.k <= n)]; };

function rogueRules(cls) {
  const unchained = cls === 'Rogue (Unchained)';
  return {
    key: 'Dex',
    effects(n) { return replacedBy('trapfinding') ? [] : [{ t: 'skill:Disable Device', type: 'untyped', v: Math.max(1, Math.floor(n / 2)), src: 'Trapfinding (half rogue level)', feat: 'trapfinding' }]; },
    calc(R, M, n) {
      const sense = stepHeld(cls, unchained ? 'danger sense' : 'trap sense')(n);
      R.rogue = { n, sense, senseName: unchained ? 'Danger sense' : 'Trap sense', trap: Math.max(1, Math.floor(n / 2)) };
    },
    featSlots(n) {
      const out = [];
      if (unchained && !replacedBy('finesse training')) out.push({ key: 'ft1', lvl: charLevelOf(cls, 1), why: 'Finesse training (Unchained rogue 1)', fixed: eitrOn() ? 'Deft Maneuvers' : 'Weapon Finesse' }); // Elephant in the Room: Weapon Finesse is free, the class gives Deft Maneuvers
      for (const { k, key } of rogueTalentSlots(cls, n)) { const t = (C.talents || {})[key], f = t && (TALENT_FEATS[tkey(t)] || rogueArchFeat(t)); if (!t || (!f && tkey(t) !== 'feat')) continue; // 38-class-fx.js
        out.push({ key: 't' + key, lvl: charLevelOf(cls, k), why: `Rogue talent: ${t}`, fixed: typeof f === 'string' ? f : undefined, allow: typeof f === 'function' ? f() : undefined }); }
      return out;
    },
    classSkills(n) { return talentsHeld(n).flatMap(t => TALENT_SKILLS[t] || []); },
    dexDamage(base, n) { if (!unchained || n < 3) return false; return [3, 11, 19].filter(k => k <= n).some(k => (C.finesse || {})[k] && choiceCovers(C.finesse[k], base)); },
    classCard(R, n) {
      const tl = rogueTalentSlots(cls, n);
      const opts = [...(D.options['talent:' + cls] || []), ...rogueArchTalents()].map(x => { const rt = rating('talent', x.n.replace(/\s*\((Ex|Su|Sp|Unchained)\)/g, '')); return `<option value="${esc(x.n.replace(/\s*\((Ex|Su|Sp)\)/g, '').replace(/ \(Unchained\)$/, ''))}" label="${rt ? '★' + rt.rating : ''}"></option>`; }).join('');
      let h = `<div class="card"><h2>${esc(cls)}: talents and choices</h2><table class="picks"><tr><th class="n">Rogue lvl</th><th>Choice</th><th>What it does</th></tr>`;
      for (const { k, key, feat } of tl) {
        const t = (C.talents || {})[key] || ''; const rec = t ? talentRec(t, cls) : null; const rt = t ? rating('talent', tkey(t).replace(/\b\w/g, c => c.toUpperCase())) || rating('talent', t) : null;
        h += `<tr><td class="n">${k}${k >= 10 ? ' <span class="small mut">adv.</span>' : ''}${feat ? ` <span class="small mut">(${esc(feat)})</span>` : ''}</td><td>${sq(rt)}<input list="talentList" data-p="talents.${key}" value="${esc(t)}" style="width:230px" placeholder="Rogue talent…"></td><td class="small">${rec ? abilityFold(rec.n, rec.text, '', rec) : t ? '<span class="warn">not found in the reference files</span>' : ''}${t && (TALENT_FEATS[tkey(t)] || tkey(t) === 'feat') ? ' <span class="ok">Adds a feat slot (Feats tab).</span>' : ''}</td></tr>`;
      }
      if (unchained) {
        for (const k of [3, 11, 19].filter(k => k <= n)) h += `<tr><td class="n">${k}</td><td>Finesse training: ${inp('finesse.' + k, 'text', 'list="weaponList" style="width:160px" placeholder="weapon"')}</td><td class="small">Dex to damage with this weapon (applied on the Attacks table). Off hand: half Dex (FAQ).</td></tr>`;
        for (const k of [5, 10, 15, 20].filter(k => k <= n)) { const e = (C.edge || {})[k]; const rec = e ? D.options.edge.find(x => x.n === e) : null; h += `<tr><td class="n">${k}</td><td>Rogue's edge: ${sel('edge.' + k, [['', '—'], ...D.options.edge.map(x => [x.n, x.n + ((rating('edge', x.n) || {}).rating ? ' ★' + rating('edge', x.n).rating : '')])])}</td><td class="small">${rec ? abilityFold(e + ' unlock', skillUnlockAt(rec.text, ranksIn(e))) : 'Skill unlock for a skill you have ranks in.'}</td></tr>`; }
      }
      h += `</table>${datalist('talentList', opts, () => opts)}${weaponDatalist()}
        <p class="hint">Talents at 10th level and later can be advanced talents. Talents that grant a feat (Combat Trick, Feat, Weapon Training) add a slot on the Feats tab.</p></div>`;
      return h;
    },
    sheetBoxes(R, n) { return statBox('', 'Trapfinding', '+' + R.rogue.trap, null, 'Disable Device (in skills); Perception to find traps') + (R.rogue.sense ? statBox('', R.rogue.senseName, '+' + R.rogue.sense, null, 'Reflex and Perception vs traps') : ''); },
    sheetNotes(R, n) {
      const f = featuresUpTo().filter(x => x.cls === cls).map(x => x.text).join(', ');
      const have = ['Evasion', 'Uncanny dodge', 'Improved uncanny dodge', 'Debilitating injury'].filter(x => new RegExp(x, 'i').test(f) && !replacedBy(x));
      const tal = Object.entries(C.talents || {}).filter(([k, v]) => v && parseInt(k, 10) <= n).map(([, v]) => v);
      return `<p class="small">${esc(cls)}: ${have.map(esc).join(', ')}${tal.length ? '. Talents: ' + tal.map(esc).join(', ') : ''}. Flat-footed AC above doesn't apply uncanny dodge.</p>`;
    },
    open(R, O, n) {
      for (const [k, t] of Object.entries(C.talents || {})) if (t && parseInt(k, 10) <= n && !talentRec(t, cls)) O.push({ id: 'talent:' + t, label: 'CHECK', title: `Rogue talent not found: ${t}`, body: 'Not in the reference files. Check the name or record a ruling.' });
    },
    chartCol: { title: 'Sneak', cell: l => { const s = sneakDice(l, []).total; return s ? s + 'd6' : ''; } },
  };
}
// The part of a skill unlock that applies at the ranks you have.
function skillUnlockAt(text, ranks) { const parts = String(text).split(/\n\n(?=\d+ Ranks:)/); return parts.filter(p => { const m = /^(\d+) Ranks:/.exec(p); return m && +m[1] <= Math.max(ranks, 5); }).map(p => p.trim()).join(' ') || ruleBody(text); }
CLASS_RULES['Rogue (Unchained)'] = rogueRules('Rogue (Unchained)');
CLASS_RULES.Rogue = rogueRules('Rogue');

/** How many opposition schools a wizard names: two for a specialist, one for an elemental school (the opposed element), none for a universalist, and one more for a familiar adept. A spellslinger has no school of magic but gives up four. */
const isElemental = () => isSchool(/Elemental School/);
/** The archetype gives up the arcane school: no extra slot, powers or opposition schools (a runesage is still treated as a specialist). */
const schoolGone = () => !!replacedBy('arcane school') && !hasArch('Runesage');
/** ... or only the powers of it. */
const schoolPowersGone = () => !!replacedBy('arcane school') || hasArch('Clocksmith');
const oppositionCount = () => hasArch('Spellslinger') ? 4 : C.school && !schoolGone() ? (isSchool(/^Universalist/) ? 0 : isElemental() ? 1 : 2) + (hasArch('Familiar Adept') ? 1 : 0) : 0;
// the element an elemental school must oppose; Aether, Metal, Void and Wood name theirs in their text
const OPPOSED_ELEMENTS = { Air: 'Earth', Earth: 'Air', Fire: 'Water', Water: 'Fire' };
const elementOpts = () => { const own = /^(\w+) \(Elemental|\((\w+)\)$/.exec(C.school || ''), e = own && (own[1] || own[2]); return OPPOSED_ELEMENTS[e] ? [OPPOSED_ELEMENTS[e]] : ['Aether', 'Air', 'Earth', 'Fire', 'Metal', 'Void', 'Water', 'Wood'].filter(x => x !== e); };
const oppositionOpts = i => i || !isElemental() ? SCHOOLS.filter(x => lc(x) !== schoolWord()) : elementOpts();
const WIZARD_FEATS = { txt: 'metamagic feat, item creation feat or Spell Mastery', ok: f => isMetaOrCraft.ok(f) || /^Spell Mastery$/.test(f.n) };
/** The specialist's school or element in words, for the extra slot: "abjuration", "water". */
const schoolWord = () => lc(String((optFind('school', C.school) || {}).parent || C.school || '').replace(/ School$| \(.*$/, ''));
CLASS_RULES.Wizard = {
  key: 'Int',
  classSkills() { return /Mage of the Veil/.test(C.school || '') ? ['Bluff', 'Disguise', 'Stealth'] : []; },
  featSlots(n) {
    const out = replacedBy('Scribe Scroll') ? [] : [{ key: 'wz1', lvl: charLevelOf('Wizard', 1), why: 'Wizard: Scribe Scroll', fixed: 'Scribe Scroll' }];
    for (const k of [5, 10, 15, 20]) if (k <= n && !takenAt('Wizard', 'bonus feat', k)) out.push({ key: 'wz' + k, lvl: charLevelOf('Wizard', k), why: `Wizard ${k} bonus feat (metamagic, item creation or Spell Mastery)`, allow: WIZARD_FEATS });
    return out;
  },
  fromPath(bp, c, part) {
    const t = part('school'); const sc = namesIn(choiceText(t).text, (D.options.school || []).map(x => x.n))[0]; if (sc) c.school = sc;
    const op = /oppose (\w+)(?: and (\w+))?/i.exec(t); if (op) c.opp = [op[1], op[2] || ''].map(x => SCHOOLS.find(s => lc(s) === lc(x)) || '');
    const b = part('^bond'); if (b) c.arcaneBond = b.split(/[.;(]/)[0].trim().slice(0, 60);
  },
  resources(R, n) { const sc = schoolPowersGone() ? null : optFind('school', C.school); return sc ? powerResources(optionPowers(sc, parentRec('school', sc), R.mod).filter(p => p.lvl <= n), { n, L: C.level, M: R.mod, cls: 'Wizard' }) : []; },
  calc(R) { if (C.school && !schoolGone() && !isSchool(/^Universalist/)) { R.domainSlots = true; R.slotLabel = 'school'; } },
  classCard(R, n) {
    const sc = schoolGone() ? null : (D.options.school || []).find(x => x.n === C.school);
    return `<div class="card"><h2>Wizard: school and bond</h2><div class="row">${schoolGone() ? `<span class="small">No arcane school (${esc(replacedBy('arcane school'))}).</span>` : `<label>Arcane school ${sel('school', [['', '—'], ...schoolOpts()])}</label>`}
      ${sinMagic() ? sinOppHtml(sinMagic()) : Array.from({ length: oppositionCount() }, (_, i) => `<label>${i ? '' : 'Opposition '}${sel('opp.' + i, [['', '—'], ...oppositionOpts(i)])}</label>`).join('')}<label>Arcane bond ${inp('arcaneBond', 'text', 'list="bondList" style="width:200px" placeholder="familiar or bonded item"')}</label></div>${bondDatalist()}
      ${sc ? optDetails(sc, 'school') : ''}
      ${sc && !schoolPowersGone() ? `<h3>Powers</h3><ul class="small abils">${powerHtml(optionPowers(sc, parentRec('school', sc), R.mod).filter(p => p.lvl <= n), n)}</ul>` : ''}
      ${sinMagic() ? `<p class="small">${sinNote(sinMagic())}</p>` : ''}
      <p class="hint">A focused school (listed under its school) replaces some of the school's powers. ${sinMagic() ? '' : 'A specialist gets one extra spell slot per spell level for a spell of the school. Preparing a spell from an opposition school uses two slots.'}</p></div>`;
  },
  spellsNote(R) { if (sinMagic()) return `<p class="small">${sinNote(sinMagic())} The two slots are counted as "+2" above.</p>`; return C.school && !schoolGone() && !isSchool(/^Universalist/) ? `<p class="small">${esc(C.school)}: one extra slot per spell level for a ${esc(schoolWord())} spell (counted as "+1" above).${(C.opp || []).filter(Boolean).length ? ' Opposition: ' + C.opp.filter(Boolean).map(esc).join(', ') + ' (two slots each).' : ''}</p>` : ''; },
  open(R, O) { sinOpen(R, O); if (oppSchools().length < oppositionCount() && !(sinMage() && C.school && !sinMagic())) O.push({ id: 'opp', label: 'CHECK', title: 'Opposition schools', body: 'A specialist wizard picks two opposition schools (one for an elemental school), a familiar adept one more, a spellslinger four. Set them in the Wizard card on the Class tab.' }); },
};
// the drop-down of schools: each school with its focused schools under it
const schoolOpts = () => (D.options.school || []).filter(x => !x.parent && (!sinMage() || SIN_SCHOOLS[x.n.replace(/ School$/, '')] || x.n === (optFind('school', C.school) || {}).n)).flatMap(x => [[x.n, x.n], ...D.options.school.filter(y => y.parent === x.n).map(y => [y.n, '\u00a0\u00a0\u00a0' + y.n.replace(/^(Hidden Devil Empire|Hidden Desert Satrapy|Hidden Capital City): /, '')])]);
// arcane bond suggestions: the bonded objects, then every familiar (builder-ref familiar list)
const bondDatalist = () => { datalist('bondList', 'bond' + hasArch('Undead Master') + (COPT.get('familiar-wizard-familiars') || []).length, () => [...(hasArch('Undead Master') ? ['Corpse companion'] : []), 'Bonded object: amulet', 'Bonded object: ring', 'Bonded object: staff', 'Bonded object: wand', 'Bonded object: weapon', ...(COPT.get('familiar-wizard-familiars') || []).map(r => 'Familiar: ' + r.n)].map(n => `<option value="${esc(n)}"></option>`).join('')); return ''; };

CLASS_RULES['Arcane Trickster'] = {
  calc(R, M, n) { R.at = { tricky: lastNum('Arcane Trickster', n, /tricky spells (\d+)\/day/i), impromptu: lastNum('Arcane Trickster', n, /impromptu sneak attack (\d+)\/day/i) }; },
  sheetBoxes(R) { return (R.at.impromptu ? statBox('', 'Impromptu sneak attack', R.at.impromptu + '/day', null) : '') + (R.at.tricky ? statBox('', 'Tricky spells', R.at.tricky + '/day', null) : ''); },
  resources(R) { return [{ key: 'isa', n: 'Impromptu sneak attack', v: R.at.impromptu || 0, unit: 'times', f: 'impromptu sneak attack' }, { key: 'tricky', n: 'Tricky spells', v: R.at.tricky || 0, unit: 'times', f: 'tricky spell' }]; },
};

/* Guided steps (src/68-steps.js) */
for (const cls of ['Rogue', 'Rogue (Unchained)']) CLASS_RULES[cls].todo = function (R, n) {
  const out = []; const tl = rogueTalentSlots(cls, n).map(s => s.key); const miss = tl.filter(k => !(C.talents || {})[k]);
  if (tl.length) out.push({ tab: 'class', t: `Rogue talents (${tl.length - miss.length} of ${tl.length})`, done: !miss.length, focus: `[data-p="talents.${miss[0]}"]` });
  if (cls === 'Rogue (Unchained)') {
    const fl = [3, 11, 19].filter(k => k <= n), fm = fl.filter(k => !(C.finesse || {})[k]); if (fl.length) out.push({ tab: 'class', t: `Finesse training weapons (${fl.length - fm.length} of ${fl.length})`, done: !fm.length, focus: `[data-p="finesse.${fm[0]}"]` });
    const el = [5, 10, 15, 20].filter(k => k <= n), em = el.filter(k => !(C.edge || {})[k]); if (el.length) out.push({ tab: 'class', t: `Rogue's edge skills (${el.length - em.length} of ${el.length})`, done: !em.length, focus: `[data-p="edge.${em[0]}"]` });
  }
  return out;
};
CLASS_RULES.Wizard.todo = function () {
  const opp = oppositionCount();
  return [{ tab: 'class', t: 'Choose an arcane school', done: !!C.school || schoolGone(), focus: '[data-p="school"]' },
    ...(opp ? [{ tab: 'class', t: `Choose ${['', 'one opposition school', 'two opposition schools', 'three opposition schools', 'four opposition schools'][opp]}`, done: oppSchools().length >= opp, focus: sinMagic() && !sinChoice() ? '[data-p="opp.2"]' : '[data-p="opp.0"]' }] : []),
    { tab: 'class', t: 'Choose an arcane bond (familiar or bonded item)', done: !!C.arcaneBond, focus: '[data-p="arcaneBond"]' }];
};
