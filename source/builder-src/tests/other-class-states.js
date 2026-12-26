// The Play screen's switches and the situational bonuses of hybrid, occult, unchained and prestige classes (38-other-class-fx.js):
// every row at every level parses, names a real feature and can be ticked; then samples against the printed rules.
// node tests/other-class-states.js [builder.html]
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const path = require('path');
const page0 = path.resolve(process.argv[2] || path.join(__dirname, '..', '..', 'new.html'));
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const errs = [], all = { ok: 0, bad: [] };
  const run = async (fn, arg) => { const p = await b.newPage(); p.on('pageerror', e => errs.push(String(e))); await p.goto('file://' + page0); await p.waitForFunction(() => typeof calc === 'function' && typeof OTHER_CLASS_FX === 'object');
    const r = await p.evaluate(fn, arg); all.ok += r.ok; all.bad.push(...r.bad); await p.close(); };
  const every = part => { // a quarter of the classes
    const out = { ok: 0, bad: [] }, is = (what, ok) => { if (ok) out.ok++; else out.bad.push(what); }, norm = s => lc(s).replace(/[’]/g, "'");
    Object.entries(OTHER_CLASS_FX).filter((x, i) => i % 4 === part).forEach(([cls, list]) => {
      const c = D.classes[cls], late = c && c.kind === 'prestige'; is(`${cls} is a class`, !!c); if (!c) return;
      for (const r of list) if (!r[0]) is(`${cls}: ${r[1]} is a feature`, norm(c.text).includes(norm(r[5] || r[1])));
        else is(`${cls}, ${r[0]}: ${r[1]} is in its text`, D.archetypes.some(a => a.n === r[0] && archKey(a.cls) === archKey(cls) && (norm(a.text).includes(norm(r[1])) || norm(c.text).includes(norm(r[1])))));
      for (const a of new Set(['', ...list.map(r => r[0])])) for (let n = 1; n <= (late ? 10 : 20); n++) {
        const L = late ? n + 10 : n, base = late ? 'Fighter' : cls; C = blankFor(base); C.level = L; C.classLevels = Array.from({ length: L }, (_, i) => late && i >= 10 ? cls : base); if (a) C.archetypes = [a]; ensureLevels(); R = calc();
        const own = classFxRows().filter(r => r.cls === cls), bad = own.flatMap(r => readFx(r, R.mod, R)).filter(e => e.t === '?' || !Number.isFinite(e.set != null ? e.set : e.v));
        is(`${cls} ${a} ${n}: ${JSON.stringify(bad.slice(0, 2))}`, !bad.length);
        if (n % 5 === 0) for (const o of optionsHeld().filter(o => o.cls)) { playState().opts = [o.n]; const T = tableCalc(R); is(`${cls} ${a} ${n}: ${o.n} can be ticked`, T !== R && Number.isFinite(T.ac.total)); }
      } });
    return out;
  };
  const samples = () => {
    const out = { ok: 0, bad: [] }, is = (what, got, want) => { if (JSON.stringify(got) === JSON.stringify(want)) out.ok++; else out.bad.push(`${what}: got ${JSON.stringify(got)}, want ${JSON.stringify(want)}`); };
    const make = (cls, n, more = {}) => { C = blankFor(cls); C.level = n; C.classLevels = Array(n).fill(cls); Object.assign(C, { pointBuy: { Str: 14, Dex: 14, Con: 14, Int: 12, Wis: 12, Cha: 16 } }, more); ensureLevels(); return R = calc(); };
    const late = (cls, n, more) => make('Fighter', 10 + n, { ...more, classLevels: Array.from({ length: 10 + n }, (_, i) => i < 10 ? 'Fighter' : cls) });
    const on = (...names) => { const o = optionsHeld().map(x => x.n); for (const n of names) if (!o.includes(n)) out.bad.push(`no switch "${n}" (${o.join(', ')})`); playState().opts = names; return tableCalc(R); };
    const gain = (names, f) => f(on(...names)) - f(R), says = re => condEffects(R.E).map(x => x.txt).filter(t => re.test(t)), A = a => T => T.ab ? T.ab[a] : T.mod[a], names = () => optionsHeld().filter(o => o.cls).map(o => o.n);
    const Str = T => T.mod.Str, Dex = T => T.mod.Dex, Con = T => T.mod.Con, ac = T => T.ac.total, will = T => T.save.will.total, fort = T => T.save.fort.total, hp = T => T.hp.main, arch = a => ({ archetypes: [a] });
    make('Bloodrager', 11); is('greater bloodrage: +6 Str, +3 Will, -2 AC', [gain(['Rage'], Str), gain(['Rage'], will), gain(['Rage'], ac)], [3, 3, -2]);
    make('Bloodrager', 11, arch('Crossblooded Rager')); is('crossblooded: only +1 Will', gain(['Rage'], will), 1);
    make('Bloodrager', 11, arch('Urban Bloodrager')); is('controlled bloodrage: Dex, no AC penalty or Will', [gain(['Rage: Dex'], Dex), gain(['Rage: Dex'], will), names().includes('Rage')], [3, 0, false]);
    make('Barbarian (Unchained)', 11); is('unchained rage: 3 hp a level, +3 Will, no Strength', [gain(['Rage'], hp), gain(['Rage'], will), gain(['Rage'], Str)], [33, 3, 0]);
    make('Skald', 8); is('inspired rage at 8: +4 Str, +3 Will, -1 AC', [gain(['Rage'], Str), gain(['Rage'], will), gain(['Rage'], ac)], [2, 3, -1]);
    make('Skald', 8, arch('Elegist')); is('an elegist has no inspired rage', names(), []);
    make('Slayer', 10); is('studied target at 10: +3 Stealth from stalker', gain(['Studied target'], T => T.skill.Stealth.total), 3); make('Slayer', 6); is('no stalker at 6', gain(['Studied target'], T => T.skill.Stealth.total), 0);
    make('Hunter', 8); is('focus of the bull at 8', gain(['Focus: Bull'], Str), 2); make('Hunter', 15); is('focus of the owl at 15', gain(['Focus: Owl'], T => T.skill.Stealth.total), 8); is('no mouse or wolf switch', names().filter(n => /Mouse|Wolf/.test(n)), []);
    make('Hunter', 8, arch('Verminous Hunter')); is('vermin focus only', names().includes('Focus: Ant') && !names().includes('Focus: Bull'), true); make('Hunter', 8, arch('Primal Companion Hunter')); is('primal companion hunter has no focus', names(), []);
    make('Hunter', 8, arch('Feykiller')); is('feykiller swaps some foci', ['Bear', 'Bull', 'Goat'].map(x => names().includes('Focus: ' + x)), [false, true, true]);
    make('Shifter', 8, { choices: { Shifter: { aspect: { 1: 'Bear', 5: 'Mouse' } } } }); is('shifter: switches for the aspects held', names(), ['Aspect: Bear']); is('bear aspect at 8', gain(['Aspect: Bear'], Con), 2);
    make('Investigator', 8); is('poison resistance at 8', says(/poison/), ['+6 saves vs poison']); make('Investigator', 11); is('poison immunity at 11', R.E.some(e => e.t === 'immune:poison'), true);
    make('Investigator', 6, arch('Dread Investigator')); is('dread investigator: studied combat waits for 7', names(), []);
    make('Swashbuckler', 3); is('swashbuckler initiative and charmed life', [R.init.total, gain(['Charmed life'], fort)], [4, 3]);
    make('Warpriest', 10); is('no sacred armor without armor', names().includes('Sacred armor'), false);
    make('Kineticist', 11); is('overflow at 5 burn: +4 Dex, +2 Con', [gain(['Overflow (5+ burn): Dex, Str, Con'], Dex), gain(['Overflow (5+ burn): Dex, Str, Con'], Con)], [2, 1]); make('Kineticist', 11, arch('Overwhelming Soul')); is('overwhelming soul has no overflow', names(), []);
    make('Spiritualist', 12); is('beside the phantom at 12: +4 AC and saves', [gain(['Beside your phantom'], ac), gain(['Beside your phantom'], will)], [4, 4]);
    make('Summoner (Unchained)', 4); is('shield ally', gain(['Beside your eidolon'], ac), 2);
    make('Brawler', 12, arch('Mutagenic Mauler')); is('mauler: greater mutagen at 12', gain(['Mutagen: Str, then Con'], Str), 3); make('Brawler', 13, arch('Living Avalanche')); is('living avalanche DR', R.E.filter(e => e.t === 'dr').map(e => [e.set, e.vs]), [[3, 'adamantine']]);
    make('Shifter', 8, arch('Oozemorph')); is('oozemorph DR at 8', R.E.filter(e => e.t === 'dr').map(e => [e.set, e.vs]), [[8, 'slashing']]);
    make('Medium', 8); is('guardian spirit at 8: +3 AC', gain(['Channeling: Guardian'], ac), 3); make('Medium', 8, { choices: { Medium: { spirit: { 1: 'Guardian' } } } }); is('a usual spirit counts by itself', names(), []);
    make('Occultist', 12, { choices: { Occultist: { impl: { 1: 'Transmutation Implements', '1b': 'Abjuration Implements' } } } }); is('physical enhancement at 12: +6 Str', gain(['Transmutation (9+ focus): Str'], Str), 3); is('warding talisman at 12: +4 saves', gain(['Abjuration (8+ focus)'], will), 4);
    late('Stalwart Defender', 5); is('defensive stance: +2 AC, +4 Str and Con, +2 Will', [gain(['Stance'], ac), gain(['Stance'], Str), gain(['Stance'], Con), gain(['Stance'], will)], [2, 2, 2, 2]);
    late('Assassin', 4); is('assassin against poison', says(/poison/), ['+2 saves vs poison']); late('Shadowdancer', 10); is('shadow master', gain(['In dim light'], fort), 2); late('Rose Warden', 6); is('rose warden in a city: initiative', gain(['In a city'], T => T.init.total), 4);
    return out;
  };
  await Promise.all([0, 1, 2, 3].map(i => run(every, i)).concat(run(samples)));
  for (const x of all.bad) console.log('FAIL ' + x); for (const e of errs) console.log('PAGE ERROR ' + e);
  console.log(`other-class-states: ${all.ok} passed, ${all.bad.length + errs.length} failed`); await b.close(); process.exit(all.bad.length + errs.length ? 1 : 0);
})();
