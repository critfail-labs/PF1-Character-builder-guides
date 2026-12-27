// Inventory on the Gear tab (70-gear-list.js), and the page staying put when a tab is drawn again (65-keep-place.js).
// Usage: node inventory.js "<page.html>" [folder for screenshots]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
let pass = 0; const bad = [];
const ok = (name, cond, info) => { if (cond) pass++; else { bad.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info)); } };
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  for (const phone of [true, false]) {
    const page = await browser.newPage({ viewport: { width: phone ? 400 : 1500, height: 850 }, hasTouch: phone, isMobile: phone }), at = phone ? 'phone: ' : 'desktop: '; page.setDefaultTimeout(5000);
    const errors = []; page.on('pageerror', e => errors.push(String(e)));
    await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
    const press = async sel => { await page.waitForSelector(sel); await page.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), sel); await page.locator(sel).first()[phone ? 'tap' : 'click'](); };
    const shot = async n => { if (process.argv[3]) await page.screenshot({ path: path.join(process.argv[3], (phone ? 'phone-' : 'desktop-') + n + '.png') }); };
    // a save from before: plain rows with "×N" in the name
    await page.evaluate(() => { const old = JSON.parse(JSON.stringify(blankFor('Fighter'))); old.level = 8;
      old.gear = [{ item: 'Javelin ×5', market: 5, how: 'bought', effects: '', note: '' }, { item: 'Cloak of Resistance +2', market: 4000, how: 'bought', effects: 'saves resistance +2', note: '' }, { item: 'Potion of Cure Light Wounds ×3', market: 150, how: 'bought', effects: '', note: 'mine' },
        { item: 'Trail rations ×4', market: 2, how: 'bought', effects: '', note: '' }, { item: 'Bag of Holding (type I)', market: 2500, how: 'found', effects: '', note: '' }, { item: 'Crowbar', market: 2, how: 'bought', effects: '', note: '' }, { item: 'Chain shirt', market: 100, how: 'bought', effects: 'AC armor +4; maxdex =4; acp =-2; asf =20', note: '', off: true }, { item: 'Horse (light)', market: 75, how: 'bought', effects: '', note: '' }];
      window.OLD = JSON.stringify(old.gear); C = fromSaved(old); KT.open = false; PREFS.plain = false; tab = 'gear'; render(); });
    ok(at + 'an older save keeps its gear as it was', await page.evaluate(() => JSON.stringify(C.gear) === OLD), await page.evaluate(() => C.gear));
    const groups = () => page.evaluate(() => Object.fromEntries([...document.querySelectorAll('.invhead')].map(h => [h.firstChild.textContent, [...h.nextElementSibling.querySelectorAll('.invname b')].map(b => b.textContent)])));
    const G = await groups();
    ok(at + 'sorted into groups', JSON.stringify(G) === JSON.stringify({ 'Worn and held': ['Javelin', 'Cloak of Resistance +2'], 'Not worn': ['Chain shirt'], 'Magic items': ['Bag of Holding (type I)'], Consumables: ['Potion of Cure Light Wounds', 'Trail rations'], 'Mundane gear': ['Crowbar'], 'Mounts, vehicles and what they carry': ['Horse (light)'] }), G);
    ok(at + 'closed at first, no editing menu', !(await page.$('.invedit'))); await shot('list');
    const row = n => page.evaluate(n => { const g = C.gear.find(g => gearName(g) === n); return g ? { i: C.gear.indexOf(g), q: gearQty(g), item: g.item, market: g.market, wt: gearWeight(g), fx: g.effects, off: !!g.off, total: carriedWeight() } : null; }, n);
    const J = await row('Javelin');
    await press(`.invrow [data-gl=more][data-i="${J.i}"]`); const J2 = await row('Javelin');
    ok(at + 'plus: one more, price and weight follow', J2.q === 6 && J2.item === 'Javelin ×6' && J2.market === 6 && J2.wt === J.wt / 5 * 6 && Math.abs(J2.total - J.total - J.wt / 5) < 1e-9, [J, J2]);
    await press(`.invrow [data-gl=less][data-i="${J.i}"]`); ok(at + 'minus: one less', (await row('Javelin')).q === 5);
    const wt = await page.evaluate(i => document.querySelector(`.invrow [data-gl=more][data-i="${i}"]`).closest('.invrow').querySelector('.invwt').textContent, J.i); ok(at + 'the weight is on the line', wt === '10 lb.', wt);
    // editing menu
    const P = await row('Potion of Cure Light Wounds'); await press(`[data-gl=open][data-i="${P.i}"]`);
    ok(at + 'a click opens one editing menu', await page.evaluate(() => document.querySelectorAll('.invedit').length === 1 && document.querySelector('.invedit [list]').value === 'Potion of Cure Light Wounds')); await shot('edit');
    await page.fill('[data-glq]', '12'); await page.locator('[data-glq]').press('Enter'); await page.evaluate(() => document.activeElement.blur());
    let p2 = await row('Potion of Cure Light Wounds'); ok(at + 'typed quantity', p2.q === 12 && p2.market === 600, p2);
    const R0 = await row('Crowbar'); await press(`[data-gl=open][data-i="${R0.i}"]`); ok(at + 'another line closes the first', await page.evaluate(() => document.querySelectorAll('.invedit').length === 1 && document.querySelector('.invedit [list]').value === 'Crowbar'));
    // renaming keeps the amount and prices all of them
    await page.evaluate(i => { setGearQty(C.gear[i], 3); render(); }, R0.i); await page.evaluate(() => { const e = document.querySelector('.invedit [list]'); e.value = 'Cloak of Resistance +1'; e.dispatchEvent(new Event('change', { bubbles: true })); });
    const N = await row('Cloak of Resistance +1'); ok(at + 'another item: amount kept, price for all, effect filled', N && N.q === 3 && N.market === 3000 && N.fx === 'saves resistance +1', N);
    // taking off
    const K = await row('Cloak of Resistance +2'), will = () => page.evaluate(() => R.save.will.total); await page.evaluate(i => { C.gear.splice(i, 1); render(); }, N.i); const w0 = await will();
    await page.evaluate(() => { GL.open = C.gear.find(g => g.item === 'Cloak of Resistance +2'); render(); }); await press('.invchecks [data-p$=".off"]');
    ok(at + 'not worn: its bonus stops, it moves to Not worn', (await will()) === w0 - 2 && (await groups())['Not worn'].includes('Cloak of Resistance +2'), [w0, await will()]);
    // removing and undo
    const B = await row('Bag of Holding (type I)'), before = await page.evaluate(() => JSON.stringify(C.gear)); await press(`.invrow [data-gl=less][data-i="${B.i}"]`);
    ok(at + 'minus at one takes it away', !(await row('Bag of Holding (type I)'))); await press('[data-gl=back]'); ok(at + 'Undo brings it back in place', (await page.evaluate(() => JSON.stringify(C.gear))) === before);
    // a new item
    await press('[data-act=addGear]'); ok(at + 'Add item opens an empty line with the cursor in it', await page.evaluate(() => document.activeElement.matches('.inv.open [data-p^="gear."][data-p$=".item"]') && document.activeElement.value === ''));
    await page.keyboard.type('Longsword'); await page.evaluate(() => { const e = document.activeElement; e.dispatchEvent(new Event('change', { bubbles: true })); });
    ok(at + 'named: priced and sorted', (await row('Longsword')).market === 15 && (await groups())['Worn and held'].includes('Longsword'));
    ok(at + 'search and reminders find a closed row', await page.evaluate(() => { GL.open = null; C.gear.push({ item: 'Headband of Vast Intelligence +2', market: 4000, how: 'bought', effects: 'Int enhancement +2', note: '' }); render(); return !!gearReveal('[data-hskill="0"]') && GL.open.item.startsWith('Headband'); }));
    // tiers and charges in a row with an amount
    ok(at + 'tier: price for all, the amount stays', await page.evaluate(() => { const g = { item: '', market: 0, how: 'bought', effects: '', note: '' }; C.gear.push(g); renameGear(g, 'Pearl of Power ×3'); const first = [gearQty(g), g.market]; showGear(g); render(); const s = document.querySelector('[data-gtier]'); s.value = [...s.options][1].value; s.dispatchEvent(new Event('change', { bubbles: true })); return first.join() === '3,3000' && gearQty(g) === 3 && g.market === 12000 && gearGroup(g) === 'magic'; }));
    ok(at + 'a wand shows its charges', await page.evaluate(() => { const g = { item: 'Wand of Cure Light Wounds (CL 1) [50 charges]', market: 750, how: 'bought', effects: '', note: '', charges: 12, made: { mode: 'wand', cls: 'Cleric', spell: 'Cure Light Wounds', cl: 1, full: 0 } }; C.gear.push(g); showGear(g); render(); return /12 of 50 charges/.test(document.querySelector('.inv.open .invname').textContent) && document.querySelector('.inv.open [data-charges]').value === '12'; }));
    // everything on the tab stays under the finger
    const still = async (name, sel) => { await page.waitForSelector(sel); await page.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), sel); const top = () => page.evaluate(s => document.querySelector(s)?.getBoundingClientRect().top, sel), a = await top(); await page.locator(sel).first()[phone ? 'tap' : 'click'](); const b = await top(); ok(`${at}${name} stays put`, Math.abs(a - b) < 2, [a, b]); };
    for (const m of ['armor', 'wand', 'weapon', 'potion', 'shield', 'scroll', 'weapon']) await still('item maker, ' + m, `[data-act=mkMode][data-mode="${m}"]`);
    ok(at + 'the item maker leaves Build and Play alone', await page.evaluate(() => (PREFS.mode || 'build') === 'build' && document.querySelector('#modeSw .on').textContent === 'Build'));
    await still('price band', '[data-act=mkBand][data-b="+3"]'); await still('Add attack', '[data-act=addAttack]'); await still('Add bonus', '[data-act=addBonus]'); await still('opening a line', '[data-gl=open]'); await still('plus', '.invrow [data-gl=more]');
    await page.evaluate(() => { MK.base = 'Longsword'; render(); }); await still('enhancement', '[data-mk=enh]'); await still('Add to gear', '[data-act=mkAdd]');
    ok(at + 'nothing wider than the screen', await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), await page.evaluate(() => document.documentElement.scrollWidth));
    if (!phone) { await page.locator('#modeSw [data-playmode=play]').click(); ok('Play still opens', await page.evaluate(() => PREFS.mode === 'play' && !!document.querySelector('.play'))); }
    ok(at + 'no page errors', !errors.length, errors); await page.close();
  }
  await browser.close(); console.log(`${pass} passed, ${bad.length} failed`); process.exit(bad.length ? 1 : 0);
})();
