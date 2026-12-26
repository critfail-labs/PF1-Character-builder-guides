/* ---------- rules text of a class feature ----------
   featureText("Barbarian", "Trap sense +2") -> the "Trap Sense (Ex): ..." entry of the class text, '' when there is none.
   Used by every export (r20Features, 86-roll20-common.js), so a sheet on a virtual tabletop explains its own features.

   The class table and the class text name things a little differently ("sneak attack +3d6" / "Sneak Attack", "Improved
   inspiring poise" / "inspiring poise"), so names are compared by featKey(). Entries start with "Name (Ex):" at the
   beginning of a line. An entry runs to the next feature in the class's own feature list, so lists inside it (rage
   powers, ki powers) stay with it up to FEATURE_MAX characters; an entry inside another one (Fascinate, under Bardic
   Performance) runs to the next entry of any kind. */
const FEATURE_MAX = 5000;
const featKey = s => lc(s).replace(/[’‘]/g, "'").replace(/\s*\([^)]*\)?/g, '').replace(/^\d+(st|nd|rd|th) /, '').replace(/^[+-]\d+ /, '').replace(/\s+[+-]?\\?_?\d.*$/, '').replace(/ any distance$/, '').replace(/ increases?$/, '').replace(/s$/, '').trim();
// Table names whose rules sit under another entry
const FEATURE_ALIAS = [
  [/^poison immunity$/, 'poison resistance'], [/^(bloodline|order|discipline) (power|feat|spell|ability)$/, m => m[1] === 'discipline' ? 'psychic discipline' : m[1]],
  [/^mystery spell$/, 'mystery'], [/^utility wild talent$/, 'wild talent'], [/^spirit power$/, 'spirit'], [/^ki strike$/, 'ki pool'],
  [/^(second|third|fourth) aspect$/, 'shifter aspect'], [/^dr$/, 'damage reduction'], [/^(summon monster( [ivx]+)?|gate)$/, 'summon monster i'], [/^bonus combat feat$/, 'bonus feat'],
];
const FEATURE_INDEX = new Map(); // class -> { all: [{ key, at, end }] }
function featureIndex(cls) {
  if (FEATURE_INDEX.has(cls)) return FEATURE_INDEX.get(cls);
  const c = CLS(cls) || {}, main = new Set((c.features || []).map(featKey)), text = String(c.text || ''), all = [];
  const table = text.search(/^\| *(Level|1st)/m), from = table < 0 ? 0 : table; // the entries follow the class table
  for (const m of text.matchAll(/^([A-Z][^\n:|]{1,60}?)(?: \((?:Ex|Su|Sp|Ps)[^)\n]*\))?(?: \([^)\n]*\))?:(?= |$)/gm)) if (m.index >= from) all.push({ key: featKey(m[1]), at: m.index, main: main.has(featKey(m[1])) });
  const stop = text.slice(from).search(/^(?:Alternate |Favored Class|[A-Z][\w' -]+ \([^)\n]*pg\. ?\d+[^)\n]*\):)/m), last = stop < 0 ? text.length : from + stop; // racial favored class options end the entries
  const list = all.filter(x => x.at < last);
  list.forEach((x, i) => { const n = list.slice(i + 1).find(y => y.main || !x.main); x.text = text.slice(x.at, n ? n.at : last).trim(); });
  FEATURE_INDEX.set(cls, list); return list;
}
function featureText(cls, name) {
  if (cls === VMC) return vmcText(name); // 66-variant-multiclass.js
  if (cls === SOUL_CLASS) return borrowedText(); // 57-soul-orthodoxy.js
  if (cls === OBEY) return obedienceText(name); // 66-obedience.js
  const list = featureIndex(cls), find = k => list.find(x => x.main && x.key === k) || list.find(x => x.key === k);
  const key = featKey(name); let hit = find(key);
  if (!hit) for (const [re, to] of FEATURE_ALIAS) { const m = re.exec(key); if (m) { hit = find(featKey(typeof to === 'function' ? to(m) : to)); break; } }
  // "second judgment" has its own entry, "second implement" doesn't: try without the ordinal, "greater" and the like
  if (!hit) hit = find(key.replace(/^(second|third|fourth|fifth|greater|improved|major|advanced|expanded|additional) /, ''));
  if (!hit && key.length > 5) hit = list.find(x => x.key.startsWith(key + ' ') || key.startsWith(x.key + ' ') || x.key.endsWith(' ' + key));
  if (!hit) return '';
  if (hit.text.length <= FEATURE_MAX) return hit.text;
  const cut = hit.text.lastIndexOf('\n', FEATURE_MAX);
  return hit.text.slice(0, cut > FEATURE_MAX / 2 ? cut : FEATURE_MAX).trim() + '\n\n(Shortened. The full list is in the class\'s rules.)';
}
/** A class feature of the level table, linked to its rules text (90-events.js) when the reference files have one. */
const FEATURE_KNOWN = new Map();
function featureLink(cls, name) {
  const k = cls + '|' + name; if (!FEATURE_KNOWN.has(k)) FEATURE_KNOWN.set(k, !!featureText(cls, name));
  return FEATURE_KNOWN.get(k) ? ruleLink('cfeat', k, name) : esc(name);
}
