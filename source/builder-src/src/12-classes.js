/* ---------- class levels (multiclass and prestige classes) ----------
   C.classLevels[i] is the class taken at character level i+1. C.cls is the "main" class: the one the
   guide, templates and favored class follow. Everything that used to read one class table reads these. */
const CLS = n => D.classes[n] || null;
/* Gestalt (variant rule, Unearthed Arcana): every level is two classes, one on each "side". C.classLevels is side 1
   (main class C.cls), C.classLevels2 is side 2 (main class C.cls2). Each side is counted on its own, then the better
   BAB, each better save, the larger Hit Die and the higher skill points apply; features, class skills and
   proficiencies of both sides add up; each side's spellcasting is kept separately. Off: one side, as before. */
const gestaltOn = (c = C) => !!(c && c.gestalt && c.cls2 && D.classes[c.cls2]);
const SIDES = () => gestaltOn() ? [0, 1] : [0];
function ensureLevels(c = C) {
  for (const [k, main] of [['classLevels', c.cls], ['classLevels2', c.cls2]]) {
    if (!Array.isArray(c[k])) c[k] = [];
    c[k].length = Math.min(c[k].length, 20);
    if (k === 'classLevels2' && !gestaltOn(c)) continue;
    for (let i = 0; i < c.level; i++) if (!c[k][i] || !D.classes[c[k][i]]) c[k][i] = main;
  }
}
const clsAt = (l, side = 0) => side ? (C.classLevels2 && C.classLevels2[l - 1]) || C.cls2 : (C.classLevels && C.classLevels[l - 1]) || C.cls;
// the different classes taken at character level l (one, or two with gestalt)
function classesAt(l) { const out = []; for (const s of SIDES()) { const c = clsAt(l, s); if (!out.includes(c)) out.push(c); } return out; }
function levelsIn(cls, upTo = C.level) { let n = 0; for (let l = 1; l <= upTo; l++) if (classesAt(l).includes(cls)) n++; return n; }
// [[class, levels]] in the order first taken (both sides with gestalt)
function heldClasses(upTo = C.level) { const m = new Map(); for (let l = 1; l <= upTo; l++) for (const c of classesAt(l)) m.set(c, (m.get(c) || 0) + 1); return [...m.entries()]; }
// [[class, levels]] of one gestalt side
function sideClasses(side, upTo = C.level) { const m = new Map(); for (let l = 1; l <= upTo; l++) { const c = clsAt(l, side); m.set(c, (m.get(c) || 0) + 1); } return [...m.entries()]; }
// The class level that character level l is on a side, e.g. 5 -> ['Arcane Trickster', 1]
function classLevelAt(l, side = 0) { const c = clsAt(l, side); return [c, levelsIn(c, l)]; }
// Character level at which a class reaches level n (or null)
function charLevelOf(cls, n) { let k = 0; for (let l = 1; l <= C.level; l++) if (classesAt(l).includes(cls) && ++k === n) return l; return null; }
const progRow = (cls, n) => { const c = CLS(cls); return c && n > 0 ? c.prog[Math.min(n, c.prog.length) - 1] : null; };
// Base attack and base saves add up across classes (Core Rulebook multiclassing). Gestalt: each side adds up
// on its own and the better side counts for each number; out.sides keeps both for the breakdowns.
function baseOf(held) {
  const out = { bab: 0, fort: 0, ref: 0, will: 0 };
  for (const [c, n] of held) { const r = progRow(c, n); if (!r) continue; out.bab += (BAB_FULL[c] && BAB_FULL[c]() ? n : r[1]); out.fort += r[2]; out.ref += r[3]; out.will += r[4]; }
  return out;
}
// Classes whose BAB becomes full (one per level) with a pick: vigilante avenger specialization ("her base attack bonus
// from vigilante levels is equal to her vigilante level"). Checked against the pick in C.choices.
const BAB_FULL = { 'Vigilante': () => Object.values(((C.choices || {}).Vigilante || {}).spec || {}).includes('Avenger') };
function baseAt(upTo = C.level) {
  if (!gestaltOn()) return baseOf(heldClasses(upTo));
  const sides = [0, 1].map(s => Object.assign(baseOf(sideClasses(s, upTo)), { held: sideClasses(s, upTo) }));
  const out = { sides }; for (const k of ['bab', 'fort', 'ref', 'will']) out[k] = Math.max(sides[0][k], sides[1][k]);
  return out;
}
// Hit Die and skill points of a character level: the larger of the two classes with gestalt
const hdAt = l => Math.max(...classesAt(l).map(c => CLS(c).hd));
const skpAt = l => Math.max(...classesAt(l).map(c => CLS(c).skp));
// Features of every class level up to character level `upTo`: [{ l, cls, n, text }]
function featuresUpTo(upTo = C.level) { const out = []; for (let l = 1; l <= upTo; l++) for (const c of classesAt(l)) { const n = levelsIn(c, l); const r = progRow(c, n); if (r) out.push({ l, cls: c, n, text: String(r[5] || '') }); } return out; }

