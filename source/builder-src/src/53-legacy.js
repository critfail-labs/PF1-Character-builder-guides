/* ---------- Legacy builds ----------
   Builds that were suggested in an earlier version and that others have passed since: they are off the lists of 52-play-styles.js
   and 53-class-builds.js, but they stay in the builder. A button at the end of each list shows them, labelled "Legacy"; they open and
   build like the others. The data (53-legacy-data.js) is written by tools/legacy_builds.js after every new cut:
     LEGACY_CLASS_BUILDS { class: [{ n, from, score, ranks, race, w, sharp, note }] }      as in CLASS_BUILDS
     LEGACY_STYLE_BUILDS { style id: [[from, name, score, ranks, more]...] }               as in PLAY_STYLE_BUILDS, more.note
       score, ranks  its place in the last tests; none if it wasn't in them
       note          what to know before building it: a rule it breaks, a pick that isn't possible */
let LEGACY_ON = false; // both lists: whoever wants the old builds wants them everywhere
const LEGACY_CHIP = ' <span class="chip" title="Suggested in an earlier version; others do better in the tests now">Legacy</span>';

/** A class's legacy builds, in the format of classPlans(). */
const legacyPlans = cls => classPlans(cls, LEGACY_CLASS_BUILDS[listClass(cls)] || []);
const legacyNote = b => b.note ? `<div class="small warn">${esc(b.note)}</div>` : '';
/** The end of a list: a row with the button, and under it the n legacy builds when they are shown. make: only called then, since it unpacks the guides. */
const legacyRows = (n, make) => n ? `<tr class="styleFun"><th colspan="4"><button class="btn" data-act="legacy" aria-expanded="${LEGACY_ON}">${LEGACY_ON ? 'Hide' : 'Show'} ${n} legacy build${n > 1 ? 's' : ''}</button> <span class="small">Suggested in earlier versions. Others do better in the tests now, but these still build.</span></th></tr>${LEGACY_ON ? make().join('') : ''}` : '';
/** A click on the button: shows or hides them, and stays on the button of the same card. */
function legacyAct(t) {
  const card = t.closest('#playStyles') ? '#playStyles' : '#classBuilds'; LEGACY_ON = !LEGACY_ON; render();
  const b = document.querySelector(`${card} [data-act="legacy"]`); if (b) b.focus({ preventScroll: true });
}
