// "Clear this tab" check (v0.17): each tab's button clears only its own fields, Undo brings them back.
// Usage: node tab-clear.js "<page.html>"
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, typeof got === 'string' ? got : JSON.stringify(got)); } };
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  // what the sample character has filled in on each tab, so what the button has to empty
  const FILLED = { race: ['race'], abil: ['pointBuy'], class: ['classLevels', 'pet', 'arcaneBond'], skills: ['skills', 'vp'], feats: ['feats', 'featFx'], traits: ['traits'], spells: ['spells'], gear: ['gear', 'attacks', 'toolSlots'], rulings: ['rulings'] };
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
      return { cleared, changedOther, back };
    }, t);
    ok(`${t}: other tabs keep their fields`, !r.changedOther.length, r.changedOther); ok(`${t}: Undo brings everything back`, r.back);
    if (FILLED[t]) ok(`${t}: its own fields are emptied`, FILLED[t].every(k => r.cleared.includes(k)), r.cleared);
  }
  await page.evaluate(() => { C = loadTemplate('Bard', 0, 0); tab = 'class'; render(); document.querySelector('[data-act="clearTab"]').click(); });
  const left = await page.evaluate(() => classSummary()); ok('the Class tab goes back to the first class', left === 'Bard 12', left); ok('every tab was tried', Object.keys(FILLED).every(t => tabs.includes(t)), tabs);
  ok('no page errors', !errors.length, errors); console.log(`tab-clear: ${n - bad} of ${n} checks pass`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