/* Spellcasting. The first casting class is the caster. Prestige classes whose table says "+1 level of
   existing (arcane|divine) spellcasting class" (data: adv, one entry per class level) add to its spells
   per day and caster level; CLASS_RULES[x].advances(n, kind) can override that for a class.
   lv is the class-table level for spells per day; cl is the caster level (ranger and paladin: level - 3).
   Gestalt: each side with a casting class has its own caster (casterInfos gives one per side, idx 0 or 1). A
   prestige class on a side with no caster of its own adds to the other side's caster. */
const ARCANE_LISTS = new Set(['bard', 'wizard', 'sorcerer', 'magus', 'witch', 'summoner', 'summoner (unchained)', 'arcanist', 'skald', 'bloodrager', 'occultist', 'psychic', 'mesmerist', 'medium', 'spiritualist']);
function advLevels(c, n, kind) {
  const r = CLASS_RULES[c]; if (r && r.advances) return r.advances(n, kind) || 0;
  const adv = CLS(c).adv; if (!adv) return 0;
  let k = 0; for (let i = 0; i < Math.min(n, adv.length); i++) if (adv[i] === 'any' || adv[i] === 'both' || adv[i] === kind) k++;
  return k;
}
function casterOf(held, advFrom, idx) {
  const base = held.find(([c]) => CLS(c).cast);
  if (!base) return null;
  const SBc = CLS(base[0]); const kind = ARCANE_LISTS.has(SBc.list) ? 'arcane' : 'divine'; const off = SBc.cl_off || 0;
  let lv = base[1]; const parts = [{ src: base[0] + (off ? ` (level ${base[1]} − ${off})` : ''), v: Math.max(0, base[1] - off) }];
  for (const [c, n] of advFrom) { if (c === base[0]) continue; const add = advLevels(c, n, kind); if (add) { lv += add; parts.push({ src: c + ' (adds spellcasting)', v: add }); } }
  lv = Math.min(lv, 20);
  return { cls: base[0], SB: SBc, kind, lv, cl: Math.max(0, lv - off), parts, idx, active: !!(SBc.spd[lv] || []).some(x => x != null) };
}
const MAX_CASTERS = 2; // spell books stored per character: spells/prepared and spells2/prepared2 (storeKeys)
function casterInfos(upTo = C.level) {
  if (!gestaltOn()) { // multiclass: each casting class casts on its own; prestige levels add to the first one
    const h = heldClasses(upTo); const casting = h.filter(([c]) => CLS(c).cast).slice(0, MAX_CASTERS);
    return casting.map(([c], i) => casterOf(i ? [[c, h.find(x => x[0] === c)[1]]] : h, i ? [] : h, i)).filter(Boolean); }
  const S = [0, 1].map(s => sideClasses(s, upTo)); const has = S.map(h => h.some(([c]) => CLS(c).cast)); const out = [];
  for (const s of [0, 1]) { const ci = casterOf(S[s], has[1 - s] ? S[s] : [...S[s], ...S[1 - s]], s); if (ci && !out.some(x => x.cls === ci.cls)) out.push(ci); }
  return out;
}
const casterInfo = (upTo = C.level) => casterInfos(upTo)[0] || null;

