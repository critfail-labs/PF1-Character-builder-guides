/* The builder's version: shown in saves, frustration notes and the header (template.html says it too). */
const BUILDER_VERSION = 'v0.19';
const D = window.__DATA || JSON.parse(document.getElementById('data').textContent); delete window.__DATA;
/* Packed blocks (assemble.py): raw DEFLATE stored as b7 text (unpackText, template.html) in <script id="pack-N">, each a
   JSON array. Unpacked once, synchronously, when first needed (a few ms each), then removed from the page and kept here. */
const PACKS = {};
function unpackBlock(n, size) {
  if (PACKS[n]) return PACKS[n];
  const el = document.getElementById('pack-' + n); const bytes = unpackText(el.textContent); el.remove();
  return PACKS[n] = JSON.parse(new TextDecoder().decode(inflateRaw(bytes, new Uint8Array(size))));
}
/* Big text fields packed by class or group (D.lazy, from assemble.py; small groups share a block): the record holds its index in the block; a getter
   unpacks the block on first read and puts the real text in place, so code just reads rec.text as usual. */
(function installLazy() {
  for (const L of D.lazy || []) {
    const recs = Array.isArray(D[L.path]) ? D[L.path] : Object.values(D[L.path]);
    for (const r of recs) {
      const i = r[L.field]; if (typeof i !== 'number') continue; const [blk, size] = L.blocks[r[L.by]];
      Object.defineProperty(r, L.field, { configurable: true, enumerable: true, get() {
        const v = unpackBlock(blk, size)[i];
        Object.defineProperty(r, L.field, { value: v, writable: true, enumerable: true, configurable: true }); return v;
      }, set(v) { Object.defineProperty(r, L.field, { value: v, writable: true, enumerable: true, configurable: true }); } });
    }
  }
})();
// Guides are stored once and listed under every class they cover.
D.guides = {}; for (const g of D.guide_list || []) for (const c of g.classes || []) (D.guides[c] = D.guides[c] || []).push(g);
/* Guides arrive as an index (titles, build names, path summaries) plus the rest of the guide, either as "src" (a JSON
   string, see build_data.py) or packed with a few other guides in a compressed block (see assemble.py). fullGuide() parses it the first time the guide is used and merges it into the same object,
   so every reference to the guide stays valid. Call it before reading ratings, builds or build-path details. */
function fullGuide(g) {
  if (!g) return g;
  if (g.z != null) { const b = unpackBlock(g.z, g.zlen); Object.assign(g, b[g.zi]); b[g.zi] = null; delete g.z; delete g.zi; delete g.zlen; } // packed by assemble.py
  if (g.src) { Object.assign(g, JSON.parse(g.src)); delete g.src; }
  return g;
}
let G = null, GUIDE_PDF = '';
// guide PDFs sit next to this page in Class Guides, Prestige Guides or Mythic Guides (set per guide by build_data.py)
const guidePdf = g => g && g.guide ? (g.folder || 'Class Guides') + '/' + g.guide : '';
const ABIL = ['Str','Dex','Con','Int','Wis','Cha'];
const PHYS = ['Str','Dex','Con'], MENT = ['Int','Wis','Cha'];
const ABIL_FULL = {strength:'Str',dexterity:'Dex',constitution:'Con',intelligence:'Int',wisdom:'Wis',charisma:'Cha'};
const SIZES = {Fine:[8,-8],Diminutive:[4,-4],Tiny:[2,-2],Small:[1,-1],Medium:[0,0],Large:[-1,1],Huge:[-2,2]}; // [AC/attack, CMB/CMD]
const STACKING = new Set(['dodge','untyped','circumstance']);
let B = null;
let SB = null; // the spellcasting class being shown: the first caster (set by calc), or the one withCaster() sets
let SK = { spells: 'spells', prepared: 'prepared', extraKnown: 'extraKnown' }; // where that caster's spells are kept on C
/* Run fn as if caster K (one of R.casterCalc) were the character's caster: R, SB and SK show its numbers. Views and
   pickers for spells read these, so the same code serves the second caster of a gestalt character. */
