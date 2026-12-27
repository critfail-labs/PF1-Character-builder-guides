// Start-up (v0.48.1). 1: every ready-made build, weapon, feat and item gives the same numbers as the first character of a page (no result
// from before, R = null) as later on. 2: a kept character that can't be opened is set aside, never lost, and the page is never empty.
// Usage: node tests/safe-start.js <page>.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const url = 'file://' + path.resolve(process.argv[2]);
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
  const PARTS = 4;
  const first = async part => {
    const page = await browser.newPage(); await page.goto(url); await page.waitForFunction(() => document.querySelector('#tabs button'));
    const out = await page.evaluate(([part, PARTS]) => {
      const bad = []; let n = 0; const text = r => Object.fromEntries(Object.entries(r).map(([k, v]) => { try { return [k, JSON.stringify(v)]; } catch (e) { return [k, '']; } }));
      const same = label => { n++; try { C = readSaved(JSON.stringify(C)); useClass(C.cls, C.guide); R = null; const a = text(R = calc()); R = calc(); const b = text(R = calc()); const k = Object.keys(b).filter(k => a[k] !== b[k]); if (k.length) bad.push(`${label}: ${k} not the same the first time`); } catch (e) { bad.push(`${label}: ${e.message}`); } };
      let i = 0; const mine = () => i++ % PARTS === part;
      for (const c of Object.keys(D.guides)) D.guides[c].forEach((g, gi) => (fullGuide(g).builds || []).forEach((_, bi) => { if (!mine()) return; C = loadTemplate(c, gi, bi); for (const l of [7, 20]) { C.level = l; ensureLevels(); same(`${c} build ${gi}/${bi} at ${l}`); } }));
      for (const c of Object.keys(D.classes)) if (mine()) { C = blankFor(c); C.level = 12; ensureLevels(); quickPicks(); same(`${c}, quick picks`); }
      const weapons = D.equipment.filter(x => /^weapons-/.test(x.g || '')).map(x => x.n), some = (list, size) => Array.from({ length: Math.ceil(list.length / size) }, (_, k) => list.slice(k * size, k * size + size));
      for (const w of some([...weapons, ...weapons.filter(x => /composite/i.test(x)).map(x => `+1 ${x} (Str +4)`)], 8)) if (mine()) { C = blankFor('Fighter'); C.pointBuy.Str = 8; ensureLevels(); C.attacks = w.map(x => ({ weapon: x, hand: 'one' })); same(w.join(', ')); }
      for (const f of some(D.feats.map(x => x.n), 8)) if (mine()) { C = blankFor('Fighter'); C.level = 20; ensureLevels(); C.bonusFeats = f.map(x => ({ n: x, src: 'test' })); C.attacks = ['Longsword', 'Composite longbow', 'Unarmed strike', 'Dagger'].map(x => ({ weapon: x, hand: 'one' })); same(f.join(', ')); }
      const things = [...D.items, ...D.equipment], armor = things.filter(x => x.arm || /^armor-/.test(x.g || '')), wear = l => { C = blankFor('Fighter'); ensureLevels(); C.gear = l.map(x => ({ item: x, effects: gearEffectGuess(x, '', null), cost: 0 })); };
      for (const x of armor) if (mine()) { wear([x.n]); same(x.n); }
      for (const l of some(things.filter(x => !armor.includes(x)).map(x => x.n), 30)) if (mine()) { wear(l); same(`${l[0]} to ${l[l.length - 1]}`); }
      if (part === 0) for (const [x, w, made] of [['+1 Adamantine Breastplate', 'medium', 'medium'], ['Mithral Breastplate', 'light', 'medium'], ['Elven Chain', 'light', 'light'], ['+2 full plate', 'heavy', 'heavy']]) { n++; const got = [armorTypeOf({ item: x }), armorTypeOf({ item: x }, true)].join(); if (got !== `${w},${made}`) bad.push(`${x}: ${got}`); }
      return { n, bad };
    }, [part, PARTS]);
    n += out.n; fails.push(...out.bad); await page.close();
  };

  /* a page opened with what the browser kept */
  const open = async (kept, more = {}) => {
    const ctx = await browser.newContext({ acceptDownloads: true }), page = await ctx.newPage(), errors = []; page.on('pageerror', e => errors.push(e.message));
    await page.addInitScript(([kept, more]) => {
      if (!sessionStorage.seen) { sessionStorage.seen = 1; for (const [k, v] of Object.entries(kept)) localStorage.setItem(k, v); }
      if (more.full) { const set = Storage.prototype.setItem; Storage.prototype.setItem = function (k, v) { if (k === 'pf1-builder-held') throw new Error('full'); return set.call(this, k, v); }; }
      if (more.noTabs) new MutationObserver(() => { const t = document.getElementById('tabs'); if (t) t.remove(); }).observe(document, { childList: true, subtree: true }); // before the app starts
    }, [kept, more]);
    const go = async f => { await f(); await page.waitForFunction(() => document.getElementById('view').innerHTML); await page.waitForTimeout(150); };
    await go(() => page.goto(url)); return { ctx, page, errors, again: () => go(() => page.reload()), look: () => page.evaluate(() => ({ kept: localStorage.getItem('pf1-builder-v2'), held: JSON.parse(localStorage.getItem('pf1-builder-held') || '[]'), tabs: document.querySelectorAll('#tabs button').length, name: typeof C !== 'undefined' && C ? C.name : '', win: !!document.querySelector('#held:not([hidden])'), hello: !document.getElementById('startBar').hidden, count: document.getElementById('ncls').textContent })) };
  };
  const opens = async () => {
    const start = await open({}); let L = await start.look(); want('nothing kept: tabs', L.tabs > 5, true); want('nothing kept: no window', L.win || L.hello, false);
    const make = f => start.page.evaluate(f);
    const bow = await make(() => { C = blankFor('Slayer'); C.name = 'Bow Test'; ensureLevels(); C.attacks.push({ weapon: '+1 composite longbow (Str +4)', hand: 'two' }); render(); return JSON.stringify(C); });
    const broken = await make(() => { const c = JSON.parse(JSON.stringify(C)); c.name = 'Broken Test'; c.increases = null; return JSON.stringify(c); });
    await start.ctx.close();
    const b = await open({ 'pf1-builder-v2': bow }); L = await b.look(); want('composite bow opens', [L.name, L.tabs > 5, L.hello, L.win, b.errors.length], 'Bow Test,true,true,false,0'); await b.ctx.close();

    const x = await open({ 'pf1-builder-v2': broken }); L = await x.look(); want('broken: the page works', [L.tabs > 5, L.count > 40, L.win, x.errors.length], 'true,true,true,0'); want('broken: held as it was', L.held.length === 1 && L.held[0].text === broken && L.held[0].name, 'Broken Test');
    await x.page.click('[data-held="again"]'); L = await x.look(); want('try again: still held, the other one still open', [L.held.length, L.name === 'Broken Test', L.win], '1,false,true'); want('no Remove before it is saved', await x.page.locator('[data-held="drop"]').count(), 0);
    const [d] = await Promise.all([x.page.waitForEvent('download'), x.page.click('[data-held="file"]')]); want('its file', require('fs').readFileSync(await d.path(), 'utf8') === broken && d.suggestedFilename(), 'Broken Test.json');
    await x.again(); L = await x.look(); want('next start: still held', [L.held.length, L.win], '1,true');
    await x.page.evaluate(t => { const l = JSON.parse(localStorage.getItem('pf1-builder-held')); l[0].text = t; localStorage.setItem('pf1-builder-held', JSON.stringify(l)); }, bow); await x.page.click('[data-held="again"]'); L = await x.look(); want('opens once the fault is gone', [L.name, L.held.length, L.win, JSON.parse(L.kept).name], 'Bow Test,0,false,Bow Test'); await x.ctx.close();

    for (const [label, text] of [['not readable', '{"name":"Half'], ['unknown class', JSON.stringify({ ...JSON.parse(bow), cls: 'Nobody' })]]) { const y = await open({ 'pf1-builder-v2': text }); L = await y.look(); want(label, [L.tabs > 5, L.held.length && L.held[0].text === text, L.win], 'true,true,true'); await y.ctx.close(); }
    const f = await open({ 'pf1-builder-v2': broken }, { full: true }); await f.page.evaluate(() => render()); L = await f.look(); want('no room: not written over', [L.kept === broken, L.tabs > 5], 'true,true'); await f.ctx.close();
    const z = await open({ 'pf1-builder-v2': bow }, { noTabs: true }); want('no start at all: a message', await z.page.evaluate(() => /could not start/.test(document.getElementById('view').textContent)), true); want('no start at all: kept', await z.page.evaluate(() => localStorage.getItem('pf1-builder-v2')) === bow, true); await z.ctx.close();
  };
  await Promise.all([opens(), ...Array.from({ length: PARTS }, (_, p) => first(p))]);
  for (const f of fails.slice(0, 40)) console.log('FAIL', f);
  console.log(`safe-start: ${n} checks; ${fails.length} failures`); await browser.close(); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
