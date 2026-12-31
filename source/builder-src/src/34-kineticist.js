/* ---------- kineticist: elements, blasts and wild talents ----------
   The elements picked on the Class tab decide which blasts the kineticist has and which wild talents each pick may take.
   Blast records are the "simple blast" and "composite blast" entries of the wild talent list: { n, ty, el (elements),
   pre, bl (blasts an infusion works with), min (kineticist level), text ("Blast Type energy; Damage fire") }. */
const wildTalents = () => COPT.get('kineticist-talents') || [];
const blastKey = n => lc(n).replace(/ blast$/, '').trim();
const isElement = rec => rec.n !== 'Universal';
const simpleBlasts = el => wildTalents().filter(r => r.ty === 'simple blast' && r.el.includes(lc(el || '')));
/** Elements with the kineticist level that opened them: [{ el, k, primary }]. */
function kinElements(k = 20) {
  const own = (C.choices || {}).Kineticist || {}, first = Object.values(own.element || {}).filter(Boolean)[0];
  return [...(first && k >= 1 ? [{ el: lc(first), k: 1, primary: true }] : []), ...Object.entries(own.expanded || {}).filter(([l, v]) => v && +l <= k).sort((a, b) => a[0] - b[0]).map(([l, v]) => ({ el: lc(v), k: +l, primary: lc(v) === lc(first) }))];
}
/** The simple blasts a pick can take: those of the element chosen at the same level that the kineticist lacks. */
function blastChoices(s) {
  if (!s) return wildTalents().filter(r => r.ty === 'simple blast');
  const e = kinElements().find(x => x.k === s.k); if (!e) return [];
  const had = knownBlasts(s.k - 1).simple; return simpleBlasts(e.el).filter(r => !had.includes(r));
}
/** Blasts at kineticist level k: { simple: [records], composite: [records] }. An element with two simple blasts gives the
    one picked, or its first until one is. */
function knownBlasts(k) {
  const own = (C.choices || {}).Kineticist || {}, simple = [], els = kinElements(k);
  for (const e of els) {
    const left = simpleBlasts(e.el).filter(r => !simple.includes(r)), pick = lc(((e.k === 1 ? own.blast : own.blast2) || {})[e.k] || '');
    if (left.length) simple.push(left.find(r => lc(r.n) === pick) || left[0]);
  }
  const twice = els.slice(1).filter(e => e.primary).map(e => e.el), names = simple.map(r => lc(r.n));
  const composite = wildTalents().filter(r => r.ty === 'composite blast' && / Blast$/.test(r.n)).filter(r => { const m = /^primary element \((\w+)\)/.exec(r.pre || ''); return m ? twice.includes(m[1]) : String(r.pre).split(/,\s*/).every(x => names.includes(x)); });
  return { simple, composite };
}
/** Kineticist level for wild talents where a class reaches its level k. Every even level of an esoteric knight without spells
    counts too: for the level of the talents she may take, and she keeps gaining them (KNIGHT_TALENTS). */
const kineticKnight = () => levelsIn('Kineticist') > 0 && levelsIn('Esoteric Knight') > 0 && !heldClasses(C.level).some(([c]) => castingOf(c).cast);
function kineticLevel(cls, k, s) {
  const adv = CLS('Esoteric Knight').adv || []; let own = 0, knight = 0, more = 0;
  if (kineticKnight()) for (const [i, c] of C.classLevels.entries()) {
    if (s && s.lvl ? i >= s.lvl : (cls === 'Kineticist' ? own : knight) >= k) break;
    if (c === 'Kineticist') own++; else if (c === 'Esoteric Knight' && adv[knight++]) more++;
  }
  return Math.max(cls === 'Kineticist' ? k : 1, own + more);
}
const talentsAt = (re, v) => re.test(String((progRow('Kineticist', v) || [])[5] || ''));
const KNIGHT_TALENTS = [['infusion', /(?:^|, )infusion(?:,|$)/i, 'Infusion'], ['utility', /utility wild talent/i, 'Utility wild talent']].map(([id, re, label]) => ({ id, grp: 'kineticist-talents', label,
  at: n => kineticKnight() ? CLS('Esoteric Knight').adv.flatMap((a, i) => a && i < n && talentsAt(re, kineticLevel('Esoteric Knight', i + 1)) ? [i + 1] : []) : [],
  lv: k => kineticLevel('Esoteric Knight', k), fit: (r, s) => talentFits(id)(r, s) }));
/** Wild talents held, those of esoteric knight levels and those an archetype gives (GIVEN_OPTIONS, 66-option-effects.js) among them. */
const wildTalentsHeld = kind => ['Kineticist', 'Esoteric Knight'].flatMap(c => levelsIn(c) ? pickedFor(c, kind, levelsIn(c)) : []).concat(kinGiven().filter(r => r.ty.includes(kind)).map(r => r.n));
const kinGiven = (k = levelsIn('Kineticist')) => givenOptions('Kineticist', k).map(x => x.r).filter(Boolean);
/** What an archetype forbids: "can never use infusions", "can never take the expanded defense utility wild talent". */
const KIN_BARRED = { 'Kinetic Chirurgeon': r => /infusion/.test(r.ty), 'Elemental Ascetic': r => r.n === 'Expanded Defense' };
/** An archetype's own talent isn't picked again, and one it forbids not at all. */
const kinMayPick = rec => !kinGiven(20).some(r => r.n === rec.n) && !Object.entries(KIN_BARRED).some(([arch, no]) => hasArch(arch) && no(rec));
/** What a kineticist has at class level k without picking it: blasts, basic and defense talents of the elements, an archetype's
    talents. The phytokineticist's wood healer counts as kinetic healer for prerequisites. */
