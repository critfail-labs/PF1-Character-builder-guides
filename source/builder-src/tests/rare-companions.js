// Creatures of 75-servants.js, 75-promethean.js, 75-drake.js, 75-companion-steeds.js and the cohort plans of 77-cohort-kinds.js, with
// their guides (76-creatures-in-guides.js). Usage: node rare-companions.js "<page.html>" [screenshot prefix]
// Every ready build at every level it is for, a few numbers worked out by hand from the printed stat blocks, and each guide on three screens.
const path = require('path'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }), errors = [], shots = process.argv[3]; let n = 0, bad = 0;
  const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } }, ev = (f, a) => page.evaluate(f, a);
  page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  /** A character that has the creature. */
  const make = (kind, L, more = {}) => ev(([kind, L, more]) => {
    const cls = { drake: 'Druid', homunculus: 'Alchemist', corpse: 'Cleric', shadow: 'Rogue', fiend: 'Antipaladin', beast: 'Druid', cohort: 'Fighter' }[kind], arch = { drake: 'Draconic Druid', homunculus: 'Promethean Alchemist', corpse: 'Undead Lord' }[kind];
    hideStartBar(); C = blankFor(more.cls || cls); C.level = L; ensureLevels(); C.archetypes = [more.arch || (more.cls ? '' : arch)].filter(Boolean); tab = /beast|cohort/.test(kind) ? 'bond' : 'class';
    if (kind === 'fiend') C.choices = { Antipaladin: { boon: { 5: 'Fiendish servant' } } };
    if (kind === 'shadow') C.classLevels = C.classLevels.map((c, i) => i < 5 ? c : 'Shadowdancer');
    if (kind === 'beast' || kind === 'cohort') C.bonusFeats.push({ n: kind === 'beast' ? 'Monstrous Companion' : 'Leadership', lvl: L, why: 'test' });
    render();
  }, [kind, L, more]);
  const pet = () => ev(() => { const c = Object.values(R.pets || {}).find(x => x && x.hp); return c ? { text: compAttackText(c), ac: c.ac.total, hp: c.hp.total, hd: c.hd, size: c.size, save: ['fort', 'ref', 'will'].map(k => c.save[k].total).join('/') } : null; });
  const KIND = { drake: [1], homunculus: [1], corpse: [1], shadow: [8], fiend: [5], beast: [7], cohort: [7] }, ARCH = ['', 'Tyrant', 'Insinuator', 'Blighted Myrmidon'];
  const guides = await ev(() => companionGuides().filter(g => !g.profile).map(g => ({ key: g.key, kind: g.key.split('|')[0], builds: g.builds.map(b => b.n) })));
  ok('seven guides', Object.keys(KIND).every(k => guides.some(g => g.kind === k)), guides.map(g => g.kind).join());

  for (const { key, kind, builds } of guides.filter(g => KIND[g.kind])) {
    const seen = new Set();
    for (const more of kind === 'fiend' ? ARCH.map(arch => ({ arch })) : [{}]) for (let L = KIND[kind][0]; L <= 20; L++) {
      await make(kind, L, more);
      const r = await ev(([key, kind, L]) => {
        const out = [], start = JSON.stringify(C);
        const shown = [...document.querySelectorAll(`[data-guidepick="${kind}"] option`)].length;
        for (const [i, b] of companionGuides().find(g => g.key === key).builds.entries()) {
          C = JSON.parse(start); render(); const pick = document.querySelector(`[data-guidepick="${kind}"]`); if (!pick) { out.push({ n: b.n, none: 1 }); continue; }
          const want = [...pick.options].find(o => o.value === guideId({ key }, i) || o.textContent.startsWith(b.n)); if (!want) continue;
          pick.value = want.value; pick.dispatchEvent(new Event('change', { bubbles: true })); const use = document.querySelector(`[data-compguide="${kind}"] [data-compuse]`); use.click();
          const c = Object.values(R.pets || {}).find(x => x && x.hp), card = document.querySelector(`[data-compguide="${kind}"]`), feats = c && c.pet && /drake|homunculus/.test(kind) ? Object.values(C.petFeats || {})[0] : null;
          out.push({ n: b.n, creature: kind === 'cohort' ? COH.plan : c ? 1 : 0, cast: !!card && /Cast on it/.test(card.textContent), same: kind === 'cohort' || !!card && /same numbers/.test(card.textContent), bad: /undefined|NaN|\[object/.test((card || document.body).closest('.card').innerText), feats: !feats || Object.values(feats).filter(Boolean).every(f => FEAT.get(lc(String(f).replace(/\s*\(.*/, '')))) && Object.values(feats).filter(Boolean).length === petFeatCount(L) });
        }
        C = JSON.parse(start); render(); return { shown, out };
      }, [key, kind, L]);
      ok(`${key} at ${L} ${more.arch || ''}: offered`, r.out.length > 0 && !r.out.some(x => x.none));
      for (const b of r.out) { if (!b.none) seen.add(b.n); ok(`${key}, ${b.n} at ${L} ${more.arch || ''}`, b.creature && b.same && b.cast && !b.bad && b.feats, JSON.stringify(b)); }
    }
    const missing = builds.filter(b => !seen.has(b)); if (kind !== 'corpse') ok(key + ': every build can be used', !missing.length, missing.join());
    // the guide itself
    await make(kind, 12); await page.locator(`[data-compguide="${kind}"] [data-bguide]`).first().click(); ok(key + ': opens', await page.isVisible('#buildGuide'));
    const text = await page.innerText('#buildGuide'), broken = /.{0,30}(undefined|NaN|\[object|\{[a-z]+\d*\}|\[\[|\]\]|\*\*|%%).{0,20}/.exec(text); ok(key + ': nothing broken', !broken, broken && broken[0]); ok(key + ': The Elephant in the Room', /elephant in the room/i.test(text));
    for (const width of [390, 1280, 1920]) { await page.setViewportSize({ width, height: 900 }); ok(`${key}: fits at ${width}`, await ev(() => { const e = document.getElementById('buildGuide'); return e.scrollWidth <= e.clientWidth + 1; })); }
    if (shots) for (const width of [390, 1280]) { await page.setViewportSize({ width, height: 9000 }); await page.screenshot({ path: `${shots}-${kind}-${width}.png` }); }
    await page.keyboard.press('Escape'); await page.setViewportSize({ width: 1400, height: 1000 });
  }

  // By hand from the printed stat blocks
  await make('corpse', 8); await ev(() => { C.pet = { Cleric: { body: 'Tiger' } }; render(); }); let c = await pet(); // tiger 6d8, Str 23, Dex 15 (+2 as a skeleton), Large
  ok('tiger skeleton', c && c.hd === 6 && c.ac === 14 && c.hp === 27 && c.save === '2/5/5' && /2 claws \+9 \(1d8 \+6\)/.test(c.text) && /bite \+9 \(2d6 \+6\)/.test(c.text), JSON.stringify(c));
  await make('corpse', 10, { cls: 'Alchemist', arch: '' }); await ev(() => { C.choices = { Alchemist: { disc: { 8: 'Alchemical zombie' } } }; render(); });
  const zombies = await page.locator('[data-guidepick="corpse"] option').allTextContents(); ok('an alchemist gets the zombie builds only', zombies.length > 0 && zombies.length < 4, zombies.join());
  await page.locator('[data-compguide="corpse"] [data-compuse]').click(); c = await pet(); ok('alchemical zombie', !!c && c.hd <= 20, JSON.stringify(c));
  await make('drake', 1); ok('no drake before its subtype is picked, but ready builds', await page.locator('[data-compguide="drake"]').count() === 1);
  await make('corpse', 20, { cls: 'Fighter', arch: '' }); ok('nothing for a class without one', !await page.locator('[data-servant]').count());
  ok('page errors', !errors.length, errors.join(' | '));
  console.log(`rare-companions: ${n - bad} of ${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
