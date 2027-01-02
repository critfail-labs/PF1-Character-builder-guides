// Feats tab extras check (v0.14): custom feat description, bonus slot "from", Gambit bought feats and wealth.
// Usage: node feat-extras.js "<page.html>"
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1100 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, typeof got === 'string' ? got : JSON.stringify(got)); } };
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await page.evaluate(() => { C = blankFor('Warpriest'); C.level = 7; C.wealth = 23500; ensureLevels(); C.gambit = true; PREFS.gemFeats = false; tab = 'feats'; render(); });
  // type a custom feat in c1
  await page.fill('tr[data-fslot="c1"] input[data-fo-box]', 'Ship Gunner'); await page.keyboard.press('Tab');
  await page.fill('input[data-p="featDesc.Ship Gunner"]', '+1 attack with ship weapons'); await page.keyboard.press('Tab');
  const ev = f => page.evaluate(f);
  ok('the description of a custom feat is kept', await ev(() => JSON.stringify(C.featDesc)) === '{"Ship Gunner":"+1 attack with ship weapons"}');
  await page.click('tr[data-fslot="c1"] a[data-feat="Ship Gunner"]'); const rule = (await page.textContent('#rule')).replace(/\s+/g, ' ');
  ok('and stands in its rule window', /Ship Gunner CUSTOM\+1 attack with ship weapons/.test(rule), rule.slice(0, 120));
  for (let i = 0; i < 3; i++) await page.click('[data-act="buyFeat"]');
  ok('three feats bought', await ev(() => C.bonusFeats.length === 3 && C.bonusFeats.every(b => b.bought && b.lvl === 7 && !b.n)), await ev(() => C.bonusFeats));
  ok('they cost 2,000 + 4,000 + 8,000', await ev(() => R.wealth.feats === 14000 && R.wealth.spent === 14000 && R.wealth.left === 9500), await ev(() => R.wealth));
  ok('each one more costs double', /16,000 gp/.test(await page.textContent('[data-act="buyFeat"]')) && await ev(() => featPrice(5)) === 64000);
  await page.click('details:has(> label [data-p="featPrices"]) > summary');
  await page.fill('input[data-p="featPrices"]', '2000, 4000, 16000'); await page.keyboard.press('Tab');
  const own = await ev(() => [0, 1, 2, 3, 4].map(featPrice).join(',')); ok('own prices, going on as they grow', own === '2000,4000,16000,64000,256000' && await ev(() => R.wealth.feats) === 22000, own);
  await page.click('[data-act="addBonusFeat"]');
  await page.fill('input[data-p="bonusFeats.3.why"]', 'Ring of feats'); await page.keyboard.press('Tab');
  ok('a bonus feat keeps where it is from', await ev(() => C.bonusFeats[3].why) === 'Ring of feats');
  await ev(() => { const o = JSON.parse(JSON.stringify(C)); delete o.featDesc; delete o.featPrices; C = fromSaved(o); render(); });
  ok('an old save opens with the usual prices', await ev(() => featPrice(2)) === 8000);
  await ev(() => { tab = 'gear'; render(); });
  const wealth = await ev(() => ([...document.querySelectorAll('#view .card')].find(c => /^Wealth/.test(c.querySelector('h2')?.textContent || '')) || {}).textContent || ''); ok('the Wealth card counts them', /14,000/.test(wealth), wealth.replace(/\s+/g, ' ').slice(0, 300));
  ok('no page errors', !errors.length, errors); console.log(`feat-extras: ${n - bad} of ${n} checks pass`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
