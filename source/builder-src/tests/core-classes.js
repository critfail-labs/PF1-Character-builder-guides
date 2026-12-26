// Core and base classes (v0.42): what domains, bloodlines and arcane schools always give, class defenses, situations,
// fighter training and the archetype rows added for them. Expected values are worked out from the printed rules text.
// Usage: node tests/core-classes.js <page>. Prints FAIL lines and exits 1 on any failure.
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
    // a human with 16 in every ability, no gear, no traits
    const make = (cls, level, more = {}, arch = []) => { C = blankFor(cls); C.level = level; C.eitr = false; C.gear = []; C.traits = []; Object.assign(C.pointBuy, { Str: 16, Dex: 16, Con: 16, Int: 16, Wis: 16, Cha: 16 });
      C.race = { ...C.race, mode: 'standard', std: 'Human', alts: [] }; C.archetypes = [].concat(arch); Object.assign(C, more); ensureLevels(); useClass(cls); return R = calc(); };
    const pick = (cls, o) => ({ choices: { [cls]: Object.fromEntries(Object.entries(o).map(([k, v]) => [k, typeof v === 'object' ? v : { 1: v }])) } });
    const defs = () => defenseList(R.E).map(d => d.txt).join(', '), conds = () => condEffects(R.E).map(c => c.txt).join(', ');
    const skill = s => R.skill[s].total, fly = m => (R.moves.find(x => x.mode === m) || {}).ft || 0;
    const slots = re => featSlots().filter(s => re.test(s.why)).map(s => s.fixed || (s.allow || {}).txt || 'open').join(', ');

    // every row names an option and a power that exist, and reads as effects at every level
    for (const [kind, opts] of Object.entries(POWER_FX)) for (const [o, rows] of Object.entries(opts)) {
      const recs = (kind === 'domain' ? D.domains : D.options[kind]).filter(r => optBare(r.n) === o); want(`${kind} ${o} exists`, recs.length > 0, true);
      for (const p of Object.keys(rows)) if (p) want(`${kind} ${o}: ${p} exists`, recs.some(r => powersIn(r.text).some(x => plainName(x.n) === plainName(p))), true);
    }
    for (const b of D.options.bloodline) { make('Sorcerer', 20, { bloodline: b.n, ...pick('Sorcerer', { dragon: 'Black', element: 'Air', luckSave: { 3: 'Will' }, schoolPower: { 15: 'Evocation' } }) }); want(`${b.n}: reads`, R.bad.length, 0); want(`${b.n}: five powers`, R.sorc.powers.length, /^(Scorpion)/.test(b.n) ? 4 : 5); }
    for (const s of D.options.school) { make('Wizard', 20, { school: s.n, ...pick('Wizard', { energy: 'Fire', ability: { 1: 'Dex', 20: 'Con' }, undead: 'Turn Undead' }) }); want(`${s.n}: reads`, R.bad.length, 0); }
    for (const d of D.domains) { make('Cleric', 20, { domains: [d.n, ''] }); want(`${d.n}: reads`, R.bad.length, 0); }

    // domains
    const speed0 = make('Cleric', 1).speed.total; want('Travel speed', make('Cleric', 1, { domains: ['Travel', ''] }).speed.total, speed0 + 10); want('Portal has no speed', make('Cleric', 1, { domains: ['Portal Subdomain', ''] }).speed.total, speed0); want('Trade keeps it', make('Cleric', 1, { domains: ['Trade Subdomain', ''] }).speed.total, speed0 + 10);
    const will0 = make('Cleric', 10).save.will.total; want('Protection 10', make('Cleric', 10, { domains: ['Protection', ''] }).save.will.total, will0 + 3);
    make('Cleric', 6, { domains: ['Fire', ''] }); want('Fire 6', defs(), 'Resist fire 10'); make('Cleric', 20, { domains: ['Fire', ''] }); want('Fire 20', defs(), 'Immune fire'); make('Cleric', 6, { domains: ['Ash Subdomain', ''] }); want('Ash replaces it', defs(), '');
    make('Cleric', 8, { domains: ['Darkness', 'Nobility'] }); want('domain feats', slots(/domain/).split(', ').sort(), 'Blind-Fight,Leadership'); make('Druid', 1, { bond: 'domain', domain: 'Plane of Fire Domain' }); want('druid domain', defs(), 'Resist fire 5');
    want('subdomain lists its parent powers', make('Cleric', 8, { domains: ['Trade Subdomain', ''] }).cleric.powers[0].ps.map(p => p.n), ['Silver-Tongued Haggler', 'Dimensional Hop']);
    make('Druid', 16, { bond: 'domain', domain: 'Crocodile Domain' }); want('Crocodile sneak attack', R.sneak.total, 3); make('Cleric', 4, { domains: ['Void', ''] }); want('conditional save', conds(), '+2 saves vs mind-affecting effects');

    // bloodlines
    const str0 = make('Sorcerer', 17).abil.Str.total, ac0 = R.ac.total; make('Sorcerer', 17, { bloodline: 'Abyssal Bloodline' }); want('Abyssal Strength', R.abil.Str.total, str0 + 6); want('Abyssal save', conds(), '+4 saves vs poison');
    want('Brutal gives it up', make('Sorcerer', 17, { bloodline: 'Abyssal Bloodline', wildblooded: 'Brutal' }).abil.Str.total, str0); want('a tome does not add up', make('Sorcerer', 17, { bloodline: 'Abyssal Bloodline', inherent: { Str: 4 } }).abil.Str.total, str0 + 6);
    make('Sorcerer', 15, { bloodline: 'Draconic Bloodline', ...pick('Sorcerer', { dragon: 'Red' }) }); want('red dragon 15', [defs(), fly('fly'), R.ac.total], ['Resist fire 10', 60, ac0 + 4]);
    make('Sorcerer', 15, { bloodline: 'Elemental Bloodline', ...pick('Sorcerer', { element: 'Water' }) }); want('water element', [defs(), fly('swim')], 'Resist cold 20,60');
    make('Sorcerer', 15, { bloodline: 'Celestial Bloodline' }, 'Seeker'); want('Seeker loses the 3rd-level power', defs(), ''); make('Sorcerer', 7, { bloodline: 'Shadow Bloodline' }); want('Nighteye', sheetSenses().join(), 'Darkvision 30 ft.');
    make('Sorcerer', 17, { bloodline: 'Arcane Bloodline', ...pick('Sorcerer', { schoolPower: { 15: 'Evocation' }, newArcana: { 9: 'Haste' } }) }); want('School Power', R.dcSchool.evocation, 2); want('New Arcana', JSON.stringify(R.bonusKnown || {}).includes('Haste') || JSON.stringify(archKnownAt(R.casters[0].SB, 17, 9)).includes('Haste'), true);
    want('Imperious skills', bloodSkillsOf('Imperious Bloodline').includes('Linguistics'), true); want('Phoenix skill', bloodSkillsOf('Phoenix Bloodline'), 'Knowledge (arcana)');
    function bloodSkillsOf(b) { make('Sorcerer', 1, { bloodline: b }); return bloodSkills(); }
    make('Sorcerer', 9, { bloodline: 'Draconic Bloodline', ...pick('Sorcerer', { second: 'Orc Bloodline', dragon: 'Gold', power: { 1: 'Claws (Draconic)', 3: 'Fearless (Orc)', 9: 'Strength of the Beast (Orc)' }, spell: { 3: 'mage armor', 5: "bull's strength" } }) }, 'Crossblooded');
    want('crossblooded powers', R.sorc.powers.map(p => p.n), 'Claws,Fearless,Strength of the Beast'); want('crossblooded skills', bloodSkills(), 'Perception,Survival'); want('crossblooded spells', JSON.stringify(R.bonusKnown), `{"1":"mage armor","2":"bull's strength"}`); want('crossblooded Strength', R.abil.Str.total, 18);
    want('Sylvan companion', (make('Sorcerer', 10, { bloodline: 'Fey Bloodline', wildblooded: 'Sylvan' }), CLASS_RULES.Sorcerer.companionLevel(10)), 7);

    // schools
    make('Wizard', 10, { school: 'Enchantment School' }); const bl = skill('Bluff'); make('Wizard', 10, { school: 'Controller School' }); want('Enchanting Smile 10', bl - skill('Bluff'), 4);
    const dex0 = R.abil.Dex.total; want('Physical Enhancement 10', make('Wizard', 10, { school: 'Transmutation School', ...pick('Wizard', { ability: 'Dex' }) }).abil.Dex.total, dex0 + 3);
    make('Wizard', 20, { school: 'Abjuration School', ...pick('Wizard', { energy: 'Cold' }) }); want('Abjuration 20', defs(), 'Immune cold'); want('Prophecy has no Forewarned', make('Wizard', 10, { school: 'Prophecy School' }).init.total, 3); want('Foresight has', make('Wizard', 10, { school: 'Foresight School' }).init.total, 8);
    want('elemental opposition', (make('Wizard', 1, { school: 'Fire (Elemental School)' }), [oppositionCount(), oppositionOpts(0)]), '1,Water'); want('Counterspell feat', (make('Wizard', 6, { school: 'Counterspell School' }), slots(/school/)), 'Improved Counterspell');
    want('Wood spells', (make('Wizard', 5, { school: 'Wood (Elemental School)' }), spellLv(spellNamed('Tree Shape'), R.casters[0].SB)), 3); want('Veil skills', (make('Wizard', 1, { school: 'Hidden Desert Satrapy: Mage of the Veil School' }), R.skill.Bluff.cs), true);
    want('30 focused schools', D.options.school.filter(s => s.parent).length, 30);
    // the page draws with each kind of choice
    for (const [c, m] of [['Wizard', { school: 'Undead School' }], ['Sorcerer', { bloodline: 'Orc Bloodline' }], ['Cleric', { domains: ['Fire', 'Portal Subdomain'] }]]) { make(c, 9, m); for (const t of ['class', 'feats', 'play']) { tab = t; render(); } sheetHtml(R); }
    // class defenses and training (38-class-fx.js): every row reads as effects at every level it has
    const D0 = (cls, l, m, a) => (make(cls, l, m, a), defs()), C0 = (cls, l, m, a) => (make(cls, l, m, a), conds());
    for (const cls of Object.keys(CLASS_FX)) for (const l of [1, 5, 10, 15, 20]) { make(cls, l); want(`${cls} ${l}: reads`, R.bad.length, 0); for (const s of classStates()) want(`${cls} ${l} ${s.n}: says what it does`, /\d|immune/.test(s.t) && !/NaN|undefined/.test(s.t), true); }
    for (const [cls, rows] of Object.entries(CLASS_FX)) for (const r of rows) if (!r[0]) want(`${cls}: ${r[1]} is in the class text`, lc(D.classes[cls].text).replace(/[’‘]/g, "'").includes(r[1]), true);
    want('paladin 3', D0('Paladin', 3), 'Immune disease, Immune fear'); want('paladin 20', D0('Paladin', 20), 'Immune disease, Immune fear, Immune charm, Immune compulsion, DR 10/evil'); want('antipaladin 17', D0('Antipaladin', 17), 'Immune effects of disease, DR 5/good');
    want('monk 13', D0('Monk', 13), 'Immune disease, Immune poison, SR 23'); want('monk 20', D0('Monk', 20).includes('DR 10/chaotic'), true); want('druid 9', D0('Druid', 9), 'Immune poison'); want('druid 4', C0('Druid', 4).includes('+4 saves vs the magic of fey'), true);
    want('alchemist 8', C0('Alchemist', 8).includes('+6 saves vs poison'), true); want('alchemist 10', D0('Alchemist', 10), 'Immune poison'); want('barbarian 9 traps', C0('Barbarian', 9), '+3 Reflex vs traps, +3 AC vs traps'); want('bravery 10', C0('Fighter', 10), '+3 Will vs fear');
    want('banner 10', C0('Cavalier', 10).includes('+3 saves vs fear, +2 attack when charging'), true); want('gunslinger initiative', make('Gunslinger', 3).init.total - make('Gunslinger', 2).init.total, 2);
    const plate = [{ item: 'Full plate', market: 0, how: 'bought', effects: 'AC armor +9; maxdex =1; acp =-6', note: '' }]; want('armor mastery', D0('Fighter', 19, { gear: plate }), 'DR 5/—'); want('armor mastery needs armor', D0('Fighter', 19), '');
    want('armored juggernaut', D0('Fighter', 19, { gear: plate, adv: ['Armored Juggernaut (Ex)'] }), 'DR 8/—'); want('armored juggernaut 7', D0('Fighter', 7, { gear: plate, adv: ['Armored Juggernaut (Ex)'] }), 'DR 2/—');
    want('armor specialization', make('Fighter', 12, { gear: plate, adv: ['Armor Specialization (Ex)'] }).ac.total - make('Fighter', 12, { gear: plate }).ac.total, 3); want('trained initiative', make('Fighter', 9, { adv: ['Trained Initiative (Ex)'] }).init.total, 5);
    make('Fighter', 9, { adv: ["Fighter's Stamina (Ex)", 'Weapon Mastery'] }); want('training feats', slots(/Advanced training/), 'Combat Stamina, weapon mastery feat');
    make('Rogue', 8, { talents: { 2: 'Combat Trick', 4: 'Weapon Training', 6: 'Strong Impression', 8: 'Stony Skin' } }); want('talent feats', slots(/Rogue talent/), 'combat feat, Weapon Focus, Intimidating Prowess'); want('stony skin', defs(), 'DR 2/adamantine');
    make('Rogue', 4, { talents: { 2: 'Survivalist' } }); want('survivalist', inClassSkills(classSkillList(), 'Survival'), true);
    for (const t of [...Object.keys(TALENT_FX), ...Object.keys(TALENT_FEATS)]) want(`talent ${t} exists`, !!talentRec(t, 'Rogue'), true); for (const f of [...Object.values(TALENT_FEATS), ...Object.values(TRAINING_FEATS)]) if (typeof f === 'string' && !/\(/.test(f)) want(`${f} is a feat`, !!findFeat(f), true);
    for (const t of [...Object.keys(TRAINING_FX), ...Object.keys(TRAINING_FEATS)]) want(`training ${t} exists`, [...D.options.awt, ...D.options.aat].some(o => tkey(o.n) === t), true); for (const f of Object.values(TRAINING_FEATS)) if (f.ok) want(`${f.txt}: some exist`, D.feats.some(f.ok), true);
    make('Sorcerer', 9, { bloodline: 'Draconic Bloodline', ...pick('Sorcerer', { mutation: { 1: 'Blood Havoc' } }) }); want('Blood Havoc replaces the 1st power', R.sorc.powers.map(p => p.n).includes('Claws'), false); want('mutations on offer', choiceSlots('Bloodrager', 8).filter(s => s.sp.id === 'mutation').length, 2);
    // states: what the rows say at the levels where they change, and with the Play screen's switches when they are there
    const says = n => (classStates().find(s => s.n === n) || {}).t; make('Barbarian', 11); want('rage 11', says('Rage'), '+6 Str, +6 Con, +3 Will, -2 AC'); make('Barbarian', 20); want('rage 20', says('Rage'), '+8 Str, +8 Con, +4 Will, -2 AC, +4 Will vs enchantment');
    make('Bard', 11); want('inspire courage 11', says('Inspire courage'), '+3 attack, +3 damage, +3 saves vs charm and fear'); make('Paladin', 6); want('smite 6', says('Smite evil'), '+4 attack, +4 AC, +6 damage');
    make('Alchemist', 12, pick('Alchemist', { disc: { 12: 'Greater mutagen' } })); want('greater mutagen', says('Mutagen: Str, then Dex'), '+6 Str, +4 Dex, -2 Int, -2 Wis, +4 AC'); make('Ranger', 5, { fe: { 1: 'Undead', 5: 'Dragon' }, feInc: { 5: '1' } }); want('favored enemy', says('Favored enemy: undead').slice(0, 24), '+4 attack, +4 damage, +4');
    if (typeof TABLE !== 'undefined') { // with 38-table-effects.js
      const on = (names, f) => { C.play = { ...playState(), opts: names }; const T = tableCalc(R); return f(T); }; make('Barbarian', 1, { attacks: [{ weapon: 'Greataxe', abil: 'Str', dmgAbil: 'Str', enh: 0, hand: 'two' }] });
      want('raging', on(['Rage'], T => [T.abil.Str.total - R.abil.Str.total, T.hp.raw - R.hp.raw, T.ac.total - R.ac.total, T.attacks[0].its[0] - R.attacks[0].its[0]]), '4,2,-2,2'); want('the sheet stays', calc().abil.Str.total, R.abil.Str.total);
      make('Cavalier', 5, { attacks: [{ weapon: 'Lance', abil: 'Str', dmgAbil: 'Str', enh: 0 }, { weapon: 'Longbow', abil: 'Dex', dmgAbil: 'none', enh: 0 }] }); const dm = T => T.attacks.map(a => a.dmgParts.reduce((s, p) => s + p.v, 0)); want('challenge is melee', on(['Challenge'], T => dm(T).map((v, i) => v - dm(R)[i])), '5,0');
    }
    // archetype rows: every one names an archetype and reads at 1st, 10th and 20th level
    for (const rows of Object.values(CLASS_FX_MORE)) for (const [a] of rows) if (a) for (const x of [].concat(a)) want(`archetype ${x} exists`, !!ARCH.get(lc(x.split('|')[0])), true);
    for (const cls of ['Alchemist', 'Antipaladin', 'Barbarian', 'Bard', 'Cavalier', 'Cleric', 'Druid', 'Fighter', 'Gunslinger', 'Inquisitor', 'Magus', 'Monk', 'Ninja', 'Oracle', 'Paladin', 'Ranger', 'Rogue', 'Samurai', 'Shifter', 'Sorcerer', 'Summoner', 'Vigilante', 'Witch', 'Wizard'])
      for (const a of D.archetypes.filter(x => x.cls === lc(cls))) for (const lvl of [1, 10, 20]) { make(cls, lvl, {}, a.n); if (R.bad.length || !Number.isFinite(R.ac.total + R.save.will.total + R.cmb.total + R.hp.total)) want(`${a.n} ${lvl} reads`, R.bad.join(), ''); else n++; }
    // fighter archetypes that trade only some of the class's training
    const wt = (a, l) => { make('Fighter', l, {}, a); return [trainingLevels('weapon', l).length, trainingLevels('armor', l).length].join('/'); };
    want('training: fighter', wt([], 20), '4/4'); want('training: Mobile Fighter', wt('Mobile Fighter', 20).split('/')[1], 2); want('training: Swarm Fighter', wt('Swarm Fighter', 20).split('/')[0], 0); want('training: Hidden Name 94', wt('Hidden Old Empire: Hidden Name 94 Duelist', 20).split('/')[1], 2);
    // damage reduction an archetype gains later stands in for the class's
    for (const a of ['Mad Dog', 'Jungle Rager']) { make('Barbarian', 20, {}, a); want(`${a}: one DR`, (defs().match(/DR/g) || []).length, 1); }
    // bonus feats: the names exist, and the slots stand at the printed levels
    const known = f => !!(findFeat(f) || findFeat(f.replace(/\s*\(.*\)$/, ''))), listed = f => typeof f === 'string' && !ALLOW[f] ? [f] : f && f.names || [];
    for (const [a, rows] of Object.entries(ARCH_FEAT_PICKS)) { want(`feats of ${a}: archetype`, !!ARCH.get(lc(a.split('|')[0])), true); want(`feats of ${a}`, rows.flatMap(r => listed(r[1])).filter(f => !known(f)), ''); }
    for (const [c, r] of Object.entries(CLASS_BONUS_FEATS)) for (const [a, x] of Object.entries(r.arch || {})) want(`bonus feats of ${a}`, [...(x.add || []), ...(x.only || [])].flatMap(([, l]) => l.split(', ')).filter(f => !known(f)), '');
    const lv = (cls, a) => { make(cls, 20, {}, a); return featSlots().filter(s => (s.why || '').startsWith(a)).map(s => (s.clsLvl || s.lvl) + (s.fixed ? ' ' + s.fixed : '')).join(', '); };
    want('Crusader', lv('Cleric', 'Crusader'), '1, 5, 10, 15, 20'); want('Wolf Shaman', lv('Druid', 'Wolf Shaman'), '9, 13, 17'); want('Tetori', lv('Monk', 'Tetori'), '1 Improved Grapple, 2 Stunning Pin, 6 Greater Grapple, 10 Pinning Knockout, 14 Chokehold, 18 Neckbreaker'); want('Tetori: no others', slots(/^Monk \d+: bonus/), '');
    want('Holy Tactician', lv('Paladin', 'Holy Tactician'), '3, 7, 11, 15, 19'); want('Mad Dog: the feat is the beast\'s', lv('Barbarian', 'Mad Dog'), ''); want('Unbreakable', lv('Fighter', 'Unbreakable'), '1 Endurance, 1 Diehard, 5 Heroic Recovery, 9 Heroic Defiance');
    make('Fighter', 20, {}, 'Swarm Fighter'); want('Swarm Fighter teamwork', slots(/^Fighter (2|6): /), 'teamwork feat, teamwork feat'); want('Swarm Fighter combat', slots(/^Fighter 4: /), 'combat feat'); make('Fighter', 20, {}, 'Tactician'); want('Tactician may take teamwork', featSlots().find(s => s.why === 'Fighter 2: bonus feat').allow.ok(findFeat('Lookout')), true);
    // rangers whose archetype settles the combat style
    make('Ranger', 10, { style: 'Crossbow' }, 'Horse Lord'); want('Horse Lord style', styleRec().n, 'Mounted Combat'); make('Ranger', 10, {}, 'Wave Warden'); want('Wave Warden list', slots(/combat style/).split(', ')[0], 'aquatic prowess style feat'); want('Wave Warden feats', featSlots().find(s => /^Ranger 6/.test(s.why)).allow.ok(findFeat('Net Trickery')), true);
    // ----- second pass (v0.43) -----
    // natural attacks of races and class options reach the Attacks table
    const claws = () => R.attacks.map(a => `${a.label} ${a.dmg || ''}`).join(', '), slotIds = (cls, id, n = 20) => choiceSlots(cls, n).filter(s => s.sp.id === id).map(s => s.key).join(','), ch = (cls, o) => ({ choices: { [cls]: o } });
    make('Fighter', 1, { race: { ...C.race, mode: 'standard', std: 'Tengu', alts: [] } }); want('tengu bite', /bite/i.test(claws()), true);
    for (const [n, lvl, re] of [['Hunger', 1, /Bite 1d6/], ['Hunger', 10, /Bite 1d8/], ['Wolfscarred Face', 1, /Bite 1d4/], ['Wolfscarred Face', 15, /Bite 2d6/]]) { make('Oracle', lvl, pick('Oracle', { curse: n })); want(`${n} ${lvl}`, re.test(claws()) ? 'ok' : claws(), 'ok'); }
    make('Wizard', 8, { school: 'Shapechange' }); want('battleshaping', /Gore/.test(claws()) ? 'ok' : claws(), 'ok'); make('Alchemist', 3, {}, 'Crimson Chymist'); want('mantis claws', /Claws/.test(claws()) ? 'ok' : claws(), 'ok'); make('Witch', 4, {}, 'White-Haired Witch'); want('white hair', /hair/i.test(claws()) ? 'ok' : claws(), 'ok');
    make('Fighter', 9, { feats: { c3: 'Eldritch Heritage (Abyssal)' } }); want('heritage claws', /Claws/.test(claws()) ? 'ok' : claws(), 'ok');
    // picks an archetype trades away
    for (const [cls, arch, id, left] of [['Vigilante', 'Warlock', 'vig', '2,6,12,18,20'], ['Vigilante', 'Cabalist', 'vig', '2,6,12,18,20'], ['Vigilante', 'Zealot', 'vig', '2,6,12,18,20'], ['Vigilante', 'Magical Child', 'vig', '2,6,12,18,20'], ['Vigilante', 'Serial Killer', 'social', '1,3,5,11,13,15,17'],
      ['Witch', 'Invoker', 'hex', '2,4,6,12,14,18,20'], ['Witch', 'Tatterdemalion', 'hex', '2,6,10,14,18,20'], ['Barbarian', 'Flesheater', 'rage', '4,6,10,12,16,18,20'], ['Barbarian', 'Hateful Rager', 'rage', '4,6,10,12,16,18'], ['Paladin', 'Empyreal Knight', 'mercy', ''],
      ['Vigilante', 'Hidden Name 178 Thought-Killer', 'vig', '4,8,10,12,14,16,18,20']]) { make(cls, 20, {}, arch); want(`${arch}: ${id}`, slotIds(cls, id), left); }
    const feats = (re = /bonus feat|teamwork|combat style|metamagic/i) => featSlots().filter(s => re.test(s.why) && !/^(Character|Race)/.test(s.why)).map(s => s.lvl).join(',');
    for (const [cls, arch, left] of [['Fighter', 'Swarm Fighter', '2,4,6,8,10,12,14,16,18,20'], ['Fighter', 'Siegebreaker', '4,6,10,12,14,16,18,20'], ['Fighter', 'Tactician', '2,4,6,8,10,12,14,16,18,20'], ['Fighter', 'Child of the Hidden Moon Goddess and the Hidden Wizard God', '4,6,10,14,18'], ['Cavalier', 'Verdivant', ''], ['Cavalier', 'Hidden Scarred Desert Drifter', '6,12,18'],
      ['Inquisitor', 'Spellbreaker', ''], ['Inquisitor', 'Sworn of the Eldest', ''], ['Magus', 'Esoteric', ''], ['Monk', 'Elemental Monk', ''], ['Monk', 'Monk of the Mantis', '1'], ['Ranger', 'Trophy Hunter', ''], ['Ranger', 'Wild Stalker', ''], ['Ranger', 'Warden', ''], ['Wizard', 'Spirit Binder', ''], ['Wizard', 'Elder Mythos Scholar', '15,20'], ['Gunslinger', 'Gun Tank', '']])
      { make(cls, 20, {}, arch); want(`${arch}: bonus feats`, feats(), left); }
    // every pick an archetype adds offers options at its first and last level, and each option's numbers read
    for (const [cls, arch, id, at] of [...BORROWED_PICKS, ...OWN_TEXT_PICKS]) { make(cls, 20, ch(cls, { mystery: { 1: 'Flame' }, relic: { 1: 'Abjuration Implements' }, impl: { 2: 'Abjuration Implements' }, element: { 1: 'Fire' }, spirit: { 1: COPT.get('shaman-spirits')[0].n } }), arch);
      const own = choiceSlots(cls, 20).filter(s => s.sp.id === id && s.sp.arch === arch); want(`${arch} ${id}: levels`, own.length > 0, true); if (!own.length) continue;
      for (const s of [own[0], own[own.length - 1]]) { const recs = choiceOptions(s); want(`${arch} ${id} ${s.k}: has options`, recs.length > 0, true);
        for (const r of recs.filter(r => typeof r.fx === 'function' || r.feat).slice(0, 14)) { C.choices[cls][id] = { [s.key]: r.n }; R = calc(); want(`${arch} ${id}: ${r.n} reads`, R.bad.length, 0); for (const f of choiceFeats(cls, 20)) if (f.fixed) want(`${arch}: feat ${f.fixed}`, !!findFeat(f.fixed), true); } } }
    // an optional pick takes the place of the class's own
    make('Fighter', 12, ch('Fighter', { rage: { 6: 'Superstition' } }), 'Viking'); want('viking rage power for a feat', feats(), '1,2,4,8,10,12'); make('Barbarian', 10, ch('Barbarian', { wfeat: { 4: 'Iron Will' } }), 'Wildborn'); want('wildborn feat', [slotIds('Barbarian', 'rage', 10), slots(/iron will/)], '2,6,8,10,Iron Will');
    // what picks change
    make('Bard', 6, ch('Bard', { maneuver: { 2: 'Trip', 6: 'Disarm' } }), 'Daredevil'); want('canny foe', /\+2 CMB when using trip/i.test(conds()) && /\+2 CMD vs disarm/i.test(conds()), true); make('Samurai', 5); const ft0 = R.speed.total; make('Samurai', 5, ch('Samurai', { flourish: { 1: 'Exodus of Hidden Elf Isle', 3: 'Exodus of Hidden Elf Isle' } }), 'Warrior Poet'); want('exodus twice', R.speed.total, ft0 + 20);
    make('Monk', 17, ch('Monk', { aspect: { 17: 'Aspect of the Owl' } }), 'Monk of the Four Winds'); want('owl flies', fly('fly'), 30); make('Fighter', 13, ch('Fighter', { dragon: { 1: 'Red' } }), 'Dragonheir Scion'); want('dragonheir resist', /fire 20/.test(defs()), true);
    make('Inquisitor', 11, ch('Inquisitor', { school: { 3: 'Evocation', 7: 'Illusion' } }), 'Spellbreaker'); want('spellbreaker grows', /\+3[^,]*evocation/i.test(conds()) && /\+2[^,]*illusion/i.test(conds()), true);
    make('Barbarian', 14, ch('Barbarian', { enemy: { 2: 'Dragon' }, enemyUp: { 8: 'Dragon' } }), 'Hateful Rager'); want('hateful rager', /\+4 attack vs favored enemy \(dragon\)/.test(conds()), true);
    make('Rogue', 12); const bluff0 = skill('Bluff'); make('Rogue', 12, ch('Rogue', { refined: { 1: 'Bluff' } }), 'Phantom Thief'); want('refined education', skill('Bluff'), bluff0 + 6); make('Rogue', 6, { talents: { 4: 'Teamwork feat' } }, 'Consigliere'); want('consigliere', slots(/talent/i), 'teamwork feat');
    make('Ranger', 14, Object.assign({ style: 'Two-Weapon Combat' }, ch('Ranger', { style2: { 11: 'Archery' } })), 'Sword-Devil'); want('second combat style', slots(/Ranger 14/), 'two-weapon combat or archery style feat');
    want('eldritch scion spells', (make('Magus', 13, ch('Magus', { bloodline: { 1: COPT.get('bloodrager-bloodlines').find(r => /Draconic/.test(r.n)).n } }), 'Eldritch Scion'), Object.keys(choiceSpells('Magus', 13)).join()), '1,2,3,4');
    // features borrowed from another class
    for (const [cls, arch, n, dice] of [['Alchemist', 'Eldritch Poisoner', 1, 1], ['Alchemist', 'Eldritch Poisoner', 12, 4], ['Inquisitor', 'Sanctified Slayer', 4, 1], ['Inquisitor', 'Sanctified Slayer', 19, 6], ['Druid', 'Nature Fang', 12, 1]]) want(`${arch} ${n}: sneak attack`, make(cls, n, {}, arch).sneak.total, dice);
    for (const [cls, arch, n, dex, acp] of [['Vigilante', 'Masked Maiden', 12, 4, -3], ['Magus', 'Armored Battlemage', 8, 3, -4], ['Gunslinger', 'Gun Tank', 4, 2, -5], ['Magus', 'Myrmidarch', 14, 3, -4]]) { make(cls, n, { gear: plate }, arch); want(`${arch} ${n}: armor training`, [R.maxdex, R.acp], [dex, acp]); }
    want('viking rage rounds', (make('Fighter', 5, {}, 'Viking'), resourcesOf(R).filter(r => r.n === 'Berserker').map(r => r.v).join()), 15); want('wild stalker rage rounds', (make('Ranger', 4, {}, 'Wild Stalker'), resourcesOf(R).filter(r => /rage/i.test(r.n)).map(r => r.v).join()), 7);
    // oracle curses: what they give at 1st, 5th, 10th and 15th level
    const curse = (n, lvl) => make('Oracle', lvl, pick('Oracle', { curse: n }));
    for (const [n, lvl, re] of [['Lame', 5, /fatigue/], ['Lame', 15, /exhaustion/], ['Wasting', 5, /sickened/], ['Wasting', 10, /disease/], ['Shattered Psyche', 15, /mind-affecting/], ['Reclusive', 15, /SR 25/], ['Hellbound', 10, /fire/], ['Demonic', 10, /poison/], ['Ghoul', 10, /paralysis/], ['Plagued', 1, /sickened/], ['Lich', 15, /death/], ['Acursed', 15, /curses/], ['God-Meddled', 10, /confusion/],
      ['Clouded Vision', 1, /darkvision 30/i], ['Clouded Vision', 5, /darkvision 60/i], ['Clouded Vision', 15, /blindsight 15/i], ['Shadowbound', 5, /darkvision 60/i], ['Deaf', 15, /tremorsense 30/i]]) { curse(n, lvl); const got = defs() + ' | ' + sheetSenses().join(", "); want(`${n} ${lvl}`, re.test(got) ? 'ok' : got, 'ok'); }
    for (const [n, lvl, re] of [['Wasting', 1, /\+4 [^,]*vs disease/], ['Acursed', 1, /\+4 [^,]*vs curses/], ['Aboleth', 1, /-2 [^,]*vs mind-affecting/], ['Cold-Blooded', 1, /-4 [^,]*vs cold/], ['God-Meddled', 15, /\+4 [^,]*vs divine spells/], ['Promethean', 10, /\+6 [^,]*vs ability damage/], ['Hellbound', 5, /\+4 [^,]*vs charm/], ['Infested', 7, /\+4 [^,]*vs poison of insects/]]) { curse(n, lvl); want(`${n} ${lvl}`, re.test(conds()) ? 'ok' : conds(), 'ok'); }
    make('Oracle', 5, { ...pick('Oracle', { curse: 'Shadowbound' }), race: { ...C.race, mode: 'standard', std: 'Dwarf', alts: [] } }); want('shadowbound dwarf', /darkvision 90/i.test(sheetSenses().join(", ")), true);
    // rage powers: what they add to the Rage switch, and to the character for the powers that always work
    const powers = (cls, ...names) => make(cls, 20, { choices: { [cls]: { rage: Object.fromEntries(names.map((n, i) => [2 * (i + 1), n])) } } });
    for (const [n, re] of [['Superstition (Ex)', /\+7 saves vs spells, supernatural/], ['Witch Hunter (Ex)', /\+6 damage vs creatures with spells/], ['Scent (Ex)', /scent/i], ['Night Vision (Ex)', /darkvision 60 ft/], ['Internal Fortitude (Ex)', /immune to sickened, immune to nauseated/], ['Fearless Rage (Ex)', /immune to shaken/], ['Abyssal Blood, Greater (Su)', /resist acid 5, resist cold 5, resist fire 5/], ['Beast Totem (Su)', /\+6 AC/],
      ['Celestial Totem, Greater (Su)', /SR 31 vs evil spells/], ['Chaos Totem, Greater (Su)', /DR 10/], ['Ghost Rager (Su)', /\+7 AC when attacked with a touch/], ['Hive Totem (Su)', /\+5 CMD vs bull rush/], ['Spire Totem, Greater (Su)', /\+2 Will/], ['Dragon Totem Resilience (Su)', /dragon's energy 12/]]) { powers('Barbarian', n); const got = says('Rage') || ''; want(n, re.test(got) ? 'ok' : got, 'ok'); }
    powers('Barbarian', 'Chaos Totem, Lesser (Su)', 'Chaos Totem (Su)'); want('two chaos totems', /\+2 AC vs lawful/.test(says('Rage')), true); powers('Barbarian', 'Guarded Stance (Ex)'); want('guarded stance', says('Guarded stance'), '+4 AC vs melee attacks');
    powers('Barbarian (Unchained)', 'Superstition (Ex) (Unchained)', 'Scent (Ex) (Unchained)', 'Internal Fortitude (Ex) (Unchained)', 'Energy Resistance (Ex) (Unchained)'); want('unchained superstition always works', /\+7 saves vs spells/.test(conds()), true); want('unchained powers', [/scent/i.test(sheetSenses().join()), /nauseated/.test(defs()), /energy type 10/.test(defs())], [true, true, true]);
    // oracle revelations: every row belongs to a revelation some mystery offers, and reads as effects
    const revs = new Map(); for (const m of COPT.get('oracle-mysteries')) { make('Oracle', 20, pick('Oracle', { mystery: m.n })); for (const o of choiceOptions(choiceSlots('Oracle', 20).filter(x => x.sp.id === 'rev').pop() || {}) || []) if (!revs.has(ruleKey(o.n))) revs.set(ruleKey(o.n), [m.n, o.n]); }
    const rev = (n, lvl) => { const [m, o] = revs.get(ruleKey(n)); return make('Oracle', lvl, { choices: { Oracle: { mystery: { 1: m }, rev: { 1: o } } } }); };
    for (const [n, r] of Object.entries(OPTION_RULES.revelations)) { want(`revelation ${n} exists`, revs.has(ruleKey(n)), true); if (revs.has(ruleKey(n))) for (const l of [1, 7, 20]) { rev(n, l); want(`revelation ${n} ${l} reads`, R.bad.length, 0); for (const x of r.on || []) if (l > 1) want(`revelation ${n}: switch`, !!says(r20Cap(x.when)) || !!says(x.when[0].toUpperCase() + x.when.slice(1)), true); } }
    for (const [n, lvl, state, w] of [['Air Barrier', 6, 'Air barrier', '+4 AC'], ['Air Barrier', 11, 'Air barrier', '+8 AC'], ['Coat of Many Stars', 15, 'Coat of many stars', '+10 AC, DR 5/slashing'], ['Cloak of Darkness', 7, 'Cloak of darkness', '+6 AC, +4 Stealth'], ['Wings of Air', 10, 'Wings of air', 'fly speed 90 ft.'], ['Blood of Heroes', 14, 'Blood of heroes', '+3 attack, +3 damage, +3 Will vs fear']]) { rev(n, lvl); want(`${n} ${lvl}`, says(state), w); }
    want('molten skin', [1, 5, 11, 17].map(l => (rev('Molten Skin', l), /fire( \d+)?/i.exec(defs())[0])).join(), 'fire 5,fire 10,fire 20,fire'); want('near death', (rev('Near Death', 11), /\+4 saves vs disease.*stunning/.test(conds())), true); want('pierce the veil', (rev('Pierce the Veil', 11), /darkvision 60.*see in darkness/i.test(sheetSenses().join())), true);
    // other options whose numbers only stood in their text
    want('hidden name 102', (make('Alchemist', 12, { choices: { Alchemist: { disc: { 12: 'Greater Hidden Name 102' } } } }, 'Mnemostiller'), says('Hidden Name 102')), '+4 saves, +36 hp, -4 Int, immune to mind-affecting');
    want('greater inspiring cognatogen', (make('Alchemist', 12, { choices: { Alchemist: { disc: { 2: 'Inspiring Cognatogen (Su)', 12: 'Greater Inspiring Cognatogen (Su)' } } } }), says('Inspiring cognatogen')), '+2 AC, -4 Str, -4 Con, +2 Reflex');
    want('mummification', (make('Alchemist', 12, { choices: { Alchemist: { disc: { 10: 'Mummification (Ex)' } } } }), /cold.*paralysis.*sleep/i.test(defs())), true); want("shadow's sight", (make('Vigilante', 4, { choices: { Vigilante: { vig: { 2: "Shadow's Sight (Ex)" } } } }), /darkvision 60/i.test(sheetSenses().join())), true);
    want('valor', (make('Inquisitor', 8, { choices: { Inquisitor: { domain: { 1: 'Valor Inquisition' } } } }), /fear/i.test(defs())), true);
    // every row names an option that exists
    for (const [g, rows] of Object.entries(OPTION_RULES)) if (COPT.get(g)) for (const n of Object.keys(rows)) if (!RAGE_POWERS_ALIKE[n]) want(`${g}: ${n} exists`, COPT.get(g).some(r => coptKey(r.n) === coptKey(n) || coptKey(r.n) === coptKey(n) + ' (unchained)'), true);
    want('huntmaster feats', (make('Cavalier', 18, {}, 'Huntmaster'), slots(/Huntmaster/)), 'Step Up, Following Step, Step Up and Strike');
    //MORE
    return { fails, n };
  });
  await browser.close();
  for (const f of [...out.fails, ...errors.map(e => 'page error: ' + e)]) console.log('FAIL ' + f);
  console.log(`${out.n} checks; ${out.fails.length + errors.length} failures`); process.exit(out.fails.length + errors.length ? 1 : 0);
})();
