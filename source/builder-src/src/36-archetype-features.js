/* ---------- archetype features ----------
   What an archetype gives, by class level. The names and levels come from the rules data (gives: [[name, level], ...],
   archetype_features.py; powers inside a longer entry, such as the deeds under "Deeds": archetype_powers.py); the rules
   text of one feature is cut out of the archetype's own text, the way entries() in archetype_features.py does it.
   Used by sheetFeatures (78-sheet.js), so the sheet, the search and every export list them like class features. */
const ARCH_SPOTS = new Map(); // archetype -> [{ n, at, end }], in text order
const ARCH_KIND = '\\((?:\\w+, )?(?:Ex|Su|Sp|Ps)\\b[^)\\n]*\\)';
const ARCH_HEADS = [n => `((?:^|\\n)[ \\t]*)${n}(?: ?\\((?:Ex|Su|Sp|Ps)[^)\\n]*\\))? ?:`, // "Name (Ex): ...", then "Name (Ex) At 3rd level ...", "Name*: ..." and one in the middle of a line
  n => `((?:^|\\n)[ \\t]*|[.!?] )${n}(?:\\*? ?${ARCH_KIND}\\*? ?:?(?=\\s)|\\*:)`];
const ARCH_FOLLOWS = /\n(?:Code of Conduct|Oath Spells|Deities|Mercy \(Su\)|Recommended [A-Z][a-z]+|Phantom Weapon Ability Descriptions|Table[^\n]*):?(?=\s|$)/; // ends the feature before it
const ARCH_NEXT = /\n[^\n]*\b(?:gains?|learns|use) the following [^\n.]*\.$/; // "At 5th level, she gains the following deeds." belongs to what comes next
function archSpots(a) {
  if (ARCH_SPOTS.has(a.n + '|' + a.cls)) return ARCH_SPOTS.get(a.n + '|' + a.cls);
  const text = String(a.text || ''), quote = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const spot = n => { for (const head of ARCH_HEADS) { const m = new RegExp(head(quote(n))).exec(text); if (m) return { n, at: m.index + m[1].length }; } return null; };
  const list = [...new Set((a.abil || []).map(x => x.replace(/\s*\([^)]*\)\s*$/, '')))].map(spot).filter(Boolean).sort((x, y) => x.at - y.at);
  list.forEach((x, i) => { x.end = i + 1 < list.length ? list[i + 1].at : text.length; });
  ARCH_SPOTS.set(a.n + '|' + a.cls, list); return list;
}
function archFeatureText(archName, feature) {
  const a = ARCH.get(lc(archName)); if (!a) return '';
  const s = archSpots(a).find(x => x.n === feature); return s ? String(a.text).slice(s.at, s.end).split(ARCH_FOLLOWS)[0].trim().replace(ARCH_NEXT, '').trim() : '';
}
/** The features the held archetypes have given so far: [{ n, cls, n0, last, l, arch }]. */
function archFeatures() {
  const out = [];
  for (const an of C.archetypes || []) { const a = ARCH.get(lc(an)), cls = archClassOf(a); if (!cls) continue;
    const have = levelsIn(cls, C.level);
    for (const [n, lvl] of a.gives || []) if (lvl <= have) out.push({ n, cls, n0: lvl, last: lvl, l: charLevelOf(cls, lvl) || lvl, arch: a.n }); }
  return out;
}
