/* Unusual characters, made at random but the same for the same number (tests/weird.js runs this inside the page).
   WEIRD.run(number): makes one (classes that don't belong together, archetypes, race points or a custom race, optional rules, mythic),
   fills every drop-down and search list with a random entry, adds powers, a soul kind, odd skill ranks and buffs, then goes through
   every tab, the sheet, Play, the exports, saving, levels 1 to 20 and the way back from Roll20. Returns { id, log: [{ kind, msg }], open, C }.
   Kinds that start with INFO are worth a look but no fault by themselves.
   WEIRD.run(number, 'gambit'): a character of the Gambit table: its own races, traits, profiles and items together (tests/gambit-party.js).
   WEIRD.run(number, 'creatures'): one with as many creatures as fit (companion, familiar, eidolon, phantom, drake, servant, cohort), each
   with one of its ready builds and then a few odd changes (tests/creatures-party.js). */
window.WEIRD = (() => {
  let s = 1; const rnd = () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const pick = a => a[Math.floor(rnd() * a.length)], chance = p => rnd() < p, some = (a, n) => { const l = [...a], o = []; while (n-- > 0 && l.length) o.push(l.splice(Math.floor(rnd() * l.length), 1)[0]); return o; };
  const BASE = CLASSES.filter(c => CLS(c).kind !== 'prestige'), PRE = Object.keys(D.classes).filter(c => CLS(c).kind === 'prestige');
  const BADTXT = /\bNaN\b|\bundefined\b|\[object Object\]|\bInfinity\b|\bnull\b(?! blade)/;
  const log = [];
  const note = (kind, msg) => log.push({ kind, msg: String(msg).slice(0, 400) });
  const guard = (kind, f) => { try { return f(); } catch (e) { note('ERR ' + kind, e.message + ' @ ' + String(e.stack).split('\n').slice(1, 4).map(x => x.trim().replace(/\(?blob:[^)]*?:(\d+:\d+)\)?/, '$1')).join(' < ')); return null; } };
  function textBad(where, root) { const t = typeof root === 'string' ? root : root.innerText !== undefined ? root.textContent : ''; const m = BADTXT.exec(t); if (m) note('TEXT ' + where, '…' + t.slice(Math.max(0, m.index - 90), m.index + 50).replace(/\s+/g, ' ')); }
  let table = false, zoo = false; // a character of the Gambit table; one with creatures
  const KEEPERS = ['Summoner', 'Summoner (Unchained)', 'Spiritualist', 'Wizard', 'Witch', 'Druid', 'Hunter', 'Ranger', 'Paladin', 'Antipaladin', 'Cavalier', 'Samurai', 'Alchemist', 'Cleric', 'Magus', 'Sorcerer', 'Shaman', 'Inquisitor', 'Barbarian', 'Bard'];
  /** Archetypes and picks that bring a creature the class alone doesn't have. */
  const ZOO_ARCHS = /drake|promethean|undead lord|alchemical zombie|eldritch guardian|beast|mount|familiar|phantom|eidolon|rider|companion|summoner|caller|binder|spiritualist|squire|homuncul/i;
  function make(seed) {
    s = seed * 7919; log.length = 0;
    const L = pick([1, 2, 3, 5, 7, 9, 11, 13, 16, 20, 20, 20]);
    const main = pick(zoo ? KEEPERS : BASE); C = blankFor(main); C.name = 'Seed ' + seed; C.level = L; C.wealth = usualWealth(main, L);
    C.gambit = chance(.35) || table; C.eitr = chance(.35); C.thirdParty = chance(.5); C.alignment = pick(['LG', 'NG', 'CG', 'LN', 'N', 'CN', 'LE', 'NE', 'CE']);
    for (const o of ['bg', 'hero', 'vmc', 'frac', 'abp', 'stamina', 'wounds', 'vigor']) if (chance(.3)) C.opt[o] = true;
    if (C.opt.vmc) C.vmc = pick(Object.keys(D.vmc));
    for (const a of ABIL) C.pointBuy[a] = 7 + Math.floor(rnd() * 12);
    for (const l of [4, 8, 12, 16, 20]) C.increases[l] = pick(ABIL);
    const mode = pick(zoo ? ['single', 'multi', 'gestalt', 'gestalt'] : ['single', 'single', 'multi', 'multi', 'gestalt']);
    const mixLv = () => { const cs = [main, ...some(zoo ? KEEPERS : BASE, 1 + Math.floor(rnd() * 2)), ...(chance(.6) ? some(PRE, 1 + Math.floor(rnd() * 2)) : [])]; const out = []; const base = cs.filter(c => !PRE.includes(c)), pre = cs.filter(c => PRE.includes(c)); const cut = pre.length ? 5 + Math.floor(rnd() * 6) : 20; for (let i = 0; i < 20; i++) out.push(i === 0 ? main : i < cut ? pick(base) : chance(.75) && pre.length ? pick(pre) : pick(base)); const n = {}; return out.map(c => { const cap = Math.max(1, CLS(c).prog ? CLS(c).prog.length : 20); n[c] = (n[c] || 0) + 1; return n[c] > cap ? main : c; }); };
    if (mode === 'multi') C.classLevels = mixLv();
    if (mode === 'gestalt') { C.gestalt = true; C.cls2 = pick((zoo ? KEEPERS : BASE).filter(x => x !== main)); C.classLevels2 = Array(20).fill(C.cls2); if (chance(.4)) C.classLevels = mixLv(); }
    const rm = pick(['std', 'std', 'pts', 'custom']);
    if (rm !== 'custom') { const r = table && chance(.7) ? RACE.get(lc(pick(GAMBIT_RACES).n)) : pick(D.races); Object.assign(C.race, { mode: 'standard', std: r.n, name: r.n, stdChoice: r.choice ? Object.keys(r.choice)[0] : 'Str', alts: [], picks: {}, points: null });
      ensureLevels(); useClass(C.cls, C.guide); R = calc();
      for (const t of some(raceTraitsOf(r.n).filter(t => t.kind === 'alternate'), Math.floor(rnd() * 4))) C.race.alts.push({ n: t.n, effect: altEffect(t) }); }
    else { C.race.mode = 'custom'; C.race.power = pick(['standard', 'advanced', 'monstrous']); C.race.type = pick(RB.types).n; }
    ensureLevels();
    { const held = archClasses(L); const fits = D.archetypes.filter(a => archFits(a, held)); const n = pick([0, 1, 1, 2, 3]); for (const a of [...(zoo ? some(fits.filter(a => ZOO_ARCHS.test(a.n)), 2) : []), ...some(fits, 12)]) { if (C.archetypes.length >= n) break; if (typeof bookFits === 'function' && !bookFits(a)) continue; C.archetypes.push(a.n); if (archConflicts(C.archetypes).some(c => c.hard.length)) C.archetypes.pop(); } }
    if (chance(.25)) { C.mythic.on = true; C.mythic.tier = 1 + Math.floor(rnd() * 10); C.mythic.path = pick(Object.keys(D.mythic_paths)); }
    const id = `${seed}: L${L} ${[...new Set(C.classLevels.slice(0, L))].join('/')}${C.gestalt ? ' // ' + C.cls2 : ''}, ${rm} ${C.race.std}${C.race.mode === 'custom' ? ' (custom ' + C.race.type + ')' : ''}, arch ${C.archetypes.join('+') || '-'}, ${['gambit', 'eitr', 'thirdParty'].filter(k => C[k]).join(' ')} ${Object.keys(C.opt).join(' ')}${C.mythic.on ? ' mythic ' + C.mythic.tier : ''}`;
    if (rm === 'pts') { tab = 'race'; guard('race points on', () => { render(); document.querySelector('#view [data-act="racePointsOn"]').click(); for (let i = 0; i < 6; i++) { const b = [...document.querySelectorAll('#view [data-act="ownDrop"],#view [data-act="rbtAdd"]:not([disabled])')]; if (b.length) pick(b).click(); } }); }
    if (rm === 'custom') { tab = 'race'; guard('custom race', () => { render(); for (let i = 0; i < 6; i++) { const b = [...document.querySelectorAll('#view [data-act="rbtAdd"]:not([disabled])')]; if (b.length) pick(b).click(); } }); }
    return id;
  }
  const SKIPP = /^(level|cls|cls2|guide|name|player|wealth|pbBudget|pbMin|pbMax|race\.(mode|std|name|power|rpLimit)|classLevels|gestalt|gambit|eitr|thirdParty|mythic\.(on|tier)|opt\.|hide35|summary|tactics|notes|feats\.|skills\.|play\.|standard|pointBuy|alignment|abp)/;
  function fillView(k) { // every drop-down and every list box: a random entry
    let n = 0, last = 0; const seen = new Set();
    for (let round = 0; round < 3; round++) { let did = 0, empty = 0;
      for (const e of [...document.querySelectorAll('#view select[data-p],#view input[list][data-p]')]) { const p = e.dataset.p; if (SKIPP.test(p) || seen.has(p)) continue; const o = [...(e.tagName === 'SELECT' ? e.options : (document.getElementById(e.getAttribute('list')) || { options: [] }).options)].filter(x => !x.disabled).map(x => x.value).filter(Boolean);
        if (!o.length) { if (round === 2) note('INFO empty list', k + ' ' + p.replace(/\d+/g, '#') + ' | ' + (e.placeholder || '')); empty++; continue; } seen.add(p);
        if (e.tagName === 'SELECT' && /^(skillAbil|fcb|hpView|looks|increases)/.test(p) && chance(.8)) continue;
        guard('pick ' + p, () => { set(p, e.type === 'number' ? +pick(o) : pick(o)); n++; did++; }); }
      if (!did && !empty) break; if (!did) { round = 1; if (last++) break; } guard('render after picks ' + k, render); }
    return n;
  }
  const facts = R => JSON.stringify({ hp: R.hp, ac: R.ac.total, t: R.touch.total, f: R.ff.total, s: [R.save.fort.total, R.save.ref.total, R.save.will.total], cmb: R.cmb.total, cmd: R.cmd.total, i: R.init.total, ab: ABIL.map(a => R.abil[a].total), sk: Object.entries(R.skill).map(([k, v]) => [k, v.total]), at: R.attacks, sp: R.speed.total, mv: R.moves, cl: (R.casterCalc || []).map(k => [k.cl, k.spd, k.known, k.dcBase]), ra: R.ranksAvail, w: R.wealth.spent });
  function nums(where, o, path = '', depth = 0) { if (depth > 6 || o == null) return; if (typeof o === 'number') { if (!Number.isFinite(o)) note('NUMBER ' + where, path + ' ' + o); return; } if (typeof o !== 'object' || o instanceof Map || o instanceof Set) return; for (const [k, v] of Object.entries(o)) { if (path === '' && ['E', 'ci', 'casters', 'caster', 'SB'].includes(k)) continue; nums(where, v, path + '.' + k, depth + 1); } }
  function check() {
    for (const [k, n] of TABS_NOW()) { tab = k; guard('tab ' + k, () => { render(); textBad('tab ' + k, document.getElementById('view')); }); }
    guard('sheet', () => { setSheet(true); render(); }); guard('sheet', () => textBad('sheet', document.getElementById('sheet')));
    const before = JSON.stringify(C); R = guard('calc', calc); if (!R) return; nums('calc', R);
    const a = facts(R); if (JSON.stringify(C) !== before) note('MUTATES', 'calc() changed the character');
    if (R.bad.length) note('UNREADABLE EFFECT', R.bad.map(b => b.src + ': ' + b.bad).join(' | '));
    guard('one page', () => textBad('one page', String(onePageHtml(R)).replace(/<[^>]*>/g, ' ')));
    const J = (w, f) => guard(w, () => { const d = f(); const j = typeof d === 'string' ? d : JSON.stringify(d, (k, v) => typeof v === 'number' && !Number.isFinite(v) ? 'NaN' : v); const m = /\bNaN\b|\bundefined\b|\[object Object\]|\bInfinity\b/.exec(j); if (m) note('TEXT ' + w, '…' + j.slice(Math.max(0, m.index - 120), m.index + 40)); return d; });
    J('Roll20 official', () => r20OfficialDoc(R)); J('Roll20 community', () => r20CommunityDoc(R)); const fd = J('Foundry', () => foundryActorDoc(R)); J('Foundry creatures', () => foundryCreatureDocs(R));
    guard('save', () => { const was = C; C = fromSaved(JSON.parse(JSON.stringify(C))); ensureLevels(); const b = facts(calc()); if (a !== b) { let i = 0; while (a[i] === b[i]) i++; note('SAVE CHANGES', a.slice(Math.max(0, i - 60), i + 60) + ' >>> ' + b.slice(Math.max(0, i - 20), i + 60)); } C = was; });
    guard('play', () => { const m = PREFS.mode; setMode('play'); textBad('play', document.getElementById('view')); setMode(m === 'play' ? 'build' : m); });
    // levels: nothing permanent may fall on the way up
    guard('levels', () => { const L = C.level; let last = null; for (let l = 1; l <= 20; l++) { C.level = l; ensureLevels(); const r = calc(); const now = { hp: r.hp.main, bab: r.bab, fort: r.baseSave.fort, ref: r.baseSave.ref, will: r.baseSave.will }; if (last) for (const k in now) if (now[k] < last[k] && !(k === 'hp' && C.opt.abp)) { note('FALLS WITH LEVEL', `${k} ${last[k]} -> ${now[k]} at ${l}`); break; } nums('level ' + l, { hp: r.hp, ac: r.ac.total, at: r.attacks }); last = now; } C.level = L; ensureLevels(); R = calc(); if (facts(R) !== a) note('LEVEL ROUND TRIP', 'numbers differ after going 1 to 20 and back'); });
  }

  function mix() { // the v0.48 parts and extra powers together: powers, a soul kind, odd skill ranks, buffs, odd Tricks
    guard('powers', () => { const T = [...POWER_TARGET.keys()]; for (let i = 0; i < 1 + Math.floor(rnd() * 4); i++) powerSave(cleanPower({ id: 'fz' + i, n: 'Odd Rite ' + i, text: 'A rite.\nSecond line.', uses: pick(['', 0, 1, 3]), plus: pick(['', 'Cha', 'half', 'level']), cost: pick([0, 0, 1, 3]), on: pick(['always', 'switch']), bonuses: some(T, Math.floor(rnd() * 4)).map(t => ({ t, v: pick([-3, 1, 2, 5, 30]), type: pick(BONUS_TYPES), when: pick(['', '', 'vs fear', 'while flying']) })) })); });
    guard('soul', () => { if (chance(.7)) { C.gambit = true; hbSync(); const k = soulKinds(); if (k.length) { const e = pick(k); hbToggle(e.id, true); } } });
    if (TABS_NOW().some(t => t[0] === 'soulkind')) { tab = 'soulkind'; guard('render soulkind', render); guard('fill soulkind', () => fillView('soulkind')); }
    guard('ranks', () => { for (const n of some(allSkillNames(), 5)) C.skills[n] = pick([0, 1, C.level, C.level + 3, '', 2]); });
    guard('buffs', () => { const l = bfSearch(pick(['bull', 'haste', 'bless', 'enlarge', 'reduce', 'rage', 'form of', 'shield', 'fatigued'])); for (const b of some(l, 2)) bfAdd(bfEntry(b)); for (const p of powersHeld().filter(powerSwitch)) powerTurn(p, true); });
    guard('render', render);
  }
  const few = R => ({ hp: R.hp.main, ac: R.ac.total, touch: R.touch.total, ff: R.ff.total, fort: R.save.fort.total, ref: R.save.ref.total, will: R.save.will.total, cmb: R.cmb.total, cmd: R.cmd.total, init: R.init.total, abil: ABIL.map(a => R.abil[a].total).join() });
  function roll20() {
    const was = C, wasR = R; R = calc(); const a = facts(R), f0 = few(R), sheet = guard('r20 sheet', () => Object.fromEntries(r20Attribs(r20OfficialAttrs(R)).map(x => [x.name, [x.current, x.max]]))); if (!sheet) return;
    const say = (w, rep) => { const f1 = few(R), d = Object.keys(f0).filter(k => String(f0[k]) !== String(f1[k])).map(k => `${k} ${f0[k]}>${f1[k]}`); if (d.length) note(w + 'R20 numbers', d.join(' ') + ' | ' + rep.notes.join(' ').slice(0, 200)); };
    guard('r20 same', () => { const rep = r20Port(sheet, JSON.parse(JSON.stringify(was)), sheet); if (rep.extras.length) note('R20 same EXTRAS', rep.extras.map(x => x.sec + ':' + x.n).join(', ')); if (rep.differs.length) note('R20 same DIFFERS', JSON.stringify(rep.differs)); say('', rep); const strip = x => x.replace(/"conNote":"[^"]*"/, ''); if (strip(facts(R)) !== strip(a) && !rep.extras.length) { const b = strip(facts(R)), a0 = a; { const a = strip(a0); let i = 0; while (a[i] === b[i]) i++; note('R20 same FACTS', a.slice(Math.max(0, i - 60), i + 60) + ' >>> ' + b.slice(Math.max(0, i - 20), i + 60)); } } });
    guard('r20 new', () => { C = JSON.parse(JSON.stringify(was)); const rep = r20Port(sheet, null); say('INFO ', rep); render(); });
    C = was; R = calc(); if (facts(R) !== a) note('R20 LEFT', 'the character changed');
  }
  // the same character as the first one of a freshly opened page: no numbers from before
  const whole = r => Object.fromEntries(Object.entries(r).map(([k, v]) => { try { return [k, JSON.stringify(v)]; } catch (e) { return [k, '']; } }));
  function fresh() {
    R = calc(); const b = whole(R = calc()); const cmp = (w, a) => { for (const k in b) if (a[k] !== b[k]) { const x = a[k] || '', y = b[k] || ''; let i = 0; while (x[i] === y[i]) i++; note(w, k + ': ' + x.slice(Math.max(0, i - 80), i + 40) + ' >>> ' + y.slice(Math.max(0, i - 20), i + 40)); } };
    guard('fresh calc', () => { R = null; cmp('FRESH DIFFERS', whole(R = calc())); }); if (!R) R = calc();
  }
  /** What only the Gambit table has, all at once: a profile, a racial trait of the house rules, its items. */
  function gambitThings() {
    guard('profile', () => { profileChoose(pick(profileList()).id); render(); });
    guard('gambit trait', () => { if (customRace() || chance(.5)) return; tab = 'race'; render(); const on = document.querySelector('#view [data-act="racePointsOn"]'); if (on) on.click(); for (const t of GAMBIT_TRAITS) { const b = [...document.querySelectorAll('#view [data-act="rbtAdd"]:not([disabled])')].find(b => b.dataset.n === t.n); if (b) b.click(); } });
    guard('souls', () => { if (!ritualsOn()) return; const ids = soulKinds().map(e => e.id), s = soulsState(), any = () => chance(.3) ? '' : chance(.1) ? SOUL_OTHER : pick(ids);
      s.paths = s.paths.map(() => ({ kind: chance(.8) ? pick(ids) : '', level: Math.floor(rnd() * (RITUALS + 1)) })); s.jars = 1 + Math.floor(rnd() * SOUL_JARS); s.slots = s.slots.map(j => j.map(any)); C.souls = cleanSouls(s); });
    guard('languages', () => { C.languages = [SIGN_LANGUAGE, ...some([...LANGUAGES.keys()], Math.floor(rnd() * 4)), ...(chance(.2) ? ['Table Cant'] : [])]; if (chance(.7)) fillLanguages(); });
    guard('skinshaper', () => { if (!heldClasses().some(([c, n]) => c === 'Druid')) return; if (chance(.7)) C.archetypes = [...C.archetypes.filter(n => (ARCH.get(lc(n)) || {}).cls !== 'druid'), 'Skinshaper'];
      C.skin = { abil: Object.fromEntries(SKIN_ABIL_AT.map(l => [l, pick(ABIL)])), size: pick(['', 'Small', 'Medium']), base: Object.fromEntries(HOUSE_BASE.map(([k]) => [k, chance(.6)])), pick: Object.fromEntries(HOUSE_STEPS.map(x => [x.at, pick(x.of()).id])) }; render(); });
    guard('gambit gear', () => { hbSync(); for (const e of hbVisible().filter(e => e.type === 'gear')) if (chance(.6)) { hbToggle(e.id, true); const g = C.gear[C.gear.length - 1]; if (e.holds && e.holds.of === 'potion' && chance(.8)) g.holds = pick(potionSpells()).n; } });
  }
  /** Creatures: the animal, a familiar and a cohort where the character may have them, each with a random ready build and a few odd changes. */
  function creatureThings() {
    guard('bond', () => { if (chance(.6)) C.bond = 'companion'; for (const [l, f] of [[7, 'Leadership'], [3, 'Animal Ally'], [3, 'Familiar Bond']]) if (C.level >= l && chance(.35)) C.bonusFeats = [...(C.bonusFeats || []), { n: f, lvl: l, why: 'Bonus feat' }]; });
    guard('creature gear', () => { for (const n of some(['Amulet of Mighty Fists +1', 'Cloak of Resistance +2', 'Belt of Giant Strength +2', 'Leather barding'], 2)) C.gear.push({ item: n, market: 0, how: 'found', effects: gearEffectGuess(n, '') || '', note: '', forComp: true }); });
    for (const [k] of TABS_NOW()) { if (['start', 'rulings', 'story', 'skills'].includes(k)) continue; tab = k; guard('render ' + k, render); const kinds = [...document.querySelectorAll('#view [data-guidepick]')].map(e => e.dataset.guidepick);
      for (const kind of kinds) guard('ready build ' + kind, () => { const box = () => document.querySelector(`#view [data-guidepick="${kind}"]`), before = box(); if (!before) return; before.value = pick([...before.options]).value; before.dispatchEvent(new Event('change', { bubbles: true }));
        const b = [...document.querySelectorAll('#view [data-compuse]')].find(b => b.closest('[data-compguide]') && b.closest('[data-compguide]').contains(box())); if (b) { b.click(); note('INFO ready build', kind); } }); }
  }
  /** The numbers of every creature. */
  const creatureFacts = R => JSON.stringify([R.comp, ...Object.values(R.pets || {}), R.familiar].filter(c => c && !c.none).map(c => ({ hp: c.hp, ac: (c.ac || {}).total ?? c.ac, save: Object.values(c.save || {}).map(s => s.total ?? s), at: c.attacks, feats: c.feats, sk: c.skills, cmb: c.cmb, cmd: c.cmd, abil: Object.values(c.abil || {}).map(a => a && a.total), speed: c.speed })));
  function creatureCheck() {
    R = calc(); const a = facts(R), was = C, b = creatureFacts(R), k = JSON.parse(b), blocks = guard('creature blocks', () => creatureBlocks(R)) || [];
    k.forEach((c, i) => { if (!(c.hp.total > 0 || c.hp.faq > 0 || c.hp > 0)) note('CREATURE HP', i + ' ' + JSON.stringify(c.hp)); for (const x of c.at || []) if (x.dmg && !/^\d+(d\d+)?( ?[+−-] ?\d+)?/.test(x.dmg) && x.dmg !== '—') note('CREATURE DAMAGE', x.n + ': ' + x.dmg); });
    if (blocks.length < k.length) note('CREATURE MISSING', `${k.length} creatures, ${blocks.length} blocks`);
    guard('short code', () => { const got = shareFind(shareCode(JSON.parse(exportText())).join('\n')); if (!got || !got.j) return note('SHORT CODE', JSON.stringify(got)); if (got.lost.length) note('SHORT CODE LOST', got.lost.join(', '));
      C = readSaved(JSON.stringify(got.j)); useClass(C.cls, C.guide); R = calc(); R = calc(); for (const [x, y] of [[a, facts(R)], [b, creatureFacts(R)]]) if (x !== y) { let i = 0; while (x[i] === y[i]) i++; note('SHORT CODE NUMBERS', x.slice(Math.max(0, i - 80), i + 60) + ' >>> ' + y.slice(Math.max(0, i - 20), i + 60)); } });
    C = was; useClass(C.cls, C.guide); R = calc(); R = calc(); if (creatureFacts(R) !== b) note('CREATURES LEFT', 'their numbers changed');
    guard('creatures by level', () => { const L = C.level; for (let l = 1; l <= 20; l++) { C.level = l; ensureLevels(); R = calc(); nums('creatures at ' + l, JSON.parse(creatureFacts(R))); tab = 'class'; render(); } C.level = L; ensureLevels(); R = calc(); R = calc(); const x = creatureFacts(R); if (x !== b) { let i = 0; while (x[i] === b[i]) i++; note('CREATURE LEVEL TRIP', b.slice(Math.max(0, i - 80), i + 60) + ' >>> ' + x.slice(Math.max(0, i - 20), i + 60)); } render(); });
    return k.length;
  }
  function run(seed, kind = '') {
    SHEET.open = false; table = kind === true || kind === 'gambit'; zoo = kind === 'creatures'; const id = guard('make', () => make(seed)) || 'seed ' + seed;
    guard('first render', render); if (table) gambitThings();
    document.body.style.display = 'none'; for (let pass = 0; pass < 2; pass++) for (const [k] of TABS_NOW()) { if (['start', 'rulings', 'story', 'skills'].includes(k)) continue; tab = k; guard('render ' + k, render); guard('fill ' + k, () => fillView(k)); }
    for (const k of ['skills', 'feats', 'traits', 'spells', 'gear', 'class']) { if (!TABS_NOW().some(t => t[0] === k)) continue; tab = k; guard('fill in ' + k, () => { render(); const b = document.querySelector('#view [data-act="fillTab"]'); if (b) b.click(); }); }
    for (const i of some(D.items, 6)) C.gear.push({ item: i.n, market: i.gp || 0, how: 'bought', effects: guard('gear effect ' + i.n, () => gearEffectGuess(i.n, '')) || '', note: '' });
    tab = 'gear'; guard('gear render', () => { render(); fillView('gear'); });
    const w = some(D.equipment.filter(e => /^weapons-/.test(e.g || '')), 3); for (const x of w) C.attacks.push({ weapon: x.n, enh: '' });
    guard('render', render);
    if (zoo) { creatureThings(); guard('render', render); }
    mix(); fresh(); const creatures = zoo ? creatureCheck() : 0; check(); guard('roll20', roll20);
    const open = guard('open items', () => openItems(R).filter(o => o.bad).map(o => o.id + ' | ' + o.title)) || [];
    return { id, log: log.slice(), open, creatures, C: JSON.stringify(C) };
  }
  /** Only makes it, for tests/monkey.js. */
  function only(seed, kind) { table = kind === 'gambit'; zoo = kind === 'creatures'; const id = make(seed); if (zoo) creatureThings(); return id; }
  return { run, only };
})();
