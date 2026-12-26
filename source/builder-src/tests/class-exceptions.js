// Archetypes and features that bend a rule: feat requirements met another way, picks an archetype gives or takes, picks from
// "Extra ..." feats, rages and pools with switches of their own (v0.45). Usage: node tests/class-exceptions.js <page>.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const mk = (cls, level, arch, o = {}) => { C = blankFor(cls); C.level = level; C.eitr = false; C.archetypes = [].concat(arch || []); C.gear = []; C.race.mode = 'standard'; C.race.std = 'Dwarf'; C.alignment = o.align || '';
      Object.assign(C.pointBuy, { Str: 16, Dex: 14, Int: 10, Wis: 14, Cha: 16 }, o.abil); C.choices = { [cls]: o.ch || {} }; ensureLevels(); C.increases = {}; Object.assign(C, o.set);
      C.bonusFeats = (o.feats || []).map(n => ({ n, lvl: o.featAt || 1 })); C.attacks = (o.arms || []).map(weapon => ({ weapon, hand: 'one', abil: '', dmgAbil: '', enh: '', atk: '', dmgBonus: '' })); render(); };
    const feat = (name, exp, cls, level, arch, o) => { mk(cls, level, arch, o); want(`${name}, ${arch || cls} ${level}`, checkFeat(name, level).bad.join('; ') || 'ok', exp); };
    const rows = (on = []) => { C.play = Object.assign({}, C.play, { cond: [], opts: on }); return tableCalc(R).attacks; }, states = () => classStates().map(s => s.n), slots = (cls, id) => choiceSlots(cls, levelsIn(cls)).filter(s => s.sp.id === id).map(s => s.key).join(' ');

    /* feats: 35-prereq-exceptions.js and checkFeat */
    feat('Combat Expertise', 'ok', 'Brawler', 3); feat('Combat Expertise', 'Int 13 (have 10)', 'Fighter', 3); feat('Combat Expertise', 'ok', 'Swashbuckler', 3); feat('Combat Expertise', 'Int 13 (have 10)', 'Swashbuckler', 3, 'Inspired Blade');
    feat('Improved Trip', 'ok', 'Fighter', 3, 'Lore Warden', { abil: { Int: 13 } }); feat('Improved Trip', 'Combat Expertise', 'Fighter', 3, '', { abil: { Int: 13 } });
    feat('Advanced Weapon Training', 'ok', 'Fighter', 4, 'Weapon Master'); feat('Chain Challenge', 'ok', 'Cavalier', 7); feat('Chain Challenge', 'Character level 7', 'Cavalier', 6);
    feat('Kraken Style', 'ok', 'Monk', 3, '', { feats: ['Improved Grapple'] }); feat('Kraken Style', 'ok', 'Monk (Unchained)', 3, '', { feats: ['Improved Grapple'] });
    feat('Improved Two-Weapon Fighting', 'ok', 'Swashbuckler', 8, 'Picaroon', { abil: { Dex: 17 } }); feat('Powerful Shape', 'ok', 'Shifter', 8);
    feat('Evolved Summoned Monster', 'ok', 'Cleric', 5, 'Herald Caller', { feats: ['Augment Summoning'] });
    feat('Greater Trip', 'ok', 'Slayer', 6, '', { feats: ['Improved Trip'], ch: { talent: { 2: 'Unbalancing Trick' } } }); feat('Greater Trip', 'Combat Expertise; Int 13 (have 10)', 'Slayer', 6, '', { feats: ['Improved Trip'] });
    feat('Weapon Focus (kukri)', 'Proficient with kukri', 'Alchemist', 3); feat('Weapon Focus (kukri)', 'ok', 'Fighter', 3); feat('Weapon Focus (longsword)', 'ok', 'Wizard', 3, '', { feats: ['Martial Weapon Proficiency (longsword)'] });
    feat('Natural Spell', 'Class feature: wild shape', 'Druid', 5, 'Sky Druid'); feat('Natural Spell', 'ok', 'Druid', 6, 'Sky Druid'); feat('Weapon Specialization (quarterstaff)', 'ok', 'Magus', 9, '', { feats: ['Quarterstaff Master', 'Weapon Focus (quarterstaff)'] });
    mk('Samurai', 6, 'Brawling Blademaster', { abil: { Dex: 12 }, feats: ['Two-Weapon Fighting'] }); const own = featSlots().find(s => /^Samurai 6/.test(s.why));
    want('Dual Expertise in the class slot', checkFeat('Improved Two-Weapon Fighting', 6, own).bad.join(), ''); want('and only there', checkFeat('Improved Two-Weapon Fighting', 6).bad.join(), 'Dex 17 (have 12)');
    want('feats that repeat', ['Extra Panache', 'Extra Ki', 'Extra Evolution', 'Extra Discovery', 'Toughness', 'Combat Reflexes', 'Stunning Fist'].map(featRepeats).join(), 'true,true,true,true,false,false,false');

    /* picks given and taken */
    mk('Witch', 8, '', { feats: ['Extra Hex'], featAt: 3 }); want('Extra Hex adds a hex', slots('Witch', 'hex'), '1 2 4 6 8 3_x1'); mk('Witch', 8, 'Rhetorician'); want('no patron', slots('Witch', 'patron'), '');
    mk('Rogue', 9, 'Eldritch Scoundrel', { feats: ['Extra Rogue Talent'], featAt: 5, set: { talents: { 4: 'Fast Stealth', '5_x1': 'Combat Trick', 8: 'Resiliency' } } }); want('eldritch scoundrel: talents', rogueTalentSlots('Rogue', 9).map(s => s.key), '4,8,5_x1');
    want('and the feat slot of the extra one', featSlots().filter(s => /^Rogue talent/.test(s.why)).map(s => s.key), 't5_x1'); want('sneak attack', R.sneak.total, 2); want('on the sheet', sheetFeatures().some(f => f.n === 'Sneak attack +2d6'), true);
    mk('Skald', 9, 'Hidden Slaver Tribes Demon Dancer'); want('free rage powers', slots('Skald', 'rage'), ''); want('the totems instead', classOptionsHeld().map(o => o.r.n.replace(' (Su)', '')), 'Fiend Totem,Fiend Totem, Greater');
    mk('Shifter', 20, 'Weretouched'); want('one aspect', slots('Shifter', 'aspect'), '1'); mk('Shifter', 20, 'Feyform Shifter'); want('animal aspects', slots('Shifter', 'aspect'), '9 14 20'); mk('Shifter', 20); want('a plain shifter', slots('Shifter', 'aspect'), '1 5 10 15');
    mk('Wizard', 8, 'Exploiter Wizard', { set: { school: 'Evocation School' } }); want('no school slot', R.domainSlots, false); mk('Wizard', 8, 'Clocksmith', { set: { school: 'Evocation School' } }); want('a clocksmith keeps the slot', R.domainSlots, true); want('not the powers', resourcesOf(R).length, 0);
    const subs = align => { mk('Summoner (Unchained)', 5, '', { align }); return choiceOptions(choiceSlots('Summoner (Unchained)', 5).find(s => s.sp.id === 'sub')).map(r => r.n); };
    const ng = subs('NG'); want('neutral good eidolons', ['Agathion', 'Archon', 'Azata', 'Aeon', 'Angel', 'Demon', 'Devil', 'Shadow', 'Kami'].filter(x => ng.includes(x)), 'Agathion,Archon,Azata,Aeon,Angel,Shadow,Kami'); want('no alignment yet: all', subs('').includes('Demon'), true);

    /* options with a class level in their own text */
    const from = (cls, id, k) => { const sp = PRESTIGE_CHOICES[cls].find(s => s.id === id); return sp.from({ k, sp }).filter(o => (o.min || 1) > k).map(o => o.n).sort().join(','); };
    want('stalwart defender 2', from('Stalwart Defender', 'power', 2), 'Fearless Defense,Immobile,Increased Damage Reduction,Mighty Resilience,Unexpected Strike'); want('stalwart defender 6', from('Stalwart Defender', 'power', 6), '');
    want('cyphermage 6', from('Cyphermage', 'lore', 6), 'Bypass Symbol'); want('hidden viking guard 3', from('Hidden Viking Guard', 'dedication', 3), 'Greater Rage'); want('true mutagen', optionNamed('alchemist-discoveries', 'True Mutagen').min, 20);

    /* sneak attack, bonds and smites of archetypes */
    mk('Inquisitor', 13, 'Sanctified Slayer'); want("an archetype's sneak attack counts for feats", checkFeat('Sap Adept', 13).bad.length, 0); mk('Inquisitor', 3, 'Sanctified Slayer'); want('not before it is there', checkFeat('Sap Adept', 3).bad.length, 1);
    mk('Warpriest', 9, 'Cult Leader'); want('cult leader: sneak attack', R.sneak.total, 3); mk('Paladin', 9, 'Chosen One'); want('chosen one: no divine bond', slots('Paladin', 'bond'), ''); mk('Paladin', 9); want('a paladin has one', slots('Paladin', 'bond'), '5');
    mk('Antipaladin', 12, 'Knight of the Sepulcher'); want('knight of the sepulcher: one smite fewer', resourcesOf(R).find(r => /Smite good/.test(r.n)).v, 3);
    mk('Warpriest', 12, 'Disenchanter'); want('disenchanter: more feats at 12th', featSlots().filter(s => /bonus combat feat/.test(s.why)).map(s => ['Improved Iron Will', 'Parry Spell'].filter(n => s.allow.ok({ n })).length), '0,1,2');

    mk('Bloodrager', 9, '', { ch: { bloodline: { 1: 'Arcane Bloodline' } } }); want('arcane bloodrager: Disruptive', checkFeat('Disruptive', 9).bad.length, 0); mk('Bloodrager', 9, '', { ch: { bloodline: { 1: 'Abyssal Bloodline' } } }); want('not with another bloodline', checkFeat('Disruptive', 9).bad.length, 1);
    want('skald: five kinds of performance', CLASS_CHOICES.Skald.find(s => s.id === 'vp').opts.length, 5); want('grand discoveries at 20th', ['Fast Healing', 'Awakened Intellect'].map(n => optionNamed('alchemist-discoveries', n).min), '20,20');

    /* uses per day */
    const uses = () => resourcesOf(R).map(r => `${r.n} ${r.v}`).join(', ');
    mk('Alchemist', 5, 'Mindchemist'); want('mindchemist: cognatogen, no mutagen', uses(), 'Bomb 5, Cognatogen 1'); want('and no mutagen switch', states().filter(s => /^Mutagen/.test(s)).length, 0);
    mk('Alchemist', 5, 'Mindchemist', { ch: { disc: { 2: 'Mutagen' } } }); want('unless picked as a discovery', states().filter(s => /^Mutagen/.test(s)).length, 3);
    mk('Fighter', 9, 'Mutation Warrior'); want('mutation warrior: a dose', /Mutagen 1/.test(uses()), true); mk('Brawler', 9, 'Mutagenic Mauler'); want('mutagenic mauler: a dose', /Mutagen 1/.test(uses()), true);
    mk('Rogue (Unchained)', 8, '', { set: { talents: { 2: 'Minor Magic (Sp) (Unchained)', 4: 'Major Magic (Sp) (Unchained)' } } }); want('major magic: one for two levels', /Major Magic[^,]* 4/.test(uses()), true);

    /* switches and attack rows */
    mk('Bloodrager', 8, 'Urban Bloodrager', { ch: { bloodline: { 1: 'Abyssal Bloodline' } } }); want('no plain rage', states().includes('Rage'), false);
    want('claws in the urban rage', rows(['Rage: Dex']).find(x => /claw/i.test(x.label)).dmg !== 'no row', true); want('resistances with each rage', classStates().filter(s => /^Rage: /.test(s.n)).every(s => /resist fire 5/.test(s.t)), true);
    mk('Magus', 9, 'Greensting Slayer'); want('greensting slayer', states().filter(s => /pool/.test(s)), 'Arcane pool: sneak attack'); mk('Magus', 9, 'Eldritch Scion'); want('eldritch scion', states().includes('Eldritch pool: weapon'), true);
    mk('Fighter', 9, 'Mutation Warrior'); want('mutagen', states().filter(s => /^Mutagen/.test(s)).length, 3); mk('Fighter', 9); want('no mutagen', states().some(s => /^Mutagen/.test(s)), false);
    mk('Wizard', 9, 'Arcane Bomber'); want('bombs', rows().find(x => x.label === 'Bomb').dice, '5d6'); want('bombs a day', resourcesOf(R).find(r => /bomb/i.test(r.n)).v, 9 + R.mod.Int);
    mk('Bloodrager', 9, 'Id Rager'); want('psychic spells', R.casters[0].kind, 'psychic');
    mk('Monk', 9, 'Far Strike Monk', { arms: ['Shuriken', 'Quarterstaff'] }); want('far strike flurry', rows().filter(x => /^Flurry/.test(x.label)).map(x => x.label + ' ' + x.its), `Flurry of blows: Shuriken ${[7, 7, 2, 2].map(x => x + R.mod.Dex)}`);
    mk('Monk (Unchained)', 9, '', { arms: ['Quarterstaff', 'Longsword'] }); want('flurry with monk weapons', rows().filter(x => /^Flurry/.test(x.label)).map(x => x.label), 'Flurry of blows,Flurry of blows: Quarterstaff');
    const amulet = () => ({ item: 'Amulet of Mighty Fists +1', qty: 1, forComp: true, effects: '' });
    mk('Druid', 8); C.comp = Object.assign(C.comp || {}, { kind: 'Wolf' }); render(); const w0 = R.comp.attacks[0]; C.gear = [amulet()]; render(); const w1 = R.comp.attacks[0];
    want('an amulet of mighty fists on a wolf', `${w1.atk - w0.atk} ${w1.dmg.split('+')[1] - w0.dmg.split('+')[1]}`, '1 1');
    mk('Swashbuckler', 5, 'Mysterious Avenger', { arms: ['Whip'] }); want('mysterious avenger: whip', checkFeat('Weapon Focus (whip)', 5).bad.join(), ''); feat('Weapon Focus (bomb)', 'ok', 'Alchemist', 3);
    mk('Magus', 5, 'Skirnir'); want('skirnir: shields', [...armorHeld()].join(), 'light armor,buckler,shield,tower shield'); want('and shield feats as a fighter', checkFeat('Shield Specialization (heavy)', 5).bad.join(), 'Shield Focus');
    mk('Witch', 2, 'Scarred Witch Doctor'); want('no hex at 1st level', checkFeat('Extra Hex', 1).bad.length, 1); want('but at 2nd', checkFeat('Extra Hex', 2).bad.length, 0);
    mk('Skald', 9, 'Battle Scion', { ch: { prowess: { 3: 'Combat feat' } } }); want('battle prowess takes a rage power', slots('Skald', 'rage'), '6 9'); want('and gives a feat slot', featSlots().some(s => /battle prowess|combat feat/i.test(s.why)), true);
    return { n, fails };
  });
  for (const f of out.fails) console.log('FAIL', f); for (const e of errors) console.log('FAIL page error', e);
  console.log(`class-exceptions: ${out.n} checks; ${out.fails.length + errors.length} failures`); await browser.close(); process.exit(out.fails.length + errors.length ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
