/* ---------- eidolon: defenses, senses and special attacks in numbers ----------
   What the subtype and the evolutions give besides ability scores and attacks (75-pet-calc.js): damage reduction, resistances,
   immunities, spell resistance, healing, senses, save DCs, the damage of a trample or a breath, the weapon in its hands and a
   synthesist's own numbers while fused. Texts: Archives of Nethys, Eidolon (Unchained) Subtypes and both Evolutions pages. */
/** By subtype: [from level, up to level (0: for good), what]. what: "res x, y" the resistance evolution, "r10 x, y", "imm x, y", "dr 5/evil", "fh 5", "sr", or a plain text. */
const SUBTYPE_DEFENSE = Object.fromEntries(Object.entries({
  Aberrant: '1-7 +4 on saves against mind-affecting effects; 8 imm mind-affecting effects; 12 dr 5/slashing; 16 telepathy 100 ft.',
  Aeon: '1-15 +4 on saves against poison; 4 moderate fortification (50%); 4 can\'t be tripped; 16 imm critical hits, poison, sneak attacks',
  Agathion: '1-15 res electricity; 1 +4 on saves against poison and petrification; 4 r10 cold, sonic; 12-19 dr 5/evil; 12 imm petrification; 16 imm electricity; 20 dr 10/evil',
  Angel: '1-15 res acid, cold; 1 +4 on saves against poison; 4 r10 electricity, fire; 12 dr 5/evil; 12 imm petrification; 16 imm acid, cold',
  Archon: '1-15 res electricity; 1 +4 on saves against poison; 12 dr 5/evil; 12 imm petrification; 16 imm electricity',
  Astral: '1-15 +4 on saves against curses, diseases and poisons; 1 imm aging; 16 imm curses, disease, poison',
  Azata: '1-15 res electricity; 4 r10 cold, fire; 12 dr 5/evil; 12 imm petrification; 16 imm electricity',
  Daemon: '1-15 res acid; 1-11 +4 on saves against death effects, disease and poison; 4 r10 cold, electricity, fire; 12 dr 5/good; 12 imm death effects, disease, poison; 16 imm acid; 16 telepathy',
  Deepwater: '1-15 res cold; 12 dr 5/magic; 16 imm cold; 20 fh 5; 20 constant freedom of movement',
  Demon: '1-15 res electricity; 1 res fire; 1-7 +4 on saves against poison; 4 r10 acid, cold; 8 imm poison; 12 dr 5/good; 16 imm electricity; 16 telepathy; 20 constant true seeing',
  Devil: '1-15 res fire; 1-7 +4 on saves against poison; 4 r10 acid, cold; 8 imm poison; 12 dr 5/good; 12 see in darkness; 16 imm fire; 16 telepathy; 20 regeneration 5 (good weapons, good spells)',
  Div: '1-15 res fire; 1-7 +4 on saves against poison; 4 r10 acid, electricity; 8 imm poison; 12 dr 5/good; 12 see in darkness; 16 imm fire; 16 telepathy',
  Elemental: '1 imm paralysis, sleep; 12 imm bleed, poison, stun; 12 can\'t be flanked; 16 imm critical hits, precision damage',
  Fey: '12-19 dr 5/cold iron; 20 dr 10/cold iron',
  Genie: '',
  Inevitable: '1-7 +4 on saves against death effects, disease and poison; 1-15 +4 on saves against necromancy; 1-19 +4 on saves against paralysis and stun; 1-11 +4 on saves against sleep; 4 +4 on saves against mind-affecting effects; 4 imm nonlethal damage, fatigue, exhaustion; 8 imm death effects, disease, poison; 12 dr 5/chaotic; 12 imm sleep; 16 imm ability damage, ability drain, energy drain, necromancy effects; 20 imm paralysis, stun, effects that ask for a Fortitude save',
  Kami: '1 res fire; 4 r10 acid, cold; 16 imm bleed, mind-affecting effects, petrification, polymorph',
  Kyton: '1-15 res cold; 12 dr 5/good; 16 imm cold; 20 regeneration 5 (good weapons, good spells)',
  Plant: '1-19 res electricity, sonic; 12 imm paralysis, poison, sleep, stun; 20 imm electricity, sonic; 20 +8 resistance on saves against mind-affecting effects',
  Protean: '1-15 res acid; 4 r10 electricity, sonic; 12 dr 5/lawful; 16 imm acid; 16 amorphous anatomy; 20 constant freedom of movement',
  Psychopomp: '1 imm death effects, disease, poison; 4-19 r10 cold, electricity; 12-19 dr 5/adamantine; 20 dr 10/adamantine; 20 imm cold, electricity',
  Radiant: '1 imm death effects, energy drain',
  Shadow: '1 res cold, electricity; 8-15 dr 5/magic; 12 see in darkness; 16 dr 10/magic',
  Storykin: '1-15 res sonic; 4 r10 cold, electricity; 12 imm bleed, poison, stun; 12 dr 5/adamantine; 16 imm sonic, mind-affecting effects; 20 imm energy drain',
  Twinned: '12 dr 5/magic; 20 fh 5',
  Void: '1 imm death effects, disease, energy drain, poison; 1 negative energy heals it; 4-15 res cold; 16 imm cold; 16-19 dr 5/adamantine; 20 dr 10/adamantine',
}).map(([k, s]) => [k, s.split('; ').filter(Boolean).map(x => { const [, a, b, t] = /^(\d+)(?:-(\d+))? (.+)$/.exec(x); return [+a, +b || 0, t]; })]));
const ELEMENT_IMMUNE = { Air: 'electricity', Earth: 'acid', Fire: 'fire', Water: 'cold' };
/** What a subtype protects from at a level: [['dr', 5, 'evil'], ['resist', 'cold', 10], ['immune', 'poison'], ['heal', 5], ['text', '...']]. */
function petSubtypeDefense(sub, n, element) {
  if (!sub) return []; const list = (SUBTYPE_DEFENSE[sub.n] || []).filter(([a, b]) => a <= n && (!b || n <= b)).map(r => r[2]);
  if (sub.n === 'Elemental' && ELEMENT_IMMUNE[element]) { list.push('imm ' + ELEMENT_IMMUNE[element]); if (element === 'Earth' && n >= 20) list.push('dr 5/—'); }
  return list.flatMap(t => { let m;
    if ((m = /^dr (\d+)\/(.+)$/.exec(t))) return [['dr', +m[1], m[2]]]; if ((m = /^fh (\d+)$/.exec(t))) return [['heal', +m[1]]];
    if ((m = /^(res|r10|imm) (.+)$/.exec(t))) return m[2].split(', ').map(x => m[1] === 'imm' ? ['immune', x] : ['resist', x, m[1] === 'r10' ? 10 : resistEvolution(n)]);
    return [['text', t]]; });
}
/** The resistance evolution: 5, 10 from 5th and 15 from 10th level. */
const resistEvolution = n => 5 + 5 * Math.min(2, Math.floor(n / 5));

