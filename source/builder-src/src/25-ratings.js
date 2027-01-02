/* ---------- build focus and rating order ----------
   Every list of options (feats, spells, traits, archetypes, talents, items) is sorted the same way:
     1. options your build focus names (the guide build path you follow), best-rated first;
     2. the guide's 5, 4 and 3-star options (a spell whose role tags fit the path's roles goes first among equals);
     3. 2 and 1-star options; 4. options the guide does not rate.
   Feats all have stars (26-feat-ranks.js), and among equal stars the better place in the ranking goes first.
   The build focus is the build path the character was quick-started from, or one picked on the Start tab
   (C.focus = { guide, path }; { off: true } turns it off). Guides rate options for the class as a whole, so
   "rated for this build" means: named in that path's plan, or matching its roles. */
function focusRef() {
  const f = C.focus; if (f && f.off) return null; if (f && f.guide) return f;
  const t = C.template; return t && t.path != null ? { guide: t.guide, path: t.path, auto: true } : null;
}
function focusPath() {
  const f = focusRef(); if (!f) return null;
  const g = fullGuide(D.guide_list.find(x => x.guide === f.guide)); const bp = g && ((g.build_paths || []).find(b => b.n === f.path) || workshopByKey(f.path));
  return bp ? { g, bp, auto: !!f.auto } : null;
}
// Build path tags (melee, control, healer...) -> the role tags guides put on spell ratings (ctrl, heal, buff...)
const ROLE_TAGS = { control: ['ctrl'], controller: ['ctrl'], ctrl: ['ctrl'], debuffer: ['ctrl', 'curse'], support: ['buff', 'party', 'heal'], buff: ['buff'], buffer: ['buff'], leader: ['buff', 'party'], healer: ['heal'], blaster: ['blast', 'dmg', 'evo'], blast: ['blast', 'dmg'], damage: ['dmg', 'blast'], striker: ['dmg'], summoner: ['sum'], enchanter: ['ench'], face: ['face', 'ench'], social: ['face'], defense: ['def'], defence: ['def'], defender: ['def'], tank: ['def'], utility: ['util', 'info'], skills: ['util', 'skill'], scout: ['info', 'move'], stealth: ['ill'], melee: ['melee'], gish: ['gish', 'melee'], necromancer: ['necro'], undead: ['necro'], fear: ['fear'], ranged: ['ray', 'snipe', 'range'], archer: ['snipe', 'range'], companion: ['comp'], 'wild shape': ['shape', 'form'], mounted: ['mount'], mobile: ['move'], flight: ['move'] };
const FOCUS = { key: null, names: new Set(), roles: new Set(), fp: null };
// Names the followed path mentions (feats, spells, traits, items, archetypes, talents...), lower case; cached per path.
function focusInfo() {
  const fp = focusPath(); const key = fp ? fp.g.guide + '|' + fp.bp.n : '';
  if (FOCUS.key === key) return FOCUS;
  Object.assign(FOCUS, { key, names: new Set(), roles: new Set(), fp });
  if (!fp) return FOCUS;
  const bp = fp.bp;
  for (const t of bp.tags || []) for (const r of ROLE_TAGS[lc(t)] || []) FOCUS.roles.add(r);
  const text = [...(bp.build || []).filter(x => !/^(race|scores?|abilit|skills?)/i.test(x.what)).map(x => x.text), ...(bp.levels || []).map(l => l.text), ...(bp.items || []).map(i => i.item)].join(' ; ');
  const low = lc(text); const seen = new Set(); const hits = []; // [start, end, name]
  const look = n => { const k = lc(n); if (k.length < 4 || seen.has(k)) return; seen.add(k);
    for (let i = low.indexOf(k); i >= 0; i = low.indexOf(k, i + 1))
      // whole words, written with a capital (so "light armor" is not the spell Light)
      if (!/[a-z0-9]/.test(low[i - 1] || ' ') && !/[a-z0-9]/.test(low[i + k.length] || ' ') && /[A-Z0-9]/.test(text[i])) hits.push([i, i + k.length, k]); };
  for (const list of [D.feats, D.spells, D.traits, D.archetypes, D.items]) for (const x of list) look(x.n);
  for (const x of RLIST) look(x.n);
  // a name inside a longer name ("Resistance" in "Cloak of Resistance") does not count there
  for (const h of hits) if (!hits.some(o => o !== h && o[0] <= h[0] && o[1] >= h[1] && o[1] - o[0] > h[1] - h[0])) FOCUS.names.add(h[2]);
  // spells in the plan's spell rows, however they are written ("greater invisibility" is Invisibility, Greater)
  for (const x of bp.build || []) if (/spell|extract|formula/i.test(x.what)) for (const s of x.text.split(/[,.;:()]|\b(?:and|then|or)\b/)) { const sp = s.trim().length > 3 && spellNamed(s); if (sp) FOCUS.names.add(lc(sp.n)); }
  return FOCUS;
}
const baseName = n => lc(String(n).replace(/\s*\(.*\)\s*$/, ''));
// { r: rating or null, named: in the build path, role: fits its roles, score: lower sorts first }
function rankInfo(kind, name) {
  if (plainMode()) return { r: null, named: false, role: false, score: 0 };
  const F = focusInfo(); const r = rating(kind, name); const v = r && !r.removed ? rnum(r) : 0;
  const named = F.names.has(lc(name)) || F.names.has(baseName(name));
  const role = !!(r && F.roles.size && (r.tags || []).some(t => F.roles.has(t)));
  return { r, named, role, score: (named ? 0 : 10000) + (v >= 3 ? 0 : 1000) + (6 - v) * 100 - (role ? 50 : 0) };
}
/** What a list shown to the player is sorted by: the score, and among equal feats the place in the ranking (under 50, so it only parts equals).
    The feats Quick build fills in go by the score alone (topRated): a tested build must stay as its guide describes it. */
