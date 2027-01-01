// The calmer look (v0.57): every setting is on the card, "?" explains and stays open, long hints are folded and not lost,
// nothing sticks out or lies under the Sheet button at five widths. Usage: node tests/clean-look.js <page> [folder for pictures]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }); let n = 0, bad = 0; const errors = [];
  const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, JSON.stringify(got)); } };
  const page = await browser.newPage({ viewport: { width: 1500, height: 900 } }); page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const ev = (f, a) => page.evaluate(f, a);
  await ev(() => { hideStartBar(); C = blankFor('Druid'); C.level = 9; C.gambit = true; C.eitr = true; ensureLevels(); tab = 'start'; render(); });

  // every setting has its switch or box, once
  const want = await ev(() => ['gambit', 'eitr', 'thirdParty', 'hide35', 'gestalt', 'mythic.on', ...OPTIONAL_RULES.map(r => 'opt.' + r[0])].filter(k => document.querySelectorAll(`#campaign [data-p="${k}"]`).length !== 1));
  ok('every setting once', !want.length, want); ok('technology level', await page.locator('#campaign #tech input[data-tech]').count() > 20); ok('plain mode', await page.locator('#campaign [data-plain]').count() === 1); ok('wealth is with the character', await page.locator('#character [data-p="wealth"]').count() === 1);
  ok('the labels are there', await ev(() => ['HOUSE RULE', 'THIRD-PARTY', 'ASK YOUR GM'].every(t => document.getElementById('campaign').textContent.includes(t))));
  // the Start tab's drop-downs: shut the first time but for the class buttons; each names what is on; the next visit opens the same ones
  const shut = await ev(() => [...document.querySelectorAll('#view [data-keep]')].map(d => [d.id || d.dataset.fold, d.open])); ok('all shut but the classes', shut.length > 9 && shut.every(([id, open]) => open === (id === 'classPick')), shut);
  ok('the shut line names what is on', /Gambit.*Elephant in the Room/.test(await page.textContent('#houseRules > summary'))); ok('every class has one button', await ev(() => { const l = [...document.querySelectorAll('#classPick [data-cls]')].map(b => b.dataset.cls); return l.length === new Set(l).size && l.length === CLASSES.filter(classOffered).length; }));
  await page.focus('#listRules > summary'); await page.keyboard.press('Enter'); await page.focus('#listRules [data-p="hide35"]'); const was = await ev(() => !!C.hide35); await page.keyboard.press('Space'); ok('by keyboard', await ev(() => !!C.hide35) === !was && await page.isVisible('#listRules [data-plain]')); await page.keyboard.press('Space');
  await page.click('#classPick > summary'); await page.waitForFunction(() => !PREFS.folds.includes('classPick')); await page.reload(); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button')); await ev(() => { hideStartBar(); tab = 'start'; render(); });
  ok('remembered for the next visit', await ev(() => document.getElementById('listRules').open && !document.getElementById('classPick').open && !document.getElementById('houseRules').open)); await page.click('#classPick > summary'); await page.click('#houseRules > summary');
  await ev(() => { C = blankFor('Druid'); C.level = 9; C.gambit = C.eitr = C.gestalt = true; ensureLevels(); render(); }); await page.click('.stepline [data-focus*="cls2"]'); ok('a link to the open choice', await ev(() => document.activeElement.dataset.p === 'cls2')); await page.selectOption('[data-p="cls2"]', 'Monk'); ok('gestalt', await ev(() => gestaltOn() && !!document.getElementById('gestaltBuilds'))); await ev(() => { C.gestalt = false; render(); });
  await page.keyboard.press('Escape'); await ev(() => { document.activeElement.blur(); document.getElementById('bTpl').click(); }); ok('Templates opens the list of builds', await ev(() => document.getElementById('classBuilds').open && document.activeElement.closest('#classBuilds') !== null)); await page.click('#classBuilds > summary');
  // folds and "?"
  await page.click('#optRules > summary'); await page.click('#campaign [data-p="opt.vigor"]'); ok('a rule in the fold switches and the fold stays open', await ev(() => C.opt.vigor === true && document.getElementById('optRules').open));
  ok('the line names what is on', /Wounds and vigor/.test(await page.textContent('#optRules > summary')));
  await page.focus('#campaign [data-help="eitr"]'); await page.keyboard.press('Enter'); ok('"?" by keyboard', await page.isVisible('#help-eitr') && await page.getAttribute('#campaign [data-help="eitr"]', 'aria-expanded') === 'true');
  await ev(() => render()); ok('stays open', await page.isVisible('#help-eitr')); await page.click('#campaign [data-help="eitr"]'); ok('shuts again', !await page.isVisible('#help-eitr'));

  // long hints: what the view writes is still on the page, behind a "?" of its card
  for (const [t] of await ev(() => TABS_NOW())) {
    const r = await ev(t => { tab = t; render(); const box = document.createElement('div'); box.innerHTML = VIEWS[t](R, openItems(R)); const said = x => x.replace(/\s+/g, ' ').trim(); const all = said(document.getElementById('view').textContent);
      const ids = [...document.querySelectorAll('#view [data-help]')].map(b => b.dataset.help);
      return { lost: [...box.querySelectorAll('.hint')].map(h => said(h.textContent)).filter(x => x.length > 110 && !all.includes(x)).map(x => x.slice(0, 80)), twice: ids.filter((x, i) => ids.indexOf(x) !== i), dead: ids.filter(id => !document.getElementById('help-' + id)) }; }, t);
    ok(t + ': no hint lost', !r.lost.length, r.lost); ok(t + ': every "?" has its own text', !r.twice.length && !r.dead.length, r);
  }
  // widths
  for (const width of [360, 412, 1280, 1500, 1920]) { await page.setViewportSize({ width, height: 900 });
    for (const [t] of await ev(() => TABS_NOW())) { const w = await ev(t => { tab = t; render(); const c = x => x.getBoundingClientRect(); return { page: document.documentElement.scrollWidth, out: [...document.querySelectorAll('#view .setrow, #view .stepline a, #view .clsgroup, #view .ruling, #view .planbox, #view .picksrow li, #view .powrow, #view .helpq')].filter(x => x.offsetParent && c(x).right > c(x.closest('.card')).right + 1).slice(0, 3).map(x => x.textContent.slice(0, 40)) }; }, t);
      ok(`${width} px, ${t}: nothing sticks out`, w.page <= width + 1 && !w.out.length, w); if (process.argv[3]) await page.screenshot({ path: `${process.argv[3]}/${width}-${t}.png`, fullPage: true }); }
    if (width > 600) ok(width + ' px: the Sheet button covers nothing in the header', await ev(() => { const s = document.getElementById('bSheet').getBoundingClientRect(); return [...document.querySelectorAll('body>header .right>*')].every(x => !x.offsetParent || x.getBoundingClientRect().right <= s.left); })); }
  await page.setViewportSize({ width: 1500, height: 900 }); await page.click('#moreMenu > summary'); ok('the look and the notes are in the More menu', await page.isVisible('#themeSel') && await page.isVisible('#bFrus'));
  await page.selectOption('#themeSel', 'night'); ok('and change it', await ev(() => document.documentElement.dataset.theme === 'night'));
  ok('no page errors', !errors.length, errors); console.log(`clean-look: ${n - bad} of ${n} checks pass`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
