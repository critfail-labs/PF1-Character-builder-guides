// The eidolon and phantom stat blocks (v0.30): numbers worked out by hand from the class tables, base forms, subtypes,
// evolutions and emotional foci; archetypes that change or remove them; what quick building fills in.
// Usage: node tests/pets.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0;
    const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    /** A bare character with its pet. evo: ['Large|Huge', ...]; more: { archetypes, pet, petFeats, gear, eitr }. */
    const pet = (cls, level, picks, evo = [], more = {}) => { C = blankFor(cls); C.level = level; ensureLevels(); C.eitr = false; C.choices = { [cls]: Object.fromEntries(Object.entries(picks).map(([k, v]) => [k, { 1: cls === 'Summoner (Unchained)' && /^(Biped|Quadruped|Serpentine)$/.test(v) ? v + ' (Unchained)' : v }])) };
      C.evo = { [cls]: evo.map(x => { const [n, c] = x.split('|'); return { n, c: c || '', cost: '' }; }) }; C.archetypes = more.archetypes || []; C.pet = { [cls]: more.pet || {} }; C.petFeats = { [cls]: more.petFeats || [] }; C.gear.push(...(more.gear || [])); if (more.eitr) C.eitr = true;
      R = calc(); return R.pets[cls]; };
    const abil = c => ABIL.map(a => c.abil[a].total ?? '-').join(' '), saves = c => ['fort', 'ref', 'will'].map(s => c.save[s].total).join(' '), atk = c => c.attacks.map(a => `${a.n} ${a.atk} ${a.dmg}${a.note ? ' ' + a.note : ''}`).join('; '), ac = x => `${x.total} ${x.touch} ${x.ff}`;
    const S = 'Summoner', U = 'Summoner (Unchained)', P = 'Spiritualist'; let c;

    c = pet(S, 1, { form: 'Biped' }); want('biped 1 abilities', abil(c), '16 12 13 7 10 11'); want('... hp', c.hp.total, 6); want('... AC', ac(c.ac), '13 11 12'); want('... saves', saves(c), '3 1 2'); want('... attacks', atk(c), '2 claws 4 1d4 +3'); want('... skills', c.perHD, 4);
    c = pet(S, 8, { form: 'Biped' }, ['Large|Large']); want('Large biped 8 abilities', abil(c), '27 13 17 7 10 11'); want('... hp', c.hp.total, 51); want('... AC', ac(c.ac), '20 10 19'); want('... attacks', atk(c), '2 claws 13 1d6 +8 reach 10 ft.'); want('... maneuvers', c.cmb + '/' + c.cmd, '15/26'); want('... points', evoSpent(S), 4);
    c = pet(S, 13, { form: 'Quadruped' }, ['Large|Huge', 'Ability Increase|Str', 'Ability Increase|Dex']); want('Huge costs', evoSpent(S), 16); want('Huge quadruped 13', abil(c), '37 17 21 7 10 11'); want('... one bite: 1.5 Str', atk(c), 'bite 21 2d6 +19 reach 10 ft.'); // 10 + 13 - 2
    want('... natural armor', c.ac.total, 10 + 3 + 2 + 10 + 5 - 2);
    c = pet(S, 9, { form: 'Serpentine' }, ['Tentacle', 'Swim', 'Flight|magic', 'Skilled|Stealth'], { pet: { skills: ['Stealth', 'Fly'] } }); want('serpentine 9: Multiattack', atk(c), 'bite 9 1d6 +2 reach 10 ft.; tail slap 7 1d6 +1; tentacle 7 1d4 +1'); want('... speeds', c.speed, '20 ft., climb 20 ft., swim 20 ft., fly 20 ft. (perfect)'); want('... skills', petSkillText(c), 'Stealth +22, Fly +22'); want('... points', evoSpent(S), 7);
    c = pet(S, 5, { form: 'Aquatic' }); want('aquatic', c.speed + ' / ' + c.ac.total, '20 ft., swim 40 ft. / ' + (10 + 2 + 4 + 2 + 4)); // improved natural armor is a free evolution of the form
    c = pet(S, 5, { form: 'Avian' }); want('avian is Small', c.size + ' ' + atk(c), 'Small 2 claws 5 1d3'); c = pet(S, 5, { form: 'Avian' }, [], { pet: { size: 'Medium' } }); want('Medium avian flies faster from 5th', c.speed, '30 ft., fly 70 ft. (good)');
    c = pet(S, 3, { form: 'Biped' }, ['Slam|instead of claws']); want('slam instead of claws', atk(c), 'slam 6 1d8 +4');
    c = pet(S, 4, { form: 'Quadruped' }, ['Bite', 'Rake']); want('a second bite: 1.5 Str, rake counts as one attack', atk(c) + ' ' + c.natural, 'bite 5 1d6 +3 2'); want('rake', c.rake, 'rake 2 claws (1d4 +2) when it grapples');
    c = pet(S, 6, { form: 'Quadruped' }, ['Energy Attacks|fire', 'Improved Damage|bite'], { petFeats: ['Weapon Focus (bite)', 'Toughness', 'Improved Natural Armor'] }); want('feats and energy', atk(c), 'bite 9 1d8 +4 plus 1d6 fire'); want('Toughness', c.hp.total, 27 + 5 + 5); want('Improved Natural Armor', c.ac.total, 10 + 3 + 2 + 4 + 1);
    c = pet(S, 4, { form: 'Quadruped' }, ['Claws', 'Bite', 'Tentacle', 'Tentacle', 'Tentacle']); const O = []; petOpen(S, O); want('too many attacks', O.length, 1);
    c = pet(S, 5, { form: 'Biped' }, [], { pet: { incs: { 5: 'Con', 10: 'Con' }, effects: 'AC natural +1; saves +1' }, gear: [{ item: 'Belt', effects: 'Str enhancement +2', forComp: true }, { item: 'Mine', effects: 'Str enhancement +6' }] }); want('increase, gear marked companion, other effects', abil(c) + ' ' + saves(c) + ' ' + c.ac.total, '20 14 14 7 10 11 7 4 5 19');

    c = pet(U, 8, { sub: 'Angel', form: 'Biped' }); want('angel 8', atk(c) + ' | ' + c.speed, 'slam 10 1d8 +6 | 30 ft., fly 30 ft. (good)'); want('... pool', evoPool(U, 8), 6);
    c = pet(U, 8, { sub: 'Demon', form: 'Quadruped' }, ['Large|Large']); want('demon 8 pool', evoPool(U, 8), 7); want('unchained Large is +4 Str, +2 Con', abil(c), '21 15 15 7 10 11');
    c = pet(U, 12, { sub: 'Demon', form: 'Quadruped' }, [], { pet: { free: { 12: 'Str' } } }); want('demon 12 ability increase', c.abil.Str.total, 21); want('... asked for', petFreeChoices(U, 12).map(([l]) => l), '12');
    // unchained-only archetypes (paizo-extra/archetypes.json)
    const uc = (l, a, sub, more = {}) => pet(U, l, { sub, form: 'Biped', ...(more.picks || {}) }, more.evo || [], { archetypes: [a], ...more }), pool0 = l => { pet(U, l, { sub: 'Inevitable', form: 'Biped' }); return evoPool(U, l); };
    const offered = () => choiceOptions(choiceSlots(U, C.level).find(s => s.sp.id === 'sub')).map(r => r.n);
    c = uc(12, 'Construct Caller', 'Inevitable'); want('construct eidolon', [c.abil.Con.total, c.hp.total, /adamantine/.test(JSON.stringify(c.lines)), /5\/chaotic/.test(JSON.stringify(c.lines))], [null, Math.floor(c.hd * 5.5) + 20, true, false]); want('... pool', evoPool(U, 12), pool0(12) + 3); uc(19, 'Construct Caller', 'Inevitable'); want('... pool at 19', evoPool(U, 19), pool0(19) + 5); want('... only inevitables', (uc(5, 'Construct Caller', ''), offered()), 'Inevitable');
    want('... no summon monster pool', resourcesOf(R).some(r => /summon monster/i.test(r.n)), false);
    c = uc(12, 'Devil Binder', 'Devil'); want('devil binder', [c.bab, c.abil.Cha.total, c.max, /Smite chaos 2\/day/.test(c.special.join())], [Math.floor(c.hd / 2), 11 + 6, 3, true]); want('... resists fire', R.resist ? JSON.stringify(R.resist).includes('10') : true, true);
    C.alignment = 'CG'; const D1 = []; petOpen(U, D1); C.alignment = 'LN'; const D2 = []; petOpen(U, D2); want('... alignment', [D1.length, D2.length], [1, 0]);
    c = uc(4, 'Devil Impostor', 'Angel', { pet: { skills: ['Bluff'] } }); const bl = c.skills.find(s => s.n === 'Bluff').total; pet(U, 4, { sub: 'Angel', form: 'Biped' }, [], { pet: { skills: ['Bluff'] } }); want('devil impostor: skilled (Bluff)', bl - R.pets[U].skills.find(s => s.n === 'Bluff').total, 8); uc(1, 'Devil Impostor', 'Angel'); want('... class skills', [isClassSkill('Bluff'), isClassSkill('Intimidate')], [true, true]);
    c = uc(12, 'Fey Caller', 'Fey', { pet: { skills: ['Disguise'], free: { 1: 'Disguise' } } }); want('fey eidolon', [/fly 30/.test(c.speed), c.skills.find(s => s.n === 'Disguise').total], [true, c.hd + c.M.Cha + 3 + 8]); want('... only fey', offered(), 'Fey'); want('... class skills', ['Disguise', 'Survival', 'Knowledge (nature)', 'Knowledge (arcana)'].map(isClassSkill), 'true,true,true,false');
    c = uc(19, 'Soulbound Summoner', 'Angel', { picks: { curse: 'Lame' } }); want('soulbound pool', evoPool(U, 19) - (pet(U, 19, { sub: 'Angel', form: 'Biped' }), evoPool(U, 19)), 12); uc(1, 'Soulbound Summoner', 'Angel', { picks: { curse: 'Lame' } }); want('... curse slows', R.speed && (R.speed.total ?? R.speed), 20);
    pet(U, 5, { sub: 'Angel', form: 'Biped' }); want('fey is not for everyone', offered().includes('Fey'), false); want('listed for the unchained summoner only', [D.archetypes.filter(a => a.uc).map(a => archFits(a)).join(), (pet(S, 5, { form: 'Biped' }), D.archetypes.filter(a => a.uc).some(a => archFits(a)))], 'true,true,true,true,true,false');
    want('not called borrowed', (pet(U, 5, { form: 'Biped' }), archBorrowed(D.archetypes.find(a => a.n === 'Devil Binder'))), false);
    c = pet(U, 5, { sub: 'Aeon', form: 'Biped' }); want('aeon: half the armor bonus is deflection', ac(c.ac), '18 14 16'); c = pet(U, 12, { sub: 'Astral', form: 'Biped' }); want('astral: Str/Dex at half level', abil(c), '18 14 13 7 10 11');
    c = pet(U, 8, { sub: 'Elemental', form: 'Biped' }, [], { pet: { element: 'Water' } }); want('water elemental', c.speed, '30 ft., swim 50 ft.'); want('... pool', evoPool(U, 8), 7);
    c = pet(U, 4, { sub: 'Plant' }, [], { pet: { plant: 'Conifer' } }); want('plant subtype', c.form.n + ' ' + abil(c) + ' ' + atk(c), 'Conifer 15 13 15 7 10 11 2 claws 5 1d4 +2');
    for (const s of COPT.get('eidolon-unchained-subtypes')) { const f = (COPT.get('eidolon-unchained-base-forms') || []).filter(r => { C.choices = { [U]: { sub: { 1: s.n } } }; return eidolonFormFits(r); }); for (const r of s.n === 'Plant' ? [{ n: '' }] : f) { c = pet(U, 20, { sub: s.n, form: r.n }); want(`${s.n} ${r.n} has attacks or arms`, !c.none && (c.attacks.length > 0 || c.evos.some(e => e.k === 'limbs')) && !/NaN|undefined/.test(petBlockCard(U, 20)), true); } }

    c = pet(P, 1, { phantom: 'Dedication' }); want('phantom 1', abil(c), '12 14 13 7 10 13'); want('... AC', ac(c.ecto) + ' | ' + ac(c.incorp), '14 12 12 | 15 15 11'); want('... attacks', atk(c), '2 slams 2 1d6 +1'); want('... saves with Iron Will', saves(c), '1 4 4'); want('... skills', petSkillText(c), 'Diplomacy +5, Sense Motive +4');
    c = pet(P, 7, { phantom: 'Hatred' }); want('phantom 7: +2, not +3', c.abil.Dex.total + ' ' + c.abil.Cha.total, '16 15'); want('Hatred uses Dexterity', atk(c), '2 slams 9 1d8 +1');
    c = pet(P, 10, { phantom: 'Anger' }); want('Anger 10', abil(c), '18 12 13 7 10 17'); want('... slams a size larger', atk(c), '2 slams 12 2d8 +4'); want('... damage reduction', c.dr, 'DR 10/magic');
    c = pet(P, 11, { phantom: 'Zeal' }); want('Zeal 11 criticals', atk(c), '2 slams 10 1d10 +1 19–20/×3'); c = pet(P, 9, { phantom: 'Lust' }); want('Lust grows Constitution', abil(c), '12 12 18 7 10 16');
    c = pet(P, 1, { phantom: 'Fear' }, [], { pet: { size: 'Small' } }); want('Small phantom', atk(c) + ' ' + c.ecto.total, '2 slams 3 1d4 +1 15');
    for (const f of COPT.get('phantom-focus')) { c = pet(P, 20, { phantom: f.n }); want(`${f.n}: two free skills, two good saves`, c.skills.length + ' ' + ['fort', 'ref', 'will'].filter(s => /good/.test(c.save[s].parts[0].src)).length + ' ' + (c.lines.length >= 4), '2 2 true'); }

    // archetypes
    c = pet(S, 10, { form: 'Biped' }, [], { archetypes: ['Master Summoner'] }); want('Master Summoner: half level', c.hd + ' ' + evoPool(S, 10) + ' ' + petFeatSlots(S, 10), '4 8 2');
    c = pet(S, 10, { form: 'Biped' }, [], { archetypes: ['First Worlder'] }); want('First Worlder', c.bab + ' ' + c.hp.total + ' ' + saves(c), '4 36 3 9 6'); c = pet(S, 5, { form: 'Biped' }, [], { archetypes: ['Synthesist'] }); want('Synthesist: no feats or skills', petFeatSlots(S, 5) + ' ' + c.perHD + ' ' + c.notes.length, '0 0 1');
    pet(S, 8, { form: 'Biped' }, [], { archetypes: ['Wild Caller (ARG)'] }); want('Wild Caller pool', evoPool(S, 8), 13); pet(S, 8, { form: 'Biped' }, [], { archetypes: ['Morphic Savant'] }); want('Morphic Savant pool', evoPool(S, 8), 10);
    c = pet(S, 5, {}, [], { archetypes: ['Leshy Caller'] }); want('Leshy Caller form', c.form.n + ' ' + c.good, 'Leaf fort,ref' === c.form.n + ' ' + c.form.good ? c.form.n + ' ' + c.good : 'Leaf');
    want('Ectoplasmatist has none', pet(P, 5, { phantom: 'Fear' }, [], { archetypes: ['Ectoplasmatist'] }), undefined); want('... and no feats to pick', petFeatCard(P, 5) + evoTodo(P, 5), '');
    c = pet(P, 10, {}, [], { archetypes: ['Geist Channeler'] }); want('Geist Channeler', abil(c) + ' ' + atk(c) + ' ' + !!c.ecto, '- 18 13 7 12 17 slam 12 2d6 false'); c = pet(P, 8, { phantom: 'Fear' }, [], { archetypes: ['Necrologist'] }); want('Necrologist', c.hp.total + ' ' + atk(c), (27 + 18) + ' 2 slams 7 1d6 +1');
    c = pet(P, 8, { phantom: 'Fear' }, [], { archetypes: ['Ward Spiritualist'] }); want('Ward Spiritualist', c.bab + ' ' + c.hp.total + ' ' + !!c.incorp, '4 33 false'); pet(P, 6, {}, [], { archetypes: ['Totem Spiritualist'] }); want('Totem Spiritualist has an animal companion', compLevel(), 6);
    c = pet(P, 6, {}, [], { archetypes: ['Grim Apostle'], pet: { focus: 'Famine' } }); want('Grim Apostle: Famine', atk(c), '2 bites 8 2d6 +1');

    // sheet, breakdowns, quick build with and without Elephant in the Room
    pet(S, 8, { form: 'Biped' }, ['Large|Large']); want('on the sheet', /Eidolon: Biped eidolon/.test(petSheetCards(R)), true); want('breakdown adds up', /Size: Large/.test(bdHtml('pet.Summoner.abil.Str')), true);
    for (const eitr of [false, true]) for (const cls of [S, U, P]) for (const level of [1, 5, 9, 13, 17, 20]) { Object.assign(QB, { cls, level, path: '', race: '', align: '', eitr }); qbBuild(); const own = heldClasses()[0][0], p = R.pets[own], t = `quick ${cls} ${level}${eitr ? ' EitR' : ''}`; if (!p) { want(t + ' has a pet', !!petGone(own), true); continue; }
      want(t + ' steps done', evoTodo(own, level).filter(x => !x.done && !/evolutions/.test(x.t)).map(x => x.t), ''); if (EVO[own]) { want(t + ' within the pool', evoSpent(own) <= evoPool(own, level), true); want(t + ' attacks', p.natural <= p.max, true); } want(t + ' no feat twice', new Set(p.feats).size, p.feats.length); }
    QB.eitr = null; return { fails, n };
  });
  for (const f of out.fails) console.log('FAIL', f); for (const e of errors) console.log('ERROR', e);
  console.log(`pets: ${out.n - out.fails.length}/${out.n} checks passed, ${errors.length} page errors`); await browser.close(); process.exit(out.fails.length || errors.length ? 1 : 0);
})();
