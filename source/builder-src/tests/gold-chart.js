// Gold by level check (breakdown key wbl, 76-breakdowns.js): the chart beside the budget on the Gear tab.
// Usage: node gold-chart.js "<page.html>" [folder for screenshots]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
let pass = 0; const bad = [];
const ok = (name, cond, info) => { if (cond) pass++; else { bad.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info)); } };
// Core Rulebook table 12-4, typed here on its own so a slip in the builder's table shows
const TABLE = [1000, 3000, 6000, 10500, 16000, 23500, 33000, 46000, 62000, 82000, 108000, 140000, 185000, 240000, 315000, 410000, 530000, 685000, 880000];
const BTN = '[data-bd="wbl"]';
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const errors = [];
  const open = async opts => {
    const page = await (await browser.newContext(opts)).newPage(); page.on('pageerror', e => errors.push(String(e)));
    await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
    await page.evaluate(() => { document.querySelectorAll('[role=dialog]').forEach(d => { d.hidden = true; }); C = blankFor('Fighter'); C.level = 7; C.wealth = 12345; ensureLevels(); tab = 'gear'; render(); });
    return page;
  };
  const shot = async (page, n) => { if (process.argv[3]) await page.screenshot({ path: path.join(process.argv[3], n + '.png') }); };
  // the chart as { level: gold }, and the marked level
  const read = (page, box) => page.evaluate(sel => { const out = { own: [], gold: {} }; for (const r of document.querySelectorAll(sel + ' .wbl tr')) { const c = [...r.querySelectorAll('td')]; for (let i = 0; i < c.length; i += 2) { out.gold[c[i].textContent] = +c[i + 1].textContent.replace(/[^\d.]/g, ''); if (c[i].classList.contains('own') && c[i + 1].classList.contains('own')) out.own.push(+c[i].textContent); } } return out; }, box);
  const fits = (page, sel) => page.evaluate(s => { const r = document.querySelector(s).getBoundingClientRect(); return r.width > 0 && r.left >= 0 && r.top >= 0 && r.right <= innerWidth && r.bottom <= innerHeight; }, sel);

  const page = await open({ viewport: { width: 1300, height: 800 } });
  await page.hover(BTN); await shot(page, 'hover');
  let t = await read(page, '#tip');
  ok('hover shows all 20 levels', Object.keys(t.gold).length === 20, t);
  ok('levels 2 to 20 match the table', TABLE.every((g, i) => t.gold[i + 2] === g), t.gold);
  ok('level 1 is the class\'s starting gold', t.gold[1] === 175, t.gold[1]);
  ok('own level marked', t.own.join() === '7', t.own);
  ok('the tip fits the window', await fits(page, '#tip'));
  ok('it stands right of the gold box', await page.evaluate(b => { const a = document.querySelector('[data-p="wealth"]').getBoundingClientRect(), c = document.querySelector(b).getBoundingClientRect(); return c.left > a.right && c.top < a.bottom && c.bottom > a.top; }, BTN));
  await page.mouse.move(5, 790); ok('gone when the mouse leaves', await page.evaluate(() => document.getElementById('tip').hidden));
  await page.focus(BTN); ok('keyboard focus shows it', await page.isVisible('#tip .wbl'));
  await page.keyboard.press('Enter'); ok('Enter or a click pins it', await page.isVisible('#rule .wbl'));
  ok('a typed budget is left alone', await page.evaluate(() => +C.wealth === 12345));
  await page.evaluate(() => { set('opt.abp', true); render(); }); await page.hover('[data-p="wealth"]'); await page.hover(BTN);
  t = await read(page, '#tip'); ok('automatic bonus progression halves it from level 2', t.gold[1] === 175 && TABLE.every((g, i) => t.gold[i + 2] === g / 2), t.gold);

  const phone = await open({ viewport: { width: 390, height: 780 }, hasTouch: true, isMobile: true });
  await phone.tap(BTN); await phone.waitForTimeout(400); await shot(phone, 'phone');
  ok('phone: a tap opens it', await phone.isVisible('#rule .wbl')); ok('phone: it fits the screen', await fits(phone, '#rule .wbl'));
  ok('phone: the page is no wider than the screen', await phone.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  ok('no page errors', !errors.length, errors);
  await browser.close(); console.log(`${pass} passed, ${bad.length} failed`); process.exit(bad.length ? 1 : 0);
})();
