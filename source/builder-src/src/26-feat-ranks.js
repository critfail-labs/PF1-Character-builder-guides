/* ---------- every feat ranked ----------
   A class guide rates the feats it talks about; rating() (00-core.js) takes those stars first. For every other feat it asks here:
   the ranking of the Ultimate Feat Guide (26-feat-ranks-data.js) has all feats in order, with stars for each class and overall.
   It is unpacked the first time a feat has no stars from a class guide: on the Feats tab, never for the start.
   - Stars: the best of the classes the character has; a class the ranking doesn't know (NPC classes) gets the overall stars.
   - The overall place also orders feats with the same stars (rankInfo in 25-ratings.js).
   - A rating from here has `place` and `of` and no guide `g`: sq() and ratingWords() say so. */
const FR = { feats: null, mythic: null, eitr: null, notes: null, eitrStars: null, words: null, waits: false };
const rankTable = t => { const names = t.names.split('\n'); return { ...t, names, at: new Map(names.map((n, i) => [lc(n), i])) }; };
/** Whether the ranking can be read. In the first moment of the start it can't yet: then the tab is drawn again a moment later. */
function featRanksReady() {
  if (FR.feats) return true;
  if (document.readyState === 'loading') { if (!FR.waits) { FR.waits = true; whenRead(() => render()); } return false; }
  const byName = o => new Map(Object.entries(o).map(([n, v]) => [lc(n), v]));
  unnoted(() => { const { feats, mythic, eitr, notes, eitrStars } = FEAT_RANKS; Object.assign(FR, { mythic: rankTable(mythic), eitr: rankTable(eitr), notes: byName(notes), eitrStars: byName(eitrStars), feats: rankTable(feats) }); }); // unnoted: too much to keep for the next start
  return true;
}
/** [table, place in it] of a feat, or null. "Weapon Focus (longsword)" is found as Weapon Focus. */
function featPlace(name, tables = ['feats', 'mythic', 'eitr']) {
  if (!featRanksReady()) return null;
  for (const n of [lc(name), baseName(name)]) for (const k of tables) { const i = FR[k].at.get(n); if (i !== undefined) return [FR[k], i]; }
  return null;
}
/** The classes whose stars count: those the character has levels in, on both sides of a gestalt. */
const rankClasses = () => [...new Set([C.cls, ...(C.classLevels || []).slice(0, C.level), ...(gestaltOn() ? [C.cls2, ...(C.classLevels2 || []).slice(0, C.level)] : [])])].filter(c => FR.feats.cls[c]);
/** The rating of a feat that no class guide of the character rates, or null. mythic: of a mythic feat. */
function rankedFeat(name, mythic = false) {
  const p = featPlace(name, mythic ? ['mythic'] : undefined); if (!p) return null;
  const [t, i] = p, n = t.names[i], classes = rankClasses(), best = Math.max(0, ...classes.map(c => +t.cls[c][i])), barred = classes.length > 0 && !best;
  const eitr = C.eitr && t === FR.feats ? FR.eitrStars.get(lc(n)) : undefined; if (eitr === 0) return null; // removed there
  return { n, kind: 'feat', rating: barred ? 1 : eitr || best || +t.stars[i], overall: +t.stars[i], place: i + 1, of: t.names.length, mythic: t === FR.mythic,
    note: barred ? 'Your class can\'t normally take it.' : FR.notes.get(lc(n)) || '' };
}
/** "3/5 for fighter, number 120 of 3,445 feats": where the stars of a feat come from, when it is not a class guide. */
const rankWords = r => `${r.rating}/5${rankClasses().length ? ` for ${rankClasses().map(lc).join(' or ')}` : ''}, number ${r.place.toLocaleString('en-US')} of ${r.of.toLocaleString('en-US')} ${r.mythic ? 'mythic feats' : 'feats'} overall`;
/** What the search of the Feats tab looks in besides the name: "trip", "extra attack", "aoo"... */
function featWords(name) {
  const p = featPlace(name, ['feats']); if (!p) return '';
  return unnoted(() => (FR.words ||= FEAT_WORDS.split('\n')))[p[1]];
}