/** Defenses, senses, powers: three lists of short texts for the card, the sheet and the exports. c: the eidolon as calculated so far. */
function eidolonPowers(c, cls, n, form) {
  const evos = c.evos, of = k => evos.filter(e => e.k === k), has = k => of(k).length > 0, archs = petArchs(cls), dc = a => 10 + Math.floor(c.hd / 2) + c.M[a], uc = petLike(cls) === 'Summoner (Unchained)';
  const resist = {}, immune = new Set(), dr = [], extra = []; let heal = 0;
  const swapDr = archs.find(a => a.dr), lists = [petSubtypeDefense(c.sub, n, petSet(cls).element), ...archs.map(a => a.defense ? a.defense(n) : [])];
  for (const d of lists.flat()) { if (d[0] === 'dr') dr.push([d[1], swapDr ? swapDr.dr : d[2]]); else if (d[0] === 'resist') resist[d[1]] = Math.max(resist[d[1]] || 0, d[2]); else if (d[0] === 'immune') immune.add(d[1]); else if (d[0] === 'heal') heal = Math.max(heal, d[1]); else extra.push(d[1]); }
  const twice = new Set(); for (const e of of('resistance')) if (e.c) { if (twice.has(e.c) || (e.orImmune && resist[e.c])) immune.add(e.c); twice.add(e.c); resist[e.c] = Math.max(resist[e.c] || 0, resistEvolution(n)); }
  for (const e of of('immunity')) if (e.c) immune.add(e.c);
  for (const e of of('damage reduction')) if (uc) { if (dr.length) dr[0] = [dr[0][0] + 5, dr[0][1]]; } else { const m = /DR (\d+)\/(\w+)/.exec(e.c); if (m) dr.push([+m[1], m[2]]); }
  if (has('fast healing')) heal = Math.max(heal, Math.min(5, 1 + Math.floor((of('fast healing')[0].more || 0) / 2)));
  const sr = has('spell resistance') ? 11 + n : 0;
  if (has('amorphous')) ['critical hits', 'sneak attacks'].forEach(x => immune.add(x)); if (has('no breath')) extra.push('needs no breath');
  if (has('undead appearance')) { const more = of('undead appearance')[0].more || 0, what = 'disease, exhaustion, fatigue, paralysis, poison, sleep and stunning'; extra.push(more >= 4 && n >= 12 ? `immune to ${what}` : `+${more >= 2 && n >= 7 ? 4 : 2} on saves against ${what}`, 'negative energy heals it, positive energy harms it'); }
  if (has('shadow blend')) extra.push(has('shadow form') ? 'total concealment (50%) outside bright light' : 'concealment (20%) outside bright light'); if (has('shadow form')) extra.push('concealment (20%); its attacks deal half damage to corporeal creatures');
  if (has('slippery')) extra.push('+4 CMD against grapples and on Escape Artist'); if (has('channel resistance')) extra.push(`+${(of('channel resistance')[0].more || 0) >= 2 ? 4 : 2} on saves against channeled energy`);
  for (const e of immune) delete resist[e];
  const best = [...dr].sort((a, b) => b[0] - a[0]).filter(([, w], i, all) => all.findIndex(x => x[1] === w) === i);
  const defense = [...best.map(([v, w]) => `DR ${v}/${w}`), ...(sr ? [`SR ${sr}`] : []), ...(Object.keys(resist).length ? ['resist ' + Object.entries(resist).map(([k, v]) => `${k} ${v}`).join(', ')] : []), ...(immune.size ? ['immune to ' + [...immune].join(', ')] : []), ...(heal ? [`fast healing ${heal}`] : []), ...extra];
  // senses
  const senses = [archs.some(a => a.noDark) ? '' : 'darkvision ' + ({ Deepwater: n >= 4 ? 120 : 60, Shadow: n >= 20 ? 120 : n >= 8 ? 90 : 60 }[(c.sub || {}).n] || 60) + ' ft.', has('low-light vision') || archs.some(a => a.noDark) || (c.sub || {}).n === 'Plant' ? 'low-light vision' : '', has('see in darkness') ? 'sees in any darkness' : '',
    has('scent') ? 'scent' : '', has('tremorsense') ? 'tremorsense 30 ft.' : '', has('blindsight') ? 'blindsight 30 ft.' : has('blindsense') ? 'blindsense 30 ft.' : '', has('lifesense') || ((c.sub || {}).n === 'Void' && n >= 12) ? 'lifesense 60 ft.' : ''].filter(Boolean);
  // powers
  const S = c.M.Str, half = Math.max(0, Math.floor(S * 1.5)), at = k => c.attacks.find(a => a.kind === attackKind(k)), dmgOf = k => (at(k) || {}).dmg || '', dieOf = k => (dmgOf(k).split(' ')[0]) || '', cmb = x => sgn(c.cmb + x), P = [], add = (k, f) => { for (const e of of(k)) P.push(f(e, e.more || 0)); };
  if (has('pounce')) P.push('pounce (full attack after a charge)');
  for (const e of of('grab')) if (e.c) P.push(`grab (${e.c}): grapple ${cmb(4 + (/pincer/.test(e.c) ? 2 : 0) + (has('sticky') ? 4 : 0))}`);
  if (has('constrict')) { const g = of('grab').find(e => at(e.c)); if (g) P.push(`constrict ${dmgOf(g.c)}`); }
  if (has('rend') && at('claws')) P.push(`rend (2 claws hit) ${dieOf('claws')} ${sgn(half)}`);
  if (has('trip')) P.push(`trip on a bite: ${cmb(0)}`); for (const k of ['pull', 'push']) for (const e of of(k)) if (e.c) P.push(`${k} (${e.c}) 5 ft.: ${cmb(0)}`);
  add('poison', (e, more) => `poison (${e.c || 'choose the attack'}): Fort DC ${dc('Con')}, 1d4 ${more >= 2 ? 'Con' : 'Str'} damage a round for 4 rounds, 1 save ends, once a round`);
  add('disease', e => `disease (${e.c || 'choose'}): Fort DC ${dc('Con')}`);
  add('trample', () => `trample ${{ Large: '1d8', Huge: '2d6', Small: '1d4' }[c.size] || '1d6'} ${sgn(half)}, Ref DC ${dc('Str')} half`);
  add('breath weapon', (e, more) => `breath ${1 + Math.min(2, more)}/day: ${c.hd}d6 ${e.c || 'energy'}, 30-ft. cone or 60-ft. line, Ref DC ${dc('Con')} half`);
  add('frightful presence', () => `frightful presence 30 ft.: Will DC ${dc('Cha')} or shaken 3d6 rounds (frightened with 4 or more Hit Dice fewer than ${c.hd})`);
  add('sickening', () => `sickening 20 ft.: Fort DC ${dc('Con')}`); add('alien consciousness', () => `alien consciousness: 1d4 Wis damage, Will DC ${dc('Cha')} half`); add('blood frenzy', () => 'blood frenzy after damage: +2 on attacks and weapon damage for 5 rounds');
  add('web', () => `web 8/day: ranged touch, 50 ft., entangles; DC ${dc('Con')} to escape, ${c.hd} hit points`);
  if (has('swallow whole') && at('bite')) P.push(`swallow whole: ${dmgOf('bite')} plus 1d6 a round, ${Math.floor(c.hp.total / 10)} damage cuts free`);
  add('alignment smite', (e, more) => `smite ${e.c || 'one alignment'} ${n >= 10 && more >= 1 ? 2 : 1}/day: +1d6`); add('incorporeal form', () => `incorporeal 1/day, ${n} rounds`); add('sacrifice', () => `sacrifice up to ${2 * c.hd} hit points to heal half as many by touch`);
  add('dimension door', () => `dimension door 1/day (CL ${c.hd})`); if (has('mount')) P.push('combat-trained mount'); if (has('gills')) P.push('breathes water');
  if (has('magic attacks')) P.push(n >= 10 ? 'its attacks count as magic and as its alignment' : 'its attacks count as magic');
  const spells = k => of(k).map(e => `${e.c || 'choose a spell'}${(e.more || 0) >= 2 ? ' 3/day' : ''}`).join(', ');
  if (has('basic magic')) P.push(`1/day (CL ${c.hd}, DC ${10 + c.M.Cha}): ${spells('basic magic')}`); for (const k of ['minor magic', 'major magic', 'ultimate magic']) if (has(k)) P.push(`1/day (CL ${Math.max(1, c.hd - 2)}, DC ${dc('Cha')}): ${spells(k)}`);
  const psy = [['superior psychic magic', 7, 3], ['advanced psychic magic', 5, 2], ['intermediate psychic magic', 2, 1]], top = psy.find(([k]) => has(k));
  if (has('basic psychic magic')) P.push(`psychic magic (CL ${Math.max(1, c.hd - 2)}, DC ${dc('Cha')}${top ? `, ${top[1]} points a day` : ''}): at will ${spells('basic psychic magic')}${psy.filter(([k]) => has(k)).reverse().map(([k, , pts]) => `; ${pts} pt: ${spells(k)}`).join('')}`);
  for (const a of archs) P.push(...(a.powers ? a.powers(n, c) : []));
  return { defense, senses, powers: P };
}

