// "Clear this tab" check (v0.17): each tab's button clears only its own fields, Undo brings them back.
// Usage: node tab-clear.js "<page.html>"
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const tabs = await page.evaluate(() => TABS_NOW().map(t => t[0]).filter(t => TAB_CLEAR[t]));
  for (const t of tabs) {
    const r = await page.evaluate(async (t) => {
      C = loadTemplate('Bard', 0, 0); tab = t; render();
      const before = JSON.stringify(C); const keys = TAB_CLEAR[t].keys;
      document.querySelector('[data-act="clearTab"]').click();
      const after = JSON.parse(JSON.stringify(C)); const b0 = JSON.parse(before);
      const changedOther = Object.keys(b0).filter(k => !keys.includes(k) && k !== 'fcb' && k !== 'classLevels2' && JSON.stringify(b0[k]) !== JSON.stringify(after[k]));
      const cleared = keys.filter(k => JSON.stringify(b0[k]) !== JSON.stringify(after[k]));
      document.getElementById('bUndo').click(); const back = JSON.stringify(C) === before;
      return `${t}: cleared [${cleared.join(', ')}] · other fields changed: ${changedOther.length ? changedOther.join(', ') : 'none'} · undo restores: ${back}`;
    }, t);
    console.log(r);
  }
  await page.evaluate(() => { C = loadTemplate('Bard', 0, 0); tab = 'class'; render(); document.querySelector('[data-act="clearTab"]').click(); });
  console.log('class tab cleared, class now:', await page.evaluate(() => classSummary()));
  await page.screenshot({ path: 'tab-clear.png' });
  console.log('errors', errors); await browser.close();
})();
