/* ---------- class modules ----------
   Each class adds only what is special about it. Shared rules (BAB, saves, HP, skills, feats, spells per day,
   gear, AC...) come from the class tables in builder-ref. Hooks, all optional:
   effects(L) -> effect list · calc(R, M, L, E) · afterSkills(R, L) · tabs [[key, label, afterTab]]
   skillsCard(R, L) · spellsNote(R) · sheetBoxes(R) · sheetNotes(R, L) · sheetCards(R) · resources(R) (per-day rows, 82-resources.js)
   chartCol {title, cell(l)} · open(R, O) · armor [extra armor proficiencies] · template(build, c)
   featSlots(n) -> [{ key, lvl, why, fixed?, allow?, noPrereq?, qual? }] · armorLimits(R) · attackMods(base, w, row) -> [{ src, atk, dmg, dice }]
   attacks(R, M) -> extra attack rows · classSkills() · bonusKnown(R) -> { spell level: name } · countsAs(className, n)
   companionLevel(n) · bondCard(R) / bondExtra(R) (Companion tab) · fromPath(buildPath, c, text) (quick start from a guide build path)
   key: ability for level-up increases. A class without a module gets genericRules (12-classes.js). */
const CLASS_RULES = {};
const CR = () => (C && rulesFor(C.cls)) || {}; // the main class's module (chart column)

/* Archetypes with a power of their own instead of bardic performance: it counts as bardic performance for feats, and
   lasts 4 + Charisma modifier rounds per day at every level. */
const PERFORMANCE_INSTEAD = { Archaeologist: "Archaeologist's luck", Busker: 'Busker stunts' };
CLASS_RULES.Bard = {
  instead() { return PERFORMANCE_INSTEAD[replacedBy('bardic performance')] || ''; },
  effects(L) { return replacedBy('bardic knowledge') ? [] : [{ t: 'skill:Knowledge', type: 'untyped', v: Math.max(1, Math.floor(L / 2)), src: 'Bardic knowledge (half bard level)', feat: 'bardic knowledge' }]; },
  calc(R, M, L, E) {
    const extra = E.filter(e => e.t === 'perf' && e.v != null).map(e => ({ src: e.src, v: e.v, type: 'untyped' }));
    const grow = this.instead() ? [] : [{ src: '2 per level after 1st', v: 2 * (L - 1) }], parts = [{ src: '4', v: 4 }, { src: castingOf('Bard').cast, v: M.Cha }, ...grow, ...extra];
    R.perf = { total: parts.reduce((s, p) => s + p.v, 0), parts };
    R.courage = courageAt(L);
    R.competence = L >= 3 && !replacedBy('inspire competence') ? 2 + Math.floor((L - 3) / 4) : 0;
    R.loreMaster = L >= 5 && !replacedBy('lore master') ? Math.min(3, 1 + Math.floor((L - 5) / 6)) : 0;
  },
  afterSkills(R, L) {
    if (replacedBy('versatile performance')) return;
    for (const [l, perf] of Object.entries(C.vp)) if (+l <= L && !versatileSwapped('Bard', +l)) vpApply(R, perf); // 66-class-choices.js
  },
  skillsCard(R, L) {
    if (replacedBy('versatile performance')) return `<div class="card"><p class="mut">Versatile performance is replaced by ${esc(replacedBy('versatile performance'))}.</p></div>`;
    const vpLv = [2, 6, 10, 14, 18].filter(l => l <= L && !versatileSwapped('Bard', l));
    return `<div class="card"><h2>Versatile performance</h2><div class="row">${vpLv.map(l => `<label>Level ${l} ${sel('vp.' + l, [['', '—'], ...Object.values(PERFORM_TYPES).map(p => [p, `${p} → ${vpSkills(p).join(', ')}`])])}</label>`).join('') || '<span class="mut">From 2nd level.</span>'}</div><p class="hint">Parsed from the bard class text. Each chosen Perform replaces its associated skills when it's higher.</p></div>`;
  },
  sheetBoxes(R) {
    return statBox('perf', (this.instead() || 'Performance') + ' rounds/day', R.perf.total, 'performance_rounds') + (R.courage ? statBox('', 'Inspire courage', '+' + R.courage, 'inspire_courage') : '') +
      (R.competence ? statBox('', 'Inspire competence', '+' + R.competence, null) : '') + (R.loreMaster ? statBox('', 'Lore master', R.loreMaster + '/day', null) : '');
  },
  sheetNotes(R, L) { return !replacedBy('well-versed') && L >= 2 ? '<p class="small">Well-versed: +4 on saves against bardic performance, sonic and language-dependent effects (not included above).</p>' : ''; },
  resources(R) { return [{ key: 'perf', n: this.instead() || 'Bardic performance', v: R.perf.total, unit: 'rounds', f: 'bardic performance', full: true }, { key: 'lore', n: 'Lore master', v: R.loreMaster || 0, unit: 'times', f: 'lore master' }]; },
  chartCol: { title: 'Perf.', cell: l => { const n = levelsIn('Bard', l); return n ? 4 + mod(abilAtLevel(castingOf('Bard').cast, l)) + (CLASS_RULES.Bard.instead() ? 0 : 2 * (n - 1)) : ''; } },
};

