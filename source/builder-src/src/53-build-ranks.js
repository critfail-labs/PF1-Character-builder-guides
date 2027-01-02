/* ---------- Rank graph: how a listed build does at low, middle and high levels ----------
   Every build in the play style lists (52-play-styles.js) and the class lists (53-class-builds.js) has a small graph button
   that shows or hides a line graph under its text: its `ranks`, the place among the builds tried for that list at each of
   RANK_LEVELS (0 last, 50 the middle, 100 the best). The numbers come with the lists, so a new cut of the lists or one more
   build needs no work here; a build without ranks has no button.
   The button carries all the graph needs (data-ranks, data-in), so a click draws it in place, without a render(). */
/** A list of builds with the highest score on top, whatever else is said about them; those without a score come last, equals keep their order. */
const strongestFirst = list => list.slice().sort((a, b) => (b.score ?? -1) - (a.score ?? -1));
/** The score beside a build's name: its place among the builds tried, over all of RANK_LEVELS. */
const scoreText = (b, where) => b.score == null ? '' : ` <span class="small mut" title="As good as or better than ${Math.min(99, b.score)}% of the ${esc(where)} builds tried, over levels ${RANK_LEVELS[0]} to ${RANK_LEVELS[RANK_LEVELS.length - 1]}">· score <b>${b.score}</b></span>`;
const RANKS_OPEN = new Set(); // keys of the graphs that are open, so that they stay open when the page is drawn again

/** What the line does, in words. */
function rankTrend(ranks) {
  const best = Math.max(...ranks), low = Math.min(...ranks), mean = l => l.reduce((a, b) => a + b, 0) / l.length, change = mean(ranks.slice(-2)) - mean(ranks.slice(0, 2));
  if (best - low <= 20) return 'Holds about the same place at every level.';
  if (change >= 15) return 'A late bloomer: ranks higher at high levels.';
  if (change <= -15) return 'An early bloomer: ranks higher at low levels.';
  return `Best at level ${RANK_LEVELS[ranks.indexOf(best)]}, lowest at level ${RANK_LEVELS[ranks.indexOf(low)]}.`;
}
/** The graph; the row of numbers under the levels is its table. where: the list the ranks belong to ("Guns", "Slayer"). */
function rankGraph(ranks, where) {
  const W = 360, left = 78, right = 336, top = 14, bottom = 104, first = RANK_LEVELS[0], last = RANK_LEVELS[RANK_LEVELS.length - 1];
  const x = l => Math.round(left + (l - first) / (last - first) * (right - left)), y = r => Math.round(bottom - r / 100 * (bottom - top)), at = ranks.map((r, i) => [x(RANK_LEVELS[i]), y(r)]);
  const line = [[100, '100 best'], [50, '50 middle'], [0, '0 last']].map(([r, t]) => `<line class="rg-grid" x1="${left - 12}" x2="${right + 12}" y1="${y(r)}" y2="${y(r)}"/><text x="${left - 18}" y="${y(r) + 4}" text-anchor="end">${t}</text>`).join('');
  const points = at.map(([px, py], i) => `<g class="rg-pt"><title>Level ${RANK_LEVELS[i]}: rank ${ranks[i]} of 100 among the ${esc(where)} builds tried</title><rect x="${px - 20}" y="0" width="40" height="146"/><circle cx="${px}" cy="${py}" r="4.5"/><text x="${px}" y="124" text-anchor="middle">${RANK_LEVELS[i]}</text><text class="rg-val" x="${px}" y="141" text-anchor="middle">${ranks[i]}</text></g>`).join('');
  return `<svg class="rankgraph" viewBox="0 0 ${W} 146" role="img" aria-label="Rank among the ${esc(where)} builds tried: ${ranks.map((r, i) => `${r} at level ${RANK_LEVELS[i]}`).join(', ')}">${line}<text x="${left - 18}" y="124" text-anchor="end">Level</text><text x="${left - 18}" y="141" text-anchor="end">Rank</text><polyline points="${at.map(p => p.join()).join(' ')}"/>${points}</svg>
   <div class="small"><b>${rankTrend(ranks)}</b> <span class="mut">Place among the ${esc(where)} builds tried. A falling line means the others gain more, not that this build gets weaker.</span></div>`;
}
/** The button for a build's row, beside "Guide" in the last cell so that it never breaks up the text, and, with rankBox(), the place under the text where the graph opens. key: unique on the page. */
const rankBtn = (key, ranks, where) => ranks && ranks.length === RANK_LEVELS.length ? ` <button class="btn rankbtn" data-act="rank" data-k="${esc(key)}" data-ranks="${ranks.join()}" data-in="${esc(where)}" aria-expanded="${RANKS_OPEN.has(key)}" aria-label="Rank by level" title="Show or hide how it ranks at levels ${RANK_LEVELS.join(', ')}"><svg viewBox="0 0 16 12" aria-hidden="true"><path d="M1 0v11h15M3.5 8l3.5-4 3 2.5L15 1"/></svg></button>` : '';
const rankBox = (key, ranks, where) => `<div class="rankbox">${rankBtn(key, ranks, where) && RANKS_OPEN.has(key) ? rankGraph(ranks, where) : ''}</div>`;
/** A click on the button (90-events.js). */
function rankAct(t) {
  const { k, ranks, in: where } = t.dataset, open = !RANKS_OPEN.has(k); RANKS_OPEN[open ? 'add' : 'delete'](k);
  t.setAttribute('aria-expanded', open); t.closest('tr').querySelector('.rankbox').innerHTML = open ? rankGraph(ranks.split(',').map(Number), where) : '';
}
