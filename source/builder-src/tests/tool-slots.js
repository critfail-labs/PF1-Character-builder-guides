// Caster tool and belt tool slots of the Gambit (headless Chrome via Playwright). Usage: node tool-slots.js "<page.html>" [screenshot dir]
// One of each, two belt slots with a special belt, only the caster tool in the slot works, saving, sharing, sheet, Roll20, Foundry, phone width.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1200, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const res = await page.evaluate(() => {
    const out = [], ok = (name, cond, more = '') => out.push([cond ? 'ok  ' : 'FAIL', name, more]), go = t => { tab = t; render(); }, card = () => document.querySelector('.toolslots');
    const put = (p, v) => { const el = document.querySelector(`[data-p="toolSlots.${p}"]`); el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); };
    const powers = () => hbAbilityRows(R).filter(r => r.e.type === 'item').map(r => r.type), only = n => powers().length && powers().every(t => t === n), own = (id, on = true) => { hbToggle(id, on); go('gear'); };
    const issue = () => openItems(R).find(o => o.id === 'beltslot'), INF = 'Aromatic Pocket Infuser', DARTS = 'pocket darts';
    localStorage.removeItem(HB_LS); PREFS.hbAs = ''; hbRefresh();
    C = blankFor('Druid'); C.name = 'Aristo'; C.level = 8; ensureLevels(); go('gear'); ok('without the Gambit rules: no tool slots', !document.querySelector('[data-slot=caster]'));
    C.gambit = true; go('gear'); document.querySelector('[data-slot=caster]').click(); /* its controls are in that slot's box from now on */ ok('Gambit: two empty slots', !!card() && /empty/.test(card().innerText) && !toolSlotLine() && !issue());
    own('rendering-diagnosis'); own('puppet-hands'); ok('a second caster tool is carried, the first stays in the slot', only('Rendering Diagnosis') && C.toolSlots.caster === 'rendering-diagnosis' && /its powers wait/.test(document.querySelector('.hbcard').innerText));
    const before = R.abil.Str.total;
    ok('spells of the tool in the slot', !!archSpellRows('Druid').find(r => /Rendering/.test(r.arch)));
    put('caster', 'puppet-hands'); ok('swapped in the drop-down: powers and spells follow', only('Puppet hands') && !archSpellRows('Druid').some(r => /Rendering/.test(r.arch)) && R.abil.Str.total === before);
    const r20 = r20Expect().rows.filter(r => r.sec === 'abilities').map(r => r.n); ok('Roll20 lists only what works', r20.includes('Corpse puppetry') && !r20.includes('Bloody Stream'));
    const fv = Object.fromEntries(foundryActorDoc(R).items.map(i => [i.name, i.system.equipped])); ok('Foundry: both owned, one equipped', fv['Puppet hands'] === true && fv['Rendering Diagnosis'] === false);
    ok('sheet line', /Caster tool: Puppet hands \(carried: Rendering Diagnosis\)/.test(sheetHtml(R)));
    const c2 = fromSaved(JSON.parse(exportText())); ok('save keeps it', c2.toolSlots && c2.toolSlots.caster === 'puppet-hands', JSON.stringify(c2.toolSlots));
    { const box = () => document.querySelector('[data-p="homebrew.puppet-hands.price"]'), price = v => { const el = box(); el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); };
      const left = R.wealth.left, shown = () => document.querySelector('.hbcard').innerText; ok('price 0 to start with, open to change', box() && box().value === '' && box().placeholder === '0' && /0 gp/.test(shown()) && !R.wealth.paid && !openItems(R).some(o => /^(Puppet|Rendering).*Price/.test(o.title)));
      price('4500'); ok('another price comes off the gold and stands on the sheet', R.wealth.left === left - 4500 && R.wealth.paid === 4500 && /4,500 gp/.test(shown()) && /Puppet hands<\/td><td class="n">4,500/.test(sheetHtml(R)), R.wealth.left);
      const keep = C; C = fromSaved(JSON.parse(exportText())); R = calc(); ok('... and stays in the save', R.wealth.left === left - 4500 && hbCost(HBP.byId.get('puppet-hands')) === 4500);
      C = fromSaved(shareWhole(shareSlim(JSON.parse(exportText()))).j); R = calc(); ok('... and in a shared code', R.wealth.left === left - 4500); C = keep; go('gear');
      own('puppet-hands', false); ok('not paid when it is not owned', R.wealth.left === left); own('puppet-hands'); price('-5'); ok('never below 0', R.wealth.left === left); price('0'); ok('0 again', R.wealth.left === left); price('300'); price(''); ok('emptied: the usual price', R.wealth.left === left && hbCost(HBP.byId.get('puppet-hands')) === 0); }
    own('puppet-hands', false); ok('tool sold: the other takes the slot', only('Rendering Diagnosis')); own('puppet-hands');
    own('light-cult-hammer'); ok('a carried hammer has no attack', !R.attacks.some(a => a.a.homebrew === 'light-cult-hammer')); put('caster', 'light-cult-hammer'); ok('in the slot it has', R.attacks.some(a => a.a.homebrew === 'light-cult-hammer') && !powers().length); own('light-cult-hammer', false);
    own('gambit-aromatic-pocket-infuser'); ok('a belt tool takes the belt slot by itself', beltHeld().join() === INF && !issue());
    C.gear.push({ item: 'Belt of Giant Strength +2', market: 4000, how: 'bought', effects: 'Str enhancement +2', note: '' }); go('gear'); ok('a magic belt is worn besides', beltHeld().join() === INF && !issue());
    own('gambit-pocket-darts'); ok('two belt tools, one slot: says so', !!issue() && /No slot for pocket darts/i.test(card().innerText), beltSpare().join());
    const uses = () => resourcesOf(R).find(r => r.item === INF).note; put('belt1', beltSpare()[0]); ok('the other one put in: the infuser waits', beltSpare().join() === INF && /not in the belt tool slot/.test(uses()), uses());
    own('gambit-combat-pouch'); ok('combat pouch: two tools', document.querySelectorAll('[data-p^="toolSlots.belt"]').length === 2 && beltHeld().filter(Boolean).length === 2 && !issue() && !/not in the belt/.test(uses()), beltHeld().join());
    own('gambit-combat-pouch', false); own('gambit-chemist-belt'); own('gambit-pocket-darts', false); ok('chemist belt: alchemical items, no room for a tool', document.querySelectorAll('[data-p^="toolSlots.belt"]').length === 2 && beltHeld().join() === ',' && !!issue() && /alchemical items/.test(card().innerText), beltHeld().join());
    put('belt1', "Alchemist's Fire"); put('belt2', 'Acid'); ok('two alchemical items', beltHeld().join() === "Alchemist's Fire,Acid" && /Belt tools: Alchemist's Fire, Acid/.test(toolSlotLine()));
    own('gambit-chemist-belt', false); own('gambit-specialty-belt'); put('of', 'bombs <b>x</b>'); ok('specialty belt: the player says for what, shown as text', !card().querySelector('b b, .small b') && beltNow().slots === 2 && toolSlots().of === 'bombs <b>x</b>');
    clearTab('gear'); go('gear'); ok('Clear this tab empties the slots', !beltHeld().includes("Alchemist's Fire"));
    const bad = []; for (const [k] of TABS_NOW()) { try { go(k); } catch (e) { bad.push(k + ': ' + e.message); } } ok('all tabs render', !bad.length, bad.join('; ')); go('gear'); return out;
  });
  await page.setViewportSize({ width: 390, height: 800 }); res.push([await page.evaluate(() => document.documentElement.scrollWidth <= 392) ? 'ok  ' : 'FAIL', 'fits a phone', '']);
  { const b = page.locator('[data-p="homebrew.rendering-diagnosis.price"]'); await b.fill('1200'); await b.press('Enter'); await b.blur(); res.push([await page.evaluate(() => R.wealth.paid >= 1200 && document.documentElement.scrollWidth <= 392) ? 'ok  ' : 'FAIL', 'price typed at phone width', '']);
    if (process.argv[3]) { await page.locator('.hbcard').scrollIntoViewIfNeeded(); await b.scrollIntoViewIfNeeded(); await page.screenshot({ path: process.argv[3] + '/price-phone.png' }); } }
  if (process.argv[3]) await page.locator('.toolslots').screenshot({ path: process.argv[3] + '/tool-slots-phone.png' });
  for (const r of res) console.log(...r); console.log('errors', errors.length, errors.slice(0, 5)); await browser.close();
  process.exit(errors.length || res.some(r => r[0] === 'FAIL') ? 1 : 0);
})();
