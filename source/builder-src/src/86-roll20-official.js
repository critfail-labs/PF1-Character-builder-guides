/* ---------- Roll20 export: Roll20 official sheet (the official sheet) ----------
   That sheet (Roll20/roll20-character-sheets, folder Roll20's official sheet, file "(official sheet file)", sheet
   version 1.303) has no import box. The free VTT Enhancement Suite browser add-on (Firefox add-on store; off the Chrome Web Store since 2019, Chrome only by manual install) can replace a
   character with a character file: on the character's sheet, its "Overwrite" button reads a VTTES file
   ({ schema_version: 3, type: 'character', character: { name, avatar, bio, attribs: [{ name, current, max, id }], ... } }),
   wipes the character's attributes and creates the file's ones. Any player who can edit the character may do this;
   no GM rights and no Roll20 Pro are needed. This file writes that VTTES file (r20OfficialDoc).
   VTTES no longer starts on Roll20's Jumpgate engine (it waits for window.d20), so the builder ships its own small
   extension, the MF1 Roll20 Helper (folder "Roll20 Helper"), which loads the same file the same way using only
   window.Campaign; it keeps the character's picture, token and permissions.

   How the sheet is filled:
   - The add-on creates attributes silently, so the sheet's own calculations don't run. The file therefore carries
     both the sheet's input fields (ability base/race/bonus, class rows, save base/misc, skill ranks/class skill/misc,
     AC parts, caster rows) and the totals it would calculate (ability scores and modifiers, saves, AC, CMB/CMD, skills,
     spell DCs), so it reads right at once. The sheet's RECALC button (Configuration tab) recalculates from the inputs;
     the misc fields are chosen so that gives the builder's numbers again.
   - version is set to the sheet's own (1.303) and l1mancer_status to "completed", so opening the sheet doesn't reset
     the character or start Roll20's level-1 character wizard. Anything the file leaves out takes the sheet's default.
   - A Roll20 attribute's max lives on the same attribute: "hp_max" is written as the max of "hp" (r20Attribs).
   - Repeating rows (feats, class features and traits, gear, armor, attacks, spells, extra Perform/Craft/Profession
     skills) get new row ids.
   - Overwrite also replaces the character's picture, token, bio and who controls it with the file's. If the player
     first saves the Roll20 character with the add-on's Export and gives that file to the builder, r20OfficialDoc keeps
     all of those and every attribute the builder doesn't write (buffs, conditions, roll settings), and only replaces
     the builder's own fields and sections.
   The sheet holds 3 class rows and 2 casters; BAB and base saves go on the first class row as totals (the builder
   doesn't split them by class). Weapons use plain BAB plus one attack modifier, so the sheet's iteratives follow BAB. */
const R20_OFFICIAL_VERSION = '1.303';
const R20_SKILLS = ['acrobatics', 'appraise', 'bluff', 'climb', 'craft', 'diplomacy', 'disable_device', 'disguise', 'escape_artist', 'fly', 'handle_animal', 'heal', 'intimidate',
  'knowledge_arcana', 'knowledge_dungeoneering', 'knowledge_engineering', 'knowledge_geography', 'knowledge_history', 'knowledge_local', 'knowledge_nature', 'knowledge_nobility',
  'knowledge_planes', 'knowledge_religion', 'linguistics', 'perception', 'perform', 'profession', 'ride', 'sense_motive', 'sleight_of_hand', 'spellcraft', 'stealth', 'survival', 'swim', 'use_magic_device'];
// Sections the builder fills; with a Roll20 export as the base, these are replaced whole and everything else is kept.
const R20_OFFICIAL_SECTIONS = ['feats', 'abilities', 'gear', 'acitems', 'attacks', 'skillcraft', 'skillperform', 'skillprofession', 'skillcustom', ...[0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => 'spell-' + n)];
const R20_ID_CHARS = '-0123456789abcdefghijklmnopqrstuvwxyz';  // no "_": attribute names split on it
const r20Id = () => { let s = '-'; for (let i = 0; i < 19; i++) s += R20_ID_CHARS[Math.floor(Math.random() * R20_ID_CHARS.length)]; return s; };
const r20Abil = a => lc(ABIL_NAMES[a] || a); // 'Str' -> 'strength'

