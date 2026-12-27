/* ---------- Summoner eidolon evolutions (Class tab, under the summoner's class choices) ----------
   The evolution pool by summoner level and each evolution's cost (Archives of Nethys: Eidolon and Eidolon (Unchained)
   tables, SummonerEvolutions.aspx, SummonerUCEvolutions.aspx, read 2026-12-21). The player lists the evolutions bought
   with the pool; the card adds up the points and warns past the pool or below an evolution's minimum level.
   Stored in C.evo[class] = [{ n, c, cost }]: c is the evolution's own choice (which ability, arms or legs, Large or Huge),
   cost is empty for the listed cost and typed only to spend more on it. The numbers they change: 75-pet-calc.js. */
const EVO = {
  'Summoner': { grp: 'eidolon-summoner-evolutions', pool: [3, 4, 5, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 25, 26],
    cost: { 1: 'Basic Magic,Bite,Bleed,Claws,Climb,Gills,Hooves,Improved Damage,Improved Natural Armor,Low-Light Vision,Magic Attacks,Mount,Pincers,Pounce,Pull,Push,Reach,Resistance,Scent,Shared Evolution,Skilled,Slam,Slippery,Sticky,Sting,Swim,Tail,Tail Slap,Tentacle,Unnatural Aura,Wing Buffet',
      2: 'Ability Increase,Alignment Smite,Channel Resistance,Constrict,Energy Attacks,Extra Feat,Flight,Gore,Grab,Head,Immunity,Keen Scent,Limbs,Minor Magic,Poison,Rake,Rend,Rider Bond,Shadow Blend,Shadow Form,Shared Slot,Sickening,Trample,Tremorsense,Trip,Undead Appearance,Weapon Training',
      3: 'Blindsense,Burrow,Celestial Appearance,Damage Reduction,Fiendish Appearance,Frightful Presence,Major Magic,Sacrifice,See in Darkness,Swallow Whole,Web',
      4: 'Blindsight,Breath Weapon,Dimension Door,Fast Healing,Incorporeal Form,Large,Lifesense,No Breath,Spell Resistance,Ultimate Magic' } },
  'Summoner (Unchained)': { grp: 'eidolon-unchained-summoner-ucevolutions', pool: [1, 2, 3, 3, 4, 5, 6, 6, 7, 8, 9, 9, 10, 11, 12, 12, 13, 14, 15, 15],
    cost: { 1: 'Basic Psychic Magic,Bite,Claws,Climb,Gills,Improved Damage,Improved Natural Armor,Magic Attacks,Mount,Pincers,Pull,Push,Reach,Resistance,Scent,Shared Evolution,Skilled,Slam,Sting,Swim,Tail,Tail Slap,Tentacle,Tentacle Mass,Wing Buffet',
      2: 'Ability Increase,Blood Frenzy,Constrict,Energy Attacks,Extra Feat,Flight,Gore,Grab,Immunity,Intermediate Psychic Magic,Limbs,Poison,Rake,Rend,Shared Slot,Trample,Tremorsense,Trip,Weapon Training',
      3: 'Advanced Psychic Magic,Alien Consciousness,Blindsense,Burrow,Damage Reduction,Frightful Presence,Pounce,Swallow Whole,Web',
      4: 'Amorphous,Blindsight,Breath Weapon,Disease,Fast Healing,Large,Spell Resistance,Superior Psychic Magic' } },
};
const EVO_MAX_ATTACKS = [3, 3, 3, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 7, 7]; // both tables
const evoKey = n => lc(n).replace(/\s*\([^)]*\)/g, '').trim();
const EVO_COST = Object.fromEntries(Object.entries(EVO).map(([cls, e]) => [cls, new Map(Object.entries(e.cost).flatMap(([c, list]) => list.split(',').map(n => [evoKey(n), +c])))]));
const evoRows = cls => ((C.evo = C.evo || {})[cls] = C.evo[cls] || []);
/* Evolutions that need a choice: { name: [label, choices] }. A choice with a price ("magic", Huge) is in EVO_MORE. */
const EVO_ENERGY = ['acid', 'cold', 'electricity', 'fire'], EVO_ALIGN = ['chaotic', 'evil', 'good', 'lawful'];
const EVO_ONE_ATTACK = ['Which attack', ['bite', 'claws', 'gore', 'hooves', 'pincers', 'slam', 'sting', 'tail slap', 'tentacle', 'wing buffet']];
const EVO_CLAWS = ['', ['instead of claws']];
const EVO_SPELLS = Object.fromEntries(Object.entries({ // the spells the magic evolutions choose from
  'basic magic': 'acid splash,dancing lights,daze,detect magic,flare,ghost sound,light,mage hand,ray of frost,stabilize,touch of fatigue',
  'minor magic': 'burning hands,comprehend languages,cure light wounds,detect chaos,detect evil,detect good,detect law,magic missile,obscuring mist,silent image,vanish (self only),ventriloquism',
  'major magic': 'acid arrow,cure moderate wounds,darkness,daze monster,glide,invisibility (self only),lesser restoration,levitate,minor image,scorching ray,see invisibility,spider climb',
  'ultimate magic': 'arcane sight,create food and water,cure serious wounds,daylight,fireball,fly,gaseous form,lightning bolt,major image,stinking cloud,tongues,water breathing',
  'basic psychic magic': 'dancing lights,detect magic,ghost sound,grave words,know direction,lullaby,mage hand,open/close,telekinetic projectile',
  'intermediate psychic magic': 'compel hostility,lesser confusion,hypnotism,mind thrust I,vanish', 'advanced psychic magic': 'darkness,detect thoughts,disfiguring touch,id insinuation I,mind thrust II,touch of idiocy',
  'superior psychic magic': "confusion,deeper darkness,displacement,jester's jaunt,id insinuation II,mind thrust III",
}).map(([k, l]) => [k, ['Which spell', l.split(',')]]));
const EVO_ASK = {
  'ability increase': ['Which ability', ABIL], limbs: ['Arms or legs', ['arms', 'legs']], large: ['Large', ['Large', 'Huge']], flight: ['Wings', ['wings', 'magic']], 'weapon training': ['Simple', ['simple', 'martial']],
  'damage reduction': ['Beaten by', [...EVO_ALIGN.map(a => 'DR 5/' + a), ...EVO_ALIGN.map(a => 'DR 10/' + a)]], resistance: ['Which energy', [...EVO_ENERGY, 'sonic']], immunity: ['Which energy', [...EVO_ENERGY, 'sonic']],
  'energy attacks': ['Which energy', EVO_ENERGY], 'breath weapon': ['Which energy', EVO_ENERGY], skilled: ['Which skill', D.skills.map(s => s.n)], slam: EVO_CLAWS, hooves: EVO_CLAWS, pincers: EVO_CLAWS,
  ...Object.fromEntries(['reach', 'grab', 'improved damage', 'bleed', 'pull', 'push'].map(k => [k, EVO_ONE_ATTACK])), poison: ['Which attack', ['bite', 'sting']],
  disease: ['Which disease', ['bubonic plague', 'filth fever', 'leprosy', 'red ache', 'shakes', 'demon fever', 'devil chills', 'slimy doom']], 'alignment smite': ['Smites', EVO_ALIGN], ...EVO_SPELLS,
};
/** An evolution's choice for this class. The unchained Damage Reduction adds 5 to what the subtype gives, so there is nothing to choose. */
const evoAsk = (cls, k) => k === 'damage reduction' && petLike(cls) === 'Summoner (Unchained)' ? null : EVO_ASK[k];
const EVO_MORE = { large: c => c === 'Huge' ? 6 : 0, flight: c => c === 'magic' ? 2 : 0, 'weapon training': c => c === 'martial' ? 2 : 0, 'damage reduction': c => /10/.test(c) ? 2 : 0, disease: c => /demon fever|devil chills|slimy doom/.test(c) ? 2 : 0 };
/** The choice made for an evolution; "Ability Increase (Str)" typed as the name counts too. */
const evoChoice = r => r.c || (EVO_ASK[evoKey(r.n)] || ['', []])[1].find(o => lc(o) === lc(featParam(r.n))) || '';
/** The listed cost, with what its choice adds; Strength or Constitution of a Large or Huge eidolon costs double. */
function evoAutoCost(cls, r) {
  const k = evoKey(r.n), base = EVO_COST[petLike(cls)].get(k); if (base == null) return null;
  const c = evoChoice(r), big = k === 'ability increase' && (c === 'Str' || c === 'Con') && evoRows(cls).some(x => evoKey(x.n || '') === 'large');
  return base * (big ? 2 : 1) + (EVO_MORE[k] && evoAsk(cls, k) ? EVO_MORE[k](c) : 0);
}
const evoCostOf = (cls, r) => r.cost !== '' && r.cost != null ? +r.cost || 0 : evoAutoCost(cls, r);
const evoPool = (cls, n) => { const l = petLevel(cls, n); return Math.max(0, EVO[petLike(cls)].pool[l - 1] + petPoolBonus(cls, l) - evoAspect(cls, n).cost); };
/** The Aspect class feature: points of the pool the summoner takes for themselves. { most, points, cost: what the pool loses }. */
function evoAspect(cls, n) {
  const greater = n >= 18 && !replacedBy('greater aspect'), most = greater ? 6 : n >= 10 && !replacedBy('aspect') ? 2 : 0, points = Math.min(most, Math.max(0, +petSet(cls).aspect || 0));
  return { most, points, cost: greater ? Math.ceil(points / 2) : points };
}
/** An avian or tauric eidolon starts Small: Medium or larger costs 2 points (Cohorts and Companions). */
const evoSizeCost = cls => { const f = petForm(cls); return f && f.small && (petSet(cls).size === 'Medium' || evoRows(cls).some(r => evoKey(r.n || '') === 'large')) ? 2 : 0; };
const evoMaxAttacks = (cls, n) => Math.min(EVO_MAX_ATTACKS[petLevel(cls, n) - 1], ...petArchs(cls).map(a => a.maxAttacks || Infinity));
function evoSpent(cls) { return evoRows(cls).reduce((t, r) => t + (r.n ? evoCostOf(cls, r) || 0 : 0), evoSizeCost(cls)); }

