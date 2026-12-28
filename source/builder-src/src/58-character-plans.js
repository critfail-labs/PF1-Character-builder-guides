/* ---------- builds for one character of the Gambit table: they fill in what is still open ----------
   A profile (58-character-profiles.js) can have a `plan` in gambit-characters.json: what its builds have in common, and the builds.
     { cls, arch (the character it is for), raise (ability at 4th, 8th...), fcb, set: [[from level, path, value]], feats: { level: feat },
       traits, languages, skills: [name or [name, most ranks]] (most wanted first, else up to the character's level), spells: { spell level: [names, most wanted first] },
       comp: { guide: key of a companion guide (75-companion-guides.js: animal, feats, raises), tricks, skill }, items: [homebrew ids],
       builds: [{ id, n, text, best, bought: [feats for the bought slots], feats: { level: feat }, skills, spells }] }
   A build's own skills and spells come before the common ones. "Entangle (quickened)" is only prepared with the feat for it (PLAN_META).

   planFill() writes only where nothing stands, up to the level the character has now, and keeps a record of it:
     C.profile.fill = { build, level, items: [ids given], set: [[path, before, after]], add: [[path of a list, name]] }
   So the next build, or the same one after a level-up, first takes out what the last one put in (planTakeOut). What the player has
   changed since is not what the record says any more, so it is the player's and stays. Gear is never touched; the plan's items are
   homebrew that costs no gold, given once and left alone afterwards. The view: 74-character-plans-view.js. */
const PLAN_META = { quickened: 'Quicken Spell', persistent: 'Persistent Spell', dazing: 'Dazing Spell', extended: 'Extend Spell' };
const PLAN_ROOTS = new Set(['alignment', 'increases', 'fcb', 'skin', 'feats', 'bonusFeats', 'traits', 'languages', 'skills', 'comp', 'prepared']);
const planOf = () => (profileOf() || {}).plan || null;
const planBuild = id => ((planOf() || {}).builds || []).find(b => b.id === id);
/** Is the open character the one the plan is for? */
const planFits = P => levelsIn(P.cls) > 0 && (!P.arch || hasArch(P.arch));

/** From a save: only paths planFill() writes to. */
function cleanFill(x) {
  const id = safeId(x && x.build); if (!id) return null;
  const path = p => Array.isArray(p) && p.length <= 3 && PLAN_ROOTS.has(p[0]) && p.every(k => typeof k === 'string' && k.length < 80 && !/^(__proto__|constructor|prototype)$/.test(k));
  const plain = v => v == null || typeof v === 'string' || typeof v === 'number', rows = l => Array.isArray(l) ? l.slice(0, 400) : [];
  return { build: id, level: plainInt(x.level, 1, 20), items: rows(x.items).filter(i => safeId(i)),
    set: rows(x.set).filter(r => Array.isArray(r) && path(r[0]) && plain(r[1]) && plain(r[2])).map(r => r.slice(0, 3)), add: rows(x.add).filter(r => Array.isArray(r) && path(r[0]) && typeof r[1] === 'string').map(r => r.slice(0, 2)) };
}

/* ----- writing with a record ----- */
/** What holds the last step of a path; make: creates the objects on the way. */
const planHolder = (p, make) => p.slice(0, -1).reduce((o, k) => o == null ? o : o[k] == null && make ? (o[k] = {}) : o[k], C);
/** Nothing chosen yet; a word like "Undecided" typed into a slot says the same. */
const fillEmpty = v => v == null || /^\s*(undecided|not decided|open|tbd|\?+)?\s*$/i.test(v);
const fillName = x => x && typeof x === 'object' ? x.n : x; // traits are objects, the other lists hold names
class PlanRecord {
  constructor(build, items) { Object.assign(this, { build, level: C.level, items, set: [], add: [] }); }
  /** Sets a value; over: also over one that is there (skill ranks). */
  put(path, v, over = false) {
    const o = planHolder(path, true), k = path[path.length - 1]; if (!over && !fillEmpty(o[k])) return false;
    this.set.push([path, o[k] ?? null, v]); o[k] = v; return true;
  }
  push(path, x) { const o = planHolder(path, true), k = path[path.length - 1]; (o[k] = o[k] || []).push(x); this.add.push([path, fillName(x)]); }
}
/** Takes out what the last build put in, as far as it is still there. */
function planTakeOut() {
  const f = C.profile && C.profile.fill; if (!f) return; delete C.profile.fill;
  for (const [path, was, now] of f.set.slice().reverse()) { const o = planHolder(path), k = path[path.length - 1]; if (o == null || o[k] !== now) continue; if (was == null) delete o[k]; else o[k] = was; }
  for (const [path, n] of f.add.slice().reverse()) { const l = (planHolder(path) || {})[path[path.length - 1]]; if (!Array.isArray(l)) continue; const i = l.map(fillName).lastIndexOf(n); if (i >= 0) l.splice(i, 1); }
}

