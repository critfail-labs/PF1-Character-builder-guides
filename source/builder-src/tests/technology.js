// Technology level (v0.37): the section on the Start tab, what each list leaves out, gun rules and prices, Rulings items.
// Usage: node technology.js "<page.html>" [screenshot prefix]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } }), shot = process.argv[3];
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, JSON.stringify(got)); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const E = (f, a) => page.evaluate(f, a);
  await E(() => { window.make = (cls, lvl, tech, more) => { hideStartBar(); C = blankFor(cls); C.level = lvl; ensureLevels(); C.race.mode = 'standard'; C.race.std = 'Human'; C.tech = tech || {}; C.gambit = C.eitr = false; if (more) more(C); tab = 'start'; render(); return calc(); };
    window.items = () => openItems(calc()).filter(o => o.id.startsWith('tech')); window.gun = (item, market) => ({ item, market, how: 'bought', effects: '', note: '' }); });

  // the data
  const missing = await E(() => { const src = { feat: [...D.feats, ...D.eitr.feats], trait: D.traits, spell: D.spells, archetype: D.archetypes, item: D.items, gear: D.equipment, option: D.class_opts, race: D.races, familiar: D.familiars }, out = [];
    for (const [k, t] of Object.entries(TECH_DATA)) for (const [need, names] of Object.entries(t)) { if (!TECH_NEEDS[need]) out.push(need); for (const x of names.split('; ')) { const [a, c] = x.split('|'); if (!src[k].some(r => lc(r.n) === lc(a) && (!c || r.cls === c))) out.push(k + ':' + x); } }
    for (const [c, l] of Object.entries(TECH_CLASSES)) if (!D.classes[c] || l.some(x => !TECH_NEEDS[x])) out.push(c); return out; });
  ok('every name in the table exists', !missing.length, missing);
  ok('presets use real levels', await E(() => TECH_PRESETS.every(([, , t]) => Object.entries(t).every(([k, v]) => techKind(k).levels.some(l => l[0] === v)))));

  // no limit: nothing changes
  const free = await E(() => { make('Fighter', 5); C.thirdParty = true; return { on: techOn(), feats: featPool().length === D.feats.filter(f => !(f.tags || []).includes('3.5e')).length, items: items().length, prof: profOf(EQUIP.get('musket')), gp: priceOf(EQUIP.get('musket')), pill: techPill(EQUIP.get('musket')) }; });
  ok('no limit changes nothing', !free.on && free.feats && !free.items && free.prof === 'Exotic' && free.gp === 1500 && !free.pill, free);
  ok('an older save opens without limits', await E(() => { const c = blankFor('Bard'); delete c.tech; const s = fromSaved(JSON.parse(JSON.stringify(c))); return JSON.stringify(s.tech) === '{}'; }));

  // the section, with real clicks
  await require('./open-folds.js')(page); await E(() => { HELP_OPEN.delete('tech'); make('Fighter', 5); });
  ok('closed at first, inside campaign settings', await E(() => !!document.querySelector('#campaign #tech') && !document.getElementById('tech').open));
  await page.click('#tech > summary'); await page.click('#tech [data-tech-preset="medieval"]');
  ok('preset sets every line and stays open', await E(() => document.getElementById('tech').open && techAt('guns') === 'none' && techAt('siege') === 'engines' && document.querySelector('.technow').textContent === 'Medieval'));
  await page.click('#tech input[data-tech="clock"][value="rare"] + span');
  ok('one line on its own makes a mix', await E(() => techAt('clock') === 'rare' && techAt('guns') === 'none' && document.querySelector('.technow').textContent === 'Your own mix'));
  await page.keyboard.press('ArrowRight');
  ok('arrow keys move along a line', await E(() => techAt('clock') === 'common' && document.activeElement.dataset.tech === 'clock'));
  if (shot) await page.locator('#campaign').screenshot({ path: shot + '-desktop.png' });
  await page.click('#tech input[data-tech="guns"][value=""] + span'); ok('a line goes back to no limit', await E(() => !('guns' in C.tech)));
  for (const [what, sel] of [['New blank', '[data-act="new"]'], ['Load', '[data-act="tpl"]'], ['Quick start', '[data-act="path"]'], ['class button', '[data-act="cls"][data-cls="Cleric"]']]) {
    await E(() => { TPL_ALL = true; make('Fighter', 5, { guns: 'none', metal: 'bronze' }); }); await page.locator('#view ' + sel).first().click({ timeout: 5000 }); ok(what + ' keeps it', await E(() => techAt('guns') === 'none' && techAt('metal') === 'bronze')); }

  // what the lists leave out
  const lists = await E(() => { make('Gunslinger', 5, { guns: 'none', high: 'none', clock: 'none', powder: 'none', modern: 'none', siege: 'none' }); const has = (l, x) => l.some(r => (r.n || r.v) === x);
    const out = { feats: ['Gunsmithing', 'Technologist', 'Siege Engineer', 'Grenade Expert'].filter(x => has(featPool(), x)), keep: ['Rapid Reload', 'Power Attack', 'Sword and Pistol'].filter(x => !has(featPool(), x)) };
    TB.q = 'black powder bravado'; TB.cat = 'all'; out.traits = tbList().map(x => x.t.n).filter(x => x === 'Black Powder Bravado'); TB.q = '';
    tab = 'gear'; render(); const opts = id => (fillList(id), [...document.querySelectorAll('#' + id + ' option')]).map(o => o.value.toLowerCase()); out.gear = ['musket', 'fuse grenade', 'clockwork prowler', 'revolver', 'gun with no name'].filter(x => opts('itemList').includes(x)); out.sword = opts('itemList').includes('longsword'); out.maker = opts('mkBase-weapon').includes('pistol');
    out.race = (tab = 'race', C.race.mode = 'standard', render(), [...document.querySelectorAll('[data-p="race.std"] option')].some(o => o.value === 'Android'));
    tab = 'start'; render(); const b = document.querySelector('[data-cls="Gunslinger"]'); out.dim = b.classList.contains('techout') && !!b.title; out.search = /NOT IN CAMPAIGN/.test((SR.q = 'musket', SR.rows = srSearch('musket'), srRows())); out.advice = topRated(['feat', 'item', 'firearm'], { n: 500 }).map(x => x.n).filter(x => techBarred('feat', x) || techBarred('item', x));
    C.archetypes = []; const A = PICK.archetype(() => 0, 'fighter').opts.map(o => o.v); out.arch = ['Trench Fighter', 'Cyber-Soldier'].filter(x => A.includes(x)); return out; });
  ok('feats out', !lists.feats.length, lists.feats); ok('feats that work without guns stay', !lists.keep.length, lists.keep); ok('traits out', !lists.traits.length, lists.traits);
  ok('gear out, swords stay', !lists.gear.length && lists.sword && !lists.maker, lists); ok('android out', !lists.race); ok('gunslinger button is dimmed and says why', lists.dim); ok('search says so', lists.search); ok('guide advice leaves them out', !lists.advice.length, lists.advice); ok('archetypes out', !lists.arch.length, lists.arch);

  // the five gun levels
  const G = await E(() => ['none', 'rare', 'emerging', 'common', 'every'].map(v => { make('Fighter', 5, { guns: v }, c => { c.attacks = [{ weapon: 'Musket', abil: 'Dex', dmgAbil: 'none' }]; }); const e = x => EQUIP.get(x);
    return [v, techState(e('musket')), techState(e('revolver')), techClassState('Gunslinger'), priceOf(e('musket')), priceOf(e('revolver')), priceOf(e('black powder (dose)')), calc().attacks[0].prof].join(); }));
  ok('gun levels', G.join(' ') === 'none,out,out,out,1500,4000,10,false rare,rare,out,out,1500,4000,10,false emerging,,rare,,1500,4000,10,false common,,,,375,4000,2.5,true every,,,,150,400,1,true', G);
  ok('a rogue: simple yes, martial no', await E(() => ['common', 'every'].map(v => make('Rogue', 3, { guns: v }, c => { c.attacks = [{ weapon: 'Pistol' }]; }).attacks[0].prof).join() === 'false,true'));
  ok('modern weapons keep their own prices', await E(() => { make('Fighter', 5, { guns: 'every' }); return priceOf(EQUIP.get('mosin-nagant m1891 rifle')) === 500 && priceOf(EQUIP.get("gunsmith's kit (weapons, firearm)")) === 15; }));

  // gun training in place of gunsmith
  const gs = await E(() => { const dmg = (tech, pick, arch) => { const r = make('Gunslinger', 1, tech, c => { c.pointBuy.Dex = 18; c.archetypes = arch || []; c.attacks = [{ weapon: 'Musket', abil: 'Dex', dmgAbil: 'none' }]; if (pick) c.choices = { Gunslinger: { gt1: { 1: 'Musket' } } }; }); return [r.attacks[0].dmg, chosenFeats().some(f => f.n === 'Gunsmithing'), choiceSlots('Gunslinger', 1).filter(s => !s.sp.optional).map(s => s.sp.id).join('+')].join('|'); };
    return [dmg({}, true), dmg({ guns: 'every' }, true), dmg({ guns: 'every' }, false, ['Pistolero']), items().map(o => o.id).join()]; });
  ok('gunsmith normally', /^1d12\|true\|gun$/.test(gs[0]), gs); ok('gun training at 1st with guns everywhere', /^1d12 \+4\|false\|gt1$/.test(gs[1]), gs); ok('archetype on the same feature is asked about', /true/.test(gs[2]) && /tech:gunsmith/.test(gs[3]), gs);
  ok('the same gun twice counts once', await E(() => make('Gunslinger', 5, { guns: 'every' }, c => { c.pointBuy.Dex = 18; c.attacks = [{ weapon: 'Musket', abil: 'Dex', dmgAbil: 'none' }]; c.choices = { Gunslinger: { gt1: { 1: 'Musket' }, gt: { 5: 'Musket' } } }; }).attacks[0].dmg === '1d12 +' + calc().mod.Dex));

  // prices on the gear list
  const P = await E(() => { make('Fighter', 8, {}, c => { const made = { mode: 'weapon', base: 'Pistol', enh: 1, mw: true, abil: [], mat: '' }, q = armsQuote(made); c.gear = [gun('Musket', 1500), gun('Pistol', 777), gun('Longsword', 15), Object.assign(gun(q.name, q.total), { made: Object.assign(made, { full: q.mundane }) })]; });
    const now = () => C.gear.map(g => g.market).join(), out = [now()]; techSet('guns', 'common'); out.push(now()); techSet('guns', 'every'); out.push(now()); techSet('guns', ''); out.push(now()); C.tech = { guns: 'every' }; tab = 'rulings'; render(); out.push(items().map(o => o.id).join()); return out; });
  ok('prices follow the setting, typed ones stay', P.slice(0, 4).join(' ') === '1500,777,15,3300 375,777,15,2550 150,777,15,2400 1500,777,15,3300', P); ok('a wrong price is a check item', P[4] === 'tech:price', P);
  await page.click('[data-act="techPrices"]'); ok('and one click fixes it', await E(() => C.gear[0].market === 150 && !items().length));
  ok('a typed magic gun follows too', await E(() => { make('Fighter', 8, {}, c => { c.gear = [gun('+1 reliable pistol', 9300)]; }); techSet('guns', 'every'); const a = C.gear[0].market; techSet('guns', ''); const b = C.gear[0].market; C.tech = { guns: 'none' }; return a === 8400 && b === 9300 && /reliable pistol/.test(items()[0].title); }));
  ok('Gambit: simple weapons, a tenth, whatever the level', await E(() => { make('Fighter', 5, { guns: 'emerging' }); C.gambit = true; return priceOf(EQUIP.get('musket')) === 150 && profOf(EQUIP.get('musket')) === 'Simple' && techState(EQUIP.get('revolver')) === 'rare'; }));

  // what is already on the character
  const held = await E(() => { make('Gunslinger', 5, { guns: 'none', clock: 'rare', high: 'none' }, c => { c.gear = [gun('Musket', 1500), gun('Clockwork prowler', 500)]; c.race.std = 'Android'; c.traits = [{ n: 'Black Powder Bravado', effect: '' }]; }); const O = items(); const before = C.gear.length + C.traits.length;
    C.rulings.push({ label: 'GM RULING', text: 'ok', item: O[0].id }); return { t: O.map(o => o.title), kept: before === 3, done: items()[0].done }; });
  ok('nothing is removed; misfits and rarities are listed', held.kept && held.t.length === 3 && /Gunslinger.*Black Powder Bravado.*Musket/.test(held.t[0]) && /Rare.*Clockwork prowler/.test(held.t[1]) && /Android/.test(held.t[2]), held); ok('a ruling settles it', held.done);

  // metal
  const M = await E(() => { make('Fighter', 5, { metal: 'bronze' }); const s = l => l.map(x => techState(EQUIP.get(x)) || 'ok').join(); const list = ['full plate', 'breastplate', 'chain shirt', 'greatsword', 'halberd', 'rhomphaia', 'greataxe', 'longsword', 'longbow', 'light crossbow', 'heavy steel', 'heavy wooden', 'studded leather'];
    const out = [s(list)]; C.gear = [gun('+1 full plate', 2650)]; out.push(items().length); C.gear = [gun('Full plate', 1500)]; out.push(items().length); C.tech = { metal: 'stone' }; out.push(s(list)); return out; });
  ok('bronze', M[0] === 'out,ok,ok,out,out,ok,ok,ok,ok,ok,ok,ok,ok', M); ok('magic strengthens bronze', M[1] === 0 && M[2] === 1, M); ok('stone', M[3] === 'out,ok,out,out,out,ok,ok,ok,ok,out,out,ok,ok', M);

  // kits and Quick build in every preset
  const kits = await E(() => { const out = []; for (const [id] of TECH_PRESETS) for (const cls of ['Fighter', 'Gunslinger', 'Wizard']) { make(cls, 4); techUsePreset(id); const l = classKits(cls, 4)[0]; if (!l || !(l.gp >= 0)) out.push(id + cls); QB.cls = cls; QB.level = 4; QB.path = ''; qbBuild(); render(); const O = items().filter(o => o.id === 'tech:price'); if (O.length || JSON.stringify(C.tech) !== JSON.stringify(TECH_PRESETS.find(p => p[0] === id)[2])) out.push('qb ' + id + cls); if (C.gear.some(g => g.kit && !techFits(g.made ? EQUIP.get(lc(g.made.base)) : findItem(g.item)))) out.push('kit gear ' + id + cls); } return out; });
  ok('kits and Quick build', !kits.length, kits);
  // every tab in every preset
  await E(() => { for (const [id] of TECH_PRESETS) for (const cls of ['Gunslinger', 'Alchemist', 'Wizard']) { make(cls, 10); techUsePreset(id); for (const [t] of TABS_NOW()) { tab = t; render(); } } });
  const ms = await E(() => { make('Wizard', 12, Object.assign({}, TECH_PRESETS[4][2])); let worst = 0; for (const [t] of TABS_NOW()) { tab = t; render(); const a = performance.now(); render(); worst = Math.max(worst, performance.now() - a); } return Math.round(worst); }); ok('still quick', ms < 250, ms);

  await page.setViewportSize({ width: 390, height: 844 }); await E(() => { HELP_OPEN.add('tech'); make('Brawler', 5, { guns: 'every', metal: 'bronze' }); });
  ok('phone: no sideways scroll', await E(() => document.documentElement.scrollWidth <= innerWidth + 1)); if (shot) await page.locator('#tech').screenshot({ path: shot + '-phone.png' });
  ok('no page errors', !errors.length, errors);
  console.log(`technology level: ${n - bad} of ${n} checks pass (slowest redraw ${ms} ms)`); await browser.close(); process.exit(bad ? 1 : 0);
})();
