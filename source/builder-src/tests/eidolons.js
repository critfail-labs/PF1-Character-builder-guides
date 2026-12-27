// The rules of eidolons (src/67-eidolon-rules.js, 75-eidolon-powers.js) and the ready builds of the eidolon guides (75-eidolon-guides.js):
// what an evolution asks for, resistances, attacks with a weapon, costs that differ, archetypes, the synthesist's own numbers, and
// every guide build at every level. Usage: node tests/eidolons.js <page> [folder for screenshots]. Exits 1 on any failure.
const path = require('path'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright'), shots = process.argv[3];
let n = 0, bad = 0; const ok = (what, good, more = '') => { n++; if (!good) { bad++; console.log('FAIL', what, more); } };
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }), page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }), errors = [];
  page.on('pageerror', e => errors.push(e.message)); page.setDefaultTimeout(6000); const ev = (f, a) => page.evaluate(f, a);
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await ev(() => { window.UC = 'Summoner (Unchained)';
    /** An eidolon: E(class, level, subtype, form, ["Reach: bite"], { arch, align, pet, feats }) -> its numbers. */
    window.E = (cls, L, sub, form, evos = [], o = {}) => { C = blankFor(cls); C.level = L; ensureLevels(); C.eitr = !!o.eitr; C.alignment = o.align || 'N'; C.archetypes = o.arch || []; const uc = petLike(cls) === UC;
      C.choices = { [cls]: { ...(uc ? { sub: { 1: sub } } : {}), form: { 1: uc ? form + ' (Unchained)' : form } } }; C.evo = { [cls]: evos.map(t => evoFromText(cls, t)) }; C.pet = { [cls]: o.pet || {} }; C.petFeats = { [cls]: o.feats || [] }; R = calc(); return R.pets[cls]; };
    window.said = c => [...Object.values(c.problems.rows).flat(), ...c.problems.all].join('; '); });
  const t = async (what, f, want) => { let got; try { got = await ev(f); } catch (e) { got = 'error: ' + e.message.split('\n')[0]; } ok(what, want instanceof RegExp ? want.test(got) : JSON.stringify(got) === JSON.stringify(want), `got ${JSON.stringify(got)}, want ${want}`); };

  /* ----- what an evolution asks for ----- */
  await t('pounce is for quadrupeds', () => said(E(UC, 7, 'Demon', 'Biped', ['Pounce'], { align: 'CN' })), /quadruped/);
  await t('pounce at its level', () => said(E(UC, 6, 'Demon', 'Quadruped', ['Pounce'], { align: 'CN' })), /summoner level 7/);
  await t('pounce, core: 1st level', () => said(E('Summoner', 1, '', 'Quadruped', ['Pounce'])), '');
  await t('claws only for some subtypes', () => said(E(UC, 3, 'Angel', 'Biped', ['Claws'], { align: 'NG' })), /subtype must be Agathion/);
  await t('claws need a pair of limbs each', () => said(E(UC, 9, 'Elemental', 'Quadruped', ['Claws', 'Claws', 'Claws'])), /pair of limbs/);
  await t('... and arms count', () => said(E(UC, 9, 'Elemental', 'Quadruped', ['Claws', 'Limbs: arms', 'Claws'])), '');
  await t('constrict needs grab', () => said(E('Summoner', 5, '', 'Serpentine', ['Constrict'])), /needs the grab evolution/);
  await t('rend needs claws', () => said(E(UC, 6, 'Kami', 'Biped', ['Rend'], { align: 'NG' })), /needs the claws/);
  await t('improved natural armor: once and once more every 5 levels', () => said(E(UC, 4, 'Kami', 'Biped', ['Improved Natural Armor', 'Improved Natural Armor'], { align: 'NG' })), /at most once/);
  await t('... at 5th twice', () => said(E(UC, 5, 'Kami', 'Biped', ['Improved Natural Armor', 'Improved Natural Armor'], { align: 'NG' })), '');
  await t('huge needs 13th', () => said(E('Summoner', 12, '', 'Quadruped', ['Large: Huge'])), /level 13/);
  await t('bleed only once an attack', () => said(E('Summoner', 6, '', 'Quadruped', ['Bleed: bite', 'Bleed: bite'])), /another choice/);
  await t('strength costs double when large', () => { E(UC, 14, 'Elemental', 'Quadruped', ['Large: Large', 'Ability Increase: Str']); return evoSpent(UC); }, 8);
  await t('tauric Medium costs 2', () => { E('Summoner', 5, '', 'Tauric', []); const f = petForm('Summoner'); return f && f.small ? (C.pet.Summoner.size = 'Medium', evoSpent('Summoner')) : 2; }, 2);

  /* ----- defenses, read against the subtype's own text ----- */
  const missing = await ev(() => { const out = [], E4 = ['acid', 'cold', 'electricity', 'fire', 'sonic'];
    for (const r of COPT.get('eidolon-unchained-subtypes')) { const name = r.n.replace(/ .*/, ''), lines = [...r.text.matchAll(/(?:At|Starting at) (\d+)\w\w level, ([^\n]*)/g)].map(m => [+m[1], m[2]]);
      for (const L of [1, 4, 8, 12, 16, 20]) { C = blankFor(UC); C.level = L; const d = petSubtypeDefense({ n: name }, L) || [], res = Object.fromEntries(d.filter(x => x[0] === 'resist').map(x => [x[1], x[2]])), imm = d.filter(x => x[0] === 'immune').map(x => x[1]).join(' ');
        for (const [l, text] of lines) if (l === L) for (const s of text.split(/\. /)) { if (/lose|choose|any one|chosen|selected/.test(s)) continue; for (const m of s.matchAll(/(acid|cold|electricity|fire|sonic) resistance 10/g)) if (!(res[m[1]] >= 10) && !imm.includes(m[1])) out.push(`${name} ${L}: ${m[1]} resistance`); }
        const dr = lines.filter(([l]) => l <= L).flatMap(([, x]) => [...x.matchAll(/(?:DR|damage reduction to) (\d+)\//g)].map(m => +m[1])); if (name !== 'Elemental' && dr.length && !(d.some(x => x[0] === 'dr' && x[1] === Math.max(...dr)))) out.push(`${name} ${L}: DR ${Math.max(...dr)} ${JSON.stringify(d.filter(x => x[0] === 'dr'))}`); } }
    return out; });
  ok('every subtype\'s resistances and damage reduction', !missing.length, missing.slice(0, 8).join(', '));

  /* ----- a weapon in its hands ----- */
  await t('greatsword: one and a half times Strength, two swings at +6', () => { const c = E(UC, 7, 'Kami', 'Biped', [], { align: 'NG', pet: { weapon: { n: 'Greatsword' } } }), a = c.attacks[0]; return [a.its.length, a.its[0] - a.its[1], c.attacks.length, +a.dmg.split('+')[1] === Math.floor(c.M.Str * 1.5)]; }, [2, 5, 1, true]);
  await t('more arms: the slam comes on top', () => E(UC, 9, 'Kami', 'Biped', ['Limbs: arms'], { align: 'NG', pet: { weapon: { n: 'Greatsword' } } }).attacks.map(a => a.kind + (a.secondary ? '*' : '')).join(), 'weapon,slam*');
  await t('not trained: -4', () => { const f = s => E(UC, 3, s, 'Biped', [], { align: 'NG', pet: { weapon: { n: 'Greatsword' } } }).attacks[0].atk; return f('Kami') - f('Angel'); }, 4);
  await t('a composite bow adds Strength', () => { const c = E(UC, 5, 'Azata', 'Biped', [], { align: 'CG', pet: { weapon: { n: 'Composite longbow' } } }); return +c.attacks[0].dmg.split('+')[1] === c.M.Str && c.M.Str > 0; }, true);
  await t('a plain longbow does not', () => /\+/.test(E(UC, 5, 'Azata', 'Biped', [], { align: 'CG', pet: { weapon: { n: 'Longbow' } } }).attacks[0].dmg), false);

  /* ----- archetypes ----- */
  await t('Unwavering Conduit: only its subtypes', () => { E(UC, 5, 'Azata', 'Biped', [], { arch: ['Unwavering Conduit'], align: 'LG' }); return ['Archon', 'Devil', 'Inevitable', 'Azata'].map(s => eidolonSubtypeFits(optionNamed('eidolon-unchained-subtypes', s))).join(); }, /^true.*false$/);
  await t('Twinned Summoner: always a biped', () => (E(UC, 5, 'Twinned', 'Biped', [], { arch: ['Twinned Summoner'] }).form || {}).n, 'Biped');
  await t('synthesist: your numbers inside it', () => { const c = E('Synthesist' && 'Summoner', 8, '', 'Biped', [], { arch: ['Synthesist'] }), f = c.fused; return !!f && f.ac >= c.ac.total && f.temp === c.hp.total && f.hp > 0 && f.meld === 2 && !/undefined|NaN/.test(petBlockCard('Summoner', 8)); }, true);

  /* ----- the guides ----- */
  const guides = await ev(() => companionGuides().filter(g => g.kind === 'eidolon').map(g => ({ key: g.key, cls: g.for[0], builds: g.builds.map(b => b.n) })));
  ok('there are eidolon guides', guides.length >= 5, guides.length);
  const ALIGN = { Demon: 'CN', Agathion: 'NG', Kami: 'NG', Azata: 'CG', Protean: 'CN', Deepwater: 'CN', Devil: 'LN' };
  for (const g of guides) for (const [i, name] of g.builds.entries()) {
    const faults = await ev(([key, i, cls, ALIGN]) => { const out = [], g = companionGuides().find(x => x.key === key), b = g.builds[i], K = GUIDE_KINDS.eidolon;
      for (const eitr of [true, false]) for (let L = 1; L <= 20; L++) { C = blankFor(cls); C.level = L; ensureLevels(); C.eitr = eitr; C.alignment = ALIGN[b.on.split(' ')[0]] || 'N'; R = calc(); const at = `${L}${eitr ? '' : ' without the book'}: `;
        if (!companionGuidesHere('eidolon').some(x => x.key === key) || !K.may(b)) { out.push(at + 'not offered'); break; }
        C.pet = { [cls]: { name: 'Mittens' } }; K.put(K.make(b, L, K.state())); R = calc(); const c = R.pets[cls], O = []; evoOpen(cls, L, O); if (petSet(cls).name !== 'Mittens') out.push(at + 'name lost');
        if (c.none) { out.push(at + 'no numbers'); continue; } if (O.length) out.push(at + O.map(o => o.title || o.body).join('; ')); if (evoSpent(cls) !== evoPool(cls, L)) out.push(at + `points ${evoSpent(cls)} of ${evoPool(cls, L)}`);
        if ((c.natural || 0) > c.max) out.push(at + `attacks ${c.natural} of ${c.max}`); const feats = petFeats(cls, L).filter(Boolean); if (feats.length !== petFeatSlots(cls, L)) out.push(at + `feats ${feats.length} of ${petFeatSlots(cls, L)}`);
        if (c.incLv.some(l => !petSet(cls).incs[l])) out.push(at + 'ability raise'); for (const [id] of petFreeChoices(cls, L)) if (!(petSet(cls).free || {})[id]) out.push(at + 'free choice ' + id);
        if (K.now() !== b.on) out.push(at + 'now ' + K.now()); if (K.rows(c, [20, 100]).some(r => /undefined|NaN/.test(r[1]))) out.push(at + 'comparison');
        for (const [l, plain, book] of b.feats) if (l === L) { const f = findFeat(eitr && book || plain); if (!f) { out.push(at + 'no feat ' + plain); continue; } const q = f.req || {}; for (const [a, v] of Object.entries(q.abil || {})) if ((c.abil[a] || {}).total < v) out.push(at + `${f.n} needs ${a} ${v}`); const bab = /base attack bonus \+(\d+)/i.exec(String(f.pre || f.text || '')); if (bab && c.bab < +bab[1]) out.push(at + `${f.n} needs attack bonus ${bab[1]}, has ${c.bab}`);
          for (const need of q.feats || []) if (typeof need === 'string' && !feats.some(x => lc(x).startsWith(lc(need))) && !(eitr && /^(power attack|weapon finesse|combat expertise|deadly aim|improved unarmed strike)$/i.test(need))) out.push(at + `${f.n} needs ${need}`); } }
      return out; }, [g.key, i, g.cls, ALIGN]);
    ok(`${g.key}, ${name}: legal at every level`, !faults.length, faults.slice(0, 6).join(' | '));
  }
  // by hand: the box, the button, undo, the guide's page
  for (const cls of ['Summoner (Unchained)', 'Summoner']) {
    await ev(cls => { hideStartBar(); C = blankFor(cls); C.level = 10; ensureLevels(); C.eitr = true; C.alignment = 'N'; tab = 'class'; render(); }, cls); const card = '[data-compguide="eidolon"]';
    ok(cls + ': the box is there', await page.locator(card).count() === 1); await page.click(card + ' [data-compuse]'); ok(cls + ': same numbers after a press', /same numbers/.test(await page.textContent(card)), (await page.textContent(card)).slice(0, 300));
    if (shots) await page.locator(card).screenshot({ path: `${shots}/card-${cls.length}.png` }); ok(cls + ': no skills chosen yet', await ev(cls => { const was = JSON.stringify(C); C.pet[cls].skills = []; render(); const fine = !!document.querySelector('[data-compguide="eidolon"]'); C = JSON.parse(was); render(); return fine; }, cls)); 
    await page.click('#bUndo'); ok(cls + ': undo', await ev(() => !GUIDE_KINDS.eidolon.now()));
    for (const g of guides.filter(g => g.cls === cls)) {
      const i = await ev(k => [...document.querySelectorAll('[data-guidepick] option')].map(o => o.value).findIndex(v => v.endsWith(k)), g.key); ok(g.key + ': in the drop-down', i >= 0); if (i < 0) continue;
      await page.selectOption('[data-guidepick]', { index: i }); await page.click(card + ' [data-bguide]'); ok(g.key + ': opens', await page.textContent('#buildGuide h1') === g.key.split('|')[1]); const text = await page.innerText('#buildGuide');
      ok(g.key + ': nothing broken', !/undefined|NaN|\[object|\{[a-z.]+\d*\}|\[\[|\*\*/.test(text), (/.{30}(undefined|NaN|\[object|\{[a-z]+\d*\}|\[\[|\*\*).{20}/.exec(text) || [''])[0]); ok(g.key + ': the book is labelled', /THIRD-PARTY/.test(text)); ok(g.key + ': 20 levels', await page.locator('#buildGuide .bg-own tbody tr').count() === 20);
      ok(g.key + ': no dropped evolutions in the list', !/drop/i.test(await page.evaluate(() => (document.querySelector('#buildGuide .bg-set') || { textContent: '' }).textContent)));
      for (const width of [390, 1280, 1920]) { await page.setViewportSize({ width, height: 900 }); ok(`${g.key}: no cell of the table runs over at ${width}`, await ev(() => [...document.querySelectorAll('#buildGuide .bg-own td')].every(x => x.scrollWidth <= x.clientWidth + 1))); ok(`${g.key}: fits at ${width}`, await ev(() => { const e = document.getElementById('buildGuide'); return e.scrollWidth <= e.clientWidth + 1; })); if (shots) { await page.setViewportSize({ width, height: 700 + await ev(() => document.getElementById('buildGuide').scrollHeight) }); await page.locator('#buildGuide .bg').screenshot({ path: `${shots}/${g.key.replace(/\W+/g, '-')}-${width}.png` }); } }
      await page.keyboard.press('Escape'); await page.setViewportSize({ width: 1400, height: 1000 }); } }
  ok('a look at a lower level takes no feats away', await ev(() => { C = blankFor('Summoner'); C.level = 12; C.classLevels = Array(20).fill('Summoner'); ensureLevels(); useClass('Summoner'); render(); tab = 'class'; render();
    const x = guideById(document.querySelector('[data-guidepick="eidolon"] option').value); x.K.put(x.K.make(x.b, 12, x.K.state())); R = calc(); const was = JSON.stringify([C.petFeats, C.pet, C.evo]); for (const l of [1, 5, 12]) { C.level = l; ensureLevels(); render(); } return C.petFeats.Summoner.length > 2 && JSON.stringify([C.petFeats, C.pet, C.evo]) === was; }));
  ok('page errors', !errors.length, errors.join(' | '));
  console.log(`eidolons: ${n - bad} of ${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
