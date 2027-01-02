/* ---------- prepared spells, slot by slot ----------
   A prepared caster's list of a level, C.prepared[level] (prepared2, prepared3 for more casters), is its row of slots: the name at
   place i is what slot i holds, '' is a slot left open. Slots of a domain, spirit or school come after the class's own.

   slotsOf(K, level) gives the slots as things: { key, K, s (level), i, n (the spell, '' when open), own (a domain's or spirit's slot, with
     opts: the spells it can hold), school (a specialist's slot), over (more spells than slots), spent, as (what was cast instead), rod }.
   key names the slot in C.used, which a new day empties: 'sp2#0' is the first 2nd-level slot, 'sp1_2#0' that of the second caster,
     'sp2#d0' a domain slot. C.used[key] = 1: spent. C.used[key + '~']: the other spell it was lost for. C.used[key + '+']: the rod used.
   C.ownSlots[key]: the spell picked for a domain slot; without one it holds the first that fits.
   Spontaneous casters keep a plain count in C.used['sp2'] (spellPool). Such a count on a prepared caster, from a save older than
   v0.62, becomes spent slots (splitOldSlots).

   Here: what the slots are and what can be done with them. Drawing and clicking: 70-slots-view.js. */
const spellPool = (K, s) => (K.ci.idx ? `sp${K.ci.idx}_` : 'sp') + s;
const isPrepared = K => !K.SB.spont;
const filled = list => (list || []).filter(Boolean).length;
/** Puts a spell in the first open place of a list, or at its end. Returns the place. */
function fillSlot(list, n) { const i = list.findIndex(x => !x); if (i < 0) return list.push(n) - 1; list[i] = n; return i; }
/** Open places at the end of a list aren't stored. */
function trimSlots(list) { while (list.length && !list[list.length - 1]) list.pop(); return list; }
const prepList = (K, s) => { const b = C[K.store.prepared] = C[K.store.prepared] || {}; return b[s] = b[s] || []; };
/** How many spells of a level the player picks: all slots but those of a domain or spirit. */
const ownCount = (K, s) => { const d = K.spd[s]; return !d || typeof d.total !== 'number' ? 0 : d.total - (K.slotLabel === 'school' ? 0 : d.dom || 0); };
const domainSlots = (K, s) => K.slotLabel === 'school' || !(K.spd[s] || {}).dom ? 0 : K.spd[s].dom;

/* ----- levels ----- */
/** The level a spell has for caster K (undefined: not known): its list, what a domain, spirit or archetype gives, or the Occult Focus spell. */
function ownLevel(K, sp) {
  if (!sp) return undefined; const on = spellLv(sp, K.SB); if (on != null) return on;
  const at = o => { const e = Object.entries(o || {}).find(([, n]) => [].concat(n).some(x => (spellNamed(x) || {}).n === sp.n)); return e && +e[0]; };
  for (const o of [K.bonusKnown, K.archKnown, ...slotSpells(K).map(x => x[1])]) { const l = at(o); if (l != null) return l; }
}
/** The slot a written spell needs: { sp, base, meta, rest, lv (its own level), need (lv with its metamagic), by }. lv and need are undefined for a spell the builder can't place. */
function slotNeed(K, name) {
  const { sp, base, tag } = spellParts(name), { meta, rest } = metaOf(tag), lv = ownLevel(K, sp), { up, by } = metaLevels(sp, meta, lv || 0);
  return { sp, base, meta, rest, lv, by, need: lv == null ? undefined : lv + up };
}
const fitsSlot = (K, name, s) => { const { need } = slotNeed(K, name); return need == null || (need <= s && (s > 0 || need === 0)); };
/** The level a spell in a slot counts as for its save DC: its own, not the slot's, unless it is heightened. */
function castLevel(K, name, s) {
  const p = slotNeed(K, name), more = p.meta.filter(m => m.feat === HEIGHTEN.feat).reduce((n, m) => n + m.up, 0);
  if (!p.meta.length && !isPrepared(K)) return s;
  if (p.lv == null) return Math.max(0, s - metaLevels(p.sp, p.meta, 0).up) + more;
  return Math.min(s, p.lv + more);
}
/** Save DC of a spell in a slot of level s; null without a save. */
function slotDc(K, name, s) { const sp = spellNamed(name); return sp && sp.save && !/^none/i.test(sp.save) && s > 0 ? K.dcBase + castLevel(K, name, s) + spellDcMore(K, sp) : null; }