/* ----- a weapon in its hands ----- */
/** The weapon chosen for an eidolon with arms: pet.<class>.weapon = { n, plus, two }. null without one. */
function eidolonWeapon(cls, size, form, evos) {
  const w = petSet(cls).weapon || {}, rec = w.n && EQUIP.get(lc(w.n)); if (!rec || !rec.dmg || !evoLimbs(evos, 'arms')) return null;
  const ranged = rec.cat === 'Ranged', hands = rec.cat === 'Two-Handed' || (ranged && !/crossbow|sling|dart/i.test(rec.n)) || (rec.cat === 'One-Handed' && w.two) ? 2 : 1, small = (/(\d+d\d+) \(small\)/.exec(rec.dmg) || [])[1], medium = (/(\d+d\d+) \(medium\)/.exec(rec.dmg) || [])[1] || '1d4';
  const dice = size === 'Small' ? small || medium : size === 'Large' ? DIE_UP[medium] || medium : size === 'Huge' ? DIE_UP[DIE_UP[medium]] || DIE_UP[medium] || medium : medium;
  const train = evos.filter(e => e.k === 'weapon training'), prof = lc(rec.prof || ''), knows = train.some(e => /martial/.test(e.c)) ? /simple|martial/ : train.length ? /simple/ : null;
  const trained = !!(knows && knows.test(prof)) || !!w.known || petArchs(cls).some(a => a.weapons) || (rec.n === 'Spiked chain' && (petSubtype(cls) || {}).n === 'Kyton');
  return { rec, n: `${+w.plus ? `+${+w.plus} ` : ''}${lc(rec.n)}`, plus: +w.plus || 0, hands, ranged, dice, trained, crit: rec.crit || '' };
}
/** Its line among the attacks: one roll for every 5 points of base attack bonus after the first. A composite bow counts as made for its Strength. */
function petWeaponAttack(W, { bab, M, size, E, feats, focusAll }) {
  const groups = lc((/Weapon Groups? ([^\n]+)/.exec(W.rec.text || '') || ['', ''])[1]), mine = f => feats.some(x => lc(x).startsWith(f) && featParam(x) && (lc(featParam(x)) === lc(W.rec.n) || groups.includes(lc(featParam(x)))));
  const magic = E.filter(e => !/amulet of mighty fists/i.test(e.src)), hit = stat([], t => t === 'attack', magic).total, dmg = stat([], t => t === 'damage', magic).total;
  const abil = W.ranged || (W.rec.cat === 'Light' && M.Dex > M.Str && (feats.some(f => lc(f) === 'weapon finesse') || eitrOn())) ? M.Dex : M.Str, str = W.ranged ? (/^(composite|sling)/i.test(W.rec.n) ? M.Str : Math.min(0, M.Str)) : M.Str > 0 ? Math.floor(M.Str * (W.hands === 2 && W.rec.cat !== 'Light' ? 1.5 : 1)) : M.Str;
  const atk = bab + abil + size + hit + W.plus + (focusAll || mine('weapon focus') ? 1 : 0) - (W.trained ? 0 : 4), total = str + dmg + W.plus + (mine('weapon specialization') ? 2 : 0), its = [atk]; for (let b = bab - 5; b > 0; b -= 5) its.push(atk - (bab - b));
  return { n: W.n, kind: 'weapon', weapon: true, ranged: W.ranged, secondary: false, atk, its, crit: W.crit, dmg: `${W.dice}${total ? ' ' + sgn(total) : ''}`, note: [W.crit && W.crit !== 'x2' ? W.crit.replace(/x/, '×').replace('-', '–') : '', W.rec.rng && W.ranged ? W.rec.rng : '', /reach/.test(W.rec.spec || '') ? 'reach' : ''].filter(Boolean).join(', ') };
}
/** Hands on the weapon take natural attacks away, unless other arms are free: { claws: 1 } attacks fewer. */
function eidolonHands(weapon, kinds, evos) {
  if (!weapon) return; const armed = k => (kinds.get(k) || { count: 0 }).count, free = 2 * evoLimbs(evos, 'arms') - armed('claws') - armed('pincers') - 2 * armed('slam'); let need = weapon.hands - Math.max(0, free);
  for (const k of ['claws', 'pincers']) { const a = kinds.get(k); if (a && need > 0) { const less = Math.min(need, a.count); a.count -= less; need -= less; if (!a.count) kinds.delete(k); } }
  if (need > 0 && kinds.has('slam')) { const a = kinds.get('slam'); a.count -= 1; if (!a.count) kinds.delete('slam'); }
}

