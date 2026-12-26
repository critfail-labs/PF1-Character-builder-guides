/* ---------- Ready-made builds ----------
   Loads a build of READY_BUILDS (51-ready-data.js) at any level: the character as tested, its gear for the highest tier
   reached, and whatever the tiers leave open (gold between two tiers, ranks a higher Intelligence gives, extra spell
   slots) filled in by Quick build's own steps. The builds count on the Gambit house rules (firearms are simple weapons
   at a tenth of the price) and The Elephant in the Room, so both are switched on, and the message says so.
   Offered on the Start tab, in Quick build's list of plans and under Play style (52-play-styles.js). */
const readyFor = cls => READY_BUILDS.filter(r => r.cls === cls);
const readyBuild = n => READY_BUILDS.find(r => r.n === n) || null;

/** Gear for levels 1 to 4, before the tested tiers: a light crossbow until the rifle is affordable, then armor and a cloak.
    `suit` is what the build's level 5 tier wears for armor. */
const READY_START = suit => ({
  1: [['Light crossbow', 35, 1]],
  2: [['Rifle', 500, 1], ['Metal cartridge (20)', 300, 0]],
  3: [['Rifle', 500, 1], suit, ['Cloak of resistance +1', 1000, 1], ['Metal cartridge (20)', 300, 0]],
  4: [['+1 rifle', 2800, 1], suit, ['Cloak of resistance +1', 1000, 1], ['Metal cartridge (40)', 600, 0]],
});
/** Above the last tested tier: the same things with a better rifle, and Quick build's upgrades for the rest of the gold. */
const READY_RIFLE = { 16: 3, 20: 5 };
function betterRifle([name, , worn], enh) {
  const special = (name.match(/distance|reliable/g) || []).length, bonus = enh + special; // rifle 500 gp under the Gambit rules, 300 for the fine make, then the bonus squared
  return [name.replace(/^\+\d/, '+' + enh), 800 + bonus * bonus * 2000, worn];
}
/** The gear tier for a level: { at, rows }. */
function readyGear(r, level) {
  const suit = r.gear[5].find(([n]) => /^(Mithral shirt|Wand of mage armor)/.test(n)), all = Object.assign(READY_START(suit), r.gear);
  const at = Math.max(...Object.keys(all).map(Number).filter(l => l <= level)), high = level > at && Math.max(0, ...Object.keys(READY_RIFLE).map(Number).filter(l => l <= level));
  return { at, rows: high ? [betterRifle(all[at][0], READY_RIFLE[high]), ...all[at].slice(1)] : all[at] };
}
/** The build as a character of a level, before the open parts are filled in. */
function readyCharacter(r, level) {
  const c = blankFor(r.cls), p = JSON.parse(JSON.stringify(r.pick)), gear = readyGear(r, level).rows;
  const race = Object.assign(c.race, p.race), weapon = gear[0][0], base = weapon.replace(/^\+\d /, '').replace(/^(distance|reliable) /, '').replace(/^reliable /, '');
  Object.assign(c, p, { race, name: r.n, level, gambit: true, eitr: true, classLevels: p.classLevels.flatMap(([k, n]) => Array(n).fill(k)) });
  for (let l = 1; l <= 20; l++) c.fcb[l] = 'hp';
  c.wealth = usualWealth(r.cls, level);
  c.gear = gear.map(([item, market, worn, note]) => ({ item, market, how: 'bought', effects: /^Wand of mage armor/.test(item) ? 'AC armor +4' : gearEffectGuess(item, '', c), note: note || '', worn: !!worn }));
  c.attacks = [{ weapon, base: cap(base), abil: 'Dex', dmgAbil: 'none', enh: +(/^\+(\d)/.exec(weapon) || [])[1] || 0, hand: /crossbow/i.test(weapon) ? 'two' : 'one' }];
  for (const s of r.skills) c.skills[s] = level;
  c.notes = [r.pitch, r.round].join('\n');
  return c;
}
/** Puts the build's spells in the books, as many as each spell level has room for. */
function readySpells(r) {
  (R.casterCalc || []).forEach((K, i) => withCaster(K, () => { const book = spellBook();
    for (const [s, names] of Object.entries((i ? r.spells2 : r.spells) || {})) if (K.spd[s]) book[s] = names.slice(0, +K.spd[s].total || 0); }));
}
/** Loads the build in place of the character on screen (Undo in the header) and says what was switched on. */
function loadReady(r, level = C.level, { name = '', race = '', align = '' } = {}) {
  confirmReplace(); const was = { gambit: C.gambit, eitr: C.eitr };
  C = keepStory(keepHouseRules(readyCharacter(r, level), C), C); if (name) C.name = name; if (align) C.alignment = align;
  if (race) Object.assign(C.race, { mode: 'standard', std: race, name: race, stdChoice: 'Dex', alts: [], picks: {} });
  ensureLevels(); useClass(C.cls, 0); R = calc();
  if (readyGear(r, level).at !== level) { quickUpgrades(); R = calc(); } // between two tiers: the gold left over; first, for the spell slots a better headband gives
  readySpells(r); quickSpells();
  quickPicks(); qbSpendSkills(''); R = calc(); quickSpells();
  tab = 'start'; location.hash = tab; render();
  const on = [!was.gambit && 'the Gambit house rules (HOUSE RULE: firearms are simple weapons at a tenth of the price)', !was.eitr && 'The Elephant in the Room (THIRD-PARTY)'].filter(Boolean);
  showRule(`<h3>Loaded: ${esc(C.name)}</h3><p>${esc(classSummary())}, level ${C.level}.</p><p>${esc(r.pitch)}</p><p><b>In play:</b> ${esc(r.round)}</p>${on.length ? `<p class="small">This build counts on ${on.join(' and ')}, so ${on.length > 1 ? 'they are' : 'it is'} now on under Campaign settings.</p>` : ''}<p class="small">Tested in simulated fights at levels 5, 8 and 12. Check the Rulings tab for what to ask your GM. Undo replace (top bar) brings the old character back.</p>`);
}
/** Its row in the Start tab's list of builds. */
const readyRow = r => `<tr data-q="${esc(lc([r.n, r.cls, ...r.styles, r.pitch].join(' ')))}"><td><button class="btn pri" data-act="ready" data-n="${esc(r.n)}">Load</button></td><td><b>${esc(r.n)}</b><div class="small mut">${esc(classTally(r.pick.classLevels))} · ${esc(r.pitch)}</div></td><td class="n">1–20</td><td class="small">${buildGuideBtn({ ready: r })} Tested build <span class="pill p-house">HOUSE RULE</span></td></tr>`;
/** [[class, levels]...] -> "Slayer 5 / Wizard 7"; a class that comes back is added up. */
function classTally(list) { const t = new Map(); for (const [c, n] of list) t.set(c, (t.get(c) || 0) + n); return [...t].map(([c, n]) => `${c} ${n}`).join(' / '); }
