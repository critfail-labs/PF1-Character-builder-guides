// Languages (19-languages.js, 73-languages-view.js): how many a character gets and from where. Part 1: every race against a table
// written by hand from the books. Part 2: thousands of made-up characters, the count checked against a sum worked out here, the
// picks against a second way of placing them. Part 3: single rules. Part 4: the page itself, the sheet and the exports.
// Usage: node tests/languages.js <page> [characters, 3000] [picture.png]
const path = require('path'); const { chromium } = require('/opt/node22/lib/node_modules/playwright');
// race: languages known from the start + those to choose at the start (a human's own ethnic language is a "may", not counted)
const START = { Aasimar: '2', Adaro: '2', Android: '1', Aphorite: '1+1', 'Aquatic Elf': '2', Astomoi: '1', 'Being of Ib': '1', Catfolk: '2', Cecaelia: '2', Changeling: '1', 'Deep One Hybrid': '2', Dhampir: '1', Drow: '2', 'Drow Noble': '2', Duergar: '3', Duskwalker: '1+1', Dwarf: '2', Elf: '2',
  Fetchling: '1', Ganzi: '1+1', Gathlain: '2', Ghoran: '2', Gillman: '2', Gnome: '3', Goblin: '1', 'Green Martian': '1', Grindylow: '1', Grippli: '2', 'Half-Elf': '2', 'Half-Orc': '2', Halfling: '2', Hobgoblin: '2', Human: '1', Ifrit: '2', Kasatha: '2', Kitsune: '2', Kobold: '1', Kuru: '1',
  Lashunta: '2', Locathah: '2', Merfolk: '2', 'Monkey Goblin': '1', Munavri: '1', Nagaji: '2', Naiad: '2', 'Orang-Pendak': '1', Orc: '2', Oread: '2', 'Primitive Human': '1', Ratfolk: '1', 'Reborn Samsaran': '2', Reptoid: '2', Rougarou: '2', Sahuagin: '2', Samsaran: '2', Shabti: '1', Skinwalker: '1',
  Strix: '1', Suli: '1+1', Svirfneblin: '2', Sylph: '2', Syrinx: '1', Tengu: '2', Tiefling: '1+1', Triaxian: '1', Triton: '2', Trox: '1', Undine: '2', Vanara: '2', 'Vine Leshy': '2', Vishkanya: '2', Wayang: '2', Wyrwood: '1', Wyvaran: '2', Yaddithian: '1' };
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1300, height: 1000 } }), errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const fails = []; let n = 0; const want = (l, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${l}: got ${got}, want ${exp}`); };
  await page.evaluate(() => { window.make = (cls, lv, race, o = {}) => { C = blankFor(cls); C.level = lv; ensureLevels(); C.classLevels = Array(20).fill(cls); Object.assign(C.race, { mode: 'standard', std: race, alts: (o.alts || []).map(n => ({ n })), points: null }); C.increases = {};
    C.pointBuy.Int = 10; const add = raceMods().Int; C.pointBuy.Int = 10 + 2 * (o.int || 0) - add; C.skills = o.ling ? { Linguistics: o.ling } : {}; C.archetypes = o.arch || []; C.traits = (o.traits || []).map(n => ({ n, effect: '' })); C.bonusFeats = (o.feats || []).map(n => ({ n, lvl: 1 })); C.gear = o.gear || []; C.languages = o.picks || []; if (o.choices) C.choices = o.choices; if (o.talents) C.talents = o.talents; R = calc(); return languagesNow(); };
    window.brief = L => `${L.total}/${L.open}/${L.extra.join('+')}`; });
  // 1. every race
  const races = await page.evaluate(() => [...RACE.values()].map(r => { const L = make('Fighter', 1, r.n); return [r.n, L.auto.length, L.slots.filter(s => !s.opt).length, L.race.guess]; }));
  for (const [r, a, s] of races) if (START[r]) want('race ' + r, a + (s ? '+' + s : ''), START[r]); for (const r of Object.keys(START)) want('race is there: ' + r, races.some(x => x[0] === r), true);
  want('races whose text names no language', races.filter(x => (!START[x[0]] || x[3]) && x[0] !== 'Greater Shade').map(x => x[0]), 'Caligni');
  // 2. made-up characters
  const count = +process.argv[3] || 3000, sim = await page.evaluate(([START, count]) => {
    let seed = 7; const rnd = k => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 2147483648 * k); }, any = l => l[rnd(l.length)], bad = [], seen = { races: new Set(), classes: new Set(), most: 0, extra: 0, items: 0, full: 0 };
    const EXTRA = { Cosmopolitan: 2, Etymologist: 1, Cultivated: 1, 'Hidden Sultanate Trader': 2, 'Dungeon Dweller': 1 }, OWN = { Druid: 'Druidic', Shifter: 'Druidic' }, LISTS = { Cleric: ['Abyssal', 'Celestial', 'Infernal'], Warpriest: ['Abyssal', 'Celestial', 'Infernal'], Druid: ['Sylvan'], Shifter: ['Sylvan', 'Aklo'], Wizard: ['Draconic'] };
    const DOUBLE = { Tengu: 1 }, ALTS = { Human: ['Wayfarer', 'per2'], Gnome: ['Gift of Tongues', 'per2'], Dwarf: ['Xenophobic', 'xeno'], Halfling: ['Polyglot', 'plus1'], Oread: ['Isolated', 'minus1'], Tiefling: ['Pass for Human', 'minus1'], Orc: ['Feral', 'minus2'] };
    const classes = CLASSES.filter(c => D.classes[c]), names = Object.keys(START);
    // a second way of placing the picks: the most that fit, by trying augmenting paths from the picks' side
    const most = (picks, slots) => { const at = Array(slots.length).fill(-1); const go = (i, done) => slots.some((s, j) => { if (done.has(j) || !langFits(s, picks[i])) return false; done.add(j); if (at[j] < 0 || go(at[j], done)) { at[j] = i; return true; } return false; }); return picks.filter((p, i) => go(i, new Set())).length; };
    for (let i = 0; i < count; i++) {
      const race = any(names), cls = any(classes), lv = 1 + rnd(20), int = rnd(8) - 2, ling = rnd(2) ? rnd(lv + 1) : 0, alt = ALTS[race] && rnd(2) ? ALTS[race] : null, feats = rnd(3) ? [] : ['Cosmopolitan'], traits = ['Etymologist', 'Cultivated', 'Hidden Sultanate Trader', 'Dungeon Dweller'].filter(() => !rnd(5)).slice(0, 2), item = rnd(4) ? 0 : 2 * (1 + rnd(3));
      const pool = [...LANGUAGES.keys(), 'Some Far Tongue'], picks = Array.from({ length: rnd(16) }, () => any(pool));
      const L = make(cls, lv, race, { int, ling, alts: alt ? [alt[0]] : [], feats, traits, gear: item ? [{ item: 'Headband', effects: `Int enhancement +${item}`, market: 0, how: 'bought', note: '' }] : [], picks });
      const [a, b = 0] = START[race].split('+').map(Number); let sum = a + b; const k = alt && alt[1];
      if (k === 'plus1') sum += 1; if (k === 'minus1') sum -= 1; if (k === 'minus2') sum -= 2; if (k === 'xeno') sum = 1;
      if (OWN[cls]) sum++; const B = L.race.bonus, list = new Set([...(B.from || []), ...(LISTS[cls] || [])].filter(x => !L.auto.some(a => a.n === x)).map(langKey)), room = B.any || B.human ? 99 : list.size; if (!B.any && !B.human && int + item / 2 > room) seen.full++;
      sum += (k === 'xeno' ? 0 : Math.min(room, Math.max(0, int + item / 2))) + (k === 'xeno' ? Math.floor(ling / 2) : ling * (k === 'per2' || DOUBLE[race] ? 2 : 1)); for (const x of [...feats, ...traits]) sum += EXTRA[x];
      sum += L.slots.filter(s => s.opt && s.n).length; const who = `${race}${alt ? ' (' + alt[0] + ')' : ''} ${cls} ${lv}, Int ${int}, item +${item}, ranks ${ling}, ${[...feats, ...traits]}`;
      if (L.total !== sum && !(L.total < sum && L.slots.some(s => /no more languages/.test(s.note || '')) && L.slots.some(s => s.n && s.from && !s.free))) bad.push(`${who}: ${L.total}, by hand ${sum}`);
      const loose = languagePicks().filter(p => !L.auto.some(x => langKey(x.n) === langKey(p))), placed = L.slots.filter(s => s.n); // every pick once, where it may stand, and as many as can be
      if (placed.some(s => !langFits(s, s.n)) || new Set(placed.map(s => s.n)).size !== placed.length || placed.length + L.extra.length !== loose.length || placed.length !== most(loose, L.slots)) bad.push(who + ': picks placed wrongly: ' + picks);
      const over = L.extra.length; C.languages = languagePicks().filter(p => !L.extra.includes(p)); fillLanguages(); const F = languagesNow(); if ((F.open && !B.human) || F.extra.length || F.known.length !== F.total - F.open) bad.push(`${who}: "Choose the rest" leaves ${brief(F)}, knows ${F.known.length}`);
      seen.races.add(race); seen.classes.add(cls); seen.most = Math.max(seen.most, L.total); seen.extra += !!over; seen.items += !!item;
    }
    return { bad, races: seen.races.size, classes: seen.classes.size, most: seen.most, over: seen.extra, items: seen.items, full: seen.full };
  }, [START, count]);
  n += count * 3; for (const b of sim.bad.slice(0, 12)) fails.push('made-up character: ' + b); if (sim.bad.length > 12) fails.push(`... and ${sim.bad.length - 12} more`);
  console.log(`${count} made-up characters: ${sim.races} races, ${sim.classes} classes, up to ${sim.most} languages, ${sim.over} with picks too many, ${sim.items} with an Intelligence item, ${sim.full} smarter than their race's list is long: ${sim.bad.length} wrong`);
  // 3. single rules: [what, class, level, race, options, total/open/picks without a place]
  for (const [l, cls, lv, race, o, exp] of [
    ['sign language with an Int bonus', 'Fighter', 1, 'Elf', { int: 1, picks: ['Sign Language'] }, '3/0/'], ['sign language without a place', 'Fighter', 1, 'Elf', { picks: ['Sign Language'] }, '2/0/Sign Language'], ['sign language by a rank', 'Fighter', 1, 'Elf', { ling: 1, picks: ['Sign Language'] }, '3/0/'],
    ['off the elf list by Int', 'Fighter', 1, 'Elf', { int: 1, picks: ['Infernal'] }, '3/1/Infernal'], ['any language by a rank', 'Fighter', 1, 'Elf', { ling: 1, picks: ['Infernal'] }, '3/0/'], ['the rank goes to the one that needs it', 'Fighter', 1, 'Elf', { int: 1, ling: 1, picks: ['Orc', 'Infernal'] }, '4/0/'],
    ['cleric adds Infernal to the list', 'Cleric', 1, 'Elf', { int: 1, picks: ['Infernal'] }, '3/0/'], ['Druidic is no pick for a fighter', 'Fighter', 1, 'Human', { int: 1, picks: ['Druidic'] }, '2/1/Druidic'], ['Druidic is free for a druid', 'Druid', 1, 'Human', { picks: ['Druidic'] }, '2/0/'],
    ['druid: Sylvan on the list', 'Druid', 1, 'Dwarf', { int: 1, picks: ['Sylvan'] }, '4/0/'], ['kraken caller: Aquan instead of Sylvan', 'Druid', 1, 'Dwarf', { int: 1, arch: ['Kraken Caller'], picks: ['Sylvan'] }, '4/1/Sylvan'], ['feral child: no Druidic', 'Druid', 1, 'Human', { arch: ['Feral Child'] }, '1/0/'],
    ['human with an ethnic language', 'Fighter', 1, 'Human', { picks: ['Some Far Tongue'] }, '2/0/'], ['negative Int takes none away', 'Fighter', 1, 'Gnome', { int: -2 }, '3/0/'], ['tribalistic', 'Fighter', 1, 'Human', { alts: ['Tribalistic'], int: 1, picks: ['Some Far Tongue', 'Giant'] }, '2/0/'],
    ['multilingual kitsune', 'Fighter', 1, 'Kitsune', { alts: ['Multilingual'] }, '2/0/'], ['half-elf with drow heritage', 'Fighter', 1, 'Half-Elf', { alts: ['Drow Heritage'], int: 1, picks: ['Celestial'] }, '3/1/Celestial'], ['oracle of tongues', 'Oracle', 5, 'Human', { choices: { Oracle: { curse: { 1: 'Tongues' } } } }, '3/2/'],
    ['rogue: guileful polyglot', 'Rogue', 2, 'Human', { talents: { 2: 'Guileful Polyglot (Ex)' } }, '3/2/'], ['... with a rank', 'Rogue', 2, 'Human', { ling: 1, talents: { 2: 'Guileful Polyglot (Ex)' } }, '6/5/'], ['kobold with more Int than list', 'Fighter', 1, 'Kobold', { int: 6 }, '5/4/'], ['ranks beyond the level do not count', 'Fighter', 1, 'Elf', { ling: 5 }, '3/1/'], ['noble scion of magic', 'Fighter', 1, 'Human', { feats: ['Noble Scion (Scion of Magic)'] }, '2/1/'],
    ['a trait names the language', 'Fighter', 1, 'Human', { traits: ['Outer Dragon Blood'] }, '2/0/'], ['known twice counts once', 'Fighter', 1, 'Wyvaran', { traits: ['Outer Dragon Blood'] }, '2/0/']]) {
    const got = await page.evaluate(([cls, lv, race, o]) => brief(make(cls, lv, race, o)), [cls, lv, race, o]); want(l, got, exp); }
  want('levels raise Int', await page.evaluate(() => { make('Wizard', 8, 'Human', { int: 0 }); C.pointBuy.Int = 13; C.increases = { 4: 'Int' }; R = calc(); return languagesNow().total; }), 3);
  want('custom race', await page.evaluate(() => { C = blankFor('Fighter'); C.level = 1; ensureLevels(); R = calc(); return brief(languagesNow()); }), '1/0/');
  want('race points: linguist elf picks any', await page.evaluate(() => { make('Fighter', 1, 'Elf', { int: 1, picks: ['Infernal'] }); C.race.points = newRacePoints(25); C.race.points.lang = 'Linguist'; R = calc(); return brief(languagesNow()); }), '3/0/');
  want('odd saves do no harm', await page.evaluate(() => { make('Fighter', 1, 'Human'); return ['Elven', null, { a: 1 }].map(x => { C.languages = x; return languagesNow().total; }).join(); }), '1,1,1');
  // 4. on the page
  await page.evaluate(() => { make('Fighter', 5, 'Elf', { int: 2, ling: 1 }); C.name = 'Tester'; tab = 'skills'; render(); }); const card = () => page.$eval('#langCard', e => e.innerText);
  want('the card says how many', /Languages: 2 \/ 5/.test(await card()) && /gets 5 languages; 3 still to choose/.test(await card()), true);
  await page.fill('#pk-lang', 'sign'); await page.press('#pk-lang', 'Enter'); want('typed and Enter', await page.evaluate(() => C.languages.join()), 'Sign Language'); want('... the cursor stays', await page.evaluate(() => document.activeElement.id), 'pk-lang'); want('... and asks for the GM', /ASK YOUR GM/.test(await card()), true);
  await page.fill('#pk-lang', 'My Own Tongue'); await page.click('[data-pick-add="lang"]'); want('a name of my own', await page.evaluate(() => C.languages.join()), 'Sign Language,My Own Tongue'); if (process.argv[4]) { const el = await page.$('#langCard'); await el.screenshot({ path: process.argv[4] }); }
  await page.click('[data-act="langFill"]'); want('the rest chosen', await page.evaluate(() => brief(languagesNow())), '5/0/'); await page.click('[data-act="langDrop"][data-n="My Own Tongue"]'); want('taken away', await page.evaluate(() => C.languages.includes('My Own Tongue')), false);
  want('reminder on the step', await page.evaluate(() => STEP_TODO.skills(R).map(t => t.t).join('|').includes('Choose 1 language')), true); want('on the sheet', await page.evaluate(() => /Languages:<\/b> Common, Elven, Sign Language/.test(sheetPage2(R))), true); want('one page', await page.evaluate(() => /Common, Elven, Sign Language/.test(onePageHtml(R))), true);
  want('Roll20 official', await page.evaluate(() => r20OfficialAttrs(R).languages), await page.evaluate(() => languagesKnown().join(', ')));
  want('Foundry keys', await page.evaluate(() => ['Common', 'Dark Folk', 'D’ziriak', 'Mi-Go', 'Sign Language'].map(fvLanguage).join()), 'common,dark,dziriak,migo,Sign Language');
  want('back from a sheet', await page.evaluate(() => { takeLanguages('Common, Elven; Orc, Sign Language'); return C.languages.join(); }), 'Orc,Sign Language'); want('saved and opened', await page.evaluate(() => fromSaved(JSON.parse(JSON.stringify(C))).languages.join()), 'Orc,Sign Language');
  want('clear this tab', await page.evaluate(() => { clearTab('skills'); return C.languages.length; }), 0);
  want('Quick build picks them', await page.evaluate(() => { Object.assign(QB, { cls: 'Wizard', path: '', level: 7, race: 'Human', align: '', skills: true, kit: true, picks: true }); qbBuild(); R = calc(); const L = languagesNow(); return [L.open, L.total > 4]; }), '0,true');
  await page.setViewportSize({ width: 390, height: 800 }); want('fits a phone', await page.evaluate(() => { tab = 'skills'; render(); return document.querySelector('#langCard').scrollWidth <= document.querySelector('#langCard').clientWidth + 1; }), true);
  want('page errors', errors, ''); for (const f of fails) console.log('FAIL ' + f); console.log(`languages: ${n} checks; ${fails.length} failures`); await browser.close(); process.exit(fails.length ? 1 : 0);
})();
