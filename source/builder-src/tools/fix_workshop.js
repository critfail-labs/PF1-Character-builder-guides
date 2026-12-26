// Replaces builds of src/53-workshop-data.js by corrected versions, where they stand; a build that isn't there yet is an error.
// Usage: node tools/fix_workshop.js <source folder> <corrections.js>...   (a file is a list of builds in the WORKSHOP format)
const fs = require('fs'), [src, ...files] = process.argv.slice(2), target = src + '/src/53-workshop-data.js';
const FIELDS = ['n', 'cls', 'lv', 'arch', 'race', 'std', 's', 'even', 'w', 't', 'st', 'f', 'o', 'p', 'r'];
const quote = s => "'" + String(s).replace(/\\/g, '\\\\').replace(/'/g, "\\'").replace(/\n/g, ' ') + "'", key = k => /^(\d+|[A-Za-z_]\w*)$/.test(k) ? k : quote(k);
const text = v => typeof v === 'string' ? quote(v) : Array.isArray(v) ? `[${v.map(text).join(', ')}]` : v && typeof v === 'object' ? `{ ${Object.entries(v).map(([k, x]) => `${key(k)}: ${text(x)}`).join(', ')} }` : String(v);
let data = fs.readFileSync(target, 'utf8'); const read = t => eval(t.slice(t.indexOf('const WORKSHOP = ') + 17, t.lastIndexOf(']') + 1)), lost = [], changed = [];
const same = (a, b) => JSON.stringify(FIELDS.map(k => a[k] ?? '')) === JSON.stringify(FIELDS.map(k => b[k] ?? ''));
for (const f of files) {
  const t = fs.readFileSync(f, 'utf8');
  for (const w of eval(t.slice(/^[^\/\n]*\[\s*(?:\{.*)?$/m.exec(t).index, t.lastIndexOf(']') + 1).replace(/^[^\[]*/, ''))) {
    const now = read(data), i = now.findIndex(x => x.n === w.n); if (i < 0) { lost.push(w.n); continue; }
    const odd = Object.keys(w).filter(k => !FIELDS.includes(k)); if (odd.length) { lost.push(`${w.n} (unknown: ${odd})`); continue; }
    if (same(now[i], w)) continue;
    const start = data.indexOf(`  { n: ${quote(w.n)},`), next = now[i + 1] ? data.indexOf(`  { n: ${quote(now[i + 1].n)},`) : data.lastIndexOf('\n]') + 1; if (start < 0 || next < start) { lost.push(`${w.n} (not found in the text)`); continue; }
    const tail = data.slice(start, next).match(/\n(?:\s*\/\/.*\n)*$/)[0]; // a comment line before the next build stays
    data = data.slice(0, start) + `  { ${FIELDS.filter(k => w[k] != null).map(k => `${k}: ${text(w[k])}`).join(', ')} },` + tail + data.slice(next); changed.push(w.n);
    if (read(data).length !== now.length) throw new Error('the list broke at ' + w.n);
  }
}
if (!lost.length) fs.writeFileSync(target, data);
console.log(`${changed.length} corrected: ${changed.join('; ') || 'none'}${lost.length ? '\nNothing written. Problems: ' + lost.join('; ') : ''}`); process.exit(lost.length ? 1 : 0);