/* Class rules. Each class in CLASS_RULES adds what is special about it (src/60-64). A class without a module gets
   genericRules: bonus and teamwork feat slots read from its table, plus the feat picks in CLASS_FEAT_PICKS.
   Class choices (CLASS_CHOICES, 66-class-choices.js) apply to every class: hookAll adds them. */
// Feats a class table grants under a feature's own name (not "bonus feat"): { re, why, fixed? | allow?, noPrereq? }
const CLASS_FEAT_PICKS = {
  'Gunslinger': [{ re: /^gunsmith$/i, why: 'Gunslinger 1: gunsmith', fixed: 'Gunsmithing', repl: 'gunsmith' }],
  'Hunter': [{ re: /^precise companion$/i, why: 'Hunter 2: precise companion', allow: () => ALLOW.list(['Precise Shot', 'Outflank'], 'Precise Shot or Outflank'), noPrereq: true, repl: 'precise companion' }],
};
const GENERIC = {};
function genericRules(c) {
  return GENERIC[c] || (GENERIC[c] = {
    generic: true,
    featSlots(n) { return [...bonusFeatSlots(c, n, /\b(bonus (combat )?feat|bloodline feat)\b/i, k => `${c} ${k}: bonus feat`, 'g' + c.replace(/\W/g, '') + '_', /combat feat/i.test(String((progRow(c, 1) || [])[5])) ? ALLOW.combat : null),
      ...bonusFeatSlots(c, n, /\bteamwork feat\b/i, k => `${c} ${k}: teamwork feat`, 't' + c.replace(/\W/g, '') + '_', ALLOW.teamwork),
      ...(CLASS_FEAT_PICKS[c] || []).filter(p => !(p.repl && replacedBy(p.repl))).flatMap((p, i) => levelsWithFeature(c, n, p.re).slice(0, 1)
        .map(k => Object.assign({ key: 'p' + c.replace(/\W/g, '') + i, lvl: charLevelOf(c, k), why: p.why }, p.fixed ? { fixed: p.fixed } : { allow: p.allow(), noPrereq: !!p.noPrereq })))]; },
  });
}
const rulesFor = c => CLASS_RULES[c] || genericRules(c);
// Class rules modules for every class held, with that class's level: [[rules, level, className]]
function CRS() { return heldClasses().map(([c, n]) => [rulesFor(c), n, c]); }
// Calls a hook on every class held: the class module's own, then the class choices layer (CHOICE_HOOKS, 66-class-choices.js)
function hookAll(name, call) {
  const out = []; for (const [r, n, c] of CRS()) { if (typeof r[name] === 'function') out.push(call(r[name].bind(r), n, c)); if (CHOICE_HOOKS[name]) out.push(call(CHOICE_HOOKS[name](c), n, c)); }
  return out;
}

/* Helpers shared by class modules: features read from the class table (progression text). */
// class levels whose table row has a feature matching re (each comma-separated feature tested on its own)
const levelsWithFeature = (cls, n, re) => { const out = []; for (let k = 1; k <= n; k++) if (String((progRow(cls, k) || [])[5] || '').split(/,\s*/).some(f => re.test(f.trim()))) out.push(k); return out; };
const levelsWith = (cls, n, re) => { const out = []; for (let k = 1; k <= n; k++) if (re.test(String((progRow(cls, k) || [])[5]))) out.push(k); return out; };
const lastNum = (cls, n, re) => { let v = 0; for (let k = 1; k <= n; k++) { const m = re.exec(String((progRow(cls, k) || [])[5])); if (m) v = +m[1]; } return v; };
const colAt = (cls, col, n) => { const c = (CLS(cls).cols || {})[col]; return c && n > 0 ? c[Math.min(n, c.length) - 1] : ''; };
// Damage dice for a Small or Large creature from the class's own size table (brawler unarmed, sacred weapon)
function sizedDice(cls, col, n) {
  const med = colAt(cls, col, n); const sz = sizeNameNow(); if (!med || sz === 'Medium') return med;
  const row = (CLS(cls).size_dmg || []).find(r => n >= r[0] && n <= r[1]); if (!row) return med;
  return sz === 'Small' ? row[2] : sz === 'Large' ? row[3] : med;
}
// Feat-slot filters: allow(featRecord) -> true/false, with a label for the slot
const ALLOW = {
  combat: { txt: 'combat feat', ok: f => (f.ft || []).includes('Combat') },
  teamwork: { txt: 'teamwork feat', ok: f => (f.ft || []).includes('Teamwork') },
  list: (names, txt) => { const s = new Set(names.map(lc)); return { txt, ok: f => s.has(lc(f.n)) || s.has(lc(f.n.replace(/\s*\(.*\)$/, ''))), names }; },
};
// One slot per class level whose table text matches re: { key, lvl, why, allow }
function bonusFeatSlots(cls, n, re, why, prefix, allow, extra) {
  return levelsWith(cls, n, re).map(k => Object.assign({ key: prefix + k, lvl: charLevelOf(cls, k), why: typeof why === 'function' ? why(k) : why, allow: typeof allow === 'function' ? allow(k) : allow }, extra ? extra(k) : {}));
}
// Names from a list found in a text, in the order they first appear (whole words, case-insensitive)
/* Guide build-path choice text, e.g. "Hidden Battle God or Hidden World-Eater: War (or Tactics Subdomain) and Strength, or Good. Hidden Undeath Goddess also…".
   Returns the deity (first one named before a colon) and the first-choice text with alternatives and asides removed: "War and Strength". */
