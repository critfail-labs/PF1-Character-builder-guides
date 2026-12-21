/* ---------- companion archetypes (Companion tab) ----------
   D.comp_archetypes: the companion archetypes from builder-ref (Ultimate Wilderness, Animal Archive...), each
   { n, text, abil, repl, src, u }. C.comp.arch: the names picked. Archetypes stack when they replace different
   features, as for class archetypes.
   COMP_ARCH_RULES says what each one does to the numbers ("level" below is the master's effective druid level, as in
   the archetype texts). Every field is optional:
     req(P)        → '' or why this animal can't take it (P = parseComp record)
     fx(lv, hd)    → effects (the 20-effects.js language) on the companion: init, AC, saves, attack, damage, hp
     noAdv         → the 4th/7th-level advancement is replaced: 'all' (size, attacks, natural armor and abilities:
                     Feytouched) or 'abil' (only its ability changes: Precocious); advAbil: what it gains instead,
                     from the level the animal would have advanced
     abilSet       → scores the animal gets where it has none (Unexpected Intellectual: Int 2)
     nat9          → change to natural armor from 9th level (Aberrant: loses the +2 of 9th)
     speed         → feet added to its land speed (with the condition in speedNote)
     tricks        → bonus tricks multiplied by this from 3rd level
     feats(lv)     → bonus feats it has at this level
     lines(lv, hd, M) → [[from level, text]] for the stat block (senses, resistances, DR, breath weapon...)
     featList      → extra feats it may pick (shown with the feat picker)
     ask           → an ASK YOUR GM note (choices the text leaves to the table)
   Anything a rule doesn't model stays in the archetype text, one click away. */
