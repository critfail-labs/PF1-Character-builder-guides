// The legendary samurai (v0.40, guide v0.41; third-party): class table, numbers, picks, every archetype and alternate feature, favored class
// bonuses, spells, eidolon, mount, conflicts, sheet, exports. Usage: node tests/legendary-samurai.js <page>. Exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const ALT = x => 'Alternate feature: ' + x;
    // Str 16, Dex 14, Con 14, Int 12, Wis 13, Cha 16; no level increases, so modifiers stay +3 +2 +2 +1 +1 +3
    const make = (level, archs = [], set) => { C = blankFor(LS); C.race.mode = 'standard'; C.race.std = 'Human'; C.race.stdChoice = ''; C.level = level; C.increases = {}; Object.assign(C.pointBuy, { Str: 16, Dex: 14, Con: 14, Int: 12, Wis: 13, Cha: 16 }); C.race.stdBonus = ''; C.gear = []; ensureLevels(); C.increases = {};
      C.archetypes = archs; C.attacks = [{ weapon: 'Katana', hand: 'two', abil: 'Str' }]; if (set) set(); R = calc(); return R; };
    const L = () => R.legendary, row = l => R.attacks.find(a => a.label === l), fixed = () => featSlots().filter(s => s.fixed && s.lvl <= C.level).map(s => s.fixed).join(',');
    const slots = id => choiceSlots(LS, C.level).filter(s => s.sp.id === id), at = id => slots(id).map(s => s.k).join(','), offered = (id, k) => choiceOptions(slots(id).filter(s => s.k === k).pop()).map(r => coptKey(r.n));
    const pick = (id, k, v) => { const o = (C.choices = C.choices || {}), c = (o[LS] = o[LS] || {}); (c[id] = c[id] || {})[k] = v; }, titles = () => openItems(R).map(o => o.title).join('|');
    want('ability modifiers of the test character', (make(1), [R.mod.Str, R.mod.Cha]), '3,3');

    // class table and levels of each feature
    for (const [l, bab, fort, ref, will] of [[1, 1, 2, 0, 2], [5, 5, 4, 1, 4], [12, 12, 8, 4, 8], [20, 20, 12, 6, 12]]) { make(l); want(`base numbers ${l}`, [R.bab, R.baseSave.fort, R.baseSave.ref, R.baseSave.will], [bab, fort, ref, will]); }
    make(20); want('techniques', at('tech'), '1,5,9,13,17'); want('graces', at('grace'), '2,6,10,14,18'); want('kiai arts at 20', lsKiaiArts(20).length, 14); want('at 7', lsKiaiArts(7).length, 6); want('at 2', lsKiaiArts(2).length, 0);
    want('feats at 20', fixed(), 'Quick Draw,Vital Strike,Improved Vital Strike,Greater Vital Strike'); make(5); want('feats at 5', fixed(), 'Quick Draw');
    want('Hit Die, ranks', [CLS(LS).hd, CLS(LS).skp], '10,4'); want('class skill', [isClassSkill('Intimidate'), isClassSkill('Stealth')], 'true,false');
    // numbers by level: spirit, at initiative, challenge, DC, banner, sheathe block
    for (const [l, ...v] of [[1, 3, 1, 1, 13, '', 0], [3, 3, 2, 3, 14, '', 0], [4, 3, 2, 4, 15, '2/1', 2], [9, 3, 2, 9, 17, '3/2', 3], [12, 3, 3, 12, 19, '3/2', 4], [20, 3, 3, 20, 23, '5/4', 6]])
      { make(l); const x = L(); want(`level ${l}`, [x.spirit, x.start, x.challenge, x.dc, x.banner ? `${x.banner.fear}/${x.banner.charge}` : '', x.block], v); }
    make(1, [], () => { C.pointBuy.Cha = 8; }); want('spirit is at least 1', L().spirit, 1);
    // proficiency
    const prof = w => weaponProf(findWeapon(w), 'one'), findWeapon = w => D.equipment.find(e => e.n === w && /^weapons/.test(e.g));
    make(1); want('proficient', ['Katana', 'Tetsubo', 'Longbow', 'Wakizashi'].map(prof), 'true,true,true,false'); want('armor', [...armorHeld()].join(), 'light armor,medium armor,heavy armor');

    // iaijutsu strike rows
    make(12, [], () => { C.attacks = [{ weapon: '+1 katana', hand: 'one', abil: 'Str' }, { weapon: 'Greatsword', hand: 'two', abil: 'Str' }, { weapon: 'Rapier', hand: 'main', abil: 'Str' }]; });
    want('strike is one attack, two-handed Strength', [row('Iaijutsu strike: +1 katana').its, row('Iaijutsu strike: +1 katana').dmg, row('+1 katana').dmg], '16,1d8 +5,1d8 +4'); want('others cannot', R.attacks.filter(a => /^Iaijutsu/.test(a.label)).length, 1);
    make(12, [ALT("Skirmisher's Strike")], () => { C.attacks = [{ weapon: 'Greatsword', hand: 'two', abil: 'Str' }, { weapon: 'Warhammer', hand: 'one', abil: 'Str' }]; }); want("skirmisher's strike", R.attacks.map(a => a.label).join(), 'Greatsword,Warhammer,Iaijutsu strike: Greatsword');
    make(12, [ALT("Samurai's Finesse")]); want('finesse: no extra Strength', row('Iaijutsu strike: Katana').dmg, '1d8 +3'); want('finesse feat', /Weapon Finesse/.test(fixed()), true);

    // feats
    make(5, [], () => { C.feats[1] = 'Scholarly Samurai'; C.pointBuy.Int = 18; }); want('scholarly', [L().abil, L().spirit, L().dc], 'Int,4,16'); want('its skill pick', slots('mind').length, 1);
    pick('mind', 1, 'Knowledge (history)'); const before = R.skill['Knowledge (history)'].total; R = calc(); want('+2 on it', R.skill['Knowledge (history)'].total - before, 2);
    make(5, [], () => { C.feats[3] = 'Extra Iaijutsu Technique'; }); want('extra technique', at('tech'), '1,3,5'); want('its own key', new Set(slots('tech').map(s => s.path)).size, 3);
    make(5, [], () => { C.feats[1] = 'Extra Iaijutsu Technique'; }); want('two at level 1', slots('tech').map(s => s.key).join(), '1,1_2,5');
    // favored class
    const fcb = (re, l) => make(l, [], () => { const o = fcbOptions(LS).find(x => re.test(x.text)); for (let k = 1; k <= l; k++) C.fcb[k] = o.key; });
    make(1); want('six bonuses for any race', fcbOptions(LS).filter(o => o.own && o.race === 'Any race').length, 6); want('other classes have none', fcbOptions('Fighter').some(o => o.race === 'Any race'), false);
    fcb(/damage against/, 12); want('challenge +6', L().challenge, 18); fcb(/banner/, 12); want('banner +3', L().banner.fear, 6); fcb(/new iaijutsu/, 12); want('techniques +2', at('tech'), '1,5,6,9,12'); fcb(/social talent/, 10); want('talents +2', at('grace'), '2,5,6,10,10'); fcb(/confirmation/, 20); want('confirm +5 at most', L().confirm, 5);
    want('no complaint about race', /another race/.test(titles()), false);
    // picks
    make(20); want('level of a technique', [offered('tech', 1).includes('death slash'), offered('tech', 17).includes('death slash')], 'false,true'); want('bullet slash is the duelist\'s', offered('tech', 17).includes('bullet slash'), false); want('social talents listed', offered('grace', 18).length, 15);

    // the class guide's build paths, by Quick build: every archetype and alternate feature, each technique at its level, nothing illegal
    { const g = fullGuide(D.guide_list.find(x => (x.classes || []).includes(LS))); want('build paths', g.build_paths.length, 13);
      for (const { key, bp } of qbPaths(LS)) {
        Object.assign(QB, { cls: LS, level: 20, path: key, race: '', align: '' }); qbBuild(); const full = g.build_paths.find(b => b.name === bp.name), entry = re => full.build.filter(b => re.test(b.what)).map(b => b.text).join(' ');
        const all = D.archetypes.filter(a => a.cls === 'legendary samurai' && entry(/^archetype|^alternate/i).includes(a.n)).map(a => a.n).sort().join(); want(`${bp.name}: archetypes`, [...C.archetypes].sort().join(), all);
        const techs = Object.values(C.choices[LS].tech), planned = entry(/^techniques/i).replace(/\.$/, '').split(', '); want(`${bp.name}: planned techniques taken`, planned.filter(t => !techs.includes(t)).join(), ''); want(`${bp.name}: none twice`, new Set(techs).size, techs.length);
        want(`${bp.name}: no open pick`, choiceSlots(LS, 20).filter(s => !s.sp.optional && !choiceVal(s)).length, 0); want(`${bp.name}: legal`, openItems(R).filter(o => o.bad).map(o => o.title).join('|'), ''); } }

    // archetypes
    make(12, ['Master Striker']); want('master striker', [row('Unarmed strike').dmg, row('Unarmed strike').crit, row('Iaijutsu strike: unarmed').dmg, R.ac.total, [...armorHeld()].join()], '2d6 +3,19-20/x2,2d6 +4,15,light armor'); want('no flurry', R.attacks.some(a => /flurry/i.test(a.label)), false); want('no Quick Draw', /Quick Draw/.test(fixed()), false);
    make(2, ['Master Striker']); want('AC capped at level', R.ac.total, 14);
    make(12, ['Oni Warrior'], () => { C.attacks = [{ weapon: 'Tetsubo', hand: 'two', abil: 'Str' }]; }); want('oni', [L().challenge, L().rage, !!row('Iaijutsu strike: Tetsubo'), offered('tech', 9).some(x => /cut$/.test(x)), row('Tetsubo').prof, fixed(), slots('rage').length], '0,28,true,false,true,,1');
    make(12, ['Yumi Sniper'], () => { C.attacks = [{ weapon: 'Longbow', hand: 'two', abil: 'Dex', dmgAbil: 'none' }]; }); want('yumi', [!!row('Iaijutsu strike: Longbow'), row('Iaijutsu strike: Longbow').dmg, /Precise Shot/.test(fixed()), /Rapid Shot/.test(fixed())], 'true,1d8,true,true');
    make(12, ['Gunblade Duelist'], () => { C.attacks = [{ weapon: '+1 sword cane pistol', hand: 'one', abil: 'Dex', dmgAbil: 'none' }]; }); { const r = row('Iaijutsu strike: +1 sword cane pistol'); want('gunblade', [r && r.dmg.split(' ')[0], r && r.crit, L().resolve, offered('tech', 9).includes('bullet slash')], '1d6,x2,false,true'); }
    make(12, ['Soul Blade'], () => pick('blade', 1, 'Katana')); want('soul blade', [L().blade.enh, L().blade.int, L().blade.ego, L().blade.strike, row('Katana').its[0], fixed()], '3,15,14,3,18,Quick Draw,Alertness');
    make(12, ['Soul Blade'], () => { pick('blade', 1, 'Katana'); C.attacks[0].weapon = '+2 katana'; }); want('enhancement does not stack', row('+2 katana').its[0], 18);
    make(12, ['Yojimbo']); want('yojimbo', [L().challenge, L().guard.temp, L().guard.dr, !!L().banner], '6,15,6,false');
    make(12, ['Ronin']); want('ronin', [L().challenge, fixed().includes('Greater Dirty Trick'), /cannot issue a challenge/.test(titles()), offered('grace', 10).includes('fast stealth')], '0,true,true,true'); make(12, ['Ronin', ALT('Weapon Training')]); want('ronin who swapped it', /cannot issue a challenge/.test(titles()), false);
    make(12, ['Steed Lord']); want('steed lord', [slots('mount').length, lsKiaiArts(12).some(r => /Duty/.test(r.n)), lsKiaiArts(12).length], '1,false,6'); C.comp = Object.assign(C.comp || {}, { kind: 'Horse' }); R = calc(); want('mount block', !!(R.comp && !R.comp.none), true);
    make(12, ['Ancestral Inheritor']); quickPicks(); R = calc(); { const p = R.pets[LS]; want('guardian', [p.pet, p.form.n, p.hd, p.attacks.length, evoSpent(LS) <= evoPool(LS, 12), evoPool(LS, 12)], 'eidolon,Biped,9,0,true,16'); }
    evoRows(LS).push({ n: 'Bite', c: '', cost: '' }); R = calc(); want('no natural attacks', /Spiritual guardian: Bite/.test(titles()), true);
    make(12, ['Samurai Spherelord']); want('spheres note', /Spheres of Power/.test(titles()), true);
    make(12); want('normal class has no eidolon', !!(R.pets || {})[LS], false);

    // alternate features
    make(12, [ALT('AC Bonus')]); want('AC bonus', [R.ac.total, armorHeld().size], '18,0'); make(12, [ALT('Armor Proficiencies')]); want('shields for heavy armor', [...armorHeld()].join(), 'light armor,medium armor,buckler,shield,tower shield');
    make(12, [ALT('Weapon Proficiencies')], () => pick('exotic', 1, 'Tetsubo')); want('weapon proficiencies', ['Katana', 'Tetsubo', 'Longbow', 'Dagger'].map(prof), 'true,true,false,true');
    make(12, [ALT('Favored Enemy')], () => { pick('fe', 1, 'Undead'); pick('fe', 5, 'Dragon'); pick('fe', 10, 'Plant'); pick('feInc', 10, 'Dragon'); }); want('favored enemies', L().enemies.map(e => e.v + e.bonus).join(), 'Undead4,Dragon4,Plant2');
    make(10, [ALT('Studied Target')]); want('studied', [L().studied, L().challenge], '3,0'); make(13, [ALT('Weapon Training')], () => pick('weapon', 1, 'Katana')); want('weapon training', [row('Katana').its[0], row('Katana').dmg], '20,1d8 +9');
    make(9, [ALT('Sneak Attack')]); want('sneak attack', [R.sneak.total, slots('tech').length, slots('grace').length], '3,0,2'); make(10, [ALT('Bardic Performance')]); want('performance', [L().perform, slots('grace').length], '25,0');
    make(12, [ALT('Rogue Talents')]); want('rogue talents', [at('rogue'), offered('rogue', 6).includes('crippling strike'), lsRogueTalents().some(r => /sneak attack/i.test(r.text))], '2,6,10,false,false'); make(12, [ALT('Shifter Aspects')]); want('aspects', at('aspect'), '2,6,10');
    make(19, [ALT('Bonus Feats')]); want('bonus feats', featSlots().filter(s => /^Legendary.*bonus feat$/.test(s.why)).map(s => s.lvl).join(), '3,7,11,15,19'); make(19, [ALT('Bonus Feats'), 'Steed Lord']); want('with a steed', [featSlots().filter(s => /^Legendary.*bonus feat$/.test(s.why)).map(s => s.lvl).join(), archConflicts(C.archetypes).length], '3,11,19,0');
    make(12, [ALT('Elemental Focus')], () => pick('element', 3, 'Fire')); want('elemental', [at('wild'), offered('wild', 11).length > 5, offered('wild', 11).some(x => /^basic/.test(x))], '3,7,11,true,false');
    for (const [magic, l, cl, spont] of [['Ranger', 12, 9, false], ['Bloodrager', 12, 12, true]]) { make(l, [ALT('Spellcasting')], () => pick('magic', 3, magic)); const K = R.casters[0]; want(`spells like a ${magic}`, [R.casters.length, K && K.SB.cast, K && K.cl, K && !!K.SB.spont, slots('cantrip').length], [1, 'Cha', cl, spont, 3]); }
    make(3, [ALT('Spellcasting')], () => pick('magic', 3, 'Ranger')); want('cantrips from level 3', offered('cantrip', 3).includes('guidance'), true);
    make(12, [ALT('Combat Training')]); want('combat training', [R.attacks.length, slots('tech').length, /Spheres of Might/.test(titles())], '1,0,true');

    // which combine
    const clash = (...l) => archConflicts(l).map(c => `${c.hard.length > 0}/${c.noParse}`).join(); want('finesse and yumi', clash('Yumi Sniper', ALT("Samurai's Finesse")), ''); want('finesse and skirmisher', clash(ALT("Skirmisher's Strike"), ALT("Samurai's Finesse")), ''); want('yumi and skirmisher', clash('Yumi Sniper', ALT("Skirmisher's Strike")), 'true/false');
    want('two for challenge', clash(ALT('Favored Enemy'), 'Oni Warrior'), 'true/false'); want('unrelated ones', clash(ALT('Favored Enemy'), ALT('Rogue Talents')), ''); want('paizo ones still ask', archConflicts(['Two-Handed Fighter', 'Archer']).length, 1);

    // labels, Gambit, texts
    make(12); want('labelled third-party', openItems(R).filter(o => o.label === 'THIRD-PARTY' && /third-party class/.test(o.title)).length, 1); want('grace levels', /two sets of levels/.test(titles()), true); C.gambit = true; R = calc(); want('Gambit rule R0002', /third-party content \(R0002\)/.test(titles()) && openItems(R).some(o => /Legendary Samurai \(class\)/.test(o.body)), true); C.gambit = false;
    for (const f of ['Blind Warrior', 'Extra Iaijutsu Technique', 'Iaijutsu Expert', 'Legacy Weapon', 'Scholarly Samurai', 'Wizened Samurai']) want(`feat ${f}`, !!(findFeat(f) || {}).text && findFeat(f).tags.includes('third-party'), true);
    // every archetype, all tabs, the sheet, quick picks, level 1, 7, 13, 20
    const tabs = Object.keys(VIEWS);
    for (const a of ['', ...D.archetypes.filter(x => x.cls === lc(LS)).map(x => x.n)]) for (const l of [1, 7, 13, 20]) try {
      make(l, a ? [a] : []); quickPicks(); R = calc(); const O = openItems(R); for (const t of tabs) VIEWS[t](R, O); const page = sheetHtml(R) + JSON.stringify([r20CommunityDoc(R), r20OfficialDoc(R), foundryActorDoc(R)]); if (l === 13 && !a) want('kiai arts and strike on the sheet', /Follow My Lead/.test(page) && /Iaijutsu strike: Katana/.test(page), true); const again = fromSaved(JSON.parse(JSON.stringify(C))); want(`${a} ${l}: save and open`, JSON.stringify(again.choices), JSON.stringify(C.choices));
      const left = choiceSlots(LS, l).filter(s => !s.sp.optional && !choiceVal(s)).map(s => s.path); want(`${a || 'no archetype'} ${l}: picks made`, left.join(), ''); want(`${a} ${l}: picks legal`, openItems(R).filter(o => o.bad && /^(copt|evo|ls:evo)/.test(o.id)).map(o => o.title).join(), '');
      n++; const html = JSON.stringify([CLASS_RULES[LS].classCard(R, l), CLASS_RULES[LS].sheetNotes(R, l), CLASS_RULES[LS].sheetBoxes(R), R.attacks.map(x => [x.label, x.dmg, x.a.note || ''])]); if (/undefined|NaN|\[object|null/.test(html)) fails.push(`${a} ${l}: broken text ${(/.{40}(undefined|NaN|\[object|null).{20}/.exec(html) || [html.slice(0, 80)])[0]}`);
    } catch (e) { fails.push(`${a} ${l}: ${String(e.stack).slice(0, 300)}`); }
    // multiclass
    make(8, [], () => { for (const l of [5, 6, 7, 8]) C.classLevels[l] = 'Fighter'; if (Array.isArray(C.classLevels)) C.classLevels = C.classLevels.map((c, i) => i < 4 ? LS : 'Fighter'); }); want('level 4 samurai, 4 fighter', [levelsIn(LS), L().challenge, L().dc], '4,4,15');
    return { fails, n };
  });
  console.log(`${out.n - out.fails.length}/${out.n} checks pass`); out.fails.forEach(f => console.log('FAIL', f)); errors.forEach(e => console.log('ERROR', e));
  await browser.close(); process.exit(out.fails.length || errors.length ? 1 : 0);
})();
