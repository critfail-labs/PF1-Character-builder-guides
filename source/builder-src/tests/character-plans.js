// The builds of a character profile that fill in what is open (58-character-plans.js; headless Chrome via Playwright).
// Usage: node character-plans.js "<page.html>" [character file.json] [screenshot dir]
// For every profile with a plan: each build at every level from 7 to 20 on a character with only the basics (legal feats, spells of
// the right level, no slot left open), switching, what the player changed, a level-up, taking it out again, save and load, undo.
const path = require('path'), fs = require('fs'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }), shots = process.argv[4], errors = [];
  page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = [], ok = (n, c, more = '') => { out.push(!!c); if (!c || process.env.V) console.log(c ? 'ok  ' : 'FAIL', n, c ? '' : more); }, ev = (f, a) => page.evaluate(f, a);
  const file = process.argv[3] ? fs.readFileSync(process.argv[3], 'utf8') : '';
  await ev(file => { hideStartBar(); PREFS.mode = 'build';
    window.T = { start(id, level) { const p = profileList().find(x => x.id === id), P = p.plan;
      if (file) { C = fromSaved(JSON.parse(file)); C.level = level; C.classLevels = Array(level).fill(P.cls); }
      else { C = blankFor(P.cls); Object.assign(C, { level, gambit: true, eitr: true, archetypes: [P.arch], bond: 'companion', traits: [], alignment: '', profile: { id, got: {} }, gear: [{ item: 'Longspear', market: 5, how: 'bought', effects: '', note: 'mine', worn: true }] }); C.pointBuy[P.raise] = 17; C.feats = {}; C.bonusFeats = [{ n: '', lvl: 7, why: '', bought: true }, { n: 'Undecided ', lvl: 7, why: '', bought: true }]; C.increases = {}; C.skills = {}; C.fcb = {}; }
      ensureLevels(); C = fromSaved(JSON.parse(JSON.stringify(C))); tab = 'start'; render(); },
      bare: () => { const c = JSON.parse(JSON.stringify(C)); for (const k of ['homebrew', 'profile', 'exported', 'builder', 'computed']) delete c[k]; c.classLevels.length = c.level; for (const s of Object.keys(c.prepared)) if (!c.prepared[s].length) delete c.prepared[s]; return JSON.stringify(c); } }; }, file);

  const plans = await ev(() => profileList().filter(p => p.plan).map(p => ({ id: p.id, builds: p.plan.builds.map(b => b.id) })));
  ok('there is a plan', plans.length);
  for (const { id, builds } of plans) {
    await ev(id => T.start(id, 7), id); const card = await page.textContent('[data-plans]');
    ok(id + ': every build is listed', await page.locator('[data-planrow]').count() === builds.length && builds.length === new Set(builds).size); ok('one is recommended', await page.locator('[data-plans] .btn.pri').count() === 1, card.slice(0, 200));
    ok('known names', await ev(id => { const P = profileList().find(p => p.id === id).plan; return P.items.every(i => HBP.byId.get(i)) && P.traits.every(n => TRAIT.get(lc(n))) && companionGuides().some(g => g.key === P.comp.guide) && P.builds.every(b => [...b.bought, ...Object.values(b.feats)].every(n => findFeat(n))); }, id));
    for (let level = 7; level <= 20; level++) { const bad = await ev(([id, level]) => { const bad = [];
      for (const b of profileList().find(p => p.id === id).plan.builds) { T.start(id, level); const gear = JSON.stringify(C.gear), x = planFill(b.id); R = calc(); const say = t => bad.push(b.id + ': ' + t);
        if (JSON.stringify(C.gear) !== gear) say('gear changed'); if (x.left.length) say('no slot for ' + x.left); if (openFeatSlots().length) say('open feat slot');
        for (const f of chosenFeats()) { const c = checkFeat(f.n, f.lvl, f.slot); if (!f.slot.fixed && c.bad.length) say(f.n + ' ' + c.bad); }
        const K = R.casterCalc[0]; for (const s of Object.keys(K.spd)) if (scoreAllows(K, s) && (C.prepared[s] || []).length !== K.spd[s].total) say(`${s}: ${(C.prepared[s] || []).length} of ${K.spd[s].total} spells`);
        const up = { quickened: 4, persistent: 2, dazing: 3, extended: 1 }; for (const [s, l] of Object.entries(C.prepared)) for (const n of l) { const q = spellParts(n), k = q.sp && Object.entries(q.sp.lv).find(([k]) => lc(k) === lc(K.ci.cls)); if (!k || +k[1] + (up[q.tag.replace(/\W/g, '')] || 0) !== +s) say(`${n} is no ${s}-level spell`); }
        if (R.ranksUsed > R.ranksAvail.total || R.bgUsed > R.ranksAvail.bg) say('too many ranks'); if (C.comp.feats.length !== R.comp.feats || !R.comp.attacks) say('companion feats'); if (languagesNow().open) say('language open'); if (!hbPicked().some(e => e.id === 'puppet-hands')) say('tools'); }
      return bad; }, [id, level]); ok(`${id} at ${level}: every build is complete and legal`, !bad.length, bad.join('\n     ')); }

    // ----- with the buttons: fill, switch, own changes, level-up, take out -----
    await ev(id => T.start(id, 9), id); const empty = await ev(() => T.bare()), [A, B, D] = builds, press = async b => { await page.locator(`[data-planrow="${b}"] [data-plan]`).click(); };
    await press(A); ok('says what it did', /Feats/.test(await page.textContent('#rule')) && /in use/.test(await page.textContent(`[data-planrow="${A}"]`))); if (shots) await page.screenshot({ path: path.join(shots, 'filled.png') });
    const first = await ev(() => T.bare()); await press(A); ok('twice is the same as once', await ev(() => T.bare()) === first);
    await press(B); const second = await ev(() => T.bare()); await ev(([id, b]) => { T.start(id, 9); planFill(b); render(); }, [id, B]); ok('switching is the same as starting with that build', second === await ev(() => T.bare()) && second !== first);
    await page.click('#bUndo').catch(() => {}); await ev(([id, b]) => { T.start(id, 9); planFill(b); render(); }, [id, A]);
    await ev(() => { C.feats.c9 = 'Toughness'; C.alignment = 'LN'; C.prepared[1][0] = 'Longstrider'; C.skills.Stealth = 3; render(); }); await press(D);
    ok('what the player changed stays', await ev(() => [C.feats.c9, C.alignment, C.prepared[1].includes('Longstrider')].join()) === 'Toughness,LN,true');
    await page.click('#bUndo'); ok('undo brings the build before back', await ev(() => C.profile.fill.build) === A);
    await ev(id => { T.start(id, 9); }, id); await press(A); await ev(() => { C = fromSaved(JSON.parse(exportText())); render(); }); ok('save and load keep the record', await ev(() => C.profile.fill.set.length > 5 && C.profile.fill.add.length > 5));
    await ev(() => { hbToggle('rendering-diagnosis', false); C.level = 11; C.classLevels.push('Druid', 'Druid'); render(); }); await page.locator('[data-plans] .issue .btn.pri').click();
    ok('after a level-up the new blanks are filled', await ev(b => C.feats.c11 === planBuild(b).feats[11] && C.profile.fill.level === 11, A)); ok('an item taken off stays off', await ev(() => !hbPicked().some(e => e.id === 'rendering-diagnosis')));
    await ev(() => { C.level = 9; C.classLevels.length = 9; render(); }); await page.locator('[data-plan=""]').click(); const back = await ev(() => T.bare()); ok('taken out: as before', back === empty, diff(empty, back));
    await ev(id => { T.start(id, 9); C.comp = { ...C.comp, kind: 'Wolf' }; planFill(planOf().builds[0].id); }, id); ok('another companion stays', await ev(() => C.comp.kind === 'Wolf' && !C.comp.feats.length));
    await ev(id => { C = blankFor('Fighter'); C.gambit = true; C.profile = { id, got: {} }; tab = 'start'; render(); }, id); ok('not for another character', await page.locator('[data-planrow] .btn:not([disabled]):not([data-bguide])').count() === 0 && /character file first/.test(await page.textContent('[data-plans]')));
    await page.selectOption('#profilePick', ''); ok('only while the profile is picked', await page.locator('[data-plans]').count() === 0);
    if (shots) for (const [n, w] of [['pc', 1400], ['phone', 390]]) { await page.setViewportSize({ width: w, height: 1000 }); await ev(id => { T.start(id, 7); }, id); await press(A); await page.locator('[data-plans]').scrollIntoViewIfNeeded(); ok(n + ': nothing sticks out', await ev(() => document.documentElement.scrollWidth <= innerWidth + 1)); await page.locator('[data-plans]').screenshot({ path: path.join(shots, n + '.png') }); }
  }
  ok('a damaged record is dropped', await ev(() => { const c = cleanProfile({ id: 'fallow', got: {}, fill: { build: 'x', level: 'q', set: [[['__proto__', 'a'], null, 'b'], [['gear', '0'], null, 'b'], [['feats', 'c9'], null, {}], 5], add: 'no' } }); return !c.fill.set.length && !c.fill.add.length; }));
  ok('no errors on the page', !errors.length, errors.join('\n'));
  console.log(out.every(Boolean) ? 'PASS' : 'FAIL', out.filter(Boolean).length + '/' + out.length); await browser.close(); process.exit(out.every(Boolean) ? 0 : 1);
})();
/** Where two saved characters differ, for the message. */
function diff(a, b) { const x = JSON.parse(a), y = JSON.parse(b); return Object.keys({ ...x, ...y }).filter(k => JSON.stringify(x[k]) !== JSON.stringify(y[k])).map(k => `${k}: ${JSON.stringify(x[k])} / ${JSON.stringify(y[k])}`).join('\n').slice(0, 1500); }
