/* ---------- character sheet (Vessa layout) ----------
   The sheet is laid out like the Vessa Thrennic level-12 sheet: four letter-size pages (1 abilities, defense,
   saves, combat, attacks, abilities to use, proficiencies, class features; 2 skills, race, feats, traits, gear; 3 spells and companions;
   4 summary and tactics, rulings, round tracker, plus the leveling chart; 5 portrait and backstory, only when the
   Story tab has either). It opens and closes with the Sheet
   toggle in the top-right corner (or the S key), sits beside the tabs on a wide screen, and is rebuilt from R after
   every render while open, so it always shows the current choices. Closed, it holds no HTML at all.
   Every number has a breakdown (data-bd, see 76-breakdowns.js): hover or Tab to it for the tip, click to pin it.
   Blue names open their rules text. A number that changed since the last render flashes with the change. */
const SHEET = { open: false, prev: null, c: null, html: null, quiet: false };
const ALIGNMENTS = ['', 'LG', 'NG', 'CG', 'LN', 'N', 'CN', 'LE', 'NE', 'CE'];
const CR_XP = [0, 400, 600, 800, 1200, 1600, 2400, 3200, 4800, 6400, 9600, 12800, 19200, 25600, 38400, 51200, 76800, 102400, 153600, 204800, 307200];

// building blocks
const sn = (k, txt, bd, cls = '') => `<b class="sn ${cls}" data-lk="${esc(k)}"${bd ? ` data-bd="${esc(bd)}" tabindex="0"` : ''}>${txt}</b>`;
const sbox = (label, inner, cls = '') => `<div class="sf ${cls}"><div class="sv">${inner}</div><div class="sl">${label}</div></div>`;
const shead = t => `<div class="sh">${esc(t)}</div>`;
const tipAttr = t => t ? ` data-tip="${esc(t)}" tabindex="0"` : '';
const sLink = (kind, n, txt) => `<a class="sk" data-${kind}="${esc(n)}">${esc(txt || n)}</a>`;
/** Help for using the builder ("... on the Gear tab"). Over a Roll20 sheet it is left out: there this is simply the character sheet. */
const sheetHelp = (html, inRoll20 = '') => EMBEDDED ? inRoll20 : html;
const pageFoot = (n, of) => `<div class="pf">${esc(C.name)}${sheetHelp(' · MathFinder 1e character sheet')} · page ${n} of ${of}${sheetHelp(' · hover values for breakdowns, click blue names for rules')}</div>`;

function sheetPages(R) {
  const pages = [sheetPage1(R), sheetPage2(R), sheetPage3(R), sheetPage4(R)]; if (storyHas()) pages.push(sheetPage5());
  return pages.map((p, i) => p + pageFoot(i + 1, pages.length));
}
const sheetHtml = R => sheetPages(R).map(p => `<section class="pg">${p}</section>`).join('');

