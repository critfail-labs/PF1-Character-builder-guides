/* ---------- Summoner eidolon evolutions (Class tab, under the summoner's class choices) ----------
   The evolution pool by summoner level and each evolution's cost (Archives of Nethys: Eidolon and Eidolon (Unchained)
   tables, SummonerEvolutions.aspx, SummonerUCEvolutions.aspx, read 2026-12-21). The player lists the evolutions bought
   with the pool; the card adds up the points and warns past the pool or below an evolution's minimum level.
   Stored in C.evo[class] = [{ n, cost }] ("cost" empty = the listed cost; typed for repeat or variable costs). */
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
const evoCostOf = (cls, r) => r.cost !== '' && r.cost != null ? +r.cost || 0 : EVO_COST[cls].get(evoKey(r.n)) ?? null;
const evoPool = (cls, n) => EVO[cls].pool[Math.min(n, 20) - 1];
function evoSpent(cls) { return evoRows(cls).reduce((t, r) => t + (r.n ? evoCostOf(cls, r) || 0 : 0), 0); }

function evoCard(cls, n) {
  const E = EVO[cls]; if (!E || n < 1) return '';
  const pool = evoPool(cls, n), spent = evoSpent(cls), rows = evoRows(cls), recs = COPT.get(E.grp) || [];
  const listId = 'evo-' + E.grp;
  datalist(listId, listId + recs.length, () => recs.map(r => { const c = EVO_COST[cls].get(evoKey(r.n)); return `<option value="${esc(r.n.replace(/\s*\((Ex|Su|Sp|Ex or Su)\)/g, ''))}" label="${c ? c + ' pt' + (c > 1 ? 's' : '') : ''}${r.min ? ' · from level ' + r.min : ''}"></option>`; }).join(''));
  let h = `<div class="card"><h2>Eidolon evolutions <span class="small mut">${esc(cls)} level ${n}: pool ${pool} points, at most ${EVO_MAX_ATTACKS[Math.min(n, 20) - 1]} natural attacks</span></h2>
    <div class="issue ${spent > pool ? 'bad' : spent === pool ? 'ok' : 'warn'}">${spent} of ${pool} evolution points spent${spent > pool ? ': that is more than the pool' : spent < pool ? ` (${pool - spent} left)` : ''}.</div>
    <table><tr><th>Evolution</th><th class="n">Points</th><th>What it does</th><th></th></tr>`;
  rows.forEach((r, i) => {
    const rec = r.n ? recs.find(x => evoKey(x.n) === evoKey(r.n)) : null, auto = EVO_COST[cls].get(evoKey(r.n || ''));
    const low = rec && rec.min && rec.min > n;
    h += `<tr><td><input list="${listId}" data-p="evo.${cls}.${i}.n" value="${esc(r.n || '')}" placeholder="Evolution…" style="width:220px"></td>
      <td class="n"><input type="number" min="0" data-p="evo.${cls}.${i}.cost" value="${esc(r.cost ?? '')}" placeholder="${auto ?? '?'}" style="width:60px" title="Empty = the listed cost. Type a number for repeats or variable costs."></td>
      <td class="small">${rec ? `<a class="rl" data-copt="${esc(E.grp + '|' + rec.n)}">${esc(rec.n)}</a>: ${esc(briefText(String(rec.text || '').replace(/^Source:?[^\n]*\n+/, ''), 160))}` : r.n ? '<span class="warn">not found in the reference files; type its cost</span>' : ''}${low ? ` <span class="warn">needs ${esc(cls)} level ${rec.min}</span>` : ''}</td>
      <td><button class="btn x" data-del="evo.${cls}" data-i="${i}" title="Remove">×</button></td></tr>`;
  });
  return h + `</table><div class="row"><button class="btn" data-act="evoAdd" data-cls="${esc(cls)}">Add evolution</button></div>
    <p class="hint">Points come from each evolution's cost group (1 to 4 points). Some can be taken again or cost more for more (Ability Increase, Limbs, Large to Huge): type the points for those. The free evolutions of the base form${cls.includes('Unchained') ? ' and subtype' : ''} don't use the pool; list only the ones you buy.</p></div>`;
}
function evoTodo(cls, n) {
  if (!EVO[cls] || n < 1) return [];
  const pool = evoPool(cls, n), spent = evoSpent(cls);
  return [{ tab: 'class', t: `${cls}: eidolon evolutions (${spent} of ${pool} points)`, done: spent === pool }];
}
function evoOpen(cls, n, O) {
  if (!EVO[cls] || n < 1) return; const pool = evoPool(cls, n), spent = evoSpent(cls);
  if (spent > pool) O.push({ id: 'evo:' + cls, label: 'CHECK', bad: true, title: `Eidolon evolutions: ${spent} points for a pool of ${pool}`, body: 'Remove an evolution on the Class tab, or check the points typed in.' });
}
document.addEventListener('click', e => {
  const t = e.target.closest('[data-act="evoAdd"]'); if (!t) return;
  e.preventDefault(); evoRows(t.dataset.cls).push({ n: '', cost: '' }); render();
  setTimeout(() => { const all = document.querySelectorAll(`[data-p^="evo.${CSS.escape(t.dataset.cls)}."][list]`); if (all.length) all[all.length - 1].focus(); }, 0);
});
