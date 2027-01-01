// Guides of a character's builds (character-guides/, 58-character-plans.js). Usage: node character-guides.js "<page.html>" [screenshot prefix]
// Every build of a plan has a guide beside it; the feats of the plan stand in the guide at the level they are taken; it opens, fits and prints.
const path = require('path'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } }), errors = [], shots = process.argv[3]; let n = 0, bad = 0;
  const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } }, ev = (f, a) => page.evaluate(f, a);
  page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button')); await require('./open-folds.js')(page);
  const plans = await ev(() => profileList().filter(p => p.plan).map(p => ({ id: p.id, name: p.name, builds: p.plan.builds.map(b => ({ n: b.n, feats: b.feats })), cls: p.plan.cls, fixed: Object.values(p.plan.feats || {}) })));
  ok('has plans', plans.length > 0);
  for (const p of plans) {
    await ev(({ id, cls }) => { hideStartBar(); C = blankFor(cls); C.gambit = true; C.level = 7; ensureLevels(); profileChoose(id); tab = 'start'; render(); }, p);
    await ev(() => { document.querySelector('#plans').open = true; }); // shut while the open character is another one
    ok(p.name + ': one button a build', await page.locator(`[data-bguide^="${p.name}|"]`).count() === p.builds.length);
    if (shots) for (const width of [390, 1280]) { await page.setViewportSize({ width, height: 900 }); await ev(() => document.querySelector('[data-bguide*="|"][data-bguide^="Fallow"]').closest('table, .card').scrollIntoView()); await page.screenshot({ path: `${shots}-card-${width}.png` }); }
    for (const b of p.builds) {
      const key = `${p.name}|${b.n}`, btn = page.locator(`[data-bguide="${key}"]`), before = await ev(() => JSON.stringify(C)); await btn.click();
      ok(key + ': opens', await page.isVisible('#buildGuide') && await page.textContent('#buildGuide h1') === b.n);
      const takes = await ev(k => buildGuide(k).parts.flatMap(x => x.take), key), at = L => takes.filter(t => t[0] === L).map(t => t[1]).join(' ').toLowerCase();
      const want = Object.entries(b.feats || {}).flatMap(([L, f]) => [].concat(f).map(x => [+L, x])); ok(key + ': the plan has feats', want.length > 4, want.length);
      for (const [L, f] of want) { const word = f.toLowerCase().replace(/ \(.*/, ''); ok(`${key}: ${f} at ${L}`, at(Math.max(L, 7)).includes(word), at(Math.max(L, 7))); }
      const lv = await ev(k => { const g = buildGuide(k); return [g.parts.flatMap(x => Array.from({ length: x.to - x.from + 1 }, (_, i) => x.from + i)).join(), g.table.rows.map(r => r[0]).join()]; }, key); ok(key + ': levels in order', lv[0] === lv[1] && /,20$/.test(lv[0]), lv.join(' | '));
      const text = await page.innerText('#buildGuide'); ok(key + ': nothing broken', !/undefined|NaN|\[object|\{|\}|\[\[|\*\*/.test(text), (/.{30}(undefined|NaN|\[object|\{|\}|\[\[|\*\*).{20}/.exec(text) || [''])[0]); ok(key + ': labels', /THIRD-PARTY/.test(text) && /HOUSE RULE/.test(text));
      for (const width of [390, 1280, 1920]) { await page.setViewportSize({ width, height: 900 }); /* a table of its own may scroll sideways on a phone, with the level column in place */ ok(`${key}: fits at ${width}`, await ev(() => [...document.querySelectorAll('#buildGuide, #buildGuide .bg-wide:not(:has(.bg-own))')].every(e => e.scrollWidth <= e.clientWidth + 1))); if (shots && b === p.builds[0]) await page.locator('#buildGuide .bg').screenshot({ path: `${shots}-${width}.png` }); }
      await page.keyboard.press('Escape'); await page.setViewportSize({ width: 1280, height: 900 }); ok(key + ': closed, nothing changed', !await page.isVisible('#buildGuide') && before === await ev(() => JSON.stringify(C)));
    }
    await ev(cls => { C = blankFor(cls); C.gambit = true; tab = 'start'; render(); }, p.cls); ok(p.name + ': not shown to others', !await page.locator(`[data-bguide^="${p.name}|"]`).count());
  }
  ok('page errors', !errors.length, errors.join(' | '));
  console.log(`character-guides: ${n - bad} of ${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
