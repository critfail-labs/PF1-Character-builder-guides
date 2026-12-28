// A browser that hands the page an empty storage although a character is kept (00-storage.js): nothing is written over it, the page
// starts again and has it; a real first visit saves as ever; it never starts again for ever. Usage: node storage.js <page>
const path = require('path'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
let bad = 0, n = 0; const ok = (c, m) => { n++; if (!c) { bad++; console.log('FAIL ' + m); } };
(async () => {
  const url = 'file://' + encodeURI(path.resolve(process.argv[2])), b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }), c = await b.newContext(); let p = await c.newPage();
  const ready = p => p.waitForFunction(() => typeof STORAGE !== 'undefined' && !STARTING && STORAGE.sure && !window.name, null, { timeout: 40000 });
  await p.goto(url); await ready(p); ok(await p.evaluate(() => !!localStorage.getItem(STORE)), 'a first visit keeps its character');
  await p.evaluate(() => { C = blankFor('Wizard'); C.name = 'Mine'; render(); PREFS.keptTest = 7; savePrefs(); }); await p.waitForTimeout(500);
  /** Opens the page with an empty stand-in for the storage the first `times` times. */
  const empty = async times => {
    await p.close(); p = await c.newPage(); p.starts = 0; p.on('console', m => { if (m.text() === 'start') p.starts++; }); p.on('pageerror', e => ok(false, e.message));
    await p.addInitScript(times => { console.log('start'); if (+(window.name.split(':')[1] || 0) >= times) return; const box = new Map(); window.standIn = true;
      Object.defineProperty(window, 'localStorage', { value: { get length() { return box.size; }, getItem: k => box.has(k) ? box.get(k) : null, setItem: (k, v) => box.set(k, String(v)), removeItem: k => box.delete(k) } }); }, times);
    await p.goto(url); await ready(p); };
  for (const times of [1, 3]) { await empty(times); ok(p.starts === times + 1, `empty ${times} times: started ${p.starts} times`); ok(await p.evaluate(() => C.name === 'Mine' && PREFS.keptTest === 7), 'the character and the settings are there'); }
  await empty(99); ok(p.starts === 6, 'always empty: gives up after five more starts, was ' + p.starts); ok(await p.evaluate(() => !!localStorage.getItem(STORE)), 'and saves from then on');
  await b.close(); console.log(`storage: ${n - bad} of ${n} right`); process.exit(bad ? 1 : 0);
})();
