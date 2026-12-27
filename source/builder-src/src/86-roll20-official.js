/* ---------- Roll20 export: Roll20 official sheet (the official sheet) ----------
   That sheet (Roll20/roll20-character-sheets, folder "Roll20 official sheet", file "MathFinder Official.html", sheet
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
   - Repeating rows (feats, class features and traits, gear, armor, attacks, spells, spell-like abilities, extra
     Perform/Craft/Profession skills) get new row ids. Roll20 shows rows in the order of their ids unless the section's
     _reporder attribute names another one, so the ids go up in the order written and _reporder lists them too.
   - What can be done so often a day is listed twice: in its place among the feats, features and traits, and under
     Spells > Spell-Like with the sheet's counter (r20LimitedRow). That tab only shows for a caster, so a character
     without spells gets the caster switch as well.
   - Overwrite also replaces the character's picture, token, bio and who controls it with the file's. If the player
     first saves the Roll20 character with the add-on's Export and gives that file to the builder, r20OfficialDoc keeps
     all of those and every attribute the builder doesn't write (buffs, conditions, roll settings), and only replaces
     the builder's own fields and sections.
   The sheet holds 3 class rows and 2 casters; BAB and base saves go on the first class row as totals (the builder
   doesn't split them by class). Weapons use BAB ("BAB Full" with its iteratives, "BAB Max" for a single attack) plus the
   ability that counts plus one modifier for the rest (r20AttackFields), so a changed ability on the sheet changes the attack. */
const R20_OFFICIAL_VERSION = '1.303';
const R20_SKILLS = ['acrobatics', 'appraise', 'bluff', 'climb', 'craft', 'diplomacy', 'disable_device', 'disguise', 'escape_artist', 'fly', 'handle_animal', 'heal', 'intimidate',
  'knowledge_arcana', 'knowledge_dungeoneering', 'knowledge_engineering', 'knowledge_geography', 'knowledge_history', 'knowledge_local', 'knowledge_nature', 'knowledge_nobility',
  'knowledge_planes', 'knowledge_religion', 'linguistics', 'perception', 'perform', 'profession', 'ride', 'sense_motive', 'sleight_of_hand', 'spellcraft', 'stealth', 'survival', 'swim', 'use_magic_device'];
// Sections the builder fills; with a Roll20 export as the base, these are replaced whole and everything else is kept.
const R20_OFFICIAL_SECTIONS = ['feats', 'abilities', 'gear', 'acitems', 'attacks', 'skillcraft', 'skillperform', 'skillprofession', 'skillcustom', 'spell-like', ...[0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => 'spell-' + n)];
const R20_ID_CHARS = '-0123456789abcdefghijklmnopqrstuvwxyz';  // no "_": attribute names split on it
const r20Id = () => { let s = '-'; for (let i = 0; i < 19; i++) s += R20_ID_CHARS[Math.floor(Math.random() * R20_ID_CHARS.length)]; return s; };
/** Makes row ids that sort in the order they are asked for: 20 characters, which the sheet's code counts on. */
function r20RowIds() { const start = r20Id().slice(0, 14); let n = 0; return () => start + String(n++).padStart(6, '0'); }
const r20Abil = a => lc(ABIL_NAMES[a] || a); // 'Str' -> 'strength'

/** Whether the sheet's own attack steps (BAB, then 5 lower while above 0) are this attack's; a single attack is written as one. */
const r20SameSteps = (its, bab) => its.length === 1 || (its.every((v, i) => v === its[0] - 5 * i) && its.length === Math.max(1, Math.ceil(bab / 5)));
/** Attack and damage of one weapon row as the sheet adds them up: BAB + ability + the rest, and ability (x1.5, x1/2) + the rest. */
function r20AttackFields(a, R) {
  const times = { 1.5: ['_oneandahalf', m => Math.floor(1.5 * m)], 0.5: ['_half', m => Math.floor(m / 2)] }, d = a.dmgAbil, m = d ? R.mod[d] : 0;
  const [suffix, share] = (m > 0 && /^(Str|Dex)$/.test(d) && times[a.dmgTimes]) || ['', v => v];
  return { atktype: a.its.length > 1 ? 'bab' : 'bab_max', atktype2: r20Abil(a.abil), atkmod: (a.its[0] || 0) - R.bab - R.mod[a.abil],
    dmgattr: d ? r20Abil(d) + suffix : '0', dmgmod: a.plus - share(m) };
}

