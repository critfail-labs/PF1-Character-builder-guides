// Phantoms (75-phantom.js, 75-phantom-guides.js). Usage: node phantoms.js "<page.html>"
// Every emotional focus and phantom archetype, what the phantom gives its master, the rules on size, and the ready builds: legal at
// every level, with and without The Elephant in the Room, undone by Undo, and their guides on small and big screens.
const path = require('path'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1280, height: 1000 } }), errors = []; let n = 0, bad = 0;
  const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, typeof got === 'string' ? got : JSON.stringify(got)); } }, ev = (f, a) => page.evaluate(f, a), is = (what, got, want) => ok(what, JSON.stringify(got) === JSON.stringify(want), `${JSON.stringify(got)} instead of ${JSON.stringify(want)}`);
  page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await ev(() => { window.make = (L, focus, { cls = 'Spiritualist', arch = [], eitr = false, feats = [], pet = {}, more = {} } = {}) => {
    hideStartBar(); C = blankFor(cls); C.level = L; ensureLevels(); C.eitr = eitr; C.archetypes = arch; Object.assign(C, more);
    C.choices[cls] = Object.assign({}, C.choices[cls], { phantom: { 1: focus } }); C.petFeats = { [cls]: feats }; C.pet = { [cls]: Object.assign({ skills: [] }, pet) }; R = calc(); return R.pets[cls]; };
  window.brief = c => c && !c.none ? { str: c.abil.Str.total, dex: c.abil.Dex.total, con: c.abil.Con.total, cha: c.abil.Cha.total, atk: c.attacks[0].atk, dmg: c.attacks[0].dmg, n: c.attacks[0].n, dc: c.dc, focus: c.focus.n, feats: c.feats, skills: c.skills.map(s => s.n), lines: c.lines.map(l => l[1].split(':')[0]), fight: c.fight.map(f => f.n) } : null; });
  const get = (L, focus, opt = {}) => ev(([L, f, o]) => brief(make(L, f, o)), [L, focus, opt]);

  // ----- the fifteen emotional focuses: bonus feat, first power, the powers of 7th, 12th and 17th
  const FOCI = { Anger: ['Power Attack', 'Aura of Fury', 'Ferocious Mien', 'Furious Wail'], Dedication: ['Iron Will', 'Defending Aura', 'Devoted Servant', 'Steadfast Devotion'], Despair: ['', 'Aura of Despair', 'Despairing Shout', 'Inescapable Despair'],
    Desperation: ['Combat Reflexes', 'Aura of Desperation', 'Clutch of Terror', 'Burst of Desperation'], Fear: ['Stealthy', 'Increase Fear', 'Frightful Attack', 'Shelter Allies'], Greed: ['', 'Assume Effect', 'Covetous Aura', 'Take It with You'], Hatred: ['Weapon Finesse', 'Hateful Aura', 'Sneak Attack', 'Shared Hatred'],
    Jealousy: ['Deceitful', 'Resentful Aura', 'Retribution', 'Mine to Take'], Kindness: ['', 'Etheric Healing', 'Expanded Aid', 'Exceptional Aid'], Lust: ['', 'Mine Alone', 'Aura of Ecstasy', 'Sinful Command'], Pride: ['', 'Vainglorious Oration', 'Overwhelming Confidence', 'Illusion of Perfection'],
    Remorse: ['Antagonize', 'Aura of Regret', 'Keening', 'Utter Misery'], Suffering: ['Endurance', 'Numbing Aura', 'Suffer in Stead', 'Willing Martyr'], Whimsey: ['Improved Dirty Trick', 'Aura of Laughter', 'Telekinetic Prankster', 'Invoke Laughter'], Zeal: ['', 'Determination Aura', 'Steadfast Servant', "Zeal's Resolve"] };
  is('fifteen focuses', await ev(() => Object.keys(PHANTOM_FOCUS).sort()), Object.keys(FOCI).sort());
  for (const [f, [feat, p7, p12, p17]] of Object.entries(FOCI)) {
    const at = {}; for (const L of [1, 6, 7, 11, 12, 16, 17, 20]) at[L] = await get(L, f);
    ok(`${f}: feat`, feat ? at[1].feats.includes(feat) : !at[1].feats.length, at[1].feats);
    for (const [p, l] of [[p7, 7], [p12, 12], [p17, 17]]) ok(`${f}: ${p} from ${l}`, at[l].lines.includes(p) && !at[l - 1].lines.includes(p), at[l].lines);
    ok(`${f}: two skills`, at[1].skills.length >= 2, at[1].skills); ok(`${f}: DC`, at[20].dc === 10 + 7 + Math.floor((at[20].cha - 10) / 2), at[20].dc);
    const grows = { Anger: 'str', Lust: 'con' }[f] || 'dex'; ok(`${f}: grows ${grows}`, at[20][grows] - at[1][grows] >= 8, [at[1], at[20]]);
  }
  // ----- numbers: slams, "as if larger" next to growing, situations
  is('Anger 13: slams', (await get(13, 'Anger')).dmg, '3d6 +4'); is('Fear 13: slams', (await get(13, 'Fear')).dmg, '2d6 +1');
  is('Improved Natural Attack does nothing for Anger', (await get(13, 'Anger', { feats: ['Improved Natural Attack (slam)'] })).dmg, '3d6 +4'); is('but helps Fear', (await get(13, 'Fear', { feats: ['Improved Natural Attack (slam)'] })).dmg, '3d6 +1');
  ok('and it is said', await ev(() => { const c = make(13, 'Anger', { feats: ['Improved Natural Attack (slam)'] }), O = []; phantomOpen(c, O); return O.some(o => o.id === 'phina'); }));
  const sit = (L, f, names, opt) => ev(([L, f, names, o]) => { const c = make(L, f, o), x = phantomWith(R, c, phantomSits(c).filter(s => names.includes(s.n))); return [x.attacks[0].atk - c.attacks[0].atk, x.attacks[0].dmg, x.size, x.dice.join()]; }, [L, f, names, opt || {}]);
  is('two growths do not add up', (await sit(13, 'Anger', ['Ferocious mien', 'Usurp manifestation'], { arch: ['Haunted'] })).slice(2), ['Large', '']);
  is('hated target at 12', await sit(12, 'Hatred', ['Hated target']), [2, '1d10 +5', 'Medium', '3d6 sneak attack']); is('hated target at 18: 5d6', (await sit(18, 'Hatred', ['Hated target']))[3], '5d6 sneak attack');
  ok('Power Attack counts for everyone with The Elephant in the Room', await ev(() => [false, true].map(e => phantomSits(make(5, 'Fear', { eitr: e })).some(s => s.n === 'Power Attack')).join() === 'false,true'));
  // ----- archetypes
  for (const a of ['Ectoplasmatist', 'Phantom Blade', 'Exciter', 'Soul Warden', 'Totem Spiritualist']) ok(`${a}: no phantom`, await ev(a => { make(9, 'Fear', { arch: [a] }); return petGone('Spiritualist') || !R.pets.Spiritualist; }, a));
  const geist = await get(12, '', { arch: ['Geist Channeler'] }); ok('Geist: one slam, no Strength', geist && geist.focus === 'Emotionless' && geist.str == null && !/^2/.test(String(geist.n)) && /^2d6/.test(geist.dmg), geist);
  const shade = await get(12, '', { arch: ['Shadow Caller'] }); ok('Shade', shade && shade.focus === 'Shade' && shade.feats.includes('Lightning Reflexes') && shade.lines.includes('Umbral Shroud'), shade);
  for (const h of ['War', 'Death', 'Famine', 'Pestilence']) { const c = await get(12, '', { arch: ['Grim Apostle'], pet: { focus: h } }); ok('Grim Apostle: ' + h, c && c.focus === h, c && c.focus); }
  is('Haunted: usurp', (await get(12, 'Anger', { arch: ['Haunted'] })).fight.includes('Usurp manifestation'), true);
  for (const [a, f, may] of [['Hag-Haunted', 'Fear', false], ['Hag-Haunted', 'Hatred', true], ['Fated Guide', 'Remorse', true], ['Fated Guide', 'Anger', false]]) is(`${a}: ${f}`, await ev(([a, f]) => { const c = make(5, f, { arch: [a] }), O = []; phantomOpen(c, O); return !O.some(o => o.id === 'phfocus'); }, [a, f]), may);
  ok('Death Druid has one', !!(await get(9, 'Anger', { cls: 'Druid', arch: ['Death Druid'] }))); ok('a druid has none', !(await get(9, 'Anger', { cls: 'Druid' })));
  is('Plague Eater counts one level lower', await ev(() => [make(9, 'Fear', { arch: ['Plague Eater'] }).hd, make(8, 'Fear').hd].join()), '6,6');
  const offers = (arch, focus, first, id) => ev(([a, f, first, id]) => { make(12, f, { arch: [a] }); Object.assign(C.choices.Spiritualist, first); R = calc(); const s = choiceSlots('Spiritualist', 12).filter(x => x.sp.id === id); return s.length ? choiceOptions(s[0]).map(o => o.n) : null; }, [arch, focus, first, id]);
  is("Plague Eater: Skill Focus in one of the focus's two skills", await offers('Plague Eater', 'Fear', {}, 'keptskill'), ['Intimidate', 'Stealth']);
  const spirits = await offers('Involutionist', '', {}, 'spirit'); ok('Involutionist: spirits', spirits && spirits.length > 3, spirits); const hexes = await offers('Involutionist', '', { spirit: { 1: spirits[0] } }, 'phantomhex'); ok("Involutionist: the spirit's hexes", hexes && hexes.length > 2, hexes);
  ok('Large needs a Large master', await ev(() => { const c = make(5, 'Fear', { pet: { size: 'Large' } }), O = []; phantomOpen(c, O); return O.some(o => o.id === 'phsize'); }));

  // ----- the ready builds
  const list = await ev(() => companionGuides().filter(g => g.kind === 'phantom').flatMap(g => g.builds.map((b, i) => ({ id: guideId(g, i), key: g.key, n: b.n, on: b.on, arch: b.arch || [], druid: (g.for || []).includes('Druid') })))); ok('ready builds', list.length >= 20, list.length);
  for (const f of Object.keys(FOCI)) ok(`${f}: has a ready build`, list.some(b => b.on === f));
  const rows = await ev(list => list.flatMap(x => [false, true].flatMap(eitr => { const out = []; for (let L = 1; L <= 20; L++) {
    const cls = x.druid ? 'Druid' : 'Spiritualist', arch = x.druid ? ['Death Druid'] : x.arch; make(L, '', { cls, arch, eitr }); const { b, K } = guideById(x.id), why = []; if (!K.may(b)) why.push('not allowed');
    K.put(K.make(b, L, K.state())); R = calc(); const c = K.calc(R), own = guideFeats(b, L); if (!c || c.none) { out.push([x.n, eitr, L, 'no phantom']); continue; }
    if (c.focus.n !== b.on) why.push('focus ' + c.focus.n); if (own.length !== petFeatSlots(cls, L)) why.push(`${own.length} feats for ${petFeatSlots(cls, L)} slots`);
    const twice = c.feats.map(lc).filter((f, i, a) => a.indexOf(f) !== i && f !== 'improved natural armor'); if (twice.length) why.push('twice: ' + twice); if (Object.keys(petSet(cls).incs).length !== c.incLv.length) why.push('raises');
    for (const f of own) { const rec = [...D.feats, ...(eitr ? D.eitr.feats : [])].reverse().find(y => lc(y.n) === lc(f.replace(/ \([^)]*\)$/, ''))); if (!rec) { why.push('unknown feat ' + f); continue; }
      const pre = String(rec.pre || ''), was = b.feats.find(y => y[1] === f || y[2] === f)[0]; make(was, '', { cls, arch, eitr }); K.put(K.make(b, was, K.state())); R = calc(); const then = K.calc(R);
      const bab = /base attack bonus \+(\d+)/i.exec(pre); if (bab && then.bab < +bab[1]) why.push(`${f} needs +${bab[1]}, has +${then.bab}`);
      for (const m of pre.matchAll(/\b(Str|Dex|Con|Cha|Wis|Int) (\d+)/g)) if ((then.abil[m[1]].total ?? 0) < +m[2]) why.push(`${f} needs ${m[0]}, has ${then.abil[m[1]].total}`); }
    if (why.length) out.push([x.n, eitr, L, why.join('; ')]); } return out; })), list);
  ok(`builds are legal at all 20 levels (${list.length * 40} checked)`, !rows.length, rows.slice(0, 12)); n += list.length * 40 - 1;
  // use, undo, the comparison, on the page
  for (const x of list) {
    await ev(x => { make(9, '', { cls: x.druid ? 'Druid' : 'Spiritualist', arch: x.druid ? ['Death Druid'] : x.arch, pet: { name: 'Mist' } }); GUIDE_SEEN.phantom = x.id; tab = 'class'; render(); }, x);
    const card = page.locator('[data-compguide="phantom"]').first(); ok(`${x.n}: offered before a focus is chosen`, await card.count() === 1); if (!await card.count()) continue;
    await card.locator('[data-compuse]').click(); ok(`${x.n}: same numbers after "Use this build"`, /same numbers/.test(await card.textContent()), (await card.textContent()).slice(0, 200));
    ok(`${x.n}: keeps the name`, await ev(() => C.pet[phantomClass()].name === 'Mist')); ok(`${x.n}: says what to cast`, /level 9: .*(morning|before)/.test(await card.textContent()));
    await page.click('#bUndo'); ok(`${x.n}: undo`, await ev(() => !((C.petFeats || {})[phantomClass()] || []).filter(Boolean).length));
  }
  // ----- the guides
  for (const [key, x] of new Map(list.map(x => [x.key, x]))) {
    await ev(x => { make(9, '', { cls: x.druid ? 'Druid' : 'Spiritualist', arch: x.druid ? ['Death Druid'] : x.arch }); GUIDE_SEEN.phantom = x.id; tab = 'class'; render(); }, x);
    await page.locator('[data-compguide="phantom"] [data-bguide]').first().click(); ok(key + ': title', await page.textContent('#buildGuide h1') === key.split('|')[1]);
    const text = await page.innerText('#buildGuide'), wrong = /.{0,30}(undefined|NaN|\[object|\[\[|\*\*|<[A-Z]+:).{0,20}/.exec(text); ok(key + ': nothing broken', !wrong, wrong && wrong[0]); ok(key + ': Elephant in the Room', /Elephant in the Room/i.test(text) && /What depends on it/.test(text));
    ok(key + ': 20 levels in the table', await page.locator('#buildGuide .bg-own tbody tr').count() === 20);
    for (const width of [390, 1280, 1920]) { await page.setViewportSize({ width, height: 900 }); ok(`${key}: fits at ${width}`, await ev(() => { const e = document.getElementById('buildGuide'); return e.scrollWidth <= e.clientWidth + 1; })); }
    await page.setViewportSize({ width: 1280, height: 1000 }); await page.keyboard.press('Escape');
  }
  ok('page errors', !errors.length, errors.slice(0, 5).join(' | '));
  console.log(`phantoms: ${n - bad} of ${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