/** The sheet's field values for the current character: { name: value } plus repeating rows. */
function r20OfficialAttrs(R) {
  const A = {}, rows = [], L = C.level, held = heldClasses().slice(0, 3);
  const row = (sec, f) => { const id = r20Id(); for (const [k, v] of Object.entries(f)) A[`repeating_${sec}_${id}_${k}`] = v; rows.push(sec); };
  const col = (s, c) => sumParts(R.save[s], p => SAVE_COL[c](s, p));
  const acc = ty => sumParts(R.ac, p => acCol(p) === ty);
  // identity and flags
  Object.assign(A, { version: R20_OFFICIAL_VERSION, l1mancer_status: 'completed', mancer_confirm_flag: 0, initialize_character_flag: 0, npc: 0,
    character_name: C.name || 'Character', player: S(C.player), alignment: lc(ALIGN_NAMES[C.alignment] || 'neutral'), deity: S(C.deity),
    race: S(C.race.mode === 'custom' ? C.race.name : C.race.std), size: lc(sizeNameNow()), level: L, xp: 0,
    class: held.map(([c, n]) => `${r20ClassName(c)} ${n}`).join(' / '), senses: sheetSenses().join(', '),
    money_gp: Math.max(0, Math.floor(R.wealth.left)), money_pp: 0, money_sp: 0, money_cp: 0 });
  // abilities: base (point buy, level-ups...), race, bonus (gear, buffs) and the results
  for (const a of ABIL) { const k = r20Abil(a), P = R.abil[a].parts.filter(p => p.on !== false);
    const race = P.filter(p => p.type === 'base' && /^Race/.test(p.src)).reduce((t, p) => t + p.v, 0);
    const base = P.filter(p => p.type === 'base').reduce((t, p) => t + p.v, 0) - race, m = R.mod[a];
    Object.assign(A, { [k + '_base']: base, [k + '_race']: race, [k + '_bonus']: R.abil[a].total - base - race, [k]: R.abil[a].total, [k + '_mod']: m,
      [k + '_base_mod']: Math.floor((base + race - 10) / 2), [k + '_half_mod']: Math.floor(m / 2), [k + '_oneandahalf_mod']: Math.floor(1.5 * m) }); }
  // classes (3 rows); BAB and base saves as totals on row 1
  held.forEach(([c, n], i) => { const p = `class${i + 1}_`, cl = CLS(c) || {};
    Object.assign(A, { [p + 'name']: r20ClassName(c), [p + 'level']: n, [p + 'hitdietype']: cl.hd || 8, [p + 'skillranks_base']: cl.skp || 2, [p + 'favored']: c === favored() ? 1 : 0,
      [p + 'bab']: i ? 0 : R.bab, [p + 'fortitude']: i ? 0 : col('fort', 'base'), [p + 'reflex']: i ? 0 : col('ref', 'base'), [p + 'will']: i ? 0 : col('will', 'base') }); });
  // hit points (current and max on one attribute)
  const hp = C.hpView === 'raw' ? R.hp.raw : R.hp.house;
  Object.assign(A, { hp_base: hp, hp_base_max: hp, hp, hp_max: hp });
  // saves
  for (const [s, k] of [['fort', 'fortitude'], ['ref', 'reflex'], ['will', 'will']]) { const b = col(s, 'base'), am = R.mod[SAVE_ABIL[s]];
    Object.assign(A, { [k + '_base']: b, [k + '_ability']: r20Abil(SAVE_ABIL[s]), [k + '_ability_mod']: am, [k + '_misc']: R.save[s].total - b - am, [k + '_bonus']: 0, [k]: R.save[s].total }); }
  // initiative, BAB, CMB/CMD, melee/ranged
  const str = R.mod.Str, dex = R.mod.Dex, sz = R.size[0], csz = R.size[1];
  const its = b => { const o = []; for (let x = b; o.length === 0 || x > 0; x -= 5) o.push(x); return o; };
  Object.assign(A, { initiative_misc: R.init.total - dex, initiative_bonus: 0, initiative: R.init.total,
    bab: R.bab, bab_max: R.bab, bab_multi: its(R.bab).join(','), bab_size: sz, cmb_size: csz,
    cmb_ability: 'strength', cmb_ability_mod: str, cmb_misc: R.cmb.total - R.bab - str - csz, cmb_bonus: 0, cmb_mod: R.cmb.total,
    melee_ability: 'strength', melee_ability_mod: str, melee_misc: 0, melee_bonus: 0, melee_mod: R.bab + sz + str,
    ranged_ability: 'dexterity', ranged_ability_mod: dex, ranged_misc: 0, ranged_bonus: 0, ranged_mod: R.bab + sz + dex });
  // AC: the builder's columns go in the sheet's manual boxes; misc takes whatever has no box of its own
  const acAb = acc('dex'), dodge = acc('dodge'), defl = acc('deflection');
  Object.assign(A, { ac_ability_primary: 'dexterity', ac_ability_mod: acAb, ac_armor: acc('armor'), ac_shield: acc('shield'), ac_armor_bonus: acc('armor'), ac_shield_bonus: acc('shield'), ac_size: acc('size'),
    ac_natural_bonus: acc('natural'), ac_deflection_bonus: defl, ac_dodge_bonus: dodge, ac_misc: acc('other'), ac_bonus: 0,
    ac_natural_items: 0, ac_deflection_items: 0, ac_dodge_items: 0, ac_touch_items: R.touch.total - (10 + acAb + acc('size') + defl + acc('other') + dodge),
    ac_flatfooted_items: R.ff.total - (10 + Math.min(acAb, 0) + acc('armor') + acc('shield') + acc('size') + acc('natural') + defl + acc('other')),
    ac: R.ac.total, ac_touch: R.touch.total, ac_flatfooted: R.ff.total, ac_natural: acc('natural'), ac_deflection: defl, ac_dodge: dodge,
    armor_check_penalty: R.acp || 0, skill_check_penalty: R.acp || 0, armor_spell_failure: R.asf || 0, sr_base: 0 });
  A.cmd_misc = R.cmd.total - (10 + R.bab + str + Math.max(acAb, 0) + csz + dodge + defl); A.cmd_mod = R.cmd.total;
  // speed and carrying capacity
  const spd = R.speed.total, heavy = r20HeavyLoad(R.abil.Str.total, sizeNameNow());
  Object.assign(A, { speed_race: spd, speed_class: 0, speed_base: spd, speed_character: spd, speed_encumbrance: spd, speed_armor: spd, speed_notmodified: spd, speed: spd,
    encumbrance_load_light: Math.floor(heavy / 3), encumbrance_load_medium: Math.floor(heavy * 2 / 3), encumbrance_load_heavy: heavy,
    encumbrance_lift_head: heavy, encumbrance_lift_ground: heavy * 2, encumbrance_drag_push: heavy * 5 });
  // skills: fixed rows, the first Perform/Craft/Profession in its own row, the rest (and Lore, Artistry) as extra rows
  const firstOf = {};
  for (const n of allSkillNames()) { const s = R.skill[n]; if (!s) continue;
    const abil = r20Abil(s.a), am = R.mod[s.a], pen = ARMOR_CHECK.has(s.a) ? (R.acp || 0) : 0, cs = s.cs ? 1 : 0;
    const f = { classkill: cs, ranks: s.r, ability: abil, ability_mod: am, misc: s.total - (cs && s.r ? 3 : 0) - s.r - am - pen, bonus: 0, armor_penalty: ARMOR_CHECK.has(s.a) ? '1' : '0' };
    const m = /^(Perform|Craft|Profession|Lore|Artistry) \((.+)\)$/.exec(n), key = lc(n).replace(/[()]/g, '').trim().replace(/\s+/g, '_');
    if (m) { const grp = lc(m[1]);
      if (R20_SKILLS.includes(grp) && !firstOf[grp]) { firstOf[grp] = 1; for (const [k, v] of Object.entries(f)) A[`${grp}_${k}`] = v; A[grp + '_name'] = m[2]; A[grp] = s.total; }
      else row({ perform: 'skillperform', craft: 'skillcraft', profession: 'skillprofession' }[grp] || 'skillcustom', Object.assign({ name: R20_SKILLS.includes(grp) ? m[2] : n, skill: s.total }, f)); }
    else if (R20_SKILLS.includes(key)) { for (const [k, v] of Object.entries(f)) A[`${key}_${k}`] = v; A[key] = s.total; }
    else row('skillcustom', Object.assign({ name: n, skill: s.total }, f));
  }
  A.skills_ranks_total = R.ranksUsed;
  // casters (2 at most)
  const book = K => withCaster(K, () => spellBook());
  if (R.casterCalc.length) A.caster_flag = 1;
  R.casterCalc.slice(0, 2).forEach((K, i) => { const p = `caster${i + 1}_`, m = R.mod[K.ca], b = book(K);
    Object.assign(A, { [p + 'flag']: 1, [p + 'class']: r20ClassName(K.ci.cls), [p + 'level']: K.cl, [p + 'ability']: r20Abil(K.ca), [p + 'ability_mod']: m,
      [p + 'concentration_misc']: K.conc.total - K.cl - m, [p + 'concentration_bonus']: 0, [p + 'concentration']: K.conc.total, [p + 'dc_misc']: K.dcBase - 10 - m });
    for (let l = 0; l <= 9; l++) { const d = K.spd[l], n = (b[l] || []).filter(Boolean).length;
      A[p + 'dc_level_' + l] = K.dcBase + l;
      if (!d && !n) continue;
      const atWill = d && typeof d.total !== 'number', base = d ? (atWill ? n : +d.base || 0) : 0, bonus = d && !atWill ? (+d.bonus || 0) + (+d.dom || 0) : 0;
      Object.assign(A, { [p + 'spells_perday_level_' + l]: base, [p + 'spells_bonus_level_' + l]: bonus, [p + 'spells_total_level_' + l]: base + bonus, [p + 'spells_known_level_' + l]: n, ['caster_spells_flag_level_' + l]: 1 }); } });
  const casterNo = Object.fromEntries(R.casterCalc.slice(0, 2).map((K, i) => [K.ci.cls, i + 1]));
  for (const { K, info: s } of r20AllSpells(R)) { const n = casterNo[K.ci.cls]; if (!n) continue;
    row('spell-' + s.lvl, { spelllevel: s.lvl, spellcaster: n, spellname: s.name, spellschool: s.school + (s.subschool ? ` (${s.subschool})` : '') + (s.descriptor ? ` [${s.descriptor}]` : ''),
      spellclasslevel: s.levels, spellcastingtime: s.castTime, spellcomponent: s.components, spellrange: s.range, spellarea: s.area, spelltargets: s.target, spelleffect: s.effect,
      spellduration: s.duration, spellsave: s.save, spellsaveflag: s.saves ? '{{save=1}}' : 0, spelldc_mod: s.saves ? s.dc - (K.dcBase + s.lvl) : 0, spelldc: s.dc == null ? '' : s.dc,
      spellresistance: s.sr, spellresistanceflag: /^no/i.test(s.sr) ? '0' : '{{sr=1}}', spelldesc: s.desc, spelldescflag: '{{descflag=[[1]]}}', spellprepared: 0, 'options-flag': 0 }); }
  // feats, class features, racial traits, traits
  // every description starts with a "Source:" line (83-sources.js) so the GM can see where each one came from
  for (const f of exportFeats()) { const rec = (f.mythic && mythFeatRec(f.n)) || findFeat(f.n) || {};
    row('feats', { name: f.n, type: /combat/i.test(S(rec.type || rec.t)) ? 'combat' : f.mythic ? 'misc' : 'general', prerequisites: S(rec.pre), description: featExportText(f), 'options-flag': 0 }); }
  for (const f of r20Features({ mythic: true })) row('abilities', { name: f.name, type: f.cls ? r20ClassName(f.cls) : 'Racial', description: f.desc, 'options-flag': 0 });
  for (const t of C.traits) row('abilities', { name: t.n, type: 'Trait', description: r20TraitText(t), 'options-flag': 0 });
  // gear, armor and shields, attacks
  const gear = C.gear.filter(g => !g.forComp);
  for (const g of gear) { const r = findItem(g.item) || {};
    row('gear', { name: g.item, quantity: 1, weight: parseFloat(S(r.wt).replace(/,/g, '')) || 0, cost: S(+g.market || 0), notes: ['Source: ' + gearSource(g), g.effects, g.note].filter(Boolean).join('; '), 'options-flag': 0 });
    if (r.ac != null && /^(armor-|shield)/.test(r.g || '')) {
      const acv = R.ac.parts.filter(p => p.src === 'Gear: ' + g.item && ['armor', 'shield'].includes(acCol(p))).reduce((t, p) => t + p.v, 0) || parseInt(r.ac) || 0;
      row('acitems', { name: g.item, equipped: g.off ? 0 : 1, type: /shield/.test(r.g) ? 'shield' : (/armor-(light|medium|heavy)/.exec(r.g) || [, 'light'])[1], ac_bonus: acv,
        check_penalty: parseInt(r.acp) || 0, max_dex_bonus: r.maxdex == null ? '' : parseInt(r.maxdex), spell_failure: parseInt(r.asf) || 0, 'options-flag': 0 }); }
  }
  for (const a of r20Attacks(R)) row('attacks', { atkname: a.name, atktype: 'bab', atkmod: (a.its[0] || 0) - R.bab, atkcritrange: a.critRange, atkrange: a.range ? a.range + ' ft.' : '',
    dmgbase: a.dice || '0', dmgattr: '0', dmgmod: a.plus, dmgcritmulti: a.critMult, dmgtype: a.type, notes: [a.more, a.note].filter(Boolean).join('; '), 'options-flag': 0 });
  return A;
}

