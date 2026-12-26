/* ---------- technology level (Start tab, Campaign settings) ----------
   How advanced the campaign is, set for the whole game (TECH_PRESETS) or for one kind of thing at a time (TECH_KINDS).
   C.tech = { kind id: level id }; a kind that isn't there has no limit, so a character made before v0.36 is unchanged.
   What it does:
     - lists leave out what the campaign doesn't have; what is rare stays, marked RARE;
     - something already on the character that doesn't fit is never removed: it shows on the Rulings tab (techIssues);
     - guns follow "Firearms in Your Campaign" (Ultimate Combat pg. 135): proficiency, price, and the gunslinger's
       gunsmith feature (gunRules, gunsmithTraded). Gambit R0002 (simple weapons, a tenth of the price) goes first;
     - metalworking follows the primitive materials of Ultimate Equipment pg. 52-53 (metalNeed).
   techFits(record) also asks for the third-party switch, so a list needs only this one test.
   Which rule elements need what is a reviewed table, 17-technology-data.js. techState(record) is the one question every
   list asks: '' (fits), 'rare' or 'out'. */
const RARITY = (none, rare, common) => [['none', 'None', none], ['rare', 'Rare', rare], ['common', 'Common', common]];
const TECH_KINDS = [
  { id: 'guns', n: 'Guns', sub: 'pistols, muskets, gunslingers', levels: [
    ['none', 'No guns', 'No firearms, no gunslingers, no feats or archetypes that need them.'],
    ['rare', 'Very rare', 'Early guns turn up like magic items. No gunslingers, no gunslinger feats or gun archetypes, no advanced guns.'],
    ['emerging', 'Emerging', 'The normal rules, and MathFinder World\'s. Early guns at full price; revolvers and rifles only as rare finds.'],
    ['common', 'Commonplace', 'Guns are martial weapons. Early guns and their ammunition cost a quarter; advanced guns cost full price.'],
    ['every', 'Guns everywhere', 'Guns are simple weapons, and all of them cost a tenth. Gunslingers get gun training at 1st level in place of gunsmith.']] },
  { id: 'modern', n: 'Modern weapons', sub: 'machine guns, gas, 1900s rifles', levels: RARITY('Nothing from the World War I or Mars rules.', 'A few, as rare finds.', 'Freely available, at their listed prices.') },
  { id: 'powder', n: 'Explosives', sub: 'fuse grenades, gunpowder bombs', levels: RARITY('No grenades. An alchemist\'s bombs are not affected.', 'A few, as rare finds.', 'Sold like other alchemical goods.') },
  { id: 'siege', n: 'Siege weapons', sub: 'catapults, ballistas, cannons', levels: [
    ['none', 'None', 'No siege engines, nor the feats and spells for them.'], ['engines', 'Catapults', 'Catapults and ballistas, but no cannons.'], ['cannons', 'Cannons too', 'Catapults, ballistas and cannons.']] },
  { id: 'clock', n: 'Clockwork', sub: 'wind-up machines and helpers', levels: RARITY('No clockwork.', 'The work of a few masters.', 'An everyday craft.') },
  { id: 'high', n: 'Science fiction', sub: 'robots, lasers, androids', levels: RARITY('No technology from beyond the stars.', 'Relics, as in Hidden Star-Metal Land.', 'Robots and lasers are part of life.') },
  { id: 'metal', n: 'Metalworking', sub: 'what weapons and armor are made of', any: 'Iron and steel', levels: [
    ['stone', 'Stone Age', 'Stone, bone, wood and hide. No metal armor, no large blades, no crossbows. Such gear is fragile and cheaper.'],
    ['bronze', 'Bronze Age', 'No heavy metal armor, large blades or polearms, unless magic strengthens them. Bronze gear is fragile.']] },
];
const TECH_PRESETS = [
  ['any', 'No limit', {}],
  ['stone', 'Stone Age', { guns: 'none', modern: 'none', powder: 'none', siege: 'none', clock: 'none', high: 'none', metal: 'stone' }],
  ['bronze', 'Bronze Age', { guns: 'none', modern: 'none', powder: 'none', siege: 'engines', clock: 'none', high: 'none', metal: 'bronze' }],
  ['medieval', 'Medieval', { guns: 'none', modern: 'none', powder: 'none', siege: 'engines', clock: 'none', high: 'none' }],
  ['mathfinder world', 'MathFinder World', { guns: 'emerging', modern: 'none', powder: 'common', siege: 'cannons', clock: 'rare', high: 'rare' }],
  ['powder', 'Age of gunpowder', { guns: 'common', modern: 'none', powder: 'common', siege: 'cannons', clock: 'rare', high: 'none' }],
  ['modern', 'Early 1900s', { guns: 'every', modern: 'common', powder: 'common', siege: 'cannons', clock: 'common', high: 'none' }],
  ['scifi', 'Science fantasy', { guns: 'every', modern: 'common', powder: 'common', siege: 'cannons', clock: 'common', high: 'common' }],
];
const techKind = id => TECH_KINDS.find(k => k.id === id);
const techAt = id => { const v = C && C.tech && C.tech[id]; return v && techKind(id).levels.some(l => l[0] === v) ? v : ''; };
const techOn = () => !!C && TECH_KINDS.some(k => techAt(k.id));
/** Changes whenever a list or a price can change because of these settings or the third-party switch. */
const techKey = () => TECH_KINDS.map(k => techAt(k.id)).join() + (C && C.gambit ? 'g' : '') + thirdPartyKey();
const techLevelName = id => { const v = techAt(id), k = techKind(id); return v ? k.levels.find(l => l[0] === v)[1] : k.any || 'No limit'; };
const techPreset = () => TECH_PRESETS.find(([, , t]) => TECH_KINDS.every(k => (t[k.id] || '') === techAt(k.id))) || null;

