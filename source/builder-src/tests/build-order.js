// Every list of tested builds shows the highest score first (v0.60), and the scores are readable on the page.
// Usage: node build-order.js "<page.html>" [screenshot prefix]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1200, height: 1000 } }), shot = process.argv[3];
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, JSON.stringify(got)); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button') && PSTYLE.counted); await require('./open-folds.js')(page);
  const falls = l => l.length > 0 && l.every((s, i) => !i || s <= l[i - 1]);
  const scores = rows => page.$$eval(rows, l => l.map(e => +e.textContent)), start = (cls, more = {}) => page.evaluate(([cls, more]) => { C = Object.assign(blankFor(cls), { level: 8 }, more); TPL_ALL = GSHOW.all = PREFS.plain = false; PSTYLE.open = PSTYLE.q = ''; setStyleClass(false); tab = 'start'; render(); }, [cls, more]);
  ok('a build without a score comes last', await page.evaluate(() => strongestFirst([{}, { score: 0 }, { score: 9 }]).map(b => b.score ?? 'none').join() === '9,0,none'));

  for (const cls of await page.evaluate(() => Object.keys(CLASS_BUILDS))) {
    await start(cls); const l = await scores('#tplTable [title^="As good"] b'); ok(`${cls}: strongest first, all with a score`, falls(l) && l.length === await page.evaluate(c => classPlans(c).length, cls), l);
    const quick = await page.evaluate(c => { const d = document.createElement('div'); d.innerHTML = `<select>${qbPlanOptions(qbPlans(c), c)}</select>`; return [...d.querySelectorAll('option')].map(o => (/ · (\d+)$/.exec(o.textContent) || [])[1]).filter(Boolean).map(Number); }, cls); ok(`${cls}: Quick build too`, falls(quick), quick);
    await start(cls, { gestalt: true }); const g = await scores('#gestaltBuilds [title^="As good"] b'); if (cls !== 'Legendary Samurai' || g.length) ok(`${cls}: gestalt`, falls(g) && g.length === await page.evaluate(c => gestaltPlans(c).length, cls), g); }
  for (const s of await page.evaluate(() => PLAY_STYLES.map(s => s.id))) { await start('Bard'); await page.click(`#playStyles [data-act="style"][data-s="${s}"]`); const l = await scores('#styleTable td.n'); ok(`play style ${s}`, falls(l), l); }

  // gestalt: all of them, and the builds of both classes stay marked and can be searched for
  await page.evaluate(() => { const w = GESTALT_PLANS.find(x => x.n === GESTALT_LIST[40].n); C = blankFor(w.cls); C.gestalt = true; C.cls2 = w.cls2; ensureLevels(); GSHOW.all = false; tab = 'start'; render(); });
  const marked = await page.$$eval('#gestaltBuilds .p-check', l => l.length); ok('marked', marked > 0); await page.fill('[data-gfilter]', 'your two classes'); ok('found by its mark', await page.$$eval('#gestaltBuilds tr[data-q]:not([hidden])', l => l.length) === marked);
  await page.click('[data-act="gestaltAll"]'); const all = await scores('#gestaltBuilds [title^="As good"] b'); ok('all gestalt builds', falls(all) && all.length === await page.evaluate(() => GESTALT_LIST.length), all.length);
  // the guides' own plans: stars from many to few
  await start('Fighter'); const stars = await page.evaluate(() => [...document.querySelectorAll('#tplTable [data-act="path"]')].map(b => +D.guide_list[+b.dataset.g].build_paths[+b.dataset.i].rating || 0)); ok('plans of the guides by stars', falls(stars), stars);

  for (const [w, name] of [[1200, 'pc'], [360, 'phone']]) { await page.setViewportSize({ width: w, height: 900 }); await start('Swashbuckler', { gestalt: true }); ok(`nothing wider than the screen at ${w}`, await page.evaluate(() => document.documentElement.scrollWidth) <= w);
    if (shot) for (const id of ['gestaltBuilds', 'classBuilds']) { const box = await (await page.$('#' + id)).boundingBox(); await page.screenshot({ path: `${shot}-${id}-${name}.png`, fullPage: true, clip: { x: box.x, y: box.y, width: box.width, height: Math.min(box.height, 700) } }); } }
  ok('page errors', !errors.length, errors);
  console.log(`build-order: ${n - bad} of ${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
