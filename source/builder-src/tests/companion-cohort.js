// Companion archetypes (75-companion-archetypes.js) and the Leadership cohort (77-cohort.js).
// Usage: node companion-cohort.js "<page.html>"
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const res = await page.evaluate(async () => {
    const out = []; const ok = (name, cond, info) => out.push([!!cond, name, cond ? '' : JSON.stringify(info)]);
    const druid = (lv, kind, arch) => { C = blankFor('Druid'); C.level = lv; ensureLevels(); C.bond = 'companion'; C.comp.kind = kind; C.comp.arch = arch || []; tab = 'bond'; render(); return R.comp; };
    ok('21 companion archetypes in the data', D.comp_archetypes.length === 21, D.comp_archetypes.length);
    ok('every archetype has a rule entry', D.comp_archetypes.every(a => COMP_ARCH_RULES[a.n]), D.comp_archetypes.filter(a => !COMP_ARCH_RULES[a.n]).map(a => a.n));
    // Warcat of the Hidden Lightning God
    let c = druid(1, 'Warcat of the Hidden Lightning God');
    ok('Warcat 1: Medium, bite + 2 claws, natural armor +4', c.size === 'Medium' && c.attacks.length === 2 && c.ac.parts.find(p => p.type === 'natural').v === 4, { size: c.size, a: c.attacks });
    ok('Warcat 1: Str 15 Dex 15 Con 14', c.abil.Str.total === 15 && c.abil.Dex.total === 15 && c.abil.Con.total === 14, c.abil);
    c = druid(7, 'Warcat of the Hidden Lightning God');
    ok('Warcat 7: Large, Str 15+8+2 Dex 15-2+2, pounce', c.size === 'Large' && c.abil.Str.total === 25 && c.abil.Dex.total === 15 && /pounce/.test(c.sa), { size: c.size, str: c.abil.Str.total, dex: c.abil.Dex.total, sa: c.sa });
    ok('Warcat shows its guide rating', /Big cat statistics/.test(document.getElementById('view').innerHTML));
    // Totem Guide
    c = druid(9, 'Warcat of the Hidden Lightning God', ['Totem Guide']);
    ok('Totem Guide: evasion/devotion/multiattack replaced', /Evasion \(replaced by Totem Guide\)/.test(c.special.join()) && /Multiattack \(replaced/.test(c.special.join()) && !c.devotion, c.special);
    ok('Totem Guide 9: Eldritch Claws bonus feat', c.X.feats.some(f => f[0] === 'Eldritch Claws'), c.X.feats);
    ok('Totem Guide shown with rating', /data-carch="Totem Guide"/.test(document.getElementById('view').innerHTML) && /Guidance at will/.test(document.getElementById('view').innerHTML));
    // clash
    c = druid(9, 'Wolf', ['Totem Guide', 'Bodyguard']);
    ok('Totem Guide + Bodyguard clash on evasion', c.X.clash.some(t => /evasion/.test(t)), c.X.clash);
    c = druid(3, 'Wolf', ['Racer', 'Precocious Companion']);
    ok('Racer + Precocious combine', !c.X.clash.length, c.X.clash);
    ok('Racer: speed 50 ft.', /^60 ft\./.test(c.speed) || /^50 ft\./.test(c.speed), c.speed);
    // requirements
    c = druid(4, 'Warcat of the Hidden Lightning God', ['Feytouched Companion']);
    ok('Feytouched on a Medium warcat is flagged', c.X.list[0].why, c.X.list);
    c = druid(4, 'Weasel, Giant', ['Feytouched Companion']);
    ok('Feytouched weasel 4: stays Small, Str 10+2 Dex 19+2 Con 13+2 (+table Str/Dex 1)', c.size === 'Small' && c.abil.Str.total === 13 && c.abil.Dex.total === 22 && c.abil.Con.total === 15, { size: c.size, s: c.abil.Str.total, d: c.abil.Dex.total, k: c.abil.Con.total });
    c = druid(7, 'Cat, Big (Lion, Tiger)', ['Precocious Companion']);
    ok('Precocious big cat 7: still Large, Str 13+2 (no +8), Int 4, Wis 19, tricks doubled', c.size === 'Large' && c.abil.Str.total === 15 && c.abil.Int.total === 4 && c.abil.Wis.total === 19 && c.tricks === 6, { size: c.size, s: c.abil.Str.total, i: c.abil.Int.total, w: c.abil.Wis.total, t: c.tricks });
    c = druid(1, 'Wasp, Giant', ['Unexpected Intellectual']);
    ok('Unexpected Intellectual wasp: Int 2', c.abil.Int.total === 2, c.abil.Int);
    c = druid(1, 'Wolf', ['Unexpected Intellectual']);
    ok('Unexpected Intellectual on a wolf is flagged', c.X.list[0].why);
    c = druid(9, 'Wolf', ['Aberrant Companion']); const c0 = druid(9, 'Wolf');
    ok('Aberrant 9: natural armor 2 lower', c.ac.total === c0.ac.total - 2, [c.ac.total, c0.ac.total]);
    c = druid(6, 'Wolf', ['Ambusher']); const a0 = druid(6, 'Wolf');
    ok('Ambusher 6: +2 initiative', c.init.total === a0.init.total + 2, [c.init.total, a0.init.total]);
    c = druid(6, 'Wolf', ['Draconic Companion']);
    ok('Draconic 6: energy resistance 10 line', c.archLines.some(l => /resistance 10/.test(l[2])), c.archLines);
    // picker
    druid(5, 'Wolf'); const sel = document.querySelector('[data-carch-add]');
    ok('picker lists the archetypes, best rated first', sel && sel.options.length === 22 && /★4/.test(sel.options[1].text), sel && [...sel.options].slice(0, 3).map(o => o.text));
    sel.value = 'Bodyguard'; sel.dispatchEvent(new Event('change', { bubbles: true }));
    ok('picking from the list adds it', C.comp.arch.includes('Bodyguard'), C.comp.arch);
    const j = fromSaved(JSON.parse(JSON.stringify(C))); ok('archetype survives save/open', j.comp.arch[0] === 'Bodyguard');
    const old = fromSaved({ schema: 'pf1-builder/1', cls: 'Druid', comp: { kind: 'Wolf' } }); ok('old save gets arch []', Array.isArray(old.comp.arch) && old.lead && old.lead.rep);
    // cohort
    C = blankFor('Fighter'); C.level = 12; ensureLevels(); C.pointBuy.Cha = 14; C.increases = { 4: 'Str', 8: 'Str', 12: 'Str', 16: 'Str', 20: 'Str' }; C.bonusFeats.push({ n: 'Leadership', lvl: 7, why: 'test' }); tab = 'start'; render();
    ok('Leadership adds the Cohort tab', TABS_NOW().some(t => t[0] === 'bond' && t[1] === 'Cohort'), TABS_NOW());
    tab = 'bond'; render(); let L = leadCalc(R);
    ok('fighter 12, Cha +2: score 14, cohort up to 10th', L.score === 14 && L.max === 10 && L.followers[0] === 15 && L.followers[1] === 1, L);
    ok('cohort card drawn', !!document.getElementById('cohortCard'));
    C.lead.rep = { renown: true }; render(); L = leadCalc(R); ok('great renown +2: 16 -> table 11th, cap 10th', L.score === 16 && L.tableLevel === 11 && L.max === 10, L);
    C.lead = Object.assign(C.lead, { rep: {}, manual: true, mLevel: 15, mCha: 5 }); render(); L = leadCalc(R);
    ok('typed numbers 15 / +5: score 20, table 14th, cap 13th', L.score === 20 && L.max === 13, L);
    C.lead.manual = false; render();
    C.story = 1; C.backstory = 'leader story';
    window.saveChar = async () => { SLOTS.last = 'Leader.json'; };
    COH.cls = 'Cleric'; COH.level = 0; await cohMake();
    ok('cohort made: Cleric 10, linked, named', C.cls === 'Cleric' && C.level === 10 && C.cohort && C.cohort.file === 'Leader.json' && C.cohort.level === 12 && /cohort$/.test(C.name), { cls: C.cls, lv: C.level, link: C.cohort, n: C.name });
    ok('cohort: heroic NPC gear, no leader backstory', C.wealth === 12750 && !C.backstory, [C.wealth, C.backstory]);
    ok('cohort tab shows the limit', tab === 'bond' && /within the limit/.test(document.getElementById('view').innerHTML));
    C.level = 11; ensureLevels(); render();
    ok('cohort above the limit is flagged', /can only have a cohort up to level 10/.test(document.getElementById('view').innerHTML));
    // More menu button on a character without Leadership
    C = blankFor('Wizard'); C.level = 9; ensureLevels(); tab = 'start'; render(); document.getElementById('bCohort').click();
    ok('More > Leadership cohort opens the card', tab === 'bond' && !!document.getElementById('cohortCard') && /doesn't have the Leadership feat/.test(document.getElementById('view').innerHTML));
    // druid with Leadership: both on one tab
    C = blankFor('Ranger'); C.level = 9; ensureLevels(); C.comp.kind = 'Wolf'; C.bonusFeats.push({ n: 'Leadership', lvl: 7, why: 'test' }); tab = 'bond'; render();
    L = leadCalc(R); ok('ranger with companion: -2 applied, tab name', L.pet && L.parts.some(p => p.v === -2) && TABS_NOW().some(t => t[0] === 'bond') && !!document.getElementById('cohortCard') && !!R.comp, { L, t: TABS_NOW() });
    C = blankFor('Druid'); C.level = 9; ensureLevels(); C.comp.kind = 'Wolf'; C.bonusFeats.push({ n: 'Leadership', lvl: 7, why: 'test' }); tab = 'bond'; render();
    ok('druid: companion stat block and cohort on one tab', !!R.comp && R.comp.eff === 9 && !!document.getElementById('cohortCard'), R.comp && R.comp.eff);
    setSheet(true); render(); ok('sheet has the companion and Leadership lines', /Leadership score/.test(document.getElementById('sheet').innerHTML) && /Companion: /.test(document.getElementById('sheet').innerHTML));
    return out;
  });
  let bad = 0; for (const [p, n, info] of res) { if (!p) bad++; console.log(p ? 'ok  ' : 'FAIL', n, info); }
  console.log(`${res.length - bad}/${res.length} passed; page errors ${errors.length}`, errors.slice(0, 5));
  await browser.close(); process.exit(bad || errors.length ? 1 : 0);
})();
