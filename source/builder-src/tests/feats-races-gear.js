// What feats, conditions, attack options, traits, racial traits and gear do to the numbers (v0.42), against their rules text.
// Usage: node tests/feats-races-gear.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0;
    const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const make = (cls, lvl, more, race) => { C = blankFor(cls); C.level = lvl; Object.assign(C.pointBuy, { Str: 16, Dex: 18, Con: 12, Int: 14, Wis: 16, Cha: 12 }); C.increases = {}; C.race.mode = 'standard'; C.race.std = race || 'Human'; C.race.stdChoice = '';
      ensureLevels(); if (more) more(C); return calc(); };
    const feats = (...f) => c => { c.bonusFeats = f.map(x => ({ n: x, lvl: 1 })); }, all = (...f) => c => f.forEach(x => x(c));
    const gear = (...i) => c => { c.gear = i.map(x => ({ item: x, market: 0, how: 'bought', effects: gearEffectGuess(x, '') })); };
    const wield = (...w) => c => { c.attacks = w.map(x => Object.assign({ abil: '', dmgAbil: '', hand: 'one' }, typeof x === 'string' ? { weapon: x } : x)); };
    const FROM = { ac: r => r.ac.total, init: r => r.init.total, fort: r => r.save.fort.total, ref: r => r.save.ref.total, will: r => r.save.will.total, cmd: r => r.cmd.total, speed: r => r.speed.total, ranks: r => r.ranksAvail.total, hp: r => r.hp.house, moves: r => r.moves.map(m => m.mode + m.ft).join() };
    const val = (r, k) => FROM[k] ? FROM[k](r) : r.skill[k].total;
    const diff = (feat, keys, base) => { const a = make('Fighter', 11, base), va = keys.map(k => val(a, k)), b = make('Fighter', 11, all(base || (() => {}), feats(feat))); return keys.map((k, i) => val(b, k) - va[i]).join(); };
    // feats read by hand (34-feat-rules.js)
    for (const [f, keys, exp] of [['City Born (Hidden Crown City)', ['ref', 'Intimidate'], '1,2'], ['Country Born', ['will'], 1], ['Twisted Flesh', ['ac', 'fort', 'Bluff', 'Intimidate'], '1,-1,-1,1'], ['Totem Spirit (Hidden Name 82)', ['init', 'Ride'], '2,2'], ['Tribal Scars (Bearpelt)', ['fort', 'Intimidate'], '1,2'],
      ['Cunning', ['ranks'], 11], ['Human Spirit', ['ranks'], 4], ['Improved Natural Armor', ['ac'], 1], ['Wilding Stride', ['speed'], 10], ['Monkey Style', ['Acrobatics'], 3], ['Bravery in Action', ['init'], 3], ['Undaunted Bravery', ['Intimidate'], 3], ['Kobold Confidence (Wisdom)', ['fort'], 2], ['Martial Dominance', ['Intimidate'], 11],
      ['Elongated Cranium (Ovoid Compression)', ['Appraise', 'Heal', 'Bluff'], '2,-1,-1'], ['Fascinated by the Mundane', ['Bluff', 'Diplomacy'], '2,0'], ['Scholar (Knowledge (arcana), Knowledge (history))', ['Knowledge (arcana)', 'Knowledge (nature)'], '2,0']]) want(f, diff(f, keys), exp);
    want('Climbing Vine', FROM.moves(make('Fighter', 5, feats('Climbing Vine'))), 'climb10'); want('Barracuda Dash', FROM.moves(make('Fighter', 5, feats('Barracuda Dash'))), 'swim30');
    // class skills from feats
    const cs = (f, s) => make('Fighter', 5, feats(f)).skill[s].cs; want('Cosmopolitan', ['Bluff', 'Heal', 'Diplomacy'].map(s => cs('Cosmopolitan (Bluff, Heal)', s)).join(), 'true,true,false'); want('Noble Scion', cs('Noble Scion', 'Knowledge (nobility)'), true);
    // feats that ask for a choice
    make('Fighter', 5, feats('Skill Focus')); want('open choice', featPicksOpen().map(f => f.n).join(), 'Skill Focus'); setFeatPick('bonusFeats.0', 0, 'Stealth'); want('choice written', C.bonusFeats[0].n, 'Skill Focus (Stealth)'); want('choice done', featPicksOpen().length, 0);
    // mythic feats
    const myth = (f, base) => c => { feats(base)(c); c.mythic = { on: true, tier: 4, path: 'Champion', path2: '', abilities: {}, feats: f ? { 1: f } : {}, abil: {} }; };
    for (const [f, base, k, exp] of [['Mythic Dodge', 'Dodge', 'ac', 1], ['Mythic Improved Initiative', 'Improved Initiative', 'init', 4], ['Mythic Toughness', 'Toughness', 'hp', 11]]) want(f, FROM[k](make('Fighter', 11, myth(f, base))) - FROM[k](make('Fighter', 11, myth('', base))), exp);
    // attack rows on "auto"
    const rows = r => r.attacks.map(a => `${a.abil}/${a.dmgAbil} ${a.its.join('/')} ${a.dmg}`).join(' | ');
    want('auto, no Finesse', rows(make('Fighter', 9, wield('Rapier', 'Longbow', 'Javelin'))), 'Str/Str 12/7 1d6 +3 | Dex/none 13/8 1d8 | Dex/Str 13/8 1d6 +3');
    want('Weapon Finesse', rows(make('Fighter', 9, all(feats('Weapon Finesse'), wield('Rapier', 'Longsword', 'Elven curve blade')))).replace(/ \d+\/\d+/g, ''), 'Dex/Str 1d6 +3 | Str/Str 1d8 +3 | Dex/Str 1d10 +3');
    for (const [f, w] of [['Fencing Grace', 'Rapier'], ['Starry Grace', 'Starknife'], ['Dervish Dance', 'Scimitar'], ['Slashing Grace (longsword)', 'Longsword']]) want(f, make('Fighter', 5, all(feats('Weapon Finesse', f), wield(w))).attacks[0].dmgAbil, 'Dex');
    want('a shield stops Fencing Grace', make('Fighter', 5, all(feats('Weapon Finesse', 'Fencing Grace'), wield('Rapier'), gear('Heavy steel shield'))).attacks[0].dmgAbil, 'Str');
    want('swashbuckler finesse', rows(make('Swashbuckler', 1, wield('Rapier', 'Longsword'))), 'Dex/Str 5 1d6 +3 | Str/Str 4 1d8 +3'); want('composite bow rating', make('Fighter', 1, wield('Composite longbow (+2 Str)')).attacks[0].dmg, '1d8 +2');
    want('older rows keep their abilities', rows(make('Fighter', 9, wield({ weapon: 'Longbow', abil: 'Dex', dmgAbil: 'Str' }))), 'Dex/Str 13/8 1d8 +3');
    // attack options
    const opt = (r, i, n) => { const o = (r.attacks[i].options || []).find(o => o.n === n); return o ? o.its.join('/') + ' ' + o.dmg : ''; };
    { const r = make('Fighter', 9, all(feats('Power Attack', 'Deadly Aim', 'Rapid Shot'), wield({ weapon: 'Greatsword', hand: 'two' }, 'Longsword', 'Longbow'))); want('Power Attack, two hands', opt(r, 0, 'Power Attack'), '9/4 2d6 +13'); want('Power Attack, one hand', opt(r, 1, 'Power Attack'), '9/4 1d8 +9'); want('Deadly Aim', opt(r, 2, 'Deadly Aim'), '10/5 1d8 +6'); want('Rapid Shot', opt(r, 2, 'Rapid Shot'), '11/11/6 1d8'); }
    want('Furious Focus', opt(make('Fighter', 9, all(feats('Power Attack', 'Furious Focus'), wield({ weapon: 'Greatsword', hand: 'two' }))), 0, 'Power Attack'), '12/4 2d6 +13');
    // the Play screen
    const at = (cond, opts, get, neg) => { C.play = { cond, opts, neg }; return get(tableCalc(calc())); }, b = make('Fighter', 9, all(feats('Dodge', 'Combat Expertise', 'Power Attack'), wield({ weapon: 'Greatsword', hand: 'two' }), gear('+1 breastplate'))), base = [b.ac.total, b.attacks[0].its[0], b.save.will.total];
    want('base', base.join(), '22,12,6'); const nums = r => [r.ac.total, r.attacks[0].its[0], r.save.will.total].join();
    for (const [c, o, exp] of [[['Shaken'], [], '22,10,4'], [['Shaken', 'Frightened'], [], '22,10,4'], [['Shaken', 'Sickened'], [], '22,8,2'], [['Blinded'], [], '15,12,6'], [['Fatigued', 'Exhausted'], [], '19,9,6'], [['Helpless'], [], '12,12,6'], [['Prone'], [], '22,8,6'], [[], ['Power Attack'], '22,9,6'], [[], ['Combat Expertise'], '25,9,6'], [[], ['Fighting defensively'], '24,8,6'], [[], ['Charge'], '20,14,6'], [[], ['Haste'], '23,13,6']]) want([...c, ...o].join(' + '), at(c, o, nums), exp);
    want('negative levels', at(['Energy drained'], [], r => nums(r) + ',' + r.hp.house, 2), `22,10,4,${b.hp.house - 10}`); want('the character itself is untouched', nums(calc()), base.join());
    // traits and drawbacks
    const taken = (n, o) => c => { c.traits = []; const was = C; C = c; takeTrait(n); if (o != null) chooseTraitOption(0, o); C = was; };
    const td = (n, o, keys) => { const a = make('Fighter', 5), b = make('Fighter', 5, taken(n, o)); return keys.map(k => val(b, k) - val(a, k)).join(); };
    for (const [n, o, keys, exp] of [['Resilient', null, ['fort'], 1], ['Friend in Every Town', null, ['Diplomacy', 'Knowledge (local)'], '1,1'], ['Venom Resistance', null, ['fort'], 0], ['Twitchy', null, ['ref', 'init'], '1,2'], ['Merchant', null, ['Sense Motive'], 0],
      ['Spirit Animal', null, ['fort', 'ref', 'will'], '0,0,0'], ['Spirit Animal', 'Smilodon', ['fort', 'ref', 'will'], '0,1,0'], ['Drug Addict', 'Personal Addiction', ['fort', 'Knowledge (local)'], '1,0'], ['Younger Sibling', 'Hidden Innkeeper', ['fort', 'will'], '0,1']]) want(n + (o ? ': ' + o : ''), td(n, o, keys), exp);
    const cst = (n, o, s) => make('Fighter', 5, taken(n, o)).skill[s].cs; want('class skill of the benefit taken', [cst('Framed', 'Dropout', 'Spellcraft'), cst('Framed', 'Dropout', 'Bluff'), cst('Framed', '', 'Spellcraft')].join(), 'true,false,false');
    make('Fighter', 5, taken('Spirit Animal')); want('asks for the benefit', traitIssues(0).some(x => /Choose its benefit/.test(x.msg)), true);
    want('every trait can be taken', D.traits.filter(t => { C.traits = []; takeTrait(t.n); const o = traitOptions(t); return parseEffects(C.traits[0].effect).some(e => e.bad) || (o && o.options.some(x => parseEffects(traitFx(t, x.n)).some(e => e.bad))); }).map(t => t.n).join(), '');
    // racial traits
    const race = (r, ...alts) => make('Wizard', 5, c => { c.race.alts = alts.map(n => ({ n, effect: altEffect(altRec(r, n)) })); }, r);
    const defs = r => r.E.filter(e => /^(sr|resist:|immune:)/.test(e.t)).map(e => `${e.t} ${e.set}`).join();
    want('Tiefling resistances', defs(race('Tiefling')), 'resist:cold 5,resist:electricity 5,resist:fire 5'); want('Drow', defs(race('Drow')), 'immune:magic sleep 1,sr 11'); want('Fell Magic', JSON.stringify(race('Gnome', 'Fell Magic').dcSchool), '{"necromancy":1}');
    want('Giant Ancestry', race('Human', 'Giant Ancestry').cmd.total - race('Human').cmd.total, 1); want('Dimdweller only in dim light', race('Human', 'Dimdweller').skill.Stealth.total, race('Human').skill.Stealth.total);
    want('size counts once', [race('Halfling'), race('Human')].map(r => r.ac.total).join(), '16,14'); want('Defensive Training of the svirfneblin', race('Svirfneblin').ac.total, 18);
    const some = r => condEffects(r.E).map(c => c.txt).join('; '); want('bonuses with a condition', some(make('Fighter', 5, null, 'Dwarf')).includes('+2 saves vs poison, spells, and spell-like abilities'), true);
    want('they are in no total', make('Fighter', 5, c => { c.race.alts = []; }, 'Dwarf').ac.total, make('Fighter', 5, null, 'Human').ac.total); want('underground only', altEffect(altRec('Half-Orc', 'Evader')), 'skill:Stealth racial +1 when underground; skill:Survival racial +5 when used to avoid becoming lost underground'); want('one condition, one bonus', altEffect(altRec('Human', 'Heart of the Mountains')), 'skill:Climb racial +2; skill:Acrobatics racial +2 when used to move on narrow surfaces and uneven ground');
    want('every racial trait reads', D.racial_traits.filter(t => parseEffects(raceTraitFx(t)).some(e => e.bad)).map(t => t.n).join(), '');
    { const r = make('Fighter', 5, c => { c.race.mode = 'custom'; c.race.traits = ['Dual-Minded', 'Spell Resistance, Lesser', 'Fiendish Resistance'].map(n => ({ n, param: '', effect: rbPickEffect(RB.traits.get(lc(n)), 1) })); }), b = make('Fighter', 5, c => { c.race.mode = 'custom'; c.race.traits = []; });
      want('race builder traits', [r.save.will.total - b.save.will.total, defs(r)].join(), '2,sr 11,resist:cold 5,resist:electricity 5,resist:fire 5'); }
    // saves from before v0.42
    { const was = { rev: 41, traits: [{ n: 'Venom Resistance', effect: 'fort trait +2' }, { n: 'Friend in Every Town', effect: 'skill:Knowledge (local) trait +1' }, { n: 'Resilient', effect: 'fort trait +3' }, { n: 'Spirit Animal', effect: 'fort trait +1; ref trait +1; will trait +1' }], race: { mode: 'standard', std: 'Hobgoblin', alts: [{ n: 'Slave Hunter', effect: 'fort racial +2; skill:Survival racial +2' }] } };
      const c = fromSaved(was); want('older save', [...c.traits.map(t => t.effect), c.race.alts[0].effect].join(' | '), 'fort trait +2 vs poison | skill:Knowledge (local) trait +1; skill:Diplomacy trait +1 | fort trait +3 |  | skill:Survival racial +2; fort racial +2 vs disease'); }
    // magic items (36-gear-rows.js, 36-armor-abilities.js, 36-gear-options.js, 36-gear-levels.js)
    const guess = n => gearEffectGuess(n, '', null), worn = (cls, lv, ...items) => make(cls, lv, gear(...items));
    for (const [n, exp] of [['Swallowtail Bracers', 'saves luck +1; skills luck +1'], ['Scarab of Protection', 'sr =20'], ['+1 improved shadow chain shirt', 'AC armor +5; maxdex =4; acp =-1; asf =20; skill:Stealth competence +10'], ['+1 shadow, improved chain shirt', 'AC armor +5; maxdex =4; acp =-1; asf =20; skill:Stealth competence +10'],
      ['+1 greater fire resistance breastplate', 'AC armor +7; maxdex =3; acp =-3; asf =25; resist:fire =30'], ['+2 spell resistance (15) full plate', 'AC armor +11; maxdex =1; acp =-5; asf =35; sr =15'], ['Adamantine breastplate', 'AC armor +6; maxdex =3; acp =-3; asf =25; dr =2 vs —'], ['Dwarven Plate', 'AC armor +9; maxdex =1; acp =-5; asf =35; dr =3 vs —'],
      ['Elephant Shield', 'AC shield +3; acp =-1; asf =5; cmb circumstance +3 when bull rushing'], ['Ring of Resistance +3', 'saves resistance +3'], ['Belt of Physical Might +2', ''], ['Heavy steel shield', 'AC shield +2; acp =-2; asf =15'], ['Halo of Menace', ''], ['Charm Bracelet', '']]) want(n, guess(n), exp);
    want('every row is an item or a tier of one', Object.keys(GEAR_ROWS).filter(n => !ITEM.get(lc(n)) && !variantItem(n) && (ITEM.has('jetpack') || !TECH_GEAR_ROWS[n])).join(), ''); // the technological items came with their own import
    want('every piece of equipment reads', [...ITEM.values()].filter(i => parseEffects(guess(i.n)).some(e => e.bad)).map(i => i.n).join(), '');
    want('every technology row reads', Object.entries(TECH_GEAR_ROWS).filter(([, fx]) => parseEffects(fx.replace(/^=/, '')).some(e => e.bad)).map(x => x[0]).join(), '');
    want('Powered Armor', ['sense:darkvision', 'speed:fly', 'resist:fire'].map(k => parseEffects(TECH_GEAR_ROWS['Powered Armor']).find(e => e.t === k).set).join(), '120,20,10'); want('Cortex gun', gearOptions('Cortex gun (mark III)').map(o => o.fx).slice(0, 2).join(), 'Str inherent +3,Dex inherent +3'); want('every item reads', D.items.filter(i => parseEffects(guess(i.n)).some(e => e.bad)).map(i => i.n).join(), '');
    want('every choice reads', D.items.filter(i => (gearOptions(i.n) || []).some(o => parseEffects(o.fx).some(e => e.bad))).map(i => i.n).join(), '');
    want('nothing given twice', D.items.filter(i => { const k = parseEffects(guess(i.n)).filter(e => !e.cond).map(e => e.t + '|' + e.type); return new Set(k).size < k.length; }).map(i => i.n).join(), '');
    { C = blankFor('Wizard'); C.pointBuy = { Str: 8, Dex: 14, Con: 12, Int: 18, Wis: 13, Cha: 10 }; want('two best scores to start with', [gearEffectGuess('Belt of Physical Might +2', ''), gearEffectGuess('Headband of Mental Prowess +4', '')].join(' | '), 'Dex enhancement +2; Con enhancement +2 | Int enhancement +4; Wis enhancement +4');
      C.gear = [{ item: 'Belt of Physical Might +2', effects: gearEffectGuess('Belt of Physical Might +2', ''), how: 'bought' }, { item: 'Cape of Free Will', effects: '', market: 0, how: 'bought' }, { item: '+1 energy resistance chain shirt', effects: '', how: 'bought' }];
      want('the choice now', gearOptionNow(C.gear[0]).n, 'Dex and Con'); chooseGearOption(0, 'Str and Dex'); want('another choice', C.gear[0].effects, 'Str enhancement +2; Dex enhancement +2'); chooseGearOption(1, '+3'); want('a grade sets the price', [C.gear[1].effects, C.gear[1].market].join(), 'saves resistance +3; will resistance +4,13500');
      chooseGearOption(1, '+4'); want('and changes it', C.gear[1].market, 24000); want('energy of an armor', gearOptions(C.gear[2].item).map(o => o.n).join(), 'Acid,Cold,Electricity,Fire,Sonic'); want('may be replaced', [gearFxUntouched('Belt of Physical Might +2', 'Str enhancement +2; Dex enhancement +2'), gearFxUntouched('Belt of Physical Might +2', 'Str +9')].join(), 'true,false'); }
    { const a = make('Fighter', 9, wield('Longbow', 'Longsword', 'Light crossbow')), b = make('Fighter', 9, all(wield('Longbow', 'Longsword', 'Light crossbow'), gear('Bracers of Archery (Greater)'))); want('bracers of archery', a.attacks.map((x, i) => b.attacks[i].its[0] - x.its[0] + '/' + (b.attacks[i].dmgParts.reduce((t, p) => t + p.v, 0) - x.dmgParts.reduce((t, p) => t + p.v, 0))).join(), '2/1,0/0,0/0'); }
    { const f = (cls, n, key, ...i) => key(make(cls, n, gear(...i))) - key(make(cls, n)); want("monk's robe", [f('Monk', 7, r => r.ac.total, "Monk's Robe"), f('Wizard', 7, r => r.ac.total, "Monk's Robe")].join(), '2,1'); make('Monk', 7, gear("Monk's Robe")); want("monk's robe, fists", unarmedDice(), '2d6');
      want('sash of the war champion', make('Fighter', 7, gear('Sash of the War Champion')).fighter.bravery, 3); }
    { const pool = (cls, n, key, ...i) => (resourcesOf(make(cls, n, gear(...i))).find(r => r.f === key) || {}).v, more = (cls, n, key, i) => pool(cls, n, key, i) - pool(cls, n, key); want('more uses a day', [more('Druid', 8, 'wild shape', "Druid's Vestment"), more('Paladin', 6, 'lay on hand', 'Bracers of the Merciful Knight'), more('Cleric', 5, 'channel energy', 'Vestments of War')].join(), '1,2,1'); }
    want('a manual on the Gear tab counts', make('Fighter', 5, gear('Manual of Gainful Exercise +2')).abil.Str.total - make('Fighter', 5).abil.Str.total, 2);
    { const c = fromSaved({ rev: 41, gear: [{ item: 'Swallowtail Bracers', effects: '' }, { item: '+1 fire resistance breastplate', effects: 'AC armor +7; maxdex =3; acp =-3; asf =25' }, { item: 'Scarab of Protection', effects: 'sr =5' }, { item: 'Belt of Physical Might +2', effects: 'Str enhancement +2; Con enhancement +2' }] }); want('older gear', c.gear.map(g => g.effects).join(' | '), 'saves luck +1; skills luck +1 | AC armor +7; maxdex =3; acp =-3; asf =25; resist:fire =10 | sr =5 | Str enhancement +2; Con enhancement +2'); }
    { R = make('Cavalier', 5, wield('Lance')); const b = R, T = (C.play = { ...playState(), opts: ['Mounted charge'] }, tableCalc(R)); want('a state counts once on an attack row', T.attacks[0].its[0] - b.attacks[0].its[0], 4); }
    // prerequisites that are not numbers (35-prereq-checks.js)
    { const be = (cls, n, o = {}) => { C = blankFor(cls); C.level = n; C.race.mode = 'standard'; C.race.std = 'Human'; Object.assign(C, o); if (o.race) C.race = Object.assign({ mode: 'standard', std: 'Human', alts: [] }, o.race); ensureLevels(); };
      const say = v => v === null ? '?' : v ? 'yes' : 'no', asks = (kind, ...xs) => xs.map(x => say(PREREQ_KINDS[kind](x, prereqCtx())[0])).join(), text = x => textPrereqs(x, prereqCtx()).map(r => say(r[0])).join();
      const prereqCtx = () => ({ at: C.level, bab: baseAt(C.level).bab, hasF: n => chosenFeats().some(f => lc(f.n) === lc(n)), casters: casterInfos(C.level), ranks: () => 0 });
      be('Fighter', 12); want('race', asks('race', 'human', 'elf', 'human (hidden frontier)'), 'yes,no,?');
      be('Fighter', 12, { race: { std: 'Half-Orc' } }); want('half-orcs are orcs and humans', asks('race', 'orc', 'human', 'half-orc', 'dwarf'), 'yes,yes,yes,no');
      be('Fighter', 12, { race: { std: 'Dwarf' } }); want('racial traits', asks('racial', 'stonecunning', 'hatred', 'gnome magic'), 'yes,yes,no');
      be('Fighter', 12, { race: { mode: 'custom', name: 'Moonkin', traits: [], abilMods: {}, type: 'Humanoid', size: 'Medium' } }); want('a built race is asked about, not refused', asks('race', 'moonkin', 'elf'), 'yes,?');
      be('Fighter', 12, { race: { std: 'Halfling' } }); want('size', asks('size', 'Small size or smaller', 'size Large or larger', 'Medium size'), 'yes,no,no');
      be('Cleric', 9, { alignment: 'LG', deity: 'Hidden Forge God', channel: 'positive' });
      want('alignment', asks('align', 'nongood alignment', 'any lawful alignment', 'lawful good alignment', 'nonchaotic alignment') + '|' + text('neutral or chaotic evil alignment') + text('good or lawful alignment'), 'no,yes,yes,yes|noyes');
      want('deity', asks('deity', 'hidden forge god', 'hidden world-eater', 'one of the eldest') + '|' + text("alignment must be within one step of your deity's"), 'yes,no,?|yes');
      want('channel dice', asks('channel', 5, 6) + '|' + text('Channel positive energy 3d6') + text('Channel negative energy 4d6'), 'yes,no|yesno');
      want('spells', asks('casts', 'divine spells', '5th-level spells', '6th-level spells', 'arcane spells', 'dispel magic'), 'yes,yes,no,no,?');
      C.alignment = C.deity = ''; want('nothing chosen yet', asks('align', 'evil alignment') + asks('deity', 'hidden forge god'), '??');
      be('Fighter', 12); want('a fighter has none of these', asks('feature', 'rage', 'channel energy', 'sneak attack', 'familiar', 'bardic performance', 'grit') + '|' + asks('casts', 'arcane spells', 'dispel magic') + '|' + text('Amateur GunslingerUC or the grit class feature'), 'no,no,no,no,no,no|no,no|no');
      want('and has these', asks('feature', 'weapon training', 'armor training', 'bravery'), 'yes,yes,yes');
      be('Rogue', 5); want('sneak attack dice', text('sneak attack +3d6') + text('sneak attack +4d6') + asks('feature', 'sneak attack', 'trapfinding'), 'yesnoyes,yes');
      be('Gunslinger', 5); want('deeds and book codes', text('pistol-whip gunslinger deed') + text('Amateur GunslingerUC or the grit class feature') + text('derring-do deed') + text('Heavy Armor Proficiency'), 'yesyesnono');
      be('Mesmerist', 5); want('names with a book code', asks('feature', 'painful stareoa', 'mesmerist tricks'), 'yes,yes');
      be('Bloodrager', 5); want('bloodrage counts as rage', asks('feature', 'rage'), 'yes'); be('Antipaladin', 5); want('touch of corruption counts as lay on hands', asks('feature', 'lay on hands'), 'yes');
      be('Brawler', 5, { archetypes: ['Exemplar'] }); want('what an archetype may give is asked about', asks('feature', 'bardic performance'), '?');
      be('Skald', 5); want('raging song counts as performance', asks('feature', 'bardic performance'), 'yes');
      be('Wizard', 5); want('a wizard with no arcane bond yet', asks('feature', 'familiar'), '?'); C.arcaneBond = 'Cat familiar'; want('and with a familiar', asks('feature', 'familiar'), 'yes');
      be('Ranger', 5); want('which favored enemy is for the player to say', asks('feature', 'favored enemy', 'favored enemy (dragon)'), 'yes,?');
      want('what nobody can know stays a question', text('must have died at least once or been possessed by an undead creature'), '?');
      want('a bare "or" belongs to the clause before it', textPrereqs('Ability to acquire a familiar,or phantom', prereqCtx()).length, 1);
      C = blankFor('Fighter'); C.level = 20; ensureLevels(); const all = D.feats.map(f => checkFeat(f.n, 20)); want('no feat says "Unparsed"', all.filter(r => r.check.some(x => /^Unparsed/.test(x))).length, 0); }
    // bonuses feats give only sometimes (34-feat-sometimes.js)
    { const known = new Set(Object.keys(blankFor('Fighter') && calc().skill)), rows = [...Object.keys(FEAT_SOMETIMES), ...Object.keys(EITR_SOMETIMES)], fx = rows.flatMap(k => parseEffects(featSometimes(k)));
      want('every row is a feat', Object.keys(FEAT_SOMETIMES).filter(k => !FEAT.get(k)).join(), ''); want('every row reads, and has a condition', fx.filter(e => e.bad || !e.cond).length, 0);
      const some = (cls, lvl, ...f) => condEffects(make(cls, lvl, feats(...f)).E).map(e => e.text || e.raw || JSON.stringify(e)).join(' | ');
      want('mobility', /attacks of opportunity/.test(some('Fighter', 5, 'Mobility')), true); want('combat casting', /concentration/i.test(some('Wizard', 5, 'Combat Casting')), true);
      want('and in no total', diff('Mobility', ['ac'])  , 0); }
    want('Warrior Priest', diff('Warrior Priest', ['init']), 1); want('Frozen Skin', defenseList(make('Fighter', 5, feats('Frozen Skin')).E).map(d => d.txt).join(), 'Resist cold 3');
    // artifacts, cursed items, implants (36-gear-special.js), items by level and sets (36-gear-options.js), wielder's bonuses
    want('special items exist', Object.keys(SPECIAL_GEAR_ROWS).filter(n => !ITEM.get(lc(n))).join(), '');
    { const d = (i, k, lv = 8) => val(worn('Fighter', lv, i), k) - val(make('Fighter', lv), k);
      want('special items', [d("Heart's Bane", 'ac'), d("Heart's Bane", 'hp'), d('Aegis', 'will'), d('Unlucky Figurine', 'cmd'), d('Robe of Vermin', 'init'), d('Hidden Sunken Empire Sealstone', 'Knowledge (arcana)'), d('Sallowflesh', 'ac'), d('Splintered Mind', 'init')].join(), '6,60,4,-2,-5,4,2,-2');
      want('a penalty only against some attacks is in no total', d('Armor of Arrow Attraction', 'ac') > 0, true); }
    { const opt = (item, lv) => { C = blankFor('Fighter'); C.level = lv; return gearEffectGuess(item, ''); }; want('items by level', [3, 10, 15].map(l => opt("Carved King's Band", l)).join('|'), '|Int enhancement +4|Int enhancement +6'); want('shield by level', opt('Unyielding Aegis', 11), 'AC shield +4; acp =-1; asf =15; ref +4');
      want('sets', gearOptions("Hidden Perfection God's Meditation").map(o => o.n + ': ' + o.fx).join(' | '), '2 pieces: cmd insight +4 | 3 pieces: cmd insight +4; speed +10'); want('amulet of the blooded', gearOptions('Amulet of the Blooded').find(o => o.n === 'Draconic, fire').fx, 'resist:fire =5; AC natural +1'); }
    { const r = make('Fighter', 5, wield('+1 dueling rapier')), base = make('Fighter', 5, wield('Rapier')); want('dueling', [r.init.total - base.init.total, condEffects(r.E).some(e => /^\+4 initiative when the dueling/.test(e.txt))].join(), '0,true'); }
    { const c = fromSaved({ rev: 42, gear: [{ item: 'Aegis', effects: 'AC shield +6; acp =-1; asf =15' }, { item: 'Belt of Weakness', effects: 'Con -1' }] }); want('gear of a v0.42 save', c.gear.map(g => g.effects).join(' | '), 'AC shield +6; acp =-1; asf =15; saves resistance +4 | Con -1'); }
    { const eq = (l, a, b) => want(l, JSON.stringify(a), JSON.stringify(b)), mk = (cls, l) => { C = blankFor(cls); C.level = l; ensureLevels(); C.traits = []; }; let R9;
    // ---- traits, drawbacks and racial traits (21-trait-rows.js, 19-race-picks.js, 19-race-senses.js) ----
    { const bad = [], sk = new Set(allSkillNames().concat(D.skills.map(s => s.n))), known = k => sk.has(k) || /^(Craft|Perform|Profession|Knowledge)( \(|$)/.test(k);
    const look = (n, fx) => { for (const e of parseEffects(fx, n)) { const t = e.t.replace(/^cond:/, ''); if (e.t === '?' || /^skill:/.test(t) && !known(t.slice(6)) || !/^cond:/.test(e.t) && /checks|rolls/.test(e.t)) bad.push(`${n}: ${e.bad || e.t}`); } };
    const names = new Set(D.traits.map(t => lc(noApos(t.n)))), races = new Set(D.racial_traits.map(t => t.race + '|' + noApos(t.n))), any = new Set(D.racial_traits.map(t => '*|' + noApos(t.n)));
    eq('every trait row names a trait', [TRAIT_ROWS, TRAIT_PICKS, TRAIT_CHOICES].flatMap(o => Object.keys(o)).filter(n => !names.has(n)), []);
    eq('every racial row names a racial trait', [RACE_ROWS, RACE_SENSES, RACE_PICKS].flatMap(o => Object.keys(o)).filter(n => !races.has(n) && !any.has(n) && !/^custom\|/.test(n)), []);
    for (const t of D.traits) { const O = traitOptions(t); for (const o of ['', ...(O ? O.options.map(x => x.n) : [])]) look(t.n, traitFx(t, o)); }
    for (const t of D.racial_traits) look(t.race + ' ' + t.n, raceTraitFx(t));
    eq('no trait has an effect the builder can not read', bad, []);
    }
    const trait = (n, more, cls = 'Fighter') => { mk(cls, 5); takeTrait(n); const t = C.traits[0]; if (more && more.opt) chooseTraitOption(0, more.opt); if (more) for (const f of PICK_FIELDS) if (more[f]) t[f] = more[f]; return R9 = calc(); };
    const typed = (R, k, src) => R.E.filter(e => e.t === k && src.test(e.src)).reduce((s, e) => s + e.v, 0), some = R => condEffects(R.E).map(x => x.txt).join(' | ');
    eq('Artisan: +2 on the chosen Craft', typed(trait('Artisan', { skill: 'Craft (bows)' }), 'skill:Craft (bows)', /Artisan/), 2);
    { const R = trait('Athletic Champion', { skill: 'Climb', skill2: 'Swim' }); eq('Athletic Champion: two skills', [typed(R, 'skill:Climb', /Athletic/), typed(R, 'skill:Swim', /Athletic/), typed(R, 'skill:Perception', /Athletic/), isClassSkill('Swim')], [1, 1, 0, true]); }
    { trait('Athletic Champion', { skill: 'Climb' }); eq('Athletic Champion: asks for the second skill', traitIssues(0).some(x => /skills below/.test(x.msg)), true); }
    { const a = trait("Soul-Searcher's Strength").save.will.total, b = trait("Soul-Searcher's Strength", { opt: 'Will' }).save.will.total; eq('a trait with a save to choose', b - a, 1); }
    { const R = trait('Persecuted Expatriate', { opt: 'Oni' }); eq('Persecuted Expatriate: oni', [typed(R, 'skill:Disguise', /Persecuted/), isClassSkill('Disguise'), isClassSkill('Escape Artist')], [1, true, false]); }
    eq('Convincing Liar helps both skills', [typed(trait('Convincing Liar'), 'skill:Bluff', /Liar/), typed(R9, 'skill:Intimidate', /Liar/)], [1, 1]);
    eq('Misbegotten: Dexterity skills', typed(trait('Misbegotten'), 'skill:Stealth', /Misbegotten/), -2);
    for (const [n, re] of [['Fencer', /\+1 attack when making an attack of opportunity/], ['Undead Slayer', /damage vs undead/], ['Honest', /\+2 .*Diplomacy.* vs those already friendly/], ['Loner', /-1 AC when adjacent/], ['Canter', /Sense Motive.* intercept/]]) eq(n + ' is listed', re.test(some(trait(n)).replace(/−/g, '-')), true);
    const race = (std, alt, picks, cls = 'Fighter', L = 8) => { mk(cls, L); Object.assign(C.race, { mode: 'standard', std, stdChoice: 'Str', picks: picks ? { [alt]: picks } : {}, alts: alt ? [{ n: alt, effect: altEffect(altRec(std, alt)) }] : [] }); return R9 = calc(); };
    const mods = () => Object.entries(raceMods()).filter(([, v]) => v).map(([a, v]) => a + v).join();
    race('Kitsune', 'Keen Kitsune'); eq('Keen Kitsune: its own ability modifiers', mods(), 'Str-2,Dex2,Int2');
    race('Human', 'Dual Talent', { 0: 'Dex', 1: 'Con' }); eq('Dual Talent: two abilities', mods(), 'Dex2,Con2');
    race('Human', 'Dual Talent', { 0: 'Dex' }); C.race.alts[0].effect = 'Dex racial +2; Con racial +2'; eq('Dual Talent typed by hand is not counted twice', mods(), '');
    race('Half-Orc', 'Orc Atavism', { 0: 'Cha' }); eq('Orc Atavism', mods(), 'Str2,Cha-2');
    for (const [r, a, want] of [['Half-Orc', 'Acute Darkvision', 'Darkvision 90 ft.'], ['Elf', 'Darkvision', 'Darkvision'], ['Dwarf', null, 'Darkvision'], ['Drow', null, 'Darkvision 120 ft.'], ['Tengu', null, 'Low-Light Vision'], ['Human', 'Skilled', ''], ['Wyrwood', 'Experimental Body', ''], ['Catfolk', 'Scent', 'Scent']]) { if (a === 'Skilled') race(r); else race(r, a); eq(`${r}${a ? ', ' + a : ''}: senses`, sheetSenses(calc().E).join(', '), want); }
    for (const [r, a, n] of [['Half-Orc', 'Skilled', 8], ['Kitsune', 'Skilled', 8], ['Half-Elf', 'Round Ears', 8], ['Half-Orc', 'War-Leader', 0]]) eq(`${r}, ${a}: skill ranks`, race(r, a).ranksAvail.race, n);
    eq('Aquatic Ancestry: half the level on Swim', typed(race('Human', 'Aquatic Ancestry'), 'skill:Swim', /Aquatic/), 4);
    eq('Comprehensive Education: only the class\'s own Knowledge skills', [typed(race('Human', 'Comprehensive Education'), 'skill:Knowledge (dungeoneering)', /Compre/), typed(R9, 'skill:Knowledge (arcana)', /Compre/), isClassSkill('Knowledge (arcana)')], [1, 0, true]);
    { const R = race('Elf', 'Elemental Resistance', { 0: 'Cold' }); eq('Elemental Resistance: the chosen energy', R.E.filter(e => e.t === 'resist:cold').map(e => e.set).join(), '5'); }
    eq('Fey Resilience grows', race('Gathlain', 'Fey Resilience', null, 'Fighter', 10).E.filter(e => e.t === 'dr').map(e => e.set + ' ' + e.vs).join(), '3 cold iron');
    race('Human', 'Shadowhunter'); eq('Human Shadowhunter: Iron Will', featSlots().some(s => s.fixed === 'Iron Will'), true);
    { trait('Artisan'); const o = skillPickOptions(traitRec(C.traits[0]).pick); eq('a Craft pick offers the usual kinds', [o.includes('Craft (traps)'), o.includes('Craft'), o.includes('Perform (sing)')], [true, false, false]); C.traits[0].skill = 'Craft (traps)'; eq('and the picked one is a skill of the character', allSkillNames().includes('Craft (traps)'), true); }
    // saves from before v0.43: an untouched effect follows the new reading, a player's own stays
    { const c = blankFor('Fighter'); c.rev = 42; const T = n => TRAIT.get(lc(n)); c.traits = [{ n: 'Fencer', effect: traitFx(T('Fencer'), '', true) }, { n: 'Canter', effect: 'skill:Bluff +9' }, { n: T("Soul-Searcher's Strength").n, effect: '' }];
    Object.assign(c.race, { mode: 'standard', std: 'Half-Orc', alts: [{ n: 'War-Leader', effect: altEffect(altRec('Half-Orc', 'War-Leader'), true) }] });
    const o = fromSaved(JSON.parse(JSON.stringify(c))); eq('old save: traits follow, own text stays, a choice is asked', [/opportunity/.test(o.traits[0].effect), o.traits[1].effect, o.traits[2].opt, o.race.alts[0].effect], [true, 'skill:Bluff +9', '', 'skill:Diplomacy +2; skill:Profession (soldier) +2']); } }
    return { n, fails };
  });
  for (const f of out.fails) console.log('FAIL', f); for (const e of errors) console.log('PAGE ERROR', e);
  console.log(`${out.n} checks; ${out.fails.length} failures`); await browser.close(); process.exit(out.fails.length || errors.length ? 1 : 0);
})();
