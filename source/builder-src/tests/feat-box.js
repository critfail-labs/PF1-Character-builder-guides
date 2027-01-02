// Feat box of a slot (v0.48): click a feat to read it, list while typing, keys, mouse, limited slots, custom feats, phone.
// Usage: node tests/feat-box.js <page>
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const errors = []; let n = 0, bad = 0; const is = (what, got, exp) => { n++; if (JSON.stringify(got) !== JSON.stringify(exp)) { bad++; console.log('FAIL', what, 'got', JSON.stringify(got), 'want', JSON.stringify(exp)); } };
  const open = async opt => { const page = await browser.newPage(opt); page.on('pageerror', e => errors.push(String(e)));
    await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
    await page.evaluate(() => { hideStartBar(); PREFS.gemFeats = false; C = blankFor('Fighter'); C.level = 7; ensureLevels(); C.feats = { c1: 'Toughness', c3: 'Iron Will' }; tab = 'feats'; render(); }); return page; };
  const page = await open({ viewport: { width: 1500, height: 1000 } });
  const box = k => `[data-fbox="${k}"] [data-fo-box]`, card = () => page.evaluate(() => document.querySelector('#rule.on h3')?.textContent.trim() || ''), feat = k => page.evaluate(k => C.feats[k] || '', k);
  const rows = () => page.evaluate(() => [...document.querySelectorAll('#featOpts .fo b:not(.fit)')].map(x => x.textContent)), listed = () => page.locator('#featOpts').count();

  await page.click(box('c1')); is('click shows the feat', (await card()).startsWith('Toughness'), true); is('and no list over the slots below', await listed(), 0);
  await page.click('[data-close-rule]'); await page.click(box('c1')); is('again after Close', (await card()).startsWith('Toughness'), true);
  await page.click(box('c3')); is('another feat', (await card()).startsWith('Iron Will'), true);

  await page.click(box('c5')); is('empty box lists feats', (await rows()).length > 10, true); is('none it has, all allowed', await page.evaluate(() => FO.rows.every(r => !(r.held && !r.held.again) && !r.ck.bad.length)), true);
  await page.keyboard.type('power at'); let r = await rows(); is('typing finds', r[0], 'Power Attack'); is('all fit', r.slice(0, -1).every(x => /power/i.test(x) && /at/i.test(x)), true); is('panel follows', (await card()).startsWith('Power Attack'), true);
  await page.keyboard.press('Escape'); is('Escape closes', [await listed(), await page.inputValue(box('c5')), await feat('c5')], [0, '', '']);
  await page.keyboard.type('dodge'); await page.keyboard.press('Enter'); is('Enter takes the first', await feat('c5'), 'Dodge'); is('box keeps the focus', await page.evaluate(() => document.activeElement.closest('tr').dataset.fbox), 'c5'); is('panel shows it', (await card()).startsWith('Dodge'), true);

  await page.click(box('c7')); await page.keyboard.type('improved'); r = await rows(); await page.keyboard.press('ArrowDown'); await page.keyboard.press('ArrowDown'); await page.keyboard.press('ArrowUp'); is('arrows show the marked feat', (await card()).startsWith(r[1]), true);
  await page.hover('#featOpts [data-fo="3"]'); is('mouse shows it too', (await card()).startsWith(r[3]), true); await page.click('#featOpts [data-fo="3"]'); is('click takes it', await feat('c7'), r[3]); is('list gone', await listed(), 0);

  await page.fill(box('c7'), 'Weapon Focus (longsword)'); is('brackets stay', (await rows())[0], 'Weapon Focus (longsword)'); await page.keyboard.press('Enter'); is('taken with them', await feat('c7'), 'Weapon Focus (longsword)');
  await page.fill(box('c7'), 'Ship Gunner'); await page.keyboard.press('Enter'); is('own feat with Enter', await feat('c7'), 'Ship Gunner'); is('its card', /CUSTOM/.test(await card()), true);
  await page.fill(box('c7'), 'Deck Hand'); await page.keyboard.press('Tab'); is('own feat with Tab', await feat('c7'), 'Deck Hand'); is('list closed', await listed(), 0);
  await page.fill(box('c7'), ''); await page.keyboard.press('Tab'); is('emptied by hand', await feat('c7'), '');

  const lim = await page.evaluate(() => featSlots().find(s => s.allow && !s.fixed).key); await page.fill(box(lim), 'iron will'); is('a limited slot offers only its kind', await page.evaluate(() => FO.rows.filter(r => !r.own && !(r.f.ft || []).includes('Combat')).map(r => r.n)), []);
  await page.fill(box(lim), 'greater weapon'); is('not yet possible is marked', await page.evaluate(() => /✗/.test(document.getElementById('featOpts').textContent)), true); await page.keyboard.press('Escape');
  await page.click('[data-act="addBonusFeat"]'); await page.fill(box('b0'), 'alertn'); await page.keyboard.press('Enter'); is('bonus slot', await page.evaluate(() => C.bonusFeats[0].n), 'Alertness');
  await page.evaluate(() => { C.eitr = true; render(); }); await page.fill(box('c7'), 'power attack'); is('Elephant in the Room', errors, []); await page.keyboard.press('Escape'); await page.evaluate(() => { C.eitr = false; render(); });
  const ms = await page.evaluate(() => { const b = document.querySelector('[data-fbox="c7"] [data-fo-box]'); let most = 0; for (const t of ['', 'i', 'im', 'imp', 'a', 'e']) { const t0 = performance.now(); foOpen(b, t); most = Math.max(most, performance.now() - t0); } foClose(); return most; }); console.log('slowest list', Math.round(ms), 'ms'); is('list is quick', ms < 150, true);

  is('every feat has its text and a line for the list', await page.evaluate(() => D.feats.filter(f => !f.text || !foText(f)).map(f => f.n)), []);

  const phone = await open({ viewport: { width: 400, height: 860 }, isMobile: true, hasTouch: true });
  await phone.tap('[data-fbox="c1"] .invname'); is('phone: the panel does not cover the feat', await phone.locator('#rule.on').count(), 0);
  await phone.tap(box('c5')); await phone.keyboard.type('dodge'); const b = await phone.locator('#featOpts').boundingBox(); is('phone: list on the screen', b.x >= 0 && b.x + b.width <= 400, true);
  await phone.tap('#featOpts [data-fo="0"]'); is('phone: tap takes it', await phone.evaluate(() => C.feats.c5), 'Dodge');
  is('page errors', errors, []); console.log(`feat-box: ${n} checks; ${bad} failures`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
