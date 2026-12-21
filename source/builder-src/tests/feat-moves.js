// Feat slot moves check (v0.17): drag by the feat box and by the handle (pointer events), drag to an empty slot,
// click-to-edit still works, clear stays in place, Alt+Up, bonus slot. Usage: node feat-moves.js "<page.html>"
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await page.evaluate(() => { C = blankFor('Warpriest'); C.level = 7; ensureLevels(); C.feats.c1 = 'Martial Focus'; C.feats.c3 = 'Heroic Fortune'; C.feats.c5 = 'Toughness'; tab = 'feats'; render(); });
  const st = () => page.evaluate(() => JSON.stringify({ f: C.feats, b: C.bonusFeats.map(x => x.n) }));
  const drag = async (fromSel, toSel) => { const a = await page.locator(fromSel).boundingBox(), b = await page.locator(toSel).boundingBox();
    const sx = a.x + Math.min(20, a.width / 2); await page.mouse.move(sx, a.y + a.height / 2); await page.mouse.down(); await page.mouse.move(sx + 10, a.y + a.height / 2 + 10, { steps: 3 });
    await page.mouse.move(b.x + 40, b.y + b.height / 2, { steps: 8 }); await page.mouse.up(); };
  const box = k => `tr[data-fslot="${k}"] input[list="featList"]`;
  console.log('start', await st());
  await drag(box('c1'), box('c3')); console.log('drag name c1->c3 (swap)', await st());
  await drag(box('c3'), `tr[data-fslot="c7"] td:nth-child(4)`); console.log('drag name c3->c7 (empty)', await st());
  await drag('[data-fdrag="c5"]', box('c1')); console.log('drag handle c5->c1', await st());
  await page.click(box('c7')); console.log('click edits:', await page.evaluate(k => document.activeElement === document.querySelector(k), box('c7')));
  await page.keyboard.press('Escape'); await page.evaluate(() => window.scrollTo(0, 0));
  const y0 = await page.evaluate(() => scrollY);
  await page.click('tr[data-fslot="c1"] [data-act="clrFeat"]'); await page.click('tr[data-fslot="c5"] [data-act="clrFeat"]');
  console.log('after two clears', await st(), 'scroll moved:', (await page.evaluate(() => scrollY)) !== y0, 'focus on browser search:', await page.evaluate(() => document.activeElement.id === 'fbq'));
  await page.focus(box('c7')); await page.keyboard.press('Alt+ArrowUp');
  console.log('alt+up from c7', await st(), 'focus in', await page.evaluate(() => document.activeElement.closest('tr')?.dataset.fslot));
  await page.evaluate(() => { C.bonusFeats.push({ n: 'Iron Will', lvl: 1, why: '' }); render(); });
  await drag(box('b0'), box('c3')); console.log('drag bonus b0->c3', await st());
  console.log('handles', await page.locator('[data-fdrag]').count(), 'drag boxes', await page.locator('input.fmove').count());
  console.log('errors', errors);
  await browser.close();
})();
