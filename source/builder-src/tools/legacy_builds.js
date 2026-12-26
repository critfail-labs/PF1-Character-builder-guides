// Writes src/53-legacy-data.js: the builds that were suggested before and are on the lists no more (format: src/53-legacy.js).
// Usage: node legacy_builds.js <src folder> <scores.json> <notes.json> <src folder of an earlier version>...
//   scores.json  { classes: { class: [{ from, n, score, ranks, race, w, sharp }] }, styles: { id: [[from, name, score, ranks, more]] } }: every build tried in
//                the last cut (sim/legacy_scores.py, kept with the simulator)
//   notes.json   { "from|name": "what the player should know before building it" }
// A class's legacy builds: the plans of its guide that aren't on its list (all were suggested before v0.45), what earlier lists had, and
// our own builds that are on no list at all. A style's: what its earlier lists had. Run it after every new cut, with the version before it.
const fs = require('fs'), path = require('path'), [src, scoresFile, notesFile, ...before] = process.argv.slice(2);
const read = (dir, file, names) => { const f = path.join(dir, file); return fs.existsSync(f) ? new Function(`${fs.readFileSync(f, 'utf8')};return [${names.map(n => `typeof ${n} === 'undefined' ? undefined : ${n}`)}]`)() : []; };
const classKey = b => `${b.from}|${b.n}`, styleKey = x => `${x[0]}|${x[1]}`;
/** What a version's lists and legacy lists hold; ready-made builds have rows of their own on the Start tab. */
function lists(dir) {
  const [S = {}] = read(dir, '52-play-style-data.js', ['PLAY_STYLE_BUILDS']), [K = {}] = read(dir, '53-class-builds-data.js', ['CLASS_BUILDS']), [LK = {}, LS = {}] = read(dir, '53-legacy-data.js', ['LEGACY_CLASS_BUILDS', 'LEGACY_STYLE_BUILDS']);
  return { K, S, classes: c => [...(K[c] || []), ...(LK[c] || [])].filter(b => b.from !== 'ready'), styles: s => [...(S[s] || []), ...(LS[s] || [])].filter(x => x[0] !== 'ready') };
}
/** A build of an earlier list that wasn't tried again: only how it was tuned, no numbers. */
const untried = ({ score, ranks, ...b }) => b, tuneOf = x => { const { fun, ...m } = (x.length > 3 && x[x.length - 1] && !Array.isArray(x[x.length - 1]) && typeof x[x.length - 1] === 'object') ? x[x.length - 1] : {}; return m; };
const scores = JSON.parse(fs.readFileSync(scoresFile, 'utf8')), notes = JSON.parse(fs.readFileSync(notesFile, 'utf8')), now = lists(src), then = before.map(lists), js = JSON.stringify;
const noted = (from, n) => (notes[`${from}|${n}`] ? { note: notes[`${from}|${n}`] } : {}), had = (kind, k) => then.flatMap(v => v[kind](k)), first = (l, key) => l.filter((b, i) => l.findIndex(x => key(x) === key(b)) === i);
const classes = {}, styles = {}, onAny = new Set([...Object.values(now.K).flat().map(classKey), ...Object.values(now.S).flat().map(styleKey)]);
for (const [c, tried] of Object.entries(scores.classes)) { const on = new Set((now.K[c] || []).map(classKey)), old = had('classes', c), was = new Set(old.map(classKey));
  const l = first([...tried.filter(b => b.from !== 'workshop' || was.has(classKey(b)) || !onAny.has(classKey(b))), ...old.map(untried)], classKey).filter(b => !on.has(classKey(b)));
  if (l.length) classes[c] = l.map(({ why, mix, ...b }) => ({ ...b, ...noted(b.from, b.n) })); }
for (const [s, tried] of Object.entries(scores.styles)) { const on = new Set((now.S[s] || []).map(styleKey)), old = had('styles', s), was = new Set(old.map(styleKey));
  const l = first([...tried.filter(b => was.has(styleKey(b))), ...old.map(x => [x[0], x[1], null, null, tuneOf(x)])], styleKey).filter(b => !on.has(styleKey(b)));
  if (l.length) styles[s] = l.map(([from, n, score, ranks, more]) => [from, n, score, ranks, { ...more, ...noted(from, n) }]); }
const table = (name, t) => `const ${name} = {\n${Object.keys(t).sort().map(k => `  ${js(k)}: [\n${t[k].map(b => `    ${js(b)},\n`).join('')}  ],\n`).join('')}};\n`;
fs.writeFileSync(path.join(src, '53-legacy-data.js'), `/* Written by tools/legacy_builds.js; the format is explained in 53-legacy.js. */\n${table('LEGACY_CLASS_BUILDS', classes)}${table('LEGACY_STYLE_BUILDS', styles)}`);
const count = t => Object.values(t).reduce((n, l) => n + l.length, 0), names = new Set([...Object.values(classes).flat().map(b => `${b.from}|${b.n}`), ...Object.values(styles).flat().map(x => `${x[0]}|${x[1]}`)]);
console.log(count(classes), 'on class lists,', count(styles), 'on play style lists,', names.size, 'different builds,', [...names].filter(k => notes[k]).length, 'with a note');
