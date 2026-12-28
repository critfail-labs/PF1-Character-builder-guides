// The start before the whole page has been read (template.html, 00-blocks.js): a first visit and a start with a kept character unpack
// nothing, a text that was not kept is waited for, a click before the page is read counts, nothing reloads for ever, every text can
// be read, and signs beyond ASCII survive. Usage: node tests/start.js <page>.
const path = require('path'), { chromium } = require(process.env.PLAYWRIGHT || '/opt/node22/lib/node_modules/playwright'), url = 'file://' + path.resolve(process.argv[2]);
(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] }); let n = 0; const fails = [], ok = (label, good, got = '') => { n++; if (!good) fails.push(label + (got === '' ? '' : ': ' + got)); };
  /** Opens the page in a context; notes how often it loaded and what it had unpacked by the time the character was drawn. */
  const open = async (cx, before = () => { }) => {
    const p = await cx.newPage(), seen = { loads: 0, errors: [] }; p.on('pageerror', e => seen.errors.push(e.message)); p.on('console', m => { if (m.text() === 'page starts') seen.loads++; });
    await p.addInitScript(() => { console.log('page starts'); const o = new MutationObserver(() => { if (document.getElementById('hsum')?.innerHTML) { o.disconnect(); window.drawnAt = document.readyState; window.unpackedThen = Object.keys(PACKS).length + (TEXTS.model ? 1 : 0); } }); o.observe(document, { childList: true, subtree: true }); });
    await p.addInitScript(before); await p.goto(url); await p.waitForFunction(() => window.drawnAt && document.readyState !== 'loading' && !STARTING); return Object.assign(p, { seen }); };
  const state = p => p.evaluate(() => ({ at: drawnAt, unpacked: unpackedThen, name: C.name, cls: C.cls }));
  const kept = p => p.evaluate(async () => { save(); keepTexts(); while (KEPT.wait) await new Promise(r => setTimeout(r, 50)); return Object.keys(KEPT.now).length; });

  let cx = await browser.newContext(), p = await open(cx), s = await state(p);
  ok('first visit: drawn before the page was read', s.at === 'loading', s.at); ok('first visit: nothing unpacked (START in page_data.py)', s.unpacked === 0, s.unpacked); ok('first visit: one load', p.seen.loads === 1, p.seen.loads); ok('first visit: no errors', !p.seen.errors.length, p.seen.errors);

  const makers = { Bard: () => { C = loadTemplate('Bard', 0, 0); }, Druid: () => { C = loadTemplate('Druid', 0, 0); C.level = 12; ensureLevels(); }, Wizard: () => { C = loadTemplate('Wizard', 0, 0); }, 'Fighter with odd signs': () => { C = blankFor('Fighter'); C.level = 9; ensureLevels(); quickPicks(); C.name = 'Zoë “Søren” −× ✓ 漢字 🐉'; },
    Cleric: () => { C = loadTemplate('Cleric', 0, 0); C.level = 20; ensureLevels(); }, 'Mythic Wizard': () => { C = loadTemplate('Wizard', 0, 0); C.mythic = Object.assign(C.mythic || {}, { on: true, tier: 5, path: 'Archmage' }); } };
  for (const [who, make] of Object.entries(makers)) {
    await p.evaluate(`(${make})(); render()`); const was = await p.evaluate(() => { C = readSaved(JSON.stringify(C)); render(); return JSON.stringify(C); }), sheet = await p.evaluate(() => sheetHtml(R)); ok(who + ': texts are kept', await kept(p) > 0); await p.close();
    p = await open(cx); s = await state(p); ok(who + ': drawn before the page was read', s.at === 'loading', s.at); ok(who + ': nothing unpacked', s.unpacked === 0, s.unpacked); ok(who + ': one load', p.seen.loads === 1, p.seen.loads);
    ok(who + ': the same character', await p.evaluate(() => JSON.stringify(C)) === was); ok(who + ': the same sheet', await p.evaluate(() => sheetHtml(R)) === sheet); ok(who + ': no errors', !p.seen.errors.length, p.seen.errors); }

  // kept texts of another page, none at all, and some missing: the start waits for the page and works
  for (const [label, spoil] of [['another version', () => { if (!sessionStorage.once) { sessionStorage.once = 1; localStorage.setItem('pf1-builder-texts', '0123456789abcdef{}'); } }], ['no kept texts', () => { if (!sessionStorage.once) { sessionStorage.once = 1; localStorage.removeItem('pf1-builder-texts'); } }],
    ['some missing', () => { if (!sessionStorage.once) { sessionStorage.once = 1; const t = localStorage.getItem('pf1-builder-texts'); localStorage.setItem('pf1-builder-texts', t.slice(0, 32) + '{}'); } }]]) {
    await p.close(); p = await open(cx, spoil); s = await state(p); ok(label + ': the character is there', s.cls === 'Wizard' && s.at !== 'loading', JSON.stringify(s)); ok(label + ': at most one more load', p.seen.loads <= 2, p.seen.loads); ok(label + ': no lasting mark', await p.evaluate(() => !history.state)); await kept(p); }
  await cx.close();

  // a click while the page is still being read counts once it has been
  cx = await browser.newContext(); const http = require('http'), html = require('fs').readFileSync(process.argv[2]), cut = html.indexOf('<script id="words"'); let rest;
  const server = http.createServer((q, a) => { if (q.url !== '/') return a.writeHead(404).end(); a.writeHead(200, { 'Content-Type': 'text/html' }); a.write(html.subarray(0, cut)); rest = () => a.end(html.subarray(cut)); }).listen(0); await new Promise(r => server.once('listening', r));
  p = await cx.newPage(); const errors = []; p.on('pageerror', e => errors.push(e.message)); p.goto(`http://localhost:${server.address().port}/`).catch(() => { }); await p.waitForFunction(() => document.querySelector('#tabs button[data-tab=traits]')); ok('drawn while the page is on its way', await p.evaluate(() => document.readyState) === 'loading');
  await p.click('#tabs button[data-tab=traits]'); ok('the click waits', await p.evaluate(() => tab) === 'start'); rest(); await p.waitForFunction(() => tab === 'traits', null, { timeout: 9000 }).catch(() => { }); ok('and then counts', await p.evaluate(() => tab) === 'traits', errors);
  await p.waitForFunction(() => !AHEAD.length, null, { timeout: 60000 });

  // everything can be read, and a list's first lines are filled in
  const bad = await p.evaluate(() => { const bad = []; for (const { path } of D.lazy) { const l = path.split('.').reduce((o, k) => o[k], D); for (const r of Array.isArray(l) ? l : Object.values(l)) if (r.text != null && (typeof r.text !== 'string' || textWaits(r))) bad.push(path + ': ' + r.n); } for (const g of D.guide_list) if (!fullGuide(g).build_paths) bad.push(g.title); return bad; });
  ok('every text can be read', !bad.length, bad.slice(0, 5).join(', ')); ok('no late text is left out', await p.evaluate(() => !LATE_TEXT.size && !/>…</.test(document.getElementById('view').innerHTML)));
  ok('build guides are found after being read beforehand', await p.evaluate(() => { tab = 'start'; render(); return !!document.querySelector('#view [data-bguide]'); }));
  // a web server that calls the page UTF-8 (GitHub Pages does)
  const utf = http.createServer((q, a) => { if (q.url !== '/') return a.writeHead(404).end(); a.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); a.end(html); }).listen(0); await new Promise(r => utf.once('listening', r));
  p = await cx.newPage(); const broken = []; p.on('pageerror', e => broken.push(e.message)); await p.goto(`http://localhost:${utf.address().port}/`).catch(() => { });
  ok('opens from a server that says UTF-8', await p.waitForFunction(() => typeof STARTING !== 'undefined' && !STARTING && document.querySelector('#tabs button'), null, { timeout: 20000 }).then(() => true, () => false), broken);
  ok('with every sign whole', await p.evaluate(() => { const t = D.spells.map(s => s.text).join(''); return !t.includes('\ufffd') && /[–’]/.test(t); }), broken); utf.close();
  server.close(); await browser.close(); console.log(`start: ${n - fails.length} of ${n} right`); if (fails.length) { console.log(fails.join('\n')); process.exit(1); }
})();