/* ----- the slots ----- */
/** What a domain or spirit slot of level s can hold: that level's spells, and with metamagic feats lower ones too. */
function ownSlotSpells(K, s) {
  const out = []; for (const [d, sp] of slotSpells(K)) if (sp[s]) out.push({ n: sp[s], from: d.n });
  for (const [d, sp] of slotSpells(K)) for (let l = s - 1; l > 0; l--) if (sp[l]) for (const m of metaFeats()) { const n = metaName(spellParts(sp[l]).base, [m === HEIGHTEN ? { ...m, up: s - l } : m]); if (m.up && slotNeed(K, n).need === s) out.push({ n, from: d.n }); }
  return out;
}
/** Which of a level's slots is the specialist's: the last with a spell of the school, else the last one. -1: none. */
function schoolSlot(K, s, list) {
  const d = K.spd[s]; if (K.slotLabel !== 'school' || !d || !d.dom || sinMagic()) return -1; const sch = lc(S(C.school)).replace(/ school$/, '');
  for (let i = Math.min(list.length, d.total) - 1; i >= 0; i--) { const sp = spellNamed(list[i]); if (sp && lc(sp.sch) === sch) return i; }
  return d.total - 1;
}
function slotsOf(K, s) {
  const list = (C[K.store.prepared] || {})[s] || [], pool = spellPool(K, s), atWill = typeof (K.spd[s] || {}).total === 'string', n = atWill ? filled(list) : ownCount(K, s), school = schoolSlot(K, s, list);
  const use = key => { const spent = s > 0 && !!+C.used[key]; return { spent, as: spent ? S(C.used[key + '~']) : '', rod: spent ? S(C.used[key + '+']) : '' }; }, out = [];
  for (let i = 0; i < Math.max(n, list.length); i++) { const key = `${pool}#${i}`; out.push({ key, K, s, i, n: list[i] || '', school: i === school, over: i >= n, ...use(key) }); }
  for (let j = 0; j < domainSlots(K, s); j++) { const key = `${pool}#d${j}`, opts = ownSlotSpells(K, s), pick = S((C.ownSlots || {})[key]); out.push({ key, K, s, i: -1, own: cap(K.slotLabel || 'domain'), opts, n: opts.some(o => o.n === pick) ? pick : (opts[j] || opts[0] || {}).n || '', ...use(key) }); }
  return out;
}
const preparedCasters = R => (R.casterCalc || []).filter(isPrepared);
const slotLevels = K => Object.keys(K.spd).map(Number).sort((a, b) => a - b);
const allSlots = R => preparedCasters(R).flatMap(K => slotLevels(K).flatMap(s => slotsOf(K, s)));
const spellSlotAt = (R, key) => allSlots(R).find(x => x.key === key);

