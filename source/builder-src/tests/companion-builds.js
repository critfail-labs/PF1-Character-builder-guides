// The guides for everybody's animals (companion-guides/, 75-companion-guides.js). Usage: node companion-builds.js "<page.html>" [screenshot prefix]
// Every ready build at every level, with the official rules and with The Elephant in the Room: legal feats, slots and raises filled, spells the class
// can cast by then; who sees which build; the guides on small and big screens.
const path = require('path'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }), errors = [], shots = process.argv[3]; let n = 0, bad = 0;
  const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } }, ev = (f, a) => page.evaluate(f, a), shot = async name => { if (shots) await page.screenshot({ path: `${shots}-${name}.png` }); };
  page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const guides = await ev(() => companionGuides().filter(g => !g.profile && g.kind === 'animal').map(g => ({ key: g.key, for: g.for, role: g.role, builds: g.builds.map(b => b.n) }))); ok('has guides', guides.length > 9, guides.length);
  // every build at every level, by the rules of the page itself
  const wrong = await ev(() => {
    const out = [], keep = C, need = { Druid: s => 2 * s - 1, Cleric: s => 2 * s - 1, Sorcerer: s => s > 1 ? 2 * s : 1, Hunter: s => 3 * s - 2, Ranger: s => 3 * s + 1, Paladin: s => 3 * s + 1 };
    for (const g of companionGuides().filter(x => !x.profile && x.kind === 'animal')) {
      if (!g.role || !g.for) out.push(g.key + ': no role or no class');
      g.builds.forEach((b, i) => {
        if (!COMP.get(lc(b.on))) return out.push(`${b.n}: no animal ${b.on}`); if (!b.say) out.push(b.n + ': no line');
        for (const eitr of [false, true]) for (let L = 1; L <= 20; L++) {
          C = blankFor('Druid'); C.level = L; ensureLevels(); C.eitr = eitr; C.bond = 'companion'; C.comp = animalBuild(b, L, C.comp || {}); R = calc(); const at = `${b.n} ${eitr ? 'EitR ' : ''}level ${L}: `, c = R.comp;
          if (!c || c.none) { out.push(at + 'no numbers'); break; }
          for (const x of companionFeatIssues(c)) out.push(at + x);
          if (C.comp.feats.length !== c.feats) out.push(`${at}${C.comp.feats.length} of ${c.feats} feats`); if (Object.values(C.comp.incs).filter(Boolean).length !== c.incLv.length) out.push(at + 'raises');
          const seen = C.comp.feats.map(lc).filter(f => f !== 'improved natural armor'); if (new Set(seen).size < seen.length) out.push(at + 'the same feat twice: ' + seen); for (const f of C.comp.feats) if (!findFeat(f)) out.push(at + 'unknown feat ' + f);
        }
        const cls = g.for[0]; for (const [from, , when, what] of b.cast || g.cast) for (const s of what.split(';').map(x => x.trim())) {
          if (/ask a friend|cast nothing|nothing yet|your (animal|mount) comes|your rage/.test(s)) continue; const rec = (D.spells || []).find(x => [s, s.replace(/^Greater (.*)/, '$1, Greater')].includes(x.n)), lv = rec && rec.lv[lc(cls)];
          if (!rec) out.push(`${b.n}: unknown spell ${s}`); else if (!lv) out.push(`${b.n}: ${s} isn't on the ${cls}'s list`); else if (from < need[cls](lv)) out.push(`${b.n}: ${s} at ${from}, a ${cls} has it from ${need[cls](lv)}`);
        }
      });
    }
    C = keep; R = calc(); return [...new Set(out)];
  });
  ok('builds follow the rules', !wrong.length, '\n' + wrong.slice(0, 40).join('\n'));
  // who sees what
  const start = (cls, L, more = {}) => ev(([cls, L, more]) => { hideStartBar(); C = blankFor(cls); C.level = L; ensureLevels(); Object.assign(C, more); tab = 'bond'; render(); }, [cls, L, more]), listed = () => page.locator('[data-guidepick] option').allTextContents();
  await start('Druid', 7, { bond: 'companion' }); const druid = await listed(); ok('a druid sees the druid builds', guides.filter(g => g.for.includes('Druid')).every(g => g.builds.every(b => druid.some(o => o.includes(b)))) && !druid.some(o => /Holy Steed|Warhorse|Destrier/.test(o)), druid.join());
  await page.selectOption('[data-guidepick]', { label: druid.find(o => /Pounce First/.test(o)) }); await page.click('[data-compguide="animal"] [data-compuse]');
  ok('one press puts it on', await ev(() => C.comp.kind === 'Cat, Big (Lion, Tiger)' && C.comp.feats.length === R.comp.feats)); ok('and the numbers are the same', /same numbers/.test(await page.textContent('[data-compguide="animal"]'))); await shot('card');
  await page.click('#bUndo'); ok('undo', await ev(() => !C.comp || !C.comp.kind));
  const sees = async (cls, L, more, want, not) => { await start(cls, L, more); const l = await listed(); ok(`${cls} ${L} sees ${want}`, want.every(w => l.some(o => o.includes(w))) && !not.some(w => l.some(o => o.includes(w))), l.join()); return page.textContent('[data-compguide="animal"]').catch(() => ''); };
  await sees('Hunter', 5, {}, ['Tiger on the Other Side', 'Pounce First', 'The Roc'], ['Warhorse', 'Destrier']);
  ok('a lent guide says who casts', /A druid casts on it at level 5/.test(await (async () => { await page.selectOption('[data-guidepick]', { label: (await listed()).find(o => /The Roc/.test(o)) }); return page.textContent('[data-compguide="animal"]'); })()));
  await sees('Ranger', 5, { hbond: 'companion' }, ['The Wolf at Your Side', 'The Leopard'], ['Pounce First', 'The King']); await sees('Paladin', 5, { choices: { Paladin: { bond: { 5: 'Mount' } } } }, ['The Warhorse'], ['Boar of a Small', 'Pounce First']);
  await sees('Cavalier', 7, {}, ['The Destrier'], ['The Tiger Rider', 'Pounce First']); await sees('Samurai', 7, {}, ['The Destrier'], ['Pounce First']);
  // the animals: what the growth step adds or changes, bonus feats, mindless vermin (75-companion-animals.js)
  const animals = await ev(() => { const at = (n, L, more = {}) => { C = blankFor('Druid'); C.level = L; ensureLevels(); C.bond = 'companion'; C.comp = { ...C.comp, kind: n, ...more }; R = calc(); return R.comp; }, out = {}; const speed = n => [1, 20].map(L => at(n, L).speed).join(' > ');
    out.kangaroo = speed('Kangaroo'); const v = (D.companions || []).map(c => parseComp(c)).filter(P => P.start.abil.Int === null)[0]; out.vermin = v ? [at(v.n, 5).feats, at(v.n, 5, { incs: { 4: 'Int' } }).feats] : []; out.empty = D.companions.filter(c => { const c9 = at(c.n, 9); return !c9 || c9.none || !c9.attacks.length || !(c9.hp.faq > 0) || /undefined|NaN/.test(JSON.stringify([c9.sa, c9.sq, c9.speed])); }).map(c => c.n); return out; });
  ok('the growth step changes the speed', new Set(animals.kangaroo.split(' > ')).size === 2, animals.kangaroo); ok('mindless vermin have no feats until Intelligence is raised', animals.vermin[0] === 0 && animals.vermin[1] > 0, animals.vermin.join()); ok('every animal has numbers', !animals.empty.length, animals.empty.join());
  // the guides
  for (const g of guides) {
    await ev(k => { const b = document.createElement('button'); b.dataset.bguide = k; document.body.append(b); b.click(); b.remove(); }, g.key); await page.waitForSelector('#buildGuide h1');
    ok(g.key + ': opens', await page.isVisible('#buildGuide')); ok(g.key + ': title', await page.textContent('#buildGuide h1') === g.key.split('|')[1]);
    const text = await page.innerText('#buildGuide'), broken = /.{0,30}(undefined|NaN|\[object|\{\{|\[\[|\*\*|\|\]\]).{0,20}/.exec(text); ok(g.key + ': nothing broken', !broken, broken && broken[0]); ok(g.key + ': THIRD-PARTY and HOUSE RULE labels', /THIRD-PARTY/i.test(text) && /HOUSE RULE/i.test(text));
    ok(g.key + ': its builds are in it', g.builds.length < 2 || g.builds.every(b => text.includes(b)));
    for (const width of [390, 1280, 1920]) { await page.setViewportSize({ width, height: 900 }); ok(`${g.key}: fits at ${width}`, await ev(() => { const e = document.getElementById('buildGuide'); return e.scrollWidth <= e.clientWidth + 1; })); }
    if (shots && g === guides[0]) await page.locator('#buildGuide .bg').screenshot({ path: shots + '-guide.png' });
    await page.keyboard.press('Escape'); await page.setViewportSize({ width: 1400, height: 1000 });
  }
  ok('page errors', !errors.length, errors.slice(0, 5).join(' | '));
  console.log(`companion-builds: ${n - bad} of ${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
