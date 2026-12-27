/* ---------- items sold in tiers ----------
   A Pearl of Power is sold for nine spell levels, a metamagic rod as lesser, normal and greater, an Ioun stone cracked, flawed or
   normal. tiersOf(record) lists the tiers of any item as [{ label, gp, n }], cheapest first; n is the name to put on the
   gear list, and findItem(n) gives a record with that tier's own price and weight. Nothing is typed in by hand here: the tiers come from
     - the price line of one entry: "1,000 gp (1st), 4,000 gp (2nd)", also "lesser (806 gp), greater (4,006 gp)" -> "Pearl of Power (1st)";
     - entries of their own that differ in one word (SIBLING): "Bracers of Archery (Lesser)", "Hat of Disguise" and "Greater Hat of Disguise";
     - TIER_JOIN: entries that belong together but whose names don't say so.
   The drop-down, the note on what a tier does and the panel are in 68-item-tiers-view.js. */
const variantParts = s => { const out = {}; for (const m of String(s || '').matchAll(/([^()]*?)\s*\(\s*([^()]+?)\s*\)(?:,\s*|$)/g)) out[lc(m[2])] = m[1].trim(); return out; };
const COIN = { gp: 1, sp: 0.1, cp: 0.01 }, coins = (n, unit) => Math.round(+n.replace(/,/g, '') * COIN[unit] * 100) / 100;
/** The tiers in a price line, [{ label, gp }]; [] when it has one price, a range, or is the price of a special ability ("+1 bonus"). */
function priceTiers(line) {
  const s = String(line || '').trim(), out = [], add = (label, gp) => { if (!out.some(t => lc(t.label) === lc(label))) out.push({ label, gp }); };
  if (/^\(?\+|\+\s*\d[\d,]* gp|\(\+[\d,]+ gp\)/.test(s)) return out;
  // "+4,000 gp" anywhere: what an ability or a special material adds, not a price
  for (const part of s.split(/,\s+(?=\+?\d[\d,.]*\s*(?:gp|sp|cp)\b)/)) {
    const m = /^(\d[\d,.]*)\s*(gp|sp|cp)(?:\s*\/\s*([a-z]+))?\s*(.*)$/.exec(part); if (!m) continue;
    const label = (/\(\s*([^()]+?)\s*\)$/.exec(m[4].replace(/ \(([^()]*)\)\)$/, ', $1)')) || [0, m[4]])[1].trim() || m[3] || 'standard'; add(label, coins(m[1], m[2]));
  }
  if (!out.length) for (const m of s.matchAll(/([^()]+?)\s*\(\s*(\d[\d,.]*)\s*(gp|sp|cp)\s*\)(?:,\s*|$)/g)) add(m[1].trim(), coins(m[2], m[3]));
  return out.length > 1 ? out : [];
}
const priceLine = rec => rec.price || rec.cost || '';
const endParen = n => (/\(([^()]*)\)$/.exec(n) || [])[1];
/** "2nd-Level Spell", "2nd level" and "2nd", "Type I" and "I" are the same tier. */
const tierKey = s => lc(s).replace(/[- ]level( spell)?$/, '').replace(/^type /, '').trim();
/** The entry's name without a bracket that only names tiers: "Backpack (common)" -> "Backpack", but "Commander's Helm (Dwarf)" stays. */
function tierStem(rec, tiers) {
  const p = endParen(rec.n); if (p == null) return rec.n;
  const own = p.split(' / ').some(x => tiers.some(t => tierKey(t.label) === tierKey(x))); return own || !ITEM.has(lc(rec.n)) ? rec.n.replace(/\s*\([^()]*\)$/, '') : rec.n;
}
/* name -> the entries whose price line may hold its tiers, by full name and without the bracket. Built on first use. */
let VARIANTS = null;
function variantEntries(k) {
  if (!VARIANTS) { VARIANTS = new Map(); const put = (k, x) => { const l = VARIANTS.get(k); if (!l) VARIANTS.set(k, [x]); else if (!l.includes(x)) l.push(x); };
    for (const x of [...D.items, ...D.equipment]) if (x.gp == null && !x.grade && x.g !== 'special-materials' && priceTiers(priceLine(x)).length) { put(lc(x.n), x); put(lc(x.n.replace(/\s*\([^()]*\)$/, '')), x); } }
  return VARIANTS.get(k) || [];
}
/** The record of one tier: "Tent (small)", "Pearl of Power (1st)", "Rod of Metamagic, Extend (lesser)". rec.tierOf is the entry it comes from. */
function variantItem(name) {
  const m = /^(.+?)\s*\(([^()]+)\)$/.exec(lc(name)); if (!m) return null; const want = tierKey(m[2]);
  const fits = variantEntries(m[1]).map(rec => ({ rec, t: priceTiers(priceLine(rec)).find(t => tierKey(t.label) === want) })).filter(x => x.t);
  const hit = fits.find(x => String(endParen(x.rec.n) || '').split(' / ').some(p => tierKey(p) === want)) || fits[0]; if (!hit) return null; // the entry named after the tier has its text
  const { rec, t } = hit; if (!rec.variants) Object.defineProperty(rec, 'variants', { value: {} }); if (rec.variants[want]) return rec.variants[want];
  const prop = value => ({ value, enumerable: true });
  return rec.variants[want] = Object.create(rec, { n: prop(`${tierStem(rec, priceTiers(priceLine(rec)))} (${t.label})`), gp: prop(t.gp), wt: prop(variantParts(rec.wt)[lc(t.label)] ?? rec.wt), tierOf: { value: rec } });
}

