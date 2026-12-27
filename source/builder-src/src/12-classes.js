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
/* Alternate classes are versions of another class. A character can have only one version (Ultimate Combat, "Alternate Classes"). */
const VERSION_OF = { Antipaladin: 'Paladin', Ninja: 'Rogue', Samurai: 'Cavalier' };
const classRoot = c => { const base = c.replace(/ \(Unchained\)$/, ''); return VERSION_OF[base] || base; };
function ensureLevels(c = C) {
  for (const [k, main] of [['classLevels', c.cls], ['classLevels2', c.cls2]]) {
    if (!Array.isArray(c[k])) c[k] = [];
    c[k].length = Math.min(c[k].length, 20);
    if (k === 'classLevels2' && !gestaltOn(c)) continue;
    const next = c[k].find(x => D.classes[x] && classRoot(x) === classRoot(main || '')) || main; // a guide's Rogue made with the Unchained one stays that
    for (let i = 0; i < c.level; i++) if (!c[k][i] || !D.classes[c[k][i]]) c[k][i] = next;
  }
  foldBgRanks(c); // 38-optional-rules.js
}
const clsAt = (l, side = 0) => side ? (C.classLevels2 && C.classLevels2[l - 1]) || C.cls2 : (C.classLevels && C.classLevels[l - 1]) || C.cls;
// the different classes taken at character level l (one, or two with gestalt)
function classesAt(l) { const a = clsAt(l); if (!gestaltOn()) return [a]; const b = clsAt(l, 1); return a === b ? [a] : [a, b]; }
const tookClass = (cls, l) => clsAt(l) === cls || (gestaltOn() && clsAt(l, 1) === cls);
function levelsTaken(cls, upTo = C.level) { let n = 0; for (let l = 1; l <= upTo; l++) if (tookClass(cls, l)) n++; return n; }
// the level a class's features are at: levels taken, plus those an evangelist's aligned class gives (35-prestige.js)
const levelsIn = (cls, upTo = C.level) => FRAME ? framed(`in ${upTo} ${cls}`, () => levelsNow(cls, upTo)) : levelsNow(cls, upTo);
const levelsNow = (cls, upTo) => cls === VMC ? (vmcClass() ? upTo : 0) : cls === SOUL_CLASS ? upTo : levelsTaken(cls, upTo) + alignedLevels(cls, upTo); // VMC: 66-variant-multiclass.js; SOUL_CLASS: 57-soul-orthodoxy.js
const charLevelTaken = cls => { for (let l = 1; l <= C.level; l++) if (classesAt(l).includes(cls)) return l; return null; };
// [[class, levels]] in the order first taken (both sides with gestalt)
function heldClasses(upTo = C.level) { return FRAME ? framed('held ' + upTo, () => heldNow(upTo)).slice() : heldNow(upTo); }
function heldNow(upTo) { const m = new Map(); for (let l = 1; l <= upTo; l++) for (const c of classesAt(l)) m.set(c, (m.get(c) || 0) + 1); return [...m.entries()]; }
// the same with the level each class's features are at
const featureClasses = (upTo = C.level) => heldClasses(upTo).map(([c]) => [c, levelsIn(c, upTo)]);
// [[class, levels]] of one gestalt side
function sideClasses(side, upTo = C.level) { const m = new Map(); for (let l = 1; l <= upTo; l++) { const c = clsAt(l, side); m.set(c, (m.get(c) || 0) + 1); } return [...m.entries()]; }
// The class level that character level l is on a side, e.g. 5 -> ['Arcane Trickster', 1]
function classLevelAt(l, side = 0) { const c = clsAt(l, side); return [c, levelsIn(c, l)]; }
// Character level at which a class reaches level n (or null)
function charLevelOf(cls, n) { // the first level l with levelsIn(cls, l) >= n, counted along the way
  let taken = 0; for (let l = 1; l <= C.level; l++) { if (tookClass(cls, l)) taken++; if ((cls === VMC || cls === SOUL_CLASS ? levelsIn(cls, l) : taken + alignedLevels(cls, l)) >= n) return l; } return null;
}
const progRow = (cls, n) => { const c = CLS(cls); return c && n > 0 ? c.prog[Math.min(n, c.prog.length) - 1] : null; };
// Base attack and base saves add up across classes (Core Rulebook multiclassing). Gestalt: each side adds up
// on its own and the better side counts for each number; out.sides keeps both for the breakdowns.
function baseOf(held) {
  if (optOn('frac')) return fracBase(held); // optional rule (38-optional-rules.js)
  const out = { bab: 0, fort: 0, ref: 0, will: 0 };
  for (const [c, n] of held) { const r = progRow(c, n); if (!r) continue; out.bab += classBase(c, n, 'bab', BAB_FULL[c] && BAB_FULL[c]() ? n : r[1]); out.fort += classBase(c, n, 'fort', r[2]); out.ref += classBase(c, n, 'ref', r[3]); out.will += classBase(c, n, 'will', r[4]); } // with archetypes: 33-archetype-bonuses.js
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
const hdAt = l => Math.max(...classesAt(l).map(classHd));
const skpAt = l => Math.max(...classesAt(l).map(classSkp));
// Features of every class level up to character level `upTo`: [{ l, cls, n, text }]
function featuresUpTo(upTo = C.level) {
  const out = [];
  for (let l = 1; l <= upTo; l++) for (const c of classesAt(l)) {
    const add = cls => { const n = levelsIn(cls, l), r = progRow(cls, n); if (r) out.push({ l, cls, n, text: String(r[5] || '') }); };
    add(c); if (ALIGNED[c]) { const a = alignedClass(c); if (a && levelsIn(a, l) > levelsIn(a, l - 1)) add(a); }
  }
  return out;
}

/* Spellcasting. Prestige classes whose table says "+1 level of existing (arcane|divine) spellcasting class" add to a
   casting class's spells per day and caster level. Data: adv, one entry per class level: "any", "arcane", "divine",
   "both" (one arcane and one divine class, Mystic Theurge) or named classes ("class:witch", "class:cleric|paladin").
   Each such level goes to the first casting class it fits; CLASS_RULES[x].advances(n, kind) can override that for a class.
   lv is the class-table level for spells per day; cl is the caster level (cl_off: paladin, antipaladin and ranger have
   level - 3, as their text says; a class without spells yet has none).
   Up to three casting classes (MAX_CASTERS) each cast on their own, idx 0 to 2, in the order first taken.
   Gestalt: each side with a casting class has its own caster (casterInfos gives one per side, idx 0 or 1). A
   prestige class on a side with no caster of its own adds to the other side's caster. */
const ARCANE_LISTS = new Set(['bard', 'wizard', 'sorcerer', 'magus', 'witch', 'summoner', 'summoner (unchained)', 'arcanist', 'skald', 'bloodrager']);
// psychic spells are neither arcane nor divine, so "+1 level of arcane spellcasting class" gives these classes nothing
const PSYCHIC_LISTS = new Set(['occultist', 'psychic', 'mesmerist', 'medium', 'spiritualist']);
const MAX_CASTERS = 3; // spell books stored per character: spells/prepared, spells2/prepared2 and spells3/prepared3 (storeKeys)
// a casting class held for n levels, before prestige classes: { cls, SB, kind, lv, off, parts }
function casterStart([c, taken], idx, upTo = C.level) {
  const n = taken + alignedLevels(c, upTo), SB = castingOf(c), off = SB.cl_off || 0; // with its archetypes' changes (14-casting-archetypes.js)
  return { cls: c, SB, idx, kind: SB.castKind || (PSYCHIC_LISTS.has(SB.list) ? 'psychic' : ARCANE_LISTS.has(SB.list) ? 'arcane' : 'divine'), lv: n, off, parts: [{ src: c + (off ? ` (level ${n} − ${off})` : ''), v: n - off }] };
}
// the casters (of those given) that one adv entry adds a level to
function advTargets(entry, casters) {
  const first = f => casters.filter(f).slice(0, 1);
  if (!entry) return [];
  if (entry === 'any') return first(() => true);
  if (entry === 'both') return [...first(x => x.kind === 'arcane'), ...first(x => x.kind === 'divine')];
  if (entry.startsWith('class:')) { const named = entry.slice(6).split('|'); return first(x => named.includes(archKey(x.cls))); }
  return first(x => x.kind === entry);
}
// spellcasting levels that follow a pick of the prestige class: a Gray Corsair's gray focus (every even level), a Living Monolith's ib stone (from 2nd), a Genie Binder's genie mastery (3rd)
const PICKED_ADV = {
  'Gray Corsair': n => { const f = pickedFor('Gray Corsair', 'focus')[0]; return Array.from({ length: n }, (_, i) => i % 2 && f ? 'class:' + archKey(f) : null); },
  'Living Monolith': n => Array.from({ length: n }, (_, i) => i > 0 && pickedFor('Living Monolith', 'stone')[0] === 'Ib stone' ? 'any' : null),
  'Genie Binder': n => (CLS('Genie Binder').adv || []).slice(0, n).map((e, i) => i === 2 && pickedFor('Genie Binder', 'mastery')[0] !== 'Genie minion' ? 'any' : e),
};
function addPrestige([c, n], casters) {
  const r = CLASS_RULES[c], own = casters.filter(x => x.cls !== c), add = new Map();
  if (r && r.advances) { for (const x of own.slice(0, 1)) add.set(x, r.advances(n, x.kind) || 0); }
  else for (const e of (PICKED_ADV[c] ? PICKED_ADV[c](n) : CLS(c).adv || []).slice(0, n)) for (const x of advTargets(e, own)) add.set(x, (add.get(x) || 0) + 1);
  for (const [x, v] of add) if (v) { x.lv += v; x.parts.push({ src: c + ' (adds spellcasting)', v }); }
}
function casterInfos(upTo = C.level) {
  const done = l => l.map(x => { const lv = Math.min(x.lv, 20), active = !!(x.SB.spd[lv] || []).some(v => v != null);
    return { cls: x.cls, SB: x.SB, kind: x.kind, lv, cl: active ? lv - x.off : 0, parts: active ? x.parts : [{ src: x.cls + ' (no spells yet)', v: 0 }], idx: x.idx, active }; });
  if (!gestaltOn()) { // multiclass: each casting class casts on its own
    const held = heldClasses(upTo), casters = held.filter(([c]) => castingOf(c).cast).slice(0, MAX_CASTERS).map((h, i) => casterStart(h, i, upTo));
    for (const h of held) addPrestige(h, casters);
    return done(casters); }
  const sides = [0, 1].map(s => sideClasses(s, upTo)), casters = sides.map((h, s) => h.filter(([c]) => castingOf(c).cast).slice(0, 1).map(x => casterStart(x, s, upTo)));
  sides.forEach((h, s) => { for (const x of h) addPrestige(x, casters[s].length ? casters[s] : casters[1 - s]); });
  const seen = new Set(); return done(casters.flat()).filter(x => !seen.has(x.cls) && seen.add(x.cls));
}
const casterInfo = (upTo = C.level) => casterInfos(upTo)[0] || null;

/* Class rules. Each class in CLASS_RULES adds what is special about it (src/60-64). A class without a module gets
   genericRules: bonus and teamwork feat slots read from its table, plus the feat picks in CLASS_FEAT_PICKS.
   Class choices (CLASS_CHOICES, 66-class-choices.js) apply to every class: hookAll adds them. */
// Feats a class table grants under a feature's own name (not "bonus feat"): { re, why, fixed? | allow?, noPrereq? }
const CLASS_FEAT_PICKS = {
  'Gunslinger': [{ re: /^gunsmith$/i, why: 'Gunslinger 1: gunsmith', fixed: 'Gunsmithing', repl: 'gunsmith' }],
  'Cavalier': ['tactician', 'greater tactician', 'master tactician'].map((f, i) => ({ re: new RegExp(`^${f}$`, 'i'), why: `Cavalier ${[1, 9, 17][i]}: ${f}`, allow: () => ALLOW.teamwork, repl: f })),
  'Alchemist': [{ re: /^throw anything$/i, why: 'Alchemist 1: Throw Anything', fixed: 'Throw Anything', repl: 'throw anything' }],
  'Hunter': [{ re: /^precise companion$/i, why: 'Hunter 2: precise companion', allow: () => ALLOW.list(['Precise Shot', 'Outflank'], 'Precise Shot or Outflank'), noPrereq: true, repl: 'precise companion' }],
};
const GENERIC = {};
function genericRules(c) {
  return GENERIC[c] || (GENERIC[c] = {
    generic: true,
    featSlots(n) {
      const id = c.replace(/\W/g, ''), combatOnly = /combat feat/i.test(String((progRow(c, 1) || [])[5])) ? { allow: ALLOW.combat } : {}; // which feats fit: 35-class-bonus-feats.js, 35-prestige-feats.js
      const picks = (CLASS_FEAT_PICKS[c] || []).filter(p => !(p.repl && replacedBy(p.repl)));
      return [...bonusFeatSlots(c, noBaseBonusFeats(c) ? 0 : n, /\b(bonus (combat )?feat|bloodline feat)\b/i, k => `${c} ${k}: bonus feat`, 'g' + id + '_', null, k => ({ ...combatOnly, ...classBonusFeat(c, k) })),
        ...archetypeBonusLevels(c, n).map(({ a, k }) => Object.assign({ key: `ga${id}_${k}`, lvl: charLevelOf(c, k), why: `${a} ${k}: bonus feat` }, classBonusFeat(c, k))),
        ...bonusFeatSlots(c, replacedBy('teamwork feat') ? 0 : n, /\bteamwork feat\b/i, k => `${c} ${k}: teamwork feat`, 't' + id + '_', ALLOW.teamwork),
        ...picks.flatMap((p, i) => levelsWithFeature(c, n, p.re).slice(0, 1).map(k => Object.assign({ key: 'p' + id + i, lvl: charLevelOf(c, k), why: p.why }, p.fixed ? { fixed: p.fixed } : { allow: p.allow(), noPrereq: !!p.noPrereq }))),
        ...prestigeFeatSlots(c, n),
        ...classGivenFeats(c, n, picks.map(p => p.fixed || ''))];
    },
  });
}
const rulesFor = c => CLASS_RULES[c] || genericRules(c);
// featureClasses and the second class of variant multiclassing: everything that has hooks and picks
const pickClasses = (upTo = C.level) => vmcClass() ? [...featureClasses(upTo), [VMC, upTo]] : featureClasses(upTo);
// Class rules modules for every class held, with that class's level: [[rules, level, className]]
function CRS() { return pickClasses().map(([c, n]) => [rulesFor(c), n, c]); }
// Calls a hook on every class held: the class module's own, then the class choices layer (CHOICE_HOOKS, 66-class-choices.js)
function hookAll(name, call) {
  const out = []; for (const [r, n, c] of CRS()) { if (typeof r[name] === 'function') out.push(call(r[name].bind(r), n, c)); if (CHOICE_HOOKS[name]) out.push(call(CHOICE_HOOKS[name](c), n, c)); }
  return out;
}

/* Helpers shared by class modules: features read from the class table (progression text). */
// class levels whose table row has a feature matching re (each comma-separated feature tested on its own); picks an archetype
// takes away (takenAt, 30-calc.js) are left out
const rowFeatures = (cls, k, all) => String((progRow(cls, k) || [])[5] || '').split(/,\s*/).map(f => f.trim()).filter(f => all || !takenAt(cls, f, k));
const levelsWithFeature = (cls, n, re) => { const out = []; for (let k = 1; k <= n; k++) if (rowFeatures(cls, k).some(f => re.test(f))) out.push(k); return out; };
const levelsWith = (cls, n, re) => { const out = []; for (let k = 1; k <= n; k++) if (re.test(rowFeatures(cls, k).join(', '))) out.push(k); return out; };
const lastNum = (cls, n, re) => { let v = 0; for (let k = 1; k <= n; k++) { const m = re.exec(String((progRow(cls, k) || [])[5])); if (m) v = +m[1]; } return v; };
const colAt = (cls, col, n) => { const c = (CLS(cls).cols || {})[col]; return c && n > 0 ? c[Math.min(n, c.length) - 1] : ''; };
// Damage dice for a Small or Large creature from the class's own size table (brawler unarmed, sacred weapon)
function sizedDice(cls, col, n, size = sizeNameNow()) {
  const med = colAt(cls, col, n), sz = size; if (!med || sz === 'Medium') return med;
  const row = (CLS(cls).size_dmg || []).find(r => n >= r[0] && n <= r[1]); if (!row) return med;
  return sz === 'Small' ? row[2] : sz === 'Large' ? row[3] : med;
}
// Feat-slot filters: allow(featRecord) -> true/false, with a label for the slot
const ALLOW = {
  combat: { txt: 'combat feat', ok: f => (f.ft || []).includes('Combat') },
  teamwork: { txt: 'teamwork feat', ok: f => (f.ft || []).includes('Teamwork') },
  /** A list of feats; "Skill Focus (Perception)" on it allows that choice only. ok(feat, name as written). */
  list: (names, txt) => { const plain = n => lc(n).replace(/[()[\]]/g, ' ').replace(/\s+/g, ' ').trim(), s = new Set(names.map(plain)), bases = new Set(names.map(n => plain(n.replace(/\s*\(.*$/, ''))));
    return { txt, names, ok: (f, name = '') => { const base = plain(f.n.replace(/\s*\(.*$/, '')); return s.has(plain(f.n)) || s.has(base) || (/\(/.test(name) ? s.has(plain(name)) : bases.has(base)); } }; },
};
// One slot per class level whose table text matches re: { key, lvl, why, allow }
function bonusFeatSlots(cls, n, re, why, prefix, allow, extra) {
  return levelsWith(cls, n, re).map(k => Object.assign({ key: prefix + k, lvl: charLevelOf(cls, k), why: typeof why === 'function' ? why(k) : why, allow: typeof allow === 'function' ? allow(k) : allow }, extra ? extra(k) : {}));
}
// Names from a list found in a text, in the order they first appear (whole words, case-insensitive)
/* Guide build-path choice text, e.g. "<god> or <god>: War (or Tactics Subdomain) and Strength, or Good. <god> also…".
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
/** An option of a list by name. Each list is indexed once; a list that grew (62-rogue-arcane.js) is indexed again. */
const OPT_INDEX = new WeakMap();
function optFind(key, n) {
  const list = D.options[key]; if (!n || !list) return null;
  let at = OPT_INDEX.get(list); if (!at || at.size !== list.length) { at = { size: list.length, by: new Map() }; for (const x of list) { const k = optKey(x.n); if (!at.by.has(k)) at.by.set(k, x); } OPT_INDEX.set(list, at); }
  return at.by.get(optKey(n)) || null;
}
/* Named powers in a domain, bloodline or blessing text: [{ n, lvl, text, uses }]. "3 + your Wisdom
   modifier" style uses are computed with the given modifiers. */
const POWER_HEAD = '[A-Z][^\\n:(]{2,60}?(?: \\((?:Ex|Su|Sp|minor|major)\\):|:(?= (?:Starting |Beginning )?[Aa]t \\d+\\w\\w level))'; // a few powers name no type: "Spontaneous Generation: At 3rd level..."
const POWER_RE = new RegExp(`(?:^|\\n)(${POWER_HEAD}) ([^\\n]+(?:\\n(?!${POWER_HEAD}|[A-Z][a-z]+ [A-Z][a-z]+:)[^\\n]*)*)`, 'g');
/** Powers whose text names their level only after a sentence of its own. */
const POWER_FROM = { 'Combat Precognition': 3 };
function powersIn(text, M) {
  return [...String(text || '').matchAll(POWER_RE)].map(([, head, t]) => {
    const [, n, kind] = /^(.*?)(?: \((\w+)\))?:$/.exec(head), lv = /^(?:Starting |Beginning )?[Aa]t (\d+)\w\w level/.exec(t) || (kind === 'major' ? [0, 10] : null);
    const u = /(\d+) \+ (?:your|his|her) (Intelligence|Wisdom|Charisma) modifier/.exec(t);
    return { n: n.trim(), kind, lvl: lv ? +lv[1] : POWER_FROM[n.trim()] || 1, text: t.trim(), uses: u && M ? +u[1] + M[ABIL_FULL[lc(u[2])]] : null };
  });
}
// Weapon groups (fighter weapon training, EitR feats): group name -> weapon names
const WGROUPS = (() => { const m = {}; for (const g of D.options.wgroup || []) m[g.n] = g.text.replace(/^Source[^\n]*\n/, '').split(/,\s*/).map(x => lc(x).trim()).filter(Boolean); return m; })();
const groupsOf = weapon => { const w = lc(weapon).replace(/s$/, ''); return Object.keys(WGROUPS).filter(g => WGROUPS[g].some(x => x === w || x.replace(/s$/, '') === w)); };
const ARMOR_NAMES = (() => { const m = new Map(); for (const e of D.equipment) if (/^armor-(light|medium|heavy)$/.test(e.g || '')) m.set(lc(e.n).replace(/ armor$/, ''), e.g.slice(6)); return m; })();
/** Weight of the armor a gear row is: 'light' | 'medium' | 'heavy', or null when it isn't body armor. Reads the armor
    table's names ("+1 mithral breastplate", "+2 spiked full plate"), or what a named magic armor is (Celestial Armor). Mithral counts one category lighter,
    but not for proficiency: asMade gives the weight it was made in, which is what the wearer has to be proficient with. */
function armorTypeOf(g, asMade) {
  const own = armorOfItem(g.item); if (!own) return armorTypeNamed(g.item, g.effects, asMade);
  if (asMade && /mithral/i.test(own.b) && !/elven chain/i.test(g.item)) return armorTypeNamed(own.b, '', true); // elven chain is light armor in all ways
  return own.cat || armorTypeNamed(own.b, '');
}
/** The same by the armor table's names alone. A named armor's base (arm.b) comes here, not back to armorTypeOf: the base of
    "Adamantine Breastplate" is an adamantine breastplate, so it would go round for ever. */
function armorTypeNamed(item, effects, asMade) {
  const lighter = (w, txt) => !asMade && /mithral/i.test(txt) ? (w === 'heavy' ? 'medium' : 'light') : w;
  const words = lc(item).replace(/\s*\(.*\)$/, '').replace(/ armor$/, '').replace(/^\+\d\s+/, '').replace(/^(mithral|darkwood|masterwork|adamantine) /, '').split(/\s+/);
  let w = ARMOR_NAMES.get(words.join(' ')); if (w) return lighter(w, item);
  if (!/\bac armor\b/i.test(effects || '')) return null; // no armor bonus: "boots of elven leather" isn't leather armor
  for (let i = 1; i < words.length; i++) { w = ARMOR_NAMES.get(words.slice(i).join(' ')); if (w) return lighter(w, item); }
  return null;
}
/** Which armor is worn: 'light' | 'medium' | 'heavy' | null. asMade: for proficiency (see armorTypeOf). */
function armorWorn(asMade) {
  for (const g of C.gear) { if (g.off || g.forComp) continue; const w = armorTypeOf(g, asMade); if (w) return w; }
  return null;
}

// Weapon and armor proficiency: union over classes taken (classProf, 13-prof-archetypes.js). Comes from the class text
// (build_data class_profs); a class module's `armor` list only adds proficiencies the text does not grant.
function profList() { const own = classProfs(); return { simple: own.some(p => p.simple), martial: own.some(p => p.martial), armor: [...new Set(own.flatMap(p => [...p.armor]))] }; }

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
function archClasses(upTo = 20) { return framed('arch classes ' + upTo, () => archClassesNow(upTo)); }
function archClassesNow(upTo) { const s = new Set(heldClasses(upTo).map(([c]) => archKey(c))); s.add(archKey(C.cls)); if (gestaltOn()) s.add(archKey(C.cls2)); return s; }
// a.uc: written for the unchained class only (lower case), filed with the others of that class
const archFits = (a, set = archClasses()) => !a.cls || (set.has(a.cls) && (!a.uc || [C.cls, gestaltOn() && C.cls2, ...heldClasses(20).map(([c]) => c)].some(c => c && lc(c) === a.uc)));
const archClassOf = a => a && a.cls ? (heldClasses(20).map(([c]) => c).find(c => lc(c) === (a.uc || a.cls)) || heldClasses(20).map(([c]) => c).find(c => archKey(c) === a.cls) || Object.keys(D.classes).find(c => lc(c) === a.cls)) : null;
// an archetype written for the original class, used by an unchained class
const archBorrowed = a => { const c = archClassOf(a); return !!c && lc(c) !== (a.uc || a.cls); };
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
/** The base class that gives this feat outright ("Brawler"), or '': no slot should be spent on it. With The Elephant in the
    Room on, Improved Unarmed Strike from a class is Unarmed Combatant. */
function featGivenBy(n, atLvl) {
  const names = [lc(n)]; if (eitrOn() && names[0] === 'unarmed combatant') names.push('improved unarmed strike');
  const hit = heldClasses().find(([cls]) => D.classes[cls].kind !== 'prestige' && (D.classes[cls].grants_feats || []).some(x => names.includes(lc(x.feat)) && levelsIn(cls, atLvl) >= x.from && !(x.feature && replacedBy(x.feature))));
  return hit ? hit[0] : '';
}
// A feat's "Proficient with X" prerequisite (X is an armor, a weapon, or "the selected weapon" already replaced by the
// feat's choice): true, false (armor or shield the character lacks) or null (cannot tell, e.g. no weapon chosen yet).
function proficientWith(x, hasF) {
  if (groupNamed(x)) return WGROUPS[groupNamed(x)].some(w => proficientWith(w, hasF)) || null; // Elephant in the Room: any weapon of the group
  const t = lc(x), pl = profList();
  const kinds = [...t.matchAll(/tower shield|buckler|shield|(?:light|medium|heavy) armor/g)].map(m => m[0]);
  if (kinds.length) return kinds.every(a => pl.armor.includes(a) || hasF(a === 'tower shield' ? 'Tower Shield Proficiency' : a === 'shield' || a === 'buckler' ? 'Shield Proficiency' : 'Armor Proficiency (' + a.split(' ')[0] + ')') || hasF(a.split(' ')[0] + ' Armor Proficiency') || hasF('Armor Proficiency, ' + cap(a.split(' ')[0])));
  if ((pl.simple && /simple/.test(t)) || (pl.martial && /martial/.test(t))) return true;
  if (/unarmed strike|^ray$|^grapple$/.test(t) || (/^bombs?$/.test(t))) return true;
  const e = EQUIP.get(t) || EQUIP.get(t.replace(/s$/, '')); if (!e || !e.prof) return null;
  const knows = hasF('Exotic Weapon Proficiency (' + t + ')') || weaponProf(e); // true, false, or null when the builder can't tell
  return knows === false && levelsIn('Medium') ? null : knows; // a champion spirit knows every martial weapon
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
