// The copy of the builder inside Roll20 reads a sheet before it has drawn anything (v0.52): a sheet of every class must be readable then.
// Usage: node tests/roll20-embed-start.js <page>.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }), url = 'file://' + path.resolve(process.argv[2]), fails = []; let n = 0;
  // the sheets, as a builder in its own tab sends them
  const own = await browser.newPage(); await own.goto(url); await own.waitForFunction(() => document.querySelector('#tabs button'));
  const sheets = await own.evaluate(() => CLASSES.map(cls => { C = blankFor(cls); C.name = 'Test'; C.level = 9; ensureLevels(); render(); return [cls, Object.fromEntries(r20OfficialDoc(R, null).character.attribs.map(a => [a.name, [String(a.current ?? ''), String(a.max ?? '')]])), JSON.parse(JSON.stringify(C))]; }));
  await own.close();
  const page = await browser.newPage(), errors = []; page.on('pageerror', e => errors.push(e.message));
  await page.addInitScript(() => { window.MF1_EMBED = true; window.MF1_EMBED_FOR = { id: '-x', name: 'Test' }; });
  await page.goto(url); await page.waitForFunction(() => typeof C !== 'undefined' && C && typeof LK !== 'undefined');
  for (const [cls, doc, save] of sheets) for (const base of [null, save]) { n++;
    const got = await page.evaluate(([doc, base]) => { const was = [C, R]; try { r20Port(doc, base, base ? doc : undefined); r20Expect(); return C.cls; } catch (e) { return e.message; } finally { [C, R] = was; } }, [doc, base]);
    if (got !== cls) fails.push(`${cls}${base ? ', with its kept character' : ''}: ${got}`); }
  for (const f of [...fails, ...errors.map(e => 'PAGE ' + e)]) console.log('FAIL', f);
  console.log(`roll20-embed-start: ${n} sheets read, ${fails.length + errors.length} failed`); await browser.close(); process.exit(fails.length + errors.length ? 1 : 0);
})();