/* ---- does it fit? ---- */
const byRarity = id => () => ({ none: 'out', rare: 'rare' }[techAt(id)] || '');
// need (17-technology-data.js) -> [the kind it belongs to, its state now]
const TECH_NEEDS = {
  early: ['guns', () => ({ none: 'out', rare: 'rare' }[techAt('guns')] || '')],
  advanced: ['guns', () => ({ none: 'out', rare: 'out', emerging: 'rare' }[techAt('guns')] || '')],
  gunner: ['guns', () => /^(none|rare)$/.test(techAt('guns')) ? 'out' : ''], // the class, its feats, archetypes built on firearms
  blackpowder: ['guns', () => techAt('guns') === 'none' && techAt('powder') === 'none' ? 'out' : ''],
  trench: ['guns', () => techAt('guns') && techAt('guns') !== 'every' && !/^(rare|common)$/.test(techAt('modern')) ? 'out' : ''], // written for "guns everywhere"
  modern: ['modern', byRarity('modern')], moderngun: ['modern', () => techAt('guns') === 'none' ? 'out' : byRarity('modern')()],
  powder: ['powder', byRarity('powder')],
  siege: ['siege', () => techAt('siege') === 'none' ? 'out' : ''],
  cannon: ['siege', () => /^(none|engines)$/.test(techAt('siege')) ? 'out' : ''],
  clock: ['clock', byRarity('clock')], high: ['high', byRarity('high')],
  stoneno: ['metal', () => techAt('metal') === 'stone' ? 'out' : ''], // can't be made of stone, bone or wood
  bronzeno: ['metal', () => /^(stone|bronze)$/.test(techAt('metal')) ? 'out' : ''], // nor of bronze
};
let TECH_TAGS = null; // record -> needs; built the first time a limit is set
function techTags() {
  if (TECH_TAGS) return TECH_TAGS;
  TECH_TAGS = new Map();
  const add = (rec, need) => { if (rec) { const l = TECH_TAGS.get(rec) || []; if (!l.includes(need)) TECH_TAGS.set(rec, [...l, need]); } };
  const lists = { feat: [...D.feats, ...((D.eitr || {}).feats || [])], trait: D.traits, spell: D.spells, archetype: D.archetypes, item: D.items, gear: D.equipment, option: D.class_opts || [], race: D.races, familiar: D.familiars || [] };
  for (const [kind, list] of Object.entries(lists)) { const T = techNeeds(kind); if (T) for (const r of list) for (const need of T(r)) add(r, need); }
  for (const e of [...D.equipment, ...D.items]) if (isHighTech(e)) add(e, 'high'); // the Technology Guide's gear
  for (const e of D.equipment) { if (isGun(e) && !TECH_TAGS.has(e)) add(e, 'early'); const m = metalNeed(e); if (m) add(e, m); }
  return TECH_TAGS;
}
const worse = (a, b) => a === 'out' || b === 'out' ? 'out' : a || b;
const techNow = needs => (needs || []).reduce((s, need) => worse(s, TECH_NEEDS[need][1]()), '');
/** Does this rules record belong in the campaign? '' (yes), 'rare' or 'out'. */
const techState = rec => rec && techOn() ? techNow(techTags().get(rec)) : '';
const techFits = rec => techState(rec) !== 'out' && bookFits(rec); // bookFits: third-party material, 17-third-party.js
/** The kinds of technology a record goes against, with its state there: [[kind id, 'out' | 'rare']]. */
const techAgainst = needs => [...(needs || []).reduce((m, need) => { const [id, f] = TECH_NEEDS[need], s = f(); return s ? m.set(id, worse(m.get(id) || '', s)) : m; }, new Map())];
const techWhy = needs => techAgainst(needs).map(([id]) => `${techKind(id).n}: ${techLevelName(id)}`).join(', ');
const techClassState = c => techOn() ? techNow(TECH_CLASSES[c]) : '';
/** A class name in a drop-down, marked when the campaign doesn't have the class. */
const techClassName = c => techClassState(c) === 'out' ? ' (not in this campaign)' : '';
const techPill = rec => { const s = techState(rec); return s ? `<span class="pill p-check" title="Technology level: ${esc(techWhy(techTags().get(rec)))}">${s === 'out' ? 'NOT IN CAMPAIGN' : 'RARE'}</span>` : ''; };
/** For the guide's advice lists: an option the campaign doesn't have. */
function techBarred(kind, name) {
  if (!techOn()) return false;
  const k = lc(name), rec = { feat: () => findFeat(name), archetype: () => ARCH.get(k), spell: () => spellNamed(name), trait: () => TRAIT.get(k), item: () => findItem(name), firearm: () => EQUIP.get(k), weapon: () => EQUIP.get(k), race: () => RACE.get(k) }[kind];
  return kind === 'prestige' || kind === 'multiclass' ? techClassState(name) === 'out' : rec ? !techFits(rec()) : (D.class_opts || []).some(o => techTags().has(o) && coptKey(o.n) === k && !techFits(o));
}

