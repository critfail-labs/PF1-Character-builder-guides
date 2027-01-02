/* ---------- abilities to use: the block on the sheet and in Play ----------
   Everything a character can choose to do besides attacks and spells, each thing once, in one place and with what it does:
     Every day          class features, picks, feats, traits, race and extra powers with so many uses a day, boxes to tick
     From your gear     items with uses per day, the same way
     Hero points        what a point buys, with the points themselves (sheet only: Play has a card for it, 74-soul-view.js)
     Any time           what has no count: at will, or always on
   A row: name, where it is from and the action it takes | boxes and how many are left | what it does. A long text shows its first
   lines and opens in place (details.abil, remembered in ABIL_OPEN, 65-ui-kit.js). On paper the character's own extra powers print
   in full, since no rulebook has them.
   The counts come from resourcesOf (82-resources.js) and nowhere else; abilitiesShown() tells the list of class features below
   (sheetSpecial, 78-sheet.js) what stands here already. */
const AB_WHOLE = 200, AB_BRIEF = 130, AB_ROW = 15; // a text up to the first length stands there whole, a longer one is cut to the second; more boxes than AB_ROW get a line of their own

/* ----- what a row says ----- */
const featureOwnText = f => (f.arch && archFeatureText(f.arch, f.archName || f.n)) || featureText(f.cls, f.n);
const bareName = n => lc(S(n).replace(/\s*\(.*\)$/, ''));
/** The class feature a row of resourcesOf counts. */
const featureOfRow = (r, feats) => /^(fe|tr|ra|it|cp):/.test(r.key) ? null : feats.find(f => !f.rep && (!r.cls || f.cls === r.cls) && featKey(f.n) === (r.f || featKey(r.n)));
const pickOfRow = (r, picks) => /^(fe|tr|ra|it|cp):/.test(r.key) ? null : picks.find(p => p.rec && (!r.cls || p.cls === r.cls) && bareName(p.n) === bareName(r.n));
/** Rules text and origin of a row: { text, from }. */
function abilityOfRow(r, feats, picks) {
  const k = r.key;
  if (k.startsWith('fe:')) return { text: ownText((findFeat(r.n) || {}).text), from: 'Feat' };
  if (k.startsWith('tr:')) return { text: (TRAIT.get(lc(r.n)) || {}).text, from: 'Trait' };
  if (k.startsWith('ra:')) return { text: (racialTexts().find(([n]) => bareName(n) === bareName(r.n)) || [])[1], from: 'Racial trait' };
  if (r.item) return { text: r.text, from: r.n === r.item ? '' : r.item, n: r.n === r.item ? r.n : cap(r.n.slice(r.item.length + 2)) };
  const f = featureOfRow(r, feats), p = f ? null : pickOfRow(r, picks);
  if (f) return { text: r.text || featureOwnText(f), from: featureFrom(f) };
  if (p) return { text: r.text || ownText(p.rec.text), from: `${p.label}, ${p.cls}` };
  return { text: r.text || (r.cls ? featureText(r.cls, r.n) : ''), from: r.cls ? r.cls + (r.lvl ? ' ' + r.lvl : '') : '' };
}
const featureFrom = f => `${f.cls === VMC ? `${vmcClass()} (variant multiclass)` : f.cls} ${f.n0}${f.arch ? `, ${f.arch}` : ''}`;
/** "Ritual power (innocence)\n\nyou may..." -> the first line is what kind of power it is, not what it does: [kind, text]. */
function powerKind(text) { const m = /^([^\n.:]{2,48})\n\s*\n([\s\S]+)$/.exec(S(text).trim()); return m ? [m[1].trim(), m[2]] : ['', S(text)]; }
/** A rules text without its own heading ("Smite Evil (Su): Once per day...", "Orisons: Druids can..."), as a sentence. */
const noHeading = t => { const s = ruleBody(t).replace(/^[A-Z][^\n:.]{1,60}? \((?:Ex|Su|Sp|Ps)[^)\n]*\):\s*|^[A-Z][a-z']+(?: [\w']+){0,3}: (?=[A-Z])/, ''); return s && cap(s); };
/** The action it takes, when the text names a single one: a performance starts with a standard action and goes on with a free one, so that says nothing here. */
function oneAction(text) {
  const all = new Set([...S(text).matchAll(/\b(?:as|is|with|takes|requires|costs) an? (?:\w+ )?(immediate|swift|free|move|standard|full-round) action/gi)].map(m => lc(m[1])));
  return all.size === 1 ? [...all][0] : '';
}
/** What it does. key: remembers that it is open; print: the whole text goes on paper. */
function whatHtml(key, text, { print = false, whole = AB_WHOLE, brief = AB_BRIEF } = {}) {
  const t = noHeading(text); if (!t) return '';
  if (t.length <= whole) return `<span class="powtext">${esc(t.replace(/\n\s*\n/g, '\n'))}</span>`;
  return `<details class="abmore${print ? ' abprint' : ''}" data-abil="${esc('use:' + key)}"${ABIL_OPEN.has('use:' + key) ? ' open' : ''}><summary><span class="abbrief">${esc(briefText(t, brief))}</span></summary><div class="powtext">${esc(t.replace(/\n\s*\n/g, '\n'))}</div></details>`;
}
/** Boxes to tick, in fives, and what is left of them. */
function usesHtml(r) {
  if (r.unit === 'feet') return `<span class="ableft">${r.v} feet${r.day === false ? '' : ' a day'}</span><span class="ableft">used ______</span>`;
  const used = Math.min(r.v, +(C.used[r.key] || 0)), unit = r.unit === 'times' ? '' : ' ' + (r.v === 1 ? r.unit.replace(/s$/, '') : r.unit);
  const boxes = Array.from({ length: r.v }, (_, i) => `<span class="box ${i < used ? 'used' : ''}" data-box="${esc(r.key)}" data-i="${i}"></span>`), fives = [];
  while (boxes.length) fives.push(`<span class="five">${boxes.splice(0, 5).join('')}</span>`);
  return `<span class="abboxes">${fives.join('')}</span><span class="ableft">${used ? `${r.v - used} of ${r.v}${unit} left` : r.v === 1 && !unit ? (r.day === false ? 'once' : 'once a day') : `${r.v}${unit}${r.day === false ? '' : ' a day'}`}</span>`;
}
/** One row. o: { n, from, text, uses (html), notes: [words], key, more (html under the text), cls, print, kind (house rule mark) } */
function abilityRow(o, opt) {
  const act = oneAction(o.text), notes = (o.notes || []).filter(Boolean);
  return `<div class="abu huse${o.cls ? ' ' + o.cls : ''}"><div class="abn"><b>${esc(o.n)}</b>${o.house ? ' <span class="pill p-house">HOUSE RULE</span>' : ''}<span class="abfrom">${[o.from && esc(o.from), act && `<i>${esc(act)} action</i>`].filter(Boolean).join(' · ')}</span></div><div class="abc">${o.uses || ''}</div><div class="abw">${notes.length ? `<div class="abnote">${esc(notes.join('; '))}</div>` : ''}${whatHtml(o.key, o.text, Object.assign({ print: o.print }, opt))}${o.more || ''}</div></div>`;
}

