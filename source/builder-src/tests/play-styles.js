// Play styles, ready-made builds and the weapon a plan names (v0.44). Uses the real buttons and lists.
// Usage: node play-styles.js "<page.html>" [screenshot prefix] [slice i/n of the "every listed build" check]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button') && PSTYLE.counted);
  const shot = process.argv[3], [part, parts] = (process.argv[4] || '0/1').split('/').map(Number);
  const start = o => page.evaluate(o => { C = Object.assign(blankFor('Bard'), { level: 8 }, o); PSTYLE.open = PSTYLE.q = ''; PREFS.styleCls = false; tab = 'start'; render(); }, o || {});
  if (part === 0) {
    // the data: 31 styles, every listed build exists; the strong ones (top quarter) best first, then about as many fun ones with a reason
    const data = await page.evaluate(() => PLAY_STYLES.map(s => ({ id: s.id, listed: (PLAY_STYLE_BUILDS[s.id] || []).length, found: styleBuilds(s.id).length, scores: styleBuilds(s.id).filter(b => !b.fun).map(b => b.score), fun: styleBuilds(s.id).filter(b => b.fun).map(b => b.score), order: styleBuilds(s.id).map(b => +!!b.fun).join('').search('10') < 0, once: new Set(styleBuilds(s.id).map(b => b.n + b.cls + b.pitch)).size, words: !!(s.n && s.hint && s.test) })));
    ok('31 styles', data.length === 31, data.length); ok('ids once', new Set(data.map(d => d.id)).size === 31);
    for (const d of data) { ok(d.id + ' has builds', d.listed > 0); ok(d.id + ' all found', d.listed === d.found, `${d.found} of ${d.listed}`); ok(d.id + ' top quarter, best first', d.scores.every((s, i) => s >= 75 && (!i || s <= d.scores[i - 1])), d.scores); ok(d.id + ' texts', d.words);
      ok(d.id + ' fun half', d.fun.every(s => s < 75) && Math.abs(d.fun.length - d.scores.length) <= Math.max(2, d.scores.length * .35), `${d.scores.length} strong, ${d.fun.length} fun`); ok(d.id + ' fun after strong', d.order); ok(d.id + ' each once', d.once === d.listed); }
    // the card: a button opens its list, another click closes it, focus stays on the button
    await start(); ok('buttons', (await page.$$('#playStyles [data-act="style"]')).length === 31); ok('closed at first', !await page.$('#styleTable'));
    await page.click('[data-act="style"][data-s="guns"]'); ok('opens', !!await page.$('#styleTable')); ok('focus', await page.evaluate(() => document.activeElement.dataset.s === 'guns'));
    const guns = await page.evaluate(() => [...document.querySelectorAll('#styleTable tr')].slice(1).map(r => r.textContent)); ok('guns from several classes', new Set(await page.evaluate(() => styleBuilds('guns').map(b => b.cls))).size > 2, guns.length); ok('Longcast is a gun build', guns.some(t => /Longcast/.test(t)));
    if (shot) await (await page.$('#playStyles')).screenshot({ path: shot + '-guns.png' });
    await page.keyboard.press('Enter'); ok('closes from the keyboard', !await page.$('#styleTable'));
    // the picked class filters the styles; unpicking it shows all of them and leaves the character alone
    const styles = () => page.$$eval('#playStyles [data-act="style"]', l => l.map(b => [b.dataset.s, parseInt(b.querySelector('span').textContent)])), same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
    const want = (cls, old = false) => page.evaluate(([cls, old]) => PLAY_STYLES.map(s => [s.id, styleBuilds(s.id, old).filter(b => b.cls.toLowerCase().includes(cls)).length]).filter(x => x[1]), [cls, old]);
    await start({ name: 'Mine' }); await page.evaluate(() => { PREFS.styleCls = false; render(); }); ok('all at first', (await styles()).length === 31);
    await page.click('[data-act="cls"][data-cls="Bard"]'); const bard = await styles(); ok('only styles with bards', bard.length < 31 && same(bard, await want('bard')), JSON.stringify(bard)); ok('no zero', bard.every(x => x[1] > 0));
    await page.click(`#playStyles [data-s="${bard[0][0]}"]`); const seen = await page.$$eval('#styleTable [data-act="styleBuild"]', l => l.map(b => +b.dataset.i)); ok('its rows', seen.length === bard[0][1] && await page.evaluate(([s, l]) => l.every(i => /Bard/.test(styleBuilds(s)[i].cls)), [bard[0][0], seen]));
    await page.click('[data-act="cls"][data-cls="Bard"]'); ok('unpicked', (await styles()).length === 31 && await page.evaluate(() => C.name === 'Mine' && C.cls === 'Bard')); ok('focus stays on the class', await page.evaluate(() => document.activeElement.dataset.cls === 'Bard'));
    await page.click('#playStyles [data-act="styleAll"]'); ok('picked from the card', same(await styles(), bard)); await page.click('#playStyles [data-act="styleAll"]'); ok('and unpicked', (await styles()).length === 31);
    await page.click('[data-act="cls"][data-cls="Rogue (Unchained)"]'); ok('chained and unchained are one', same(await styles(), await want('rogue')));
    await page.click(`#playStyles [data-s="assassin"]`); const pick = await page.$eval('#styleTable [data-act="styleBuild"]', b => styleBuilds('assassin')[+b.dataset.i].n); await page.click('#styleTable [data-act="styleBuild"]'); ok('builds the filtered row', await page.evaluate(n => JSON.stringify(C.template).includes(n), pick), pick);
    // the search box: styles, builds, classes and words of the description; the cursor stays; it works with the class
    await start(); await page.evaluate(() => { PREFS.styleCls = false; render(); }); await page.click('#styleq'); await page.keyboard.type('longcast'); ok('finds a build', (await styles()).some(x => x[0] === 'guns') && (await styles()).length < 5); ok('cursor stays', await page.evaluate(() => document.activeElement.id === 'styleq' && document.activeElement.value === 'longcast'));
    await page.fill('#styleq', 'Shapechanger'); ok('finds a style whole', (await styles()).some(x => x[0] === 'shape' || x[1] > 5)); await page.fill('#styleq', 'fighter mounted'); ok('every word counts', (await styles()).length > 0 && (await styles()).length < 12);
    await page.fill('#styleq', 'zzzz'); ok('nothing found says so', !(await styles()).length && /Nothing found/.test(await page.textContent('#styleBody')));
    const lost = await page.evaluate(() => { for (const s of PLAY_STYLES) for (const b of styleBuilds(s.id, true)) if (!PLAY_STYLES.some(t => styleBuilds(t.id).some(x => lc(b.n).split(' ').every(w => styleText(t, x).includes(w))))) return b.n; }); await page.fill('#styleq', lost); ok('finds a legacy build', /legacy/.test(await page.textContent('#styleBody')), lost);
    await page.fill('#styleq', ''); ok('cleared', (await styles()).length === 31);
    await page.setViewportSize({ width: 390, height: 800 }); await page.click('[data-act="cls"][data-cls="Fighter"]'); await page.fill('#styleq', 'bow'); await page.click('#styleBody [data-act="style"]'); ok('fits a phone', await page.evaluate(() => document.documentElement.scrollWidth) <= 390); if (shot) await (await page.$('#playStyles')).screenshot({ path: shot + '-phone.png' }); await page.setViewportSize({ width: 1500, height: 1000 });
    // one click builds it at the level on screen, and Undo brings the old character back
    await start({ name: 'Old one', level: 6 }); await page.click('[data-act="style"][data-s="tank"]'); await page.click('#styleTable [data-act="styleBuild"][data-i="0"]');
    const built = await page.evaluate(() => ({ lv: C.level, name: C.name, hp: R.hp.main, gear: C.gear.length, tab })); ok('built at level 6', built.lv === 6 && built.name !== 'Old one' && built.gear > 3 && built.tab === 'start', JSON.stringify(built));
    await page.click('#bUndo'); ok('undo', await page.evaluate(() => C.name) === 'Old one');
    // plain mode hides it
    ok('plain mode', await page.evaluate(() => { const was = PREFS.plain; PREFS.plain = true; const h = VIEWS.start(R); PREFS.plain = was; return !/id="playStyles"/.test(h) || !plainMode; }));
    // ready-made builds: in the class's list, in Quick build's plans, playable at every level
    const rows = async cls => { await page.evaluate(c => { C = blankFor(c); tab = 'start'; render(); }, cls); return page.$$eval('#tplTable [data-act="ready"]', l => l.map(b => b.dataset.n)); };
    await rows('Slayer'); ok('Slayer has Quiet Contract', await page.$$eval('#tplTable [data-act="classBuild"]', l => l.some(b => b.dataset.n === 'Quiet Contract'))); // on the class list since that list was tested ok('Magus has Longcast', (await rows('Magus')).includes('Longcast')); ok('Bard has none', !(await rows('Bard')).length);
    await page.evaluate(() => { C = blankFor('Slayer'); C.level = 5; tab = 'start'; render(); }); await page.click('#tplTable [data-act="classBuild"][data-n="Quiet Contract"]');
    const quiet = await page.evaluate(() => ({ cls: C.cls, g: C.gambit, e: C.eitr, ac: R.ac.total, hp: R.hp.house, init: R.init.total, gun: C.attacks[0].weapon, said: document.getElementById('rule').textContent }));
    ok('Quiet Contract as tested at 5', quiet.cls === 'Slayer' && quiet.g && quiet.e && quiet.ac === 24 && quiet.hp === 38 && quiet.init === 16 && quiet.gun === '+1 rifle', JSON.stringify(quiet)); ok('says what it turned on', /HOUSE RULE/.test(quiet.said) && /THIRD-PARTY/.test(quiet.said));
    if (shot) await page.screenshot({ path: shot + '-quiet.png' });
    await page.evaluate(() => { C = blankFor('Magus'); render(); }); await page.click('#bQuick'); await page.selectOption('[data-qb="path"]', 'ready|Longcast'); await page.selectOption('[data-qb="level"]', '12'); await page.click('[data-qb="go"]');
    ok('Longcast from Quick build', await page.evaluate(() => C.level === 12 && C.cls === 'Magus' && C.archetypes.includes('Eldritch Archer')));
    for (const [name, l, issues, left, casts] of await page.evaluate(() => { const out = []; for (const r of READY_BUILDS) for (let l = 1; l <= 20; l++) { loadReady(r, l); out.push([r.n, l, openItems(R).filter(o => o.bad && o.id !== 'gambit:3pp').map(o => o.title + ': ' + S(o.body).slice(0, 160)), R.wealth.left, (R.casterCalc || []).length]); } return out; }))
      { ok(`${name} ${l}: nothing wrong`, !issues.length, issues.join(' | ')); ok(`${name} ${l}: within wealth`, left >= 0, left); }
    // the weapon a plan names
    for (const [plan, cls, want] of [['The Holy Gun', 'Paladin', 'pistol'], ['The Lore Warden Tripper', 'Fighter', 'guisarme'], ['The Mounted Lancer', 'Fighter', 'lance'], ['The Steel Hound', 'Investigator', 'pistol']]) {
      const got = await page.evaluate(plan => { C = blankFor('Bard'); C.gambit = C.eitr = true; C.level = 8; for (const g of D.guide_list) for (const b of g.build_paths || []) if (b.name === plan) { qbBuildPlan(g, b); return [C.cls, C.attacks.map(a => a.weapon).join(', '), R.wealth.left]; } }, plan);
      ok(plan, got && got[0] === cls && got[1].toLowerCase().includes(want) && got[2] >= 0, got); }
    // the race made for a plan: kinds, scores, a plan that needs its own race, and Quick build's list
    const raced = (plan, kind) => page.evaluate(([plan, kind]) => { C = blankFor('Bard'); C.gambit = C.eitr = true; C.level = 8; for (const g of D.guide_list) for (const b of g.build_paths || []) if (b.name === plan) { qbBuildPlan(g, b, PLAN_RACE + kind); return { mode: C.race.mode, std: C.race.std, name: C.race.name, size: C.race.size, mods: C.race.abilMods, traits: C.race.traits.map(t => t.n), human: !!featSlots().find(s => /^race/.test(s.key)) }; } }, [plan, kind]);
    const smiter = await raced('The Two-Handed Smiter', ''); ok('a smiter: Str and Cha, a bonus feat', smiter.mode === 'custom' && smiter.mods.Str === 2 && smiter.mods.Cha === 4 && smiter.traits.filter(t => t === 'Advanced Strength').length === 3 && smiter.human, JSON.stringify(smiter));
    ok('a tank: natural armor', (await raced('The Phalanx Wall', 'tank')).traits.includes('Improved Natural Armor')); const pistol = await raced('The Pistolero', 'stealth'); ok('a sneaky gunner: small, Dex, no Str', pistol.size === 'Small' && pistol.mods.Dex === 4 && pistol.mods.Str === -2, JSON.stringify(pistol));
    const elf = await raced('The Half-Elf Wild Caller', ''); ok('a plan that needs its race keeps it', elf && elf.mode === 'standard' && elf.std === 'Half-Elf', JSON.stringify(elf));
    await page.evaluate(() => { C = blankFor('Fighter'); C.level = 5; render(); }); await page.click('#bQuick'); await page.selectOption('[data-qb="race"]', 'custom:'); await page.click('[data-qb="go"]'); ok('in Quick build', await page.evaluate(() => C.race.mode === 'custom' && rpTotal().tot === 25));
    ok('mounted barbarian builds fast', await page.evaluate(() => { const g = D.guide_list.find(g => /^Barbarian/.test(g.title)), b = g.build_paths.find(p => p.name === 'The Mounted Fury'); const t = performance.now(); qbBuildPlan(g, b); return performance.now() - t; }) < 3000);
  }
  // every listed build builds, within its wealth, with a hit in it or spells
  const list = await page.evaluate(() => PLAY_STYLES.flatMap(s => styleBuilds(s.id).map((b, i) => [s.id, i, b.n])).filter((x, i, a) => a.findIndex(y => y[2] === x[2]) === i));
  for (let i = part; i < list.length; i += parts) { const [s, k, name] = list[i];
    const r = await page.evaluate(([s, k]) => { C = blankFor('Bard'); C.level = 5; try { playStyleAct('styleBuild', { dataset: { s, i: k } }); return { left: R.wealth.left, can: R.attacks.length + (R.casterCalc || []).length, rp: C.race.mode === 'custom' ? rpTotal().tot : 25, traits: C.race.mode === 'custom' ? C.race.traits.length : 9 }; } catch (e) { return { err: String(e.stack || e).slice(0, 200) }; } }, [s, k]);
    ok(`builds: ${name}`, !r.err && r.left >= 0 && r.can > 0 && r.rp === 25 && r.traits > 3, JSON.stringify(r)); }
  ok('page errors', !errors.length, errors.join(' | '));
  console.log(`play-styles: ${n - bad} of ${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
