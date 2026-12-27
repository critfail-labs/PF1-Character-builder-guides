// Groups of homebrew items (headless Chrome via Playwright). Usage: node homebrew-groups.js "<page.html>" [screenshot dir]
// Every built-in item has a group; packs without groups; the owned list; folds, filter and search; the Gear tab's card; old saves; phone width.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const errors = [], out = [], ok = (name, cond, more = '') => out.push([cond ? 'ok  ' : 'FAIL', name, more]);
  const open = async opts => { const page = await browser.newPage(opts); page.setDefaultTimeout(5000); page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
    await page.evaluate(() => { localStorage.removeItem(HB_LS); PREFS.hbAs = ''; hbRefresh(); C = blankFor('Fighter'); C.name = 'Aristo'; C.level = 8; C.gambit = true; ensureLevels(); hbSync(); tab = 'homebrew'; render(); }); return page; };
  let page = await open({ viewport: { width: 1400, height: 1000 } }); const ev = (f, a) => page.evaluate(f, a);
  const G = n => `.hbgroup[data-g="${n}"]`, shown = () => page.locator('.hbgroup .hbrow:visible').count();

  ok('every built-in item names a group of the list', await ev(() => HBP.entries.filter(hbCarried).every(e => HB_GROUPS.some(g => g.key === e.group))));
  ok('every built-in item has a summary', await ev(() => HBP.entries.filter(hbCarried).every(e => e.summary)));
  ok('all 35 items shown, each once', await shown() === 35 && await ev(() => new Set([...document.querySelectorAll('.hbgroup [data-hb]')].map(x => x.dataset.hb)).size) === 35);
  // picking keeps the place and the focus
  await page.locator('[data-hb="gambit-medical-kit"]').scrollIntoViewIfNeeded(); await page.evaluate(() => scrollBy(0, 200));
  const at = () => ev(() => Math.round(document.querySelector('[data-hb="gambit-medical-kit"]').getBoundingClientRect().top)), y = await at();
  await page.click('[data-hb="gambit-medical-kit"]'); ok('the row stays where it was', Math.abs(await at() - y) <= 1, `${y} -> ${await at()}`);
  ok('and keeps the focus', await ev(() => document.activeElement.dataset.hb) === 'gambit-medical-kit');
  await page.keyboard.press('Space'); ok('space takes it off again', !await ev(() => hbPicked().length)); await page.keyboard.press('Space');
  await page.click('[data-hb="gambit-aromatic-pocket-infuser"]');
  const own = () => page.locator('.hbownlist .chip').allTextContents();
  ok('owned list by group, with prices', (await own()).length === 2 && /Infuser 6,000 gp/.test((await own())[0]) && /Medical kit 500 gp/.test((await own())[1]), (await own()).join('|'));
  ok('says what the gold leaves out', /Not taken from your gold: Medical kit\./.test(await page.textContent('.hbitems')));
  await page.click('.hbownlist [data-id="gambit-aromatic-pocket-infuser"].btn'); ok('× takes it off, out of the gear too', (await own()).length === 1 && !await ev(() => C.gear.length));
  // folds, filter, search
  await page.click(G('bomb') + '>summary'); ok('a group closes', await shown() === 28); await page.click('[data-hb="gambit-derringer"]'); ok('and stays closed after a pick', await shown() === 28);
  await page.fill('#hbq', 'grenade'); ok('the search opens it', await page.locator(G('bomb') + ' .hbrow:visible').count() >= 3); ok('and hides groups without a hit', !await page.locator(G('tool')).isVisible());
  await page.fill('#hbq', 'zzz'); ok('nothing found: no empty card', !await page.locator('.hbitems').isVisible());
  await page.fill('#hbq', ''); ok('closed again after the search', await shown() === 28);
  await page.click('[data-t="g:bomb"]'); ok('filter: one group, open', await shown() === 7); await page.click('[data-t=""]');
  await page.click('.hbsetup>summary'); ok('folder and packs open', await page.isVisible('[data-act="hbFolder"]')); await page.click('[data-hb="gambit-opium"]'); ok('and stay open', await page.isVisible('[data-act="hbFolder"]'));
  // the Gear tab's card
  await ev(() => { hbToggle('light-cult-hammer', true); tab = 'gear'; render(); });
  ok('Gear tab: same groups', (await page.locator('.hbcard h3').allTextContents()).join() === 'Weapons,Healing and drugs', (await page.locator('.hbcard h3').allTextContents()).join());
  await page.selectOption('[data-p="homebrew.light-cult-hammer.pick.cannon"]', { index: 1 }); ok('choices work there', await ev(() => !!C.homebrew['light-cult-hammer'].pick.cannon));
  await page.click('.hbcard [data-act="hbDrop"][data-id="light-cult-hammer"]'); ok('× there: gone, choice kept for later', await ev(() => { const s = C.homebrew['light-cult-hammer']; return !s.on && !!s.pick.cannon && !R.attacks.some(a => a.a.homebrew === 'light-cult-hammer'); }));
  // packs made before groups, and packs with groups of their own
  const r = await ev(() => { const item = (id, more) => Object.assign({ id, type: 'item', n: id, text: 't', features: [{ lvl: 1, n: id, text: 't' }] }, more);
    hbTakePack({ schema: 'pf1-homebrew/1', id: 'old', pack: 'Old pack', entries: [item('Old Blade', { attacks: { a: { n: 'Old Blade', dice: '1d6' } } }), item('Old Coin'), { id: 'cape', type: 'gear', n: 'Old Cape', slot: 'shoulders', price: 10 }, { id: 'pin', type: 'gear', n: 'Smoke Pin', slot: 'swift belt', price: 20 },
      item('Tome', { group: 'Books <b>' }), item('Big Bomb', { group: 'grenades, bombs and traps' }), { id: 'b', type: 'boon', n: 'Boon of Grit', effects: 'fort +1' }] }, 'old.json');
    const g = Object.fromEntries(HBP.entries.filter(e => e.pack.id === 'old' && hbCarried(e)).map(e => [e.n, hbGroup(e).n])); C.gear.push({ item: 'Smoke Pin ×2', market: 40, how: 'bought', effects: '' }); render();
    return { g, heads: [...document.querySelectorAll('.hbgroup')].map(d => d.dataset.g), bad: !!document.querySelector('.hbgroup summary b'), pin: hbIsOn(HBP.byId.get('pin')), boon: !!document.querySelector('.hbsec:not(.hbgroup) [data-hb="b"]'), probs: HBP.problems.length }; });
  ok('groups worked out', JSON.stringify(r.g) === JSON.stringify({ 'Old Blade': 'Weapons', 'Old Coin': 'Other items', 'Old Cape': 'Worn items', 'Smoke Pin': 'Pocket and belt tools', Tome: 'Books <b>', 'Big Bomb': 'Grenades, bombs and traps' }), JSON.stringify(r.g));
  ok('own group before "Other items", shown as text', r.heads.slice(-2).join() === 'own-books-b,other' && !r.bad, r.heads.join()); ok('two of a thing count as owned', r.pin); ok('boons keep their own card, no pack problems', r.boon && !r.probs);
  await ev(() => { hbTakePack({ schema: 'pf1-homebrew/1', id: 'one', pack: 'One', types: { gear: { one: true } }, entries: [] }, 'one.json'); });
  ok('a pack can still make gear pick-one', await page.locator('[data-hbnone="gear"]').count() === 1 && await page.locator('input[type=radio][data-hb="pin"]').count() === 1);
  // the pack maker
  const made = await ev(() => { HBM = null; localStorage.removeItem(HBM_LS); hbmLoad().open = true; hbmLoad().cur = Object.assign(HBM_BLANK(), { type: 'gear', n: 'Pin', group: 'Tools and devices' }); render(); const box = !!document.querySelector('[data-hbm="group"]'); hbmAdd(); const e = HBM.entries[0], f = hbmForm({ type: 'item', n: 'x', group: 'bomb' }).group;
    HBM.edit = 0; HBM.cur = Object.assign(hbmForm(e), { group: '' }); hbmAdd(); const gone = !('group' in HBM.entries[0]); HBM = null; localStorage.removeItem(HBM_LS); return { box, g: hbGroup(e).key, f, gone }; });
  ok('pack maker: group box, kept, readable, can be emptied', made.box && made.g === 'tool' && made.f === 'Grenades, bombs and traps' && made.gone, JSON.stringify(made));
  // a save from before: picks as they were
  const old = await ev(() => { localStorage.removeItem(HB_LS); hbRefresh(); const j = JSON.parse(exportText()); (j.character || j).homebrew = { 'shotgun-hammer': { on: true, enh: '2' }, 'gambit-heroin': { on: true } }; (j.character || j).gear = [{ item: 'Aromatic Pocket Infuser', market: 6000, how: 'bought', effects: '', holds: 'Haste' }];
    C = fromSaved(j); C.gambit = true; tab = 'homebrew'; render(); return { own: [...document.querySelectorAll('.hbownlist .chip a')].map(a => a.textContent).join(), enh: hbState(HB.find(i => i.id === 'shotgun-hammer')).enh, holds: C.gear[0].holds }; });
  ok('an older save', old.own === 'Shotgun Hammer,Aromatic Pocket Infuser,Heroin' && old.enh === '2' && old.holds === 'Haste', JSON.stringify(old));
  await ev(() => { clearTab('homebrew'); render(); }); ok('Clear this tab', !await page.locator('.hbownlist').count());
  if (process.argv[3]) await page.screenshot({ path: path.join(process.argv[3], 'homebrew-groups-pc.png') });

  page = await open({ viewport: { width: 400, height: 850 }, isMobile: true, hasTouch: true });
  ok('phone: groups start closed', await shown() === 0 && await page.locator('.hbgroup').count() === 7);
  await page.tap(G('worn') + '>summary'); ok('a tap opens one', await shown() === 6); await page.tap('[data-hb="gambit-bomber-gloves"]'); ok('open after a pick', await shown() === 6 && (await own()).length === 1);
  const wide = () => ev(() => document.documentElement.scrollWidth <= innerWidth); const w1 = await wide(); await ev(() => { hbToggle('light-cult-hammer', true); tab = 'gear'; render(); }); ok('nothing wider than the phone', w1 && await wide());
  ok('× is large enough for a finger', await ev(() => [...document.querySelectorAll('.hbcard .hbhead .btn.x')].every(b => b.offsetWidth >= 36 && b.offsetHeight >= 36)));
  if (process.argv[3]) await page.screenshot({ path: path.join(process.argv[3], 'homebrew-groups-phone.png') });
  for (const [s, n, m] of out) console.log(s, n, m ? '(' + m + ')' : '');
  console.log('errors', errors.length, errors.slice(0, 5));
  await browser.close(); process.exit(out.some(r => r[0] === 'FAIL') || errors.length ? 1 : 0);
})();