/* ----- the groups ----- */
const spendButton = p => p.cost && heroOn() ? `<button type="button" class="btn small noprint" data-hero="use" data-id="${esc(powerKey(p))}" ${heroHeld() < p.cost ? 'disabled title="Not enough hero points"' : ''}>Use one and spend ${p.cost === 1 ? 'the point' : p.cost + ' points'}</button>` : '';
/** What is counted, as rows: class first, then what was gained at the table, race, feats and traits; gear by itself. */
function countedRows(R, opt) {
  const feats = sheetFeatures(), picks = choicePicks(), order = r => /^cp:/.test(r.key) ? 1 : /^ra:/.test(r.key) ? 2 : /^(fe|tr):/.test(r.key) ? 3 : 0, day = [], gear = [];
  for (const r of resourcesOf(R).filter(r => !r.own).sort((a, b) => order(a) - order(b))) {
    const p = r.key.startsWith('cp:') && powersHeld().find(p => powerKey(p) === r.key), [kind, body] = p ? powerKind(p.text) : ['', ''], a = p ? { text: body, from: kind || POWER_TYPE } : abilityOfRow(r, feats, picks);
    (r.item ? gear : day).push(abilityRow({ key: r.key, n: a.n || r.n, from: a.from, text: a.text, house: r.house, uses: usesHtml(r), notes: [r.note, p && powerBonusText(p)], print: !!p, more: p ? spendButton(p) + powSwitchBtn(p) : r.item ? recallHtml(r.key, R) : '', cls: [+(C.used[r.key] || 0) >= r.v && 'spent', r.v > AB_ROW && r.unit !== 'feet' && 'many'].filter(Boolean).join(' ') }, opt));
  }
  return { day, gear };
}
/** What has no count: at will, always on. */
const freeRows = opt => soulLikes().filter(s => !s.cost).map(s => { const p = powersHeld().find(p => p.n === s.n && !powerDaily(p) && !p.cost), [kind, body] = powerKind(p ? p.text : s.t);
  return abilityRow({ key: 'any:' + s.n, n: s.n, from: p ? kind || POWER_TYPE : s.src, text: body, uses: `<span class="ableft">${esc(soulHow(s))}</span>`, notes: [p && powerBonusText(p)], print: !!p, more: p ? powSwitchBtn(p) : '' }, opt); });
