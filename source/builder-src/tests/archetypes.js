// Archetypes (v0.33): what they change on the character. The Goliath Druid by hand from the Giant Hunter's Handbook, a sample of
// every kind of change, and every row of the rule tables: its archetype, spells, domains, companions, skills and feats exist.
// Usage: node tests/archetypes.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    /** A dwarf (Str 16, Dex 14, Con 14 + 2, Int 14, Wis 16 + 2, Cha 14 - 2) without gear. */
    const mk = (cls, level, arch, more = {}) => { C = blankFor(cls); C.level = level; C.classLevels = {}; C.eitr = false; C.gear = []; Object.assign(C.pointBuy, { Str: 16, Dex: 14, Con: 14, Int: 14, Wis: 16, Cha: 14 }); C.increases = {};
      Object.assign(C.race, { mode: 'standard', std: 'Dwarf', alts: [] }); C.archetypes = arch ? [].concat(arch) : []; Object.assign(C, more); ensureLevels(); useClass(cls); return R = calc(); };
    const show = t => { tab = t; render(); return document.querySelector('#view').innerText; };
    const names = l => listSpells(l).map(s => s.n), diff = (cls, level, arch, f) => f(mk(cls, level, arch)) - f(mk(cls, level));

    // Goliath Druid: the spell
    mk('Druid', 1); want('druids have no enlarge person', names(1).some(x => /^enlarge person$/i.test(x)), false);
    mk('Druid', 1, 'Goliath Druid'); want('Goliath: enlarge person at 1st', names(1).some(x => /^enlarge person$/i.test(x)), true); want('... first level only', names(2).some(x => /^enlarge person$/i.test(x)), false);
    const sp = show('spells'); want('... on the Spells tab, only on herself', /enlarge person/i.test(sp) && /only on (herself|yourself)/i.test(sp), true);
    want('class skills', ['Bluff', 'Diplomacy', 'Knowledge (local)', 'Ride', 'Survival'].map(s => !!R.skill[s].cs), 'true,true,true,false,true');
    // the wild shape
    const forms = l => { mk('Druid', l, 'Goliath Druid'); return wildForms(); }, kinds = l => [...new Set(forms(l).map(f => f.rec.k))].sort().join();
    want('4th: animals only', kinds(4), 'animal'); want('4th: dinosaurs and megafauna', forms(4).some(f => /^(Tiger|Wolf|Eagle|Leopard)$/.test(f.n)) + ' ' + forms(4).some(f => f.n === 'Deinonychus'), 'false true');
    want('6th: Large giants too', kinds(6), 'animal,giant'); want('12th: no elementals or plants', kinds(12), 'animal,giant'); want('12th: no Huge giants', forms(12).some(f => f.n === 'Storm Giant'), false); want('14th: Huge giants', forms(14).some(f => f.n === 'Storm Giant'), true);
    const giant = l => { mk('Druid', l, 'Goliath Druid'); C.wildForm = 'Hill Giant'; const f = wildChoice(R).form, X = inForm(f); return [f.n, f.size, X.abil.Str.total, X.abil.Dex.total, X.abil.Con.total, X.ac.total].join(' '); };
    want('Hill Giant at 6: +4 Str, -2 Dex, +1 natural armor', giant(6), 'Hill Giant Large 20 12 16 11'); want('... at 12, giant form I: +6 Str, -2 Dex, +4 Con, +4 natural', giant(12), 'Hill Giant Large 22 12 20 14'); want('... at 14, giant form II: +8, -2, +6, +6', giant(14), 'Hill Giant Large 24 12 22 16');
    mk('Druid', 6, 'Goliath Druid'); C.wildForm = 'Tiger'; want('a form she may not take is not used', wildChoice(R).f.n !== 'Tiger', true);
    // the bond
    mk('Druid', 6, 'Goliath Druid', { bond: 'companion' }); const comps = companionList().map(x => x.n); want('companions: dinosaurs and megafauna', comps.some(x => /^(Wolf|Bear|Eagle|Horse|Snake)/.test(x)) + ' ' + comps.some(x => /Deinonychus/.test(x)) + ' ' + comps.some(x => /Megatherium/.test(x)), 'false true true');
    const arch = () => openItems(R).filter(x => /companion|domain|bond/i.test(x.title + x.id)).length; C.comp.kind = comps[0]; R = calc(); const fine = arch(); C.comp.kind = 'Wolf'; R = calc(); want('a wolf is flagged', arch() > fine, true);
    C.comp.kind = ''; quickPicks(); want('Quick build picks one she may have', companionList().some(x => x.n === C.comp.kind), true);
    want('domains', druidDomainList().map(domainBare).sort(), 'Animal,Destruction,Ferocity,Growth,Rage,Strength');

    mk('Druid', 6, 'Goliath Druid', { bond: 'companion' }); want('advice names only what she may have', [...topRated(['companion'], { n: 50 }).map(x => x.n).filter(x => COMP.get(lc(x)) && compBarred(COMP.get(lc(x)))), ...topRated(['domain'], { n: 50 }).map(x => x.n).filter(x => domainRec(x) && !druidDomainFits(domainRec(x)))], ''); want('... and still names some', topRated(['companion']).length > 0, true);

    // samples of the other changes
    want('Cardinal: base attack of a wizard, 4 more skill ranks a level... and good saves stay', [diff('Cleric', 10, 'Cardinal', r => r.bab), diff('Cleric', 10, 'Cardinal', r => r.ranksAvail.total)], '-2,40');
    const gained = (cls, l, a, t) => { mk(cls, l, a); return archetypeBonuses().filter(x => x.t === t).map(x => x.v).join(); };
    want('Ironskin Monk: natural armor', [1, 4, 8, 20].map(l => gained('Monk', l, 'Ironskin Monk', 'ac')), '1,2,3,6'); want('Divine Strategist', [1, 10].map(l => gained('Cleric', l, 'Divine Strategist', 'init')), '0,5'); want('Nornkith', gained('Monk', 9, 'Nornkith', 'init'), 4);
    want('Wild Stalker (a dwarf has no low-light vision)', [1, 5, 20].map(l => gained('Ranger', l, 'Wild Stalker', 'skill:Perception')), '1,2,5'); want('Needler', [2, 8].map(l => gained('Rogue', l, 'Needler', 'skill:Sleight of Hand')), '2,4'); want('Stonelord', [2, 6, 18].map(l => gained('Paladin', l, 'Stonelord', 'ac') + '/' + gained('Paladin', l, 'Stonelord', 'dr')), '1/1,2/3,5/9');
    const free = item => { mk('Fighter', 11, 'Free Hand Fighter', { gear: item ? [{ item, effects: gearEffectGuess(item) }] : [] }); return R.ac.parts.filter(p => /elusive/.test(p.src || p[1] || JSON.stringify(p))).length; }; want('Free Hand Fighter: no elusive in heavy armor', [free(''), free('Full plate')], '1,0');
    // no archetype bonus is also counted by another table
    for (const [cls, rows] of Object.entries(ARCH_BONUS)) for (const r of rows) { mk(cls, 20, r[0]); const own = archetypeBonuses(); want(`${r[0]} counted once`, classEffects().filter(e => e.src.includes(r[0]) && own.some(o => o.t === e.t)).map(e => e.src), ''); }
    want('Kensai: Int to initiative', diff('Magus', 10, 'Kensai', r => r.init.total), 2);
    want('Skirmisher casts nothing', mk('Ranger', 9, 'Skirmisher').casterCalc.length, 0); want('Eldritch Scoundrel casts as a magus', mk('Rogue', 9, 'Eldritch Scoundrel').casterCalc.map(k => k.maxSpell + k.ca), '3Int');
    want('Silver Champion adds domain spells', mk('Paladin', 10, 'Silver Champion') && names(1).length > 0, true);
    mk('Cleric', 9, 'Evangelist'); want('Evangelist: her own spontaneous spells', /Spontaneous casting \(Evangelist\)/.test(show('spells')), true); mk('Druid', 9, 'Feyspeaker'); want('Feyspeaker: none', /gives up spontaneous casting/.test(show('spells')), true); mk('Druid', 9); want('a plain druid keeps hers', /Spontaneous casting: lose any prepared/.test(show('spells')), true);
    const feats = (cls, l, a) => { mk(cls, l, a); return featSlots().filter(s => s.arch).map(s => s.lvl + ' ' + s.fixed).join(); };
    want('Malice Binder', feats('Investigator', 8, 'Malice Binder').includes('8 Quick Steal'), true); want('... not before 8th', feats('Investigator', 7, 'Malice Binder').includes('Quick Steal'), false); want('Nine-Tailed Heir', feats('Sorcerer', 20, 'Nine-Tailed Heir').split('Magical Tail').length - 1, 5);

    // every row of the tables
    const archOf = (a, cls) => D.archetypes.find(x => lc(x.n) === lc(a) && (!cls || archKey(x.cls) === archKey(cls))), exists = (what, a, cls) => want(`${what}: ${a} (${cls || ''}) exists`, !!archOf(a, cls), true), skills = new Set(D.skills.map(s => s.n));
    for (const r of ARCH_SPELLS) { if (r.by) { want(`${r.by} is a class`, !!D.classes[r.by], true); continue; } if (!r.when) exists('spells', r.arch, r.cls); const l = [...Object.values(r.add || {}), ...(r.known || []).map(x => x[2]), ...Object.values((r.pick || {}).of || {})].flatMap(x => x.split(', ')); want(`spells of ${r.arch}`, l.filter(x => !spellNamed(x)), '');
      mk(r.cls, 16, r.arch); want(`${r.arch} casts`, R.casterCalc.length > 0, true); }
    for (const r of CASTING.filter(r => r.arch && (r.none || r.table || r.like || r.list))) exists('casting', r.arch, r.cls);
    for (const [cls, t] of Object.entries(SPONTANEOUS)) for (const a of Object.keys(t)) exists('spontaneous', a, cls);
    for (const r of BOND_RULES) { exists('bond', r.arch, r.cls); mk(r.cls, 10, r.arch); want(`bond of ${r.arch} applies`, bondRules(r.cls).includes(r), true); if (r.is) want(`companions of ${r.arch}`, companionList().length > 0, true); }
    // an archetype whose rule describes a bond has that bond, also when its text says it replaces the ordinary one
    for (const r of BOND_RULES.filter(r => r.cls === 'Druid')) {
      if (r.must !== 'domain') { mk('Druid', 10, r.arch, { bond: 'companion' }); want(`${r.arch}: a companion at her druid level`, compLevel(), 10); want(`${r.arch}: asked for the companion`, CLASS_RULES.Druid.todo(R, 10).some(t => /companion/.test(t.t)), true); }
      if (r.must !== 'companion') { mk('Druid', 10, r.arch, { bond: 'domain' }); C.domain = druidDomainList()[0].n; R = calc(); want(`${r.arch}: the domain counts`, domainsOf('Druid').map(d => d.n), C.domain); want(`${r.arch}: domain spell slots`, R.domainSlots, true); want(`${r.arch}: asked for the domain`, CLASS_RULES.Druid.todo(R, 10).some(t => /domain/.test(t.t)), true); }
    }
    for (const r of BOND_RULES.filter(r => r.at && !r.optional)) { mk(r.cls, 10, r.arch); want(`${r.arch}: gives its companion`, compLevel() > 0, true); }
    mk('Hunter', 5, 'Plant Master'); want('Plant Master: a plant companion at the hunter level', compLevel() + ' ' + companionList().every(compType('Plant')), '5 true');
    for (const r of DOMAIN_RULES) { exists('domains', r.arch, r.cls); mk(r.cls, 10, r.arch); want(`domains of ${r.arch} apply`, domainRules(r.cls).includes(r), true);
      const all = r.cls === 'Warpriest' ? (D.options.blessing || []).map(blessBare) : inquisitorDomains(); want(`domains named by ${r.arch}`, [...(typeof r.only === 'function' ? r.only() : r.only || []), ...(r.one || [])].filter(x => !all.some(d => domainIn(d, [x]))), ''); }
    for (const [cls, rows] of Object.entries(ARCH_BONUS)) for (const r of rows) { exists('bonus', r[0], cls); mk(cls, 20, r[0]); want(`bonus ${r[0]}: ${r[1]}`, archetypeBonuses().some(x => x.src.includes(r[1]) && Number.isFinite(x.v)), true);
      want(`bonus ${r[0]} targets`, bonusTargets(r[4]).filter(t => t.startsWith('skill:') && !skills.has(t.slice(6)) && !/^(Craft|Profession|Perform|Knowledge)/.test(t.slice(6))), ''); }
    for (const r of [...ARCH_ABIL, ...ARCH_SWAP]) exists('ability', r[1], r[0]); for (const r of ARCH_FRAME) exists('frame', r.arch, r.cls);
    for (const [k, l] of Object.entries(ARCH_GIVES)) { const [name, cls] = k.split('|'), a = archOf(name, cls); want(`feats: ${k} exists`, !!a, true); if (!a) continue; want(`feats of ${k}`, l.filter(g => !findFeat(g.n) && !findFeat(g.n.replace(/ \(.*/, ''))).map(g => g.n), ''); want(`${k} has them`, feats(CLASSES.find(c => lc(c) === a.cls), 20, a.n).split(',').length >= l.length, true); }
    // speed: a druid's Spells tab with the archetype stays quick
    mk('Druid', 20, 'Goliath Druid'); show('spells'); const t = performance.now(); for (let i = 0; i < 5; i++) render(); want('fast', (performance.now() - t) / 5 < 200, true);
    return { fails, n };
  });
  out.fails.push(...errors.map(e => 'page error: ' + e)); for (const f of out.fails) console.log('FAIL ' + f);
  console.log(`${out.n} checks; ${out.fails.length} failures`); await browser.close(); process.exit(out.fails.length ? 1 : 0);
})();
