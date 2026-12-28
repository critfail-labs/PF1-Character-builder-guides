// Gambit caster tools (headless Chrome via Playwright). Usage: node caster-tools.js "<page.html>" [screenshot dir]
// Puppet hands and Rendering Diagnosis: powers by level, numbers from the casting score, the choice at 12th, and where the powers show.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const res = await page.evaluate(() => {
    const out = [], ok = (name, cond, more = '') => out.push([cond ? 'ok  ' : 'FAIL', name, more]), go = t => { tab = t; render(); }, text = () => document.getElementById('view').innerText;
    const inSlot = id => { C.toolSlots = { caster: id }; }, now = () => hbAbilityRows(R).filter(r => r.e.type === 'item'), held = () => ['puppet-hands', 'rendering-diagnosis'].filter(id => ((C.homebrew || {})[id] || {}).on).flatMap(id => { inSlot(id); return now(); }), // one works at a time (tool-slots.js)
      names = () => held().map(r => r.e.n).join(', '), line = n => (held().find(r => r.e.n === n) || {}).line || '';
    const at = (n, cls) => { const hb = C && C.homebrew; C = blankFor(cls || 'Wizard'); C.name = 'Aristo'; C.gambit = true; C.level = n; ensureLevels(); C.homebrew = JSON.parse(JSON.stringify(hb || {})); go('gear'); };
    localStorage.removeItem(HB_LS); PREFS.hbAs = ''; hbRefresh();
    at(3); ok('not picked: nothing shown', !held().length);
    go('homebrew'); for (const id of ['puppet-hands', 'rendering-diagnosis']) { const b = document.querySelector(`[data-hb="${id}"]`); b.checked = true; b.dispatchEvent(new Event('change', { bubbles: true })); }
    go('gear'); ok('3rd level: the first power of each', names() === 'Puppet arms, Double bleed' && /2 arms with a reach of 15 ft/.test(line('Puppet arms')), names());
    ok('Gear tab: both cards, later powers marked', /Puppet hands: caster tool/.test(text()) && /Rendering Diagnosis: caster tool/.test(text()) && /Corpse puppetry \(not yet\)/.test(text()) && !/Attacks appear/.test(text()));
    at(4); ok('4th level', names() === 'Puppet arms, Corpse puppetry, Double bleed, Bloody Stream' && /reach of 30 ft/.test(line('Puppet arms')), names());
    at(8); const Int = R.abil.Int.total, Str = R.abil.Str.total;
    ok('8th level', /Stronger arms/.test(names()) && /Explosive ripples/.test(names()) && !/Show Master/.test(names()), names());
    ok("arms' Strength is the casting score, zombies' attack the caster level", line('Stronger arms').includes(`Strength ${Int}:`) && line('Stronger arms').includes('+8 and'), line('Stronger arms'));
    C.homebrew['puppet-hands'].on = false; go('gear'); const bare = [R.abil.Str.total, JSON.stringify(R.attacks || []), R.wealth.left]; C.homebrew['puppet-hands'].on = true; go('gear');
    ok("the character's own Strength, attacks and gold stay", R.abil.Str.total === Str && bare[0] === Str && bare[1] === JSON.stringify(R.attacks || []) && bare[2] === R.wealth.left);
    C.homebrew['puppet-hands'].abil = 'Wis'; go('gear'); ok('another casting stat can be picked', line('Stronger arms').includes(`Strength ${R.abil.Wis.total}:`)); C.homebrew['puppet-hands'].abil = '';
    const can = (n, s) => PICK.spell(s, [], () => {}).opts.some(o => o.v === n); // on the spell list to pick from
    inSlot('rendering-diagnosis'); go('gear'); ok('8th level: spells that inflict bleed are on the list, at their level', can('Litany of the Red Crusader', 1) && can('Black Sword of War', 3)); go('spells'); ok('Spells tab says where they come from', /Rendering Diagnosis, Explosive ripples:/.test(text())); go('gear');
    at(7); ok('7th level: not yet', !can('Litany of the Red Crusader', 1) && can('Black Sword of War', 3)); at(8, 'Inquisitor'); inSlot('rendering-diagnosis'); go('gear'); ok('a class that has the spell keeps its level', can('Litany of the Red Crusader', 2) && !can('Litany of the Red Crusader', 1) && can('Black Sword of War', 3));
    at(12); ok('12th level: 4 arms, tether, first choice', /^4 arms/.test(line('Puppet arms')) && line('The Show Master').includes('6 temporary') && /All together now/.test(names()) && /Rivers of blood/.test(names()) && !/Parasite|12th level choice/.test(names()), names());
    const s = document.querySelector('[data-p="homebrew.rendering-diagnosis.pick.zenith"]'); s.value = 'parasite'; s.dispatchEvent(new Event('input', { bubbles: true })); s.dispatchEvent(new Event('change', { bubbles: true }));
    ok('12th level: the other choice', /Harvesting Parasite/.test(names()) && !/Rivers/.test(names()), names());
    inSlot('puppet-hands'); go('gear'); const mine = now(), rows = r20Expect().rows.filter(r => r.sec === 'abilities' && mine.some(h => h.e.n === r.n)); ok('Roll20: every power of the tool in the slot, with its text', rows.length === 5 && rows.length === mine.length && rows.some(r => /thrust one of your arms/.test(JSON.stringify(r.f))), rows.map(r => r.n).join());
    const fv = foundryActorDoc(R).items.map(i => i.name); ok('Foundry: tools and powers, once each', ['Puppet hands', 'Rendering Diagnosis', ...mine.map(h => h.e.n)].every(n => fv.filter(x => x === n).length === 1));
    ok('open questions listed', openItems(R).some(o => /Puppet hands: Do the Puppet hands need a free hand/.test(o.title)));
    const c2 = fromSaved(JSON.parse(exportText())); ok('save keeps tools and choice', c2.homebrew['puppet-hands'].on && c2.homebrew['rendering-diagnosis'].pick.zenith === 'parasite');
    at(8, 'Fighter'); ok('without spells: character level and a score to pick', /\+8 and Strength \d+/.test(line('Stronger arms')), line('Stronger arms'));
    at(12); C.gambit = false; go('gear'); ok('Gambit off: gone', !held().length); C.gambit = true;
    const bad = []; for (const [k] of TABS_NOW()) { try { go(k); } catch (e) { bad.push(k + ': ' + e.message); } } ok('all tabs render', !bad.length, bad.join('; '));
    inSlot('puppet-hands'); setSheet(true); return out;
  });
  const click = await page.evaluate(() => { const a = [...document.querySelectorAll('a[data-act="hbText"]')].find(x => x.textContent === 'Corpse puppetry'); if (!a) return 'no row'; a.click(); return ''; });
  res.push([!click && await page.evaluate(() => /puppeteering it into becoming/.test(document.body.innerText)) ? 'ok  ' : 'FAIL', 'sheet: a tap on a power opens the text', click]);
  if (process.argv[3]) { await page.keyboard.press('Escape'); await page.evaluate(() => { tab = 'gear'; render(); [...document.querySelectorAll('h2')].find(h => /^Homebrew items/.test(h.textContent)).parentNode.id = 'shot'; }); await page.locator('#shot').screenshot({ path: process.argv[3] + '/caster-tools.png' });
    await page.setViewportSize({ width: 390, height: 800 }); await page.locator('#shot').screenshot({ path: process.argv[3] + '/caster-tools-phone.png' });
    const fits = await page.evaluate(() => document.documentElement.scrollWidth <= 392); res.push([fits ? 'ok  ' : 'FAIL', 'Gear tab fits a phone', '']); }
  for (const r of res) console.log(...r); console.log('errors', errors.length, errors.slice(0, 5)); await browser.close();
  process.exit(errors.length || res.some(r => r[0] === 'FAIL') ? 1 : 0);
})();