/** A row of the Spells tab's Spell-Like list for something with uses per day (a row of resourcesOf): the sheet counts the used ones against the
    maximum. Rounds, points or feet are named; perday_qty is what RECALC reads the maximum from. */
function r20LimitedRow(r, from, desc) {
  const name = r20Clean(r.n) + (r.holds ? ` (${r20Clean(r.holds.replace(/[()]/g, ''))})` : '') + (r.unit === 'times' ? '' : ` (${r.unit})`);
  return { spellname: name, spelldisplay: `${name} — per day`, spelllevel: 'like', spellclasslevel: from, timesperday: 'per-day', perday: 0, perday_max: r.v, perday_qty: r.v, spellprepared: 1,
    spelldesc: desc, spelldescflag: '{{descflag=[[1]]}}', 'options-flag': 0 };
}

/** A row of the same list for a soul kind's ability or an extra power without uses per day: at will, always on, or paid with hero points (then its name says how many). It has no count of its own. */
const r20SoulRow = s => ({ spellname: r20Clean(s.cost ? `${s.n} (${soulCost(s)})` : s.n), spelldisplay: `${s.n} — ${soulHow(s)}`, spelllevel: 'like', spellclasslevel: s.src, timesperday: 'at-will', spellprepared: 1,
  spelldesc: srcLine(s.src, (s.cost ? `Costs ${soulCost(s)}.\n` : '') + s.t), spelldescflag: '{{descflag=[[1]]}}', 'options-flag': 0 });

