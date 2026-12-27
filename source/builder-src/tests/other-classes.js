// Picked class options (66-option-effects.js), class and prestige bonus feats (35-class-bonus-feats.js, 35-prestige-feats.js):
// every row is picked on a character that can have it, then the numbers and the feat slots are checked.
// node tests/other-classes.js [builder.html]
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const path = require('path');
const page0 = path.resolve(process.argv[2] || path.join(__dirname, '..', '..', 'new.html'));
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const p = await b.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + page0); await p.waitForFunction(() => typeof calc === 'function' && typeof OPTION_RULES === 'object');
  const res = await p.evaluate(() => {
    const out = { ok: 0, bad: [] }, is = (what, got, want) => { if (JSON.stringify(got) === JSON.stringify(want)) out.ok++; else out.bad.push(`${what}: got ${JSON.stringify(got)}, want ${JSON.stringify(want)}`); };
    const make = (cls, lv, choices, more = {}) => { C = blankFor(cls); C.level = lv; C.classLevels = Array(20).fill(cls); C.choices = { [cls]: choices || {} }; Object.assign(C, more); ensureLevels(); return calc(); };
    const slots = re => featSlots().filter(s => re.test(s.key)), given = () => featSlots().map(s => s.fixed).filter(Boolean);
    // 1. every row: the record exists, its effects parse, its feats exist
    const known = f => f === true || !!ALLOW[f] || (f.names ? f.names.every(known) : !!findFeat(f));
    const recsOf = g => g === 'revelations' ? COPT.get('oracle-mysteries').flatMap(m => optionsInText(m, 'Revelations')) : g === 'spirit-hexes' ? COPT.get('shaman-spirits').flatMap(m => optionsInText(m, 'Hexes')) : COPT.get(g) || [];
    make('Oracle', 20);
    for (const [g, rows] of Object.entries(OPTION_RULES)) for (const [n, r] of Object.entries(rows)) {
      is(`${g} / ${n} has a record`, recsOf(g).some(x => ruleKey(x.n) === coptKey(n)), true);
      for (const f of [r.fx, ...(r.on || []).map(x => x.fx)].filter(Boolean)) for (const lv of [1, 5, 10, 20]) { const s = typeof f === 'function' ? f(lv) : f; is(`${g} / ${n} effects at ${lv} (${s})`, parseEffects(s).filter(e => e.bad).length, 0); }
      if (r.feat) for (const [, f] of Array.isArray(r.feat) ? r.feat : [[1, r.feat]]) is(`${g} / ${n}: feat ${JSON.stringify(f)}`, known(f), true);
    }
    for (const [c, r] of Object.entries(CLASS_BONUS_FEATS)) for (const [, l] of [...(r.list || []), ...Object.values(r.arch || {}).flatMap(x => [...(x.add || []), ...(x.only || []), ...(x.first ? [x.first] : [])])]) for (const n of l.split(', ')) is(`${c} bonus feat ${n}`, !!findFeat(n), true);
    for (const cls of Object.values(CLASS_BONUS_FEATS)) for (const a of Object.keys(cls.arch || {})) is(`archetype ${a}`, !!ARCH.get(lc(a)), true);
    // 2. samples against the printed rules, one per kind of row
    const abil = { pointBuy: { Str: 10, Dex: 14, Con: 10, Int: 10, Wis: 10, Cha: 18 } };
    let R = make('Alchemist', 10, { disc: { 2: 'Chameleon', 4: 'Pheromones' } }); is('Chameleon at 10', R.skill.Stealth.parts.some(x => x.v === 8 && x.type === 'enhancement'), true); is('Pheromones', R.skill.Bluff.parts.some(x => x.v === 3 && x.type === 'competence'), true);
    is('Alchemist gets Brew Potion once', given().filter(x => x === 'Brew Potion').length, 1);
    const b0 = make('Oracle', 11, {}, abil), ac0 = b0.ac.total, ref0 = b0.save.ref.total, cmd0 = b0.cmd.total;
    R = make('Oracle', 11, { mystery: { 1: 'Lore' }, rev: { 1: 'Sidestep Secret', 3: 'Lore Keeper' } }, abil); is('Sidestep Secret: AC', R.ac.total - ac0, 3); is('Sidestep Secret: Reflex', R.save.ref.total - ref0, 3); is('Sidestep Secret: not CMD', R.cmd.total - cmd0, 0); is('Lore Keeper', R.skill['Knowledge (arcana)'].a, 'Cha');
    R = make('Oracle', 11, { mystery: { 1: 'Nature' }, rev: { 1: "Nature's Whispers" } }, abil); is("Nature's Whispers: AC, Reflex, CMD", [R.ac.total - ac0, R.save.ref.total - ref0, R.cmd.total - cmd0], [3, 0, 3]);
    R = make('Oracle', 10, { curse: { 1: 'Lame' }, mystery: { 1: 'Metal' }, rev: { 1: 'Skill at Arms' } }); is('Lame speed', R.speed.total, 20); is('Skill at Arms', profHeld().martial && [...armorHeld()].includes('heavy armor'), true);
    make('Oracle', 11, { mystery: { 1: 'Flame' }, rev: { 1: 'Cinder Dance' } }); is('Cinder Dance feats', given().filter(x => /Nimble|Acrobatic/.test(x)), ['Nimble Moves', 'Acrobatic Steps']);
    make('Oracle', 4, { mystery: { 1: 'Flame' }, rev: { 1: 'Cinder Dance' } }); is('Cinder Dance feats come at 5', given().length, 0);
    R = make('Medium', 8, { spirit: { 1: 'Champion' } }); is('Champion at 8: +3 Fortitude', R.save.fort.parts.some(x => x.v === 3 && /champion/.test(x.src)), true);
    R = make('Psychic', 5, { disc: { 1: 'Self-Perfection' } }, { pointBuy: { ...abil.pointBuy, Wis: 16 } }); is('Self-Perfection AC', R.ac.parts.some(x => x.v === 3 && /self-perfection/.test(x.src)), true);
    for (const [lv, v] of [[8, 0], [9, 1], [14, 2], [19, 3]]) is(`Skald DR at ${lv}`, make('Skald', lv).E.filter(e => e.t === 'dr').reduce((t, e) => t + (e.set || e.v), 0), v);
    is('Kineticist (earth) DR at 10', make('Kineticist', 10, { element: { 1: 'Earth' } }).E.filter(e => e.t === 'dr').map(e => [e.set || e.v, e.vs]), [[5, 'adamantine']]);
    is('Kineticist (water) shroud at 6', make('Kineticist', 6, { element: { 1: 'Water' } }).ac.total - make('Kineticist', 6, { element: { 1: 'Fire' } }).ac.total, 5);
    R = make('Kineticist', 10, { element: { 1: 'Fire' }, utility: { 2: 'Skilled Kineticist' } }); is('Skilled Kineticist', R.skill['Escape Artist'].parts.some(x => x.v === 5), true);
    make('Monk (Unchained)', 20); is('Unchained monk style strikes', choiceSlots('Monk (Unchained)', 20).filter(s => s.sp.id === 'style').map(s => s.k), [5, 9, 13, 17]);
    is('Monk bonus feat at 1 is from the list', [slots(/_1$/)[0].allow.ok(findFeat('Dodge')), slots(/_1$/)[0].allow.ok(findFeat('Mobility')), slots(/_6$/)[0].allow.ok(findFeat('Mobility'))], [true, false, true]);
    make('Bloodrager', 6, { bloodline: { 1: 'Abyssal Bloodline' } }); is('Bloodline feat list', [slots(/_6$/)[0].allow.ok(findFeat('Cleave')), slots(/_6$/)[0].allow.ok(findFeat('Dodge'))], [true, false]);
    make('Cavalier', 20, {}, { archetypes: ['Gendarme'] }); is('Gendarme bonus feats', slots(/^g/).map(s => s.lvl), [1, 5, 8, 11, 14, 17, 20]);
    make('Slayer', 10, { talent: { 2: 'Ranger Combat Style', 4: 'Rogue Talent', 6: 'Ranger Combat Style' }, style: { 2: 'Archery' }, rtalent: { 4: 'Combat Trick' } }); is('Slayer: style and rogue talent feats', slots(/^slstyle|rtalent/).map(s => s.lvl).sort(), [2, 4, 6]);
    is('Slayer style feats at 6', slots(/^slstyle6/)[0].allow.ok(findFeat('Manyshot')), true); is('Slayer style feats at 2', slots(/^slstyle2/)[0].allow.ok(findFeat('Manyshot')), false);
    make('Vigilante', 20, { spec: { 1: 'Stalker' } }); is('Stalker cannot take Combat Skill', choiceOptions(choiceSlots('Vigilante', 20).find(s => s.sp.id === 'vig')).some(r => /^Combat Skill/.test(r.n)), false);
    R = make('Barbarian (Unchained)', 8, { rage: { 2: 'Accurate Stance' } }); is('A stance never changes the plain attack', R.E.some(e => /accurate/.test(e.src)), false); is('...but is listed as a state', optionStates().map(s => [s.when, s.fx]), [['stance', 'attack competence +3']]);
    if (typeof PRESTIGE_FEATS === 'object') for (const [cls, rows] of Object.entries(PRESTIGE_FEATS)) { is(`${cls} is a class`, !!D.classes[cls], true); for (const [at, f0] of rows) { const f = typeof f0 === 'function' ? f0() : f0; is(`${cls} ${at}: ${JSON.stringify(f)}`, known(f), true); } }
    // 3. prestige classes: level 20 = 10 levels of a base class, then the prestige class
    const pres = (base, cls, n, picks = {}, more = {}) => { C = blankFor(base); C.level = 10 + n; C.classLevels = [...Array(10).fill(base), ...Array(10).fill(cls)]; C.choices = { [cls]: picks }; Object.assign(C, more); ensureLevels(); return calc(); };
    for (const [cls, id] of TEXT_PICKS) { pres('Fighter', cls, 10); const n = D.classes[cls].prog.length, own = choiceSlots(cls, n).filter(s => s.sp.id === id), l = own.length ? choiceOptions(own[own.length - 1]) : []; is(`${cls} ${id}: has slots`, own.length > 0, true); is(`${cls} ${id}: enough options (${l.length})`, l.length >= Math.min(own.length, 4) && l.every(r => (r.text || '').length > 15), true); }
    for (const cls of Object.keys(PRESTIGE_FEATS)) { pres('Fighter', cls, 10); is(`${cls}: no slot twice`, new Set(featSlots().map(s => s.key)).size, featSlots().length); }
    pres('Fighter', 'Duelist', 9); is('Duelist feats', given(), ['Combat Reflexes', 'Deflect Arrows']); pres('Fighter', 'Duelist', 3); is('Duelist feats at 3', given(), []);
    pres('Cleric', 'Death Slayer', 2); is('Death Slayer bonus feat', [slots(/DeathSlayer|^g/).some(s => s.allow && s.allow.ok(findFeat('Quick Channel'))), slots(/DeathSlayer|^g/).some(s => s.allow && s.allow.ok(findFeat('Dodge')))], [true, false]);
    is('Gray Corsair casts on as its gray focus', [pres('Wizard', 'Gray Corsair', 10, { focus: { 1: 'Wizard' } }).caster.lv, pres('Wizard', 'Gray Corsair', 10).caster.lv], [15, 10]);
    is('Living Monolith: ib stone casts on, ka stone does not', ['Ib stone', 'Ka stone'].map(x => pres('Wizard', 'Living Monolith', 10, { stone: { 1: x } }).caster.lv), [19, 10]);
    is('Student of Perfection: perfection', pres('Fighter', 'Student of Perfection', 10, { perfect: { 10: 'Wis' } }).abil.Wis.total - pres('Fighter', 'Student of Perfection', 10).abil.Wis.total, 2);
    { const a = { pointBuy: { ...abil.pointBuy, Int: 18 } }, k = (n, gear) => pres('Fighter', 'Student of War', n, {}, { ...a, gear }).ac.total, shirt = [{ item: 'Chain shirt', effects: 'AC armor +4; maxdex =4' }]; is('Mind over metal: Int to AC in armor only', [k(2, shirt) - k(1, shirt), k(2, []) - k(1, [])], [2, 0]); }
    is('Mortal Usher: mortal talents add levels of the aligned class', (pres('Fighter', 'Mortal Usher', 10), levelsIn('Fighter')), 15);
    pres('Witch', 'Winter Witch', 10); is('Winter Witch: major hexes open from witch level 10', choiceOptions(choiceSlots('Winter Witch', 10).find(s => s.sp.id === 'hex')).some(r => r.min === 10), true);
    // 4. archetypes: options and feats only they have (66-options-archetype.js; the picks of 66-options-archetype2.js are checked in core-classes.js; 33-archetype-feats.js), features they take away (13-archetype-fixes.js)
    for (const r of ARCH_OPTIONS) { make(r.cls, 20, {}, { archetypes: [r.arch] }); const l = choiceSlots(r.cls, 20).filter(x => x.sp.id === r.id).flatMap(s => choiceOptions(s)), mine = archOptionRecs(r), names = (r.n || '').split('; ').filter(Boolean);
      for (const n of names) { const x = mine.find(m => m.n === n); is(`${r.arch}: ${n} has its text`, !!x && x.text.length > 25 && x.text.length < 3000, true); is(`${r.arch}: ${n} can be picked`, l.some(m => m.n === n), true); }
      if (r.borrow) is(`${r.arch}: borrowed options (${mine.length})`, r.borrow[1] ? mine.length : mine.length > 20, r.borrow[1] ? r.borrow[1].split(', ').length : true);
      for (const x of Object.values(r.rows || {})) { if (x.feat) is(`${r.arch}: feat ${JSON.stringify(x.feat)}`, known(x.feat), true); if (x.fx) is(`${r.arch}: ${x.fx}`, parseEffects(typeof x.fx === 'function' ? x.fx(10) : x.fx).some(e => e.bad), false); }
      for (const n of Object.keys(r.rows || {})) is(`${r.arch}: row ${n}`, names.includes(n), true);
      make(r.cls, 20); is(`${r.arch}: not without the archetype`, choiceSlots(r.cls, 20).filter(x => x.sp.id === r.id).flatMap(choiceOptions).some(m => m.arch === r.arch), false); }
    // keptskill, phantomhex: open with the phantom's focus or spirit, checked in phantoms.js
    // sm...: rows that open with a street magician's talent, checked in third-party.js
    for (const [cls, l] of Object.entries(CLASS_CHOICES)) for (const sp of l.filter(x => x.arch && x.at && !/^(comp|mount|archSpell|spellsFrom|tech|item|qi\w+|power|spell|drakeBreath|keptskill|phantomhex|sm(More|Extra|Meta|Bond))$/.test(x.id) && !/samurai/i.test(cls) && !(x.arch === 'Eldritch Scion' && x.hide) && ![...BORROWED_PICKS, ...OWN_TEXT_PICKS].some(r => r[1] === x.arch && r[2] === x.id))) { make(cls, 20, {}, { archetypes: [sp.arch] }); is(`${sp.arch} is an archetype of ${cls}`, D.archetypes.some(a => a.n === sp.arch && archKey(cls).startsWith(archKey(a.cls))), true);
      const s = choiceSlots(cls, 20).filter(x => x.sp === sp), o = s.length ? choiceOptions(s[s.length - 1]) : []; is(`${sp.arch}: ${sp.id} offers options (${o.length})`, o.length > (sp.names ? 0 : 1) && (sp.names || sp.opts || o.every(r => (r.text || '').length > 14 || r.n && sp.id === 'sharedskill')) ? true : JSON.stringify(o.filter(r => (r.text || '').length < 15).map(r => r.n)).slice(0, 80), true); }
    for (const [c, a, n] of [['Cleric', 'Cloistered Cleric', 4], ['Rogue', 'Skulking Slayer', 6], ['Warpriest', 'Cult Leader', 4]]) { make(c, 1, {}, { archetypes: [a] }); is(`${a}: skill ranks per level`, classSkp(c), n); }
    is('Mutated Defender: full base attack bonus', make('Vigilante', 20, {}, { archetypes: ['Mutated Defender'] }).bab, 20);
    make('Warpriest', 12, {}, { archetypes: ['Forgepriest'] }); is('Forgepriest takes item creation feats', slots(/^wpb/).map(s => [s.allow.ok(findFeat('Brew Potion')), s.allow.ok(findFeat('Dodge')), s.allow.ok(findFeat('Toughness'))])[0], [true, true, false]);
    make('Slayer', 4, { talent: { 2: 'Bonus feat (butterfly blade)' } }, { archetypes: ['Butterfly Blade'] }); is('Butterfly Blade feat', featSlots().some(s => s.allow && s.allow.ok(findFeat('Enforcer')) && !s.allow.ok(findFeat('Dodge'))), true);
    make('Shifter', 20, {}, { archetypes: ['Elementalist Shifter'] }); is('Elementalist Shifter aspects', choiceSlots('Shifter', 20).filter(s => s.sp.id === 'aspect').map(s => choiceOptions(s).map(r => r.n + (r.text.length > 100 ? '' : '?')).join()), Array(4).fill('Air,Earth,Fire,Water'));
    for (const [key, rows] of Object.entries(ARCH_FEAT_PICKS)) { const [n, c] = key.split('|'), a = D.archetypes.find(x => x.n === n && (!c || x.cls === c)); is(`${key} is an archetype`, !!a, true); if (!a) continue;
      const cls = Object.keys(D.classes).find(x => archKey(x) === archKey(a.cls)); make(cls, 20, {}, { archetypes: [n] }); is(`${key}: slots`, featSlots().filter(s => s.key.startsWith('ap')).length, rows.length);
      for (const [at, f0] of rows) { const f = typeof f0 === 'function' ? f0() : f0; is(`${key} ${at}: ${JSON.stringify(f)}`, known(f), true); } }
    for (const key of Object.keys(ARCH_FIXES)) is(`${key} is an archetype`, D.archetypes.some(x => x.n + '|' + x.cls === key), true);
    make('Arcanist', 9, { exploit: { 5: 'Weapon Specialization' } }, { archetypes: ['Blade Adept'] }); is('Blade Adept: Weapon Specialization', given().includes('Weapon Specialization'), true);
    { const w = (n, pick) => make('Vigilante', n, { spec: { 1: 'Avenger' }, vig: { 6: pick } }, { archetypes: ['Gunmaster'] }).init.total; is('Gunmaster Initiative', w(8, 'Gunmaster Initiative') - w(8, ''), 2); }
    make('Oracle', 14, {}, { archetypes: ['Dual-Cursed Oracle'] }); is('Dual-cursed oracle revelations', choiceSlots('Oracle', 14).filter(s => s.sp.id === 'rev').map(s => s.k).sort((a, b) => a - b), [1, 3, 5, 7, 11, 13]);
    make('Hunter', 20, {}, { archetypes: ['Urban Hunter'] }); is('Urban Hunter has no teamwork feats', slots(/^tHunter/).length, 0);
    is('Enlightened Bloodrager DR', [9, 10, 16].map(n => make('Bloodrager', n, {}, { archetypes: ['Enlightened Bloodrager'] }).E.filter(e => e.t === 'dr').reduce((t, e) => t + (e.set || e.v), 0)), [0, 1, 2]);
    { make('Shaman', 14, { spirit: { 1: 'Flame Spirit' }, wspirit: { 4: 'Stone Spirit' }, whex: { 6: 'Stone Stability (Su)' } }); const w = id => choiceSlots('Shaman', 14).filter(s => s.sp.id === id);
      is('shaman: a wandering spirit and two wandering hexes', [w('wspirit').length, w('whex').length], [1, 2]); is('not the own spirit twice', choiceOptions(w('wspirit')[0]).some(r => r.n === 'Flame Spirit'), false);
      const h = choiceOptions(w('whex')[0]).map(r => r.n); is('wandering hexes of both spirits', ['Cinder Dance', 'Stone Stability'].map(x => h.some(n => n.startsWith(x))), [true, true]);
      is('a wandering hex gives its feat', given().includes('Improved Trip'), true); is('spirit magic lists both spirits', slotSpells(calc()).map(x => [x[0].n, Object.keys(x[1]).length > 7]), [['Flame Spirit', true], ['Stone (wandering)', true]]); }
    return out;
  });
  for (const x of res.bad) console.log('FAIL ' + x); for (const e of errs) console.log('PAGE ERROR ' + e);
  console.log(`other-classes: ${res.ok} passed, ${res.bad.length + errs.length} failed`); await b.close(); process.exit(res.bad.length + errs.length ? 1 : 0);
})();