function evoCard(cls, n) {
  const E = EVO[petLike(cls)]; if (!E || n < 1 || petGone(cls)) return '';
  const pool = evoPool(cls, n), spent = evoSpent(cls), rows = evoRows(cls), recs = COPT.get(E.grp) || [], c = (R.pets || {})[cls] || {}, bad = c.problems || { rows: {}, all: [] }, aspect = evoAspect(cls, n), size = evoSizeCost(cls);
  const listId = 'evo-' + E.grp;
  datalist(listId, listId + recs.length, () => recs.map(r => { const c = EVO_COST[petLike(cls)].get(evoKey(r.n)); return `<option value="${esc(r.n.replace(/\s*\((Ex|Su|Sp|Ex or Su)\)/g, ''))}" label="${c ? c + ' pt' + (c > 1 ? 's' : '') : ''}${r.min ? ' · from level ' + r.min : ''}"></option>`; }).join(''));
  let h = `<div class="card"><h2>Eidolon evolutions <span class="small mut">${esc(cls)} level ${n}: pool ${pool} points, at most ${evoMaxAttacks(cls, n)} natural attacks</span></h2>
    <div class="issue ${spent > pool ? 'bad' : spent === pool ? 'ok' : 'warn'}">${spent} of ${pool} evolution points spent${spent > pool ? ': that is more than the pool' : spent < pool ? ` (${pool - spent} left)` : ''}.</div>
    <table class="picks"><tr><th>Evolution</th><th>Choice</th><th class="n">Points</th><th>What it does</th><th></th></tr>`;
  rows.forEach((r, i) => {
    const rec = r.n ? recs.find(x => evoKey(x.n) === evoKey(r.n)) : null, auto = r.n ? evoAutoCost(cls, r) : null, ask = evoAsk(cls, evoKey(r.n || '')), why = bad.rows[i] || (rec && rec.min > petLevel(cls, n) && [`needs summoner level ${rec.min}`]) || [];
    h += `<tr><td><input list="${listId}" data-p="evo.${cls}.${i}.n" value="${esc(r.n || '')}" placeholder="Evolution…" style="width:220px"></td>
      <td>${ask ? sel(`evo.${cls}.${i}.c`, [['', ask[0] ? ask[0] + '…' : 'extra'], ...ask[1]], `aria-label="${esc(r.n)}: choice" style="max-width:150px"`) : ''}</td>
      <td class="n"><input type="number" min="0" data-p="evo.${cls}.${i}.cost" value="${esc(r.cost ?? '')}" placeholder="${auto ?? '?'}" style="width:60px" title="Empty = the listed cost, with what the choice adds. Type a number only to spend more on it."></td>
      <td class="small">${rec ? abilityFold(rec.n, rec.text, '', rec) : r.n ? '<span class="warn">not found in the reference files; type its cost</span>' : ''}${why.length ? ` <span class="warn">${esc(cap(why.join('; ')))}.</span>` : ''}</td>
      <td><button class="btn x" data-del="evo.${cls}" data-i="${i}" title="Remove">×</button></td></tr>`;
  });
  return h + `</table><div class="row"><button class="btn" data-act="evoAdd" data-cls="${esc(cls)}">Add evolution</button>${aspect.most ? ` <label>Aspect: points for yourself ${inp(`pet.${cls}.aspect`, 'number', `min="0" max="${aspect.most}" style="width:60px" placeholder="0" title="Up to ${aspect.most}. ${aspect.most > 2 ? 'The pool loses 1 point for every 2.' : 'The pool loses as many.'} Note the evolutions you give yourself under your own features."`)}</label>` : ''}</div>${bad.all.map(t => `<div class="issue warn">${esc(t)}</div>`).join('')}${size ? '<p class="small">2 points of the pool make this base form Medium.</p>' : ''}
    <p class="hint">Points come from each evolution's cost group (1 to 4 points). To take one again, add another row. The choice sets the price (Huge, magical flight, Strength of a Large eidolon); type the points only to spend extra, such as faster flight. The free evolutions of the base form${cls.includes('Unchained') ? ' and subtype' : ''} don't use the pool; list only the ones you buy.</p></div>`;
}
/* Feats of an eidolon or phantom: as many as its Hit Dice give (Eidolon and Phantom tables). Stored in C.petFeats[class] = [names]. */
/** The class whose eidolon or phantom rules apply: the class itself, or the one an archetype copies (as in PET_ARCH, 75-pet-calc.js). */
const petLike = cls => drakeOf(cls) ? 'Drake' : PETS[cls] ? cls : (Object.entries(PET_ARCH).find(([a, r]) => r.as && r.of === cls && hasArch(a)) || [0, { as: cls }])[1].as;
const PETS = { 'Summoner': 'eidolon', 'Summoner (Unchained)': 'eidolon', 'Spiritualist': 'phantom', 'Drake': 'drake' }; // Drake: a drake companion (75-drake.js)
const petHD = n => Math.min(n, 20) - Math.floor(Math.min(n, 20) / 4);
const petFeatCount = n => 1 + Math.floor((petHD(n) - 1) / 2);
/** Feats this eidolon or phantom has: by its Hit Dice, plus the Extra Feat evolution (bought, or given by the subtype). A synthesist's has none. */
const petFeatSlots = (cls, n) => petArchs(cls).some(a => a.bare) ? 0 : petFeatCount(petLevel(cls, n)) + (EVO[petLike(cls)] ? [...evoRows(cls).map(r => evoKey(r.n || '')), ...petLaterEvos(cls, petLevel(cls, n)).map(e => e.k)].filter(k => k === 'extra feat').length : fcbForCreature(/\bphantom\b/, cls).feats);
/** What was filled in by position (petFeats.Summoner.0): a list, whether the save has a list or { 0: ... }. */
const byPosition = o => Array.isArray(o) ? o : Object.entries(o || {}).reduce((l, [i, v]) => { l[+i] = v; return l; }, []);
const petFeats = (cls, n) => byPosition((C.petFeats || {})[cls]).slice(0, petFeatSlots(cls, n)).filter(Boolean);
function petFeatCard(cls, n) {
  const pet = PETS[petLike(cls)], count = pet && n >= 1 && !petGone(cls) ? petFeatSlots(cls, n) : 0; if (!count) return '';
  datalist('petFeatList', 'all', () => D.feats.map(f => `<option value="${esc(f.n)}"></option>`).join(''));
  return `<div class="card"><h2>${cap(pet)} feats <span class="small mut">${petHD(petLevel(cls, n))} Hit Dice: ${count} feats</span></h2>
    <div class="row">${Array.from({ length: count }, (_, i) => `<input list="petFeatList" data-p="petFeats.${cls}.${i}" value="${esc(((C.petFeats || {})[cls] || [])[i] || '')}" placeholder="Feat ${i + 1}…" style="width:230px" aria-label="${pet} feat ${i + 1}">`).join('')}</div>
    <p class="hint">The ${pet} must meet each feat's prerequisites itself; the builder doesn't check them.</p></div>`;
}
/** What the sheet says about an eidolon's evolutions and an eidolon's or phantom's feats: [[name, text]]. */
function petSheetRows(cls, n) {
  const pet = PETS[petLike(cls)]; if (!pet || petGone(cls)) return [];
  const evos = EVO[petLike(cls)] ? evoRows(cls).filter(r => r.n).map(r => esc(r.n + (r.c ? ` (${r.c})` : ''))) : [], feats = petFeats(cls, n).map(esc);
  return [...(evos.length ? [['<b>Evolutions</b>', evos.join(', ')]] : []), ...(feats.length ? [[`<b>${cap(pet)} feats</b>`, feats.join(', ')]] : [])];
}
function evoTodo(cls, n) {
  const pet = PETS[petLike(cls)]; if (!pet || n < 1 || petGone(cls)) return [];
  const count = petFeatSlots(cls, n), have = petFeats(cls, n).length;
  return [...evoPointsTodo(cls, n), ...(count ? [{ tab: 'class', t: `${cls}: ${pet} feats (${have} of ${count})`, done: have === count, focus: `[data-p="petFeats.${CSS.escape(cls)}.${have}"]` }] : []), ...petTodo(cls, n)];
}
function evoPointsTodo(cls, n) {
  if (!EVO[petLike(cls)]) return [];
  const pool = evoPool(cls, n), spent = evoSpent(cls);
  return [{ tab: 'class', t: `${cls}: eidolon evolutions (${spent} of ${pool} points)`, done: spent === pool }];
}
function evoOpen(cls, n, O) {
  if (!EVO[petLike(cls)] || n < 1 || petGone(cls)) return; const pool = evoPool(cls, n), spent = evoSpent(cls);
  if (spent > pool) O.push({ id: 'evo:' + cls, label: 'CHECK', bad: true, title: `Eidolon evolutions: ${spent} points for a pool of ${pool}`, body: 'Remove an evolution on the Class tab, or check the points typed in.' });
  const c = R && R.pets && R.pets[cls], P = c && c.problems, names = P ? [...Object.entries(P.rows).map(([i, t]) => `${(evoRows(cls)[i] || {}).n}: ${t.join('; ')}`), ...P.all] : [];
  if (names.length) O.push({ id: 'evoneeds:' + cls, label: 'CHECK', bad: true, title: 'Eidolon evolutions that don\'t fit', body: esc(names.join('. ')) });
  petOpen(cls, O); // 75-pet-view.js
}
document.addEventListener('click', e => {
  const t = e.target.closest('[data-act="evoAdd"]'); if (!t) return;
  e.preventDefault(); evoRows(t.dataset.cls).push({ n: '', c: '', cost: '' }); render();
  setTimeout(() => { const all = document.querySelectorAll(`[data-p^="evo.${CSS.escape(t.dataset.cls)}."][list]`); if (all.length) all[all.length - 1].focus(); }, 0);
});