function choiceText(t) {
  t = String(t || ''); let deity = ''; const m = /^([^:.;]{1,40}):\s*([\s\S]*)$/.exec(t);
  if (m) { deity = m[1].split(/ or |,|\s\(/)[0].trim(); t = m[2]; } else { const d = /^([A-Z][\w'-]*(?: [A-Z][\w'-]*)?)(?= or | \(|[;,])/.exec(t); if (d) deity = d[1]; }
  const text = t.split(/[;]|\.(?:\s|$)|,\s*or\b/)[0].replace(/\([^)]*\)/g, ' ').replace(/\bor (?:its |the )?[A-Z][\w-]*(?: Subdomain| Domain)?/g, ' ').replace(/\s+/g, ' ').trim();
  return { deity, text, raw: t };
}
function namesIn(text, names, whole = true) {
  const t = lc(text); const hits = [];
  for (const n of names) { const k = lc(n); if (!k) continue; let i = -1, from = 0;
    while ((i = t.indexOf(k, from)) >= 0) { const ok = !whole || (!/[a-z0-9]/.test(t[i - 1] || ' ') && !/[a-z0-9]/.test(t[i + k.length] || ' ')); if (ok) { hits.push([i, -k.length, n]); break; } from = i + 1; } }
  return hits.sort((a, b) => a[0] - b[0] || a[1] - b[1]).filter((h, i, arr) => !arr.slice(0, i).some(p => h[0] >= p[0] && h[0] < p[0] - p[1])).map(h => h[2]);
}
const dieAvg = d => { const m = /^(\d+)d(\d+)$/.exec(String(d || '').trim()); return m ? m[1] * (+m[2] + 1) / 2 : 0; };
// Options in a class-options list (D.options[key]) by name, ignoring "(Ex)", " School", " Blessing" and case
const optKey = s => lc(String(s || '').replace(/\s*\((Ex|Su|Sp)\)/g, '').replace(/ (school|blessing|bloodline)$/i, ''));
const optFind = (key, n) => n ? (D.options[key] || []).find(x => optKey(x.n) === optKey(n)) || null : null;
/* Named powers in a domain, bloodline or blessing text: [{ n, lvl, text, uses }]. "3 + your Wisdom
   modifier" style uses are computed with the given modifiers. */
