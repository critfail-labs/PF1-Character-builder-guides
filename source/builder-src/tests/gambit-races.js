// Races of the Gambit house rules (22-gambit-races.js): when they are offered, what the greater shade gives, its parts in the race
// builder with their note, skills that can never be class skills, exports and saves. Usage: node tests/gambit-races.js <page>. Exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1100 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const GS = 'Greater Shade', WEAK = 'Soul Purpose (weak skills)', TWO = '+2 to Two Ability Scores';
    const is = (what, got, want) => { n++; if (JSON.stringify(got) !== JSON.stringify(want)) fails.push(`${what}: ${JSON.stringify(got)}, wanted ${JSON.stringify(want)}`); }, ok = (what, v) => is(what, !!v, true);
    const start = (gambit, race, cls = 'Fighter') => { C = blank(); C.cls = cls; C.level = 5; C.gambit = gambit; ensureLevels(); Object.assign(C.race, { mode: 'standard', std: race, name: race, stdChoice: 'Str' }); tab = 'race'; render(); };
    const field = p => [...document.querySelectorAll('#view [data-p]')].find(e => e.dataset.p === p), values = p => [...field(p).options].map(o => o.value);
    const choose = (p, v) => { const e = field(p); if (!e) { fails.push('no field ' + p); return; } if (![...e.options].some(o => o.value === v)) fails.push(`${p} doesn't offer ${v}`); e.value = v; e.dispatchEvent(new Event('change', { bubbles: true })); };
    const press = (act, name) => { const b = [...document.querySelectorAll(`#view [data-act="${act}"]`)].find(x => !name || x.dataset.n === name); if (!b) { fails.push(`no button ${act} ${name || ''}`); return; } b.click(); };
    const buys = () => [...document.querySelectorAll('#view [data-act="rbtAdd"]')].map(b => b.dataset.n), parts = ['Soul Purpose', 'King of Shades', 'Ebon Vampire', 'Ebon Sense'], open = () => openItems(calc()).filter(o => /^gambit-/.test(o.id)).map(o => o.id);

    // offered only with Gambit on
    start(false, 'Human'); ok('not offered without Gambit', !values('race.std').includes(GS)); press('racePointsOn'); ok('nor its traits', !parts.some(p => buys().includes(p))); ok('nor Occult Focus', !buys().includes('Occult Focus')); ok('nor its type', !values('race.points.type').includes('Shadeborne')); ok('nor in quick build', !qbHtml().includes(GS));
    start(true, 'Human'); ok('offered with Gambit', values('race.std').includes(GS)); ok('in quick build', qbHtml().includes(GS));

    // the race
    choose('race.std', GS); is('all picks open', racePicksOpen().map(p => p.n), [TWO, 'Soul Purpose', WEAK]);
    choose(`race.picks.${TWO}.0`, 'Dex'); choose(`race.picks.${TWO}.1`, 'Cha'); is('+2 to both', raceMods(), { Str: 0, Dex: 2, Con: 0, Int: 0, Wis: 0, Cha: 2 });
    const was = calc(), tot = (R, k) => R.skill[k].total; ok('fighter: Swim is a class skill', isClassSkill('Swim'));
    choose('race.picks.Soul Purpose.0', 'Stealth'); choose('race.picks.Soul Purpose.1', 'Perception');
    ok('no skill twice', !values(`race.picks.${WEAK}.0`).includes('Stealth')); ok('knowledge comes with a warning', [...field(`race.picks.${WEAK}.0`).options].find(o => o.value === 'Knowledge (arcana)').text.includes('ask your GM'));
    choose(`race.picks.${WEAK}.0`, 'Swim'); choose(`race.picks.${WEAK}.1`, 'Bluff'); const R = calc();
    is('skills', ['Stealth', 'Perception', 'Swim', 'Bluff'].map(k => tot(R, k) - tot(was, k)), [2, 2, -4, -4]); is('class skills', ['Stealth', 'Perception', 'Swim', 'Bluff'].map(isClassSkill), [true, true, false, false]);
    C.cls = 'Bard'; C.classLevels = []; ensureLevels(); ok('not even for a bard', !isClassSkill('Bluff')); C.race.picks[WEAK][1] = 'Perform (sing)'; ok('one kind of Perform', !isClassSkill('Perform (sing)') && isClassSkill('Perform (dance)')); C.level = 16; ensureLevels(); ok('nor with jack-of-all-trades', !isClassSkill('Swim')); C.level = 5;
    C.race.picks[WEAK][1] = 'Knowledge (arcana)'; is('GM item for a Knowledge', open(), ['gambit-weak']); C.race.picks[WEAK][1] = 'Bluff'; is('nothing else to ask', open(), []);
    const E = collectEffects(); ok('immunities', ['immune:poison', 'immune:disease'].every(t => E.some(e => e.t === t))); is('darkvision', raceSenses(), [SEES_DARK]); ok('+5 Diplomacy only sometimes', E.some(e => e.t === 'cond:skill:Diplomacy' && e.v === 5) && !calc().skill.Diplomacy.parts.some(p => /King of Shades/.test(p.src)));
    is('nothing unread', E.filter(e => e.bad), []); is('no daily uses made up', resourcesOf(calc()).filter(r => /ebon|soul|shade/i.test(r.n)), []);
    const ex = r20Features({}), by = k => ex.find(f => f.name === k); ok('exports', [...parts, 'Shadeborne', TWO].every(by)); ok('with the picks', /Stealth, Perception \+2, class skills; Swim, Bluff -4, never class skills/.test(by('Soul Purpose').desc)); ok('on the sheet', /never class skills/.test(sheetRace()));
    ok('Foundry export', JSON.stringify(foundryActorDoc(calc())).includes('Ebon Vampire'));
    const json = JSON.stringify(C); C = fromSaved(JSON.parse(json)); is('a save keeps it', raceMods().Cha, 2); C.gambit = false; is('Gambit off: kept, and said', [open(), raceMods().Cha], [['gambit-race-off'], 2]); tab = 'race'; render(); ok('still in the list', values('race.std').includes(GS));

    // race points
    const sum = GAMBIT_RACES.map(r => r.type.rp + r.abil.rp + r.traits.reduce((s, t) => s + t.rp, 0))[0]; C.gambit = true; render(); press('racePointsOn'); is('its price', [rpTotal().tot, rpTotal().open, ownRace(GS).total], [sum, 0, sum]); ok('own traits count as taken', !parts.some(p => buys().includes(p)));
    press('ownDrop', 'Ebon Vampire'); is('points back', rpTotal().tot, sum - 5); press('rbtAdd', 'Ebon Vampire'); is('and spent again', rpTotal().tot, sum); is('nothing to ask for a greater shade', open(), []);

    // Shadeborne qualify for the Tiny size
    const sizeInfo = () => field('race.points.size').closest('tr').querySelector('.qinfo'), refused = () => !!sizeInfo().querySelector('.bad'); choose('race.points.size', 'Tiny'); is('Tiny costs 4 more', rpTotal().tot, sum + 4);
    ok('a greater shade may be Tiny', !refused() && /Shadeborne qualifies too \(Gambit house rule\)/.test(sizeInfo().textContent)); is('and is', [sizeNameNow(), raceMods().Dex], ['Tiny', 2]); choose('race.points.type', 'Humanoid'); ok('a humanoid may not', refused()); choose('race.points.type', 'Shadeborne'); ok('nor is the type picked by hand refused', !refused());
    choose('race.points.size', 'Large'); ok('Large is as before', !/Gambit/.test(sizeInfo().textContent));

    // its parts on another race
    start(true, 'Human'); press('racePointsOn'); for (const p of parts) press('rbtAdd', p); const free = rpTotal().tot; choose('race.points.type', 'Shadeborne'); is('the type costs 8', rpTotal().tot - free, 8); is('ask the GM', open(), ['gambit-race:' + GS]);
    ok('note beside each trait', parts.every(p => [...document.querySelectorAll('#view tr[data-s]')].some(tr => tr.querySelector(`[data-rbt="${p}"]`) && /greater shades only/.test(tr.textContent) && /you need to play a greater shade; ask your GM/.test(tr.textContent))));
    ok('type: immunities and darkvision', collectEffects().some(e => e.t === 'immune:poison') && raceSenses().length === 1); choose('race.picks.Soul Purpose.0', 'Fly'); ok('picks work', isClassSkill('Fly'));
    C.gambit = false; render(); is('Gambit off: kept, and said', open(), ['gambit-race-off', 'gambit-race:' + GS]);
    C = blank(); C.gambit = true; C.race.mode = 'custom'; tab = 'race'; render(); press('rbtAdd', 'Ebon Sense'); choose('race.type', 'Shadeborne'); is('custom race asks', open(), ['gambit-race:' + GS]); C.race.name = 'My greater shade'; is('not when it is one', open(), []);

    // a Gambit trait for any race
    start(true, 'Elf'); press('racePointsOn'); const elf = rpTotal().tot; press('rbtAdd', 'Occult Focus'); is('Occult Focus costs 6', rpTotal().tot - elf, 6); is('no question', open(), []);
    ok('without the greater shade note', [...document.querySelectorAll('#view tr[data-s]')].some(tr => tr.querySelector('[data-rbt="Occult Focus"]') && !/greater shade/i.test(tr.textContent)));
    is('once a day', resourcesOf(calc()).filter(r => /occult focus/i.test(r.n)).map(r => r.v), [1]); ok('in the exports', r20Features({}).some(f => f.name === 'Occult Focus' && /hint/.test(f.desc)));
    document.querySelector('[data-rbt="Occult Focus"]').click(); ok('its text opens', /reprepare/.test(document.getElementById('rule').textContent)); document.getElementById('rule').classList.remove('on');

    // quick build makes every pick
    C = blank(); C.gambit = true; Object.assign(C.race, { mode: 'standard', std: GS, name: GS, picks: {} }); quickRacePicks(() => '', (p, w, v) => { const k = p.split('.'); (C.race.picks[k[2]] = C.race.picks[k[2]] || {})[k[3]] = v; });
    is('quick picks', racePicksOpen().length, 0); const all = racePicks().filter(p => p.of === 'Soul Purpose').flatMap(p => p.picks); is('four different skills', new Set(all).size, 4); ok('none needing the GM', !all.slice(2).some(k => SOUL_WEAK_ASK.test(k)));
    return { fails, n };
  });
  for (const f of out.fails) console.log('FAIL', f); for (const e of errors) console.log('PAGE ERROR', e);
  console.log(`${out.n} checks, ${out.fails.length} failed, ${errors.length} page errors`); await browser.close(); process.exit(out.fails.length || errors.length ? 1 : 0);
})();
