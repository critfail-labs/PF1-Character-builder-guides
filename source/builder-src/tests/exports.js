// What the Roll20 and Foundry exports carry besides the numbers (src/85-vtt-extras.js, 66-module-picks.js, 98-foundry-creatures.js):
// class picks, uses per day, companions, familiars, eidolons, phantoms, wild shape, defenses and proficiencies.
// Every class at levels 1, 7 and 14 with quick picks, plus named cases. Usage: node tests/exports.js <page>. Exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const ok = (label, good, more = '') => { n++; if (!good) fails.push(`${label}${more ? ': ' + more : ''}`); };
    const make = (cls, l, f) => { C = blankFor(cls); C.level = l; ensureLevels(); C.base = { Str: 14, Dex: 16, Con: 12, Int: 14, Wis: 18, Cha: 16 }; if (f) f(C); quickPicks(); R = calc(); };
    const list = x => x === undefined ? [] : Array.isArray(x) ? x : [x];
    const docs = () => { const com = r20CommunityDoc(R).document.public.character, A = r20OfficialAttrs(R), F = foundryActorDoc(R); return { com, A, F, text: [com, A, F].map(x => JSON.stringify(x)) }; };
    const everywhere = (label, d, ...words) => words.forEach(w => d.text.forEach((t, i) => ok(`${label}: ${w} in ${['Community', 'official', 'Foundry'][i]}`, t.includes(JSON.stringify(w).slice(1, -1)))));
    // ----- every class: each per-day row arrives once in each export with its number, each creature's file has the sheet's numbers -----
    for (const cls of Object.keys(D.classes).filter(c => CLS(c).kind !== "prestige")) for (const l of [1, 7, 14]) {
      const at = `${cls} ${l}`; try { make(cls, l); const rows = resourcesOf(R), d = docs();
      const names = [...list(d.com.feats.feat), ...list(d.com.traits.trait), ...list(d.com.otherspecials.special)].map(x => x._name), tr = d.com.trackedresources.trackedresource;
      ok(`${at}: Community resources`, tr.length === rows.length, `${tr.length} of ${rows.length}`); ok(`${at}: Community names`, tr.every(t => names.filter(x => x === t._name).length === 1), tr.map(t => t._name).filter(x => !names.includes(x)).join());
      const off = Object.entries(d.A).filter(([k, v]) => /_name$/.test(k) && rows.some(r => String(v).endsWith(`(${usesText(r)})`))).length; ok(`${at}: official uses`, off === rows.length, `${off} of ${rows.length}`);
      const fv = d.F.items.filter(i => i.system.uses && i.system.uses.value); ok(`${at}: Foundry uses`, fv.length === rows.filter(r => r.key !== 'mythic').length, `${fv.length} of ${rows.length}`);
      ok(`${at}: same totals`, [...tr.map(t => +t._max)].sort().join() === rows.map(r => r.v).sort().join() && fv.map(i => i.system.uses.value).sort().join() === rows.map(r => r.v).sort().join());
      for (const p of choicePicks()) ok(`${at}: pick ${p.n}`, names.map(r20Clean).map(lc).includes(lc(r20Clean(p.n))) || names.some(x => lc(x) === lc(r20Clean(p.n))));
      for (const b of creatureBlocks(R)) { everywhere(at, d, b.title); ok(`${at}: ${b.title} has numbers`, !/undefined|NaN|\[object|null/.test(b.text + JSON.stringify(b.attacks)), b.text); }
      for (const p of foundryCreatureDocs(R)) { const T = fvTotals(p.doc), c = creatureBlocks(R).find(b => b.name === p.name).calc; ok(`${at}: ${p.name} in Foundry`, [T.ac, T.fort, T.ref, T.will, T.cmb, T.cmd, T.init, T.hp].join() === [c.ac.total, c.save.fort.total, c.save.ref.total, c.save.will.total, c.cmb, c.cmd, c.init.total, c.hp.total ?? c.hp.faq].join(), JSON.stringify(T).slice(0, 200)); }
      } catch (e) { ok(at, false, e.stack.slice(0, 300)); } }
    // ----- picks of the older class modules -----
    make('Cleric', 9, c => { c.domains = ['Fire', 'Tactics Subdomain']; }); everywhere('cleric', docs(), 'Fire Domain', 'Fire Bolt', 'Tactics Subdomain', 'Weapon Master');
    make('Sorcerer', 9, c => { c.bloodline = 'Celestial Bloodline'; }); everywhere('sorcerer', docs(), 'Celestial Bloodline', 'Heavenly Fire');
    make('Wizard', 9, c => { c.school = 'Conjuration School'; c.opp = ['Necromancy', 'Evocation']; c.arcaneBond = 'Bonded object: ring'; }); everywhere('wizard', docs(), 'opposed to Necromancy and Evocation', 'Bonded object: ring', 'Acid Dart');
    make('Warpriest', 9, c => { c.blessings = ['Fire', 'War']; c.focusWeapon = 'falchion'; }); everywhere('warpriest', docs(), 'Fire Blessing', 'War Blessing', 'ocus weapon: falchion');
    make('Fighter', 13, c => { c.wt = { 5: 'Blades, Heavy', 9: 'Bows', 13: 'Axes' }; }); everywhere('fighter', docs(), 'Blades, Heavy +3, Bows +2, Axes +1');
    make('Bard', 6, c => { c.vp = { 2: 'Dance' }; }); everywhere('bard', docs(), 'Dance for Acrobatics and Fly');
    make('Rogue', 4, c => { c.talents = { 2: 'Fast Stealth (Ex)' }; }); everywhere('rogue', docs(), 'Fast Stealth (Ex)');
    // ----- creatures -----
    make('Druid', 10, c => { c.bond = 'companion'; c.comp = { kind: 'Wolf', name: 'Ash' }; c.wildForm = 'Wolf'; }); let d = docs(); everywhere('druid', d, 'Animal companion: Ash', 'Wild shape: Wolf', 'HP 85; AC 24 (touch 13, flat-footed 20)');
    ok('companion attack to roll', Object.values(d.A).includes('Ash: bite')); ok('own file', foundryCreatureDocs(R).map(p => p.name).join() === 'Ash');
    ok('bonus behind the dice', creatureBlocks(R)[0].attacks[0].dmg === '1d8 +12' && creatureBlocks(R)[0].attacks[0].note === 'plus trip', JSON.stringify(creatureBlocks(R)[0].attacks));
    make('Wizard', 8, c => { c.arcaneBond = 'Familiar: Cat'; }); everywhere('familiar', docs(), 'Familiar: Cat');
    // ----- defenses, proficiencies -----
    make('Barbarian', 13); d = docs(); ok('damage reduction', d.A.dr === '3/—' && d.F.system.traits.dr.custom === '3/—' && JSON.stringify(d.com.damagereduction).includes('3/—'), d.A.dr); everywhere('barbarian', d, 'Weapon and armor proficiencies');
    make('Fighter', 5, c => { c.gear = [{ item: 'Test cloak', market: 0, effects: 'sr =21; resist:fire =10; immune:poison =1; saves +2 vs fear; skill:Stealth +4 when in forests' }]; }); d = docs();
    ok('spell resistance', d.A.sr === 21 && d.F.system.attributes.sr.formula === '21' && JSON.stringify(d.com.resistances).includes('SR 21'), `${d.A.sr}`);
    ok('resistance and immunity', d.A.resist === 'fire 10' && d.A.immune === 'poison' && d.F.system.traits.eres.custom === 'fire 10' && d.F.system.traits.ci[0] === 'poison' && JSON.stringify([d.com.resistances, d.com.immunities]).includes('poison'));
    ok('situational bonuses', [d.A.fortitude_notes, d.F.system.attributes.saveNotes, d.com.saves.allsaves.situationalmodifiers._text].every(t => /\+2 saves vs fear/.test(t)) && d.text.every(t => t.includes('Stealth when in forests')), d.A.fortitude_notes);
    // ----- tactics count with the resources -----
    for (const [cls, pools] of Object.entries({ Antipaladin: ['touch of corruption', 'smite good'], Investigator: ['inspiration'], Gunslinger: ['grit'], Paladin: ['lay on hands', 'smite evil'], Swashbuckler: ['panache', 'charmed life'], Barbarian: ['rage'], Bard: ['bardic performance'], Skald: ['raging song'], Warpriest: ['fervor', 'blessing'], Alchemist: ['bomb'], Magus: ['arcane pool'], Monk: ['stunning fist', 'ki pool'], Mesmerist: ['mesmerist trick'], Occultist: ['mental focus'], Shifter: ['shifter aspect'] })) {
      make(cls, 10, c => { c.feats = { c1: { Antipaladin: 'Extra Lay on Hands', Paladin: 'Extra Lay on Hands', Investigator: 'Extra Inspiration', Gunslinger: 'Extra Grit', Swashbuckler: 'Extra Panache', Barbarian: 'Extra Rage', Alchemist: 'Extra Bombs', Magus: 'Extra Arcane Pool', Monk: 'Extra Ki' }[cls] || 'Toughness' }; });
      const text = tacticsText(R); for (const f of pools) { const r = resourcesOf(R).find(r => r.f === featKey(f)); if (!r) { ok(`${cls}: ${f} counted`, false); continue; }
        const want = r.unit === 'times' ? perDay(r.v) : resourceCount(r); ok(`${cls}: tactics say ${want} for ${f}`, text.includes(want), text.slice(0, 900)); } }
    // ----- weapon abilities on the Attacks table -----
    const row = (weapon, more = {}) => { make(more.cls || 'Fighter', 10, c => { c.abil && Object.assign(c.abil, {}); c.attacks = [Object.assign({ weapon, abil: '', dmgAbil: '', hand: 'one' }, more.row)]; c.feats = more.feats || {}; }); return R.attacks[0]; };
    ok('keen', row('+1 keen rapier').crit === '15-20/x2'); ok('keen and Improved Critical', row('+1 keen rapier', { feats: { c1: 'Improved Critical (rapier)' } }).crit === '15-20/x2'); ok('keen does nothing on a mace', row('+1 keen heavy mace').crit === 'x2', R.attacks[0].crit);
    ok('impact', row('+1 impact greatsword', { row: { hand: 'two' } }).dice === '3d6', R.attacks[0].dice);
    ok('extra dice as a line', optionLines(row('+1 flaming holy longsword')).join() === 'Flaming: +1d6 fire damage,Holy: +2d6 damage against evil creatures', optionLines(R.attacks[0]).join()); everywhere('flaming', docs(), '+1d6 fire damage');
    ok('no fire on "Longsword"', !row('Longsword').extras.length);
    const agile = (feats, hand) => { const M = { Str: 1, Dex: 5, Con: 0, Int: 0, Wis: 0, Cha: 0 }; make('Fighter', 10, c => { c.feats = feats; c.attacks = [{ weapon: '+1 agile rapier', abil: '', dmgAbil: '', hand }]; }); return attackRows(R, M, R.E, R.size)[0].dmgParts[0].v; };
    ok('agile', agile({ c1: 'Weapon Finesse' }, 'one') === 5 && agile({ c1: 'Weapon Finesse' }, 'two') === 5 && agile({ c1: 'Weapon Finesse' }, 'off') === 2); ok('agile needs Weapon Finesse', agile({}, 'one') === 1);
    make('Fighter', 10, c => { c.attacks = [{ weapon: '+1 adaptive composite longbow', abil: '', dmgAbil: '', hand: 'one' }]; }); ok('adaptive', attackRows(R, Object.assign({}, R.mod, { Str: 4 }), R.E, R.size)[0].dmgParts[0].v === 4);
    make('Alchemist', 10); const bomb = R.attacks.find(x => x.label === 'Bomb'); ok('bombs are proficient', !bomb.parts.some(p => p.v === -4) && bomb.prof === true);
    ok('close weapon mastery', row('Cestus', { cls: 'Brawler' }).dice === '1d8', R.attacks[0].dice);
    // ----- ranges -----
    make('Fighter', 5, c => { c.attacks = ['Longbow', 'Pistol', 'Dagger'].map(weapon => ({ weapon, abil: '', dmgAbil: '', hand: 'one' })); }); const at = r20Attacks(R).map(a => [a.ranged, a.range].join()); ok('ranges', at.join(' ') === 'true,100 true,20 false,10', at.join(' '));
    d = docs(); ok('ranged in Foundry', d.F.items.filter(i => i.type === 'attack').slice(0, 3).map(i => i.system.actions[0].actionType + i.system.actions[0].range.value).join() === 'rwak100,rwak20,mwak', d.F.items.filter(i => i.type === 'attack').map(i => i.system.actions[0].actionType + i.system.actions[0].range.value).join());
    return { fails, n };
  });
  await browser.close(); out.fails.push(...errors.map(e => 'page error: ' + e));
  for (const f of out.fails.slice(0, 60)) console.log('FAIL ' + f); console.log(`${out.n - out.fails.length} of ${out.n} checks pass`); process.exit(out.fails.length ? 1 : 0);
})();