/* ----- using them ----- */
/** Marks a slot as spent, or gives it back. as: another spell cast with it (spontaneous casting); rod: the row (resourcesOf) of the metamagic rod used. */
function spendSlot(slot, { as = '', rod = null, back = false } = {}) {
  const was = S(C.used[slot.key + '+']); for (const x of ['', '~', '+']) delete C.used[slot.key + x];
  if (back) { if (was && +C.used[was]) C.used[was]--; return; }
  C.used[slot.key] = 1; if (as) C.used[slot.key + '~'] = as;
  if (rod) { C.used[slot.key + '+'] = rod.key; C.used[rod.key] = (+C.used[rod.key] || 0) + 1; }
}
/** A count of spent slots on a prepared caster (older saves) becomes marks on its first slots. */
function splitOldSlots(R) {
  for (const K of preparedCasters(R)) for (const s of slotLevels(K)) { const pool = spellPool(K, s); let n = +C.used[pool] || 0; if (pool in C.used) delete C.used[pool];
    if (s) for (const x of slotsOf(K, s)) if (n > 0 && !x.spent) { C.used[x.key] = 1; n--; } }
}
const ROD = /^Rod of Metamagic, ([\w -]+?)(?: \((lesser|normal|greater)\))?$/i, ROD_TOP = { lesser: 3, normal: 6, greater: 9 };
/** Metamagic rods with uses left: [{ key, n ("Extend"), top (highest spell level), left }]. */
const rodsLeft = R => framed('rodsLeft', () => resourcesOf(R).filter(r => r.item && ROD.test(r.item)).map(r => { const [, n, tier] = ROD.exec(r.item); return { key: r.key, n, top: ROD_TOP[lc(tier || 'normal')], left: r.v - (+C.used[r.key] || 0) }; }).filter(r => r.left > 0));

/* What a prepared spell can be lost for. An archetype's own list stands in its sentence on the Spells tab (SPONTANEOUS, 14-archetype-spells.js). */
const LOSE_FOR = { summon: s => `Summon Nature's Ally ${ROMAN[s]}`, monster: s => `Summon Monster ${ROMAN[s]}`,
  cure: s => ['', 'Cure Light Wounds', 'Cure Moderate Wounds', 'Cure Serious Wounds', 'Cure Critical Wounds', 'Cure Light Wounds, Mass', 'Cure Moderate Wounds, Mass', 'Cure Serious Wounds, Mass', 'Cure Critical Wounds, Mass'][s],
  inflict: s => S(LOSE_FOR.cure(s)).replace('Cure', 'Inflict') };
