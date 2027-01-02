// Racial traits that grant feats (v0.17): every such trait gives its feat or feat slot on the Feats tab.
// Usage: node tests/race-feats.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1100 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = [], lines = [];
    const slotsOf = () => featSlots().filter(s => /^(race|rf)/.test(s.key));
    const desc = s => s.key + ':' + (s.fixed || (s.allow ? '[' + s.allow.txt + ']' : '[open]')) + '@' + s.lvl;
    // 1. Every feat a table entry names exists in the reference data
    for (const [n, g0] of Object.entries(RACE_FEATS)) for (const g of [].concat(g0)) for (const f of [g.fixed, ...(Array.isArray(g.allow) ? g.allow : [])].filter(Boolean))
      if (!findFeat(f)) fails.push(`${n}: feat "${f}" not in the reference data`);
    // 2. Every racial trait text that grants a feat is in RACE_FEATS or RACE_FEATS_NONE
    // a sentence that grants a feat: "... as a bonus feat", "gain the Psychic Sensitivity feat" (not "replaces the bonus feat trait")
    const GRANT = /[Bb]onus feat|\bgains? the [A-Z][\w' ]+ feat\b/;
    const grants = text => String(text).split(/(?<=\.)\s+/).some(x => GRANT.test(x) && !/\breplace/i.test(x));
    const known = n => !!RACE_FEATS[noApos(n)] || RACE_FEATS_NONE.includes(noApos(n));
    for (const t of D.racial_traits) if (grants(t.text) && !known(t.n)) fails.push(`unlisted standard-race trait: ${t.race} ${t.n}`);
    for (const grp of D.race_builder) if (/(Standard|Advanced|Monstrous) .+ Traits$/.test(grp.n)) {
      const parts = grp.text.split(/\n(?=[A-Z][^\n(]{1,60}? \((?:\d+|Variable)[^)]*\)\s*\n)/);
      for (const p of parts) { const m = /^([A-Z][^\n(]{1,60}?) \(/.exec(p); if (m && (grants(p) || /extra feat/i.test(p)) && !known(m[1])) fails.push(`unlisted race-builder trait: ${m[1]}`); }
    }
    // 3. Custom race: each race-builder trait gives its slots
    const custom = (traits, lvl, dex) => { C = blankFor('Fighter'); C.level = lvl; ensureLevels(); C.race.mode = 'custom'; C.race.traits = traits.map(n => ({ n })); if (dex) C.pointBuy.Dex = dex; return slotsOf().map(desc).join(' '); };
    const want = (label, got, exp) => { lines.push(`${label}: ${got}`); if (got !== exp) fails.push(`${label}: got "${got}", want "${exp}"`); };
    want('Quick Reactions', custom(['Quick Reactions'], 1), 'rfQuickReactions1:Improved Initiative@1');
    want('Nimble Attacks', custom(['Nimble Attacks'], 1), 'rfNimbleAttacks1:Weapon Finesse@1');
    want('Fleet-Footed', custom(['Fleet-Footed'], 1), 'rfFleetFooted1:Run@1');
    want('Grabbing Appendages', custom(['Grabbing Appendages'], 1), 'rfGrabbingAppendages1:Improved Grapple@1');
    want('Hidden Underworld Stalker Dex 12', custom(['Hidden Underworld Stalker'], 1, 12), '');
    want('Hidden Underworld Stalker Dex 14', custom(['Hidden Underworld Stalker'], 1, 14), 'rfDarklandsStalker1:Nimble Moves@1');
    want('Focused Study lvl 8', custom(['Focused Study'], 8), 'rfFocusedStudy1:[Skill Focus: name the skill]@1 rfFocusedStudy8:[Skill Focus: name the skill]@8');
    want('Flexible x2 + Static', custom(['Flexible Bonus Feat', 'Flexible Bonus Feat', 'Static Bonus Feat'], 1), 'race:[open]@1 race1:[open]@1 rfStaticBonusFeat1:[feat with no prerequisites]@1');
    // Quick Reactions counts as having Improved Initiative and shows on the Feats tab as granted
    custom(['Quick Reactions'], 1); want('hasFeat Improved Initiative', String(hasFeat('Improved Initiative')), 'true');
    want('Quick Reactions auto note', rbAuto('Quick Reactions'), 'Improved Initiative as a bonus feat, shown on the Feats tab');
    tab = 'feats'; render(); want('Feats tab row', String([true, false].every(stones => { PREFS.gemFeats = stones; render(); const t = document.getElementById('view').textContent; return (stones ? /Improved Initiative\s*Quick Reactions \(racial trait\)/ : /Quick Reactions \(racial trait\)[\s\S]*Improved Initiative/).test(t); })), 'true');
    // Improved Initiative also typed into a feat slot is flagged (granted already) and doesn't count twice for initiative
    custom(['Quick Reactions'], 1); C.feats.c1 = 'Improved Initiative'; const c1 = featSlots().find(s => s.key === 'c1');
    want('duplicate flagged', checkFeat('Improved Initiative', 1, c1).bad.join(';'), 'Already granted by Quick Reactions (racial trait): pick another feat here');
    // Static Bonus Feat: a feat with prerequisites is flagged
    custom(['Static Bonus Feat'], 1); const st = featSlots().find(s => s.key === 'rfStaticBonusFeat1');
    want('Static: Power Attack', String(checkFeat('Power Attack', 1, st).bad.length > 0), 'true');
    want('Static: Toughness', String(checkFeat('Toughness', 1, st).bad.length), '0');
    // 4. Standard races: standard and alternate traits
    const std = (race, alts, lvl = 1) => { C = blankFor('Fighter'); C.level = lvl; ensureLevels(); C.race.mode = 'standard'; C.race.std = race; C.race.alts = alts.map(n => ({ n })); return slotsOf().map(desc).join(' '); };
    want('Human', std('Human', []), 'race:[open]@1');
    want('Human Focused Study', std('Human', ['Focused Study'], 16), 'rfFocusedStudy1:[Skill Focus: name the skill]@1 rfFocusedStudy8:[Skill Focus: name the skill]@8 rfFocusedStudy16:[Skill Focus: name the skill]@16');
    want('Half-Elf', std('Half-Elf', []), 'rfAdaptability1:[Skill Focus: name the skill]@1');
    want('Half-Elf Ancestral Arms', std('Half-Elf', ['Ancestral Arms']), 'rfAncestralArms1:[Exotic or Martial Weapon Proficiency: name the weapon]@1');
    want('Elf Fleet-Footed', std('Elf', ['Fleet-Footed']), 'rfFleetFooted1:Run@1');
    want('Dwarf Unstoppable', std('Dwarf', ['Unstoppable']), 'rfUnstoppable1:Toughness@1');
    want("Half-Orc Shaman's Apprentice", std('Half-Orc', ['Shaman’s Apprentice']), "rfShamansApprentice1:Endurance@1");
    std('Half-Orc', ['Human-Raised']); want('Half-Orc Human-Raised ranks', String(raceFeatures().ranks), '1');
    want('Elf Human-Raised', std('Elf', ['Human-Raised']), 'rfHumanRaised1:[Skill Focus: name the skill]@1');
    if (RACE.get('trox')) want('Trox', std('Trox', []), 'rfGrabbingAppendages1:Improved Grapple@1');
    if (RACE.get('kitsune')) want('Kitsune Superior Shapeshifter', std('Kitsune', ['Superior Shapeshifter']), 'rfSuperiorShapeshifter1:Fox Shape@1');
    // Old saves keep their race bonus feat in the 'race' slot
    std('Human', []); C.feats.race = 'Power Attack'; want('old save race slot', chosenFeats().map(f => f.n).join(','), 'Power Attack');
    return { fails, lines };
  });
  for (const l of out.lines) console.log(l);
  for (const f of out.fails) console.log('FAIL', f);
  console.log(out.fails.length ? `${out.fails.length} failed` : 'all race-feat checks pass', '| errors', errors);
  await browser.close(); process.exit(out.fails.length || errors.length ? 1 : 0);
})();
