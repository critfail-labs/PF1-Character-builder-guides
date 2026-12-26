// Pop-up windows (69-popups.js): a click beside one closes it, a click or a text selection in it doesn't, Esc closes the top one,
// and a guide's title stays inside its box at every window size. Usage: node popups.js "<page.html>" [screenshot prefix]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 900 } });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const shown = id => page.isVisible('#' + id), closed = async (id, how) => { ok(`${id}: ${how} closes`, !await shown(id)); };
  const guide = await page.evaluate(() => Object.keys(bgIndex().at).find(k => k.includes('The Trenchline Rifleman')) || Object.keys(bgIndex().at)[0]);
  const all = { startBar: () => showStartBar(C), srBox: () => srShow(), cmpBox: () => cmpShow(), onePage: () => onePageShow(), buildGuide: k => buildGuideShow(k) };
  await page.evaluate(() => { popupClose('startBar'); C = blankFor('Slayer'); tab = 'start'; render(); });
  for (const [id, open] of Object.entries(all)) {
    const before = await page.evaluate(() => { document.getElementById('bSearch').focus(); return JSON.stringify(C); });
    const show = async () => { await page.evaluate(open, guide); ok(`${id}: opens`, await shown(id)); };
    await show(); const box = await page.locator(`#${id} > *`).first().boundingBox(), out = { x: box.x - 12, y: Math.min(box.y + 200, 850) };
    if (process.argv[3]) await page.screenshot({ path: `${process.argv[3]}-${id}.png` });
    await page.mouse.click(box.x + 6, box.y + 6); ok(`${id}: a click in it keeps it open`, await shown(id));
    await page.mouse.move(box.x + 40, box.y + 30); await page.mouse.down(); await page.mouse.move(out.x, out.y); await page.mouse.up(); ok(`${id}: a selection let go beside it keeps it open`, await shown(id));
    await page.mouse.click(out.x, out.y); await closed(id, 'a click beside it');
    await show(); await page.waitForTimeout(20); await page.keyboard.press('Escape'); await closed(id, 'Esc');
    ok(`${id}: the focus goes back`, await page.evaluate(() => document.activeElement.id === 'bSearch')); ok(`${id}: the character is unchanged`, before === await page.evaluate(() => JSON.stringify(C)));
  }
  // one over another
  await page.evaluate(k => { buildGuideShow(k); srShow(); }, guide); await page.keyboard.press('Escape'); ok('Esc closes only the top one', !await shown('srBox') && await shown('buildGuide'));
  await page.evaluate(() => { document.querySelector('#buildGuide').scrollTop = 900; }); ok('the Close button stays in reach', await page.evaluate(() => { const r = document.querySelector('[data-bguide="close"]').getBoundingClientRect(); return r.top >= 0 && r.bottom < 80; }));
  // the guide's own bars don't take the look of the page's top bar and tabs
  for (const [w, h] of [[1920, 1000], [1500, 900], [1280, 720], [1100, 800], [800, 900], [390, 800]]) for (const sheet of [false, true]) {
    await page.setViewportSize({ width: w, height: h });
    const why = await page.evaluate(([k, sheet]) => { document.body.classList.toggle('sheet-open', sheet); popupClose('buildGuide'); buildGuideShow(k); const q = s => document.querySelector('#buildGuide ' + s), r = s => q(s).getBoundingClientRect();
      const bad = [], layer = document.getElementById('buildGuide').getBoundingClientRect(), head = r('.bg header'), win = r('.pop-in');
      for (const s of ['h1', '.bg-kick', '.bg-tags']) { const x = r(s); if (x.top < head.top || x.bottom > head.bottom || x.left < head.left || x.right > head.right) bad.push(s + ' outside its box'); }
      if (r('.bg-pitch').top < head.bottom) bad.push('intro under the title'); if (layer.top || layer.left || layer.bottom < innerHeight) bad.push('page not covered');
      if (Math.abs((win.left - layer.left) - (layer.left + document.getElementById('buildGuide').clientWidth - win.right)) > 1) bad.push('not centred'); if (Math.abs(r('.bg-bar').left - head.left) > 1 || getComputedStyle(q('.bg-bar')).position !== 'static') bad.push('level bar');
      const el = document.getElementById('buildGuide'); if (el.scrollWidth > el.clientWidth) bad.push('wider than the window'); return bad.join(', '); }, [guide, sheet]);
    ok(`guide at ${w}x${h}${sheet ? ' with the sheet open' : ''}`, !why, why); if (process.argv[3] && !sheet) await page.screenshot({ path: `${process.argv[3]}-guide-${w}.png` });
  }
  ok('page errors', !errors.length, errors.join(' | '));
  console.log(`popups: ${n - bad} of ${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