/* ---- metalworking (Ultimate Equipment pg. 52-53) ----
   Bronze makes light and medium armor, one-handed weapons, spear points and axe heads; not heavy armor, all-metal
   two-handed weapons or polearms (the rhomphaia excepted). Stone and bone make light and one-handed weapons, two-handed
   bludgeoning ones, spears and axes; bone also studded leather, scale mail, breastplates and wooden shields. Leaving
   crossbows out of the Stone Age is the builder's own reading: the rules don't name them. */
const NO_METAL_ARMOR = /^(stoneplate|lamellar \((stone|horn|leather)\)|hide|kikko|hidden ice people coat)$/i;
const BONE_ARMOR = /^(breastplate|scale mail)$/i, LIGHT_METAL = /^chain shirt$/i, STEEL_SHIELD = /steel|war-shield/i;
function metalNeed(e) {
  const g = e.g || '';
  if (g === 'armor-heavy') return NO_METAL_ARMOR.test(e.n) ? '' : 'bronzeno';
  if (g === 'armor-medium') return NO_METAL_ARMOR.test(e.n) || BONE_ARMOR.test(e.n) ? '' : 'stoneno';
  if (g === 'armor-light') return LIGHT_METAL.test(e.n) ? 'stoneno' : '';
  if (g === 'armor-shield') return STEEL_SHIELD.test(e.n) ? 'stoneno' : '';
  if (!/^weapons-(simple|martial|exotic)$/.test(g)) return '';
  if (W_IS.crossbow(e)) return 'stoneno';
  if (e.cat !== 'Two-Handed' || /^(rhomphaia|tepoztopilli|crook)$/i.test(e.n)) return '';
  const groups = groupsOf(e.n), hafted = /spear|pike|sarissa|harpoon|longaxe|urgrosh|^lance$/i.test(e.n) || groups.includes('Axes');
  if ((groups.includes('Blades, Heavy') || groups.includes('Polearms') || /^spiked chain$/i.test(e.n)) && !hafted) return 'bronzeno';
  return hafted || (e.type === 'B' && !groups.includes('Flails')) ? '' : 'stoneno';
}

