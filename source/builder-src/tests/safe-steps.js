// A rule that fails while a character is changed: the step is undone, the screen goes on, and a note says what happened (v0.53).
// Usage: node tests/safe-steps.js <page>.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }), page = await browser.newPage(), errors = []; page.on('pageerror', e => errors.push(e.message));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => document.querySelector('#tabs button'));
  const got = await page.evaluate(() => {
    const out = [], add = (what, got, want) => out.push([what, String(got), String(want)]), said = () => document.getElementById('rule').textContent, click = t => document.querySelector(`#tabs [data-tab="${t}"]`).click();
    C.name = 'Before'; render(); add('nothing said yet', /undone/.test(said()), false);
    // a rule that fails on this character
    AFTER_RENDER.push(() => { if (C.name === 'Broken') throw new Error('test rule'); });
    C.name = 'Broken'; C.level = 3; render(); add('undone', C.name, 'Before'); add('the level too', C.level === 3, false); add('said', /That step was undone/.test(said()), true); add('kept', JSON.parse(localStorage.getItem(STORE)).name, 'Before');
    add('noted', frusRead(FRUS_KEY).filter(x => /undid a step: test rule/.test(x.text)).length, 1);
    C.name = 'After'; render(); add('goes on', document.getElementById('hsum').textContent.includes('After'), true);
    // a tab that can't be drawn
    const was = VIEWS.gear; VIEWS.gear = () => { throw new Error('test tab'); }; click('gear'); add('another tab instead', tab, 'start'); add('drawn', document.getElementById('view').textContent.length > 100, true); add('said so', /could not be shown/.test(said()), true); add('unchanged', C.name, 'After');
    VIEWS.gear = was; click('gear'); add('the tab again', tab, 'gear');
    // code that has to know still does
    C.name = 'Broken'; let threw = false; try { renderNow(); } catch (e) { threw = true; } add('renderNow tells', threw, true); C.name = 'After'; render(); return out;
  });
  const fails = got.filter(([, a, b]) => a !== b).map(([w, a, b]) => `${w}: got ${a}, want ${b}`); if (errors.join() !== 'test rule,test tab') fails.push('page errors: ' + errors.join());
  for (const f of fails) console.log('FAIL', f); console.log(`safe-steps: ${got.length + 1} checks; ${fails.length} failures`); await browser.close(); process.exit(fails.length ? 1 : 0);
})();
