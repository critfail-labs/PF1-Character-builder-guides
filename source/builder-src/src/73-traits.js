/* ---------- Traits tab ----------
   Chosen traits live in C.traits: [{ n, effect, skill }]. effect is the editable effect string (filled from the rule
   text when the trait is taken); skill is the skill picked for a "choose one skill" trait.
   What a trait does to skills comes from build_data.py (D.traits records): cs = class skills it grants, pick = skills
   to choose one from ([] = any), pickCs = the picked skill becomes a class skill, pickBonus = trait bonus on it,
   pickN = how many skills are chosen (kept in skill, skill2, skill3),
   opt (a chosen trait's own field) is the benefit picked where the trait offers several (73-trait-options.js).
   spell, spell2, spell3 (chosen trait): the spells it helps (73-trait-spells.js).
   swap = { to, skill }: the skill (or the picked one when skill is null) uses another ability ("Int|Wis" = the better).
   The calc reads traitClassSkills(), traitAutoEffects() and traitAbilSwap(); the rules checks are in traitAllowance()
   and traitIssues(). Gambit house rule R0008: 2 traits, a third with a drawback (no GM call needed). */
const TRAIT_FILTERS = [
  ['all', 'All', () => true], ['Basic (Combat)', 'Combat'], ['Basic (Faith)', 'Faith'], ['Basic (Magic)', 'Magic'], ['Basic (Social)', 'Social'],
  ['Race', 'Race'], ['Region', 'Region'], ['Religion', 'Religion'], ['Campaign', 'Campaign'],
  ['other', 'Other', c => ['Equipment', 'Family', 'Faction', 'Mount', 'Cosmic', 'Exemplar'].includes(c)], ['Drawback', 'Drawbacks'],
];
const TB = { q: '', cat: 'all', shown: 30, hi: 0, refocus: false }; // trait browser page state, not saved
const isDrawback = tr => !!tr && tr.cat === 'Drawback';
const traitRec = t => TRAIT.get(lc(t.n));
// Rule text without the 3.5 note and the Source / Category / Requirement(s) lines
function traitBody(text) {
  const lines = String(text || '').split('\n'); let i = 0;
  while (i < lines.length && (/^(\[D&D 3\.5|3\.5 note:|Source |Category |Requirement\(s\) )/.test(lines[i]) || !lines[i].trim())) i++;
  return lines.slice(i).join('\n').trim();
}
const raceNameNow = () => C.race.mode === 'custom' ? '' : (C.race.std || '');
const skillMatches = (want, n) => !!want && (want === n || (skillBase(n) === want && !/\(/.test(want)));

const PICK_FIELDS = ['skill', 'skill2', 'skill3'];
/** The skills picked for a chosen trait. */
const traitPicked = (t, tr) => PICK_FIELDS.slice(0, tr.pickN || 1).map(f => t[f]).filter(Boolean);

/* ---- what traits do to the numbers ---- */
function traitClassSkills() {
  const s = new Set();
  for (const t of C.traits) { const tr = traitAsChosen(t); if (!tr) continue; for (const k of tr.cs || []) s.add(k); if (tr.pickCs) for (const k of traitPicked(t, tr)) s.add(k); }
  return s;
}
function traitAutoEffects() {
  const out = [];
  for (const t of C.traits) { const tr = traitAsChosen(t); if (tr && tr.pickBonus) for (const k of new Set(traitPicked(t, tr))) out.push({ t: 'skill:' + k, type: 'trait', v: tr.pickBonus, src: `Trait: ${tr.n} (${k})` }); }
  return out;
}
// The ability a trait makes skill n use: { a, src } or null. With "Int|Wis" the better modifier wins.
function traitAbilSwap(n, M) {
  let best = null;
  for (const t of C.traits) {
    const tr = traitRec(t); if (!tr || !tr.swap) continue;
    if (!skillMatches(tr.swap.skill || t.skill, n)) continue;
    const a = tr.swap.to.split('|').sort((x, y) => M[y] - M[x])[0];
    if (!best || M[a] > M[best.a]) best = { a, src: tr.n };
  }
  return best;
}

/* ---- rules checks ---- */
function traitAllowance() {
  const parts = [{ src: 'Standard: 2 traits at 1st level', v: 2 }];
  if (C.traits.some(t => isDrawback(traitRec(t)))) parts.push({ src: C.gambit ? 'Drawback (Gambit R0008)' : 'Drawback (optional rule, ASK YOUR GM)', v: 1 });
  const extra = chosenFeats().filter(f => lc(f.n) === 'additional traits').length;
  if (extra) parts.push({ src: `Additional Traits feat${extra > 1 ? ' ×' + extra : ''}`, v: 2 * extra });
  return { n: parts.reduce((s, p) => s + p.v, 0), parts };
}
// Problems with one chosen trait (index i): [{ lvl: 'bad'|'warn'|'mut', msg }]
function traitIssues(i) {
  const t = C.traits[i], tr = traitAsChosen(t), out = []; if (!tr) return [{ lvl: 'warn', msg: 'Not in the reference files: put what it does in the effect box.' }];
  if (!isDrawback(tr)) {
    const first = C.traits.findIndex(x => { const r = traitRec(x); return r && !isDrawback(r) && r.cat === tr.cat; });
    if (first !== i) out.push({ lvl: 'bad', msg: `Second ${tr.cat} trait: you can take only one trait from each category.` });
  } else if (C.traits.findIndex(x => isDrawback(traitRec(x))) !== i) out.push({ lvl: 'warn', msg: 'Only one drawback gives an extra trait.' });
  if (C.traits.findIndex(x => lc(x.n) === lc(t.n)) !== i) out.push({ lvl: 'bad', msg: 'Taken twice.' });
  if (tr.cat === 'Race' && tr.req) { const r = raceNameNow(); out.push(r && !lc(tr.req).includes(lc(r)) ? { lvl: 'bad', msg: `For ${tr.req} characters (you are ${r}).` } : { lvl: 'mut', msg: `For ${tr.req} characters.` }); }
  if (tr.cat === 'Religion' && tr.req) out.push(C.deity && !worshipsOneOf(tr.req) ? { lvl: 'warn', msg: `You must worship ${tr.req} (your deity: ${C.deity}).` } : { lvl: 'mut', msg: `You must worship ${tr.req}.` });
  if (tr.cat === 'Region' && tr.req) out.push({ lvl: 'mut', msg: `You must come from ${tr.req}.` });
  if (tr.cat === 'Campaign') out.push({ lvl: 'warn', msg: 'Campaign trait: only if your GM runs that adventure (ASK YOUR GM).' });
  if (traitOptions(traitRec(t)) && !chosenOption(traitRec(t), t.opt)) out.push({ lvl: 'warn', msg: 'Choose its benefit.' });
  if (tr.pick && traitPicked(t, tr).length < (tr.pickN || 1)) out.push({ lvl: 'warn', msg: tr.pickN ? 'Choose the skills below.' : 'Choose the skill below.' });
  out.push(...traitSpellIssues(t));
  return out;
}
// For the step list and the tab: counts and problems
function traitSummary() {
  const al = traitAllowance(); const n = C.traits.filter(t => !isDrawback(traitRec(t))).length;
  const bad = C.traits.reduce((s, t, i) => s + traitIssues(i).filter(x => x.lvl === 'bad').length, 0);
  return { n, of: al.n, al, bad, over: n > al.n };
}

/* ---- taking a trait ---- */
function takeTrait(n) {
  const tr = TRAIT.get(lc(n)); if (!tr || C.traits.some(t => lc(t.n) === lc(tr.n))) return;
  const t = { n: tr.n, effect: traitFx(tr, '') };
  if (traitOptions(tr)) t.opt = '';
  else if (tr.pick && tr.pick.length === 1 && !/^(Craft|Perform|Profession|Knowledge)$/.test(tr.pick[0])) t.skill = tr.pick[0];
  C.traits.push(t);
}
// What a trait does to skills, in words (browser rows and chosen list)
// picked: the chosen trait's skill (Your traits list), so the note names it instead of the options
function traitSkillNote(tr, picked) {
  const b = [];
  if (tr.cs && tr.cs.length) b.push('class skill: ' + tr.cs.join(', '));
  if (tr.pick) b.push(`${picked ? picked : picked === '' ? 'the skill you choose' : 'choose ' + (tr.pick.length ? tr.pick.join(' / ') : 'a skill')}${tr.pickBonus ? `: +${tr.pickBonus} trait` : ''}${tr.pickCs ? (tr.pickBonus ? ', ' : ': ') + 'class skill' : ''}`);
  if (tr.swap) b.push(`${tr.swap.skill || picked || 'that skill'} uses ${tr.swap.to.replace('|', ' or ')}`);
  return b.join(' · ');
}

/* ---- browser ---- */
function tbList() {
  const words = lc(rulesName(TB.q)).split(/\s+/).filter(Boolean); const f = TRAIT_FILTERS.find(x => x[0] === TB.cat) || TRAIT_FILTERS[0];
  const inCat = f[2] || (c => c === f[0]);
  let list = D.traits.filter(t => inCat(t.cat) && techFits(t) && !(C.hide35 && (t.tags || []).includes('3.5e')));
  if (words.length) list = list.filter(t => { const r = rating('trait', t.n); const hay = lc(t.n + ' ' + t.cat + ' ' + (t.req || '') + ' ' + ((r && r.note) || '') + ' ' + traitBody(t.text)); return words.every(w => hay.includes(w)); });
  const info = new Map(list.map(t => [t, rankInfo('trait', t.n)]));
  return list.sort((a, b) => info.get(a).score - info.get(b).score || a.n.localeCompare(b.n)).map(t => ({ t, x: info.get(t) }));
}
function tbRows() {
  const all = tbList(); const rows = all.slice(0, TB.shown); TB.hi = Math.min(TB.hi, Math.max(0, rows.length - 1));
  const usedCats = new Set(C.traits.map(traitRec).filter(r => r && !isDrawback(r)).map(r => r.cat));
  const race = raceNameNow();
  const body = rows.map(({ t, x }, i) => {
    const r = x.r; const taken = C.traits.some(c => lc(c.n) === lc(t.n));
    const st = taken ? '<span class="ok">✓ taken</span>' : !isDrawback(t) && usedCats.has(t.cat) ? '<span class="warn">category used</span>'
      : t.cat === 'Race' && t.req && race && !lc(t.req).includes(lc(race)) ? `<span class="bad">${esc(t.req)} only</span>` : t.req ? `<span class="mut">${esc(t.req)}</span>` : '';
    const sk = traitSkillNote(t);
    return `<tr class="${i === TB.hi ? 'hi' : ''}"><td style="white-space:nowrap">${r ? sq(r) : '<span class="mut small">unrated</span>'} ${fitTag('trait', t.n, x)}</td><td>${ruleLink('trait', t.n)} ${tagPills(t)}<div class="small mut">${esc(t.cat)}${sk ? ' · ' + esc(sk) : ''}</div></td><td class="small">${r && r.note ? esc(r.note) : lateBrief(t, 150, traitBody)}</td><td class="small">${st}</td><td>${taken ? '' : `<button class="btn use" data-act="takeTrait" data-n="${esc(t.n)}">Take</button>`}</td></tr>`;
  }).join('');
  return (body || '<tr><td colspan="5" class="mut small">Nothing matches. Try another category or fewer letters.</td></tr>')
    + (all.length > rows.length ? `<tr><td colspan="5"><button class="btn" data-act="tbMore">Show more (${all.length - rows.length} left)</button></td></tr>` : '');
}
function traitBrowser() {
  return `<div class="card" id="traitBrowser"><h2>Choose a trait</h2>
   <div class="row"><input id="tbq" value="${esc(TB.q)}" placeholder="Search names, rules text, places, deities…" style="width:300px" autocomplete="off">
   ${TRAIT_FILTERS.map(([k, n]) => `<button class="btn ${TB.cat === k ? 'pri' : ''}" data-act="tbCat" data-c="${esc(k)}">${n}</button>`).join('')}</div>
   <p class="hint">Order: <b class="fit">BUILD</b> picks from your build path, then the guide's 5, 4 and 3-star traits, then the rest. The search also reads the rules text, so "initiative" or "Hidden Frontier" finds traits. ↑ ↓ to move, Enter to take.</p>
   <table class="fb"><tbody id="tbList">${tbRows()}</tbody></table></div>`;
}

// After a click in the browser (Take, a category), put the cursor back in its search box
function traitRefocus() { if (!TB.refocus) return; TB.refocus = false; const q = document.getElementById('tbq'); if (q) { q.focus({ preventScroll: true }); q.setSelectionRange(q.value.length, q.value.length); } }

/* ---- the tab ---- */
function traitRulesCard(S) {
  const g = C.gambit;
  return `<div class="card traitrules"><p>Allowed: <b>${S.of}</b> (${S.al.parts.map(p => `${esc(p.src)} ${sgn(p.v)}`).join(', ')}). Chosen: <b class="${S.over ? 'bad' : S.n === S.of ? 'ok' : 'warn'}">${S.n}</b>${C.traits.length > S.n ? ` + ${C.traits.length - S.n} drawback` : ''}.</p>
   <details data-fold="traitRules" ${HELP_OPEN.has('traitRules') ? 'open' : ''}><summary>How traits work</summary><ul class="small tight">
   <li>At 1st level you choose <b>2 traits</b>, each from a <b>different category</b> (Combat, Faith, Magic, Social, Race, Region, Religion, Campaign, and the smaller ones: Equipment, Family, Faction, Mount...).</li>
   <li><b>Requirements:</b> race traits are only for that race, region traits for characters from that place, religion traits for worshippers of that deity. Campaign traits come from an adventure's player's guide, so take them only when your GM runs it.</li>
   <li><b>Trait bonuses don't stack</b> with other trait bonuses on the same roll (the builder keeps only the highest).</li>
   <li>A trait that makes a skill a class skill gives the +3 once you have a rank in it. If the skill is already a class skill it does nothing more.</li>
   <li><b>Drawbacks</b> (Ultimate Campaign): take one drawback to get one extra trait. More drawbacks give nothing more. ${g ? '<span class="pill p-house">HOUSE RULE</span> Allowed in the Gambit.' : '<span class="pill p-ask">ASK YOUR GM</span> It is an optional rule.'}</li>
   <li>The <b>Additional Traits</b> feat gives 2 more traits.</li>
  </ul>${g ? `<div class="issue"><span class="pill p-house">HOUSE RULE</span> <b>Gambit R0008 (adopted):</b> "you can start with 2 traits, a third if you take a drawback." The Gambit rules say nothing else about traits, so the standard rules above still apply.</div>` : `<p class="hint">Playing in the Gambit? Turn on Gambit house rules under Campaign settings (Start tab) to use its trait rule.</p>`}</details></div>`;
}
/* The skill a "choose one skill" trait applies to (Wisdom in the Flesh: Stealth...): a drop-down of the trait's skills.
   A generic Craft / Knowledge / Perform / Profession in the list offers its usual kinds and the ones the character has (other kinds:
   Skills tab); a trait that names no list offers every skill. now: what is chosen, always offered. */
function skillPickOptions(list, now = []) {
  const have = [...allSkillNames(), ...Object.values(SKILL_KINDS).flat()];
  return [...new Set([...(list && list.length ? list.flatMap(s => /^(Craft|Perform|Profession|Knowledge)$/.test(s) ? have.filter(n => n.startsWith(s + ' (')) : [s]) : have), ...now.filter(Boolean)])].sort();
}
function traitPickSelect(t, tr, i) {
  return PICK_FIELDS.slice(0, tr.pickN || 1).map(f => sel(`traits.${i}.${f}`, [['', 'choose a skill…'], ...skillPickOptions(tr.pick, [t[f]]).filter(k => k === t[f] || !traitPicked(t, tr).includes(k))], `style="max-width:220px" class="${t[f] ? '' : 'warn'}"`)).join(' ');
}
function chosenTraitsCard() {
  const rows = C.traits.map((t, i) => {
    const tr = traitAsChosen(t); const iss = traitIssues(i);
    const pick = tr && tr.pick ? `<div class="small">${tr.pickN ? 'Skills' : 'Skill'}: ${traitPickSelect(t, tr, i)}</div>` : '';
    const sk = tr ? traitSkillNote(tr, traitPicked(t, tr).join(' and ')) : '', sp = traitSpellNote(t);
    return `<tr><td>${sq(rating('trait', t.n))}${tr ? abilityFold(tr.n, traitBody(tr.text), ` <span class="small mut">${esc(tr.cat)}</span> ${tagPills(tr)}`, tr) : `<b>${esc(t.n)}</b> <span class="small mut">custom</span>`}</td>
      <td class="small">${sk || sp ? `<div><b>Builder applies:</b> ${esc([sk, sp].filter(Boolean).join(' · '))}</div>` : ''}${traitOptionSelect(t, i)}${pick}${traitSpellInputs(t, i)}${iss.map(x => `<div class="${x.lvl}">${x.lvl === 'bad' ? '✗ ' : x.lvl === 'warn' ? '? ' : ''}${esc(x.msg)}</div>`).join('')}</td>
      <td>${inp(`traits.${i}.effect`, 'text', 'style="width:190px" placeholder="e.g. init trait +2"')}</td><td><button class="btn x" data-del="traits" data-i="${i}" title="Remove this trait">×</button></td></tr>`;
  }).join('');
  return `<div class="card"><h2>Your traits</h2>${rows ? `<table><tr><th>Trait</th><th>Applied for you</th><th>Effect used in numbers</th><th></th></tr>${rows}</table>` : '<p class="mut small">No traits yet: take them from the list below.</p>'}
   <p class="hint">The effect box is filled from the rules text when the bonus is plain (e.g. "init trait +2", "skill:Stealth trait +1"); one that counts only sometimes ends in its condition ("saves trait +2 vs poison") and is listed under the saves on the sheet. Change it as you like. Class skills, the picked skill's bonus and ability swaps are applied for you.</p>
   </div>`;
}
VIEWS.traits = () => { const S = traitSummary(); return traitRulesCard(S) + chosenTraitsCard() + traitBrowser(); };