/* ---- the gun rules ---- */
const isHighTech = e => (e.tags || []).includes('technology');
const isGun = e => !!e && e.g === 'weapons-firearm' && !isHighTech(e); // lasers stay exotic and at full price where guns are common
/** How firearms work at this table: { prof, rate(record) = part of the listed price, why }. */
function gunRules() {
  const lvl = techAt('guns');
  if (C && C.gambit) return { prof: 'Simple', rate: () => 0.1, why: 'Gambit R0002' };
  if (lvl === 'every') return { prof: 'Simple', rate: () => 0.1, why: 'Guns everywhere' };
  if (lvl === 'common') return { prof: 'Martial', rate: e => gunNeeds(e).includes('advanced') ? 1 : 0.25, why: 'Commonplace guns' };
  return { prof: '', rate: () => 1, why: '' };
}
const gunNeeds = e => techTags().get(e) || [];
/** Guns and ammunition whose price the campaign changes: not a gunsmith's kit or powder horn, nor the modern weapons, which have their own prices. */
const gunPriced = e => isGun(e) && !/kit|horn/i.test(e.n) && !gunNeeds(e).some(n => /^modern/.test(n));
const cents = n => Math.round(n * 100) / 100;
/** The price of a record at this table. */
const priceOf = rec => rec && rec.gp != null && gunPriced(rec) ? cents(rec.gp * gunRules().rate(rec)) : rec ? rec.gp : null;
/** A weapon's proficiency group at this table. */
const profOf = w => isGun(w) && gunRules().prof || w.prof;
/** With guns everywhere a gunslinger "loses the gunsmith class feature and instead gains the gun training class feature at
    1st level". Where an archetype has changed either feature nobody can say, so nothing is traded and techIssues asks. */
const gunArchetypes = () => C.archetypes.filter(n => { const a = ARCH.get(lc(n)); return a && a.cls === 'gunslinger' && (a.repl || []).some(r => /gunsmith|gun training/i.test(r)); });
const gunsmithTraded = () => techAt('guns') === 'every' && !gunArchetypes().length;

/** A gear row's weapon, armor or shield in parts: made in the item maker, or a name such as "+1 reliable pistol". */
const gearArms = g => { if (g.made) return recipeArms(g.made); const A = ITEM.has(lc(g.item)) ? null : readArms(g.item); return isSpecialArms(A) ? A : null; };

/* Gear bought at one gun price follows when the price changes. A price the player typed is left alone. */
const GUN_RATES = [1, 0.25, 0.1];
/** What a gear row with a gun would cost now, if its price is a listed one: { g, now, full } or null. */
function gunReprice(g) {
  const A = gearArms(g), e = A ? A.e : findItem(g.item); if (!gunPriced(e) || e.gp == null) return null;
  const q = g.made ? armsQuote(g.made) : null, total = q ? q.total : A ? armsPrice(A) : priceOf(e); if (total == null) return null;
  const n = gearQty(g), rest = total - priceOf(e), at = r => cents((e.gp * r + rest) * n), now = at(gunRules().rate(e));
  if (Math.abs(+g.market - now) < 0.01 || !GUN_RATES.some(r => Math.abs(+g.market - at(r)) < 0.01)) return null;
  return { g, now, full: q ? q.mundane : null };
}
const gunsMispriced = () => (C.gear || []).map(gunReprice).filter(Boolean);
function repriceGuns() { const l = gunsMispriced(); for (const x of l) { x.g.market = x.now; if (x.full != null) x.g.made.full = x.full; } return l.length; }

