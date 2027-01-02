// The list of suggestions on touch screens (71-suggest.js): solid, always between the box and the keyboard, every kind of box, picks, feat boxes;
// the keyboard as in the phone app (the page gets shorter) and as in a phone's browser (only the visible part does); a mouse keeps the browser's list.
// Usage: node tests/suggest.js <page> [screenshot dir]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
const [, , file, shots] = process.argv;
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const errors = []; let n = 0, bad = 0; const is = (what, got, exp) => { n++; if (JSON.stringify(got) !== JSON.stringify(exp)) { bad++; console.log('FAIL', what, 'got', JSON.stringify(got), 'want', JSON.stringify(exp)); } };
  const W = 412, H = 860, KEYS = 330;
  async function open(kind, opt = {}) {
    const page = await browser.newPage({ viewport: { width: W, height: H }, isMobile: true, hasTouch: true, deviceScaleFactor: 2, ...opt }); page.on('pageerror', e => errors.push(String(e)));
    if (kind === 'browser') await page.addInitScript(() => { // a phone's browser: the page keeps its height, the visible part shrinks
      const v = new EventTarget(); let keys = 0; Object.defineProperties(v, { height: { get: () => innerHeight - keys }, width: { get: () => innerWidth }, offsetTop: { get: () => 0 }, offsetLeft: { get: () => 0 } });
      Object.defineProperty(window, 'visualViewport', { value: v }); window.keysTo = k => { keys = k; v.dispatchEvent(new Event('resize')); }; });
    await page.goto('file://' + path.resolve(file)); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
    page.keys = async on => { if (kind === 'browser') await page.evaluate(k => keysTo(k), on ? KEYS : 0); else await page.setViewportSize({ width: page.viewportSize().width, height: on ? H - KEYS : H }); await page.waitForTimeout(400); };
    return page;
  }
  const show = (page, t) => page.evaluate(t => { hideStartBar(); C = blankFor('Wizard'); C.level = 7; ensureLevels(); C.gear = Array.from({ length: 6 }, (_, i) => ({ item: i ? 'Item ' + i : '', market: 0, how: 'bought', effects: '', note: '' })); showGear(C.gear[0]); tab = t; render(); scrollTo(0, 0); }, t);
  const place = page => page.evaluate(() => {
    const el = document.querySelector('.drop'), b = document.activeElement.getBoundingClientRect(), v = window.visualViewport, end = v.offsetTop + v.height; if (!el) return 'no list';
    const r = el.getBoundingClientRect(), s = getComputedStyle(el), at = (x, y) => el.contains(document.elementFromPoint(x, y)), tabs = document.querySelector('#tabs').getBoundingClientRect().bottom;
    const wrong = []; const t = (c, w) => { if (!c) wrong.push(w); };
    t(r.top >= b.bottom, 'over the box'); t(r.top - b.bottom < 8, 'away from the box'); t(r.bottom <= end, 'behind the keyboard'); t(r.left >= 0 && r.right <= innerWidth, 'off the side');
    t(r.height > Math.min(80, el.scrollHeight), 'too low: ' + r.height); t(b.top >= tabs - 1, 'box is under the tabs'); t(s.visibility === 'visible' && s.opacity === '1', 'faded');
    t(at(r.left + 20, r.top + 8) && at(r.right - 20, r.top + 8) && at(r.left + 20, r.bottom - 8) && at(r.right - 20, r.bottom - 8), 'something lies over it');
    return wrong.join('; ') || 'fine'; });
  const rows = page => page.evaluate(() => [...document.querySelectorAll('#sugOpts .fo b')].map(x => x.textContent));

  for (const kind of ['app', 'browser']) {
    const page = await open(kind), S = w => `${kind}: ${w}`;
    // every box with a list on every tab: at the top, in the middle or at the end of the page
    let boxes = 0;
    for (const t of await page.evaluate(() => { hideStartBar(); C = blankFor('Wizard'); render(); return TABS_NOW().map(x => x[0]); })) {
      await show(page, t); const count = await page.evaluate(() => { const L = [...document.querySelectorAll('#view input[list]')].filter(x => x.checkVisibility()); L.forEach((x, i) => { x.dataset.tst = i; }); return L.length; });
      for (const i of [...new Set([0, 1, 2, count >> 1, count - 2, count - 1])].filter(i => i >= 0 && i < count)) {
        const box = page.locator(`[data-tst="${i}"]`); await box.tap(); await page.keys(true); await box.fill(''); await page.keyboard.type('a');
        is(S(`${t} box ${i}`), await place(page), 'fine'); is(S('not the browser\'s list too'), await page.evaluate(() => document.activeElement.list), null); boxes++;
        await page.evaluate(() => { document.activeElement.value = ''; document.activeElement.blur(); }); await page.keys(false); is(S('closed'), await page.locator('.drop').count(), 0);
        await show(page, t); await page.evaluate(() => [...document.querySelectorAll('#view input[list]')].filter(x => x.checkVisibility()).forEach((x, i) => { x.dataset.tst = i; }));
      }
    }
    console.log(kind, boxes, 'boxes'); is(S('boxes found'), boxes > 8, true);

    // an item on the Gear tab
    await show(page, 'gear'); const item = page.locator('[data-p="gear.0.item"]'); await item.tap(); await page.keys(true); await page.keyboard.type('longsw'); await page.waitForTimeout(350);
    is(S('finds'), (await rows(page))[0].toLowerCase(), 'longsword'); if (shots) await page.screenshot({ path: path.join(shots, kind + '-gear.png') });
    await page.locator('#sugOpts .fo').first().tap(); is(S('picked with its price'), await page.evaluate(() => [C.gear[0].item.toLowerCase(), C.gear[0].market]), ['longsword', 15]); is(S('list gone'), await page.locator('.drop').count(), 0); await page.keys(false);
    await page.waitForTimeout(450); is(S('room at the end taken back'), await page.evaluate(() => document.body.style.paddingBottom), '');
    // words in any order, text of one's own, scrolling, tapping elsewhere
    await item.fill(''); await item.tap(); await page.keys(true); await page.keyboard.type('resist cloak'); is(S('words in any order'), (await rows(page))[0].startsWith('Cloak of Resistance'), true);
    await page.evaluate(() => scrollBy(0, 40)); await page.waitForTimeout(100); is(S('follows the box'), await page.evaluate(() => Math.abs(document.querySelector('.drop').getBoundingClientRect().top - document.activeElement.getBoundingClientRect().bottom) < 8 || getComputedStyle(document.querySelector('.drop')).visibility === 'hidden'), true);
    await item.fill('My own thing'); is(S('nothing fits'), await page.locator('.drop').count(), 0); await page.evaluate(() => document.activeElement.blur()); is(S('own text stays'), await page.evaluate(() => C.gear[0].item), 'My own thing'); await page.keys(false);

    // a picker (Spells tab): an empty box lists all, best first; a pick shows what it does, Add adds it
    await show(page, 'spells'); const pk = page.locator('[data-picker]').first(); await pk.tap(); await page.keys(true); is(S('empty box offers the list'), await place(page), 'fine'); is(S('rated order'), (await rows(page))[0], await page.evaluate(() => PICKERS[document.activeElement.dataset.picker].opts[0].v));
    if (shots) await page.screenshot({ path: path.join(shots, kind + '-spell.png') });
    const want = (await rows(page))[1]; await page.locator('#sugOpts .fo').nth(1).tap(); is(S('preview'), await page.evaluate(w => document.getElementById('pkp-' + document.activeElement.dataset.picker).textContent.includes(w), want), true); is(S('stays closed'), await page.locator('.drop').count(), 0);
    await page.keyboard.press('Enter'); is(S('added'), await page.evaluate(w => JSON.stringify(C).includes(JSON.stringify(w)), want), true); is(S('no list over what was added'), await page.locator('.drop').count(), 0); await page.keys(false);

    // the feat box has its own list, in the same place
    await page.evaluate(() => { PREFS.gemFeats = false; }); await show(page, 'feats'); const f = page.locator('[data-fbox="c7"] [data-fo-box]'); await f.tap(); await page.keys(true); is(S('feat box'), await place(page), 'fine'); await page.keyboard.type('dodge'); is(S('feat box, typing'), await place(page), 'fine');
    if (shots) await page.screenshot({ path: path.join(shots, kind + '-feat.png') });
    await page.locator('#featOpts [data-fo="0"]').tap(); is(S('feat taken'), await page.evaluate(() => JSON.stringify([C.feats, C.bonusFeats, C.classFeats]).includes('Dodge')), true); is(S('feat list gone'), await page.locator('.drop').count(), 0); await page.keys(false);

    // solid in every theme
    await show(page, 'gear'); await item.tap(); await page.keys(true); await page.keyboard.type('ring');
    is(S('solid in every theme'), await page.evaluate(() => { const c = document.createElement('canvas').getContext('2d', { willReadFrequently: true }), out = []; for (const t of TH.list) { setTheme(t.key); const v = getComputedStyle(document.querySelector('.drop')).getPropertyValue('--card').trim(); c.clearRect(0, 0, 1, 1); c.fillStyle = v; c.fillRect(0, 0, 1, 1); if (c.getImageData(0, 0, 1, 1).data[3] !== 255) out.push(t.key); } return out; }), []);
    await page.close();
  }

  const mouse = await browser.newPage({ viewport: { width: 1400, height: 900 } }); mouse.on('pageerror', e => errors.push(String(e))); await mouse.goto('file://' + path.resolve(file)); await mouse.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await show(mouse, 'gear'); await mouse.click('[data-p="gear.0.item"]'); await mouse.keyboard.type('longsw'); is('mouse: the browser\'s own list', await mouse.evaluate(() => [document.activeElement.list && document.activeElement.list.id, document.querySelectorAll('.drop').length]), ['itemList', 0]);
  is('page errors', errors, []); await browser.close(); console.log(`${n - bad}/${n} suggest checks passed`); process.exit(bad ? 1 : 0);
})();
