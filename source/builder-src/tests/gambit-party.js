// Characters of the Gambit table with everything of the house rules at once: greater shade, character profile, Pocket Infuser,
// ritual paths, languages, skinshaper, headband and the rest. 1: the numbers, worked out here a second time from the rules and compared with the builder's. 2: random odd ones
// (weird-maker.js) through every tab, the sheet, Play, saving, levels 1 to 20, the exports and Roll20, each opened again in a new page.
// Usage: node tests/gambit-party.js "<page.html>" [--count=12] [--from=1] [--part=1/4]
const path = require('path'), fs = require('fs');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
const opt = (k, d) => (process.argv.find(a => a.startsWith(`--${k}=`)) || `=${d}`).split('=')[1];
const url = 'file://' + path.resolve(process.argv[2]), [part, parts] = opt('part', '1/1').split('/').map(Number), from = +opt('from', 1), count = +opt('count', 12);
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }), page = await browser.newPage({ viewport: { width: 1400, height: 900 } });
  const fails = []; let errors = [], n = 0; page.on('pageerror', e => errors.push(String(e.stack || e).slice(0, 400)));
  const want = (what, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${what}: got ${got}, want ${exp}`); };
  await page.goto(url); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));

  if (part === 1) for (const [what, got, exp] of await page.evaluate(() => {
    const out = [], GS = 'Greater Shade', TWO = '+2 to Two Ability Scores', WEAK = 'Soul Purpose (weak skills)', half = x => Math.floor(x / 2), m = x => Math.floor((x - 10) / 2);
    // hit die, good saves, base attack per level (Core Rulebook, Advanced Player's Guide, Ultimate Magic, Advanced Class Guide, Unchained)
    const T = { Fighter: [10, 'fort', 1], Wizard: [6, 'will', .5], Cleric: [8, 'fort will', .75], Rogue: [8, 'ref', .75], Magus: [8, 'fort will', .75], Ranger: [10, 'fort ref', 1], Witch: [6, 'will', .5], Bard: [8, 'ref will', .75], Oracle: [8, 'will', .75], Druid: [8, 'fort will', .75] };
    const pt = Object.fromEntries(ABIL.map((a, i) => [a, [14, 13, 12, 15, 10, 8][i]])), up = ['Dex', 'Cha'], good = ['Stealth', 'Perception'], bad = ['Swim', 'Bluff'], worn = ['Fly', 'Climb'];
    for (const [cls, [hd, saves, bab]] of Object.entries(T)) for (const L of [1, 4, 9, 13, 20]) for (const profile of profileList()) {
      C = blankFor(cls); C.gambit = true; C.level = L; C.classLevels = Array(20).fill(cls); C.increases = {}; C.fcb = {}; C.traits = []; C.feats = {}; C.alignment = 'N'; Object.assign(C.pointBuy, pt); C.hpView = 'raw';
      Object.assign(C.race, { mode: 'standard', std: GS, name: GS, alts: [], picks: { [TWO]: up, 'Soul Purpose': good, [WEAK]: bad } }); ensureLevels(); useClass(cls); C.skills = { Stealth: L, Swim: 1, Linguistics: L }; C.languages = [SIGN_LANGUAGE];
      C.gear = [{ item: 'Headband of Vast Intelligence +4', effects: 'Int enhancement +4', market: 16000, how: 'bought', note: '' }, { item: 'Cloak of Resistance +2', effects: 'saves resistance +2', market: 4000, how: 'bought', note: '' }]; C.headband = worn; hbSync(); hbToggle('gambit-aromatic-pocket-infuser', true); C.gear[2].holds = 'Haste'; profileChoose(profile.id); profileSync(); R = calc();
      const id = `${cls} ${L}, ${profile.name}`, add = (w, got, exp) => out.push([`${id}: ${w}`, got, exp]), S = { ...pt }; for (const a of up) S[a] += 2; S.Int += 4; const M = Object.fromEntries(ABIL.map(a => [a, m(S[a])]));
      add('scores', ABIL.map(a => R.abil[a].total), ABIL.map(a => S[a])); add('base attack', R.bab, Math.floor(L * bab)); add('hit points', R.hp.raw, hd + (L - 1) * half(hd + 1) + M.Con * L);
      for (const [s, a] of [['fort', 'Con'], ['ref', 'Dex'], ['will', 'Wis']]) if (cls !== 'Druid') add(s, R.save[s].total, (saves.includes(s) ? 2 + half(L) : Math.floor(L / 3)) + M[a] + 2);
      add('CMD', R.cmd.total, 10 + Math.floor(L * bab) + M.Str + M.Dex + (cls === 'Monk' ? 1 : 0)); add('initiative', R.init.total, M.Dex);
      const cs = n => good.includes(n) || (!bad.includes(n) && isClassSkill(n)); add('class skills of the race', [...good, ...bad].map(isClassSkill), [true, true, false, false]);
      const own = { Rogue: {}, Bard: {} }[cls] || {}; add('Stealth', R.skill.Stealth.total, L + 3 + 2 + M.Dex); add('Swim', R.skill.Swim.total, 1 - 4 + M.Str); add('Bluff', R.skill.Bluff.total, -4 + M.Cha); add('Perception', R.skill.Perception.total, 2 + M.Wis);
      for (const k of worn) add(k + ' (headband)', R.skill[k].total, L + (cs(k) ? 3 : 0) + M[k === 'Fly' ? 'Dex' : 'Str']);
      add('immunities', ['immune:poison', 'immune:disease'].every(t => collectEffects().some(e => e.t === t)), true); add("the profile's powers", C.powers.map(p => p.id).sort(), profile.powers.map(p => p.id).sort());
      add('gold spent', R.wealth.paid, 16000 + 4000 + 6000); add('Infuser', resourcesOf(R).filter(r => r.item === 'Aromatic Pocket Infuser').map(r => [r.v, /holds Haste: 1 round/.test(r.note)].join()).join(';'), '3,true');
      const [air, other] = soulKinds().map(e => e.id), lv = L % 11; C.souls = cleanSouls({ paths: [{ kind: air, level: lv }, { kind: other, level: 0 }], jars: 2, slots: [[air, other, other, ''], [air, '', '', ''], [air, air, air, air]] }); // jar 3 isn't there: 2 of 4 count
      const next = ritualNext(C.souls.paths[0]), first = ritualNext(C.souls.paths[1]); add('next ritual', lv === 10 ? next : [next.cost, next.major, next.own, next.stored, next.need].join(), lv === 10 ? null : [3 + lv, (lv + 1) % 3 === 0, 2, 4, Math.max(0, lv - 1)].join()); add('first ritual of the other path', [first.cost, first.own, first.need].join(), '3,2,0');
      const G = languagesNow(); add('languages', [G.total, G.open, hasLang(G.known, 'Common'), hasLang(G.known, SIGN_LANGUAGE)], [1 + (cls === 'Druid' ? 1 : 0) + m(pt.Int) + (M.Int - m(pt.Int)) + L, m(pt.Int) + (M.Int - m(pt.Int)) + L - 1, true, true]);
      if (L === 9) { fillLanguages(); add('languages filled', [languagesNow().open, languagesNow().extra.length], [0, 0]); }
      add('nothing unreadable', R.bad.map(b => b.src + ': ' + b.bad), ''); const a = JSON.stringify([R.hp, R.ac.total, R.skill.Fly.total, R.save.fort.total]); C = readSaved(JSON.stringify(C)); useClass(C.cls, C.guide); R = calc(); add('saved and opened', JSON.stringify([R.hp, R.ac.total, R.skill.Fly.total, R.save.fort.total]), a);
    }
    out.push(['a greater shade is no shape for others', skinShapes().some(x => x.n === GS), false]);
    // the skinshaper of the house rules: a greater shade's own body, untyped bonuses on top of a headband, one pick a step
    for (const L of [4, 6, 8, 10, 12, 14, 16, 18, 20]) for (const profile of profileList()) for (const size of ['Small', 'Medium']) {
      C = blankFor('Druid'); C.gambit = true; C.level = L; C.classLevels = Array(20).fill('Druid'); C.archetypes = ['Skinshaper']; C.increases = {}; C.fcb = {}; C.traits = []; C.feats = {}; Object.assign(C.pointBuy, pt);
      Object.assign(C.race, { mode: 'standard', std: GS, name: GS, alts: [], picks: { [TWO]: up, 'Soul Purpose': good, [WEAK]: bad } }); ensureLevels(); useClass('Druid'); C.skills = { Stealth: L }; C.gear = [{ item: 'Headband of Inspired Wisdom +4', effects: 'Wis enhancement +4', market: 16000, how: 'bought', note: '' }];
      C.skin = { abil: { 6: 'Wis', 10: 'Wis', 14: 'Dex', 18: 'Con' }, size, base: { dark: true, low: false, scent: true, swim: true }, pick: { 8: 'climb', 12: 'stability', 16: 'Stealth' } }; C.languages = [SIGN_LANGUAGE]; hbSync(); hbToggle('gambit-aromatic-pocket-infuser', true); profileChoose(profile.id); profileSync(); R = calc();
      const F = wildChoice(R), X = R, id = `Skinshaper ${L}, ${profile.name}, ${size}`, add = (w, got, exp) => out.push([`${id}: ${w}`, got, exp]), small = size === 'Small'; add('always on', JSON.stringify(inForm(F.form).abil), JSON.stringify(X.abil)); R = inForm(false); // X: the character, R: without the form
      const S = { ...pt, Dex: pt.Dex + 2, Cha: pt.Cha + 2, Wis: pt.Wis + 4 }; add('scores before', ABIL.map(a => R.abil[a].total), ABIL.map(a => S[a])); S[small ? 'Dex' : 'Str'] += 2; S.Wis += L >= 10 ? 4 : L >= 6 ? 2 : 0; if (L >= 14) S.Dex += 2; if (L >= 18) S.Con += 2;
      add('scores in the shape', ABIL.map(a => X.abil[a].total), ABIL.map(a => S[a])); add('hit points in the shape', X.hp.main - R.hp.main, L * (m(S.Con) - m(pt.Con)));
      add('Stealth', X.skill.Stealth.total, L + 3 + (L >= 16 ? 4 : 2) + m(S.Dex) + (small ? 4 : 0)) /* two racial bonuses: the higher one counts */; add('armor class', X.ac.total, 10 + m(S.Dex) + (small ? 1 : 0)); add('will', X.save.will.total - R.save.will.total, m(S.Wis) - m(pt.Wis + 4));
      add('climb, swim, no flight', ['climb', 'swim', 'fly'].map(k => (X.moves.find(v => v.mode === k) || {}).ft || 0), [L >= 8 ? 60 : 0, 30, 0]); add('stability', F.form.gives.includes('stability'), L >= 12); add('uses', R.wildShape, L >= 20 ? 'at will' : Math.floor((L - 2) / 2));
      add('languages', languagesNow().total, 1 + 1 + m(pt.Int)); add('without the form', R.abil.Wis.total, pt.Wis + 4);
      const show = () => JSON.stringify([C.skin, inForm(wildChoice(R).form).ac.total, languagesKnown(), C.powers.map(p => p.id)]), a = show(); C = readSaved(JSON.stringify(C)); useClass(C.cls, C.guide); R = calc(); add('saved and opened', show(), a);
      if (L % 8 === 4) { let err = ''; for (const f of [() => sheetHtml(R), () => foundryActorDoc(R), () => r20OfficialAttrs(R)]) try { if (!/Sign Language/.test(JSON.stringify(f()))) err += 'no Sign Language in ' + f + '; '; } catch (e) { err += e.message; } try { if (foundryCreatureDocs(R).some(d => /Skinshaping/.test(d.name))) err += 'the shape is a creature of its own; '; } catch (e) { err += e.message; } add('sheet and exports', err, ''); }
    }
    return out;
  })) want(what, got, exp);

  await page.evaluate(fs.readFileSync(path.join(__dirname, 'weird-maker.js'), 'utf8')); const info = new Map(); let made = 0;
  for (let i = from + part - 1; i < from + count; i += parts) {
    errors = []; const r = await page.evaluate(i => WEIRD.run(i, 'gambit'), i); made++; for (const l of r.log) if (/^INFO/.test(l.kind)) info.set(l.kind, (info.get(l.kind) || 0) + 1); else fails.push(`${r.id}\n     ${l.kind}: ${l.msg}`);
    const ctx = await browser.newContext(), again = await ctx.newPage(); again.on('pageerror', e => errors.push('opened again: ' + String(e.stack || e).slice(0, 400)));
    await again.addInitScript(c => localStorage.setItem('pf1-builder-v2', c), r.C); await again.goto(url); await again.waitForFunction(() => document.getElementById('view').innerHTML).catch(() => {});
    const look = '[C.name, localStorage.getItem("pf1-builder-held") || "", R.hp.main, R.ac.total, R.save.will.total, C.powers.length, (C.profile || {}).id, R.wealth.paid, JSON.stringify([C.souls, C.skin, languagesKnown()]), C.gear.map(g => g.holds || "").join("/")].join()';
    const here = await page.evaluate(([c, look]) => { const kept = C; C = readSaved(c); useClass(C.cls, C.guide); R = calc(); R = calc(); const x = eval(look); C = kept; R = calc(); return x; }, [r.C, look]);
    want(`${r.id}\n     opened again`, await again.evaluate(look => eval(look), look).catch(e => String(e)), here); await ctx.close(); for (const e of errors) fails.push(`${r.id}\n     PAGE: ${e}`);
  }
  for (const f of fails.slice(0, 60)) console.log('FAIL', f); if (info.size) console.log([...info].map(([k, v]) => `${k}: ${v}`).join(', '));
  console.log(`gambit-party: ${n} checks, ${made} random characters, ${fails.length} failed`); await browser.close(); process.exit(fails.length ? 1 : 0);
})();
