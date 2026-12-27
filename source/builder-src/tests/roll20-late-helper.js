// The Roll20 link of a kept character is picked up again also when Chrome adds the helper after the builder has started (v0.52).
// Usage: node tests/roll20-late-helper.js <page>.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(), errors = []; page.on('pageerror', e => errors.push(e.message));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => document.querySelector('#tabs button'));
  const asked = await page.evaluate(async () => {
    const wait = () => new Promise(r => setTimeout(r, 100)), el = document.documentElement, out = []; let n = 0;
    window.addEventListener('message', e => { if (e.data && e.data.pf1h === 'req') n++; });
    const helper = on => { if (on) el.dataset.pf1Roll20Helper = 'test'; else delete el.dataset.pf1Roll20Helper; };
    C.r20 = { id: '-late', name: 'Late' }; lkBoot(); await wait(); out.push(n); // no helper yet: nothing is asked
    helper(true); await wait(); out.push(n); helper(false); helper(true); await wait(); out.push(n); // it arrives: asked once
    helper(false); n = 0; lkBoot(); C = blankFor('Bard'); render(); helper(true); await wait(); out.push(n); // another character was opened meanwhile
    n = 0; C.r20 = { id: '-late', name: 'Late' }; lkBoot(); await wait(); out.push(n); // the helper was there first
    return out.join();
  });
  const bad = (asked !== '0,1,1,0,1' ? 1 : 0) + errors.length; if (bad) console.log('FAIL asked', asked, 'want 0,1,1,0,1', errors.join('; '));
  console.log(`roll20-late-helper: ${bad ? 'failed' : 'passed'}`); await browser.close(); process.exit(bad ? 1 : 0);
})();
