// Per-day resources (src/82-resources.js): every class, archetypes, choices, feats and favored class bonuses, with numbers
// worked out by hand from the rules; and that the sheet, Play and the one-page summary all show them.
// Usage: node tests/resources.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0;
    const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    // modifiers: Str 2, Dex 3, Con 1, Int 2, Wis 4, Cha 5
    const SCORES = { Str: 14, Dex: 16, Con: 12, Int: 14, Wis: 18, Cha: 20 };
    const make = (cls, lvl, more, race) => { C = blankFor(cls); C.level = lvl; Object.assign(C.pointBuy, SCORES); C.increases = {}; C.race.mode = 'standard'; C.race.std = race || 'Halfling'; C.race.stdChoice = ''; C.gambit = false;
      Object.assign(C.pointBuy, Object.fromEntries(ABIL.map(a => [a, SCORES[a] - raceMods()[a]]))); ensureLevels(); if (more) more(C); R = calc(); return resourcesOf(R); };
    const list = rows => rows.map(r => `${r.n} ${resourceCount(r)}`).join(', '), of = (rows, name) => { const r = rows.filter(r => r.n.toLowerCase() === name.toLowerCase()); return r.length === 1 ? r[0].v : `${r.length} rows (${list(rows)})`; };
    const arch = (...a) => c => { c.archetypes = a; }, feats = (...f) => c => { c.bonusFeats = f.map(x => ({ n: x, lvl: 1 })); };
    const pick = (cls, id, ...v) => c => { const sl = choiceSlots(cls, c.level).filter(s => s.sp.id === id); v.forEach((x, i) => set(sl[i].path, x)); };
    const all = (...f) => c => f.forEach(x => x(c));
    // ----- every class at 10th level -----
    for (const [cls, exp] of Object.entries({
      Alchemist: 'Bomb 12, Mutagen 1 dose', Antipaladin: 'Smite good 4, Touch of corruption 10, Fiendish boon 2', Arcanist: 'Arcane reservoir 13 points, Consume spells 5', Barbarian: 'Rage 23 rounds', 'Barbarian (Unchained)': 'Rage 23 rounds',
      Bard: 'Bardic performance 27 rounds, Lore master 1', Bloodrager: 'Bloodrage 23 rounds', Brawler: 'Martial flexibility 8, Knockout 2', Cavalier: 'Challenge 4, Tactician 3', Cleric: 'Channel energy 8', Druid: 'Wild shape 4', Fighter: '',
      Gunslinger: 'Grit 4 points', Hunter: 'Animal focus 10 minutes, Change teamwork feat 4', Inquisitor: 'Judgment 4, Change teamwork feat 4, Bane 10 rounds, Discern lies 10 rounds', Investigator: 'Inspiration 7 points', Kineticist: 'Burn 4 points, Internal buffer 1 point',
      Magus: 'Arcane pool 7 points', Medium: 'Propitiation 1', Mesmerist: 'Mesmerist trick 10, Touch treatment 8', Monk: 'Stunning fist 10, Ki pool 9 points', 'Monk (Unchained)': 'Stunning fist 10, Ki pool 9 points', Ninja: 'Ki pool 10 points', Occultist: 'Mental focus 12 points', Oracle: '',
      Paladin: 'Smite evil 4, Lay on hands 10, Divine bond 2', Psychic: 'Phrenic pool 9 points, Detect thoughts 1, Telepathic bond 1', Ranger: '', Rogue: '', 'Rogue (Unchained)': '', Samurai: 'Challenge 4, Resolve 5', Shaman: '', Shifter: 'Minor form 13 minutes, Wild shape 14 hours',
      Skald: 'Raging song 26 rounds, Spell kenning 1, Lore master 1', Slayer: '', Sorcerer: '', Spiritualist: 'Shared consciousness 1, Bonded senses 10 rounds, Bonded manifestation 13 rounds, Phantom recall 2, Calm spirit 1, See invisibility 1',
      Summoner: 'Summon monster 8, Bond senses 10 rounds, Maker’s call 2', 'Summoner (Unchained)': "Summon monster 8, Bond senses 10 rounds, Maker's call 2", Swashbuckler: 'Panache 5 points, Charmed life 5', Vigilante: '', Warpriest: 'Fervor 9, Blessings 8, Sacred weapon 10 rounds, Sacred armor 10 minutes', Witch: '', Wizard: '' }))
      want(cls, list(make(cls, 10)), exp);
    want('a pool arrives with its level', [make('Paladin', 1), make('Monk', 3), make('Ninja', 1), make('Kineticist', 5)].map(list).join(' / '), 'Smite evil 1 / Stunning fist 3 /  / Burn 4 points');
    want('level 20', [of(make('Paladin', 20), 'Smite evil'), of(make('Barbarian', 20), 'Rage'), of(make('Cavalier', 20), 'Tactician'), of(make('Warpriest', 20), 'Blessings')].join(), '7,43,5,13');
    want('monk with other levels', of(make('Monk', 12, c => { c.classLevels = [...Array(4).fill('Monk'), ...Array(16).fill('Fighter')]; }), 'Stunning fist'), 6);
    // ----- archetypes -----
    for (const [cls, a, l, row, exp] of [['Paladin', 'Hospitaler', 13, 'Smite evil', 3], ['Paladin', 'Hospitaler', 13, 'Channel positive energy', 8], ['Paladin', 'Warrior of the Holy Light', 8, 'Lay on hands', 11], ['Antipaladin', 'Dread Vanguard', 8, 'Touch of corruption', 11], ['Barbarian', 'Hateful Rager', 10, 'Rage', 14],
      ['Paladin', 'Silver Champion', 13, 'Smite evil', 3], ['Magus', 'Bladebound', 9, 'Arcane pool', 5], ['Occultist', 'Extemporaneous Channeler', 10, 'Mental focus', 14], ['Monk', 'Water Dancer', 10, 'Ki pool', 10], ['Swashbuckler', 'Inspired Blade', 5, 'Inspired Panache', 7], ['Swashbuckler', 'Hidden Name 94 Swashbuckler', 14, 'Charmed life', 2], ['Gunslinger', 'Mysterious Stranger', 5, 'Grit', 5], ['Monk', 'Scaled Fist', 10, 'Ki pool', 10], ['Monk', 'Zen Archer', 10, 'Perfect Strike', 10], ['Magus', 'Eldritch Scion', 10, 'Eldritch Pool', 10],
      ['Magus', 'Mindblade', 10, 'Psychic Pool', 7], ['Brawler', 'Bouncer', 10, 'Lesser Flexibility', 7], ['Cleric', 'Blossoming Light', 10, 'Luminous Font', 15], ['Fighter', 'Martial Master', 10, 'Martial Flexibility', 8], ['Alchemist', 'First World Innovator', 10, 'Limited Bombs', 7], ['Shifter', 'Dragonblood Shifter', 9, 'Wyrmshifter', 13]])
      want(a, of(make(cls, l, arch(a)), row), exp);
    want('one row for a restated pool', [['Swashbuckler', 'Inspired Blade'], ['Brawler', 'Bouncer'], ['Cleric', 'Blossoming Light'], ['Alchemist', 'First World Innovator']].map(([c, a]) => make(c, 10, arch(a)).filter(r => /^(panache|martial flexibility|channel energy|bomb)$/i.test(r.n)).length).join(''), '0000');
    want('a replaced pool is gone', [['Alchemist', 'Vivisectionist', /bomb/i], ['Paladin', 'Holy Gun', /smite evil/i], ['Bard', 'Archaeologist', /performance/i], ['Monk', 'Zen Archer', /stunning/i]].map(([c, a, re]) => make(c, 10, arch(a)).filter(r => re.test(r.n)).length).join(''), '0000');
    // ----- choices: schools, bloodlines, domains, orders, spirits -----
    want('school', list(make('Wizard', 10, c => { c.school = 'Conjuration School'; c.arcaneBond = 'Bonded object: ring'; })), 'Acid Dart 5, Dimensional Steps 300 feet, Bonded object 1');
    want('a familiar is no bonded object', list(make('Wizard', 10, c => { c.arcaneBond = 'Familiar: Cat'; })), '');
    want('domains, a subdomain keeps its parent power', list(make('Cleric', 9, c => { c.domains = ['Ash Subdomain', 'Travel']; })), 'Channel energy 8, Fire Bolt 7, Wall of Ashes 9 minutes, Agile Feet 7, Dimensional Hop 90 feet');
    const keptPowers = n => optionPowers(domainRec(n), parentRec('domain', domainRec(n)), null).sort((a, b) => a.lvl - b.lvl);
    want('subdomain powers', keptPowers('Tactics Subdomain').map(p => p.n).join(), 'Seize the Initiative,Weapon Master'); want('misspelled in the book', keptPowers('Venom Subdomain').map(p => p.n).join(), 'Venomous Saliva,Serpent Companion');
    want('bloodline', list(make('Sorcerer', 9, c => { c.bloodline = 'Celestial Bloodline'; })), 'Heavenly Fire 8, Wings of Heaven 9 minutes'); { const s = make('Sorcerer', 9, c => { c.bloodline = 'Fey Bloodline'; c.wildblooded = 'Sylvan'; }); want('a wildblooded bloodline replaces its power', s.filter(r => /laughing/i.test(r.n)).length, 0); }
    want('spirit', of(make('Shaman', 10, pick('Shaman', 'spirit', 'Battle Spirit')), "Enemies' Bane") > 0, true); want('inquisition', of(make('Inquisitor', 8, pick('Inquisitor', 'domain', 'Banishment Inquisition')), 'Righteous Awe'), 7);
    want('phrenic pool from Charisma', of(make('Psychic', 10, pick('Psychic', 'disc', 'Abomination')), 'Phrenic pool'), 10);
    // ----- feats, race, traits -----
    for (const [cls, f, row, more] of [['Barbarian', 'Extra Rage', 'Rage', 6], ['Bloodrager', 'Extra Rage', 'Bloodrage', 6], ['Bard', 'Extra Performance', 'Bardic performance', 6], ['Skald', 'Extra Performance', 'Raging song', 6], ['Paladin', 'Extra Lay On Hands', 'Lay on hands', 2], ['Monk', 'Extra Ki', 'Ki pool', 2], ['Cleric', 'Extra Channel', 'Channel energy', 2],
      ['Alchemist', 'Extra Bombs', 'Bomb', 2], ['Gunslinger', 'Extra Grit', 'Grit', 2], ['Swashbuckler', 'Extra Panache', 'Panache', 2], ['Magus', 'Extra Arcane Pool', 'Arcane pool', 2], ['Arcanist', 'Extra Reservoir', 'Arcane reservoir', 3], ['Investigator', 'Extra Inspiration', 'Inspiration', 3], ['Occultist', 'Extra Mental Focus', 'Mental focus', 2],
      ['Mesmerist', 'Extra Mesmerist Tricks', 'Mesmerist trick', 2], ['Brawler', 'Extra Martial Flexibility', 'Martial flexibility', 3], ['Inquisitor', 'Extra Bane', 'Bane', 3], ['Summoner', 'Extra Summons', 'Summon monster', 1], ['Cavalier', 'Practiced Tactician', 'Tactician', 1]])
      want(f + ' for a ' + cls, of(make(cls, 10, feats(f)), row) - of(make(cls, 10), row), more);
    want('Extra Rage twice', of(make('Barbarian', 10, feats('Extra Rage', 'Extra Rage')), 'Rage'), 35); want('Stunning Fist for a fighter', of(make('Fighter', 9, feats('Stunning Fist')), 'Stunning Fist'), 2); want('Improved Iron Will', of(make('Fighter', 9, feats('Improved Iron Will')), 'Improved Iron Will'), 1);
    want('racial spell-like ability', of(make('Fighter', 5, null, 'Gnome'), 'Gnome Magic'), 1);
    // ----- favored class bonuses, taken at every level -----
    const fcb = (cls, race, re) => make(cls, 10, c => { const o = fcbOptionsOf(RACE.get(lc(race)), cls).find(x => re.test(x.text)); for (let l = 1; l <= 10; l++) c.fcb[l] = o ? o.key : 'hp'; }, race);
    for (const [cls, race, re, row, more] of [['Barbarian', 'Human', /./, 'Rage', 0], ['Barbarian', 'Orc', /rage rounds/, 'Rage', 10], ['Skald', 'Half-Orc', /raging song/, 'Raging song', 10], ['Investigator', 'Elf', /inspiration pool/, 'Inspiration', 3], ['Swashbuckler', 'Human', /panache pool/, 'Panache', 2], ['Magus', 'Elf', /./, 'Arcane pool', 0], ['Monk', 'Tengu', /ki pool/, 'Ki pool', 2]])
      want(`${race} ${cls} favored class bonus`, of(fcb(cls, race, re), row) - of(make(cls, 10, null, race), row), more);
    // ----- magic items with uses per day (82-item-uses.js) -----
    const items = (names, more) => make('Fighter', 10, c => { c.gear = names.map(n => ({ item: n, market: 1000, how: 'bought', effects: '' })); if (more) more(c); }).filter(r => r.item).map(r => `${r.n} ${r.v} ${r.unit}`).join(' / ');
    for (const [n, exp] of [['Boots of Speed', '10 rounds'], ['Cape of the Mountebank', '1 times'], ['Boots of Teleportation', '3 times'], ['Celestial Armor', '1 times'], ['+2 Celestial Armor', '1 times'], ['Pearl of Power (1st)', '1 times'], ['Rod of Metamagic, Extend (lesser)', '3 times'], ['lesser rod of extend metamagic', '3 times'], ['+1 calming breastplate', '10 rounds'], ['Plumed Mantle', '30 minutes'], ['Gem of Seeing', '30 minutes'], ["Quick Runner's Shirt", '1 times']]) want(n, items([n]), `${n} ${exp}`);
    want('nothing for charges, things used up and things always on', items(['Wand of Cure Light Wounds (50 charges)', 'Scroll of Haste', 'Potion of Fly', 'Staff of Fire', 'Cloak of Resistance +2', 'Ring of Invisibility', 'Ring of Sustenance', 'Trail rations', 'Backpack', 'Longsword']), '');
    want('an item with three powers', items(['Lava Rod']).split(' / ').map(x => x.replace(/^Lava Rod: .* (\d+ \w+)$/, '$1')).join(), '10 rounds,3 times,1 times');
    want('two pearls', items(['Pearl of Power (1st)', 'Pearl of Power (1st)']), 'Pearl of Power (1st) 2 times'); want("the companion's gear is not the character's", items(['Boots of Speed'], c => { c.gear[0].forComp = true; }), '');
    { items(['Boots of Speed', 'Lava Rod', 'Wand of Cure Light Wounds (50 charges)']); C.used['it:boots of speed'] = 4; const X = r20Expect(), like = X.rows.filter(r => r.sec === 'spell-like' && r.f.timesperday[0] === 'per-day'), boots = like.find(r => /^Boots of Speed/.test(r.n));
      want('Roll20: under Spell-Like with the used ones', [like.length >= 4, boots && boots.f.perday.join('/'), like.some(r => /wand/i.test(r.n)), X.rows.some(r => r.sec === 'abilities' && /Boots of Speed/.test(r.n))].join(), 'true,4/10,false,false');
      const sheet = Object.assign(Object.fromEntries(r20Attribs(r20OfficialAttrs(R)).map(a => [a.name, [a.current, a.max]]))), k = Object.keys(sheet).find(k => /spell-like_.*_spellname$/.test(k) && /^Boots of Speed/.test(sheet[k][0])); sheet[k.replace('spellname', 'perday')][0] = '7';
      const was = C, rep = r20Port(sheet, null); want('read back from Roll20', [C.used['it:boots of speed'], rep.extras.filter(x => x.sec === 'spell-like').length].join(), '7,0'); C = was; }
    // ----- keys are unique, nothing is empty, for every class and archetype at three levels -----
    const bad = []; for (const a of [null, ...D.archetypes]) { const cls = a ? CLASSES.find(c => archKey(c) === a.cls) : null; for (const c of a ? [cls] : CLASSES) for (const l of [3, 12, 20]) { if (!c) continue; try { const rows = make(c, l, a ? arch(a.n) : null); if (new Set(rows.map(r => r.key)).size !== rows.length || rows.some(r => !r.n || !(r.v > 0) || !r.unit)) bad.push(`${c} ${a && a.n} ${l}`); } catch (e) { bad.push(`${c} ${a && a.n} ${l}: ${e}`); } } }
    want('every class and archetype', bad.join('; '), '');
    // ----- the three places that show them -----
    make('Paladin', 10, c => { c.used = { 'ft:Paladin|smite evil': 1 }; }); const div = document.createElement('div');
    div.innerHTML = sheetPage3(R); want('sheet boxes', [div.querySelectorAll('[data-box="ft:Paladin|lay on hand"]').length, div.querySelectorAll('[data-box="ft:Paladin|smite evil"].used').length].join(), '10,1');
    div.innerHTML = VIEWS.play(R); want('play boxes', div.querySelectorAll('[data-box="ft:Paladin|smite evil"]').length, 4);
    make('Bard', 20); div.innerHTML = onePageHtml(R); want('one-page boxes', div.querySelectorAll('.op-tr .obox').length, 47 + 3);
    return { n, fails };
  });
  out.fails.forEach(f => console.log('FAIL ' + f)); errors.forEach(e => console.log('FAIL page error ' + e));
  console.log(`${out.n - out.fails.length} of ${out.n} checks pass`);
  await browser.close(); process.exit(out.fails.length || errors.length ? 1 : 0);
})();
