// The builder open in two tabs: no tab writes over what the other one saved (86-two-tabs.js). Usage: node tests/two-tabs.js <page>
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }); let n = 0, bad = 0; const errors = [];
  const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, JSON.stringify(got)); } };
  const ctx = await browser.newContext({ viewport: { width: 1200, height: 800 } }), open = async () => { const p = await ctx.newPage(); p.on('pageerror', e => { if (!/has not been read yet/.test(e)) errors.push(String(e)); /* that one: the page starts again by itself (template.html) */ }); await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => typeof C !== 'undefined' && C && STORAGE.sure && !STARTING && document.querySelector('#tabs button')); await p.evaluate(() => hideStartBar()); return p; };
  const make = (p, name, cls) => p.evaluate(([name, cls]) => { C = blankFor(cls); C.name = name; render(); }, [name, cls]), kept = p => p.evaluate(() => JSON.parse(localStorage.getItem('pf1-builder-v2')).name), here = p => p.evaluate(() => C.name), asked = p => p.isVisible('#tabsBar');
  const a = await open(); await make(a, 'Ada', 'Wizard'); ok('one tab: saved, no question', await kept(a) === 'Ada' && !await asked(a));
  const b = await open(); ok('the second tab opens the same character, no question', await here(b) === 'Ada' && !await asked(a) && !await asked(b));
  await make(b, 'Bo', 'Fighter'); ok('the second tab saves its own', await kept(b) === 'Bo' && !await asked(b));
  await a.waitForSelector('#tabsBar:not([hidden])', { timeout: 5000 }).catch(() => {}); ok('the first one asks', await asked(a)); const text = await a.textContent('#tabsBar'); ok('and names both', /Bo.*Fighter/.test(text) && /Ada.*Wizard/.test(text), text);
  await a.evaluate(() => { C.name = 'Ada the Second'; render(); }); ok('nothing is written over while it asks', await kept(a) === 'Bo' && await here(a) === 'Ada the Second');
  await a.click('[data-tabs="other"]'); ok('open the other one here', await here(a) === 'Bo' && !await asked(a)); await a.click('#bUndo'); ok('Undo replace has the first', await here(a) === 'Ada the Second' && await kept(a) === 'Ada the Second');
  await b.waitForSelector('#tabsBar:not([hidden])', { timeout: 5000 }).catch(() => {}); ok('now the second tab asks', await asked(b)); await b.click('[data-tabs="mine"]'); ok('go on with its own', await kept(b) === 'Bo' && await here(b) === 'Bo' && !await asked(b));
  await b.click('#bUndo'); ok('and the other one is under Undo replace', await here(b) === 'Ada the Second');
  await a.close(); await b.reload(); await b.waitForFunction(() => typeof C !== 'undefined' && C && !STARTING); await b.evaluate(() => { hideStartBar(); C.name = 'Alone'; render(); }); ok('alone again: saves as before', await kept(b) === 'Alone' && !await asked(b));
  ok('no page errors', !errors.length, errors); console.log(`two-tabs: ${n - bad} of ${n} checks pass`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