function kinHas(k) {
  const { simple, composite } = knownBlasts(k), els = kinElements(k), shields = kinDefenses(k), out = [...simple, ...composite, ...kinGiven(k)];
  out.push(...wildTalents().filter(r => /^basic /i.test(r.n) && els.some(e => r.el.includes(e.el)) || r.ty === 'defense' && shields.some(el => r.el.includes(el))));
  const names = out.map(r => r.n); return names.concat([...names, ...pickedFor('Kineticist', 'utility', k)].includes('Wood Healer') ? ['Kinetic Healer'] : []);
}
/** "fit" for infusion and utility picks: right kind, own element (or universal), level, and blasts the infusion works with. */
const talentFits = kind => (rec, s) => {
  if (!rec.ty || !rec.ty.includes(kind) || /^basic /i.test(rec.n) || !kinMayPick(rec)) return false; // basic talents come with the element
  const lv = minLevel(s), els = kinElements(lv); if (!els.length) return true;
  const primary = rec.el.includes('universal') || els.some(e => e.primary && rec.el.includes(e.el));
  if (!primary && !els.some(e => rec.el.includes(e.el))) return false;
  if (!primary && (rec.min || 1) > Math.max(1, lv - 4)) return false; // expanded elements count as four levels lower
  if (!rec.bl || /^any\b/.test(rec.bl)) return true;
  const { simple, composite } = knownBlasts(lv); return [...simple, ...composite].some(r => rec.bl.split(/,\s*/).includes(blastKey(r.n)));
};
/** Either kind, as the feat Extra Wild Talent and an element chosen again give it. */
const anyTalentFits = (r, s) => talentFits('utility')(r, s) || talentFits('infusion')(r, s);
/** Extra Wild Talent: a talent at least two levels lower than the best one of the primary element; a talent of level n is open from kineticist level 2n on. */
const extraTalentFits = (r, s) => anyTalentFits(r, s) && (r.min || 1) <= Math.max(1, minLevel(s) - 4);
/** The element taken at class level 7 or 15, if the kineticist had it before: it gives one more talent of that element. */
const elementAgain = k => { const els = kinElements(k), e = els.find(x => x.k === k); return e && els.some(x => x.k < k && x.el === e.el) ? e.el : ''; };
/** At 15th level the element taken at 7th may come again only if it is the primary one. */
const expandedFits = (r, s) => kinElements(s.k - 1).every(e => e.k === 1 || e.primary || e.el !== lc(r.n));
/** Elements in a guide's plan: "Elements: Fire, fire blast at 1st. Fire again at 7th, Earth at 15th". */
function planElement(part, s) {
  const names = (COPT.get('kineticist-elements') || []).filter(isElement).map(r => r.n), text = part('^elements?'), at = s.k === 1 ? null : new RegExp(`\\b(${names.join('|')})\\b[^.;]*?\\b(?:at|\\()\\s*${s.k}th`, 'i').exec(text);
  const line = s.k > 1 && [...part.levels.matchAll(/expanded element:? \(?(\w+)/gi)][s.k === 7 ? 0 : 1];
  return line ? names.find(n => lc(n) === lc(line[1])) : at ? names.find(n => lc(n) === lc(at[1])) : s.k === 1 ? namesIn(text, names)[0] : null;
}
/** The simple blast a guide's plan names for the element taken at this level: in its "Simple blast" entry or beside the element. */
function planBlast(part, s) {
  const names = blastChoices(s).map(r => r.n), beside = part('^elements?').split('. ').find(t => new RegExp(`\\b${s.k}(?:st|th)\\b`).test(t)) || (s.k === 1 ? part('^elements?').split('. ')[0] : '');
  return namesIn(s.k === 1 ? part('^simple blast') + ' ; ' + beside : beside, names)[0] || null;
}
/* Attack rows. Simple: 1d6 (+1 if physical) per two levels, rounded up; composite: twice the dice. Physical blasts add the
   Con modifier (Cha for an overwhelming soul, Wis for a psychokineticist, Int for a dark elementalist) and hit normal AC; energy blasts add half of it and are touch attacks. */
function kineticBlastRows(M) {
  const n = levelsIn('Kineticist', C.level); if (!n || replacedBy('kinetic blast')) return [];
  const { simple, composite } = knownBlasts(n), half = Math.ceil(n / 2), soul = hasArch('Overwhelming Soul'), by = soul ? 'Cha' : hasArch('Psychokineticist') ? 'Wis' : hasArch('Dark Elementalist') ? 'Int' : 'Con', power = soul && n >= 3 ? Math.floor(n / 3) : 0; // mind over matter; overwhelming power
  return [...simple, ...composite].map(r => {
    const [, type, kind] = /Blast Type (\w+); Damage ([^\n]+)/.exec(r.text || '') || ['', 'physical', ''], energy = type === 'energy', comp = r.ty === 'composite blast';
    const dice = half * (comp && r.n !== 'Force Blast' ? 2 : 1), con = energy ? Math.floor(M[by] / 2) : M[by]; // a force blast deals a simple blast's damage
    return { weapon: r.n, base: 'Kinetic Blast', cls: 'Kineticist', hand: 'one', abil: 'Dex', dmgAbil: 'none', single: true, ranged: 30, dmg: dice + 'd6', dmgBonus: energy ? 0 : dice, crit: 'x2', mods: [{ src: (energy ? '½ ' : '') + by, dmg: con }, ...(power ? [{ src: 'Overwhelming power', atk: power, dmg: power }] : [])],
      note: `${energy ? 'Ranged touch attack' : 'Ranged attack against normal AC'}, 30 ft. ${kind.replace(/\s*\(see text\)/, '')} damage${comp ? '. 2 burn before gather power and specialization' : ''}. While you hold burn, elemental overflow adds to attack and damage (not included).` };
  });
}
