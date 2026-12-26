// Class choices and what quick building fills in (v0.25, CB24 to CB36 of the table's list): legal options per level,
// lists read from another choice's text, kineticist talents, spells known, pets, alignment.
// Usage: node tests/class-picks.js <page>. Prints FAIL lines and exits 1 on any failure.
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
    const quick = (cls, level, more = {}) => { Object.assign(QB, { cls, level, path: '', race: '', align: '' }, more); qbBuild(); return R; };
    const picks = (cls, id) => Object.values(((C.choices || {})[cls] || {})[id] || {}).filter(Boolean);
    const blank = (cls, level) => { C = blankFor(cls); C.level = level; ensureLevels(); R = calc(); return R; };
    const slot = (cls, id, k) => choiceSlots(cls, C.level).find(s => s.sp.id === id && s.k === k);
    const offered = (cls, id, k) => choiceOptions(slot(cls, id, k)).map(r => planName(r.n));

    // CB28, CB30, CB32, CB36: every class at four levels has all its class choices made, each of them legal for its level
    const bases = CLASSES.filter(c => CLS(c).kind !== 'prestige');
    for (const cls of bases) for (const level of [1, 7, 12, 20]) {
      quick(cls, level); const slots = heldClasses().flatMap(([c, k]) => choiceSlots(c, k));
      want(`${cls} ${level}: open choices`, slots.filter(s => !s.sp.optional && !choiceVal(s) && choiceOptions(s).length).map(s => s.path), '');
      want(`${cls} ${level}: illegal picks`, slots.filter(s => { const v = choiceVal(s), all = choiceRecs(s.sp, s); return v && all.length && !choiceOptions(s).some(r => coptKey(r.n) === coptKey(v)) && !choiceOptions(s).some(r => planName(r.n) === planName(v)); }).map(s => choiceVal(s)), '');
      want(`${cls} ${level}: alignment allowed`, allowedAlignments().includes(C.alignment), true); // CB35
    }
    // CB28 levels the rules set for a list, not for the option
    blank('Witch', 18); want('eternal slumber at 16', offered('Witch', 'hex', 16).includes('eternal slumber'), false); want('... at 18', offered('Witch', 'hex', 18).includes('eternal slumber'), true);
    want('agony at 8', offered('Witch', 'hex', 8).includes('agony'), false); want('... at 10', offered('Witch', 'hex', 10).includes('agony'), true);
    blank('Vigilante', 13); want('immediate change at 11', offered('Vigilante', 'social', 11).includes('immediate change'), false); want('... at 13', offered('Vigilante', 'social', 13).includes('immediate change'), true);
    want('social and vigilante talents apart', offered('Vigilante', 'social', 13).some(x => x === 'mad rush') || offered('Vigilante', 'vig', 12).includes('safe house'), false);
    for (const c of ['Rogue', 'Rogue (Unchained)']) want(`${c}: opportunist is an advanced talent`, D.options['talent:' + c].find(r => /^Opportunist/.test(r.n)).min, 10);
    for (const c of ['Rogue (Unchained)']) { quick(c, 9); want(`${c} 9 has no advanced talent`, Object.values(C.talents).filter(t => { const r = D.options['talent:' + c].find(x => planName(x.n.replace(/\s*\((Ex|Su|Sp|Unchained)\)/g, '')) === planName(t)); return !r || r.min > 9; }), ''); }
    // CB36 no page headings among the options
    want('headings', [...COPT.values()].flat().filter(r => /Rage Powers$|^Barbarian/.test(r.n) || /^Description Source/.test(r.text)).map(r => r.n), '');
    // CB30 revelations from the mystery
    quick('Oracle', 9, { path: qbPlans('Oracle').find(p => p.bp.name === 'The Life Oracle').key }); want('life oracle has Channel and Life Link', ['Channel', 'Life Link'].every(x => picks('Oracle', 'rev').includes(x)), true); want('life oracle 9 revelations, one from Extra Revelation', picks('Oracle', 'rev').length, 3 + featsStored('Extra Revelation').length);
    // CB32 focus powers from the implement schools, base powers left out, levels kept
    quick('Occultist', 12, { path: qbPlans('Occultist').find(p => p.bp.name === 'The Relic Blade').key }); want('occultist 12 focus powers', picks('Occultist', 'focus').length, 6); want('... as the plan orders them', picks('Occultist', 'focus').slice(0, 4), 'Size Alteration,Energy Shield,Quickness,Mind Over Gravity');
    want('base power is not a pick', offered('Occultist', 'focus', 11).includes('legacy weapon'), false); want('quickness needs level 5', offered('Occultist', 'focus', 3).includes('quickness'), false);
    // CB33 kineticist
    quick('Kineticist', 11); C.choices.Kineticist.expanded = { 7: 'Earth' }; R = calc();
    want('fire and earth blasts', R.attacks.map(a => a.label).filter(l => /Blast/.test(l)).sort(), 'Earth Blast,Fire Blast,Magma Blast');
    const dice = l => R.attacks.find(a => a.label === l).dmg.split(' ')[0]; want('fire blast 11', dice('Fire Blast'), '6d6'); want('earth blast 11', dice('Earth Blast'), '6d6'); want('magma blast 11', dice('Magma Blast'), '12d6');
    want('infusions are infusions', choiceOptions(slot('Kineticist', 'infusion', 11)).every(r => /infusion/.test(r.ty)), true); want('utility talents are utility', choiceOptions(slot('Kineticist', 'utility', 10)).every(r => /utility/.test(r.ty)), true);
    want('only own elements', choiceOptions(slot('Kineticist', 'utility', 10)).some(r => /^(water|void|wood|aether|air)$/.test(r.el.join())), false);
    // CB34 favored enemies
    quick('Ranger', 11); want('ranger 11 enemies', Object.keys(C.fe).length, 3); want('... all different', new Set(Object.values(C.fe)).size, 3); want('... increases placed', Object.keys(C.feInc).length, 2);
    // CB31 skills a feature is useless without
    for (const [c, path] of [['Hunter', ''], ['Druid', ''], ['Cavalier', 'class|The Lance Charger']]) { quick(c, 8, { path }); want(`${c} 8 Handle Animal`, C.skills['Handle Animal'], 8); }
    // CB35 alignment follows the class and sets the channel
    quick('Cleric', 9, { align: 'NE' }); want('evil cleric channels negative', C.channel, 'negative'); quick('Antipaladin', 5); want('antipaladin', C.alignment, 'CE'); quick('Paladin', 5); want('paladin', C.alignment, 'LG');
    quick('Monk', 5); want('monk is lawful', C.alignment[0], 'L'); quick('Barbarian', 5); want('barbarian is not lawful', C.alignment[0] === 'L', false);
    // CB27 evolutions and pet feats, within the pool
    for (const c of ['Summoner', 'Summoner (Unchained)', 'Spiritualist']) { quick(c, 8); const own = heldClasses()[0][0]; want(`${c} 8 pet feats`, ((C.petFeats || {})[own] || []).filter(Boolean).length, petFeatSlots(own, 8));
      want(`${c}: pet feats are feats`, (C.petFeats[own] || []).every(f => findFeat(f)), true);
      if (EVO[own]) { const spent = evoRows(own).reduce((t, r) => t + (EVO_COST[own].get(evoKey(r.n)) || 99), 0); want(`${c} 8 evolutions within the pool`, spent > 0 && spent <= evoPool(own, 8), true); } }
    // CB24, CB25 spells known
    const known = () => Object.entries(R.known).map(([l, k]) => `${l}:${k.base}`).join(' ');
    quick('Bloodrager', 9); want('bloodrager 9 knows', known(), '1:5 2:4'); quick('Occultist', 7); want('occultist 7 has knacks', !!(R.known[0] && R.known[0].base), true); const known7 = R.known[0] && R.known[0].base; want('... one per implement school', known7, new Set(pickedFor('Occultist', 'impl', 7)).size);
    want('occultist is spontaneous', R.casterCalc[0].SB.spont, true);
    { const old = JSON.parse(JSON.stringify(Object.assign(blankFor('Occultist'), { level: 7, rev: 24, spells: {}, prepared: { 1: ['Shield', 'Shield'] } }))), c = fromSaved(old); want('old occultist saves keep their spells', c.spells[1], 'Shield'); want('... no longer prepared', Object.keys(c.prepared).length, 0); }
    // "Fill the open choices" changes nothing already chosen
    blank('Witch', 6); set('choices.Witch.hex.1', 'Cackle'); quickPicks(); want('own pick kept', C.choices.Witch.hex['1'], 'Cackle'); want('the rest filled', picks('Witch', 'hex').length, 4); want('nothing twice', new Set(picks('Witch', 'hex')).size, 4);
    // an advice-free page offers no automatic picks
    PREFS.plain = true; tab = 'class'; render(); want('plain mode has no fill button', !!document.querySelector('[data-act="quickPicks"]'), false); PREFS.plain = false; render(); want('fill button', !!document.querySelector('[data-act="quickPicks"]') || !choiceSlots('Witch', 6).some(s => !choiceVal(s)), true);
    return { fails, n };
  });
  out.fails.push(...errors.map(e => 'page error: ' + e));
  for (const f of out.fails) console.log('FAIL ' + f);
  console.log(`${out.n} checks; ${out.fails.length} failures`);
  await browser.close(); process.exit(out.fails.length ? 1 : 0);
})();