/* ----- the synthesist, fused ----- */
/** What a synthesist's worn items give while fused: everything but armor (Ultimate Magic: "all of their own abilities and gear, except for armor"). */
const fusedGearFx = () => C.gear.filter(g => !g.off && !g.forComp).flatMap(g => parseEffects(g.effects, 'Gear: ' + g.item)).filter(e => e.type !== 'armor' && !/^(maxdex|asf|acp)$/.test(e.t));
/** Your own numbers inside the eidolon: its Strength, Dexterity, Constitution, base attack and armor; your saves, feats and items. */
function fusedNumbers(R, c) {
  if (!R.ac || !R.save) return null; const own = R.mod || {}, meld = c.n >= 12 && hasArch('Synthesist') ? 4 : c.n >= 4 ? 2 : 0;
  const mine = R.ac.parts.filter(p => p.on !== false && /^(dodge|insight|luck|sacred|profane|untyped)$/.test(p.type || '') && !/^Gear/.test(p.src)).reduce((s, p) => s + p.v, 0);
  const save = Object.fromEntries([['fort', 'Con'], ['ref', 'Dex']].map(([k, a]) => [k, R.save[k].total - (own[a] || 0) + c.M[a] + meld])); save.will = R.save.will.total + meld;
  const shield = Math.max(meld, ...R.ac.parts.filter(p => p.on !== false && p.type === 'shield').map(p => p.v));
  return { ac: c.ac.total + mine + shield, touch: c.ac.touch + mine, save, temp: c.hp.total, hp: R.hp ? R.hp.main : 0, meld };
}
const fusedText = f => `AC ${f.ac} (touch ${f.touch}), ${f.temp} temporary hit points before your own ${f.hp}, Fort ${sgn(f.save.fort)}, Ref ${sgn(f.save.ref)}, Will ${sgn(f.save.will)}${f.meld ? ` (shielded meld +${f.meld} counted)` : ''}. The attacks above are yours.`;

/* ----- what the card asks for ----- */
/** The weapon boxes on the eidolon's card; '' without arms. */
function eidolonWeaponRow(cls, c) {
  if (!evoLimbs(c.evos, 'arms') || petArchs(cls).some(a => a.bare)) return ''; const S = `pet.${cls}.weapon`, w = c.weapon;
  return `<div class="row small"><label>Weapon in its hands ${inp(S + '.n', 'text', 'list="weaponList" style="width:170px" placeholder="none"')}</label>${weaponDatalist()}${w ? `<label>Enhancement ${inp(S + '.plus', 'number', 'min="0" max="5" style="width:55px" placeholder="0"')}</label>${w.rec.cat === 'One-Handed' ? `<label>${inp(S + '.two', 'checkbox')} in two hands</label>` : ''}${w.trained && !(petSet(cls).weapon || {}).known ? '' : `<label title="From a feat, for example Martial Weapon Proficiency">${inp(S + '.known', 'checkbox')} proficient by a feat</label>`}${w.trained ? '' : '<span class="warn">Not proficient: −4. Weapon Training (2 points) makes it so.</span>'}` : ''}</div>`;
}