function withCaster(K, fn) {
  const keep = [R, SB, SK]; R = Object.assign({}, R, K); SB = K.SB; SK = K.store;
  try { return fn(); } finally { [R, SB, SK] = keep; }
}
const spellBook = () => { const k = SB && SB.spont ? SK.spells : SK.prepared; return C[k] = C[k] || {}; }; // { spell level: [names] }
const spellBookKey = () => SB && SB.spont ? SK.spells : SK.prepared;
const STORE = 'pf1-builder-v2', OLD_STORE = 'pf1-builder-bard-v1';
const CLASSES = Object.keys(D.classes).filter(c => D.classes[c].pick).sort(); // main classes (others: multiclass or prestige levels)

/* ---------- small helpers ---------- */
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const sgn = n => (n >= 0 ? '+' : '') + n;
const mod = s => Math.floor((s - 10) / 2);
const lc = s => String(s || '').toLowerCase().trim();
/** Hands the browser a file to download (the user's Downloads folder). */
function downloadFile(file, text, type = 'application/json') {
  const a = document.createElement('a'); a.href = URL.createObjectURL(text instanceof Blob ? text : new Blob([text], { type })); a.download = file;
  document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 60000);
}
const GP_FMT = new Intl.NumberFormat('en-US', { maximumFractionDigits: 2 }); // toLocaleString builds a formatter per call
const gp = n => GP_FMT.format(Math.round(n * 100) / 100) + ' gp';
const today = () => new Date().toISOString().slice(0, 10);
function url(rec) {
  if (!rec) return null; const u = rec.u;
  if (u == null) return null;
  if (typeof u === 'string') return u;
  if (typeof u === 'number') return D.url_prefix[u] + encodeURIComponent(rec.n);
  return D.url_prefix[u[0]] + u[1];
}
function books(src) { if (src == null) return ''; return [].concat(src).map(i => D.books[i]).filter(Boolean).join(', '); }
function tagPills(rec) {
  const t = (rec && rec.tags) || []; let h = '';
  if (t.includes('3.5e-reprint')) h += '<span class="pill p-35">[3.5e-era, reprinted]</span>';
  else if (t.includes('3.5e')) h += '<span class="pill p-35">[3.5e-era]</span>';
  if (t.includes('third-party')) h += '<span class="pill p-3p">THIRD-PARTY</span>';
  if (rec && rec.faq) h += '<span class="pill p-faq">FAQ</span>';
  if (rec && rec.hb) h += '<span class="pill p-house">HOMEBREW</span>';
  return h;
}
const PILL = {HOMEBREW:'p-house',RAW:'p-raw',FAQ:'p-faq','HOUSE RULE':'p-house','ASK YOUR GM':'p-ask','THIRD-PARTY':'p-3p','CHECK':'p-check','GM RULING':'p-gm'};
const pill = l => `<span class="pill ${PILL[l.split(' (')[0]] || 'p-check'}">${esc(l)}</span>`;

/* ---------- indexes ---------- */
const byName = arr => { const m = new Map(); arr.forEach(x => { const k = lc(x.n); if (!m.has(k)) m.set(k, x); }); return m; };
const FEAT = byName(D.feats), SPELL = byName(D.spells), TRAIT = byName(D.traits);
/* Archetypes by name. 17 names belong to two or three classes (Sniper: rogue and slayer; Infiltrator: inquisitor,
   investigator and ranger...), and the character stores only names, so get() returns the one for a class the character
   has (archFits, 12-classes.js), else the first. */
const ARCH = (() => { const all = new Map(); for (const a of D.archetypes) { const k = lc(a.n); if (!all.has(k)) all.set(k, []); all.get(k).push(a); }
  return { all, get(k) { const l = all.get(lc(k)); if (!l) return undefined; if (l.length === 1 || !C) return l[0]; const held = archClasses(); return l.find(a => archFits(a, held)) || l[0]; } }; })();