/* Entries of their own that are tiers of one item. A tier word counts at the end ("X (Greater)", "X, Greater", "Skillchip (mark II)"),
   before "Ioun Stone", and the first five in front too. An entry without one is the "normal" of its family. Sizes and "heavy" and "light"
   count only when every entry of the family has one: a Light Fire Ink is no lesser Fire Ink. */
const SIBLING = { front: 'lesser|greater|minor|major|improved', end: 'lesser|greater|minor|major|improved|superior|normal|standard|cracked|flawed|advanced|masterwork|mark [iv]+', size: 'light|medium|heavy|large|huge' };
const SIBLING_ENDS = [new RegExp(`^(?<a>.+?)(?: \\(|, )(?<w>${SIBLING.end}|${SIBLING.size})\\)?(?<b> ioun stone)?$`, 'i'), new RegExp(`^(?<w>${SIBLING.front}) (?<a>.+)$`, 'i')];
const TIER_JOIN = [['Bag of Holding, Minor', 'Bag of Holding (Type I)', 'Bag of Holding (Type II)', 'Bag of Holding (Type III)', 'Bag of Holding (Type IV)', 'Bag of Holding (Giant) (Type V)', 'Bag of Holding (Giant) (Type VI)']];
let FAMILIES = null;
function siblings(rec) {
  if (!FAMILIES) {
    const by = new Map(), size = new RegExp(`^(${SIBLING.size})$`, 'i'); FAMILIES = new Map();
    for (const x of [...D.items, ...D.equipment]) {
      if (x.gp == null || x.grade || x.kind || /^\+/.test(priceLine(x))) continue;
      const m = SIBLING_ENDS.map(re => re.exec(x.n)).find(Boolean), g = m && m.groups, key = lc(g ? g.a + (g.b || '') : x.n);
      (by.get(key) || by.set(key, []).get(key)).push({ label: g ? g.w : 'normal', gp: x.gp, n: x.n, bare: !g });
    }
    for (const l of by.values()) {
      const uniq = l.filter((t, i) => l.findIndex(o => lc(o.label) === lc(t.label)) === i); if (uniq.length < 2 || (uniq.some(t => t.bare) && uniq.some(t => size.test(t.label)))) continue;
      const list = uniq.map(({ label, gp, n }) => ({ label, gp, n })).sort((a, b) => a.gp - b.gp); for (const t of l) FAMILIES.set(lc(t.n), list); // "Ganji Doll (Greater)" and "Ganji Doll, Greater" are one
    }
    for (const names of TIER_JOIN) { const list = names.map(n => findItem(n)).filter(Boolean).map(r => ({ label: endParen(r.n) || r.n.replace(/^.*, /, ''), gp: r.gp, n: r.n })).sort((a, b) => a.gp - b.gp); for (const t of list) FAMILIES.set(lc(t.n), list); for (const t of list) { const bare = lc(t.n.replace(/ \(Type [^()]*\)$/, '')); if (!FAMILIES.has(bare)) FAMILIES.set(bare, list); } }
  }
  return FAMILIES.get(lc(rec.n)) || null;
}
/** The entry whose price line holds this record's tiers; also for "Black powder (keg)", which has an entry of its own besides. The record itself when there is none. */
const tierBase = rec => rec.tierOf || (rec.grade && ITEM.get(lc(rec.grade))) || (rec.gp != null && (variantItem(rec.n) || {}).tierOf) || rec;
const TIERS = new WeakMap();
/** Every tier of an item, cheapest first, or null. rec: the entry itself or one of its tiers. */
function tiersOf(rec) {
  if (!rec || rec.kind || rec.hb) return null; const sib = siblings(rec); if (sib) return sib;
  const base = tierBase(rec); if (TIERS.has(base)) return TIERS.get(base);
  const list = base.gp != null || base.g === 'special-materials' ? [] : priceTiers(priceLine(base)), stem = list.length && tierStem(base, list);
  const out = list.map(t => { const n = `${stem} (${t.label})`, own = (/^\+\d+$/.test(t.label) && ITEM.get(lc(`${base.n} ${t.label}`))) || findItem(n); return { label: t.label, gp: t.gp, n: own ? own.n : n }; }).sort((a, b) => a.gp - b.gp);
  TIERS.set(base, out.length > 1 ? out : null); return TIERS.get(base);
}
/** The tier a new row starts with when the player picks an entry that has tiers but names none: the cheapest, or the one in its own name
    ("Backpack (carrier / hydration)"). null: the name is fine as it is. */
function startTier(name) {
  const rec = findItem(name); if (!rec || rec.gp != null || rec.n.toLowerCase() !== lc(name).trim()) return null; const list = tiersOf(rec); if (!list) return null;
  const own = String(endParen(rec.n) || '').split(' / ').map(tierKey); return (list.find(t => own.includes(tierKey(t.label))) || list[0]).n;
}
