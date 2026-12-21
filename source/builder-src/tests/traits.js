// Traits tab and skill ability check (v0.17): browser search and categories, Take, rules checks (category, race,
// allowance with drawback / Gambit / Additional Traits), picked-skill class skill and bonus, trait ability swaps
// (Wisdom in the Flesh, Cunning Liar), the Skills tab ability drop-down, and an older save opening.
// Usage: node tests/traits.js <page.html>   Prints PASS/FAIL lines; exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1100 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  let fails = 0; const ok = (name, cond, info = '') => { console.log(`${cond ? 'PASS' : 'FAIL'} ${name}${info ? ' :: ' + info : ''}`); if (!cond) fails++; };
  await page.evaluate(() => { C = blankFor('Monk'); C.level = 5; C.pointBuy.Wis = 16; C.pointBuy.Dex = 14; ensureLevels(); tab = 'traits'; render(); });
  ok('Traits tab in the tab bar', await page.$('#tabs button[data-tab="traits"]') !== null);
  ok('rules card', /How traits work/.test(await page.textContent('#view')));
  // search finds by rules text, and Enter takes the highlighted trait
  await page.fill('#tbq', 'Wisdom in the Flesh');
  ok('search', (await page.textContent('#tbList')).includes('Wisdom in the Flesh'));
  await page.focus('#tbq'); await page.keyboard.press('Enter');
  ok('Enter takes it', await page.evaluate(() => C.traits.some(t => t.n === 'Wisdom in the Flesh')));
  ok('search box keeps focus', await page.evaluate(() => document.activeElement && document.activeElement.id === 'tbq'));
  // drop-down of the trait's skills; pick Stealth
  const opts = await page.$$eval('select[data-p="traits.0.skill"] option', os => os.map(o => o.value));
  ok('skill drop-down lists Str/Dex/Con skills', opts.includes('Stealth') && opts.includes('Climb') && !opts.includes('Perception'), opts.join(','));
  await page.selectOption('select[data-p="traits.0.skill"]', 'Stealth');
  let s = await page.evaluate(() => ({ a: R.skill.Stealth.a, src: R.skill.Stealth.aSrc, cs: R.skill.Stealth.cs, wis: R.abil.Wis ? R.abil.Wis.mod : null }));
  ok('Stealth uses Wis', s.a === 'Wis' && s.src === 'Wisdom in the Flesh', JSON.stringify(s));
  ok('Stealth is a class skill', s.cs);
  // armor check penalty still applies to Stealth
  ok('ACP follows the skill', await page.evaluate(() => { C.gear.push({ item: 'Full plate', market: 1500, how: 'bought', effects: '', note: '' }); render(); const p = R.skill.Stealth.parts.find(x => /Armor check/.test(x.src)); C.gear.pop(); render(); return !R.acp || !!p; }));
  // Skills tab: the drop-down shows the trait's ability; a manual pick overrides it
  await page.evaluate(() => { tab = 'skills'; render(); });
  const lab = await page.$eval('select[data-p="skillAbil.Stealth"] option[value=""]', o => o.textContent);
  ok('Skills tab shows the swap', /Wis \(Wisdom in the Flesh\)/.test(lab), lab);
  await page.selectOption('select[data-p="skillAbil.Perception"]', 'Cha');
  ok('manual ability pick', await page.evaluate(() => R.skill.Perception.a === 'Cha' && R.skill.Perception.aDef === 'Wis'));
  await page.selectOption('select[data-p="skillAbil.Perception"]', '');
  ok('back to default', await page.evaluate(() => R.skill.Perception.a === 'Wis'));
  // a second Religion trait is flagged; a Race trait for another race is flagged
  const iss = await page.evaluate(() => { const rel = D.traits.find(t => t.cat === 'Religion' && t.n !== 'Wisdom in the Flesh'); const gn = D.traits.find(t => t.cat === 'Race' && t.req === 'Gnome');
    C.race = Object.assign(C.race, { mode: 'standard', std: 'Elf' }); takeTrait(rel.n); takeTrait(gn.n); render();
    return C.traits.map((t, i) => traitIssues(i).filter(x => x.lvl === 'bad').map(x => x.msg).join(' ')); });
  ok('second Religion trait flagged', /Second Religion/.test(iss[1]), JSON.stringify(iss));
  ok('Gnome trait on an elf flagged', /Gnome/.test(iss[2]) && /Elf/.test(iss[2]), iss[2]);
  // picked-skill bonus and class skill (Criminal: +1 trait, class skill)
  await page.evaluate(() => { C.traits = []; takeTrait('Criminal'); C.traits[0].skill = 'Intimidate'; render(); });
  s = await page.evaluate(() => ({ cs: R.skill.Intimidate.cs, fx: R.skill.Intimidate.parts.filter(p => p.type === 'trait').map(p => p.v) }));
  ok('Criminal: Intimidate class skill and +1 trait', s.cs && s.fx.join() === '1', JSON.stringify(s));
  // effect from rules text
  await page.evaluate(() => { takeTrait('Reactionary'); render(); });
  ok('Reactionary effect', await page.evaluate(() => C.traits.find(t => t.n === 'Reactionary').effect === 'init trait +2'));
  // Cunning Liar: the better of Int and Wis on Bluff
  await page.evaluate(() => { C.pointBuy.Int = 8; takeTrait('Cunning Liar'); render(); });
  ok('Cunning Liar picks the better', await page.evaluate(() => R.skill.Bluff.a === 'Wis'));
  // allowance: 2; drawback +1 (Gambit says house rule, otherwise ASK YOUR GM); Additional Traits +2
  const al = await page.evaluate(() => { C.traits = []; const a = traitAllowance().n; takeTrait('Anxious'); const b = traitAllowance(); C.gambit = true; const g = traitAllowance(); C.feats[featSlots().find(x => x.bonus == null && !x.fixed).key] = 'Additional Traits'; render(); const f = traitAllowance().n; return [a, b.n, b.parts.map(p => p.src).join('|'), g.parts.map(p => p.src).join('|'), f]; });
  ok('allowance 2 / 3 with drawback', al[0] === 2 && al[1] === 3, JSON.stringify(al));
  ok('drawback labels', /ASK YOUR GM/.test(al[2]) && /Gambit R0008/.test(al[3]));
  ok('Additional Traits +2', al[4] === 5, String(al[4]));
  await page.evaluate(() => { tab = 'traits'; render(); });
  ok('Gambit card', /Gambit R0008/.test(await page.textContent('#view')));
  // category filter
  await page.click('[data-act="tbCat"][data-c="Drawback"]');
  ok('Drawbacks filter', await page.evaluate(() => [...document.querySelectorAll('#tbList a[data-trait]')].every(a => TRAIT.get(lc(a.dataset.trait)).cat === 'Drawback')));
  // an older save (no skillAbil, traits without skill) opens
  ok('older save opens', await page.evaluate(() => { const o = JSON.parse(JSON.stringify(C)); delete o.skillAbil; o.traits = [{ n: 'Wisdom in the Flesh', effect: '' }]; C = fromSaved(o); render(); return R.skill.Stealth.a === 'Dex' && typeof C.skillAbil === 'object'; }));
  // every tab and the sheet render with traits chosen
  ok('tabs render', await page.evaluate(() => { try { setSheet(true); for (const [k] of TABS_NOW()) { tab = k; render(); } setSheet(false); return true; } catch (e) { return e.message; } }) === true);
  await page.evaluate(() => { C.traits = []; takeTrait('Wisdom in the Flesh'); C.traits[0].skill = 'Stealth'; takeTrait('Reactionary'); tab = 'traits'; render(); window.scrollTo(0, 0); });
  await page.screenshot({ path: 'traits.png', fullPage: false });
  ok('no page errors', !errors.length, errors.slice(0, 3).join(' | '));
  await browser.close(); process.exit(fails ? 1 : 0);
})();
