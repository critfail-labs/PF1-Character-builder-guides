/* ---------- rolling from the character sheet, inside Roll20 ----------
   Only in the copy of the builder that the Roll20 Helper lays over a sheet (EMBEDDED, 89-roll20-link.js). There the character
   sheet does what Roll20's own sheet does: click a number to roll it, click a speech mark to post a text. The builder in
   its own tab shows the same sheet without any of this.

   sheetChat(el) runs after every draw of the sheet (drawSheet, 78-sheet.js) and marks what can be sent with data-say:
     check|<key>     a d20 roll or a statement for a number of the sheet; <key> is the number's data-lk (SAY_CHECKS)
     atk|<row>|<n>   attack <n> of an attack row with its damage, atk|<row>|all the full attack, dmg|<row> damage alone
     spell|<caster>|<level>|<name>      text|<kind>|<name>   a spell, or a feat, trait, feature, racial trait or item
   Nothing is worked out until it is clicked. The messages use the roll template of the "Roll20 official sheet" sheet with the
   same fields its buttons send, so at the table they look like any other roll. The helper (linkChat) adds what the sheet's
   Configuration tab says: whisper to the GM, hide the name, ask for a modifier. Conditions and attack options ticked on
   the Play screen count (tableCalc) and are named under the roll, as the sheet does. */
