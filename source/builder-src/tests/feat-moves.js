// Feat slot moves check (v0.17): drag by the feat box and by the handle (pointer events), drag to an empty slot,
// click-to-edit still works, clear stays in place, Alt+Up, bonus slot. Usage: node feat-moves.js "<page.html>"
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, typeof got === 'string' ? got : JSON.stringify(got)); } };
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await page.evaluate(() => { C = blankFor('Warpriest'); C.level = 7; ensureLevels(); C.feats.c1 = 'Martial Focus'; C.feats.c3 = 'Heroic Fortune'; C.feats.c5 = 'Toughness'; PREFS.gemFeats = false; tab = 'feats'; render(); });
  const st = () => page.evaluate(() => JSON.stringify({ f: C.feats, b: C.bonusFeats.map(x => x.n) }));
  const drag = async (fromSel, toSel) => { const a = await page.locator(fromSel).boundingBox(), b = await page.locator(toSel).boundingBox();
    const sx = a.x + Math.min(20, a.width / 2); await page.mouse.move(sx, a.y + a.height / 2); await page.mouse.down(); await page.mouse.move(sx + 10, a.y + a.height / 2 + 10, { steps: 3 });
    await page.mouse.move(b.x + 40, b.y + b.height / 2, { steps: 8 }); await page.mouse.up(); };
  const box = k => `tr[data-fslot="${k}"] input[data-fo-box]`;
  const is = async (what, f, b = []) => { const got = await st(), g = JSON.parse(got), eq = (a, b) => JSON.stringify(Object.entries(a).sort()) === JSON.stringify(Object.entries(b).sort()); ok(what, eq(g.f, f) && eq(g.b, b), got); };
  await drag(box('c1'), box('c3')); await is('drag a name onto another: they swap', { c1: 'Heroic Fortune', c3: 'Martial Focus', c5: 'Toughness' });
  await drag(box('c3'), `tr[data-fslot="c7"] td:nth-child(4)`); await is('drag a name to an empty slot', { c1: 'Heroic Fortune', c5: 'Toughness', c7: 'Martial Focus' });
  await drag('[data-fdrag="c5"]', box('c1')); await is('drag by the handle', { c1: 'Toughness', c5: 'Heroic Fortune', c7: 'Martial Focus' });
  await page.click(box('c7')); ok('a click still edits', await page.evaluate(k => document.activeElement === document.querySelector(k), box('c7')));
  await page.keyboard.press('Escape'); await page.evaluate(() => window.scrollTo(0, 0));
  const y0 = await page.evaluate(() => scrollY);
  await page.click('tr[data-fslot="c1"] [data-act="clrFeat"]'); await page.click('tr[data-fslot="c5"] [data-act="clrFeat"]');
  await is('two slots emptied', { c7: 'Martial Focus' }); ok('the page stays where it was', (await page.evaluate(() => scrollY)) === y0); ok('and the search box does not take the focus', await page.evaluate(() => document.activeElement.id !== 'fbq'));
  await page.focus(box('c7')); await page.keyboard.press('Alt+ArrowUp');
  await is('Alt+Up moves a feat one slot up', { c5: 'Martial Focus' }); ok('the focus goes along', await page.evaluate(() => document.activeElement.closest('tr')?.dataset.fslot) === 'c5');
  await page.evaluate(() => { C.bonusFeats.push({ n: 'Iron Will', lvl: 1, why: '' }); render(); });
  await drag(box('b0'), box('c3')); await is('drag a bonus feat into a level slot', { c3: 'Iron Will', c5: 'Martial Focus' }, ['']);
  const handles = await page.locator('[data-fdrag]').count(), filled = await page.locator('input.fmove').count(); ok('every slot has a handle, only the filled ones a box to drag', handles === 7 && filled === 2, [handles, filled]);
  ok('no page errors', !errors.length, errors); console.log(`feat-moves: ${n - bad} of ${n} checks pass`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
