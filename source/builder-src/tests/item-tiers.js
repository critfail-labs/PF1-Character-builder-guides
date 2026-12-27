// Items sold in tiers (00-item-tiers.js, 68-item-tiers-view.js) and charges of wands (36-gear-charges.js, 67-item-maker.js):
// every tier has a name and a price that lead back to it, the drop-down changes name, price, effect and description, rows of
// older characters keep what they had, and a wand's price follows the charges it was bought with.
// Usage: node item-tiers.js "<page.html>" [folder for screenshots]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const res = await page.evaluate(() => {
    const out = [], ok = (name, cond, more = '') => out.push([cond ? 'ok  ' : 'FAIL', name, more]), is = (name, got, want) => ok(name, JSON.stringify(got) === JSON.stringify(want), `got ${JSON.stringify(got)}, want ${JSON.stringify(want)}`);
    hideStartBar(); setSheet(false); PREFS.mode = 'build'; C = blankFor('Wizard'); C.level = 12; ensureLevels(); tab = 'gear'; render();
    const view = sel => document.querySelector('#view ' + sel) || gearReveal(sel) /* opens the row's editing menu */, change = (sel, v) => { const el = view(sel); if (!el) throw new Error('no ' + sel); el.value = v; el.dispatchEvent(new Event('change', { bubbles: true })); };
    const rows = (...g) => { C.gear = g.map(x => Object.assign({ how: 'bought', effects: '', note: '', market: '' }, typeof x === 'string' ? { item: x } : x)); render(); }, g = (i = 0) => C.gear[i];
    const pick = (label, i = 0) => { const s = view(`[data-gtier="${i}"]`), o = [...s.options].find(o => o.textContent.toLowerCase().startsWith(label.toLowerCase() + ' ·')); if (!o) throw new Error(`no tier ${label} in ${[...s.options].map(o => o.textContent)}`); change(`[data-gtier="${i}"]`, o.value); };
    const options = (i = 0) => { const s = view(`[data-gtier="${i}"]`); return s && [...s.options].map(o => o.textContent); }, info = (i = 0) => view(`[data-p="gear.${i}.item"]`).closest('.invedit').textContent;
    const type = (v, i = 0) => change(`[data-p="gear.${i}.item"]`, v);

    // ----- every tier of every item -----
    const seen = new Set(), wrong = [], silent = []; let families = 0, tiers = 0;
    for (const x of [...D.items, ...D.equipment]) { const l = tiersOf(x); if (!l || seen.has(l[0].n)) continue; seen.add(l[0].n); families++;
      l.forEach((t, k) => { tiers++; const r = findItem(t.n); if (!r || r.n !== t.n || r.gp !== t.gp || !(t.gp >= 0) || tiersOf(r)[k].n !== t.n || (k && t.gp < l[k - 1].gp)) wrong.push(t.n); else if (sharedText(x, l) && !/^gear-|^weapons-firearm/.test(x.g) && !noteOf(r, t)) silent.push(t.n); }); }
    ok('there are hundreds of items with tiers', families > 380 && tiers > 1200, `${families} items, ${tiers} tiers`); is('every tier leads back to itself with its own price, cheapest first', wrong, []); is('every tier of a magic item says what it does', silent, []);
    const rods = D.items.filter(x => /^Rod of Metamagic,/.test(x.n)); ok('every metamagic rod has three tiers or its own price', rods.length > 20 && rods.every(x => (tiersOf(x) || []).length === 3 || x.gp > 0), rods.filter(x => !tiersOf(x)).map(x => x.n).join('; '));
    is('no tiers for a special material or a weapon ability', [...D.items].filter(x => (x.g === 'special-materials' || /^\+\d/.test(String(x.price || ''))) && !x.grade && x.gp == null && tiersOf(x)).map(x => x.n), []);

    // ----- a metamagic rod and a pearl, by the drop-down -----
    rows(''); type('Rod of Metamagic, Extend'); is('picked from the list: the lesser rod', [g().item, g().market], ['Rod of Metamagic, Extend (lesser)', 3000]); is('three tiers with prices', options(), ['Lesser · 3,000 gp', 'Normal · 11,000 gp', 'Greater · 24,500 gp']); ok('up to 3rd level', /spells of up to 3rd level/.test(info()), info());
    pick('greater'); is('greater: name and price', [g().item, g().market], ['Rod of Metamagic, Extend (greater)', 24500]); ok('up to 9th level', /spells of up to 9th level/.test(info())); is('the wealth follows', R.wealth.spent, 24500);
    showRule(itemHtml(g().item)); const panel = () => document.getElementById('rule').textContent; ok('the panel says the tier', /Greater: 24,500 gp\./.test(panel()) && /9th level/.test(panel()), panel().slice(0, 300)); pick('normal'); ok('an open panel follows the drop-down', /Normal: 11,000 gp\./.test(panel()) && /6th level/.test(panel()), panel().slice(0, 300)); showRule('');
    type('Pearl of Power'); is('pearl: 1st level first', [g().item, g().market], ['Pearl of Power (1st)', 1000]); is('nine levels and two spells', options().length, 10); pick('4th'); is('4th-level pearl', [g().item, g().market], ['Pearl of Power (4th)', 16000]); ok('what it does', /recalls one 4th-level spell/.test(info()), info());
    // ----- effects, amounts, names -----
    rows({ item: 'Cloak of Resistance +1', market: 1000, effects: 'saves resistance +1' }); pick('+3'); is('the effect follows', [g().item, g().market, g().effects], ['Cloak of Resistance +3', 9000, 'saves resistance +3']); is('and counts', R.E.filter(e => /Cloak of Resistance/.test(e.src)).map(e => e.v)[0], 3);
    g().effects = 'saves resistance +3; init +1'; pick('+5'); is('an effect typed by hand stays', [g().market, g().effects], [25000, 'saves resistance +3; init +1']);
    rows({ item: 'Pearl of Power (1st) ×3', market: 3000 }); pick('2nd'); is('the amount stays', [g().item, g().market], ['Pearl of Power (2nd) ×3', 12000]);
    rows({ item: 'Belt of Physical Might +2 (Str, Con)', market: 10000, effects: 'Str enhancement +2; Con enhancement +2' }); pick('+4'); is('the two abilities stay', [g().item, g().market, g().effects], ['Belt of Physical Might +4 (Str, Con)', 40000, 'Str enhancement +4; Con enhancement +4']);
    rows({ item: 'Bracers of Archery (Lesser)', market: 5000, effects: gearEffectGuess('Bracers of Archery (Lesser)', '') }); pick('greater'); is('tiers with an entry each', [g().item, g().market, /damage/.test(g().effects)], ['Bracers of Archery (Greater)', 25000, true]);
    rows({ item: 'Bag of Holding (Type I)', market: 2500 }); pick('Type IV'); is('bag of holding', [g().item, g().market], ['Bag of Holding (Type IV)', 10000]); is('all its sizes', options().length, 7);
    rows('', 'Rope'); type('Ring of Energy Resistance'); pick('major'); ok('a tier with a choice of its own keeps it', g().market === 28000 && !!view('[data-p="gear.0.item"]').closest('.invedit').querySelector('select:not([data-gtier])'), g().item);
    // ----- rows of older characters: nothing changes until the player chooses -----
    const old = [{ item: 'Rod of Metamagic, Extend', market: 11000 }, { item: 'Pearl of Power', market: 1234 }, { item: 'Backpack (common)', market: 2 }, { item: 'Lesser rod of extend metamagic', market: 3000 }], before = JSON.stringify(old.map(x => [x.item, x.market]));
    rows(...old); is('old rows open unchanged', JSON.stringify(C.gear.map(x => [x.item, x.market])), before); is('the price tells the tier', view('[data-gtier="0"]').selectedOptions[0].textContent, 'Normal · 11,000 gp'); is('no telling: choose', view('[data-gtier="1"]').selectedOptions[0].textContent, 'choose');
    pick('3rd', 1); is('and choosing works', [g(1).item, g(1).market], ['Pearl of Power (3rd)', 9000]); const saved = JSON.stringify(C.gear); C = fromSaved(JSON.parse(JSON.stringify(C))); is('saved and opened again', JSON.stringify(C.gear), saved);

    // ----- wands: charges bought and charges left -----
    rows(); const mk = (k, v) => change(`[data-mk="${k}"]`, v), press = sel => view(sel).click(), total = () => mkQuote().total;
    press('[data-mode="wand"]'); mk('cls', 'Cleric'); mk('spell', 'Cure Light Wounds'); is('a new wand has 50 charges', [view('[data-mk="charges"]').value, total()], ['50', 750]);
    mk('charges', 20); is('20 charges cost 20 of 50', total(), 300); ok('the name says it', /\[20 charges\]/.test(mkQuote().name), mkQuote().name); mk('charges', 99); is('never more than 50', total(), 750); mk('charges', 1); is('one charge', [total(), /\[1 charge\]/.test(mkQuote().name)], [15, true]); mk('charges', 20);
    press('[data-act="mkAdd"]'); is('on the gear list', [g().item, g().market, g().made.charges, R.wealth.spent], ['Wand of Cure Light Wounds (CL 1) [20 charges]', 300, 20, 300]); is('the next one starts at 50', view('[data-mk="charges"]').value, '50'); is('20 left', view('[data-charges="0"]').value, '20');
    change('[data-charges="0"]', 5); is('used down to 5: the price paid stays, it sells for less', [g().charges, g().market, gearPaid(g()), gearSell(g())], [5, 300, 300, 37]); setSheet(true); ok('the sheet says it', /5 of 50 charges left/.test(document.getElementById('sheet').textContent)); setSheet(false);
    ok('Roll20 gets it', Object.values(r20OfficialAttrs(R)).some(v => /5 of 50 charges left/.test(v)));
    press('[data-act="mkEdit"]'); is('open in the maker: its own charges', view('[data-mk="charges"]').value, '20'); press('[data-act="mkAdd"]'); is('nothing changed: 5 left', [C.gear.length, g().charges], [1, 5]); press('[data-act="mkEdit"]'); mk('charges', 40); press('[data-act="mkAdd"]'); is('40 bought: price and charges follow', [g().market, chargesLeft(g()), /\[40 charges\]/.test(g().item)], [600, 40, true]);
    mk('spell', 'Restoration'); mk('charges', 50); const full = mkQuote(); mk('charges', 10); is('a costly component counts for each charge', [full.mat, mkQuote().mat, mkQuote().total], [materialGp(spellNamed('Restoration')) * 50, materialGp(spellNamed('Restoration')) * 10, full.total / 5]);
    press('[data-mode="scroll"]'); ok('no charges on a scroll', !view('[data-mk="charges"]') && !/charge/.test(mkQuote().name || '')); press('[data-act="mkAdd"]'); ok('nor in its recipe', !('charges' in (C.gear[1].made || {})), C.gear[1].made);
    rows({ item: 'Wand of Magic Missile (CL 1) [50 charges]', market: 750, made: { mode: 'wand', cls: 'Wizard', spell: 'Magic Missile', cl: 1, full: 0 } }, { item: 'Wand of mage armor (50 charges)', market: 750 }, { item: 'Staff of Fire', market: 18950 }); is('older wands and staves', [0, 1, 2].map(i => view(`[data-charges="${i}"]`).value), ['50', '50', '10']); press('[data-act="mkEdit"]'); is('an older wand in the maker', [mkQuote().name, mkQuote().total], ['Wand of Magic Missile (CL 1) [50 charges]', 750]);
    return out;
  });
  if (process.argv[3]) {
    await page.evaluate(() => { MK.editing = null; C.gear = [['Rod of Metamagic, Extend (greater)', 24500], ['Pearl of Power (3rd)', 9000], ['Cloak of Resistance +3', 9000, 'saves resistance +3'], ['Wand of Cure Light Wounds (CL 1) [20 charges]', 300]].map(([item, market, effects]) => ({ item, market, how: 'bought', effects: effects || '', note: '' })); render(); }); await page.screenshot({ path: path.join(process.argv[3], 'item-tiers.png') });
    await page.evaluate(() => { MK.mode = 'wand'; MK.cls = 'Cleric'; MK.spell = 'Cure Light Wounds'; MK.charges = 20; render(); }); await page.locator('#mkCard').screenshot({ path: path.join(process.argv[3], 'wand-maker.png') });
    await page.evaluate(() => showRule(itemHtml('Pearl of Power (3rd)'))); await page.setViewportSize({ width: 390, height: 844 }); await page.screenshot({ path: path.join(process.argv[3], 'tier-phone.png') });
  }
  res.push([errors.length ? 'FAIL' : 'ok  ', 'no page errors', errors.join('; ')]);
  const bad = res.filter(r => r[0] === 'FAIL'); bad.forEach(r => console.log(...r)); console.log(`item tiers: ${res.length - bad.length} of ${res.length} checks pass`); await browser.close(); process.exit(bad.length ? 1 : 0);
})();
