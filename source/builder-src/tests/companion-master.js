// What the character gives an animal companion, mount, eidolon, phantom or familiar (v0.43, 75-companion-master.js): every rule names
// a class, archetype or feat that exists and changes something, and sample characters get the numbers worked out by hand.
// Usage: node tests/companion-master.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const mk = (cls, level, o = {}) => { C = blankFor(cls); C.level = level; const { feats, kind = 'Wolf', comp, ...rest } = o; C.comp = { kind, ...comp }; C.bond = C.hbond = 'companion';
      if (cls === 'Paladin') C.choices = { Paladin: { bond: { 5: 'Mount' } } }; Object.assign(C, rest); if (feats) C.bonusFeats = feats.map(f => ({ n: f })); ensureLevels(); R = calc(); return R.comp; };
    const abil = k => ABIL.map(a => k.abil[a].total).join('/'), lines = k => k.G.lines.map(l => l[2]).join('; ');
    const after = (cls, n, first = 'Druid', o) => mk(first, 5 + n, { classLevels: [...Array(5).fill(first), ...Array(n).fill(cls)], ...o }); // five levels of another class, then n of a prestige class
    // every rule
    for (const r of MASTER_RULES) { const label = r.feat || `${r.cls} ${r.arch || ''}`;
      if (r.feat) { want(`${label} exists`, D.feats.some(f => f.n === r.feat), true); const a = JSON.stringify(mk('Hunter', 12)), b = JSON.stringify(mk('Hunter', 12, { feats: [r.feat] })); want(`${label} changes the companion`, a !== b, true); continue; }
      want(`${label} exists`, !!D.classes[r.cls] && [r.arch, ...(r.not || [])].every(x => !x || D.archetypes.some(a => a.n === x)), true); if (r.lost) want(`${label}: ${r.lost} is a class feature`, lc(D.classes[r.cls].text).includes(r.lost), true);
      const kinds = r.arch === "First Mother's Fang" ? ['Snake, Constrictor'] : r.arch === 'Saurian Champion' ? ['Dinosaur (Triceratops)'] : r.arch === 'Falconer' || r.arch === 'Raven Master' ? ['Bird (Eagle/Hawk/Owl)'] : r.arch === 'Treestrider' ? ['Ape'] : ['Horse'];
      for (const level of [r.arch === 'Totem-Bonded' ? 8 : r.at || 1, 20]) { if (r.arch === 'Falconer' && level > 3) continue; const pres = D.classes[r.cls].kind === 'prestige', k = pres ? after(r.cls, Math.min(10, level)) : mk(r.cls, level, { kind: kinds[0], archetypes: r.arch ? [r.arch] : [] });
        want(`${label} at ${level} has a stat block`, !!k && !k.none, true); if (!k || k.none || (r.arch === 'Urban Hunter' && level < 2) || (r.arch === 'Beast Rider')) continue;
        const src = r.arch || r.cls, G = k.G; want(`${label} at ${level} does something`, [...G.lines, ...[...G.feats.map(f => f[1]), ...Object.values(G.lost)].map(x => [x])].some(l => l[0] === src) || [...G.fx, ...G.nat, ...G.abil, ...Object.values(G.minAbil)].some(x => x.src === src) || G.speeds.length + G.tricks > 0, true); } }
    for (const r of FOCUS_BY) want(`${r.arch} has an animal focus`, D.archetypes.some(a => a.n === r.arch && archKey(a.cls) === archKey(r.cls) && /animal focus/i.test(a.text)), true);
    // a wolf: druid 5 = Medium, Str 13+2, druid 8 = Large (Str +8, Dex -2, Con +4 at 7th)
    let k = mk('Druid', 8); const druid8 = [k.size, k.hp.faq, k.ac.total, abil(k)].join(); want('druid 8: nothing from the master', [druid8, k.G.lines.length].join('|'), 'Large,59,19,23/15/19/2/12/6|0');
    k = mk('Ranger', 8); want('ranger 8 counts as 5', k.eff, 5); k = mk('Ranger', 8, { feats: ['Boon Companion'] }); want('... with Boon Companion as 8, not 9', [k.size, k.hp.faq, k.ac.total, abil(k)].join(), druid8);
    k = mk('Druid', 8, { feats: ['Boon Companion'] }); want('Boon Companion never goes over the character level', k.eff, 8);
    k = mk('Fighter', 9, { feats: ['Animal Ally'] }); want('Animal Ally: character level - 3', k.eff, 6); k = mk('Fighter', 9, { feats: ['Animal Ally', 'Boon Companion'] }); want('... with Boon Companion', k.eff, 9);
    k = mk('Ranger', 10, { feats: ['Beast Rider'], kind: 'Elephant/Mastodon' }); want('Beast Rider feat: two levels for an elephant', k.eff, 9); k = mk('Ranger', 10, { feats: ['Beast Rider'] }); want('... none for a wolf', k.eff, 7);
    k = mk('Cavalier', 5, { feats: ['Huntmaster'], kind: 'Horse' }); want('Huntmaster: one level', k.eff, 6);
    C = blankFor('Wizard'); C.level = 5; C.classLevels = ['Wizard', 'Wizard', 'Fighter', 'Fighter', 'Fighter']; C.arcaneBond = 'familiar'; C.fam = { kind: 'Cat' }; C.bonusFeats = [{ n: 'Boon Companion' }]; ensureLevels(); R = calc(); want('Boon Companion on a familiar: wizard 2, character level 5', R.familiar && R.familiar.lv, 5);
    // hunter
    k = mk('Hunter', 8, { comp: { foci: { 0: 'Bear', 1: 'Bull' } } }); want('hunter 8: bear and bull +4, Con 23 = 14 more hp', [abil(k), k.hp.faq, k.tricks].join('|'), '27/15/23/2/12/6|73|4');
    k = mk('Hunter', 7, { comp: { foci: { 0: 'Bear', 1: 'Bull' } } }); want('hunter 7: one focus, +2', k.G.focus.picks.join(), 'Bear'); k = mk('Hunter', 5, { archetypes: ['Primal Companion Hunter'], comp: { foci: { 0: 'Bear' } } }); want('no animal focus without the feature', k.G.focus, null);
    k = mk('Hunter', 4, { comp: { foci: { 0: 'Stag' } } }); want('stag: speed 50 + 5', k.speed, '55 ft.'); k = mk('Hunter', 4, { feats: ['Outflank'] }); want('hunter tactics lists teamwork feats', /\(Outflank\)/.test(lines(k)), true);
    k = mk('Inquisitor', 6, { archetypes: ['Sacred Huntsmaster'], comp: { foci: { 0: 'Tiger' } } }); want('sacred huntsmaster: Dex +2', k.abil.Dex.total, 19); want('... and his own switch', classStates().some(s => s.n === 'Focus: Tiger'), true);
    // paladin, cavalier
    k = mk('Paladin', 10, { kind: 'Horse' }); want('paladin 10: Int 6, not yet celestial', [k.abil.Int.total, /Celestial/.test(lines(k))].join(), '6,false');
    k = mk('Paladin', 15, { kind: 'Horse' }); want('paladin 15: celestial, SR 26', lines(k), 'Celestial template: darkvision 60 ft.; resist acid, cold, electricity 15; DR 10/evil; spell resistance its challenge rating + 5; smite evil once per day (+Cha on attacks, +12 damage); Spell resistance 26');
    k = mk('Cavalier', 4, { kind: 'Horse' }); want('cavalier: light armor, no share spells', [k.G.feats.map(f => f[0]), /share spells \(not for/i.test(k.special.join())].join(), 'Light Armor Proficiency,true');
    const trice = { kind: 'Dinosaur (Triceratops)' }; k = mk('Cavalier', 12, trice); const plain = [k.abil.Str.total, k.abil.Dex.total, k.abil.Con.total, k.ac.total]; k = mk('Cavalier', 12, { ...trice, archetypes: ['Saurian Champion'] });
    want('saurian 12: Huge, Str +4, Dex -2, Con +2, natural armor +1, size -1, Dex -1', [k.size, k.abil.Str.total - plain[0], k.abil.Dex.total - plain[1], k.abil.Con.total - plain[2], k.ac.total - plain[3]].join(), 'Huge,4,-2,2,-1'); want('... gore 2d6 to 3d6', /^3d6/.test(k.attacks[0].dmg), true);
    k = mk('Cavalier', 10, { kind: 'Horse', archetypes: ['Hidden Desert Satrapy Horselord'] }); want('horselord 10: speed 50 + 15', k.speed, '65 ft.');
    // other archetypes
    k = mk('Druid', 10); const d10 = k.ac.total; k = mk('Druid', 10, { archetypes: ['Fungal Pilgrim'] }); want('fungal companion: natural armor +2, speed -10', [k.ac.total - d10, k.speed].join(), '2,40 ft.');
    k = mk('Alchemist', 6, { kind: 'Horse', archetypes: ['Construct Rider'] }); want('construct mount 6: 6 HD x 4.5 + 30, no Con', [k.hp.faq, k.abil.Con.total].join(), '57,'); k = mk('Antipaladin', 6, { kind: 'Horse', archetypes: ['Seal-Breaker'] });
    want('corpse mount: hp from Cha 17, good Will', [k.hp.faq, k.abil.Cha.total, k.abil.Con.total, k.save.will.total, k.save.fort.total].join(), '45,17,,6,5');
    k = mk('Barbarian', 5, { archetypes: ['Mad Dog'] }); const calm = k.abil.Str.total; TABLE = { cond: [], opts: ['Rage'], neg: 0 }; R = calc(); want('mad dog raging: companion Str +4', R.comp.abil.Str.total - calm, 4); TABLE = null;
    // prestige classes
    want('nature warden: levels stack', after('Nature Warden', 5).eff, 10); want('nature warden without a companion gives none', after('Nature Warden', 5, 'Fighter'), null); want('green faith acolyte 5: +3', after('Green Faith Acolyte', 5).eff, 8);
    want('asavir alone: level + 2', after('Asavir', 4, 'Fighter', { kind: 'Horse' }).eff, 6); want('asavir after druid: stack, not over the character level', after('Asavir', 4, 'Druid', { kind: 'Horse' }).eff, 9); want('... speed 50 + 10', R.comp.speed, '60 ft.');
    k = mk('Druid', 12); const w12 = [k.abil.Str.total, k.abil.Dex.total, k.abil.Con.total, k.ac.total]; k = after('Mammoth Rider', 7); want('mammoth rider 7: Huge, Str +8, Dex -2, Con +4, natural armor +3, size -1, Dex -1', [k.eff, k.size, k.abil.Str.total - w12[0], k.abil.Dex.total - w12[1], k.abil.Con.total - w12[2], k.ac.total - w12[3]].join(), '12,Huge,8,-2,4,1');
    C = blankFor('Witch'); C.level = 9; C.classLevels = [...Array(5).fill('Witch'), ...Array(4).fill('Winter Witch')]; C.choices = { Witch: { familiar: { 1: 'Cat' } } }; C.fam = { kind: 'Cat' }; ensureLevels(); R = calc(); want('winter witch levels count for the familiar', R.familiar && R.familiar.lv, 9);
    // favored class bonuses, templates
    const fcb = (cls, race, level, o) => { k = mk(cls, level, o); C.race.mode = 'standard'; C.race.std = race; const key = fcbOptions(cls).find(x => x.race === race).key; for (let l = 1; l <= level; l++) C.fcb[l] = key; R = calc(); return R.comp; };
    const hp0 = mk('Druid', 8).hp.faq; want('catfolk druid 8: +8 hp', fcb('Druid', 'Catfolk', 8).hp.faq - hp0, 8); want('halfling hunter 8: +2 luck on saves', fcb('Hunter', 'Halfling', 8).save.will.total - mk('Hunter', 8).save.will.total, 2);
    want('half-elf cavalier 10: +10 ft.', fcb('Cavalier', 'Half-Elf', 10, { kind: 'Horse' }).speed, '60 ft.'); want('gnome ranger 7: DR 4/magic', /DR 4\/magic/.test(lines(fcb('Ranger', 'Gnome', 7))), true); want('orc druid 8: +4 damage', R && fcb('Druid', 'Orc', 8).attacks[0].dmg, '1d8 +13');
    want('oread ranger 8: +2 natural armor', fcb('Ranger', 'Oread', 8).ac.total - mk('Ranger', 8).ac.total, 2);
    k = mk('Hunter', 6, { archetypes: ['Divine Hunter'], align: 'N', comp: { template: 'Fiendish' } }); want('neutral divine hunter picks the template', [planarChoices(), k.G.planar].join(), 'Celestial,Fiendish,Fiendish');
    k = mk('Warpriest', 6, { archetypes: ['Divine Commander'], kind: 'Horse', deity: 'Hidden Coin God' }); want('divine commander of the Hidden Coin God: resolute', k.G.planar, 'Resolute');
    // eidolon and phantom
    const pet = (cls, level, race, choices, o) => { C = blankFor(cls); C.level = level; C.choices = { [cls]: choices }; Object.assign(C, o); C.race.mode = 'standard'; C.race.std = race; const f = fcbOptions(cls).find(x => x.race === race && x.own); if (f) for (let l = 1; l <= level; l++) C.fcb[l] = f.key; ensureLevels(); R = calc(); return R.pets[cls]; };
    const form = { form: { 1: 'Biped' } }, e = pet('Summoner', 8, 'Dwarf', form), e0 = pet('Summoner', 8, 'Goliath', form); want('dwarf summoner 8: eidolon natural armor +2', e.ac.total - e0.ac.total, 2);
    want('gathlain summoner 8: two more evolution points', (pet('Summoner', 8, 'Gathlain', form), evoPool('Summoner', 8)) - (pet('Summoner', 8, 'Goliath', form), evoPool('Summoner', 8)), 2);
    const nat = pet('Summoner', 10, 'Goliath', form, { archetypes: ['Naturalist'], pet: { Summoner: { foci: { 0: 'Bull', 1: 'Bear' } } } }), nat0 = pet('Summoner', 10, 'Goliath', form, { archetypes: ['Naturalist'] }); want('naturalist 10: hunter 8, bull and bear +4', [nat.abil.Str.total - nat0.abil.Str.total, nat.abil.Con.total - nat0.abil.Con.total].join(), '4,4');
    // a panoply that raises the base attack bonus
    C = blankFor('Occultist'); C.level = 12; C.choices = { Occultist: { impl: { 10: 'Trappings of the Warrior' } } }; ensureLevels(); R = calc(); TABLE = { cond: [], opts: classStates().map(x => x.n).filter(x => /^Trappings/.test(x)), neg: 0 }; R = calc(); want('trappings of the warrior: base attack bonus 9 to 12', R.bab, 12); TABLE = null;
    // the card
    mk('Hunter', 8, { comp: { foci: { 0: 'Bear' } } }); const card = companionCard(R); want('the card has two focus pickers and says what is from you', [/comp\.foci\.0/.test(card), /comp\.foci\.1/.test(card), /From you/.test(card)].join(), 'true,true,true');
    return { n, fails };
  });
  for (const f of [...out.fails, ...errors]) console.log('FAIL', f); console.log(`${out.n} checks; ${out.fails.length + errors.length} failures`);
  await browser.close(); process.exit(out.fails.length + errors.length ? 1 : 0);
})();