/** Spells a slot of level s can be lost for, the highest first: [{ n, lv }]. */
function loseFor(K, s) {
  const cls = K.ci.cls, rows = SPONTANEOUS[cls] || {}, arch = Object.keys(rows).find(hasArch), t = arch ? rows[arch] : null, out = [], add = f => { for (let l = s; l > 0; l--) { const sp = spellNamed(S(f(l))); if (sp) out.push({ n: sp.n, lv: l }); } };
  if (t) { const own = new Map([...t.matchAll(/(\d) ([a-z/' ]+)/g)].map(m => [+m[1], m[2].trim()]));
    if (own.size > 3) add(l => own.get(l)); else if (/of your domain/.test(t)) for (const d of domainsOf(cls)) { const sp = domainSpellsOf(d); add(l => sp[l]); } else if (/summon monster/.test(t)) add(LOSE_FOR.monster); else if (/a cure spell/.test(t)) add(LOSE_FOR.cure); else if (/calm emotions/.test(t)) add(l => l === s && 'Calm Emotions'); }
  else if (t == null) { if (cls === 'Druid') add(LOSE_FOR.summon); else if (/^(Cleric|Warpriest)$/.test(cls)) add(C.channel === 'negative' ? LOSE_FOR.inflict : LOSE_FOR.cure); }
  return out;
}

/* ----- pearls of power ----- */
const RECALL = /^(Pearl of Power|Boro Bead)(?: \((\d)\w\w\)| \((two spells)\))?$/i, EXTRACT_MAKERS = /^(Alchemist|Investigator)$/;
/** Pearls (and an alchemist's boro beads): [{ key, n, slots (spent ones it can bring back), two, half (the level a pearl for two spells already brought back) }]. */
function recallers(R) {
  return framed('recallers', () => resourcesOf(R).filter(r => r.item && RECALL.test(r.item)).map(r => { const [, kind, lv, two] = RECALL.exec(r.item), left = r.v - (+C.used[r.key] || 0), half = two && left < r.v ? +C.used[r.key + '~'] || 0 : 0, bead = /^boro/i.test(kind);
    const fits = x => x.spent && x.n && !x.as && EXTRACT_MAKERS.test(x.K.ci.cls) === bead && (lv ? x.s === +lv : two ? x.s <= 6 && x.s !== half : true); // a slot lost for another spell: the prepared one was never cast
    return { key: r.key, n: r.item, two: !!two, half, slots: left > 0 || half ? allSlots(R).filter(fits) : [] }; }));
}
/** Brings a spent spell back with a pearl. */
function recallSlot(p, slot) {
  spendSlot(slot, { back: true }); if (p.half) { delete C.used[p.key + '~']; return; }
  C.used[p.key] = (+C.used[p.key] || 0) + 1; if (p.two) C.used[p.key + '~'] = slot.s;
}

/* ----- planning ----- */
/** The first open slot of a level, one not spent before a spent one; -1: none. */
const openSpellSlot = (K, s) => { const l = slotsOf(K, s).filter(x => !x.own && !x.over && !x.n); return (l.find(x => !x.spent) || l[0] || { i: -1 }).i; };
function setSlot(K, s, i, n) { const l = prepList(K, s); while (l.length < i) l.push(''); l[i] = n || ''; trimSlots(l); }
/** Moves a spell to another slot; what stood there takes its place, or the lowest open slot it fits. Returns '' or why it can't. Within a level the mark "spent" goes along; between levels it stays with the slot. */
function moveSlot(K, a, b) {
  const A = slotsOf(K, a.s).find(x => x.i === a.i && !x.own), B = slotsOf(K, b.s).find(x => x.i === b.i && !x.own); if (!A || !B || !A.n || A.key === B.key) return 'same';
  const why = n => { const p = slotNeed(K, n); return `${n} needs a ${nth(p.need)}-level slot.`; };
  if (!fitsSlot(K, A.n, b.s)) return why(A.n);
  if (a.s === b.s) { setSlot(K, a.s, a.i, B.n); setSlot(K, b.s, b.i, A.n); for (const x of ['', '~', '+']) { const u = C.used[A.key + x], v = C.used[B.key + x]; if (v) C.used[A.key + x] = v; else delete C.used[A.key + x]; if (u) C.used[B.key + x] = u; else delete C.used[B.key + x]; } return ''; }
  let to = null; if (B.n && !fitsSlot(K, B.n, a.s)) { const s = slotLevels(K).find(s => s !== b.s && fitsSlot(K, B.n, s) && openSpellSlot(K, s) >= 0); if (s == null) return `${why(B.n).replace(/\.$/, '')}, and none is open. Empty one first.`; to = [s, openSpellSlot(K, s)]; }
  setSlot(K, a.s, a.i, to ? '' : B.n); setSlot(K, b.s, b.i, A.n); if (to) setSlot(K, to[0], to[1], B.n); return '';
}
/** Gives the spell in a slot this metamagic and moves it to the slot level that takes. Returns { s, i } where it stands now, or { no: why } or { full: level, n: new name }. room: place of a spell that leaves for it. */
function setMeta(K, s, i, meta, room = -1) {
  const p = slotNeed(K, prepList(K, s)[i]), n = metaName(p.base, meta, p.rest), need = p.lv == null ? s : slotNeed(K, n).need;
  if (need === s || (need < s && need >= p.need)) // it may stand in a higher slot than it needs
    { setSlot(K, s, i, n); return { s, i }; }
  if (need > s && !ownCount(K, need)) return { no: `${n} needs a ${nth(need)}-level slot, which you don't have.` };
  let to = room >= 0 ? room : openSpellSlot(K, need); if (to < 0) { if (need > s) return { full: need, n }; setSlot(K, s, i, n); return { s, i }; }
  setSlot(K, s, i, ''); setSlot(K, need, to, n); return { s: need, i: to };
}