const sayNum = v => (v < 0 ? '' : '+') + v;
/** Rules text for a template field: keeps its lines, loses what Roll20 would read as dice, macros or fields. */
const sayText = t => S(t).replace(/\[/g, '(').replace(/\]/g, ')').replace(/[{}#]/g, '').replace(/([@%&])(?=\()/g, '$1 ').replace(/[ \t]*\|[ \t]*/g, ' · ').replace(/\n{2,}/g, '\n').trim();
/** Fields in order: { roll: '[[1d20+5]]' } -> "{{roll=[[1d20+5]]}}". Empty ones are left out. */
const sayMessage = (name, type, fields) => `&{template:pc} {{name=${lkChatText(name)}}} {{type=${type}}} {{showchar=[[1]]}} {{charname=${lkChatText(C.name)}}} ` + Object.entries(fields).filter(([, v]) => v != null && v !== '').map(([k, v]) => `{{${k}=${v}}}`).join(' ');
function sayConditions() {
  const P = playState(), on = [...buffNames(), ...P.cond, ...P.opts.filter(n => { const o = optionRec(n); return o && o.has(); })];
  return on.length ? { conditionsflag: '[[-1]]', conditions: on.map(lkChatText).join(', ') } : {}; // the sheet shows the list when the flag is below 0
}
const sayNotes = t => t ? { shownotes: '[[1]]', notes: lkChatText(t) } : {};

/* ----- numbers ----- */
/** What each number of the sheet sends: [test of its data-lk, (R, match) => { n (name), type, v (d20 bonus) | say (text instead of a roll), notes }]. */
const SAY_CHECKS = [
  [/^(?:abil|mod)\.(\w+)$/, (R, m) => ({ n: ABIL_NAMES[m[1]], type: 'ability', v: R.mod[m[1]] })],
  [/^sv\.(\w+)$/, (R, m) => { const n = { fort: 'Fortitude', ref: 'Reflex', will: 'Will' }[m[1]]; return { n, type: 'save', v: R.save[m[1]].total, notes: r20SaveNote(exportDefenses(R), n) }; }],
  [/^init$/, R => ({ n: 'Initiative', type: 'initiative', v: R.init.total })],
  [/^cmb$/, R => ({ n: 'Combat Maneuver', type: 'attack', v: R.cmb.total })],
  [/^sk\.(.+)$/, (R, m) => { const s = R.skill[m[1]], vp = R.vpSub[m[1]]; return { n: m[1], type: 'skill', v: vp && vp.v > s.total ? vp.v : s.total }; }],
  [/^conc(\d*)$/, (R, m) => { const K = R.casterCalc[+m[1] || 0]; return { n: 'Concentration', type: 'save', v: K.conc.total, notes: K.ci.cls }; }],
  [/^cl(\d+)$/, (R, m) => { const K = R.casterCalc[+m[1]]; return { n: 'Caster Level Check', type: 'save', v: K.cl, notes: K.ci.cls }; }],
  [/^(?:ac|touch|ff)$/, R => ({ n: 'Armor Class', type: 'feat', say: `**AC** [[${R.ac.total}]] **Touch** [[${R.touch.total}]] **Flat-footed** [[${R.ff.total}]] **CMD** [[${R.cmd.total}]]` })],
  [/^cmd$/, R => ({ n: 'Combat Maneuver Defense', type: 'feat', say: `**CMD** [[${R.cmd.total}]]` })],
  [/^sneak$/, R => ({ n: 'Sneak Attack', type: 'attack', dmg: `${R.sneak.total}d6` })],
];
const sayCheck = key => { for (const [re, f] of SAY_CHECKS) { const m = re.exec(key); if (m) return R => f(R, m); } return null; };
/** A d20 roll goes through the Play screen's log, so hero points and luck land on it (logRoll, 94-play.js). */
function sayCheckText(key) {
  const R1 = tableCalc(R), c = sayCheck(key)(R1);
  if (c.dmg) return sayMessage(c.n, 'attack', { damage: 1, dmg1flag: 1, dmg1: `[[${c.dmg}]]` });
  if (c.say) return sayMessage(c.n, c.type, { descflag: '[[1]]', desc: c.say });
  return lkRollText(logRoll(c.n, '1d20' + sayNum(c.v), { quiet: true }), c.type, { ...sayNotes(c.notes), ...sayConditions() });
}

/* ----- attacks ----- */
function sayDamage(x) { // "1d8+5 plus 1d6 fire": the dice are rolled, the words stand beside them
  const { dice, plus, more, critMult } = attackNumbers(S(x.dmg).replace(/^\?/, ''), x.crit), one = dice && dice + (plus ? sayNum(plus) : '');
  return { roll: one && `[[${one}]]`, crit: one && `[[${Array(critMult).fill(one).join('+')}]]`, words: lkChatText(more) };
}
/** which: the number of one attack, 'all' for the full attack, 'dmg' for the damage alone. */
function sayAttackText(i, which) {
  const x = tableCalc(R).attacks[i], d = sayDamage(x), range = attackNumbers(x.dmg, x.crit).critRange, auto = x.its[0] === 'auto';
  const under = { ...sayNotes([x.crit && 'Crit ' + x.crit, x.a && x.a.note, x.prof === false ? 'not proficient' : '', ...optionLines(x)].filter(Boolean).join('; ')), ...sayConditions() };
  if (which === 'dmg' || auto) return sayMessage(x.label, 'attack', { ...(d.roll ? { damage: 1, dmg1flag: 1, dmg1: d.roll, dmg1crit: auto ? '' : d.crit, dmg1type: d.words } : { descflag: '[[1]]', desc: 'Damage: ' + sayText(x.dmg) }), ...under });
  const one = which !== 'all' || x.its.length < 2, its = one ? [x.its[which === 'all' ? 0 : which] ?? x.its[0]] : x.its.slice(0, 10), f = { attack: 1 };
  its.forEach((v, j) => { const e = logRoll(x.label + (one ? '' : ` #${j + 1}`), '1d20' + sayNum(v), { quiet: true }), plus = sayNum(v + e.parts.filter(p => p.src).reduce((t, p) => t + p.n, 0)), roll = 'roll' + (j || '');
    f[roll] = `[[1d20cs>${range}${plus}]]`; f['critconfirm' + (j || '')] = `[[1d20${plus}]]`;
    if (one) Object.assign(f, d.roll ? { damage: 1, dmg1flag: 1, dmg1: d.roll, dmg1crit: d.crit, dmg1type: d.words } : {}); else if (d.roll) Object.assign(f, { [roll + 'dmg1']: d.roll, [roll + 'dmg1crit']: d.crit, [roll + 'dmg1type']: d.words }); });
  return sayMessage(x.label + (one && x.its.length > 1 && which > 0 ? ` (attack ${+which + 1})` : ''), 'attack', { ...f, ...under });
}

/* ----- texts: the same words the Roll20 export writes on the sheet (86-roll20-common.js) ----- */
function saySpellText(ci, lvl, name) {
  const [K, s] = atTable(R => { const K = R.casterCalc.find(k => k.ci.idx === ci); return [K, withCaster(K, () => r20SpellInfo(name, lvl, K))]; }), T = sayText;
  return sayMessage(s.name, 'spell', { casterclass: T(r20ClassName(K.ci.cls)), level: lvl, school: T(s.school + (s.subschool ? ` (${s.subschool})` : '') + (s.descriptor ? ` (${s.descriptor})` : '')), castingtime: T(s.castTime), component: T(s.components), range: T(s.range), area: T(s.area), targets: T(s.target), effect: T(s.effect), duration: T(s.duration),
    ...(s.saves ? { save: 1, savedc: `[[${s.dc}]]`, saveeffect: T(s.save) } : {}), ...(/^no/i.test(s.sr) ? {} : { sr: 1, spellresistance: T(s.sr) }), descflag: '[[1]]', desc: T(s.desc), ...sayNotes(`Caster level ${s.cl}`) });
}
const sayKey = n => lc(r20Clean(n));
function sayEntryText(kind, name) {
  const post = (n, what, desc, more) => sayMessage(n, 'feat', { ...what, ...more, ...(sayText(desc) ? { descflag: '[[1]]', desc: sayText(desc) } : {}) }), uses = exportUses(R);
  if (kind === 'feat') { const f = exportFeats().find(f => f.n === name) || { n: name, src: '' }, rec = (f.mythic && mythFeatRec(name)) || findFeat(name) || {}; return post(name, { feattype: 'Feat' }, featExportText(f, uses.take('feat', name)), { prerequisites: sayText(rec.pre) }); }
  if (kind === 'trait') { const t = C.traits.find(t => t.n === name); return post(name, { abilitytype: 'Trait' }, r20TraitText(t, uses.take('trait', name))); }
  if (kind === 'item') { const g = C.gear.find(g => g.item === name), r = findItem(name) || {}; return post(name, { abilitytype: 'Gear' }, [g.effects, g.note, r20Text(r.text)].filter(Boolean).join('\n')); }
  const list = r20Features({ mythic: true, uses }), k = sayKey(name), f = list.find(f => sayKey(f.name) === k) || list.find(f => sayKey(f.name).startsWith(k)) || list.find(f => k.startsWith(sayKey(f.name)));
  const it = resourcesOf(R).find(r => r.item && r.n === name), so = soulLikes().find(s => s.n === name);
  if (it) return post(it.n, { abilitytype: 'Gear' }, usesLine(it) + '\n' + it.text);
  if (so) return post(so.n, { abilitytype: sayText(so.src) }, (so.cost ? `Costs ${soulCost(so)}.\n` : '') + so.t);
  return f ? post(f.name, { abilitytype: f.kind === 'class' ? sayText(r20ClassName(f.cls)) : f.kind === 'race' ? 'Racial' : cap(f.kind) }, f.desc) : post(name, {}, '');
}

/* ----- the marks on the sheet ----- */
const sayBtn = (say, title) => `<button type="button" class="saybtn noprint" data-say="${esc(say)}" title="${esc(title)}" aria-label="${esc(title)}">💬</button>`;
function sheetChat(el) {
  const mark = (e, say, title) => { e.dataset.say = say; e.classList.add('sayn'); if (title) e.title = title; };
  for (const b of el.querySelectorAll('.sn[data-lk]')) { const k = b.dataset.lk; let m; // numbers
    if (sayCheck(k)) mark(b, 'check|' + k); else if ((m = /^dmg(\d+)$/.exec(k))) mark(b, `dmg|${m[1]}`);
    else if ((m = /^atk(\d+)$/.exec(k))) { const its = b.textContent.split('/'); if (its[0] === 'auto-hit') mark(b, `dmg|${m[1]}`); else b.innerHTML = its.map((t, j) => `<span class="sayn" data-say="atk|${m[1]}|${j}">${esc(t)}</span>`).join('/');
      const nm = b.closest('.atk').querySelector('.sv.left b'); mark(nm, `atk|${m[1]}|all`, its.length > 1 ? 'Full attack: every attack with its damage' : 'Attack, with damage'); } }
  for (const l of el.querySelectorAll('.ab .abl, .sv5 .abl')) { const b = l.parentElement.querySelector('.sn[data-say]'); if (b) mark(l, b.dataset.say); } // the black labels roll too
  for (const a of el.querySelectorAll('.stb tr')) { const b = a.querySelector('.sn[data-lk^="sk."]'); if (b) mark(a.firstElementChild, b.dataset.say); }
  const say = (e, s) => e.insertAdjacentHTML('beforebegin', sayBtn(s, 'Post this in Roll20\'s chat')), own = e => e.textContent.replace(/^[^\p{L}\p{N}+]+/u, '').trim();
  for (const a of el.querySelectorAll('.spl a[data-spell]')) { const s = a.closest('.spl'); say(a, `spell|${s.dataset.ci}|${s.dataset.lv}|${a.textContent}`); }
  for (const a of el.querySelectorAll('.scol2 a[data-feat]')) say(a, 'text|feat|' + a.dataset.feat);
  for (const a of el.querySelectorAll('.scol2 a[data-trait]')) say(a, 'text|trait|' + a.dataset.trait);
  for (const a of el.querySelectorAll('.srace a')) say(a, 'text|race|' + own(a).replace(/\s*\(.*\)$/, ''));
  for (const b of el.querySelectorAll('.sab td:first-child > :is(a, b), .sres p > b:first-child, .spow p > b:first-child')) say(b, `text|feature|${own(b)}${b.dataset.arch ? ' archetype' : ''}`);
  C.gear.forEach((g, i) => { const c = el.querySelectorAll('.stb.gear tr td:first-child')[i]; if (c) c.insertAdjacentHTML('afterbegin', sayBtn('text|item|' + g.item, 'Post this in Roll20\'s chat')); });
}
async function sayClick(say) {
  const [kind, a, b, ...rest] = say.split('|'); let text;
  if (!lkMine()) return lkToast('This sheet isn\'t linked yet, so nothing was sent. Click "Link to Roll20" first.');
  try { text = kind === 'check' ? sayCheckText([a, b, ...rest].filter(x => x != null).join('|')) : kind === 'atk' ? sayAttackText(+a, b === 'all' ? b : +b) : kind === 'dmg' ? sayAttackText(+a, 'dmg') : kind === 'spell' ? saySpellText(+a, +b, rest.join('|')) : sayEntryText(a, [b, ...rest].join('|')); }
  catch (e) { console.error('[sheet chat]', say, e); return lkToast('That couldn\'t be sent: ' + e.message); }
  try { await lkSay(text); lkToast('Sent to Roll20\'s chat.'); } catch (e) { lkToast('Roll20\'s chat didn\'t get that: ' + e.message); }
  if (PLAY.stale) { PLAY.stale = false; render(); } // a hero point was used up by the roll
}
// before the page's own clicks (90-events.js), which would open a number's breakdown or an entry's rules
if (EMBEDDED) document.addEventListener('click', e => { const t = e.target.closest('#sheet [data-say]'); if (!t) return; e.preventDefault(); e.stopImmediatePropagation(); tipHide(); sayClick(t.dataset.say); }, true);
