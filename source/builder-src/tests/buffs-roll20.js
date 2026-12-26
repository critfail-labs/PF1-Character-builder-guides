// Buffs on a linked Roll20 sheet (86-roll20-buffs.js): for characters of every class with random buffs and options on, the layer over the
// "Roll20 official sheet" sheet must (1) show the builder's numbers at the table, (2) be what the sheet itself works out from its fields
// and Buffs rows when it recalculates, (3) be empty when nothing is on. The sheet's sums are written out here once more, from its code.
// node tests/buffs-roll20.js [builder.html]
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const path = require('path');
const page0 = path.resolve(process.argv[2] || path.join(__dirname, '..', '..', 'new.html')), PARTS = 4;
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }), errs = [], all = { ok: 0, bad: [], ms: 0, n: 0 };
  const run = async part => { const p = await b.newPage(); p.on('pageerror', e => errs.push(String(e))); await p.goto('file://' + page0); await p.waitForFunction(() => typeof calc === 'function' && typeof r20BuffLayer === 'function');
    const r = await p.evaluate(([part, PARTS]) => {
      const out = { ok: 0, bad: [], ms: 0, n: 0 }, is = (what, got, want) => { if (JSON.stringify(got) === JSON.stringify(want)) out.ok++; else out.bad.push(`${what}: got ${JSON.stringify(got)}, want ${JSON.stringify(want)}`); };
      let seed = 7 + part; const rnd = n => (seed = (seed * 1103515245 + 12345) % 2147483648) % n, pick = l => l[rnd(l.length)];
      const sheet = () => { const v = {}; for (const a of r20Attribs(r20OfficialAttrs(R))) v[a.name] = [a.current, a.max]; return v; };
      const with_ = (v, L) => { const o = { ...v, ...L.set }; L.rows.forEach((r, i) => { for (const [k, x] of Object.entries(r.f)) o[`repeating_buff_-r${i}_${k}`] = [x, '']; }); return o; };
      /** What the sheet's own code makes of a set of fields. */
      const recalc = v => {
        const g = k => (v[k] || [''])[0], n = k => parseInt(g(k)) || 0, o = {}, rows = sec => [...new Set(Object.keys(v).filter(k => k.startsWith(`repeating_${sec}_`)).map(k => k.split('_').slice(0, 3).join('_')))];
        // buffs: the _bonus fields that a row names are written over
        const ab = ['strength', 'dexterity', 'constitution', 'intelligence', 'wisdom', 'charisma'], fixed = R20_SKILLS, words = {}; for (const a of ab) words[a + '_bonus'] = [a, a.slice(0, 3)];
        for (const s of fixed) words[s + '_bonus'] = [s.replace(/_/g, ' '), 'skill', 'skills']; for (const s of ['craft', 'perform', 'profession', 'custom']) for (const r of rows('skill' + s)) words[r + '_bonus'] = ['skill', 'skills', s];
        Object.assign(words, { ac_bonus: ['ac'], ac_armor_bonus: ['armor'], ac_shield_bonus: ['shield'], ac_natural_bonus: ['natural'], ac_deflection_bonus: ['deflection'], ac_dodge_bonus: ['dodge'], attack_bonus: ['attack'], damage_bonus: ['damage'], fortitude_bonus: ['fortitude', 'fort', 'saves'], reflex_bonus: ['reflex', 'ref', 'saves'], will_bonus: ['will', 'saves'], initiative_bonus: ['initiative'], cmb_bonus: ['cmb'], cmd_bonus: ['cmd'], speed_bonus: ['speed'], hp_bonus: ['hp'], sr_bonus: ['sr'], caster1_concentration_bonus: ['concentration'], caster2_concentration_bonus: ['concentration'] });
        const by = {}; for (const r of rows('buff')) for (const part of g(r + '_mods').toLowerCase().split(/[\n|;]/)) { const m = /((?:\+|-)?.*?(?=(?:[a-z\s]+)?\s+to\s+))(?:\s+([a-z\s]+))?(?:\s+to\s+)([^;\n$]+)/i.exec(part.trim()); if (!m) { if (part.trim()) o['unread ' + part] = 1; continue; }
          let hit = 0; for (const f in words) if (words[f].includes(m[3])) { hit++; const t = m[2] || 'untyped', x = g(r + '_toggle') === '1' ? parseInt(m[1]) : 0; (by[f] = by[f] || {})[t] = /^(untyped|dodge|circumstance)$/.test(t) ? (by[f][t] || 0) + x : Math.max(by[f][t] || 0, x); } if (!hit) o['no field for ' + m[3]] = 1; }
        const F = k => by[k] ? Object.values(by[k]).reduce((a, c) => a + c, 0) : n(k); for (const f in by) o[f] = F(f);
        const mod = {}; for (const a of ab) { o[a] = Math.max(0, n(a + '_base') + n(a + '_race') + F(a + '_bonus') + n(a + '_condition')); mod[a] = o[a + '_mod'] = Math.floor((o[a] - 10) / 2); o[a + '_half_mod'] = Math.floor(mod[a] / 2); o[a + '_oneandahalf_mod'] = Math.floor(1.5 * mod[a]); }
        for (const s of ['fortitude', 'reflex', 'will']) o[s] = n(s + '_base') + mod[g(s + '_ability')] + n(s + '_misc') + F(s + '_bonus');
        o.initiative = mod.dexterity + n('initiative_misc') + F('initiative_bonus'); const bab = o.bab = n('class1_bab') + n('class2_bab') + n('class3_bab'); o.cmb_mod = bab + n('cmb_size') + mod.strength + n('cmb_misc') + F('cmb_bonus');
        const cap = R.maxdex == null ? 99 : R.maxdex; let dex = Math.min(mod.dexterity, cap); if (n('ac_condition_nobonus') && dex > 0) dex = 0; o.ac_ability_mod = dex;
        const top = (a, c) => Math.max(n(a), F(c)), armor = top('ac_armor', 'ac_armor_bonus'), shield = top('ac_shield', 'ac_shield_bonus'), nat = top('ac_natural_items', 'ac_natural_bonus'), defl = top('ac_deflection_items', 'ac_deflection_bonus'), dodge = n('ac_dodge_items') + F('ac_dodge_bonus'), c = 10 + F('ac_bonus') + n('ac_misc') + n('ac_size') + n('ac_condition');
        o.ac = c + dex + armor + shield + nat + defl + dodge; o.ac_touch = c + dex + defl + dodge + n('ac_touch_items'); o.ac_flatfooted = c + Math.min(0, dex) + armor + shield + nat + defl + n('ac_flatfooted_items');
        o.cmd_mod = 10 + bab + mod.strength + dex + n('cmb_size') + dodge + defl + n('cmd_condition') + n('cmd_misc') + F('cmd_bonus');
        const pen = n('skill_check_penalty'), sk = (s, to) => { if (!v[s + '_ability']) return; const a = g(s + '_ability'); o[to] = (n(s + '_classkill') && n(s + '_ranks') ? 3 : 0) + n(s + '_ranks') + (/^(strength|dexterity)$/.test(a) && g(s + '_armor_penalty') !== '0' ? pen : 0) + mod[a] + n(s + '_misc') + F(s + '_bonus'); };
        for (const s of fixed) sk(s, s); for (const s of ['craft', 'perform', 'profession', 'custom']) for (const r of rows('skill' + s)) sk(r, r + '_skill');
        for (const i of [1, 2]) if (g(`caster${i}_ability`)) { const a = mod[g(`caster${i}_ability`)]; o[`caster${i}_concentration`] = n(`caster${i}_level`) + a + n(`caster${i}_concentration_misc`) + F(`caster${i}_concentration_bonus`); for (let l = 0; l < 10; l++) o[`caster${i}_dc_level_${l}`] = 10 + l + a + n(`caster${i}_dc_misc`); }
        o.speed = n('speed_condition_nospeed') ? 0 : Math.max(5, 5 * Math.floor((n('speed_base') + F('speed_bonus')) * (parseFloat(g('speed_condition_multiplier')) || 1) / 5));
        o.hp_total = n('hp_base_max_for_test') + n('hp_condition') + F('hp_bonus');
        o.attacks = rows('attacks').map(r => { const h = k => g(`${r}_${k}`), am = k => { const m = /^(\w+?)(_half|_oneandahalf)?$/.exec(k || ''), x = m && mod[m[1]] || 0; return m && m[2] === '_half' ? Math.floor(x / 2) : m && m[2] ? Math.floor(1.5 * x) : x; }; return [h('atkname'), bab + am(h('atktype2')) + (parseInt(h('atkmod')) || 0) + F('attack_bonus'), am(h('dmgattr')) + (parseInt(h('dmgmod')) || 0) + F('damage_bonus'), h('dmgbase')]; });
        return o;
      };
      const check = (what, v, conds) => {
        const a = performance.now(), L = r20BuffLayer(v); out.ms += performance.now() - a; out.n++; const w = with_(v, L), o = recalc(w), T = tableCalc(R), at = k => parseInt((w[k] || [''])[0]) || 0;
        is(`${what}: a recalculation keeps the layer`, Object.keys(o).filter(k => !['attacks', 'hp_total'].includes(k) && (o[k] !== at(k))).map(k => `${k} ${at(k)} -> ${o[k]}`), []);
        is(`${what}: only fields that differ`, Object.entries(L.set).filter(([k, [c, m]]) => v[k] && v[k][0] === c && v[k][1] === m).map(x => x[0]), []); is(`${what}: all text`, Object.values(L.set).flat().every(x => typeof x === 'string'), true);
        if (conds) return [w, T, L];
        const num = [T.ac.total, T.touch.total, T.ff.total, T.save.fort.total, T.save.ref.total, T.save.will.total, T.init.total, T.cmb.total, T.cmd.total, T.speed.total, T.hp.main, T.hp.main, ...ABIL.map(a => T.abil[a].total)];
        is(`${what}: the builder's numbers`, [...['ac', 'ac_touch', 'ac_flatfooted', 'fortitude', 'reflex', 'will', 'initiative', 'cmb_mod', 'cmd_mod', 'speed', 'hp'].map(at), parseInt(w.hp[1]), ...ABIL.map(a => at(r20Abil(a)))], num);
        const X = r20OfficialAttrsOf(T), bad = []; for (const s of R20_SKILLS) if (X[s] != null && +X[s] !== at(s)) bad.push(`${s} ${at(s)}, builder ${X[s]}`); is(`${what}: skills`, bad, []);
        for (const i of [1, 2]) if (X[`caster${i}_concentration`] != null) is(`${what}: caster ${i}`, [at(`caster${i}_concentration`), at(`caster${i}_dc_level_1`)], [X[`caster${i}_concentration`], X[`caster${i}_dc_level_1`]]);
        const A = atTable(() => r20Attacks(R)); is(`${what}: attacks`, A.map(a => { const r = o.attacks.find(x => x[0] === a.name && x[1] === a.its[0] && x[2] === a.plus && (x[3] === (a.dice || '0'))); return r ? 0 : `${a.name} ${a.its[0]} ${a.dice}${a.plus}: ${JSON.stringify(o.attacks.filter(x => x[0] === a.name))}`; }).filter(Boolean), []);
        return [w, T, L];
      };
      const r20OfficialAttrsOf = () => atTable(() => r20OfficialAttrs(R));
      const list = Object.keys(D.classes).filter((c, i) => i % PARTS === part);
      for (const cls of list) for (const lvl of [3, 11]) { const prestige = D.classes[cls].kind === 'prestige'; try { C = prestige ? blankFor('Fighter') : loadTemplate(cls, 0, 0); } catch (e) { C = blankFor(cls); } C.level = prestige ? lvl + 5 : lvl; if (prestige) C.classLevels = Array.from({ length: C.level }, (_, i) => i < 5 ? 'Fighter' : cls); C.play = undefined; ensureLevels();
        if (!C.attacks.length) C.attacks = [{ weapon: '+1 longsword', hand: 'one' }, { weapon: 'Longbow', hand: 'two' }]; if (lvl === 11) C.gear.push({ item: 'Test belt', effects: 'Str enhancement +2; Con enhancement +2; ac deflection +1; saves resistance +2; ac natural +1', market: 0 }); R = calc(); const v = sheet();
        playState(); is(`${cls} ${lvl}: nothing on`, r20BuffLayer(v), { set: {}, rows: [] }); const kept = JSON.stringify(C.play), base = R;
        for (let k = 0; k < 3; k++) { const P = playState(); P.buffs = []; for (let j = 0; j < 1 + rnd(5); j++) { const r = pick([...BUFF.values()]), picks = buffPicks(r), x = { n: r.n }; if (picks.length) x.pick = pick(picks); if (!P.buffs.some(y => y.n === x.n)) P.buffs.push(x); }
          P.opts = optionsHeld().length && rnd(2) ? [pick(optionsHeld()).n] : []; P.cond = []; const what = `${cls} ${lvl} with ${[...P.buffs.map(x => x.n + (x.pick ? ':' + x.pick : '')), ...P.opts].join(', ')}`; check(what, v); C.play.cond = [pick(CONDITIONS)[0], pick(CONDITIONS)[0]].filter((x, i, l) => l.indexOf(x) === i); check(what + ' and ' + C.play.cond, v, true); }
        is(`${cls} ${lvl}: the character is as it was`, R === base, true); }
      if (part) return out;
      // things a table would notice
      const make = () => { C = blankFor('Fighter'); C.level = 8; C.classLevels = Array(8).fill('Fighter'); Object.assign(C, { pointBuy: { Str: 16, Dex: 14, Con: 14, Int: 10, Wis: 12, Cha: 10 }, attacks: [{ weapon: '+1 longsword', hand: 'one' }] }); ensureLevels(); R = calc(); return sheet(); }, on = (buffs, cond = []) => { Object.assign(playState(), { buffs, cond, opts: [] }); };
      let v = make(); on([], ['Shaken']); let [w, T] = check('shaken', v, true); is('shaken: the sheet takes 2 off when it rolls, once', [w.fortitude[0], w.saves_condition[0], w.condition_shaken[0]], [S(R.save.fort.total), '-2', '1']); is('as the builder does', T.save.fort.total, R.save.fort.total - 2);
      v.condition_shaken = ['1', '']; v.saves_condition = ['-2', '']; is('one the sheet has already is left alone', r20BuffLayer(v), { set: {}, rows: [] });
      v = make(); on([{ n: "Bear's Endurance" }]); v.hp = ['30', v.hp[1]]; is('current hit points move with the maximum', r20BuffLayer(v).set.hp, ['46', S(+v.hp[1] + 16)]);
      v = make(); Object.assign(v, { 'repeating_buff_-x1_name': ['Bless', ''], 'repeating_buff_-x1_toggle': ['1', ''], 'repeating_buff_-x1_mods': ['+1 morale to attack; +2 to strength', ''], attack_bonus: ['1', ''], strength_bonus: ['2', ''], buffs_display: ['Bless', ''] }); on([{ n: "Bull's Strength" }, { n: 'Prayer' }]); { const L = r20BuffLayer(v); is('a row the player made stays and counts', [L.set.strength_bonus[0], L.set.attack_bonus[0], L.set.buffs_display[0], L.rows.map(r => r.n)], ['6', '2', "Bless • Bull's Strength • Prayer", ["Bull's Strength", 'Prayer']]); is('and nothing of it is rewritten', Object.keys(L.set).some(k => k.startsWith('repeating_buff')), false); is('strength field as the sheet adds it up', recalc(with_(v, L)).strength_bonus, 6); }
      v = make(); const id = Object.keys(v).find(k => /^repeating_attacks_.*_atkname$/.test(k)).replace(/_atkname$/, ''); v[id + '_rollbase_atk'] = ['{{roll=[[1d20cs>19 + 8[BAB] + 3[STR] + 1[MOD] + 0[TEMP] + (@{attack_condition})[CONDITION] + @{rollmod_attack}[QUERY] ]]}}', '']; v[id + '_rollbase_dmg'] = ['{{dmg1=[[1d8+3[STR] + 1[MOD] + 0[TEMP] + @{rollmod_damage}[QUERY]]]}}', '']; v[id + '_atkbonusdisplay'] = ['+12', '']; v[id + '_atkbonusdisplay1'] = ['/+7', '']; v[id + '_atkdmgdisplay'] = ['1d8+4', ''];
      on([{ n: 'Enlarge Person' }, { n: 'Good Hope' }]); { const s = r20BuffLayer(v).set, at = k => s[id + k][0]; is('the text an attack rolls from', [at('_rollbase_atk').match(/-?\d+\[TEMP\]/)[0], at('_rollbase_dmg').match(/1=\[\[.*?\[TEMP\]/)[0], at('_atkbonusdisplay'), at('_atkbonusdisplay1'), at('_atkdmgdisplay')], ['2[TEMP]', '1=[[2d6+3[STR] + 1[MOD] + 3[TEMP]', '+14', '/+9', '2d6+7']); }
      on([{ n: 'Fly' }, { n: 'Displacement' }, { n: 'Resist Energy', pick: 'cold' }]); { const s = r20BuffLayer(v).set; is('fly, miss chance and resistance are on the sheet', [s.speed_fly[0], /50% miss/.test(s.ac_notes[0]), /cold/.test(s.resist[0])], ['60', true, true]); }
      return out;
    }, [part, PARTS]); all.ok += r.ok; all.bad.push(...r.bad); all.ms += r.ms; all.n += r.n; await p.close(); };
  await Promise.all(Array.from({ length: PARTS }, (_, i) => run(i)));
  console.log(`${all.ok} ok, ${all.bad.length} wrong, ${errs.length} page errors; ${Math.round(all.ms / all.n)} ms a layer`); for (const x of [...all.bad.slice(0, +process.env.N || 25), ...errs]) console.log(' -', x.slice(0, 700)); await b.close(); process.exit(all.bad.length || errs.length ? 1 : 0);
})();
