// The problems the table simulations logged (v0.22 to v0.25): armor speed, fast movement, feature text in
// exports, bare weapon feats, phone width, prestige-class order, repeated feats, class AC bonuses, Shield Focus, holy symbol,
// Charisma to saves, maneuver training, Double Slice, weapon proficiency, prestige spellcasting, caster level,
// swashbuckler weapon training, shifter claws, bombs, damage reduction, trapfinding, companion hooves.
// Usage: node tests/table-issues.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 412, height: 915 }, isMobile: true, hasTouch: true });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0;
    const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const make = (cls, lvl, armor, more) => { C = blankFor(cls); C.level = lvl; ensureLevels(); C.race.mode = 'standard'; C.race.std = 'Human'; if (armor) C.gear = [{ item: armor, market: 0, how: 'bought', effects: gearEffectGuess(armor, '') || 'ac armor +5' }]; if (more) more(C); return calc(); };
    const speed = (...a) => make(...a).speed.total;
    // CB1 armor slows, CB2 fast movement
    want('fighter 2 banded mail', speed('Fighter', 2, 'Banded mail'), 20);
    want('fighter 3 breastplate (armor training)', speed('Fighter', 3, 'Breastplate'), 30);
    want('fighter 5 full plate', speed('Fighter', 5, 'Full plate'), 20);
    want('fighter 7 full plate (armor training)', speed('Fighter', 7, 'Full plate'), 30);
    want('mithral breastplate', speed('Cleric', 2, 'Mithral breastplate'), 30);
    want('Celestial Armor is light', speed('Cleric', 2, 'Celestial Armor'), 30);
    want('barbarian unarmored', speed('Barbarian', 1), 40);
    want('barbarian breastplate', speed('Barbarian', 1, 'Breastplate'), 30);
    want('barbarian full plate', speed('Barbarian', 1, 'Full plate'), 20);
    want('monk 3', speed('Monk', 3), 40);
    want('monk 3 in leather', speed('Monk', 3, 'Leather'), 30);
    want('unchained monk 12', speed('Monk (Unchained)', 12), 70);
    want('dwarf full plate', speed('Cleric', 1, 'Full plate', c => { c.race.std = 'Dwarf'; }), 20);
    // CB3 every base class feature has its rules text
    let blank = 0; for (const [c, d] of Object.entries(D.classes)) if (d.pick) { make(c, 20); for (const f of sheetFeatures(calc()).filter(f => f.cls && D.classes[f.cls])) if (!featureText(f.cls, f.n)) blank++; }
    want('base class features without text', blank, 0);
    // CB4 bare Weapon Focus: counts for the main weapon, and asks which one
    const arms = c => { c.attacks = [{ weapon: 'Greatsword', abil: 'Str', dmgAbil: 'Str', enh: 0 }, { weapon: 'Longbow', abil: 'Dex' }]; };
    const toHit = r => r.attacks.map(a => a.parts.reduce((n, p) => n + p.v, 0));
    const plain = toHit(make('Fighter', 1, null, arms)), focused = make('Fighter', 1, null, c => { arms(c); c.feats.c1 = 'Weapon Focus'; });
    want('bare Weapon Focus, main weapon', toHit(focused)[0] - plain[0], 1); want('bare Weapon Focus, other weapon', toHit(focused)[1] - plain[1], 0);
    want('bare Weapon Focus is flagged', openItems(focused).some(o => o.id.startsWith('wpn:')), true);
    // CB6 no build path starts with a prestige class; the level lines decide the order
    let paths = 0; for (const g0 of D.guide_list) { const g = fullGuide(g0); for (const bp of g.build_paths || []) { paths++; const c = fromBuildPath(g, bp); if (CLS(c.classLevels[0]).kind === 'prestige') fails.push(`${g.title} ${bp.name} starts with ${c.classLevels[0]}`); } }
    const g = fullGuide(D.guide_list.find(x => x.title.startsWith('Bloodrager Guide'))), dd = fromBuildPath(g, g.build_paths.find(b => /Dragon Disciple/.test(b.name)));
    want('Dragon Disciple path', [1, 5, 6, 15, 16, 20].map(l => dd.classLevels[l - 1]).join(), 'Bloodrager,Bloodrager,Dragon Disciple,Dragon Disciple,Bloodrager,Bloodrager');
    // CB8 Wisdom to AC and CMD, and the other class features that raise AC
    const ac = (cls, lvl, gear, arch, scores) => { const r = make(cls, lvl, null, c => { Object.assign(c.pointBuy, { Dex: 10, Wis: 16, Cha: 16, Int: 16 }, scores); c.archetypes = arch || []; c.gear = (gear || []).map(x => ({ item: x, market: 0, how: 'bought', effects: gearEffectGuess(x, '') })); }); return [r.ac.total, r.touch.total, r.ff.total, r.cmd.total - r.bab - r.mod.Str - 10].join('/'); };
    want('monk 1', ac('Monk', 1), '13/13/13/3'); want('monk 8', ac('Monk', 8), '15/15/15/5'); want('unchained monk 20', ac('Monk (Unchained)', 20), '18/18/18/8');
    want('monk in leather', ac('Monk', 8, ['Leather']), '12/10/12/0'); want('monk with a shield', ac('Monk', 8, ['Light wooden shield']), '11/10/11/0');
    want('ironskin monk', ac('Monk', 8, [], ['Ironskin Monk']), '13/10/13/0'); want('sacred fist 8', ac('Warpriest', 8, [], ['Sacred Fist']), '15/15/13/5');
    want('gunslinger 6 nimble', ac('Gunslinger', 6, ['Studded leather']), '15/12/13/2'); want('kensai 2 canny defense', ac('Magus', 2, [], ['Kensai']), '12/12/10/2');
    // CB9 Shield Focus, with and without a shield
    const sf = (gear, feats) => { const r = make('Fighter', 8, null, c => { c.gear = gear.map(x => ({ item: x, market: 0, how: 'bought', effects: gearEffectGuess(x, '') })); c.bonusFeats = feats.map(n => ({ n, lvl: 1 })); }); return r.ac.total + '/' + r.touch.total; };
    want('shield, no feat', sf(['+1 heavy steel shield'], []), '13/10'); want('Shield Focus', sf(['+1 heavy steel shield'], ['Shield Focus']), '14/10');
    want('both Shield Focus feats', sf(['+1 heavy steel shield'], ['Shield Focus', 'Greater Shield Focus']), '15/10'); want('Shield Focus without a shield', sf(['Breastplate'], ['Shield Focus']), '16/10');
    // CB10 a wooden holy symbol is not armor, also in an older save
    want('wooden holy symbol', gearEffectGuess('Holy symbol, wooden'), ''); want('wooden armor', /^AC armor \+3/.test(gearEffectGuess('Wooden armor')), true);
    const old = JSON.parse(JSON.stringify(blankFor('Cleric'))); old.rev = 13; old.gear = [{ item: 'Holy symbol, wooden', effects: 'AC armor +3; maxdex =3; acp =-1; asf =15' }, { item: '+1 heavy steel shield', effects: '' }];
    want('older save repaired', fromSaved(old).gear.map(g => /^AC \w+ \+\d/.exec(g.effects || '')).join('|'), '|AC shield +3');
    // CB11 Charisma on saves, CB12 maneuver training, CB13 shield check penalty, CB14 Double Slice
    const chaSaves = (cls, lvl, arch) => { const r = make(cls, lvl, null, c => { c.pointBuy.Cha = 16; c.archetypes = arch || []; }), b = make(cls, lvl, null, c => { c.pointBuy.Cha = 10; c.archetypes = arch || []; }); return ['fort', 'ref', 'will'].map(s => r.save[s].total - b.save[s].total).join(); };
    want('paladin 7 Charisma to saves', chaSaves('Paladin', 7), '3,3,3'); want('antipaladin 2', chaSaves('Antipaladin', 2), '3,3,3'); want('paladin 1', chaSaves('Paladin', 1), '0,0,0');
    want('martyr has no divine grace', chaSaves('Paladin', 7, ['Martyr']), '0,0,0'); want('mesmerist 2 towering ego', chaSaves('Mesmerist', 2), '0,0,3');
    const cmb = (cls, lvl, arch) => { const r = make(cls, lvl, null, c => { c.pointBuy.Str = 10; c.archetypes = arch || []; }); return r.cmb.total + '/' + (r.cmd.total - r.bab); };
    want('monk 7 CMB uses monk level', cmb('Monk', 7).split('/')[0], 7); want('zen archer 7 has no maneuver training', cmb('Monk', 7, ['Zen Archer']).split('/')[0], 5); want('monk 2', cmb('Monk', 2).split('/')[0], 1);
    want('scaled fist AC uses Charisma', ac('Monk', 1, [], ['Scaled Fist'], { Wis: 10 }), '14/14/14/4') /* human +2 Cha */;
    want('full plate and heavy shield check penalty', make('Cavalier', 7, null, c => { c.gear = ['+1 full plate', 'Heavy steel shield'].map(x => ({ item: x, market: 0, how: 'bought', effects: gearEffectGuess(x, '') })); }).acp, -7);
    const off = feats => make('Warpriest', 8, null, c => { c.pointBuy.Str = 20; c.attacks = [{ weapon: 'Short sword', abil: 'Str', dmgAbil: 'Str', enh: 0, hand: 'main' }, { weapon: 'Short sword', abil: 'Str', dmgAbil: 'Str', enh: 0, hand: 'off' }]; c.bonusFeats = feats.map(n => ({ n, lvl: 1 })); }).attacks[1].dmgParts[0].v;
    want('off hand, Str 22', off([]), 3); want('off hand with Double Slice', off(['Double Slice']), 6);
    // CB15 weapon proficiency: classes, races, archetypes and feats
    const prof = (cls, weapon, race, feats, arch, hand) => String(make(cls, 7, null, c => { c.race.std = race || 'Human'; c.archetypes = arch || []; c.attacks = [{ weapon, abil: 'Str', hand }]; c.bonusFeats = (feats || []).map(n => ({ n, lvl: 1 })); }).attacks[0].prof);
    for (const w of ['Hand crossbow', 'Rapier', 'Sap', 'Shortbow', 'Short sword', 'Sword cane']) want('investigator ' + w, prof('Investigator', w), true);
    for (const [exp, ...a] of [[false, 'Investigator', 'Longsword'], [true, 'Monk', '+1 kama'], [false, 'Monk', 'Greatsword'], [true, 'Monk (Unchained)', 'Temple sword'], [true, 'Samurai', 'Katana'], [true, 'Gunslinger', 'Musket'], [true, 'Brawler', 'Cestus'],
      [true, 'Spiritualist', 'Scythe'], [true, 'Wizard', 'Longsword', 'Elf'], [false, 'Wizard', 'Longsword'], [true, 'Fighter', 'Dwarven waraxe', 'Dwarf'], [false, 'Fighter', 'Dwarven waraxe'], [true, 'Fighter', 'Bastard sword', '', ['Exotic Weapon Proficiency (bastard sword)']],
      [true, 'Fighter', 'Bastard sword', '', [], [], 'two'], [false, 'Fighter', 'Bastard sword'], [true, 'Monk', 'Longbow', '', [], ['Zen Archer']], [null, 'Cleric', 'Longsword']]) want(a.filter(Boolean).join(' '), prof(...a), exp);
    want('save rev', blankFor('Monk').rev, 60);
    // CB16 prestige classes that name the class they advance: "caster level/highest spell level" of each casting class
    const spells = (lvl, ...order) => { const r = make(order[0][0], lvl, null, c => { c.classLevels = order.flatMap(([cls, n]) => Array(n).fill(cls)); }); return casterInfos(lvl).map(x => `${x.cls} ${x.cl}`).join(', '); };
    const topSpell = () => (casterInfo().SB.spd[casterInfo().lv] || []).reduce((t, x, i) => x != null ? i : t, 0);
    want('winter witch 5', spells(10, ['Witch', 5], ['Winter Witch', 5]), 'Witch 9'); want('... casts 5th-level spells', topSpell(), 5);
    want('winter witch advances only witch', spells(15, ['Wizard', 5], ['Witch', 5], ['Winter Witch', 5]), 'Wizard 5, Witch 9');
    want('technomancer 10', spells(17, ['Wizard', 7], ['Technomancer', 10]), 'Wizard 16'); want('master chymist 10', spells(17, ['Alchemist', 7], ['Master Chymist', 10]), 'Alchemist 14');
    want('master chymist 4', spells(11, ['Alchemist', 7], ['Master Chymist', 4]), 'Alchemist 9');
    want('crusader, cleric', spells(10, ['Cleric', 7], ["Inheritor's Crusader", 3]), 'Cleric 10'); want('crusader, paladin', spells(10, ['Paladin', 7], ["Inheritor's Crusader", 3]), 'Paladin 7');
    want('crusader does not advance a wizard', spells(10, ['Wizard', 7], ["Inheritor's Crusader", 3]), 'Wizard 7');
    want('loremaster, first class', spells(12, ['Wizard', 7], ['Cleric', 3], ['Loremaster', 2]), 'Wizard 9, Cleric 3');
    want('mystic theurge advances both', spells(8, ['Wizard', 3], ['Cleric', 3], ['Mystic Theurge', 2]), 'Wizard 5, Cleric 5');
    want('no casting prestige class left out', Object.keys(D.classes).filter(c => CLS(c).kind === 'prestige' && /\| \+1 level of /.test(CLS(c).text || '') && !(CLS(c).adv || []).some(Boolean)).join(), '');
    // CB17 caster level: only paladin, antipaladin and ranger are 3 behind; none before the first spells
    for (const [c, l, cl] of [['Bloodrager', 8, 8], ['Bloodrager', 3, 0], ['Medium', 8, 8], ['Paladin', 8, 5], ['Antipaladin', 8, 5], ['Ranger', 8, 5], ['Ranger', 3, 0], ['Wizard', 1, 1]]) { want(`${c} ${l} caster level`, make(c, l).cl, cl); }
    { const r = make('Bloodrager', 8); want('bloodrager 8 concentration', r.conc.total, 8 + r.mod.Cha); }
    // CB18 swashbuckler weapon training: "attack bonus/damage bonus/crit" from the class
    const train = (lvl, weapon, more) => { const r = make('Swashbuckler', lvl, null, c => { c.attacks = [{ weapon, abil: 'Str', dmgAbil: 'Str', hand: 'one' }]; if (more) more(c); }), a = r.attacks[0], v = ps => ps.filter(p => /^(Swashbuckler|Inspired Blade|Flying Blade|Mysterious Avenger): /.test(p.src)).reduce((t, p) => t + p.v, 0); return `${v(a.parts)}/${v(a.dmgParts)}/${a.crit}`; };
    const arch = n => c => { c.archetypes = [n]; }, feats = (...f) => c => { c.bonusFeats = f.map(n => ({ n, lvl: 1 })); };
    want('swashbuckler 4', train(4, 'Rapier'), '0/0/18-20/x2'); want('swashbuckler 8 rapier', train(8, 'Rapier'), '1/1/15-20/x2'); want('swashbuckler 20', train(20, '+1 rapier'), '4/4/15-20/x2');
    want('Improved Critical does not double twice', train(8, 'Rapier', feats('Improved Critical (rapier)')), '1/1/15-20/x2');
    want('scimitar', train(8, 'Scimitar'), '0/0/18-20/x2'); want('scimitar with Slashing Grace', train(8, 'Scimitar', feats('Slashing Grace (scimitar)')), '1/1/15-20/x2'); want('dervish scimitar', train(8, 'Scimitar', arch('Whirling Dervish')), '1/1/15-20/x2');
    want('spear is two-handed', train(8, 'Spear'), '0/0/x3'); want('shortbow', train(8, 'Shortbow').slice(0, 3), '0/0'); want('pistol', train(8, 'Pistol').slice(0, 3), '0/0');
    want('inspired blade 9', train(9, 'Rapier', arch('Inspired Blade')), '2/3/15-20/x2'); want('inspired blade, dagger', train(9, 'Dagger', arch('Inspired Blade')), '0/0/19-20/x2');
    want('flying blade starknife', train(9, 'Starknife', arch('Flying Blade')), '2/2/19-20/x3'); want('avenger whip', train(9, 'Whip', arch('Mysterious Avenger')), '1/1/x2'); want('arrow champion', train(9, 'Rapier', arch('Arrow Champion')), '0/0/18-20/x2');
    // CB19 shifter claws: "name bonuses damage crit"
    const claws = (lvl, more) => { const r = make('Shifter', lvl, null, c => { c.pointBuy.Str = 14; c.pointBuy.Dex = 10; if (more) more(c); }); return r.attacks.filter(x => x.a.cls === 'Shifter').map(x => `${x.label} ${x.its.map(v => v - r.bab).join('/')} ${x.dmg} ${x.crit}`).join('; '); };
    want('shifter 1', claws(1), 'Claws (2) 2/2 1d4 +2 x2'); want('shifter 8', claws(8), "Claws (2) 3/3 1d6 +3 x2; Shifter's fury (claw) 3/-2 1d6 +3 x2");
    want('shifter 17', /1d10 \+\d+ x3/.test(claws(17)), true); want('halfling claws', /1d3/.test(claws(1, c => { c.race.std = 'Halfling'; })), true);
    want('claw feats', /19-20/.test(claws(12, feats('Improved Critical (claw)'))) && /2d6/.test(claws(12, feats('Improved Natural Attack (claw)'))), true);
    want('claw focus and amulet', claws(1, c => { feats('Weapon Focus (claw)')(c); c.gear = [{ item: 'Amulet of Mighty Fists +2', market: 0, how: 'bought', effects: '' }]; }), 'Claws (2) 5/5 1d4 +4 x2');
    want('rageshaper slams', /^Slams \(2\)/.test(claws(8, arch('Rageshaper'))), true); want('oozemorph: morphic weapons, no claws', /^Morphic weapons \(3\)/.test(claws(8, arch('Oozemorph'))) && !/claw/i.test(claws(8, arch('Oozemorph'))), true);
    // CB20 to CB26: bombs, Invulnerable Rager, trapfinding, a horse's hooves (choices and spells known: class-picks.js)
    const mixed = (...parts) => { const seq = parts.flatMap(([c, k]) => Array(k).fill(c)); return make(parts[0][0], seq.length, null, c => { c.classLevels = [...seq, ...Array(20 - seq.length).fill(parts[0][0])]; }); };
    const bomb = r => (r.attacks.find(x => /^Bomb/.test(x.label)) || { dmg: 'none' }).dmg.split(' ')[0];
    want('alchemist 7 bombs', bomb(mixed(['Alchemist', 7])), '4d6'); want('alchemist 7 / master chymist 4 bombs', bomb(mixed(['Alchemist', 7], ['Master Chymist', 4])), '6d6');
    const dr = r => r.E.filter(e => e.t === 'dr').map(e => `${e.v}/${e.vs}`).join();
    want('invulnerable rager 9', dr(make('Barbarian', 9, null, arch('Invulnerable Rager'))), '4/—'); want('barbarian 6', dr(make('Barbarian', 6)), ''); want('barbarian 10', dr(make('Barbarian', 10)), '2/—'); want('bloodrager 13', dr(make('Bloodrager', 13)), '3/—');
    const device = (c, l) => { const r = make(c, l); return r.skill['Disable Device'].total - r.skill.Stealth.total; };
    want('investigator 10 trapfinding', device('Investigator', 10), 5); want('rogue 10 trapfinding', device('Rogue', 10), 5); want('fighter 10', device('Fighter', 10), 0);
    { const r = make('Cavalier', 10, null, c => { c.comp.kind = 'Horse'; }); const cs = r.comp || {}, hoof = (cs.attacks || []).find(x => /hoo/.test(x.n)), bite = (cs.attacks || []).find(x => /bite/.test(x.n)); want('horse has bite and hooves', !!(hoof && bite), true); if (hoof && bite) want('hooves of a horse trained for combat are primary', bite.atk - hoof.atk, 0);
      const y = make('Druid', 1, null, c => { c.bond = 'companion'; c.comp.kind = 'Horse'; }).comp.attacks, h1 = y.find(x => /hoo/.test(x.n)), b1 = y.find(x => /bite/.test(x.n)); want('untrained they are secondary (docile)', b1.atk - h1.atk, 5); }
    // CB37 worn or in the pack, CB38 metal armor
    const kinds = (...items) => items.map(n => gearKind({ item: n, effects: gearEffectGuess(n) || '' })).join();
    want('in the pack', kinds('Potion of Cure Light Wounds', 'Wand of Magic Missile (CL 1) [50 charges]', 'Spellbook', 'Black powder (dose)', 'Arrows (20)', "Thieves' tools", 'Handy Haversack', 'Sunrod'), Array(8).fill('pack').join());
    want('in use', kinds('Rapier', 'Chain shirt', '+1 mithral breastplate', 'Heavy steel shield', 'Cloak of Resistance +1', 'Ring of Protection +1', 'Belt of Giant Strength +2'), 'weapon,armor,armor,armor,worn,worn,worn');
    { R = make('Rogue', 3, 'Leather', c => { c.gear.push({ item: 'Sunrod', market: 2, how: 'bought', effects: '' }); }); want('a save says what is worn', JSON.parse(exportText()).gear.map(g => g.worn).join(), 'true,false'); }
    const metal = (cls, armor) => openItems(make(cls, 5, armor)).some(o => o.id === 'metal');
    want('shifter in a breastplate is flagged', metal('Shifter', 'Breastplate'), true); want('druid too', metal('Druid', 'Heavy steel shield'), true); want('shifter in hide is fine', metal('Shifter', 'Hide'), false); want('fighter is fine', metal('Fighter', 'Breastplate'), false);
    want('no kit puts metal on them', ['Druid', 'Shifter'].flatMap(c => [1, 4, 8, 12].flatMap(l => classKits(c, l).filter(k => { make(c, l); C.gear = []; kitAdd(k); return metalArmor().length; }).map(k => k.n))).join(), '');
    // CB7 the same feat twice counts once and is flagged; feats that may repeat are not
    const twice = (a, b) => c => { c.feats.c1 = a; c.feats.c3 = b; };
    const one = make('Cleric', 3, null, twice('Improved Initiative', '')).init.total, two = make('Cleric', 3, null, twice('Improved Initiative', 'Improved Initiative'));
    want('Improved Initiative twice', two.init.total, one); want('... is flagged', openItems(two).some(o => o.id.startsWith('dup:')), true);
    const fleet = make('Cleric', 3, null, twice('Fleet', 'Fleet')); want('Fleet twice', fleet.speed.total, 40); want('Fleet twice not flagged', openItems(fleet).some(o => o.id.startsWith('dup:')), false);
    return { fails, n, paths };
  });
  // CB5 no tab is wider than the window
  let widths = 0;
  for (const w of [360, 412, 768, 1100]) { await page.setViewportSize({ width: w, height: 915 });
    for (const k of await page.evaluate(() => { C = fromBuildPath(D.guides.Fighter[0], fullGuide(D.guides.Fighter[0]).build_paths[0]); render(); return TABS_NOW().map(t => t[0]); })) {
      const sw = await page.evaluate(k => { tab = k; render(); return document.documentElement.scrollWidth; }, k); widths++; if (sw > w) out.fails.push(`${k} tab is ${sw} px wide in a ${w} px window`); } }
  out.fails.push(...errors.map(e => 'page error: ' + e));
  for (const f of out.fails) console.log('FAIL ' + f);
  console.log(`${out.n} checks, ${out.paths} build paths, ${widths} tab widths; ${out.fails.length} failures`);
  await browser.close(); process.exit(out.fails.length ? 1 : 0);
})();