/** Attribute list as Roll20 keeps it: "x_max" is the max of "x". Ids come from base (same name) or are new. */
function r20Attribs(A, baseIds = {}) {
  const out = new Map();
  for (const [k, v] of Object.entries(A)) {
    const isMax = k.endsWith('_max');  // "x_max" is Roll20's max of attribute "x"
    const name = isMax ? k.slice(0, -4) : k;
    const a = out.get(name) || { name, current: '', max: '', id: baseIds[name] || r20Id() };
    if (isMax) a.max = v; else a.current = v;
    out.set(name, a);
  }
  return [...out.values()].map(a => ({ name: a.name, current: S(a.current), max: S(a.max), id: a.id }));
}

/** The VTTES character file. base: the player's own VTTES export of the Roll20 character (optional) whose picture,
    token, bio, journal settings and other attributes are kept (the bio is replaced when the Story tab has a backstory). */
function r20OfficialDoc(R, base) {
  const A = r20OfficialAttrs(R), b = base && base.character ? base.character : null;
  const ours = new Set(Object.keys(A).map(k => k.replace(/_max$/, '')));
  const mine = n => ours.has(n) || R20_OFFICIAL_SECTIONS.some(s => n.startsWith(`repeating_${s}_`) || n === `_reporder_repeating_${s}`);
  const kept = b ? (b.attribs || []).filter(a => !mine(a.name)) : [];
  const ids = b ? Object.fromEntries((b.attribs || []).map(a => [a.name, a.id])) : {};
  const story = String(C.backstory || '').trim();
  const bio = [...(story ? ['<h3>Backstory</h3>', ...story.split(/\n\s*\n/).map(t => `<p>${esc(t).replace(/\n/g, '<br>')}</p>`)] : []),
    ...[C.notes, C.summary && 'Summary: ' + C.summary, C.tactics && 'Tactics: ' + C.tactics].filter(Boolean).map(t => `<p>${esc(t)}</p>`)].join('');
  return { schema_version: 3, type: 'character', character: {
    oldId: b ? S(b.oldId) : '', name: C.name || 'Character', avatar: b ? S(b.avatar) : '', bio: b && !story ? S(b.bio) : bio, gmnotes: b ? S(b.gmnotes) : '',
    defaulttoken: b ? S(b.defaulttoken) : '', tags: b ? S(b.tags) : '', controlledby: b ? S(b.controlledby) : '', inplayerjournals: b ? S(b.inplayerjournals) : '',
    attribs: [...kept, ...r20Attribs(A, ids)], abilities: b ? (b.abilities || []) : [] } };
}
/** Is this JSON a VTT Enhancement Suite character export? Returns its character or null. */
const r20VttesChar = j => j && j.schema_version >= 2 && (j.type === 'character' || j.schema_version === 2) && (j.character || j).attribs ? (j.character || j) : null;
