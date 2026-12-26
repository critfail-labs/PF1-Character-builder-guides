// What a plan names up to 20th level (src/54-plan-picks.js): feats, class picks, spells, gear, increases; and the builds that broke a rule at 16 or 20 in v0.45.
// Usage: node plan-picks.js "<page.html>"
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }), page = await browser.newPage();
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await page.evaluate(() => {
    window.make = (from, name, L, picks, w = {}) => { const src = styleSource(from, name), g = fullGuide(src.g), bp = from === 'workshop' ? src.bp : g.build_paths.find(p => p.name === name), all = PLAN_PICKS[from] = PLAN_PICKS[from] || {}, was = all[name];
      if (picks) all[name] = picks; C = blankFor('Bard'); C.gambit = C.eitr = true; C.level = L; qbBuildPlan(g, w.sharp ? Object.assign(tunedPlan(bp, w), { name }) : bp, PLAN_RACE); R = calc(); if (was) all[name] = was; else if (picks) delete all[name]; return C; };
    window.gearOf = () => C.gear.map(g => g.item); window.badNow = () => openItems(R).filter(o => o.bad && !/3pp|unchained/.test(o.id)).map(o => o.title);
  });
  // feats and class picks: named ones win, in their order; the plan's own feats stay
  const plain = await page.evaluate(() => { make('workshop', 'The Coat Rack', 20); return { feats: { ...C.feats }, talents: Object.values(C.talents) }; });
  const rogue = await page.evaluate(() => { make('workshop', 'The Coat Rack', 20, { o: { 'Rogue talent': 'Resiliency; Fast Stealth; No such talent', "Rogue's edge": 'Bluff' }, f: { 1: 'Toughness', 3: 'Toughness' } }); return { feats: { ...C.feats }, talents: Object.values(C.talents), edge: Object.values(C.edge), bad: badNow() }; });
  ok('talents in the order named', rogue.talents.indexOf('Resiliency') >= 0 && rogue.talents.indexOf('Resiliency') < rogue.talents.indexOf('Fast Stealth'), rogue.talents.join()); ok("edge", rogue.edge[0] === 'Bluff', rogue.edge.join()); ok('a wrong name is passed over', !rogue.talents.includes('No such talent') && rogue.talents.length === plain.talents.length); ok('legal', !rogue.bad.length, rogue.bad.join());
  ok('no entry: as before', JSON.stringify(plain.feats) === JSON.stringify(await page.evaluate(() => ({ ...make('workshop', 'The Coat Rack', 20).feats }))));
  // spells: the plan's order, twice when named twice, then a set, then Quick build's
  const wiz = await page.evaluate(() => { SPELL_SETS.test = { 1: 'Alarm; Unseen Servant', 3: 'Tongues' }; make('workshop', 'Missile Command', 12, { sp: { 1: 'Shield; Shield; Fireball', 2: 'Knock' }, use: 'test' }); const b = C.prepared; delete SPELL_SETS.test; return b; });
  ok('prepared twice', wiz[1].filter(x => x === 'Shield').length === 2 && wiz[1][0] === 'Shield', wiz[1].join()); ok('not on this level', !wiz[1].includes('Fireball')); ok('then the set', wiz[1][2] === 'Alarm' && wiz[1][3] === 'Unseen Servant' && wiz[3][0] === 'Tongues', wiz[1].join() + wiz[3].join()); ok('the rest is filled', wiz[2][0] === 'Knock' && wiz[2].length > 3);
  // gear: by level, in place of the kit's, with what it needs
  const gear = L => page.evaluate(L => { make('workshop', 'The Company Fusilier', L, { g: { 5: 'Blinkback Belt; Signal flag (10 gp); Wand of Obscuring Mist', 8: 'Headband of Mental Prowess +2 (Wis and Cha); +1 mithral breastplate', 12: 'Holy Avenger' } }); return { items: gearOf(), left: R.wealth.left, wis: R.abil.Wis.total, armor: C.gear.filter(g => (g.made || {}).mode === 'armor').length, belts: C.gear.filter(g => wornSlot(g) === 'belt').length, bad: badNow() }; }, L);
  const g4 = await gear(4), g5 = await gear(5), g8 = await gear(8), g12 = await gear(12);
  ok('not before its level', !g4.items.includes('Blinkback Belt')); ok('belt, flag, wand', ['Blinkback Belt', 'Signal flag'].every(x => g5.items.includes(x)) && g5.items.some(x => /^Wand of Obscuring Mist/.test(x)), g5.items.join()); ok('one belt', g5.belts === 1);
  ok('one armor, the named one', g8.armor === 1 && g8.items.some(x => /mithral breastplate/.test(x)), g8.items.join()); ok('within the wealth', [g4, g5, g8, g12].every(x => x.left >= 0), [g4, g5, g8, g12].map(x => x.left).join()); ok('too dear is left out', !g12.items.includes('Holy Avenger')); ok('gear is legal', !g8.bad.length, g8.bad.join());
  const swap = await page.evaluate(() => { make('workshop', 'The Company Fusilier', 8, { g: { 6: '+1 reliable musket' } }); return { rows: C.attacks.map(a => a.weapon), items: gearOf().filter(x => /musket/i.test(x)) }; }); ok('a better weapon takes the place of the plain one, row and all', swap.items.length === 1 && /reliable/.test(swap.items[0]) && swap.rows.length === 1 && swap.rows[0] === swap.items[0], JSON.stringify(swap));
  const names = await page.evaluate(() => ['Heavy steel shield', 'Celestial Armor', '+3 mithral breastplate', 'Wand of Fly', 'Nonsense of Doom', '+1 wibbly longsword'].map(x => { const l = plannedItem(x); return [l.gp, l.arms || '', l.bad ? 'bad' : ''].join(); }));
  ok('items read', names.join('|') === '20,shield,|22400,armor,|13200,armor,|11250,,|0,,bad|,,bad', names.join('|'));
  // no legal gap: the builds that broke a rule or had a choice open at 16 or 20
  for (const [from, name, w] of [['MathFinder 1e Witch Guide v1.2.pdf', 'The Theurge'], ['MathFinder 1e Mystic Theurge Guide v1.2.pdf', 'Wizard-cleric theurge'], ['MathFinder 1e Mystic Theurge Guide v1.2.pdf', 'Wizard-cleric theurge', { sharp: true }], ['workshop', 'The Colour Sergeant'], ['workshop', 'The Gentle Persuader'], ['workshop', 'The Tiger in the Handbag'], ['workshop', 'The Puddle'], ['workshop', 'Ten Thousand Legs'],
    ['MathFinder 1e Samurai Guide v1.4.pdf', 'The Mounted Lancer (Order of the Lion)'], ['MathFinder 1e Crimson Templar Guide v1.3.pdf', 'Hellbane blade'], ['MathFinder 1e Tattooed Mystic Guide v1.0.pdf', 'Inked summoner'], ['MathFinder 1e Shaman Guide v1.3.pdf', 'The Hidden Name 90 Emissary']])
    for (const L of [16, 20]) { const o = await page.evaluate(([from, name, w, L]) => { make(from, name, L, null, w || {}); return [...badNow(), ...openItems(R).filter(o => /not chosen|not found/.test(o.title)).map(o => o.title)]; }, [from, name, w, L]); ok(`${name} at ${L}`, !o.length, o.join('; ')); }
  // the focus goes to the weapon group when only two hands make the weapon martial; a shaman's Witch Hex and wandering hex are two picks
  ok('focus by group', await page.evaluate(() => { make('MathFinder 1e Crimson Templar Guide v1.3.pdf', 'Hellbane blade', 16); return chosenFeats().some(f => f.n === 'Weapon Focus (blades, heavy)'); }));
  ok('old saves: the witch hex moves', await page.evaluate(() => { const c = blankFor('Shaman'); c.rev = 45; c.choices = { Shaman: { hex: { 4: 'Witch Hex' }, whex: { 4: 'Slumber', 6: 'Stardust' } } }; const s = fromSaved(JSON.parse(JSON.stringify(c))).choices.Shaman; return s.witch[4] === 'Slumber' && !s.whex[4] && s.whex[6] === 'Stardust'; }));
  // a plan's changes to its kit are its own, whichever plan was made before it
  const mixed = await page.evaluate(() => [['Steel First', 'The Bare-Knuckle Soldier', 20], ['The Frost Whip', 'The Ringmaster', 8]].filter(([a, b, L]) => {
    const gear = n => { make('workshop', n, L); return C.gear.map(g => g.item).join(); }, alone = [a, b].map(n => { KIT_CACHE.clear(); return gear(n); }); KIT_CACHE.clear(); return [b, a].map(gear).reverse().join('|') !== alone.join('|') || [a, b].map(gear).join('|') !== alone.join('|'); }).map(x => x[0]));
  ok('kits do not mix', !mixed.length, mixed.join());
  // rogue talents from two classes: one list, no talent twice
  const twice = await page.evaluate(() => ['The Second Knife', 'The Willow Edge'].filter(n => { make('workshop', n, 20); const l = [...Object.values(C.talents), ...Object.values(C.choices.Slayer.rtalent)].map(planName); return l.length < 3 || new Set(l).size < l.length; }));
  ok('no talent twice', !twice.length, twice.join());
  // a better weapon or ring named later takes the place of the first; two of a kind for one level are a pair; the spare weapon gets no gold
  const own = await page.evaluate(() => { const has = (L, g) => { make('workshop', 'The Second Knife', L, { g }); return C.gear.filter(x => !x.kit).map(x => x.item).join(); };
    return [has(12, { 5: '+1 greataxe; Ring of Protection +1', 9: '+2 greataxe; Ring of Protection +2' }), has(12, { 5: '+1 greataxe; +1 greataxe' }), plannedItem('Rod of Metamagic, Persistent').bad ? 'bad' : 'priced']; });
  ok('named gear replaces named gear', (own[0].match(/greataxe/g) || []).length === 1 && (own[0].match(/Ring of Protection/g) || []).length === 1, own[0]);
  ok('a pair stays a pair', (own[1].match(/greataxe/g) || []).length === 2, own[1]); ok('no price is said', own[2] === 'bad');
  // a skill in brackets of its own stays with its feat
  const skill = await page.evaluate(() => ['Skill Focus (Knowledge (arcana))', 'Skill Focus (Craft [clockwork])', 'Skill Focus (Stealth)'].map(t => pathFeats(t)[0]).join('; '));
  ok('Skill Focus keeps its skill', skill === 'Skill Focus (Knowledge [arcana]); Skill Focus (Craft [clockwork]); Skill Focus (Stealth)', skill);
  // the data: every entry belongs to a plan, and every set is one
  const lost = await page.evaluate(() => Object.entries(PLAN_PICKS).flatMap(([from, l]) => Object.entries(l).filter(([name, p]) => !styleSource(from, name) || [].concat(typeof p.use === 'object' ? Object.values(p.use) : p.use || []).some(u => !SPELL_SETS[u]) || Object.keys(p).some(k => !['f', 'o', 'sk', 'sp', 'use', 'inc', 'g'].includes(k))).map(([name]) => name))); ok('entries fit', !lost.length, lost.join());
  ok('no page errors', !errors.length, errors.join('; ')); console.log(`${n - bad}/${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