CLASS_RULES.Druid = {
  tabs: [['bond', 'Companion & wild shape', 'class']],
  // nature bond: an animal companion at the druid's own level (missing before v0.20, so druids got no stat block)
  companionLevel(n) { return druidBond() === 'companion' && !bondLost() ? compShare(n) : 0; }, // 36-archetype-bonds.js
  effects(L) { return replacedBy('nature sense') ? [] : [{ t: 'skill:Knowledge (nature)', type: 'untyped', v: 2, src: 'Nature sense' }, { t: 'skill:Survival', type: 'untyped', v: 2, src: 'Nature sense' }]; },
  calc(R, M, L) {
    R.wildShape = druidWildUses(); // 37-wild-shape.js
    R.wildEmpathy = L + M.Cha;
    const [d] = domainsOf('Druid'); if (d) R.domainSlots = true;
    R.domainUses = d && /3 \+ your Wisdom modifier/.test(d.text) ? 3 + M.Wis : 0;
  },
  spellsNote(R) {
    const roman = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX'];
    return `<p class="small">${spontaneousText('Druid', `Spontaneous casting: lose any prepared spell (not a domain spell) to cast a <i>summon nature's ally</i> of the same level or lower: ${[1, 2, 3, 4, 5, 6, 7, 8, 9].filter(s => R.spd[s]).map(s => { const sp = spellNamed("Summon Nature's Ally " + roman[s]); return sp ? ruleLink('spell', sp.n, 'SNA ' + roman[s]) : 'SNA ' + roman[s]; }).join(' · ')}.`)} Orisons (level 0) are not expended when cast.</p>`;
  },
  sheetBoxes(R, L) {
    return statBox('', hasArch(SKIN_ARCH) ? 'Skinshaping' : 'Wild shape', skinHeld() ? 'always on' : R.wildShape ? (typeof R.wildShape === 'string' ? R.wildShape : R.wildShape + '/day') : '—', null, skinHeld() ? 'house rule' : L + ' h each') + statBox('', 'Wild empathy', sgn(R.wildEmpathy), null);
  },
  sheetNotes(R, L) { return L >= 4 && !replacedBy("resist nature's lure") ? '<p class="small">Resist nature\'s lure: +4 on saves against fey spell-like and supernatural abilities and plant-targeting effects (not included above).</p>' : ''; },
  sheetCards(R) {
    return domainsOf('Druid').map(d => `<div class="card"><h2>Domain: ${esc(d.n)}</h2><p class="small">Domain spells: ${Object.entries(domainSpellsOf(d)).filter(([s]) => R.spd[s]).map(([s, n]) => s + ': ' + spellLink(n)).join(', ')}</p></div>`).join('');
  },
  resources(R, n) {
    return [{ key: 'ws', n: hasArch(SKIN_ARCH) ? 'Skinshaping' : 'Wild shape', v: typeof R.wildShape === 'number' && !skinHeld() ? R.wildShape : 0, unit: 'times', f: hasArch(SKIN_ARCH) ? '' : 'wild shape' }, ...domainsOf('Druid').flatMap(d => powerResources(domainPowers(d, R.mod, n), { n, L: C.level, M: R.mod, cls: 'Druid' }))];
  },
  chartCol: { title: 'Wild shape', cell: l => { const n = levelsIn('Druid', l); const m = n && /wild shape \((\d+)\/day\)/i.exec(progRow('Druid', n)[5]); return m ? m[1] + '/day' : ''; } },
  open(R, O) {
    if (levelsIn('Druid') >= 4) O.push({ id: 'wildshape', label: 'ASK YOUR GM', title: 'Wild shape: what keeps working', body: 'Polymorph stacking and which items and bonuses work in a new form are table rulings. The builder shows the rule (Companion & wild shape tab) and does not calculate form statistics.' });
  },
};

/* Guided steps (src/68-steps.js): what each class still needs chosen. */
CLASS_RULES.Bard.todo = function (R, L) {
  if (replacedBy('versatile performance')) return [];
  const lv = [2, 6, 10, 14, 18].filter(l => l <= L && !versatileSwapped('Bard', l)); const miss = lv.filter(l => !(C.vp || {})[l]);
  return lv.length ? [{ tab: 'class', t: `Versatile performance at level ${lv.join(', ')}` + (miss.length ? ` (${miss.length} open)` : ''), done: !miss.length, focus: `[data-p="vp.${miss[0] || lv[0]}"]` }] : [];
};
CLASS_RULES.Druid.todo = function (R, n) {
  if (bondLost() || druidBond() === 'herbalism') return []; const dom = druidBond() === 'domain';
  return [{ tab: 'bond', t: dom ? 'Choose a domain' : 'Choose an animal companion', done: dom ? !!druidDomainNames()[0] : !!(C.comp && C.comp.kind), focus: dom ? '[data-p="domain"]' : '[data-p="comp.kind"]' }];
};
