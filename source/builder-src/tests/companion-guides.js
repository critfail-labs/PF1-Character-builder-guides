// Companion guides (75-companion-guides.js). Usage: node companion-guides.js "<page.html>" [screenshot prefix]
// Who sees a guide, "Use this build" at every level, the comparison, the guide itself on small and big screens, and the
// Weapon Focus of The Elephant in the Room, which counts for all natural attacks.
const path = require('path'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }), errors = [], shots = process.argv[3]; let n = 0, bad = 0;
  const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } }, ev = (f, a) => page.evaluate(f, a), shot = async (name, opt = {}) => { if (shots) await page.screenshot({ path: `${shots}-${name}.png`, ...opt }); };
  page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const all = await ev(() => companionGuides().filter(g => g.profile).map(g => [g.key, g.builds[0].on, g.profile || ''])); ok('has guides', all.length > 0);
  const start = (L, more = {}) => ev(([L, more]) => { hideStartBar(); C = blankFor('Druid'); C.level = L; ensureLevels(); C.eitr = true; C.bond = 'companion'; const { prof, kind, ...rest } = more; Object.assign(C, rest); if (prof) profileChoose(prof); if (kind) C.comp.kind = kind; tab = 'bond'; render(); }, [L, more]);
  for (const [key, animal, profile] of all) {
    const card = `[data-compguide="${key}"]`, open = `${card} [data-bguide="${key}"]`, use = `${card} [data-compuse]`;
    ok(key + ': the animal exists', await ev(a => !!COMP.get(lc(a)), animal));
    if (profile) {
      ok(key + ': the character exists', await ev(p => profileList().some(x => x.id === p), profile));
      await start(5, { kind: animal }); ok(key + ': hidden without the character', !await page.locator(card).count());
      await start(5, { gambit: true, kind: animal }); ok(key + ': hidden for someone else', !await page.locator(card).count());
      for (const other of (await ev(() => profileList().map(p => p.id))).filter(x => x !== profile)) { await start(5, { gambit: true, prof: other, kind: animal }); ok(`${key}: hidden for ${other}`, !await page.locator(card).count()); }
      await ev(() => { tab = 'start'; render(); }); ok(key + ': not on the Start tab of others', !await page.locator(`[data-bguide="${key}"]`).count());
      await start(5, { gambit: true, prof: profile }); await ev(() => { tab = 'start'; render(); }); ok(key + ': on the Start tab', await page.locator(`.profile [data-bguide="${key}"]`).count() === 1);
      await ev(() => { C.gambit = false; tab = 'bond'; render(); }); ok(key + ': gone without the Gambit rules', !await page.locator(card).count());
    }
    const mine = { gambit: true, prof: profile };
    // no animal yet: the button puts it there; undo takes it back
    await start(8, mine); await ev(() => { C.comp.kind = ''; C.comp.name = 'Mittens'; render(); }); await page.click(use);
    ok(key + ': puts on the animal and keeps the name', await ev(a => C.comp.kind === a && C.comp.name === 'Mittens', animal)); await page.click('#bUndo'); ok(key + ': undo', await ev(() => !C.comp.kind));
    // every level: legal number of feats and raises, spells to cast
    for (let L = 1; L <= 20; L++) { await start(L, { ...mine, kind: animal }); const before = await page.locator(card + ' table.cmp').count(); await page.click(use);
      const g = await ev(() => ({ feats: C.comp.feats.length, may: R.comp.feats, raises: Object.values(C.comp.incs).filter(Boolean).length, inc: R.comp.incLv.length, known: C.comp.feats.every(f => FEAT.get(lc(f))) }));
      ok(`${key} at ${L}: feats and raises fill what it has`, g.feats === g.may && g.raises === g.inc && g.known, JSON.stringify(g)); ok(`${key} at ${L}: compared before`, before === 1); ok(`${key} at ${L}: the same after`, /same numbers/.test(await page.textContent(card)));
      ok(`${key} at ${L}: says what to cast`, /druid level \d+: |at level \d+: .*(before|morning)/i.test(await page.textContent(card))); }
    await start(9, { ...mine, kind: animal }); await shot('card'); ok(key + ': comparing changes nothing', await ev(() => { const a = JSON.stringify(C); guideCards('animal', R); return a === JSON.stringify(C); }));
    // the guide
    await page.click(open); ok(key + ': opens', await page.isVisible('#buildGuide')); ok(key + ': title', await page.textContent('#buildGuide h1') === key.split('|')[1]);
    const text = await page.innerText('#buildGuide'); ok(key + ': nothing broken', !/undefined|NaN|\[object|\{[a-z]+\d*\}|\[\[|\*\*/.test(text), (/.{30}(undefined|NaN|\[object|\{[a-z]+\d*\}|\[\[|\*\*).{20}/.exec(text) || [''])[0]); ok(key + ': labels', /THIRD-PARTY/.test(text) && (!profile || /HOUSE RULE/.test(text)));
    ok(key + ': all 20 levels in the table', await page.locator('#buildGuide .bg-own tbody tr').count() === 20);
    ok(key + ': spells named on the card are in the guide', await ev(k => { const g = bgIndex().comp[k], t = document.querySelector('#buildGuide').textContent; return g.cast.every(c => c[3].replace(/\([^)]*\)/g, '').split(';').every(s => t.includes(s.trim()) && SPELL.get(lc(s.trim().replace(/^Greater (.+)$/, '$1, Greater'))))); }, key));
    if (shots) { const el = page.locator('#buildGuide .bg'); await el.screenshot({ path: shots + '-guide.png' }); }
    for (const width of [390, 1280, 1920]) { await page.setViewportSize({ width, height: 900 }); ok(`${key}: fits at ${width}`, await ev(() => { const e = document.getElementById('buildGuide'); return e.scrollWidth <= e.clientWidth + 1; })); await shot('guide-' + width); }
    await page.keyboard.press('Escape'); await page.setViewportSize({ width: 390, height: 900 }); await ev(() => document.querySelector('[data-compguide]').scrollIntoView()); await shot('card-390'); await page.setViewportSize({ width: 1400, height: 1000 });
  }
  // The Elephant in the Room: Weapon Focus on every natural attack; without it, on the first or the named one
  const atk = await ev(() => { const f = eitr => { C.eitr = eitr; const a = calcWith({ ...C.comp, feats: [] }, R).attacks, b = calcWith({ ...C.comp, feats: ['Weapon Focus'] }, R).attacks; return b.map((x, i) => x.atk - a[i].atk).join(); }; return [f(true), f(false)]; });
  ok('Weapon Focus', atk[0].split(',').every(x => x === '1') && /^1(,0)+$/.test(atk[1]), atk.join(' | '));
  ok('page errors', !errors.length, errors.join(' | '));
  console.log(`companion-guides: ${n - bad} of ${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
