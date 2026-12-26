/* ---------- archetype features ----------
   What an archetype gives, by class level. The names and levels come from build_data.py (gives: [[name, level], ...],
   archetype_features.py); the rules text of one feature is cut out of the archetype's own text.
   Used by sheetFeatures (78-sheet.js), so the sheet, the search and every export list them like class features. */
const ARCH_SPOTS = new Map(); // archetype -> [{ n, at, end }], in text order
function archSpots(a) {
  if (ARCH_SPOTS.has(a.n + '|' + a.cls)) return ARCH_SPOTS.get(a.n + '|' + a.cls);
  const text = String(a.text || ''), quote = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const list = [...new Set((a.abil || []).map(x => x.replace(/\s*\([^)]*\)\s*$/, '')))].map(n => { const m = new RegExp('(?:^|\\n)[ \\t]*(' + quote(n) + '(?: ?\\((?:Ex|Su|Sp|Ps)[^)\\n]*\\))? ?:)').exec(text); return m ? { n, at: m.index + m[0].length - m[1].length } : null; })
    .filter(Boolean).sort((x, y) => x.at - y.at);
  list.forEach((x, i) => { x.end = i + 1 < list.length ? list[i + 1].at : text.length; });
  ARCH_SPOTS.set(a.n + '|' + a.cls, list); return list;
}
function archFeatureText(archName, feature) {
  const a = ARCH.get(lc(archName)); if (!a) return '';
  const s = archSpots(a).find(x => x.n === feature); return s ? String(a.text).slice(s.at, s.end).trim() : '';
}
/** The features the held archetypes have given so far: [{ n, cls, n0, last, l, arch }]. */
function archFeatures() {
  const out = [];
  for (const an of C.archetypes || []) { const a = ARCH.get(lc(an)), cls = archClassOf(a); if (!cls) continue;
    const have = levelsIn(cls, C.level);
    for (const [n, lvl] of a.gives || []) if (lvl <= have) out.push({ n, cls, n0: lvl, last: lvl, l: charLevelOf(cls, lvl) || lvl, arch: a.n }); }
  return out;
}