const ITEM = byName(D.items), EQUIP = byName(D.equipment), RACE = byName(D.races);
const WEAPON_NAMES = () => D.equipment.filter(e => /^weapons/.test(e.g || '')).map(e => e.n);
// FEAT_E: The Elephant in the Room's own feat versions, used while it is on (71-feat-eitr.js)
const FEAT_E = byName((D.eitr && D.eitr.feats) || []);
function findFeat(n) { if (!n) return null; if (C && C.eitr) { const e = FEAT_E.get(lc(n)) || FEAT_E.get(lc(n.replace(/\s*\(.*\)\s*$/, ''))); if (e) return e; } let f = FEAT.get(lc(n)); if (f) return f; const b = n.replace(/\s*\(.*\)\s*$/, ''); return FEAT.get(lc(b)) || null; }
function featParam(n) { const m = /\(([^)]*)\)\s*$/.exec(n || ''); return m ? m[1] : ''; }
function findItem(n) {
  if (!n) return null; const k = lc(n); const hit = ITEM.get(k) || EQUIP.get(k); if (hit) return hit;
  const b = k.replace(/\s*×\s*\d+$/, '').replace(/\s*\((off hand|main hand|[^)]*charges)\)$/, '').trim();
  const ioun = /^(.+?) ioun stone$/.exec(b); // "pale green prism ioun stone" is listed as "Pale Green Prism (Normal) Ioun Stone"
  return ITEM.get(b) || ITEM.get(b.replace(/\s*\+\d+$/, '')) || (ioun && ITEM.get(ioun[1] + ' (normal) ioun stone')) || EQUIP.get(b.replace(/^\+\d\s+/, '').replace(/^(masterwork|mithral|darkwood|cold iron|adamantine)\s+/, '')) || null;
}

/* guide ratings */
// Guides name rating kinds differently across versions; the builder looks them up under one name.
const KIND_ALIAS = { wild_shape_form: 'form', nature_bond: 'bond', companion_feat: 'companion-feat', cfeat: 'companion-feat', class_feature: 'feature', skill_unlock: 'edge', unlock: 'edge', ninja_trick: 'talent', versatile_performance: 'perform' };
let USED = '';
/* RAT holds the guide's ratings; RAT_E the same with The Elephant in the Room overlay (a rating's "eitr"
   field: {rating (null if removed), removed, note, page}). rating() reads RAT_E while EitR is on, so every
   list, picker and sort follows the EitR rating, and sq() marks those squares as THIRD-PARTY. */
const RAT = new Map(), RAT_E = new Map();
/* RLIST: every rated option once, { kind, n } with the guide's own spelling, for lists sorted by rating (topRated).
   G2: with gestalt, the second class's guide. Its ratings are merged in: where both guides rate an option the
   higher rating counts. Each rating copy carries n, kind and g (its guide) so links open the right PDF. */
const RLIST = []; let G2 = null;
function useClass(cls, gi) {
  const cls2 = C && gestaltOn() && C.cls2 !== cls ? C.cls2 : '';
  const key = [cls, +gi || 0, cls2].join('|'); if (USED === key && G) return; USED = key;
  B = D.classes[cls] || D.classes[CLASSES[0]];
  const gs = D.guides[cls] || [];
  G = fullGuide(gs[Math.min(+gi || 0, gs.length - 1)] || gs[0]) || EMPTY_GUIDE;
  GUIDE_PDF = guidePdf(G);
  G2 = cls2 ? fullGuide((D.guides[cls2] || [])[0]) || null : null; if (G2 === G) G2 = null;
  RAT.clear(); RAT_E.clear(); RLIST.length = 0;
  for (const g of [G, G2]) if (g) addRatings(g);
}
function addRatings(g) {
  for (const [k, v] of Object.entries(g.ratings || {})) {
    let kind = k.split(':')[0]; const name = k.slice(k.indexOf(':') + 1); kind = KIND_ALIAS[kind] || kind;
    const r = Object.assign({}, v, { n: name, kind, g });
    const ve = v.eitr ? Object.assign({}, r, { rating: v.eitr.rating || 0, note: v.eitr.note, page: v.eitr.page || v.page, eitrOn: true, removed: !!v.eitr.removed, raw: r }) : r;
    const put = key => { const o = RAT.get(key); if (!o || rnum(r) > rnum(o)) RAT.set(key, r); const oe = RAT_E.get(key); if (!oe || rnum(ve) > rnum(oe)) RAT_E.set(key, ve); };
    if (!RAT.has(kind + ':' + lc(name))) RLIST.push({ kind, n: name });
    put(kind + ':' + lc(name));
    // "db" is the reference-data name; for class features it is the class name, so it is not an alias there
    if (v.db && !D.classes[v.db] && kind !== 'feature') for (const d of String(v.db).split(/;\s*/)) { put(kind + ':' + lc(d)); put(kind + ':' + lc(d.replace(/ Racial Traits$| \((Combat|Monster|General|Ex|Su|Sp)\)$/, ''))); }
  }
}
const EMPTY_GUIDE = { guide: '', title: 'No guide', version: '', ratings: {}, rating_scale: { labels: {} }, builds: [], sections: {} };
/* Plain mode (Start tab, Campaign settings; PREFS.plain, kept per browser): no guide ratings, build paths, pre-made
   builds or "How to decide" advice anywhere. rating() and topRated() return nothing, so every list goes alphabetical. */