/* ----- the parts ----- */
/** Ranks that are left go to the most wanted skills. Background ranks pay for background skills first, as everywhere (rankUse, 30-calc.js). */
function planSkills(rec, wanted) {
  const room = () => { R = calc(); return { normal: R.ranksAvail.total - R.ranksUsed, bg: R.ranksAvail.bg - R.bgUsed }; }, before = { ...C.skills }, names = new Set(allSkillNames());
  for (const [n, most] of wanted) { const left = room(), can = Math.max(0, left.normal) + (isBgSkill(n) ? Math.max(0, left.bg) : 0), was = +C.skills[n] || 0, add = Math.min(Math.min(C.level, most) - was, can); if (add > 0 && names.has(n)) rec.put(['skills', n], was + add, true); }
  return wanted.map(x => x[0]).filter((n, i, l) => l.indexOf(n) === i && (+C.skills[n] || 0) > (+before[n] || 0)).map(n => `${n} ${C.skills[n]}`);
}
/** Feats for the open slots: the bought ones for bought slots, the others at their level, or later when that slot is taken. Returns { got, left }. */
function planFeats(rec, P, B) {
  const got = [], legal = (n, s) => n && !hasFeat(n) && !checkFeat(n, s.lvl, s).bad.length, bought = B.bought.filter(n => !hasFeat(n));
  const list = Object.entries({ ...P.feats, ...B.feats }).filter(([l]) => +l <= C.level).sort((a, b) => a[0] - b[0]).map(x => x[1]);
  const open = featSlots().filter(s => s.bonus != null ? C.bonusFeats[s.bonus].bought && fillEmpty(C.bonusFeats[s.bonus].n) : /^c\d+$/.test(s.key) && !C.feats[s.key]);
  for (const s of open.sort((a, b) => a.lvl - b.lvl || (a.bonus != null) - (b.bonus != null))) { // by level: a feat can ask for the ones before it
    const own = s.bonus != null ? bought : [P.feats[s.lvl] || B.feats[s.lvl], ...list], n = own.find(n => legal(n, s)); if (!n) continue;
    rec.put(s.bonus != null ? ['bonusFeats', String(s.bonus), 'n'] : ['feats', s.key], n); got.push(n);
  }
  return { got, left: [...bought, ...list.filter(n => Object.values(B.feats).includes(n))].filter(n => !hasFeat(n)) };
}
/** The spells to prepare: what is wanted and not prepared yet, until the slots of each level are full. */
function planSpells(rec, P, B) {
  const out = [], can = n => { const m = /\((\w+)\)$/.exec(n); return !m || !PLAN_META[m[1]] || hasFeat(PLAN_META[m[1]]); };
  for (const K of (R.casterCalc || []).filter(k => k.ci.cls === P.cls)) withCaster(K, () => {
    if (SB.spont) return; const book = spellBook();
    for (const s of Object.keys(K.spd).filter(s => typeof K.spd[s].total === 'number' && scoreAllows(K, s))) {
      const own = ((B.spells || {})[s] || []).filter(can), rest = (P.spells[s] || []).filter(can); // the common list goes on where the build's own ends
      const wanted = [...own]; for (const n of rest) if (wanted.filter(x => x === n).length < rest.filter(x => x === n).length) wanted.push(n);
      const had = (book[s] || []).slice(), new_ = []; for (const n of wanted) { const i = had.indexOf(n); if (i >= 0) had.splice(i, 1); else new_.push(n); }
      for (let i = 0; new_.length && (book[s] || []).length < K.spd[s].total; i++) { rec.push([spellBookKey(), s], new_[i % new_.length]); out.push(new_[i % new_.length]); }
    }
  });
  return out;
}
/** The companion: the guide's animal where none is chosen, and its open feats, raises, skills and tricks. Another animal stays as it is. */
function planCompanion(rec, P) {
  const g = companionGuides().find(x => x.key === P.comp.guide), out = []; if (!g || C.bond !== 'companion') return out; const B = g.builds[0];
  if (rec.put(['comp', 'kind'], B.on)) out.push(B.on); if (C.comp.kind !== B.on) return out;
  R = calc(); const c = R.comp; if (!c || c.none) return out;
  for (const [l, a] of Object.entries(B.raises)) if (+l <= c.eff && c.incLv.includes(+l) && rec.put(['comp', 'incs', l], a)) out.push(`+1 ${a} (${l})`);
  for (const [l, n] of B.feats) if (l <= c.eff && (C.comp.feats || []).length < c.feats && !(C.comp.feats || []).includes(n)) { rec.push(['comp', 'feats'], n); out.push(n); }
  if (rec.put(['comp', 'skills'], `${P.comp.skill} ${c.skills}`)) out.push(C.comp.skills); if (rec.put(['comp', 'tricks'], P.comp.tricks)) out.push('tricks');
  return out;
}