/* ----- page 1: identity, abilities, defense, saves, combat, attacks, special abilities ----- */
function sheetPage1(R) {
  const L = C.level, O = openItems(R).filter(o => !o.done).length;
  const race = C.race.mode === 'custom' ? `${C.race.name} (${rpTotal().tot} RP)` : C.race.std + (pointsOn() ? ` (${rpTotal().tot} RP)` : '');
  const size = R.sizeName || sizeNameNow(), fp = focusPath();
  let h = `<div class="st">${C.art ? `<a class="stok" data-tab="story" title="Picture and token: Story tab">${tokenTag(64)}</a>` : ''}<input class="sname" data-p="name" value="${esc(C.name)}" aria-label="Character name"${C.name.length > 24 ? ` style="font-size:${Math.max(1.3, 2.6 * 24 / C.name.length).toFixed(2)}em"` : ''}><span class="stag">MathFinder RPG Character Sheet${gestaltOn() ? ' <span class="pill p-house">GESTALT</span>' : ''}</span></div>
  <div class="ssub">${[sheetHelp(`${O ? `${O} open item${O > 1 ? 's' : ''} on the Rulings tab` : 'All rulings recorded'} · ${C.rulings.length} ruling${C.rulings.length === 1 ? '' : 's'}`), fp && sheetHelp('build path: ' + esc(fp.bp.n)), C.gambit && 'Gambit house rules', C.eitr && 'Elephant in the Room', esc(optionalNames().join(', '))].filter(Boolean).join(' · ')}</div>
  <div class="srow ids">
   ${sbox('Class &amp; level', `<span class="sk"${tipAttr(heldClasses().map(([c, n]) => `${c} ${n}`).join(', ') + (C.favored && C.favored !== C.cls ? '; favored class ' + C.favored : ''))}>${esc(classSummary())}</span>`, 'w3')}
   ${sbox('Archetypes', C.archetypes.length ? C.archetypes.map(a => sLink('arch', a)).join(', ') : '<span class="mut">none</span>', 'w3')}
   ${sbox('Race', customRace() || pointsOn() ? `<span class="sk" data-bd="rp" tabindex="0">${esc(race)}</span>` : sLink('rule', C.race.std, race), 'w2')}
   ${sbox('Align', `<select data-p="alignment" aria-label="Alignment">${ALIGNMENTS.map(a => `<option ${a === C.alignment ? 'selected' : ''}>${a}</option>`).join('')}${ALIGNMENTS.includes(C.alignment) ? '' : `<option selected>${esc(C.alignment)}</option>`}</select>`)}
   ${sbox('Size', `<span${tipAttr(`${size}: ${sgn((SIZES[size] || R.size)[0])} AC and attack, ${sgn((SIZES[size] || R.size)[1])} CMB and CMD.`)}>${esc(size)}</span>`, 'w1')}
   ${sbox('CR', `<span${tipAttr(`A character with class levels and PC gear counts as CR = level (${L}). Used when this character is run as an NPC.`)}>${L}</span>`)}
   ${sbox('XP', `<span${tipAttr(`XP award for CR ${L} (Core Rulebook table 12-2).`)}>${CR_XP[L].toLocaleString()}</span>`, 'w1')}
   ${sbox('Player', `<input data-p="player" value="${esc(C.player)}" aria-label="Player">`, 'w1')}
  </div>${['gender', 'age', 'height', 'weight'].some(k => looks()[k]) ? `<div class="srow ids">${['gender', 'age', 'height', 'weight'].map(k => sbox(cap(k), esc(looks()[k] || '–'), 'w1')).join('')}</div>` : ''}
  <div class="srow">${sbox('Personality / notes', `<input data-p="notes" value="${esc(C.notes)}" placeholder="One line: how this character talks and acts" aria-label="Personality">`, 'wide')}</div>`;
  h += shead('Buffs and conditions') + buffCard('sheet'); // 94-buffs.js
  // abilities | defense
  h += `<div class="sgrid g1"><div class="sixab">${shead('Ability scores')}<div class="abh"><span></span><span>Score</span><span>Modifier</span></div>
   ${ABIL.map(a => `<div class="ab"><span class="abl">${a.toUpperCase()}</span>${sn('abil.' + a, abilText(R.abil[a]), 'abil.' + a, 'bx u')}${sn('mod.' + a, sgn(R.mod[a]), 'mod.' + a, 'bx')}</div>`).join('')}</div>
   <div>${shead('Defense')}${sheetDefense(R)}</div></div>`;
  // saves | initiative, speed, combat
  h += `<div class="sgrid g2"><div>${shead('Saving throws')}${sheetSaves(R)}</div><div>${shead('Initiative / speed / combat')}${sheetCombat(R)}</div></div>`;
  h += shead('Attacks') + sheetAttacks(R);
  h += sheetAbilities(R); // uses per day, gear, at will, hero points (82-abilities-view.js)
  h += shead('Proficiencies') + sheetProficiencies(); // 77-proficiency-view.js
  h += sheetSoul(R); // the soul kind (74-soul-view.js)
  h += sheetRituals(); // ritual paths and soul jars (74-soul-rituals-view.js)
  h += shead('Class features & always on') + sheetSpecial(R);
  return h;
}
function sheetDefense(R) {
  const how = R.hp.how, house = how === 'both', hpMain = R.hp.main, hpAlt = how === 'raw' ? R.hp.house : R.hp.raw;
  const ac = ty => sumParts(R.ac, p => acCol(p) === ty);
  const cols = [['base', 'Base'], ['armor', 'Armor'], ['dex', 'Dex'], ['natural', 'Natural'], ['deflection', 'Deflect'], ['dodge', 'Dodge'], ['shield', 'Shield'], ['size', 'Size'], ['other', 'Other']]
    .filter(([k]) => !['size', 'other'].includes(k) || ac(k));
  const defs = sheetDefenses(R);
  return `<div class="srow hp">${sbox('Hit points', sn('hp', hpMain + (house && R.hp.house !== R.hp.raw ? '*' : ''), 'hp', 'big'), 'w2')}${sbox(how === 'raw' ? 'House-rule HP' : 'RAW-avg HP', sn('hpalt', hpAlt, 'hpalt', 'mid'), 'w2')}
    ${sbox('HP note', `<span class="note">${EMBEDDED ? house ? 'Average, rounded up.' : how === 'raw' ? 'Average.' : how === 'max' ? 'Maximum.' : 'Rolled.' : house ? '* uses the average rounded up after 1st level (house rule); the RAW average (rounded down) is shown for reference.' : how === 'raw' ? 'RAW average hit points; the house-rule value (rounded up) is shown for reference.' : how === 'max' ? 'Maximum hit points at every level; the RAW average is shown for reference.' : `Rolled hit points${R.hp.open ? ` (${R.hp.open} level${R.hp.open > 1 ? 's' : ''} not rolled yet: average)` : ''}; the RAW average is shown for reference.`} ${esc(R.hp.conNote)}</span>`, 'w5 left')}</div>
   <div class="srow ac">${sbox('AC', sn('ac', R.ac.total, 'ac', 'big u'), 'w2')}${sbox('Touch', sn('touch', R.touch.total, 'touch', 'big u'), 'w2')}${sbox('Flat-footed', sn('ff', R.ff.total, 'ff', 'big u'), 'w2')}${sbox('Max Dex', sn('maxdex', R.maxdex == null ? '—' : '+' + R.maxdex, 'armor', 'big u'), 'w2')}
    ${sbox('Armor', `<span class="note">${R.armor ? esc(R.armor) + ' armor · ' : 'No armor · '}check penalty ${sn('acp', R.acp, 'armor')} · spell failure ${sn('asf', R.asf + '%', 'armor')}</span>`, 'w3 left')}</div>
   <div class="srow acp">${cols.map(([k, t]) => sbox(t, sn('ac.' + k, k === 'base' ? 10 : sgn(ac(k)), 'actype.' + k, k === 'base' || k === 'dex' ? '' : 'u'))).join('')}</div>
   <div class="srow">${sbox('Miss chances / DR / resist / immune / SR', defs || sheetHelp('<span class="mut">None yet. Gear and buffs with effects such as <code>dr =5</code>, <code>sr =20</code> or <code>resist:fire =10</code> show here.</span>', '<span class="mut">None</span>'), 'wide left')}</div>`;
}
// DR, SR, resistances and immunities from effects (targets dr, sr, resist:<energy>, immune:<thing>, miss)
function sheetDefenses(R) {
  return defenseList(R.E).map(d => `<span class="sk"${tipAttr('From ' + d.src)}>${esc(d.txt)}</span>`).join(' &nbsp; '); // 34-granted-powers.js
}
function sheetSaves(R) {
  const col = (s, c) => sumParts(R.save[s], p => SAVE_COL[c](s, p));
  const row = (s, name) => `<div class="sv5"><span class="abl">${name}</span>${sn('sv.' + s, sgn(R.save[s].total), 'save.' + s, 'bx')}${sn('svb.' + s, col(s, 'base'), 'savepart.' + s + '.base', 'bx u')}${sn('sva.' + s, sgn(col(s, 'abil')) + ' ' + SAVE_ABIL[s], 'savepart.' + s + '.abil', 'bx')}${sn('svr.' + s, sgn(col(s, 'res')), 'savepart.' + s + '.res', 'bx u')}${sn('svm.' + s, sgn(col(s, 'misc')), 'savepart.' + s + '.misc', 'bx u')}</div>`;
  const conds = condEffects(R.E); // bonuses against poison, in forests... (20-effects.js)
  return `<div class="sv5 hd"><span></span><span>Total</span><span>Base</span><span>Ability</span><span>Resist</span><span>Misc</span></div>${row('fort', 'FORTITUDE')}${row('ref', 'REFLEX')}${row('will', 'WILL')}${conds.length ? `<div class="snote"><b>Only sometimes:</b> ${conds.map(c => `<span class="sk"${tipAttr('From ' + c.src)}>${esc(c.txt)}</span>`).join('; ')}</div>` : ''}`;
}
function sheetCombat(R) {
  const its = []; for (let b = R.bab; its.length === 0 || b > 0; b -= 5) its.push('+' + b);
  const moves = (R.moves || []).map(x => `<span class="sk"${tipAttr(x.src.join('\n'))}>${esc(x.mode)} ${x.ft} ft${x.man ? ' (' + x.man + ')' : ''}</span>`);
  const size = R.sizeName || sizeNameNow(), reach = R.reach;
  const senses = sheetSenses();
  const K = R.casterCalc[0];
  return `<div class="srow cb">${sbox('Initiative', sn('init', sgn(R.init.total), 'init', 'big u'))}${sbox('BAB', sn('bab', its.join('/'), 'bab', 'mid u'))}${sbox('CMB', sn('cmb', sgn(R.cmb.total), 'cmb', 'mid'))}${sbox('CMD', sn('cmd', R.cmd.total, 'cmd', 'mid'))}</div>
   <div class="srow">${sbox('Speed', `${sn('speed', R.speed.total + ' ft', 'speed', 'u')}${moves.length ? ' &nbsp; ' + moves.join(' &nbsp; ') : ''}`, 'wide left')}</div>
   <div class="sline"><span${tipAttr(reachTip(size, reach))}>${reachText(R.space, reach)}</span>${senses.length ? ' | ' + senses.map(esc).join(', ') : ''}${K ? ` | Concentration ${sn('conc', sgn(K.conc.total), 'conc.0')}` : ''}${R.sneak.total ? ` | Sneak attack ${sn('sneak', '+' + R.sneak.total + 'd6', 'sneak')}` : ''}</div>`;
}
function sheetSenses(E = (R || {}).E) { return sensesWith(raceSenses(), E || []); } // 34-granted-powers.js
function sheetAttacks(R) {
  const rows = R.attacks.map((x, i) => `<div class="atk"><div class="sf"><div class="sv left"><b>${esc(x.label || 'attack')}</b></div><div class="sl">Weapon / attack</div></div>
    ${sbox('Attack bonus', sn('atk' + i, x.its[0] === 'auto' ? 'auto-hit' : x.its.map(sgn).join('/'), 'atk.' + i))}
    ${sbox('Note', `<span class="note">${esc([x.crit, x.a.note, x.prof === false ? 'not proficient' : '', ...optionLines(x)].filter(Boolean).join(' · ')) || '&nbsp;'}</span>`)}
    ${sbox('Damage', sn('dmg' + i, esc(x.dmg), 'dmg.' + i))}</div>`).join('');
  return rows || sheetHelp('<p class="snote">No attacks yet. Add weapons on the Gear &amp; wealth tab.</p>', '<p class="snote">None</p>');
}
/* Class features to date, one line per feature: the latest entry of a feature that grows (sneak attack +3d6), and one
   line for a numbered one (2nd favored enemy). A class module can say what was picked for a feature with
   featureNote(name, n) -> "Undead +4, Dragon +2". The archetypes' own features come after them (36-archetype-features.js);
   one that changes a class feature (Wild Shape) shares its line, with the class table's number and the archetype's text. */
