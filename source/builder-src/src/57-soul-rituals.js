/* ---------- ritual paths and soul jars (Gambit house rules) ----------
   Besides the starting soul (the soul kind picked on the SoulKind tab) a character goes down up to two ritual paths, each the path
   of a soul kind with ten rituals, and stores the souls they cost in jars.
     C.souls = { paths  two of { kind: soul kind id or '', level: rituals done, 0 to 10 }
                 jars   how many jars, 1 to 5
                 slots  what is in them: five jars of four, each a soul kind id, SOUL_OTHER or '' (empty) }
   Fewer jars keep what was in the others: it only doesn't count until the jar is back.
   The table's rules are the constants and ritualCost()/ritualMajor() below; this file shows nothing, the view is
   74-soul-rituals-view.js. */
const RITUALS = 10, SOUL_PATHS = 2, SOUL_JARS = 5, JAR_SLOTS = 4;
/** Souls of the path's own kind every ritual needs; the rest can be of any kind. */
const RITUAL_OWN = 2;
/** The first ritual costs 3 souls, each later one 1 more. */
const ritualCost = n => n + 2;
/** Every third ritual is a major one: best paid with souls of the path's kind only. That is advice, not a rule. */
const ritualMajor = n => n % 3 === 0;
/** Whether both paths count together for the price (the third ritual of a character costs 5, whatever its path); false: each path on its own. */
const RITUALS_SHARED = false; // when true, the marks on the squares of 74-soul-rituals-view.js need the same count
/** A soul that is none of the kinds in the list. It counts, but for no path. */
const SOUL_OTHER = 'other';

const ritualsOn = () => !!C.gambit && !C.cohort && soulKinds().length > 0;
const SOULS_BLANK = () => ({ paths: Array.from({ length: SOUL_PATHS }, () => ({ kind: '', level: 0 })), jars: 1, slots: Array.from({ length: SOUL_JARS }, () => Array(JAR_SLOTS).fill('')) });
/** The record of a save, which can come from anyone: only what fits in it, everything else blank. */
function cleanSouls(x) {
  const b = SOULS_BLANK(), at = (o, i) => Array.isArray(o) ? o[i] : null; if (!x || typeof x !== 'object') return b;
  b.paths = b.paths.map((p, i) => { const q = at(x.paths, i) || p; return { kind: safeId(q.kind), level: plainInt(q.level, 0, RITUALS) }; });
  if (b.paths[1].kind === b.paths[0].kind) b.paths[1].kind = '';
  b.jars = plainInt(x.jars, 1, SOUL_JARS); b.slots = b.slots.map((jar, j) => jar.map((_, s) => safeId(at(at(x.slots, j), s))));
  return b;
}
const soulsState = () => C.souls = C.souls || SOULS_BLANK();
/** "Fire Soul" is "Fire" in lists of nothing but souls. */
const soulShort = n => S(n).replace(/\s+(soul|kind)$/i, '');
const soulName = id => { if (id === SOUL_OTHER) return 'Another kind'; const e = HBP.byId.get(id); return e ? soulShort(e.n) : 'Unknown kind'; };
/** Every soul in the jars the character has, as kinds. */
const soulsStored = () => { const s = soulsState(); return s.slots.slice(0, s.jars).flat().filter(Boolean); };
/** Souls kept in jars above the number picked. */
const soulsAside = () => { const s = soulsState(); return s.slots.slice(s.jars).flat().filter(Boolean).length; };
/** [[kind, how many]], most first. */
const soulCounts = () => { const m = new Map(); for (const k of soulsStored()) m.set(k, (m.get(k) || 0) + 1); return [...m].sort((a, b) => b[1] - a[1] || soulName(a[0]).localeCompare(soulName(b[0]))); };

/** The next ritual of a path, null when all are done:
    { n (which one of the path), cost, major, own, stored (souls of its kind, of all kinds), needOwn, need (still to find: of its kind, in all), jars (needed to hold the price) }. */
function ritualNext(p) {
  if (p.level >= RITUALS) return null;
  const n = p.level + 1, count = RITUALS_SHARED ? 1 + soulsState().paths.reduce((sum, x) => sum + (x.kind ? x.level : 0), 0) : n;
  const cost = ritualCost(count), all = soulsStored(), own = all.filter(k => k === p.kind).length, needOwn = Math.max(0, RITUAL_OWN - own);
  return { n, cost, major: ritualMajor(count), own, stored: all.length, needOwn, need: Math.max(needOwn, cost - all.length, 0), jars: Math.ceil(cost / JAR_SLOTS) };
}