/** The sheet's first two columns for an ability score: base (point buy, level increases, age, tomes, mythic) and race. */
function r20ScoreBase(R, a) {
  const P = R.abil[a].parts.filter(p => p.on !== false && p.type === 'base'), sum = l => l.reduce((t, p) => t + p.v, 0), race = sum(P.filter(p => /^Race/.test(p.src)));
  return { base: sum(P) - race, race };
}
/** The sheet's field values for the current character: { name: value } plus repeating rows. */
function r20OfficialAttrs(R) {
  const A = {}, order = {}, rowId = r20RowIds(), L = C.level, held = heldClasses().slice(0, 3);
  const row = (sec, f) => { const id = rowId(); for (const [k, v] of Object.entries(f)) A[`repeating_${sec}_${id}_${k}`] = v; (order[sec] = order[sec] || []).push(id); };
  const col = (s, c) => sumParts(R.save[s], p => SAVE_COL[c](s, p));
  const acc = ty => sumParts(R.ac, p => acCol(p) === ty);
  // identity and flags
  Object.assign(A, { version: R20_OFFICIAL_VERSION, l1mancer_status: 'completed', mancer_confirm_flag: 0, initialize_character_flag: 0, npc: 0,
    character_name: C.name || 'Character', player: S(C.player), alignment: lc(ALIGN_NAMES[C.alignment] || 'neutral'), deity: S(C.deity), ...Object.fromEntries(['age', 'gender', 'height', 'weight'].filter(k => looks()[k]).map(k => [k, S(looks()[k])])),
    race: S(C.race.mode === 'custom' ? C.race.name : C.race.std), size: lc(sizeNameNow()), level: L, xp: 0,
    class: heldClasses().map(([c, n]) => `${r20ClassName(c)} ${n}`).join(' / '), senses: sheetSenses(R.E).join(', '), languages: languagesKnown().join(', '),
    money_gp: Math.max(0, Math.floor(R.wealth.left)), money_pp: 0, money_sp: 0, money_cp: 0 });
  // abilities: base (point buy, level-ups...), race, bonus (gear, buffs) and the results
  for (const a of ABIL) { const k = r20Abil(a), { base, race } = r20ScoreBase(R, a), m = R.mod[a];
    Object.assign(A, { [k + '_base']: base, [k + '_race']: race, [k + '_bonus']: R.abil[a].total - base - race, [k]: R.abil[a].total, [k + '_mod']: m,
      [k + '_base_mod']: Math.floor((base + race - 10) / 2), [k + '_half_mod']: Math.floor(m / 2), [k + '_oneandahalf_mod']: Math.floor(1.5 * m) }); }
  // classes (3 rows); BAB and base saves as totals on row 1
  held.forEach(([c, n], i) => { const p = `class${i + 1}_`, cl = CLS(c) || {};
    Object.assign(A, { [p + 'name']: r20ClassName(c), [p + 'level']: n, [p + 'hitdietype']: classHd(c) || 8, [p + 'skillranks_base']: classSkp(c) || 2, [p + 'favored']: isFavored(c) ? 1 : 0,
      [p + 'bab']: i ? 0 : R.bab, [p + 'fortitude']: i ? 0 : col('fort', 'base'), [p + 'reflex']: i ? 0 : col('ref', 'base'), [p + 'will']: i ? 0 : col('will', 'base') }); });
  // hit points (current and max on one attribute)
  const hp = R.hp.main;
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
    armor_check_penalty: R.acp || 0, skill_check_penalty: R.acp || 0, armor_spell_failure: R.asf || 0 });
  A.cmd_misc = R.cmd.total - (10 + R.bab + str + Math.max(acAb, 0) + csz + dodge + defl); A.cmd_mod = R.cmd.total;
  // defenses, and the bonuses that count only sometimes, in the notes next to the saves (85-vtt-extras.js)
  const DF = exportDefenses(R), saveNote = w => r20SaveNote(DF, w);
  Object.assign(A, { dr: DF.dr.join(', '), resist: DF.resist.join(', '), immune: DF.immune.join(', '), sr_base: DF.sr, sr: DF.sr,
    fortitude_notes: saveNote('Fortitude'), reflex_notes: saveNote('Reflex'), will_notes: saveNote('Will'), ac_notes: DF.miss.join('; '), misc_notes: DF.other.map(c => c.txt).join('; ') });
  // speed and carrying capacity. The builder doesn't count carried load (31-speed.js), so coins don't weigh here either: the sheet counts them
  // by default (50 a pound), and gold still to spend would overload the character and lower AC, speed and skills there.
  const spd = R.speed.total, heavy = r20HeavyLoad(R.abil.Str.total, sizeNameNow());
  Object.assign(A, { speed_race: spd, speed_class: 0, speed_base: spd, speed_character: spd, speed_encumbrance: spd, speed_armor: spd, speed_notmodified: spd, speed: spd,
    encumbrance_load_light: Math.floor(heavy / 3), encumbrance_load_medium: Math.floor(heavy * 2 / 3), encumbrance_load_heavy: heavy,
    encumbrance_lift_head: heavy, encumbrance_lift_ground: heavy * 2, encumbrance_drag_push: heavy * 5,
    encumbrance_coins_flag: 0, encumbrance_load_bonus: C.gear.some(g => gearWorn(g) && /muleback cords/i.test(g.item)) ? 8 : 0, encumbrance: 'light', encumbrance_check_penalty: 0, encumbrance_ability_maximum: '-' });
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
  A.skills_ranks_total = R.ranksUsed + R.bgUsed;
  // casters: the sheet has room for two; a third one's spells go on an ability row, after the features
  const book = K => bookWithBonus(K);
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
    row('spell-' + s.lvl, { spellname: s.name, spelldisplay: s.name, spelllevel: s.lvl, spellcaster: n, spellschool: s.school + (s.subschool ? ` (${s.subschool})` : '') + (s.descriptor ? ` [${s.descriptor}]` : ''),
      spellclasslevel: s.levels, spellcastingtime: s.castTime, spellcomponent: s.components, spellrange: s.range, spellarea: s.area, spelltargets: s.target, spelleffect: s.effect,
      spellduration: s.duration, spellsave: s.save, spellsaveflag: s.saves ? '{{save=1}}' : 0, spelldc_mod: s.saves ? s.dc - (K.dcBase + s.lvl) : 0, spelldc: s.dc == null ? '' : s.dc,
      spellresistance: s.sr, spellresistanceflag: /^no/i.test(s.sr) ? '0' : '{{sr=1}}', spelldesc: s.desc, spelldescflag: '{{descflag=[[1]]}}', spellprepared: 0, 'options-flag': 0 }); }
  // feats, class features, racial traits, traits
  // every description starts with a "Source:" line (83-sources.js) so the GM can see where each one came from
  // the uses per day stand behind the name, "Rage (23 rounds/day)"; the one counter for them is under Spell-Like
  const uses = exportUses(R), named = (n, r) => r ? `${n.replace(/\s*\(?\b\d+\/day\)?/, '')} (${usesText(r)})` : n; // the class table's own "4/day" goes
  const limited = [], limit = (r, from, desc) => { if (r && r.day !== false) limited.push(r20LimitedRow(r, from, desc)); }; // hero points don't come back each day
  const ability = (n, type, desc, r) => { row('abilities', { name: named(n, r), type, description: desc, 'options-flag': 0 }); limit(r, type, desc); };
  const typeOf = f => f.kind === 'class' ? r20ClassName(f.cls) : f.kind === 'race' ? ['Racial', f.rp].filter(Boolean).join(', ') : cap(f.kind);
  const features = r20Features({ mythic: true, uses }), racial = features.filter(f => f.kind === 'race');
  for (const f of racial) ability(f.name, typeOf(f), f.desc, f.uses);
  for (const t of C.traits) { const u = uses.take('trait', t.n); ability(t.n, 'Trait', r20TraitText(t, u), u); }
  for (const f of features.slice(racial.length)) ability(f.name, typeOf(f), f.desc, f.uses);
  for (const f of exportFeats()) { const u = uses.take('feat', f.n), rec = (f.mythic && mythFeatRec(f.n)) || findFeat(f.n) || {}, desc = featExportText(f, u);
    row('feats', { name: named(f.n, u), type: /combat/i.test(S(rec.type || rec.t)) ? 'combat' : f.mythic ? 'misc' : 'general', prerequisites: S(rec.pre), description: desc, 'options-flag': 0 }); limit(u, 'Feat', desc); }
  for (const g of C.gear.filter(g => !g.forComp)) for (const r of uses.items(S(g.item).trim())) if (!limited.some(x => x.of === r)) limited.push(Object.assign(r20LimitedRow(r, 'Gear', srcLine(gearSource(g), [usesLine(r), r.text, r.spell && `${r.spell.n}: ${briefText(r.spell.text, 400)}`].filter(Boolean).join('\n'))), { of: r }));
  const like = [...limited.map(({ of, ...f }) => f), ...soulLikes().map(r20SoulRow)];
  for (const f of like) row('spell-like', f);
  if (like.length && !R.casterCalc.length) Object.assign(A, { caster_flag: 1, caster1_flag: 1 });
  for (const K of R.casterCalc.slice(2)) row('abilities', { name: `Spells: ${r20ClassName(K.ci.cls)}`, type: r20ClassName(K.ci.cls), 'options-flag': 0,
    description: `Caster level ${K.cl}, concentration ${sgn(K.conc.total)}, save DC ${K.dcBase} + spell level (${K.ca}).\n` + Object.entries(book(K)).filter(([, l]) => (l || []).length).map(([s, l]) => `Level ${s} (${(K.spd[s] || {}).total || 0} a day): ${l.filter(Boolean).join(', ')}`).join('\n') });
  const pets = creatureBlocks(R);
  for (const b of pets) row('abilities', { name: b.title, type: b.kind, description: srcLine(b.src, b.text), 'options-flag': 0 });
  // gear, armor and shields, attacks
  const gear = C.gear.filter(g => !g.forComp);
  for (const g of gear) { const r = findItem(g.item) || {};
    row('gear', { name: g.item, quantity: 1, weight: gearWeight(g), cost: S(+g.market || 0), notes: ['Source: ' + gearSource(g), g.effects, chargesSay(g), holdsLine(g), g.note].filter(Boolean).join('; '), 'options-flag': 0 });
    if (r.ac != null && /^(armor-|shield)/.test(r.g || '')) {
      const acv = R.ac.parts.filter(p => p.src === 'Gear: ' + g.item && ['armor', 'shield'].includes(acCol(p))).reduce((t, p) => t + p.v, 0) || parseInt(r.ac) || 0;
      row('acitems', { name: g.item, equipped: g.off ? 0 : 1, type: /shield/.test(r.g) ? 'shield' : (/armor-(light|medium|heavy)/.exec(r.g) || [, 'light'])[1], ac_bonus: acv,
        check_penalty: parseInt(r.acp) || 0, max_dex_bonus: Number.isFinite(parseInt(r.maxdex)) ? parseInt(r.maxdex) : '', spell_failure: parseInt(r.asf) || 0, 'options-flag': 0 }); }
  }
  for (const a of r20Attacks(R)) row('attacks', { atkname: a.name, ...r20AttackFields(a, R), atkcritrange: a.critRange, atkrange: a.range ? a.range + ' ft.' : '',
    dmgbase: a.dice || '0', dmgcritmulti: a.critMult, dmgtype: a.type, notes: [r20SameSteps(a.its, R.bab) ? '' : 'Attack bonuses: ' + a.its.map(sgnS).join('/'), a.more, a.note].filter(Boolean).join('; '), 'options-flag': 0 });
  // the companion's and the wild shape form's attacks, after the character's own and with their name in front
  for (const b of pets) for (const x of b.attacks) { const a = attackNumbers(x.dmg, x.crit);
    row('attacks', { atkname: `${b.name}: ${x.n}`, atktype: x.its.length > 1 ? 'bab' : 'bab_max', atkmod: (x.its[0] || 0) - R.bab, atkcritrange: a.critRange, atkrange: '', dmgbase: a.dice || '0', dmgattr: '0', dmgmod: a.plus, dmgcritmulti: a.critMult, dmgtype: '',
      notes: [x.its.length > 1 ? x.its.map(sgnS).join('/') : '', a.more, x.note].filter(Boolean).join('; '), 'options-flag': 0 }); }
  for (const [sec, ids] of Object.entries(order)) A[`_reporder_repeating_${sec}`] = ids.join(',');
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