function sheetFeatures() {
  const byKey = new Map();
  for (const ft of featuresUpTo()) for (const raw of ft.text.split(/,\s*(?![^(]*\))/)) { // commas inside brackets don't split
    const x = ownSneak(ft.cls, ft.n, raw.trim().replace(/^\d+(st|nd|rd|th) (?=favored )/i, '')); if (!x || x === '—' || (takenAt(ft.cls, x, ft.n) && !replacedBy(x, ft.cls))) continue; // a pick an archetype takes away
    const key = ft.cls + '|' + lc(x).replace(/\s*[+(]?\d.*$/, '').replace(/\s+\d+\/day$/, '');
    byKey.set(key, { n: x, cls: ft.cls, n0: (byKey.get(key) || {}).n0 || ft.n, l: (byKey.get(key) || {}).l || ft.l, last: ft.n, rep: replacedBy(x, ft.cls) });
  }
  const own = archFeatures(), same = f => own.findIndex(o => o.cls === f.cls && featKey(o.n) === featKey(f.n)), list = [];
  for (const f of byKey.values()) {
    const i = same(f); if (i < 0) { list.push(f); continue; }
    if (!f.rep) { const [o] = own.splice(i, 1); list.push(Object.assign(f, { arch: o.arch, archName: o.n })); }
  }
  for (const f of list) { const R = CLASS_RULES[f.cls]; f.note = !f.rep && R && R.featureNote ? R.featureNote(lc(f.n), levelsIn(f.cls, C.level)) : ''; }
  return [...list, ...own, ...vmcFeatures(), ...borrowedFeatures(), ...obedienceFeatures()];
}
const featureTitle = f => f.n + (f.note ? ': ' + f.note : '');
function sheetSpecial(R) {
  const boxes = hookAll('sheetBoxes', (f, n) => f(R, n)).join('') + optionalBoxes(R);
  const shown = abilitiesShown(R), feats = sheetFeatures().filter(f => !shown.has(f)), gone = feats.filter(f => f.rep); // what is counted stands under Abilities to use
  const rows = [
    ...hbAbilityRows(R).filter(r => !['soul-kind', 'power'].includes(r.e.type)).map(r => [`<a class="sk" data-act="hbText" data-id="${esc(r.e.id)}">${esc(r.e.n)}</a>`, `${esc(r.type)} (homebrew): ${esc(r.line)}`]), // boons... (56-homebrew-packs.js); the soul kind and the extra powers have a section of their own
    ...(R.mythic ? [[`<b>Mythic ${esc(R.mythic.path)} ${R.mythic.tier}</b>`, `Mythic power ${R.mythic.power}/day, surge +${R.mythic.surge}; ${esc(R.mythic.features.join(', '))}`], ...R.mythic.abilities.map(a => [`<b>${esc(a.n)}</b>`, `Path ability (${esc(a.path)}, tier ${a.tier})`]), ...R.mythic.feats.map(f => [`<b>${esc(f)}</b>`, 'Mythic feat'])] : []), // 99-mythic.js
    ...C.archetypes.map(an => { const a = ARCH.get(lc(an)); return [sLink('arch', an), 'Archetype' + (a && (a.repl || []).length ? ': replaces ' + esc(a.repl.join(', ')) : '')]; }),
    ...choicePicks().filter(p => !shown.has(p)).map(p => [`${p.depth ? SUB_MARK : ''}<b>${esc(p.n)}</b><span class="abfrom">${esc(p.label)}, ${esc(p.cls)}${p.k ? ' ' + p.k : ''}</span>`, p.rec && p.rec.text ? whatHtml(`pick:${p.cls}|${p.label}|${p.n}`, p.rec.text, { whole: 120, brief: 110 }) : '']),
    ...heldClasses().flatMap(([c, n]) => petSheetRows(c, n)),
    ...feats.filter(f => !f.rep).map(f => { const own = f.cls === OBEY || f.cls === SOUL_CLASS;
      return [`<b>${esc(cap(featureTitle(f)))}</b><span class="abfrom">${f.cls === SOUL_CLASS ? esc(borrowedSource().replace(/^[^:]*: /, '')) : f.cls === OBEY ? '' : esc(featureFrom(f)) + (f.last !== f.n0 ? `, better at ${f.last}` : '')}</span>`, whatHtml('ft:' + f.cls + '|' + f.n, own ? f.text || featureOwnText(f) : featureOwnText(f), { whole: 120, brief: 110 })]; })
  ];
  return (boxes ? `<div class="cboxes">${boxes}</div>` : '') +
    (rows.length ? `<table class="sab">${rows.map(([a, b]) => `<tr><td>${a}</td><td>${b}</td></tr>`).join('')}</table>` : '<p class="snote">No class features yet.</p>') +
    (gone.length ? `<p class="snote"><b>Traded away:</b> ${gone.map(f => `<span class="strike">${esc(f.n)}</span> (${esc(f.rep)})`).join(', ')}</p>` : '') +
    hookAll('sheetNotes', (f, n) => f(R, n)).join('') +
    sheetHelp(`<p class="snote">Values include the gear and bonuses marked On (Gear &amp; wealth tab).</p>`);
}

/* ----- page 2: skills, race, feats, traits, gear ----- */
function sheetPage2(R) {
  const sk = allSkillNames().filter(n => R.skill[n].r > 0 || R.vpSub[n]);
  const skRow = n => { const s = R.skill[n], abil = R.mod[s.a], misc = s.total - s.r - abil; const vs = R.vpSub[n] && R.vpSub[n].v > s.total ? R.vpSub[n] : null;
    return `<tr><td>${s.cs ? '<b>' + esc(n) + '</b>' : esc(n)}</td><td class="n">${sn('sk.' + n, sgn(vs ? vs.v : s.total), 'skill.' + n, 'u')}</td><td class="n">${s.r}</td><td class="n">${sgn(abil)}</td><td class="n">${misc ? sgn(misc) : '-'}</td></tr>`; };
  let h = `<div class="sgrid g3"><div>${shead('Skills')}<table class="stb"><tr><th>Skill</th><th class="n">Total</th><th class="n">Ranks</th><th class="n">Abil</th><th class="n">Class/misc</th></tr>${[...sk, ...(EMBEDDED ? allSkillNames().filter(n => !sk.includes(n) && !/^(Craft|Perform|Profession|Knowledge)/.test(n)) : [])].map(skRow).join('') || '<tr><td colspan="5" class="mut">No ranks yet (Skills tab).</td></tr>'}</table>
    <p class="snote">${sn('ranks', `${R.ranksUsed} of ${R.ranksAvail.total} skill ranks${R.ranksAvail.bg ? ` and ${R.bgUsed} of ${R.ranksAvail.bg} background ranks` : ''} used`, 'ranks')} (${esc(R.ranksAvail.perLevel)} per level). Bold = class skill.</p>
    <p class="sline2"><b>Languages:</b> ${esc(languagesKnown().join(', ')) || 'none'}</p></div>
   <div>${shead(C.race.mode === 'custom' ? `Race: ${C.race.name} (${rpTotal().tot} RP, ${C.race.power})` : 'Race: ' + C.race.std + (pointsOn() ? ` (${rpTotalText(rpTotal())})` : ''))}${sheetRace()}</div></div>`;
  const fs = chosenFeats();
  h += shead('Feats') + (fs.length ? `<div class="scol2">${fs.map(f => `<div>${sLink('feat', f.n)} <span class="mut small">(${esc(f.slot.why === 'Character level ' + f.lvl ? 'lvl ' + f.lvl : f.slot.why)})</span></div>`).join('')}</div>` : '<p class="snote">No feats yet (Feats tab).</p>');
  h += shead('Traits & class choices') + `<div class="scol2">${C.traits.map(t => `<div>${sLink('trait', t.n)} <span class="small">${esc(t.effect || '')}</span></div>`).join('') || '<div class="mut">No traits yet.</div>'}</div>
   <div class="sline2">${[C.school && sLink('rule', C.school), C.bloodline && esc('Bloodline: ' + C.bloodline), domainsOf('Cleric').length && esc('Domains: ' + domainsOf('Cleric').map(d => d.n).join(', ')), (C.blessings || []).length && esc('Blessings: ' + C.blessings.join(', ')), C.deity && esc('Deity: ' + C.deity),
      ...fcbSheet()].filter(Boolean).join(' &nbsp; ')}</div>`;
  h += shead('Gear (market / paid)') + `<table class="stb gear"><tr><th>Item</th><th class="n">Market</th><th class="n">Paid</th><th class="n">Sells for</th><th>Notes</th></tr>${C.gear.map(g => `<tr class="${g.off ? 'na' : ''}"><td>${findItem(g.item) ? sLink('item', g.item) : esc(g.item)}${g.forComp ? ' <span class="small mut">(companion)</span>' : ''}</td><td class="n">${(+g.market || 0).toLocaleString()}</td><td class="n">${gearPaid(g).toLocaleString()}</td><td class="n">${gearSell(g).toLocaleString()}</td><td class="small">${esc([g.how, chargesSay(g), g.note].filter(Boolean).join(' · '))}${g.effects ? ' · ' + fxSummary(g.effects) : ''}</td></tr>`).join('') + hbBought().map(x => `<tr><td>${esc(x.item)}</td><td class="n">${x.market.toLocaleString()}</td><td class="n">${x.market.toLocaleString()}</td><td class="n">${(x.market / 2).toLocaleString()}</td><td class="small">homebrew</td></tr>`).join('') || '<tr><td colspan="5" class="mut">No gear yet (Gear &amp; wealth tab).</td></tr>'}
   <tr class="tot"><td>TOTALS</td><td class="n">${R.wealth.market.toLocaleString()}</td><td class="n">${sn('paid', R.wealth.paid.toLocaleString(), 'wealth', 'u')}</td><td class="n">${R.wealth.sell.toLocaleString()}</td><td>Unspent: ${gp(R.wealth.left)}${R.wealth.feats ? ` (after ${gp(R.wealth.feats)} of bought feats)` : ''} · WBL ${gp(R.wealth.budget)}</td></tr></table>${toolSlotLine() ? `<div class="sline2">${esc(toolSlotLine())}</div>` : ''}`;
  return h;
}
function sheetRace() {
  if (C.race.mode === 'custom') { const t = rpTotal();
    return `<table class="srace">${t.parts.map(([n, v]) => { const isTrait = !/^(Type|Size|Speed|Ability modifiers|Languages): /.test(n);
      return `<tr><td>${isTrait ? sLink('rbt', n.replace(/\s*\(.*\)$/, ''), n) : esc(n)}${isTrait && racePickText(n) ? ` <span class="small">${esc(racePickText(n))}</span>` : ''}</td><td class="n"><b>${v} RP</b></td></tr>`; }).join('')}</table><p class="snote">${sn('rp', `Total ${t.tot} RP of ${C.race.rpLimit}`, 'rp', 'u')}.</p>`; }
  const r = RACE.get(lc(C.race.std)) || {}, rep = stdReplaced();
  const std = (r.traits || []).filter(t => !rep.has(lc(t))).map(t => { const rec = raceTraitsOf(r.n).find(x => x.kind === 'standard' && lc(x.n) === lc(t)); return `<tr><td>${rec ? sLink('rtrait', r.n + '|' + rec.n, t) : esc(t)}</td><td class="n small">${esc(racePickText(t))}</td></tr>`; });
  const says = raceWording(), alt = (C.race.alts || []).map(a => `<tr><td>${sLink('rtrait', r.n + '|' + a.n, a.n)}</td><td class="n small">alternate${a.effect ? ': ' + fxSummary(says(a.n, a.effect)) : ''}${racePickText(a.n) ? ': ' + esc(racePickText(a.n)) : ''}</td></tr>`);
  if (pointsOn()) { const cost = raceTraitCost(builtTraits(), ownAs()); alt.push(...builtTraits().map((t, i) => `<tr><td>${sLink('rbt', t.n, t.n + (t.param ? ` (${t.param})` : ''))}</td><td class="n small">bought, ${cost[i]} RP${t.effect ? ': ' + fxSummary(says(t.n, t.effect)) : ''}${racePickText(t.n) ? ': ' + esc(racePickText(t.n)) : ''}</td></tr>`), ...pointsQualities().map(([k, v]) => `<tr><td>${esc(k)}: ${esc(v)}</td><td class="n small">changed</td></tr>`)); }
  return `<table class="srace">${[...std, ...alt].join('') || '<tr><td class="mut">No racial traits listed.</td></tr>'}</table>`;
}

/* ----- page 3: spells, companion ----- */
function sheetPage3(R) {
  let h = '';
  for (const K of R.casterCalc) h += withCaster(K, () => sheetSpells(K));
  if (!R.casterCalc.length) h += shead('Spells') + '<p class="snote">This character casts no spells.</p>';
  const comp = companionSheetCard(R); if (comp) h += shead('Companion') + `<div class="sinset">${comp}</div>`;
  const pets = petSheetCards(R); if (pets) h += shead(Object.values(R.pets).map(c => cap(c.pet)).join(' and ')) + `<div class="sinset">${pets}</div>`; // 75-pet-view.js
  const fam = familiarSheetCard(R); if (fam) h += shead('Familiar') + `<div class="sinset">${fam}</div>`; // 75-familiar-view.js
  const wild = wildSheetCard(R); if (wild) h += shead((formNow() || {}).own ? 'Skinshaping' : 'Wild shape') + `<div class="sinset">${wild}</div>`; // 75-wild-shape-view.js
  const coh = cohortSheetLine(R); if (coh) h += shead('Leadership') + `<div class="sinset">${coh}</div>`; // 77-cohort.js
  const cards = hookAll('sheetCards', (f, n) => f(R, n)).join(''); if (cards) h += `<div class="sinset">${cards}</div>`;
  return h;
}
function sheetSpells(K) {
  const i = K.ci.idx, book = bookWithBonus(K), spont = SB.spont;
  const lvls = Object.keys(K.spd).map(Number).sort((a, b) => a - b);
  const opp = K.ci.cls === 'Wizard' ? oppSchools() : [];
  const bonus = lvls.filter(s => s > 0).map(s => K.spd[s].bonus || 0).join('/');
  let h = shead(`Spells - ${K.ci.cls} ${K.ci.lv}${C.school && /wizard/i.test(K.ci.cls) ? ' (' + C.school.replace(/ School$/, '') + ')' : ''}`);
  h += `<div class="sline3">CL ${sn('cl' + i, K.cl, 'cl.' + i, 'u')} &nbsp; Concentration ${sn('conc' + i, sgn(K.conc.total), 'conc.' + i)} &nbsp; DC 10 + level ${sgn(R.mod[K.ca])} (${K.ca})${Object.entries(K.dcSchool).map(([k, v]) => ` (+${v} ${esc(k)})`).join('')}${spellClText(K)}${opp.length ? ` &nbsp; Opposition: ${opp.map(esc).join(', ')}` : ''}<br><span class="small">Bonus spells (${K.ca} ${R.abil[K.ca].total}): ${bonus || 'none'}${K.domainSlots ? ` · ${K.slotLabel || 'domain'} slot: +${domainSlotCount(K.ci.cls)} each level` : ''} · ${spont ? 'spells known' : 'spells prepared'}</span></div>`;
  for (const s of lvls) {
    const d = K.spd[s]; const list = (book[s] || []).filter(n => n && (spont || isDaySpell(n))); const atWill = typeof d.total === 'string';
    const key = (i ? 'sp' + i + '_' : 'sp') + s; const used = +(C.used[key] || 0);
    const boxAt = j => atWill ? '' : `<span class="box ${j < used ? 'used' : ''}" data-box="${key}" data-i="${j}"></span>`;
    const info = (n, sp) => { const dc = slotDc(K, n, s), cl = spellClMore(K, sp); return `${dc ? ` <span class="small mut">(DC ${dc})</span>` : ''}${cl ? ` <span class="small mut">(CL ${K.cl + cl})</span>` : ''}`; };
    const own = spont ? '' : slotsOf(K, s).map(x => { const link = n => { const p = spellParts(n); return sLink('spell', p.base, p.base + p.tag) + info(n, p.sp); }; return `<div>${s ? slotUse(x, R, link) : x.n ? link(x.n) : ''}</div>`; }).join('');
    const names = own + list.map((n, j) => { const { sp = {}, base, tag } = spellParts(n); const dc = sp.save && !/^none/i.test(sp.save) && s > 0 ? K.dcBase + s + spellDcMore(K, sp) : null;
      return `<div>${spont || isDaySpell(n) ? '' : boxAt(j)}${sLink('spell', base, base + tag)}${dc ? ` <span class="small mut">(DC ${dc})</span>` : ''}${spellClMore(K, sp) ? ` <span class="small mut">(CL ${K.cl + spellClMore(K, sp)})</span>` : ''}</div>`; }).join('');
    const slots = atWill ? (s === 0 ? 'at will' : d.total) : `${d.base}${d.bonus ? '+' + d.bonus : ''}${d.dom ? '+' + d.dom : ''} = ${d.total}`;
    h += `<div class="spl" data-ci="${i}" data-lv="${s}"><div class="splh"><b>${s === 0 ? '0' : s + ordSuffix(s)}</b>${sn('spd' + i + '.' + s, atWill ? 'at will' : d.total + '/day', 'spd.' + i + '.' + s)}</div><div class="splb"><div class="splm">${s > 0 ? `Base DC ${sn('dc' + i + '.' + s, K.dcBase + s, 'dc.' + i + '.' + s)}` : 'Cantrips (at will once prepared)'}<span>Slots: ${slots}</span>${spont && !atWill ? `<span class="slots">${Array.from({ length: d.total }, (_, j) => boxAt(j)).join('')}</span>` : ''}</div><div class="spln">${names || '<span class="mut small">None chosen yet (Spells tab).</span>'}</div></div></div>`;
  }
  return h;
}
const ordSuffix = n => n === 1 ? 'st' : n === 2 ? 'nd' : n === 3 ? 'rd' : 'th';

/* ----- page 4: summary and tactics, rulings, round tracker, leveling chart ----- */
function sheetPage4(R) {
  let h = sheetTactics(R); // 79-tactics.js
  const O = openItems(R).filter(o => !o.done);
  h += shead('Rulings') + `<ol class="srul">${C.rulings.map(r => `<li>${pill(r.label)}${esc(r.text)}${r.date ? ' <span class="mut">(' + esc(r.date) + ')</span>' : ''}</li>`).join('')}</ol>${C.rulings.length ? '' : `<p class="snote">${sheetHelp('No rulings recorded yet.', 'None')}</p>`}${O.length && !EMBEDDED ? `<p class="snote warn">${O.length} open item${O.length > 1 ? 's' : ''} on the Rulings tab.</p>` : ''}`;
  const rd = C.used.round || 1;
  h += shead('Round tracker') + `<div class="row noprint"><button class="btn" data-act="round-">−</button><b>Round ${rd}</b><button class="btn" data-act="round+">Next round</button>${levelsIn('Bard') ? `<label><input type="checkbox" data-p="used.performing" ${C.used.performing ? 'checked' : ''}> Performing</label>` : ''}<button class="btn" data-act="round0">Reset</button></div>
   <table class="stb rt"><tr><th>Rd</th><th>HP (${R.hp.main})</th><th>Effects running</th><th>Uses spent</th></tr>${[1, 2, 3, 4, 5, 6].map(n => `<tr class="${n === rd ? 'cur' : ''}"><td><b>${n}</b></td><td></td><td></td><td></td></tr>`).join('')}</table>`;
  h += shead('Leveling chart') + sheetChart();
  return h;
}
/* ----- page 5 (only with a backstory or picture, from the Story tab): portrait, token, backstory ----- */
function sheetPage5() {
  const paras = String(C.backstory || '').trim().split(/\n\s*\n/).filter(Boolean);
  return shead('Portrait & backstory') + `<div class="sstory">${C.art ? `<div class="sart"><img src="${esc(C.art)}" alt="Portrait of ${esc(C.name)}">${tokenTag(110)}</div>` : ''}
   <div class="sbs">${paras.length ? paras.map(t => `<p>${esc(t)}</p>`).join('') : '<p class="snote">No backstory yet: add one on the Story tab.</p>'}</div></div>`;
}
function sheetChart() {
  const cc = CR().chartCol, multiC = heldClasses().length > 1, gst = gestaltOn();
  let h = `<table class="stb chart"><tr><th class="n">Lvl</th>${multiC ? '<th>Class</th>' : ''}<th class="n">BAB</th><th class="n">F/R/W</th><th class="n">HP RAW/HR</th><th>Features</th><th>Feats</th><th class="n">Spells/day</th>${cc ? `<th class="n">${cc.title}</th>` : ''}</tr>`;
  for (let l = 1; l <= C.level; l++) {
    const bs = baseAt(l), per = x => hpPerm(l, x) - (l > 1 ? hpPerm(l - 1, x) : 0), sides = SIDES().map(sd => classLevelAt(l, sd));
    const ftxt = sides.map(([c2, n2]) => { const t = String(progRow(c2, n2)[5]).split(/,\s*/).filter(x => x && x !== '—').map(x => replacedBy(x, c2) || takenAt(c2, x, n2) ? `<span class="strike">${esc(x)}</span>` : esc(x)).join(', '); return gst && t ? `<b>${esc(c2)}:</b> ${t}` : t; }).filter(Boolean).join(gst ? '<br>' : '');
    const fs = chosenFeats().filter(f => f.lvl === l).map(f => esc(f.n)).join(', ');
    const spd = casterInfos(l).map(ci => (casterInfos().length > 1 ? ci.cls.slice(0, 3) + ' ' : '') + (ci.SB.spd[ci.lv] || []).filter(x => x != null).join('/')).join('<br>');
    h += `<tr><td class="n">${l}</td>${multiC ? `<td>${sides.map(([a, b]) => esc(a) + ' ' + b).join(' // ')}</td>` : ''}<td class="n">+${bs.bab}</td><td class="n">+${bs.fort}/+${bs.ref}/+${bs.will}</td><td class="n">${per(false)}/${per(true)}</td><td>${ftxt}${l % 4 === 0 ? ` · +1 ${esc(C.increases[l] || '')}` : ''}</td><td>${fs}</td><td class="n">${spd}</td>${cc ? `<td class="n">${cc.cell(l)}</td>` : ''}</tr>`;
  }
  return h + '</table>' + sheetHelp('<p class="snote">Per-level HP here uses permanent scores (no gear).</p>');
}

/* ----- open, close, draw ----- */
/** The bar with the reading hint and Print: its X puts it away for good, a button at the end of the sheet brings it back. */
function toggleSheetBar() {
  PREFS.noSheetBar = !PREFS.noSheetBar; savePrefs(); const el = document.getElementById('sheet'); el.classList.toggle('nobar', PREFS.noSheetBar);
  if (!PREFS.noSheetBar) { el.scrollTop = 0; el.querySelector('.sbar [data-act="sheetBar"]').focus(); }
}
/** draw = false: the caller draws everything right after. */
function setSheet(on, draw = true) {
  SHEET.open = !!on; document.body.classList.toggle('sheet-open', SHEET.open);
  const b = document.getElementById('bSheet'); if (b) { b.setAttribute('aria-pressed', String(SHEET.open)); b.innerHTML = SHEET.open ? 'Close sheet <span aria-hidden="true">✕</span>' : '<span aria-hidden="true">▤</span> Sheet'; }
  paintEmbedViews(); tipHide(); if (!R || !draw) return; if (VIEW_OWED && !on) inFrame(paint); else atTable(drawSheet);
}
/* Only the pages that read differently are written anew: the sheet stays open beside the builder, and laying it all out again takes
   longer than working out the character. SHEET.html: each page as last written; '' = write it again, because something was clicked or
   typed on it, or because it shows changes. A closed sheet stays there hidden, so it opens at once; quiet: it was closed, so what
   changed since isn't flashed. */
for (const ev of ['input', 'change', 'click', 'keydown']) document.getElementById('sheet').addEventListener(ev, e => { const p = e.target.closest('.pg'); if (p && SHEET.html) SHEET.html[[...p.parentElement.querySelectorAll('.pg')].indexOf(p)] = ''; }, true);
function drawSheet(R) {
  const el = document.getElementById('sheet'); if (!el) return;
  if (!SHEET.open) { if (el.contains(document.activeElement)) document.activeElement.blur(); el.hidden = SHEET.quiet = true; return; }
  const html = noting(() => sheetPages(R)), was = SHEET.html; el.hidden = false;
  if (!was || was.length !== html.length) el.innerHTML = `<div class="sbar"><b>Character sheet</b><span class="small">${EMBEDDED ? 'Click a red number to roll it in Roll20\'s chat · 💬 posts a text there · hover shows where a number comes from' : 'Hover or Tab to any number for its breakdown · click blue names for rules · S opens and closes'}</span><button class="btn noprint" data-act="printSheet">Print</button><button class="btn noprint" data-act="sheetBar" aria-label="Hide this bar" title="Hide this bar. Print stays at the end of the sheet and in the More menu">✕</button></div>${html.map(p => `<section class="pg">${p}</section>`).join('')}
    <div class="sbot noprint"><button class="btn" data-act="printSheet">Print</button><button class="btn" data-act="sheetBar">Show the hint bar again</button></div>`;
  el.classList.toggle('nobar', !!PREFS.noSheetBar);
  const pages = [...el.querySelectorAll('.pg')], fresh = pages.filter((p, i) => { if (!was || was.length !== html.length) return true; if (was[i] === html[i]) return false; p.innerHTML = html[i]; return true; });
  SHEET.html = html; if (EMBEDDED) fresh.forEach(sheetChat); // inside Roll20 the sheet rolls and posts (89-sheet-chat.js)
  paintTokens(el); // token canvases (74-story.js)
  // flash the numbers that changed since the last draw, with the change
  const old = SHEET.c === C && !SHEET.quiet && SHEET.prev, now = fresh.length < pages.length && SHEET.prev || {}, flash = [];
  for (const p of fresh) for (const b of p.querySelectorAll('[data-lk]')) { const k = b.dataset.lk, t = b.textContent; if (old && old[k] !== undefined && old[k] !== t) flash.push([p, b, old[k], t]); else now[k] = t; }
  for (const [p, b, a0, z0] of flash) {
    const num = t => { const m = /^[+-]?\d+/.exec(String(t).trim().replace(/,/g, '')); return m ? +m[0] : null; };
    const a = num(a0), z = num(z0); now[b.dataset.lk] = z0; html[pages.indexOf(p)] = ''; b.classList.add('chg');
    if (a != null && z != null && a !== z) { b.classList.add(z > a ? 'up' : 'down'); b.insertAdjacentHTML('beforeend', `<sup class="dlt ${z > a ? 'up' : 'down'}">${sgn(z - a)}</sup>`); }
  }
  SHEET.prev = now; SHEET.c = C; SHEET.quiet = false;
}
