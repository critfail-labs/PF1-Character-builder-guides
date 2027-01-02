// Every spell opens its description wherever a character's spells are shown, however its name is written (v0.45): on the
// Spells tab, the sheet, in Play mode's data, the tactics and the exports. Usage: node tests/spell-names.js <page>.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const none = (label, list) => want(label, [...new Set(list)].slice(0, 12).join('; '), '');
    hideStartBar();

    /* the lookup */
    const at = s => { const p = spellParts(s); return `${p.sp ? p.sp.n : '-'}|${p.tag}`; };
    want('plain', at('Fireball'), 'Fireball|'); want('metamagic', at('fireball (quickened)'), 'Fireball| (quickened)'); want('brackets of its own', at('Burning Arc (Hidden Sultanate)'), 'Burning Arc (Hidden Sultanate)|');
    want('both', at('Burning Arc (Hidden Sultanate) (extended)'), 'Burning Arc (Hidden Sultanate)| (extended)'); want('word order', at('lesser restoration'), 'Restoration, Lesser|'); want('unknown', at('No Such Spell (x)'), '-| (x)');
    for (const kind of ['Summon Monster', "Summon Nature's Ally"]) ROMAN.slice(1, 10).forEach((r, i) => {
      want(`${kind} ${r}`, at(`${kind} ${r}`), `${kind} ${r}|`); want(`${kind} ${r}, as written in the files`, at(`${kind} ${i + 1} (${kind} ${r})`), `${kind} ${r}|`); });
    none('every spell finds itself', D.spells.filter(s => !spellNamed(s.n) || lc(spellNamed(s.n).n) !== lc(s.n)).map(s => s.n));

    /* every spell of every list, on the Spells tab and the sheet, with and without a tag */
    const opens = el => { showRule(''); el.click(); const h = document.querySelector('#modal, dialog[open], .modal'); return !!spellNamed(el.dataset.spell) && ruleHtml(spellNamed(el.dataset.spell), 'spell').length > 80 && (!h || h.textContent.trim().length > 40); };
    const seen = new Set();
    for (const cls of Object.keys(D.classes).filter(c => D.classes[c].cast)) {
      C = blankFor(cls); C.level = 20; for (const a of Object.keys(C.pointBuy)) C.pointBuy[a] = 18; ensureLevels(); render(); const K = (R.casterCalc || [])[0]; if (!K) continue;
      withCaster(K, () => { const b = spellBook(); for (const s of Object.keys(K.spd).map(Number)) b[s] = listSpells(s).filter(x => { const k = lc(x.n); if (seen.has(k)) return false; seen.add(k); return true; }).map((x, i) => x.n + (i % 7 ? '' : ' (extended)')); });
      const all = Object.values(C[K.SB.spont ? K.store.spells : K.store.prepared]).flat(); if (!all.length) continue;
      tab = 'spells'; render(); const v = document.getElementById('view');
      none(`${cls}: not found on the Spells tab`, [...v.querySelectorAll('.chip,.slotrow')].filter(x => /not found/.test(x.textContent)).map(x => x.textContent));
      const shown = new Set([...v.querySelectorAll(':is(.chip,.slotrow) [data-spell]')].map(x => lc(spellNamed(x.dataset.spell).n))); none(`${cls}: without a link there`, all.filter(x => !shown.has(lc(spellNamed(x).n))));
      const onSheet = new Set([...new DOMParser().parseFromString(withCaster(K, () => sheetSpells(K)), 'text/html').querySelectorAll('[data-spell]')].map(x => (spellNamed(x.dataset.spell) || {}).n)); none(`${cls}: without a link on the sheet`, all.filter(x => !onSheet.has(spellNamed(x).n)));
      const inPlay = new Set([...new DOMParser().parseFromString(VIEWS.play(R), 'text/html').querySelectorAll('[data-spell]')].map(x => (spellNamed(x.dataset.spell) || {}).n)); none(`${cls}: without a link in Play`, Object.entries(bookWithBonus(K)).filter(([s]) => +s && typeof K.spd[s].total === 'number').flatMap(x => x[1]).filter(x => !inPlay.has(spellNamed(x).n)));
      none(`${cls}: no description in the exports`, r20AllSpells(R).filter(x => !x.info.desc || !x.info.school).map(x => x.info.name).filter(x => (spellNamed(x) || {}).sch));
    }
    none('spells on no list', D.spells.filter(s => !seen.has(lc(s.n)) && !Object.keys(s.lv || {}).length && !spellNamed(s.n)).map(s => s.n));

    /* spells the rules give: bloodlines, domains, archetypes, and what the quick fill picks for each class */
    const given = [], walk = (o, at) => { if (!o || typeof o !== 'object') return; if (o.sp && typeof o.sp === 'object' && o.n) for (const [s, x] of Object.entries(o.sp)) if (/^\d$/.test(s) && typeof x === 'string' && !spellNamed(x)) given.push(`${o.n}: ${x}`);
      for (const [k, v] of Object.entries(o)) if (at < 6) walk(v, at + 1); };
    walk(D, 0); walk(CLASS_CHOICES, 0); none('mysteries, patrons, spirits, archetypes', given); 
    none('sorcerer bloodlines', D.options.bloodline.flatMap(r => Object.values(readBloodline(r).spells).filter(x => !spellNamed(x)).map(x => `${r.n}: ${x}`)));
    none('domains', D.domains.flatMap(r => Object.values(domainSpellsOf(r)).filter(x => !spellNamed(x)).map(x => `${r.n}: ${x}`)));
    none('sorcerer bloodlines with a level missing', D.options.bloodline.filter(r => Object.keys(readBloodline(r).spells).length !== 9).map(r => r.n)); none('domains with a level missing', D.domains.filter(r => ![6, 9].includes(Object.keys(domainSpellsOf(r)).length)).map(r => r.n + ' ' + Object.keys(domainSpellsOf(r)).length));
    want('a limit stays', readBloodline(optFind('bloodline', 'Elemental Bloodline')).spells[8], 'Summon Monster VIII (elementals only)'); want('misprints', [readBloodline(optFind('bloodline', 'Aquatic Bloodline')).spells[2], domainSpellsOf(domainRec('Souls Subdomain'))[6]].join(), 'Slipstream,Antilife Shell');
    none('archetype spells', ARCH_SPELLS.flatMap(r => [...Object.values(r.add || {}).flatMap(x => x.split(', ')), ...(r.known || []).flatMap(x => x[2].split(', '))]).filter(x => !spellNamed(x)));
    for (const cls of Object.keys(D.classes).filter(c => D.classes[c].cast)) { C = blankFor(cls); C.level = 20; for (const a of Object.keys(C.pointBuy)) C.pointBuy[a] = 18; ensureLevels(); render(); quickSpells(); tab = 'spells'; render();
      const v = document.getElementById('view'); none(`${cls}: quick fill, not found`, [...v.querySelectorAll('.chip,.slotrow')].filter(x => /not found/.test(x.textContent)).map(x => x.textContent)); }
    C = blankFor('Wizard'); C.level = 9; ensureLevels(); C.prepared = { 5: ['Summon Monster V'] }; tab = 'spells'; render();
    const link = document.querySelector('#view :is(.chip,.slotrow) [data-spell]'); want('a click opens it', opens(link), true);

    /* a character saved before */
    const old = fromSaved({ cls: 'Wizard', level: 20, rev: 44, prepared: { 5: ['Summon Monster 5 (Summon Monster V)', 'Teleport', 'My Own Spell'], 7: ['Summon Monster 5 (Summon Monster V) (extended)'] } });
    want('old names', Object.values(old.prepared).flat().join('; '), 'Summon Monster V; Teleport; My Own Spell; Summon Monster V (extended)');
    return { n, fails };
  });
  for (const f of out.fails) console.log('FAIL', f); for (const e of errors) console.log('FAIL page error', e);
  console.log(`spell-names: ${out.n} checks; ${out.fails.length + errors.length} failures`); await browser.close(); process.exit(out.fails.length + errors.length ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
