// The normal and the light edition side by side: the same rules data and texts, characters that go back and forth as a save and as a
// short code with the same numbers, and one browser that opens both. Usage: node editions.js <normal page> <light page>
const path = require('path'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
if (!process.argv[3]) { console.log('editions: needs the page of both editions, skipped'); process.exit(0); }
let bad = 0, n = 0; const ok = (c, m) => { n++; if (!c) { bad++; console.log('FAIL ' + m); } };
(async () => {
  const urls = process.argv.slice(2, 4).map(f => 'file://' + encodeURI(path.resolve(f))), b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const context = await b.newContext(), pages = [];
  for (const u of urls) { const p = await context.newPage(); p.on('pageerror', e => ok(false, e.message)); await p.goto(u); await p.waitForFunction(() => typeof PSTYLE !== 'undefined' && PSTYLE.counted, null, { timeout: 60000 }); pages.push(p); }
  ok(!await pages[0].evaluate(() => LIGHT) && await pages[1].evaluate(() => LIGHT), 'the first page is the normal edition, the second the light one');
  ok((await pages[1].title()).endsWith(' light') && !(await pages[0].title()).endsWith(' light'), 'the title tells them apart');
  // every packed text and table
  const all = p => p.evaluate(() => {
    const out = {}, hash = s => { let h = 5381; for (let i = 0; i < s.length; i++) h = h * 33 ^ s.charCodeAt(i) | 0; return h + ':' + s.length; };
    for (const id of [...document.querySelectorAll('script[id^="pack-"]')].map(x => x.id.slice(5)).concat(Object.keys(PACKS))) out[id] = hash(JSON.stringify(unpackBlock(id))); return out; });
  const [A, B] = [await all(pages[0]), await all(pages[1])]; ok(Object.keys(A).length > 400 && Object.keys(A).length === Object.keys(B).length, 'as many blocks'); for (const k in A) ok(A[k] === B[k], 'block ' + k);
  // characters made in one, opened in the other: from the save, and from the short code
  const make = (p, k) => p.evaluate(k => { const list = READY_BUILDS, b = list[Math.floor(k * list.length / 12)]; loadReady(b); render(); const text = exportText(), j = JSON.parse(text); delete j.computed; return { name: b.n, text, codes: shareCode(j).join('\n') }; }, k);
  const numbers = (p, x, code) => p.evaluate(([x, code]) => { C = code ? fromSaved(shareFind(x.codes).j) : readSaved(x.text); ensureLevels(); render(); const j = JSON.parse(exportText()); delete j.exported; const sorted = x => Array.isArray(x) ? x.map(sorted) : x && typeof x === 'object' ? Object.fromEntries(Object.keys(x).sort().map(k => [k, sorted(x[k])])) : x; return JSON.stringify([sorted(j), sheetPages(R)]); }, [x, code]);
  for (const from of pages) for (let k = 0; k < 12; k++) {
    const x = await make(from, k), other = pages[1 - pages.indexOf(from)];
    for (const code of [false, true]) ok(await numbers(from, x, code) === await numbers(other, x, code), `${x.name}, ${code ? 'short code' : 'save'} from the ${from === pages[0] ? 'normal' : 'light'} edition`);
  }
  // one browser, both editions: what one keeps, the other opens with, at once
  for (const [first, then, name] of [[0, 1, 'Orrin'], [1, 0, 'Tamsin']]) {
    await pages[first].evaluate(name => { loadReady(READY_BUILDS[3]); C.name = name; render(); }, name); await pages[first].waitForTimeout(6000);
    await pages[then].goto('about:blank'); await pages[then].goto(urls[then]); await pages[then].waitForSelector('#tabs button', { state: 'attached' });
    ok(await pages[then].evaluate(() => C.name) === name, 'the other edition opens the character kept last'); ok(await pages[then].evaluate(() => performance.getEntriesByType('navigation')[0].type) === 'navigate', 'without starting twice');
  }
  await b.close(); console.log(`editions: ${n - bad} of ${n} right`); process.exit(bad ? 1 : 0);
})();
