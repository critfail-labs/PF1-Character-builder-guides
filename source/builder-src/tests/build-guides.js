// Build guides (v0.45): the "Guide" buttons and every guide's page. Usage: node build-guides.js "<page.html>" [screenshot prefix]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button') && PSTYLE.counted); await require('./open-folds.js')(page);
  const packed = () => page.evaluate(() => document.querySelectorAll('script[id^="pack-bg"]').length);
  const keys = await page.evaluate(() => Object.keys(bgIndex().at)), blocks = await packed();
  ok('has guides', keys.length > 0); ok('one block a size', blocks === await page.evaluate(() => { const { at, comp = {} } = bgIndex(); return 1 + Math.max(...Object.values(at).map(x => x[0]), ...Object.values(comp).map(g => g.at[0])); }), blocks);
  // the button beside a build opens its guide; only then is a block unpacked
  await page.evaluate(() => { C = blankFor('Slayer'); tab = 'start'; PSTYLE.open = 'sniper'; render(); }); ok('nothing unpacked by the lists', await packed() === blocks);
  const btn = '[data-bguide="ready|Quiet Contract"]'; ok('button in the class list and under Play style', (await page.$$('#tplTable ' + btn)).length === 1 && (await page.$$('#styleTable ' + btn)).length === 1);
  await page.click('#styleTable ' + btn); ok('opens', await page.isVisible('#buildGuide')); ok('the right one', await page.textContent('#buildGuide h1') === 'Quiet Contract'); ok('one block unpacked', await packed() === blocks - 1);
  if (process.argv[3]) await page.screenshot({ path: process.argv[3] + '-guide.png' });
  await page.evaluate(() => document.body.classList.add('print-guide')); await page.emulateMedia({ media: 'print' });
  const printed = await page.evaluate(() => [...document.body.children].filter(e => e.getClientRects().length).map(e => e.id).join());
  await page.emulateMedia({ media: 'screen' }); await page.evaluate(() => document.body.classList.remove('print-guide')); ok('print shows only the guide', printed === 'buildGuide', printed);
  await page.keyboard.press('Escape'); ok('Escape closes', !await page.isVisible('#buildGuide')); ok('focus is back on the button', await page.evaluate(() => document.activeElement.dataset.bguide === 'ready|Quiet Contract'));
  // every guide
  const all = await page.evaluate(() => Object.keys(bgIndex().at).map(k => {
    const g = buildGuide(k), h = buildGuideHtml(k), bad = [], broken = /.{0,30}(undefined|NaN|\[object|\{[a-z]+\d+\}|\(no number\)).{0,20}/.exec(h);
    if (g.key !== k) bad.push('key'); if (broken) bad.push('broken text: ' + broken[0]);
    const who = profileList().find(p => p.plan && k.startsWith(p.name + '|'));   // a build of a character's plan: starts at the plan's level, see character-guides.js
    if (who ? !who.plan.builds.some(b => k === `${who.name}|${b.n}`) : k.startsWith('ready|') ? !readyBuild(k.slice(6)) : !bgPath(g)) bad.push('no such build');
    let at = who ? g.parts[0].from : 1; for (const p of g.parts) { if (p.from !== at) bad.push('levels'); at = p.to + 1; } if (at !== 21) bad.push('levels');
    if (!/THIRD-PARTY/.test(h)) bad.push('no Elephant in the Room'); if (g.race && g.race.parts && g.race.parts.reduce((t, x) => t + x[1], 0) !== 25) bad.push('race points');
    return [k, bad.join('; ')]; }));
  for (const [key, why] of all) ok(key, !why, why);
  // a plan and its tuned version share one guide; the number table fits its box on a phone and on a big screen (a table of its own, .bg-own, may scroll sideways)
  ok('plain and tuned share a guide', await page.evaluate(() => Object.keys(bgIndex().at).filter(k => !k.startsWith('ready|') && bgPath(buildGuide(k))).every(k => buildGuide(k.endsWith(', tuned') ? k.slice(0, -7) : k + ', tuned'))));
  ok('no guide, no button', await page.evaluate(() => buildGuide('workshop|No such build') === null));
  for (const width of [390, 1280, 1920]) { await page.setViewportSize({ width, height: 900 });
    const wide = await page.evaluate(() => Object.keys(bgIndex().at).filter(k => { buildGuideShow(k); return [...document.querySelectorAll('#buildGuide, #buildGuide .bg-wide:not(:has(.bg-own))')].some(e => e.scrollWidth > e.clientWidth + 1); })); ok('fits at ' + width, !wide.length, wide.slice(0, 5).join('; ')); }
  ok('page errors', !errors.length, errors.join(' | '));
  console.log(`build-guides: ${n - bad} of ${n} passed (${keys.length} guides)`); await browser.close(); process.exit(bad ? 1 : 0);
})();
