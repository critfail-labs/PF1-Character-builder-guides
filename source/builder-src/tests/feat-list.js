// Feats tab on a phone (71-feat-list.js), the free feats' switch, and the choices of feats with their texts (34-feat-choices.js).
// Usage: node tests/feat-list.js <page>
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const errors = []; let n = 0, bad = 0; const is = (what, got, exp) => { n++; if (JSON.stringify(got) !== JSON.stringify(exp)) { bad++; console.log('FAIL', what, 'got', JSON.stringify(got), 'want', JSON.stringify(exp)); } };
  const open = async opt => { const page = await (await browser.newContext(opt)).newPage(); page.on('pageerror', e => errors.push(String(e)));
    await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
    await page.evaluate(() => { hideStartBar(); PREFS.gemFeats = false; C = blankFor('Druid'); C.level = 7; C.gambit = C.eitr = true; ensureLevels(); C.feats = { c1: 'Toughness', c3: 'Natural Spell', c5: 'Weapon Focus' };
      C.bonusFeats = [{ n: 'Totem Beast', lvl: 7, why: '', bought: true }, { n: 'Deck Hand', lvl: 7, why: 'GM' }]; tab = 'feats'; render(); }); return page; };
  const at = k => `[data-fbox="${k}"]`, text = (p, s) => p.locator(s).first().innerText();

  /* the choices */
  const page = await open({ viewport: { width: 1500, height: 1000 } });
  is('every row is a feat', await page.evaluate(() => Object.keys(FEAT_CHOICES).filter(k => !findFeat(k) || FEAT_PICKS[k])), []);
  is('every choice has names, no two alike', await page.evaluate(() => Object.entries(FEAT_CHOICES).filter(([k, s]) => !s.list && (!s.of().length || new Set(s.of().map(lc)).size !== s.of().length) && k !== 'magnum opus').map(x => x[0])), []);
  is('every described choice has its text', await page.evaluate(() => [...Object.keys(FEAT_CHOICES), ...Object.keys(FEAT_PICKS)].filter(hasOptionTexts).flatMap(k => featPickSpec(k).of().filter(o => pickSays(k, o).length < 10).map(o => `${k}: ${o}`))), []);
  is('every name can be written into the feat and read again', await page.evaluate(() => Object.entries(FEAT_CHOICES).filter(([, s]) => !s.list).flatMap(([k, s]) => s.of().filter(o => { const f = findFeat(k).n; C.bonusFeats[1].n = f; setFeatPick('bonusFeats.1.n', 0, o); const now = C.bonusFeats[1].n; return featChosen(now, s)[0] !== o || findFeat(now) !== findFeat(f); }).map(o => `${k}: ${o}`))), []);
  is('two choices in one feat', await page.evaluate(() => { C.bonusFeats[1].n = 'War Blessing'; setFeatPick('bonusFeats.1.n', 0, 'Air'); setFeatPick('bonusFeats.1.n', 1, 'Fire'); const x = C.bonusFeats[1].n; C.bonusFeats[1].n = 'Deck Hand'; render(); return x; }), 'War Blessing (Air, Fire)');
  is('feats with brackets in their own name', await page.evaluate(() => D.feats.filter(f => /\(/.test(f.n) && featPickSpec(f.n)).map(f => f.n)), []);
  is('only choices that change numbers are asked for on the step card', await page.evaluate(() => featPicksOpen().map(f => f.n)), []);

  /* wide screen: table, Totem Beast */
  is('wide: a table', await page.locator('table tr[data-fbox="c1"]').count(), 1);
  await page.click(`${at('b0')} [data-fo-box]`); is('the rules card has every animal', await page.locator('#rule .fopt').count(), 12);
  await page.click(`${at('b0')} .fpb`); is('the list says what each one does', /Bull\s+The creature gains a \+2 enhancement bonus to Strength/.test(await text(page, `${at('b0')} .fprows`)), true);
  await page.fill('[data-fpq]', 'scent'); is('search looks at the texts', await page.locator('.fpo b').allInnerTexts(), ['Wolf']);
  await page.keyboard.press('Escape'); is('Escape closes', await page.locator('.fpl').count(), 0);
  await page.click(`${at('b0')} .fpb`); await page.mouse.click(1300, 900); is('a click beside it closes', await page.locator('.fpl').count(), 0);
  await page.click(`${at('b0')} .fpb`); await page.click('[data-fpo="Bull"]'); is('taken', await page.evaluate(() => C.bonusFeats[0].n), 'Totem Beast (Bull)'); is('and described', /Strength/.test(await text(page, `${at('b0')} .fpsay`)), true);
  is('the companion has it', await page.evaluate(() => { C.comp = Object.assign(C.comp || {}, { kind: 'Bear' }); render(); return /Bull/.test(JSON.stringify(R.comp)); }), true);
  await page.fill(`${at('c7')} [data-fo-box]`, 'aspect of the beast'); await page.keyboard.press('Enter'); is('taking a feat opens its choice', await page.locator(`${at('c7')} .fpo`).count(), 4);

  /* the free feats */
  is('hidden at first', await page.locator('[data-fbox^="eitr"]').count(), 0); is('they still count', await page.evaluate(() => hasFeat('Power Attack')), true);
  await page.click('[data-act="eitrFree"]'); is('shown', await page.locator('[data-fbox^="eitr"]').count(), 4); is('remembered', await page.evaluate(() => JSON.parse(localStorage.getItem('pf1-builder-prefs')).eitrFree), true);
  await page.click('[data-act="eitrFree"]'); is('hidden again', await page.locator('[data-fbox^="eitr"]').count(), 0);
  is('no line without the rules', await page.evaluate(() => { C.eitr = false; render(); return document.querySelectorAll('.eitrfree').length; }), 0);

  /* phones */
  for (const width of [320, 360, 412, 780]) {
    const p = await open({ viewport: { width, height: 780 }, isMobile: true, hasTouch: true }), S = x => `${width} px: ${x}`;
    is(S('a list'), [await p.locator('li[data-fbox]').count(), await p.locator('tr[data-fbox]').count()], [6, 0]);
    await p.tap(`${at('c1')} .invname`); is(S('a tap reads the feat'), /You gain \+3 hit points/.test(await text(p, `${at('c1')} .flsay`)), true); is(S('and covers nothing'), await p.locator('#rule.on').count(), 0);
    await p.tap(`${at('c1')} [data-feat]`); is(S('the full rule'), (await text(p, '#rule h3')).startsWith('Toughness'), true); await p.tap('[data-close-rule]');
    await p.selectOption(`${at('c1')} [data-flmove]`, 'c7'); is(S('moved'), await p.evaluate(() => [C.feats.c1 || '', C.feats.c7, FL.open]), ['', 'Toughness', 'c7']);
    await p.tap(`${at('c7')} [data-act="clrFeat"]`); is(S('cleared'), await p.evaluate(() => C.feats.c7 || ''), '');
    await p.tap(`${at('b0')} .fpb`); await p.tap('[data-fpo="Bear"]'); is(S('totem taken'), await p.evaluate(() => C.bonusFeats[0].n), 'Totem Beast (Bear)'); is(S('closed line is short again'), await p.locator(`${at('b0')} .flasks`).count(), 0);
    await p.tap(`${at('b1')} .invname`); await p.fill(`${at('b1')} [data-p="bonusFeats.1.why"]`, 'the ship'); await p.keyboard.press('Tab'); is(S('where it came from'), /the ship/.test(await text(p, `${at('b1')} .invname`)), true);
    await p.tap(`${at('c1')} [data-fo-box]`); await p.keyboard.type('dodge'); await p.waitForTimeout(500); await p.tap('[data-fo-read="0"]'); is(S('read before taking'), [/dodge bonus to your AC/.test(await text(p, '#featOpts .fotxt')), await p.evaluate(() => C.feats.c1 || '')], [true, '']);
    await p.tap('#featOpts [data-fo="0"] b'); is(S('taken'), await p.evaluate(() => C.feats.c1), 'Dodge');
    is(S('no wider than the screen'), await p.evaluate(() => { PREFS.eitrFree = true; const out = []; for (const s of featSlots()) { FL.open = s.key; render(); if (document.documentElement.scrollWidth > innerWidth + 1) out.push(s.key); } return out; }), []);
    is(S('a reminder opens the line'), await p.evaluate(() => { FL.open = null; render(); return !!featReveal('[data-p="featFx.Natural Spell"]') && FL.open; }), 'c3');
    await p.close();
  }
  is('page errors', errors, []); console.log(`feat-list: ${n} checks; ${bad} failures`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
