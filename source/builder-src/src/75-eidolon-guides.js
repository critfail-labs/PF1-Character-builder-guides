/* ---------- eidolon guides: the row for guideCards() (75-companion-guides.js) ----------
   A ready build names its creature as "Demon Quadruped" (unchained) or "Quadruped" and brings, besides feats and ability raises,
   "pick" lines [level, field, value]:
     evo    an evolution bought from that level on, "Reach: bite" with its choice; drop takes one back out (evolutions are chosen anew at every level)
     free   what the subtype lets the summoner choose, "12: Str" (the id of petFreeChoices)
     skill  a skill kept at full ranks     size, element, plant, weapon ("Greatsword")     points  its share of Aspect
   Name, gear, other effects and the weapon's enhancement stay as they are. */
const eidolonClass = R => Object.keys((R && R.pets) || {}).find(k => PETS[petLike(k)] === 'eidolon') || (heldClasses().find(([c]) => PETS[petLike(c)] === 'eidolon') || [])[0];
/** "Reach: bite" -> { n: 'Reach', c: 'bite', cost: '' }; "Breath Weapon: fire +1" pays 1 point more than listed. */
function evoFromText(cls, text) {
  const [, n, c = '', more] = /^([^:+]+?)(?:: ([^+]+?))?(?: \+(\d+))?$/.exec(text) || [, text], row = { n, c, cost: '' };
  if (more) row.cost = String((evoAutoCost(cls, row) || 0) + +more); return row;
}
/** The evolutions of a build at a level. */
function buildEvos(b, cls, level) {
  const rows = []; for (const [l, f, v] of b.picks || []) if (l <= level) { if (f === 'evo') rows.push(evoFromText(cls, v)); else if (f === 'drop') { const d = evoFromText(cls, v), i = rows.findIndex(r => r.n === d.n && (!d.c || r.c === d.c)); if (i >= 0) rows.splice(i, 1); } } return rows;
}
/** "a, b, c" of the evolutions, two of a kind as "2 × Claws". */
const evoList = rows => [...rows.reduce((m, r) => { const t = r.n + (r.c && r.c !== r.n ? ` (${r.c})` : ''); return m.set(t, (m.get(t) || 0) + 1); }, new Map())].map(([t, n]) => esc(n > 1 ? `${n} × ${t}` : t)).join(', ');
/** For the guide's page: what it owns at every level where that changes, and the choices that stay. */
function eidolonPicksText(b) {
  const of = f => b.picks.filter(p => p[1] === f).map(p => p[2]), at = [...new Set(b.picks.filter(p => p[1] === 'evo' || p[1] === 'drop').map(p => p[0]))].sort((x, y) => x - y), cls = b.on.includes(' ') ? 'Summoner (Unchained)' : 'Summoner';
  const stay = [['Weapon', of('weapon')], ['Size', of('size')], ['Element', of('element')], ['Skills', of('skill')], ['Free choices', of('free').map(t => t.replace(/^(\d+)\w*: /, 'level $1 '))]].filter(x => x[1].length);
  return `${stay.map(([n, l]) => ` <b>${n}:</b> ${esc(l.join(', '))}.`).join('')}<br><b>Evolutions, chosen anew at each of these levels:</b> ${at.map((l, i) => `<br><b>${l}${i + 1 < at.length ? at[i + 1] - 1 > l ? `–${at[i + 1] - 1}` : '' : l < 20 ? '–20' : ''}:</b> ${evoList(buildEvos(b, cls, l))}`).join('')}`;
}
/** Every roll on its own: a weapon's second and third attack count too. */
const eidolonRolls = c => c.attacks.flatMap(a => a.its ? a.its.map(atk => ({ ...a, atk })) : [a]);
GUIDE_KINDS.eidolon = {
  word: 'eidolon',
  level: R => { const cls = eidolonClass(R); return cls && !petGone(cls) ? petLevel(cls, levelsIn(cls)) : 0; },
  now: () => { const cls = eidolonClass(R); return [(petSubtype(cls) || {}).n, (petForm(cls) || {}).n].filter(Boolean).join(' '); },
  may: b => { const [sub, form] = b.on.split(' '), cls = eidolonClass(R), uc = petLike(cls) === 'Summoner (Unchained)', A = petArchs(cls); if (uc !== !!form || A.some(a => a.bare || a.unarmed || a.form) || petWantsPlant(cls)) return false;
    const rec = uc && optionNamed('eidolon-unchained-subtypes', sub); return !uc || (!!rec && eidolonSubtypeFits(rec)); },
  state: () => { const cls = eidolonClass(R); return JSON.parse(JSON.stringify({ cls, choices: (C.choices || {})[cls] || {}, evo: evoRows(cls), pet: petSet(cls), feats: byPosition((C.petFeats || {})[cls]) })); },
  put: v => { C.choices = { ...C.choices, [v.cls]: v.choices }; C.evo = { ...C.evo, [v.cls]: v.evo }; C.pet = { ...C.pet, [v.cls]: v.pet }; C.petFeats = { ...C.petFeats, [v.cls]: v.feats }; },
  make: (b, level, was) => {
    const { cls } = was, uc = petLike(cls) === 'Summoner (Unchained)', parts = b.on.split(' '), form = parts.pop(), of = f => (b.picks || []).filter(p => p[0] <= level && p[1] === f).map(p => p[2]), one = f => of(f).pop() || '';
    const free = Object.fromEntries(of('free').map(t => t.split(': '))), pet = { ...was.pet, size: one('size'), element: one('element'), plant: one('plant'), aspect: +one('points') || '', free, incs: Object.fromEntries(Object.entries(b.raises).filter(([l]) => +l <= level)), skills: of('skill'), weapon: one('weapon') ? { ...(was.pet || {}).weapon, n: one('weapon') } : {} };
    return { cls, choices: { ...was.choices, ...(uc ? { sub: { 1: parts[0] } } : {}), form: { 1: uc ? `${form} (Unchained)` : form } }, evo: buildEvos(b, cls, level), pet, feats: guideFeats(b, level) };
  },
  calc: R => { const cls = eidolonClass(R); return eidolonCalc(R, cls, levelsIn(cls)); },
  rows: (c, foe) => c.none ? [] : [['Evolutions', esc(evoRows(c.cls).filter(r => r.n).map(r => r.n + (r.c && r.c !== r.n ? ` (${r.c})` : '')).join(', '))], ['Attacks', compAttackText(c)], [`Full attack against AC ${foe[0]}`, fullAttackAverage(eidolonRolls(c), foe[0]).toFixed(1) + ' damage'], ['AC / hit points', `${c.ac.total} / ${c.hp.total}`],
    ['Fort / Ref / Will', ['fort', 'ref', 'will'].map(k => sgn(c.save[k].total)).join(' / ')], ['Speed', esc(c.speed)], ['Skills', (c.skills || []).map(s => `${esc(s.n)} ${sgn(s.total)}`).join(', ') || 'none chosen']],
  picksText: eidolonPicksText,
};
