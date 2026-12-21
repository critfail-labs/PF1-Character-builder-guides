// EitR feats check (v0.14): free feats granted, removed/free feats flagged in slots, prerequisites through EitR's tree.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1100 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const r = await page.evaluate(() => {
    const out = {};
    C = blankFor('Warpriest'); C.level = 7; ensureLevels(); C.pointBuy.Str = 16; C.pointBuy.Dex = 14;
    C.feats.c1 = 'Furious Focus'; C.feats.c3 = 'Power Attack'; C.feats.c5 = 'Improved Trip'; tab = 'feats'; render();
    const st = () => featSlots().filter(s => C.feats[s.key] || s.fixed).map(s => { const n = C.feats[s.key] || s.fixed; const ck = checkFeat(n, s.lvl, s); return `${s.key}:${n}=${ck.bad.length ? 'BAD ' + ck.bad.join('; ') : 'ok'}`; });
    out.off = st();
    C.eitr = true; render(); out.on = st();
    out.pool = { deft: featPool().some(f => f.n === 'Deft Maneuvers'), trip: featPool().some(f => f.n === 'Improved Trip'), n: featPool().length, paizo: D.feats.length };
    C.feats.c5 = 'Deft Maneuvers'; C.feats.c7 = 'Greater Trip'; render(); out.greaterTrip = st().filter(x => /c5|c7/.test(x));
    out.freeRows = document.querySelectorAll('#view td b + .pill.p-3p').length;
    return out;
  });
  console.log(JSON.stringify(r, null, 1));
  await page.evaluate(() => document.querySelector('.card table').scrollIntoView());
  await page.screenshot({ path: 'feats-eitr.png' });
  console.log('errors', errors); await browser.close();
})();
