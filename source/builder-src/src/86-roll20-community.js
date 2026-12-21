/* ---------- Roll20 export: Community sheet ----------
   Roll20 has no "upload a character file" button for free accounts. The Community sheet character sheet has a
   "HeroLab Character Import" box on its Settings tab instead: paste text into it, click outside the box, and the
   sheet fills itself in. That runs inside the sheet (a sheet worker), so it needs no Roll20 Pro and no API scripts.
   The box reads Hero Lab's XML export converted to JSON: { document: { public: { character: {...} } } }, with each XML
   attribute as a "_name" key. This file writes the current character in that shape (r20CommunityDoc); 87-roll20-ui.js hands it
   over as a .txt file plus the clipboard.

   The sheet's reader is HLImport.js in github.com/Roll20/roll20-character-sheets ("Community sheet/dev/src").
   It reads most sections without checking that they exist, so every section is always written (empty when there's
   nothing to say), and these rules keep it from stopping part-way:
   - attributes in the order Str, Dex, Con, Int, Wis, Cha (it takes Con as attribute[2]); saves as a list.
   - two special abilities whose names match once "(...)" is removed would make it crash, so specials are de-duplicated
     on that cleaned name (r20Features).
   - every spell's _class must equal its spell class's name with "(...)" removed (r20ClassName gives one name for both).
   - spell ranges in the exact wording it switches on (r20Range).
   What the sheet's import leaves to the player: weapons land in the inventory with their dice, not on the attack list
   (one click on "Create Atk" per weapon), and HP, saves and BAB are put on the first class row. Importing again into the
   same character updates the rows it made (it matches them by name). Nothing here changes the character or the save
   file; tests/roll20.js checks the text for many characters against what the sheet's reader needs. */

/** "close (25 ft. + 5 ft./2 levels)" -> the sheet's own wording, so it picks Close/Medium/Long; anything else as is. */
function r20Range(r) {
  const s = S(r).trim(), l = lc(s);
  if (l.startsWith('close')) return 'close (25 + 5 ft./2 levels)';
  if (l.startsWith('medium')) return 'medium (100 + 10 ft./level)';
  if (l.startsWith('long')) return 'long (400 + 40 ft./level)';
  if (l === 'touch' || l === 'personal') return l;
  return s;
}

/** One spell in Hero Lab's shape. */
function r20HLSpell(s, cls) {
  return { _name: s.name, _level: S(s.lvl), _class: cls, _casterlevel: S(s.cl), _componenttext: s.components, _casttime: s.castTime, _range: r20Range(s.range), _duration: s.duration,
    _area: s.area, _effect: s.effect, _target: s.target, _save: s.save, _dc: s.dc == null ? '' : S(s.dc), _resist: s.sr,
    _schooltext: s.school, _subschooltext: s.subschool, _descriptortext: s.descriptor, description: s.desc };
}

