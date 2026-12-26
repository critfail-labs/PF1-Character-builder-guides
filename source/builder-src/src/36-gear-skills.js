/* ---------- skills an Intelligence item is trained in ----------
   A headband of vast intelligence has one skill for every +2 it gives and counts as ranks equal to the wearer's Hit Dice in each
   (Ultimate Equipment pg. 251). They don't add to the ranks the character already has. Other items work the same way.
     SKILL_ITEMS   the wearer picks the skills; only: those it may be
     FIXED_SKILLS  the item says which ones, in the order in which a better bonus adds them ({ bonus: [...] } when they change)
   The picks are kept in C.headband, once for the character: Intelligence bonuses from two items don't add up, so the item with
   the most skills counts. The Gear tab (under the item) and the Skills tab show the same boxes. */
const SKILL_ITEMS = [
  { re: /headband of (?:vast intelligence|mental prowess|mental superiority|mental resilience|sealed thoughts)/i },
  { re: /headband of ponderous recollection/i, only: n => /^Knowledge/.test(n) },
];
const FIXED_SKILLS = [
  [/^crown of infernal majesty/i, ['Intimidate', 'Knowledge (planes)', 'Sense Motive']], [/^hidden name 19 of irrisen/i, ['Knowledge (local)', 'Sense Motive']],
  [/^hidden name 215 crown/i, ['Knowledge (history)', 'Knowledge (nobility)']], [/^scintillating garment/i, ['Escape Artist', 'Fly', 'Use Magic Device']],
  [/^mask of the forgotten pharaoh/i, ['Knowledge (nobility)', 'Knowledge (history)', 'Knowledge (religion)']], [/^emerald wedge .*ioun stone/i, ['Use Magic Device']],
  [/^carved king's band/i, { 2: ['Perception'], 4: ['Knowledge (history)', 'Spellcraft'], 6: ['Knowledge (history)', 'Sense Motive', 'Spellcraft'] }],
];
/** The Intelligence bonus of a gear row: what its effects say; the +N of its name when they name no mental ability at all. */
function gearIntBonus(g) {
  const mind = parseEffects(g.effects).filter(e => MIND.includes(e.t) && e.v > 0); if (mind.length) return Math.max(0, ...mind.filter(e => e.t === 'Int').map(e => e.v));
  const m = /\+(\d+)/.exec(g.item || ''); return m ? +m[1] : 2;
}
/** How many skills a gear row lets its wearer pick; 0 for an item without any. */
const gearSkillCount = g => !g.off && !g.forComp && SKILL_ITEMS.some(x => x.re.test(g.item || '')) ? Math.min(3, Math.floor(gearIntBonus(g) / 2)) : 0;
/** The item whose picks count: { g, n, only }, or null. */
function skillItem() {
  let best = null; for (const g of C.gear) { const n = gearSkillCount(g); if (n && (!best || n > best.n)) best = { g, n, only: (SKILL_ITEMS.find(x => x.re.test(g.item)) || {}).only }; }
  return best;
}
const skillItemPicks = () => (C.headband || []).filter(Boolean);
/** The skills with ranks from an item: the picks that count, then those an item brings by itself. */
function itemSkills() {
  const it = skillItem(), out = new Set(it ? skillItemPicks().slice(0, it.n) : []);
  for (const g of C.gear) { if (g.off || g.forComp) continue; const f = FIXED_SKILLS.find(([re]) => re.test(g.item || '')); if (!f) continue; const b = parseEffects(g.effects).filter(e => e.t === 'Int').reduce((t, e) => Math.max(t, e.v || 0), 0);
    for (const n of Array.isArray(f[1]) ? f[1].slice(0, b / 2) : f[1][b] || []) out.add(n); }
  return [...out];
}
function pickItemSkill(i, n) { const l = skillItemPicks(); l[i] = n; C.headband = [...new Set(l.filter(Boolean))]; }
/** The open picks, filled with the first skills of the list that have no ranks yet; returns those added. */
function fillItemSkills(order) {
  const it = skillItem(), added = []; if (!it) return added; const names = new Set(allSkillNames());
  for (const n of order) { if (skillItemPicks().length >= it.n) break; if (names.has(n) && !ranksIn(n) && !skillItemPicks().includes(n) && (!it.only || it.only(n))) { pickItemSkill(skillItemPicks().length, n); added.push(n); } }
  return added;
}
/** The boxes, for the Gear and the Skills tab. */
function itemSkillBoxes(it) {
  const picks = skillItemPicks(), used = picks.slice(0, it.n), extra = picks.slice(it.n), names = allSkillNames().filter(n => !it.only || it.only(n)), wasted = used.filter(n => ranksIn(n));
  const box = i => { const now = used[i] || '', list = names.filter(n => n === now || !used.includes(n)); if (now && !list.includes(now)) list.unshift(now);
    return `<select data-hskill="${i}" class="${now ? '' : 'warn'}" aria-label="Headband skill ${i + 1}"><option value="">choose a skill</option>${list.map(n => `<option${n === now ? ' selected' : ''}>${esc(n)}</option>`).join('')}</select>`; };
  return `${Array.from({ length: it.n }, (_, i) => box(i)).join(' ')}${wasted.length ? `<div class="warn">You also spent ranks of your own on ${esc(wasted.join(', '))}. The two don't add up, so those ranks can go elsewhere.</div>` : ''}${extra.length ? `<div class="mut">Not counted: ${esc(extra.join(', '))}. This item has ${it.n} skill${it.n > 1 ? 's' : ''}.</div>` : ''}`;
}
/** Under the item on the Gear tab. */
function gearSkillPicks(g) {
  if (!gearSkillCount(g)) return ''; const it = skillItem();
  return `<div class="small">${it.g === g ? `skills it gives you (${R.L} ranks each): ${itemSkillBoxes(it)}` : `Its skills don't count while you wear ${esc(it.g.item)}.`}</div>`;
}
/** The card on the Skills tab: there while an item gives skills, or while picks are kept without one. */
function itemSkillCard() {
  const it = skillItem(), own = itemSkills().filter(n => !it || !skillItemPicks().slice(0, it.n).includes(n)); if (!it && !own.length) return '';
  return `<div class="card"><h2>Headband skills</h2><p class="small">An item that raises Intelligence has one skill for every +2. In each you have ranks equal to your level (${R.L}), without spending any. They don't add to ranks of your own.</p>${it ? `<p class="small">${esc(it.g.item)}: ${itemSkillBoxes(it)}</p>` : ''}${own.length ? `<p class="small">Given by your gear: ${esc(own.join(', '))}.</p>` : ''}</div>`;
}
/** The reminder on the Gear step. */
function itemSkillTodo() {
  const it = skillItem(); if (!it) return []; const open = it.n - Math.min(it.n, skillItemPicks().length);
  return [{ t: open ? `Choose ${open === 1 && it.n === 1 ? 'the skill' : `${open} skill${open > 1 ? 's' : ''}`} your ${it.g.item} gives` : 'Headband skills chosen', done: !open, focus: `[data-hskill="${it.n - open}"]` }];
}
