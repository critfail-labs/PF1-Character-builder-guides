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
    C.gear.push({ item: 'Belt of Giant Strength +2', market: 4000, how: 'bought', effects: 'Str enhancement +2', note: '' }); showGear(C.gear[i]); go('gear');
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
    // v0.53: named on Roll20, kept there, and known without the Gambit switch
    C.gear[i].how = 'bought'; const like = () => r20Expect().rows.filter(r => r.sec === 'spell-like' && /Infuser/.test(r.n)), sheetOf = () => Object.fromEntries(r20OfficialDoc(R, null).character.attribs.map(a => [a.name, [String(a.current ?? ''), String(a.max ?? '')]]));
    C.gear[i].holds = 'Haste'; go('gear'); ok('Roll20: one Spell-Like row, named after the potion, 3 a day', like().length === 1 && like()[0].n === N + ' (Haste)' && +like()[0].f.perday[1] === 3 && like()[0].f.timesperday[0] === 'per-day' && /Haste: /.test(like()[0].f.spelldesc[0]), JSON.stringify(like().map(r => r.f)).slice(0, 900));
    go('homebrew'); ok('potion box on the Homebrew tab', !!document.querySelector(box)); go('gear');
    { // on a linked sheet: another potion renames the row and leaves the count alone
      C.used['it:' + N.toLowerCase()] = 1; const E = r20Expect(), sheet = sheetOf(), map = lkMapRows(E, sheet), id = map[like()[0].key]; set(box, 'Fly'); const X = r20Expect(), ops = lkDiff(E, X, map, sheet);
      ok('link: another potion renames the row', id && !ops.del.length && ops.set.some(o => o[0] === `repeating_spell-like_${id}_spellname` && /Fly/.test(o[1])) && !ops.set.some(o => /_perday$/.test(o[0])) && !ops.add.some(o => /spell-like/.test(o[0])), JSON.stringify([ops.del, ops.set.map(o => o[0])]));
      const none = { f: X.f, rows: X.rows.filter(r => !(r.sec === 'spell-like' && /Infuser/.test(r.n))) }, bare = Object.fromEntries(Object.entries(sheet).filter(([k]) => !k.includes(id))), o2 = lkDiff(none, X, {}, bare);
      ok('link: a sheet linked before gets the missing row', o2.add.some(o => /^repeating_spell-like_.*_spellname$/.test(o[0]) && o[1] === N + ' (Fly)')); set(box, 'Haste'); }
    { const keep = C, sheet = sheetOf(); C = blankFor('Fighter'); C.gambit = false; R = calc(); r20Port(sheet, null); const g = C.gear.find(g => g.item === N);
      ok('read from Roll20 without the Gambit switch: potion, uses', !C.gambit && g && g.holds === 'Haste' && uses().length === 1 && uses()[0].v === 3 && like().length === 1 && !/inside/.test(g.note), JSON.stringify(g));
      if (typeof showGear === 'function') showGear(g); go('gear'); ok('... with the box on the Gear tab', !!document.querySelector('[data-p$=".holds"]')); C.gear = []; go('gear'); ok('... and gone with the item', !findItem(N));
      C.gear.push({ item: N + ' (Cure Light Wounds)', market: 6000, how: 'bought', effects: '', note: '' }); go('gear'); ok('potion written behind the name', resourcesOf(R).some(r => r.holds === 'Cure Light Wounds' && r.v === 3) && like()[0].n === N + ' (Cure Light Wounds)', JSON.stringify(like().map(r => r.n)));
      C = keep; go('gear'); }
    C.used = {}; C.gambit = false; let e1 = ''; try { go('gear'); } catch (e) { e1 = e.message; } ok('Gambit off again: page still opens', !e1, e1); C.gambit = true;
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