/** The current character (C, with its results R) as Hero Lab JSON for the Community sheet's import box. */
function r20CommunityDoc(R) {
  const L = C.level, size = sizeNameNow(), held = heldClasses(), gst = gestaltOn();
  const clsNames = Object.fromEntries(held.map(([c]) => [c, r20ClassName(c)]));
  const archOf = c => C.archetypes.filter(an => (ARCH.get(lc(an)) || {}).cls === c || (!(ARCH.get(lc(an)) || {}).cls && c === C.cls));
  const casters = Object.fromEntries(R.casterCalc.map(K => [K.ci.cls, K]));
  const classes = held.map(([c, n]) => {
    const K = casters[c], a = archOf(c), o = { _name: clsNames[c] + (a.length ? ` (${a.join(', ')})` : ''), _level: S(n) };
    if (K) Object.assign(o, { _casterlevel: S(K.cl), _basespelldc: S(K.dcBase), _concentrationcheck: S(K.conc.total), overcomespellresistance: S(K.cl) });
    return o;
  });
  const hd = c => (CLS(c) || {}).hd || 8;
  const hitdice = gst ? `${L}d${Math.max(...held.map(([c]) => hd(c)))}` : held.map(([c, n]) => `${n}d${hd(c)}`).join('+');
  const its = b => { const o = []; for (let x = b; o.length === 0 || x > 0; x -= 5) o.push(sgnS(x)); return o.join('/'); };
  const col = (s, c) => sumParts(R.save[s], p => SAVE_COL[c](s, p));
  const gear = C.gear.filter(g => !g.forComp);
  const recOf = g => findItem(g.item) || {};
  const acFrom = g => R.ac.parts.filter(p => p.src === 'Gear: ' + g.item && ['armor', 'shield'].includes(acCol(p))).reduce((t, p) => t + p.v, 0);
  const isArmor = g => { const r = recOf(g); return r.ac != null && /^(armor-|shield)/.test(r.g || ''); };
  const weapons = r20Attacks(R).map(a => {
    const o = { _name: a.name, _attack: a.its.map(sgnS).join('/'), _damage: a.dmg, _typetext: a.type, ranged: a.ranged };
    if (a.crit) o._crit = a.crit;
    if (a.range) o.rangedattack = { _rangeincvalue: S(a.range) };
    return o;
  });
  const fx = (re, label) => R.E.filter(e => re.test(e.t) && (e.set != null ? e.set : e.v) != null).map(e => ({ _shortname: label(e, e.set != null ? e.set : e.v) }));
  const list = (key, a) => a.length ? { [key]: a } : {};
  const str = R.abil.Str.total, heavy = r20HeavyLoad(str, size);
  const spells = r20AllSpells(R).map(({ K, info }) => r20HLSpell(info, clsNames[K.ci.cls] || r20ClassName(K.ci.cls)));
  const feats = exportFeats().map(f => ({ _name: f.n, description: featExportText(f) })); // with Source lines (83-sources.js)
  const ch = {
    _name: C.name || 'Character', _playername: S(C.player), _role: 'pc',
    race: { _name: S(C.race.mode === 'custom' ? C.race.name : C.race.std), _racetext: S(C.race.mode === 'custom' ? C.race.name : C.race.std) },
    alignment: { _name: ALIGN_NAMES[C.alignment] || S(C.alignment) }, deity: { _name: S(C.deity) },
    personal: { _gender: '', _age: '', _hair: '', _eyes: '', _skin: '', charheight: { _text: '' }, charweight: { _text: '' }, description: [C.backstory, C.notes, C.summary, C.tactics].map(x => String(x || '').trim()).filter(Boolean).join('\n\n') },
    size: { _name: size }, types: { type: { _name: C.race.mode === 'custom' ? S(C.race.type || 'Humanoid') : 'Humanoid' } },
    subtypes: C.race.mode === 'custom' && C.race.subtype ? { subtype: { _name: C.race.subtype } } : {},
    challengerating: { _text: 'CR ' + L }, xpaward: { _value: S(CR_XP[L] || 0) }, xp: { _total: '0' },
    classes: { _level: S(L), class: classes },
    spellclasses: R.casterCalc.length ? { spellclass: R.casterCalc.map(K => ({ _name: clsNames[K.ci.cls] || r20ClassName(K.ci.cls),
      spelllevel: Object.keys(K.spd).map(Number).sort((a, b) => a - b).map(s => ({ _level: S(s), _maxcasts: typeof K.spd[s].total === 'number' ? S(K.spd[s].total) : '0' })) })) } : {},
    spellsknown: list('spell', spells), spellbook: {}, spellsmemorized: {},
    attributes: { attribute: ABIL.map(a => ({ _name: ABIL_NAMES[a], attrvalue: { _base: S(sumParts(R.abil[a], p => p.type === 'base')), _modified: S(R.abil[a].total) }, attrbonus: { _base: S(R.mod[a]), _modified: S(R.mod[a]) } })) },
    saves: { allsaves: { situationalmodifiers: { _text: '' } }, save: [['fort', 'Fort'], ['ref', 'Ref'], ['will', 'Will']].map(([s, ab]) => ({ _abbr: ab, _save: sgnS(R.save[s].total), _base: sgnS(col(s, 'base')), _fromresist: sgnS(col(s, 'res')), _fromattr: sgnS(col(s, 'abil')), situationalmodifiers: { _text: '' } })) },
    health: { _hitpoints: S(C.hpView === 'raw' ? R.hp.raw : R.hp.house), _hitdice: hitdice },
    initiative: { _total: sgnS(R.init.total), _attrtext: sgnS(R.mod.Dex), _attrname: 'Dexterity', situationalmodifiers: { _text: '' } },
    penalties: { penalty: [{ _name: 'Armor Check Penalty', _value: S(R.acp || 0) }, { _name: 'Max Dex Bonus', _value: S(R.maxdex == null ? 1000 : R.maxdex) }] },
    armorclass: { _ac: S(R.ac.total), _touch: S(R.touch.total), _flatfooted: S(R.ff.total), _fromarmor: S(sumParts(R.ac, p => acCol(p) === 'armor')), _fromshield: S(sumParts(R.ac, p => acCol(p) === 'shield')),
      _fromdexterity: S(sumParts(R.ac, p => acCol(p) === 'dex')), _fromsize: S(sumParts(R.ac, p => acCol(p) === 'size')), _fromnatural: S(sumParts(R.ac, p => acCol(p) === 'natural')),
      _fromdeflect: S(sumParts(R.ac, p => acCol(p) === 'deflection')), _fromdodge: S(sumParts(R.ac, p => acCol(p) === 'dodge')), _fromcharisma: '', _fromwisdom: '' },
    defenses: { armor: gear.filter(isArmor).map(g => ({ _name: g.item, _ac: S(acFrom(g) || parseInt(recOf(g).ac) || 0), _equipped: g.off ? 'no' : 'yes' })), special: [] },
    melee: list('weapon', weapons.filter(w => !w.ranged)), ranged: list('weapon', weapons.filter(w => w.ranged)),
    trackedresources: { trackedresource: [] },
    magicitems: {}, gear: list('item', gear.map(g => { const r = recOf(g); return { _name: g.item, _quantity: '1', weight: { _value: S(parseFloat(S(r.wt).replace(/,/g, '')) || 0) }, cost: { _value: S(+g.market || 0) }, description: ['Source: ' + gearSource(g), g.effects, g.note, r20Text(r.text)].filter(Boolean).join('\n') }; })),
    attack: { _baseattack: its(R.bab), _meleeattack: its(R.bab + R.mod.Str + R.size[0]), _rangedattack: its(R.bab + R.mod.Dex + R.size[0]), special: [] },
    otherspecials: list('special', r20Features({ mythic: true }).map(f => Object.assign({ _name: f.name, _shortname: f.name, description: f.desc }, f.cls ? { specsource: clsNames[f.cls] || r20ClassName(f.cls) } : {}))), movement: { speed: { _value: S(R.speed.total) }, special: (R.moves || []).map(x => ({ _name: `${x.mode} ${x.ft} ft.${x.man ? ' (' + x.man + ')' : ''}`, _shortname: `${x.mode} ${x.ft} ft.`, description: '' })) },
    defensive: {}, feats: list('feat', feats), traits: list('trait', C.traits.map(t => ({ _name: t.n, description: r20TraitText(t) }))), spelllike: {},
    skills: { skill: allSkillNames().map(n => { const s = R.skill[n]; return { _name: n, _value: sgnS(s.total), _ranks: S(s.r), _attrbonus: sgnS(R.mod[s.a]), _attrname: s.a.toUpperCase(), _classskill: s.cs ? 'yes' : 'no', _armorcheck: ARMOR_CHECK.has(s.a) && R.acp ? 'yes' : 'no', _trainedonly: '', situationalmodifiers: {} }; }) },
    senses: list('special', sheetSenses().map(n => ({ _shortname: n }))),
    damagereduction: list('special', fx(/^dr$/, (e, v) => `${v}`)), resistances: list('special', fx(/^resist/, (e, v) => `${e.t.split(':')[1] || ''} ${v}`.trim())),
    immunities: list('special', fx(/^immune/, e => e.t.split(':')[1] || '')), weaknesses: {}, languages: {},
    maneuvers: { _total: sgnS(R.cmb.total), _cmd: S(R.cmd.total), _cmdflatfooted: S(R.cmd.total - Math.max(0, R.mod.Dex) - sumParts(R.ac, p => acCol(p) === 'dodge')) },
    favoredclasses: { favoredclass: { _name: r20ClassName(favored()) } },
    money: { _pp: '0', _gp: S(Math.max(0, Math.floor(R.wealth.left))), _sp: '0', _cp: '0' },
    encumbrance: { _encumstr: S(str), _light: S(Math.floor(heavy / 3)), _medium: S(Math.floor(heavy * 2 / 3)), _heavy: S(heavy) },
    factions: {}, npc: {}
  };
  for (const w of weapons) delete w.ranged;
  return { document: { public: { character: ch } } };
}
