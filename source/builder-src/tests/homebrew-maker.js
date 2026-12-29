// Homebrew pack maker on the Homebrew tab (headless Chrome via Playwright). Usage: node homebrew-maker.js "<page.html>" [screenshot.png]
// Fills the form like a player (typing, type drop-down, checkboxes), adds/edits/removes entries, checks the pack file
// it writes, "Try it now" (the pack loads and its effects apply), the draft surviving a reload, and "Edit a pack file".
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 }, acceptDownloads: true });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  const url = 'file://' + path.resolve(process.argv[2]);
  const ready = () => page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await page.goto(url); await ready();
  const out = []; const ok = (name, cond, more = '') => out.push([cond ? 'ok  ' : 'FAIL', name, more]);
  await page.evaluate(() => { localStorage.removeItem(HB_LS); localStorage.removeItem(HBM_LS); HBM = null; hbRefresh(); C = blankFor('Fighter'); C.name = 'Brannoc'; C.level = 6; tab = 'homebrew'; render(); });
  ok('maker card shown', await page.locator('details.hbm').count() === 1);
  await page.click('details.hbm summary');
  await page.fill('[data-hbm-pack="pack"]', 'Table boons');
  await page.fill('[data-hbm="n"]', 'Boon of Grit');
  await page.fill('[data-hbm="summary"]', '+1 Fortitude, +10 ft. speed');
  await page.fill('[data-hbm="text"]', 'The gods favour you.');
  await page.fill('[data-hbm="effects"]', 'fort +1; speed +10');
  ok('effects check reads it', /Reads as: fort \+1; speed \+10/.test(await page.textContent('#hbmFx')), await page.textContent('#hbmFx'));
  await page.fill('[data-hbm="effects"]', 'fort +1; banana');
  ok('effects check flags a bad part', /can't read: "banana"/.test(await page.textContent('#hbmFx')));
  await page.fill('[data-hbm="effects"]', 'fort +1; speed +10');
  await page.click('[data-act="hbmAdd"]');
  ok('entry added', await page.evaluate(() => HBM.entries.length === 1 && HBM.entries[0].id === 'boon-of-grit'));
  ok('form cleared, type kept', await page.evaluate(() => HBM.cur.n === '' && HBM.cur.type === 'boon'));
  await page.click('[data-act="hbmAdd"]');
  ok('no name: message, nothing added', /name first/.test(await page.textContent('#hbmMsg')) && await page.evaluate(() => HBM.entries.length === 1));
  // a feat (type drop-down shows level + prerequisites)
  await page.selectOption('[data-hbm="type"]', 'feat');
  ok('feat fields shown', await page.locator('[data-hbm="lvl"]').count() === 1 && await page.locator('[data-hbm="pre"]').count() === 1);
  await page.fill('[data-hbm="n"]', 'Ebon Reflexes'); await page.fill('[data-hbm="lvl"]', '3'); await page.fill('[data-hbm="pre"]', 'Dex 13');
  await page.fill('[data-hbm="text"]', '+2 on initiative.'); await page.fill('[data-hbm="effects"]', 'init +2');
  await page.check('[data-hbm="requires"]');
  await page.click('[data-act="hbmAdd"]');
  // a trait and an item
  await page.selectOption('[data-hbm="type"]', 'trait'); await page.uncheck('[data-hbm="requires"]');
  await page.fill('[data-hbm="n"]', 'Gambit Born'); await page.fill('[data-hbm="cat"]', 'Campaign'); await page.fill('[data-hbm="effects"]', 'skill:Bluff trait +1'); await page.fill('[data-hbm="text"]', '+1 trait bonus on Bluff.');
  await page.click('[data-act="hbmAdd"]');
  await page.selectOption('[data-hbm="type"]', 'item');
  await page.fill('[data-hbm="n"]', 'Lucky Coin'); await page.fill('[data-hbm="price"]', '500'); await page.fill('[data-hbm="text"]', 'Once per day reroll a d20.');
  await page.click('[data-act="hbmAdd"]');
  const pk = await page.evaluate(() => hbmPack());
  ok('pack file shape', pk.schema === 'pf1-homebrew/1' && pk.pack === 'Table boons' && pk.id === 'table-boons' && pk.entries.length === 4, JSON.stringify(pk).slice(0, 200));
  const feat = pk.entries[1], item = pk.entries[3];
  ok('feat fields', feat.type === 'feat' && feat.lvl === 3 && feat.pre === 'Dex 13' && feat.requires === 'gambit', JSON.stringify(feat));
  ok('trait category', pk.entries[2].cat === 'Campaign' && !pk.entries[2].requires);
  ok('item has text + features + price', item.price === 500 && item.features.length === 1 && item.text, JSON.stringify(item));
  ok('pack parses with no problems', await page.evaluate(p => { const r = hbParse(JSON.stringify(p), 'x.json', 'test'); return !(r.problems || []).length && r.pack.entries.length === 4; }, pk));
  // edit and remove
  await page.click('[data-act="hbmEdit"][data-i="0"]');
  ok('edit fills the form', await page.inputValue('[data-hbm="n"]') === 'Boon of Grit' && await page.inputValue('[data-hbm="effects"]') === 'fort +1; speed +10');
  await page.fill('[data-hbm="summary"]', 'Tougher'); await page.click('[data-act="hbmAdd"]');
  ok('edit saved in place', await page.evaluate(() => HBM.entries.length === 4 && HBM.entries[0].summary === 'Tougher' && HBM.edit === -1));
  // draft survives a reload
  await page.reload(); await ready(); await page.evaluate(() => { const b = document.getElementById('startBar'); if (b) b.remove(); tab = 'homebrew'; render(); });
  ok('draft kept after reload', await page.evaluate(() => hbmLoad().entries.length === 4 && hbmLoad().pack.pack === 'Table boons' && document.querySelector('details.hbm').open));
  // Try it now: the pack loads and works
  await page.click('[data-act="hbmTry"]');
  const tried = await page.evaluate(() => { C.gambit = true; hbRefresh(); const sp0 = (render(), R.speed.total), f0 = R.save.fort.total;
    hbToggle('boon-of-grit', true); render(); return { packs: HBP.packs.map(p => p.id), sp: R.speed.total - sp0, fort: R.save.fort.total - f0, n: hbVisible().filter(e => e.pack.id === 'table-boons').length }; });
  ok('Try it now loads the pack', tried.packs.includes('table-boons') && tried.n === 4, JSON.stringify(tried));
  ok('its effects apply', tried.sp === 10 && tried.fort === 1, JSON.stringify(tried));
  // Save pack file (no folder linked = download)
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('[data-act="hbmSaveFile"]')]);
  ok('download name', dl.suggestedFilename() === 'Table boons.json', dl.suggestedFilename());
  const fs = require('fs'); const saved = JSON.parse(fs.readFileSync(await dl.path(), 'utf8'));
  ok('downloaded file = the pack', saved.entries.length === 4 && saved.schema === 'pf1-homebrew/1');
  // remove one, new pack, then Edit a pack file
  await page.click('[data-act="hbmDel"][data-i="1"]');
  ok('remove', await page.evaluate(() => HBM.entries.length === 3 && !HBM.entries.some(e => e.n === 'Ebon Reflexes')));
  await page.click('[data-act="hbmNew"]');
  ok('new pack clears the draft', await page.evaluate(() => !HBM.entries.length && !HBM.pack.pack));
  await page.setInputFiles('[data-act-file="hbmOpen"]', { name: 'Table boons.json', mimeType: 'application/json', buffer: Buffer.from(JSON.stringify(saved)) });
  await page.waitForFunction(() => HBM.entries.length === 4);
  ok('Edit a pack file loads it', await page.evaluate(() => HBM.pack.pack === 'Table boons' && HBM.entries[3].n === 'Lucky Coin'));
  if (process.argv[3]) { await page.evaluate(() => { HBM.open = true; render(); document.querySelector('details.hbm').scrollIntoView(); }); await page.screenshot({ path: process.argv[3], fullPage: false }); }
  for (const r of out) console.log(r.join(' '));
  console.log(`${out.filter(r => r[0] === 'FAIL').length} failed of ${out.length}; errors ${JSON.stringify(errors)}`);
  await browser.close(); process.exit(out.some(r => r[0] === 'FAIL') || errors.length ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
