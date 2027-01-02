// What lands on a Roll20 sheet reads like a player's own sheet: no words about the builder, no advice, no reminders in capitals, nothing
// twice; and what the export writes is read back the same, the wording from before v0.62 included.
// Usage: node tests/plain-sheet.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(), errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await page.evaluate(() => pageRead());
  const out = await page.evaluate(() => {
    const fails = new Set(); let n = 0; const ok = (label, good, more = '') => { n++; if (!good) fails.add(`${label}: ${String(more).slice(0, 240)}`); };
    const TALK = /\b(builder|ASK YOUR GM|HOUSE RULE|HOMEBREW|THIRD-PARTY|Class tab|Gear tab|Shortened)\b|written by|choose another|3\.5 note|REPRINTED| · |undefined|\[object|\bNaN\b|^Source (?!:)[A-Z].*pg\. ?\d|— per day/m;
    const TEXT = /(name|type|desc|description|notes|display|classlevel)$/;
    const texts = label => { R = calc(); const ch = r20OfficialDoc(R, null).character;
      for (const a of ch.attribs) if (TEXT.test(a.name)) ok(`${label} ${a.name.replace(/_-.{19}_/, ' ')}`, !TALK.test(a.current), (TALK.exec(a.current) || [''])[0] + ' in ' + a.current.slice(0, 120));
      ok(label + ': no automatic text in the bio', !ch.bio, ch.bio); const pc = r20CommunityDoc(R).document.public.character; ok(label + ': Community bio', !pc.personal.description, pc.personal.description);
      return ch; };
    for (const c of CLASSES) { try { C = loadTemplate(c, 0, 0); C.backstory = C.notes = C.summary = C.tactics = ''; for (const g of C.gear) g.note = ''; ensureLevels(); texts(c + ' guide build'); } catch (e) { ok(c, /summary_only|undefined/.test(e.message), e.stack); } C = blankFor(c); C.level = 14; C.gambit = true; ensureLevels(); texts(c + ' 14'); }
    for (const r of D.races) { C = blankFor('Rogue'); C.level = 3; Object.assign(C.race, { mode: 'standard', std: r.n }); ensureLevels(); texts(r.n); }

    // the player's own words go out as they are
    C = blankFor('Fighter'); C.tactics = 'Hit it.\nHit it again.'; C.notes = 'Owes Mira 40 gp'; R = calc(); const bio = r20OfficialDoc(R, null).character.bio; ok('own tactics and notes stay', bio.includes('Tactics: Hit it.\nHit it again.') && bio.includes('Owes Mira 40 gp'), bio);
    // an archetype doesn't repeat the features that have an entry
    C = blankFor('Druid'); C.level = 7; C.archetypes = ['Skinshaper']; ensureLevels(); R = calc(); const F = r20Features({ uses: exportUses(R) }), arch = F.find(f => f.name === 'Skinshaper archetype');
    ok('archetype: no feature twice, later ones stay', arch && !/Skinshaping \(Su\)/.test(arch.desc) && /Flashmorph/.test(arch.desc), arch && arch.desc);

    // skinshaping that is always on (Gambit): one short entry, no rules for changing shape; by the book the rules text stays
    for (const gambit of [true, false]) { C = blankFor('Druid'); C.level = 7; C.gambit = gambit; C.archetypes = ['Skinshaper']; ensureLevels(); R = calc(); const rows = r20OfficialDoc(R, null).character.attribs.filter(a => /^repeating_abilities_.*_(name|description)$/.test(a.name)), said = rows.filter(a => /name$/.test(a.name) && /^Skinshaping\b/i.test(a.current)).map(a => (rows.find(x => x.name === a.name.replace(/name$/, 'description')) || {}).current);
      ok('skinshaping ' + gambit, gambit ? said.length === 1 && /^Source: Druid 4 \(Skinshaper\)\n\nConstant\. /.test(said[0]) && said[0].length < 250 : said.some(t => /alter self/.test(t)), JSON.stringify(said)); }

    // a power's text stands there once, not after a cut-off copy of its start
    C = blankFor('Bard'); C.gambit = true; powerSave({ id: 'p9', n: 'Long one', text: 'As a standard action, '.padEnd(400, 'you may raise your stone and ') }); R = calc(); { const d = (r20Features().find(f => f.name === 'Long one') || {}).desc || ''; ok('power text once', /raise your stone/.test(d) && !d.includes('…') && d.split('As a standard action').length === 2, d); }

    // sources are read back
    const src = (t, want) => { const s = r20Source(t); ok('reads ' + t, want ? s && [s.lvl, s.cls, s.n, s.general].join() === want : !s, JSON.stringify(s)); };
    src('Source: Druid 4 (Skinshaper)', '4,Druid,4,false'); src('Source: Level 7, Cavalier 6: bonus feat\n\nx', '7,Cavalier,6,false'); src('Source: Unchained Monk 3', '3,Monk (Unchained),3,false'); src('Source: Level 3 feat', '3,,0,true'); src('Source: Level 2, Elephant in the Room (Risky Strike)', '2,,0,false'); src('Source: Combat trait', ''); src('Source: Racial trait, 2 RP (Human)', ''); src('no source', '');
    src('Source: Level 7 · Cavalier level 6: bonus feat', '7,Cavalier,6,false'); src('Source: Level 3 · General feat (every odd level)', '3,,0,true'); src('Source: Level 4 · Druid level 4 Skinshaper archetype feature', '4,Druid,4,false');
    // item notes: every item's effects survive, in the new and the old wording, and the player's note stays
    let raw = 0, all = 0; for (const it of [...D.items || [], ...D.equipment || []].concat(['Cloak of resistance +2', 'Belt of giant strength +4', 'Eyes of the eagle', 'Ring of protection +1', 'Chain shirt', 'Headband of inspired wisdom +4'].map(n => ({ n })))) {
      const fx = gearEffectGuess(it.n, ''); if (!fx) continue; all++; const g = { item: it.n, effects: fx, market: 100, how: 'bought' };
      for (const start of [gearSource(g) + '; ' + gearSays(g), 'Source: Bought, 100 gp; ' + fx]) { const x = r20NoteEffects(start + '; from the crypt; mine', it.n, fx); ok(`${it.n}: my note stays`, x.rest === 'from the crypt; mine', start + ' => ' + JSON.stringify(x)); } if (gearSays(g) === fx) raw++; }
    ok('items were looked at', all > 5, all);
    for (const fx of ['skill:Perception competence +5', 'AC deflection +1; saves resistance +2', 'Wis enhancement +4', 'skill:Sense Motive +2', 'init +2', 'AC armor +4; maxdex =4', 'saves resistance +2 vs poison', 'speed enhancement +30', 'dr =5 vs evil']) { const g = { item: 'Thing of mine', effects: fx, market: 0, how: 'found' }, x = r20NoteEffects([gearSource(g), gearSays(g), 'a note'].join('; '), g.item, '');
      ok('own item ' + fx, x.rest === 'a note' ? fxKey(x.fx) === fxKey(fx) : false, gearSays(g) + ' => ' + JSON.stringify(x)); }
    for (const t of ['Bought from a smith; AC armor', 'Found it in the crypt', 'Crafted by Mira; sharp']) ok('a typed note stays: ' + t, r20NoteEffects(t, 'x', '').rest === t, JSON.stringify(r20NoteEffects(t, 'x', '')));

    // a whole sheet read as new gives the same character, and an old sheet changes to the new words row for row
    C = blankFor('Cavalier'); C.level = 9; C.classLevels = [...Array(7).fill('Cavalier'), ...Array(13).fill('Rogue')]; C.race.std = 'Human'; ensureLevels(); const pool = ['Power Attack', 'Mounted Combat', 'Ride-By Attack', 'Iron Will', 'Toughness', 'Dodge', 'Alertness', 'Endurance', 'Combat Reflexes', 'Great Fortitude'];
    for (const s of featSlots()) if (s.bonus == null && !s.fixed && !C.feats[s.key]) C.feats[s.key] = pool.shift(); C.gear = [{ item: 'Cloak of resistance +1', market: 1000, how: 'bought', effects: 'saves resistance +1', note: 'singed' }]; R = calc();
    const feats = c => JSON.stringify(Object.entries(c.feats).filter(x => x[1]).sort()), mine = feats(C), order = C.classLevels.slice(0, 9).join(), A = r20Attribs(r20OfficialAttrs(R)), values = Object.fromEntries(A.map(a => [a.name, [a.current, a.max]])), keep = C;
    r20Port(values, null); ok('feats back in their places', feats(C) === mine, feats(C) + ' / ' + mine); ok('class levels in order', C.classLevels.slice(0, 9).join() === order, C.classLevels); ok('the cloak as it was', C.gear[0].effects === 'saves resistance +1' && C.gear[0].note === 'singed', JSON.stringify(C.gear));
    C = keep; R = calc(); const X = r20Expect(), old = JSON.parse(JSON.stringify(X)), sheet = {}, map = {}; let i = 0;
    for (const r of old.rows) { const id = map[r.key] = '-old' + String(i++).padStart(16, '0'); if (r.f.description) r.f.description[0] = 'Source: Level 1 · old words\n\nold'; for (const [k, v] of Object.entries(r.f)) sheet[`repeating_${r.sec}_${id}_${k}`] = [...v]; }
    const own = old.rows.find(r => r.sec === 'feats'), ownName = `repeating_feats_${map[own.key]}_description`; sheet[ownName][0] = 'typed by the player'; Object.assign(sheet, JSON.parse(JSON.stringify(old.f)));
    const ops = lkDiff(old, X, map, sheet), set = new Map(ops.set.map(o => [o[0], o[1]]));
    ok('no row added or taken off', !ops.add.length && !ops.del.length, JSON.stringify([ops.add.slice(0, 2), ops.del])); ok('old words replaced', X.rows.filter(r => r.f.description && r !== X.rows.find(x => x.key === own.key)).every(r => set.get(`repeating_${r.sec}_${map[r.key]}_description`) === S(r.f.description[0])), ops.set.length); ok('the player\'s own text is left alone', !set.has(ownName));
    return { fails: [...fails], n, raw, all };
  });
  for (const f of out.fails.slice(0, 60)) console.log('FAIL', f);
  console.log(`${out.n} checks, ${out.fails.length} failed; items with effects ${out.all}, kept in the builder's words ${out.raw}; page errors ${errors.length}`, errors.slice(0, 3));
  await browser.close(); process.exit(out.fails.length || errors.length ? 1 : 0);
})();
