// Homebrew gear with a price (headless Chrome via Playwright). Usage: node homebrew-gear.js "<page.html>" [screenshot dir]
// The Aromatic Pocket Infuser: price, daily uses, the potion inside, belt slot, exports, saving, the Homebrew tab and the pack maker.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const res = await page.evaluate(() => {
    const out = [], ok = (name, cond, more = '') => out.push([cond ? 'ok  ' : 'FAIL', name, more]), N = 'Aromatic Pocket Infuser', ID = 'gambit-aromatic-pocket-infuser';
    const view = () => document.getElementById('view'), go = t => { tab = t; render(); }, uses = () => resourcesOf(R).filter(r => r.item === N);
    const set = (sel, v) => { const el = document.querySelector(sel); if (el.type === 'checkbox') el.checked = v; else el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); };
    localStorage.removeItem(HB_LS); PREFS.hbAs = ''; hbRefresh();
    C = blankFor('Fighter'); C.name = 'Aristo'; C.level = 8; C.gambit = false; ensureLevels(); go('gear');
    const listed = () => (fillList('itemList'), [...document.querySelectorAll('#itemList option')]).some(o => o.value === N);
    ok('Gambit off: not in the item list', !findItem(N) && !listed());
    C.gambit = true; go('gear'); ok('Gambit on: in the item list and the search', !!findItem(N) && listed() && srSearch('pocket infuser').some(r => r.n === N));
    const left = R.wealth.left, paid = R.wealth.paid;
    go('homebrew'); set(`[data-hb="${ID}"]`, true);
    ok('ticked on the Homebrew tab: one row in the gear', C.gear.filter(g => g.item === N).length === 1 && hbIsOn(HBP.byId.get(ID)));
    ok('6,000 gp spent', R.wealth.paid === paid + 6000 && R.wealth.left === left - 6000, `${left} -> ${R.wealth.left}`);
    ok('three uses a day, once', uses().length === 1 && uses()[0].v === 3 && uses()[0].unit === 'times', JSON.stringify(uses()));
    const i = C.gear.findIndex(g => g.item === N);
    C.gear.push({ item: 'Belt of Giant Strength +2', market: 4000, how: 'bought', effects: 'Str enhancement +2', note: '' }); go('gear');
    ok('worn, and not in the way of a magic belt', gearKind(C.gear[i]) === 'worn' && wornSlot(C.gear[i]) !== wornSlot(C.gear[C.gear.length - 1]));
    ok('HOMEBREW label, no link to the rules site', /HOMEBREW/.test(document.querySelector(`[data-p="gear.${i}.item"]`).parentNode.innerHTML) && !document.querySelector(`[data-p="gear.${i}.item"] + a[href="#"]`));
    ok('no potion yet: says so', /none yet/.test(uses()[0].note));
    const box = `[data-p="gear.${i}.holds"]`; fillList('potionList'); ok('potion list: spells up to 3rd level', [...document.querySelectorAll('#potionList option')].some(o => o.value === 'Haste') && ![...document.querySelectorAll('#potionList option')].some(o => o.value === 'Wish'));
    set(box, 'Cure Light Wounds'); ok('instantaneous potion: half effect', C.gear[i].holds === 'Cure Light Wounds' && /half effect/.test(uses()[0].note) && /half effect/.test(view().textContent), uses()[0].note);
    set(box, 'Haste'); ok('potion with a duration: 1 round', /holds Haste: 1 round/.test(uses()[0].note), uses()[0].note);
    ok('sheet: gear row, boxes and potion', new RegExp(N).test(sheetHtml(R)) && /holds Haste/.test(sheetHtml(R)) && (sheetHtml(R).match(new RegExp(`data-box="it:${N.toLowerCase()}"`, 'g')) || []).length === 3);
    ok('rules text opens', /inhalable vapor/.test(itemHtml(N)) && /three doses a day/.test(openItems(R).map(o => o.title).join()));
    const r20 = JSON.stringify(r20OfficialAttrs(R)); ok('Roll20: gear row and Spell-Like row with the potion', /Aromatic Pocket Infuser/.test(r20) && /holds Haste/.test(r20) && /HOMEBREW item/.test(r20));
    const fv = foundryActorDoc(R), it = fv.items.find(x => x.name === N); ok('Foundry: item with 3 uses and its price', it && it.system.price === 6000 && it.system.uses && +(it.system.uses.maxFormula || it.system.uses.max) === 3, it && JSON.stringify(it.system.uses));
    const c2 = fromSaved(JSON.parse(exportText())); ok('save keeps the potion', c2.gear.some(g => g.item === N && g.holds === 'Haste'));
    C.gear[i].how = 'crafted'; go('gear'); ok('crafted: half price', gearPaid(C.gear[i]) === 3000);
    const bad = []; for (const [k] of TABS_NOW()) { try { go(k); } catch (e) { bad.push(k + ': ' + e.message); } } ok('all tabs render', !bad.length, bad.join('; '));
    C.gambit = false; let e1 = ''; try { go('gear'); } catch (e) { e1 = e.message; } ok('Gambit off again: page still opens', !e1, e1); C.gambit = true;
    go('homebrew'); set(`[data-hb="${ID}"]`, false); ok('unticked: gone from the gear', !C.gear.some(g => g.item === N) && !uses().length && C.gear.length === 1);
    HBM = null; localStorage.removeItem(HBM_LS); hbmLoad().open = true; hbmLoad().cur = Object.assign(HBM_BLANK(), { type: 'gear', n: 'Smoke Pin', price: '250', slot: 'swift belt', text: 'Once per day, smoke.' }); hbmAdd();
    hbTakePack(hbmPack(), 'mine.json'); hbToggle('smoke-pin', true); go('gear');
    ok('pack maker makes gear', R.wealth.market === 4250 && resourcesOf(R).some(r => r.item === 'Smoke Pin' && r.v === 1) && !HBP.problems.length, JSON.stringify(HBP.problems));
    HBM = null; localStorage.removeItem(HBM_LS); localStorage.removeItem(HB_LS); hbRefresh();
    C = blankFor('Fighter'); C.name = 'Aristo'; C.level = 8; C.gambit = true; ensureLevels(); hbSync(); hbToggle(ID, true); C.gear[C.gear.length - 1].holds = 'Cure Light Wounds'; go('gear');
    return out;
  });
  for (const [s, n, m] of res) console.log(s, n, m ? '(' + m + ')' : '');
  if (process.argv[3]) {
    await page.evaluate(() => document.querySelector('[data-p$=".holds"]').scrollIntoView({ block: 'center' })); await page.screenshot({ path: path.join(process.argv[3], 'infuser-gear.png') });
    await page.setViewportSize({ width: 400, height: 850 }); await page.evaluate(() => { render(); document.querySelector('[data-p$=".holds"]').scrollIntoView({ block: 'center' }); }); await page.screenshot({ path: path.join(process.argv[3], 'infuser-phone.png') });
  }
  console.log('errors', errors.length, errors.slice(0, 5));
  await browser.close(); process.exit(res.some(r => r[0] === 'FAIL') || errors.length ? 1 : 0);
})();
