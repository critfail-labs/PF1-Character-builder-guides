// Campaign settings (v0.34): first on the Start tab, and kept by every way to start a character. Clicks the real buttons.
// Usage: node campaign.js "<page.html>" [screenshot prefix]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button')); await require('./open-folds.js')(page);
  const start = cls => page.evaluate(cls => { hideStartBar(); C = blankFor(cls); C.gambit = C.eitr = false; C.hide35 = true; tab = 'start'; render(); scrollTo(0, 0); const shut = document.querySelector('#side [data-close-rule]'); if (shut) shut.click(); }, cls);
  const rules = () => page.evaluate(() => [C.gambit, C.eitr, C.hide35].join());
  const tick = async () => { for (const k of ['gambit', 'eitr', 'hide35']) await page.click(`#campaign [data-p="${k}"]`); };
  await start('Brawler');
  ok('first thing on the tab', await page.evaluate(() => document.getElementById('view').firstElementChild.id === 'campaign'));
  ok('shown once', await page.evaluate(() => ['gambit', 'eitr', 'hide35'].every(k => document.querySelectorAll(`#view [data-p="${k}"]`).length === 1) && document.querySelectorAll('#view [data-plain]').length === 1));
  if (process.argv[3]) await page.screenshot({ path: process.argv[3] + '-desktop.png' });
  await tick(); ok('switches work', await rules() === 'true,true,false', await rules());
  for (const [what, sel] of [['New blank', '[data-act="new"]'], ['Load', '[data-act="tpl"]'], ['class build', '[data-act="classBuild"]'], ['class button', '[data-act="cls"][data-cls="Fighter"]']]) {
    await start('Brawler'); await tick(); await page.click('#view ' + sel); ok(what + ' keeps the settings', await rules() === 'true,true,false', await rules()); }
  for (const id of ['bNew', 'sbBlank']) { await start('Brawler'); await tick();
    await page.evaluate(id => { if (id === 'bNew') return document.getElementById(id).click(); showStartBar(C); document.querySelector('[data-act="sbBlank"]').click(); }, id); ok(id + ' keeps the settings', await rules() === 'true,true,false', await rules()); }
  await start('Brawler'); await page.click('#view [data-act="tpl"]'); ok('nothing turns on by itself', await rules() === 'false,false,true', await rules());
  // every sample build loaded with The Elephant in the Room on: no feat it removes or gives for free is left in a slot
  const waste = await page.evaluate(() => { const out = []; for (const cls of CLASSES) for (const [gi, g0] of (D.guides[cls] || []).entries()) { const g = fullGuide(g0); if ((g.classes || [])[0] !== cls) continue;
    (g.builds || []).forEach((b, i) => { if (b.summary_only) return; C = keepHouseRules(loadTemplate(cls, gi, i), { eitr: true }); eitrRefit(); render();
      const l = featSlots().filter(s => !s.fixed).map(s => s.bonus != null ? C.bonusFeats[s.bonus].n : C.feats[s.key]).filter(x => x && eitrSlotIssue(x)); if (l.length) out.push(b.name + ': ' + l); }); } return out; });
  ok('sample builds fitted', !waste.length, waste.join(' | '));
  await start('Brawler'); await page.click('#campaign [data-plain]'); ok('plain mode', await page.evaluate(() => plainMode() && !document.querySelector('#tplTable') && document.getElementById('view').firstElementChild.id === 'campaign')); await page.click('#campaign [data-plain]');
  await page.click('#campaign [data-help="gambit"]'); ok('"?" opens the explanation', await page.isVisible('#help-gambit')); await page.evaluate(() => render()); ok('and it stays open through a redraw', await page.isVisible('#help-gambit'));
  await page.click('#campaign [data-tab="homebrew"]'); ok('homebrew link', await page.evaluate(() => tab === 'homebrew' && !document.getElementById('campaign')));
  await page.setViewportSize({ width: 390, height: 844 }); await start('Brawler'); await tick();
  ok('phone: no sideways scroll', await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  if (process.argv[3]) await page.screenshot({ path: process.argv[3] + '-phone.png' });
  ok('no page errors', !errors.length, errors.join(' | '));
  console.log(`campaign settings: ${n - bad} of ${n} checks pass`); await browser.close(); process.exit(bad ? 1 : 0);
})();
