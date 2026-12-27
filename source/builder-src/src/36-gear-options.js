/* ---------- magic items with a choice ----------
   A Belt of Physical Might adds to two abilities, a Mossy Disk to one Knowledge skill, a Cape of Free Will is sold in five
   grades. gearOptions(item) lists the choices as [{ n, fx, gp }]; the Gear tab shows them as a drop-down.
   Nothing extra is saved: the row's effects say which one was picked (gearOptionNow). A new row starts with the choice
   that suits the character best (gearOptionStart), so the item works at once.
   GEAR_OPTIONS: [name, the choices] - the function gets the match and returns { choice: effect }, or { choice: [effect, price] }. */
const pickEach = (list, fx) => Object.fromEntries(list.map(k => [k, fx(k)]));
const pickTwo = (list, fx) => Object.fromEntries(list.flatMap((a, i) => list.slice(i + 1).map(b => [`${a} and ${b}`, `${fx(a)}; ${fx(b)}`])));
const BODY = ['Str', 'Dex', 'Con'], MIND = ['Int', 'Wis', 'Cha'];
const skillsOf = a => D.skills.filter(s => s.a === a && !/^(Craft|Perform|Profession)$/.test(s.n)).map(s => s.n).concat({ Int: ['Craft'], Wis: ['Profession'], Cha: ['Perform'] }[a] || []);
const knowledges = () => D.skills.filter(s => /^Knowledge/.test(s.n)).map(s => s.n);
const gradesBy = (prices, fx) => Object.fromEntries(prices.map((gp, i) => [`+${i + 1}`, [fx(i + 1), gp]]));
const RESIST_GP = [1500, 6000, 13500, 24000, 37500];
const saveCape = save => () => gradesBy(RESIST_GP, n => `saves resistance +${n}; ${save} resistance +${n + 1}`);
const crackedSkill = a => () => pickEach(skillsOf(a), s => `skill:${s} competence +1`);
const fromLevels = (steps, fx = x => x) => Object.fromEntries(Object.entries(steps).map(([l, v]) => [`from level ${l}`, fx(v)]));
const bySet = (...fx) => Object.fromEntries(fx.map((x, i) => [`${i + 2} pieces`, x]));
const GEAR_OPTIONS = [
  [/^skillchip \(mark (i{1,3}|iv|v)\)$/i, m => pickEach(D.skills.map(s => s.n), s => `skill:${s} enhancement +${2 * (['i', 'ii', 'iii', 'iv', 'v'].indexOf(lc(m[1])) + 1)}`)],
  [/^belt of physical might \+(\d)$/i, m => pickTwo(BODY, a => `${a} enhancement +${m[1]}`)],
  [/^headband of mental prowess \+(\d)$/i, m => pickTwo(MIND, a => `${a} enhancement +${m[1]}`)],
  [/^headband of aerial agility \+(\d)$/i, m => pickEach(MIND, a => `${a} enhancement +${m[1]}`)],
  [/^shifter's headband \+(\d)$/i, m => pickEach(MIND, a => `${a} enhancement +${m[1]}`)],
  [/^magenta prism( \((?:normal|flawed)\))? ioun stone$/i, () => pickEach(ABIL, a => `${a} enhancement +2`)],
  [/^magenta prism \(cracked\) ioun stone$/i, () => pickEach(D.skills.map(s => s.n), s => `skill:${s} competence +2`)],
  [/^mossy disk( \(normal\))? ioun stone$/i, () => pickEach(knowledges(), s => `skill:${s} competence +5`)],
  [/^mossy disk \(flawed\) ioun stone$/i, () => pickEach(knowledges(), s => `skill:${s} competence +5; Con -2`)],
  [/^mossy disk \(cracked\) ioun stone$/i, () => pickEach(knowledges(), s => `skill:${s} competence +1`)],
  [/^deep red sphere \(cracked\)/i, crackedSkill('Dex')], [/^incandescent blue sphere \(cracked\)/i, crackedSkill('Wis')], [/^pale blue rhomboid \(cracked\)/i, crackedSkill('Str')],
  [/^pink and green sphere \(cracked\)/i, crackedSkill('Cha')], [/^scarlet and blue sphere \(cracked\)/i, crackedSkill('Int')],
  [/^amber spindle \(cracked\)/i, () => ({ Fortitude: 'fort resistance +1', Reflex: 'ref resistance +1', Will: 'will resistance +1' })],
  [/^pale green prism \(cracked\)/i, () => ({ 'attack rolls': 'attack competence +1', 'saving throws': 'saves competence +1' })],
  [/^ring of energy resistance$/i, () => Object.fromEntries([['minor', 10, 12000], ['major', 20, 28000], ['greater', 30, 44000]].flatMap(([g, v, gp]) => ENERGY_KINDS.map(e => [`${g}, ${e}`, [`resist:${lc(e)} =${v}`, gp]])))],
  [/^protean cloak \(\+(\d) bonus\)$/i, m => ({ Will: `will resistance +${m[1]}`, Fortitude: `fort resistance +${m[1]}`, Reflex: `ref resistance +${m[1]}` })],
  [/^cape of free will$/i, saveCape('will')], [/^cloak of quick reflexes$/i, saveCape('ref')], [/^pauldrons of unflinching fortitude$/i, saveCape('fort')],
  [/^caparison of resistance$/i, () => gradesBy([2700, 10800, 24300, 43200, 67500], n => `saves resistance +${n}`)],
  [/^cloak of flash and shadow$/i, () => ({ 'gold side out': 'Cha enhancement +2', 'black side out': 'skill:Stealth competence +2' })],
  [/^amulet of the blooded$/i, () => ({ Aberrant: ['', 15000], Abyssal: ['resist:electricity =5; saves +2 vs poison', 12000], Accursed: ['saves +2 vs charm, cold, fear, fire and sleep effects', 12000], Celestial: ['resist:acid =5; resist:cold =5', 12000],
    Destined: ['saves luck +2 when surprised or unaware of the attack; AC luck +2 when surprised or unaware of the attack', 10000], Fey: ['', 10000], Infernal: ['resist:fire =5; saves +2 vs poison', 12000], Undead: ['resist:cold =5', 12000],
    ...Object.fromEntries(ENERGY_KINDS.filter(e => e !== 'Sonic').flatMap(e => [[`Draconic, ${lc(e)}`, [`resist:${lc(e)} =5; AC natural +1`, 12000]], [`Elemental, ${lc(e)}`, [`resist:${lc(e)} =5`, 12000]]])) })],
  [/^righteous medal$/i, () => ({ Agility: 'init sacred +1', Clarity: 'saves sacred +2 vs insanity and confusion effects', Command: 'saves sacred +2 vs emotion-based effects (fear too)', Spirit: 'saves sacred +2 vs charm and possession effects', Valor: 'cmd sacred +2', Vigor: 'saves sacred +2 vs death effects' })],
  [/^ring of nine facets$/i, () => ({ 'orange facet': 'AC natural +5', 'copper facet': 'saves resistance +5', 'white facet': 'resist:cold =30', 'green facet': 'immune:disease =1', 'another facet': '' })],
  [/^mask of the forgotten pharaoh$/i, () => pickEach(MIND, a => `${a} enhancement +2`)],
  [/^belt of the last wall$/i, () => Object.fromEntries([...BODY.map(a => [a, `${a} enhancement +2`]), ['Str and Dex', 'Str enhancement +1; Dex enhancement +1'], ['Str and Con', 'Str enhancement +1; Con enhancement +1'], ['Dex and Con', 'Dex enhancement +1; Con enhancement +1']].map(([n, fx]) => [n, `${fx}; dr =1 vs adamantine`]))],
  [/^band of the crusader's alliance$/i, () => ({ 'Hidden Old Empire flag': 'saves luck +2 vs enchantment spells and spell-like abilities', 'eye of the Hidden Dead God': 'saves luck +2 vs evil effects', onyx: 'saves luck +2 vs earth and poison effects' })],
  [/^rune of resistance$/i, () => pickTwo(ENERGY_KINDS, e => `resist:${lc(e)} =10`)],
  [/^ioun stones, thassilonian$/i, () => ({ 'amber spindle': 'saves resistance +1', 'crimson sphere': 'Int enhancement +2', 'emerald ellipsoid': 'hp +5', 'onyx rhomboid': 'Con enhancement +2' })],
  [/^body piercings$/i, () => ({ minor: ['cmd competence +2 vs grapple', 1800], major: ['', 2400], greater: ['', 3200] })],
  [/^chest piercings$/i, () => ({ minor: ['saves profane +2 vs being dazed, nauseated or sickened', 2200], major: ['concentration competence +5', 3750], greater: ['saves profane +4 vs ability damage and drain', 5750] })],
  [/^head piercings$/i, () => ({ minor: ['skill:Intimidate competence +5', 3750], major: ['saves profane +4 vs mind-affecting effects', 6000], greater: ['', 33600] })],
  [/^eye piercings$/i, () => ({ minor: ['sense:low-light vision =0', 6000], major: ['sense:darkvision =60', 18000], greater: ['sense:see in darkness =0', 32000] })],
  // items that get better with their owner's level: a new row starts with the best one the character has reached
  [/^carved king's band$/i, () => fromLevels({ 1: '', 4: 'Int enhancement +2', 10: 'Int enhancement +4', 15: 'Int enhancement +6' })],
  [/^conqueror's breastplate$/i, () => fromLevels({ 1: 7, 5: 8, 15: 9 }, v => `AC armor +${v}; maxdex =5; acp =-1; asf =15`)],
  [/^unyielding aegis$/i, () => fromLevels({ 1: [3], 3: [3, 2], 7: [4, 2], 11: [4, 4], 15: [5, 4] }, ([ac, ref]) => `AC shield +${ac}; acp =-1; asf =15${ref ? `; ref +${ref}` : ''}`)],
  [/^trailblazer's boots$/i, () => fromLevels({ 1: '', 4: 'speed enhancement +10' })],
  [/^bracers of antiquity$/i, () => { const lore = ['Knowledge (arcana)', 'Spellcraft', 'Use Magic Device'].map(s => `skill:${s} competence +2`).join('; '); return fromLevels({ 1: '', 6: lore, 15: lore + '; saves insight +4 vs language-dependent spells and magical writing' }); }],
  // sets: what wearing some of their pieces adds (the pieces have rows of their own)
  [/^hidden dead god's array$/i, () => bySet('saves circumstance +1 vs negative energy and death effects', 'saves circumstance +2 vs negative energy and death effects', 'saves circumstance +2 vs negative energy and death effects; will circumstance +4 vs fear effects', 'saves circumstance +2 vs negative energy and death effects; will circumstance +4 vs fear effects')],
  [/^hidden pirate queen's bounty$/i, () => bySet(...[1, 2, 2, 2].map(n => `skill:Swim circumstance +${n}; skill:Acrobatics circumstance +${n} when used to balance`))],
  [/^dread demonic armor$/i, () => bySet(...['', '; resist:fire =5', '; resist:fire =10', '; immune:fire =1'].map(x => 'skill:Intimidate circumstance +1' + x))],
  [/^hidden perfection god's meditation$/i, () => bySet('cmd insight +4', 'cmd insight +4; speed +10')],
  [/^hidden fate goddess's command$/i, () => bySet('saves circumstance +1 vs death effects', 'saves circumstance +1 vs death effects and energy drain', 'saves circumstance +2 vs death effects and energy drain', 'saves circumstance +2 vs energy drain; immune:death effects =1')],
  [/^hidden undeath goddess's gluttony$/i, () => bySet('', '', 'attack profane +1', 'attack profane +1')],
];
/** [re, build] of the item's row, with the match; armor whose name doesn't say which energy it resists has a choice too. */
const optionsByName = name => { for (const [re, f] of GEAR_OPTIONS) { const m = re.exec(name); if (m) return f(m); } return null; };
function optionTable(item) {
  const name = String(item || '').trim(), own = optionsByName(name); if (own) return own;
  const tier = tierOptions(name); if (tier) return tier;
  const er = energyResistanceIn(name); if (!er || er.e || !armorEffect(name)) return null;
  const rest = gearEffectGuess(name, '', null); return pickEach(ENERGY_KINDS, e => [rest, `resist:${lc(e)} =${er.v}`].filter(Boolean).join('; '));
}
/** The choices of one tier of an item whose choices carry prices: "Ring of Energy Resistance (minor)" -> the five energies, at 10 points. */
function tierOptions(name) {
  const rec = variantItem(name); if (!rec) return null; const all = optionsByName(rec.tierOf.n), k = lc(endParen(rec.n)).replace(/(\/.*| bonus)$/, ''); if (!all || !Object.values(all).some(Array.isArray)) return null;
  const own = Object.entries(all).filter(([n]) => lc(n) === k || lc(n).startsWith(k + ', ')); if (!own.length) return null;
  return Object.fromEntries(own.map(([n, v]) => [n.slice(k.length).replace(/^, /, '') || n, Array.isArray(v) ? v[0] : v]));
}
const OPTION_LISTS = new Map();
function gearOptions(item) {
  item = oneName(item);
  const key = lc(item); if (OPTION_LISTS.has(key)) return OPTION_LISTS.get(key);
  const t = optionTable(item), list = t && Object.entries(t).map(([n, v]) => Array.isArray(v) ? { n, fx: v[0], gp: v[1] } : { n, fx: v });
  if (OPTION_LISTS.size > 400) OPTION_LISTS.clear(); OPTION_LISTS.set(key, list); return list;
}
/** The choice a row has now, by its effects; undefined when they were typed in or are still empty. */
const gearOptionNow = g => (gearOptions(g.item) || []).find(o => o.fx === g.effects);
/** The choice a new row starts with: the abilities and skills the character is best at. */
function gearOptionStart(item, c) {
  const list = gearOptions(item); if (!list || !c || !c.pointBuy) return null;
  if (/^from level/.test(list[0].n)) return list.filter(o => +o.n.slice(11) <= c.level).pop() || list[0];
  const main = keyAbil(c.cls), worth = o => parseEffects(o.fx).reduce((t, e) => t + (ABIL.includes(e.t) && e.v > 0 ? (+c.pointBuy[e.t] || 10) + (e.t === main ? 2 : 0) : e.t.startsWith('skill:') ? +(c.skills || {})[e.t.slice(6)] || 0 : 0), 0);
  return list.reduce((a, b) => worth(b) > worth(a) ? b : a);
}
/** True while a row's effects are still what the builder filled in for this item, so another item may replace them. */
const gearFxUntouched = (item, effects) => !effects || effects === gearEffectGuess(item || '', '') || (gearOptions(item) || []).some(o => o.fx === effects);
/** The drop-down under an item's name. */
function gearOptionSelect(g, i) {
  const list = gearOptions(g.item); if (!list || (list.length === 1 && gearOptionNow(g))) return ''; const now = gearOptionNow(g);
  return `<div class="small${now ? '' : ' warn'}">choice: <select data-gopt="${i}">${now ? '' : '<option value="">choose</option>'}${list.map(o => `<option value="${esc(o.n)}"${o === now ? ' selected' : ''}>${esc(o.n)}${o.gp != null ? ' · ' + gp(o.gp) : ''}</option>`).join('')}</select></div>`;
}
function chooseGearOption(i, n) {
  const g = C.gear[i], list = gearOptions(g.item), o = list.find(x => x.n === n), was = gearOptionNow(g); if (!o) return;
  g.effects = o.fx; if (o.gp != null && (!(+g.market) || (was && was.gp === +g.market))) g.market = o.gp;
}
