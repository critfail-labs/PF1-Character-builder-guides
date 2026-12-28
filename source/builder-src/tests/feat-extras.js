// Feats tab extras check (v0.14): custom feat description, bonus slot "from", Gambit bought feats and wealth.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1100 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await page.evaluate(() => { C = blankFor('Warpriest'); C.level = 7; C.wealth = 23500; ensureLevels(); C.gambit = true; tab = 'feats'; render(); });
  // type a custom feat in c1
  await page.fill('tr[data-fslot="c1"] input[data-fo-box]', 'Ship Gunner'); await page.keyboard.press('Tab');
  await page.fill('input[data-p="featDesc.Ship Gunner"]', '+1 attack with ship weapons'); await page.keyboard.press('Tab');
  console.log('desc', await page.evaluate(() => JSON.stringify(C.featDesc)));
  await page.click('tr[data-fslot="c1"] a[data-feat="Ship Gunner"]');
  console.log('rule panel:', (await page.textContent('#rule')).replace(/\s+/g, ' ').slice(0, 120));
  // buy three feats
  for (let i = 0; i < 3; i++) await page.click('[data-act="buyFeat"]');
  console.log('bought', await page.evaluate(() => JSON.stringify(C.bonusFeats)), 'wealth', await page.evaluate(() => JSON.stringify(R.wealth)));
  console.log('next button:', await page.textContent('[data-act="buyFeat"]'), 'featPrice(5)=', await page.evaluate(() => featPrice(5)));
  await page.click('details:has(> label [data-p="featPrices"]) > summary');
  await page.fill('input[data-p="featPrices"]', '2000, 4000, 16000'); await page.keyboard.press('Tab');
  console.log('x4 prices', await page.evaluate(() => [0,1,2,3,4].map(featPrice).join(',')), 'total', await page.evaluate(() => R.wealth.feats));
  await page.click('[data-act="addBonusFeat"]');
  await page.fill('input[data-p="bonusFeats.3.why"]', 'Ring of feats'); await page.keyboard.press('Tab');
  console.log('why', await page.evaluate(() => C.bonusFeats[3].why));
  await page.evaluate(() => { const o = JSON.parse(JSON.stringify(C)); delete o.featDesc; delete o.featPrices; C = fromSaved(o); render(); });
  console.log('old save opens, prices default', await page.evaluate(() => featPrice(2)));
  await page.evaluate(() => { C.featDesc = { 'Ship Gunner': '+1 attack with ship weapons' }; render(); document.querySelector('.card table').scrollIntoView(); });
  await page.screenshot({ path: 'feats2.png' });
  await page.evaluate(() => { tab = 'gear'; render(); window.scrollTo(0,0); });
  console.log('gear:', (await page.evaluate(() => [...document.querySelectorAll('#view .card')].find(c => /^Wealth/.test(c.querySelector('h2')?.textContent || '')).querySelector('p').textContent)).replace(/\s+/g, ' ').slice(0, 160));
  console.log('errors', errors); await browser.close();
})();
