// Racial traits with a choice that is no skill (19-race-trait-choices.js): a terrain, a foe, an energy...
// Usage: node tests/race-choices.js <page> [picture.png]. Exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1100 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0;
    const is = (what, got, want) => { n++; if (JSON.stringify(got) !== JSON.stringify(want)) fails.push(`${what}: ${JSON.stringify(got)}, wanted ${JSON.stringify(want)}`); }, ok = (what, v) => is(what, !!v, true);
    const start = (race, alts = []) => { C = blank(); C.cls = 'Fighter'; C.level = 5; ensureLevels(); if (race) { C.race.mode = 'standard'; C.race.std = race; } tab = 'race'; render(); for (const a of alts) press('raceAlt', a); };
    const press = (act, name) => { const b = [...document.querySelectorAll(`#view [data-act="${act}"]`)].find(x => x.dataset.n === name); if (!b) { fails.push(`no button ${act} ${name}`); return; } b.click(); };
    const field = p => document.querySelector(`#view [data-p="${p}"]`);
    const choose = (p, v) => { const e = field(p); if (!e) { fails.push('no field ' + p); return; } e.value = v; if (e.value !== v) fails.push(`${p} does not offer ${v}`); e.dispatchEvent(new Event('change', { bubbles: true })); };
    const fx = re => collectEffects().filter(e => re.test(e.t) && /^Race: /.test(e.src)).map(e => `${e.v != null ? sgn(e.v) : e.set} ${e.cond || ''}`.trim()), sheet = () => { const d = document.createElement('div'); d.innerHTML = sheetRace(); return d.textContent; };
    const exported = name => (r20Features({}).find(f => f.name.startsWith(name)) || {}).desc || '';

    // Camouflage in the race builder, then the same trait bought with race points
    start(); press('rbtAdd', 'Camouflage'); is('open', racePicksOpen().map(p => p.n), ['Camouflage']);
    ok('in the row of the trait', field('race.picks.Camouflage.0').closest('tr')); is('eleven terrains', field('race.picks.Camouflage.0').options.length, 12); ok('a step asks for it', STEP_TODO.race(calc()).some(s => /racial traits/.test(s.t) && !s.done));
    choose('race.picks.Camouflage.0', 'Swamp'); is('bonus names the swamp', fx(/Stealth/), ['+4 when in chosen terrain (swamp)']); is('nothing open', racePicksOpen().length, 0);
    ok('sheet', /Camouflage.*Swamp/.test(sheet())); ok('export', /Chosen: Swamp/.test(exported('Camouflage'))); ok('on the tab', /when in chosen terrain \(swamp\)/.test(document.getElementById('view').textContent));
    C = fromSaved(JSON.parse(JSON.stringify(C))); is('a save keeps it', fx(/Stealth/), ['+4 when in chosen terrain (swamp)']);
    { const old = JSON.parse(JSON.stringify(C)); delete old.race.picks; C = fromSaved(old); is('an older save keeps its bonus', fx(/Stealth/), ['+4 when within that terrain type']); }
    start('Halfling'); enableRacePoints(); render(); press('rbtAdd', 'Camouflage'); choose('race.picks.Camouflage.0', 'Forest'); is('with race points', fx(/Stealth/), ['+4 when in chosen terrain (forest)']); ok('and on the sheet', /Camouflage.*Forest/.test(sheet()));
    start('Grippli'); is('the grippli\'s own has no choice', racePicks().length, 0);

    // the others that name a terrain or a foe
    start('Ghoran', ['Natural Camouflage']); is('ghoran terrains', [...field('race.picks.Natural Camouflage.0').options].slice(1).map(o => o.value), ['Cold', 'Desert', 'Forest', 'Jungle', 'Mountain', 'Plains', 'Swamp', 'Underground']);
    choose('race.picks.Natural Camouflage.0', 'Jungle'); is('ghoran', fx(/Stealth/), ['+4 when in chosen terrain (jungle)']);
    start('Gnome', ['Bond to the Land']); choose('race.picks.Bond to the Land.0', 'Plains'); is('gnome', fx(/ac/i).filter(x => /terrain/.test(x)), ['+2 when in chosen terrain (plains)']);
    start(); for (const t of ['Bond to the Land', 'Ancient Foe', 'Defensive Training, Lesser', 'Hatred', 'Terrain Stride']) press('rbtAdd', t);
    choose('race.picks.Bond to the Land.0', 'Cold'); choose('race.picks.Ancient Foe.0', 'Dragon'); choose('race.picks.Defensive Training, Lesser.0', 'Humanoid (giant)'); choose('race.picks.Hatred.0', 'Undead'); is('one foe is enough for Hatred', racePicksOpen().map(p => p.n), ['Terrain Stride']);
    is('AC', fx(/^cond:ac/i).sort(), ['+2 vs dragon', '+2 when in chosen terrain (cold)', '+4 vs humanoid (giant)']); is('grapple', fx(/cmb/), ['+2 when used to grapple dragon']); is('Hatred', fx(/attack/), ['+1 vs undead']);
    choose('race.picks.Hatred.0', 'Humanoid (orc)'); choose('race.picks.Hatred.1', 'Humanoid (giant)'); is('two foes', fx(/attack/), ['+1 vs humanoid (orc) or humanoid (giant)']);

    // fey magic: a terrain and four spells
    start('Elf', ['Fey Magic']); is('three sets', racePicks().map(p => p.picks.length), [1, 3, 1]); choose('race.picks.Fey Magic.0', 'Forest'); choose('race.picks.Fey Magic (0-level druid spells).0', 'Guidance');
    ok('not twice', ![...field('race.picks.Fey Magic (0-level druid spells).1').options].some(o => o.value === 'Guidance')); choose('race.picks.Fey Magic (1st-level druid spell).0', 'Entangle'); ok('all on the sheet', /Forest.*Guidance.*Entangle/.test(sheet()));
    // energies: one counted each, the suli loses the other three
    const resist = () => collectEffects().filter(e => /^resist:/.test(e.t) && /^Race/.test(e.src)).map(e => `${e.t.slice(7)} ${e.set}`).sort();
    start('Suli', ['Energy Strike (Su)']); is('suli before', resist().length, 4); choose('race.picks.Energy Strike (Su).0', 'Icewalk (cold)'); is('suli after', resist(), ['cold 5']);
    start('Tiefling', ['Scaled Skin']); choose('race.picks.Scaled Skin.0', 'Fire'); is('tiefling', resist(), ['fire 5']);
    start(); press('rbtAdd', 'Energy Resistance'); press('rbtAdd', 'Improved Resistance'); press('rbtAdd', 'Elemental Immunity'); choose('race.traits.0.param', 'fire'); choose('race.traits.1.param', 'fire'); choose('race.traits.2.param', 'cold');
    is('race builder energies', resist(), ['fire 10', 'fire 5']); ok('the higher one counts', /fire 10/i.test(defenseList(collectEffects()).map(d => d.txt).join())); is('immune', fx(/^immune:cold/), ['1']);
    // changeling and ganzi
    start('Changeling'); choose('race.picks.Hag Racial Trait.0', 'Hulking Changeling (annis hag)'); is('hag', fx(/^damage:melee/), ['+1']); press('raceAlt', 'Pyrophile'); is('Pyrophile is the hag trait', [racePicks().length, fx(/^damage:melee/)], [0, []]);
    start('Ganzi'); C.cls = 'Wizard'; C.classLevels = Array(20).fill('Wizard'); render(); is('wizard', profHeld().martial, false); choose('race.picks.Ganzi Oddity.0', 'Weaponplay'); is('weaponplay', profHeld().martial, true);
    // every choice: has options, can be chosen, Quick build fills it
    for (const [k, sp] of Object.entries(RACE_PICKS)) for (const s of [sp, ...[].concat(sp.also || [])]) if (raceChoiceOnly(s)) { const o = racePickOptions(s); ok(`${k}: options`, o.length > 1); for (const f of s.first || []) ok(`${k}: ${f} is offered`, o.includes(f)); }
    for (const t of Object.keys(RACE_PICKS).filter(k => k.startsWith('custom|')).map(k => k.slice(7))) { start(); press('rbtAdd', t); const got = {}; quickRacePicks(() => '', (p, _, v) => { const [, , name, i] = /^(race\.picks\.(.+))\.(\d)$/.exec(p); ((C.race.picks ||= {})[name] ||= {})[i] = v; got[p] = v; }); is(`quick: ${t}`, racePicksOpen().length, 0); render(); }
    start(); for (const t of ['Camouflage', 'Hatred', 'Energy Resistance']) press('rbtAdd', t); choose('race.picks.Camouflage.0', 'Forest');
    return { n, fails };
  });
  if (process.argv[3]) { const e = await page.$('#view .racepicks'); await e.scrollIntoViewIfNeeded(); await page.screenshot({ path: process.argv[3] }); }
  console.log(`${out.n} checks, ${out.fails.length} failures, ${errors.length} page errors`); for (const f of [...out.fails, ...errors]) console.log('  ' + f);
  await browser.close(); process.exit(out.fails.length || errors.length ? 1 : 0);
})();
