// Race points on a standard race (19-race-points.js): printed totals, nothing changes when switched on, taking away and adding
// traits, qualities, alternates, exports and saves. Usage: node tests/race-points.js <page>. Exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1100 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = [], lines = []; let n = 0;
    const is = (what, got, want) => { n++; if (JSON.stringify(got) !== JSON.stringify(want)) fails.push(`${what}: ${JSON.stringify(got)}, wanted ${JSON.stringify(want)}`); }, ok = (what, v) => is(what, !!v, true);
    const start = (race, cls = 'Fighter', level = 5) => { C = blank(); C.cls = cls; C.level = level; ensureLevels(); C.race.mode = 'standard'; C.race.std = race; C.race.name = race; C.race.stdChoice = 'Str'; tab = 'race'; render(); };
    const press = (act, name) => { const b = [...document.querySelectorAll(`#view [data-act="${act}"]`)].find(x => !name || x.dataset.n === name); if (!b) { fails.push(`no button ${act} ${name || ''}`); return; } b.click(); };
    const choose = (p, v) => { const e = document.querySelector(`#view [data-p="${p}"]`); if (!e) { fails.push('no field ' + p); return; } e.value = v; e.dispatchEvent(new Event('change', { bubbles: true })); };
    const part = name => (rpTotal().parts.find(x => x[0] === name) || [])[1];
    const numbers = () => JSON.stringify([calc(), featSlots(), raceSenses(), r20Features({}).map(f => [f.name, f.desc]), racialTexts(), raceProfSources()]);

    // 1. The data: every name exists, printed totals add up, everything else is priced or says so
    for (const [table, printed] of [[RACE_RP, true], [RACE_RP_MATCHED, false]]) for (const [race, rec] of Object.entries(table)) {
      const own = ownRace(race), rows = new Set(own.rows.map(r => r.n)); ok(`${race} is a race`, RACE.get(lc(race)));
      for (const [t, s] of Object.entries(rec.t)) { ok(`${race}: has the trait ${t}`, rows.has(t)); for (const x of rpEntries(s)) if (x.n) ok(`${race}, ${t}: race builder trait ${x.n}`, RB.traits.get(lc(x.n))); }
      for (const t of rec.typeTraits || []) ok(`${race}: type trait ${t}`, own.quals.type.traits.includes(t));
      if (printed) for (const r of own.rows) ok(`${race}: ${r.n} has a price`, r.rp != null);
    }
    for (const r of D.races) { ok(`${r.n}: in a price table`, RACE_RP[r.n] || RACE_RP_MATCHED[r.n]); for (const x of ownRace(r.n).rows) ok(`${r.n}: no dot in ${x.n}`, x.n.trim()); }

    // 2. Every race: switching on changes nothing, off gives the race back, every trait can go and come back
    const total = {};
    for (const r of D.races) {
      start(r.n); const was = numbers(), saved = JSON.stringify(C.race); press('racePointsOn'); is(`${r.n}: on`, pointsOn(), true);
      if (numbers() !== was) fails.push(`${r.n}: switching on changed a number`); n++;
      const t = rpTotal(); total[r.n] = [t.tot, t.open]; if (RACE_RP[r.n]) { is(`${r.n}: printed total`, t.tot, RACE_RP[r.n].total); is(`${r.n}: all priced`, t.open, 0); }
      for (const x of ownRows()) { C.race.points.drop = [x.n]; ok(`${r.n}: ${x.n} is gone`, !stdTraitsHeld().some(y => lc(y.n) === lc(x.n)) && !heldRaceTraits().some(y => ownTraitName(y.n) === x.n)); if (x.rp != null) is(`${r.n}: points back for ${x.n}`, rpTotal().tot, t.tot - x.rp); }
      C.race.points.drop = []; render(); press('racePointsOff'); is(`${r.n}: off`, JSON.stringify(C.race), saved); if (numbers() !== was) fails.push(`${r.n}: switching off changed a number`); n++;
    }

    // 3. The halfling, step by step
    start('Halfling'); document.getElementById('racePtsAsk').value = 15; press('racePointsOn'); is('limit from the box', raceLimit(), 15); is('halfling total', rpTotal().tot, 9);
    let R0 = calc(); const skill = k => calc().skill[k].total;
    const climb = skill('Climb'); press('ownDrop', 'Sure-Footed'); is('two skill bonuses back', rpTotal().tot, 5); is('Climb -2', skill('Climb'), climb - 2);
    press('ownBack', 'Sure-Footed'); is('put back', [rpTotal().tot, skill('Climb')], [9, climb]);
    const will = calc().save.will.total; press('ownDrop', 'Halfling Luck'); is('Will without luck', calc().save.will.total, will - 1);
    press('rbtAdd', 'Flexible Bonus Feat'); is('bonus feat costs 4', rpTotal().tot, 11); ok('and gives a feat slot', featSlots().some(s => s.key === 'race'));
    choose('race.points.speed', 'Normal Speed'); is('normal speed', [ownLand(), calc().speed.total, rpTotal().tot], [30, 30, 12]);
    choose('race.points.size', 'Medium'); is('medium', [sizeNameNow(), calc().ac.total], ['Medium', R0.ac.total - 1]);
    press('rbtAdd', 'Advanced Dexterity'); is('+2 Dexterity more', raceMods().Dex, 4);
    choose('race.points.abilQ', 'Flexible'); choose('race.points.abilPick.s.0', 'Str'); choose('race.points.abilPick.s.1', 'Con'); is('own modifiers', raceMods(), { Str: 2, Dex: 2, Con: 2, Int: 0, Wis: 0, Cha: 0 });
    choose('race.points.type', RB.types.find(t => /^Outsider/.test(t.n)).n); ok('the type brings its sense', raceSenses().some(x => /darkvision/i.test(x)));
    ok('still a halfling', isOfRace('halfling') === true && ownFcbRaces().includes('Halfling')); is('not an elf', isOfRace('elf'), false);
    const json = JSON.stringify(C), tot = rpTotal().tot; C = fromSaved(JSON.parse(json)); is('a save keeps it', rpTotal().tot, tot); render();
    const names = r20Features({}).map(f => f.name).join('|'); ok('exports have the bought trait', /Flexible Bonus Feat/.test(names)); ok('and the changed speed', /Base speed: Normal Speed/.test(names)); ok('not the dropped one', !/Halfling Luck/.test(names)); ok('not the old speed', !/Slow Speed/.test(names));
    R = calc(); document.getElementById('sheet').innerHTML = ''; ok('the sheet shows the points', /Halfling \(\d+ RP\)/.test(sheetPage1(R) + sheetRace())); ok('and what was bought', /bought, 4 RP/.test(sheetRace())); tab = 'race'; render();
    press('racePointsOff'); is('normal halfling', [raceMods(), ownLand(), sizeNameNow()], [{ Str: -2, Dex: 2, Con: 0, Int: 0, Wis: 0, Cha: 2 }, 20, 'Small']); press('racePointsOn'); is('changes come back', rpTotal().tot, tot);
    choose('race.std', 'Elf'); is('another race starts fresh', [pointsOn(), rpTotal().tot, raceLimit()], [true, 10, 15]);

    // 4. Alternate traits: carried over, keep the points of what they replace; repeats and limits count the race's own
    start('Halfling'); const alt = raceTraitsOf('Halfling').find(t => t.kind === 'alternate' && (t.repl || []).join() === 'Sure-Footed'); press('raceAlt', alt.n); const before = numbers(); press('racePointsOn'); ok('alternate carries over', numbers() === before); is('and keeps the points', [rpTotal().tot, part(alt.n)], [9, 4]);
    press('raceAlt', alt.n); press('ownDrop', 'Sure-Footed'); press('raceAlt', alt.n); is('taking a swap puts its trait back first', [C.race.points.drop, rpTotal().tot], [[], 9]);
    start('Halfling'); press('racePointsOn'); is('three skill bonuses already', builtCount('Skill Bonus'), 3); ok('so no fourth', ![...document.querySelectorAll('[data-act="rbtAdd"]')].some(b => b.dataset.n === 'Skill Bonus'));
    start('Kobold'); press('racePointsOn'); const ac = calc().ac.total; press('rbtAdd', 'Improved Natural Armor'); is('natural armor stacks', calc().ac.total, ac + 1);
    start('Gathlain'); press('racePointsOn'); press('rbtAdd', 'Flight'); is('one step of flight', [part('Flight'), calc().moves ? 1 : 1, flyManeuver(50)], [2, 1, 'average']);
    start('Aasimar'); press('racePointsOn'); is('darkvision is free for an outsider', part('Darkvision'), 0); choose('race.points.type', 'Humanoid'); is('not for a humanoid', part('Darkvision'), 2);
    // a trait without a price
    start('Kitsune'); press('racePointsOn'); const open = rpTotal(); ok('unpriced traits are counted', open.open > 0); const box = document.querySelector('[data-own-rp="Kitsune Magic"]'); ok('and have a box', box); if (box) { box.value = '3'; box.dispatchEvent(new Event('change', { bubbles: true })); is('typed price', [rpTotal().tot, rpTotal().open], [open.tot + 3, open.open - 1]); }
    // the custom race on the same character is left alone
    start('Human'); C.race.traits = [{ n: 'Fearless', param: '', effect: '' }]; render(); press('racePointsOn'); press('rbtAdd', 'Climb'); is('custom race kept apart', C.race.traits.length, 1);
    // odd files
    C = fromSaved(Object.assign(JSON.parse(JSON.stringify(C)), { race: Object.assign({}, C.race, { points: { on: true, limit: '<b>', drop: 'x', traits: [null, { n: 'Climb', effect: {} }], own: { a: 'z' } } }) })); render(); is('a broken file opens', [raceLimit(), builtTraits().length], [25, 1]);
    lines.push('totals (points, parts without a price): ' + Object.entries(total).map(([k, [t, o]]) => `${k} ${t}${o ? '+' + o + '?' : ''}`).join(', '));
    return { fails, lines, n };
  });
  for (const l of out.lines) console.log(l); for (const f of out.fails) console.log('FAIL', f); for (const e of errors) console.log('PAGE ERROR', e);
  console.log(`${out.n} checks, ${out.fails.length} failed, ${errors.length} page errors`); await browser.close(); process.exit(out.fails.length || errors.length ? 1 : 0);
})();