/* ---- what is on the character ---- */
/** Everything chosen that the technology level speaks to: [{ n, needs }]. */
function techHeld() {
  const T = techTags(), out = [], add = (n, needs) => { if (needs && needs.length && !out.some(x => lc(x.n) === lc(n))) out.push({ n, needs }); };
  for (const [c] of heldClasses()) add(c, TECH_CLASSES[c]);
  if (C.race.mode === 'standard') add(C.race.std, T.get(RACE.get(lc(C.race.std))));
  for (const a of C.archetypes) add(a, T.get(ARCH.get(lc(a))));
  for (const f of chosenFeats()) add(f.n, T.get(findFeat(f.n)));
  for (const t of C.traits) add(t.n, T.get(TRAIT.get(lc(t.n))));
  for (const p of choicePicks()) add(p.n, T.get((D.class_opts || []).find(o => T.has(o) && coptKey(o.n) === coptKey(p.n))));
  for (const k of ['spells', 'prepared', 'spells2', 'prepared2']) for (const n of Object.values(C[k] || {}).flat()) add(n, n && T.get(spellNamed(n)));
  for (const g of C.gear) { const A = gearArms(g), needs = T.get((A && A.e) || findItem(g.item) || weaponOf(g.item).w) || [], magic = A && A.enh > 0;
    add(g.item, magic && techAt('metal') === 'bronze' ? needs.filter(x => x !== 'bronzeno') : needs); // magic strengthens bronze enough for anything
    for (const q of (A && A.abil) || []) add(`${q.n} (${g.item})`, T.get(q.base || q) || T.get(q)); }
  for (const a of C.attacks) { const w = weaponOf(a.base || a.weapon || a.name).w; if (w && !C.gear.some(g => (g.made && lc(g.made.base) === lc(w.n)) || weaponOf(g.item).w === w)) add(w.n, T.get(w)); } // an attack without its weapon on the gear list
  return out;
}
/** Rulings tab items: one per kind of technology for what doesn't fit and one for what is rare, so a ruling settles it. */
function techIssues() {
  const O = [];
  if (techOn()) {
    const held = techHeld().map(x => ({ n: x.n, by: techAgainst(x.needs) }));
    for (const k of TECH_KINDS) for (const [state, label] of [['out', 'CHECK'], ['rare', 'ASK YOUR GM']]) {
      const l = held.filter(x => x.by.some(([id, s]) => id === k.id && s === state)).map(x => x.n); if (!l.length) continue;
      O.push({ id: `tech:${k.id}:${state}:${techAt(k.id)}`, label, bad: state === 'out', title: state === 'out' ? `Doesn't fit the technology level: ${l.join(', ')}` : `Rare in this campaign: ${l.join(', ')}`,
        body: `${esc(k.n)}: <b>${esc(techLevelName(k.id))}</b> under Campaign settings on the Start tab. ${state === 'out' ? 'Swap it, change the setting, or record that your GM allows it.' : 'Ask your GM whether you can have it.'}` });
    }
    const odd = levelsIn('Gunslinger', C.level) && techAt('guns') === 'every' ? gunArchetypes() : [];
    if (odd.length) O.push({ id: 'tech:gunsmith', label: 'ASK YOUR GM', title: `Guns everywhere and ${odd.join(', ')}`, body: 'With guns everywhere a gunslinger trades gunsmith for gun training at 1st level, but this archetype already changes one of the two. The builder leaves the archetype as written.' });
  }
  const wrong = gunsMispriced();
  if (wrong.length) O.push({ id: 'tech:price', label: 'CHECK', bad: true, title: 'Gun prices don\'t match the campaign', body: `${wrong.map(x => `${esc(x.g.item)}: ${gp(x.now)}, not ${gp(+x.g.market)}`).join('; ')} (${esc(gunRules().why || 'full price')}). <button class="btn" data-act="techPrices">Fix the prices</button>` });
  return O;
}