/** The character as the builder keeps it, sent along beside the sheet's values. The Roll20 Helper stores it in the player's own
    browser and never on the sheet; linking that sheet later (88-roll20-read.js) then knows when everything was taken. */
const r20BuildCopy = () => { const c = JSON.parse(JSON.stringify(C)); delete c.r20; delete c.art; return c; }; // the picture goes along as pf1_art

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
    ...[C.notes, ...tacticsExport(R)].filter(Boolean).map(t => `<p>${esc(t)}</p>`)].join('');
  return { schema_version: 3, type: 'character', character: {
    oldId: b ? S(b.oldId) : '', name: C.name || 'Character', avatar: b ? S(b.avatar) : '', bio: b && !story ? S(b.bio) : bio, gmnotes: b ? S(b.gmnotes) : '',
    defaulttoken: b ? S(b.defaulttoken) : '', tags: b ? S(b.tags) : '', controlledby: b ? S(b.controlledby) : '', inplayerjournals: b ? S(b.inplayerjournals) : '',
    attribs: [...kept, ...r20Attribs(A, ids)], abilities: b ? (b.abilities || []) : [],
    pf1_build: r20BuildCopy() } };
}
/** Is this JSON a VTT Enhancement Suite character export? Returns its character or null. */
const r20VttesChar = j => j && j.schema_version >= 2 && (j.type === 'character' || j.schema_version === 2) && (j.character || j).attribs ? (j.character || j) : null;
