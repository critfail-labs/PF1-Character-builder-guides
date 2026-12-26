// Wild shape (v0.30): numbers in a form worked out by hand from the spells (beast shape, elemental body, plant and vermin
// shape), the archetypes that change it, the shifter's major forms, and that nothing leaks out of a form.
// Usage: node tests/wild-shape.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    /** A dwarf (Str 16, Dex 14, Con 14 + 2, Wis 14 + 2) without gear. */
    const mk = (cls, level, more = {}) => { C = blankFor(cls); C.level = level; C.classLevels = {}; C.eitr = false; C.gear = []; Object.assign(C.pointBuy, { Str: 16, Dex: 14, Con: 14, Wis: 14 }); C.increases = {}; Object.assign(C.race, { mode: 'standard', std: 'Dwarf', alts: [] }); Object.assign(C, more); ensureLevels(); useClass(cls); return R = calc(); };
    const say = f => { if (f) C.wildForm = f; const c = wildChoice(R), X = inForm(c.form); return `${c.form.n}: ${['Str', 'Dex', 'Con'].map(a => X.abil[a].total).join('/')}, AC ${X.ac.total} touch ${X.touch.total}, hp ${X.hp.raw}, ${formSpeed(X)}, ${formAttackText(X)}, CMB ${X.cmb.total}, Stealth ${X.skill.Stealth.total}`; };
    mk('Druid', 8); const before = JSON.stringify([R.ac, R.abil, R.attacks.length, R.speed]);
    want('Tiger', say('Tiger'), 'Tiger: 20/12/16, AC 14 touch 10, hp 68, 40 ft., Claws (2) +10 (1d8 +5, plus grab), Bite +10 (2d6 +5, plus grab), CMB 12, Stealth -3');
    want('Hawk (Tiny)', say('Hawk'), 'Hawk: 14/18/16, AC 17 touch 16, hp 68, 10 ft., fly 60 ft. (average), Talons (2) +10 (1d4 +2), CMB 8, Stealth 12');
    want('Allosaurus (Huge)', say('Allosaurus'), 'Allosaurus: 22/10/16, AC 14 touch 8, hp 68, 50 ft., Bite +10 (2d6 +6/19-20, plus grab), Claws (2) +10 (1d8 +6), CMB 14, Stealth -8');
    want('one attack: 1½ Str', say('Small Air Elemental'), 'Small Air Elemental: 16/16/16, AC 16 touch 14, hp 68, fly 60 ft. (perfect), Slam +10 (1d4 +4), CMB 8, Stealth 7');
    want('nothing leaks out', JSON.stringify([calc().ac, R.abil, R.attacks.length, R.speed]) === before && FORM === null, true);
    mk('Druid', 12); want('Huge water elemental: Con raises hit points', say('Huge Water Elemental').slice(0, 75), 'Huge Water Elemental: 20/12/24, AC 15 touch 9, hp 148, 20 ft., swim 120 ft.');
    mk('Druid', 4); C.wildForm = 'Tiger'; want('a form above the level is not used', wildChoice(R).f.n !== 'Tiger' && !wildChoice(R).chosen, true); C.wildForm = 'Deinonychus'; let f = wildChoice(R).form; want('4th: no pounce yet', f.gives.includes('pounce') + ' ' + f.lost.join(), 'false pounce');
    C.wildForm = 'Eagle'; want('4th: fly at most 30 ft.', wildChoice(R).form.mv.fly, 30);
    // gear: armor and shield off, wild armor on, everything else on
    const ac = (...g) => { mk('Druid', 8, { gear: g.map(([item, effects]) => ({ item, effects })) }); C.wildForm = 'Tiger'; return inForm(wildChoice(R).form).ac.total; };
    want('armor melts away, a ring stays', ac(['Hide armor', 'AC armor +4; maxdex =4; acp =-3'], ['Ring of protection +1', 'AC deflection +1']), 15); want('wild armor', ac(['+1 wild hide armor', 'AC armor +5']), 19); want('amulet of natural armor', ac(['Amulet of natural armor +1', 'AC natural +1']), 15);
    // archetypes
    const uses = (a, l) => { mk('Druid', l, { archetypes: a ? [a] : [] }); return R.wildShape + '/' + wildForms().length; }, base = mk('Druid', 8) && wildForms().length;
    want('uses a day', [4, 6, 8, 18, 20].map(l => uses('', l).split('/')[0]).join(), '1,2,3,8,at will'); want('Bear Shaman: from 6th, 2 levels behind', [uses('Bear Shaman', 4), uses('Bear Shaman', 6).split('/')[0], uses('Bear Shaman', 8).split('/')[0]].join(), '0/0,1,2');
    mk('Druid', 6, { archetypes: ['Bear Shaman'] }); want('... 2 levels ahead for bears', wildForms().some(x => /Dire Bear/.test(x.n)) + ' ' + wildForms().some(x => x.n === 'Tiger'), 'true false');
    want('Pack Lord gives up a use', uses('Pack Lord', 8).split('/')[0], 2); mk('Druid', 8, { archetypes: ['Leshy Warden'] }); want('Leshy Warden: plants only', wildForms().every(x => x.rec.k === 'plant') && wildForms().length > 20, true); want('Halcyon Druid has none', uses('Halcyon Druid', 8), '0/0');
    for (const a of Object.keys(WILD_ARCH)) { mk('Druid', 12, { archetypes: [a] }); tab = 'bond'; render(); want(a + ' shows', !!document.querySelector('#view h2') && /Wild shape/.test(document.querySelector('#view').textContent), true); want(a + ' exists', !!ARCH.get(lc(a)), true); }
    for (const r of WILD_OTHER) { if (r.arch) mk(r.cls, 12, { archetypes: [r.arch] }); else mk('Bard', 15, { classLevels: [...Array(5).fill('Bard'), ...Array(10).fill(r.cls)] }); want(r.arch || r.cls, (!r.arch || !!ARCH.get(lc(r.arch))) && wildForms().length > 0 && /id="wildCard"/.test(hookAll('classCard', (f, n) => f(R, n)).join('')), true); }
    // shifter
    const sh = (aspect, l, more) => { mk('Shifter', l, Object.assign({ choices: { Shifter: { aspect: { 1: aspect } } } }, more)); return say(); };
    want('Bear 4', sh('Bear', 4), 'Bear: 20/12/16, AC 18 touch 14, hp 41, 40 ft., Bite +8 (1d8 +5), Claws (2) +8 (1d6 +5, plus grab), CMB 10, Stealth -3');
    want('Bear 15: claws deal the shifter claws\' damage, x3, fury', sh('Bear', 15), "Bear: 20/12/16, AC 20 touch 16, hp 137, 40 ft., Bite +19 (1d8 +5), Claws (2) +19 (1d10 +5/x3, plus grab), Shifter&#39;s fury (claw) +19/+14/+9 (1d10 +5/x3, instead of the attacks above), CMB 21, Stealth -3");
    want('Dragonfly 4: vermin shape', sh('Dragonfly', 4), 'Dragonfly: 18/14/16, AC 19 touch 16, hp 41, 20 ft., fly 60 ft. (average), Bite +8 (2d6 +6, plus grab), CMB 8, Stealth 2');
    want('Elephant 15', sh('Elephant', 15).slice(0, 34), 'Elephant: 24/12/16, AC 24 touch 16'); want('Weretouched hybrid', sh('Wolf', 4, { archetypes: ['Weretouched'] }).slice(0, 38), 'Wolf hybrid: 18/14/16, AC 18 touch 16,');
    const asp = D.class_opts.filter(o => o.grp === 'shifter-aspects').map(o => o.n); want('every aspect has its form', asp.filter(a => !ASPECT_FORMS[a]).join(), ''); want('... and no other', Object.keys(ASPECT_FORMS).filter(a => !asp.includes(a)).join(), '');
    for (const a of asp) for (const l of [4, 8, 15, 20]) { sh(a, l); const x = wildChoice(R).form; want(`${a} ${l}`, x.atk.length > 0 && (x.land > 0 || x.mv.swim > 0) && x.gives.every(g => !/^(up|crit|natural|=)/.test(g)), true); }
    for (const r of D.forms) { mk('Druid', 20); break; } const w = wildSource(), odd = wildForms(w).filter(x => { const m = wildForm(w, x); return m.atk.some(a => !Number.isFinite(a.count) || /\bNaN\b/.test(a.dice)) || !FORM_SIZE[m.kind][m.size]; }); want('all forms work', odd.map(x => x.n).join(), ''); want('forms at 20', wildForms(w).length > 330, true);
    // the page
    mk('Druid', 8); tab = 'bond'; render(); const card = () => document.querySelector('#wildCard'); want('default is a form the guide rates best', /Dire Tiger/.test(card().querySelector('h2').textContent), true); const b = card().querySelector('button[data-act="wildForm"]'), name = b.dataset.n; b.click(); want('Use picks it', C.wildForm === name && card().querySelector('h2').textContent.includes(name), true);
    want('on the sheet', wildSheetCard(R).includes(name), true); const t = performance.now(); for (let i = 0; i < 20; i++) wildShapeCalc(R); want('fast', (performance.now() - t) / 20 < 40, true); const vt = wildShapeCalc(); want('for the virtual table', vt.form.n === name && vt.R.ac.total > 0, true);
    mk('Fighter', 8); want('nobody else', wildSource() === null && wildShapeCalc() === null, true);
    return { fails, n };
  });
  out.fails.push(...errors.map(e => 'page error: ' + e)); for (const f of out.fails) console.log('FAIL ' + f);
  console.log(`${out.n} checks; ${out.fails.length} failures`); await browser.close(); process.exit(out.fails.length ? 1 : 0);
})();
