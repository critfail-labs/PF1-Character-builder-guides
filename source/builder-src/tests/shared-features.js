// Features two classes share: with gestalt they go at the faster side's rate, on one side ki makes one pool; the later feats of a plan built at a low level.
// Usage: node tests/shared-features.js <page>
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }); let n = 0, bad = 0; const errors = [];
  const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, JSON.stringify(got)); } };
  const page = await browser.newPage(); page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const ev = (f, a) => page.evaluate(f, a);
  await ev(() => { hideStartBar();
    window.make = (a, b, lvl, more = {}) => { C = Object.assign(blankFor(a), more); C.level = lvl; for (const x of ABIL) C.pointBuy[x] = 14; if (b) { C.gestalt = true; C.cls2 = b; } ensureLevels(); R = calc(); };
    window.mixed = (a, b, na, nb) => { make(a, '', na + nb); C.classLevels = [...Array(na).fill(a), ...Array(nb).fill(b)]; R = calc(); };
    window.fx = (src, t) => R.E.filter(e => new RegExp(src, 'i').test(e.src || '') && e.t === t && e.v != null).map(e => e.v);
    window.pools = f => resourcesOf(R).filter(r => r.f === f).map(r => r.v); });

  // [first side, second side, level, source, effect, what must be left]
  const shared = [['Ranger', 'Slayer', 12, 'track', 'cond:skill:Survival', [6]], ['Hunter', 'Shifter', 8, 'track', 'cond:skill:Survival', [4]],
    ['Investigator', 'Rogue', 12, 'trapfinding', 'cond:skill:Perception', [6]], ['Rogue', 'Investigator', 12, 'trapfinding', 'skill:Disable Device', [6]],
    ['Barbarian', 'Rogue', 12, 'trap sense', 'cond:ref', [4]], ['Barbarian (Unchained)', 'Rogue (Unchained)', 12, 'danger sense', 'cond:ref', [4]],
    ['Bard', 'Skald', 12, 'bardic knowledge', 'skill:Knowledge', [6]], ['Skald', 'Bard', 12, 'well-versed', 'cond:saves', [4]],
    ['Alchemist', 'Investigator', 9, 'poison resistance', 'cond:saves', [6]], ['Barbarian', 'Bloodrager', 13, 'damage reduction', 'dr', [3]], ['Barbarian', 'Skald', 14, 'damage reduction', 'dr', [3]]];
  for (const [a, b, l, src, t, want] of shared) { const got = await ev(([a, b, l, src, t]) => { make(a, b, l); return fx(src, t); }, [a, b, l, src, t]); ok(`${a} and ${b}: ${src} counts once`, JSON.stringify(got) === JSON.stringify(want), got); }
  ok('without gestalt track of two classes still adds up', JSON.stringify(await ev(() => { mixed('Ranger', 'Slayer', 6, 6); return fx('track', 'cond:skill:Survival'); })) === '[3,3]');
  ok('levels of one side add up, the other side stands beside them', JSON.stringify(await ev(() => { make('Ranger', 'Slayer', 12); C.classLevels = [...Array(6).fill('Ranger'), ...Array(6).fill('Hunter')]; R = calc(); return fx('track', 'cond:skill:Survival').sort(); })) === '[3,3]' || JSON.stringify(await ev(() => fx('track', 'cond:skill:Survival'))) === '[6]');
  ok('a feature only one side has stays', (await ev(() => { make('Fighter', 'Ranger', 12); return fx('track', 'cond:skill:Survival'); }))[0] === 6);

  // ki
  ok('monk and ninja, gestalt: one pool', JSON.stringify(await ev(() => { make('Monk', 'Ninja', 8); return pools('ki pool'); })) === '[6]', await ev(() => pools('ki pool')));
  ok('monk 4, ninja 4: one pool of 8 levels, one modifier', JSON.stringify(await ev(() => { mixed('Monk', 'Ninja', 4, 4); return pools('ki pool'); })) === '[6]', await ev(() => pools('ki pool')));
  ok('the better modifier', JSON.stringify(await ev(() => { mixed('Monk', 'Ninja', 4, 4); C.pointBuy.Cha = 18; R = calc(); return pools('ki pool'); })) === '[8]', await ev(() => pools('ki pool')));
  ok('a monk alone keeps the pool', JSON.stringify(await ev(() => { make('Monk', '', 8); return pools('ki pool'); })) === '[6]');
  ok('the ki of a monk\'s vows is in the pool, once', JSON.stringify(await ev(() => { const v = { choices: { Monk: { vow: { 1: 'Chains', '1_2': 'Truth' } } } }; make('Monk', '', 6, v); const a = pools('ki pool'); make('Monk', 'Ninja', 6, v); return [a, pools('ki pool')]; })) === '[[8],[8]]', await ev(() => pools('ki pool')));
  ok('a prestige class whose levels count for ki', JSON.stringify(await ev(() => { mixed('Monk', 'Student of Perfection', 8, 4); return pools('ki pool'); })) === '[8]', await ev(() => pools('ki pool')));
  ok('lore master of bard and skald', (await ev(() => { make('Bard', 'Skald', 12); return pools('lore master'); })).length === 1, await ev(() => pools('lore master')));

  // AC: "These bonuses do not stack with the monk AC bonus class feature"
  const ac = await ev(() => { const up = () => R.ac.parts.filter(p => /AC bonus$|defensive instinct$/.test(p.src)).map(p => p.v), out = []; make('Monk', 'Shifter', 12); out.push(up()); mixed('Monk', 'Shifter', 4, 8); out.push(up()); make('Shifter', '', 12); out.push(up()); return out; });
  ok('monk and shifter AC: the higher one', JSON.stringify(ac) === '[[3],[2],[3]]', ac);

  // a plan built at 1st or 6th level keeps the feats it takes later
  const late = await ev(() => [['Fighter', 'The Bodyguard'], ['Paladin', 'The White Rifle'], ['Medium', 'The Spirit Dancer, reworked']].map(([cls, name]) => { const p = classPlans(cls).find(x => x.n === name); if (!p) return [name, 'not there'];
    const at = l => { C = blankFor(cls); C.level = l; qbBuildPlan(p.g, p.bp, PLAN_RACE + p.race); return { ...C.feats }; }, full = at(20), low = Object.values(at(6)); return [name, ...pickPlanned(full).filter(n => !low.some(x => x.split(' (')[0] === n.split(' (')[0]))];
    function pickPlanned(f) { const own = new Set(plannedFeats()); return Object.entries(f).filter(([k, n]) => /^c\d+$/.test(k) && own.has(n)).map(([, n]) => n); } }));
  ok('later feats of a plan are there at 6th level', late.every(x => x.length === 1), late);
  ok('no page errors', !errors.length, errors); console.log(`shared-features: ${n - bad} of ${n} checks pass`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