const listScore = (kind, name, info = rankInfo(kind, name)) => info.score + (kind === 'feat' ? (featPlace(name) || [0, 4999])[1] / 100 : 0);
// Comparator for records with .n (or names): build-path picks, then 5-4-3 stars, then the rest, then by name
const rankCmp = (kind, nameOf = x => x.n) => { const cache = new Map(); const sc = x => { const n = nameOf(x); if (!cache.has(n)) cache.set(n, listScore(kind, n)); return cache.get(n); }; return (a, b) => sc(a) - sc(b) || String(nameOf(a)).localeCompare(String(nameOf(b))); };
// The "BUILD" / "role" badge next to an option
function fitTag(kind, name, info) {
  const x = info || rankInfo(kind, name); const F = FOCUS;
  if (x.named) return `<b class="fit" title="Named in your build path: ${esc(F.fp ? F.fp.bp.name : '')}">BUILD</b>`;
  if (x.role) return `<b class="fit role" title="Its guide role tags (${esc((x.r.tags || []).join(', '))}) fit your build path's roles">role</b>`;
  return '';
}
// Plain-text stars for <option> labels: "★★★★☆ build · Combat"
function starLabel(kind, name, rest) {
  const x = rankInfo(kind, name); const n = x.r && !x.r.removed ? rnum(x.r) : 0;
  return [n ? '★'.repeat(n) + '☆'.repeat(5 - n) : '', x.named ? 'BUILD' : x.role ? 'role' : '', rest || ''].filter(Boolean).join(' · ');
}
// Key that changes when the order of a rated list can change (class, guide, gestalt, EitR, focus)
const rankKey = () => [USED, C.eitr, C.hide35, focusInfo().key, HBP.gen, techKey()].join('|'); // HBP.gen: homebrew feats and traits changed
// The build-focus picker on the Start tab: the build paths of the class guide(s)
function focusSelect() {
  const f = focusRef(); const cur = f && !f.auto ? f.guide + '|' + f.path : C.focus && C.focus.off ? 'off' : '';
  const auto = C.template && C.template.path != null ? `Automatic: the path you quick-started (${C.template.build.replace(/^Build path \d+: /, '')})` : 'Automatic: none (quick start a build path to set one)';
  let o = `<option value="">${esc(auto)}</option><option value="off" ${cur === 'off' ? 'selected' : ''}>None: the guide's ratings only</option>`;
  for (const g of [G, G2]) if (g && (g.build_paths || []).length) o += `<optgroup label="${esc(g.title)}">${g.build_paths.map(p => { const v = g.guide + '|' + p.n; return `<option value="${esc(v)}" ${v === cur ? 'selected' : ''}>${'★'.repeat(p.rating || 0)} ${esc(p.name)}</option>`; }).join('')}</optgroup>`;
  return `<select data-focus-sel style="max-width:100%">${o}</select>`;
}
function setFocus(v) { C.focus = !v ? null : v === 'off' ? { off: true } : { guide: v.slice(0, v.lastIndexOf('|')), path: +v.slice(v.lastIndexOf('|') + 1) }; }