const COMP_ARCH = byName(D.comp_archetypes || []);
const CA_FEATURES = ['share spells', 'evasion', 'devotion', 'multiattack', 'improved evasion']; // the companion table's replaceable features
const caType = P => (/Companion Type (\w+)/.exec(P.text || '') || [])[1] || 'Animal';
const caSmall = P => ['Fine', 'Diminutive', 'Tiny', 'Small'].includes(P.start.size);
const COMP_ARCH_RULES = {
  'Aberrant Companion': { nat9: -2, lines: lv => [[1, 'Darkvision 60 ft.; Escape Artist and Intimidate are class skills; Handle Animal DC +5'], [6, 'Immune to mind-affecting effects that target animals (the caster takes 1d4 Wis damage, Will DC 20 half)'], [9, 'Compression']] },
  'Accursed Companion': { lines: () => [[1, 'One accursed manifestation, chosen when gained: a combat boon for the companion and a drawback for you']], ask: 'Only after a previous companion died a gruesome death, and the GM may choose the manifestation. Agree on it with your GM.' },
  'Ambusher': { fx: lv => lv >= 6 ? 'init racial +2' : '', lines: lv => [[1, '+4 racial bonus on Stealth in its natural environment'], [3, 'Uncanny dodge'], [6, 'Opponents are flat-footed against it in the surprise round'], [9, '+2 morale bonus on attack and damage rolls in a surprise round'], [15, 'Can hide in its natural environment without cover or concealment']] },
  'Apex Species': { lines: lv => [[1, `Native environment (one ranger favored terrain): +${Math.floor(lv / 2)} on checks and saves against its hazards`], [3, `Favored terrain +${lv >= 18 ? 4 : lv >= 13 ? 3 : lv >= 8 ? 2 : 1}`], [6, 'Natural selection: an ability for its terrain (resistance, CMD or poison/disease saves)'], [9, 'Master of the wild: an ability for its terrain (speed, sight, Skill Focus...)']], ask: 'Pick its native environment (a ranger favored terrain, not a plane). The abilities at 6th and 9th follow from it.' },
  'Augmented Companion': { lines: () => [[1, 'Low-light vision and darkvision 60 ft.; half healing from positive energy, half from construct healing; Handle Animal DC +5'], [6, '+4 morale on Fortitude saves against effects that can\'t affect objects or constructs; half damage from bleed']] },
  'Auspice': { lines: () => [[1, 'Guidance at will (full-round action); may be CN, LN, NE or NG like its deity'], [3, 'One 1st-level domain power of its deity, once per day'], [15, 'Its attacks count as its alignment for damage reduction']], ask: 'Pick its deity\'s domain for the 3rd-level boon.' },
  'Bodyguard': { featList: ['Bodyguard', 'Combat Patrol', 'Heroic Defiance', 'Heroic Recovery', "In Harm's Way"], lines: () => [[1, 'Alertness for it and you while adjacent'], [3, 'Acts in a surprise round; stays conscious below 0 hp while you are adjacent (+2 morale on attacks, saves and skills)'], [9, 'Uncanny dodge'], [15, 'Below 0 hp: +4 morale, immune to fear, temporary hp equal to your class level']] },
  'Bully': { featList: ['Greater Bull Rush', 'Greater Overrun', 'Greater Reposition', 'Greater Trip', 'Improved Reposition', 'Improved Trip'], lines: () => [[1, 'May use Power Attack instead of Combat Expertise for its bully feats'], [9, '+2 morale on attack and damage rolls after a successful bull rush, overrun, reposition or trip']] },
  'Charger': { featList: ['Charge Through', 'Greater Overrun', 'Improved Great Fortitude', 'Improved Iron Will'], lines: lv => [[1, 'Intimidate is a class skill; shares half of a cavalier rider\'s challenge'], [3, `Barding: armor check penalty −${1 + Math.floor((lv - 3) / 6)}, max Dex +${1 + Math.floor((lv - 3) / 6)}; full speed in medium armor or load`], [6, 'Immune to fatigue'], [9, 'Full speed in heavy armor or load'], [15, 'Stalwart: no effect on a successful Fortitude or Will save that would reduce the effect']] },
  'Daredevil': { feats: lv => lv >= 6 ? ['Mobility'] : [], lines: (lv, hd) => [[1, `+${Math.floor(hd / 2)} competence bonus on Acrobatics`], [6, 'Mobility as a bonus feat (Spring Attack if it has Mobility)'], [9, 'Can\'t be flanked']] },
  'Deathtouched Companion': { lines: () => [[1, 'Darkvision 60 ft.; Intimidate is a class skill; healed by negative energy and hurt by positive energy; Handle Animal DC +5'], [6, '+4 morale on Fortitude saves against effects that can\'t affect objects or undead; half damage from bleed']] },
  'Draconic Companion': { lines: (lv, hd, M) => [[1, 'Low-light vision and darkvision 60 ft.; Intimidate is a class skill; Handle Animal DC +5'], [3, lv >= 6 ? '' : 'Energy resistance 5 (its dragon\'s energy); +2 racial on saves against paralysis and sleep'], [6, `Energy resistance ${lv >= 15 ? 20 : 10}; immune to paralysis and sleep`], [9, `Breath weapon ${hd}d6 (30-ft. cone or 60-ft. line), Reflex DC ${10 + Math.floor(hd / 2) + M.Con} half, ${lv >= 15 ? '3/day, 1d4 rounds between uses' : '1/day'}`]], ask: 'Pick its energy type (acid, cold, electricity or fire) and, at 9th, cone or line.' },
  'Elemental Companion': { lines: lv => [[1, 'Elemental subtype: air, earth, fire or water'], [2, `Lesser manifestation: air 20% miss chance vs ranged; earth DR ${1 + Math.floor(lv / 4)}/adamantine; fire sees through fire and smoke, Nimble Moves; water breathes water, swim 20 ft. (+10 if it swims), +2 dodge AC vs attacks of opportunity`], [9, 'Greater manifestation: air fly 20 ft. (good); earth attacks count as adamantine, cold iron and silver; fire +1d6 fire per 5 HD on one attack; water push (10 ft.) on one attack']], ask: 'Pick its element. The builder doesn\'t add the element\'s numbers; add them under "Other companion effects".' },
  'Feytouched Companion': { req: P => caSmall(P) ? '' : 'needs an animal that starts Small or smaller', noAdv: 'all', advAbil: { Str: 2, Dex: 2, Con: 2 }, lines: lv => [[1, 'Dancing lights at will (full-round action); Perform is a class skill; Handle Animal DC +5'], [3, 'Lets you swap a spell slot for faerie fire, glitterdust, deep slumber... once each per day while adjacent'], [3, `DR ${1 + Math.floor((lv - 3) / 3)}/cold iron`]] },
  'Precocious Companion': { noAdv: 'abil', advAbil: { Int: 2, Wis: 4, Cha: 4 }, tricks: 2, lines: () => [[3, 'Twice the bonus tricks'], [15, 'Push an unlearned trick at DC 15']] },
  'Racer': { speed: 10, speedNote: 'with no armor and a light load', featList: ['Acrobatic Steps', 'Charge Through', 'Improved Lightning Reflexes', 'Lightning Stance', 'Nimble Moves', 'Wind Stance'], lines: () => [[6, 'Sprint: once per hour, 10 times its speed on a charge or run']] },
  'Totem Guide': { feats: lv => lv >= 9 ? ['Eldritch Claws'] : [], lines: () => [[3, 'Guidance at will on itself or you; you can swap slots for detect animals or plants, augury, helping hand... while adjacent'], [6, 'Speaks with you and its own species'], [9, 'Eldritch Claws as a bonus feat'], [15, 'Full damage to incorporeal creatures; natural armor counts against incorporeal touch']] },
  'Tracker': { req: P => /\bscent\b/i.test((P.start.sq || '') + ' ' + ((P.adv && P.adv.sq) || '')) ? '' : 'needs an animal with scent', lines: (lv, hd) => [[1, `Survival is a class skill; +${Math.floor(hd / 2)} competence on Survival to track by scent`], [6, 'Tracks at full speed with no penalty, −10 at double speed']] },
  'Unexpected Intellectual': { req: P => caType(P) === 'Vermin' ? '' : 'vermin companions only', abilSet: { Int: 2 }, lines: () => [[1, 'Int 2: no longer mindless, so it gains skills and feats']] },
  'Verdant Companion': { lines: lv => [[1, `+${lv >= 15 ? 4 : lv >= 6 ? 3 : lv >= 3 ? 2 : 1} racial on saves against mind-affecting, paralysis, poison, polymorph, sleep and stunning; photosynthesis; Handle Animal DC +5`], [6, 'Roots (swift action): can\'t move, +4 CMD against being moved or knocked over']] },
  'Wrecker': { featList: ['Improved Sunder', 'Greater Sunder'], lines: () => [[1, 'Natural attacks ignore the first 5 points of an object\'s hardness'], [9, 'Natural attacks count as adamantine against a construct\'s damage reduction']] }
};
// Which companion-table features an archetype replaces (from its "This replaces ..." lines in builder-ref).
const caReplaces = a => [...new Set((a.repl || []).map(r => lc(r).replace(/^the /, '')).filter(r => CA_FEATURES.includes(r)))];
// A rating for a companion archetype: the current class guide's, else the Druid guide's (it rates all of them).
function compArchRating(n) {
  const r = rating('companion-archetype', n); if (r || plainMode()) return r;
  const g0 = (D.guides.Druid || [])[0]; const g = g0 && fullGuide(g0); const v = g && (g.ratings || {})['companion-archetype:' + n];
  return v ? Object.assign({}, v, { n, kind: 'companion-archetype', g, from: 'Druid guide' }) : null;
}
/* The picked archetypes worked out for this animal at effective druid level lv:
   { list: [{ n, a, rule, why }], fx: [[source, effects]], noAdv, advAbil, abilSet, nat, speed, speedNote, trickMul,
     feats, lines, featList, replaced: { feature: archetype }, clash: [text] } */
