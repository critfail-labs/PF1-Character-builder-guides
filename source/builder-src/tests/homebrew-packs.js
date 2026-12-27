// Homebrew packs and the Homebrew tab (headless Chrome via Playwright). Usage: node homebrew-packs.js "<page.html>" [screenshot dir]
// Checks the built-in packs, picking (pick-one soul kind), where picks go (numbers, sheet, Feats, Traits, Roll20),
// "Playing as" for character-specific homebrew, pack problems, the remembered folder files, Clear this tab and saving.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const res = await page.evaluate(() => {
    const out = []; const ok = (name, cond, more = '') => out.push([cond ? 'ok  ' : 'FAIL', name, more]);
    const view = () => document.getElementById('view').textContent;
    const click = sel => { const el = document.querySelector(sel); el.checked = true; el.dispatchEvent(new Event('change', { bubbles: true })); };
    localStorage.removeItem(HB_LS); PREFS.hbAs = ''; hbRefresh();
    C = blankFor('Fighter'); C.name = 'Brannoc'; C.level = 6; C.gambit = false; tab = 'homebrew'; render();
    ok('Homebrew tab listed', TABS_NOW().some(t => t[0] === 'homebrew'));
    ok('built-in packs', HBP.packs.map(p => p.id).join() === 'gambit-items,gambit-soul-kinds,gambit-new-items,gambit-gear,gambit-caster-tools', HBP.packs.map(p => p.id).join());
    ok('13 soul kinds', HBP.entries.filter(e => e.type === 'soul-kind').length === 13);
    ok('no pack problems', !HBP.problems.length, JSON.stringify(HBP.problems));
    ok('Gambit off: soul kinds hidden, button offered', !hbVisible().length && /Turn on Gambit house rules/.test(view()));
    document.querySelector('[data-act="hbGambit"]').click();
    ok('Gambit on: 48 entries (3 items, 13 soul kinds, 29 new items, 1 gear, 2 caster tools)', hbVisible().length === 48, hbVisible().length);
    tab = 'soulkind'; render(); // the soul kinds' own tab (more in soul-kinds.js)
    ok('step: pick a soul kind (not done)', stepTodos(R, openItems(R)).soulkind.some(t => /soul kind/.test(t.t) && !t.done));
    const sp0 = R.speed.total;
    click('[data-hb="soul-wild"]');
    ok('Wild soul: speed +10', R.speed.total === sp0 + 10, `${sp0} -> ${R.speed.total}`);
    ok('Wild soul: jump readouts at level 6', /High jump\+6 ft/.test(view()) && /Long jump\+12 ft/.test(view()));
    ok('sheet row', /Wild soul/.test(sheetHtml(R)) && /Soul kind: Wild soul/.test(sheetHtml(R)));
    ok('Roll20 feature', r20Features().some(f => f.name === 'Wild soul'));
    click('[data-hb="soul-engine"]');
    ok('pick-one: Engine replaces Wild', hbPicked().map(e => e.id).join() === 'soul-engine' && R.speed.total === sp0);
    ok('step done', stepTodos(R, openItems(R)).soulkind.every(t => t.done));
    click('[data-hbnone="soul-kind"]'); ok('None clears it', !hbPicked().length); tab = 'homebrew'; render();
    // a pack file: boon, feat, trait, a character-only entry, a bad effect and a limit
    const pack = { schema: 'pf1-homebrew/1', id: 'test-pack', pack: 'Test boons', limits: { boon: 1 }, entries: [
      { id: 'boon-tough', type: 'boon', n: 'Boon of Grit', summary: '+1 Fortitude', effects: 'fort +1' },
      { id: 'boon-quick', type: 'boon', n: 'Boon of Haste', effects: 'init +1' },
      { id: 'feat-x', type: 'feat', n: 'Ebon Reflexes', text: 'You gain a +2 bonus on initiative checks.', effects: 'init +2', lvl: 3 },
      { id: 'trait-x', type: 'trait', n: 'Gambit Born', cat: 'Campaign', text: '+1 trait bonus on Bluff checks.', effects: 'skill:Bluff trait +1' },
      { id: 'vessa-only', type: 'item-ish', n: 'Vessa Locket', character: 'Vessa', summary: 'A locket.', effects: 'will +1' },
      { id: 'bad', type: 'boon', n: 'Odd Boon', effects: 'jumps a lot' },
      { type: 'boon' },
    ] };
    hbTakePack(pack, 'test.json');
    ok('pack added', HBP.packs.some(p => p.id === 'test-pack') && tab === 'homebrew');
    ok('problems: no name, bad effect, unknown type', HBP.problems.length === 3, HBP.problems.map(p => p.msg).join(' | '));
    ok('Vessa entry hidden for Brannoc', !hbVisible().some(e => e.id === 'vessa-only') && /1 entry for other characters/.test(view()));
    const f0 = R.save.fort.total, i0 = R.init.total;
    click('[data-hb="boon-tough"]'); ok('boon: Fort +1', R.save.fort.total === f0 + 1);
    click('[data-hb="boon-quick"]'); ok('limit warning', hbPickIssues().length === 1 && /allows 1 boons/.test(view()));
    hbToggle('boon-quick', false);
    click('[data-hb="feat-x"]'); ok('feat: granted row from level 3, init +2', chosenFeats().some(f => f.n === 'Ebon Reflexes' && f.slot.lvl === 3) && R.init.total === i0 + 2, R.init.total - i0);
    ok('feat: in the feat pool with HOMEBREW pill', featPool().some(f => f.n === 'Ebon Reflexes') && /HOMEBREW/.test(tagPills(findFeat('Ebon Reflexes'))));
    tab = 'feats'; render(); ok('feats tab shows it', /Ebon Reflexes/.test(document.getElementById('view').innerHTML));
    tab = 'homebrew'; render();
    const b0 = R.skills ? JSON.stringify(R.skills).length : 0;
    click('[data-hb="trait-x"]'); ok('trait: in C.traits with its effect', C.traits.some(t => t.n === 'Gambit Born' && t.effect === 'skill:Bluff trait +1'));
    tab = 'traits'; render(); ok('traits tab shows it', /Gambit Born/.test(view()));
    tab = 'homebrew'; render();
    // Playing as Vessa
    const sel = document.getElementById('hbAs'); sel.value = 'Vessa'; sel.dispatchEvent(new Event('change', { bubbles: true }));
    ok('Playing as Vessa: locket visible, mismatch note', hbVisible().some(e => e.id === 'vessa-only') && /the open character is Brannoc/.test(view()));
    ok('unknown type shown with Other abilities', /Other abilities/.test(view()));
    document.querySelector('[data-act="hbAsOpen"]').click(); ok('back to the open character', PREFS.hbAs === '' && !hbVisible().some(e => e.id === 'vessa-only'));
    // search filter
    const q = document.getElementById('hbq'); q.value = 'shadows'; q.dispatchEvent(new Event('input', { bubbles: true }));
    const shown = [...document.querySelectorAll('.hbrow[data-q]')].filter(r => !r.hidden).map(r => r.textContent.trim().split('\n')[0]);
    ok('search "shadows" finds a homebrew item', shown.length >= 1 && shown.some(s => /Midnight Gun/.test(s)), shown.join(' / '));
    HBV.q = '';
    // save and open again
    const j = JSON.parse(exportText()); const c2 = fromSaved(j);
    ok('save keeps picks', c2.homebrew['boon-tough'].on && c2.homebrew['feat-x'].on && c2.traits.some(t => t.n === 'Gambit Born'));
    // the folder copy (what the folder read stores) replaces a built-in pack with the same id
    const st = hbStore(); st.folder = [{ name: 'souls/Gambit - soul kinds.json', text: JSON.stringify({ schema: 'pf1-homebrew/1', id: 'gambit-soul-kinds', pack: 'Gambit: soul kinds (edited)', requires: 'gambit', entries: [{ id: 'soul-new', type: 'soul-kind', n: 'New Soul' }] }) }, { name: 'broken.json', text: '{ nope' }];
    hbStoreSet(st); hbRefresh(); render();
    ok('folder pack replaces built-in', HBP.entries.filter(e => e.type === 'soul-kind').map(e => e.n).join() === 'New Soul');
    ok('broken JSON reported', HBP.problems.some(p => p.file === 'broken.json'));
    // clear this tab
    clearTab('homebrew'); render();
    ok('Clear this tab clears picks and homebrew traits', !hbPicked().length && !C.traits.some(t => t.n === 'Gambit Born'));
    // every tab renders with homebrew picked
    hbToggle('boon-tough', true); hbToggle('feat-x', true); hbToggle('trait-x', true); let bad = [];
    for (const [k] of TABS_NOW()) { try { tab = k; render(); } catch (e) { bad.push(k + ': ' + e.message); } }
    ok('all tabs render', !bad.length, bad.join('; '));
    localStorage.removeItem(HB_LS); hbRefresh(); C = blankFor('Fighter'); C.gambit = true; C.name = 'Shot'; C.homebrew = { 'soul-light': { on: true } }; tab = 'homebrew'; render();
    return out;
  });
  for (const [s, n, m] of res) console.log(s, n, m ? '(' + m + ')' : '');
  if (process.argv[3]) {
    for (const th of ['tavern', 'night', 'parchment']) { await page.evaluate(t => { setTheme(t); window.scrollTo(0, 0); }, th); await page.screenshot({ path: path.join(process.argv[3], `homebrew-${th}.png`) }); }
  }
  console.log('errors', errors.length, errors.slice(0, 5));
  await browser.close();
  process.exit(res.some(r => r[0] === 'FAIL') || errors.length ? 1 : 0);
})();