/** What hero points buy: the soul kind's two uses and extra powers with a price. */
const paidRows = (R, opt) => soulUses().filter(u => !u.daily).map(u => { const cost = u.cost || 1, p = powersHeld().find(p => powerKey(p) === u.id), [kind, body] = powerKind(u.t);
  return abilityRow({ key: 'pay:' + u.id, n: u.n, from: p ? kind || POWER_TYPE : S(u.src).replace(/^Soul kind: /, ''), text: body, uses: `<span class="ableft">${cost} hero point${cost > 1 ? 's' : ''}</span>`, notes: [p && powerBonusText(p)], print: true,
    more: (heroOn() ? `<div class="row noprint">${u.form ? u.form(R) : ''}<button class="btn pri" data-hero="use" data-id="${esc(u.id)}" ${heroHeld() < cost ? 'disabled title="Not enough hero points"' : ''}>Spend ${cost === 1 ? 'a point' : cost + ' points'}</button></div>` : '') + (p ? powSwitchBtn(p) : '') }, opt); });

const abBand = (title, more = '') => `<div class="abband"><b>${title}</b>${more}</div>`;
const abGroup = (title, rows, more) => rows.length ? abBand(title, more) + rows.join('') : '';
const NEW_DAY = '<button class="btn small noprint" data-act="rest" title="Clears all boxes and gives the spell slots back">New day</button>';
/** The section of the character sheet. */
function sheetAbilities(R) {
  const { day, gear } = countedRows(R), free = freeRows(), paid = paidRows(R);
  const hero = heroOn() ? abBand('Hero points', ` <span class="abhero">${heroCount()}</span>`) + heroSaid() + heroRunningHtml() + paid.join('') + `<div class="abfoot">${heroAnyone(R)}<p class="snote abpaper">+${heroGain()} at each new level, ${heroMax()} at most; a new day brings none back. ${HERO_USES.map(u => esc(u.n) + (u.cost ? ` (${u.cost})` : '')).join(' · ')}.</p></div>` : abGroup('For hero points', paid);
  return `<div class="sh shbtn"><span>Abilities to use</span>${NEW_DAY}</div><div class="abuses">` +
    (abGroup('Every day', day) + abGroup('From your gear, every day', gear) + abGroup('Any time', free) + hero || '<p class="snote">Nothing with uses per day.</p>') + '</div>';
}
/** The same rows in Play, shorter, with the spell slots (spells: html) among them; hero points have a card of their own there. */
function playAbilities(R, spells) {
  const opt = { whole: 90, brief: 80 }, { day, gear } = countedRows(R, opt), free = freeRows(opt);
  const counted = abGroup('Every day', day) + abGroup('From your gear, every day', gear), any = abGroup('Any time', free), box = h => h && `<div class="abuses abplay">${h}</div>`;
  return box(counted) + spells + box(any) || '<p class="small mut">Nothing with uses per day.</p>';
}
/** The class features and picks that are counted above: has(feature or pick). */
function abilitiesShown(R) {
  const feats = sheetFeatures(), picks = choicePicks(), rows = resourcesOf(R).filter(r => !r.own), id = x => `${x.cls}|${lc(x.n)}`;
  const seen = new Set(rows.flatMap(r => { const f = featureOfRow(r, feats), p = f ? null : pickOfRow(r, picks); return f ? [id(f)] : p ? [id(p)] : []; }));
  return { has: x => seen.has(id(x)) };
}