function compArchCalc(P, lv, hd, M) {
  const X = { list: [], fx: [], noAdv: '', advKind: '', advAbil: {}, abilSet: {}, nat: 0, speed: 0, speedNote: '', trickMul: 1, feats: [], lines: [], featList: [], replaced: {}, clash: [] };
  for (const n of (C.comp.arch || [])) {
    const a = COMP_ARCH.get(lc(n)); if (!a) continue; const rule = COMP_ARCH_RULES[a.n] || {};
    const why = rule.req ? rule.req(P) : ''; X.list.push({ n: a.n, a, rule, why });
    for (const f of caReplaces(a)) { if (X.replaced[f]) X.clash.push(`${a.n} and ${X.replaced[f]} both replace ${f}`); else X.replaced[f] = a.n; }
    if (rule.noAdv) { if (X.noAdv) X.clash.push(`${a.n} and ${X.noAdv} both replace the ${P.advLevel || '4th/7th'}-level advancement`); else { X.noAdv = a.n; X.advKind = rule.noAdv; if (P.advLevel && lv >= P.advLevel) Object.assign(X.advAbil, rule.advAbil || {}); } }
    Object.assign(X.abilSet, rule.abilSet || {});
    if (rule.fx) { const s = rule.fx(lv, hd); if (s) X.fx.push(['Archetype: ' + a.n, s]); }
    if (rule.nat9 && lv >= 9) X.nat += rule.nat9;
    if (rule.speed) { X.speed += rule.speed; X.speedNote = rule.speedNote || ''; }
    if (rule.tricks && lv >= 3) X.trickMul = rule.tricks;
    if (rule.feats) X.feats.push(...rule.feats(lv).map(f => [f, a.n]));
    if (rule.featList) X.featList.push(...rule.featList.map(f => [f, a.n]));
  }
  X.lineFor = M2 => X.list.flatMap(x => x.rule.lines ? x.rule.lines(lv, hd, M2).filter(([l, t]) => t && l <= lv).map(([l, t]) => [x.n, l, t]) : []);
  return X;
}
// "40 ft., climb 20 ft." + 10 → "50 ft., climb 20 ft."
const caSpeed = (s, add) => add ? String(s || '').replace(/^(\d+)/, m => +m + add) : s;
// The archetype picker and chips for the Companion card.
function compArchPicker(c) {
  const X = c.X, picked = new Set(X.list.map(x => x.n));
  const chips = X.list.map((x, i) => { const rt = compArchRating(x.n); return `<span class="chip">${sq(rt)}<a class="rl" data-carch="${esc(x.n)}">${esc(x.n)}</a>${x.why ? ` <span class="pill p-ask">${esc(x.why)}</span>` : ''}<button class="btn x" data-del="comp.arch" data-i="${i}" aria-label="Remove ${esc(x.n)}">×</button></span>`; }).join('');
  const opts = D.comp_archetypes.filter(a => !picked.has(a.n)).map(a => {
    const rule = COMP_ARCH_RULES[a.n] || {}; const why = rule.req ? rule.req(c.P) : '';
    const clash = caReplaces(a).filter(f => X.replaced[f]).concat(rule.noAdv && X.noAdv ? ['advancement'] : []);
    return { a, rt: compArchRating(a.n), off: why || (clash.length ? 'replaces ' + clash.join(', ') + ' again' : '') };
  }).sort((p, q) => !!p.off - !!q.off || ((q.rt || {}).rating || 0) - ((p.rt || {}).rating || 0) || p.a.n.localeCompare(q.a.n));
  return `<div class="row" style="margin-top:6px"><b>Archetype</b> ${chips || '<span class="small mut">none (optional)</span>'}
    <select data-carch-add aria-label="Add a companion archetype"><option value="">Add a companion archetype…</option>${opts.map(o => `<option value="${esc(o.a.n)}" ${o.off ? 'disabled' : ''}>${o.rt ? '★' + o.rt.rating + ' ' : ''}${esc(o.a.n)}${o.off ? ' (' + esc(o.off) + ')' : ''}</option>`).join('')}</select></div>
    ${X.clash.map(t => `<div class="issue">${esc(t)}: these two archetypes can't be combined.</div>`).join('')}
    ${X.list.map(x => { const rt = compArchRating(x.n); return rt ? `<div class="issue ok small">${sq(rt)} <b>${esc(x.n)}</b> ${esc(rt.note || '')} ${gLink(rt.page, rt.from ? rt.from + ' p.' + rt.page : null, rt.g)}</div>` : ''; }).join('')}`;
}
function compArchOpen(R, O) {
  const c = R.comp; if (!c || c.none) return;
  for (const x of c.X.list) {
    if (x.rule.ask) O.push({ id: 'carch:' + x.n, label: 'ASK YOUR GM', title: 'Companion archetype: ' + x.n, body: esc(x.rule.ask) });
    if (x.why) O.push({ id: 'carchreq:' + x.n, label: 'CHECK', bad: true, title: `${x.n} doesn't fit ${c.P.n}`, body: `${esc(x.n)} ${esc(x.why)}.` });
  }
}
document.addEventListener('change', e => {
  const t = e.target; if (!t.matches || !t.matches('[data-carch-add]') || !t.value) return;
  (C.comp.arch = C.comp.arch || []).push(t.value); render();
  document.querySelector('[data-carch-add]')?.focus({ preventScroll: true });
});
document.addEventListener('click', e => { const t = e.target.closest('[data-carch]'); if (!t) return; e.preventDefault(); const a = COMP_ARCH.get(lc(t.dataset.carch)); if (!a) return; const rt = compArchRating(a.n); showRule(ruleHtml(a).replace('</div>', '</div>' + (rt ? `<div class="issue ok">${sq(rt)} <b>Guide ${rt.rating}/5</b> ${esc(rt.note || '')} ${gLink(rt.page, null, rt.g)}</div>` : ''))); });