/* ---- the section on the Start tab ---- */
const TECH_UI = { open: false };
/** Sets one kind ('' = no limit) or a whole preset, and brings gun prices on the gear list along. */
function techSet(id, level) { const t = Object.assign({}, C.tech); if (level) t[id] = level; else delete t[id]; C.tech = t; repriceGuns(); }
function techUsePreset(id) { const p = TECH_PRESETS.find(x => x[0] === id); if (p) { C.tech = Object.assign({}, p[2]); repriceGuns(); } }
function techCard() {
  const on = techOn(), P = techPreset(), now = P ? P[1] : 'Your own mix';
  const row = k => {
    const v = techAt(k.id), opts = [['', k.any || 'No limit'], ...(k.id === 'metal' ? [...k.levels].reverse() : k.levels)], hint = v ? k.levels.find(l => l[0] === v)[2] : k.id === 'metal' ? 'The normal rules.' : 'Everything is offered, nothing is marked.';
    const gambit = k.id === 'guns' && C.gambit ? ' <span class="pill p-house">HOUSE RULE</span> Gambit R0002 is on, so guns are simple weapons at a tenth of the price whatever you pick here.' : '';
    return `<div class="techrow ${v ? 'on' : ''}" role="radiogroup" aria-label="${esc(k.n)}"><div class="techname"><b>${esc(k.n)}</b><span class="hint">${esc(k.sub)}</span></div><div><div class="techopts">${opts.map(([id, n]) =>
      `<label><input type="radio" name="tech-${k.id}" data-tech="${k.id}" value="${id}" ${id === v ? 'checked' : ''}><span>${esc(n)}</span></label>`).join('')}</div><div class="hint">${esc(hint)}${gambit}</div></div></div>`;
  };
  return `<details id="tech" class="campopt ${on ? 'on' : ''}" ${TECH_UI.open ? 'open' : ''}><summary>Technology level: <span class="technow">${esc(now)}</span>${!P ? ` <span class="small mut">${TECH_KINDS.filter(k => techAt(k.id)).map(k => `${esc(k.n)}: ${esc(techLevelName(k.id))}`).join(' · ')}</span>` : on ? '' : ' <span class="small mut">Open to choose which guns, clockwork, metals and other technology the world has.</span>'}</summary>
   <div class="hint">Pick what the world has. Lists leave out the rest; anything already on the character stays and is marked on the Rulings tab.</div>
   <div class="row techpresets"><span class="small"><b>Whole campaign</b></span>${TECH_PRESETS.map(([id, n]) => `<button class="btn ${P && P[0] === id ? 'on' : ''}" data-tech-preset="${id}" aria-pressed="${!!P && P[0] === id}">${esc(n)}</button>`).join('')}</div>
   <div class="hint">Then change any single line.</div>
   ${TECH_KINDS.map(row).join('')}</details>`;
}
/** Redraws after a change and puts the keyboard back where it was, so the arrow keys keep working. */
function techRedraw(sel) { TECH_UI.open = true; render(); const el = document.querySelector(sel); if (el) el.focus({ preventScroll: true }); }
document.addEventListener('change', e => { const k = e.target.dataset && e.target.dataset.tech; if (k) { techSet(k, e.target.value); techRedraw(`#tech input[data-tech="${k}"]:checked`); } });
document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-tech-preset]'); if (b) { techUsePreset(b.dataset.techPreset); techRedraw(`#tech [data-tech-preset="${b.dataset.techPreset}"]`); } });
document.addEventListener('toggle', e => { if (e.target.id === 'tech') TECH_UI.open = e.target.open; }, true);
