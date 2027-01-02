// The rules mistakes a full check of the builder found (CB40 to CB72, fixed in v0.26): racial traits, feats and items with
// plain bonuses, class features, casting archetypes, class skills, prestige classes, companions.
// Usage: node tests/rules-audit.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = [], info = []; let n = 0;
    const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const SCORES = { Str: 14, Dex: 16, Con: 12, Int: 14, Wis: 18, Cha: 20 };
    const make = (cls, lvl, more, race) => { C = blankFor(cls); C.level = lvl; Object.assign(C.pointBuy, SCORES); C.increases = {}; C.race.mode = 'standard'; C.race.std = race || 'Human'; C.race.stdChoice = '';
      ensureLevels(); if (more) more(C); return calc(); };
    const gear = (...items) => c => { c.gear = items.map(x => ({ item: x, market: 0, how: 'bought', effects: gearEffectGuess(x, '') })); };
    const feats = (...f) => c => { c.bonusFeats = f.map(x => ({ n: x, lvl: 1 })); };
    const levels = (...cl) => c => { c.classLevels = [...cl.flatMap(([x, k]) => Array(k).fill(x)), ...Array(20).fill(cl[cl.length - 1][0])].slice(0, 20); };
    // CB40 a standard race's plain bonuses (Dex 18 for the goblin: Dexterity 3 + 2, traits 4; small size isn't in the skill total's test)
    const extra = (r, src) => r.E.filter(e => e.src.includes(src)).map(e => `${e.t} ${e.set != null ? '=' + e.set : e.v}`).join();
    want('goblin Skilled', extra(make('Rogue', 5, null, 'Goblin'), 'Skilled'), 'skill:Ride 4,skill:Stealth 4');
    want('halfling luck', extra(make('Rogue', 5, null, 'Halfling'), 'Halfling Luck'), 'saves 1'); want('halfling keen senses', extra(make('Rogue', 5, null, 'Halfling'), 'Keen Senses'), 'skill:Perception 2');
    { const h = make('Rogue', 5, null, 'Sahuagin'); want('sahuagin natural armor', h.ac.parts.filter(p => p.type === 'natural').map(p => p.v).join(), 3); want('sahuagin swims', h.moves.map(m => m.mode + m.ft).join(), 'swim60'); }
    { const alt = altRec('Halfling', raceTraitsOf('Halfling').find(t => t.kind === 'alternate' && (t.repl || []).some(x => /halfling luck/i.test(x))).n); want('a replaced trait stops counting', extra(make('Rogue', 5, c => { c.race.alts = [{ n: alt.n, effect: '' }]; }, 'Halfling'), 'Halfling Luck'), ''); }
    // CB41 Skilled
    const ranks = race => make('Fighter', 5, null, race).ranksAvail.race; want('human skill ranks', ranks('Human'), 5);
    want('other Skilled races', ['Aasimar', 'Aphorite', 'Duskwalker', 'Fetchling', 'Ganzi', 'Goblin', 'Svirfneblin', 'Tiefling'].map(ranks).join(), Array(8).fill(0).join());
    // CB42 feats
    const diff = (feat, get, l = 11, more) => { const w = make('Fighter', l, c => { if (more) more(c); }), a = get(w), b = get(make('Fighter', l, c => { if (more) more(c); feats(feat)(c); })); return b - a; }, sk = s => r => r.skill[s].total;
    for (const [f, a, b] of [['Alertness', 'Perception', 'Sense Motive'], ['Persuasive', 'Diplomacy', 'Intimidate'], ['Stealthy', 'Escape Artist', 'Stealth'], ['Acrobatic', 'Acrobatics', 'Fly'], ['Deft Hands', 'Disable Device', 'Sleight of Hand'], ['Animal Affinity', 'Handle Animal', 'Ride'],
      ['Self-Sufficient', 'Heal', 'Survival'], ['Athletic', 'Climb', 'Swim'], ['Deceitful', 'Bluff', 'Disguise'], ['Magical Aptitude', 'Spellcraft', 'Use Magic Device']]) want(f, [diff(f, sk(a)), diff(f, sk(b)), diff(f, sk(a), 11, c => { c.skills[a] = 10; })].join(), '2,2,4');
    want('Scholar', diff('Scholar (arcana, history)', r => sk('Knowledge (arcana)')(r) + sk('Knowledge (history)')(r) + sk('Knowledge (nature)')(r)), 4);
    want('Intimidating Prowess', diff('Intimidating Prowess', sk('Intimidate')), 2); want('Agile Maneuvers', diff('Agile Maneuvers', r => r.cmb.total), 1); want('Snake Style', diff('Snake Style', sk('Sense Motive')), 2);
    want('Defensive Combat Training', make('Wizard', 10, feats('Defensive Combat Training')).cmd.total - make('Wizard', 10).cmd.total, 5);
    const two = c => { c.attacks = [{ weapon: 'Shortsword', hand: 'main' }, { weapon: 'Dagger', hand: 'off' }]; }; want('Two-Weapon Defense', [diff('Two-Weapon Defense', r => r.ac.total, 11, two), diff('Two-Weapon Defense', r => r.ac.total)].join(), '1,0');
    // CB44, CB45 armor
    const lim = item => { const m = {}; for (const e of parseEffects(gearEffectGuess(item), '')) m[e.t] = e.set != null ? e.set : e.v; return [m.ac, m.maxdex, m.acp || 0, m.asf || 0].join('/') + ' ' + armorTypeOf({ item, effects: gearEffectGuess(item) }); };
    want('mithral chainmail', lim('Mithral chainmail').split(' ')[0].split('/')[2], -2); want('mithral full plate', lim('Mithral full plate'), '9/3/-3/25 medium'); want('mithral breastplate', lim('+1 mithral breastplate').split('/')[2], -1); want('darkwood tower shield', lim('Darkwood tower shield').split('/')[2], -8);
    want('Elven Chain', lim('Elven Chain'), '6/4/-2/20 light'); want('Mithral Shirt', lim('Mithral Shirt'), '4/6/0/10 light'); want('Celestial Armor', lim('Celestial Armor'), '9/8/-2/15 light'); want('Mithral Full Plate of Speed', lim('Mithral Full Plate of Speed'), '10/3/-3/25 medium');
    want('Rhino Hide', lim('Rhino Hide'), '6/4/-1/20 medium'); want('a quality is not armor', gearEffectGuess('Shadow'), '');
    want('older save: mithral repaired, blanks filled', fromSaved({ ...JSON.parse(JSON.stringify(blankFor('Cleric'))), rev: 25, gear: [{ item: 'Mithral full plate', effects: 'AC armor +9; maxdex =3; acp =-2; asf =25' }, { item: 'Boots of Elvenkind', effects: '' }, { item: 'Elven Chain', effects: 'AC armor +9' }] }).gear.map(g => g.effects).join('|'),
      'AC armor +9; maxdex =3; acp =-3; asf =25|skill:Acrobatics competence +5|AC armor +9');
    // CB46 items
    for (const [i, fx] of [['Boots of Elvenkind', 'skill:Acrobatics competence +5'], ['Gloves of Larceny', 'skill:Sleight of Hand competence +5'], ['Eyes of Keen Sight', 'skill:Perception competence +2'], ['Robe of Stars', 'saves luck +1'], ['Ring of Climbing', 'skill:Climb competence +5'], ['Ring of Swimming', 'skill:Swim competence +5'],
      ['Goggles of Minute Seeing', 'skill:Disable Device competence +5'], ['Luck Blade', 'saves luck +1'], ['Stone of Good Luck (Luckstone)', 'saves luck +1; skills luck +1; init luck +1'], ['Headband of Mental Superiority +4', 'Int enhancement +4; Wis enhancement +4; Cha enhancement +4'], ['Dusty Rose Prism Ioun Stone', 'AC insight +1'], ['Cloak of Elvenkind', 'skill:Stealth competence +5']]) want(i, gearEffectGuess(i), fx);
    // CB65, CB68 races
    const mods = (race, pick) => { make('Fighter', 1, c => { c.race.stdChoice = pick || ''; }, race); const m = raceMods(); return ABIL.map(a => m[a]).join(); };
    want('munavri', mods('Munavri'), '-2,4,2,2,2,2'); want('rougarou', mods('Rougarou'), '2,0,0,-2,2,0'); want('primitive human', mods('Primitive Human', 'Con'), '0,0,2,0,0,0'); want('lashunta', mods('Lashunta', 'Male') + ' ' + mods('Lashunta', 'Female'), '2,0,0,2,-2,0 0,0,-2,2,0,2');
    want('slow races', ['Triton', 'Yaddithian', 'Deep One Hybrid', 'Being of Ib'].map(r => make('Fighter', 1, null, r).speed.total).join(), '5,20,20,20');
    want('Tiny uses Dexterity for CMB', make('Fighter', 1, c => { c.race.mode = 'custom'; c.race.size = 'Tiny'; }).cmb.parts.some(p => /^Dex/.test(p.src)), true);
    // CB51 mysteries, orders, bloodlines, disciplines, patrons and spirits; CB54, CB55 class skills
    const pick = (cls, id, v) => c => { ((c.choices[cls] = c.choices[cls] || {})[id] = {})['1'] = v; };
    const cs = r => Object.entries(r.skill).filter(([, s]) => s.cs).map(([k]) => k), has = (r, ...names) => names.map(k => +(r.skill[k] ? r.skill[k].cs : inClassSkills(classSkillList(), k))).join('');
    const arch = (a, more) => c => { c.archetypes = [].concat(a); if (more) more(c); };
    const both = (...f) => c => f.forEach(x => x(c));
    want('battle oracle skills', has(make('Oracle', 8, pick('Oracle', 'mystery', 'Battle')), 'Intimidate', 'Knowledge (engineering)', 'Perception', 'Ride', 'Stealth'), '11110');
    want('dual-cursed oracle gets no mystery skills', has(make('Oracle', 8, arch('Dual-Cursed Oracle', pick('Oracle', 'mystery', 'Battle'))), 'Intimidate', 'Perception'), '00');
    want('battle oracle spells', JSON.stringify(make('Oracle', 8, pick('Oracle', 'mystery', 'Battle')).bonusKnown), '{"1":"Enlarge Person","2":"Fog Cloud","3":"Magic Vestment","4":"Wall of Fire"}');
    want('dual-cursed oracle spells', Object.values(make('Oracle', 8, arch('Dual-Cursed Oracle', pick('Oracle', 'mystery', 'Battle'))).bonusKnown).join(), "Ill Omen,Oracle's Burden,Bestow Curse,Wall of Fire");
    want('cavalier order skills', has(make('Cavalier', 5, pick('Cavalier', 'order', 'Order of the Dragon')), 'Perception', 'Survival', 'Heal') + has(make('Samurai', 5, pick('Samurai', 'order', 'Order of the Shield')), 'Heal', 'Knowledge (local)'), '11011');
    want('aquatic bloodrager', Object.values(make('Bloodrager', 10, pick('Bloodrager', 'bloodline', 'Aquatic Bloodline')).bonusKnown).length, 2);
    want('psychic discipline', Object.values(make('Psychic', 5, pick('Psychic', 'disc', 'Abomination')).bonusKnown).length, 2);
    want('witch patron', Object.values(make('Witch', 5, pick('Witch', 'patron', 'Animals')).bonusKnown).join(), 'Charm Animal,Speak with Animals');
    { const s = make('Shaman', 5, pick('Shaman', 'spirit', 'Battle Spirit')); want('shaman spirit magic slots', [1, 2, 3].map(l => s.spd[l].dom).join() + ' ' + slotSpells(s.casterCalc[0]).map(([d, sp]) => d.n + ' ' + sp[1]).join(), '1,1,1 Battle Spirit Enlarge Person'); }
    want('kineticist element', has(make('Kineticist', 8, both(pick('Kineticist', 'element', 'Air'), c => { c.choices.Kineticist.expanded = { 7: 'Water' }; })), 'Fly', 'Knowledge (nature)', 'Swim'), '110');
    want('class lists', has(make('Alchemist', 1), 'Craft (alchemy)') + has(make('Oracle', 1), 'Spellcraft') + has(make('Skald', 1), 'Perform (sing)', 'Perform (dance)') + has(make('Bard', 1), 'Knowledge (nature)', 'Perform (dance)'), '111011');
    want('eldritch scoundrel', has(make('Rogue', 1, arch('Eldritch Scoundrel')), 'Knowledge (arcana)', 'Spellcraft', 'Diplomacy', 'Disguise', 'Bluff'), '11001');
    want('an archetype changes only its own class', has(make('Rogue', 2, both(arch('Eldritch Scoundrel'), levels(['Rogue', 1], ['Bard', 1]))), 'Diplomacy', 'Knowledge (arcana)'), '11');
    // CB43 monk unarmed strikes and flurry
    const row = (r, name) => { const x = r.attacks.find(a => a.label === name); return x ? x.its.join('/') + ' ' + x.dmg : 'none'; };
    want('monk 8', row(make('Monk', 8), 'Unarmed strike') + ' ' + row(make('Monk', 8), 'Flurry of blows'), '8/3 1d10 +2 8/8/3/3 1d10 +2');
    want('monk 20 flurry', row(make('Monk', 20), 'Flurry of blows'), '20/20/15/15/10/10/5 2d10 +2');
    want('unchained monk 11', row(make('Monk (Unchained)', 11), 'Flurry of blows'), '13/13/13/8/3 1d10 +2');
    want('monk with Weapon Finesse', row(make('Monk', 8, feats('Weapon Finesse')), 'Flurry of blows'), '9/9/4/4 1d10 +2');
    want('no flurry in armor', row(make('Monk', 8, gear('Leather')), 'Flurry of blows'), 'none'); want('sacred fist', row(make('Warpriest', 8, arch('Sacred Fist')), 'Flurry of blows'), '6/6/1/1 1d10 +2');
    want('monk 4, fighter 4', row(make('Monk', 8, levels(['Monk', 4], ['Fighter', 4])), 'Flurry of blows'), '8/8/3 1d8 +2');
    want('typed unarmed strike', make('Monk', 8, c => { c.attacks = [{ weapon: '+1 unarmed strike' }]; }).attacks[0].dmg + make('Wizard', 1, c => { c.attacks = [{ weapon: 'Unarmed strike' }]; }).attacks[0].dmg, '1d10 +31d3 +2');
    want('brawler', row(make('Brawler', 8), "Brawler's flurry"), '8/8/3/3 1d10 +2');
    // CB47 to CB50, CB56 class features that were only text
    { const s = (g, more) => { const r = make('Shifter', 8, both(gear(...g), more || (() => {}))); return r.ac.total + '/' + r.cmd.total; }; want('shifter 8', [s([]), s(['Hide']), s(['Chainmail'])].join(), '19/29,21/25,20/25'); }
    want('inquisitor 8', (r => [r.init.total, r.skill.Intimidate.total, r.skill['Sense Motive'].total].join())(make('Inquisitor', 8)), '7,9,8');
    want('skald 1 knowledge', make('Skald', 1).skill['Knowledge (arcana)'].total, 3); want('mesmerist 9 bluff', make('Mesmerist', 9).skill.Bluff.total, 9); want('occultist 8 use magic device', make('Occultist', 8).skill['Use Magic Device'].total, 9);
    const gun = (n, w, a, more) => row(make('Gunslinger', n, c => { c.archetypes = a ? [a] : []; c.attacks = [{ weapon: w, abil: 'Dex', dmgAbil: 'none' }]; c.choices.Gunslinger = { gt: { 5: 'Pistol', 13: 'Pistol' } }; if (more) more(c); }), w).split(' ').slice(1).join(' ');
    want('gun training', [gun(4, 'Pistol'), gun(5, 'Pistol'), gun(5, 'Musket'), gun(9, 'Musket', 'Musket Master'), gun(17, 'Pistol', 'Pistolero'), gun(9, 'Pistol', 'Buccaneer'), gun(13, 'Pistol', 'Buccaneer')].join(), '1d8,1d8 +3,1d12,1d12 +4,1d8 +6,1d8,1d8 +3');
    { const slots = (cls, n, a) => { make(cls, n, c => { c.archetypes = a ? [a] : []; }); return hookAll('featSlots', (h, k) => h(k)).flat().filter(s => /tactician|throw/i.test(s.why)).length; }; want('tactician and throw anything', [slots('Cavalier', 8), slots('Cavalier', 17), slots('Cavalier', 17, 'Hussar'), slots('Alchemist', 1), slots('Alchemist', 1, 'Metamorph')].join(), '1,3,0,1,0'); }
    // CB39 deeds by name
    const feature = (r, n) => featuresUpTo(C.level).flatMap(f => f.text.split(/,\s*/)).filter(x => !replacedBy(x)).some(x => lc(x) === lc(n));
    make('Gunslinger', 3); want('gunslinger 3 deeds', ["gunslinger's dodge", 'quick clear', 'utility shot', 'dead shot'].map(n => +feature(null, n)).join(''), '1110'); want('deed text', /touch AC/.test(featureText('Gunslinger', 'deadeye')), true);
    make('Gunslinger', 3, arch('Musket Master')); want('musket master deeds', ["gunslinger's dodge", 'quick clear', 'utility shot'].map(n => +feature(null, n)).join(''), '010');
    make('Swashbuckler', 7); want('swashbuckler 7 deeds', ['derring-do', 'dodging panache', 'opportune parry and riposte', 'kip-up', 'menacing swordplay', 'targeted strike', 'bleeding wound'].map(n => +feature(null, n)).join(''), '1111110');
    make('Swashbuckler', 7, arch('Veiled Blade')); want('veiled blade deeds', ["swashbuckler's grace", 'kip-up', 'opportune parry and riposte'].map(n => +feature(null, n)).join(''), '010');
    // CB52, CB53 archetypes that change spellcasting
    const day = (cls, n, a, more) => { const r = make(cls, n, arch(a || [], more)); return Object.values(r.spd).map(x => x.total).join('/') + ' ' + r.casterCalc[0].ca + ' ' + r.dcBase; };
    want('magus 8', day('Magus', 8), '5/5/5/2 Int 12'); want('kensai 8', day('Magus', 8, 'Kensai'), '4/4/4/1 Int 12'); want('survivor 4', make('Druid', 4, arch('Survivor')).casterCalc.map(K => Object.values(K.spd).map(x => x.base).join('/')).join(), '3/2/1');
    want('eldritch scion', make('Magus', 8, arch('Eldritch Scion')).casterCalc[0].ca + make('Magus', 8, arch('Eldritch Scion')).casterCalc[0].known[2].base, 'Cha' + make('Bard', 8).casterCalc[0].known[2].base);
    want('sage and empyreal', ['Sage', 'Empyreal'].map(w => make('Sorcerer', 5, c => { c.wildblooded = w; }).casterCalc[0].ca).join(), 'Int,Wis');
    want('casting abilities', [['Bard', 'Chronicler of Worlds'], ['Cleric', 'Elder Mythos Cultist'], ['Druid', 'Feyspeaker'], ['Inquisitor', 'Living Grimoire'], ['Paladin', 'Tortured Crusader'], ['Ranger', 'Dandy'], ['Spiritualist', 'Fractured Mind'], ['Witch', 'Seducer']].map(([c, a]) => make(c, 8, arch(a)).casterCalc[0].ca).join(), 'Int,Cha,Cha,Int,Wis,Cha,Cha,Cha');
    want('crossblooded', (r => r.known[1].base + ' ' + r.save.will.total)(make('Sorcerer', 5, arch('Crossblooded'))) + ' ' + (r => r.known[1].base + ' ' + r.save.will.total)(make('Sorcerer', 5)), '3 6 4 8');
    want('older eldritch scion save', JSON.stringify(fromSaved({ ...JSON.parse(JSON.stringify(blankFor('Magus'))), rev: 25, archetypes: ['Eldritch Scion'], prepared: { 1: ['Shield', 'Shield'] } }).spells), '{"1":["Shield"]}');
    // CB61 three casting classes; CB46 gloves of dueling
    { const r = make('Wizard', 9, c => { levels(['Wizard', 3], ['Cleric', 3], ['Druid', 3])(c); c.prepared3 = { 1: ['Entangle'] }; }); want('three casters', r.casterCalc.map(K => K.ci.cls + K.cl + ' ' + bookWithBonus(K)[1]).join() + ' ' + VIEWS.spells(r).split('id="caster-').length, 'Wizard3 undefined,Cleric3 undefined,Druid3 Entangle 4'); }
    want('gloves of dueling', make('Fighter', 9, c => { gear('Gloves of Dueling')(c); c.wt = { 5: 'Blades, Heavy' }; c.attacks = [{ weapon: 'Longsword' }]; }).attacks[0].its.join('/'), '15/10');
    // CB57 prestige numbers, CB59 aligned class
    { const r = make('Sorcerer', 13, levels(['Sorcerer', 5], ['Dragon Disciple', 8])); want('dragon disciple 8', [r.abil.Str.total, r.abil.Con.total, r.abil.Int.total, r.ac.parts.filter(p => p.type === 'natural').map(p => p.v).join()].join(), '18,14,16,3');
      want('its natural armor adds to a race\'s', make('Sorcerer', 13, levels(['Sorcerer', 5], ['Dragon Disciple', 8]), 'Sahuagin').ac.parts.filter(p => p.type === 'natural' && p.on).reduce((t, p) => t + p.v, 0), 6); }
    const part = (cls, n, get, re) => get(make('Fighter', 5 + n, levels(['Fighter', 5], [cls, n]))).parts.filter(p => re.test(p.src)).map(p => p.v).join();
    want('duelist', [part('Duelist', 8, r => r.init, /reaction/), part('Duelist', 4, r => r.save.ref, /grace/)].join(), '4,2'); want('proctor, exalted, asavir', [part('Proctor', 1, r => r.save.will, /soultended/), part('Exalted', 2, r => r.save.fort, /vitality/), part('Asavir', 10, r => r.save.ref, /blessing/)].join(), '2,2,1');
    want('halfling opportunist', (r => r.save.ref.parts.filter(p => p.type === 'racial' && p.on).map(p => p.v).join())(make('Rogue', 9, levels(['Rogue', 5], ['Halfling Opportunist', 4]), 'Halfling')), 3);
    want('heritor knight', [part('Heritor Knight', 2, r => r.save.will, /honor/), make('Paladin', 7, levels(['Paladin', 5], ['Heritor Knight', 2])).save.will.parts.filter(p => /honor/.test(p.src)).length].join(), '5,0');
    want('delver, spy, savant', [part('MathFinder Delver', 4, r => r.init, /vigilant/), part('Master Spy', 5, r => r.skill.Bluff, /deception/), part('MathFinder Savant', 4, r => r.skill.Spellcraft, /scholar/), part('Shieldmarshal', 1, r => r.skill.Perception, /eye for/)].join(), '2,5,2,2');
    { const r = make('Oracle', 10, levels(['Oracle', 5], ['Evangelist', 5])); want('evangelist', [r.casterCalc[0].cl, r.casterCalc[0].maxSpell, choiceSlots('Oracle', levelsIn('Oracle')).filter(s => s.sp.id === 'rev').length, r.bab, r.ac.parts.filter(p => /grace/.test(p.src)).map(p => p.v).join()].join(), '9,4,3,6,1'); }
    want('evangelist picks its class', make('Fighter', 10, c => { levels(['Fighter', 4], ['Cleric', 3], ['Evangelist', 3])(c); c.choices.Evangelist = { aligned: { 2: 'Cleric' } }; }).casterCalc[0].cl, 5);
    want('hidden name 195 warden', make('Druid', 11, levels(['Druid', 5], ['Hidden Name 195 Warden', 6])).casterCalc[0].cl, 8);
    // CB66 tomes
    want('tome of clear thought', make('Fighter', 10, c => { c.inherent = { Int: 4 }; }).ranksAvail.total - make('Fighter', 10).ranksAvail.total, 20);
    // CB58 prestige classes with their own spells, CB60 psychic casters, CB70 feat checks never crash
    { const r = make('Rogue', 15, levels(['Rogue', 5], ['Hidden Mantis Order Assassin', 10])), K = r.casterCalc[0]; want('hidden mantis order assassin', [K.ca, K.cl, K.known[4].base, K.spd[4].base, listSpells(1).some(x => x.n === 'Obscuring Mist'), listSpells(1).some(x => x.n === 'Magic Missile'), listSpells(1).some(x => x.n === 'Disguise Self')].join(), 'Cha,10,2,1,true,false,true'); }
    want('prophet of hidden prophet of wealth', (r => r.casterCalc[0].ci.cls + r.casterCalc[0].cl)(make('Rogue', 9, levels(['Rogue', 5], ['Prophet of Hidden Prophet of Wealth', 4]))), 'Prophet of Kalistrade4');
    want('psychic is not arcane', [make('Psychic', 8, levels(['Psychic', 5], ['Eldritch Knight', 3])), make('Wizard', 8, levels(['Wizard', 5], ['Eldritch Knight', 3]))].map(r => r.casterCalc[0].cl).join(), '5,7');
    { make('Fighter', 10); const bad = []; for (const f of D.feats) try { checkFeat(f.n, 9); } catch (e) { bad.push(f.n); } want('feat checks', bad.slice(0, 5).join(), ''); }
    // CB62, CB63, CB64 companion attacks and feats
    const pet = (kind, lvl, ...f) => make('Druid', lvl, c => { c.bond = 'companion'; c.comp.kind = kind; c.comp.feats = f; }).comp, atks = c => c.attacks.map(a => `${a.n} ${a.atk} ${a.dmg}${a.secondary ? ' s' : ''}`).join('; ');
    { const none = [], lost = []; for (const a of D.companions) { const P = parseComp(a); for (const [adv, line] of [[false, P.start.attack], [true, P.adv && P.adv.attack]]) { if (!line || /^Str /.test(line)) { if (!adv) none.push(a.n); continue; } const n = (line.replace(/\([^)]*\)/g, '').match(/,|\bor\b|\band\b/g) || []).length + 1; if (attackList(line).length !== n) lost.push(a.n + ': ' + line); } }
      want('every companion attack is read', [...none, ...lost].join('|'), ''); }
    want('horse hooves are secondary', atks(pet('Horse', 1)), 'bite 3 1d4 +3; 2 hooves -2 1d6 +1 s');
    want('zebra hooves are primary', atks(pet('Zebra', 1)), 'bite 2 1d4 +2; 2 hooves 2 1d4 +2');
    want('one attack: 1.5 Str; camel spit is ranged', atks(pet('Camel', 1)), 'bite 4 1d4 +6; spit 3 ');
    want('elk', atks(pet('Elk', 1)), 'gore 2 1d6 +1; 2 hooves -3 1d3 +0 s'); want('pony: its only kind is primary', atks(pet('Pony', 1)), '2 hooves 2 1d3 +1');
    { const a = pet('Squid', 12).attacks, b = a.find(x => x.kind === 'bite'), t = a.find(x => /tentacle/.test(x.n)); want('squid tentacles', [b.atk - t.atk, t.secondary].join(), '5,true'); }
    { const base = pet('Wolf', 5), w = pet('Wolf', 5, 'Improved Natural Armor', 'Improved Natural Armor', 'Weapon Focus (bite)', 'Improved Natural Attack (bite)', 'Dodge'); want('companion feats', [w.ac.total - base.ac.total, w.attacks[0].atk - base.attacks[0].atk, base.attacks[0].dmg, w.attacks[0].dmg, w.cmd - base.cmd].join(), '3,1,1d6 +3,1d8 +3,1'); }
    { const ring = make('Druid', 5, c => { c.bond = 'companion'; c.comp.kind = 'Wolf'; c.comp.effects = 'AC deflection +2; AC armor +4'; }).comp; want('deflection in companion CMD', ring.cmd - pet('Wolf', 5).cmd, 2); }
    // CB67 Multiattack, CB69 Multitalented
    { const bite = more => make('Fighter', 6, c => { c.attacks = [{ weapon: 'Bite', hand: 'nat2', dmg: '1d6' }]; if (more) more(c); }).attacks[0].its[0]; want('Multiattack', bite(feats('Multiattack')) - bite(), 3); }
    { const hp = (race, more) => make('Fighter', 6, both(levels(['Fighter', 3], ['Wizard', 3]), c => { for (let l = 1; l <= 6; l++) c.fcb[l] = 'hp'; if (more) more(c); }), race) && fcbCount('hp', 6);
      want('Multitalented', [hp('Human'), hp('Half-Elf'), hp('Half-Elf', c => { c.favored2 = 'Rogue'; }), hp('Half-Elf') && fcbCount('hp', 6, 'Wizard')].join(), '3,6,3,3'); }
    // CB71 channel by alignment, CB72 mounts to ride
    { const quick = (cls, race, lvl, al, path) => { Object.assign(QB, { cls, race, level: lvl, align: al, picks: true, skills: false, path: path || '' }); qbBuild(); return calc(); };
      want('quick warpriests channel', ['NE', 'LG'].map(a => { quick('Warpriest', 'Human', 9, a); return C.channel; }).join(), 'negative,positive');
      const small = []; for (const race of ['Human', 'Halfling']) for (const lvl of [1, 4, 8]) for (const p of qbPaths('Cavalier')) { const r = quick('Cavalier', race, lvl, '', p.key); if (r.comp && !r.comp.none && !mountFits(r.comp.size)) small.push([race, lvl, p.bp.name, C.comp.kind].join(' ')); }
      want('quick mounts can be ridden', small.join('|'), ''); }
    // CB74 speeds of a race, with the skills that follow from them
    { const mv = r => r.moves.map(m => `${m.mode} ${m.ft}${m.man ? ' ' + m.man : ''}`).join(', '), alt = (...n) => c => { c.race.alts = n.map(x => ({ n: x, effect: altEffect(altRec(c.race.std, x)) })); }, race = (r, ...n) => make('Fighter', 2, alt(...n), r);
      want('racial speeds', ['Merfolk', 'Undine', 'Gillman', 'Triton', 'Grippli', 'Vanara', 'Strix', 'Wyvaran', 'Gathlain', 'Trox', 'Human'].map(r => mv(race(r))).join('; '),
        'swim 50; swim 30; swim 30; swim 40; climb 20; climb 20; fly 60 average; fly 30 clumsy; fly 40 poor; burrow 20; ');
      const at = (r, ...n) => { const x = race(r, ...n); return `${x.speed.total} ${mv(x)}`; };
      want('alternate traits change them', [at('Merfolk', 'Strongtail'), at('Merfolk', 'Secret Magic'), at('Goblin', 'Cave Crawler'), at('Strix', 'Wing-Clipped'), at('Gathlain', 'Symbiotic Imbalance'), at('Gathlain', 'Sticky Tendrils'), at('Gillman', 'Throwback'), at('Vanara', 'Tree Stranger'), at('Elf', 'Long-Limbed'), at('Sylph', 'Like the Wind')].join('; '),
        '15 swim 30; 5 swim 40; 20 climb 10; 30 fly 20 poor; 20 fly 40 average; 30 ; 30 ; 30 ; 35 ; 35 ');
      const sk = (r, s, ...n) => { const x = race(r, ...n).skill[s]; return x.parts.filter(p => p.on !== false && /speed|maneuver/.test(p.src)).reduce((t, p) => t + p.v, 0) + (x.cs ? ' class' : ''); };
      want('+8 on Swim and Climb, Fly by maneuverability', [sk('Undine', 'Swim'), sk('Merfolk', 'Swim'), sk('Grippli', 'Climb'), sk('Wyvaran', 'Fly'), sk('Gathlain', 'Fly'), sk('Strix', 'Fly'), sk('Human', 'Fly'), sk('Human', 'Swim')].join(), '8 class,8 class,8 class,-8 class,-4 class,0 class,0,0 class');
      want('racial +8 counts once', race('Deep One Hybrid').skill.Swim.parts.filter(p => p.on && p.type === 'racial').reduce((t, p) => t + p.v, 0), 8);
      const csk = (cls, r, s, ...n) => make(cls, 1, alt(...n), r).skill[s].cs; want('racial class skills', [csk('Fighter', 'Kobold', 'Stealth'), csk('Fighter', 'Green Martian', 'Ride'), csk('Fighter', 'Ghoran', 'Knowledge (planes)'), csk('Fighter', 'Human', 'Perception', 'Heart of the Fey'), csk('Fighter', 'Human', 'Perception'), csk('Fighter', 'Elf', 'Diplomacy', 'Fey Thoughts')].join(), 'true,true,true,true,false,false');
      C.race.mode = 'custom'; C.race.type = 'Humanoid'; C.race.traits = [{ n: 'Flight', effect: 'speed:fly =30' }, { n: 'Flight', effect: 'speed:fly +10' }]; { const r = calc(); want('custom race that flies', [mv(r), r.skill.Fly.cs].join(), 'fly 40 poor,true'); }
      want('variant ability tables add nothing', altEffect(altRec('Aasimar', 'Variant Aasimar Abilities')), ''); }
    // CB75 no Constitution
    { const w = (more, race) => make('Fighter', 4, c => { c.pointBuy.Con = 14; for (let l = 1; l <= 4; l++) c.fcb[l] = 'skill'; if (more) more(c); }, race), hum = w(null, 'Human'), wy = w(null, 'Wyrwood');
      want('wyrwood', [wy.mod.Con, abilText(wy.abil.Con), hum.hp.raw - wy.hp.raw, hum.save.fort.total - wy.save.fort.total, hpPerm(4)].join(), `0,—,${2 * 4 - 10},2,${wy.hp.raw}`);
      want('living machine has one', w(c => { c.race.alts = [{ n: 'Living Machine', effect: '' }]; }, 'Wyrwood').abil.Con.total, 14);
      want('a belt gives a construct nothing', w(c => { c.gear = [{ item: 'x', effects: 'Con enhancement +4' }]; }, 'Wyrwood').mod.Con, 0);
      const cust = type => w(c => { c.pointBuy.Cha = 18; c.race = { ...c.race, mode: 'custom', type, size: 'Medium', traits: [] }; }); const c0 = cust('Humanoid'), c1 = cust('Construct'), c2 = cust('Undead');
      want('custom construct and undead', [c1.hp.raw - c0.hp.raw, c2.hp.raw - c0.hp.raw, c2.save.fort.total - c0.save.fort.total].join(), [20 - 8, (c2.mod.Cha - 2) * 4, c2.mod.Cha - 2].join()); }
    // CB76, CB77, CB79, CB80, CB81 Quick build
    { const quick = (cls, lvl, more) => { Object.assign(QB, { name: '', cls, race: '', level: lvl, align: '', picks: true, skills: true, kit: true, path: '' }, more); qbBuild(); return calc(); };
      want('alchemists brew', [quick('Alchemist', 6), quick('Investigator', 3, { path: String(qbPaths('Investigator').find(p => !/^workshop/.test(p.key)).key) })].map(r => (r.skill['Craft (alchemy)'] || {}).r).join(), '6,3');
      want('a rogue has a pack and weapons', (r => [C.gear.length > 3, R.attacks.length > 0, R.wealth.left >= 0].join())(quick('Rogue (Unchained)', 1)), 'true,true,true');
      const empty = [], over = []; for (const cls of CLASSES.filter(c => CLS(c).kind !== 'prestige')) for (const l of [1, 5, 12]) { const r = quick(cls, l); if (!C.gear.length) empty.push(cls + l); if (r.wealth.left < 0) over.push(cls + l); } want('every class gets a kit it can pay for', [empty.join(), over.join()].join('|'), '|');
      quick('Monk', 1, { name: ' Tam ' }); want('name asked, gold by class', [C.name, C.wealth].join(), 'Tam,35'); quick('Fighter', 1); want('no name: not the plan', [C.name, C.wealth, QB.name].join(), 'New fighter,175,'); want('wizard gold', (quick('Wizard', 1), C.wealth), 70);
      quick('Fighter', 1, { kit: false }); want('without a kit', C.gear.length, 0);
      const ph = qbPaths('Fighter').find(p => p.bp.name === 'The Phalanx Wall').key, hold = l => { quick('Fighter', l, { path: ph }); return C.attacks.map(a => a.weapon + ' ' + a.hand).join('+') + (shieldInUse(collectEffects()) ? ' shield' : ''); };
      want('phalanx wall', [hold(1), hold(4)].join('; '), 'Longsword one shield; +1 longspear one shield');
      make('Fighter', 1); C.wealth = 175; levelUp && want('usual wealth', [wealthIsUsual('Fighter', 1), (C.wealth = 150, wealthIsUsual('Fighter', 1)), (C.wealth = 900, wealthIsUsual('Fighter', 1)), usualWealth('Monk', 5)].join(), 'true,true,false,10500');
      C.wealth = 175; switchClass('Wizard'); want('gold follows the class', C.wealth, 70); C.wealth = 999; switchClass('Fighter'); want('a typed budget stays', C.wealth, 999); }
    // Elephant in the Room: the table's six findings
    { const e = (cls, lvl, more) => make(cls, lvl, both(c => { c.eitr = true; }, more || (() => { })));
      const two = { Acrobatic: ['Acrobatics', 'Fly'], Alertness: ['Perception', 'Sense Motive'], 'Animal Affinity': ['Handle Animal', 'Ride'], Athletic: ['Climb', 'Swim'], Deceitful: ['Bluff', 'Disguise'], 'Deft Hands': ['Disable Device', 'Sleight of Hand'], 'Magical Aptitude': ['Spellcraft', 'Use Magic Device'], Persuasive: ['Diplomacy', 'Intimidate'], 'Self-Sufficient': ['Heal', 'Survival'], Stealthy: ['Escape Artist', 'Stealth'] }, bad = [];
      for (const [f, sks] of Object.entries(two)) for (const [lvl, v] of [[1, 2], [10, 4]]) { const rk = c => { for (const s of sks) c.skills[s] = lvl; }, a = e('Fighter', lvl, rk), b = e('Fighter', lvl, both(rk, feats(f))); if (sks.some(s => b.skill[s].total - a.skill[s].total !== v)) bad.push(f + lvl); }
      want('EitR skill feats', bad.join(), '');
      const twf = (lvl, on, ...f) => { const r = make('Fighter', lvl, both(c => { c.eitr = on; c.attacks = [{ weapon: 'Short sword', hand: 'main' }, { weapon: 'Short sword', hand: 'off' }]; }, feats('Two-Weapon Fighting', ...f))); return r.attacks[1].its.length; };
      want('EitR two-weapon attacks', [twf(5, true, 'Greater Two-Weapon Fighting'), twf(6, true, 'Greater Two-Weapon Fighting'), twf(11, true, 'Greater Two-Weapon Fighting'), twf(11, false, 'Improved Two-Weapon Fighting'), twf(11, false, 'Improved Two-Weapon Fighting', 'Greater Two-Weapon Fighting'), twf(11, true)].join(), '1,2,3,2,3,1');
      const dex = c => { c.pointBuy.Str = 10; c.pointBuy.Dex = 18; }; want('Agile Combatant', e('Rogue', 4, both(dex, feats('Agile Combatant'))).cmb.total - e('Rogue', 4, dex).cmb.total, 4);
      const wf = (on, f, w) => { const r = make('Fighter', 8, both(c => { c.eitr = on; c.attacks = [{ weapon: w, hand: 'one' }]; }, feats(...f))), a = r.attacks[0]; return [a.parts, a.dmgParts].map(l => l.filter(p => /^(Greater )?Weapon/.test(p.src)).reduce((t, p) => t + p.v, 0)).join('/') + ' ' + a.crit; };
      const F = ['Weapon Focus (longsword)', 'Weapon Specialization (longsword)', 'Improved Critical (longsword)'], G = ['Weapon Focus (blades, heavy)', 'Weapon Specialization (blades, heavy)', 'Improved Critical (blades, heavy)'];
      want('EitR weapon groups', [wf(false, F, 'Greatsword'), wf(true, F, 'Greatsword'), wf(true, G, 'Greatsword'), wf(true, G, 'Longsword'), wf(true, G, 'Dagger')].join('; '), '0/0 19-20/x2; 1/2 17-20/x2; 1/2 17-20/x2; 1/2 17-20/x2; 0/0 19-20/x2');
      e('Fighter', 8, both(c => { c.bonusFeats = []; }, feats(...G))); want('group prerequisites', ['Weapon Specialization (blades, heavy)', 'Weapon Specialization (longsword)', 'Weapon Specialization (dagger)'].map(n => checkFeat(n, 8).bad.length).join(), '0,0,1');
      const um = (on, cls, ...f) => { make(cls, 1, both(c => { c.eitr = on; }, feats(...f))); return unarmedDice(); }; want('Unarmed Combatant', [um(true, 'Fighter', 'Unarmed Combatant'), um(true, 'Fighter'), um(true, 'Monk'), um(false, 'Fighter', 'Improved Unarmed Strike')].join(), '1d6,1d3,1d6,1d3');
      const need = D.eitr.feats.filter(f => JSON.stringify(f.req || {}).includes('Unarmed Combatant')).map(f => f.n); want('a feat asks for it', need.length > 0, true);
      want('monk and brawler hold it', ['Monk', 'Brawler', 'Fighter'].map(c => { e(c, 1); return need.some(n => checkFeat(n, 1).bad.some(b => /Unarmed Combatant/.test(b))); }).join(), 'false,false,true'); }
    // archetypes: what they take away and what they give (CB82 to CB84)
    { const names = (cls, lvl, arch, more) => { make(cls, lvl, both(c => { c.archetypes = arch; }, more || (() => { }))); return r20Features({}).map(f => lc(f.name).replace(/’/g, "'")); };
      const has = (list, ...w) => w.filter(x => list.some(n => n.startsWith(x))).join();
      const PERF = ['bardic performance', 'countersong', 'distraction', 'fascinate', 'inspire', 'suggestion', 'dirge of doom'];
      const ar = names('Bard', 10, ['Archaeologist']);
      want('Archaeologist: gone', has(ar, ...PERF, 'versatile', 'well-versed'), ''); want('Archaeologist: gained', has(ar, "archaeologist's luck", 'clever explorer', 'uncanny dodge', 'trap sense', 'rogue talents', 'evasion', 'advanced talent'), "archaeologist's luck,clever explorer,uncanny dodge,trap sense,rogue talents,evasion");
      want('its luck is explained', /^(Source[^\n]*\n+)?Archaeologist.s Luck \(Ex\): Fortune favors[^]*4th|17th level\.?$/.test(r20Features({}).find(f => /Luck/.test(f.name)).desc.trim()), true);
      const luck = calc(); want('luck rounds', luck.perf.total, 4 + luck.mod.Cha); want('no inspire courage', luck.courage, 0); want('no performance feature', hasFeature('bardic performance', 10), false);
      want('a plain bard keeps them', has(names('Bard', 10, []), ...PERF), PERF.join()); want('so does an arcane duelist', hasFeature('bardic performance', 10) && (make('Bard', 5, c => { c.archetypes = ['Arcane Duelist']; }), hasFeature('bardic performance', 5)), true);
      const gone = (cls, a, f) => { make(cls, 10, c => { c.archetypes = [a]; }); return replacedBy(f) === a; };
      want('replaced, as the text says', [['Ranger', 'Divine Tracker', "hunter's bond"], ['Witch', 'Gravewalker', "witch's familiar"], ['Paladin', 'Gray Paladin', 'divine grace'], ['Cavalier', 'Huntmaster', "cavalier's charge"], ['Alchemist', 'Vaultbreaker', 'throw anything'], ['Cleric', 'Foundation of Faith', 'channel energy'], ['Rogue', 'Eldritch Scoundrel', 'uncanny dodge'], ['Duettist', 'Duettist', 'well-versed']].map(([c, a, f]) => gone(c === 'Duettist' ? 'Bard' : c, a, f)).join(), Array(8).fill('true').join());
      const comp = (a, l) => { make('Ranger', l, c => { c.archetypes = a ? [a] : []; c.hbond = 'companion'; }); return compLevel(); }; want('ranger companions', [comp('', 12), comp('Divine Tracker', 12), comp('Beast Master', 5), comp('Beast Master', 12), comp('Horse Lord', 8)].join(), '9,0,2,12,5');
      want('every archetype feature has its text', D.archetypes.flatMap(a => (a.gives || []).filter(([n]) => { const s = archSpots(a).find(x => x.n === n); return !s || s.end - s.at < 15; }).map(([n]) => a.n + ': ' + n)).slice(0, 5).join('; '), '');
      want('levels', [['Beast Master', 'Strong Bond'], ['Archaeologist', 'Advanced Talent'], ['Armor Master', 'Fortification']].map(([a, f]) => (ARCH.get(lc(a)).gives.find(x => x[0] === f) || [])[1]).join(), '12,12,9');
      want('a changed feature keeps its number', names('Rogue', 9, ['Sniper']).filter(n => /^sneak/.test(n)).join() + '; ' + names('Druid', 8, ['Bear Shaman']).filter(n => /^wild shape/.test(n)).join(), 'sneak attack +5d6; wild shape');
      want('two steps of one feature combine', archConflicts(['Chirurgeon', 'Wasteland Blightbreaker']).length, 0); want('a real clash is still one', archConflicts(['Archaeologist', 'Arcane Duelist']).length > 0, true);
      want('ranger 5 names its picks', names('Ranger', 5, [], c => { c.fe = { 1: 'Undead', 5: 'Dragon' }; c.feInc = { 5: '1' }; c.ftr = { 3: 'Forest (coniferous and deciduous)' }; }).filter(n => /^favored/.test(n)).join('; '), 'favored enemy: undead +4, dragon +2; favored terrain: forest (coniferous and deciduous) +2'); }
    // The Elephant in the Room: a plan's feats fitted to the house rules, feats a class already gives
    { const plan = (cls, re, l, on) => { C = blankFor(cls); C.eitr = on; const p = qbPaths(cls).find(x => re.test(x.bp.name)); Object.assign(QB, { cls, race: '', level: l, path: p.key, align: '', picks: true, skills: true, kit: false, eitr: null }); qbBuild(); R = calc(); return featSlots().filter(s => !s.fixed).map(s => s.bonus != null ? C.bonusFeats[s.bonus].n : C.feats[s.key] || '-'); };
      const g = plan('Brawler', /Caster-Killer/, 4, true); want('EitR stays on', C.eitr, true); want('no feat wasted', g.filter(n => /^(Power Attack|Improved Grapple|Unarmed Combatant)$/.test(n)).join(), ''); want('slots used', g.includes('-') || g.length < 4, false);
      const g0 = plan('Brawler', /Caster-Killer/, 4, false); want('off: the plan as written', [C.eitr, g0.includes('Power Attack'), g0.includes('Improved Grapple')].join(), 'false,true,true');
      const bad = [], early = []; let plans = 0, changed = 0, worst = 0;
      for (const cls of CLASSES.filter(c => CLS(c).kind !== 'prestige')) for (const p of qbPaths(cls).slice(0, 4)) {
        C = blankFor(cls); C.eitr = true; C = fromBuildPath(p.g, p.bp); C.level = 9; const t0 = performance.now(), r = eitrRefit(); worst = Math.max(worst, performance.now() - t0); plans++; if (r.freed.length + r.swapped.length) changed++;
        if (C.level !== 9) early.push(p.bp.name); const names = [];
        atFullLevel(() => { for (const s of featSlots().filter(s => !s.fixed)) { const n = s.bonus != null ? C.bonusFeats[s.bonus].n : C.feats[s.key]; if (!n) continue; if (names.includes(lc(n)) && !featRepeats(n)) bad.push(p.bp.name + ': twice ' + n); names.push(lc(n)); if (eitrSlotIssue(n) || featGivenBy(n, s.lvl)) bad.push(p.bp.name + ': ' + n); } });
        const again = JSON.stringify([C.feats, C.bonusFeats]); eitrRefit(); if (JSON.stringify([C.feats, C.bonusFeats]) !== again) bad.push(p.bp.name + ': not settled'); }
      want('every plan fits', bad.slice(0, 6).join('; '), ''); want('level kept', early.join(), ''); want('plans that changed', changed > plans / 3, true); want('fast', worst < 1500, true); info.push(`refit: ${plans} plans, ${changed} changed, slowest ${Math.round(worst)} ms`);
      const put = (cls, on, n) => { make(cls, 4, c => { c.eitr = on; c.pointBuy.Dex = 14; }); const s = featSlots().find(x => x.key === 'c1'); C.feats.c1 = n; return checkFeat(n, 1, s).bad.some(b => /already/i.test(b)); };
      want('flags what a class gives', [put('Brawler', true, 'Unarmed Combatant'), put('Fighter', true, 'Unarmed Combatant'), put('Wizard', false, 'Scribe Scroll'), put('Sorcerer', false, 'Eschew Materials'), put('Wizard', false, 'Toughness')].join(), 'true,false,true,true,false');
      make('Brawler', 4, c => { c.eitr = true; c.feats = { c1: 'Power Attack', c3: 'Toughness' }; }); tab = 'feats'; render(); want('button on the Feats tab', !!document.querySelector('[data-act="eitrRefit"]'), true); eitrRefit(); render(); want('gone after', [!!document.querySelector('[data-act="eitrRefit"]'), C.feats.c1].join(), 'false,Toughness'); }
    // v0.30: archetypes that attack another way, choices that change the numbers
    { const mk = (cls, arch, l, f) => { C = blank(); C.cls = cls; C.level = l; C.classLevels = []; C.archetypes = arch ? [arch] : []; C.pointBuy = { Str: 14, Dex: 14, Con: 12, Int: 10, Wis: 18, Cha: 10 }; ensureLevels(); if (f) f(); return calc(); }, W = (weapon, more) => Object.assign({ weapon, abil: 'Dex', dmgAbil: 'none', hand: 'one' }, more);
      const row = (R, i = 0) => { const a = R.attacks[i]; return `${a.abil} ${a.its.join('/')} ${a.dmg} ${a.crit}`; }, zen = l => mk('Monk', 'Zen Archer', l, () => { C.attacks = [W('+1 Composite longbow', { dmgAbil: 'Str' })]; C.choices = { Monk: { bow: { 2: 'Composite longbow' } } }; });
      want('Zen Archer 1: Dex, flurry with the bow', row(zen(1), 2), 'Dex 2/2 1d8 +3 x3'); want('... Wis from 3rd', row(zen(3)), 'Wis 8 1d8 +3 x3'); want('... flurry at 15', row(zen(15), 2), 'Wis 19/19/14/14/9/9 1d8 +5 x3');
      want('Bolt Ace: Dex to damage and +1 multiplier', row(mk('Gunslinger', 'Bolt Ace', 9, () => { C.attacks = [W('+1 light crossbow')]; C.choices = { Gunslinger: { xbow: { 5: 'Light crossbow' } } }; })), 'Dex 12/7 1d8 +3 19-20/x3');
      want('Techslinger', row(mk('Gunslinger', 'Techslinger', 9, () => { C.attacks = [W('Laser pistol', { dmg: '1d8' })]; C.choices = { Gunslinger: { tech: { 5: 'Laser Pistol' } } }; })), 'Dex 11/6 1d8 +2 x2');
      const riv = m => { const R = mk('Medium', 'Hidden Name 90 Spirit Channeler', 7, () => { C.choices = { Medium: { mind: { 1: m } } }; }); return R.ca + R.dcBase; }; want('Hidden Name 90 Spirit Channeler casts with Wisdom', riv('Wis'), 'Wis14');
      mk('Witch', 'Wyrm Witch', 8, () => { C.choices = { Witch: { patron: { 1: 'Metallic' } } }; }); want('Wyrm Witch patron', Object.values(choiceSpells('Witch', 8)).join(), 'Protection from Evil,Weapon of Awe,Heroism,Dispel Evil');
      const held = (cls, a) => { mk(cls, a, 5); const P = profHeld(); return ['longsword', 'pistol', 'musket', 'light crossbow'].filter(w => weaponProf(EQUIP.get(w), 'one', P)).join() + '|' + profList().armor.join(); };
      want('Musket Master', held('Gunslinger', 'Musket Master'), 'longsword,musket,light crossbow|light armor'); want('Ecclesitheurge', held('Cleric', 'Ecclesitheurge'), 'light crossbow|'); want('Skulking Slayer', held('Rogue', 'Skulking Slayer'), 'light crossbow|light armor'); want('Gun Tank', held('Gunslinger', 'Gun Tank').includes('heavy armor'), true);
      want('armor without the proficiency is flagged', openItems(mk('Vigilante', 'Brute', 5, () => { C.gear = [{ item: 'Breastplate', effects: 'AC armor +6; maxdex =3; acp =-4' }]; })).some(o => o.id === 'armorprof'), true);
      const pr = (base, b, cls, k, ch) => { const go = x => { C = blank(); C.cls = base; C.level = b + k; C.classLevels = [...Array(b).fill(base), ...Array(20 - b).fill(cls)]; ensureLevels(); C.pointBuy.Int = 18; C.alignment = 'LG'; C.choices = { [cls]: x }; return calc(); }; return [go({}), go(ch)]; };
      let [a, b] = pr('Wizard', 9, 'Loremaster', 9, { secret: { 3: 'Weapon trick', 5: 'Dodge trick', 7: 'Secrets of inner strength' } }); want('Loremaster secrets', [b.cmb.total - a.cmb.total, b.ac.total - a.ac.total, b.save.will.total - a.save.will.total].join(), '1,1,2');
      [a, b] = pr('Rogue', 5, 'MathFinder Field Agent', 6, { training: { 3: 'Sneak Attack +1d6', 1: 'Skill Specialization' }, trainSkill: { 1: 'Fly' } }); want('Field Agent training', [b.sneak.total - a.sneak.total, b.skill.Fly.cs].join(), '1,true');
      [a] = pr('Fighter', 7, 'Stalwart Defender', 7, {}); want('Stalwart Defender DR', sheetDefenses(a).includes('DR 3/—'), true);
      want('every prestige pick has its text', Object.entries(PRESTIGE_CHOICES).flatMap(([c, l]) => l.flatMap(sp => sp.from ? sp.from({ k: 10, cls: c, key: '10' }).filter(r => r.text === '').map(r => r.n) : [])).join(), ''); }
    // v0.30: racial traits where the player picks the skill
    { const mk = (cls, l, race, alts, picks) => make(cls, l, c => { c.race.alts = alts.map(n => ({ n, effect: altEffect(altRec(race, n)) })); c.race.picks = picks; }, race), got = (R, k) => R.E.filter(e => e.t === 'skill:' + k && /^Race/.test(e.src)).map(e => e.type + e.v).join() + (R.skill[k] && R.skill[k].cs ? ' cs' : '');
      const P = 'Shards of the Past'; let r = mk('Fighter', 6, 'Samsaran', [], { [P]: { 0: 'Stealth', 1: 'Perception' } }); want(P, got(r, 'Stealth') + '; ' + got(r, 'Perception'), 'racial2 cs; racial2 cs');
      const M = 'Memories Beyond Death', K = 'Knowledge (arcana)'; want('a bonus only where the class has it', got(mk('Bard', 6, 'Elf', [M], { [M]: { 0: K } }), K) + '; ' + got(mk('Fighter', 6, 'Elf', [M], { [M]: { 0: K } }), K), 'racial1 cs;  cs');
      want('Curiosity', got(mk('Bard', 6, 'Catfolk', ['Curiosity'], {}), 'Knowledge (local)'), 'racial2 cs'); r = mk('Fighter', 9, 'Human', ['Heart of the Fields'], {}); want('half the level, open until picked', [racePicksOpen().length, Object.values(stepTodos(r, [])).flat().some(t => /choices of your racial traits/.test(t.t) && !t.done)].join(), '1,true'); quickPicks(); want('quick build picks it', [racePicksOpen().length, racePickText('Heart of the Fields').endsWith('+4')].join(), '0,true');
      C.race.stdEffect = 'skill:Craft +4'; C.race.picks = { 'Heart of the Fields': { 0: 'Craft' } }; want('not added twice', racePickEffects().length, 0);
      C = blank(); C.race.mode = 'custom'; C.race.traits = [{ n: 'Skill Bonus', param: 'Stealth', effect: '' }, { n: 'Skill Training', param: '', effect: '' }]; C.race.picks = { 'Skill Training': { 0: 'Climb' } }; r = calc(); want('race builder', got(r, 'Stealth') + '; ' + got(r, 'Climb'), 'racial2; ' + ' cs');
      want('every trait in the list exists', Object.keys(RACE_PICKS).filter(k => { const [ra, n] = k.split('|'); return ra === 'custom' ? !RB.traits.get(lc(n)) : !D.racial_traits.some(t => (ra === '*' || t.race === ra) && t.n === n); }).join(), ''); }
    // v0.30: no guide plan is left with a feat that breaks an Elephant in the Room requirement the plan met before
    { const bad = []; let plans = 0, worst = 0;
      for (const cls of CLASSES.filter(c => CLS(c).kind !== 'prestige')) for (const p of qbPaths(cls)) {
        C = blankFor(cls); C = fromBuildPath(p.g, p.bp); plans++; const broken = () => atFullLevel(() => featSlots().filter(s => !s.fixed).map(s => [s, s.bonus != null ? C.bonusFeats[s.bonus].n : C.feats[s.key]]).filter(([s, n]) => n && checkFeat(n, s.lvl, s).bad.length).map(([, n]) => lc(n)));
        C.eitr = false; const was = new Set(broken()); C.eitr = true; const t0 = performance.now(); eitrRefit(); worst = Math.max(worst, performance.now() - t0); for (const n of broken()) if (!was.has(n)) bad.push(p.bp.name + ': ' + n); }
      want('plans still legal under Elephant in the Room', bad.slice(0, 6).join('; '), ''); info.push(`refit: ${plans} plans checked for requirements, slowest ${Math.round(worst)} ms`);
      C.eitr = true; want("house-rule feats with an apostrophe", ["Gorgon's Fist", "Medusa's Wrath"].map(n => !!FEAT_E.get(lc(n))).join(), 'true,true'); }
    // v0.31: picks an archetype takes away at some levels or altogether; spells opposed to the alignment (CB87)
    { const mk = (cls, l, a, al, god) => { C = blankFor(cls); C.level = l; C.eitr = false; C.archetypes = a ? [a] : []; C.alignment = al || ''; C.deity = god || ''; ensureLevels(); useClass(cls); return R = calc(); };
      const at = (cls, a, id) => { mk(cls, 20, a); return choiceSlots(cls, 20).filter(s => s.sp.id === id).map(s => s.key).join(); };
      for (const [cls, a, id, exp] of [['Paladin', '', 'mercy', '3,6,9,12,15,18'], ['Paladin', 'Virtuous Bravo', 'mercy', ''], ['Paladin', 'Divine Hunter', 'mercy', '3,9,12,15,18'], ['Paladin', 'Knight of Coins', 'mercy', '6,12,18'], ['Paladin', 'Holy Gun', 'bond', ''], ['Occultist', 'Tome Eater', 'impl', '1,1_2,2,10,14,18'],
        ['Barbarian', 'Mad Dog', 'rage', '4,8,12,16,20'], ['Barbarian (Unchained)', 'Mad Dog', 'rage', '4,8,12,16,20'], ['Witch', '', 'hex', '1,2,4,6,8,10,12,14,16,18,20'], ['Witch', 'White-Haired Witch', 'hex', ''], ['Witch', 'Havocker', 'hex', ''], ['Witch', 'Hagbound', 'hex', '6,16,18'], ['Shaman', 'Speaker for the Past', 'hex', '2,4,8,10,12,16,18,20'],
        ['Shifter', 'Style Shifter', 'aspect', ''], ['Vigilante', 'Zealot', 'spec', ''], ['Alchemist', 'Alchemical Sapper', 'disc', '2,4,8,10,12,14,16,18,20,20_2,20_3'], ['Inquisitor', 'Sin Eater', 'domain', '']]) want(`${a || cls}: ${id}`, at(cls, a, id), exp);
      const bonus = (cls, a, p) => { mk(cls, 20, a); return featSlots().map(s => s.key).filter(k => p.test(k)).join(); }; want('fighter bonus feats', bonus('Fighter', 'Skirmisher', /^fb/), 'fb1,fb4,fb6,fb8,fb10,fb12,fb14,fb16,fb18,fb20'); want('wizard bonus feats', bonus('Wizard', 'Primalist', /^wz/), 'wz1,wz15,wz20'); want('ranger style feats', bonus('Ranger', 'Falconer', /^rs\d/), 'rs2,rs10,rs14,rs18');
      mk('Ranger', 20, 'Warden'); want('favored enemies', R.ranger.fe.length + ' ' + R.ranger.ft.length, '1 4'); const line = l => { mk('Paladin', l, 'Knight of Coins'); return sheetFeatures().filter(f => f.n === 'Mercy' && !f.rep).length; }; want('on the sheet from the first one kept', line(4) + ' ' + line(6), '0 1');
      want('only picks the class has', D.archetypes.filter(a => a.less).flatMap(a => { const cs = CLASSES.filter(c => archKey(c) === a.cls || lc(c) === a.cls); return Object.entries(a.less).filter(([n, l]) => l && l.some(k => !cs.some(c => lc(rowFeatures(c, k, true).join()).replace(/’/g, "'").replace('combat feat', 'feat').includes(n)))).map(([n]) => a.n + ': ' + n); }).slice(0, 5).join('; '), '');
      const no = (cls, a, al, god, s) => { mk(cls, 9, a, al, god); return spellBarred(SPELL.get(lc(s)), cls); }, PE = 'Protection from Evil';
      want('neutral evil cleric', no('Cleric', '', 'NE', '', PE), 'a good spell, but you are evil'); want('neutral evil druid', !!no('Druid', '', 'NE', '', 'Burst of Radiance'), true); want("the deity's side", no('Cleric', '', 'N', 'Hidden Hell Prince', PE), 'a good spell, but your deity is evil'); want('lawful against chaotic', !!no('Warpriest', '', 'LG', '', 'Protection from Law'), true);
      want('allowed', [no('Cleric', '', 'N', '', PE), no('Cleric', '', 'LG', '', PE), no('Oracle', '', 'NE', '', PE), no('Shaman', '', 'NE', '', PE), no('Wizard', '', 'NE', '', PE), no('Inquisitor', 'Infiltrator', 'NE', '', PE)].join(''), ''); want('zealot, appeaser', !!no('Vigilante', 'Zealot', 'NE', '', PE) + ' ' + !!no('Cleric', 'Appeaser', 'LN', '', PE), 'true true');
      mk('Cleric', 5, '', 'NE'); C.prepared = { 1: [PE, 'Bless'] }; R = calc(); tab = 'spells'; render(); want('open item names it', openItems(R).filter(o => /^spellalign/.test(o.id)).map(o => o.body.includes(PE) + ' ' + o.body.includes('Bless')).join(), 'true false'); const list = document.querySelector('[data-picker="sp1"]').getAttribute('list'), offers = () => (fillList(list), [...document.getElementById(list).options]).some(o => o.value === PE);
      want('not suggested', offers(), false); want('no add button', [...document.querySelectorAll('[data-act="addRatedSpell"]')].some(b => spellBarred(SPELL.get(lc(b.dataset.n)), 'Cleric')), false); C.alignment = 'NG'; render(); want('suggested to a good one', offers(), true); }
//NEXT
    return { fails, n, info };
  });
  out.fails.push(...errors.map(e => 'page error: ' + e)); for (const f of out.fails) console.log('FAIL ' + f);
  for (const l of out.info) console.log(l);
  console.log(`${out.n} checks; ${out.fails.length} failures`); await browser.close(); process.exit(out.fails.length ? 1 : 0);
})();
