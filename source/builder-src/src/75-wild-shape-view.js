/* ---------- wild shape: what you see ----------
   One card with the form (picked or the strongest), the whole character's numbers in it and the other likely forms, on the
   Companion tab for a druid and on the Class tab for everyone else; the same block on page 3 of the sheet. Rules: 37-wild-shape.js. */
const formSpeed = X => [X.speed.total ? `${X.speed.total} ft.` : '', ...X.moves.map(m => `${m.mode} ${m.ft} ft.${m.man ? ` (${m.man})` : ''}`)].filter(Boolean).join(', ') || '5 ft.';
const formAttackText = X => X.attacks.map(a => `${esc(a.label)} ${a.its.map(sgn).join('/')} (${[a.a.dmg === '0' ? 'no damage' : esc(a.dmg) + (a.crit && a.crit !== 'x2' ? '/' + esc(a.crit) : ''), a.a.natural === 'secondary' && 'secondary', a.a.note && a.a.cls === 'Wild shape' && esc(a.a.note)].filter(Boolean).join(', ')})`).join(', ');
const formHp = X => X.hp.main;
const FORM_SKILLS = ['Acrobatics', 'Climb', 'Fly', 'Perception', 'Stealth', 'Swim'];
/** The lines under the numbers: [[label, html]]. */
function formRows(form, X) {
  const abil = Object.entries(form.abil).map(([a, v]) => `${a} ${sgn(v)}`).join(', ');
  if (form.states.length) return [['Attacks', formAttackText(X)], ['Speed', esc(formSpeed(X))], ['Changes', esc(classStates().filter(s => form.states.includes(s.n)).map(s => s.t).join(', '))], ['Skills', FORM_SKILLS.filter(s => X.skill[s]).map(s => `${s} ${sgn(X.skill[s].total)}`).join(', ')],
    ['Counted', `Your own body${form.states.includes('Ooze form') ? ' without any gear' : ', gear and weapons'}, the same as the switch${form.states.length > 1 ? 'es' : ''} ${form.states.map(s => `"${esc(s)}"`).join(' and ')} on the Play screen.`]].filter(r => r[1]);
  return [['Attacks', formAttackText(X)], ['Speed', esc(formSpeed(X))], ['You gain', esc(form.gives.join(', '))], ['Not in this form', esc(form.lost.join(', '))], ['Skills', FORM_SKILLS.filter(s => X.skill[s]).map(s => `${s} ${sgn(X.skill[s].total)}`).join(', ')],
    ['Counted', `${esc(form.spell)}: ${abil || 'no ability change'}, natural armor +${form.nat || form.natEnh || 0}, ${esc(form.size)} size. ${form.giant || form.self ? 'Armor, shield and weapons stay on' + (form.giant ? ' and are counted at that size (ASK YOUR GM).' : '.') : 'Armor and shield are left out unless they are wild.'}`]].filter(r => r[1]);
}
/** The forms the guide rates, best first: [[name, rating]]. */
const guideForms = () => Object.entries(G.ratings).filter(([k]) => /^(form|wild_shape_form):/.test(k)).map(([k, v]) => [k.slice(k.indexOf(':') + 1), v]).sort((a, b) => b[1].rating - a[1].rating);
/** The listed form a guide's wording means: "Dire Tiger" for "Dire Tiger (Smilodon)"; '' when it names none or several kinds. */
const FORM_BARE = new Map(), bareForm = n => FORM_BARE.get(n) || FORM_BARE.set(n, lc(n).replace(/\s*\(.*$/, '')).get(n);
const formNamed = (text, list) => { const t = bareForm(text), f = list.find(x => bareForm(x.n) === t); return f ? f.n : ''; };
const formTitle = (w, form) => w.rule && w.rule.self && form.self || form.own ? form.n : `${(w.rule || {}).title || 'Wild shape'}: ${form.n}`;
const formUses = (w, X) => w.kind === 'shifter' ? `${w.n + X.mod.Wis} hours a day` : w.uses === 'at will' ? 'at will' : typeof w.uses === 'string' ? `${w.uses} a day` : `${w.uses} time${w.uses === 1 ? '' : 's'} a day, ${w.n} hour${w.n === 1 ? '' : 's'} each`;
function wildShapeCard(R) {
  const w = wildSource(); if (!w) return ''; const link = (G.sections || {})['Wild Shape'] ? gLink(G.sections['Wild Shape']) : '';
  const forms = guideForms(), rules = `<details><summary class="small">Rule text</summary><pre style="white-space:pre-wrap;font:12.5px/1.45 Georgia,serif">${esc(w.rule && w.rule.skin ? skinRuleText() : wildShapeText(w.cls || C.cls))}</pre></details>`;
  if (w.none) return `<div class="card"><h2>${esc(w.title || 'Wild shape')} ${link}</h2><div class="issue">${esc(w.none)}</div></div>`;
  const c = wildChoice(R); if (!c) return `<div class="card"><h2>Wild shape ${link}</h2><p class="hint">${w.kind === 'shifter' ? 'Choose an aspect above and the numbers of its major form appear here.' : 'No forms yet at this level.'}</p></div>`;
  const always = !!c.form.own, before = always ? inForm(false) : R, X = always ? R : inForm(c.form), box = (l, v, sub) => statBox('', l, v, null, sub), plain = plainMode();
  let h = `<div class="card" id="wildCard"><h2>${esc(formTitle(w, c.form))} <span class="small mut">${esc(formShownSize(c.form))} ${esc(c.form.kind)}${elementalKind(c.form.kind) ? ' elemental' : ''}, ${always ? 'always on' : formUses(w, R)}</span> ${link}</h2><div class="row">`;
  if (w.kind === 'shifter') h += `<label>Major form ${sel('wildForm', c.list.map(f => [f.n, f.n]))}</label>`;
  else if (!c.form.own) { datalist('wildForms', c.list.map(f => f.n).join('|'), () => c.list.map(f => `<option value="${esc(f.n)}" label="${esc(formSizeKind(f).join(' '))}">`).join(''));
    h += `<label>Form ${inp('wildForm', 'text', `list="wildForms" style="width:220px" placeholder="${esc(c.f.n)}" autocomplete="off"`)}</label><span class="small mut">${c.list.length} forms at your level${C.wildForm && !c.chosen ? `. <span class="bad">${esc(C.wildForm)} is not one of them</span>, so this shows ${esc(c.f.n)}` : ''}</span>`; }
  h += `</div>${w.rule.skin ? skinCardPart(w, c.form) : ''}${w.says.map(t => `<div class="issue">${esc(t)}</div>`).join('')}
    <div class="grid" style="margin-top:8px">${ABIL.map(a => box(a, `${abilText(X.abil[a])} <span class="small">(${sgn(X.mod[a])})</span>`, X.abil[a].total !== before.abil[a].total ? `${always ? 'without' : 'was'} ${before.abil[a].total}` : '')).join('')}</div>
    <div class="grid" style="margin-top:8px">${box('AC', X.ac.total, `touch ${X.touch.total}, flat-footed ${X.ff.total}`)}${box('HP', formHp(X), X.hp.raw !== before.hp.raw ? `${sgn(X.hp.raw - before.hp.raw)} from Con` : 'unchanged')}${box('Fort', sgn(X.save.fort.total))}${box('Ref', sgn(X.save.ref.total))}${box('Will', sgn(X.save.will.total))}${box('Init', sgn(X.init.total))}${box('CMB / CMD', sgn(X.cmb.total) + ' / ' + X.cmd.total)}</div>
    ${formRows(c.form, X).map(([l, t]) => `<p class="small"><b>${l}:</b> ${t}</p>`).join('')}`;
  // the kinds an archetype adds (giants, vermin, oozes) and shapes with their own numbers get a table each; the rest share one
  const own = (w.rule.more || []).map(m => [`${r20Cap(m.k)} forms from your archetype`, c.list.filter(f => f.rec && f.rec.k === m.k && moreFor(w, f.rec)), 40]), fixed = c.list.filter(f => f.fixed), rest = c.list.filter(f => f.rec && !moreFor(w, f.rec));
  const tables = [['Shapes from your archetype', fixed, 9], ...own, ['Bestiary forms with the strongest attacks at your level', rest, 8]].filter(t => t[1].length);
  if (w.rule.skin) h += c.form.own ? '' : skinTable(w, c.list, c.f.n);
  else if (w.kind !== 'shifter' && !plain) for (const [title, list, k] of tables) h += `<details open><summary class="small">${esc(title)}</summary><div style="max-height:300px;overflow:auto"><table class="bd small"><tr><th>Form</th><th>Size</th><th>Attacks</th><th></th></tr>${(list === rest ? wildBest(R, w, list, k) : list.slice(0, k)).map(f => { const m = wildForm(w, f);
    return `<tr><td>${esc(f.n)}</td><td>${esc(formShownSize(m))}</td><td>${esc(m.atk.map(a => `${a.count > 1 ? a.count + ' ' : ''}${a.name} ${a.dice || '(' + a.extra + ')'}`).join(', '))}${m.gives.includes('pounce') ? ', pounce' : ''}${m.rock ? `${m.atk.length ? ', ' : ''}rock ${m.rock[1]} (${m.rock[0]} ft.)` : ''}${(m.giant || m.states.length) && !m.atk.length && !m.rock ? 'your weapons and natural attacks' : ''}${m.mv.fly ? `, fly ${m.mv.fly} ft.` : ''}</td><td>${lc(f.n) === lc(c.f.n) ? '<span class="ok">✓</span>' : `<button class="btn" data-act="wildForm" data-n="${esc(f.n)}">Use</button>`}</td></tr>`; }).join('')}</table></div></details>`;
  if (forms.length && !w.rule.skin) h += `<details><summary class="small">Forms the guide rates</summary><table class="bd">${forms.map(([k, v]) => { const n = formNamed(k, c.list); return `<tr><td>${sq(v)}${esc(k)}</td><td class="small">${v.min_level ? 'lvl ' + v.min_level : ''}</td><td class="small">${esc(v.note || '')}</td><td>${gLink(v.page, 'p.' + v.page)}</td><td>${n && lc(n) !== lc(c.f.n) ? `<button class="btn" data-act="wildForm" data-n="${esc(n)}">Use</button>` : ''}</td></tr>`; }).join('')}</table></details>`;
  return h + rules + `<p class="hint">Your gear's other bonuses still count${c.form.giant || c.form.self ? '' : ', armor and shield bonuses don\'t'}. ${R.caster && c.form.giant ? 'This shape can speak and use its hands, so you can cast spells.' : R.caster && !c.form.self ? hasFeat('Natural Spell') ? 'Natural Spell lets you cast in this form.' : 'You can\'t cast spells with verbal, somatic or material components in animal form without Natural Spell.' : ''}${c.form.self || c.form.own ? '' : ` ${pill('ASK YOUR GM')} Which creatures you know well enough to become is up to your GM.`}</p></div>`;
}
document.addEventListener('click', e => { const b = e.target.closest('[data-act="wildForm"]'); if (b) { C.wildForm = b.dataset.n; render(); } });
/** Your own body grown by its switches (devastating form) shows the size it reaches. */
const formShownSize = form => { const was = FORM; FORM = form; try { return form.states.length ? grownSize() : form.size; } finally { FORM = was; } };
/** The block on page 3 of the sheet. */
function wildSheetCard(R) {
  const c = wildChoice(R); if (!c) return '';
  if (c.form.own) return `<div class="card"><h2>${esc(c.form.n)} <span class="small mut">${formIsOn(R) ? 'always on' : 'not active'}</span></h2><p class="small">${esc(skinLine(c.form))}</p></div>`;
  const X = inForm(c.form);
  return `<div class="card"><h2>${esc(c.form.n)} <span class="small mut">${esc(formShownSize(c.form))}, ${formUses(c.w, R)}</span></h2><p class="small">${ABIL.map(a => `${a} ${abilText(X.abil[a])}`).join(', ')}</p>
  <p class="small">AC <b>${X.ac.total}</b> (touch ${X.touch.total}, flat-footed ${X.ff.total}) · HP <b>${formHp(X)}</b> · Fort ${sgn(X.save.fort.total)} Ref ${sgn(X.save.ref.total)} Will ${sgn(X.save.will.total)} · Init ${sgn(X.init.total)} · CMB ${sgn(X.cmb.total)} CMD ${X.cmd.total}</p>
  ${formRows(c.form, X).filter(([l]) => l !== 'Counted' && l !== 'Not in this form').map(([l, t]) => `<p class="small"><b>${l}</b> ${t}</p>`).join('')}</div>`;
}