const plainMode = () => typeof PREFS !== 'undefined' && !!PREFS.plain;
function rating(kind, name) { if (plainMode()) return null; const M = C && C.eitr ? RAT_E : RAT; return M.get(kind + ':' + lc(name)) || (kind === 'feat' ? M.get('feat:' + lc(String(name).replace(/\s*\(.*\)$/, ''))) : null); }
const rnum = r => (r && r.rating) || 0; // for sorting
const RCOL = {5:'var(--r5)',4:'var(--r4)',3:'var(--r3)',2:'var(--r2)',1:'var(--r1)'};
/* Rating stars: 1 to 5 filled, coloured by the rating; hover for the guide's note. The class stays "sq" (older name). */
function sq(r) {
  if (!r) return '';
  const lbl = r.removed ? 'removed' : ((r.g || G).rating_scale?.labels?.[r.rating] || G.rating_scale.labels[r.rating] || '');
  const from = G2 && r.g ? ` (${r.g.title.replace(/ Guide.*$| \(MF1\)$/, '')} guide)` : '';
  const t = r.eitrOn ? `THIRD-PARTY. Under The Elephant in the Room: ${r.removed ? 'removed' : r.rating + '/5'} (${r.raw.rating || '—'}/5 without it)${r.note ? ' — ' + r.note : ''}` : `Guide${from}: ${r.rating}/5 ${lbl}${r.note ? ' — ' + r.note : ''}`;
  const n = Math.max(0, Math.min(5, r.rating || 0));
  return `<span class="sq stars${r.eitrOn ? ' eitr' : ''}" style="color:${RCOL[n] || '#999'}" title="${esc(t)}" aria-label="${n} of 5 stars">${'★'.repeat(n)}<s>${'★'.repeat(5 - n)}</s>${r.eitrOn ? '<b class="eitr-tag">EitR</b>' : ''}</span>`;
}
// link to a page of a guide PDF: the current class's guide, or guide g
const gLink = (page, txt, g) => page ? `<a href="${encodeURI(g ? guidePdf(g) : GUIDE_PDF)}#page=${page}" target="_blank" title="Opens the guide PDF (works when this page sits next to the Class Guides, Prestige Guides and Mythic Guides folders)">${esc(txt || 'guide p.' + page)}</a>` : '';

/* race builder options */
const RB = { types: [], sizes: [], speeds: [], abilQ: [], langs: [], subs: [], traits: new Map(), cats: [] };
// A trait's heading in the rule text: "Name (N RP)" or, for spell-like abilities, "Name (Variable, see Special)"
const RB_HEAD = '\\((?:-?\\d+ RP|Variable[^)]*)\\)';
(function () {
  for (const r of D.race_builder) {
    if (r.grp === 'race-builder' && r.rp != null && r.n !== 'Race Builder') RB.types.push({ n: r.n, rp: r.rp, text: r.text, u: r.u });
    if (r.n === 'Size Quality') { RB.sizes = r.opts; RB.sizeText = r.text; } if (r.n === 'Base Speed Quality') { RB.speeds = r.opts; RB.speedText = r.text; }
    if (r.n === 'Ability Score Quality') { RB.abilQ = r.opts; RB.abilText = r.text; RB.abilU = r.u; }
    if (r.n === 'Language Quality') { RB.langText = r.text; for (const m of r.text.matchAll(/\n(\w+) \((-?\d+) RP\):/g)) RB.langs.push({ n: m[1], rp: +m[2] }); }
    if (r.n === 'Creating a New Race') { RB.powerText = r.text; RB.powerU = r.u; }
    // Half-construct and half-undead: subtypes bought on top of the type (Advanced Race Guide p.218)
    if (r.n === 'Special Subtypes') { RB.subsText = r.text; RB.subsU = r.u; for (const m of r.text.matchAll(/(?:^|\n)(Half-[A-Z]\w+) \((\d+) RP\)\n+([\s\S]*?)(?=\n[A-Z][\w-]+ \(\d+ RP\)|$)/g)) RB.subs.push({ n: m[1], rp: +m[2], text: m[3].trim() }); }
    const m = /^(Standard|Advanced|Monstrous) (.+) Traits$/.exec(r.n);
    if (m && r.opts) {
      const cat = m[2] === 'Ability Score' ? 'Ability Score' : m[2].replace(/ Racial$/, '');
      if (!RB.cats.includes(cat)) RB.cats.push(cat);
      for (const o of r.opts) {
        const i = r.text.indexOf('\n' + o.n + ' (') >= 0 ? r.text.indexOf('\n' + o.n + ' (') + 1 : r.text.indexOf(o.n + ' (');
        let t = '';
        if (i >= 0) { const rest = r.text.slice(i); const nx = rest.slice(1).search(new RegExp('\\n\\n?[A-Z][^\\n]{0,60}' + RB_HEAD)); t = nx > 0 ? rest.slice(0, nx + 1) : rest.slice(0, 1200); }
        RB.traits.set(lc(o.n), { n: o.n, rp: o.rp, var: !!o.var, pre: o.pre, tier: m[1], cat, text: t.trim(), u: r.u, grp: r.n });
      }
    }
  }
})();
const TIER_OK = { standard: ['Standard'], advanced: ['Standard', 'Advanced'], monstrous: ['Standard', 'Advanced', 'Monstrous'] };
const POWER_MAX_PER_CAT = { standard: 3, advanced: 4, monstrous: 5 };

