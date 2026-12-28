// The character sheet on a phone (v0.56): one column at a readable size, nothing past the edge or out of its box, the Close button
// beside the sheet and not over it, the hint bar's X; and the paper layout for wide screens and print stays.
// Usage: node tests/sheet-phone.js <page>
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  let n = 0, bad = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) { bad++; console.log(`FAIL ${label}: got ${got}, want ${exp}`); } };
  const ctx = await browser.newContext({ viewport: { width: 360, height: 760 }, isMobile: true, hasTouch: true }), page = await ctx.newPage();
  page.on('pageerror', e => want('page error', e, ''));
  // a character changed a moment ago is kept first (keepTexts, 00-blocks.js), or the next start loads the page twice
  const open = async () => { await page.waitForFunction(() => typeof KEPT === 'undefined' || !KEPT.wait); await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof STARTING !== 'undefined' && !STARTING && C && R && document.readyState === 'complete'); await page.evaluate(() => hideStartBar()); };
  await open();
  const make = who => page.evaluate(who => {
    if (who === 'Quiet Contract') loadReady(readyBuild(who), 20);
    else { C = blankFor(who); C.level = 20; ensureLevels(); render(); quickPicks(); quickTraits(); quickSpells(); C.gear.push({ item: 'Cloak of Resistance +1', qty: 1, effects: 'saves resistance +1', how: 'bought' }); }
    C.backstory = 'Born somewhere.\n\nWent elsewhere.'; render(); setSheet(true); document.getElementById('rule').classList.remove('on');
  }, who);
  for (const who of ['Quiet Contract', 'Druid', 'Summoner', 'Fighter', 'Cleric', 'Kineticist']) { await make(who);
    for (const width of [340, 360, 411, 600]) { await page.setViewportSize({ width, height: 760 });
      const r = await page.evaluate(() => { const s = document.getElementById('sheet'), t = x => x.className + ' ' + (x.innerText || '').slice(0, 25).replace(/\s+/g, ' ');
        return { page: s.scrollWidth <= s.clientWidth + 1 && document.documentElement.scrollWidth <= innerWidth + 1,
          past: [...s.querySelectorAll('.pg *')].filter(x => x.offsetParent && !x.closest('.chart') && x.getBoundingClientRect().right > x.closest('.pg').getBoundingClientRect().right + 1).slice(0, 4).map(t).join(' | '),
          spill: [...s.querySelectorAll('.pg .sv,.pg .bx,.pg .abl,.pg .sl')].filter(x => x.offsetParent && x.scrollWidth > x.clientWidth + 1).slice(0, 4).map(t).join(' | '),
          over: document.getElementById('bSheet').getBoundingClientRect().top >= s.getBoundingClientRect().bottom - 1 }; });
      want(`${who}, ${width}: no wider than the screen`, r.page, true); want(`${who}, ${width}: past the edge`, r.past, ''); want(`${who}, ${width}: out of its box`, r.spill, ''); want(`${who}, ${width}: Close beside the sheet`, r.over, true); } }

  // the X: gone at once and after a restart, and back from the end of the sheet
  const bar = () => page.isVisible('#sheet .sbar'), top = '#sheet .sbar [data-act="sheetBar"]';
  await page.setViewportSize({ width: 360, height: 760 }); want('hint bar at first', await bar(), true); want('hint bar is low', await page.evaluate(() => document.querySelector('#sheet .sbar').offsetHeight < 90), true);
  await page.tap(top); want('X hides it', await bar(), false); await page.evaluate(() => { C.name = 'Other'; render(); }); want('hidden after a change', await bar(), false);
  await open(); await make('Fighter'); want('hidden after a restart', await bar(), false); want('Print at the end', await page.isVisible('#sheet .sbot [data-act="printSheet"]'), true);
  await page.tap('#sheet .sbot [data-act="sheetBar"]'); want('back again', await bar(), true);

  // wide screen and print: the paper layout
  const cols = () => page.evaluate(() => getComputedStyle(document.querySelector('#sheet .g1')).gridTemplateColumns.split(' ').length);
  await page.emulateMedia({ media: 'print' }); want('print from the phone: two columns', await cols(), 2); want('no buttons in print', await page.isVisible('#sheet .sbot') || await bar(), false); await page.emulateMedia({ media: 'screen' });
  want('phone: one column', await cols(), 1);
  for (const width of [1200, 1500]) { await page.setViewportSize({ width, height: 900 }); want(`${width}: two columns`, await cols(), 2); }
  console.log(`sheet-phone: ${n} checks; ${bad} failures`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
