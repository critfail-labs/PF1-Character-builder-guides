/* ---------- obediences and divine boons ----------
   A character with an obedience feat (Deific, Celestial, Demonic, Fey, Fiendish or Monitor Obedience) or a prestige class
   that performs one gets the obedience of the deity typed in C.deity, and its three boons: at 12, 16 and 20 Hit Dice, or
   earlier from the prestige class. The deity's text holds the obedience, then each list of boons under "== feat: kind".
   C.boons = { kind (whose boons: 'Exalted'...), rite (which obedience, where gods read the same), off (today's obedience not performed) }.
   What the text always adds (readBonuses, 21-read-bonuses.js) is in the numbers; the boons are listed with the class
   features under the name OBEY, so the sheet, the daily uses and every export show them. */
const OBEY = 'Obedience';
const OBEY_FEATS = ['Deific Obedience', 'Celestial Obedience', 'Demonic Obedience', 'Fey Obedience', 'Fiendish Obedience', 'Monitor Obedience'];
/** Prestige classes that give the boons: the levels that do, and whose boons they are (none: the player's choice). */
const OBEY_CLASSES = {
  'Evangelist': { at: [3, 6, 9], kind: 'Evangelist' }, 'Exalted': { at: [3, 6, 9], kind: 'Exalted' }, 'Sentinel': { at: [3, 6, 9], kind: 'Sentinel' },
  'Mystery Cultist': { at: [3, 6, 9], kind: 'Mystery Cultist' }, 'Feysworn': { at: [3, 6, 9], kind: 'Feysworn' }, 'Proctor': { at: [3, 6, 9] },
  'Demoniac': { at: [3, 6, 9] }, 'Diabolist': { at: [3, 6, 9] }, 'Souldrinker': { at: [3, 6, 9] }, 'Crimson Templar': { at: [4, 7, 10] },
};
const obeyClass = () => heldClasses().map(([c, n]) => OBEY_CLASSES[c] && Object.assign({ cls: c, n }, OBEY_CLASSES[c])).find(Boolean) || null;
const obeyFeat = () => OBEY_FEATS.find(hasFeat) || '';
const boonPick = () => C.boons || {};
/** The deity's obedience and boon lists: { rite, rites, lists: [{ feat, kind, boons: [text] }] }, or null. rites: the first
    line of each obedience, where several deities read the same (C.boons.rite: which one). */
function obedienceOf(d = deityRec()) {
  if (!d || !d.text) return null;
  const all = d.text.split('\n=== \n'), [rite, ...parts] = (all[boonPick().rite || 0] || all[0]).split(/\n?^== /m);
  return { rite: rite.trim(), rites: all.map(t => t.split('\n')[0]), lists: parts.map(p => { const [head, ...boons] = p.split('\n'), [feat, kind] = head.split(/: ?/); return { feat, kind: kind || '', boons: boons.map(b => b.replace(/^\d: /, '')) }; }) };
}
const boonListName = l => l.kind ? `${l.kind} (${l.feat})` : l.feat;
/** What the character has: { o, list, count, next }; null without an obedience feat or class, or without a known deity. */
function obedienceHeld() {
  const pc = obeyClass(), feat = obeyFeat(); if (!pc && !feat) return null;
  const o = obedienceOf(); if (!o) return null;
  const hd = C.level + (hasFeat('Diverse Obedience') ? 2 : 0), byHd = feat ? [12, 16, 20].filter(l => hd >= l).length : 0, byClass = pc ? pc.at.filter(l => pc.n >= l).length : 0;
  const pick = k => o.lists.find(l => l.kind === k), list = o.lists.find(l => boonListName(l) === boonPick().kind) || (pc && pc.kind && pick(pc.kind)) || o.lists.find(l => l.feat === feat && (!l.kind || l.kind === 'Exalted')) || o.lists.find(l => l.feat === feat) || pick('Exalted') || o.lists[0] || null;
  return { o, list, count: Math.max(byHd, byClass) };
}
/** "sacred or profane": sacred for good characters, profane for evil ones; the others choose, and sacred is assumed. */
const boonType = t => t.replace(/\b(sacred or profane|profane or sacred)\b/g, String(C.alignment || '').endsWith('E') ? 'profane' : 'sacred');
const splitBoon = b => { const m = /^(.{3,70}?) \((Ex|Su|Sp)\)\s*(.*)$/s.exec(b); return m && m[3] && !/^\d+\/day$/.test(m[3]) ? { n: `${m[1]} (${m[2]})`, text: m[3] } : { n: cap(b.replace(/ \((Ex|Su|Sp)\) \d+\/day$/, '')), text: b }; };
/** The obedience and the boons gained, shaped like the class features of sheetFeatures (78-sheet.js). */
function obedienceFeatures() {
  const h = obedienceHeld(); if (!h) return [];
  const row = (n, text, l) => ({ n, cls: OBEY, n0: l, l, last: l, rep: null, note: '', text: boonType(text) });
  return [row('Obedience to your god', h.o.rite, 1), ...(h.list ? h.list.boons.slice(0, h.count).map((b, i) => { const x = splitBoon(b); return row(x.n, x.text, i + 1); }) : [])];
}
const obedienceText = name => (obedienceFeatures().find(f => lc(f.n) === lc(name)) || {}).text || '';
/** What the obedience and the boons always add, as effects (allEffects, 30-calc.js). */
const obedienceEffects = () => boonPick().off ? [] : obedienceFeatures().flatMap(f => [...readBonuses(f.text), ...readDefenses(f.text)].flatMap(s => parseEffects(s, f.n)));
function obedienceCard() {
  const pc = obeyClass(), feat = obeyFeat(); if (!pc && !feat) return '';
  const d = deityRec(), h = obedienceHeld(), why = pc ? pc.cls : feat, says = f => `<details class="small"><summary><b>${esc(f.n)}</b></summary><p>${esc(f.text)}</p></details>`;
  const later = h && h.list ? h.list.boons.slice(h.count).map(b => esc(splitBoon(b).n)) : [];
  return `<div class="card" id="obedience"><h2>Obedience and divine boons <span class="small mut">(${esc(why)})</span></h2><div class="row"><label>Deity ${deityInput()}</label>
   ${h && h.o.rites.length > 1 ? `<label>Obedience ${sel('boons.rite', h.o.rites.map((t, i) => [i || '', briefText(t, 70)]))}</label>` : ''}
   ${h && h.o.lists.length > 1 ? `<label>Boons ${sel('boons.kind', [['', h.list ? `${boonListName(h.list)}: usual for you` : '—'], ...h.o.lists.map(l => [boonListName(l), boonListName(l)])])}</label>` : ''}
   ${h ? `<label><input type="checkbox" data-p="boons.off" ${boonPick().off ? 'checked' : ''}> Obedience not performed today</label>` : ''}</div>
   ${!C.deity ? '<p class="issue small">Choose the god you serve to see its obedience and boons.</p>' : !d ? '<p class="hint">The builder doesn\'t know this deity, so its obedience is up to you and your GM.</p>' : !h ? `<p class="hint">No obedience was published for this god.</p>` : `${obedienceFeatures().map(says).join('')}
   ${later.length ? `<p class="small mut">Later: ${later.join(', ')}. Boons come at 12, 16 and 20 Hit Dice from the feat${pc ? `, or at ${esc(pc.cls)} level ${pc.at.join(', ')}` : ', or earlier from a prestige class'}.</p>` : ''}
   <p class="hint">Bonuses that always count are in your numbers, and those with a condition are listed beside them.</p>`}</div>`;
}
