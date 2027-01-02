// Source-label check (83-sources.js): every feat, class feature, choice, archetype, racial trait, trait, spell,
// homebrew pick, mythic pick and gear row in the three exports (Roll20 Community, Roll20 official sheet, Foundry)
// starts with a readable "Source:" line (gear notes on the official sheet: "Bought for ..."), with no "undefined", "null" or "NaN" in it.
// Usage: node sources.js "<page.html>" [--show]   (--show prints the labels of a few sample characters)
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage();
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2]));
  await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const res = await page.evaluate(() => {
    const out = [];
    const BAD = /undefined|null|NaN|\[object/;
    const arr = x => x === undefined ? [] : Array.isArray(x) ? x : [x];
    const take = label => { tab = 'start'; render(); const probs = [], show = [], NONE = /^(Weapon and armor proficiencies|Bonuses that count only sometimes)$/;
      const chk = (where, name, text) => { const first = String(text || '').split('\n')[0].replace(/<[^>]+>/g, '');
        if (NONE.test(name)) return; if (/gear$/.test(where) ? !/^(Bought|Crafted|Found)\b/.test(first) : !/^Source: \S/.test(first)) probs.push(`${where} ${name}: no Source line ("${first.slice(0, 60)}")`);
        else if (BAD.test(first)) probs.push(`${where} ${name}: ${first}`);
        else show.push(`${where.padEnd(9)} ${name} — ${first.slice(8)}`); };
      try {
        const ch = r20CommunityDoc(R)?.document?.public?.character;
        if (ch) { for (const f of arr(ch.feats.feat)) chk('feat', f._name, f.description);
          for (const f of arr(ch.otherspecials.special)) chk('feature', f._name, f.description);
          for (const t of arr(ch.traits.trait)) chk('trait', t._name, t.description);
          for (const s of arr(ch.spellsknown.spell)) chk('spell', s._name, s.description);
          for (const g of arr(ch.gear.item)) chk('gear', g._name, g.description); }
        const off = r20OfficialDoc(R).character.attribs, by = new Map(off.map(a => [a.name, a.current]));
        for (const a of off) { const m = /^repeating_(feats|abilities|gear|spell-\d)_([^_]+)_(description|notes|spelldesc)$/.exec(a.name); if (!m) continue;
          const nm = by.get(`repeating_${m[1]}_${m[2]}_${m[1].startsWith('spell') ? 'spellname' : 'name'}`); chk('official ' + m[1].replace(/-\d/, ''), nm, a.current); }
        const doc = foundryActorDoc(R);
        for (const it of doc.items) if (['feat', 'spell', 'equipment', 'weapon', 'consumable', 'loot'].includes(it.type) && !(it.system.tags || []).includes('builder'))
          chk('foundry ' + it.type, it.name, (it.system.description || {}).value);
      } catch (e) { probs.push('error ' + e.stack); }
      out.push({ label, probs, show }); };
    // Cavalier 7 human with a guide build, Wizard 6 elf, gestalt, mythic, multiclass, homebrew
    // a Human Cavalier 7 with every feat slot, two traits and gear filled in by hand
    C = blankFor('Cavalier'); C.level = 7; ensureLevels(); C.race.mode = 'standard'; C.race.std = 'Human';
    const pool = ['Power Attack', 'Mounted Combat', 'Ride-By Attack', 'Spirited Charge', 'Iron Will', 'Toughness', 'Dodge', 'Alertness', 'Endurance', 'Combat Reflexes'];
    for (const sl of featSlots()) if (sl.bonus == null && !sl.fixed && !C.feats[sl.key]) C.feats[sl.key] = pool.shift();
    for (const n of ['Reactionary', 'Bully']) if (TRAIT.get(lc(n))) C.traits.push({ n, effect: '' });
    C.gear.push({ item: 'Lance', market: 10, how: 'bought', effects: '', note: '' }, { item: 'Cloak of resistance +1', market: 1000, how: 'crafted', effects: '', note: '' });
    take('Human Cavalier 7, filled by hand');
    // every guide build of a few casters and martials (feats, traits, spells, gear as the guides wrote them)
    for (const cls of ['Cavalier', 'Cleric', 'Sorcerer', 'Wizard', 'Ranger', 'Oracle']) for (const [gi, g0] of (D.guides[cls] || []).entries()) { const g = fullGuide(g0); if ((g.classes || [])[0] !== cls) continue;
      (g.builds || []).forEach((bd, i) => { if (bd.summary_only) return; C = loadTemplate(cls, gi, i); take(`build ${bd.name}`); }); }
    C = blankFor('Fighter'); C.level = 8; C.classLevels = [...Array(5).fill('Fighter'), ...Array(15).fill('Rogue')]; C.feats = { c1: 'Power Attack', c3: 'Dodge', c5: 'Toughness', c7: 'Iron Will' }; ensureLevels(); take('multiclass Fighter 5 / Rogue 3');
    C = blankFor('Fighter'); C.level = 6; C.gestalt = true; C.cls2 = 'Wizard'; ensureLevels(); take('gestalt Fighter//Wizard 6');
    C = blankFor('Fighter'); C.level = 9; C.mythic = { on: true, tier: 3, path: 'Champion', abilities: { 1: 'Fleet Charge' }, feats: { 1: 'Power Attack (Mythic)', 3: '' }, abil: { 2: 'Str' } }; C.feats = { c1: 'Power Attack' }; ensureLevels(); take('mythic Fighter 9 / Champion 3');
    C = blankFor('Fighter'); C.level = 6; C.gambit = true; ensureLevels(); hbSync();
    const soul = hbVisible().find(e => e.type === 'soul-kind'); if (soul) hbToggle(soul.id, true); for (const it of HB.slice(0, 2)) hbState(it).on = true;
    C.bonusFeats.push({ n: 'Alertness', lvl: 3, why: 'Ring of the GM' }, { n: 'Endurance', lvl: 5, why: '', bought: true }); take('homebrew Fighter 6 (Gambit)');
    for (const cls of CLASSES) { C = blankFor(cls); C.level = 12; ensureLevels(); take(`${cls} 12`); }
    // racial favored class bonuses that change a number (v0.35)
    for (const cls of ['Barbarian', 'Bard', 'Brawler', 'Inquisitor', 'Ranger', 'Rogue', 'Cavalier', 'Vigilante', 'Gunslinger', 'Monk', 'Investigator', 'Druid']) { C = blankFor(cls); C.level = 12; C.gambit = true; ensureLevels(); const o = fcbOptions(cls).find(o => fcbEffect(o.text, 12)) || fcbOptions(cls)[0]; toggleFcb(o.key); take(`favored class bonus ${cls}: ${o.race}`); }
    return out;
  });
  let bad = 0, shownBuild = 0;
  for (const c of res) { if (c.probs.length) { bad++; console.log(`✗ ${c.label}:`, c.probs.slice(0, 6).join(' | ')); }
    if (process.argv.includes('--show') && !/ 12$|^build /.test(c.label) || process.argv.includes('--show') && /^build /.test(c.label) && c.show.some(s => /^spell /.test(s)) && !shownBuild++) { console.log(`\n== ${c.label}`); const seen = new Set(); for (const s of c.show) { const k = s.split(' — ')[0]; if (!seen.has(k)) { seen.add(k); console.log('  ' + s); } } } }
  console.log(`${res.length} characters, ${res.length - bad} with every exported row labelled; page errors ${errors.length}`, errors.slice(0, 3));
  await browser.close(); process.exit(bad || errors.length ? 1 : 0);
})();