/* versatile performance: Perform type -> the skills it stands in for (from the bard text, by build_data.py) */
const VP = D.perform_skills || {};
const PERFORM_TYPES = { act: 'Perform (act)', comedy: 'Perform (comedy)', dance: 'Perform (dance)', 'keyboard instruments': 'Perform (keyboard instruments)', oratory: 'Perform (oratory)', percussion: 'Perform (percussion)', sing: 'Perform (sing)', string: 'Perform (string)', wind: 'Perform (wind)' };
const vpSkills = perf => VP[lc(perf).replace(/^perform \(|\)$/g, '')] || [];

/* skills */
const SKILL = new Map(D.skills.map(s => [s.n, s]));
const BG = new Set(D.background_skills);
function skillBase(n) { const b = n.replace(/\s*\(.*\)$/, ''); return SKILL.has(n) ? n : b; }
function skillAbil(n) { const s = SKILL.get(n) || SKILL.get(skillBase(n)); return s ? s.a : 'Int'; }
// Class skills: the union of every class taken.
function classSkillList() { const s = new Set(); for (const [c] of heldClasses()) for (const k of CLS(c).cskills || []) s.add(k); for (const l of hookAll('classSkills', (h, n) => h(n))) for (const k of l) s.add(k); for (const k of traitClassSkills()) s.add(k); return s; }
function isClassSkill(n) {
  const cs = classSkillList(); const b = skillBase(n);
  if (cs.has(n) || cs.has(b)) return true;
  if (b === 'Knowledge' || n.startsWith('Knowledge')) return cs.has('Knowledge (all)') || cs.has('Knowledge (all skills taken individually)');
  if (n === 'Lore') return true; // Unchained: Lore is always a class skill (background skills only)
  if (n.startsWith('Artistry')) return cs.has('Craft') || cs.has('Perform');
  return false;
}
function isBgSkill(n) { return BG.has(n) || BG.has(skillBase(n)); }
const ARMOR_CHECK = new Set(['Str', 'Dex']);

/* weapon proficiencies per class: { simple, martial, list }, read from the class text by build_data.py */
const PROFS = {}; for (const [cn, c] of Object.entries(D.classes)) PROFS[cn] = c.prof || { simple: false, martial: false, list: [], armor: [] };
const profOk = name => profList().list.some(x => lc(name).startsWith(x.replace(/s$/, '')));
/* The Elephant in the Room notes: guides store them in two shapes (bard: elephant_in_the_room.depends_on_eitr,
   druid complete: eitr.dependent_keys). EITR() gives one view: { source, page, note(name, kind) }. */
function EITR() {
  const e = G.elephant_in_the_room || G.eitr; if (!e) return null;
  const dep = e.depends_on_eitr || {}; const keys = new Set((e.dependent_keys || []).map(lc));
  return { source: e.source, page: e.page, note(n, kind = 'feat') {
    if (dep[n]) return dep[n];
    const k = [kind + ':' + n, 'eitr-' + kind + ':' + n, 'companion-feat:' + n].map(lc);
    return k.some(x => keys.has(x)) ? `Changes under The Elephant in the Room. See the guide p.${e.depends_page || e.page}.` : null;
  } };
}