/** Fills what is open with a build, in the place of what an earlier one put in. Returns { picks: for picksList(), left: feats without a slot }. */
function planFill(id) {
  const P = planOf(), B = planBuild(id); if (!P || !B || !planFits(P)) return null;
  const given = ((C.profile.fill || {}).items || []).filter(i => P.items.includes(i)); planTakeOut();
  const rec = new PlanRecord(id, given), picks = [], tell = (label, n) => { if (n.length) picks.push({ label, n }); };
  for (const [from, path, v] of P.set) if (from <= C.level) rec.put(path.split('.'), v);
  for (let l = 4; l <= C.level; l += 4) rec.put(['increases', String(l)], P.raise);
  for (let l = 1; l <= C.level; l++) rec.put(['fcb', String(l)], P.fcb);
  tell('Other choices', rec.set.filter(([p]) => p[0] !== 'fcb').map(([p, , v]) => `${p[0] === 'increases' ? `ability raise at ${p[1]}` : p[0] === 'skin' ? `skinshaping ${p[2] ? `at ${p[2]}` : p[1]}` : p[0]}: ${v}`));
  const traits = []; for (const n of P.traits) { const had = C.traits.length, t = traitSummary(); if (t.n >= t.of) break; takeTrait(n); if (C.traits.length === had) continue; const x = C.traits.pop(); rec.push(['traits'], x); if (traitIssues(had).some(i => i.lvl === 'bad')) { C.traits.pop(); rec.add.pop(); } else traits.push(n); }
  tell('Skill ranks', planSkills(rec, [...(B.skills || []), ...P.skills].map(x => Array.isArray(x) ? x : [x, C.level])));
  const F = planFeats(rec, P, B); tell('Feats', F.got); tell('Trait', traits);
  const langs = []; for (const n of P.languages) { const L = languagesNow(); if (!L.open) break; if (hasLang(L.known, n) || !L.slots.some(s => !s.opt && !s.n && langFits(s, n))) continue; rec.push(['languages'], n); langs.push(n); } tell('Languages', langs);
  R = calc(); tell('Spells prepared', planSpells(rec, P, B)); tell('Companion', planCompanion(rec, P));
  hbSync(); const items = P.items.filter(i => !given.includes(i)).map(i => HBP.byId.get(i)).filter(Boolean); rec.items = [...given, ...items.map(e => e.id)];
  tell('Added to the gear', items.filter(e => !hbIsOn(e)).map(e => { hbToggle(e.id, true); return e.n; }));
  C.profile.fill = { ...rec }; return { picks, left: F.left };
}