function powersIn(text, M) {
  const out = [];
  for (const m of String(text || '').matchAll(/(?:^|\n)([A-Z][^\n:(]{2,60}?) \((Ex|Su|Sp|minor|major)\): ([^\n]+(?:\n(?![A-Z][^\n:(]{2,60}? \((?:Ex|Su|Sp|minor|major)\):|[A-Z][a-z]+ [A-Z][a-z]+:)[^\n]*)*)/g)) {
    const t = m[3]; const lv = /^At (\d+)\w\w level/.exec(t) || (m[2] === 'major' ? [0, 10] : null);
    const u = /(\d+) \+ (?:your|his|her) (Intelligence|Wisdom|Charisma) modifier/.exec(t);
    out.push({ n: m[1].trim(), kind: m[2], lvl: lv ? +lv[1] : 1, text: t.trim(), uses: u && M ? +u[1] + M[ABIL_FULL[lc(u[2])]] : null });
  }
  return out;
}
// Weapon groups (fighter weapon training, EitR feats): group name -> weapon names
const WGROUPS = (() => { const m = {}; for (const g of D.options.wgroup || []) m[g.n] = g.text.replace(/^Source[^\n]*\n/, '').split(/,\s*/).map(x => lc(x).trim()).filter(Boolean); return m; })();
const groupsOf = weapon => { const w = lc(weapon).replace(/s$/, ''); return Object.keys(WGROUPS).filter(g => WGROUPS[g].some(x => x === w || x.replace(/s$/, '') === w)); };
// Which armor is worn: 'light' | 'medium' | 'heavy' | null, from gear names matching the armor tables
function armorWorn() {
  for (const g of C.gear) { if (g.off || g.forComp) continue; const base = String(g.item).replace(/^\+\d\s+/, '').replace(/\s*\(.*\)$/, '').replace(/^(mithral|darkwood|masterwork|adamantine) /i, '');
    const e = EQUIP.get(lc(base)) || EQUIP.get(lc(base.replace(/ armor$/i, ''))); if (e && /^armor-(light|medium|heavy)$/.test(e.g)) { const k = e.g.slice(6); return /mithral/i.test(g.item) ? (k === 'heavy' ? 'medium' : 'light') : k; } }
  return null;
}

// Weapon and armor proficiency: union over classes taken. Comes from the class text (build_data class_profs);
// a class module's `armor` list only adds proficiencies the text does not grant.
function profList() { const out = { simple: false, martial: false, list: [], armor: [] }; for (const [c] of heldClasses()) { const p = PROFS[c]; if (p) { out.simple = out.simple || p.simple; out.martial = out.martial || p.martial; out.list.push(...p.list); out.armor.push(...(p.armor || [])); } out.armor.push(...(rulesFor(c).armor || [])); } return out; }

// Proficiency feats a class already grants ("Shield Proficiency", "Armor Proficiency (Heavy)", "Martial Weapon Proficiency")
function profFeatHeld(n) {
  const k = lc(n); if (!/proficiency/.test(k)) return false; const pl = profList();
  if (/^tower shield/.test(k)) return pl.armor.includes('tower shield');
  if (/^shield proficiency/.test(k)) return pl.armor.some(a => /shield/.test(a));
  const am = /^(?:armor proficiency,? \(?(light|medium|heavy)|(light|medium|heavy) armor proficiency)/.exec(k); if (am) return pl.armor.includes((am[1] || am[2]) + ' armor');
  if (/^martial weapon proficiency/.test(k)) return pl.martial;
  if (/^simple weapon proficiency/.test(k)) return pl.simple || pl.martial;
  return false;
}
/* Archetypes are filed under the class they were written for (a.cls, lower case). An unchained class uses its original
   class's archetypes (MathFinder Unchained: they work when every feature the archetype changes still exists in the
   unchained class; the GM decides), so the Unchained Rogue picks from the rogue list, and so on. */
const archKey = cls => lc(cls).replace(/\s*\(unchained\)$/, '');
function archClasses(upTo = 20) { const s = new Set(heldClasses(upTo).map(([c]) => archKey(c))); s.add(archKey(C.cls)); if (gestaltOn()) s.add(archKey(C.cls2)); return s; }
const archFits = (a, set = archClasses()) => !a.cls || set.has(a.cls);
const archClassOf = a => a && a.cls ? (heldClasses(20).map(([c]) => c).find(c => lc(c) === a.cls) || heldClasses(20).map(([c]) => c).find(c => archKey(c) === a.cls) || Object.keys(D.classes).find(c => lc(c) === a.cls)) : null;
// an archetype written for the original class, used by an unchained class
const archBorrowed = a => { const c = archClassOf(a); return !!c && lc(c) !== a.cls; };
// Class features or archetypes that count as having a feat for prerequisites (build_data feats_counted),
// e.g. swashbuckler finesse counts as Weapon Finesse.
function featCounted(n, atLvl) {
  const k = lc(n); const hit = (x, cls) => lc(x.feat) === k && levelsIn(cls, atLvl) >= x.from;
  // counts_feats: "counts as having X"; grants_feats: "gains X as a bonus feat" (monk Improved Unarmed Strike, ...)
  for (const [cls] of heldClasses()) for (const x of [...(D.classes[cls].counts_feats || []), ...(D.classes[cls].grants_feats || [])]) if (hit(x, cls) && !(x.feature && replacedBy(x.feature))) return true;
  for (const an of C.archetypes) { const a = ARCH.get(lc(an)); const cls = archClassOf(a);
    if (cls) for (const x of a.counts_feats || []) if (hit(x, cls)) return true; }
  return false;
}
// A feat's "Proficient with X" prerequisite (X is an armor, a weapon, or "the selected weapon" already replaced by the
// feat's choice): true, false (armor or shield the character lacks) or null (cannot tell, e.g. no weapon chosen yet).
function proficientWith(x, hasF) {
  const t = lc(x), pl = profList();
  const kinds = [...t.matchAll(/tower shield|buckler|shield|(?:light|medium|heavy) armor/g)].map(m => m[0]);
  if (kinds.length) return kinds.every(a => pl.armor.includes(a) || hasF(a === 'tower shield' ? 'Tower Shield Proficiency' : a === 'shield' || a === 'buckler' ? 'Shield Proficiency' : 'Armor Proficiency (' + a.split(' ')[0] + ')') || hasF(a.split(' ')[0] + ' Armor Proficiency'));
  if (pl.list.some(p => t.includes(p)) || (pl.simple && /simple/.test(t)) || (pl.martial && /martial/.test(t))) return true;
  const e = EQUIP.get(t) || EQUIP.get(t.replace(/s$/, '')); const g = e && e.g || '';
  if (/unarmed strike|^ray$|^grapple$/.test(t) || (g === 'weapons-simple' && (pl.simple || pl.martial)) || (g === 'weapons-martial' && pl.martial) || (e && hasF('Exotic Weapon Proficiency (' + t + ')'))) return true;
  return null;
}
const classSummary = () => gestaltOn() ? [0, 1].map(s => sideClasses(s).map(([c, n]) => `${c} ${n}`).join(' / ')).join(' // ') : heldClasses().map(([c, n]) => `${c} ${n}`).join(' / ');
// Prestige class requirements, checked at the character level before entering. Returns small HTML.
function prestigeCheck(cls, before) {
  const req = CLS(cls).reqs || {}; const out = [];
  for (const [k, txt] of Object.entries(req)) {
    let ok = null;
    if (k === 'Skills') { const parts = [...String(txt).matchAll(/([A-Z][\w ()]+?) (\d+) ranks/g)]; if (parts.length) ok = parts.every(m => Math.min(before, ranksIn(m[1].trim())) >= +m[2]); }
    else if (k === 'Alignment' && /nonlawful/i.test(txt)) ok = C.alignment ? !/^L/i.test(C.alignment) : null;
    else if (k === 'Special' && /sneak attack \+(\d)d6/i.test(txt)) { const need = +/sneak attack \+(\d)d6/i.exec(txt)[1]; ok = sneakDice(before, collectEffects()).total >= need; }
    else if (k === 'Spells' && /arcane spell of (\d)\w\w level/i.test(txt)) { const need = +/arcane spell of (\d)/i.exec(txt)[1]; const ci = casterInfo(before); const top = ci ? (ci.SB.spd[ci.lv] || []).reduce((m, x, i) => x != null ? i + ci.SB.spd_from : m, -1) : -1; ok = ci && ci.kind === 'arcane' && top >= need ? (/mage hand/i.test(txt) ? null : true) : false; }
    out.push(`<div class="${ok === true ? 'ok' : ok === false ? 'bad' : 'warn'}">${ok === true ? '✓' : ok === false ? '✗' : '?'} ${esc(k)}: ${esc(txt)}</div>`);
  }
  return out.length ? `<details class="small"><summary>Requirements</summary>${out.join('')}</details>` : '';
}
